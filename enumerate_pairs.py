"""Small exhaustive check of exact equal-power pairs, not a general bound."""

from collections import defaultdict, Counter
from itertools import combinations, product
from math import gcd
from fractions import Fraction


def invariants(pos, w):
    m = sum(w)
    c = sum(a * b for a, b in zip(pos, w))
    return tuple(
        Fraction(sum(a * (m * p - c) ** j for p, a in zip(pos, w)), m ** (j + 1))
        for j in range(3, 12, 2)
    )


def scan():
    tally = Counter()
    total = 0
    for length in range(2, 10):
        seen = defaultdict(list)
        for n in range(3, min(length + 1, 6) + 1):
            for points in combinations(range(1, length), n - 2):
                pos = (0, *points, length)
                for w in product(range(1, 5), repeat=n):
                    if gcd(*w) != 1:
                        continue
                    direct = tuple(zip(pos, w))
                    rev = tuple((length - i, v) for i, v in reversed(direct))
                    if direct > rev:
                        continue
                    distances = [0] * (length + 1)
                    for i, a in direct:
                        for j, b in direct:
                            if i >= j:
                                distances[i - j] += a * b
                    g = gcd(*distances)
                    seen[tuple(i // g for i in distances)].append(direct)
                    total += 1
        for group in seen.values():
            if len(group) < 2:
                continue
            odd = [(len(d), invariants(*zip(*d))) for d in group]
            for (l1, a), (l2, b) in combinations(odd, 2):
                n = max(l1, l2)
                p, q = [
                    next(2 * j + 3 for j, (x, y) in enumerate(zip(a, b)) if x != s * y)
                    for s in (1, -1)
                ]
                tally[n, p + q] += 1
    print("primitive images up to reflection", total)
    print("equal-power pairs by source count and order", sorted(tally.items()))
    print("pairs", sum(tally.values()))
    return tally


if __name__ == "__main__":
    scan()
