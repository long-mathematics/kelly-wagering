"""Compare the archived single-winner two-scalar solve with generic SLSQP.

Requires Python, NumPy and SciPy. The archived PM13 checker certifies every
portfolio after rounding it down to decimal stakes, using the exact inputs.
"""
import argparse
import importlib.util
import json
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import platform
from statistics import median
import sys
from tempfile import TemporaryDirectory
from time import perf_counter
from zipfile import ZipFile

import numpy as np
import scipy
from scipy.optimize import minimize

ARCHIVE = Path('research/checkpoints/kelly_research_2026-10-16_v1_4_audited_update.zip')
MEMBER = 'kelly_research_v1_4/verification/parimutuel.py'
TOLERANCE = F(1, 10**8)
STAKE_GRID = 10**15


def find_archive():
    for parent in Path(__file__).resolve().parents:
        if (parent / ARCHIVE).is_file():
            return parent / ARCHIVE
    return None


def load_solver(path, temp):
    with ZipFile(path) as archive:
        data = archive.read(MEMBER)
    filename = Path(temp, 'parimutuel.py')
    filename.write_bytes(data)
    spec = importlib.util.spec_from_file_location('archived_parimutuel', filename)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module, sha256(data).hexdigest()


def fixtures():
    a = [F(2, 5), F(3, 10), F(3, 10)]
    p1 = F(1345, 1984)
    for name, p2 in [('known', F(13, 50)), ('near-entry', F(135, 496) + F(1, 10**7)),
                     ('near-exit', F(135, 496) - F(1, 10**7))]:
        yield name, [p1, p2, 1-p1-p2], a, F(4, 5), F(1)
    yield 'small-cash', [F(999, 1000), F(3, 5000), F(1, 2500)], \
        [F(1, 4), F(2, 5), F(7, 20)], F(9, 10), F(1000)
    n = 32
    yield '32-way', [F(2*i, n*(n+1)) for i in range(1, n+1)], [F(1,n)]*n, F(91,100), F(50)


def scalar_candidate(module, p, a, payout, size):
    original = module.stakes_for_mu
    calls = 0

    def counted(*args):
        nonlocal calls
        calls += 1
        return original(*args)

    module.stakes_for_mu = counted
    try:
        res = module.solve(p, a, payout, size)
    finally:
        module.stakes_for_mu = original
    return res.x, {'fixed_exposure_solves': res.outer_calls + int(res.outer_calls > 0),
                   'stake_vector_evaluations': calls}


def generic_candidate(p, a, payout, size, start, accuracy):
    # The stakes parametrization is smooth at every positive-wealth point.
    # A tangent continuation lets the line search evaluate a trial at zero wealth.
    minimum = 1e-10
    public_amount = size * a
    extended = 0

    def value_gradient(x):
        nonlocal extended
        total = x.sum()
        fractions = x / (public_amount + x)
        wealth = 1-total + payout*(size+total)*fractions
        floored = np.maximum(wealth, minimum)
        if np.any(wealth < minimum):
            extended += 1
        log_wealth = np.log(floored) + np.minimum(wealth - minimum, 0)/minimum
        marginal = p / floored
        common = marginal @ (-1 + payout*fractions)
        individual = marginal * (payout*(size+total)*public_amount/(public_amount+x)**2)
        return -(p @ log_wealth), -(common+individual)

    res = minimize(value_gradient, start, jac=True, method='SLSQP',
                   bounds=[(0., 1.)] * len(p),
                   constraints=[{'type':'ineq', 'fun': lambda x: 1.-x.sum(),
                                 'jac':lambda x: -np.ones_like(x)}],
                   options={'ftol':accuracy, 'maxiter':500})
    return res.x, {'iterations':int(res.nit),'value_gradient_calls':int(res.nfev),
                   'boundary_extension_calls':extended,'optimizer_status':str(res.message)}


def certify(module, p, a, payout, size, proposed):
    # Enforce exact feasibility before applying the independent, global certificate.
    stakes = [max(F(0), F.from_float(float(x))) for x in proposed]
    divisor = max(F(1), sum(stakes))
    stakes = [F((x / divisor * STAKE_GRID).__floor__(), STAKE_GRID) for x in stakes]
    gap = module.exact_gap(p, a, payout, size, stakes, decimal_places=40)
    return stakes, gap


