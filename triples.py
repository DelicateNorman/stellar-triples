"""Rational checker for power-identical stellar images and delayed triple signals.

JSON input: two arrays "a", "b" of [location, brightness] rational strings.
No floats. Finite examples test one-scale lower bounds, not the uniform theorem.
"""

import json
import sys
from collections import defaultdict
from fractions import Fraction as F
from math import prod, comb


def cleaned(d):
    return {x: w for x, w in d.items() if w}


def convolve(a, b):
    out = defaultdict(F)
    for x, r in a.items():
        for y, s in b.items():
            out[x + y] += r * s
    return cleaned(out)


def flip(a):
    return {-x: w for x, w in a.items()}


def m(a, j):
    return sum(w * x**j for x, w in a.items())


def w1(a, b):
    delta = F(0)
    total = F(0)
    grid = sorted(set(a) | set(b))
    for i, x in enumerate(grid[:-1]):
        delta += a.get(x, 0) - b.get(x, 0)
        total += abs(delta) * (grid[i + 1] - x)
    return total


def triangle(a, jmax):
    # Project the triple distribution onto the direction (1,1,-2).
    d = convolve(convolve(a, a), {-2 * x: w for x, w in a.items()})
    return {k: m(d, k) for k in range(2, jmax + 1, 2)}


def normalize(a, b):
    r = max(abs(x) for x in set(a) | set(b))
    return [{x / r: w for x, w in d.items()} for d in (a, b)]


def factor(r):
    x = [F(i) - F(r - 1, 2) - F(1, 6) for i in range(r)]
    c = {u: 1 / (u * prod(u * u - v * v for v in x if v != u)) for u in x}
    a = {u: w / sum(c.values()) for u, w in c.items()}
    assert min(a.values()) > 0 and not any(m(a, j) for j in range(1, 2 * r - 1, 2))
    assert m(a, 2 * r - 1)
    return a


def certify(a, b, at_least=0):
    n = max(len(a), len(b))
    for d in (a, b):
        assert d and min(d.values()) > 0 and max(map(abs, d)) <= 1, (
            "bad support or brightness"
        )
        assert m(d, 0) == 1 and m(d, 1) == 0, "mass or centroid"
    assert convolve(a, flip(a)) == convolve(b, flip(b)), "unequal pair data"
    dist = min(w1(a, b), w1(a, flip(b)))
    assert dist > 0, "only a trivial ambiguity"
    p, q = [
        next(j for j in range(3, 2 * n, 2) if m(a, j) != m(d, j)) for d in (b, flip(b))
    ]
    j = p + q
    v, t = triangle(a, j), triangle(b, j)
    assert all(v[k] == t[k] for k in v if k < j)
    # Difference in raw moments, so no factorial or i^j on the left.
    expected = (
        F(comb(j, p), 2)
        * (2 - 2**p)
        * (2 - 2**q)
        * (m(a, p) - m(b, p))
        * (m(a, q) + m(b, q))
    )
    assert v[j] - t[j] == expected and expected, "wrong closure order"
    assert j >= at_least, "order too low"
    print(
        "sources", len(a), len(b), "orders", p, q, "first triple", j, "distance", dist
    )
    return j


def load_case(path):
    case = json.load(open(path))
    out = []
    for k in ("a", "b"):
        d = {}
        for x, w in case[k]:
            assert isinstance(x, str) and isinstance(w, str)
            assert F(x) not in d, "combine duplicate positions"
            d[F(x)] = F(w)
        out.append(d)
    return out


def test():
    for n in range(3, 13):
        u, v = factor(n - 1), factor(2)
        a, b = normalize(convolve(u, v), convolve(u, flip(v)))
        assert len(a) == len(b) == n and certify(a, b) == 2 * n
    print("all positive-grid examples passed")
    z = convolve(factor(2), factor(2))
    x, y = normalize(z, convolve(factor(2), flip(factor(2))))
    for lhs, rhs, order, reason in [
        (x, flip(x), 1, "only a trivial ambiguity"),
        (x, {k / 2: w for k, w in y.items()}, 1, "unequal pair data"),
        (x, y, 7, "order too low"),
    ]:
        try:
            certify(lhs, rhs, order)
        except AssertionError as e:
            assert str(e) == reason
            print("rejected:", reason)
        else:
            raise AssertionError("negative control accepted")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    if len(sys.argv) == 1:
        test()
    else:
        certify(
            *load_case(sys.argv[1]),
            at_least=int(sys.argv[2]) if len(sys.argv) > 2 else 0,
        )
