"""Finite checks for the fourth edition.

Each section recomputes the mathematics for one set of decisions. General
proofs and limitations of finite checks are in the corresponding warrants.
Question fingerprints bind constants, actions and proof texts to these tests.
"""

from collections import Counter
from itertools import permutations


def verify(items, assignment):
    """Every permutation must accept the same action. Both incorrect keys must fail."""
    if not __debug__:
        raise RuntimeError("Certificate verification needs Python assertions enabled")
    counts = Counter()
    for q in items:
        unit = assignment[q["id"]]["unit"]
        check = CHECKS[unit]
        answer = q["options"][q["gold"]]
        assert tuple(q["options"]) == tuple("ABC")
        for actions in permutations(q["options"].values()):
            variant = dict(q, options=dict(zip("ABC", actions)), gold="ABC"[actions.index(answer)])
            if check(variant) is False:
                raise ValueError("Rejected a correct action in " + q["id"])
        for key in q["options"]:
            if key != q["gold"]:
                try:
                    invalid = check(dict(q, gold=key))
                except (AssertionError, RuntimeError, ValueError):
                    continue
                if invalid is not False:
                    raise ValueError("Accepted an incorrect action in " + q["id"])
        counts[unit] += 1
    print("Verified mathematical certificates:", sum(counts.values()), dict(counts))
    return counts


def _ap1():
    """Small independent dynamic programs for AoPS transfers."""
    from itertools import combinations as choose, product
    from functools import lru_cache
    from fractions import Fraction as F
    from math import gcd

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
    from collections import Counter, deque
    from math import isqrt, comb
    from itertools import product, combinations, combinations_with_replacement
    from functools import lru_cache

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
    from math import comb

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
    from math import comb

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
        i, j, k = (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)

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
    from math import gcd
    from functools import lru_cache
    from itertools import combinations, permutations, product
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


def _ap4():
    from itertools import combinations
    from collections import Counter
    from functools import lru_cache
    from math import prod

    def radicals(S, n):
        base = (2, 3, 5, 7, 11, 13, 17, 19)[:n]
        d = [prod(p for j, p in enumerate(base) if k >> j & 1) for k in range(1 << n)]

        @lru_cache(None)
        def eliminate(z, i):
            out = Counter()
            for j, (a, x) in enumerate(z):
                b = (a >> i) & 1
                out[0] += (-1) ** b * d[a] * x * x
                for c, y in z[:j]:
                    if (c >> i) & 1 == b:
                        out[c ^ a] += (-1) ** b * 2 * x * y * d[c & a]
            return tuple(sorted((k, v) for k, v in out.items() if v))

        z = tuple((a, 1) for a in S)
        steps = {}

        @lru_cache(None)
        def cost(w, bag):
            if not bag:
                return (0, ())
            nxt = []
            for i in sorted(bag):
                v = eliminate(w, i)
                rem = cost(v, bag - {i})
                nxt.append((len(v) + rem[0], (i,) + rem[1]))
            return min(nxt)

        for i in range(n):
            v = eliminate(z, i)
            rem = cost(v, frozenset(range(n)) - {i})
            t = min(len(eliminate(v, j)) for j in range(n) if j != i)
            steps[i] = (rem[0] + len(v), len(v), t, rem[1])
        return steps

    def smoothing(n, rounds, depth):
        # numerators, denominator 2^t
        start = tuple(tuple(int(i == j) for i in range(n)) for j in range(n))

        def mix(W, r):
            A = [tuple(2 * z for z in row) for row in W]
            for i, j in rounds[r]:
                A[i] = A[j] = tuple(x + y for x, y in zip(W[i], W[j]))
            return tuple(A)

        def radius(W):
            return max(max(col) - min(col) for col in zip(*W))

        @lru_cache(None)
        def cost(W, bag, h):
            if not h:
                return radius(W), ()
            return min((v, (r,) + p) for r in bag for v, p in [cost(mix(W, r), bag - {r}, h - 1)])

        d = {}
        for i in range(len(rounds)):
            W = mix(start, i)
            opts = frozenset(range(len(rounds))) - {i}
            value, p = cost(W, opts, depth - 1)
            d[i] = (value, radius(W), cost(W, opts, 1)[0], cost(W, opts, 2)[0], p)
        return d

    def cyclic_product(x, h, lengths):
        n = len(x)

        def factors(t):
            return tuple(sum((t + t)[i : i + l]) for i, l in enumerate(lengths))

        def score(t):
            return prod(factors(t))

        def children(t):
            for i in range(n):
                j = (i + 1) % n
                if t[i] > 0:
                    m = list(t)
                    m[i] -= 1
                    m[j] += 1
                    yield i, tuple(m), score(tuple(m))

        @lru_cache(None)
        def cost(t, h):
            v = score(t)
            if not h:
                return v, ()
            return max(
                [(v, ())]
                + [(w, (i,) + p) for i, b, u in children(t) if u >= v for w, p in [cost(b, h - 1)]]
            )

        out = {}
        for i, y, u in children(x):
            if u >= score(x):
                v, p = cost(y, h - 1)
                out[i] = (v, u, cost(y, 1)[0], cost(y, 2)[0], p)
        return out, score(x)

    def geometric_split(targets, lines, h, r2):
        # Use a center chosen for the whole leaf. At most h binary splits.
        def fits(I):
            if len(I) < 2:
                return True
            for p, q in combinations(I, 2):
                x, y = p
                v, w = q
                if (x - v) ** 2 + (y - w) ** 2 > 4 * r2:
                    return False
                if all((2 * a - x - v) ** 2 + (2 * b - y - w) ** 2 <= 4 * r2 for a, b in I):
                    return True
            for p, q, s in combinations(I, 3):
                x, y = p
                l, m = q
                u, v = s
                a, b = l - x, m - y
                c, d = u - x, v - y
                det = 2 * (a * d - b * c)
                if not det:
                    continue
                X = d * (a * a + b * b) - b * (c * c + d * d)
                Y = a * (c * c + d * d) - c * (a * a + b * b)
                if all(((s - x) * det - X) ** 2 + ((t - y) * det - Y) ** 2 <= r2 * det * det for s, t in I):
                    return True
            return False

        def nexts(I, a, b):
            K = sorted(I, key=lambda p: a * p[0] + b * p[1])
            for i in range(1, len(I)):
                p, q = K[i - 1], K[i]
                if a * (q[0] - p[0]) + b * (q[1] - p[1]) > 0:
                    yield (a, b, a * p[0] + b * p[1]), frozenset(K[:i]), frozenset(K[i:])

        @lru_cache(None)
        def cost(I, d):
            if fits(I):
                return 1
            if not d:
                return 999
            return min(
                (cost(X, d - 1) + cost(Y, d - 1) for a, b in lines for k, X, Y in nexts(I, a, b)),
                default=999,
            )

        t = frozenset(targets)
        return {
            k: (cost(X, h - 1) + cost(Y, h - 1), len(X), cost(X, h - 1), cost(Y, h - 1))
            for a, b in lines
            for k, X, Y in nexts(t, a, b)
        }

    def verify(q):
        tag = q["id"].split("-", 1)[1]
        if tag == "radical-descent":
            d = radicals((10, 33, 40, 50, 67, 93, 100, 110, 113, 117), 7)
            assert [d[k][:3] for k in (4, 1, 2)] == [(84, 22, 31), (85, 22, 32), (85, 22, 32)]
            best = "Eliminate bit 4 first."
        elif tag == "matching-smoothing":
            rows = [
                "03 14 26 57",
                "03 17 24 56",
                "04 15 26 37",
                "05 14 26 37",
                "07 15 26 34",
                "07 12 34 56",
            ]
            d = smoothing(8, [tuple(tuple(map(int, p)) for p in row.split()) for row in rows], 5)
            assert [d[i][:4] for i in (0, 1, 4)] == [(3, 1, 1, 2), (4, 1, 1, 2), (4, 1, 1, 2)]
            best = "Start with matching 0."
        elif tag == "product-ascent":
            d, v = cyclic_product((4, 2, 2, 1, 1, 2, 1, 3, 5, 1, 4), 6, tuple(2 + i % 2 for i in range(11)))
            assert v == 100776960 and all(d[i][1:4] == (111974400, 139968000, 167961600) for i in (1, 6, 8))
            assert [d[i][0] for i in (1, 6, 8)] == [274337280, 261273600, 261273600]
            best = "Transfer one unit from index 1 to 2."
        elif tag == "disk-branching":
            pts = (
                (0, 5),
                (1, 0),
                (1, 4),
                (2, 0),
                (2, 9),
                (4, 1),
                (5, 5),
                (5, 7),
                (6, 0),
                (6, 2),
                (6, 6),
                (6, 9),
                (7, 5),
                (8, 1),
                (9, 4),
            )
            d = geometric_split(pts, [(1, 0), (0, 1), (1, -1), (1, 1)], 4, 4)
            assert [d[k] for k in ((0, 1, 1), (1, 0, 2), (1, -1, -2))] == [
                (6, 5, 2, 4),
                (7, 5, 3, 4),
                (7, 5, 3, 4),
            ]
            best = "Split at y≤1."
        else:
            raise ValueError(tag)
        assert q["options"][q["gold"]] == best

    return verify


