"""Small exact-rational oracle for a prospective one-pass error bound.

This is finite algebra, not a floating-point enclosure or material calculation.
"""
from fractions import Fraction as F


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def transpose(a):
    return list(map(list, zip(*a)))


def add(a, b):
    return [[x+y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def scale(a, value):
    return [[x*value for x in row] for row in a]


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def diagonal(values):
    return [[x if i == j else F(0) for j in range(len(values))]
            for i, x in enumerate(values)]


def inverse(a):
    n = len(a)
    rows = [list(row)+unit for row, unit in zip(a, eye(n))]
    for j in range(n):
        pivot = next(i for i in range(j, n) if rows[i][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        divisor = rows[j][j]
        rows[j] = [x/divisor for x in rows[j]]
        for i in range(n):
            if i != j:
                factor = rows[i][j]
                rows[i] = [x-factor*y for x, y in zip(rows[i], rows[j])]
    return [row[n:] for row in rows]


def squared_frobenius(a):
    return sum(x*x for row in a for x in row)


def projected_squared_frobenius(a, u, low, weights):
    """|| (A+U L) diag(weights) ||F^2 from two projections and a Gram matrix."""
    g = mm(transpose(u), a)
    gram = mm(transpose(u), u)
    raw = sum((x*weights[j])**2 for row in a for j, x in enumerate(row))
    cross = 2*sum(weights[j]**2*low[k][j]*g[k][j]
                  for k in range(len(low)) for j in range(len(weights)))
    low_squared = sum(weights[j]**2*low[k][j]*gram[k][l]*low[l][j]
                      for j in range(len(weights))
                      for k in range(len(low)) for l in range(len(low)))
    return raw, cross, low_squared


def fixture(imperfect=False):
    """Nonsymmetric 3+4 state example; arbitrary U and C, no U=AQ premise."""
    left, right, rank = 3, 4, 2
    n = left+right
    a = [[F((i+2)*(j+3) % 13-6, 37)
          if (i < left) != (j < left) else F(0)
          for j in range(n)] for i in range(n)]
    u = [[F((i+1)*(k+2) % 9-4, 17) for k in range(rank)] for i in range(n)]
    c = [[F((k+3)*(j+1) % 11-5, 19) for j in range(n)] for k in range(rank)]
    d = [F(i+2, i+5) for i in range(n)]
    e = mm(add(a, mm(u, c)), diagonal(d))
    t = eye(n)
    v = [[F(0) for _ in range(rank)] for _ in range(n)]
    base = [[F(0) for _ in range(n)] for _ in range(n)]
    records = []
    for start, stop, other_start, other_stop in ((0, left, left, n), (left, n, 0, left)):
        us = u[start:stop]
        cs = [row[start:stop] for row in c]
        ct = [row[other_start:other_stop] for row in c]
        ast = [row[other_start:other_stop] for row in a[start:stop]]
        ds, dt = d[start:stop], d[other_start:other_stop]
        m = add(eye(rank), scale(mm(mm(cs, diagonal(ds)), us), -1))
        w = inverse(m)
        if imperfect:
            w[0][1] += F(1, 1000)
            w[1][0] -= F(1, 1700)
        residual = add(eye(rank), scale(mm(w, m), -1))
        vs = mm(us, residual)
        ts = add(eye(stop-start), mm(mm(us, w), mm(cs, diagonal(ds))))
        h = mm(mm(cs, diagonal(ds)), ast)
        low = mm(w, add(h, ct))
        cross_block = mm(add(ast, mm(us, low)), diagonal(dt))
        terms = projected_squared_frobenius(ast, us, low, dt)
        assert sum(terms) == squared_frobenius(cross_block)
        for i in range(stop-start):
            t[start+i][start:stop] = ts[i]
            v[start+i] = vs[i]
            base[start+i][other_start:other_stop] = cross_block[i]
        records.append(dict(raw=terms[0], cross=terms[1], low=terms[2],
                            squared_norm=sum(terms), inverse_residual=residual))
    direct = add(eye(n), scale(mm(t, add(eye(n), scale(e, -1))), -1))
    correction = mm(mm(v, c), diagonal(d))
    reconstructed = add(base, correction)
    assert direct == reconstructed
    return dict(direct=direct, base=base, correction=correction, records=records,
                left=left, right=right, rank=rank)
