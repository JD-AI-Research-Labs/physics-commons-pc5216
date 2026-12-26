"""Small exact checks for (5), (8) and (14). No random sampling."""
from fractions import Fraction as Q
from itertools import product


def plus(state, x):
    s = list(state)
    s[x] = abs(s[x]) + 1
    return tuple(s)


def op(P, sleep):
    # A sleeper is -1. Positive entries count active particles.
    n = len(P)
    stable = list(product((0, -1), repeat=n))
    states = [x for x in product(range(-1, n+2), repeat=n)
              if max(x) > 0 and sum(map(abs, x)) <= n+1]
    ids = {x: i for i, x in enumerate(states+stable)}
    m = len(states)
    rows = []
    for i, x in enumerate(states):
        row = [Q(0)]*len(ids)
        row[i] = Q(1)
        j = next(j for j in range(n) if x[j] > 0)
        rest = list(x)
        prob = sleep if x[j] == 1 else Q(0)
        if prob:
            rest[j] = -1
            row[ids[tuple(rest)]] -= prob
        rest[j] = x[j]-1
        for k, p in enumerate(P[j]):
            row[ids[plus(rest, k)]] -= (1-prob)*p
        row[ids[tuple(rest)]] -= (1-prob)*(1-sum(P[j]))
        rows.append(row)
    for i in range(m):
        pivot = rows[i][i]
        assert pivot
        rows[i] = [v/pivot for v in rows[i]]
        for j in range(m):
            if i != j and rows[j][i]:
                rows[j] = [v-rows[j][i]*w for v, w in zip(rows[j], rows[i])]
    law = {x: [-v for v in rows[i][m:]] for i, x in enumerate(states)}
    law.update({x:[Q(x == y) for y in stable] for x in stable})
    assert all(min(p) >= 0 and sum(p) == 1 for p in law.values())
    pi = law[(1,)*n]
    for j in range(n):
        assert [sum(p*law[plus(x, j)][k] for p, x in zip(pi, stable))
                for k in range(len(pi))] == pi
    return stable, pi, law


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def check(sleep):
    # On a three-site line, holding the middle site gives this trace.
    P = [[Q(abs(i-j) == 1, 2) for j in range(3)] for i in range(3)]
    A, pi, law = op(P, sleep)
    trace = [[Q(1, 4)]*2 for _ in range(2)]
    U, nu, small = op(trace, sleep)
    for j in range(3):
        for k in (1, 2, 3):
            flux = Q(0)
            for x, p in zip(A, pi):
                if x[j] == 0 or -sum(x) < k:
                    continue
                z = list(x)
                z[j] = 0
                for l in (j-1, j+1):
                    y = plus(z, l) if 0 <= l < 3 else tuple(z)
                    flux += p*sum(v for b, v in zip(A, law[y]) if -sum(b) < k)/2
            assert flux <= sum(p for x, p in zip(A, pi) if -sum(x) == k)
    # q = (1,1) for one reward each time a trace jump uses the held site.
    q = [Q(1)]*2
    F = [-dot(x, q) for x in U]
    for r in (Q(1, 2), Q(4, 5), Q(6, 5), Q(2)):
        sign = 1 if r > 1 else -1
        Z0 = sum(v*r**(-sum(x)) for x, v in zip(U, nu))
        D = [sum(v*sign*r**(-sum(x))*(f-dot(small[plus(x, j)], F))
                 for x, v, f in zip(U, nu, F)) for j in range(2)]
        for j in range(2):
            pd = dot(trace[j], D)
            assert D[j] >= 0
            assert D[j]-pd <= abs(1-1/r)*q[j]*Z0+(1-1/r)*pd
        mean = -sum(v*x[1] for x, v in zip(A, pi))
        cov = sum(v*sign*r**(-sum(x))*(-x[1]-mean) for x, v in zip(A, pi))
        assert 0 <= cov <= r*dot([Q(1, 2)]*2, D)+abs(r-1)*Z0


if __name__ == "__main__":
    for prob in (Q(1, 5), Q(1, 2), Q(4, 5)):
        check(prob)
    print("Stationary additions on 3 lines and 3 traces")
    print("24 response inequalities, 12 covariance bounds, 27 level bounds")