def run(path):
    reports = []
    with TemporaryDirectory() as temp:
        module, digest = load_solver(path, temp)
        for name, p, a, payout, size in fixtures():
            pf, af = np.array(p, dtype=float), np.array(a, dtype=float)
            df, hf = float(payout), float(size)
            for method in ('two-scalar','SLSQP'):
                start_time = perf_counter()
                elapsed_solve = 0.
                elapsed_cert = 0.
                counts = []
                trial = np.zeros(len(p))
                # On a missed tolerance permit one generic restart at tighter accuracy.
                for accuracy in ((1e-13,1e-15) if method=='SLSQP' else (None,)):
                    started = perf_counter()
                    if method == 'two-scalar':
                        trial, metrics = scalar_candidate(module, pf, af, df, hf)
                    else:
                        trial, metrics = generic_candidate(pf, af, df, hf, trial, accuracy)
                    elapsed_solve += perf_counter()-started
                    counts.append(metrics)
                    started = perf_counter()
                    x, gap = certify(module, p, a, payout, size, trial)
                    elapsed_cert += perf_counter()-started
                    metrics['gap_upper_nats'] = float(gap)
                    if gap <= TOLERANCE:
                        break
                elapsed = perf_counter()-start_time
                reports.append({'case':name,'method':method,'categories':len(p),
                                'attempts':counts,'gap_upper_nats':float(gap),
                                'passed_1e-8':gap <= TOLERANCE,'cash':float(1-sum(x)),
                                'growth_nats_approx':module.growth(pf,af,df,hf,np.array(x,dtype=float)),
                                'stake_grid_numerators':[int(v*STAKE_GRID) for v in x],
                                'certificate_numerator_bits':gap.numerator.bit_length(),
                                'certificate_denominator_bits':gap.denominator.bit_length(),
                                'solve_ms':round(1000*elapsed_solve,3),
                                'certify_ms':round(1000*elapsed_cert,3),
                                'elapsed_ms':round(1000*elapsed,3)})
    return {'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,
            'archive_member_sha256':digest,'stake_grid':STAKE_GRID,'runs':reports}


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--archive',type=Path,default=find_archive())
    parser.add_argument('--repetitions',type=int,default=7)
    parser.add_argument('--verify',type=Path,help='recheck saved portfolios without re-solving')
    args = parser.parse_args()
    if args.archive is None:
        parser.error('supply the repository v1.4 checkpoint with --archive')
    if args.verify:
        saved = json.loads(args.verify.read_text())
        with TemporaryDirectory() as temp:
            module, digest = load_solver(args.archive, temp)
            assert digest == saved['archive_member_sha256'] and saved['stake_grid'] == STAKE_GRID
            examples = {name:(p,a,d,h) for name,p,a,d,h in fixtures()}
            seen = set()
            for row in saved['runs']:
                key = row['case'], row['method']
                assert key not in seen
                seen.add(key)
                x = [F(value, STAKE_GRID) for value in row['stake_grid_numerators']]
                gap = module.exact_gap(*examples[key[0]], x, decimal_places=40)
                assert (gap <= TOLERANCE) == row['passed_1e-8']
                assert float(gap) == row['gap_upper_nats']
            assert seen == {(case, method) for case in examples for method in ('two-scalar','SLSQP')}
        print('Verified all saved candidates against the exact inputs and archived PM13 certificate.')
    else:
        if args.repetitions < 1:
            parser.error('a positive repetition count is required')
        reports = [run(args.archive) for _ in range(args.repetitions)]
        report = reports[0]
        for index, row in enumerate(report['runs']):
            replicates = [sample['runs'][index] for sample in reports]
            if any(item['stake_grid_numerators'] != row['stake_grid_numerators'] for item in replicates):
                raise RuntimeError('candidate varied across repetitions')
            for measure in ('solve_ms','certify_ms','elapsed_ms'):
                row[measure] = median(item[measure] for item in replicates)
        report['timing_repetitions'] = args.repetitions
        print(json.dumps(report,indent=2))