def _lr3():
    from itertools import product, combinations
    from math import comb, gcd

    def _gram():
        # Exhaust all small representatives with image in K and D(H)=0.
        flags = set()
        for u in product((-1, 0, 1), repeat=8):
            cols = [(0, 0), u[:2], u[2:4], u[4:6], u[6:8]]
            ok = all(not y or not any(cols[3]) for x, y in cols)
            weak = all(y * cols[3][1] == 0 for x, y in cols)
            strong = not any(cols[3])
            flags.add((ok, weak, strong))
        assert flags == {
            (True, True, True),
            (True, True, False),
            (False, True, False),
            (False, False, False),
        }

    def _phases():
        # Relative translation multiplier measured in thirds, cosine phase in radians.
        good = [(s, k) for s in (1, -1) for k in range(3) if (k + 2) % 3 == 0 and 2 - s == s]
        assert good == [(1, 1)]

    def _sums():
        for x, y in product(range(-3, 4), repeat=2):
            u, v = (x * x + x * y + y * y) ** 3, (x * y * (x + y)) ** 2

            def U(n):
                return (x + y) ** n + (-x) ** n + (-y) ** n

            def W(n):
                m = 6 * n + 2
                return U(m) * U(m + 1) - U(2 * m + 1)

            s = u * u - 6 * u * v + 3 * v * v
            t = 2 * u * v**3 + 3 * v**4

            def error(n, a, b):
                return W(n + 3) - a * W(n + 2) + b * W(n + 1) - v**6 * W(n)

            assert not any(error(n, s, t) for n in range(5))
            if (x, y) == (1, 2):
                assert error(0, s, 3 * u * v**3 + 2 * v**4) and error(0, u * u - 3 * u * v + 6 * v * v, t)

    def _cover():
        # Test every subspace of the four block parities, and every affine offset.
        spaces = {frozenset([0])}
        for i in range(1, 16):
            spaces |= {s | frozenset(j ^ i for j in s) for s in spaces}
        assert len(spaces) == 67
        ok = set()
        for s in spaces:
            for t in range(16):
                if t in s or any(t ^ (1 << i) in s for i in range(4)):
                    continue
                if {(i, j) for i, j in combinations(range(4), 2) if t ^ (1 << i) ^ (1 << j) in s} == {
                    (0, 1),
                    (2, 3),
                }:
                    ok.add((tuple(sorted(s)), t))
        assert ok == {((0, 15), 12), ((0, 15), 3)}

    def _pascal():
        n = 18

        def act(v, coeff):
            return [sum(c * v[(i - j) % n] for j, c in enumerate(coeff)) % 3 for i in range(n)]

        def step(v):
            return act(v, [comb(6, j) for j in range(7)])

        def rank(rows):
            piv = {}
            for v in rows:
                for i in range(n):
                    if not v[i]:
                        continue
                    if i not in piv:
                        piv[i] = [x * v[i] % 3 for x in v]
                        break
                    v = [(x - v[i] * y) % 3 for x, y in zip(v, piv[i])]
            return len(piv)

        unit = [[int(i == j) for j in range(n)] for i in range(n)]
        v = step(act(unit[0], [1, -4, 6, -4, 1]))
        space = []
        while rank(space + [v]) > len(space):
            space.append(v)
            v = step(v)
        assert len(space) == 3
        for eig, sizes in [(0, (2, 2, 1, 1, 1, 1)), (1, (3, 3, 1))]:
            rows = unit
            for k in range(5):
                assert n - rank(space + rows) == sum(min(k, i) for i in sizes)
                rows = [[(a - eig * b) % 3 for a, b in zip(step(v), v)] for v in rows]

    def _jet():
        def prod(fs):
            c = [1]
            for f in fs:
                a = [0] * (len(c) + len(f) - 1)
                for i, u in enumerate(c):
                    for j, v in enumerate(f):
                        a[i + j] += u * v
                c = a
            return c

        fs = [[-2, 1], [3, -2, 1], [3, 1]]

        def poly(ds):
            f = [[1, 0, 1]] * 2
            for n, d, g in zip((2, 3, 4), ds, fs):
                f += [g] * (n + d) + [g[::-1]] * (n - d)
            return prod(f)

        def jet(p):
            return tuple(sum(comb(i, j) * c for i, c in enumerate(p)) for j in range(3))

        p = poly((0, 0, 0))
        square = prod([p, p[::-1]])
        for i, j, k in product(range(-2, 3), range(-3, 4), range(-4, 5)):
            q = poly((i, j, k))
            assert prod([q, q[::-1]]) == square
            assert (jet(p) == jet(q)) == (6 * i + 4 * j + k == 0)

    def _grid():
        primes = (5, 13, 17)

        def signs(x):
            return tuple(1 if pow(x, (p - 1) // 2, p) == 1 else -1 for p in primes)

        N = 5 * 13 * 17
        assert signs(-1) == (1, 1, 1) and signs(2) == (-1, -1, 1)
        units = [j for j in range(1, N) if gcd(j, N) == 1]
        fixed = [j for j in units if signs(j) == (1, 1, 1)]
        assert len(fixed) * 8 == len(units)

        def parts(j):
            a, b, c = signs(j)
            return (a * b, c), (a * c, b), (b * c, a * c)

        ok = []
        for i in range(3):
            ok.append(
                all(
                    (
                        {u * j * m % N for u in fixed for m in (1, 2)}
                        == {k for k in units if parts(k)[i] == parts(j)[i]}
                    )
                    for j in units
                )
            )
        assert ok == [True, False, False]

    def _flip():
        # Verify each local contribution. Then form the full equality graph on four-sets.
        def val(s):
            a = [0] * 4
            for (i, j), r in zip(combinations(range(4), 2), s):
                a[i if r else j] += 1
            return a.count(3) - a.count(0)

        for a, b, c, d, e in product(range(2), repeat=5):
            z = [a, b, c, d, e]
            assert val([0] + z) - val([1] + z) == (c == d) - (a == b)
        nodes = {s: s for s in combinations(range(12), 4)}

        def root(t):
            while nodes[t] != t:
                t = nodes[t]
            return t

        for i, j in combinations(range(6), 2):
            for k in range(6, 12):
                for u, v in combinations(sorted(set(range(12)) - {i, j, k}), 2):
                    r = [root(tuple(sorted((u, v, a, b)))) for a, b in combinations([i, j, k], 2)]
                    nodes[r[0]] = nodes[r[1]] = r[2]
        assert len({root(t) for t in nodes if t[0] < 6}) == 1
        assert len({root(t) for t in nodes}) == 1 + comb(6, 4)

    def verify(q):
        cases = {
            "gram-cubes": (_gram, "Require d j d=0."),
            "circle-commutant": (_phases, "Use b=φ c with frequencies k≡1 mod 3."),
            "paired-power-sums": (_sums, "Use (u²−6uv+3v², 2uv³+3v⁴)."),
            "affine-cover-relations": (_cover, "Take U={0000,1111} and T={1100,0011}."),
            "pascal-quotient": (_pascal, "Use (2,2,1,1,1,1) and (3,3,1)."),
            "reciprocal-jet": (_jet, "Use 6i+4j+k=0."),
            "cosine-grid-classes": (_grid, "Use (χ₅χ₁₃, χ₁₇)."),
            "weighted-triangle-flips": (
                _flip,
                "Use a common weight on sets meeting red, with the rest arbitrary.",
            ),
        }
        f, best = cases[q["id"][6:]]
        f()
        assert q["options"][q["gold"]] == best
        return True

    return verify


def _lg3():
    """Standard-library certificates. Each result is indexed by the mathematical action text."""
    from fractions import Fraction as F
    from itertools import combinations, product
    from functools import lru_cache
    from collections import Counter, defaultdict
    from math import prod

    def _hankel():
        c = (4, 2, 7, 3, 4, 1, 3, 3, 5, 3)
        H = tuple(tuple(c[i + j] for j in range(6)) for i in range(5))

        def cuts(B):
            for i in range(1, len(B)):
                yield B[:i], B[i:]
            for j in range(1, len(B[0])):
                yield tuple(r[:j] for r in B), tuple(r[j:] for r in B)

        @lru_cache(None)
        def trees(B, h):
            # Keep all attained (leaf count, cost) pairs instead of optimizing a split.
            w = min(sum(x * x for r in B for x in r), max(map(sum, B)) * max(map(sum, zip(*B))))
            ans = {(1, w)}
            if h:
                for x, y in cuts(B):
                    ans.update(
                        (i + j, s + t) for i, s in trees(x, h - 1) for j, t in trees(y, h - 1) if i + j <= 6
                    )
            return ans

        ans = {}
        for k, name in [(1, "column"), (2, "two columns"), (4, "four columns")]:
            X, Y = list(cuts(H))[3 + k]

            def best(h, l):
                return min(s + t for i, s in trees(X, h - 1) for j, t in trees(Y, h - 1) if i + j <= l)

            assert best(1, 2) == 414
            assert best(2, 3) == {1: 414, 2: 413, 4: 404}[k]
            assert best(3, 5) == {1: 396, 2: 403, 4: 398}[k]
            assert best(3, 6) == {1: 396, 2: 396, 4: 398}[k]
            assert best(4, 5) == {1: 396, 2: 403, 4: 396}[k]
            ans[f"Separate the first {name}."] = best(3, 5) <= 396
        return ans

    def _moment():
        m = [(3, 6), (4, 5), (2, 7), (4, 5), (1, 4), (4, 6)]

        @lru_cache(None)
        def energy(I):
            # Orthogonalize the three test monomials by successive Schur complements.
            B = [[F(1, i + j + 1) for j, v in I] + [F(u)] for i, u in I]
            z = 0
            while B:
                row = B[0]
                z += row[-1] ** 2 / row[0]
                B = [[v - r[0] / row[0] * w for v, w in zip(r[1:], row[1:])] for r in B[1:]]
            return z

        def choice(I, j):
            return min(value(I + ((j, u),)) for u in m[j])

        def value(I):
            if len(I) == 3:
                return energy(tuple(sorted(I)))
            return max(choice(I, k) for k in range(6) if k not in dict(I))

        for j, u, table in [
            (2, 7, [1281, 9495, 9495, 5440, 5440]),
            (4, 4, [F(1395, 2), 5276, 5440, 7476, F(12560, 9)]),
        ]:
            assert [choice(((j, u),), k) for k in range(6) if k != j] == table
        for j, k, u, r in [(1, 2, 4, 13680), (4, 5, 5, 11520)]:
            assert min(energy(((3, u), (j, v), (k, w))) for v, w in product(m[j], m[k])) == r
        return {f"Measure m{t}.": choice((), j) >= 11000 for j, t in enumerate("₂₃₄", 2)}

    def _pursuit():
        D = range(2, 20)
        large = {n for n in D if any(n % p == 0 for p in (7, 11, 13, 17, 19))}
        small = set(D) - large
        # Compute maximal guaranteed sets backward. A position survives a miss
        # safely when every neighbor lies in the winning set for its report.
        layers = [({frozenset()}, {frozenset()})]

        def maximal(S):
            return {x for x in S if not any(x < y for y in S)}

        def preds(x):
            return {n for n in D if ({n - 1, n + 1} & set(D)) <= x}

        for _ in range(6):
            prev = {frozenset(preds(a | b)) for a, b in product(*layers[-1])}
            layers.append(
                tuple(maximal({p.intersection(C) | {i} for p in prev for i in C}) for C in [large, small])
            )

        def cost(S):
            return next(j for j, (U, V) in enumerate(layers) if any(S <= t for t in U | V))

        def children(S, i):
            R = {j for n in S - {i} for j in (n - 1, n + 1)}
            return R & large, R & small

        ans = {}
        for i in (11, 14, 17):
            x, y = children(large, i)
            assert len(x) <= 2 and len(y) == 6
            assert [max(map(cost, children(y, j))) for j in sorted(y)] == {
                11: [6, 6, 6, 5, 6, 6],
                14: [5] * 6,
                17: [6, 6, 6, 6, 5, 4],
            }[i]
            ans[f"Guess {i}."] = max(cost(x), cost(y)) <= 5
        return ans

    def _fractions():
        def choices(n):
            return [(x, y) for x, y in combinations(range(n + 1, 67), 2) if x * y == n * (x + y)]

        def moves(S):
            for n, k in Counter(S).items():
                if k > 1:
                    a = list(S)
                    a.remove(n)
                    for u, v in choices(n):
                        yield tuple(sorted(a + [u, v]))

        @lru_cache(None)
        def finish(S):
            if len(set(S)) == len(S):
                return 0
            return 1 + min(map(finish, moves(S)), default=float("inf"))

        ans = {}
        for x, y in [(15, 60), (18, 36), (20, 30)]:
            assert (x, y) in choices(12)
            S = tuple(sorted([9, 9, 12, 15, 18, 20, x, y]))
            assert len(list(moves(S))) == 3
            assert finish(S) == {15: 3, 18: float("inf"), 20: 4}[x]
            ans[f"Insert {x} and {y}."] = finish(S) <= 3
        return ans

    def _integral_fourier():
        cases = []
        for b, c, d, t in product(product((0, 1), repeat=2), (0, 1), product((0, 1), repeat=2), (0, 1)):

            def valid(p, q):
                X = {}
                for r, k in product(range(2), repeat=2):
                    X[2 * r, k] = (-1) ** ((r + b[k]) * p + (k + c) * q)
                for k in range(2):
                    X[1, k] = 1j ** (p * (-1) ** d[k]) * (-1) ** ((k + t) * q)
                    X[3, k] = X[1, k].conjugate()
                for i, j in product(range(4), range(2)):
                    a = sum(v * 1j ** ((-i * u) % 4) * (-1) ** (j * w) for (u, w), v in X.items())
                    assert a.imag == 0
                    if a.real % 8:
                        return False
                return True

            Z = all(valid(i, j) for i, j in product(range(4), range(2)))
            cases.append((Z, sum(b) % 2, sum(d) % 2, (c + t) % 2))
        assert len(cases) == 64 and sum(t[0] for t in cases) == 32
        return {
            f"Require {s}.": all(z[0] == (z[i] == z[j]) for z in cases)
            for s, i, j in [("b₀+b₁=d₀+d₁", 1, 2), ("b₀+b₁=c+t", 1, 3), ("d₀+d₁=c+t", 2, 3)]
        }

    def _layers():
        # A basis homomorphism s -> u has shift a >= (u-s)+.
        # The smallest possible round-trip shift is a+(s-u)+.
        # The kernel condition is a >= min((u-r+1)+,1+(u-r-1)+) - (s-r)+.
        # max over r occurs at r=s since the inner minimum is nonincreasing
        # and changes by at most 1. Separate the three signs of u-s.
        def gap(x):
            return max(x, 0)

        for t in (-2, -1, 0, 1, 2):
            forced = min(gap(t + 1), 1 + gap(t - 1))
            assert forced == max(gap(t), 1 - gap(-t))

        def passes(s, u, a, b, c):
            return all(
                a + gap(s - r) >= min(gap(u - r + b), c + gap(u - r - c)) for r in range(1, max(s, u) + 3)
            )

        trials = []
        for s, u in product(range(2, 12), repeat=2):
            for a in range(gap(u - s), u):
                # C is the specified transfer between different chains and
                # vanishes on the target. Thus the square-zero test always passes.
                trials.append((a + gap(s - u) > 0, passes(s, u, a, 1, 1), passes(s, u, a, 2, 1), True))
        assert (True, True, False, True) in trials and (False, False, False, True) in trials
        return {
            f"Require {t}.": all(z[i] == z[0] for z in trials)
            for i, t in enumerate(
                ["C Kᵣ ⊆ Kᵣ₋₁ + A Kᵣ₊₁", "C Kᵣ ⊆ Kᵣ₋₂ + A Kᵣ₊₁", "C² Kᵣ ⊆ Kᵣ₋₁ + A² Kᵣ₊₂"], 1
            )
        }

    def _shears():
        M = tuple(
            (2, 2, 1, 2, 1)[i] if i == j else int(10 * i + j in (1, 42, 24, 14))
            for i, j in product(range(5), repeat=2)
        )
        ops = [(i, j) for i, j in product(range(5), repeat=2) if abs(i - j) == 1]

        @lru_cache(None)
        def coeff(B, i, j):
            C = [0] * 25
            D = [0] * 25
            for a in range(5):
                C[5 * i + a] += B[5 * j + a]
                C[5 * a + j] -= B[5 * a + i]
            D[5 * i + j] = -B[5 * j + i]
            return [tuple(x) for x in (C, D) if any(x)]

        def step(V, ij):
            return V | frozenset(C for B in V for C in coeff(B, *ij))

        def count(V):
            return sum(any(a) for a in zip(*V))

        ans = {}
        for i, j in [(2, 1), (2, 3), (3, 2)]:
            layer = {step(frozenset([M]), (i, j))}
            numbers = []
            for _ in range(5):
                numbers.append(max(map(count, layer)))
                layer = {step(V, p) for V in layer for p in ops}
            assert numbers == [11, 14] + {21: [18, 22, 25], 23: [16, 20, 23], 32: [18, 21, 24]}[10 * i + j]
            assert any(count(V) == 25 for V in layer)
            ans[f"Apply {i}{j}."] = numbers[-1] == 25
        V = frozenset([M])
        for p in [(2, 1), (0, 1), (1, 0), (4, 3), (3, 2)]:
            V = step(V, p)
        assert count(V) == 25
        return ans

    def _roots():
        # At depth d the two numerators use the common denominator 12^d.
        @lru_cache(None)
        def value(x, y, bag):
            return min((max(replies(x, y, bag, i)) for i in set(bag)), default=max(x, y))

        def replies(x, y, bag, i):
            t = list(bag)
            t.remove(i)
            u, v = x * (1 << i), y * (4 >> i)
            return [value(12 * y, u + 2 * v, tuple(t)), value(12 * y, 2 * u + v, tuple(t))]

        r = [[F(x * 93312, 12**6) for x in replies(2, 3, (0, 0, 1, 1, 2, 2), i)] for i in range(3)]
        assert r == [[58530, 39054], [41466, 36978], [30607, 40397]]
        return {
            f"Use {t}.": max(v) <= 7 * 93312 // 16 for t, v in zip(["(⁴√x,y)", "(√x,√y)", "(x,⁴√y)"], r)
        }

    def _punctures():
        allpts = set(product(range(8), range(12)))
        loops = [(2, 3), (3, 6), (5, 3)]
        loops.append(tuple(-sum(t) for t in zip(*loops)))

        def move(a, g):
            return ((a[0] + g[0]) % 8, (a[1] + g[1]) % 12)

        components = []
        while allpts:
            S = {next(iter(allpts))}
            while True:
                T = {move(a, g) for a in S for g in loops} | S
                if T == S:
                    break
                S = T
            allpts -= S
            ends = 0
            for g in loops:
                D = S.copy()
                while D:
                    x = next(iter(D))
                    ends += 1
                    while x in D:
                        D.remove(x)
                        x = move(x, g)
            chi = -2 * len(S) + ends
            components.append((2 - chi, ends - 1))
        assert len(components) == 3
        return {
            f"Use S({g}) ∨ B({b}).": all((2 * g, b) == w for w in components)
            for g, b in [(21, 23), (19, 27), (23, 19)]
        }

    def _unitary():
        # The complex structure J exchanges eigenspaces s and 1/s, so the
        # nonunit pairs contribute full unitary factors. A self-paired plane
        # has the antiunitary commutant of [[0,-1],[1,0]] times conjugation.
        spectrum = Counter([F(2)] * 3 + [F(1, 2)] * 3 + [F(1)] * 2)
        pairs = []
        for s, k in spectrum.items():
            assert spectrum[1 / s] == k
            if s > 1:
                pairs.append(k)
        assert spectrum[1] == 2
        for a, b in product((1, 1j), repeat=2):
            # J(w)=(-bar(w2),bar(w1)). The homogeneous quadratic identities
            # giving orthogonality and volume are conjugate norms.
            p, q = -b.conjugate(), a.conjugate()
            assert a.conjugate() * p + b.conjugate() * q == 0
            assert a * q - b * p == a.conjugate() * a + b.conjugate() * b
        # Connected central factors U(1) from U(k), two components from SU(2).
        # SU(k) has k scalar central elements, SO(3) just one.
        wanted = ([f"U({k})" for k in pairs] + ["SU(2)"], 2)
        groups = [(["U(3)", "SU(2)"], 2), (["SU(3)", "U(1)", "SU(2)"], 3 * 2), (["U(3)", "SO(3)"], 1)]
        return {"Identify G with " + " × ".join(f) + ".": (f, c) == wanted for f, c in groups}

    def _queue():
        def responses(s):
            digits = str(int(s[0]) * int(s[1]))
            return [s[1:] + t for t in dict.fromkeys((digits, digits[::-1]))]

        @lru_cache(None)
        def win(s, h):
            if "6" in s:
                return True
            if h == 0:
                return False
            return any(all(win(v, h - 1) for v in responses(u)) for u in [s, s[::-1]])

        def d(s):
            return next(t for t in range(7) if win(s, t))

        ans = {}
        for x, depths in [("29345", [3, 4]), ("93452", [5, 4]), ("34529", [5, 3])]:
            assert x in "52934" * 2
            T = responses(x)
            assert len(T) == 2 and list(map(d, T)) == depths
            ans[f"Start with {x}."] = all(win(s, 4) for s in T)
        for s, r in [
            ("934518", [[2, 2], [5]]),
            ("934581", [[4, 4], [3]]),
            ("345227", [[5, 3], [2, 4]]),
            ("452912", [[6, 6], [4]]),
        ]:
            assert [list(map(d, responses(v))) for v in (s, s[::-1])] == r
        return ans

    def _tails():
        profiles = [
            (2, 3, 3, 3, 3, 3, 3, 4, 3, 2, 6, 3),
            (2, 3, 3, 3, 3, 8, 2, 4, 8, 4, 8, 4),
            (2, 3, 3, 3, 2, 3, 6, 2, 8, 4, 4, 3),
        ]

        def gain(p, K):
            return prod(1 + F(b - a, K[b - 1]) for a, b in zip((0,) + p, p))

        ans = {}
        for i in (2, 3, 4):
            G = defaultdict(lambda: [0] * 3)
            for r in range(3):
                for I in combinations(range(i + 1, 12), r):
                    P = (i,) + I + (12,)
                    for k, K in enumerate(profiles):
                        G[P[1]][k] = max(G[P[1]][k], gain(P, K))
            sets = [{j for j, t in G.items() if t[k] >= F(61, 4)} for k in range(3)]
            assert all(sets)
            assert max(map(min, G.values())) == {2: F(125, 8), 3: 15, 4: 14}[i]
            if i == 3:
                assert sets == [{4, 5, 6, 7}, {7}, {4, 5, 6, 8}]
            if i == 4:
                assert sets == [{5, 6, 7, 8, 9, 10}, {7}, {5, 6, 8}]
            ans[f"Move to {i}."] = bool(set.intersection(*sets))
        return ans

    def _fibres():
        # Give the R-module after pure terms are removed and b is divided out.
        # Every positive exponent pair of total degree divisible by 3 can be
        # reduced by pure cubes to a pair in [1,3]^2. Check these residues and
        # the exceptional p-axis for inclusion in the vanishing ideal.
        def member(i, j):
            return min(i, j) >= 0 and (i + j) % 3 == 0

        def exact(G):
            if any(not member(i, j) or min(i, j) == 0 for i, j in G):
                return False
            return all(
                any(member(i - u, j - v) for u, v in G)
                for i, j in product(range(1, 4), repeat=2)
                if member(i, j)
            )

        good = [(2, 1), (1, 2)]
        # The coordinate ring has p-exponents in the semigroup <2,3>.
        p1 = any(2 * i + 3 * j == 1 for i, j in product(range(2), repeat=2))
        return {
            "Use ℂ[s³] + b(s²p R + sp² R).": exact(good),
            "Use ℂ[s³,sbp²,s³bp³].": p1,
            "Use ℂ[s³] + b(s²p R + sp² R + p³ R).": exact(good + [(0, 3)]),
        }

    def _skew():
        # Up to independent rotations the two orthogonal factors have only
        # the determinant signs as components. Enumerate every sign and transpose.
        valid = [True] * 3
        for p, q, a, b in product((-1, 1), repeat=4):
            for t in range(2):
                d = p * q
                truth = True
                for i, j, k, l in product((-1, 0, 1), repeat=4):
                    x, y = (j, k) if not t else (k, j)
                    C = (p * q * i, p * x, q * y, l)
                    truth &= (a * b - (C[0] * C[3] - C[1] * C[2])) ** 2 == (1 - (i * l - j * k)) ** 2
                for h, w in enumerate((d, (-1) ** t * d, (-1) ** t)):
                    valid[h] &= truth == (a * b == w)
        # In the ruling-preserving case the sign matrices of rank one are
        # precisely the factorizable ones.
        assert {(a, b, c, d) for a, b, c, d in product((-1, 1), repeat=4) if a * d == b * c} == {
            (a * c, a * d, b * c, b * d) for a, b, c, d in product((-1, 1), repeat=4)
        }
        return dict(zip(["Use εδ=d.", "Use εδ=(−1)ᵗd.", "Use εδ=(−1)ᵗ."], valid))

    def _chase():
        D = set(product(range(6), range(7)))
        Y = [(0, 1), (1, 0), (4, 1)]

        def dist(a, b):
            return abs(a[0] - b[0]) + abs(a[1] - b[1])

        N = {x: sorted(y for y in D if dist(x, y) == 1) for x in D}

        @lru_cache(None)
        def wins(x, y, h):
            if not h:
                return False
            return any(z == y or all(wins(z, r, h - 1) for r in N[y]) for z in N[x])

        assert [sum(wins(x, y, h) for x, y in product(D, repeat=2)) for h in range(8)] == [
            0,
            142,
            150,
            166,
            198,
            252,
            346,
            490,
        ]
        ans = {}
        for z in [(1, 2), (2, 3), (3, 2)]:
            assert z in N[2, 2] and max(dist(z, y) for y in Y) == 4
            needed = [max(next(h for h in range(8) if wins(z, r, h)) for r in N[y]) for y in Y]
            assert needed == {(1, 2): [2, 5, 7], (2, 3): [4, 5, 5], (3, 2): [6, 4, 3]}[z]
            ans[f"Move to ({z[0]},{z[1]})."] = max(needed) <= 5
        return ans

    def _rotations():
        # Work on arc-wise sums directly, rather than multisets of rotations.
        W = (4, 2, 0, 1, 2, 0, 4, 2, 4, 1, 0)

        def step(L, j, k):
            a, d = L[j]
            b, m = L[-1]
            return L + [(tuple(x + y for x, y in zip(a[k:] + a[:k], b)), d + m)]

        def score(L):
            w, m = L[-1]
            return F(min(w), m)

        def follow(L, path):
            for j, k in path:
                L = step(L, j, k)
            return score(L)

        ans = {}
        for i in (1, 2, 4):
            L = step([(W, 1)], 0, i)
            assert score(L) == F(1, 2)
            assert max(score(step(L, j, k)) for j in range(2) for k in range(11)) == 1
            top = [
                max(follow(L, [(a, k), (b, l)]) for k, l in product(range(11), repeat=2))
                for a, b in product(range(2), range(3))
            ]
            if i == 1:
                assert follow(L, [(1, 8), (2, 6), (1, 10)]) == F(8, 5)
            if i == 2:
                assert follow(L, [(0, 9), (2, 10), (3, 6)]) == F(5, 3)
            if i == 4:
                assert follow(L, [(0, 10), (1, 8)]) == F(7, 5)
            assert max(top) == {1: F(11, 8), 2: F(4, 3), 4: F(7, 5)}[i]
            ans[f"Start with k={i}."] = max(top) >= F(7, 5)
        return ans

    @lru_cache(None)
    def _actions(tag):
        return {
            "hankel-cut-depth": _hankel,
            "moment-query-tree": _moment,
            "smooth-walk-pursuit": _pursuit,
            "unit-fraction-collisions": _fractions,
            "integral-fourier-symmetries": _integral_fourier,
            "commuting-commutator-layers": _layers,
            "shear-support-growth": _shears,
            "adaptive-root-averaging": _roots,
            "puncture-cover-wedge": _punctures,
            "unitary-pair-stabilizer": _unitary,
            "queue-orientation": _queue,
            "tail-profile-timing": _tails,
            "polynomial-fibre-algebra": _fibres,
            "skew-block-preservers": _skew,
            "grid-pursuit-placement": _chase,
            "rotated-product-proof": _rotations,
        }[tag]()

    def verify(q):
        v = _actions(q["family"])
        assert set(q["options"].values()) == v.keys() and sum(v.values()) == 1
        assert v[q["options"][q["gold"]]]
        return True

    return verify


def _ls3():
    """Exact independent certificates for the Leanstral state transfers."""
    from collections import Counter
    from fractions import Fraction as F
    from functools import lru_cache
    from itertools import combinations, permutations, product
    from math import comb

    @lru_cache(None)
    def _answers(name):
        # The certificates depend only on the fixed mathematical instance.  Option
        # order and the submitted answer are checked afresh, even after a rotation.
        return tuple(CHECKS[name][1]().items())

    def verify(q):
        name = q["family"]
        assert q["id"] == "lean4-" + name and q["source"] == "leanstral"
        key, _ = CHECKS[name]
        assert q["trajectory_key"] == key
        results = dict(_answers(name))
        assert set(q["options"]) == set("ABC") and set(q["options"].values()) == set(results)
        assert sum(results.values()) == 1
        assert [k for k, v in q["options"].items() if results[v]] == [q["gold"]]
        return True

    def cyclic():
        W = dict(zip("AD BD CD AC BC CA DE DF EF FE".split(), [1, 1, 1, 2, 1, 3, 1, 1, 3, 1]))

        def apply(q, r, e):
            i, j = map("ABCDEF".index, e)
            assert e in r and q[i] > 0
            z = list(q)
            z[j] += F(z[i] ** 2, 4 * W[e])
            z[i] = 0
            return tuple(z), r - {e}

        z = (2, 2, 2, 3, -3, -2)
        paths = ["AD BD DE CD DF EF", "BD AC CD DE EF", "CD AD DE BD DF EF"]
        ans = {}
        for e, p, size, last in zip(
            ("AD", "BD", "CD"),
            paths,
            [[1, 6, 21, 46, 68], [1, 6, 21, 46, 64], [1, 6, 20, 43, 62]],
            [F(1, 3), 0, F(1, 2)],
        ):
            state = (z, frozenset(W))
            for a in p.split():
                state = apply(*state, a)
            assert max(state[0]) <= 0
            states = {apply(z, frozenset(W), e)}
            for n, t in zip(size, [4, 2, 2, 1, last]):
                assert len(states) == n and min(max(q) for q, r in states) == t
                states = {apply(q, r, a) for q, r in states for a in r if q[ord(a[0]) - 65] > 0}
            assert any(max(v) <= 0 for v, r in states)
            ans[f"Spend {e}."] = last <= 0
        return ans

    def cesaro():
        terms = (("CBD", "EFB"), ("CEB", "EDF"), ("BFA", "EBD"), ("EBC", "FCA"))
        universe = "ABCDEF"

        def ok(word, p):
            return "".join(c for c in p if c in word) == word[: sum(c in p for c in word)]

        out = {}
        for x, second in zip("AEF", ["EF", "AD", "AC"]):

            def check(p):
                return tuple(any(ok(w, p) for w in term) for term in terms)

            assert "".join(y for y in universe if y != x and all(check(x + y))) == second
            if x != "F":
                assert not any(all(check(x + y + z)) for y, z in permutations(universe.replace(x, ""), 2))
            records = {x + "".join(p): check(x + "".join(p)) for p in permutations(universe.replace(x, ""))}
            for i in range(4):
                assert any(all(v[:i] + v[i + 1 :]) for v in records.values())
            out[f"Send {x} to infinity."] = any(map(all, records.values()))
        assert all(check("FCAEBD"))
        return out

    def midpoints():
        X = (2, 6, 8, 10, 14, 17, 18)
        Y = (6, 8, 9, 9, 13, 13, 17)

        def step(x, a, b):
            v = list(x)
            v.remove(a)
            v.remove(b)
            return tuple(sorted(v + [(a + b) // 2] * 2))

        out = {}
        for a, b, sizes in [
            (2, 6, [1, 9, 28, 53, 71]),
            (6, 10, [1, 4, 7, 8, 13, 20, 19]),
            (10, 14, [1, 8, 20, 39, 63, 66]),
        ]:
            S = {step(X, a, b)}
            assert sum(i * i for i in X) - sum(i * i for i in next(iter(S))) == 8
            for d in range(1, 8):
                assert len(S) == sizes[d - 1]
                if Y in S:
                    break
                S = {
                    u
                    for x in S
                    for i, j in combinations(x, 2)
                    if i != j and (i + j) % 2 == 0
                    for u in [step(x, i, j)]
                    if all(sum(u[:k]) <= sum(Y[:k]) for k in range(1, 7))
                }
            assert d == len(sizes) and Y in S
            out[f"Average {a} and {b}."] = d <= 5
        return out

    def cancellation():
        out = {}
        for e, counts in zip((2, 49, 51), [[1, 4, 15, 65, 328], [1, 4, 16, 72, 374], [1, 4, 15, 66, 341]]):
            base = frozenset([8, 10, 59])
            assert e in {abs(a - b) for a, b in combinations(base, 2)}
            S = {base | {e}}
            for n in counts:
                assert len(S) == n
                least = min(min(u) for u in S)
                S = {u | {abs(a - b)} for u in S for a, b in combinations(u, 2) if abs(a - b) not in u}
            assert any(1 in u for u in S)
            out[f"Derive P({e})."] = least == 1
        return out

    def split():
        def G(a, b):
            left, mid, right = [comb(a + b, i) * a**i * b ** (a + b - i) for i in (a - 1, a, a + 1)]
            exact = F(left + mid + right, mid)
            assert exact == 1 + F(a, a + 1) + F(b, b + 1)
            return exact

        @lru_cache(None)
        def v(s):
            if len(s) == 1:
                return F(1)
            return max(
                G(sum(A), sum(s - A)) * v(A) * v(s - A)
                for j in range(1, len(s))
                for a in combinations(s, j)
                for A in [frozenset(a)]
                if min(s) in a
            )

        out = {}
        for a, expected in zip(
            ("1237", "1246", "1345"),
            [(37485, 2288, 157949, 7560), (4743, 286, 858287, 41472), (87927, 5200, 10775651, 532224)],
        ):
            A = frozenset(map(int, a))
            B = frozenset(range(1, 9)) - A
            assert (sum(A), sum(B)) == (13, 23)
            assert (v(A), v(B)) == (F(*expected[:2]), F(*expected[2:]))
            out["Group {" + ",".join(a) + "} against its complement."] = G(13, 23) * v(A) * v(B) >= 990
        return out

    CHECKS = {
        "cyclic-square-payments": ("i158", cyclic),
        "iterated-cesaro-cutoffs": ("r21", cesaro),
        "midpoint-proof-length": ("i205", midpoints),
        "cancellation-lemma-chain": ("m25", cancellation),
        "factorial-split-gain": ("p437", split),
    }

    def positive():
        # The norm estimate is the sum of this exact quadratic identity coordinate by coordinate
        # and the Jensen deficits of the rows of P. A quadratic is fixed by a 3x3 grid.
        for x, y in product((-1, 0, 1), repeat=2):
            assert 3 * (x * x + 2 * y * y) - (x + 2 * y) ** 2 == 2 * (x - y) ** 2
        # The telescoping weights 1,2 leave just two terms on either end at any depth.
        for n in (3, 4):
            weights = Counter()
            for i in range(n):
                weights.update({i: -3, i + 1: 1, i + 2: 2})
            assert dict((i, a) for i, a in weights.items() if a) == {0: -3, 1: -2, n: 3, n + 1: 2}
        M = ((1, 0, 1, 0), (1, 0, 1, 0), (0, 1, 0, 1), (0, 1, 0, 1))
        P = tuple(tuple(F(a, 2) for a in row) for row in M)
        Q = tuple(zip(*P))

        def mv(M, v):
            return tuple(sum(a * b for a, b in zip(r, v)) for r in M)

        assert all(sum(r) == 1 for r in P + Q)
        rows = {}
        # Period two follows from the tail estimate.  Eliminate y1 from the two
        # resulting formal linear equations in noncommuting P and T=transpose(P).
        # A monomial is (word acting on y_j, j); the empty word is the identity.
        eq0 = {("", 0): 3 - 2, ("P", 1): -1}
        eq1 = {("", 1): 3 - 2, ("P", 0): -1}
        elim = Counter(eq0)
        elim.update({("P" + w, j): c for (w, j), c in eq1.items()})
        relation = {w: c for (w, j), c in elim.items() if j == 0 and c}
        assert all(j == 0 or c == 0 for (w, j), c in elim.items())
        # Conversely y1=P y0 realizes this relation: a reduction to zero of both
        # formal residuals verifies sufficiency without sampling any particular P.
        for eq in (eq0, eq1):
            res = Counter()
            for (word, j), c in eq.items():
                res[(word + "P" * j).replace("PP", "")] += c
            assert not any(res.values())
        for label, word, A, B, x in [
            ("P²", "PP", P, P, (1, 1, 1, 1)),
            ("PᵀP", "TP", Q, P, (1, 2, 1, 2)),
            ("PPᵀ", "PT", P, Q, (1, 1, 2, 2)),
        ]:
            assert mv(A, mv(B, x)) == x
            valid = relation == {"": 1, word: -1}
            assert valid == (mv(P, mv(P, x)) == x)
            rows["Use the fixed space of " + label + "."] = valid
        return rows

    def matmul(A, B):
        return tuple(tuple(sum(a * b for a, b in zip(u, v)) for v in zip(*B)) for u in A)

    def glide():
        T = ((1, 1, 0, 0), (0, 1, 0, F(1, 6)), (0, 1, -1, 0), (0, 0, 0, 1))
        T2 = matmul(T, T)
        assert T2[:3] == ((1, 2, 0, F(1, 6)), (0, 1, 0, F(1, 3)), (0, 0, 1, F(1, 6)))
        T12 = T2
        for _ in range(5):
            T12 = matmul(T12, T2)
        assert T12 == ((1, 12, 0, 11), (0, 1, 0, 2), (0, 0, 1, 1), (0, 0, 0, 1))
        # u=cos(2π·3y), v=sin(2π·(y−2z−1/12)). Anti-period by half-turn or reflection.
        assert matmul(((0, 3, 0, 0), (0, 1, -2, -F(1, 12))), T) == (
            (0, 3, 0, F(1, 2)),
            (0, -1, 2, F(1, 12)),
        )
        # 3a and a−2b integral imply 6a,6b integral. The two witnesses give an upper
        # bound on common periods while the even iterate gives a matching lower bound.
        upper = {(a, b) for a, b in product(range(6), repeat=2) if 3 * a % 6 == 0 and (a - 2 * b) % 6 == 0}

        def subgroup(a, b):
            return {(i * a % 6, i * b % 6) for i in range(6)}

        assert subgroup(6 * T2[1][-1], 6 * T2[2][-1]) == upper
        return {
            "Use (" + s + ").": subgroup(a, b) == upper
            for s, a, b in [("1/3,1/6", 2, 1), ("1/3,−1/6", 2, -1), ("1/6,1/3", 1, 2)]
        }

    def rec_period():
        # For a primitive root r of order d, r^(j-i)=1 or B/A=r^(i+j).
        # The two possible periods or the difference between reflection centers
        # ensure d≤21. A fixed ratio r^c is impossible if 2n=c+d/2 mod d.
        def alias(d, c, i, j):
            return (j - i) % d == 0 or (c - i - j) % d == 0

        possible = set()
        for d in range(3, 22):
            if 18 % d == 21 % d == 0:
                possible.add(d)
            for c in range(d):
                if not (alias(d, c, 0, 18) and alias(d, c, 6, 27)):
                    continue
                if d % 2 == 0 and any((2 * n - c - d // 2) % d == 0 for n in range(d)):
                    continue
                possible.add(d)
        assert possible == {3, 5, 7, 9, 15, 21}
        # Odd-order cosine examples cannot vanish. The product-to-sum identity
        # cos²(u)−cos(u−v)cos(u+v)=sin²(v) gives determinant one.
        for d, c in [(15, 18), (21, 18), (9, 33)]:
            assert d % 2 == 1 and alias(d, c, 0, 18) and alias(d, c, 6, 27)
            assert not any(all(alias(d, c, n, n + i) for n in range(d)) for i in range(1, d))
        from math import lcm

        assert lcm(*possible) == lcm(15, 21, 9)
        return {f"Use {m}ℤ.": m == lcm(*possible) for m in (315, 210, 378)}

    def marginals():
        # Each minimal cut must survive. Connected shores give all minimal cuts.
        # Nonminimal boundaries split into disjoint smaller boundary edge sets.
        keep = [True] * 3
        for half in [((0, 1), (0, 2), (1, 2)), ((0, 1), (0, 2), (0, 3))]:
            n = max(max(e) for e in half) + 1
            V = frozenset(range(2 * n))
            E = set(half) | {(a + n, b + n) for a, b in half} | {(0, n)}

            def has(a, b):
                return (min(a, b), max(a, b)) in E

            def comps(U):
                remaining = U
                out = []
                while remaining:
                    S = frozenset([min(remaining)])
                    while True:
                        N = S | {v for v in U if any(has(a, v) for a in S)}
                        if N == S:
                            break
                        S = N
                    out.append(S)
                    remaining = remaining - S
                return out

            def boundary(S):
                return {e for e in E if len(S.intersection(e)) == 1}

            def tree_free(S):
                return sum(a in S and b in S for a, b in E) == len(S) - len(comps(S))

            def path(S):
                return any(all(has(a, b) for a, b in zip(t, t[1:])) for t in permutations(S))

            failures = []
            for mask in range(1, 2 ** len(V) - 1, 2):
                S = frozenset(a for a in V if mask >> a & 1)
                R = V - S
                if len(comps(S)) > 1 or len(comps(R)) > 1:
                    child = comps(S) if len(comps(S)) > 1 else comps(R)
                    assert set.union(*(boundary(c) for c in child)) == boundary(S)
                    assert all(0 < len(boundary(c)) < len(boundary(S)) for c in child)
                if 2 * abs(int(0 in S) - int(n in S)) <= sum(1 if e == (0, n) else 3 for e in boundary(S)):
                    continue
                failures.append(
                    [len(comps(S)) == len(comps(R)) == 1, tree_free(S) or tree_free(R), path(S) and path(R)]
                )
            assert len(failures) == 1
            keep = [p and q for p, q in zip(keep, failures[0])]
        return dict(
            zip(
                [
                    "Test cuts where both shores are connected.",
                    "Test cuts where at least one shore is a forest.",
                    "Test cuts where both shores have a spanning path.",
                ],
                keep,
            )
        )

    def lifts():
        def mul(M, N):
            a, b, c, d = M
            e, f, g, h = N
            return tuple(z % 4 for z in (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h))

        def subgroup(g):
            e = (1, 0, 0, 1)
            powers = {e}
            m = mul(e, g)
            while m != e:
                powers.add(m)
                m = mul(m, g)
            assert len(powers) == 4
            return powers

        def ok(a, b, c, d, x, y):
            u, v = a * x + b * y, c * x + d * y
            twiceL = 3 * (x - u) + 2 * (y - v)
            return (twiceL + 2 * (u * v - x * y)) % 4 == 0

        good = {
            (a, b, c, d)
            for a, b, c, d in product(range(4), repeat=4)
            if (a * d - b * c) % 4 == 1
            and all(ok(a, b, c, d, x, y) for x, y in product(range(4), repeat=2))
        }
        return {
            f"Use the subgroup generated by [[{a},{b}],[{c},{d}]].": subgroup((a, b, c, d)) == good
            for a, b, c, d in [(1, 0, 1, 1), (3, 0, 1, 3), (1, 2, 1, 3)]
        }

    def module():
        # Compute over S[X]/(X³−X²+qX−r). The coefficients of X² have degree
        # at most four in either independent parameter, so a 5×5 grid identifies them.
        grid = list(product(range(5), repeat=2))
        scores = [[], [], []]
        for q, r in grid:

            def coeff(P):
                v = list(P) + [0] * (5 - len(P))
                for i in (4, 3):
                    v[i - 1] += v[i]
                    v[i - 2] -= q * v[i]
                    v[i - 3] += r * v[i]
                return v[2]

            def mul(P, Q):
                v = [0] * (len(P) + len(Q) - 1)
                for i, a in enumerate(P):
                    for j, b in enumerate(Q):
                        v[i + j] += a * b
                return v

            YZ = [q, -1, 1]
            Y2Z2 = mul(YZ, YZ)
            Y2Z2[4] += 1
            Y2plusZ2 = [1 - 2 * q, 0, -1]
            values = [coeff(Y2Z2), coeff(mul([0, 0, 1], Y2plusZ2)), coeff(mul(Y2plusZ2, Y2plusZ2))]
            assert values == [1, -q, 3 * q - 1]
            for v, L in zip(values, scores):
                L.append(v)
        # The reduction basis is independent: the cyclic evaluation determinant
        # is the ordinary Vandermonde times the three nonzero prefactors of B.
        return {
            "Use B(1), B(X), B(" + s + ").": len(set(v)) == 1 and v[0] != 0
            for s, v in zip(["X⁴+Y²Z²", "X²(Y²+Z²)", "(Y²+Z²)²"], scores)
        }

    def determinant(a):
        if not a:
            return 1
        return sum(
            (-1) ** i * z * determinant([r[:i] + r[i + 1 :] for r in a[1:]]) for i, z in enumerate(a[0])
        )

    def nonprincipal():
        # Check the affine cone and primitive relation in exponent coordinates.
        # If b≥c, the coefficients of (A,B,C,E) are (d,n−d−2b,b−c,c).
        # Interchange b,c and C,D in the other chamber.
        R = [(1, 0, 0, 1), (1, 0, 0, 0), (2, 1, 0, 0), (2, 0, 1, 0), (2, 1, 1, 0)]
        for j in (2, 3):
            chamber = [R[i] for i in (0, 1, j, 4)]
            assert abs(determinant(chamber)) == 1
            for n, b, c, d in chamber:
                assert 2 * max(b, c) + d <= n
                v = d, n - d - 2 * max(b, c), abs(b - c), min(b, c)
                assert v == tuple(int((n, b, c, d) == r) for r in chamber)
        rel = tuple((-1) ** i * determinant(R[:i] + R[i + 1 :]) for i in range(5))
        assert abs(rel[1]) == 2 and rel[0] == 0
        perms = {
            p
            for p in permutations(range(5))
            if all(R[p[i]][0] == R[i][0] for i in range(5))
            and any(all(rel[p[i]] == s * rel[i] for i in range(5)) for s in (1, -1))
        }
        a, b, c = (1, 0, 2, 3, 4), (0, 1, 3, 2, 4), (0, 1, 2, 3, 4)
        return {
            "Allow one transposition in degree two, fixing all other primitives.": perms == {b, c},
            "Allow one transposition in degree one, fixing all other primitives.": perms == {a, c},
            "Allow independent transpositions in degrees one and two, fixing the other primitives.": perms
            == {a, b, c, (1, 0, 3, 2, 4)},
        }

    def rank(rows):
        pivots = {}
        for a in rows:
            v = list(map(F, a))
            while any(v):
                i = next(i for i, x in enumerate(v) if x)
                if i not in pivots:
                    pivots[i] = [x / v[i] for x in v]
                    break
                v = [y - v[i] * x for x, y in zip(pivots[i], v)]
        return len(pivots)

    def isotropic():
        # Any three coordinate indices give the same restrictions on two pulled-back
        # quadrics. Such triples cover every coefficient; shared indices identify scalars.
        def mon(v):
            return [x * y for i, x in enumerate(v) for y in v[i:]]

        def basis(i, j=-1, a=1, b=0):
            return tuple(a * (t == i) + b * (t == j) for t in range(3))

        boundary = []
        for i, j, k in permutations(range(3)):
            boundary.extend(
                [
                    (basis(i), basis(j)),
                    (basis(i, j, 1, 1), basis(i, j, 1, -1)),
                    (basis(i, j, 3, 4), basis(k, a=5)),
                    (basis(k, a=5), basis(i, j, 3, 4)),
                ]
            )
        interior = [(x, tuple(d * t for t in y)) for x, y in boundary for d in (2, 3, 4)]
        for x, y in boundary + interior:
            assert sum(a * b for a, b in zip(x, y)) == 0
        assert rank([mon(x + y) for x, y in boundary]) == 19
        assert rank([mon(x + y) for x, y in interior]) == 20
        # The 2x2 pencil block determinant is −a²−(c+bt)². At t=i the imaginary
        # part gives 2bc=0. Invertibility and positivity force c=0 and |b|=a.
        # The two rival actions are separated by scalar i and a nonreal orthogonal block.
        C = ((5, 4j), (-4j, 5))
        assert matmul(tuple(zip(*C)), C) == ((9, 0), (0, 9))
        # The same normalized pencil block occurs on each pair of coordinates.
        # Evaluate det(A'+tB') modulo t²+1 and compare the two coefficients.
        # Degree two in each coefficient makes this interpolation exact.
        for a, b, c in product((-1, 0, 1), repeat=3):
            z = c + b * 1j
            d = a * (-a) - z * z
            assert (d.real, d.imag) == (b * b - a * a - c * c, -2 * b * c)
        # With b nonzero and a positive, d=0 gives c=0 and b=±a.
        # After normalization, polarization fixes the complex bilinear form.
        # Pairing T(iv)−iT(v) against a real basis for the range determines the
        # difference: real pairings against e_j and i e_j give coordinates ±1.
        real_pairing = [[int(i == j) * (1 if i < 3 else -1) for j in range(6)] for i in range(6)]
        assert rank(real_pairing) == 6
        return {
            "Generate by positive real scalings, Oₙ(ℂ) and C.": rank([mon(x + y) for x, y in interior])
            == 20
            and rank([mon(x + y) for x, y in boundary]) == 19,
            "Generate by nonzero complex scalings, Oₙ(ℂ) and C.": ((1j * 1j) ** 2).real <= 0,
            "Generate by positive real scalings, real orthogonal matrices and C.": C[1][0].imag == 0,
        }

    CHECKS.update(
        {
            "positive-orbit-subspace": ("p272", positive),
            "glide-translation-periods": ("i206", glide),
            "determinant-recurrence-periods": ("p321", rec_period),
            "ordered-marginal-cuts": ("p74", marginals),
            "central-lift-symmetry": ("m119", lifts),
            "equivariant-sphere-module": ("p244", module),
            "nonprincipal-factor-symmetry": ("h14", nonprincipal),
            "isotropic-cone-symmetries": ("p190", isotropic),
        }
    )

    def tournament():
        initial = frozenset("10 02 30 40 05 21 31 14 15 23 42 52 43 53 45".split())
        change = frozenset("02 03 12 13 14 15 23 25 35 45".split())
        target = frozenset(e[::-1] if "".join(sorted(e)) in change else e for e in initial)

        def successors(E):
            for t in combinations("012345", 3):
                sub = {e for e in E if set(e) <= set(t)}
                if len(set(e[0] for e in sub)) == 3:
                    yield "".join(t), (E - sub) | {e[::-1] for e in sub}

        assert Counter(e[0] for e in target) == Counter(e[0] for e in initial)
        out = {}
        for a in ("012", "035", "124"):
            E = dict(successors(initial))[a]
            assert len(E - target) == 9
            assert min(len(V - target) for _, V in successors(E)) == 6
            M = {"".join(sorted(e)) for e in E - target}
            T = [frozenset("".join(pair) for pair in combinations(t, 2)) for t in combinations("012345", 3)]
            assert sum(set.union(*map(set, tr)) == M for tr in combinations(T, 3)) == 1
            S = {E}
            for d in range(3):
                S = {V for R in S for _, V in successors(R)}
            out[f"Reverse the triangle on {a}."] = target in S
        return out

    def compressed():
        def join(x, y, b):
            if not b:
                return min(F(1), x + y)
            if x == y == 1:
                return F(1)
            return (x + y - 2 * x * y) / (1 - x * y)

        @lru_cache(None)
        def value(v, k):
            if len(v) == 1:
                return v[0]
            return min(
                join(value(v[:i], j), value(v[i:], k - j - b), b)
                for i in range(1, len(v))
                for b in range(min(1, k) + 1)
                for j in range(k - b + 1)
            )

        X = tuple(F(a, 10) for a in [2, 2, 1, 1, 2, 1, 2])
        out = {}
        for i, cost in zip([2, 4, 5], [F(13, 20), F(37, 58), F(23, 35)]):
            v = X[: i - 1] + (X[i - 1] + X[i],) + X[i + 1 :]
            assert v[i - 1] == F(3, 10) and value(v, 1) == F(5, 7)
            best = value(v, 2)
            assert best == cost
            out[f"Merge distances {i} and {i + 1}."] = best <= F(16, 25)
        return out

    def bern():
        # Store integer exponents and their exact rational lower bounds directly.
        seeds = frozenset((a, F(a + 10, 10)) for a in (2, 3, 5))

        def step(v, w):
            return v[0] + w[0], v[1] * w[1]

        out = {}
        for a, b, sizes in [
            (2, 2, [1, 9, 73, 491, 2806]),
            (5, 5, [1, 7, 40, 218, 1107]),
            (3, 5, [1, 8, 49, 264, 1319]),
        ]:
            S = {seeds | {(a + b, dict(seeds)[a] * dict(seeds)[b])}}
            results = set()
            for i, n in enumerate(sizes, 1):
                assert len(S) == n
                results.update((x, y) for s in S for j, x in s if j == 13 for k, y in s if k == 14)
                if i == 4:
                    assert results
                if i == 5:
                    break
                S = {
                    s | {z}
                    for s in S
                    for v in s
                    for w in s
                    if v <= w
                    for z in (step(v, w),)
                    if z[0] <= 14 and z not in s
                }
            assert max(x for x, y in results) >= F(31, 10) and max(y for x, y in results) >= F(10, 3)
            if a != 2:
                assert max(x for x, y in results) == F(1944, 625)
                assert max(x for x, y in results if y >= F(10, 3)) == F(1521, 500)
                assert (F(117, 40), F(54756, 15625)) in results
            out[f"Combine exponents {a} and {b}."] = any(
                x >= F(31, 10) and y >= F(10, 3) for x, y in results
            )
        return out

    def signs():
        def branch(X, a, b):
            Y = list(X)
            Y.remove(a)
            Y.remove(b)
            return [tuple(sorted(Y + ([k] if k else []))) for k in [abs(a - b), a + b]]

        @lru_cache(None)
        def cost(X, d):
            if X and 2 * max(X) > sum(X):
                return 0
            if not d:
                return 999
            return min(
                (1 + sum(cost(U, d - 1) for U in branch(X, a, b)) for a, b in combinations(X, 2)),
                default=999,
            )

        X = (2, 4, 8, 9, 11, 15, 17)
        assert all(sum(a * b for a, b in zip(X, p)) != 0 for p in product((-1, 1), repeat=7))
        out = {}
        for a, b, p in [(2, 17, [5, 4]), (4, 15, [4, 2]), (8, 11, [4, 4])]:
            v = [cost(U, 4) for U in branch(X, a, b)]
            assert v == p and min(v) >= 2
            out[f"Compare {a} and {b}."] = 1 + sum(v) <= 7
        return out

    def word():
        # Use prefix strings to encode all intermediate binary trees.
        def split(w):
            p = 1
            for i, c in enumerate(w):
                p += 1 if c == "*" else -1
                if p == 0:
                    return w[: i + 1], w[i + 1 :]
            raise ValueError(w)

        def edits(w):
            yield "*" + w + w
            if w[0] != "*":
                return
            a, b = split(w[1:])
            if a == b:
                yield a
            if a[0] == "*":
                x, y = split(a[1:])
                yield "**" + y + b + x
                yield "**" + b + x + y
            for z in edits(a):
                yield "*" + z + b
            for z in edits(b):
                yield "*" + a + z

        # Independently parse and check the displayed ten-step chain.
        proof = "((xy)z) (((xx)y)z) (((x(xx))y)z) ((((xx)y)x)z) ((((xy)x)x)z) (((xx)(xy))z) (((xy)z)(xx)) (((yz)x)(xx)) ((x(xx))(yz)) ((xx)(yz)) (x(yz))"
        chain = [w.replace("(", "*").replace(")", "") for w in proof.split()]
        assert len(chain) == 11 and max(map(len, chain)) == 9
        assert all(z in set(edits(w)) for w, z in zip(chain, chain[1:]))
        target = "*x*yz"
        dist = {target: 0}
        S = {target}
        for d, n in enumerate([4, 15, 20, 27, 44, 56, 73, 80, 112, 140, 143], 1):
            S = {v for w in S for v in edits(w) if len(v) <= 9 and v not in dist}
            assert len(S) == n
            dist.update(dict.fromkeys(S, d))
        out = {}
        for x in "xyz":
            t = "**xyz".replace(x, "*" + x + x)
            assert dist[t] in (9, 11)
            out[f"Replace {x} by ({x}{x})."] = 1 + dist[t] <= 10
        return out

    def nested():
        rows = [(1, 2, 3, 4, 0)]
        req = {}
        for i, t in enumerate([1, 4, 0, 2, 0], 1):
            data = [t]
            for j in range(1, 5):
                v = data[-1]
                req[i, j] = frozenset((a, b) for a, b in [(i, j - 1), (i - 1, v)] if a > 0 and b > 0)
                data.append(rows[i - 1][v])
            rows.append(tuple(data))
        T = frozenset([(4, 3), (5, 4)])
        V = T
        while True:
            U = V.union(*(req[t] for t in V))
            if U == V:
                break
            V = U
        assert [tuple(rows[i][j] for j in range(1, 5) if (i, j) in V) for i in range(1, 6)] == [
            (2, 3, 4, 0),
            (0, 1, 2, 3),
            (4, 3, 2),
            (3, 2, 3),
            (2, 2, 2, 2),
        ]

        def kept(D):
            return D & T.union(*(req[w] for w in V - D))

        @lru_cache(None)
        def minimum(D):
            live = len(kept(D))
            if D == V:
                return live
            return max(live, min(minimum(D | {v}) for v in V - D if req[v] <= D))

        D = frozenset()
        peaks = [0] * 5
        for v in sorted(V):
            assert req[v] <= kept(D)
            D = D | {v}
            peaks[v[0] - 1] = max(peaks[v[0] - 1], len(kept(D)))
        assert peaks == [3] * 5
        assert {v for v in V if not req[v]} == {(1, 1), (3, 1), (5, 1)}
        return {f"Derive F({i},1).": minimum(frozenset([(i, 1)])) <= 3 for i in [1, 3, 5]}

    CHECKS.update(
        {
            "tournament-triangle-route": ("p39", tournament),
            "compressed-distance-chain": ("i124", compressed),
            "shared-bernoulli-products": ("i162", bern),
            "cosine-sign-splitting": ("i6", signs),
            "associativity-word-proof": ("p106", word),
            "nested-row-frontier": ("i101", nested),
        }
    )
    return verify


def _tp4():
    from itertools import combinations, permutations, product
    from collections import defaultdict
    from fractions import Fraction as F
    from functools import lru_cache

    def transition(n):
        def step(v, i):
            a, b, r = [(9, 4, 6), (8, 6, 5), (6, 8, 5)][i]
            a, b = (a if v & 1 else 0), (b if v & 2 else 0)
            s = a * (12 - b)
            t = b * (12 - a)
            return [12 * (12 - a) * (12 - b), s * (12 - r), t * (12 - r), 12 * a * b + r * (s + t)]

        @lru_cache(None)
        def best(v, s):
            if sum(s) == 0:
                return int(v in n)
            return max(play(v, s, i) for i, c in enumerate(s) if c)

        def play(v, s, i):
            t = list(s)
            t[i] -= 1
            return sum(y * best(w, tuple(t)) for w, y in enumerate(step(v, i)))

        return [play(3, (2, 2, 2), i) for i in range(3)]

    def updates():
        p, q = (2, 4, 2, 8, 4), (4, 10, 4, 6, 2)

        def nxt(c, i):
            a = p[i] * c[(i + 1) % 5] + q[i] * c[(i + 2) % 5]
            if a < 10 * c[i]:
                return tuple(a if j == i else 10 * x for j, x in enumerate(c))

        d = [{nxt((1,) * 5, i)} for i in (0, 2, 4)]
        for k in range(2, 11):
            d = [{u for c in t for i in range(5) for u in [nxt(c, i)] if u} for t in d]
            yield k, [min(map(max, t)) for t in d], [min(map(sum, t)) for t in d]

    def boxadvance(n):
        def value(u, v, k):
            for j in range(k):
                u, v = v, 1 + v / u
            return u, v

        def step(box, k):
            corners = [value(u, v, k) for u, v in product(*box)]
            return tuple((min(v), max(v)) for v in zip(*corners))

        def search(box, r, first):
            if not r:
                return max(abs(v - 2) for ab in box for v in ab)
            return min(
                search(step(box, k), r - k, 0) for k in range(1, min(3, r) + 1) if not first or k == first
            )

        return [search(((F(1), F(3)), (F(1), F(4))), n, i) for i in (1, 2, 3)]

    def cube():
        verdict = []
        for d in (27, 28, 90):
            group = []
            for a in (-6, -5, -4):
                sets = [
                    z for z in combinations(set(range(-7, 8)) - {a}, 4) if sum(x**3 for x in z) == d - a**3
                ]
                group.append((len(sets), sorted(set(sets[0]).intersection(*sets))))
            verdict.append(group)
        assert verdict == [
            [(5, [3, 6]), (9, []), (10, [])],
            [(3, []), (3, []), (3, [])],
            [(3, []), (5, [-1]), (3, [])],
        ]
        return "Enter (−4)³ first."

    def walk():
        ds = [(i, j) for i, j in product(range(-13, 14), repeat=2) if i * i + j * j == 169]

        def grow(t, limit):
            return {
                (x + i, y + j)
                for i, j in ds
                for x, y in t
                if not limit or (0 <= x + i <= 16 and 0 <= y + j <= 21)
            }

        opts = ((2, 4), (14, 12), (15, 17))
        for x, y in opts:
            assert (x - 2, y - 17) in ds and len(grow({(x, y)}, True)) == 4
        for limited, expect in [(False, [5, 5, 5]), (True, [7, 5, 7])]:
            d = {(4, 11): 0}
            for i in range(1, 8):
                d.update({p: i for p in grow(tuple(d), limited) - d.keys()})
            assert [d[p] for p in opts] == expect
        return "Move to (14,12)."

    def rational():
        S = {4, 5, 11, 19, 24}

        def after(order):
            y = F(13)
            for a in order:
                y = (y + a) ** 2 / y
            return y

        def result(i, j, c, d):
            return min(after((i, j, c, *r, d)) for r in permutations(S - {i, j}))

        pairs = [(21, 341), (46, 385), (20, 363)]
        for i, n in zip([4, 5, 24], [1562947, 1563061, 1566576]):
            v = max(min(result(i, j, c, d) for j in S - {i}) for c, d in pairs)
            assert int(v * 1000) == n
        return "Apply coefficient 4 first."

    def rails():
        z = transition((3,))
        assert z == [3178680967642742784, 3255234318863695872, 3219401613635223552]
        return "Use M first."

    def tree():
        adj = defaultdict(list)
        for e in "01 02 03 14 25 36 57 68 69".split():
            a, b = map(int, e)
            adj[a].append(b)
            adj[b].append(a)

        @lru_cache(None)
        def prob(i, s, t, r):
            if i == 0 and s == 1023:
                return 6**t
            if t == 0:
                return 0
            normal = sum(prob(j, s | (1 << j), t - 1, r) for j in adj[i]) * (6 // len(adj[i]))
            if not r:
                return normal
            return max(normal, 6 * max(prob(j, s | (1 << j), t - 1, False) for j in adj[i]))

        def start(t):
            return [F(prob(i, 1 | (1 << i), t - 1, True), 6 ** (t - 1)) for i in (1, 2, 3)]

        assert start(20) == [F(31, 31104)] * 3
        assert [x * 746496 for x in start(22)] == [2206, 2209, 2210]
        return "Go to 3."

    def bags():
        initial = ((1, 4, 7), (2, 3, 7), (3, 3, 6))

        def value(s, i, x, d):
            if not d:
                return F(0)
            score = F(0)
            for j, y in enumerate(s[i]):
                if y < x:
                    continue
                u = s[:i] + (s[i][:j] + s[i][j + 1 :],) + s[i + 1 :]
                score += (y + max(value(u, k, y, d - 1) for k, t in enumerate(u) if t)) / 3
            return score / len(s[i])

        for t, expected in [(2, [F(142, 81)] * 3), (3, [F(887, 486), F(905, 486), F(1360, 729)])]:
            assert [value(initial, i, 0, t) for i in range(3)] == expected
        return "Draw from N."

    def toll():
        v = (0, 166, 192, 204, 244, 298, 268, 294, 348, 290, 204, 244, 172, 156, 0)

        def charge(i, h):
            return 70 * (1 + (i == 8)) + F(v[i - h] + v[i + h], 2)

        for i in range(1, 14):
            assert min(charge(i, h) for h in range(1, min(i, 14 - i, 4) + 1)) == v[i]
        assert [charge(5, h) for h in (1, 3, 4)] == [326, 340, 298]
        return "Split with h=4."

    def contraction():
        rows = []
        for k, z, t in updates():
            rows.append((z, t))
            if k == 7:
                break
        assert rows[0] == ([100] * 3, [404] * 3)
        assert rows[-1][0] == [6327680, 6450560, 6024576]
        assert all(100 * x > 61 * 10**k for k, (w, _) in enumerate(rows[:-1], 2) for x in w)
        return "Update index 4."

    def propagation():
        z = boxadvance(9)
        assert [int(v * 10000) for v in z] == [2350, 2014, 1676]
        return "Advance by 3."

    def horizon():
        def lower(a, b, c, d, p):
            return min(p * a + (1 - p) * c, p * b + (1 - p) * d)

        def value(a, b, c, d):
            options = [F(0), F(1)]
            if a - b - c + d:
                options.append((d - c) / (a - b - c + d))
            return max(lower(a, b, c, d, p) for p in options if 0 <= p <= 1)

        v = [F(0)] * 5 + [F(1), F(0)]
        for _ in range(3):
            v = [
                value(*(v[int(j)] for j in block)) for block in ["6116", "4541", "4351", "5305", "2226"]
            ] + [F(1), F(0)]
            if _ == 1:
                assert [lower(v[1], v[2], v[4], v[0], F(i, 4)) for i in (1, 2, 3)] == [0, 0, 0]
        assert [lower(v[1], v[2], v[4], v[0], F(i, 4)) for i in (1, 2, 3)] == [F(1, 10), F(1, 6), F(1, 12)]
        return "Play a=0 with probability 1/2."

    def increments():
        E = [0, 8, 18, 26, 29, 36, 37, 38, 57, 58]

        @lru_cache(None)
        def cost(a, b, d):
            if a == b:
                return 0
            if not d:
                return 10**6
            return min(E[i] - E[a] + cost(a, i - 1, d) + cost(i, b, d - 1) for i in range(a + 1, b + 1))

        assert [E[i] + cost(0, i - 1, 4) + cost(i, 9, 3) for i in (2, 3, 5)] == [79, 81, 88]
        return "Pivot at time 2."

    def verify(q):
        cases = {
            "cube": cube,
            "walk": walk,
            "rational": rational,
            "rails": rails,
            "tree": tree,
            "bags": bags,
            "toll": toll,
            "contraction": contraction,
            "propagation": propagation,
            "horizon": horizon,
            "increments": increments,
        }
        answer = cases[q["id"].split("-")[-1]]()
        assert q["options"][q["gold"]] == answer
        return True

    return verify


def _xa4():
    """Exact checks of the six finite decisions. No dataset or generator dependency."""
    from fractions import Fraction
    from functools import lru_cache
    from itertools import combinations, product
    from math import factorial, gcd, isqrt

    @lru_cache(None)
    def _interval():
        def primes(n):
            d = 2
            while d * d <= n:
                if n % d == 0:
                    yield d
                    while n % d == 0:
                        n //= d
                d += 1
            if n > 1:
                yield n

        divisors = {v: tuple(primes(v)) for v in range(167, 194)}
        small = {v for v, ps in divisors.items() if max(ps) <= 13}
        plan = {168: 3, 169: 13, 175: 7, 176: 11, 180: 5, 182: 2, 189: 7, 192: 3}
        assert small == set(plan)
        assert all(p in divisors[v] for v, p in plan.items())
        assert all(plan[i] != plan[j] or abs(i - j) >= 14 for i, j in combinations(plan, 2))

        @lru_cache(None)
        def force(lo, hi, used, target):
            if hi - lo + 1 == target:
                return True
            for new in (lo - 1, hi + 1):
                if not any(
                    force(min(lo, new), max(hi, new), used | {p}, target)
                    for p in reversed(divisors[new])
                    if p not in used
                ):
                    return False
            return True

        def offline(lo, p):
            values = sorted((i for i in range(lo, lo + 14) if i != 180), key=lambda i: len(divisors[i]))

            def assign(j, used):
                return j == len(values) or any(
                    assign(j + 1, used | {q}) for q in divisors[values[j]] if q not in used
                )

            return assign(0, {p})

        results = {}
        for p in divisors[180]:
            assert all(offline(lo, p) for lo in range(167, 181))
            assert force(180, 180, frozenset([p]), 13)
            results["Assign the prime %d to 180." % p] = force(180, 180, frozenset([p]), 14)
        force.cache_clear()
        return results

    @lru_cache(None)
    def _harmonic():
        x = (
            Fraction(6),
            Fraction(3, 2),
            Fraction(12, 13),
            Fraction(6, 7),
            Fraction(3, 4),
            Fraction(12, 19),
        )
        d = tuple(12 * (1 / a - 1) for a in x)
        assert sum(d) == 0 and d == (-10, -4, 1, 2, 4, 7)

        def mix(v, i, j):
            u = (v[i] + v[j]) / 2
            return tuple(sorted(v[:i] + v[i + 1 : j] + v[j + 1 :] + (u, u)))

        @lru_cache(None)
        def feasible(v, left):
            if not any(v):
                return True
            if sum(z != 0 for z in v) > 2 * left:
                return False
            return any(
                feasible(mix(v, i, j), left - 1) for i, j in combinations(range(6), 2) if v[i] != v[j]
            )

        results = {}
        for a, b in ((1, 2), (2, 4), (3, 6)):
            assert abs(d[a - 1] - d[b - 1]) == 6
            state = mix(d, a - 1, b - 1)
            cost = next(k for k in range(1, 7) if feasible(state, k - 1))
            results[r"Apply the replacement to \(x_%d,x_%d\)." % (a, b)] = cost <= 5
        feasible.cache_clear()
        return results

    @lru_cache(None)
    def _surd():
        # Derive the complete sorted solution set, including the case P = 9/2.
        rows = []
        a = 1
        while 2 * (a + 2) ** 3 >= 9 * a**3:
            b = a
            while 2 * (a + 2) * (b + 2) ** 2 >= 9 * a * b**2:
                L, R = 5 * a * b - 2 * a - 2 * b - 4, 2 * (a + 2) * (b + 2)
                if L > 0:
                    u = max(b, R // L + 1)
                    top = isqrt(6 * a * b * u // (L * u - R))
                    for A in range(2, top + 1):
                        den = L * A * A - 6 * a * b
                        if den <= 0 or A * A * R % den:
                            continue
                        c = A * A * R // den
                        if c < u:
                            continue
                        x, y, z = a + 1, b + 1, c + 1
                        assert (
                            6 * (A * A - 1) * (x * x - 1) * (y * y - 1) * (z * z - 1)
                            == (A * (x + 1) * (y + 1) * (z + 1)) ** 2
                        )
                        rows.append((A, x, y, z))
                b += 1
            a += 1
        rows.sort()
        assert len(rows) == len(set(rows)) == 12
        all_ids = frozenset(range(len(rows)))
        tests = {
            (j, v): frozenset(i for i, r in enumerate(rows) if r[j] == v)
            for j in range(4)
            for v in {r[j] for r in rows}
        }
        hard = frozenset([0, 1, 2, 3, 5, 6])
        assert all(min(len(hard & yes), len(hard - yes)) <= 1 for yes in tests.values())

        @lru_cache(None)
        def depth(m):
            if len(m) <= 1:
                return 0
            return 1 + min(max(depth(m & t), depth(m - t)) for t in tests.values() if m & t and m - t)

        results = {}
        for index, value in ((2, 5), (0, 4), (3, 7)):
            yes = tests[index, value]
            assert len(yes) == 2
            if index != 2:
                assert hard.isdisjoint(yes)
            cost = 1 + max(depth(yes), depth(all_ids - yes))
            results[r"Ask whether \(%s=%d\)." % ("Axyz"[index], value)] = cost <= 5
        depth.cache_clear()
        return results

    @lru_cache(None)
    def _chord():
        graph = [set() for _ in range(10)]
        for edge in "01 02 03 15 19 24 27 35 37 46 48 59 68 69 78".split():
            u, v = map(int, edge)
            graph[u].add(v)
            graph[v].add(u)
        assert all(len(n) == 3 for n in graph)

        def play(path):
            moves = graph[path[-1]].difference(path)
            if not moves:
                positions = sorted(path[::-1].index(v) + 1 for v in graph[path[-1]])
                assert positions[0] == 2 and 3 <= positions[1] < positions[2]
                return (positions[2],) * 3
            branches = [play(path + (j,)) for j in moves]
            choose = max if len(path) % 2 else min
            return (
                choose(row[0] for row in branches),
                min(row[1] for row in branches),
                max(row[2] for row in branches),
            )

        check = {"15": (9, 8), "19": (5, 8), "24": (7, 8), "27": (8, 8), "35": (9, 5), "37": (9, 7)}
        results = {}
        for a in graph[0]:
            for b in graph[a] - {0}:
                replies = sorted(graph[b] - {0, a})
                assert tuple(play((0, a, b, c))[0] for c in replies) == check[str(a) + str(b)]
            score, lo, hi = play((0, a))
            assert (lo, hi) == (5, 10)
            results["Append vertex %d to the path." % a] = score >= 9
        return results

    @lru_cache(None)
    def _mixed():
        def index(a, b, c):
            return a, min(b, c), max(b, c)

        def coefficient(a, b, c):
            return Fraction(
                factorial(a + b + c), 3 ** (a + b + c + 1) * factorial(a) * factorial(b) * factorial(c)
            )

        # Direct termwise integration independently tests signs, constants and multiplicities.
        def J(a, b, c):
            return sum(coefficient(a, i, j) for i in range(b + 1) for j in range(c + 1))

        states = [s for s in product(range(6), repeat=3) if s[1] <= s[2]]
        exact = {s: J(*s) for s in states}
        expansions, cost = {}, {}
        inf = float("inf")
        for s in states:
            a, b, c = s
            swap1, swap2 = index(b, a, c), index(c, a, b)
            assert exact[s] + exact[swap1] + exact[swap2] == 1
            if min(s) == 0 or a == b == c:
                cost[s] = 0
                continue
            step_a = index(a - 1, b, c)
            step_b, step_c, both = index(a, b - 1, c), index(a, b, c - 1), index(a, b - 1, c - 1)
            common = exact[step_b] + exact[step_c]
            assert 3 * exact[s] == exact[step_a] + common
            assert exact[s] - common + exact[both] == coefficient(a, b, c)
            expansions[s] = ({swap1, swap2} - {s}, {step_a, step_b, step_c}, {step_b, step_c, both})
            cost[s] = inf

        def count(children):
            return 1 + sum(cost[w] for w in children)

        # Successive passes permit one more level of proof. No optimal branch repeats a state.
        for _ in range(len(states) + 1):
            new = dict(cost)
            for s, rules in expansions.items():
                new[s] = min(map(count, rules))
            if new == cost:
                break
            cost = new
        else:
            raise AssertionError("Reduction costs did not stabilize")
        assert max(cost.values()) < inf
        totals = dict(zip(("product", "derivative", "difference"), map(count, expansions[(4, 3, 5)])))
        assert totals == {"product": 87, "derivative": 59, "difference": 61}
        return {
            "Use the %s rule at the root." % name: value == min(totals.values())
            for name, value in totals.items()
        }

    @lru_cache(None)
    def _product():
        def possible(start, N):
            def search(table, remaining):
                if N in table:
                    return True
                if not remaining:
                    return False
                reach = {
                    i * j
                    for i, j in combinations(table, 2)
                    if i > 1 and j > 1 and i * j <= N and gcd(i, j) == 1
                }
                if N in reach:
                    return True
                if remaining == 1:
                    return False
                reach.update(range(1, max(table)))
                return any(search(table | {w}, remaining - 1) for w in reach - table)

            return search(frozenset(range(1, 8)) | {start}, 3)

        results = {}
        for i, j in ((3, 7), (4, 5), (5, 6)):
            assert gcd(i, j) == 1 and 1 < i < j <= 7
            start = i * j
            reachable = tuple(possible(start, N) for N in (106, 218))
            assert any(reachable)
            text = r"Record \(A_{%d}=%d\) using indices %d and %d." % (start, start, i, j)
            results[text] = all(reachable)
        return results

    def verify(q):
        calculators = {
            "aops4-interval-prime-play": _interval,
            "aops4-harmonic-finish": _harmonic,
            "aops4-ordered-surd-queries": _surd,
            "aops4-endpoint-chord-play": _chord,
            "aops4-mixed-factorial-tree": _mixed,
            "aops4-truncated-product-proof": _product,
        }
        if q["id"] not in calculators:
            raise ValueError(q["id"])
        answers = calculators[q["id"]]()
        options = q["options"]
        if set(options) != set("ABC") or set(options.values()) != set(answers):
            raise ValueError("Unexpected action menu")
        winners = {letter for letter, text in options.items() if answers[text]}
        if len(winners) != 1 or winners != {q["gold"]}:
            raise AssertionError("Wrong decision key or nonunique optimum")
        return True

    return verify


def _xh4():
    """Exact checks for the six continuous HLE forks. No source files needed by verify."""
    from collections import Counter
    from fractions import Fraction as F
    from functools import lru_cache
    from itertools import combinations, permutations, product

    def eq(actual, expected):
        if actual != expected:
            raise ValueError((actual, expected))

    def maximum(scores):
        return {action: value == max(scores.values()) for action, value in scores.items()}

    def experts():
        # Sorting active credits after each spend removes only an irrelevant relabeling.
        def spend(x, wrong):
            post = [v - (i in wrong) for i, v in enumerate(x, 1)]
            return tuple(sorted(v for v in post if v))

        @lru_cache(None)
        def further(x):
            n = len(x)
            best = 0
            # A wrong vote on outcome 1 realizes every such subset, including ties.
            for size in range((n + 1) // 2, n + 1):
                for wrong in combinations(range(1, n + 1), size):
                    y = spend(x, wrong)
                    if y:
                        best = max(best, 1 + further(y))
            return best

        start = (3, 2, 3, 1, 3, 2)
        scores = {}
        for i, j, k in ((1, 3, 4), (2, 4, 5), (2, 4, 6)):
            x = spend(start, (i, j, k))
            eq((len(x), sum(x)), (5, 11))
            scores[f"Make experts {i}, {j} and {k} wrong this round."] = 1 + further(x)
        eq(tuple(scores.values()), (7, 8, 7))
        return {s: v >= 8 for s, v in scores.items()}

    def shapley():
        # Enumerate all orders separately, retaining the multiplicities of equal subsets.
        people = (1, 2, 3, 5)
        cost = dict(zip(people, (1, 3, 2, 4)))
        before = [r[: r.index(4)] for r in permutations(range(1, 6))]
        sums = list(map(sum, before))
        marginal = [(s + 4) ** 4 - s**4 for s in sums]
        mean = F(sum(marginal), len(marginal))
        eq(mean, 13200)
        eq([F(sum(s**j for s in sums), 120) for j in (1, 2, 3)], [F(11, 2), F(281, 6), 440])
        truth = [v >= mean for v in marginal]
        eq(truth, [s >= 8 for s in sums])

        def split(possible, p):
            return (
                tuple(i for i in possible if p in before[i]),
                tuple(i for i in possible if p not in before[i]),
            )

        @lru_cache(None)
        def value(possible, unasked, adaptive):
            if len({truth[i] for i in possible}) <= 1:
                return 0
            actions = unasked if adaptive else unasked[:1]
            return min(
                cost[p] * len(possible)
                + sum(
                    value(child, tuple(j for j in unasked if j != p), adaptive)
                    for child in split(possible, p)
                )
                for p in actions
            )

        root = tuple(range(120))
        scores = {}
        for i, pair, fixed in (
            (1, (350, 200), 710),
            (2, (300, 200), 930),
            (3, (240, 160), 710),
            (5, (170, 0), 650),
        ):
            rest = tuple(j for j in people if j != i)
            children = tuple(value(child, rest, True) for child in split(root, i))
            eq(children, pair)
            eq(min(value(root, (i,) + p, False) for p in permutations(rest)), fixed)
            if i == 2:
                eq(cost[i] * 120 + sum(children), 860)
                continue
            scores[f"Ask whether player {i} precedes 4."] = -(cost[i] * 120 + sum(children))
        eq(tuple(scores.values()), (-670, -640, -650))
        eq(value(root, people, True), -max(scores.values()))
        return maximum(scores)

    def meeting():
        @lru_cache(None)
        def law(t, j):
            # The current differing set is represented by the first t coordinates.
            a = range(t if j >= 1 else 14)
            b = range(t if j == 2 else 14)
            counts = Counter()
            for i, k in product(a, b):
                new = set(range(t)) ^ {i} ^ {k}
                counts[len(new)] += 1
            n = len(a) * len(b)
            if j == 0:
                eq(counts[t - 2], t * (t - 1))
                eq(counts[t + 2], (14 - t) * (13 - t))
            else:
                eq(counts[t + 2], 0)
                eq(F(counts[t - 2], n), F(t - 1, 14 if j == 1 else t))
            return tuple((next_t, F(count, n)) for next_t, count in counts.items())

        @lru_cache(None)
        def value(t, h, b):
            if not t:
                return F(1)
            if not h:
                return F(0)
            return max(actions(t, h, b))

        def actions(t, h, b):
            return tuple(
                sum(prob * value(next_t, h - 1, b - j) for next_t, prob in law(t, j))
                for j in range(min(2, b) + 1)
            )

        @lru_cache(None)
        def fixed(t, plan):
            if not t:
                return F(1)
            if not plan:
                return F(0)
            return sum(p * fixed(y, plan[1:]) for y, p in law(t, plan[0]))

        eq(
            [(value(4, 3, b), value(6, 3, b)) for b in (3, 4, 5)],
            [(F(363, 2744), F(45, 2744)), (F(303, 784), F(45, 784)), (F(51, 112), F(15, 112))],
        )
        for t, j in ((4, 2), (6, 0)):
            eq(actions(t, 3, 4)[j], value(t, 3, 4))
        values = actions(6, 4, 5)
        eq(values, tuple(F(n, 5488) for n in (795, 960, 620)))
        plans = [z for z in product(range(3), repeat=4) if sum(z) <= 5]
        eq(max(fixed(6, z) for z in plans), F(795, 5488))
        eq(fixed(6, (0, 1, 2, 2)), F(795, 5488))
        eq(max(fixed(6, z) for z in plans if z[0] != 0), F(3075, 21952))
        return maximum(
            dict(
                zip(
                    (
                        "Restrict neither walker this minute.",
                        "Restrict exactly one walker this minute.",
                        "Restrict both walkers this minute.",
                    ),
                    values,
                )
            )
        )

    def modulo():
        raw = (6, 7, 16, 20, 38, 40, 49, 92, 104, 110)

        @lru_cache(None)
        def best(v, left):
            # Use every survivor, including all currently ineffective entries.
            if not left:
                return v
            return max(best(v % a, left[:j] + left[j + 1 :]) for j, a in enumerate(left))

        def chains(v, left):
            if v <= 5:
                return {()} if v == 5 else set()
            return {
                (a,) + more
                for j, a in enumerate(left)
                if a <= v
                for more in chains(v % a, left[:j] + left[j + 1 :])
            }

        scores = {}
        for a, expected, bad in (
            (92, {(38, 7), (49, 20, 7)}, [7]),
            (104, {(16, 7), (49, 16, 6)}, [16]),
            (110, {(38, 20, 7), (49, 16)}, []),
        ):
            rest = tuple(j for j in raw if j != a)
            v = 180 % a
            eq(chains(v, rest), expected)
            after = {r: best(v, tuple(j for j in rest if j != r)) for r in rest}
            eq([r for r, score in after.items() if score < 5], bad)
            scores[rf"Reduce \(180\) modulo \({a}\)."] = min(after.values())
        eq(tuple(scores.values()), (4, 4, 5))
        # Committing to the first effective reduction after reaching 70 already fails
        # if the deletion is revealed too late. Preserve that reduction and modulus 6.
        rest = raw[:-1]
        for a in rest:
            if a <= 70:
                worst = min(
                    best(70 % a, tuple(j for j in rest if j not in (r, a))) for r in rest if r not in (6, a)
                )
                eq(worst < 5, True)
        return {s: v >= 5 for s, v in scores.items()}

    def chocolates():
        start = (16, 4, 8, 4, 16, 2, 8, 12, 18)
        goal = (18,) * 9

        def step(x, swap):
            z = list(x)
            if swap:
                i, j = swap - 1, swap % len(x)
                z[i], z[j] = z[j], z[i]
            y = []
            for i in range(len(x)):
                received = z[i] // 2 + z[i - 1] // 2
                y.append(received + received % 2)
            eq(min(x) <= min(y) <= max(y) <= max(x), True)
            return tuple(y)

        def units(x):
            return tuple(t // 2 for t in x)

        # Check the extremum bound for every local pair available in the entire run.
        for x, y in product(range(2, 19, 2), repeat=2):
            step((x, y), 0)
        trace = [start]
        plain = [start]
        for minute in range(1, 17):
            trace.append(step(trace[-1], {1: 2, 4: 7, 5: 5, 13: 2}.get(minute, 0)))
            plain.append(step(plain[-1], 2 if minute == 1 else 0))
        eq(units(trace[3]), (8, 9, 7, 4, 4, 5, 5, 4, 6))
        eq(units(trace[5]), (7, 8, 9, 7, 6, 5, 5, 5, 6))
        eq(units(trace[12]), (8, 8, 9, 9, 9, 9, 9, 9, 9))
        eq((trace.index(goal), plain.index(goal)), (13, 16))

        verdict = {}
        for a, first in (
            (2, (9, 6, 3, 2, 5, 5, 3, 5, 8)),
            (4, (9, 5, 3, 6, 5, 2, 3, 5, 8)),
            (5, (9, 5, 3, 3, 2, 5, 6, 5, 8)),
        ):
            x = step(start, a)
            eq(units(x), first)
            eq(sorted(first), [2, 3, 3, 5, 5, 5, 6, 8, 9])
            # Complete breadth-first propagation. Losing the initial maximum is irreversible.
            layer = {x}
            for minute in range(2, 14):
                layer = {step(y, swap) for y in layer for swap in range(10)}
                if minute == 2 and a != 2:
                    eq(max(sorted(y)[-2] for y in layer), 14)
                layer = {y for y in layer if max(y) == 18}
                if minute == 3 and a != 2:
                    eq(layer, set())
            verdict[f"Exchange the piles at seats {a} and {a + 1}."] = goal in layer
        return verdict

    def marbles():
        # For either bounded hitting function the two exterior half-lines have constant
        # values. Sum geometric tails at the two sites immediately outside the traps.
        r = F(1, 3)
        eq(2 * r / (1 - r), 1)
        side = r / (1 - r)
        across = r**3 / (1 - r)

        def hitting(torch, portal):
            a = r * torch + r**2 * portal
            b = r**2 * torch + r * portal
            diagonal = 1 - side
            det = diagonal**2 - across**2
            return ((diagonal * a + across * b) / det, (across * a + diagonal * b) / det)

        eq(hitting(1, 1), (1, 1))
        hit = hitting(0, 1)
        eq(hit, (F(3, 10), F(7, 10)))
        locations = (1, 5, 9)
        xs = (0, 4, 8, 12)
        weights = (3, 4, 9, 5)
        # Index 0 means portal, 1 torch. Each product has denominator 21*10^3.
        ratios = {}
        for m in locations:
            p = tuple(int(10 * hit[x > m]) for x in xs)
            ratios[m, 0] = p
            ratios[m, 1] = tuple(10 - z for z in p)

        @lru_cache(None)
        def leaf(a, b, c):
            return max(w * u * v * z for w, u, v, z in zip(weights, ratios[a], ratios[b], ratios[c]))

        @lru_cache(None)
        def branch(root, outcome, second, left, right):
            return sum(
                leaf((root, outcome), (second, z), (third, y))
                for z, third in enumerate((left, right))
                for y in (0, 1)
            )

        adaptive, fixed = {}, {}
        checks = []
        for m in locations:
            # Enumerate all 3^7 fully specified placement trees, guessing optimally at the leaves.
            rows = tuple(
                tuple(
                    max(branch(m, h, i, j, k) for j, k in product(locations, repeat=2)) for i in locations
                )
                for h in (0, 1)
            )
            checks.append(rows)
            adaptive[m] = max(
                branch(m, 0, a, b, c) + branch(m, 1, d, e, f)
                for a, b, c, d, e, f in product(locations, repeat=6)
            )
            eq(adaptive[m], sum(map(max, rows)))
            fixed[m] = max(
                branch(m, 0, i, j, j) + branch(m, 1, i, j, j) for i, j in product(locations, repeat=2)
            )
        eq(
            checks,
            [
                ((6860, 7497, 7497), (3654, 3675, 3654)),
                ((6860, 6860, 7448), (4312, 4459, 4018)),
                ((4340, 4361, 4508), (6811, 7105, 6517)),
            ],
        )
        eq(tuple(fixed.values()), (10640, 10878, 10976))
        eq(tuple(adaptive.values()), (11172, 11907, 11613))
        return maximum({f"Put the torch at {m} and the portal at {m + 1}.": v for m, v in adaptive.items()})

    _CASES = {
        "hle4-expert-elimination-order": ("revision", 741, experts),
        "hle4-shapley-probe-order": ("prim", 153, shapley),
        "hle4-cube-meeting-deadline": ("revision", 784, meeting),
        "hle4-modulus-loss-order": ("revision", 562, modulo),
        "hle4-chocolate-exchange-order": ("revision", 717, chocolates),
        "hle4-marble-location-probes": ("revision", 28, marbles),
    }

    def verify(q):
        source, row, solve = _CASES[q["id"]]
        eq((q["source"], q["source_row"]), (source, row))
        verdict = solve()
        options = q["options"]
        eq(set(options), set("ABC"))
        eq(set(options.values()), set(verdict))
        eq([letter for letter, action in options.items() if verdict[action]], [q["gold"]])
        return True

    return verify


def _xl4():
    """Verify three decisions following exact fragments of Goedel working notes."""
    from functools import lru_cache
    from itertools import permutations

    def acute():
        points = dict(
            zip(
                "ABCDEFGHI",
                ((14, 9), (19, 24), (9, 24), (8, 9), (17, 16), (12, 20), (15, 5), (22, 10), (13, 2)),
            )
        )
        for a, b, c in permutations(points.values(), 3):
            assert (a[0] - b[0]) * (c[1] - b[1]) != (a[1] - b[1]) * (c[0] - b[0])

        def legal(path):
            return all(
                sum((i - j) * (k - j) for i, j, k in zip(points[a], points[b], points[c])) > 0
                for a, b, c in zip(path, path[1:], path[2:])
            )

        res = {}
        for z in "FEH":
            remaining = sorted(set("CDEFGH") - {z})
            res[z] = [
                sum(
                    legal("AB" + z + "".join(path) + "I")
                    for path in permutations([t for t in remaining if t != y])
                )
                for y in [None] + remaining
            ]
            assert not any(
                all(legal("AB" + z + "".join(path).replace(y, "") + "I") for y in remaining)
                for path in permutations(remaining)
            )
        assert res == {"F": [12, 2, 3, 2, 6, 2], "E": [16, 3, 6, 3, 6, 0], "H": [20, 4, 0, 2, 4, 6]}
        return ["Append " + z + "." for z, r in res.items() if min(r) > 0]

    def board():
        rows = (4, 5, 0, 0)
        cols = (3, 5, 2, 3)
        hidden = [0, 2, 7, 5]

        def cost(h, i, j):
            # Compute the least possible number of moves from the board itself.
            # Trying the count in row one determines every column and then every row mod 7.
            grid = [
                [
                    (
                        rows[a]
                        + cols[b]
                        + (a == h)
                        + (4 + b == h)
                        + 4 * (int(i in (a, b + 4)) + int(j in (a, b + 4)))
                    )
                    % 7
                    for b in range(4)
                ]
                for a in range(4)
            ]
            scores = []
            for r in range(7):
                cs = [(-x - r) % 7 for x in grid[0]]
                rs = [(-row[0] - cs[0]) % 7 for row in grid]
                assert all((grid[a][b] + rs[a] + cs[b]) % 7 == 0 for a in range(4) for b in range(4))
                scores.append(sum(rs) + sum(cs))
            return min(scores) + 4 + 4 * (j is not None)

        sets = {
            i: [{j for j in range(8) if j != i and cost(h, i, j) <= 24} for h in hidden] for i in (0, 1, 6)
        }
        assert all(cost(h, i, None) == 19 for h in hidden for i in sets)
        assert sets == {
            0: [{1}, {1, 6}, {1, 6}, {6}],
            1: [{0}, {0, 3, 5}, {0}, {2, 3, 5}],
            6: [{4, 7}, {0}, {0, 4}, {0, 4, 7}],
        }
        names = {0: "R1", 1: "R2", 6: "C3"}
        return [
            "Increment " + names[i] + " four times." for i, (a, b, c, d) in sets.items() if a & b and c & d
        ]

    def pencil():
        A = (set(), {1, 4}, {2, 3, 7}, {7}, set(), {1, 3}, {5, 6, 7})
        B = ({(5, 4), (6, 6), (2, 7)}, {(4, 4)})
        X = B + (B[0] | B[1],)
        all_ids = frozenset(range(1, 8))

        def steps(dom, cod, mode):
            for c in sorted(all_ids - dom):
                support = A[c - 1] | {i for i, j in X[mode] if j == c}
                for r in sorted(all_ids - cod):
                    if support <= cod | {r}:
                        yield dom | {c}, cod | {r}

        @lru_cache(None)
        def count(dom, cod, mode):
            if dom == all_ids:
                return 1
            if len(dom) == 3 and mode == 3:
                return int(all(count(dom, cod, j) > 0 for j in (0, 1)))
            return sum(count(d, e, mode) for d, e in steps(dom, cod, min(2, mode)))

        starts = {a: (frozenset([1]), frozenset([a])) for a in (2, 5, 6)}
        for x, y in starts.values():
            assert all(count(x, y, j) > 0 for j in (0, 1))
            assert count(x, y, 2) == 0
            assert sum(1 for u, v in steps(x, y, 2) for _ in steps(u, v, 2)) == 4
        counts = {a: count(x, y, 3) for a, (x, y) in starts.items()}
        assert counts == {2: 2, 5: 0, 6: 0}
        for mode, tail in enumerate((((4, 5), (7, 6), (6, 1), (2, 4)), ((4, 4), (2, 1), (6, 5), (7, 6)))):
            x = y = frozenset()
            for c, r in ((1, 2), (5, 3), (3, 7)) + tail:
                nxt = (x | {c}, y | {r})
                assert nxt in steps(x, y, 2 if len(x) < 3 else mode)
                x, y = nxt
            assert x == y == all_ids
        names = {2: "₂", 5: "₅", 6: "₆"}
        return ["Take G₁=span(e" + names[i] + ")." for i, m in counts.items() if m]

    def verify(q):
        raw = q["anchor"]["quote"]
        assert len(raw) > 1000 and q["state"].startswith(raw + "\n\n")
        f = {
            "acute-path-cancellation": acute,
            "board-partial-disclosure": board,
            "delayed-pencil-support": pencil,
        }[q["family"]]
        assert f() == [q["options"][q["gold"]]]
        return True

    return verify


def _xp4():
    """Three constructed extensions of published arguments, with finite action checks."""
    from fractions import Fraction
    from functools import lru_cache
    from itertools import product, permutations

    @lru_cache(None)
    def histogram():
        x = (0, 2, 0, 0, 3, 1, 2)
        choices = range(7)

        def add(x, i):
            return x[:i] + (x[i] + 1,) + x[i + 1 :]

        def V(y):
            return sum(abs(i - j) for i, j in zip((0,) + y, y + (0,)))

        @lru_cache(None)
        def out(x, i):
            y = add(x, i)
            r = []
            for j, m in enumerate(y):
                if not m:
                    continue
                t = y[:j] + (m - 1,) + y[j + 1 :]
                n = int(j > 0 and y[j - 1] >= m) + int(j < 6 and y[j + 1] >= m)
                assert V(t) == V(y) + 2 * n - 2
                r.append((m, t))
            return r

        @lru_cache(None)
        def cost(x, i, d):
            return sum(
                m * (V(t) if d == 1 else min(cost(t, j, d - 1) for j in choices)) for m, t in out(x, i)
            )

        @lru_cache(None)
        def fixed(x, order):
            if not order:
                return V(x)
            return sum(m * fixed(t, order[1:]) for m, t in out(x, order[0]))

        options = (0, 2, 3)
        assert [V(add(x, i)) for i in options] == [12] * 3
        v = [[cost(x, i, t) for i in options] for t in (1, 2, 3)]
        assert v == [[96] * 3, [696, 650, 650], [5212, 4838, 4834]]
        assert [min(fixed(x, (i,) + s) for s in product(choices, repeat=2)) for i in options] == [
            5416,
            4988,
            4996,
        ]
        return ["Place in cell " + str(1 + i) + "." for i, h in zip(options, v[-1]) if h == min(v[-1])]

    def cylinders():
        tables = [
            s.split()
            for s in ("14 03 5 0 2 1", "05 14 3 0 1 2", "01 34 0 5 2 1", "12 14 3 5 0 0", "15 34 0 2 0 1")
        ]

        def orders(starts, table):
            result = set()
            for s in starts:
                for choices in product(*[set(permutations(table[int(i)])) for i in s]):
                    flat = sum(choices, ())
                    word = "".join(ch for j, ch in enumerate(flat) if ch != flat[j - 1])
                    if len(word) == 6:
                        j = word.index("0")
                        result.add(word[j:] + word[:j])
            return result

        openings = ["042135", "043125", "031245"]
        v = []
        for p in openings:
            L = orders({p}, tables[0])
            M = orders(L, tables[1])
            K = orders(M, tables[2])
            assert (len(L), len(M), len(K)) == (1, 1, 2)
            a, b = [{z for z in K if orders({z}, table)} for table in tables[3:]]
            v.append((M, K, a, b))
        assert v == [
            ({"054132"}, {"012345", "012435"}, {"012345"}, {"012435"}),
            ({"024135"}, {"023451", "024351"}, {"023451"}, set()),
            ({"023415"}, {"052341", "052431"}, set(), {"052431"}),
        ]
        return ["Start with " + p + "." for p, (_, _, a, b) in zip(openings, v) if a and b]

    @lru_cache(None)
    def collocation():
        nodes = ((4, 1), (0, 5), (2, 0), (5, 2), (1, 2), (3, 0))
        rows = {
            c: [Fraction(t) for t in (1, a, b, a * a, a * b, b * b)] for c, (a, b) in zip("ABCDEF", nodes)
        }

        def pivots(p):
            mat = [rows[z][:] for z in p]
            for i, row in enumerate(mat):
                if not row[i]:
                    return
                yield abs(row[i])
                for r in mat[i + 1 :]:
                    m = r[i] / row[i]
                    for j in range(i, len(r)):
                        r[j] -= m * row[j]

        def counts(s):
            out = [0] * 5
            for p in permutations(sorted(set(rows) - {s})):
                for j, t in enumerate(pivots((s,) + p)):
                    if not j:
                        continue
                    if t < 2:
                        break
                    out[j - 1] += 1
            return [v // k for v, k in zip(out, (24, 6, 2, 1, 1))]

        r = {s: counts(s) for s in "FEC"}
        assert r == {"F": [3, 7, 3, 5, 1], "E": [3, 7, 3, 5, 0], "C": [3, 7, 4, 4, 0]}
        assert list(pivots("FBADCE")) == [1, 3, Fraction(8, 3), 2, 2, 2]
        return ["Start at " + s + "." for s, n in r.items() if n[-1]]

    def verify(q):
        f = {
            "histogram-repair": histogram,
            "cylindrical-bands": cylinders,
            "collocation-growth": collocation,
        }[q["family"]]
        assert f() == [q["options"][q["gold"]]]
        return True

    return verify


def _ka5():
    """Exact structural tests. All options are matched by text after permutation."""
    from collections import Counter
    from itertools import combinations
    from functools import lru_cache

    def _necklace():
        words = (
            "BBAABBAABBAABBAAABABBBAAABABBBAAAB",
            "BBAABBAABBAAABBBAAABABBBAAABABBBAA",
            "BBAABBAAABABBBAAABBBAAABABBBAABBAA",
            "BBAAABABBBAABBAABBAAABABBBAAABBBAA",
        )

        def profile(w):
            return Counter((w + w)[i : i + 5] for i in range(len(w)))

        assert all(len(w) == 34 and profile(w) == profile(words[0]) for w in words)

        def expand(w):
            return w.replace("X", "AB").replace("Y", "BBAA")

        blocks = "XXYXXYXYYYY"
        assert expand(blocks) in words[0] * 2 and expand(blocks[::-1]) in words[1] * 2

        # Multiply in the polynomial ring Z[a,b], keeping coefficients by degree pair.
        def trace(w):
            p, r, s, t = {(0, 0): 1}, {}, {}, {(0, 0): 1}
            for letter in w:

                def advance(x, y):
                    z = {(i + (letter == "A"), j + (letter == "B")): v for (i, j), v in x.items()}
                    for k, v in y.items():
                        z[k] = z.get(k, 0) - v
                    return {k: v for k, v in z.items() if v}

                p, r, s, t = advance(p, r), p, advance(s, t), s
            return {k: p.get(k, 0) + t.get(k, 0) for k in p.keys() | t.keys() if p.get(k, 0) + t.get(k, 0)}

        polys = [trace(w) for w in words]
        assert [sum(v * 2**j for (i, j), v in d.items() if i == 0) for d in polys] == [
            -1882,
            -1882,
            -1978,
            -2650,
        ]
        return {f"Identify it with {w}.": p == polys[0] for w, p in zip(words[1:], polys[1:])}

    def _trials():
        choices = (
            "BC, BD, AC, AD, AB, CD",
            "AB, CD, BC, BD, AC, AD",
            "AC, AD, CD, AB, BD, BC",
            "BD, AC, AD, BC, CD, AB",
        )

        def matrix(s):
            pairs = s.split(", ")
            assert sorted(pairs) == ["".join(t) for t in combinations("ABCD", 2)]
            m = [[0] * 10 for _ in range(10)]
            for i, j in [(0, 2), (1, 3), *[(i, i + 1) for i in range(4, 9)]]:
                m[i][j] = m[j][i] = 1
            for j, letters in enumerate(pairs, 4):
                for x in letters:
                    i = ord(x) - 65
                    m[i][j] = m[j][i] = 1
            return m

        def mul(a, b):
            return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]

        # Twice the conjugating involution.
        h = [
            [(1 - 2 * (i == j) if i < 4 and j < 4 else 2 * (i + j == 13)) for j in range(10)]
            for i in range(10)
        ]
        assert all(sum(row) == 2 for row in h)
        assert mul(h, h) == [[4 * (i == j) for j in range(10)] for i in range(10)]
        ms = [matrix(s) for s in choices]
        assert mul(mul(h, ms[0]), h) == [[4 * x for x in row] for row in ms[1]]

        def walks(m):
            x = [1] * 10
            counts = []
            for _ in range(9):
                x = [sum(a * b for a, b in zip(row, x)) for row in m]
                counts.append(sum(x))
            return counts

        profiles = [walks(m) for m in ms]
        assert all(z[:8] == profiles[0][:8] for z in profiles)
        assert [z[8] for z in profiles] == [1800074, 1800074, 1800076, 1800068]
        return {f"Use the list ({s}).": z == profiles[0] for s, z in zip(choices[1:], profiles[1:])}

    def _stepped():
        boards = (
            "25,24,24,23,22,20,18,18,17,17,17,17,14,13,12,11,9,9,9,8,8,8,5,3,3,3",
            "25,24,24,23,22,21,18,17,17,16,16,16,16,16,10,10,10,9,9,9,9,6,4,4,3,3",
            "25,24,24,22,21,21,21,20,17,17,14,13,13,13,13,12,12,12,9,8,5,5,4,4,4,4",
            "25,24,24,22,22,20,19,18,18,18,16,14,13,13,12,12,12,12,7,7,7,6,6,4,3,3",
        )

        def count(board):
            heights = list(map(int, board.split(",")))
            assert len(heights) == 26 and max(heights) == 25
            offsets, counts = [], [1]
            previous = set()
            for index in range(12):
                band = 11 - index
                squares = Counter(
                    x
                    for x in range(25)
                    for y in (2 * band, 2 * band + 1)
                    if min(heights[x : x + 2]) >= y + 2
                )
                assert all(squares[x] == 2 for x in previous)
                previous.update(squares)
                m = sum(squares.values())
                offsets.append(m - 2 * index)
                counts.append(0)
                for k in range(index + 1, 0, -1):
                    counts[k] += counts[k - 1] * (m - 2 * (k - 1))
            return sorted(offsets), counts

        tests = [count(s) for s in boards]
        assert tests[0][0] == [2, 5, 5, 6, 13, 14, 15, 16, 23, 24, 24, 28]
        assert 3 in tests[2][0] and 4 in tests[3][0]
        assert all(c[:6] == tests[0][1][:6] for _, c in tests)
        assert [c[6] for _, c in tests] == [59696681580, 59696681580, 59696479980, 59696595180]
        return {f"Use the heights ({s}).": c == tests[0][1] for s, (_, c) in zip(boards[1:], tests[1:])}

    def _chords():
        from fractions import Fraction

        u = "BCDABCACDABD"
        vs = ("EFEHGHGEGFHF", "EHGHGEGFEFHF", "HFEHGEGHGFEF")

        def edges(s):
            return Counter(zip(s, s[1:] + s[:1]))

        assert all(edges(v) == edges(vs[0]) and Counter(zip(u, v)) == Counter(zip(u, vs[0])) for v in vs)
        assert all(x != y for w in (u, *vs) for x, y in edges(w))

        def test(v):
            left, right = Counter(), Counter()
            factor = Fraction(1)
            matrix = (1, 0, 0, 1)
            for i in range(12):
                a, b, c, d = (ord(x) - 64 for x in (u[i], v[i], u[(i + 1) % 12], v[(i + 1) % 12]))
                left[c, b] += 1
                right[a, d] += 1
                factor *= Fraction(b - c, a - d)
                # Independently compose the projections on the standard parabola.
                # Its chord through a and c has equation y=(a+c)x-ac.
                h, k = a * c - b * d, a + c - b - d
                j = (a + c) * h - k * a * c
                p, r, s, t = matrix
                matrix = h * p - j * s, h * r - j * t, k * p - h * s, k * r - h * t
            p, r, s, t = matrix
            assert (factor == 1) == (p == t and p != 0 and r == s == 0)
            return left == right, factor

        verdict = [test(v) for v in vs]
        assert [d for _, d in verdict] == [1, Fraction(256, 105), Fraction(5, 7)]
        return {f"Take V = {v}.": ok for v, (ok, _) in zip(vs, verdict)}

    def _apices():
        spans = (1, 2, 3, 4, 5, 7, 8, 9, 10, 11)
        positive = [(1, 2, 3, 4, 9), (1, 3, 8, 9, 10), (2, 3, 8, 9, 11), (3, 4, 9, 10, 11)]

        # Integer real and imaginary parts of the impulse response times 2^10.
        # A circulant complex-linear operator is determined by this one column.
        def impulse(plus):
            m = [(1, 0)] + [(0, 0)] * 23
            for s in spans:
                e = 1 if s in plus else -1

                def f(a, b, c, d):
                    return a + c + e * (b - d), b + d + e * (c - a)

                m = [f(*m[j], *m[(j + s) % 24]) for j in range(24)]
            return m

        def anti(h):
            return [(a - c, b - d) for (a, b), (c, d) in zip(h[:12], h[12:])]

        responses = [impulse(z) for z in positive]
        assert all(anti(h) == anti(responses[0]) for h in responses)
        assert all(len(set(z) ^ set(positive[0])) == 4 for z in positive[1:])
        for i, k in ((2, 8), (3, 4)):

            def signs(z):
                phases = [(k * s * (1 if s in z else -1)) % 24 for s in spans]
                assert all(v % 4 == 0 for v in phases)
                return (sum(v in (4, 8) for v in phases), sum(v in (16, 20) for v in phases))

            assert signs(positive[0]) == (5, 3) and signs(positive[i]) == (1, 7)
        return {
            "Use +1 on spans {" + ",".join(map(str, z)) + "} and −1 elsewhere.": h == responses[0]
            for z, h in zip(positive[1:], responses[1:])
        }

    def _quotients():
        from fractions import Fraction

        words = (
            "23332332233323332333233",
            "23332333233323322333233",
            "23332333233322332333233",
            "23332333233223332333233",
        )

        def generate(w):
            a = [1]
            for d in w:
                a.append(int(d) * a[-1])
            return a

        tables = []
        gaps = []
        for s in words:
            a = generate(s)
            assert len(a) == 24
            gaps.append([Counter(y // x for x, y in zip(a, a[k:])) for k in range(24)])
            tables.append(Counter(Fraction(x, y) for x in a for y in a))
        assert all(g[:9] == gaps[0][:9] and g[16:] == gaps[0][16:] for g in gaps)
        assert [d[4 * 3**7] for d in tables] == [5, 5, 4, 4]
        for s in words[:2]:
            a = generate(s)
            assert a == [x * b for x in a[::4] for b in (1, 2, 6, 18)]
        c = generate(words[0])[::4]
        assert generate(words[1])[::4] == [max(c) // t for t in c[::-1]]
        return {f"Replace w by {s}.": d == tables[0] for s, d in zip(words[1:], tables[1:])}

    @lru_cache(None)
    def _answers(uid):
        return {
            "aops4-spectral-necklace": _necklace,
            "aops4-overlapping-trials": _trials,
            "aops4-stepped-squares": _stepped,
            "aops4-chord-return": _chords,
            "aops4-apex-operators": _apices,
            "aops4-quotient-multiplicities": _quotients,
        }[uid]()

    def verify(q):
        valid = _answers(q["id"])
        assert len(valid) == 3 and sum(valid.values()) == 1
        assert len(q["options"]) == 3 and set(q["options"].values()) == set(valid)
        assert valid[q["options"][q["gold"]]]

    return verify


def _kh5():
    # -*- coding: utf-8 -*-
    """Small exact certificates. No corpus, file or third-party dependencies."""
    from collections import Counter
    from functools import lru_cache
    from itertools import combinations, combinations_with_replacement, permutations, product

    def eq(actual, expected):
        if actual != expected:
            raise ValueError((actual, expected))

    def decisions(codes, flags):
        verdict = {"Use " + code + ".": bool(ok) for code, ok in zip(codes, flags)}
        eq((len(verdict), sum(verdict.values())), (3, 1))
        return verdict

    def transpose(A):
        return list(zip(*A))

    def multiply(A, B, p):
        bt = transpose(B)
        return [[sum(x * y for x, y in zip(r, c)) % p for c in bt] for r in A]

    def rank(A, p):
        a = [list(r) for r in A]
        h = 0
        for i in range(len(a[0])):
            j = next((j for j in range(h, len(a)) if a[j][i] % p), None)
            if j is None:
                continue
            a[h], a[j] = a[j], a[h]
            inv = pow(a[h][i], -1, p)
            a[h] = [x * inv % p for x in a[h]]
            for j in range(h + 1, len(a)):
                if a[j][i] % p:
                    a[j] = [(x - a[j][i] * y) % p for x, y in zip(a[j], a[h])]
            h += 1
        return h

    def rows(code):
        return [list(map(int, r)) for r in code.split("/")]

    def frames():
        codes = ["3054/5321/0612", "1240/5031/2564", "3456/4302/1025", "2653/4310/6041"]
        reduced = []
        for code in codes:
            M = rows(code)

            def mag(t):
                return min(t % 7, -t % 7)

            four = Counter(
                mag(M[i][u] - M[j][u] + M[j][v] - M[i][v])
                for i, j in combinations(range(3), 2)
                for u, v in combinations(range(4), 2)
            )
            six = Counter(
                mag(M[0][u] - M[1][u] + M[1][v] - M[2][v] + M[2][w] - M[0][w])
                for u, v, w in permutations(range(4), 3)
            )
            eq([four[i] for i in range(4)], [1, 8, 6, 3])
            eq([six[i] for i in range(4)], [6, 5, 5, 8])
            matches = []
            normal = []
            for a, b, c in permutations(M):
                d = [(x - y) % 7 for x, y in zip(b, a)]
                h = [(x - y) % 7 for x, y in zip(c, a)]
                for shift in range(7):
                    s = [(x - shift) % 7 for x in d]
                    if sorted(s) != [0, 0, 1, 2]:
                        continue
                    matches.append(shift)
                    u = h[s.index(1)]
                    normal.append(
                        "".join(str(z) for _, z in sorted((x, (y - u) % 7) for x, y in zip(s, h)))
                    )
            eq(len(matches), 1)
            reduced.append(normal[0])
        eq(reduced, ["3506", "3506", "1302", "1506"])
        return decisions(codes[1:], [x == reduced[0] for x in reduced[1:]])

    def filtration():
        codes = [
            "1654 3206 6542 2341 5221 1015",
            "5664 4105 2324 6562 2206 6341",
            "6013 5263 5622 2061 6534 0523",
            "1304 5645 0136 6533 0266 6201",
        ]
        bases = ["4606/4542/0111/1135", "2151/3425/0112/3134", "1042/6204/6064/5633", "6210/3051/1206/5015"]

        def det(M):
            if len(M) == 1:
                return M[0][0]
            return (
                sum((-1) ** i * x * det([t[:i] + t[i + 1 :] for t in M[1:]]) for i, x in enumerate(M[0]))
                % 7
            )

        def graph(code):
            a, b, c, d = map(int, code)
            return [[1, 0], [0, 1], [a, b], [c, d]]

        parameters = [2, 2, 1, 5]
        for z, code, basis in zip(parameters, codes, bases):
            G = rows(basis)
            eq(rank(G, 7), 4)
            coeff = []
            for model, target in zip(["0000", None, "1001", "2003", "3102", f"4{z}05"], code.split()):
                if model is None:
                    V = [[0, 0], [0, 0], [1, 0], [0, 1]]
                    coeff.append([0, 1, 0, 0, 0])
                else:
                    V = graph(model)
                    a, u, _, b = map(int, model)
                    coeff.append([-a, -a * b, 1, b, u])
                image = multiply(G, V, 7)
                eq(rank(image[:2], 7), 2)
                eq(image, multiply(graph(target), image[:2], 7))
            minors = [det(coeff[:i] + coeff[i + 1 :]) for i in range(6)]
            eq(minors, [x % 7 for x in [5 + 3 * z, 5, 2 + 2 * z, 6 - z, z, 1]])
            eq(0 in minors, False)
        # The initial three planes force diag(P,P). Check the residual centralizer.
        good = set()
        for a, b, c, d in product(range(7), repeat=4):
            P = [[a, b], [c, d]]
            if (a * d - b * c) % 7 and all(
                multiply(P, M, 7) == multiply(M, P, 7) for M in [[[2, 0], [0, 3]], [[3, 1], [0, 2]]]
            ):
                good.add((a, b, c, d))
        eq(good, {(i, 0, 0, i) for i in range(1, 7)})
        return decisions(codes[1:], [z == parameters[0] for z in parameters[1:]])

    def survival():
        codes = [
            "1345/0123/034/3/2345/4",
            "245/0124/245/234/124/2",
            "4/024/012345/035/012/1",
            "24/12345/03/0123/034/0",
        ]

        def signature(code):
            pts = [(i, int(j)) for i, r in enumerate(code.split("/")) for j in r]
            eq(len(pts), 17)
            eq(len(set(pts)), 17)
            A = [[j for j, (a, b) in enumerate(pts) if abs(x - a) + abs(y - b) == 1] for x, y in pts]
            eq(Counter(map(len, A)), {1: 7, 2: 5, 3: 5})
            eq(sum(map(len, A)), 32)
            reached = {0}
            for _ in range(16):
                reached |= {j for i in reached for j in A[i]}
            eq(len(reached), 17)

            @lru_cache(None)
            def matching(V):
                if not V:
                    return (1,)
                v = min(V, key=lambda i: sum(j in V for j in A[i]))
                U = V - {v}
                ans = list(matching(U))
                for w in A[v]:
                    if w in U:
                        for k, c in enumerate(matching(U - {w}), 1):
                            if k == len(ans):
                                ans.append(0)
                            ans[k] += c
                return tuple(ans)

            eq(matching(frozenset(range(17))), (1, 16, 100, 311, 509, 429, 170, 24))
            W = []
            x = [1] * 17
            for _ in range(17):
                W.append(sum(x))
                x = [sum(x[j] for j in N) for N in A]
            return W

        seq = list(map(signature, codes))
        eq(
            seq[0],
            [
                17,
                32,
                72,
                154,
                346,
                762,
                1712,
                3810,
                8562,
                19140,
                43020,
                96376,
                216640,
                485870,
                1092208,
                2451056,
                5509846,
            ],
        )
        eq([s[:5] for s in seq], [seq[0][:5]] * 4)
        eq([s[5] for s in seq], [762, 762, 754, 758])
        # Common denominator and numerator degree <= 16 make this exact.
        return decisions(codes[1:], [s == seq[0] for s in seq[1:]])

    def coinvariants():
        codes = [
            "14 57 145 246 345 467 1235 1237 1347 1357 13457 23456",
            "16 37 234 236 245 357 1237 1246 2345 2357 12345 23457",
            "12 26 123 134 256 567 1236 1245 1456 3567 12457 13457",
            "27 46 136 235 237 467 1356 1367 2367 2456 12346 12367",
        ]
        labels = "0123456789ab"

        def zero_sets(code):
            V = [sum(1 << (int(c) - 1) for c in s) for s in code.split()]
            eq(len(set(V) - {0}), 12)
            zeros = set()
            killed = set()
            dims = Counter()
            for k in range(13):
                for I in combinations(range(12), k):
                    S = frozenset(I)
                    v = 0
                    for i in I:
                        v ^= V[i]
                    if k and not v:
                        zeros.add(S)
                    if S in zeros or any(S - {i} in killed for i in I):
                        killed.add(S)
                    else:
                        dims[k] += 1
            eq(dict(dims), dict(enumerate([1, 12, 66, 219, 483, 725, 704, 350])))
            eq(Counter(map(len, zeros)), dict(enumerate([1, 3, 7, 7, 7, 4, 1, 1], 3)))
            return zeros

        sets = list(map(zero_sets, codes))
        invariants = []
        for S, words in zip(sets, ["028a 1249 3569", "057b 1258 269a", "0259 139a 479b", "1257 3467 569b"]):
            Q = [x for x in S if len(x) == 4]
            eq({"".join(labels[i] for i in sorted(q)) for q in Q}, set(words.split()))
            invariants.append((len(Q[0] & Q[1] & Q[2]), sum(bool(x & y) for x, y in combinations(Q, 2))))
        eq(invariants, [(0, 2), (0, 2), (1, 3), (0, 3)])
        P = [labels.index(x) for x in "912780b4a563"]
        eq(sorted(P), list(range(12)))
        image = {frozenset(P[i] for i in s) for s in sets[0]}
        eq(image, sets[1])
        return decisions(
            codes[1:], [v == invariants[0] and S == image for v, S in zip(invariants[1:], sets[1:])]
        )

    def twists():
        codes = ["42232113", "43112223", "41122323", "43222113"]

        def normal(code):
            s = "".join(x * int(d) for x, d in zip("abababab", code))
            eq(Counter(s), {"a": 9, "b": 9})
            cyclic = Counter((s + s)[i : i + 3] for i in range(len(s)))
            eq([cyclic["".join(w)] for w in product("ab", repeat=3)], [2, 3, 1, 3, 3, 1, 3, 2])
            a, b, c, d = 1, 0, 0, 1
            data = []
            for letter in s:
                if letter == "a":
                    b, d = a + b, c + d
                    factors = [(3, 2), (2, 1)]
                else:
                    a, c = a - b, c - d
                    factors = [(2, 1), (3, 2)]
                for order, x in factors:
                    if data and data[-1][0] == order:
                        x = (x + data.pop()[1]) % order
                    if x:
                        data.append((order, x))
            eq(a + d, -75)
            while len(data) > 1 and data[0][0] == data[-1][0]:
                m, x = data.pop()
                x = (x + data.pop(0)[1]) % m
                if x:
                    data.insert(0, (m, x))
            eq(len(data), 20)
            word = "".join(str(x) for m, x in data if m == 3)
            return min(word[i:] + word[:i] for i in range(len(word)))

        words = list(map(normal, codes))
        eq(words, ["1112122122", "1112122122", "1121121222", "1112212212"])
        return decisions(codes[1:], [v == words[0] for v in words[1:]])

    def channels():
        codes = [
            "10001/01110/01101/10100/10110",
            "10101/10010/00011/10011/11001",
            "01110/11000/10101/10010/11010",
            "11010/01100/00101/11001/01110",
        ]
        X = rows("10000/01101/11100/01000/10111")
        eq(rank(X, 2), 5)

        def restrict(M, B):
            return multiply(multiply(B, M, 2), transpose(B), 2)

        def inv(M):
            eq(rank(M, 2), 5)
            points = list(product(range(2), repeat=5))
            pair = restrict(M, points)
            eq(sum(pair[i][i] == 0 for i in range(32)), 16)
            # Complete set of distinct binary rows gives the orthogonal sign matrix.
            eq(len(set(map(tuple, pair))), 32)
            kernel = [
                list(points[i]) for i in range(32) if all(pair[i][j] == pair[j][i] for j in range(32))
            ]
            eq(len(kernel), 8)
            return rank(restrict(M, kernel), 2), kernel

        M = list(map(rows, codes))
        info = list(map(inv, M))
        eq([v for v, _ in info], [2, 2, 3, 1])
        for index, basis in [(0, "11000/10100/10001"), (2, "11000/10100/10010"), (3, "10100/10010/10001")]:
            B = rows(basis)
            eq(rank(B, 2), 3)
            eq(all(v in info[index][1] for v in B), True)
            eq(rank(restrict(M[index], B), 2), info[index][0])
        eq(restrict(M[1], X), M[0])
        return decisions(
            codes[1:], [r == info[0][0] and restrict(B, X) == M[0] for B, (r, _) in zip(M[1:], info[1:])]
        )

    def induced():
        def powers(sizes, symmetric):
            d = sum(sizes)
            pairs = list((combinations_with_replacement if symmetric else combinations)(range(d), 2))
            eq(len(pairs), 45)
            ids = {p: j for j, p in enumerate(pairs)}
            cols = []
            for size in sizes:
                for j in range(size):
                    i = len(cols)
                    cols.append([i, i - 1] if j else [i])
            # Compute the matrix on products and subtract the identity.
            N = [[0] * 45 for _ in pairs]
            for k, (i, j) in enumerate(pairs):
                N[k][k] = -1
                for x, y in product(cols[i], cols[j]):
                    if x == y and not symmetric:
                        continue
                    r = ids[(min(x, y), max(x, y))]
                    N[r][k] += 1 if symmetric or x < y else -1
            R = N
            out = []
            for _ in range(5):
                out.append(rank(R, 5))
                R = multiply(N, R, 5)
            eq(out[-1], 0)
            return out

        # Count left cosets and the action of the cycle by enumeration.
        def mul(a, b):
            return tuple(a[x] for x in b)

        H = [tuple((i + j) % 5 for i in range(5)) for j in range(5)]
        cosets = {min(mul(g, h) for h in H) for g in permutations(range(5))}
        eq(len(cosets), 24)
        fix = sum(min(mul(H[1], mul(g, h)) for h in H) == g for g in cosets)
        eq(fix, 4)
        regular = (len(cosets) - fix) // 5 * 45
        eq(regular, 180)
        specs = [((1, 1, 3, 5), False), ((2, 2, 5), True), ((2, 3, 5), False), ((1, 4, 4), True)]
        codes = [("S" if sym else "E") + "(J(" + ",".join(map(str, sizes)) + "))" for sizes, sym in specs]
        sig = [powers(*s) for s in specs]
        eq(sig, [[34, 24, 14, 7, 0], [34, 24, 14, 7, 0], [34, 24, 15, 7, 0], [34, 25, 16, 7, 0]])
        for R in sig:
            eq((fix * (45 - R[0]) + regular, fix * R[3] + regular), (224, 208))
        return decisions(codes[1:], [r == sig[0] for r in sig[1:]])

    _CASES = {
        "two-angle-frames": ("revision", 255, frames),
        "interlaced-filtration": ("revision", 625, filtration),
        "survival-on-the-torus": ("revision", 910, survival),
        "sign-coinvariants": ("revision", 252, coinvariants),
        "twist-conjugacy": ("prim", 42, twists),
        "paired-channel-thresholds": ("revision", 730, channels),
        "four-induced-reflections": ("revision", 421, induced),
    }

    @lru_cache(None)
    def _outcomes(case):
        return _CASES[case][2]()

    def verify(q):
        eq(q["id"][:5], "hle4-")
        case = q["id"][5:]
        eq(case in _CASES, True)
        source, row, _ = _CASES[case]
        eq((q["source"], q["source_row"]), (source, row))
        verdict = _outcomes(case)
        opts = q["options"]
        eq(set(opts), set("ABC"))
        eq(set(opts.values()), set(verdict))
        eq([key for key, action in opts.items() if verdict[action]], [q["gold"]])
        return True

    return verify


def _kl5():
    """Exact certificates for structural transfers. Only Python's standard library is needed."""
    from collections import Counter
    from fractions import Fraction
    from functools import lru_cache, cmp_to_key
    from itertools import combinations, permutations, product
    from math import factorial, gcd, prod

    def _alternant():
        # Expand the original determinants by permutations of columns and signs,
        # then cross-multiply as Laurent polynomials, without a Vandermonde formula.
        def determinant(a):
            out = Counter()
            for b in permutations(a):
                sign = (-1) ** sum(x > y for x, y in combinations(b, 2))
                for signs in product((-1, 1), repeat=4):
                    out[sum(i * x * s for i, (x, s) in enumerate(zip(b, signs)))] += sign
            return {i: z for i, z in out.items() if z}

        def crossed(x, y):
            counts = Counter()
            for i, u in x.items():
                for j, v in y.items():
                    counts[2 * i + j] += u * v
            return {i: c for i, c in counts.items() if c}

        a = (4, 10, 11, 15)
        baseline = determinant(a)
        out = {}
        for b in [(1, 5, 6, 20), (5, 7, 8, 18), (2, 3, 7, 20)]:
            y = determinant(b)
            assert sum(t * t for t in b) == sum(t * t for t in a) == 462
            assert max(y) == max(baseline) == 77 and y[76] == baseline[76] == -2
            # The 12th-order zero at t=0 leaves even powers through order 4.
            moment = lambda z, m: sum(t**m * w for t, w in z.items())
            assert all(moment(y, i) == 0 for i in range(12)) and moment(y, 12) != 0
            for degree in (14, 16):
                assert moment(y, degree) * moment(baseline, 12) == moment(baseline, degree) * moment(y, 12)
            out["Use b=(" + ",".join(map(str, b)) + ")."] = crossed(y, baseline) == crossed(baseline, y)
        return out

    def _tours():
        # Remove all capitals to obtain an ordered base tour. Conditional on that
        # tour the new capitals form a uniform weak composition among seven gaps,
        # together with a permutation of their labels. The original cost suffices.
        def hist(roads):
            E = {tuple(map(int, edge)) for edge in roads.split()}
            assert len(E) == 10 and all(a < b for a, b in E)
            assert sorted(Counter(x for e in E for x in e).values()) == [2, 2, 3, 3, 3, 3, 4]
            assert sum(set(combinations(tri, 2)) <= E for tri in combinations(range(7), 3)) == 2
            h = [0] * 8
            for perm in permutations(range(1, 7)):
                m = sum(tuple(sorted(e)) in E for e in zip((0,) + perm, perm + (0,)))
                h[m] += 1
            assert h[7] == 4
            return h

        def insert_one(h):
            # An independently checked concrete separating value of k.
            return tuple((7 - i) * h[i] + (i + 1) * (h[i + 1] if i < 7 else 0) for i in range(8))

        ref = hist("01 05 06 12 15 16 23 34 45 46")
        out = {}
        for roads in (
            "01 05 06 12 16 23 34 36 45 56",
            "01 05 12 16 23 26 34 45 46 56",
            "02 05 06 12 14 15 16 23 34 56",
        ):
            h = hist(roads)
            assert (h == ref) == (insert_one(h) == insert_one(ref))
            out["Use " + roads + "."] = h == ref
        return out

    def _strip():
        # Arithmetic in Z[r], with r^2=1-r. Compare via the signs in Q(sqrt(5)).
        zero, one = (0, 0), (1, 0)
        add = lambda x, y: (x[0] + y[0], x[1] + y[1])
        sub = lambda x, y: (x[0] - y[0], x[1] - y[1])

        def compare(x, y):
            a, b = sub(x, y)
            a = 2 * a - b
            if a * b < 0:
                return (1 if a > 0 else -1) * (1 if a * a > 5 * b * b else -1)
            return (a + b > 0) - (a + b < 0)

        powers = [one]
        for j in range(10):
            a, b = powers[-1]
            powers.append((b, a - b))
        # Actual d offsets for all admissible choices in the first ten places.
        starts = [sub(zero, powers[10])]
        for j in range(10):
            if j in (6, 9):
                continue
            v = powers[j] if j % 2 == 0 else sub(zero, powers[j])
            starts += [add(x, v) for x in starts]
        spans = []
        for a in sorted(set(starts), key=cmp_to_key(compare)):
            b = add(a, powers[8])
            if spans and compare(a, spans[-1][1]) <= 0:
                spans[-1] = (spans[-1][0], b)
            else:
                spans.append((a, b))
        assert spans[0][0] == sub(powers[9], one) and len(spans) == 21
        assert all(sub(q[0], p[1]) == powers[9] for p, q in zip(spans, spans[1:]))
        sizes = {"A": sub(powers[5], powers[9]), "B": sub(add(powers[5], powers[6]), powers[9])}
        words = ["ABABBABABBABBABABBABA", "ABABABBABBABBABBABABA", "ABABBABBABABABBABBABA"]

        def factors(w, m):
            return Counter(w[i : i + m] for i in range(len(w) - m + 1))

        for w in words:
            assert w == w[::-1] and all(factors(w, k) == factors(words[0], k) for k in range(1, 5))
        return {"Read " + w + ".": [sizes[x] for x in w] == [sub(b, a) for a, b in spans] for w in words}

    def _rank(vectors):
        # Sparse integer row reduction with exact primitive rescaling.
        pivots = {}
        for src in vectors:
            row = src.copy()
            while row:
                j = min(row)
                if j not in pivots:
                    pivots[j] = row
                    break
                other = pivots[j]
                x, y = row[j], other[j]
                row = {k: y * row.get(k, 0) - x * other.get(k, 0) for k in row.keys() | other.keys()}
                g = gcd(*row.values()) or 1
                row = {k: c // g for k, c in row.items() if c}
        return len(pivots)

    def _commutator():
        # U=B R identifies the space with symmetric matrices. Work in the full
        # space of 196 coordinates and apply D(U)=U X^t-X U twice per iteration.
        starts = {0, 7, 11}

        def step(u):
            v = Counter()
            for (i, j), c in u.items():
                if j not in starts:
                    v[i, j - 1] += c
                if i not in starts:
                    v[i - 1, j] -= c
            return {k: c for k, c in v.items() if c}

        vectors = [{(i, j): 1, (j, i): 1} for i in range(14) for j in range(i + 1)]
        ranks = []
        for k in range(8):
            assert all(all(v.get((j, i)) == x for (i, j), x in v.items()) for v in vectors)
            ranks.append(_rank(vectors))
            vectors = [step(step(v)) for v in vectors]
        assert ranks[:4] == [105, 71, 42, 21] and ranks[-2:] == [1, 0]
        result = {}
        for b in [(5, 8, 9, 6, 4, 1, 1), (5, 8, 10, 4, 5, 1, 1), (5, 8, 9, 7, 2, 2, 1)]:
            predicted = [sum(max(j - k, 0) * m for j, m in enumerate(b, 1)) for k in range(8)]
            assert predicted[:4] == ranks[:4] and predicted[-2:] == ranks[-2:]
            result["Use multiplicities (" + ",".join(map(str, b)) + ")."] = predicted == ranks
        return result

    def _return_law():
        # Choose a distinguished cut and read components along a line. A partition
        # into b components is counted b times. The memoized recurrence sums over
        # first complete blocks instead of enumerating all 30-letter words.
        def moments(s):
            c = tuple(map(int, s))
            assert len(c) == 14 and sum(c) == 30
            numerator = prod(factorial(t) for t in c)

            @lru_cache(None)
            def line(w, k):
                if k == 1:
                    return Fraction(1, factorial(sum(w)))
                return sum(line(w[i:], k - 1) / factorial(sum(w[:i])) for i in range(1, len(w) - k + 2))

            return tuple(
                numerator * sum(line(c[j:] + c[:j], k) for j in range(14)) / k for k in range(14, 0, -1)
            )

        ref = moments("31233312123123")
        assert ref[0] == 1
        out = {}
        for s in ("33312331231212", "33123123331212", "33121231233312"):
            z = moments(s)
            assert z[:4] == ref[:4]
            out["Use c=" + s + "."] = z == ref
        return out

    def _circles():
        # Compute line intersections and circumcenters in the original coordinates.
        def line(m):
            r = (m + Fraction(8 * (1 - m), 9), Fraction(2 * (1 - m), 9))
            s = (m - Fraction(8 * (1 + m), 9), Fraction(2 * (1 + m), 9))
            assert r[0] + r[1] / 2 == 1 and -s[0] + s[1] / 2 == 1
            a, b = r[1] - s[1], s[0] - r[0]
            return a, b, a * r[0] + b * r[1]

        def intersect(L, M):
            a, b, c = L
            d, e, f = M
            assert a * e != b * d
            return (c * e - b * f) / (a * e - b * d), (a * f - d * c) / (a * e - b * d)

        def sq(p):
            return sum(x * x for x in p)

        def bisect(p, q):
            return 2 * (p[0] - q[0]), 2 * (p[1] - q[1]), sq(p) - sq(q)

        def circle(t):
            a, b, c = map(line, t)
            p, q, r = intersect(a, b), intersect(b, c), intersect(c, a)
            h = intersect(bisect(p, q), bisect(q, r))
            radii = {sq((x - h[0], y - h[1])) for x, y in (p, q, r, (0, Fraction(-2, 9)))}
            assert radii == {Fraction(5525, 162)}
            return h

        ref = circle((3, 16, 20))
        return {
            "Use Γ(" + ",".join(map(str, t)) + ").": circle(t) == ref
            for t in [(4, 8, 33), (1, 12, 32), (6, 12, 18)]
        }

    CHECKS = {
        "tangent-triangle-circles": ("t1426", _circles),
        "folded-alternant": ("t834", _alternant),
        "tours-with-capitals": ("g210", _tours),
        "fibonacci-strip-gaps": ("t1403", _strip),
        "reflected-commutator": ("g1566", _commutator),
        "cyclic-return-law": ("t1193", _return_law),
    }

    @lru_cache(None)
    def _answer(family):
        return tuple(CHECKS[family][1]().items())

    def verify(q):
        name = q["family"]
        assert name in CHECKS and q["id"] == "lean4-" + name
        assert q["source"] == "goedel" and q["trajectory_key"] == CHECKS[name][0]
        answers = dict(_answer(name))
        assert set(q["options"]) == set("ABC") and set(q["options"].values()) == set(answers)
        assert len(answers) == 3 and sum(answers.values()) == 1
        assert [key for key, action in q["options"].items() if answers[action]] == [q["gold"]]
        return True

    return verify


def _kp5():
    """Exact invariants and distinguishing witnesses for the final paper transfers."""
    from collections import Counter
    from functools import lru_cache, reduce
    from itertools import combinations, product
    from operator import xor
    from math import gcd

    def dot(u, v):
        return sum(i * j for i, j in zip(u, v))

    def mv(c, A):
        return tuple(dot(c, v) for v in zip(*A))

    def det(m):
        a, b, c = m
        return sum(a[i] * (b[i - 2] * c[i - 1] - b[i - 1] * c[i - 2]) for i in range(3))

    def spelling(x):
        return "(" + ",".join(str(i) for i in x).replace("-", "−") + ")"

    def echo(q):
        def stats(s):
            assert len(s) == 18 and set(s) == set("+-")
            u = [1 if c == "+" else -1 for c in s]

            def corr(d):
                return dot(u, u[abs(d) :])

            return corr(3), [
                (corr(i), corr(i - 1) + corr(i + 1), 2 * corr(i) + corr(i - 2) + corr(i + 2))
                for i in (0, 6, 12, 18)
            ]

        original = "+++--+-+---+++-+++"
        assert original in q["prefix"]
        d, y = stats(original)
        assert (d, y) == (-5, [(18, 2, 36), (2, -2, 2), (0, 2, 2), (0, 1, 2)])
        ans = []
        for opt in q["options"].values():
            u = opt[4:-1]
            k, g = stats(u)
            assert g[:2] == y[:2] and all(a[0] == b[0] for a, b in zip(y, g))
            assert (k, g[2]) == {
                "++--": (-7, (0, 2, 2)),
                "++-+": (-3, (0, -6, 2)),
                "+-++": (-1, (0, 2, -2)),
            }[u[:4]]
            if g == y:
                ans.append(opt)
        return ans

    def phases(q):
        def readmat(s):
            return [
                tuple(int(c) for c in t.split(","))
                for t in s[s.index("(") + 1 : s.index(").")].replace("−", "-").split("), (")
            ]

        def test(T, w):
            return sum(not any(mv([a * b for a, b in zip(s, w)], T)) for s in product((-1, 1), repeat=6))

        base = [(-2, 1, -3), (-2, -3, -1), (3, 3, 3)]
        ans = []
        for opt in [None, *q["options"].values()]:
            T = readmat(opt or q["prefix"])
            assert len(T) == 6 and all(det(z) != 0 for z in combinations(T, 3))
            assert all(
                any(mv([a * b for a, b in zip(s, x)], T[:3]) == t for s in product((-1, 1), repeat=3))
                for x, t in zip(base, T[3:])
            )
            tests = test(T, [1] * 6), test(T, [1, 0, 2, 0, 1, 1])
            if opt is None:
                assert tests == (2, 8) and [mv(x, T[:3]) for x in base] == T[3:]
            elif T[0] == (2, 1, -2):
                expect = [(-2, -1, -3), (2, -3, 1), (3, -3, 3)]
                assert tests == (2, 8) and [mv(x, T[:3]) for x in expect] == T[3:]
                ans.append(opt)
            else:
                assert tests == {(-1, -1, 0): (0, 8), (2, -1, -2): (2, 0)}[T[0]]
        return ans

    def cube(q):
        ids = dict(zip("ABCDEFGHIJKL", (4, 5, 12, 9, 6, 14, 8, 2, 15, 11, 3, 1)))

        def F(p):
            return reduce(xor, [v for i, v in enumerate((11, 5, 9, 15)) if p >> i & 1], 0)

        def support(L):
            return sum(abs(sum((-1) ** bin(ids[c] & t).count("1") for c in L)) for t in range(16))

        assert len(set(F(i) for i in range(16))) == 16
        ans = []
        for opt in q["options"].values():
            pairs = opt[5:-2].split(")(")
            p = {x: y for c in pairs for x, y in (c, c[::-1])}
            assert set(p) == set(ids)
            bad = []
            for L in combinations(ids, 4):
                if support(L) != support([p[c] for c in L]):
                    bad.append("".join(L))
            assert all(not set("DI") <= set(x) for x in bad)
            if not bad:
                assert all(F(ids[x]) == ids[p[x]] for x in ids)
                ans.append(opt)
            else:
                L = {"G": "ACEF", "H": "ACDL"}[p["A"]]
                assert support(L) == 16 and support([p[x] for x in L]) == 24
        return ans

    @lru_cache(None)
    def signs():
        def parts(n, m=2):
            if n == 0:
                yield ()
            for i in range(m, n + 1):
                for t in parts(n - i, i):
                    yield (i,) + t

        ns = (6, 7, 8, 9)
        counts = Counter()
        for types in product(*(parts(n) for n in ns)):
            a = [1] + [0] * 10
            for d in sum(types, ()):
                k = gcd(5, d)
                for _ in range(k):
                    for i in range(10, d // k - 1, -1):
                        a[i] += a[i - d // k]
            if a[10] == 13:
                counts["".join(c for c, n, v in zip("abcd", ns, types) if (n - len(v)) % 2)] += 1
        assert counts == Counter({"acd": 2, "ad": 4, "bd": 1, "": 1})
        span = {frozenset()}
        for y in counts:
            span |= {p ^ frozenset(y) for p in span}
        assert len(span) == 8
        return [
            "Use " + x + "=1." for x in ("abd", "acd", "abc") if all(len(s & set(x)) % 2 == 0 for s in span)
        ]

    def tree(q):
        mats = (((9, 10, 4), (-6, -7, -3), (-2, -2, 0)), ((-3, -6, 4), (6, 11, -6), (7, 12, -6)))
        h = ((2, 2, 1), (1, 2, -1))
        for v, T in zip(h, mats):
            assert mv(v, T) == tuple(2 * a for a in v)
            assert all(
                det([[x - (z if i == j else 0) for j, x in enumerate(t)] for i, t in enumerate(T)]) == 0
                for z in (1, -1, 2)
            )
            assert all(spelling(row) in q["prefix"] for row in T)
        choices = [(4, -3, -2), (5, -3, -1), (7, -5, -4)]
        assert dot(h[0], h[0]) * dot(h[1], h[1]) > dot(*h) ** 2
        return ["Use span{" + spelling(x) + "}." for x in choices if all(dot(y, x) == 0 for y in h)]

    @lru_cache(None)
    def nilpotent():
        D = (0, 1, 2, 4, 6, 8, 12)
        opts = [(2, 4, 5, 6, 8, 10, 14), (0, 6, 7, 8, 10, 12, 14), (0, 2, 8, 10, 11, 12, 14)]

        def intersection_stats(E):
            supports = [{(i + j) % 16 for i in E} for j in range(16)]
            assert len(set(map(frozenset, supports))) == 16
            return [
                Counter(len(set.intersection(*z)) for z in combinations(supports, k)) for k in (2, 3, 4)
            ]

        x = intersection_stats(D)
        assert x[2][4] == 4
        answers = []
        for E in opts:
            y = intersection_stats(E)
            assert x[:2] == y[:2]
            if {(3 * d + 2) % 16 for d in D} == set(E):
                assert x == y
                answers.append("Use E={" + ",".join(map(str, E)) + "}.")
            else:
                assert y[2][4] == 0
        return answers

    def verify(q):
        k = q["family"]
        if k == "moving-sign-quotient":
            v = signs()
        elif k == "nilpotent-patterns":
            v = nilpotent()
        else:
            v = {
                "alternating-tree-transfer": tree,
                "coupled-circle-laws": phases,
                "cube-shadow-symmetry": cube,
                "sampled-echo": echo,
            }[k](q)
        assert v == [q["options"][q["gold"]]]
        return True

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
    "ap4": _ap4(),
    "lr3": _lr3(),
    "lg3": _lg3(),
    "ls3": _ls3(),
    "tp4": _tp4(),
    "xa4": _xa4(),
    "xh4": _xh4(),
    "xl4": _xl4(),
    "xp4": _xp4(),
    "ka5": _ka5(),
    "kh5": _kh5(),
    "kl5": _kl5(),
    "kp5": _kp5(),
}
