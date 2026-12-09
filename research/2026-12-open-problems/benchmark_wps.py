"""Compare direct and occupied-pattern win/place/show solvers on explicit rational markets.

Run OPENBLAS_NUM_THREADS=1 python3 benchmark_wps.py --horses 12 24 36
Dependencies: Python 3.10+, NumPy, SciPy. No network access.
"""
import argparse
import json
import time
from statistics import median
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, permutations

import numpy as np
from scipy.optimize import minimize


@dataclass
class Market:
    horses: int
    finish: np.ndarray
    tickets: np.ndarray
    weights: np.ndarray
    total: int
    quotes: list

    @classmethod
    def build(cls, n):
        finish = np.array(list(permutations(range(n), 3)), dtype=np.int64)
        i, j, k = finish.T
        weights = (1 + i % 3) * (1 + j % 4) * (1 + k % 5)
        total = int(weights.sum())
        tickets = np.column_stack((i, n+i, n+j, 2*n+i, 2*n+j, 2*n+k))
        # Integer inclusion masses, without floating point summation.
        sums = np.zeros(3*n, dtype=np.int64)
        for column in tickets.T:
            np.add.at(sums, column, weights)
        marked = {0: Fraction(13,20), n+1: Fraction(7,10), 2*n+2: Fraction(3,4)}
        quotes = [Fraction(int(w), total) * marked.get(t, Fraction(13,10))
                  for t, w in enumerate(sums)]
        assert all(0 < q < 1 for q in quotes)
        return cls(n, finish, tickets, weights, total, quotes)

    @classmethod
    def pruning_fixture(cls):
        """The six-horse place counterexample as an ordered W/P/S market."""
        n = 6
        nums = [6,192,4,36,4,11,3,48,3,9,9,9,1,29,1]
        pair_weight = dict(zip(combinations(range(n),2), nums))
        finish = np.array(list(permutations(range(n),3)), dtype=np.int64)
        first, second, third = finish.T
        weights = np.array([pair_weight[tuple(sorted((int(i),int(j))))]
                            for i,j in finish[:,:2]], dtype=np.int64)
        total = int(weights.sum())
        assert total == 365*2*(n-2)
        tickets = np.column_stack((first,n+first,n+second,2*n+first,2*n+second,2*n+third))
        place = [Fraction(28,81),Fraction(20,81),Fraction(20,81),
                 Fraction(99,100),Fraction(28,81)+Fraction(1,1000),Fraction(99,100)]
        # Unit quotes on win and show make those tickets statewise dominated by cash.
        return cls(n,finish,tickets,weights,total,[Fraction(1)]*n + place + [Fraction(1)]*n)

    def indicator(self, ticket):
        depth, horse = divmod(ticket, self.horses)
        return (self.finish[:, :depth+1] == horse).any(axis=1)


class Oracle:
    def __init__(self, market, active, grouped):
        self.market = market
        self.active = active
        self.grouped = grouped
        self.evals = 0
        self.probes = 0
        nstates = len(market.weights)
        if grouped:
            # Compact only occupied hit patterns, then count each offered ticket within each cell.
            # Use row tuples via np.unique, avoiding an exponential table or a machine-word mask.
            record = np.column_stack([market.indicator(t) for t in active]) if active else None
            if active:
                if len(active) <= 62:
                    # Encode only the input rows. np.unique does not allocate a 2^m table.
                    code = record @ (np.int64(1) << np.arange(len(active),dtype=np.int64))
                    _, first, inverse = np.unique(code,return_index=True,return_inverse=True)
                    hits = record[first]
                else:
                    hits, inverse = np.unique(record, axis=0, return_inverse=True)
            else:
                hits = np.empty((1, 0), dtype=bool)
                inverse = np.zeros(nstates, dtype=np.int64)
            self.mass = np.zeros(len(hits), dtype=np.int64)
            np.add.at(self.mass, inverse, market.weights)
            self.incidence = np.zeros((len(hits), 3*market.horses), dtype=np.int64)
            for t in market.tickets.T:
                np.add.at(self.incidence, (inverse, t), market.weights)
        else:
            hits = np.column_stack([market.indicator(t) for t in active]) if active else np.empty((nstates,0))
            self.mass = market.weights
        self.hits = hits
        self.probability = self.mass / market.total
        self.q = np.array([float(q) for q in market.quotes])
        self.delta = hits / self.q[active] - 1 if active else np.empty((len(hits),0))

    def objective(self, stakes):
        self.evals += 1
        wealth = 1 + self.delta @ stakes
        if np.any(wealth <= 0):
            # At rejected infeasible trial points use a tangent continuation of log below a floor.
            floor = 1e-14
            safe = np.maximum(wealth, floor)
            value = np.log(safe) + np.minimum(wealth-floor, 0.0)/floor
            return -float(self.probability @ value), -self.delta.T @ (self.probability/safe)
        return -float(self.probability @ np.log(wealth)), -self.delta.T @ (self.probability/wealth)

    def prices(self, stakes):
        self.probes += 1
        wealth = 1 + self.delta @ stakes
        assert np.min(wealth)>0
        weighted = self.probability/wealth
        if self.grouped:
            indicators = (1 / (self.market.total*wealth)) @ self.incidence
        else:
            indicators = np.bincount(self.market.tickets.ravel(),
                                     weights=np.repeat(weighted,6), minlength=len(self.q))
        return weighted.sum(), indicators/self.q


