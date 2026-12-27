"""Integer matrix walks, moment cancellations and independent data checks."""

from math import comb


def walk(n, last):
    # Five times the matrix in the note.
    v = [1] + [0] * (n - 1)
    out = []
    for _ in range(4 * n + 1):
        out.append(v[0])
        u = [0] * n
        for j in range(n - 1):
            w = 4 if j == n - 2 else 5
            u[j] += v[j + 1] * w
            u[j + 1] += v[j] * w
        u[-2] += 3 * v[-2]
        u[-1] += last * v[-1]
        v = u
    return out


def add(a, b, t):
    return [
        sum(comb(k, i) * a[k - i] * b[i] * t**i for i in range(k + 1))
        for k in range(len(a))
    ]


def first(a, b):
    return next(k for k in range(2, len(a), 2) if a[k] != b[k])


def run(n):
    a, b = walk(n, 2), walk(n, -8)
    j = 2 * n - 3
    assert a[: j + 2] == b[: j + 2]
    assert a[j] == 3 * 25 ** (n - 2)
    assert a[j + 2] - b[j + 2] == 10 * 16 * 25 ** (n - 2)
    assert first(a, b) == 4 * n - 2
    pair = first(add(a, a, -1), add(b, b, -1))
    triple = first(add(add(a, a, 1), a, -2), add(add(b, b, 1), b, -2))
    assert pair == triple == 4 * n - 4
    print("Jacobi", n, "first even / pair / real triple", first(a, b), pair, triple)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for n in range(3, 22):
        run(n)
    a, b = walk(7, 2), walk(7, -7)
    assert first(a, b) == 14
    print("altered endpoint: first even difference drops to 14")
