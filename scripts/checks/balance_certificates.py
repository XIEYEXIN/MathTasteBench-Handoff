"""Finite checks for the fourth edition.

Each section recomputes the mathematics for one set of decisions. General
proofs and limitations of finite checks are in the corresponding warrants.
Question fingerprints bind constants, actions and proof texts to these tests.
"""

from collections import Counter


def verify(items, assignment):
    if not __debug__:
        raise RuntimeError("Certificate verification needs Python assertions enabled")
    counts = Counter()
    for q in items:
        unit = assignment[q["id"]]["unit"]
        if CHECKS[unit](q) is False:
            raise ValueError("Rejected certificate for " + q["id"])
        counts[unit] += 1
    print("Verified mathematical certificates:", sum(counts.values()), dict(counts))
    return counts


def _ap1():
    """Small independent dynamic programs for AoPS transfers."""
    from itertools import combinations as choose, product
    from functools import lru_cache
    from fractions import Fraction as F
    from math import gcd
    from collections import Counter

    def firing(c):
        n = len(c)

        def play(t, a):
            z = list(t)
            for i in a:
                z[i] -= 2
                z[(i - 1) % n] += 1
                z[(i + 1) % n] += 1
            return tuple(z)

        def actions(t):
            s = [i for i, x in enumerate(t) if x >= 2]
            for i in s:
                yield (i,)
            for a, b in choose(s, 2):
                if 1 < b - a < n - 1:
                    yield (a, b)

        @lru_cache(None)
        def length(t):
            return min((1 + length(play(t, a)) for a in actions(t)), default=0)

        return {
            a: (length(play(c, a)) + 1, tuple(sorted(play(c, a))), len(list(actions(play(c, a)))))
            for a in actions(c)
            if len(a) == 2
        }

    def sums(n, base, horizon):
        @lru_cache(None)
        def legal(s):
            vals = {a + b for a, b in choose(s, 2)}
            return tuple(i for i in range(1, n + 1) if i not in s and not any(i + j in vals for j in s))

        @lru_cache(None)
        def win(s, removed, k):
            if not k:
                return True
            nxt = set(legal(s)) - set(removed)
            if len(nxt) < 2:
                return False
            return all(
                any(
                    win(tuple(sorted(s + (i,))), tuple(sorted(removed + (ban,))), k - 1)
                    for i in sorted(nxt - {ban})
                )
                for ban in sorted(nxt)
            )

        out = {}
        for i in legal(base):
            s = tuple(sorted(base + (i,)))
            opts = legal(s)
            out[i] = (
                win(s, (), horizon),
                len(opts),
                sum(len(legal(tuple(sorted(s + (x,))))) for x in opts) // 2,
            )
        return out

    def schedule(n, divs=(2, 3), given=()):
        nodes = {}

        def add(v):
            if v < 2 or v in nodes:
                return
            nodes[v] = {v // d for d in divs if v // d >= 2}
            for w in nodes[v]:
                add(w)

        add(n)

        def ready(s):
            return [w for w, children in nodes.items() if w not in s and children <= s]

        def live(s):
            return len(
                s.intersection(set().union(*(deps for x, deps in nodes.items() if x not in s)) | {n})
            )

        @lru_cache(None)
        def cost(s):
            return max(live(s), min((cost(s | {w}) for w in ready(s)), default=0))

        start = frozenset(given)
        assert all(nodes[v] <= start for v in start)
        return {
            w: (cost(start | {w}), live(start | {w}), len(ready(start | {w}))) for w in ready(start)
        }, nodes

    def triple(N, k, init=()):
        start = frozenset(range(1, N + 1)) - set(init)

        def moves(s):
            if len(s) < 4:
                return
            a = min(s)
            for b, c in choose(sorted(s)[1:k], 2):
                d = a + b + c
                if d in s:
                    yield (a, b, c, d)

        @lru_cache(None)
        def score(s):
            return max((1 + score(s.difference(m)) for m in moves(s)), default=0)

        return {
            a: (score(start.difference(a)) + 1, len(list(moves(start.difference(a))))) for a in moves(start)
        }

    def cubegame(n, targets, k):
        cubes = frozenset(i**3 for i in range(-n, n + 1))

        @lru_cache(None)
        def residual(s, k):
            if not k:
                return frozenset({0})
            return frozenset(sum(x) for x in choose(s, k))

        d = {}
        for t in range(-n, n + 1):
            pool = cubes - {t**3}
            branches = [residual(pool - {b}, k) for b in sorted(pool)]
            d[t] = tuple(sum(y - t**3 not in sol for sol in branches) for y in targets)
        return d

    def descend(S):
        def line(p, q):
            a, b = p[1] - q[1], q[0] - p[0]
            c = -(a * p[0] + b * p[1])
            g = gcd(a, b)
            if a < 0 or (not a and b < 0):
                g = -g
            return (a // g, b // g, c // g)

        def sq(p, l):
            a, b, c = l
            return F((a * p[0] + b * p[1] + c) ** 2, a * a + b * b)

        lines = {line(p, q) for p, q in choose(S, 2)}
        by = {l: tuple(q for q in S if not sq(q, l)) for l in lines}

        @lru_cache(None)
        def cost(p, l):
            if len(by[l]) == 2:
                return 0
            return 1 + max(
                min(
                    cost(q, line(p, r))
                    for q, r in product(sub, repeat=2)
                    if q != r and sq(q, line(p, r)) < sq(p, l)
                )
                for sub in choose(by[l], 3)
            )

        return {
            (p, l): (cost(p, l), len(by[l]), sq(p, l))
            for l in lines
            if len(by[l]) >= 3
            for p in S
            if sq(p, l)
        }

    def digit_tests(n, steps, mods):
        bins = {}
        for a in range(1, n + 1):
            v = a
            for _ in range(steps):
                v += sum(map(int, str(v)))
            bins.setdefault(v, []).append(a)

        def tests(xs):
            def split(s, b):
                t = tuple(x for x in s if (x % b) % 2 == 0)
                return t, tuple(x for x in s if x not in t)

            @lru_cache(None)
            def cost(s):
                if len(s) < 2:
                    return 0
                return 1 + min(
                    (max(map(cost, g)) for b in mods for g in [split(s, b)] if all(g)), default=100
                )

            return {
                b: (1 + max(map(cost, g)), min(map(len, g)))
                for b in mods
                for g in [split(tuple(xs), b)]
                if all(g)
            }

        return bins, tests

    def chase(a, bag):
        @lru_cache(None)
        def best(x, s, mine):
            if not s:
                return x
            return (min if mine else max)(best(x * k if x < k else x / k, s - {k}, not mine) for k in s)

        return {k: best(a * k if a < k else a / k, frozenset(bag) - {k}, False) for k in bag}

    def verify(q):
        tag = q["id"].split("-", 1)[-1]
        if tag == "parallel-firings":
            d = firing((1, 0, 1, 1, 1, 0, 2, 2, 1, 0, 0, 0, 2, 1, 2))
            a = [(7, 12), (6, 14), (12, 14)]
            assert (
                [d[i][0] for i in a] == [13, 14, 14] and len({d[i][1:] for i in a}) == 1 and d[a[0]][2] == 9
            )
            best = "Fire seats 7 and 12 together."
        elif tag == "distinct-sum-extension":
            d = sums(16, (1, 15), 3)
            assert [d[i] for i in (4, 6, 10)] == [(True, 12, 43), (False, 12, 43), (False, 12, 43)]
            best = "Commit to 4 as the third member."
        elif tag == "four-at-a-time":
            d = triple(31, 8)
            assert [d[1, i, 9 - i, 10] for i in (2, 3, 4)] == [(5, 21), (4, 21), (4, 21)]
            best = "Start with 1, 2, 7 and remove their sum."
        elif tag == "floor-recurrence-space":
            d, _ = schedule(369, (4, 5, 7, 8))
            assert [d[i] for i in (5, 6, 7)] == [(8, 1, 5), (9, 1, 5), (9, 1, 5)]
            best = "Evaluate the value at index 5 first."
        elif tag == "five-cube-reserve":
            d = cubegame(7, (1, 28, 90), 4)
            assert [d[x] for x in (-6, -5, -4)] == [(0, 0, 0), (0, 0, 1), (1, 0, 0)]
            best = "Enter (−6)³ first."
        elif tag == "ordinary-line-descent":
            pts = tuple(
                (i, j) for i, a in enumerate(("0134", "0134", "123", "04", "1234")) for j in map(int, a)
            )
            d = descend(pts)
            assert [d[(2, 2), l] for l in ((1, 0, -1), (0, 1, -3), (0, 1, -1))] == [
                (2, 4, 1),
                (4, 4, 1),
                (4, 4, 1),
            ]
            best = "Begin with the line x=1."
        elif tag == "digit-preimage-tree":
            bins, tests = digit_tests(2700, 55, (3, 15, 17, 19, 21, 29, 37))
            xs = bins[2428]
            assert xs == list(range(1592, 1674, 9))
            d = tests(xs)
            assert [d[i] for i in (15, 17, 19)] == [(4, 4), (5, 4), (5, 4)]
            best = "Ask for the parity with b=15."
        elif tag == "reciprocal-threshold":
            d = chase(F(9), range(3, 10))
            assert [d[x] for x in (5, 4, 6)] == [F(63, 20), F(315, 64), F(315, 64)]
            best = "Use the factor 5 now."
        else:
            raise ValueError(tag)
        assert q["options"][q["gold"]] == best

    return verify


def _ar1():
    """Finite checks for structural choices, with general algebra in each warrant."""
    from itertools import product
    from fractions import Fraction as F

    def verify(q):
        tag = q["id"].split("-", 1)[-1]
        if tag == "sphere-faces":
            d = lambda x, y: sum(a * b for a, b in zip(x, y))
            axes = ((1, 5, 3), (4, 2, 3), (3, 4, 1))
            residual = []
            for i in range(3):
                x, y, z = axes[i:] + axes[:i]
                residual.append(d(x, y) * d(z, z) - d(x, z) * d(y, z))
            assert residual == [0, 207, 225]
            best = "Vary the centers on u and v, fixing w."
        elif tag == "recurrence-cone":

            def disc(n, x, y, z):
                return [
                    (z - a * y - b * x) ** 2 - 4 * a * b * x * y
                    for a, b in ((n**4, (n + 1) ** 2), ((n + 1) ** 2, n**4), (n**2, n**2 * (n + 1) ** 2))
                ]

            assert disc(1, 1, 1, 9) == [0, 0, 0] and disc(2, 1, 9, 225) == [0, 11200, 18225]
            # After clearing n^4 the identity has degree <= 18 in n and <=2 in x,y,z.
            for n, x, y, z in product(range(1, 21), range(3), range(3), range(3)):
                p = n * n * (n + 1) ** 2 + n + 2
                t = F((n + 1) ** 2 * p * z - (n + 2) * (n + 1) ** 4 * x, n * n) + (n + 2) * p * y
                assert disc(n + 1, y, z, t)[0] == F((n + 1) ** 2 * (n + 2), n**2) ** 2 * disc(n, x, y, z)[0]
            best = "Use aₙ=n⁴ and bₙ=(n+1)²."
        elif tag == "cyclic-charge":
            rs = (7, 16, 31)
            assert all(pow(t, 12, 45) == 1 and (2 * t + pow(t, 10, 45) - 3) % 45 == 0 for t in rs)
            assert [(sum(t**i for i in range(12)) + t**6 - 13) % 45 for t in rs] == [36, 0, 0]
            best = "Track F(7) modulo 45."
        elif tag == "coupled-directions":
            phases = {
                ((9 * j - 14 * k) % 126, (-9 * j - 14 * k) % 126) for j, k in product(range(14), range(9))
            }
            assert [r for r in (55, 71, 125) if phases == {(i, i * r % 126) for i in range(126)}] == [55]
            best = "Use the exponent pair (u,55u) modulo 126."
        else:
            raise ValueError(tag)
        assert best == q["options"][q["gold"]]

    return verify


def _hp1():
    """Exact certificates for the HLE/Prim decision problems in hp1."""
    from collections import Counter
    from functools import lru_cache
    from itertools import combinations, permutations, product
    import re

    def _check(ok, detail):
        if not ok:
            raise ValueError("Invalid HLE decision or certificate: " + str(detail))

    def _equal(x, y):
        _check(x == y, (x, y))

    def _moves(s):
        # (label, successor) for each possible maximal pour.
        cap = (27, 7, 10, 12)
        for i, j in permutations(range(4), 2):
            n = min(s[i], cap[j] - s[j])
            if j and n:
                v = list(s)
                v[i] -= n
                v[j] += n
                if v[0] >= 9:
                    yield "XABC"[i] + "XABC"[j], tuple(v)

    def _distances(start, neighbors):
        queue, d = [start], {start: 0}
        for v in queue:
            for w in neighbors(v):
                if w not in d:
                    queue.append(w)
                    d[w] = d[v] + 1
        return d

    def _valve():
        # Independent forward searches from each possible pre-ban state.
        root = (27, 0, 0, 0)
        goal = (9, 0, 9, 9)
        ban = "XA XB XC AB AC BA BC CA CB".split()

        @lru_cache(None)
        def dist(s, b):
            return _distances(s, lambda v: (x for m, x in _moves(v) if m != b)).get(goal, float("inf"))

        def worst(s, n):
            if n == 0:
                return max(dist(s, b) for b in ban)
            return min((worst(x, n - 1) for _, x in _moves(s)), default=float("inf"))

        first = dict(_moves(root))
        _equal([dist(first["X" + v], "") for v in "ABC"], [12] * 3)
        x = root
        for a in ["XB", "BA", "AC"]:
            x = dict(_moves(x))[a]
        _equal(x, (17, 0, 3, 7))
        _equal([dist(x, b) for b in ban], [10, 10, 12, 10, 13, 13, 10, 10, 13])
        scores = [worst(first["X" + v], 2) for v in "ABC"]
        _equal(scores, [14, 13, 14])
        return {f"Pour X into {v}.": s + 3 <= 16 for v, s in zip("ABC", scores)}

    def _discard():
        def play(w):
            prefixes = [w[:j] for j in range(8)]
            _equal([i for i in range(1, 7) if w.endswith(w[:i])], [1])
            _equal(1 + sum(x != y for x, y in zip(w, w[1:])), 5)

            @lru_cache(None)
            def value(t, p, free):
                if p == w:
                    return 6**t
                if not t:
                    return 0
                total = 0
                for roll in "123456":
                    nxt = max((a for a in prefixes if (p + roll).endswith(a)), key=len)
                    keep = value(t - 1, nxt, free)
                    total += max(keep, value(t - 1, p, False)) if free else keep
                return total

            _equal(value(12, "", False), 46656)
            return value(12, "", True)

        words = ["2322332", "2323322", "2332232"]
        scores = list(map(play, words))
        _equal(scores, [213602, 214017, 213308])
        return {f"Use {w}.": v == max(scores) for w, v in zip(words, scores)}

    def _matching():
        edges = "01 06 07 08 09 12 13 14 15 16 17 19 23 25 38 48 49 57 58 78".split()
        N = [set() for _ in range(10)]
        for edge in edges:
            a, b = map(int, edge)
            N[a].add(b)
            N[b].add(a)

        @lru_cache(None)
        def best(S, k):
            S = frozenset(i for i in S if N[i] & S)
            return 0 if k <= 1 or len(S) < 2 * k else 1 + min(sum(branch(S, k, i)) for i in S)

        def branch(S, k, i):
            return [best(S - {i}, k)] + [best(S - {i, j}, k - 1) for j in sorted(S & N[i])]

        S = frozenset(range(10))
        res = {}
        for i, values in [(3, [20, 7, 12, 9]), (4, [20, 6, 9, 14]), (9, [20, 9, 7, 14])]:
            _equal(sorted(len(N[j]) for j in N[i]), [3, 5, 8])
            costs = branch(S, 4, i)
            _equal(costs, values)
            res[f"Pivot at {i}."] = 1 + sum(costs) <= 49
        return res

    def _guards():
        E = [frozenset(map(int, t)) for t in "068 024 028 237 457 156 238 168 128 146 347".split()]
        verts = frozenset(range(9))
        G = frozenset(pair for e in E for pair in combinations(sorted(e), 2))

        @lru_cache(None)
        def cover(S):
            for k in range(1, len(E) + 1):
                if any(S <= frozenset().union(*es) for es in combinations(E, k)):
                    return k
            raise ValueError("Uncovered bag")

        def step(S, H, v):
            nei = frozenset().union(*(e for e in H if v in e)) - {v}
            new = frozenset(combinations(sorted(nei), 2))
            graph = frozenset(e for e in H | new if v not in e)
            return (S - {v}, graph), cover(nei | {v}), (len(nei), len(new - H))

        @lru_cache(None)
        def best(S, H):
            return min((at(S, H, v) for v in S), default=0)

        def at(S, H, v):
            state, k, _ = step(S, H, v)
            return max(k, best(*state))

        out = {}
        for v in [0, 3, 7]:
            (S, H), k, local = step(verts, G, v)
            _equal((sum(v in e for e in E), k, local), (3, 2, (4, 2)))
            after = {u: max(k, at(S, H, u)) for u in S}
            _equal({u for u in S if after[u] == 2}, {5, 8} if v == 0 else set())
            _equal(set(after.values()), {2, 3} if v == 0 else {3})
            out[f"Eliminate {v}."] = min(after.values()) <= 2

        S, H = verts, G
        for v, c in zip([0, 5, 7, 1, 2, 8, 3, 4, 6], [2, 2, 2, 2, 2, 2, 2, 1, 1]):
            _check(v in S, v)
            (S, H), k, _ = step(S, H, v)
            _equal(k, c)
        return out

    def _units():
        left = "02 10 00 12 04 33 21 20".split()
        A = frozenset("31 14 24".split())
        H = frozenset("13 01 34 32 03".split())
        board = {a + b for a in "0123" for b in "01234"}
        _equal(len(board - set(left) - A - H), 4)

        def compatible(i, x):
            return all(a != b for a, b in zip(left[i], x))

        @lru_cache(None)
        def advance(i, available, future):
            # Offline choices know the remaining order.
            if i == len(left):
                return True
            return any(
                advance(i + 1, (available - {x}) | frozenset(future[:1]), future[1:])
                for x in available
                if compatible(i, x)
            )

        @lru_cache(None)
        def online(i, available, hidden):
            if i == len(left):
                return 1
            return max(
                (reveal(i + 1, available - {x}, hidden) for x in available if compatible(i, x)), default=0
            )

        def reveal(i, available, hidden):
            if not hidden:
                return online(i, available, hidden)
            return sum(online(i, available | {y}, hidden - {y}) for y in hidden)

        out = {}
        for x, count in [("31", 112), ("14", 120), ("24", 118)]:
            _check(compatible(0, x), x)
            _equal(sum(advance(1, (A - {x}) | {order[0]}, order[1:]) for order in permutations(H)), 120)
            n = reveal(1, A - {x}, H)
            _equal(n, count)
            out[f"Pair 02 with {x}."] = n == 120
        return out

    def _rotation():
        stock = (-2, -2, -1, 0, 0, 1)

        def run(x, seq, back):
            u, v = x
            for a, b in zip(seq, back):
                u, v = (a - u + v, -u) if b else (a - v, u - v)
            return u, v

        def norm(x):
            u, v = x
            return u * u - u * v + v * v

        @lru_cache(None)
        def game(x, S, k):
            return min(action(x, S, k, a) for a in set(S)) if S else norm(x)

        def action(x, S, k, a):
            i = S.index(a)
            return max(game(run(x, [a], [b]), S[:i] + S[i + 1 :], k - b) for b in range(min(k, 1) + 1))

        reversals = [s for s in product((0, 1), repeat=6) if sum(s) <= 2]
        out = {}
        for p, pt, expected in [
            ((0, 3, 1), (1, 3), [21, 21, 9, 9]),
            ((1, 0, 3), (2, -1), [21, 21, 21, 21]),
            ((3, 0, 1), (-2, -3), [12, 12, 21, 36]),
        ]:
            x = run((0, 0), p, [0] * 3)
            _equal((x, norm(x), game(x, stock, 0)), (pt, 7, 0))
            _equal(min(max(norm(run(x, s, b)) for b in reversals) for s in set(permutations(stock))), 21)
            costs = [action(x, stock, 2, a) for a in sorted(set(stock))]
            _equal(costs, expected)
            out["Start with (" + ",".join(map(str, p)) + ")."] = min(costs) <= 9
        return out

    def _ladder():
        # Enumerate the eight outcomes directly, independently of the closed formula.
        types = [(9, 4, 6), (8, 6, 5), (6, 8, 5)]

        @lru_cache(None)
        def weights(z, i):
            w = [0] * 4
            for u, l, r in product((0, 1), repeat=3):
                p = 1
                for b, a in zip((u, l, r), types[i]):
                    p *= a if b else 12 - a
                new = z & (u + 2 * l)
                if r and new:
                    new = 3
                w[new] += p
            _equal(sum(w), 1728)
            return w

        @lru_cache(None)
        def best(z, g):
            if not sum(g):
                return z & 1
            return max(at(z, g, i) for i, n in enumerate(g) if n)

        def at(z, g, i):
            left = g[:i] + (g[i] - 1,) + g[i + 1 :]
            return sum(p * best(j, left) for j, p in enumerate(weights(z, i)))

        for i in range(3):
            a, b, c, d = weights(3, i)
            _equal((a, b + c, d), (288, 504, 936))
        scores = [at(3, (2, 2, 2), i) for i in range(3)]
        _equal(scores, [4705635762356355072, 4959507457547698176, 4963101088049528832])
        for z, u in [(1, 0), (2, 2), (3, 1)]:
            _equal([j for j in range(3) if at(z, (2, 2, 1), j) == best(z, (2, 2, 1))], [u])
        return {f"Use {i} first.": w == max(scores) for i, w in zip("LMN", scores)}

    def _rank():
        orders = [p for p in permutations(range(1, 7)) if p[0] < p[2] < p[3] < p[5] and p[1] < p[3]]
        _equal(len(orders), 18)
        full = frozenset(range(len(orders)))
        C = {
            (a, b): frozenset(j for j, p in enumerate(orders) if p[a] < p[b])
            for a, b in combinations(range(6), 2)
        }
        D = [frozenset(j for j, p in enumerate(orders) if p[i] <= 3) for i in range(6)]

        @lru_cache(None)
        def cost(S, bonus):
            if len(S) <= 1:
                return 0
            choices = [
                2 + max(cost(S & M, bonus), cost(S - M, bonus)) for M in C.values() if S & M and S - M
            ]
            if bonus:
                choices.extend(
                    max(1 + cost(S & M, False), 3 + cost(S - M, False)) for M in D if S & M and S - M
                )
            return min(choices)

        out = {}
        for p, expected in [((0, 1), [6, 8]), ((1, 4), [5, 8]), ((3, 4), [6, 7])]:
            parts = sorted([C[p], full - C[p]], key=len)
            _equal(list(map(len, parts)), [6, 12])
            _equal([cost(S, False) for S in parts], [6, 8])
            scores = [cost(S, True) for S in parts]
            _equal(scores, expected)
            out[f"Compare {p[0]} and {p[1]}."] = 2 + max(scores) <= 9
        return out

    def _ruler():
        V = frozenset(range(12))
        marks = {
            frozenset(s)
            for s in combinations(range(12), 4)
            if len({b - a for a, b in combinations(s, 2)}) == 6
        }
        valid = {
            "".join("A" if v in A else "B" if v in B else "C" for v in range(12))
            for A in marks
            for B in marks
            if not A & B and V - A - B in marks
        }
        _equal(len(valid), 1332)
        initial = "AABACBCBACCB"
        targets = "AABABCCBBCAC", "CCACABBAABCB"
        _check({initial, *targets} <= valid, initial)

        def swap(x, i, j):
            return x[:i] + x[j] + x[i + 1 : j] + x[i] + x[j + 1 :]

        def steps(x):
            for i, j in combinations(range(12), 2):
                if x[i] != x[j]:
                    yield swap(x, i, j)

        def two(x):
            # Unrestricted paths of at most two swaps, for a meet-in-the-middle check.
            d = {y: 2 for z in steps(x) for y in steps(z)}
            d.update({y: 1 for y in steps(x)})
            d[x] = 0
            return d

        dist = [_distances(t, lambda v: (u for u in steps(v) if u in valid)) for t in targets]
        free = list(map(two, targets))
        out = {}
        for i, j, expected in [(0, 4, [4, 6]), (0, 7, [5, 5]), (1, 9, [6, 4])]:
            x = swap(initial, i, j)
            _check(x in valid and x != initial, x)
            d = two(x)
            _equal([min(d[z] + f[z] for z in d.keys() & f.keys()) for f in free], [4, 4])
            pair = [h[x] for h in dist]
            _equal(pair, expected)
            out[f"Exchange positions {i} and {j}."] = 1 + max(pair) <= 6
        return out

    def _schedule():
        def product2(x, y):
            a, b, c, d = x
            e, f, g, h = y
            return a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h

        def score(word):
            mat = (1, 0, 0, 1)
            for i in word:
                mat = product2(modes[i], mat)
            return sum(t * t for t in mat)

        triples = [(12, 41, -9), (12, 9, -41), (16, 37, -13), (-12, 41, -9), (-12, 9, -41)]
        modes = {k: (a, b, c, -a) for k, (a, b, c) in zip("LMNPQ", triples)}
        for m in modes.values():
            _equal(product2(m, m), (-225, 0, 0, -225))
        _equal(len({score(i) for i in modes}), 1)
        scores = {}
        for i, expected in [
            ("M", [734128325781250, 67156969781250, 757193925781250, 225855625781250]),
            ("P", [40083925781250, 404179177781250, 414167017781250, 238039763861250]),
            ("Q", [1078633925781250, 473326825781250, 932663273781250, 872163525781250]),
        ]:
            others = [j for j in modes if j != i]
            _equal(max(score(i + j) for j in others), 4101250)
            row = []
            for j in others:
                costs = []
                for k in set(others) - {j}:
                    costs.append(
                        max(score(i + j + k + l + m) for l, m in permutations(set(others) - {j, k}))
                    )
                row.append(min(costs))
            _equal(row, expected)
            scores[i] = max(row)
        return {f"Begin with {k}.": v == min(scores.values()) for k, v in scores.items()}

    def _symmetry():
        # Exact arithmetic in Z[ω], recording c+dω as (c,d).
        f = [[(1, 0), (0, 1), (-1, -1)], [(2, 5), (4, 0), (-3, 1)], [(-3, -5), (-4, -1), (4, 0)]]
        H = set(product(range(3), repeat=2))

        def fourier(i, j):
            a, b = 0, 0
            for s, t in H:
                c, d = f[s][t]
                for _ in range((-i * s - j * t) % 3):
                    c, d = -d, c - d
                a, b = a + c, b + d
            return a, b

        spec = {h: fourier(*h) for h in H if fourier(*h) != (0, 0)}
        _equal(spec, {(1, 0): (9, 0), (1, 2): (18, 0), (2, 0): (-9, 0), (2, 1): (9, 0), (2, 2): (-18, 0)})
        S = set(spec)
        out = {}
        for expr, m, missing in [
            ("s−t,−t", (1, -1, 0, -1), set()),
            ("s,−s−t", (1, 0, -1, -1), {(2, 2)}),
            ("s+t,−t", (1, 1, 0, -1), {(1, 0)}),
        ]:
            a, b, c, d = m

            def alpha(h):
                s, t = h
                return (a * s + b * t) % 3, (c * s + d * t) % 3

            def dual(w):
                i, j = w
                return (a * i + c * j) % 3, (b * i + d * j) % 3

            for h in H:
                _equal(alpha(alpha(h)), h)
                x, y = alpha(h)
                _equal(
                    Counter((i * x + j * y) % 3 for i, j in H),
                    Counter((i * h[0] + j * h[1]) % 3 for i, j in H),
                )
                for w in H:
                    u, v = dual(w)
                    _equal((u * x + v * y) % 3, (w[0] * h[0] + w[1] * h[1]) % 3)
            _equal({w for w in S if dual(w) not in S}, missing)
            out[f"Use α(s,t)=({expr})."] = {dual(w) for w in S} == S
        return out

    def _excedance():
        D, E = (0, 1, 3, 6), (2, 4, 5, 7)
        out = {}
        for key, bad in [
            ("(05)(14)(26)(37)", ()),
            ("(02)(14)(37)(56)", (0, 2, 1, 7)),
            ("(02)(17)(34)(56)", (0, 2, 1, 4)),
        ]:
            p = {}
            for a, b in re.findall(r"(\d)(\d)", key):
                p[int(a)], p[int(b)] = int(b), int(a)
            _equal({p[i] for i in D}, set(E))

            def delta(i, j):
                return int(p[i] < p[j]) - int(i < j)

            _equal(sum(abs(delta(i, j)) for i in D for j in E), 10)
            if bad:
                _equal(sum(delta(a, b) for a, b in zip(bad, bad[1:] + bad[:1])), -1)
            else:
                _equal([[delta(i, j) for j in E] for i in D], [[0, -1, -1, -1]] * 3 + [[1, 0, 0, 0]])
            changes = [
                sum(delta(a, b) for a, b in zip(D + E, r + s))
                for r in permutations(E)
                for s in permutations(D)
            ]
            _equal(len(changes), 576)
            _equal(all(c == 0 for c in changes), not bad)
            out[f"Use p={key}."] = all(c == 0 for c in changes)
        return out

    _CASES = {
        "delayed-valve": (_valve, "revision", 486),
        "discarded-roll": (_discard, "prim", 17),
        "matching-recursion": (_matching, "revision", 129),
        "guarded-elimination": (_guards, "prim", 163),
        "revealed-units": (_units, "revision", 9),
        "reversed-rotation": (_rotation, "prim", 125),
        "adaptive-ladder": (_ladder, "revision", 370),
        "deferred-rank-query": (_rank, "revision", 458),
        "ruler-geodesics": (_ruler, "revision", 428),
        "feedback-schedule": (_schedule, "revision", 318),
        "joint-translation-symmetry": (_symmetry, "revision", 13),
        "excedance-symmetry": (_excedance, "revision", 682),
    }

    def verify(q):
        """Recompute the verdict for every offered action, regardless of option order."""
        uid = q["id"]
        _check(uid.startswith("hle4-") and uid[5:] in _CASES, uid)
        recalc, source, row = _CASES[uid[5:]]
        _equal((q["source"], q["source_row"]), (source, row))
        verdict = recalc()
        options = q["options"]
        _equal(set(options), set("ABC"))
        _equal(set(options.values()), set(verdict))
        _equal([k for k, x in options.items() if verdict[x]], [q["gold"]])
        return True

    return verify


def _lp1():
    """Exact, standard-library checks for the first twelve Lean adaptations."""
    from fractions import Fraction as F
    from functools import lru_cache
    from itertools import combinations, permutations, product

    def _midpoint():
        v = [F(x, 5) for x in (0, 11, 12, 14, 14, 20, 18, 19)]
        v.extend(v[-2::-1])

        def moves(i):
            return {h: 1 + (v[i - h] + v[i + h]) / 2 for h in range(1, min(i, 14 - i, 4) + 1)}

        # A bounded potential certifies the lower bound, and the policy of equality
        # attains it since the sum of the level masses is then finite.
        assert v[0] == v[-1] == 0 and min(v) == 0
        for i, h in enumerate((1, 2, 3, 4, 3, 4, 3, 4, 3, 4, 3, 2, 1), 1):
            assert moves(i)[h] == min(moves(i).values()) == v[i]
        costs = {h: moves(5)[h] for h in (1, 3, 4)}
        for h in costs:
            assert sum(min(i, 14 - i) <= 4 for i in (5 - h, 5 + h)) == 1
        assert costs == {1: F(21, 5), 3: F(4), 4: F(41, 10)}
        return {f"Split with h={h}.": c <= 4 for h, c in costs.items()}

    def _triangular():
        rows = ((3, 4), (2, 5), (3, 4, 7), (6,), (5, 7, 8), (6,), (8,))
        edges = {(i, j) for i, neighbors in enumerate(rows) for j in neighbors}

        def run(order):
            graph = edges.copy()
            costs = []
            for i in order:
                before = {a for a, b in graph if b == i}
                after = {b for a, b in graph if a == i}
                costs.append(len(before) * len(after))
                graph = {(a, b) for a, b in graph if i not in (a, b)}
                graph.update(product(before, after))
            return costs

        grouped = {}
        for order in permutations(range(2, 7)):
            if order[0] in (3, 5, 6):
                costs = run(order)
                assert costs[0] == 2
                grouped.setdefault(order[:2], []).append(sum(costs[1:]))
        assert run((6, 3, 5, 4, 2)) == [2, 2, 2, 4, 2]
        table = {i: [min(grouped[i, j]) for j in range(2, 7) if i != j] for i in (3, 5, 6)}
        assert table == {3: [12, 14, 12, 11], 5: [12, 12, 13, 11], 6: [11, 10, 13, 10]}
        assert all(min(run([i, j])[1] for j in range(2, 7) if i != j) == 2 for i in table)
        return {f"Eliminate vertex {i}.": 2 + min(costs) <= 12 for i, costs in table.items()}

    def _digits():
        weights = (6, 11, 12, 14, 16, 22, 28, 32)
        target = 45

        @lru_cache(None)
        def support(processed):
            # Compute all subset sums directly, independently of the pruning order.
            sums = {0}
            for w in processed:
                sums |= {s + w for s in sums}
            width = sum(weights) - sum(processed)
            return frozenset(s for s in sums if target - width <= s <= target)

        def extend(s):
            return {i: len(support(s | {i})) for i in weights if i not in s}

        sets = [frozenset(p) for p in combinations(weights, 4) if len(support(frozenset(p))) <= 7]
        assert [tuple(sorted(s)) for s in sets] == [
            (6, 22, 28, 32),
            (12, 16, 28, 32),
            (14, 22, 28, 32),
            (16, 22, 28, 32),
        ]
        assert extend(sets[1]) == {6: 12, 11: 11, 14: 10, 22: 8}
        assert extend(sets[2]) == {6: 10, 11: 11, 12: 11, 16: 9}
        order = (6, 28, 32, 22, 16, 12, 14, 11)
        assert [len(support(frozenset(order[:i]))) for i in range(1, 9)] == [2, 4, 6, 7, 7, 7, 6, 1]
        answers = {}
        for first in (6, 12, 14):
            live = {frozenset([first])}
            for depth in range(2, 9):
                live = {s | {w} for s in live for w, v in extend(s).items() if v <= 7}
                if depth == 4:
                    assert len(live) == 1
            answers[f"Use weight {first}."] = bool(live)
        return answers

    def _complements():
        mats = ((6, 3, 0), (2, 7, 3), (4, 1, 4), (5, 6, 5))
        labels = range(4)
        digits = range(8)

        def invertible(d):
            x, y, z = d
            return len({0, x, y, z, x ^ y, y ^ z, x ^ z, x ^ y ^ z}) == 8

        def possible(x, y, z, i, j):
            return all(invertible((x ^ a, y ^ b, z ^ c)) for a, b, c in ((0, 0, 0), mats[i], mats[j]))

        # Enumerate invertible column triples first, then intersect admissible y.
        triples = [p for p in product(digits, repeat=3) if invertible(p)]
        assert len(triples) == 168
        answers = {}
        for first in (1, 3, 7):
            good = {}
            for i, j in combinations(labels, 2):
                good[i, j] = good[j, i] = {
                    y for x, y, z in triples if x == first and possible(x, y, z, i, j)
                }
                assert good[i, j]  # with both names known
            common = [set.intersection(*(good[i, j] for j in labels if j != i)) for i in labels]
            if first in (1, 7):
                expected = {1: [{2, 6}, {2, 5, 7}, {5, 7}], 7: [{1, 4}, {4, 6}, {1, 5}]}
                assert [good[0, j] for j in (1, 2, 3)] == expected[first]
            else:
                assert not set.intersection(*common)
                for i, (y, zs) in enumerate(
                    ((5, (4, 1, 1)), (4, (6, 5, 6)), (2, (6, 5, 6)), (2, (6, 4, 6)))
                ):
                    for j, z in zip((k for k in labels if k != i), zs):
                        assert possible(first, y, z, i, j)
            answers[f"Take x={first}."] = all(common)
        return answers

    def _normals():
        pairs = ((5, 8), (6, 15), (0, 10), (7, 12), (3, 10))

        def bounded(v):
            t = sorted(set(v))
            return all(b - a < 8 for a, b in zip(t, t[1:] + [t[0] + 16]))

        worlds = tuple(product(*pairs))
        assert sum(map(bounded, worlds)) == 20

        def split(worlds, i):
            return [tuple(w for w in worlds if w[i] == k) for k in pairs[i]]

        @lru_cache(None)
        def depth(worlds):
            if len(set(map(bounded, worlds))) == 1:
                return 0
            return 1 + min(
                max(map(depth, children))
                for i in range(5)
                for children in [split(worlds, i)]
                if all(children)
            )

        for w in worlds:
            a, b, c, d, e = w
            if d == 7:
                if a == 5:
                    predicted = e == 10 if c == 0 else b == 15
                else:
                    predicted = b == 15 if e == 3 else c == 0
            else:
                predicted = (c == 0 or e == 3) if b == 6 else (a == 5 or e == 3)
            assert predicted == bounded(w)
        table = {}
        for i in (1, 2, 3):
            children = split(worlds, i)
            assert sorted(sum(map(bounded, t)) for t in children) == [8, 12]
            table[i] = tuple(map(depth, children))
        assert table == {1: (2, 4), 2: (4, 3), 3: (3, 3)}
        return {f"Inspect {'ABCDE'[i]}.": 1 + max(pair) <= 4 for i, pair in table.items()}

    def _remainders():
        values = {2: 6, 4: 6, 5: 3, 6: 2, 8: 6}

        @lru_cache(None)
        def admissible(table):
            # Check the Newton coefficient on every initial segment by the
            # Lagrange leading-coefficient formula, independent of branch order.
            for n in range(1, len(table) + 1):
                s = 0
                for x, y in table[:n]:
                    term = F(y)
                    for other, _ in table[:n]:
                        if other != x:
                            term /= x - other
                    s += term
                if s.denominator != 1:
                    return False
            return True

        def children(table, k):
            return [tuple(sorted(table + ((k, d * values[k]),))) for d in (-1, 1)]

        @lru_cache(None)
        def cost(table, remaining):
            if not admissible(table):
                return 0
            if remaining == 0:
                return float("inf")
            return min(
                (
                    1 + sum(cost(t, remaining - 1) for t in children(table, k))
                    for k in values
                    if k not in dict(table)
                ),
                default=float("inf"),
            )

        table = {}
        for i in (2, 4, 5):
            outcomes = []
            for start in children((), i):
                costs = []
                for j in values:
                    if i == j:
                        continue
                    cs = children(start, j)
                    assert all(map(admissible, cs))
                    costs.append(1 + sum(cost(t, 2) for t in cs))
                assert cost(start, 3) == min(costs)
                outcomes.append(costs)
            assert outcomes[0] == outcomes[1]
            table[i] = outcomes[0]
        for i, j in combinations(values, 2):
            assert all(admissible(t) for s in children((), i) for t in children(s, j))
        inf = float("inf")
        assert table == {2: [5, inf, 5, 4], 4: [5, inf, 5, 5], 5: [inf] * 4}
        for s in children((), 2):
            for t in children(s, 8):
                same = dict(t)[2] == dict(t)[8]
                for u in children(t, 4 if same else 5):
                    if admissible(u):
                        assert same and not any(map(admissible, children(u, 6)))
        return {f"Split at j={i}.": 1 + 2 * min(row) <= 9 for i, row in table.items()}

    def _descent():
        start = (1, 2, 3, 7, 11, 14, 15)
        target = (1, 2, 3, 5, 7, 10, 15)

        @lru_cache(None)
        def term(a, b):
            return F((b - a) ** 2, a * a)

        def energy(state):
            return sum(term(a, b) for a, b in zip(state, state[1:]))

        def step(state, i):
            a, b = state[i - 1], state[i + 1]

            def score(m):
                return term(a, m) + term(m, b)

            m = min(range(a + 1, b), key=score)
            if score(m) < score(state[i]):
                return state[:i] + (m,) + state[i + 1 :]

        assert all(
            energy((1,) + xs + (15,)) > energy(target)
            for xs in combinations(range(2, 15), 5)
            if xs != target[1:-1]
        )
        state = start
        for i, value in zip((4, 3, 4, 5, 4, 5), (10, 5, 8, 11, 7, 10)):
            state = step(state, i)
            assert state[i] == value
        assert state == target
        answers = {}
        for i, counts in ((3, [1, 2, 3, 4, 4, 3, 3]), (4, [1, 3, 5, 6, 5, 4]), (5, [1, 3, 4, 7, 7, 5, 4])):
            first = step(start, i)
            assert first[i] == start[i] - 1
            frontier = {first}
            for depth, n in enumerate(counts, 1):
                assert len(frontier) == n
                if target in frontier:
                    break
                frontier = {t for s in frontier for j in range(1, 6) for t in [step(s, j)] if t}
            assert depth == len(counts) and target in frontier
            answers[f"Update index {i}."] = depth <= 6
        return answers

    def _pair_sums():
        S = frozenset((-7, -6, -5, -4, -2, -1, 2, 3, 4, 5, 6))
        targets = (1, -1, -3, 0)

        def pairs(U, k):
            return [(a, b) for a, b in combinations(sorted(U), 2) if a + b == k]

        def fixed(U, requests):
            return not requests or any(fixed(U.difference(p), requests[1:]) for p in pairs(U, requests[0]))

        @lru_cache(None)
        def safe(U, requests, n):
            return n == 0 or all(can_answer(U, requests, n, t) for t in requests)

        def can_answer(U, requests, n, t):
            return any(
                safe(U.difference(p), tuple(k for k in requests if k != t), n - 1) for p in pairs(U, t)
            )

        result = {}
        for x, y in ((-7, 5), (-5, 3), (-4, 2)):
            assert {x, y} <= S and x + y == -2 and x != y
            U = S.difference((x, y))
            assert all(fixed(U, t) for t in combinations(targets, 3))
            assert safe(U, targets, 2)
            if x == -7:
                assert not fixed(U, targets)
                for t, p in zip(targets, ((-5, 6), (-5, 4), (-6, 3), (-6, 6))):
                    assert p in pairs(U, t)
                    assert safe(U.difference(p), tuple(k for k in targets if k != t), 2)
            else:
                t = 0 if x == -5 else 1
                counter = {(-6, 6): 1, (-4, 4): 1, (-2, 2): -1} if x == -5 else {(-5, 6): -1, (-2, 3): -1}
                assert set(pairs(U, t)) == set(counter)
                for p, u in counter.items():
                    assert not can_answer(U.difference(p), tuple(k for k in targets if k != t), 2, u)
            result[f"Remove {{−{-x},{y}}}."] = safe(U, targets, 3)
        return result

    def _squaring():
        digits = (-6, 1, 3, 5)
        errors = (-1, 2)

        def outcomes(r, d):
            return {2 * r + e - d for e in errors}

        lower, upper = min(digits) - max(errors), max(digits) - min(errors)
        S = set(range(lower, upper + 1))
        layers = [S]
        while True:
            T = {r for r in S if any(outcomes(r, d) <= S for d in digits)}
            if T == S:
                break
            layers.append(T)
            S = T
        assert layers == [
            set(range(-8, 7)),
            set(range(-6, 5)),
            set(range(-5, 4)),
            set(range(-5, 4)) - {-2},
            {-4, -3, -1, 0, 1, 2, 3},
        ]
        assert all(outcomes(r, d) <= S for r, d in zip(sorted(S), (-6, -6, 1, 3, 1, 3, 5)))
        assert all(outcomes(0, d) <= layers[1] for d in (1, 3, 5))
        return {f"Choose d₁={d}.": outcomes(0, d) <= S for d in (1, 3, 5)}

    def _maximum_order():
        p, q = (2, 4, 2, 8, 4), (4, 10, 4, 6, 2)
        start = (F(1),) * 5

        def moves(c):
            d = {}
            for i in range(5):
                v = (p[i] * c[(i + 1) % 5] + q[i] * c[(i + 2) % 5]) / 10
                if v < c[i]:
                    d[i] = c[:i] + (v,) + c[i + 1 :]
            return d

        def complete(c, steps):
            frontier = {c}
            for _ in range(steps):
                frontier |= {s for t in frontier for s in moves(t).values()}
            return min(map(max, frontier))

        table, short = {}, []
        for i, c in moves(start).items():
            assert c[i] == F(3, 5)
            short.append(min(map(sum, moves(c).values())))
            table[i] = {j: 10**6 * complete(t, 4) for j, t in moves(c).items()}
        assert len(set(short)) == 1
        assert table == {0: {2: 804800, 4: 712640}, 2: {0: 670144, 4: 804800}, 4: {0: 839360, 2: 681920}}
        state = start
        for j in (2, 0, 4, 3, 2, 1):
            state = moves(state)[j]
        assert tuple(10**6 * x for x in state) == (440000, 670144, 263360, 564800, 376000)
        return {f"Update index {i}.": min(d.values()) <= 675000 for i, d in table.items()}

    def _graphs():
        def mul(a, b):
            x, y, z, w = a
            e, f, g, h = b
            return x * e + y * g, x * f + y * h, z * e + w * g, z * f + w * h

        def det(a):
            x, y, z, w = a
            return x * w - y * z

        def inv(a):
            x, y, z, w = a
            return tuple(F(k, det(a)) for k in (w, -y, -z, x))

        def sub(a, b):
            return tuple(x - y for x, y in zip(a, b))

        a = (1, 2, 0, 0)
        b = (-1, 2, 1, 2)
        c = (1, 0, 2, 2)
        d = (1, -1, -2, -1)
        assert all(det(sub(x, y)) for x, y in combinations([a, b, c, d], 2))

        def h(m):
            return mul(sub(m, a), inv(sub(b, m)))

        def norm(m):
            return mul(inv(h(c)), h(m))

        k = norm(d)
        assert k == (1, F(4, 3), F(1, 5), F(7, 15)) and det(k)
        out = {}
        for e in ((1, -2, -1, 0), (0, -2, -1, 1), (0, -1, -2, 1)):
            assert all(det(sub(e, m)) for m in (a, b, c, d))
            assert det(e) == -2 and e[0] + e[3] == 1
            m = norm(e)
            if e[0] == 0:
                assert (
                    m
                    == {
                        -2: (F(11, 9), F(19, 9), F(2, 9), F(11, 18)),
                        -1: (F(11, 10), F(17, 10), F(3, 20), F(11, 20)),
                    }[e[1]]
                )
            # If m fails to commute with k, k itself gives a counterexample.
            # Otherwise certify m is a linear combination of k and identity.
            possible = mul(k, m) == mul(m, k)
            if possible:
                assert m == sub(tuple(F(5, 4) * x for x in k), (F(1, 12), 0, 0, F(1, 12)))
            w, x, y, z = e
            out[f"Take E=[[{w},{x}],[{y},{z}]]."] = possible
        return out

    def _circle():
        def square(p):
            coefficients = [0] * (2 * len(p) - 1)
            for i, x in enumerate(p):
                for j, y in enumerate(p):
                    coefficients[i + j] += x * y
            return coefficients

        p = [-6, 4, 0, 2]
        results = {}
        for a, b in ((6, 8), (7, 7), (5, 6)):
            q = [8, b, a, 2, 1]
            value = square(q)
            for i, x in enumerate(square(p)):
                value[i] += x
            # Find the only possible monic square root by descending coefficients.
            root = [F(0)] * 4 + [F(1)]
            for j in (3, 2, 1, 0):
                root[j] = (value[4 + j] - square(root)[4 + j]) / F(2)
            diff = [x - y for x, y in zip(root, q)]
            assert diff == [14 - 2 * a, -4, 2, 0, 0]
            assert square(root)[0] - q[0] ** 2 == {5: 80, 6: 36, 7: 0}[a]
            results[f"Use (a,b)=({a},{b})."] = square(root) == value
            if a == 6:
                r, s = [3, 1, 1], [-1, 1]
                rs = [
                    sum(x * y for i, x in enumerate(r) for j, y in enumerate(s) if i + j == k)
                    for k in range(4)
                ]
                assert p == [2 * x for x in rs]
                assert q == [x - y for x, y in zip(square(r), square(s) + [0, 0])]
                assert root == [x + y for x, y in zip(square(r), square(s) + [0, 0])]
        # The base Q=(t^2+4)((t+1)^2+1). The two perturbations give
        # Q+(t-1/2)^2-1/4 and (t^2+3)(t+1)^2+t^2+5.
        return results

    _CHECKS = {
        "midpoint-toll": _midpoint,
        "triangular-shortcuts": _triangular,
        "weighted-digit-width": _digits,
        "revealed-complements": _complements,
        "normal-inspection": _normals,
        "remainder-branching": _remainders,
        "ratio-descent-time": _descent,
        "successive-pair-sums": _pair_sums,
        "adversarial-squaring": _squaring,
        "maximum-update-order": _maximum_order,
        "invariant-graph-coordinates": _graphs,
        "circle-double-cover": _circle,
    }

    def verify(q):
        """Recompute all three outcomes and match the text at the gold letter."""
        assert q["id"].startswith("lean4-")
        name = q["id"][len("lean4-") :]
        assert name in _CHECKS, name
        by_text = _CHECKS[name]()
        assert set(q["options"]) == set("ABC")
        assert len(by_text) == 3 and set(by_text) == set(q["options"].values())
        winners = [letter for letter, action in q["options"].items() if by_text[action]]
        assert winners == [q["gold"]], (name, winners, q["gold"])
        return True

    return verify


def _pp1():
    """Standalone exact checks of the mathematical decisions in pp1."""
    from collections import Counter, defaultdict
    from fractions import Fraction as F
    from functools import lru_cache
    from itertools import combinations, combinations_with_replacement, permutations, product

    def verify(q):
        key = q["id"]

        def check(options, good):
            assert len(options) == len(set(options)) == 3 and set(options) == set(q["options"].values()), (
                key
            )
            assert len(good) == 1 and q["options"][q["gold"]] == good[0], key
            return True

        if key == "paper4-fourthcurve":
            r = [1, 2, 3, 4, 7, 8, 10]
            words = ["0122310", "0112320", "0120312"]
            opts = ["Use the word " + x + "." for x in words]
            ans = []
            for x, o in zip(words, opts):
                d = defaultdict(list)
                for i, j in combinations_with_replacement(range(7), 2):
                    d[r[i] + r[j], int(x[i]) ^ int(x[j])].append(str(i + 1) + str(j + 1))
                c = [z for z in d.values() if len(z) > 1]
                assert c == {"0122310": [], "0112320": [["16", "25"]], "0120312": [["36", "45"]]}[x]
                if len(d) == 28:
                    ans.append(o)
            return check(opts, ans)
        if key == "paper4-oddcutbasis":
            triples = [
                tuple(map(int, x))
                for x in "013 024 047 056 057 126 235 236 246 247 256 257 346 356 357 367 456 457".split()
            ]
            opts = []
            ans = []
            for w, target in [
                ("01 24 35 67", [0, 0, 0, 0]),
                ("01 27 34 56", [0, 0, 0, 2]),
                ("05 16 24 37", [0, 2, 0, 0]),
            ]:
                opts.append("Use the pairs " + w + ".")
                a = {int(i): (j, (-1) ** k) for j, p in enumerate(w.split()) for k, i in enumerate(p)}
                assert sum(len({a[i][0] for i in t}) == 3 for t in triples) == 10
                vals = []
                for x in product((-1, 1), repeat=4):
                    s = [x[a[i][0]] * a[i][1] for i in range(8)]
                    v = sum(s[i] for i, j, k in triples if s[i] == s[j] == s[k])
                    vals.append((x, v))
                c = [sum(x[i] * x[j] * x[k] * v for x, v in vals) for i, j, k in combinations(range(4), 3)]
                assert c == [4 * t for t in target]
                if not any(c):
                    ans.append(opts[-1])
            return check(opts, ans)
        if key == "paper4-mixedcirculation":
            E = {"01", "04", "05", "06", "12", "13", "14", "17", "24", "25", "26", "37", "47"}

            def generate(p):
                i = len(p)
                if i == 8:
                    yield p
                    return
                for j in range(8):
                    if j not in p and (i == j or "".join(sorted(str(i) + str(j))) in E):
                        yield from generate(p + (j,))

            P = list(generate(()))
            assert len(P) == 304

            def z(x, p, tri=False):
                return sum(
                    (x[i] < x[j]) - (x[i] > x[j]) for i, j in enumerate(p) if not tri or p[p[j]] == i
                )

            u = "02537164"
            ans = []
            opts = []
            for x, target in [("04635271", 0), ("06437251", 24), ("04635721", -360)]:
                opts.append("Use r=" + x + ".")
                assert sum(z(x, p) ** 2 for p in P) == 436
                assert sum(z(x, p, True) * z(u, p, True) for p in P) == -56
                v = sum(z(x, p) * z(u, p) for p in P)
                assert v == target
                if not v:
                    ans.append(opts[-1])
            return check(opts, ans)
        if key == "paper4-twoaverages":
            types = [(6, 5), (6, 2, 2, 1), (4, 3, 3, 1), (6, 4, 1), (5, 3, 3)]
            d = []
            for t in types:
                f = Counter(sum(x) for n in range(len(t) + 1) for x in combinations(t, n))
                assert f[5] == 1
                d.append(tuple(f[j] - f[j - 1] for j in range(1, 6)))
            assert d == [
                (-1, 0, 0, 0, 1),
                (0, 1, 0, -1, 0),
                (0, -1, 2, 1, -2),
                (0, -1, 0, 1, 0),
                (-1, 0, 2, -2, 1),
            ]
            opts = []
            ans = []
            for i, j in [(0, 1), (0, 2), (3, 4)]:
                opts.append(
                    "Use types "
                    + str(types[i]).replace(" ", "")
                    + " and "
                    + str(types[j]).replace(" ", "")
                    + "."
                )
                active = [k + 1 for k, (x, y) in enumerate(zip(d[i], d[j])) if x * y]
                assert active == [[], [5], [4]][len(opts) - 1]
                if not active:
                    ans.append(opts[-1])
            return check(opts, ans)

        if key == "paper4-twowaythreshold":
            own = ("1110", "0000", "1100", "0101")
            other = ("1100", "0111", "1101")

            def deficit(w):
                return max(
                    t.count("0") - t.count("1")
                    for s in (w, w[::-1])
                    for i in range(len(s) + 1)
                    for t in [s[i:]]
                )

            def choose(w, ours, theirs):
                if not ours:
                    return deficit(w)
                return min(
                    max(choose(w + x + y, ours - {x}, theirs - {y}) for y in theirs)
                    if theirs
                    else deficit(w + x)
                    for x in ours
                )

            opts = []
            ans = []
            for x in ["1110", "1100", "0101"]:
                opts.append("Open with " + x + ".")
                rem = set(own) - {x}
                possible = []
                for a, b, c in permutations(other):
                    good = {u for u, v, t in permutations(rem) if deficit(x + a + u + b + v + c + t) <= 2}
                    assert good
                    if a == "1101":
                        possible.append(good)
                val = [choose(x + y, rem, set(other) - {y}) for y in other]
                assert val == ([2, 2, 2] if x == "1110" else [2, 2, 3])
                if x != "1110":
                    assert possible == [{"0000"}, rem - {"0000", "1110"}]
                if max(val) <= 2:
                    ans.append(opts[-1])
            return check(opts, ans)
        if key == "paper4-postponedminor":
            M = [
                list(map(int, s))
                for s in "10100010 01110100 11100111 01101011 01010001 01001010 00010110".split()
            ]

            def det(m):
                if not m:
                    return 1
                return sum(
                    (-1) ** i * x * det([r[:i] + r[i + 1 :] for r in m[1:]])
                    for i, x in enumerate(m[0])
                    if x
                )

            start = tuple((-1) ** i * det([r[:i] + r[i + 1 :] for r in M]) for i in range(8))
            assert start == (-5, 3, 1, -2, -7, -2, 4, -1)

            def new(v):
                return {-x - y for x, y in combinations(v, 2)}

            opts = []
            ans = []
            for a, b, t in [
                (-5, -2, ({1, 2, 3, 4, 6, 7, 8, 9, 12}, {8, 12})),
                (-5, -1, ({2, 3, 7, 8}, {9, 12})),
                (-7, -2, ({2, 3, 7, 8}, {6, 12})),
            ]:
                opts.append(("Use the entries %d and %d in the first row." % (a, b)).replace("-", "−"))
                h = start + (-a - b,)
                assert (a, b) in set(combinations(start, 2)) or (b, a) in set(combinations(start, 2))

                def valid(last, mass):
                    z = sum(abs(i) for i in h if i < 0) - mass
                    return {
                        y
                        for y in new(h)
                        if y > 0 and z < 0 and z in new(h + (y,)) and last in new(h + (y, z))
                    }

                v, w = valid(2, 23), valid(7, 32)
                assert (v, w) == t
                if v & w:
                    ans.append(opts[-1])
            return check(opts, ans)
        if key == "paper4-lateclosure":

            def single(seq):
                d = list(range(40))

                def top(i):
                    while d[i] != i:
                        i = d[i]
                    return i

                for n, t in enumerate(seq):
                    for p in t.split():
                        i, j = map(int, p)
                        d[top(10 * n + i)] = top(10 * n + j)
                    for j in range(5):
                        d[top(10 * n + 5 + j)] = top((10 * n + 10 + j) % 40)
                return len({top(i) for i in range(40)}) == 1

            E = ["06 12 37 45 89", "04 15 29 37 68"]
            H = ["04 18 23 56 79", "08 17 25 39 46", "07 14 26 39 58"]
            opts = []
            ans = []
            for p, t in [
                ("09 12 37 48 56", [[1, 2, 0], [2, 1, 0]]),
                ("06 18 25 39 47", [[0, 1, 1], [1, 1, 2]]),
                ("06 17 29 35 48", [[1, 0, 2], [1, 1, 1]]),
            ]:
                opts.append("Start with " + p + ".")
                r = [[sum(single((p, a, b, c)) for c in E) for b in H] for a in E]
                assert r == t and sum(map(sum, r)) == 6
                assert all(any(single((p, a, b, c)) for b in H) for a, c in product(E, repeat=2))
                if all(max(u) == 2 for u in r):
                    ans.append(opts[-1])
            return check(opts, ans)
        if key == "paper4-finitehorizonmix":

            def fixed(M, h, p):
                a, b, c, d = (h[int(j)] for j in M)
                return min(c + (a - c) * p, d + (b - d) * p)

            def value(M, h):
                a, b, c, d = (h[int(j)] for j in M)
                p = [F(0), F(1)]
                if a - b - c + d:
                    p.append((d - c) / (a - b - c + d))
                return max(fixed(M, h, x) for x in p if 0 <= x <= 1)

            H = [[F(0)] * 5 + [F(1), F(0)]]
            for i in range(4):
                H.append([value(M, H[-1]) for M in ["6116", "4541", "4351", "5305", "2226"]] + [F(1), F(0)])
            assert [h[:5] for h in H[1:]] == [
                [0, 0, 0, F(1, 2), 0],
                [0, 0, F(1, 3), F(2, 3), 0],
                [0, 0, F(2, 5), F(3, 4), F(1, 3)],
                [0, F(1, 3), F(9, 17), F(4, 5), F(2, 5)],
            ]
            ps = [F(1, 4), F(1, 2), F(3, 4)]
            opts = ["Play a=0 with probability " + str(p) + "." for p in ps]
            a, b, c = [[fixed("1240", h, p) for p in ps] for h in H[2:]]
            assert (
                a == [0] * 3 and b == [F(1, 10), F(1, 6), F(1, 12)] and c == [F(9, 68), F(9, 34), F(7, 20)]
            )
            return check(opts, [o for o, v in zip(opts, c) if v == max(c)])

        if key == "paper4-mergerqueries":
            w = list(map(int, "000202111022210002221220020202222021"))
            cells = ["02", "03", "24", "34", "42", "43", "44"]

            def connected(bits, t):
                p = list(range(36))

                def top(i):
                    while p[i] != i:
                        i = p[i]
                    return i

                def link(i, j):
                    if w[i] <= t and w[j] <= t:
                        p[top(i)] = top(j)

                for i in range(36):
                    if i % 6 < 5:
                        link(i, i + 1)
                    if i < 30:
                        link(i, i + 6)
                    if i % 6 < 5 and i < 30:
                        a = "%d%d" % divmod(i, 6)
                        if a in cells and bits[cells.index(a)]:
                            link(i + 1, i + 6)
                        else:
                            link(i, i + 7)
                return top(0) == top(33)

            allbits = frozenset(product((0, 1), repeat=7))
            L, U = [frozenset(b for b in allbits if connected(b, t)) for t in (0, 1)]
            assert L < U and (len(L), len(U)) == (8, 72)
            yes = U - L

            def children(S, i):
                F = frozenset(b for b in S if b[i])
                return S - F, F

            @lru_cache(None)
            def depth(S):
                if S <= yes or S.isdisjoint(yes):
                    return 0
                return 1 + min(max(map(depth, ch)) for i in range(7) for ch in [children(S, i)] if all(ch))

            opts = []
            ans = []
            for x, want, c in [("34", (1, 3), 32), ("02", (4, 4), 36), ("42", (4, 4), 4)]:
                opts.append("Inspect square " + x + ".")
                i = cells.index(x)
                assert any(b[:i] + (1 - b[i],) + b[i + 1 :] not in yes for b in yes)
                ch = children(allbits, i)
                d = tuple(map(depth, ch))
                assert d == want and len(ch[1] & yes) == c
                if max(d) <= 3:
                    ans.append(opts[-1])
            return check(opts, ans)
        if key == "paper4-rainbowcommit":
            words = "11000 00110 01010 01101 10011 00111 01011 10010 01001 00000 11100".split()
            cases = [
                (2, "0000 0001 0101 1001 1010 1011 1110"),
                (8, "0000 0001 0110 1001 1010 1011 1110"),
                (9, "0000 0001 1001 1010 1011 1110 1111"),
            ]
            opts = []
            ans = []
            for k, target in cases:
                opts.append("Put colors 1 and %d on cycle 0." % k)
                assert words[1][0] == words[k][0] == "0"
                free = set(range(11)) - {1, k}

                def slack(s):
                    return min(
                        sum(any(words[j][i + 1] == s[i] for i in t) for j in free) - 2 * n
                        for n in range(1, 5)
                        for t in combinations(range(4), n)
                    )

                scores = {"".join(s): slack(s) for s in product("01", repeat=4)}

                def missing(n):
                    return {
                        (i + 1, a + b)
                        for i in range(4)
                        for a, b in product("01", repeat=2)
                        if not any(v >= n and s[i] == a and s[(i + 1) % 4] == b for s, v in scores.items())
                    }

                assert not missing(0)
                assert sorted(s for s, v in scores.items() if v >= 1) == target.split()
                m = missing(1)
                assert m == {2: set(), 8: {(2, "10")}, 9: {(1, "01"), (2, "10")}}[k]
                if not m:
                    ans.append(opts[-1])
            return check(opts, ans)
        if key == "paper4-irrevocablerepair":
            forbidden = [
                frozenset(map(int, w)) for w in "478 089 126 278 349 019 028 259 347 469 258 168".split()
            ]
            orig = frozenset(range(5))
            incoming = frozenset(range(5, 10))

            @lru_cache(None)
            def nextsets(S, x):
                return [
                    T for i in S & orig for T in [(S | {x}) - {i}] if not any(f <= T for f in forbidden)
                ]

            @lru_cache(None)
            def online(S, rem):
                return len(rem) == 2 or all(any(online(T, rem - {x}) for T in nextsets(S, x)) for x in rem)

            def offline(S, p):
                return not p or any(offline(T, p[1:]) for T in nextsets(S, p[0]))

            opts = []
            ans = []
            for i, v, w in [
                (4, [4, 2, 4, 2, 2], [3, 2, 4, 2, 2]),
                (1, [4, 4, 2, 2, 2], [3, 3, 1, 0, 1]),
                (3, [4, 2, 4, 2, 2], [3, 0, 2, 0, 0]),
            ]:
                opts.append("Delete %d now." % i)
                S = orig - {i}
                assert all(offline(S, p) for p in permutations(incoming, 3))
                a = [len(nextsets(S, x)) for x in sorted(incoming)]
                b = [sum(online(T, incoming - {x}) for T in nextsets(S, x)) for x in sorted(incoming)]
                assert a == v and b == w
                if min(b) > 0:
                    ans.append(opts[-1])
            return check(opts, ans)
        if key == "paper4-factorrepair":
            A = "567 134 046 017 358 248 127 356 028".split()

            def gen(p):
                if len(p) == 9:
                    yield p
                    return
                for j in A[len(p)]:
                    if j not in p:
                        yield from gen(p + j)

            P = set(gen(""))
            assert len(P) == 50

            def good(p):
                E = [set() for _ in range(18)]
                for i, a in enumerate(A):
                    for j in a:
                        if j != p[i]:
                            E[i].add(int(j) + 9)
                            E[int(j) + 9].add(i)
                assert all(len(s) == 2 for s in E)
                seen = {0}
                todo = [0]
                while todo:
                    t = E[todo.pop()] - seen
                    seen.update(t)
                    todo.extend(t)
                return len(seen) == 18

            H = {p for p in P if good(p)}
            assert len(H) == 28
            near = {p: {q for q in P if 2 <= sum(i != j for i, j in zip(p, q)) <= 3} for p in P}
            opts = []
            ans = []
            for p, target in [
                ("514038762", [1, 1, 1, 1, 1, 2, 2, 1, 2]),
                ("610754238", [1, 1, 2, 3, 1, 1, 1, 1, 2]),
                ("746038152", [1, 2, 1, 1, 2, 1, 1, 3, 1]),
            ]:
                assert p in H
                opts.append("Start with " + p + ".")

                def reach(i):
                    ok = {q for q in P if q[i] != p[i]}
                    S = ok & H
                    for k in range(1, len(P) + 1):
                        if S & near[p]:
                            return k
                        step = {q for q in ok if near[q] & S} - S
                        if not step:
                            break
                        S |= step
                    return None

                d = [reach(i) for i in range(9)]
                assert d == target and d.count(1) == 6
                if max(d) <= 2:
                    ans.append(opts[-1])
            return check(opts, ans)
        raise ValueError("Unknown paper decision " + key)

    return verify


def _ap2():
    """Exact finite proof searches for reasoning under a fixed rule of inference."""
    from collections import Counter, defaultdict, deque
    from math import isqrt, comb
    from itertools import product, combinations, combinations_with_replacement
    from functools import lru_cache
    from fractions import Fraction as F

    def average(t):
        def ops(t):
            for i, j in combinations(sorted(set(t)), 2):
                if (i + j) % 2:
                    continue
                z = list(t)
                z.remove(i)
                z.remove(j)
                yield (i, j), tuple(sorted(z + [(i + j) // 2] * 2))

        @lru_cache(None)
        def cost(t):
            if t[0] == t[-1]:
                return 0
            return 1 + min((cost(x) for _, x in ops(t)), default=999)

        return {a: (1 + cost(x), len(list(ops(x))), len(set(x))) for a, x in ops(t)}

    def compress(t, n):
        h = 10**12

        @lru_cache(None)
        def bounds(i):
            # h^2 sqrt(i/n) bracketed by floor u and u+1
            u = isqrt(i * h**4 // n)
            return isqrt(max(0, h * h - u - 1)), isqrt(h * h - u) + 1

        def inc(a, b):
            l = sum(bounds(x)[0] for x in a)
            u = sum(bounds(x)[1] for x in b)
            if l > u:
                return True
            assert sum(bounds(x)[1] for x in a) < sum(bounds(x)[0] for x in b), (n, a, b)
            return False

        def ops(s):
            for i, j in set(combinations(s, 2)):
                z = list(s)
                z.remove(i)
                z.remove(j)
                moves = [(max(0, i + j - n), min(n, i + j))]
                if not (i + j) % 2:
                    moves.append(((i + j) // 2,) * 2)
                for m in moves:
                    if m != (i, j) and inc(m, (i, j)):
                        yield (i, j, m), tuple(sorted(z + list(m)))

        goal = (0,) * (len(t) - 3) + (2 * n // 3,) * 3

        @lru_cache(None)
        def cost(t):
            if t == goal:
                return 0
            return 1 + min((cost(x) for _, x in ops(t)), default=999)

        return {k: (1 + cost(s), len(list(ops(s)))) for k, s in ops(t)}

    def poly(coeffs):
        # In barycentric variables 0,1,2. Return ordinary homogeneous coefficients.
        d = Counter()

        def add(forms, c):
            for idx in product(range(3), repeat=4):
                z = c
                for i, f in zip(idx, forms):
                    z *= f[i]
                d[tuple(idx.count(i) for i in range(3))] += z

        xs = list(zip(*coeffs))
        for i in range(3):
            a, b, c = xs[i:] + xs[:i]
            add([a] * 4, 1)
            add([a, a, b, b], 11)
            add([a, a, a, b], -6)
            add([a, a, b, c], -6)
        return tuple(d[k] for k in sorted(d))

    powers = sorted((i, j, 4 - i - j) for i in range(5) for j in range(5 - i))

    def converter(i, j):
        # replace vertex i by (i+j)/2, multiply by 16 to stay integral
        out = []
        for a, p in enumerate(powers):
            for k in range(p[j] + 1):
                n = list(p)
                n[j] -= k
                n[i] += k
                out.append((a, powers.index(tuple(n)), comb(p[j], k) * 2 ** (4 - p[i] - k)))
        return out

    cuts = {(i, j): converter(i, j) for i, j in product(range(3), repeat=2) if i != j}

    def halved(s, i, j):
        y = [0] * 15
        for a, b, c in cuts[i, j]:
            y[b] += c * s[a]
        return tuple(y)

    def subdivision(points, depth):
        @lru_cache(None)
        def cost(s, h):
            if min(s) >= 0:
                return 1
            if not h:
                return 999
            return min(sum(cost(z, h - 1) for z in halves(s, i, j)) for i, j in combinations(range(3), 2))

        def halves(s, i, j):
            return (halved(s, i, j), halved(s, j, i))

        s = poly(points)
        return {
            (i, j): (sum(cost(z, depth - 1) for z in hh), *[sorted(sum(x < 0 for x in z) for z in hh)])
            for i, j in combinations(range(3), 2)
            for hh in [halves(s, i, j)]
        }

    def fractions(s, bmax):
        @lru_cache(None)
        def probes(a, b):
            # identify m in [a,b], question m<=p^2/q^2 using nonintegral p/q
            d = {}
            for q in range(2, bmax + 1):
                for p in range(isqrt(a * q * q) + 1, isqrt(b * q * q) + 1):
                    if p % q:
                        d.setdefault(p * p // (q * q), (p, q))
            return d

        @lru_cache(None)
        def cost(a, b):
            if a >= b:
                return 0
            return min(
                (q + max(cost(a, m), cost(m + 1, b)) for m, (p, q) in probes(a, b).items()), default=9999
            )

        a, b = s
        return {
            (p, q): (q + max(cost(a, m), cost(m + 1, b)), m, cost(a, m), cost(m + 1, b))
            for m, (p, q) in probes(a, b).items()
        }

    def lattice(k, w, h, s, t):
        delta = [(u, v) for u in range(-k, k + 1) for v in range(-k, k + 1) if u * u + v * v == k * k]

        def nbr(p):
            return [(p[0] + u, p[1] + v) for u, v in delta if 0 <= p[0] + u <= w and 0 <= p[1] + v <= h]

        d = {t: 0}
        qs = deque([t])
        while qs:
            z = qs.popleft()
            for x in nbr(z):
                if x in d:
                    continue
                d[x] = 1 + d[z]
                qs.append(x)
        return {
            x: (1 + d.get(x, 999), len(nbr(x)), (x[0] - t[0]) ** 2 + (x[1] - t[1]) ** 2) for x in nbr(s)
        }

    def chain(s, target, h):
        def choices(t):
            return sorted(
                {
                    i + j
                    for i, j in combinations_with_replacement(t, 2)
                    if i + j > max(t) and i + j <= target
                }
            )

        def ways(t, h):
            if t[-1] == target:
                return 1
            if not h or t[-1] * 2**h < target:
                return 0
            return sum(ways(t + (x,), h - 1) for x in choices(t))

        return {x: (ways(s + (x,), h - 1), len(choices(s + (x,)))) for x in choices(s)}

    def verify(q):
        tag = q["id"].split("-", 1)[1]
        if tag == "midpoint-proof":
            d = average((2, 6, 8, 11, 12, 12, 14, 15))
            assert [d[k][0] for k in ((2, 8), (6, 12), (8, 14))] == [6, 7, 8]
            best = "Average indices 2 and 8."
        elif tag == "monotone-concentration":
            d = compress((2, 3, 3, 4, 6, 8, 10, 12), 24)
            assert [d[i, j, (0, i + j)] for i, j in ((4, 12), (6, 12), (4, 10))] == [
                (5, 17),
                (6, 17),
                (6, 17),
            ]
            best = "Merge 4 and 12 into 0 and 16."
        elif tag == "quartic-subdivision":
            pts = ((2, 2, 6), (3, 2, 5), (2, 8, 0))
            s = poly(pts)
            assert sum(x < 0 for x in s) == 3
            assert all(
                halved(s, i, j)
                == poly(
                    [tuple(a + b for a, b in zip(pts[z], pts[j] if z == i else pts[z])) for z in range(3)]
                )
                for i, j in cuts
            )
            d = subdivision(pts, 4)
            assert [d[k] for k in ((0, 2), (0, 1), (1, 2))] == [(7, [1, 6]), (10, [2, 3]), (9, [2, 4])]
            best = "Bisect edge UW."
        elif tag == "radical-comparisons":
            d = fractions((33, 52), 15)
            assert [d[p, 7] for p in (48, 43, 45)] == [(38, 47, 31, 29), (43, 37, 25, 36), (43, 41, 31, 36)]
            best = "Compare with 48/7 first."
        elif tag == "bounded-lattice-route":
            d = lattice(13, 25, 22, (10, 4), (16, 6))
            assert [d[k][:2] for k in ((5, 16), (10, 17), (15, 16))] == [(4, 6), (6, 6), (6, 6)]
            best = "Go to (5,16)."
        elif tag == "polynomial-blocks":
            d = chain((1, 2, 3, 6, 12, 24, 48, 96, 192), 2004, 6)
            assert [d[i][0] for i in (216, 240, 288)] == [2, 0, 0]
            best = "Append the block of index 216."
        else:
            raise ValueError(tag)
        assert q["options"][q["gold"]] == best

    return verify


def _ar2():
    """Transport, symmetries and quadratic invariants."""
    from math import comb, gcd
    from fractions import Fraction as F
    from itertools import product, combinations
    from functools import lru_cache

    def chord(points, word):
        a, b, c, d = 1, 0, 0, 1
        for i in word:
            p, q = points[int(i)]
            a, b, c, d = q * a + (p - 5) * c, q * b + (p - 5) * d, (p + 5) * a - q * c, (p + 5) * b - q * d
        g = gcd(a, b, c, d)
        return a // g, b // g, c // g, d // g

    def parity_fail(S):
        def shift(j):
            return sum(comb(j, i) for i in S if i < j) % 2

        return [j for j in range(16) if shift(j) != shift(31 - j)]

    @lru_cache(None)
    def tile_weights():
        sh = [(0, 1), (1, 1), (1, 0), (2, 0)]
        types = [sh, [(y, -x) for x, y in sh], [(x, -y) for x, y in sh], [(-y, -x) for x, y in sh]]

        def form(t):
            return sum(1 << ((x % 4) * 4 + y % 4) for x, y in t)

        m = [[form([(x + i, y + j) for x, y in u]) for i, j in product(range(4), repeat=2)] for u in types]
        return [
            w
            for w in range(65536)
            if all(all(bin(w & k).count("1") % 2 == n // 2 for k in mm) for n, mm in enumerate(m))
        ]

    def retile(t):
        a, b = t
        p = [
            (x + 2 * int(a[2 * (x % 2) + y % 2])) % 4 * 4 + (y + 2 * int(b[2 * (x % 2) + y % 2])) % 4
            for x, y in product(range(4), repeat=2)
        ]
        wp = [sum(((w >> i) & 1) << j for j, i in enumerate(p)) for w in tile_weights()]
        return sum(w in tile_weights() for w in wp)

    def energies(s):
        a, b = [[{"+": 1, "-": -1, "0": 0}[c] for c in t] for t in ("++000--000", s)]

        def dot(x, y):
            return sum(i * j for i, j in zip(x, y))

        assert dot(a, b) == 0 and dot(a, a) == dot(b, b) == 4 and sum(a) == sum(b) == 0

        def ref(x):
            return tuple(t - F(dot(a, x) * i + dot(b, x) * j, 2) for t, i, j in zip(x, a, b))

        def e(x):
            return dot(x, x) ** 2 - dot(x, x[1:] + x[:1]) ** 2

        def c(x):
            return dot(x, x[1:] + x[:1])

        def test(I):
            x = tuple(int(i in I) for i in range(10))
            return e(x), e(ref(x)), c(x), c(ref(x))

        assert all(test([i]) == (1, 1, 0, 0) for i in range(10))
        return [(I, test(I)) for I in combinations(range(10), 2) if test(I)[2] != test(I)[3]]

    def face(P, Q, U):
        def dot(x, y):
            return sum(i * j for i, j in zip(x, y))

        k = F(1 - dot((P[0] - Q[0], P[1] - Q[1]), (P[0] - Q[0], P[1] - Q[1])), 2)
        n = (P[1] - Q[1], Q[0] - P[0])
        t = k / dot(n, U)
        Y = tuple(t * v for v in n)

        def inv(c):
            x = tuple(Y[i] + c * U[i] for i in range(2))
            return tuple(a / dot(x, x) for a in x)

        return [inv(c) for c in (0, 1, -1)]

    def verify(q):
        tag = q["id"].split("-", 1)[1]
        if tag == "circle-involutions":
            pts = [(0, 1), (4, 1), (2, 1), (3, 1), (2, -3), (1, 4), (-3, -1)]
            matrices = [chord(pts, w) for w in ("0416532", "0412653", "0421635")]
            assert [a + d for a, b, c, d in matrices] == [0, 15, 25]
            assert all(a * d > b * c for a, b, c, d in matrices)
            best = "Continue with 1,6,5,3,2."
        elif tag == "translated-parity":
            assert [
                parity_fail(w)
                for w in (
                    (5, 8, 10, 14, 18, 24, 27, 28),
                    (7, 8, 11, 15, 16, 19, 23, 27),
                    (4, 7, 16, 21, 23, 27, 29, 30),
                )
            ] == [[], [8, 15], [2, 4]]
            best = "Track positions 5,8,10,14,18,24,27,28."
        elif tag == "tile-pullbacks":
            assert len(tile_weights()) == 16
            assert [retile(t) for t in (("0011", "1100"), ("0101", "1001"), ("0110", "1010"))] == [16, 0, 0]
            best = "Pull back by the shifts (0011,1100)."
        elif tag == "wedge-isometry":
            good, bad1, bad2 = [energies(s) for s in ("00+0-00-0+", "00+0+00-0-", "00+0-00+0-")]
            assert not good and all(dict(v)[0, 9][:2] == (3, 4) for v in (bad1, bad2))
            best = "Use 00+0-00-0+ for b."
        elif tag == "moving-midpoint":
            p = (F(-3, 5), F(4, 5))
            r = (F(-4, 5), F(-3, 5))
            y, z, h = [face(p, r, u) for u in ((1, 0), (0, 1), (F(3, 5), F(4, 5)))]
            assert [
                all(3 * i + 4 * j == 5 * v for i, j, v in zip(x, w, u)) for x, w, u in zip(y, z, h)
            ] == [True, False, False]
            best = "Invert the vector 2Nₐ−U."
        else:
            raise ValueError(tag)
        assert q["options"][q["gold"]] == best

    return verify


def _lg2():
    """Exact independent checks of the three actions in each new Lean adaptation."""
    from collections import Counter, defaultdict
    from fractions import Fraction as F
    from functools import lru_cache
    from itertools import combinations, product, permutations
    from math import comb, gcd, isqrt

    def _unit_schur_order():
        M = (
            (1, 0, -1, 0, 0, -1),
            (0, 0, 0, -1, -1, 2),
            (-1, 0, -2, -1, 0, -1),
            (0, -1, -1, 1, 1, -2),
            (0, -1, 0, 1, 1, -1),
            (-1, 2, -1, -2, -1, -1),
        )

        def pivots(order):
            A = M
            idx = list(range(1, 7))
            for i in order:
                j = idx.index(i)
                d = A[j][j]
                if abs(d) != 1:
                    break
                yield d
                I = [x for x in range(len(A)) if x != j]
                A = [[A[x][y] - d * A[x][j] * A[j][y] for y in I] for x in I]
                idx.remove(i)

        out = {}
        for i in (1, 4, 5):
            paths = {p: tuple(pivots(p)) for p in permutations(range(1, 7)) if p[0] == i}
            assert len({p[1] for p, v in paths.items() if len(v) >= 2}) == 2
            assert max(map(len, paths.values())) == {1: 3, 4: 3, 5: 6}[i]
            if i == 5:
                assert paths[5, 2, 6, 3, 4, 1] == (1, -1, -1, -1, 1, 1)
            out[f"Pivot on coordinate {i}."] = any(len(v) == 6 for v in paths.values())
        return out

    def _forced_triple_colors():
        D = set(range(1, 9)) | {12}
        triples = [{x, y, x + y} for x, y in combinations(sorted(D), 2) if x + y in D]

        # Apply all consequences simultaneously until fixed, checking both colors.
        def closure(red, blue):
            while not red & blue:
                a = red.union(*(t - blue for t in triples if len(t & blue) >= 2))
                b = blue.union(*(t - red for t in triples if len(t & red) >= 2))
                if any(t <= red or t <= blue for t in triples):
                    return None
                if a == red and b == blue:
                    return red, blue
                red, blue = a, b

        def kids(r, b, i):
            return closure(r | {i}, b), closure(r, b | {i})

        @lru_cache(None)
        def splits(s):
            if s is None:
                return 0
            r, b = s
            return min((1 + sum(map(splits, kids(r, b, i))) for i in D - r - b), default=100)

        out = {}
        for i in (2, 3, 6):
            states = kids(frozenset([12]), frozenset(), i)
            assert all(len(D - r - b) == 7 for r, b in states)
            if i != 3:
                partial = [
                    [j for j in sorted(D - r - b) if kids(r, b, j).count(None) == 1] for r, b in states
                ]
                assert partial == {2: [[3, 5], [3, 5, 6, 7]], 6: [[1, 5, 7], [1, 2, 5, 7]]}[i]
            costs = list(map(splits, states))
            assert costs == ([2, 1] if i == 3 else [2, 2])
            out[f"Split on {i}."] = 1 + sum(costs) <= 4
        return out

    def _adjacent_factor_depth():
        start = (7, 6, 3, 4, 5, 1, 8, 2)

        def choices(p):
            inv = [i for i in range(1, 8) if p[i - 1] > p[i]]
            for r in range(1, 5):
                for c in combinations(inv, r):
                    if any(i + 1 in c for i in c):
                        continue
                    a = list(p)
                    for i in c:
                        a[i], a[i - 1] = a[i - 1], a[i]
                    yield c, tuple(a)

        def lower(p):
            return max(sum((j - i) * (b - a) < 0 for j, b in enumerate(p)) for i, a in enumerate(p))

        @lru_cache(None)
        def depth(p):
            return 1 + min((depth(q) for _, q in choices(p)), default=-1)

        out = {}
        for I in [(1, 5), (2, 5), (5, 7)]:
            s = dict(choices(start))[I]
            assert lower(s) == 6 and any(len(J) == 3 and lower(t) == 5 for J, t in choices(s))
            out["Swap at {" + ",".join(map(str, I)) + "}."] = depth(s) <= 6
        p = start
        for I in [(2, 5), (1, 3, 7), (2, 4, 6), (3, 5), (2, 4, 6), (1, 3, 5), (2, 6)]:
            p = dict(choices(p))[I]
        assert p == tuple(range(1, 9))
        return out

    def _cut_improvement_trap():
        E = "01 02 04 07 14 15 16 17 25 26 34 36 45 47".split()
        score = {s: sum(((s >> int(i)) ^ (s >> int(j))) & 1 for i, j in E) for s in range(256)}

        def next_masks(s):
            return [t for i in range(8) for t in [s ^ (1 << i)] if score[t] > score[s]]

        @lru_cache(None)
        def terminal(s):
            return set().union(*(terminal(t) for t in next_masks(s))) or {s}

        assert score[56] == 6 and max(score.values()) == 11
        assert terminal(60) == {30, 142}
        out = {}
        for i in (1, 2, 7):
            s = 56 ^ (1 << i)
            assert score[s] == 7 and list(map(score.get, next_masks(s))) == [8, 8, 8]
            values = {score[t] for t in terminal(s)}
            assert 11 in values
            out[f"Flip vertex {i}."] = min(values) >= 11
        return out

    def _alternating_descent():
        def replies(y):
            return [x for x in (y - 1, y + 1) if x >= 1]

        @lru_cache(None)
        def wins(n, d):
            if n == 3:
                return True
            if not d:
                return False
            return any(
                y == 3 or all(wins(z, d - 1) for z in replies(y))
                for y in [3 * n] + [n // a for a in (2, 4) if n % a == 0]
            )

        W = {3}
        for size in [4, 6, 10, 16, 24, 32, 44, 63, 83]:
            Y = {y for x in W for y in replies(x) if set(replies(y)) <= W} | {3}
            W |= {m * y for m in (2, 4) for y in Y} | {y // 3 for y in Y if y % 3 == 0}
            assert len(W) == size
        assert W & {23, 25, 11, 13, 143, 145} == {23, 25, 11}
        assert all((z in W) == wins(z, 9) for z in (23, 25, 11, 13, 143, 145))
        return {
            k: all(wins(z, 9) for z in replies(y))
            for k, y in [("Divide by 2.", 24), ("Divide by 4.", 12), ("Multiply by 3.", 144)]
        }

    def _word_lemma_sharing():
        def canon(w):
            r = w.translate(str.maketrans("AB", "BA"))
            return min(w, r, w[::-1], r[::-1])

        def free(w):
            return w == w[::-1] or all(x != y for x, y in zip(w, w[1:]))

        def branches(w):
            return {
                i + 1: tuple(canon(w[:i] + w[i + d :]) for d in (1, 2))
                for i in range(len(w) - 1)
                if w[i] == w[i + 1]
            }

        @lru_cache(None)
        def tree(w):
            return 0 if free(w) else 1 + min(sum(map(tree, p)) for p in branches(w).values())

        # Enumerate possible sets of expanded lemmas, charging their union once.
        @lru_cache(None)
        def plans(w):
            if free(w):
                return {frozenset()}
            return {a | b | {w} for u, v in branches(w).values() for a in plans(u) for b in plans(v)}

        out = {}
        for i in (2, 4, 6):
            u, v = branches("AAABBAAB")[i]
            assert 1 + tree(u) + tree(v) == 14
            m = 1 + min(len(a | b) for a in plans(u) for b in plans(v))
            assert m == {2: 7, 4: 8, 6: 9}[i]
            out[f"Expand positions {i} and {i + 1}."] = m <= 7
        return out

    def _paired_integral_cutoff():
        def passes(a, b, B, C):
            rem = F(35, 3) - F(B, a) - F(C, b)
            return rem >= 0 and rem**2 >= a * a + b * b

        u, v = F(447, 1000), F(668, 1000)
        assert u * u * 5 < 1 and v**4 * 5 < 1
        out = {}
        for a in (5, 6, 7):
            assert passes(a, 1, 31, 0) and passes(a, 5, 0, 15)
            lower = 2 * a * u + F(22, a) + 4 * v
            valid = passes(a, F(5, 2), 22, 4)
            if not valid:
                assert lower > F(35, 3)
            out[f"Take a={a}."] = valid
        return out

    def _triangle_cone_splits():
        # Form the numerator by multiplying out all factors as sums of variables.
        P = defaultdict(int)
        X = ((1, 2), (2, 0), (0, 1))

        def term(c, t):
            for row in product(*map(X.__getitem__, t)):
                P[tuple(row.count(i) for i in range(3))] += c

        for i, r in enumerate((6, 5, 6)):
            j, k = (i + 1) % 3, (i + 2) % 3
            for v, b in ((i, -1), (j, 2), (k, 2)):
                for p, q in combinations(range(3), 2):
                    term(r * b, [v, v, j, k, p, q])
            term(-(49, 48, 48)[i], [0, 1, 2, i, i, i])

        def gap(f, i, j):
            g = defaultdict(int)
            for e, v in f.items():
                for k in range(e[i] + 1):
                    y = list(e)
                    y[i] -= k
                    y[j] += k
                    g[tuple(y)] += v * comb(e[i], k)
            return g

        def cases(f):
            return [(gap(f, i, j), gap(f, j, i)) for i, j in combinations(range(3), 2)]

        def cost(f, h):
            if min(f.values()) >= 0:
                return 0
            if not h:
                return 100
            return 1 + min(sum(cost(t, h - 1) for t in row) for row in cases(f))

        assert [[sum(v < 0 for v in g.values()) for g in row] for row in cases(P)] == [
            [1, 5],
            [7, 7],
            [6, 1],
        ]
        rows = [[cost(g, 2) for g in row] for row in cases(P)]
        assert rows == [[1, 3], [2, 102], [2, 1]]
        return {
            f"Compare {i} and {j}.": 1 + sum(row) <= 4 for (i, j), row in zip(combinations("xyz", 2), rows)
        }

    def _diagonal_crossing_proof():
        def crossing(board):
            edges = defaultdict(set)
            for i, v in enumerate(board):
                if v < 0:
                    continue
                x, y = i % 3, i // 3
                a, b = (x, y + v), (x + 1, y + 1 - v)
                edges[a].add(b)
                edges[b].add(a)
            for k in (0, 1):
                seen = {v for v in edges if v[k] == 0}
                while seen:
                    if any(v[k] == 3 for v in seen):
                        return True
                    other = set.union(seen, *(edges[v] for v in seen))
                    if other == seen:
                        break
                    seen = other
            return False

        def kids(s, i):
            return [s[:i] + (b,) + s[i + 1 :] for b in (0, 1)]

        @lru_cache(None)
        def depth(s):
            if crossing(s):
                return 0
            return 1 + min(max(map(depth, kids(s, i))) for i, b in enumerate(s) if b < 0)

        start = (0, 0) + (-1,) * 7
        table = {i: list(map(depth, kids(start, i))) for i in (2, 3, 6)}
        assert table == {2: [4, 3], 3: [4, 3], 6: [3, 3]}
        return {f"Inspect {'ABCDEFGHI'[i]}.": max(row) <= 3 for i, row in table.items()}

    def _prod(X, Y):
        return [[sum(a * b for a, b in zip(r, c)) for c in zip(*Y)] for r in X]

    def _tr(X):
        return list(map(list, zip(*X)))

    def _rational_root_forms():
        # For each chain length s, the induced pairing on the primitive quotient
        # ker N^s / (ker N^(s-1) + N ker N^(s+1)) has transpose sign
        # sign(H)*sign(adjoint)^(s-1). Alternating quotients need even dimension.
        # Pair anti-diagonals on repeated blocks to realize any required sign.
        def partitions(n, m):
            if n == 0:
                yield ()
            for k in range(1, min(n, m) + 1):
                for p in partitions(n - k, k):
                    yield (k,) + p

        forms = {
            (-1, 1): "Seek H with Hᵀ=−H and NᵀH=HN.",
            (-1, -1): "Seek H with Hᵀ=−H and NᵀH=−HN.",
            (1, -1): "Seek H with Hᵀ=H and NᵀH=−HN.",
        }
        fails = defaultdict(set)
        for m in range(2, 17, 2):
            for p in partitions(m, m):
                ranks = [sum(max(0, s - j) for s in p) for j in range(m + 1)]
                root = all(r % 2 == 0 for r in ranks)
                assert root == all(v % 2 == 0 for v in Counter(p).values())
                for sign, adj in forms:
                    test = all(sign * adj ** (s - 1) == 1 or r % 2 == 0 for s, r in Counter(p).items())
                    if test != root:
                        fails[sign, adj].add(p)
        assert (4,) in fails[-1, -1] and (3, 1) in fails[1, -1]
        # Matrix witnesses in arbitrary individual chain lengths, including 1,3,4.
        for n in range(1, 17):
            J = [[int(j == i + 1) for j in range(n)] for i in range(n)]
            A = [[int(i + j == n - 1) * (-1) ** i for j in range(n)] for i in range(n)]
            assert _prod(_tr(J), A) == [[-v for v in r] for r in _prod(A, J)]
            assert _tr(A) == [[v * (-1) ** (n - 1) for v in r] for r in A]
            R = [[abs(v) for v in r] for r in A]
            assert _prod(_tr(J), R) == _prod(R, J)
        # All lengths impose even multiplicity iff the sign is negative
        # on both parity classes. Counterexamples above respect even total size.
        return {action: (s == s * a == -1 and not fails[s, a]) for (s, a), action in forms.items()}

    def _laurent_branch_orders():
        def mult(f, g):
            p = defaultdict(int)
            for i, a in f.items():
                for j, b in g.items():
                    p[i + j] += a * b
            return {k: v for k, v in p.items() if v}

        z = {1: 1, -1: 1}
        t = mult(z, z)

        def odd(q, r, s):
            p = {0: 1}
            for _ in range(r):
                p = mult(p, z)
            for x, n in [(4, q // 2), (1, s)]:
                for _ in range(n):
                    p = mult(p, {2: 1, -2: 1, 0: 2 - x})
            return p

        assert t == {2: 1, -2: 1, 0: 2}
        B = {7: 1, -7: 1, 5: 2, -5: 2, 1: -3, -1: -3}
        # For even first and odd second bounds, the set of odd parts is exactly
        # the principal C[z^2]-module generated by odd(q,r,s).
        return {
            f"Require orders at least ({q},{r},{s}).": odd(q, r, s) == B
            for q, r, s in [(2, 3, 1), (4, 1, 1), (2, 1, 2)]
        }

    def _cycle_class_symmetries():
        # Reconstruct each map from f(0),f(1) via f(x+1)=f(x)+f(1)-f(0).
        group = set()
        for b, c in product(range(18), repeat=2):
            f = [b, c]
            for _ in range(16):
                f.append((f[-1] + c - b) % 18)
            if len(set(f)) == 18 and (5 * b + f[3]) % 18 == 3:
                group.add(tuple(f))

        def mul(f, g):
            return tuple(f[i] for i in g)

        def iso(f):
            # Center the mod-9 action at 2, identify its reduced translations
            # and signs with permutations of three letters.
            a = (f[1] - f[0]) % 9
            x = next(j for j in range(6) if 2**j % 9 == a)
            h = (f[2] - 2) % 9
            assert h % 3 == 0
            return (f[0] % 2, x % 3, tuple((a * j + h // 3) % 3 for j in range(3)))

        assert len(group) == len(set(map(iso, group))) == 36
        for f, g in product(group, repeat=2):
            i, j, s = iso(f)
            a, b, t = iso(g)
            assert iso(mul(f, g)) == ((i + a) % 2, (j + b) % 3, mul(s, t))
        center = sum(all(mul(f, g) == mul(g, f) for g in group) for f in group)
        assert center == 6
        return {
            "Identify G with C₆ × S₃.": center == 6,
            "Identify G with S₃ × S₃.": center == 1,
            "Identify G with the symmetry group of a regular 18-gon.": center == 2,
        }

    def _centroid_reflection_group():
        def jump(j):
            p = [[F(i == k) for k in (1, 2, 3)] for i in range(4)]
            p[j] = [2 * (1 - x) / 3 - x for x in p[j]]
            return _tr([[a - b for a, b in zip(v, p[0])] for v in p[1:]])

        # On sum-zero label space the normals are centered coordinate vectors.
        normals = [[4 * int(i == j) - 1 for j in range(4)] for i in range(4)]
        gram = _prod(normals, _tr(normals))
        assert gram == [[12 if i == j else -4 for j in range(4)] for i in range(4)]
        assert F(2 * gram[0][1], gram[0][0]).denominator != 1
        # Independent first three normals certify distinct rotation axes.
        assert (12 - 4 * 2) * (12 + 4) ** 2 != 0
        moves = [_prod(jump(i), jump(j)) for i, j in permutations(range(4), 2)]
        out = {}
        for c, txt in [(1, "I+uuᵀ"), (F(-1, 4), "I−uuᵀ/4"), (F(1, 3), "I+uuᵀ/3")]:
            K = [[int(i == j) + c for i in range(3)] for j in range(3)]
            out[f"Use SO({txt})."] = all(_prod(_tr(L), _prod(K, L)) == K for L in moves)
        return out

    def _recurrence_reboxing():
        def step(box, k):
            rows = []
            for u, v in product(*box):
                row = [u, v]
                for _ in range(k):
                    row.append(1 + row[-1] / row[-2])
                rows.append(row[-2:])
            return tuple((min(t), max(t)) for t in zip(*rows))

        def walk(box, remaining, steps):
            if not remaining:
                yield steps, max(abs(t - 2) for b in box for t in b)
            else:
                for k in range(1, min(remaining, 3) + 1):
                    yield from walk(step(box, k), remaining - k, steps + (k,))

        full = dict(walk(((F(1), F(3)), (F(1), F(4))), 10, ()))
        assert full[2, 2, 3, 3] < F(4, 25)
        reduced = {p: c for p, c in full.items() if all(a + b > 3 for a, b in zip(p[1:], p[2:]))}
        assert Counter(p[0] for p in reduced) == {1: 12, 2: 9, 3: 6}
        data = [
            [int(10000 * min(c for p, c in reduced.items() if p[:2] == (i, j))) for j in (1, 2, 3)]
            for i in (1, 2, 3)
        ]
        assert data == [[2458, 2190, 1702], [2053, 1564, 1671], [1642, 1740, 1605]]
        return {
            f"Advance by {i}.": min(c for p, c in full.items() if p[0] == i) <= F(4, 25) for i in (1, 2, 3)
        }

    def _moving_average_cases():
        @lru_cache(None)
        def bound(s):
            lo = hi = (F(0), F(1), F(0), F(1))
            for k in s:
                widths = (k,) if k else (2, 4)
                lo += (min(sum(lo[-w:]) / w for w in widths),)
                hi += (max(sum(hi[-w:]) / w for w in widths),)
            return hi[-1] - lo[-2]

        def both(s, i):
            return [s[:i] + (k,) + s[i + 1 :] for k in (2, 4)]

        @lru_cache(None)
        def cost(s):
            if bound(s) <= F(-1, 64):
                return 0
            return 1 + min(sum(map(cost, both(s, i))) for i, k in enumerate(s) if not k)

        assert max(bound(s) for s in product((2, 4), repeat=5)) == F(-1, 64)
        out = {}
        for i, idx in enumerate("₅₆₇", 1):
            cases = both((0,) * 5, i)
            assert list(map(cost, cases)) == {1: [1, 2], 2: [2, 2], 3: [3, 1]}[i]
            out[f"Split on k{idx}."] = 1 + sum(map(cost, cases)) <= 4
        return out

    def _ternary_product_height():
        # Independent convolution over all ordered triples; None means unreachable.
        seed = {1: 1, 2: 4, 3: 5, 4: 3, 5: 9}
        layers = [seed]
        for d in range(1, 4):
            new = seed.copy()
            for a, b, c in product(layers[-1], repeat=3):
                n = a + b + c
                if 5 < n <= 26:
                    new[n] = max(new.get(n, 0), sum(layers[-1][t] for t in (a, b, c)))
            layers.append(new)
        assert [layers[1][x] for x in range(6, 16)] == [12, 13, 14, 17, 18, 19, 22, 23, 21, 27]
        out = {}
        for p in [(17, 18, 24), (16, 17, 26), (17, 19, 23)]:
            assert sum(p) == 59 and all(i not in layers[1] for i in p)
            assert sum(layers[3][i] for i in p) >= 115
            out["Use (" + ",".join(map(str, p)) + ")."] = sum(layers[2][i] for i in p) >= 115
        return out

    _by_name = dict(locals())

    def verify(q):
        """Independently evaluate all actions and match the unique winner by text."""
        assert q["id"].startswith("lean4-")
        name = q["id"][len("lean4-") :].replace("-", "_")
        outcomes = _by_name["_" + name]()
        assert set(q["options"]) == set("ABC")
        assert len(outcomes) == 3 and set(outcomes) == set(q["options"].values())
        winners = [letter for letter, action in q["options"].items() if outcomes[action]]
        assert winners == [q["gold"]], (name, winners, q["gold"])
        return True

    return verify


def _pp2():
    """Independent, standard-library checks for the decisions in pp2."""
    from collections import Counter
    from fractions import Fraction as F
    from functools import lru_cache
    from itertools import combinations, product, permutations
    from math import isqrt, comb, prod

    def verify(q):
        def checked(opts, good):
            assert len(opts) == len(set(opts)) == 3 and set(opts) == set(q["options"].values()), q["id"]
            assert len(good) == 1 and q["options"][q["gold"]] == good[0], q["id"]
            return True

        def decisions(pat, values, flags):
            opts = [pat % x for x in values]
            return checked(opts, [x for x, a in zip(opts, flags) if a])

        name = q["id"]
        if name == "paper4-lowerflips":
            h = [-45, 14, 13, 15, 22, -99, -21, -97]

            def edges(words):
                return frozenset(tuple(map(int, s)) for s in words.split())

            T = edges("02 05 25 35 57")
            S = edges("14 16 17 24 46")
            boundary = edges("01 12 23 34 45 56 67 07")

            def dd(z):
                return sum(F(h[i], prod(i - j for j in z if i != j)) for i in z)

            @lru_cache(None)
            def step(p):
                e = boundary | p
                d = {}
                for a, b in p:
                    common = [i for i in range(8) if all(tuple(sorted((i, x))) in e for x in (a, b))]
                    assert len(common) == 2
                    c, d1 = common
                    z = sorted((a, b, c, d1))
                    if dd(z) * (c - a) < 0:
                        d[a, b] = p - {(a, b)} | {(c, d1)}
                return d

            assert not step(T)

            @lru_cache(None)
            def dist(p):
                if p == T:
                    return 0
                return 1 + min(map(dist, step(p).values()))

            def pair(x):
                return tuple(map(int, x))

            for rem, ins, want in [
                ("46", "15", [4, 4, 5]),
                ("14", "26", [5, 5, 6]),
                ("24", "13", [5, 6, 6]),
            ]:
                p = step(S)[pair(rem)]
                assert p - S == {pair(ins)} and not T & p and sorted(map(dist, step(p).values())) == want
            s = S
            for x in "46 16 14 24 17 15".split():
                s = step(s)[pair(x)]
            assert s == T
            return decisions(
                "Replace %s.",
                ["46 by 15", "14 by 26", "24 by 13"],
                [dist(step(S)[pair(e)]) <= 5 for e in ["46", "14", "24"]],
            )
        if name == "paper4-pairrelabels":
            E = {"02", "04", "05", "06", "07", "08", "14", "17", "23", "28", "45", "48", "58"}

            @lru_cache(None)
            def step(p):
                N = {
                    a: {b for b in p if b != a and any("".join(sorted((x, y))) in E for x in a for y in b)}
                    for a in p
                }

                def odd(path, b):
                    if b in N[path[-1]]:
                        return len(path) % 2 == 1
                    return any(
                        odd(path + [x], b)
                        for x in N[path[-1]]
                        if x not in path and not any(x in N[z] for z in path[:-1])
                    )

                moves = {}
                for a, b in combinations(sorted(p), 2):
                    if not odd([a], b):
                        moves[a, b] = (len(N[a] ^ N[b]), p - {a, b} | {"".join(sorted(a + b))})
                return all(len(s) == len(p) - 1 for s in N.values()), moves

            @lru_cache(None)
            def cost(p):
                cli, m = step(p)
                return 0 if cli else min((d + cost(z) for d, z in m.values()), default=9999)

            S = frozenset("012345678")
            opts = ["27", "24", "38"]
            yes = []
            for e, w in zip(opts, [{5: 1, 6: 2, 7: 5, 8: 2}, {6: 2, 7: 6, 9: 2}, {6: 6, 7: 2, 8: 2}]):
                d, p = step(S)[1][tuple(e)]
                assert d == 3 and Counter(t + cost(z) for t, z in step(p)[1].values()) == w
                yes.append(d + cost(p) <= 8)
            for e in [("2", "7"), ("1", "3"), ("13", "8"), ("27", "6"), ("267", "4")]:
                _, S = step(S)[1][e]
            assert step(S)[0]
            return decisions("Contract %s.", opts, yes)
        if name == "paper4-schurbranching":
            S = frozenset((1, 2, 3, 4, 6, 7, 10, 11, 12, 14, 15))
            sets = {
                frozenset((x, y, z, u, v))
                for x, y, u, v in product(S, repeat=4)
                if (z := x + y - 2) == u + v and z in S
            }
            W = [w for w in sets if not any(t < w for t in sets)]
            assert len(W) == 38, len(W)

            @lru_cache(None)
            def solve(r, b):
                if any(w <= r or w <= b for w in W):
                    return 0, 1
                ch = [(solve(r | {x}, b), solve(r, b | {x})) for x in S - r - b]
                return min((1 + max(i, k) for (i, j), (k, l) in ch), default=999), min(
                    (j + l for (i, j), (k, l) in ch), default=999
                )

            vals = []
            opts = [12, 7, 14]
            for x in opts:
                u = solve(frozenset((1, x)), frozenset())
                v = solve(frozenset((1,)), frozenset((x,)))
                vals.append((u, v))
            assert vals == [((5, 7), (4, 5)), ((4, 7), (5, 6)), ((5, 8), (4, 7))]
            return decisions("Split on %s.", opts, [x[1] + y[1] <= 12 for x, y in vals])
        if name == "paper4-parallelcarries":
            S = (7, 8, 7, 8, 1, 4, 7, 0, 0, 0, 0)

            def go(s, c):
                p = list(s)
                for i in c:
                    assert s[i] >= 2
                    p[i] -= 2 * (s[i] // 2)
                    p[i + 1] += s[i] // 2
                return tuple(p)

            def nxt(s):
                return [
                    go(s, c)
                    for k in [1, 2]
                    for c in combinations([i for i, x in enumerate(s) if x >= 2], k)
                ]

            @lru_cache(None)
            def dist(s):
                return 1 + min(map(dist, nxt(s)), default=-1)

            opts = [(0, 3), (0, 1), (1, 6)]
            yes = []
            for z, w in zip(opts, [{4: 1, 5: 14}, {5: 9, 6: 6}, {5: 1, 6: 14}]):
                p = go(S, z)
                assert sum(S) - sum(p) == 7 and sum(x >= 2 for x in p) == 5
                assert Counter(map(dist, nxt(p))) == w
                yes.append(dist(p) <= 5)
            for c in [(0, 3), (1, 4), (2, 5), (3, 6), (4, 7), (5, 8)]:
                S = go(S, c)
            assert max(S) == 1
            return decisions("Process exponents %s.", ["%d and %d" % z for z in opts], yes)
        if name == "paper4-tiltpeeling":
            P = [(0, 1), (4, 4), (2, 1), (3, 4), (3, 0), (0, 0), (4, 1), (1, 3), (3, 3)]
            S = frozenset(range(9))
            # A primitive normal inside a vertex cone can be obtained by summing
            # the two inward primitive edge normals (coordinates at most 4 each).
            # For the threshold alone it suffices to check costs through 9.
            U = sorted((abs(a) + abs(b), a, b) for a, b in product(range(-9, 10), repeat=2))

            @lru_cache(None)
            def step(s):
                d = {}
                for i in s:
                    for k, a, b in U:
                        if all((P[i][0] - P[j][0]) * a + (P[i][1] - P[j][1]) * b >= 1 for j in s - {i}):
                            d[i] = k
                            break
                return d

            @lru_cache(None)
            def cost(s):
                return 0 if not s else min(k + cost(s - {j}) for j, k in step(s).items())

            opts = [5, 1, 7]
            assert all(step(S)[i] == 2 and len(step(S - {i})) == 6 for i in opts)
            v = [cost(S - {i}) for i in opts]
            assert v == [7, 8, 8]

            def units(s):
                return {i for i, k in step(s).items() if k == 1}

            assert units(S - {7}) == set() and units(S - {1}) == {3, 6}
            assert units(S - {1, 3}) == {6} and units(S - {1, 6}) == {3} and not units(S - {1, 3, 6})
            t = S - {5}
            for i in (0, 4, 7, 2, 6, 8, 1, 3):
                assert step(t)[i] == int(len(t) > 1)
                t = t - {i}
            return decisions("Process fiber %s first.", opts, [v0 + 2 <= 9 for v0 in v])
        if name == "paper4-inspectiondate":
            offers = [(F(1, 4), F(5, 16)), (F(1, 2), F(3, 4)), (F(1, 4), F(5, 8))]

            def rec(o, v):
                for pair in reversed(o):
                    v = sum(max(v, x) for x in pair) / 2
                return v

            vals = []
            for i in (1, 2, 3):
                b = F(1, 2**i)
                z = [rec(offers[i - 1 :], 1 - (1 - F(1, 2 ** (4 - i))) ** k) for k in range(5)]
                if i == 2:
                    assert z == [F(5, 8), F(5, 8), F(41, 64), F(173, 256), F(367, 512)]
                vals.append(
                    rec(
                        offers[: i - 1],
                        sum(comb(4, k) * b**k * (1 - b) ** (4 - k) * v for k, v in enumerate(z)),
                    )
                )
            assert [v * 262144 for v in vals] == [163999, 165422, 164484]
            return decisions("Inspect on date %s.", [1, 2, 3], [v == max(vals) for v in vals])
        if name == "paper4-incrementorder":
            E = [0, 8, 18, 26, 29, 36, 37, 38, 57, 58]

            @lru_cache(None)
            def cost(a, b, d):
                if a == b:
                    return 0
                if d == 0:
                    return 9999
                return min(E[k] - E[a] + cost(a, k - 1, d) + cost(k, b, d - 1) for k in range(a + 1, b + 1))

            opts = [2, 3, 5]
            assert [(cost(0, i - 1, 3), cost(i, 9, 2)) for i in opts] == [(8, 72), (18, 48), (37, 24)]
            v = [[E[i] + cost(0, i - 1, d) + cost(i, 9, d - 1) for i in opts] for d in [2, 3, 4]]
            assert v == [[181, 143, 127], [98, 92, 97], [79, 81, 88]]
            return decisions("Pivot at time %s.", opts, [3 * x <= 276 for x in v[1]])
        if name == "paper4-gapmergers":
            A = frozenset([2, 6, 12, 16, 17, 18, 19])

            def gap(a, b):
                return isqrt(a * b - 1) + 1

            def cost(s, z):
                def cost1(a):
                    b = tuple(s - set(a))
                    return gap(*a) + (gap(*b) if len(b) == 2 else 0) + gap(sum(a), sum(b))

                return min(cost1(a) for a in ([z] if set(z) <= s else combinations(s, 2)))

            opts = [(17, 19), (16, 19), (17, 18)]
            good = []
            for z, w in zip(
                opts, [{121: 6, 122: 8, 123: 1}, {123: 8, 122: 6, 125: 1}, {123: 7, 122: 6, 124: 2}]
            ):
                assert gap(*z) == 18
                vals = {
                    b: cost(A - b, z) + cost(b, z) + gap(sum(b), sum(A - b))
                    for k in (3, 4)
                    for t in combinations(A - set(z), k)
                    for b in [frozenset(t)]
                }
                assert Counter(vals.values()) == w
                if z == opts[0]:
                    assert vals[frozenset((2, 6, 12, 18))] == 121
                good.append(min(vals.values()) <= 121)
            return decisions("Merge masses %s.", ["%s and %s" % z for z in opts], good)
        if name == "paper4-platformorder":
            C = [7, 8, 10, 11, 16, 18]
            W = [3, 2, 2, 1, 1, 4]

            def H(p, x, omit=None):
                return (
                    F(1, 2) / x
                    + F(3, 2) / (x - 21)
                    + sum(W[i] / (x - c - F(s, 4)) for i, (c, s) in enumerate(zip(C, p)) if s and i != omit)
                )

            def advance(p, i):
                s = 1 if H(p, F(C[i])) >= 0 else -1
                t = p[:i] + (s,) + p[i + 1 :]
                if all(z * H(t, C[j] + F(z, 4), j) >= 0 for j, z in enumerate(t) if z):
                    return t

            opts = [7, 16, 10]
            v = []
            for start in opts:
                T = [advance((0,) * 6, C.index(start))]
                h = []
                for _ in range(5):
                    T = [t for p in T for i, x in enumerate(p) if not x for t in [advance(p, i)] if t]
                    h.append(len(T))
                v.append(h)
            assert v == [[5, 10, 20, 28, 12], [2, 2, 4, 0, 0], [3, 4, 0, 0, 0]]
            t = (0,) * 6
            for i in [0, 1, 2, 3, 5, 4]:
                t = advance(t, i)
            assert t == (-1, 1, 1, 1, -1, 1)
            return decisions("Begin at %s.", opts, [h[-1] for h in v])
        if name == "paper4-endpointpath":
            A = (1, 2, 3, 5, 7, 11, 13, 14)
            S = (F(1, 2),) * 8

            def free(p):
                return [i for i, v in enumerate(p) if 0 < v < 1]

            def go(p, s, e=1):
                i, j, k = map(int, s)
                D = {i: e * (A[k] - A[j]), j: e * (A[i] - A[k]), k: e * (A[j] - A[i])}
                t = min(((v > 0) - p[l]) / v for l, v in D.items())
                assert t > 0
                a = list(p)
                for l, v in D.items():
                    a[l] += v * t
                return tuple(a)

            def nxt(p):
                return (go(p, s, e) for s in combinations(free(p), 3) for e in (1, -1))

            @lru_cache(None)
            def ok(p, d):
                n = len(free(p))
                return n == 0 or n <= 3 * d and any(ok(z, d - 1) for z in nxt(p))

            opts = ["023", "024", "026"]
            v = []
            for s, path in zip(opts, ["046 135 567", "035 345 137 567", "013 134 467 145"]):
                p = go(S, s)
                assert len(free(p)) == 7 and p[2] == 0
                v.append(sum(ok(t, 2) for t in nxt(p)))
                for z in path.split():
                    p = go(p, z)
                assert not free(p) and sum(p) == 4 and sum(x * y for x, y in zip(A, p)) == 28
            assert v == [2, 0, 0], v
            return decisions("Use triple %s and decrease coordinate 2.", opts, v)

        # Exact low-dimensional matrix operations. The universal reductions in
        # preference_evidence supply the general arguments. These finite checks
        # derive the normal forms and test the stated separating examples.
        def trp(X):
            return tuple(zip(*X))

        def mm(X, *rest):
            for Y in rest:
                X = tuple(tuple(sum(a * b for a, b in zip(x, y)) for y in trp(Y)) for x in X)
            return X

        def plus(*xs):
            return tuple(tuple(map(sum, zip(*row))) for row in zip(*xs))

        def sc(k, X):
            return tuple(tuple(k * v for v in row) for row in X)

        def eye(n):
            return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))

        def diag(a, b):
            return ((a, 0), (0, b))

        def det(X):
            if not X:
                return 1
            return sum(
                (-1) ** i * x * det(tuple(r[:i] + r[i + 1 :] for r in X[1:])) for i, x in enumerate(X[0])
            )

        I = eye(2)
        Z = diag(0, 0)
        if name == "paper4-secondnormal":

            def block(i, j):
                return tuple(tuple(int(i == a and j == b) for b in range(2)) for a in range(2))

            def f2(X):
                return sum(v * v for x in X for v in x)

            def norms(U, V, W):
                # Directly recover the third coefficient in the reduced Schur
                # complement from (I+tW)H=tU. Lower Q block is VU.
                h1 = U
                h2 = sc(-1, mm(W, h1))
                assert plus(mm(W, h1), h2) == Z
                res = plus(mm(V, U), sc(-1, mm(V, h1)))
                assert res == Z
                actual = f2(sc(-1, mm(V, h2)))
                vals = [
                    f2(mm(V, W, U)),
                    f2(mm(trp(U), W, trp(V))),
                    f2(sc(F(1, 2), plus(mm(V, W, trp(V)), mm(trp(U), W, U)))),
                ]
                return actual, vals

            mats = [Z, I, block(0, 1), block(1, 0), diag(0, 1), diag(1, 0)]
            cases = [norms(u, v, w) for u, v, w in product(mats, repeat=3)]
            assert norms(diag(0, 1), diag(1, 0), block(0, 1)) == (1, [1, 0, 0])
            assert norms(I, Z, I) == (0, [0, 0, F(1, 2)])
            assert all(len(set(norms(u, trp(u), w)[1])) == 1 for u, w in product(mats, repeat=2))
            return decisions(
                "Reduce to K+%s.",
                ["VWU", "UᵀWVᵀ", "(VWVᵀ+UᵀWU)/2"],
                [all(v == c[i] for v, c in cases) for i in range(3)],
            )
        if name == "paper4-returnfrequency":
            H = [((1, 1), (0, 1)), diag(2, 1)] + [I] * 4
            # Track the actual frequency index and matrix for each operation.
            assert [pow(3, i, 7) for i in range(7)] == [1, 3, 2, 6, 4, 5, 1]
            u, m = 0, I
            for t in range(6):
                for adj in (True, False, False):
                    if adj:
                        u = (u - 1) % 6
                        m = mm(trp(H[u]), m)
                    else:
                        m = mm(H[u], m)
                        u = (u + 1) % 6
            assert u == 0 and m == ((16, 24), (1, 2))
            v = []
            for typ in range(3):
                z = I
                for i, h in enumerate(H):
                    k = H[(i + (1 if typ == 2 else -1)) % 6]
                    z = mm(h, trp(k), k, z) if typ == 1 else mm(h, k, trp(k), z)
                v.append(z)
            assert v == [m, ((8, 16), (1, 3)), ((16, 5), (8, 3))]
            assert len(set(map(det, v))) == 1
            return decisions(
                "Use Kᵢ=%s.", ["Hᵢ Hᵢ₋₁ Hᵢ₋₁*", "Hᵢ Hᵢ₋₁* Hᵢ₋₁", "Hᵢ Hᵢ₊₁ Hᵢ₊₁*"], [x == m for x in v]
            )
        if name == "paper4-laurentbranch":
            # U=t+tU+U². Compute the displayed factors through degree ten.
            N = 10

            def mul(x, y):
                return [sum(x[j] * y[i - j] for j in range(i + 1)) for i in range(N + 1)]

            U = [0] * (N + 2)
            for i in range(1, N + 2):
                U[i] = int(i == 1) + U[i - 1] + sum(U[j] * U[i - j] for j in range(1, i))
            D = [(i + 1) * U[i + 1] for i in range(N + 1)]
            C = [1]
            S = [1]
            for i in range(1, N + 1):
                C.append(D[i] - sum(C[j] * U[i - j + 1] for j in range(i)))
                S.append(F(D[i] - sum(S[j] * S[i - j] for j in range(1, i)), 2))
            candidates = [C, [1] + [F(x, 2) for x in D[1:]], S]
            assert [a[2] for a in candidates] == [8, 9, 7]

            def direct(n):
                num = [0] * n + [comb(n, k) for k in range(n + 1)]
                den = [(-1) ** (n - k) * comb(n, k) for k in range(n + 1)]
                quot = [0] * (N + 1)
                for k in reversed(range(n + 1)):
                    quot[k] = num[n + k]
                    for j, x in enumerate(den):
                        num[k + j] -= x * quot[k]
                assert all(x == 0 for x in num[n:])
                return quot

            want = [direct(n) for n in range(N + 1)]
            flags = []
            for c in candidates:
                cols = [c]
                for j in range(N):
                    cols.append(mul(cols[-1], U))
                actual = list(map(list, zip(*cols)))
                assert actual[:2] == want[:2]
                flags.append(actual == want)
            return decisions("Take C(t)=%s.", ["tU′/U", "(1+U′)/2", "√(U′)"], flags)
        if name == "paper4-obliquedilations":

            def rank(X):
                return 2 if det(X) else int(X != Z)

            def inv(X):
                (a, b), (c, d) = X
                return sc(F(1, det(X)), ((d, -b), (-c, a)))

            def endpoint(X, a, b):
                return mm(plus(X, sc(-a, I)), plus(X, sc(-b, I))) == Z

            def test(G, H):
                R = plus(sc(2, G), H)
                B = plus(G, sc(2, H))
                T = mm(R, inv(B))
                Q = mm(trp(T), T)
                J = sc(F(1, 2), plus(T, trp(T)))
                g = rank(G) + rank(H) == 2
                vals = [endpoint(T, F(1, 2), 2), endpoint(Q, F(1, 4), 4), endpoint(J, F(1, 2), 2)]
                if mm(G, H) == mm(H, G):
                    assert all(v == g for v in vals)
                return g, vals, T, Q, J

            a = test(diag(1, 0), ((1, 1), (1, 1)))
            assert a[:2] == (True, [True, False, False])
            assert a[2] == ((2, F(-3, 2)), (0, F(1, 2))) and det(a[3]) == 1
            assert a[3][0][0] + a[3][1][1] == F(13, 2) and det(a[4]) == F(7, 16)
            b = test(((102, -60), (-60, 48)), ((24, -30), (-30, 51)))
            assert b[:2] == (False, [False, False, True])
            assert b[2] == ((2, F(3, 5)), (F(-3, 5), F(1, 2)))
            assert all(det(plus(b[2], sc(-x, I))) == 0 for x in [F(17, 10), F(4, 5)])
            mats = [((x * x, x * y), (x * y, y * y)) for x, y in product(range(-2, 3), repeat=2)] + [
                I,
                ((1, 1), (1, 2)),
            ]
            cases = [test(G, H) for G, H in product(mats, repeat=2) if det(plus(G, H))]
            opts = [
                "Use the spectrum of T contained in {1/2,2}.",
                "Use the spectrum of TᵀT contained in {1/4,4}.",
                "Use the spectrum of (T+Tᵀ)/2 contained in {1/2,2}.",
            ]
            return checked(opts, [o for i, o in enumerate(opts) if all(z[0] == z[1][i] for z in cases)])
        if name == "paper4-distinctinteraction":
            # The ordered contractions factor for elementary tensors.
            a = (1, 1, -2, 0, 0)
            b = (1, -1, 0, 0, 0)
            o = (1,) * 5

            def same(x):
                return sum(u * v * v for u, v in zip(x, b))

            def dif(x):
                return sum(x[i] * b[j] * b[k] for i, j, k in permutations(range(5), 3))

            actual = []
            for k in range(4):
                x = [a] * k + [o] * (3 - k)
                den = prod(map(same, x))
                assert den == 8
                num = sum(prod((dif if i != j else same)(x[i]) for i in range(3)) for j in range(3))
                actual.append(F(num, den))
            candidates = [[27, -3, -8, 12], [27, -7, -7, 12], [27, 1, -9, 12]]
            assert all(sum(v * comb(3, k) * 4**k for k, v in enumerate(c)) == 375 for c in candidates)
            return decisions(
                "Use (d₀,d₁,d₂,d₃)=%s.",
                [str(tuple(a)).replace(" ", "").replace("-", "−") for a in candidates],
                [a == actual for a in candidates],
            )
        if name == "paper4-gramcycles":
            # Edge magnitudes 1/4 cancel, so phases propagate exactly modulo 4.
            # The four-cycle is chordless. Global phase sets the first phase to 0.
            opts = [
                "Require gh to be positive real on every cycle.",
                "Require g/h to be positive real on every cycle.",
                "Require Re(g)=Re(h) on every cycle.",
            ]
            results = []
            for i, j in product(range(4), repeat=2):
                G = [0, 0, 0, i]
                H = [0, 0, 0, j]
                good = any(
                    all((c[(a + 1) % 4] - c[a] + G[a] + H[a]) % 4 == 0 for a in range(4))
                    for phases in product(range(4), repeat=3)
                    for c in [(0,) + phases]
                )
                tests = [(i + j) % 4 == 0, (i - j) % 4 == 0, (1, 0, -1, 0)[i] == (1, 0, -1, 0)[j]]
                if (i, j) == (1, 1):
                    assert not good and tests == [False, True, True]
                if (i, j) == (1, 3):
                    assert good and tests == [True, False, True]
                results.append((good, tests))
            return checked(opts, [o for t, o in enumerate(opts) if all(v == w[t] for v, w in results)])
        if name == "paper4-invisibleboundary":
            # D=0, B=e1. Direct elimination: x1=0, z=-A12*x2,
            # A22*x2=0. Test the three spaces via their dimensions in K-perp.
            opts = [
                "Use the kernel of PE restricted to K⊥.",
                "Use the intersection of ker E with K⊥.",
                "Use the projection of ker E onto K⊥.",
            ]
            cases = []
            for a, b, c in product(range(-2, 3), repeat=3):
                A = ((a, b), (b, c))
                x = (0, 1, -b)
                H = ((a, b, 1), (b, c, 0), (1, 0, 0))
                actual = all(sum(u * v for u, v in zip(w, x)) == 0 for w in H)
                vals = [c == 0, b == c == 0, det(A) == 0 if a or b else c == 0]
                if b == 0:
                    assert len(set(vals)) == 1
                if (a, b, c) == (0, 1, 0):
                    assert vals == [True, False, False]
                if (a, b, c) == (1, 1, 1):
                    assert vals == [False, False, True]
                cases.append((actual, vals))
            return checked(opts, [o for i, o in enumerate(opts) if all(v == w[i] for v, w in cases)])
        if name == "paper4-edgecovariance":
            opts = [
                "Give off-diagonal entries positive sign for nested sets and negative sign for disjoint sets.",
                "Give off-diagonal entries positive sign for both nested and disjoint sets.",
                "Give off-diagonal entries negative sign for both nested and disjoint sets.",
            ]
            good = [True] * 3
            for parent in [(0, 0, 0), (0, 1, 2)]:
                d = [parent.count(i) + int(i > 0) for i in range(4)]
                paths = [[0] * 3]
                for i, p in enumerate(parent):
                    paths.append(paths[p][:])
                    paths[-1][i] = 1
                V = trp(paths)
                m = [sum(x * y for x, y in zip(u, d)) for u in V]
                Z0 = [[F(x) - F(z, sum(d)) for x in u] for z, u in zip(m, V)]
                A = tuple(tuple(sum(x * y * z for x, y, z in zip(u, v, d)) for v in Z0) for u in Z0)
                for i in range(3):

                    def s(a, b):
                        if a == b:
                            return 1
                        if i == 0:
                            return 1 if any(x * y for x, y in zip(V[a], V[b])) else -1
                        return 1 if i == 1 else -1

                    M = tuple(tuple(s(a, b) * abs(A[a][b]) for b in range(3)) for a in range(3))
                    if det(M) != det(A):
                        good[i] = False
                    else:
                        assert M == A
                    if parent[-1] == 0:
                        assert (A[0][0], A[0][1]) == (F(5, 6), F(-1, 6))
                        assert max(M[0][0] + 2 * M[0][1], M[0][0] - M[0][1]) == (F(7, 6) if i == 1 else 1)
            return checked(opts, [x for x, v in zip(opts, good) if v])

        if name == "paper4-erasedcut":
            cuts = ["0126", "0127", "0134", "0167", "0234", "0247", "0123", "0124"]

            # Check stabilizers by directly filtering permutations fixing both
            # initial cuts. A response that is itself a cut has no orientation.
            def fixes(p, j):
                w = cuts[j]
                return len({p[int(x)] for x in w} & set(w)) in (0, 4)

            base = [p for p in permutations("01234567") if fixes(p, 6) and fixes(p, 7)]
            masks = [frozenset(j for j in range(6) if fixes(p, j)) for p in base if p != tuple("01234567")]

            def solved(s):
                return not any(s <= m for m in masks)

            V = frozenset(range(6))
            triples = {s for t in combinations(V, 3) for s in [frozenset(t)] if solved(s)}
            assert triples == {frozenset(map(int, s)) for s in "025 034 035 134 135 235 345".split()}
            assert not any(solved(frozenset(t)) for t in combinations(V, 2))

            @lru_cache(None)
            def win(s, rem, d, loss):
                return solved(s) or d > 0 and any(go(s, rem, d, loss, i) for i in rem)

            def go(s, rem, d, loss, i):
                return win(s | {i}, rem - {i}, d - 1, loss) and (
                    not loss or win(s, rem - {i}, d - 1, False)
                )

            opts = [0, 2, 4]
            assert all(any(i in s for s in triples) and any(i not in s for s in triples) for i in opts)
            assert all(j in s for i, j in [(2, 5), (4, 3)] for s in triples if i in s)
            return decisions("Query cut %s first.", opts, [go(frozenset(), V, 4, True, i) for i in opts])
        # more
        raise ValueError(name)

    return verify


def _hh2():
    """Exact checks on HLE options. Uses only the Python standard library."""
    from collections import Counter, defaultdict
    from functools import lru_cache
    from itertools import combinations, product, permutations
    from fractions import Fraction as F
    from math import prod, comb

    def eq(a, b):
        if a != b:
            raise ValueError((a, b))

    def best(labels, scores, f=max):
        return {name: val == f(scores) for name, val in zip(labels, scores)}

    def triples():
        labels = range(8)
        allowed = frozenset(t for t in combinations(labels, 3) if sum(t) % 6 in {0, 1, 4})
        eq(len(allowed), 28)
        cuts = {
            ij: tuple(frozenset(t for t in allowed if (ij[0] in t) - (ij[1] in t) == v) for v in (-1, 0, 1))
            for ij in combinations(labels, 2)
        }

        @lru_cache(None)
        def value(S, n):
            if not n or len(S) < 2:
                return len(S) * (8 - len(set().union(*S)))
            return max(sum(value(S & part, n - 1) for part in parts) for parts in cuts.values())

        scores = []
        for ij, p, q in [
            ((2, 5), [29, 35, 25], [40, 57, 35]),
            ((3, 4), [28, 36, 25], [40, 59, 35]),
            ((5, 6), [25, 35, 29], [35, 58, 40]),
        ]:
            eq(sorted(map(len, cuts[ij])), [7, 8, 13])
            eq([value(S, 1) for S in cuts[ij]], p)
            eq(sum(p), 89)
            row = [value(S, 2) for S in cuts[ij]]
            eq(row, q)
            scores.append(sum(row))
        return best(["Compare 2 with 5.", "Compare 3 with 4.", "Compare 5 with 6."], scores)

    def cliff():
        batches = (1, 2, 3, 3, 3)

        def fit(x):
            return 2 * x if x <= 6 else 2 * x - 3

        @lru_cache(None)
        def law(x, a):
            children = [x - 1] * x + [x, x] + [x + 1] * (8 - x)
            return Counter(max(w, key=fit) for w in product(children, repeat=a))

        @lru_cache(None)
        def value(x, R, adaptive):
            if x == 8:
                return 10 ** sum(R)
            if not R:
                return 0
            return max(act(x, R, a, adaptive) for a in (set(R) if adaptive else R[:1]))

        def act(x, R, a, adaptive=True):
            k = R.index(a)
            return sum(count * value(y, R[:k] + R[k + 1 :], adaptive) for y, count in law(x, a).items())

        fixed = set(permutations(batches))
        eq(len(fixed), 20)
        by_start = [max(value(6, p, False) for p in fixed if p[0] == a) for a in range(1, 4)]
        eq(by_start, [148462601120, 169236489536, 168188969792])
        scores = [act(6, batches, a) for a in range(1, 4)]
        eq(scores, [157664388912, 181063321328, 185214172384])
        for y in [5, 7, 6]:
            nxt = [act(y, batches[:-1], a) for a in range(1, 4)]
            eq([a + 1 for a, t in enumerate(nxt) if t == max(nxt)], [3])
        return best(["Start with 1 child.", "Start with 2 children.", "Start with 3 children."], scores)

    def gossip():
        V = frozenset(range(7))
        S0 = frozenset([0, 1, 4, 5])
        E = {i: {j for j in V if j != i and ((i < 3) == (j < 3) or {i, j} == {2, 3})} for i in V}

        @lru_cache(None)
        def act(S, t, i, b):
            return sum(value(S | {i, j} if S & {i, j} else S, t - 1, b) for j in E[i]) / len(E[i])

        @lru_cache(None)
        def value(S, t, b):
            if not t:
                return F(S == V)
            wait = sum(act(S, t, i, b) for i in V) / 7
            return max(wait, max(act(S, t, i, False) for i in V)) if b else wait

        for i in [2, 5, 6]:
            eq(F(sum((i in S0) != (j in S0) for j in E[i]), len(E[i])), F(2, 3))
        scores = [act(S0, 6, i, True) for i in [2, 5, 6]]
        eq([s * 49787136 for s in scores], [42303742, 43971817, 43277662])
        return best([f"Wake {i} first." for i in [2, 5, 6]], scores)

    def tree():
        E = defaultdict(set)
        for edge in "01 02 03 14 25 36 57 68 69".split():
            a, b = map(int, edge)
            E[a].add(b)
            E[b].add(a)

        @lru_cache(None)
        def value(x, S, n, t):
            if not x and len(S) == 10:
                return 6**t
            if not t:
                return 0
            walk = 6 // len(E[x]) * sum(value(y, S | {y}, n, t - 1) for y in E[x])
            if not n:
                return walk
            return max(walk, 6 * max(value(y, S | {y}, n - 1, t - 1) for y in E[x]))

        def row(n, t):
            return [F(value(i, frozenset([0, i]), n, t - 1), 6 ** (t - 1)) for i in range(1, 4)]

        eq([len(E[i]) for i in E[0]], [2, 2, 2])
        eq(row(2, 20), [F(7, 2592)] * 3)
        eq([p * 746496 for p in row(1, 22)], [2206, 2209, 2210])
        scores = row(2, 22)
        eq([p * 248832 for p in scores], [1830, 1833, 1826])
        return best([f"Go to {i}." for i in range(1, 4)], scores)

    def run():
        S0 = ((1, 4, 7), (2, 3, 7), (3, 3, 6))

        @lru_cache(None)
        def value(x, S, t):
            if not t:
                return F(0)
            return max(act(x, S, t, i) for i in range(3) if S[i])

        def act(x, S, t, i):
            b = S[i]
            return sum(
                (
                    (y + value(y, S[:i] + (b[:j] + b[j + 1 :],) + S[i + 1 :], t - 1)) / 3
                    for j, y in enumerate(b)
                    if y >= x
                ),
                F(0),
            ) / len(b)

        def row(t):
            return [act(0, S0, t, i) for i in range(3)]

        eq([sum(b) for b in S0], [12] * 3)
        eq(row(2), [F(142, 81)] * 3)
        eq(row(3), [F(887, 486), F(905, 486), F(1360, 729)])
        scores = row(9)
        eq(scores, [F(1334, 729), F(74161, 39366), F(12331, 6561)])
        return best([f"Draw from {x}." for x in "LMN"], scores)

    def cliques():
        # Independent check by decision trees on entire hidden colorings.
        sizes = (1, 1, 1, 2, 3, 4)
        states = frozenset((0,) + s for s in product(range(2), repeat=5))
        count = {}
        for p in states:
            k = sum(t * w for t, w in zip(p, sizes))
            count[p] = comb(k, 2) + comb(12 - k, 2)
        cuts = {(i, j): frozenset(s for s in states if s[i] != s[j]) for i, j in combinations(range(6), 2)}

        @lru_cache(None)
        def cost(S):
            if len({count[p] for p in S}) == 1:
                return 0
            return len(S) + min(cost(S & c) + cost(S - c) for c in cuts.values() if S & c and S - c)

        scores = []
        for p, expected in [
            ((0, 3), [F(13, 4), 3]),
            ((0, 4), [F(23, 8), F(23, 8)]),
            ((3, 5), [F(13, 4), F(27, 8)]),
        ]:
            c = cuts[p]
            eq(len(c), 16)
            row = [F(cost(T), len(T)) for T in [c, states - c]]
            eq(row, expected)
            scores.append(1 + sum(row) / 2)
        eq(scores, [F(33, 8), F(31, 8), F(69, 16)])
        return best(["Test A against D.", "Test A against E.", "Test D against F."], scores, min)

    def nim():
        @lru_cache(None)
        def analyze(S):
            # States are sorted for lookup only. Equal moves on distinct piles count separately.
            children = [analyze(T) for _, T in moves(S)]
            win_costs = [c for w, c in children if not w]
            if win_costs:
                return True, 1 + min(win_costs)
            return False, (1 + sum(c for w, c in children)) if children else 0

        def moves(S):
            for j, (n, pass_ok) in enumerate(S):
                for k in range(n + int(pass_ok)):
                    after = S[:j] + S[j + 1 :] + (((k, pass_ok and k < n),) if k else ())
                    yield (j, k), tuple(sorted(after))

        start = ((1, True), (1, True), (5, True), (6, True))
        scores = []
        for j in [0, 2, 3]:
            t = dict(moves(start))[j, start[j][0]]
            eq(len(list(moves(t))), 16)
            grouped = [sum(analyze(u)[1] for (i, k), u in moves(t) if i == h) for h in range(4)]
            eq(
                grouped,
                {
                    0: [2302, 9764, 10420, 20250],
                    2: [9010, 9010, 8900, 25968],
                    3: [9010, 9010, 12990, 14534],
                }[j],
            )
            w, c = analyze(t)
            eq(w, False)
            scores.append(c)
        eq(scores, [42737, 52889, 45545])
        return best([f"Pass on pile {x}." for x in "ACD"], scores, min)

    def shift():
        n = 21
        A0, B0 = frozenset([5, 19]), frozenset([6, 11])
        action = tuple("A" + str(i) for i in [1, 4, 10, 12, 14, 15, 18]) + tuple(
            "B" + str(i) for i in [1, 5, 7, 9, 13, 17, 20]
        )

        @lru_cache(None)
        def remaining(P):
            A = A0 | {int(x[1:]) for x in P if x[0] == "A"}
            B = B0 | {int(x[1:]) for x in P if x[0] == "B"}
            return n - len({(a - b) % n for a in A for b in B})

        @lru_cache(None)
        def value(P):
            m = remaining(P)
            if m <= 1:
                return 0, 0
            nexts = [value(P | {x}) for x in action if x not in P]
            return 1 + min(t for t, c in nexts), m + min(c for t, c in nexts)

        eq(remaining(frozenset()), 17)
        scores = []
        for path, counts in [
            ("A4 B1 A1 A18 B17 A12", [15, 12, 9, 6, 2, 1]),
            ("A15 B5 A1 A12 B17 A14", [15, 12, 9, 6, 3, 1]),
            ("A18 B1 A1 B17 A4 A12", [15, 12, 9, 5, 2, 1]),
        ]:
            order = path.split()
            eq(set(order) <= set(action), True)
            eq([remaining(frozenset(order[:j])) for j in range(1, 7)], counts)
            P = frozenset(order[:1])
            eq(min(remaining(P | {x}) for x in action if x not in P), 12)
            worst, total = value(P)
            eq((worst, total), (5, sum(counts[:-1])))
            scores.append(17 + total)
        eq(scores, [61, 62, 60])
        return best([f"Inspect A[{x}]." for x in (4, 15, 18)], scores, min)

    def grid():
        V = frozenset(range(20))
        occupied = frozenset([1, 4, 5, 11, 13, 14, 18])
        targets = frozenset([0, 3, 9])
        edges = {v: frozenset(w for w in V if abs(v // 5 - w // 5) + abs(v % 5 - w % 5) == 1) for v in V}

        def choices(S):
            return {v for v in V - S if len(edges[v] & S) >= 2}

        @lru_cache(None)
        def distance(S, ban):
            if targets <= S:
                return 0
            return 1 + min((distance(S | {j}, ban) for j in choices(S) - {ban}), default=100)

        scores = []
        for i, costs in [
            (10, {0: 6, 6: 6, 9: 6, 12: 6, 19: 7}),
            (12, {0: 5, 6: 5, 9: 5, 10: 6, 17: 6, 19: 6}),
            (19, {0: 6, 6: 6, 9: 6, 10: 7, 12: 6}),
        ]:
            eq(len(edges[i] & occupied), 2)
            S = occupied | {i}
            eq(distance(S, None), 4)
            row = {j: max(distance(S | {j}, k) for k in V - S - targets - {j}) for j in choices(S)}
            eq(row, costs)
            scores.append(2 + min(row.values()))
        eq(scores, [8, 7, 8])
        return {f"Take square {i}.": t <= 7 for i, t in zip((10, 12, 19), scores)}

    def chromatic():
        V = frozenset(range(9))
        E = frozenset(
            frozenset(map(int, x)) for x in "02 03 04 06 07 12 14 16 17 18 27 34 45 47 56 78".split()
        )

        @lru_cache(None)
        def classes(S):
            return [
                frozenset(t)
                for k in range(1, len(S) + 1)
                for t in combinations(sorted(S), k)
                if not any(e <= set(t) for e in E)
            ]

        @lru_cache(None)
        def cost(S, k):
            if k <= 1 or len(S) <= k or len(classes(S)) == len(S):
                return 0
            return 1 + min(sum(row(S, k, i).values()) for i in S)

        def row(S, k, i):
            return {tuple(sorted(t)): cost(S - t, k - 1) for t in classes(S) if i in t}

        scores = []
        for i in [0, 1, 7]:
            d = row(V, 4, i)
            eq(sorted(map(len, d)), [1, 2, 2, 2, 3, 3])
            eq(list(d.values()), {0: [5, 7, 3, 5, 5, 3], 1: [5, 7, 4, 3, 5, 3], 7: [7, 5, 4, 5, 3, 5]}[i])
            scores.append(1 + sum(d.values()))
        eq(scores, [29, 28, 30])
        return best([f"Pivot at {i}." for i in [0, 1, 7]], scores, min)

    def erase():
        S0 = (-11, -3, -1, 1, 11)

        def step(S, t):
            a = list(S)
            for x in t:
                a.remove(x)
            return tuple(sorted(a + [sum(t), -sum(t)]))

        @lru_cache(None)
        def cost(S, t):
            if not t:
                return 0 if not any(S) else float("inf")
            return min(act(S, t, p) for p in combinations(S, 2))

        def act(S, t, p):
            U = step(S, p)
            return sum(x * x for x in U) + cost(U, t - 1)

        scores = []
        for p in [(-3, 1), (-3, 11), (-1, 1)]:
            S = step(S0, p)
            eq(sum(x * x for x in S), 251)
            m = act(S0, 5, p)
            scores.append(m)
            d = {q: act(S, 4, q) for q in combinations(S, 2)}
            finite = {q: v for q, v in d.items() if v < float("inf")}
            if p == (-3, 1):
                eq(finite, {(-11, 11): 12, (-2, 2): 246})
                for q in [(-11, 11), (-2, 2), (-1, 0), (-1, 1)]:
                    S = step(S, q)
                eq(S, (0,) * 5)
            elif p == (-3, 11):
                eq(finite, {(-8, 8): 369, (-1, 1): 612})
            else:
                eq(list(finite.values()), [876, 630, 27, 278, 612, 278, 894])
        eq(scores, [263, 620, 278])
        return best(["Start with (−3,1).", "Start with (−3,11).", "Start with (−1,1)."], scores, min)

    def exterior():
        generators = range(1, 7)
        wt = [0, 1, 1, 2, 3, 1, 2]
        basis = defaultdict(list)
        for k in range(2, 5):
            for x in combinations(generators, k):
                w = (sum(wt[i] for i in x), sum(i in (5, 6) for i in x))
                basis[k, w].append(x)

        def differential(x):
            terms = Counter()
            for r, i in enumerate(x):
                if i in (3, 4, 6):
                    z = x[:r] + (1, i - 1) + x[r + 1 :]
                    if len(z) == len(set(z)):
                        inv = sum(a > b for a, b in combinations(z, 2))
                        terms[tuple(sorted(z))] += (-1) ** (r + inv)
            return terms

        def rank(k, w):
            pivots = {}
            dst = basis[k + 1, w]
            for x in basis[k, w]:
                d = differential(x)
                eq(set(d) <= set(dst), True)
                row = [F(d[j]) for j in dst]
                for i, u in pivots.items():
                    row = [a - b * row[i] for a, b in zip(row, u)]
                if any(row):
                    j = next(j for j, c in enumerate(row) if c)
                    pivots[j] = [a / row[j] for a in row]
            return len(pivots)

        dims = {w: (len(basis[3, w]), rank(2, w), rank(3, w)) for k, w in list(basis) if k == 3}

        def block(i):
            return [[dims[a, b][i] for b in range(3)] for a in range(4, 7)]

        eq(block(0), [[1, 3, 2], [1, 4, 1], [2, 3, 1]])
        eq(block(1), [[1, 2, 0], [1, 1, 0], [0, 0, 0]])
        eq(block(2), [[0, 0, 0], [0, 1, 1], [0, 2, 1]])
        eq([dims[3, 1], dims[7, 1]], [(1, 1, 0), (1, 0, 1)])
        d = {w: n - r - s for w, (n, r, s) in dims.items()}
        rows = [[d[a, b] for b in range(3)] for a in range(4, 7)]
        out = {}
        for x in [
            [[0, 1, 2], [0, 2, 0], [2, 1, 0]],
            [[0, 2, 1], [1, 0, 1], [1, 2, 0]],
            [[1, 1, 1], [0, 2, 0], [1, 1, 1]],
        ]:
            eq(list(map(sum, x)), [3, 2, 3])
            eq(list(map(sum, zip(*x))), [2, 4, 2])
            eq(x, [t[::-1] for t in x[::-1]])
            out["Use rows " + ", ".join("(" + ",".join(map(str, t)) + ")" for t in x) + "."] = x == rows
        return out

    def tensor():
        X = frozenset("123456")
        subsets = [frozenset(t) for k in range(7) for t in combinations(X, k)]
        supports = list(map(set, "1236 1346 1356 12345 12456 23456".split()))
        odd = {t for t in subsets if len(t) == 3 and sum(t <= h for h in supports) % 2}
        eq(odd, {frozenset("136"), frozenset("245")})

        @lru_cache(None)
        def m(s, t):
            return 0 if s & t else (-1) ** sum(len((s | t) & h) == 3 for h in supports)

        def normalized(s, t):
            return m(s, t) * m(s, frozenset()) * m(frozenset(), t)

        out = {}
        for a, b, s, t in [("136", "245", "", ""), ("125", "346", "1", "36"), ("146", "235", "3", "16")]:
            p, q = frozenset(a), frozenset(b)
            # Every separable phase class is separable after normalizing row/column at ∅.
            ok = all(
                normalized(x, y) == normalized(x & p, y & p) * normalized(x & q, y & q)
                for x in subsets
                for y in subsets
            )
            if s:
                eq(normalized(frozenset(s), frozenset(t)), -1)
            else:
                eq(
                    all(m(x, y) == m(x & p, y & p) * m(x & q, y & q) for x in subsets for y in subsets),
                    True,
                )
            out[f"Group {a} with {b}."] = ok
        return out

    def topology():
        V = {1, 2, 3, 5, 6, 10, 15, 30}
        X = [frozenset(s) for k in range(9) for s in combinations(V, k)]
        U = [u for u in X if all(y in u for x in u for y in V if y % x == 0)]

        def tag(x):
            return "".join(str(len(t & x) % 2) for t in [{1, 5, 30}, {1, 15, 30}, {1, 2, 15}, {3, 15, 30}])

        out = {}
        for w in ["0011", "1111", "1011"]:
            T = {x: x ^ {6, 10} if tag(x) == w else x for x in X}
            eq(sum(y != x for x, y in T.items()), 16)
            eq(all(T[T[x]] == x and (len(x) >= 2 or x == T[x]) for x in X), True)

            # The B(U) form a basis, since they are closed under intersections.
            def is_open(Y):
                return all(any(x <= u and all(z in Y for z in X if z <= u) for u in U) for x in Y)

            ok = all(is_open({x for x in X if T[x] <= u}) for u in U)
            if w != "0011":
                a = frozenset([5, 15] if w == "1111" else [3, 15, 30])
                eq(T[a], a | {6, 10})
                eq(any(a <= u and not T[a] <= u for u in U), True)
            else:
                eq(
                    {"".join(str(int(i in x)) for i in [1, 2, 3, 5, 15, 30]) for x in X if T[x] != x},
                    {"001111", "011000", "100001", "110110"},
                )
            out[f"Toggle at {w}."] = ok
        return out

    def phase():
        order = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2), (3, 0), (2, 1), (1, 2), (0, 3)]

        def moments(c, centered):
            p = {(0, 0): 1}
            ans = []
            for _ in range(4):
                z = Counter()
                for (a, b), u in p.items():
                    for (i, j), v in zip(order, c):
                        z[a + i, b + j] += u * v
                p = z
                ans.append(
                    sum(
                        F(u, (a + 1) * (b + 1))
                        for (a, b), u in z.items()
                        if not centered or (a % 2 == 0 and b % 2 == 0)
                    )
                )
            return ans

        original = (0, 3, -4, 0, 0, 0, 5, 6, 3, 10)
        m = moments(original, True)
        eq(m, [0, F(181, 7), 0, F(1767263153, 525525)])
        q = Counter()
        for (a, b), v in zip(order, original):
            for i in range(a + 1):
                for j in range(b + 1):
                    q[j, i] += v * comb(a, i) * comb(b, j) * (-2) ** i * 2**j * (-1) ** (b - j)
        out = {}
        for row, four in [
            ((-1, 52, -18, -108, -24, 36, 80, -24, 48, -40), 1767263153),
            ((-23, 82, 60, -132, -72, -84, 80, 24, 48, 40), 1831651841),
            ((3, 46, -20, -108, -24, 36, 80, -24, 48, -40), 1265262017),
        ]:
            z = moments(row, False)
            eq(z, m[:3] + [F(four, 525525)])
            ok = tuple(q[t] for t in order) == row
            eq(ok, z == m)
            out["Use (" + ",".join(map(str, row)).replace("-", "−") + ")."] = ok
        return out

    def quaternion():
        # The last edge is stored as a numerator, with a common denominator sqrt(3).
        one, i, j, k = (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)

        def star(u):
            a, b, c, d = u
            return a, -b, -c, -d

        def mul(x, y):
            a, b, c, d = x
            e, f, g, h = y
            return (
                a * e - b * f - c * g - d * h,
                a * f + b * e + c * h - d * g,
                a * g - b * h + c * e + d * f,
                a * h + b * g - c * f + d * e,
            )

        def normalized(G):
            p, q, r, a, b, c = G
            return tuple(mul(star(x), mul(y, z)) for x, y, z in [(q, a, p), (r, b, p), (r, c, q)])

        old = normalized((i, j, k, j, (-1, 0, 0, 0), (1, 0, 1, 1)))
        eq(old, (i, j, (0, 1, 1, 1)))
        u = (1, -1, -1, -1)

        def rot(x):
            return tuple(F(v, 4) for v in mul(mul(u, x), star(u)))

        eq([rot(x) for x in (i, j, k)], [k, i, j])
        out = {}
        for s, a, b in [("1+i+j", 1, 1), ("1−i+j", -1, 1), ("1+i−j", 1, -1)]:
            n = normalized((k, i, j, i, (-1, 0, 0, 0), (1, a, b, 0)))
            eq(n, (k, i, (0, b, a, 1)))
            for y, z in zip(old, n):
                eq((y[0], mul(y, star(y))), (z[0], mul(z, star(z))))
            # The first two normalized images determine the third imaginary axis by multiplication.
            w = tuple(sum(v) for v in zip(n[0], n[1], mul(n[0], n[1])))
            eq(n[-1] == w, tuple(map(rot, old)) == n)
            out[f"Use h=({s})/s."] = n[-1] == w
        return out

    def burau():
        def trans(v):
            a, b = v
            return 1 - a * b, a * a, -b * b, 1 + a * b

        def det(x):
            a, b, c, d = x
            return a * d - b * c

        def matmul(x, y):
            a, b, c, d = x
            w, u, v, z = y
            return a * w + b * v, a * u + b * z, c * w + d * v, c * u + d * z

        def display(z):
            a, b, c, d = z
            return f"[{a},{b} / {c},{d}]".replace("-", "−")

        from math import gcd

        U, V = trans((2, 3)), trans((1, 7))
        eq((U, V), ((-5, 4, -9, 7), (-6, 1, -49, 8)))
        out = {}
        for x, y, num in [
            ((3, 1), (7, 6), (0, 11, -11, 11)),
            ((5, 4), (6, 7), (17, 7, 7, 10)),
            ((4, 3), (7, 8), (7, 10, -3, 13)),
        ]:
            X, Y = trans(x), trans(y)
            eq((gcd(*x), gcd(*y), det(X), det(Y)), (1, 1, 1, 1))
            candidates = []
            for r, s in product((1, -1), repeat=2):
                P = r * x[0], s * y[0], r * x[1], s * y[1]
                N = matmul(P, (7, -1, -3, 2))
                if det(N) != 121:
                    continue
                eq(matmul(X, N), matmul(N, U))
                eq(matmul(Y, N), matmul(N, V))
                candidates.append(N)
            eq(candidates, [num, tuple(-v for v in num)])
            out[f"Use {display(X)} and {display(Y)}."] = any(
                all(t % 11 == 0 for t in N) for N in candidates
            )
        return out

    def mixing():
        V = range(6)
        M = [[F(i == j) for j in V] for i in V]
        for ij in "14 03 25 24 04 13 23 15 12 05".split():
            i, j = map(int, ij)
            M[i] = M[j] = [(a + b) / 2 for a, b in zip(M[i], M[j])]
        a, b, c, d = [3, 2, 3, 3, 2, 3], [2, 3, 3, 2, 3, 3], [2, 4, 2, 2, 4, 2], [4, 2, 2, 4, 2, 2]
        eq([[16 * a for a in row] for row in M], [a, b, b, c, d, a])
        out = {}
        for cycles, count in [(["01", "25", "34"], 0), (["02", "15", "34"], 12), (["05", "12", "34"], 20)]:
            p = {}
            for pair in cycles:
                i, j = map(int, pair)
                p[i], p[j] = j, i
            for i in V:
                eq(sorted(M[i]), sorted(M[p[i]]))
                eq(M[i][i], M[p[i]][p[i]])
            failed = {(i, j) for i, j in product(V, repeat=2) if M[i][j] != M[p[i]][p[j]]}
            eq(len(failed), count)
            if count:
                eq((0, 1 if count == 12 else 3) in failed, True)
            out["Use p=" + "".join("(" + t + ")" for t in cycles) + "."] = not failed
        return out

    def generators():
        L = "123456789xyz"

        def cycles(s):
            p = dict(zip(L, L))
            for z in s.split():
                p.update(zip(z, z[1:] + z[:1]))
            return p

        def mul(p, q):
            return {t: p[q[t]] for t in L}

        def conjugate(p, x):
            return {p[i]: p[x[i]] for i in L}

        def shape(p):
            S = set(L)
            lengths = []
            while S:
                x = next(iter(S))
                n = 0
                while x in S:
                    S.remove(x)
                    x = p[x]
                    n += 1
                if n > 1:
                    lengths.append(n)
            return sorted(lengths)

        a, b, c = map(cycles, ["132547698yx", "1859 4x76", "12 3z 48 56 7y 9x"])
        d = conjugate(a, c)
        eq(d, cycles("18 2z 35 49 6x 7y"))
        A, B = map(cycles, ["1652z7y89x3", "37x5 689y"])
        p = dict(zip(L, "5z2y7983x614"))
        eq([conjugate(p, t) for t in [a, b]], [A, B])
        eq([shape(mul(x, y)) for x, y in [(a, b), (a, d), (b, d)]], [[11], [3] * 4, [2, 3, 6]])
        ref = shape(mul(mul(a, b), d))
        eq(ref, [2, 3, 6])
        out = {}
        for s, sh in [
            ("18 27 35 4z 69 xy", [2, 3, 6]),
            ("1z 23 48 57 6x 9y", [2, 10]),
            ("1z 2y 35 49 67 8x", [11]),
        ]:
            D = cycles(s)
            eq(shape(D), shape(d))
            eq(shape(mul(A, D)), shape(mul(a, d)))
            eq(shape(mul(B, D)), shape(mul(b, d)))
            eq(shape(mul(mul(A, B), D)), sh)
            eq(sh == ref, D == conjugate(p, d))
            out["Use D=" + "".join("(" + t + ")" for t in s.split()) + "."] = sh == ref
        return out

    _CASES = {
        "balanced-triples": (38, triples),
        "cliff-offspring": (56, cliff),
        "gossip-intervention": (178, gossip),
        "tree-return": (230, tree),
        "discounted-run": (263, run),
        "latent-cliques": (19, cliques),
        "pass-proof-tree": (150, nim),
        "cyclic-probe-order": (310, shift),
        "colony-block": (52, grid),
        "chromatic-branches": (629, chromatic),
        "opposite-pair-cost": (55, erase),
        "exterior-bigrading": (2, exterior),
        "signed-disjointness": (36, tensor),
        "divisor-topology": (87, topology),
        "cubic-phase-coordinates": (123, phase),
        "quaternion-coordinates": (277, quaternion),
        "burau-integral-basis": (454, burau),
        "mixing-equivariance": (283, mixing),
        "generator-relabeling": (513, generators),
    }

    def verify(q):
        uid = q["id"]
        eq(uid[:5], "hle4-")
        row, check = _CASES[uid[5:]]
        eq((q["source"], q["source_row"]), ("revision", row))
        verdict = check()
        opts = q["options"]
        eq(set(opts), set("ABC"))
        eq(set(opts.values()), set(verdict))
        eq([key for key, v in opts.items() if verdict[v]], [q["gold"]])
        return True

    return verify


def _ap3():
    """Local comparisons with delayed information and costs further down the proof."""
    from math import gcd, isqrt
    from functools import lru_cache
    from itertools import combinations, permutations, product, combinations_with_replacement
    from collections import Counter, defaultdict
    from fractions import Fraction as F

    def tangent(slopes):
        # rationals r from signed p/q. The direction for a subset is order independent.
        n = len(slopes)

        @lru_cache(None)
        def uv(s):
            if not s:
                return (1, 0)
            i = min(s)
            p, q = slopes[i]
            x, y = uv(s - {i})
            u, v = x * q - y * p, x * p + y * q
            g = gcd(u, v)
            return (u // g, v // g)

        def height(s):
            u, v = uv(s)
            return max(abs(u), abs(v)) if u else 10**8

        full = frozenset(range(n))

        @lru_cache(None)
        def rem(s):
            if s == full:
                return height(s)
            return max(height(s), min(rem(s | {i}) for i in full - s))

        return (
            {
                k: (
                    rem(frozenset(k)),
                    height(frozenset(k)),
                    min(height(frozenset(k) | {i}) for i in full - set(k)),
                )
                for k in combinations(range(n), 2)
            },
            height(full),
            uv(full),
        )

    def compare_pairs(n, m, p, known):
        pairs = list(combinations(range(n), 2))

        def cmp(a, b):
            return 0 if 2 * a < b else 2 if 2 * b < a else 1

        vals = []
        # degrees of freedom are labeled, not sorted
        right = defaultdict(list)
        for t in permutations(range(1, m + 1), n - p):
            right[sum(t)].append(t)
        for t in permutations(range(1, m + 1), p):
            for h in right[sum(t)]:
                a = t + h
                if len(set(a)) < n:
                    continue
                if all(cmp(a[i], a[j]) == r for i, j, r in known):
                    vals.append(tuple(cmp(a[i], a[j]) for i, j in pairs))
        hist = Counter(vals)

        @lru_cache(None)
        def val(s):
            if not s:
                return 0
            if any(all(t[k] == 1 for t in s) for k in range(len(pairs))):
                return 0
            options = []
            for k in range(len(pairs)):
                if len({t[k] for t in s}) < 2:
                    continue
                options.append(1 + max(val(tuple(t for t in s if t[k] == v)) for v in (0, 2)))
            return min(options, default=999)

        def cost(k):
            s = tuple(sorted(hist))
            return tuple(val(tuple(t for t in s if t[k] == v)) for v in (0, 2))

        return {
            z: (
                1 + max(cost(k)),
                cost(k),
                tuple(sum(f for t, f in hist.items() if t[k] == v) for v in range(3)),
            )
            for k, z in enumerate(pairs)
            if len({t[k] for t in hist}) > 1
        }, len(vals)

    def balance(levels, bag):
        @lru_cache(None)
        def val(t, s):
            if not s:
                return min(t)
            v = s[0]
            return min(
                max(
                    (
                        val(tuple(sorted(x + w if j == i else x for j, x in enumerate(t))), s[1:])
                        for i, x in enumerate(t)
                        if w <= x + 1
                    ),
                    default=-1,
                )
                for w in v
            )

        @lru_cache(None)
        def offline(t):
            return min(val(t, tuple((w,) for w in s)) for s in product(*bag[1:]))

        starts = [
            tuple(sorted(x + bag[0][0] if i == j else x for i, x in enumerate(levels)))
            for j in range(len(levels))
        ]
        out = [val(t, bag[1:]) for t in starts]
        if len(set(out)) == 1:
            return None
        if (
            out.count(max(out)) == 1
            and all(x > 0 for x in out)
            and min(offline(t) for t in starts) >= max(out)
        ):
            return starts, out, [offline(t) for t in starts], val

    def rec(t, news, y, fr=False):
        # choose first and second freely from t. A fixed term before the remaining three, and a final term are then disclosed
        def f(y, a):
            return (y + a) ** 2 / y

        def value(t, z):
            x = F(y) if fr else y
            for a in (t[0], t[1], z[0], *t[2:], z[1]):
                x = f(x, a)
            return x

        res = {}
        for i in t:
            q = {
                j: [min(value((i, j) + p, z) for p in permutations(set(t) - {i, j})) for z in news]
                for j in t
                if j != i
            }
            worst, j = min((max(v), j) for j, v in q.items())
            pre = max(min(v[k] for v in q.values()) for k in range(len(news)))
            res[i] = (worst, j, pre, q)
        return res

    def walk():
        directions = [p for p in product(range(-13, 14), repeat=2) if sum(x * x for x in p) == 169]

        def bfs(limited):
            out = {(9, 20): 0}
            new = set(out)
            for j in range(1, 8):
                new = {
                    (x + u, y + v)
                    for x, y in new
                    for u, v in directions
                    if not limited or (0 <= x + u <= 16 and 0 <= y + v <= 21)
                } - set(out)
                out.update({p: j for p in new})
            return out

        pts = ((2, 4), (14, 12), (15, 17))
        for x, y in pts:
            assert (x - 2, y - 17) in directions
            assert sum(0 <= x + u <= 16 and 0 <= y + v <= 21 for u, v in directions) == 4
        a, b = bfs(True), bfs(False)
        assert [a[p] for p in pts] == [5, 7, 7] and [b[p] for p in pts] == [5, 5, 5]

    def verify(q):
        tag = q["id"].split("-", 1)[1]
        if tag == "rectangle-barrier":
            walk()
            best = "Move to (2,4)."
        elif tag == "reciprocal-reordering":
            d = rec((4, 5, 11, 19, 24), [(21, 341), (46, 385), (20, 363)], 13, True)
            assert [int(d[i][0]) for i in (24, 4, 5)] == [1566, 1577, 1577]
            assert all(d[i][2] < 1570 for i in (4, 5, 24))
            assert max(d[24][3][4]) < 1570
            best = "Apply coefficient 24 first."
        elif tag == "tangent-height":
            s = ((-7, 3), (-5, 7), (7, 4), (-2, 3), (-7, 5), (-2, 1), (-7, 9), (3, 2))
            d, h, w = tangent(s)
            assert w == (-12, -1) and [d[0, j] for j in (4, 3, 5)] == [
                (28, 28, 7),
                (39, 27, 9),
                (39, 13, 19),
            ]
            best = "Append −7/5 to the running sum of angles."
        elif tag == "coverage-commitment":
            z = balance((8, 9, 10), ((1,), (1, 7), (8, 9), (6, 8), (5, 11), (4, 10)))
            assert z[1:3] == ([16, 16, 17], [17, 17, 17])
            best = "Put the unit block in tray C."
        elif tag == "comparison-witness":
            d, n = compare_pairs(6, 16, 3, [(0, 3, 0), (1, 4, 0)])
            assert n == 1362 and [d[k] for k in ((3, 5), (0, 4), (0, 5))] == [
                (2, (1, 1), (27, 489, 846)),
                (3, (2, 0), (831, 526, 5)),
                (3, (2, 1), (330, 690, 342)),
            ]
            best = "Compare d with f."
        else:
            raise ValueError(tag)
        assert q["options"][q["gold"]] == best

    return verify


CHECKS = {
    "ap1": _ap1(),
    "ar1": _ar1(),
    "hp1": _hp1(),
    "lp1": _lp1(),
    "pp1": _pp1(),
    "ap2": _ap2(),
    "ar2": _ar2(),
    "lg2": _lg2(),
    "pp2": _pp2(),
    "hh2": _hh2(),
    "ap3": _ap3(),
}
