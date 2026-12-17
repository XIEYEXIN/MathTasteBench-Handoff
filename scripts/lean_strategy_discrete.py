"""Recompute finite claims in the first 50 Lean strategy items. Standard library only.

These checks exercise the witnesses and small instances in the proofs. Passing a
bounded enumeration alone does not establish the corresponding universal claim.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, factorial, gcd, isqrt


def cycles():
    """Q04. Check the two traps and every cyclic order up to size eight."""
    def value(a):
        return sum(abs(x-y) for x, y in zip(a, a[1:]+a[:1]))

    def improving(a, rule):
        n = len(a)
        for i, j in combinations(range(n), 2):
            if rule == "exchange":
                b = list(a)
                b[i], b[j] = b[j], b[i]
                if value(b) > value(a):
                    return True
                continue
            # Cut the two edges entering positions i and j.
            x, y, u, v = a[i-1], a[i], a[j-1], a[j]
            if rule == "parallel" and (y-x)*(v-u) <= 0:
                continue
            if rule == "even" and n % 2 == 0 and (j-i) % 2:
                continue
            if abs(x-u)+abs(y-v) > abs(x-y)+abs(u-v):
                return True
        return False

    for rule, a in [("exchange", [1, 4, 6, 2, 5, 7, 3, 8]),
                    ("parallel", [1, 4, 6, 2, 7, 3, 8, 5])]:
        assert value(a) == 30 and not improving(a, rule)
    for n in range(2, 9):
        for rest in permutations(range(2, n+1)):
            a = (1,) + rest
            assert value(a) == n*n//2 or improving(a, "even")


def signed_digits():
    """Q21. Compare all three recursive algorithms with exact signed binary costs."""
    low = {}
    for digits in product((-1, 0, 1), repeat=4):
        v = sum(d << i for i, d in enumerate(digits))
        low[v] = min(low.get(v, 5), sum(map(abs, digits)))

    @lru_cache(None)
    def exact(d):
        if d < 2:
            return d
        if d % 2:
            return 1 + min(exact(d//2), exact(d//2+1))
        return exact(d//2)

    @lru_cache(None)
    def greedy(d, rule):
        if not d:
            return 0
        options = []
        for q in {d//16, (d+15)//16}:
            r = d - 16*q
            bits = [(q >> i) & 1 for i in range(4)]
            score = [bits[0], sum(a != b for a, b in zip(bits, bits[1:])), sum(bits[:3])][rule]
            options.append((low[r]+score, low[r], abs(r), q))
        _, cost, _, next_d = min(options)
        assert next_d < d
        return cost + greedy(next_d, rule)

    failures = [next((d for d in range(1, 65536) if greedy(d, i) != exact(d)), None)
                for i in range(3)]
    assert failures == [None, 38, 114]
    assert greedy(38, 1) == greedy(114, 2) == 4 and exact(38) == exact(114) == 3


def omissions():
    """Q25. Check both ties and every small family, including k=n."""
    def omit(family, x):
        return tuple(edge for edge in family if x not in edge)

    def union(family):
        return frozenset().union(*family)

    def minima(family, points):
        freq = {x: sum(x in edge for edge in family) for x in points}
        return {x for x in points if freq[x] == min(freq.values())}

    for n in range(1, 5):
        for k in range(1, n+1):
            for t in combinations(list(combinations(range(n+1), k)), comb(n, k)+1):
                u = union(t)
                for x in minima(t, u):
                    ux = union(omit(t, x))
                    assert len(ux) >= n
                    for y in minima(t, ux):
                        uy = union(omit(t, y))
                        assert len(uy) >= n and len({u, ux, uy}) == 3
    triangle = ((0, 1), (1, 2), (1, 3), (2, 3))
    sub = omit(triangle, 0)
    assert 0 in minima(triangle, union(triangle)) and 1 in minima(sub, union(sub))
    assert union(omit(triangle, 1)) == {2, 3}
    disjoint = tuple(combinations(range(4), 2)) + ((4, 5),)
    assert minima(disjoint, union(disjoint)) == {4, 5}
    assert union(omit(disjoint, 4)) == union(omit(disjoint, 5))


def sampling_and_cosets():
    """Q28 and Q31. Recompute pair probabilities and images of the fixed point."""
    girls = [set(range(10))] + [set(t) for t in combinations(range(4), 3)]
    degree = [sum(i in g for g in girls) for i in range(10)]
    prob = [sum(F(1, len(girls)*len(g)) for g in girls if i in g) for i in range(10)]
    assert sum(prob) == 1 and max(degree) < len(girls)
    pairs = {}
    for i, j in combinations(range(len(girls)), 2):
        a, b = girls[i], girls[j]
        pairs[i, j] = (sum(2*prob[k]/degree[k]**2 for k in a & b),
                       F(len(a & b), 2)*(F(1, len(a))+F(1, len(b))),
                       F(len(a & b), len(a)*len(b)))
    for r in range(3):
        best = min(v[r] for v in pairs.values())
        assert all((i == 0) == (r != 0) for (i, j), v in pairs.items() if v[r] == best)

    reps = [(1, 0, 2, 3, 4)]
    for i in (2, 3, 4):
        reps.append((i, 0, 1) + tuple(j for j in (2, 3, 4) if j != i))
    images = [{0}, {0}, {0}]
    for a, b in permutations(reps, 2):
        images[0].add(a.index(b.index(0)))
        images[1].add(a[b.index(0)])
        images[2].add(a[b[0]])
    assert images[:2] == [{0, 2}, {0}] and len(images[2]) >= 4


def pruning():
    """Q32. Simulate simultaneous removal, including both rounds of witness tests."""
    def run(s, test):
        def points(x, y):
            return x != y and (x+1) % (y+1) == 0

        while True:
            above = {w: {v for v in s if v != w and v % w == 0} for w in s}
            maximal = {w for w in s if not above[w]}
            d = {w for w in maximal if any(points(w, v) for v in maximal)}
            if not d:
                return maximal
            marked = d | {w for w in s if any(points(w, v) for v in d)}
            selected = set()
            for w in s - marked - maximal:
                minimal = {v for v in above[w] if not any(v in above[u] for u in above[w])}
                if (minimal, maximal & above[w], above[w])[test] <= marked:
                    selected.add(w)
            s = s - marked - {w for w in s if any(points(w, v) for v in selected)}

    def covers(s, result):
        return all(any(b % a == 0 or (a+1) % (b+1) == 0 for b in result) for a in s)

    for s, rule, expected in [({3, 7, 10, 21, 87, 174}, 0, {10, 174}),
                              ({9, 10, 19, 27, 28, 54, 57}, 1, {10, 27, 28})]:
        assert run(s, rule) == expected and not covers(s, expected)
        assert covers(s, run(s, 2))
    for mask in range(1, 1 << 12):
        s = {i+1 for i in range(12) if (mask >> i) & 1}
        result = run(s, 2)
        assert covers(s, result)
        assert all(b % a and (b+1) % (a+1) for a, b in combinations(sorted(result), 2))


def division_and_thresholds():
    """Q33 and Q34. Check the division walk and enumerate chain representatives."""
    y = 1
    walk = []
    while True:
        peak = y + 13
        z = peak
        while z % 2 == 0:
            z //= 2
        walk.append((y, peak, z))
        if z == 1:
            break
        y = z
        assert len(walk) < 13
    assert [max(walk, key=f)[1] for f in (lambda t: F(t[1], t[0]), lambda t: -t[2],
                                          lambda t: t[1]-t[2])] == [14, 16, 24]

    def reps(a, b):
        thresholds = [3, 9]
        while thresholds[-1] < 6798:
            thresholds.append(a*thresholds[-1] + b*thresholds[-2])
        return {u: u << sum(t*u <= 6798 for t in thresholds) for u in range(1, 6799, 2)}

    good = reps(2, 1)
    chosen = set(good.values())
    assert len(chosen) == 3399 and max(chosen) <= 6798
    assert not any(m in chosen for w in chosen for m in range(2*w, 6799, w))
    assert sum(w > 3399 for w in chosen) == 1982
    assert good[431] <= 3399 < reps(1, 2)[431]
    bad = reps(4, -2)
    assert bad[723] == 3*bad[241]


def pair_statistics():
    """Q38. Derive the five rows and verify both linear relaxation witnesses."""
    def falling(n, r):
        return factorial(n)//factorial(n-r) if n >= r else 0

    def row(r, t):
        coeffs = []
        for j in range(6):
            v = sum((-1)**s*comb(r, s)*falling(j, s)**2*falling(5-j-t, r-s)*falling(5-j, r-s)
                    for s in range(r+1))
            coeffs.append(falling(5-j, t)*v)
        return tuple(v//gcd(*coeffs) for v in coeffs)

    assert row(3, 0) == (25, 1, -2, 2, -1, -25)
    assert row(4, 1) == (50, -8, 3, -2, 2, 0)
    assert row(3, 1) == (100, -4, -3, 5, -8, 0)
    assert row(2, 3) == (100, -8, 1, 0, 0, 0)
    assert row(4, 0) == (50, -6, 1, 1, -6, 50)
    assert tuple(5*a+4*b for a, b in zip(row(3, 0), row(4, 1))) == (325, -27, 2, 2, 3, -125)
    assert F(325 + 2*99 + 25, 29) <= 20
    for test, x in [((3, 1), (1, 25, 0, 50, 0, 1)), ((2, 3), (1, 22, 76, 0, 0, 1))]:
        assert sum(x) <= 100 and x[1] > 20 and all(0 <= v <= comb(5, j)**2 for j, v in enumerate(x))
        for r in (row(*test), row(4, 0)):
            assert sum(a*b for a, b in zip(x, r)) >= 0


def carries():
    """Q42. Check all delayed transitions and the two nonzero cycles."""
    for e, expected in [(0, [0, 0, 2, 1, 1, 1]), (1, [3, 3, 3, 5, 4, 4])]:
        for q in range(6):
            possible = [(q+s+11*e)//4 for s in (-1, 0, 1, 6) if (q+s+11*e) % 4 == 0]
            assert possible == [expected[q]]
    for b, path in [(17*4**3+6, [74, 292, 73, 18, 278, 343, 86, 295]),
                    (19*4**4+6, [82, 1238, 1527, 382, 1313, 328])]:
        for m, n in zip(path, path[1:]+path[:1]):
            assert 4*n-m in (-1, 0, 1, b)


def rectangles():
    """Q45 and Q46. Verify cross-squares and exact rescaled shelf counterexamples."""
    for a, c, b, d in [(399, 483, 1, 440), (3, 5, 16, 1008)]:
        assert all(isqrt(x*y+1)**2 == x*y+1 for x in (a, c) for y in (b, d))
        assert c*d > 9*a*b
    assert 483+440 < 3*(399+1)
    assert 5*1008*19 < 2*3*16*1013
    for sign, widths, constant in [(1, [1, 98, 100]*2, 49), (-1, ([1]*99+[100])*2 + [1]*99, 99)]:
        pairs = [(F(w, 100), F(constant, 100)*(1+F(w, 100))**sign) for w in widths]
        area = sum(w*h for w, h in pairs)
        assert area > 3
        pairs = [(w, 3*h/area) for w, h in pairs]
        assert sum(w*h for w, h in pairs) == 3 and all(0 < h <= 1 for w, h in pairs)
        assert len({h/(1+w)**sign for w, h in pairs}) == 1
        width, height, strips = 0, 1, []
        for w, h in pairs:
            width += w
            height = min(height, h)
            if width >= 1:
                strips.append(height)
                width, height = 0, 1
        assert len(strips) == 2 and sum(strips) < 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable assertions")
    cycles()
    signed_digits()
    omissions()
    sampling_and_cosets()
    pruning()
    division_and_thresholds()
    pair_statistics()
    carries()
    rectangles()
    print("Finite checks passed for Q04, Q21, Q25, Q28, Q31-Q34, Q38, Q42, Q45 and Q46.")
