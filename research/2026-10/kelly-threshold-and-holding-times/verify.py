"""Independent finite checks for the two October 24 arguments."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import isclose, sqrt


def check_binary():
    counts = [0, 0]
    probabilities = sorted({Q(i, n) for n in range(2, 16) for i in range(1, n)})
    payoffs = sorted({Q(i, n) for n in range(1, 8) for i in range(1, 32)})
    for q, b in product(probabilities, payoffs):
        r = (q * (1 + b) - 1) / b
        if r <= 0:
            continue
        if 2 * r >= 1:
            assert q > Q(1, 2)
        else:
            x = 2 * r
            power = (1 + b*x)**q.numerator * (1-x)**(q.denominator-q.numerator)
            assert (power > 1) - (power < 1) == (2*q < 1) - (2*q > 1)
        counts[0] += 1
        for multiplier in (0, 0.1, 0.5, 0.95, 1, 2):
            price = float(b*r) * multiplier
            bf, rf = float(b), float(r)
            lo, hi = 0.0, rf
            for _ in range(53):
                mid = (lo + hi) / 2
                if bf*(rf-mid)/((1+bf*mid)*(1-mid)) > price:
                    lo = mid
                else:
                    hi = mid
            linear = bf + price*(bf-1)
            stake = 0.0
            if multiplier < 1:
                stake = 2*(bf*rf-price)/(linear+sqrt(linear**2-4*bf*price*(bf*rf-price)))
            assert isclose(stake, (lo+hi)/2, abs_tol=2e-13)
            counts[1] += 1
    return counts


def rate(types):
    gain = sum(lam*g for lam, g, h in types)
    occupation = sum(lam*h for lam, g, h in types)
    return Q(gain, 1 + occupation)


def check_slots():
    count = ties = 0
    for gains in product((-1, 0, 1, 2, 4), repeat=4):
        types = list(zip((1, 2, 3, 1), gains, (1, 3, 2, 1)))
        best = max(rate(subset) for k in range(5) for subset in combinations(types, k))
        ordered = sorted(types, key=lambda t: Q(t[1], t[2]), reverse=True)
        assert best == max(rate(ordered[:k]) for k in range(5))
        assert best == sum(lam * max(0, g-best*h) for lam, g, h in types)
        strict = [t for t in types if t[1] > best*t[2]]
        weak = [t for t in types if t[1] >= best*t[2]]
        assert rate(strict) == rate(weak) == best
        ties += len(strict) < len(weak)
        count += 1
    assert ties > 0
    return count, ties


if __name__ == "__main__":
    binary, prices = check_binary()
    slots, ties = check_slots()
    print(f"{binary} thresholds, {prices} priced stakes, {slots} single-slot models ({ties} with ties)")
