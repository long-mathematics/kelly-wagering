"""Outward rational interval certificate for the Q1 balanced three-event sweep."""
from fractions import Fraction as F
from itertools import product
from math import ceil, floor


class Interval:
    """Round each result outward to a common dyadic grid."""
    scale = 2**66

    def __init__(self, low, high=None):
        if isinstance(low, Interval):
            self.low, self.high = low.low, low.high
        else:
            if high is None:
                high = low
            self.low = F(floor(F(low)*self.scale), self.scale)
            self.high = F(ceil(F(high)*self.scale), self.scale)

    def __add__(self, other):
        other = Interval(other)
        return Interval(self.low+other.low, self.high+other.high)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.high, -self.low)

    def __sub__(self, other):
        return self + (-Interval(other))

    def __rsub__(self, other):
        return Interval(other) - self

    def __mul__(self, other):
        other = Interval(other)
        candidates = [a*b for a in (self.low,self.high) for b in (other.low,other.high)]
        return Interval(min(candidates),max(candidates))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = Interval(other)
        assert other.low > 0
        return self*Interval(1/other.high,1/other.low)

    def __rtruediv__(self, other):
        return Interval(other)/self


def scalar_root(r, weights, background):
    # The root decreases in each background coordinate. Bound it using opposite endpoints.
    def bisect(values):
        lo, hi = r*weights[0]/2, r
        for _ in range(72):
            mid = (lo+hi)/2
            if sum(p/(mid+y) for p,y in zip(weights,values)) > 1/r:
                lo = mid
            else:
                hi = mid
        return lo,hi
    low,_ = bisect([y.high for y in background])
    _,high = bisect([y.low for y in background])
    return Interval(low,high)


def sweep_certificate():
    p,q = F(3,4),F(1,8)
    bits = tuple(product((0,1),repeat=2))
    weights = [p**sum(b)*(1-p)**(2-sum(b)) for b in bits]
    g = [Interval(F(1,32)),Interval(6),Interval(F(1,32))]
    jac = [[Interval(int(i==j)) for j in range(3)] for i in range(3)]
    for block in range(3):
        other = [k for k in range(3) if k != block]
        background = [sum(v*g[k] for v,k in zip(b,other)) for b in bits]
        dy = [[sum(v*jac[k][j] for v,k in zip(b,other)) for j in range(3)] for b in bits]
        roots, derivs = [], []
        for r in ((1-p)/(1-q), p/q):
            root = scalar_root(r, weights, background)
            roots.append(root)
            tilted = [w/((root+y)*(root+y)) for w,y in zip(weights,background)]
            derivs.append([-sum(w*row[j] for w,row in zip(tilted,dy))/sum(tilted)
                           for j in range(3)])
        g[block] = roots[1]-roots[0]
        jac[block] = [derivs[1][j]-derivs[0][j] for j in range(3)]
        cost = roots[0]+q*sum(g)
        dcost = [derivs[0][j]+q*sum(row[j] for row in jac) for j in range(3)]
        g = [a/cost for a in g]
        jac = [[(v-a*dc)/cost for v,dc in zip(row,dcost)] for a,row in zip(g,jac)]

    assert all(row[0].low == row[0].high == 0 for row in jac)
    determinant = (1+jac[1][1])*(1+jac[2][2])-jac[1][2]*jac[2][1]
    assert -F(44,100) < determinant.low <= determinant.high < -F(43,100)
    print("Q1 exact interval: -0.44 < det(I + sweep derivative) < -0.43")


if __name__ == "__main__":
    sweep_certificate()