def exact_certificate(market, active, stakes):
    # Round risky *dollar shares* to a stated common rational denominator, absorb slack in cash.
    scale = 10**12
    x = [Fraction(max(0, round(float(v)*scale)), scale) for v in stakes]
    cash = 1-sum(x)
    assert cash > 0
    u = [v/market.quotes[t] for t,v in zip(active,x)]
    n = len(market.quotes)
    cells = {}
    # Independent implementation, exact Python integers, no use of floating-point solver tables.
    for wins, weight in zip(market.tickets.tolist(), market.weights.tolist()):
        hit = tuple(j for j,t in enumerate(active) if t in wins)
        if hit not in cells:
            cells[hit] = [0, [0]*n]
        cell = cells[hit]
        cell[0] += weight
        for t in wins:
            cell[1][t] += weight
    scash = Fraction()
    scores = [Fraction() for _ in range(n)]
    value = 0.0
    for hit,(weight,incidence) in cells.items():
        wealth = cash+sum(u[j] for j in hit)
        scash += weight/(market.total*wealth)
        value += weight/market.total * np.log(float(wealth))
        for t,mass in enumerate(incidence):
            if mass:
                scores[t] += mass/(market.total*wealth*market.quotes[t])
    assert scash*cash + sum(xj*scores[t] for t,xj in zip(active,x)) == 1
    gap = max(scash,*scores)-1
    return gap, len(cells), float(value), [str(v) for v in x]


def run(market, grouped, tolerance):
    start = time.perf_counter()
    active = []
    history = []
    stakes = np.empty(0)
    total_evals = total_rows = 0
    correction_iterations = 0
    while True:
        oracle = Oracle(market, active, grouped)
        if active:
            result = minimize(oracle.objective, stakes, method='SLSQP', jac=True,
                              bounds=[(0.0,1.0)]*len(active),
                              constraints=({'type':'ineq', 'fun': lambda x: 1-1e-12-x.sum(),
                                            'jac': lambda x: -np.ones(len(x))},),
                              options={'ftol':1e-15,'maxiter':300})
            if not result.success:
                raise RuntimeError(result.message)
            stakes = result.x
            correction_iterations += result.nit
        scash, scores = oracle.prices(stakes)
        best = int(np.argmax(scores))
        gap_estimate = max(scash,scores[best])-1
        total_evals += oracle.evals
        total_rows += len(oracle.mass)*(oracle.evals+oracle.probes)
        history.append({'allowed':active.copy(),'risky_dollars':[float(x) for x in stakes],
                        'oracle_rows':len(oracle.mass),'evaluations':oracle.evals,
                        'floating_gap':float(gap_estimate)})
        if gap_estimate < 0.9*float(tolerance):
            break
        if best in active or scores[best] <= scash and scash-1>float(tolerance):
            raise RuntimeError('Restricted correction residual exceeds the requested tolerance')
        active.append(best)
        stakes = np.append(stakes,0)
    solve_time = time.perf_counter()-start
    cert_start = time.perf_counter()
    gap,ncells,value,witness = exact_certificate(market,active,stakes)
    cert_time = time.perf_counter()-cert_start
    assert 0 <= gap <= tolerance, gap
    return {'backend':'occupied patterns' if grouped else 'ordered states',
            'working_set':active, 'active_positive':[t for t,x in zip(active,witness) if Fraction(x)>0],
            'risk_dollars_rounded':witness, 'columns_entered':len(active),
            'slsqp_iterations':correction_iterations,'objective_gradient_calls':total_evals,
            'row_visits_excluding_build':total_rows, 'price_passes':len(history),
            'occupied_final_patterns':ncells,'expected_log_at_certified_candidate':value,
            'exact_gap_numerator':str(gap.numerator),'exact_gap_denominator':str(gap.denominator),
            'gap_upper_float':float(gap),'solve_including_oracle_build_s':round(solve_time,5),
            'independent_certificate_s':round(cert_time,5),'history':history}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--horses',nargs='+',type=int,default=[12,24,36])
    parser.add_argument('--tolerance',default='0.000001')
    parser.add_argument('--repeats', type=int, default=5)
    args=parser.parse_args()
    tolerance=Fraction(args.tolerance)
    if args.repeats<1 or tolerance<=0:
        raise ValueError('A positive repeat count and tolerance are required')
    for n in [*args.horses,6]:
        if n!=6 and not 8 <= n <= 100:
            raise ValueError('Test fixture accepts 8–100 horses')
        timings = []
        runs = [[],[]]
        for repeat in range(args.repeats):
            start=time.perf_counter()
            m=Market.pruning_fixture() if n==6 else Market.build(n)
            timings.append(time.perf_counter()-start)
            for flag in (False,True) if repeat%2==0 else (True,False):
                runs[flag].append(run(m,flag,tolerance))
        input_time=median(timings)
        results=[]
        for many in runs:
            rr=many[0].copy()
            for trial in many[1:]:
                assert rr['exact_gap_numerator']==trial['exact_gap_numerator']
                assert rr['exact_gap_denominator']==trial['exact_gap_denominator']
            for key in ('solve_including_oracle_build_s','independent_certificate_s'):
                rr[key] = round(median([a[key] for a in many]),5)
            results.append(rr)
        assert set(results[0]['active_positive'])==set(results[1]['active_positive'])
        if n==6:
            for rr in results:
                assert rr['history'][2]['allowed'] == [8,10] and rr['history'][2]['risky_dollars'][1]>0
                assert set(rr['active_positive']) == {6,7,8} and 10 not in rr['active_positive']
        assert abs(results[0]['expected_log_at_certified_candidate']-
                   results[1]['expected_log_at_certified_candidate'])<=2*float(tolerance)+1e-13
        print(json.dumps({'horses':n,'states':len(m.weights),'quotes':len(m.quotes),
                          'timing_repetitions':args.repeats,'shared_input_build_s':round(input_time,5),'results':results}))


if __name__=='__main__':
    main()
