"""Recompute finite certificates for third-edition decisions, independently of model responses.

A record has an instance, a common grouping key, three proposed extra fields and
one or more target predicates. Enumerate every instance before reading the gold
letter. Analytic reductions are explained in the individual preference evidence.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from math import comb, factorial, gcd, isqrt, lcm, prod
import re

from audit_studies import require
from checks.challenge_certificates import consistent, refinement


def certify(q, choices, goals, rows):
    """Rebuild the complete conflict list, checking both witnesses in every mixed class."""
    key = next((i for i, goal in enumerate(goals) if q["id"].endswith("-" + goal)), None)
    require(key is not None and len(choices) == 3, q["id"] + " unknown decision")
    groups = {choice: defaultdict(lambda: defaultdict(set)) for choice in choices}
    n = yes = 0
    for instance, common, additions, targets in rows:
        n += 1
        verdict = bool(targets[key])
        yes += verdict
        witness = json.dumps(instance)
        for choice, extra in zip(choices, additions):
            groups[choice][common + (extra,)][verdict].add(witness)
    require(0 < yes < n, "Constant target " + q["id"])
    certificate = q["certificate"]
    require((n, yes, key) == (certificate["n"], certificate["yes"], certificate["goal"]), q["id"])
    outcomes = {}
    for label, action in q["options"].items():
        classes = groups[action]
        conflicts = {json.dumps(t): pair for t, pair in classes.items() if len(pair) == 2}
        reported = certificate["options"][label]
        require(
            len(classes) == reported["classes"] and len(conflicts) == len(reported["conflicts"]),
            "Changed class counts " + q["id"],
        )
        outcomes[action] = not conflicts
        for example in reported["conflicts"]:
            pair = conflicts.pop(json.dumps(example["record"]), None)
            require(
                pair is not None
                and json.dumps(example["yes"]) in pair[True]
                and json.dumps(example["no"]) in pair[False],
                "Wrong witnesses " + q["id"],
            )
    consistent(q, outcomes)


def check_triples(q):
    def triple_rows():
        for S in combinations(range(13), 6):
            gaps = tuple(sorted(((b - a) % 13 for (a, b) in zip(S, S[1:] + S[:1]))))
            centerless = sum(
                (not any(((a + d) % 13 in S and (a - d) % 13 in S for d in range(1, 7))) for a in S)
            )
            pairs = list(combinations(S, 2))
            edges = {x: [] for x in pairs}
            for x in pairs:
                (a, b, c, d) = sorted(set(S) - set(x))
                for i, j, k in [(b, c, d), (c, b, d), (d, b, c)]:
                    (u, v) = ((a + i) * 7 % 13, (j + k) * 7 % 13)
                    if u in S and v in S and (u != v):
                        edges[x].append(tuple(sorted((u, v))))
                require(len(set(edges[x])) == len(edges[x]), "Enumeration check in check_triples")
            steps = [y for x in pairs for y in edges[x]]
            extras = (len(steps), sum((not v for v in edges.values())), len(pairs) - len(set(steps)))
            count = sum((x in edges[z] for x in pairs for y in edges[x] for z in edges[y]))
            yield (S, (centerless, gaps), extras, (count > 0, count > 1))

    choices = [
        "Also record the number of arrows.",
        "Also record the number of pairs X with no outgoing arrow.",
        "Also record the number of pairs Y with no incoming arrow.",
    ]
    certify(q, choices, ["midpoint-cover", "midpoint-choice"], triple_rows())


def check_squares(q):
    def square_rows():
        for x in range(2, 151):
            if isqrt(x) ** 2 == x:
                continue
            a = x
            (roots, rem) = ([], [])
            for _ in range(11):
                m = isqrt(a)
                roots.append(m)
                rem.append(a - m * m)
                a += rem[-1]
            core = (max(rem[:5]) - min(rem[:5]), roots[4])
            extra = (sum(roots[:5]), sum(rem[:5]), rem[0])
            yield (x, core, extra, (1 in rem[5:], max(rem[5:10]) > 2 * roots[4]))

    choices = [
        "Keep the sum of the first five mᵢ.",
        "Keep the sum of the first five rᵢ.",
        "Keep the initial remainder r₀.",
    ]
    certify(q, choices, ["square-near-return", "square-band-exit"], square_rows())


def check_commuting(q):
    def parts(n, lower=1):
        if not n:
            yield ()
        for k in range(lower, n + 1):
            for p in parts(n - k, k):
                yield ((k,) + p)

    def commuting_rows():
        for p in parts(16):
            c = Counter(p)
            order = lcm(*p)
            size = prod((i**m * factorial(m) for (i, m) in c.items()))
            extra = (c[2], sum((gcd(i, 3) for i in p)), prod(p))
            tests = tuple((any((m > q or (m == q and i > 1) for (i, m) in c.items())) for q in (2, 3)))
            yield (p, (order, size), extra, tests)

    choices = [
        "Also keep the number of two-cycles of α.",
        "Also keep the total number of cycles of α³.",
        "Also keep the product of all cycle lengths of α.",
    ]
    certify(q, choices, ["commuting-involutions", "commuting-triples"], commuting_rows())


def check_exchanges(q):
    def exchange_rows():
        U = set(range(1, 13))
        for tail in combinations(range(2, 13), 5):
            A = (1,) + tail
            B = tuple(sorted(U - set(A)))
            gaps = tuple(sorted((j - i for w in (A, B) for (i, j) in zip(w, w[1:]))))

            def spread(v):
                return v[-1] - v[0]

            width = max((sum(v[3:]) - sum(v[:3]) for v in (A, B)))

            def pairs(d):
                return sum((j - i == d for w in (A, B) for (i, j) in combinations(w, 2)))

            extra = (abs(sum(A) - sum(B)), pairs(4), pairs(5))
            P = [(x, y) for x in combinations(A, 3) for y in combinations(B, 3) if sum(x) + sum(y) == 39]
            require(P, "Enumeration check in check_exchanges")
            covered = {e for (x, y) in P for e in combinations(sorted(x + y), 2)}
            yield (
                A,
                (gaps, width),
                extra,
                (any((spread(x) == spread(y) for (x, y) in P)), len(covered) == 66),
            )

    choices = [
        "Keep the absolute difference of the original pile totals.",
        "Keep the number of same-pile pairs differing by four.",
        "Keep the number of same-pile pairs differing by five.",
    ]
    certify(q, choices, ["balanced-spans", "balanced-prescriptions"], exchange_rows())


def check_boards(q):
    def board_rows():
        V = range(5)

        def bits(b):
            return bin(b).count("1")

        def generate(w, left):
            if len(w) == 5:
                if left == 0:
                    yield w
                return
            for b in range(w[-1] if w else 0, 32):
                if bits(b) <= left:
                    yield from generate(w + (b,), left - bits(b))

        images = [
            [sum(((b >> i & 1) << j for (j, i) in enumerate(p))) for b in range(32)]
            for p in permutations(V)
        ]
        for A in generate((), 7):
            if any((tuple(sorted((t[b] for b in A))) < A for t in images)):
                continue
            B = tuple((sum(((b >> i & 1) << j for (j, b) in enumerate(A))) for i in V))
            (x, y) = (tuple(map(bits, A)), tuple(map(bits, B)))
            amber = {(i, j) for i in V for j in V if A[i] >> j & 1}
            core = (sum((c * c for c in y)), sum((x[i] * y[j] for (i, j) in amber)))
            extra = (tuple(sorted(x)), len(set(B)), sum((x.count(c) * y.count(c) for c in range(6))))
            hits = set()
            for p in permutations(V):
                chosen = amber.intersection(enumerate(p))
                if len(chosen) == 3:
                    hits.update(chosen)
            yield (A, core, extra, (hits == amber,))

    choices = [
        "Also keep the multiset of row counts rᵢ.",
        "Also keep the number of distinct column color patterns, reading each from top to bottom.",
        "Also keep the number of pairs (i,j) with rᵢ=cⱼ.",
    ]
    certify(q, choices, ["designated-amber"], board_rows())


def check_walks(q):
    def balanced_paths():
        paths = []
        for U in combinations(range(1, 17), 8):
            if sum(U) != 68:
                continue
            steps = tuple((1 if i in U else -1 for i in range(1, 17)))
            heights = [0]
            for x in steps:
                heights.append(heights[-1] + x)
            paths.append((U, steps, heights))
        for U, s, h in paths:
            core = tuple((sum((a != b for (a, b) in zip(s, s[d:]))) for d in (1, 2, 4)))
            extra = (
                abs(2 * sum(h[:8]) + h[8]),
                sum((a != b for (a, b) in zip(s, s[3:]))),
                sum((h[i] == h[16 - i] for i in range(1, 8))),
            )
            one = two = False
            for V, _, g in paths:
                meetings = [i for i in range(1, 16) if g[i] == h[i]]
                require(meetings, "Enumeration check in check_walks")
                one |= len(meetings) == 1 and h[meetings[0]] != 0
                two |= len(meetings) == 2 and sum(meetings) == 16
            yield (U, core, extra, (one, two))

    choices = [
        "Record |2(h₁+⋯+h₇)+h₈|.",
        "Record D₃.",
        "Record the number of i from 1 to 7 with hᵢ=h₁₆₋ᵢ.",
    ]
    certify(q, choices, ["meet-away-from-origin", "meet-reflected-times"], balanced_paths())


def check_midpoints(q):
    def sumsets():
        admissible = [(0, x, y, 8) for (x, y) in combinations(range(1, 8), 2)]
        for A, B in combinations_with_replacement(admissible, 2):
            c = Counter((x + y for x in A for y in B))
            S = set(c)
            gaps = [y - x for U in [A, B] for (x, y) in zip(U, U[1:])]
            core = (abs(sum(A) + sum(B) - 32), sum((x * x for x in gaps)))
            extra = (len(S), sum((t * t for t in c.values())), sum((t == 2 for t in c.values())))
            robust = False
            covered = set()
            for p in [0, 1]:
                for T in combinations(sorted((x for x in S if x % 2 == p)), 4):
                    m = min((c[(a + b) // 2] for (a, b) in combinations(T, 2)))
                    if m > 0:
                        covered.update(T)
                    robust |= m >= 2
            yield ((A, B), core, extra, (robust, all((x in covered for x in S if x % 2 == 0))))

    choices = [
        "Keep the size of S.",
        "Keep the sum of c(s)² over s in S.",
        "Keep the number of s in S with c(s)=2.",
    ]
    certify(q, choices, ["midpoints-double", "midpoints-prescribed"], sumsets())


def check_averaging(q):
    def orbit_rows():
        for tail in permutations(range(1, 7), 5):
            A = (0,) + tail
            if tail > tail[::-1]:
                continue
            X = tuple((2 * i for i in A))
            Y = tuple(((x + y) // 2 for (x, y) in zip(X, X[1:] + X[:1])))
            Z2 = tuple((x + y for (x, y) in zip(Y, Y[1:] + Y[:1])))
            W4 = tuple((x + y for (x, y) in zip(Z2, Z2[1:] + Z2[:1])))
            core = (max(Y) - min(Y), sum((t * t for t in Z2)))
            ad = [abs(x - y) for (x, y) in zip(X, X[1:] + X[:1])]
            extra = (max(ad), sum((t * t for t in ad)), len(set(Z2)))
            yield (X, core, extra, (all((u % 4 for u in W4)), max(W4) - min(W4) < 8))

    choices = [
        "Keep the largest absolute difference between initial neighbors.",
        "Keep the sum of squared differences between initial neighbors.",
        "Keep the number of distinct values after round two.",
    ]
    certify(q, choices, ["averages-fractional", "averages-contracted"], orbit_rows())


def check_coprime(q):
    def coprime_rows():
        for n in range(1, 211):
            P = list(range(10))
            linked = {i: {j for j in P if j != i and gcd(n + i, n + j) > 1} for i in P}
            d = [len(linked[i]) for i in P]
            L = []
            for k in range(3):
                V = set(range(k, k + 8))
                L.append({i for i in V if V.isdisjoint(linked[i])})
            h = [sum((i in members for members in L)) for i in P]
            core = (d[0] + d[9], sum((t * t for t in h)))
            extra = (max(d), sum(h), max(map(len, L)))
            distinct = any((len(set(p)) == 3 for p in product(*L)))
            shared = any((all((len(set(q) & v) >= 2 for v in L)) for q in combinations(P, 3)))
            yield (n, core, extra, (distinct, shared))

    choices = [
        "Keep the largest dᵢ.",
        "Keep the sum of the hᵢ.",
        "Keep the largest number of witnesses in any one block.",
    ]
    certify(q, choices, ["coprime-distinct", "coprime-redundant"], coprime_rows())


def check_tilings(q):
    def tiled_rows():
        bars = [
            tuple((4 * i + j + t * d for t in range(3)))
            for d in [1, 4]
            for i in range(4)
            for j in range(4)
            if (j if d == 1 else i) < 2
        ]

        def cover(z):
            return [sum((i in bars[k] for k in z)) for i in range(16)]

        extensions = defaultdict(list)
        for Z in combinations(range(16), 9):
            d = cover(Z)
            if min(d) > 0 and max(d) <= 2:
                for R in combinations(Z, 4):
                    extensions[R].append(set(Z) - set(R))
        symmetries = []
        for t, f, g in product([0, 1], repeat=3):

            def move(k):
                (i, j) = divmod(k, 4)
                if t:
                    (i, j) = (j, i)
                return (3 - i if f else i) * 4 + (3 - j if g else j)

            symmetries.append([bars.index(tuple(sorted(map(move, z)))) for z in bars])
        for R in combinations(range(16), 4):
            if any((tuple(sorted((p[i] for i in R))) < R for p in symmetries)):
                continue
            d = cover(R)
            if max(d) > 2:
                continue
            lines = [sum(d[i * 4 : i * 4 + 4]) for i in range(4)] + [sum(d[i::4]) for i in range(4)]
            values = tuple(sorted((sum((d[i] for i in bars[t])) for t in range(16) if t not in R)))
            core = (sum((q * q for q in lines)), values)
            extra = (
                tuple(sorted((d[i] for i in (0, 3, 12, 15)))),
                tuple(sorted((d[i] for i in (5, 6, 9, 10)))),
                min(lines),
            )
            L = extensions[R]
            yield (
                R,
                core,
                extra,
                (
                    any((a.isdisjoint(b) for (a, b) in combinations(L, 2))),
                    bool(L) and (not set.intersection(*L)),
                ),
            )

    choices = [
        "Add the multiset of d on the four corners.",
        "Add the multiset of d on the four central cells.",
        "Add the minimum of the eight line sums L.",
    ]
    certify(q, choices, ["bars-disjoint", "bars-avoidable"], tiled_rows())


def check_extensions(q):
    def rows():
        for M in combinations(range(1, 23), 5):
            sums = {a + b + c for a in M for b in M for c in (-1, 0, 1)}
            if set(M) & sums:
                continue
            U = tuple((i for i in range(23, 41) if i not in sums))
            banned = {a + c for a in M for c in (-1, 0, 1)}
            E = {e for e in combinations(U, 2) if e[1] - e[0] not in banned}
            if not E:
                continue
            degrees = [sum((i in e for e in E)) for i in U]
            quads = [T for T in combinations(U, 4) if set(combinations(T, 2)) <= E]
            features = (M[0], min(degrees), len({b - a for (a, b) in E}))
            yield (
                M,
                (U,),
                features,
                (
                    all((any((x not in Q for Q in quads)) for x in U)),
                    all((any((x in Q for Q in quads)) for x in U)),
                ),
            )

    choices = [
        "Also retain the smallest element of M.",
        "Also retain the minimum degree on U.",
        "Also retain the number of distinct positive edge lengths |u−v|.",
    ]
    certify(q, choices, ["extension-avoidance", "extension-coverage"], rows())


def check_witnesses(q):
    def rows():
        P = (2, 3, 5, 7, 11, 13)
        numbers = tuple(sorted((prod(t) for t in combinations(P, 3))))
        triples = list(combinations(range(6), 3))
        disjoint = [
            (i, j)
            for (i, j) in combinations(range(len(triples)), 2)
            if not set(triples[i]) & set(triples[j])
        ]
        for S in combinations(numbers, 6):
            degrees = tuple((sum((x % p == 0 for x in S)) for p in P))
            if degrees != tuple(sorted(degrees)):
                continue
            valid = []
            active = Counter()
            pair_counts = Counter()
            for i, t in enumerate(triples):
                V = []
                for a, b in combinations(t, 2):
                    c = next((j for j in t if j not in (a, b)))
                    if S[c] % gcd(S[a], S[b]) == 0:
                        V.append(c)
                        pair_counts[a, b] += 1
                valid.append(V)
                if V:
                    active.update(t)
            counts = [pair_counts[a, b] for (a, b) in combinations(range(6), 2)]
            features = (counts.count(2), counts.count(0), tuple(sorted((active[j] for j in range(6)))))
            left = any(
                (
                    min(len(valid[i]), len(valid[j])) >= 1 and max(len(valid[i]), len(valid[j])) >= 2
                    for (i, j) in disjoint
                )
            )
            right = all(
                (
                    any(
                        (
                            x in valid[i] and len(valid[j]) >= 2 or (x in valid[j] and len(valid[i]) >= 2)
                            for (i, j) in disjoint
                        )
                    )
                    for x in range(6)
                )
            )
            yield (S, (degrees, sum((bool(V) for V in valid))), features, (left, right))

    choices = [
        "Also count the pairs with exactly two possible witnesses.",
        "Also count the pairs with no possible witness.",
        "Also keep the multiset of numbers of good blocks containing each member of S.",
    ]
    certify(q, choices, ["flexible-triple-partition", "prescribed-triple-partition"], rows())


def check_translates(q):
    def rows():
        for U in combinations(range(1, 13), 6):
            A = (0,) + U + (13,)
            gaps = tuple((b - a for (a, b) in zip(A, A[1:])))
            pair_sums = Counter((a + b for (a, b) in combinations(A, 2)))
            key = (
                tuple(sorted(gaps)),
                tuple(sorted((gaps[0], gaps[-1]))),
                tuple(sorted(pair_sums.values())),
            )
            possible = [
                {
                    (x - sum(B)) // 3
                    for B in combinations([y for y in A if y != x], 4)
                    if (x - sum(B)) % 3 == 0
                }
                for x in A
            ]
            witnesses = set.intersection(*possible)
            extra = tuple((sum((x + d in A for x in A)) for d in (4, 6, 8)))
            yield (A, key, extra, (len(witnesses) >= 2,))

    choices = [f"Also count pairs at distance {h}." for h in (4, 6, 8)]
    certify(q, choices, ["second-translation"], rows())


def check_divisor_graph(q):
    def prime(n):
        return n > 1 and all((n % j for j in range(2, isqrt(n) + 1)))

    divisors = tuple((d for d in range(1, 211) if 210 % d == 0))

    def rows():
        for A in combinations([d for d in divisors if d % 2], 6):
            for B in combinations([d for d in divisors if not d % 2], 6):
                L = [{y for y in B if prime(x + y)} for x in A]
                R = [{x for x in A if prime(x + y)} for y in B]
                if not all(L + R):
                    continue

                def assignments(W):
                    if len(W) == 6:
                        yield tuple((a + b for (a, b) in zip(A, W)))
                    else:
                        for y in sorted(L[len(W)] - set(W)):
                            yield from assignments(W + (y,))

                sums = list(assignments(()))
                if not sums:
                    continue
                permitted = any((len(set(s)) == 6 and all((210 % j != 0 for j in s)) for s in sums))
                by_degree = defaultdict(list)
                for y, t in zip(B, R):
                    by_degree[len(t)].append(y)
                groups = [permutations(by_degree[d]) for d in sorted(by_degree)]
                graph = min(
                    (
                        tuple(
                            sorted((sum((1 << j for (j, y) in enumerate(sum(p, ())) if y in S)) for S in L))
                        )
                        for p in product(*groups)
                    )
                )
                multiplicity = tuple(sorted(Counter((x + y for (x, S) in zip(A, L) for y in S)).values()))
                info = (
                    tuple(((x, len(t)) for (x, t) in zip(A, L))),
                    tuple(((x, len(t)) for (x, t) in zip(B, R))),
                    tuple((x for x in A if 2 * x in B)),
                )
                yield ((A, B), (graph, multiplicity), info, (permitted,))

    choices = [
        "Retain the list of odd divisors with the degree of each.",
        "Retain the list of even divisors with the degree of each.",
        "Retain the list of selected odd divisors whose doubles are selected.",
    ]
    certify(q, choices, ["divisor-pair-colors"], rows())


def check_covers(q):
    def rows():
        base = tuple((sum((1 << (i + t) % 9 for t in (0, 1, 3))) for i in range(9)))
        available = sorted({sum((1 << i for i in T)) for T in combinations(range(9), 3)} - set(base))
        full = (1 << 9) - 1

        def rotate(x, i):
            return (x << i | x >> 9 - i) & full

        for A in combinations(available, 4):
            if A[0] | A[1] | A[2] | A[3] != full:
                continue
            if any((tuple(sorted((rotate(x, i) for x in A))) < A for i in range(1, 9))):
                continue
            H = [S for S in combinations(base + A, 3) if S[0] | S[1] | S[2] == full]
            if not H:
                continue
            record = tuple((sum((sum((x in A for x in S)) == j for S in H)) for j in range(4)))
            features = (
                tuple(sorted((sum((x in T for T in H)) for x in A))),
                tuple(sorted((sum((x in T for T in H)) for x in base))),
                tuple(sorted((sum((x in T and y in T for T in H)) for (x, y) in combinations(A, 2)))),
            )
            possible = any((not set(P) & set(Q) and set(A) <= set(P + Q) for (P, Q) in combinations(H, 2)))
            label = tuple((tuple((i for i in range(9) if x >> i & 1)) for x in A))
            yield (label, record, features, (possible,))

    choices = [
        "For each added set count the short covers using it. Keep the multiset.",
        "For each original set count the short covers using it. Keep the multiset.",
        "For each pair of added sets count the short covers using both. Keep the multiset.",
    ]
    certify(q, choices, ["joint-short-covers"], rows())


def check_divisors(q):
    def rows():
        P = (2, 3, 5, 7, 11)
        universe = sorted((prod(indices) for k in (3, 4) for indices in combinations(P, k)))
        for S in combinations(universe, 8):
            d = tuple((sum((x % p == 0 for x in S)) for p in P))
            if min(d) < 4 or d != tuple(sorted(d)):
                continue
            R = [x for x in S if all((x % p or a >= 5 for (a, p) in zip(d, P)))]
            if len(R) < 2:
                continue
            profile = {}
            for x, y in combinations(R, 2):
                after = tuple(sorted((a - (x % p == 0) - (y % p == 0) for (a, p) in zip(d, P))))
                if min(after) >= 4:
                    profile[x, y] = after
            extra = (
                tuple(sorted((sum((a == 5 and x % p == 0 for (a, p) in zip(d, P))) for x in R))),
                tuple(sorted((sum((x % p == 0 for x in S if x not in R)) for p in P))),
                tuple(sorted((sum((x % p == y % p == 0 for p in P)) for (x, y) in combinations(R, 2)))),
            )
            goals = (all((any((x in pair for pair in profile)) for x in R)), len(set(profile.values())) > 1)
            yield (S, (d, len(R)), extra, goals)

    data = list(rows())
    require(len(data) == 341, "Enumeration check in check_divisors")

    choices = [
        "For each removable member, count its prime factors of frequency five. Keep the multiset of these counts.",
        "For each prime in P, count the nonremovable members it divides. Keep the multiset of these counts.",
        "For each pair of removable members, count their common prime factors. Keep the multiset of these counts.",
    ]
    certify(q, choices, ["every-deletion", "two-profiles"], data)


def paper_shuffleprofile(decision):
    es = "01 12 23 34 45 56 46 03 14"
    edges = [tuple(map(int, s)) for s in es.split()]
    R = range(7)
    grouped = defaultdict(list)
    for w in permutations(R):
        grouped[tuple(((a, b) if w.index(a) < w.index(b) else (b, a) for (a, b) in edges))].append(w)
    states = []
    for E, P in grouped.items():
        lo = {}
        hi = {}
        height = {}
        r = {}
        for i in P[0]:
            ins = {x for (x, y) in E if y == i}
            lo[i] = ins.union(*(lo[v] for v in ins))
            height[i] = 1 + max((height[v] for v in ins), default=0)
        for i in reversed(P[0]):
            outs = {y for (x, y) in E if x == i}
            hi[i] = outs.union(*(hi[v] for v in outs))
            r[i] = 1 + max((r[v] for v in outs), default=0)
        cv = Counter((v for (x, y) in E if not hi[x] & lo[y] for v in (x, y)))
        base = tuple(sorted((cv[i] for i in R)))
        record = [
            tuple(sorted(((a[i], b[i]) for i in R)))
            for (a, b) in (
                (height, r),
                ({i: len(lo[i]) for i in R}, height),
                ({i: len(hi[i]) for i in R}, r),
            )
        ]
        states.append((flat(P[0], ""), base, record, (len(P), len({frozenset(w[:3]) for w in P}))))
    require(len(states) == 276, "Enumeration check in paper_shuffleprofile")
    opts = [
        "Retain the multiset of (h,g).",
        "Retain the multiset of (L,h).",
        "Retain the multiset of (R,g).",
    ]
    verify_statistics(decision, opts, states, ["(h,g)", "(L,h)", "(R,g)"])


def paper_frequencygaps(decision):
    R = range(7)
    states = []
    for tail in permutations(range(1, 7)):
        w = (0,) + tail
        h = tuple((w[(w.index(x) + 1) % 7] for x in R))

        def gap(s):
            return s[-1] - max((h[i] for i in s))

        base = tuple(sorted((abs(gap(s)) for s in combinations(R, 2))))
        ext = [
            tuple((i for i in R if h[i] > i)),
            tuple((max(h[: i + 1]) for i in R)),
            tuple((min(h[i:]) for i in R)),
        ]
        ds = [gap(s) for s in combinations(R, 4)]
        states.append((flat(h, ""), base, ext, (sum((d * d for d in ds)), sum((d >= 2 for d in ds)))))
    opts = [
        "Keep the set of positions i with h(i)>i.",
        "Keep the running maximum of h(0),…,h(i) for each i.",
        "Keep the running minimum of h(i),…,h(6) for each i.",
    ]
    verify_statistics(decision, opts, states, ["exceedance", "prefix maximum", "suffix minimum"])


def paper_componentpowers(decision):
    R = tuple(range(6))
    A = (1, 2, 0, 4, 5, 3)

    def orbit(*generators):
        parts = []
        seen = set()
        for i in R:
            if i in seen:
                continue
            U = {i}
            while True:
                Z = U | {p[x] for x in U for p in generators}
                if Z == U:
                    break
                U = Z
            parts.append(len(U))
            seen.update(U)
        return tuple(sorted(parts))

    states = []
    for B in permutations(R):
        if orbit(A, B) != (6,):
            continue
        D = {"A": A, "B": B, "a": tuple((A.index(i) for i in R)), "b": tuple((B.index(i) for i in R))}

        def perm(word):
            z = R
            for c in word:
                z = tuple((z[j] for j in D[c]))
            return z

        base = (orbit(B), orbit(perm("ABABab")))
        F0 = [orbit(perm(w)) for w in ("ABAABB", "AABaaB", "ABBaBB")]
        T = [orbit(perm("AA"), perm(q)) for q in ("BB", "BBB")]
        states.append((flat((i + 1 for i in B), ""), base, F0, T))
    require(len(states) == 684, "Enumeration check in paper_componentpowers")
    opts = ["Use ABA²B².", "Use A²BA⁻²B.", "Use AB²A⁻¹B²."]
    verify_statistics(decision, opts, states, ["ABA²B²", "A²BA⁻²B", "AB²A⁻¹B²"])


def paper_linkcycles(decision):
    R = range(6)
    E = sorted(set(combinations(R, 2)) - {(0, 5), (1, 4)})
    tree = [(i, i + 1) for i in range(5)]
    extra = sorted(set(E) - set(tree))
    C = []
    for m in (3, 4, 5):
        for V in combinations(R, m):
            for tail in permutations(V[1:]):
                if tail[0] >= tail[-1]:
                    continue
                w = V[:1] + tail
                es = [tuple(sorted(p)) for p in zip(w, w[1:] + w[:1])]
                if all((e in E for e in es)):
                    C.append((V, es))
    states = []
    for bits in product(range(2), repeat=len(extra)):
        s = dict.fromkeys(tree, 0)
        s.update(zip(extra, bits))
        vn = defaultdict(Counter)
        en = Counter()
        for V, es in C:
            if sum((s[e] for e in es)) % 2:
                vn[len(V)].update(V)
                if len(V) == 3:
                    en.update(es)

        def vs(m):
            return tuple(sorted((vn[m][v] for v in R)))

        extra_keys = [tuple(sorted((en[e] for e in E))), vs(4), vs(5)]
        costs = [
            sum((x[i] ^ x[j] ^ s[i, j] for (i, j) in E))
            for y in product(range(2), repeat=5)
            for x in [(0,) + y]
        ]
        states.append((flat(bits, ""), vs(3), extra_keys, (8 * min(costs), costs.count(min(costs)))))
    opts = [
        "Keep the counts of odd triangles through each link.",
        "Keep the counts of odd four-cycles through each cluster.",
        "Keep the counts of odd five-cycles through each cluster.",
    ]
    verify_statistics(decision, opts, states, ["link triangle", "cluster four-cycle", "cluster five-cycle"])


def paper_facetransitions(decision):
    V = range(8)
    E = [(i, i ^ 1 << j) for i in V for j in range(3) if i ^ 1 << j > i]
    axes = [(i ^ j).bit_length() - 1 for (i, j) in E]
    faces = [{i for i in V if i >> j & 1 == bit} for j in range(3) for bit in range(2)]
    sides = [[k for (k, (x, y)) in enumerate(E) if x in f and y in f] for f in faces]
    states = []

    def ms(it):
        return tuple(sorted(it))

    for w in product("ABC", repeat=8):
        if w[0] != "A" or w[7] != "B" or "C" not in w or any((w[i] == w[7 - i] for i in range(4))):
            continue
        diff = [j for (j, (x, y)) in enumerate(E) if w[x] != w[y]]
        inc = Counter((i for j in diff for i in E[j]))
        for D in combinations(diff, 2):
            d = Counter((i for j in D for i in E[j]))
            mask = []
            for j, (x, y) in enumerate(E):
                if j not in diff:
                    mask.append(0)
                    continue
                missing = 3 - "ABC".index(w[x]) - "ABC".index(w[y])
                mask.append(1 << missing ^ (7 if j in D else 0))
            base = ms(
                (
                    (len({w[i] for i in f}), len(set(e) & set(diff)), len(set(e) & set(D)))
                    for (f, e) in zip(faces, sides)
                )
            )
            marked = [mask[a] | mask[b] | mask[c] | mask[e] == 7 for (a, b, c, e) in sides]
            keys = [
                ms(((w.count(w[i]), d[i]) for i in V)),
                ms(((sum((axes[e] == a for e in diff)), sum((axes[e] == a for e in D))) for a in range(3))),
                ms(((inc[i], d[i]) for i in V)),
            ]
            val = (
                sum(marked),
                sum(marked) >= 2 and (not any((marked[t] and marked[t + 1] for t in (0, 2, 4)))),
            )
            tag = "".join(w) + "/" + flat((flat(E[i], "") for i in D), ",")
            states.append((tag, base, keys, val))
    require(len(states) == 6264, "Enumeration check in paper_facetransitions")
    opts = [
        "For each vertex take (total vertices with its owner, incident indirect edges).",
        "For each coordinate direction take (parallel active edges, parallel indirect edges).",
        "For each vertex take (incident active edges, incident indirect edges).",
    ]
    verify_statistics(decision, opts, states, ["owner and incidence", "direction", "two incidences"])


def paper_slicediscovery(decision):
    V = range(6)
    slopes = [(1, -2), (3, 4), (1, 3), (2, -3), (1, 2)]
    states = []
    for w in permutations(V):
        P = list(enumerate(w))
        Q = [(y, x) for (x, y) in P]

        def sliced(a, b):
            (x, y) = (sorted((a * i + b * j for (i, j) in H)) for H in (P, Q))
            return sum(((s - t) ** 2 for (s, t) in zip(x, y)))

        @lru_cache(None)
        def match(rest):
            if not rest:
                return (0, 0)
            (x, y) = P[len(rest) - 1]
            best = [100, 100]
            for j, i in enumerate(rest):
                (s, t) = Q[i]
                (u, v) = (abs(x - s), abs(y - t))
                (a, b) = match(rest[:j] + rest[j + 1 :])
                best = [min(best[0], a + u + v), min(best[1], b + max(u, v))]
            return tuple(best)

        Y = tuple((sliced(*s) for s in slopes))
        states.append((flat(w, ""), Y[:2], Y[2:], match(tuple(V))))
    opts = ["Add direction " + tup(s).replace("-", "−") + "." for s in slopes[2:]]
    verify_statistics(decision, opts, states, ["(1,3)", "(2,−3)", "(1,2)"])


def paper_lineoccupancy(decision):
    P = [(i, j) for j in range(3) for i in range(4)]
    dirs = [(1, 0), (1, 1), (2, 1)]
    states = []
    for omit in combinations(range(12), 3):
        X = [p for (i, p) in enumerate(P) if i not in omit]
        groups = defaultdict(list)
        lengths = []
        for a, b in combinations(X, 2):
            (x, y) = a
            (u, v) = b
            lengths.append((x - u) ** 2 + (y - v) ** 2)
            groups[x + u, y + v, x * x + y * y + u * u + v * v].append((a, b))
        inc = Counter()
        for L in groups.values():
            for s, t in combinations(L, 2):
                require(len(set(s + t)) == 4, "Enumeration check in paper_lineoccupancy")
                inc.update(s + t)

        def proj(a, b):
            A = Counter((a * x + b * y for (x, y) in X))
            B = Counter((b * x - a * y for (x, y) in X))
            return tuple(sorted([*A.values(), *B.values()]))

        tag = "{" + ",".join((flat(P[i], "") for i in omit)) + "}"
        states.append(
            (
                tag,
                tuple(sorted(lengths)),
                [proj(*d) for d in dirs],
                (max(inc.values(), default=0), len(inc)),
            )
        )
    verify_statistics(decision, ["Take " + tup(d) + "." for d in dirs], states, ["(1,0)", "(1,1)", "(2,1)"])


def paper_swaprounds(decision):
    @lru_cache(None)
    def totals(w):
        D = [i for i in range(5) if w[i] > w[i + 1]]
        if not D:
            return (0, 1, 1)
        children = []
        for k in range(1, len(D) + 1):
            for J in combinations(D, k):
                if any((j + 1 in J for j in J)):
                    continue
                a = list(w)
                for j in J:
                    (a[j], a[j + 1]) = (a[j + 1], a[j])
                children.append((k,) + totals(tuple(a)))
        d = min((x[1] for x in children))
        m = max((x[0] for x in children))
        return (
            1 + d,
            sum((v for (k, t, v, b) in children if t == d)),
            sum((b for (k, t, v, b) in children if k == m)),
        )

    data = []

    def desc(w):
        return tuple((i for i in range(5) if w[i] > w[i + 1]))

    for w in permutations(range(6)):
        x = sum((a > b for (a, b) in combinations(w, 2)))
        p = tuple(sorted((abs(i - u) for (i, u) in enumerate(w))))
        u = tuple((w.index(i) for i in range(6)))
        steps = tuple(sorted((y - x for (x, y) in zip(w, w[1:]))))
        data.append((flat(w, ""), (x, p), (desc(w), desc(u), steps), totals(w)[1:]))
    opts = [
        "Add the descent set of w.",
        "Add the descent set of the inverse permutation.",
        "Add the multiset of signed differences w(i+1)−w(i).",
    ]
    verify_statistics(decision, opts, data, ["descent", "inverse descent", "signed difference"])


def paper_maximizingpairs(decision):
    V = range(7)
    data = []
    for E in combinations(combinations(V, 2), 6):
        N = [set() for _ in V]
        for i, j in E:
            if N[i] & N[j]:
                break
            N[i].add(j)
            N[j].add(i)
        else:
            colors = {}
            b = 0
            for i in V:
                if i in colors:
                    continue
                colors[i] = 1
                Q = [i]
                bip = True
                for a in Q:
                    for z in N[a]:
                        if z in colors:
                            if colors[z] == colors[a]:
                                bip = False
                        else:
                            colors[z] = -colors[a]
                            Q.append(z)
                b += bip
            t = sum((len({u for e in F for u in e}) == 6 for F in combinations(E, 3)))
            d = [len(x) for x in N]
            A = tuple(sorted((d[i] + d[j] for (i, j) in E)))
            B = tuple(sorted((d[i] * d[j] for (i, j) in E)))
            C = tuple(sorted((sum((d[j] for j in N[i])) for i in V)))
            label = "[" + flat((str(i) + str(j) for (i, j) in E), " ") + "]"
            data.append((label, (), (A, B, C), (6 - b, t)))
    require(len(data) == 29344, "Enumeration check in paper_maximizingpairs")
    opts = [
        "Keep dᵢ+dⱼ for each pair ij in F.",
        "Keep dᵢdⱼ for each pair ij in F.",
        "Keep the seven sums ∑ dⱼ over j with ij in F, one sum per i.",
    ]
    verify_statistics(decision, opts, data, ["sum", "product", "seven-sum"])


def paper_wordmoments(decision):
    @lru_cache(None)
    def block(B):
        M = [[1 + (i - 4) * 2 * int(i == j) for j in B] for i in B]
        T = M
        tr = []
        for _ in range(7):
            tr.append(sum((T[i][i] for i in range(3))))
            T = [[sum((a * b for (a, b) in zip(u, v))) for v in zip(*M)] for u in T]
        return tr

    def parts(V):
        if not V:
            yield ()
            return
        for i, j in combinations(V[1:], 2):
            C = (V[0], i, j)
            for R in parts(tuple((x for x in V if x not in C))):
                yield ((C,) + R)

    data = []
    for P in parts(tuple(range(9))):
        w = flat((next((j for (j, B) in enumerate(P) if i in B)) for i in range(9)), "")
        (X, Y) = [
            list(map(sum, zip(*(block(tuple((f(i) for i in B))) for B in P))))
            for f in [lambda x: x, lambda x: 8 - x]
        ]
        extra = (X[5] + Y[5], X[6] + Y[6], abs(X[6] - Y[6]))
        a = sum((w[i] == w[i + 5] for i in range(4)))
        b = sum((w[i] == w[i + 1] == w[i + 2] for i in range(7)))
        data.append((w, X[3] + Y[3], extra, (a, b)))
    require(len(data) == 280, "Enumeration check in paper_wordmoments")
    verify_statistics(
        decision,
        ["Add u₆+v₆.", "Add u₇+v₇.", "Add |u₇−v₇|."],
        data,
        ["sixth sum", "seventh sum", "seventh absolute difference"],
    )


def paper_multipartiteprefix(decision):
    S = "AAABBBC"
    V = range(7)
    pairs = [(i, j) for (i, j) in combinations(V, 2) if S[i] != S[j]]

    def moves(w):
        a = list(w)
        for i, j in pairs:
            (a[i], a[j]) = (a[j], a[i])
            yield tuple(a)
            (a[i], a[j]) = (a[j], a[i])

    root = tuple(V)
    Q = [root]
    D = {root: 0}
    count = {root: 1}
    for w in Q:
        for v in moves(w):
            if v not in D:
                Q.append(v)
                D[v] = D[w] + 1
                count[v] = 0
            if D[v] == D[w] + 1:
                count[v] += count[w]
    require(len(Q) == 5040, "Enumeration check in paper_multipartiteprefix")
    data = []
    for w in Q:
        if D[w] < 2:
            continue
        A = [v for v in moves(w) if D[v] < D[w]]
        T = Counter((u for v in A for u in moves(v) if D[u] < D[v]))
        require(
            count[w] == sum((count[v] for v in A)) == sum((k * count[u] for (u, k) in T.items())),
            "Enumeration check in paper_multipartiteprefix",
        )
        C = []
        seen = set()
        for i in V:
            if i in seen:
                continue
            z = []
            x = i
            while x not in seen:
                z.append(x)
                seen.add(x)
                x = w[x]
            C.append(z)

        def profile(f):
            return tuple((sum((S[i] == s and S[f(i)] == s for i in V)) for s in "ABC"))

        base = (tuple(sorted(map(len, C))), profile(lambda i: w[i]))
        records = (
            tuple(sorted((tuple((sum((S[i] == s for i in Z)) for s in "ABC")) for Z in C))),
            profile(lambda i: w[w[i]]),
            tuple(sorted(((len(Z), sum((S[i] == S[w[w[i]]] for i in Z))) for Z in C))),
        )
        data.append((flat(w, ""), base, records, (max(T.values()), max((count[v] for v in A)))))
    require(len(data) == 5024, "Enumeration check in paper_multipartiteprefix")
    options = [
        "Keep the multiset of triples counting A,B,C positions in each cycle.",
        "For each part count its positions i with w²(i) in that part.",
        "For each cycle pair its length with its number of i for which i and w²(i) share a part. Keep the multiset of pairs.",
    ]
    verify_statistics(decision, options, data, ["cycle composition", "part square", "cycle square"])


def paper_abacusfrontier(decision):
    Q = [()]
    seen = set(Q)
    child = {}
    for S in Q:
        D = []
        for x in range(1, max(S or (0,)) + 11):
            if any((j in S for j in [x - 1, x, x + 1])):
                continue
            if any((x >= d and x - d not in S for d in [10, 23])):
                continue
            U = tuple(sorted(S + (x,)))
            if U not in seen:
                seen.add(U)
                Q.append(U)
            D.append((x, U))
        child[S] = D
    require(len(Q) == 1814, "Enumeration check in paper_abacusfrontier")
    data = []
    best = {}
    for S in reversed(Q[1:]):
        D = child[S]
        best[S] = max([len(S)] + [best[U] for (x, U) in D])
        paths = sum((len(child[U]) for (x, U) in D))
        base = (len(S), S[-1], len(D))
        records = (
            tuple((x for (x, U) in D)),
            tuple((x % 10 for x in S if x + 10 not in S and x + 23 not in S)),
            tuple(sorted((y - x for (x, y) in zip(S, S[1:])))),
        )
        data.append((tup(S), base, records, (best[S], paths)))
    opts = [
        "Keep the set of numbers that can be added now.",
        "Read the removable numbers in increasing order and keep the resulting list of residues modulo ten.",
        "Keep the multiset of gaps between successive elements of S.",
    ]
    verify_statistics(decision, opts, data, ["addition", "removal residue", "gap"])


def paper_boxlines(decision):
    V = sorted((w for w in product((-1, 0, 1), repeat=3) if next((a for a in w if a), 0) == 1))
    require(len(V) == 13, "Enumeration check in paper_boxlines")

    @lru_cache(None)
    def dot(a, b):
        return sum((x * y for (x, y) in zip(a, b)))

    @lru_cache(None)
    def line(a, b):
        return tuple(
            (
                x
                for x in V
                if sum(
                    (x[i] * (a[j] * b[k] - a[k] * b[j]) for (i, j, k) in [(0, 1, 2), (1, 2, 0), (2, 0, 1)])
                )
                == 0
            )
        )

    data = []
    for P in combinations(V, 7):
        C = Counter((line(x, y) for (x, y) in combinations(P, 2)))
        require(
            all((c == comb(len(set(line) & set(P)), 2) for (line, c) in C.items())),
            "Enumeration check in paper_boxlines",
        )

        def f(u):
            return sum((dot(u, x) == 0 for x in P))

        extra = (
            tuple(sorted(map(f, V))),
            tuple(sorted(map(f, P))),
            tuple(sorted((sum((abs(dot(y, x)) for x in P)) for y in P))),
        )
        target = (len(C), max((sum((c >= 3 and x in line for (line, c) in C.items())) for x in P)))
        data.append(
            (
                "".join((chr(97 + V.index(x)) for x in P)),
                tuple(sorted((dot(x, x) for x in P))),
                extra,
                target,
            )
        )
    require(len(data) == 1716, "Enumeration check in paper_boxlines")
    options = [
        "Add the multiset of f(u) for u in V.",
        "Add the multiset of f(u) for u in S.",
        "Add the multiset of sums ∑_{x∈S}|u·x| for u in S.",
    ]
    verify_statistics(decision, options, data, ["all normals", "selected normals", "absolute sum"])


def paper_cosetorder(decision):
    def parts(n, low=1):
        if not n:
            yield ()
        for i in range(low, n + 1):
            for T in parts(n - i, i):
                yield ((i,) + T)

    data = []
    for T in parts(22):
        m = 1
        for length in T:
            m *= length // gcd(m, length)
        extra = tuple((sum((length * length // gcd(length, k) for length in T)) for k in (1, 2, 3)))
        means = []
        for p in (2, 3):
            a = sum((m // length % p != 0 for length in T))
            rho = F(1, p**a)
            means.append(1 / (rho / m + (1 - rho) / (p * m)))
        data.append((tup(T), (m, len(T), T.count(1)), extra, means))
    require(len(data) == 1002, "Enumeration check in paper_cosetorder")
    verify_statistics(
        decision,
        ["Record Q(σ).", "Record Q(σ²).", "Record Q(σ³)."],
        data,
        ["first power", "second power", "third power"],
    )


def paper_colourclosure(decision):
    family = "02389 05679 35678 01237 01678 23459 35789 02689 23578 12369"
    H = [set(map(int, t)) for t in family.split()]
    require(
        all((len(x & y) != 1 for (x, y) in combinations(H, 2))), "Enumeration check in paper_colourclosure"
    )
    V = set(range(10))
    data = []
    for t in combinations(sorted(V), 4):
        for r in combinations(t, 2):
            if t[0] not in r:
                continue
            R = set(r)
            B = set(t) - R
            U = V - set(t)
            A = [e for e in H if e & R and (not e & B)]
            D = [e for e in H if e & B and (not e & R)]
            Z = [e for e in H if not e & set(t)]
            if not A or not D or (not Z):
                continue
            touched = A + D
            base = (ordered_tuple((len(A), len(D))), len(Z))
            extras = (
                ordered_tuple(
                    (ordered_tuple((sum((i in e for e in A)), sum((i in e for e in D)))) for i in U)
                ),
                ordered_tuple((len(e & f & U) for (e, f) in combinations(touched, 2))),
                ordered_tuple(((sum((i in e for e in touched)), sum((i in e for e in Z))) for i in U)),
            )
            near = good = 7
            for w in product(range(3), repeat=6):
                cost = sum((bool(v) for v in w))
                if cost >= good:
                    continue
                X = {i for (i, b) in zip(sorted(U), w) if b == 1}
                Y = {i for (i, b) in zip(sorted(U), w) if b == 2}
                if any((not e & Y for e in A)) or any((not e & X for e in D)):
                    continue
                near = min(near, cost)
                if all((bool(e & X) == bool(e & Y) for e in Z)):
                    good = min(good, cost)
            require(near <= good <= 6, "Enumeration check in paper_colourclosure")
            data.append((flat(r, "") + "/" + flat(sorted(B), ""), base, extras, (near, good > near)))
    require(len(data) == 111, "Enumeration check in paper_colourclosure")
    options = [
        "At each uncoloured point form the unordered pair of its membership counts in A and D. Keep the multiset of these pairs.",
        "For every pair of distinct sets from A∪D count their common uncoloured points. Keep the multiset of counts.",
        "At each uncoloured point form the ordered pair of its membership counts in A∪D and in Z. Keep the multiset of these pairs.",
    ]
    verify_statistics(
        decision,
        options,
        data,
        ["two colour counts", "common uncoloured points", "old and untouched counts"],
    )


def paper_starbundles(decision):
    V = range(5)
    E = list(combinations(V, 2))
    owners = {}
    for y in V:
        x = -2 * y % 5
        for a, b in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0)):
            z = ((x + a) % 5, (y + b) % 5)
            require(z not in owners, "Enumeration check in paper_starbundles")
            owners[z] = y
    require(len(owners) == 25, "Enumeration check in paper_starbundles")
    edges = Counter(
        (
            ordered_tuple((owners[x, y], owners[(x + a) % 5, (y + b) % 5]))
            for (x, y) in product(V, repeat=2)
            for (a, b) in [(0, 1), (1, 0)]
        )
    )
    require(
        all((edges[e] == 3 for e in E)) and all((edges[i, i] == 4 for i in V)),
        "Enumeration check in paper_starbundles",
    )

    def tree(indices):
        S = {0}
        for _ in V:
            for j in indices:
                if S & set(E[j]):
                    S.update(E[j])
        return len(S) == 5

    trees = [indices for indices in combinations(range(10), 4) if tree(indices)]
    require(len(trees) == 125, "Enumeration check in paper_starbundles")
    incident = [[j for (j, e) in enumerate(E) if i in e] for i in V]
    triangles = [[j for (j, e) in enumerate(E) if set(e) <= set(t)] for t in combinations(V, 3)]

    def arrange(rem, prefix=()):
        if not any(rem):
            yield prefix
        for i, c in enumerate(rem):
            if c:
                R = list(rem)
                R[i] -= 1
                yield from arrange(R, prefix + (i + 1,))

    data = []
    total = 0
    for w in arrange((4, 3, 3)):
        total += 1
        d = tuple((sum((w[j] for j in indices)) for indices in incident))
        if d != ordered_tuple(d):
            continue
        extras = (
            ordered_tuple((sum((w[j] for j in indices)) for indices in triangles)),
            ordered_tuple(
                (sum((w[j] * d[a + b - i] for (j, (a, b)) in enumerate(E) if i in (a, b))) for i in V)
            ),
            ordered_tuple((ordered_tuple((w[j] for j in indices)) for indices in incident)),
        )
        loss = [0] * 10
        for indices in trees:
            ways = prod((w[j] for j in indices))
            for j in indices:
                loss[j] += ways // w[j]
        data.append((flat(w, ""), d, extras, (max(loss), loss.count(max(loss)))))
    require(total == 4200 and len(data) == 156, "Enumeration check in paper_starbundles")
    options = [
        "For each triple of stars sum the sizes of the three bundles among them. Add the multiset of these sums.",
        "For each star i form ∑_{j≠i} wᵢⱼ dⱼ. Add the multiset of the five results.",
        "For each star form the multiset of its four incident bundle sizes. Add the multiset of those five multisets.",
    ]
    verify_statistics(decision, options, data, ["triangle sum", "weighted neighbor", "incident bundle"])


def paper_sharpconditioning(decision):
    data = []
    for middle in combinations(range(1, 14), 4):
        S = (0,) + middle + (14,)
        P = Counter((x + y for (x, y) in product(S, repeat=2)))
        D = Counter((x - y for (x, y) in product(S, repeat=2)))
        bound = sum(ordered_tuple(P.values())[-6:])
        extras = (
            tuple((D[d] for d in range(1, 15))),
            ordered_tuple((sum((P[x + y] for y in S)) for x in S)),
            ordered_tuple((P[t] for t in range(29))),
        )
        T = []
        for sign in (1, -1):
            vals = Counter((x + y + sign * z for (x, y, z) in product(S, repeat=3)))
            peak = max((sum((P[t - sign * z] for z in S)) for t in range(-14, 43)))
            require(peak == max(vals.values()) <= bound, "Enumeration check in paper_sharpconditioning")
            T.append(peak == bound)
        data.append((tup(S), bound, extras, T))
    require(len(data) == 715, "Enumeration check in paper_sharpconditioning")
    options = [
        "Keep, in order for d=1,…,14, the number of ordered pairs with difference d.",
        "Keep the multiset over x in S of the sums ∑_{y∈S} P(x+y).",
        "Keep the multiset of the 29 entries P(0),…,P(28).",
    ]
    verify_statistics(decision, options, data, ["difference", "row sum", "pair sum histogram"])


def paper_decoratedsplit(decision):
    def blocks(n):
        return [(i, j, k, n - i - j - k) for (i, j, k) in product(range(1, n), repeat=3) if i + j + k < n]

    P = blocks(9)
    states = ordered_tuple({ordered_tuple(zip(p, q)) for (p, q) in product(P, repeat=2)})
    require(len(P) == 56 and len(states) == 168, "Enumeration check in paper_decoratedsplit")
    data = []
    for t in states:
        M = tuple((x + y for (x, y) in t))
        extra = (
            ordered_tuple((abs(x - y) for (x, y) in t)),
            ordered_tuple((min(x, y) for (x, y) in t)),
            ordered_tuple((x + y for (x, y) in t if min(x, y) > 1)),
        )
        same = 0
        choices = 0
        best = 0
        for (i, (p, _)), (j, (_, q)) in product(enumerate(t), repeat=2):
            for u, v in product(range(1, p), range(1, q)):
                if 2 * (u + v) > p + q:
                    continue
                sizes = list(M)
                sizes[i] -= u
                sizes[j] -= v
                sizes.append(u + v)
                require(sum(sizes) == 18 and min(sizes) >= 2, "Enumeration check in paper_decoratedsplit")
                same += int(i == j)
                choices += 1
                best = max(best, 9 * prod((x + 1 for x in sizes)) - 324)
        require(13 <= choices <= 25, "Enumeration check in paper_decoratedsplit")
        data.append(("/".join((flat(z, "") for z in t)), ordered_tuple(M), extra, (same, best)))
    records = [
        set((tuple((k for (k, u) in enumerate(data) if (u[1], u[2][j]) == (t[1], t[2][j]))) for t in data))
        for j in range(3)
    ]
    require(
        all((a != b for (a, b) in combinations(records, 2))), "Enumeration check in paper_decoratedsplit"
    )
    options = [
        "Add the multiset of |pᵢ−qᵢ|.",
        "Add the multiset of min(pᵢ,qᵢ).",
        "Add the multiset of sizes of blocks with pᵢ>1 and qᵢ>1.",
    ]
    verify_statistics(decision, options, data, ["absolute difference", "smaller entry", "eligible size"])


def opposite_splits(q):
    pos = int(q["condition"][-1])
    require(f"position {pos} become unavailable" in q["prefix"], "Changed loss position")

    def fits(words, levels):
        # Split the two subtrees at the first required level; they need a common
        # earlier prefix, but can choose their deeper unprescribed bits separately.
        if not levels:
            return bool(words)
        pos = levels[0] - 1
        branches = defaultdict(lambda: [[], []])
        for w in words:
            branches[w[:pos]][int(w[pos])].append(w)
        return any(all(fits(W, levels[1:]) for W in pair) for pair in branches.values())

    def works(action):
        pool = set(range(32)) - set(map(int, re.findall(r"\d+", action)))
        failed = 0
        bit = 1 << (5 - pos)
        for i in range(32):
            if i & bit:
                continue
            W = [f"{n:05b}" for n in pool - {i, i + bit}]
            forward = {h for h in combinations(range(1, 6), 3) if fits(W, h)}
            backward = {
                h
                for h in combinations(range(1, 6), 3)
                if fits([w[::-1] for w in W], tuple(6 - j for j in reversed(h)))
            }
            require(forward and backward, "Individual embeddings " + action)
            failed += not forward & backward
        return not failed

    consistent(q, {action: works(action) for action in q["options"].values()})


def twisted_masks(q):
    t = int(re.search(r"t=(\d)", q["prefix"])[1])

    def polynomial(mask):
        counts = Counter()
        for w in product(*[[-1] + [i for i in range(4) if str(i) != m] for m in mask]):
            if any(a == b >= 0 for a, b in zip(w, w[1:])):
                continue
            if min(w[0], w[5]) >= 0 and w[0] == (w[5] + t) % 4:
                continue
            counts[6 - w.count(-1)] += 1
        return [
            sum((-1) ** (j - i) * comb(6 - i, j - i) * counts[i] for i in range(j + 1)) for j in range(7)
        ]

    def works(action):
        m = re.search(r"[0-3*]{6}", action)[0]
        rows = [polynomial(m[r:] + m[:r]) for r in range(6)]
        require(max(row[6] for row in rows) >= 0, "No top coefficient witness")
        require(m + " gives successive minima " + tup(map(min, rows)) in q["preference_evidence"], m)
        return any(min(row) >= 0 for row in rows)

    consistent(q, {a: works(a) for a in q["options"].values()})


def joint_segments(q):
    targets = [tuple(map(int, m)) for m in re.findall(r"\((\d)/2,(\d)/2\)", q["prefix"])]
    require(len(targets) == 2, "Missing prescribed half-grid points")

    def works(action):
        pool = [tuple(2 * int(c) for c in pair) for pair in re.findall(r"\d\d", action)]
        reached = Counter()
        for seed in combinations(pool, 5):
            S = set(seed)
            for _ in range(3):
                T = set(S)
                for (a, b), (c, d) in combinations(sorted(S), 2):
                    if a == c:
                        T.update((a, y) for y in range(b, d + 1))
                    if b == d:
                        T.update((x, b) for x in range(a, c + 1))
                S = T
            reached[tuple(t in S for t in targets)] += 1
        require(all(any(w[j] for w in reached) for j in (0, 1)), "Separate target not reachable")
        return reached[True, True] > 0

    consistent(q, {a: works(a) for a in q["options"].values()})


def profiles(q, fragments, states):
    """Check all groups, without using the order in which alternatives were printed."""
    texts = list(q["options"].values())
    keys = [next(s for s in texts if word in s) for word in fragments]
    require(set(keys) == set(texts), "Cannot map refinements " + q["id"])
    refinement(q, ((base, dict(zip(keys, values)), outcome) for base, values, outcome in states))


def tensor_spectra(q):
    # Coordinates in the power basis of a primitive twelfth root.
    roots = [(1, 0, 0, 0)]
    for _ in range(11):
        a, b, c, d = roots[-1]
        roots.append((-d, a, b + d, c))

    def total(powers):
        return tuple(map(sum, zip(*(roots[t % 12] for t in powers))))

    def states():
        for x in combinations_with_replacement(range(12), 5):
            if len(set(x)) < 3:
                continue
            base = len(set(x)), total(5 * i for i in x)
            extras = (
                total(4 * i for i in x),
                total(2 * (i - j) for i in x for j in x),
                sum(i % 3 == 0 for i in x),
            )
            if q["id"].endswith("adjoint"):
                yes = len({(i - j) % 12 for i in x for j in x}) == 12
            else:
                yes = len({(i + j) % 12 for i in x for j in x}) >= 10
            yield base, extras, yes

    profiles(q, ["tr(A⁴)", "|tr", "ker"], states())


def degrees(edges):
    return Counter(i for e in edges for i in e)


@lru_cache(None)
def connected_graphs():
    """Grow connected graphs by one vertex, canonically numbering within invariant classes."""
    graphs = {()}
    for n in range(1, 7):
        grown = set()
        for old in graphs:
            for size in range(1, min(n, 12 - len(old) - (6 - n)) + 1):
                for neighbors in combinations(range(n), size):
                    edges = old + tuple((j, n) for j in neighbors)
                    d = degrees(edges)
                    classes = defaultdict(list)
                    for i in range(n + 1):
                        adjacent = sorted(d[a + b - i] for a, b in edges if i in (a, b))
                        classes[tuple(adjacent)].append(i)

                    def rename(blocks):
                        labels = {x: i for i, x in enumerate(sum(blocks, ()))}
                        return tuple(sorted(tuple(sorted((labels[u], labels[v]))) for u, v in edges))

                    orders = product(*(permutations(classes[key]) for key in sorted(classes)))
                    grown.add(min(map(rename, orders)))
        graphs = grown
    return graphs


def disconnected(edges, omitted=None):
    vertices = set(range(7)) - {omitted}
    reached = {min(vertices)}
    for _ in vertices:
        for i, j in edges:
            if omitted not in (i, j) and (i in reached or j in reached):
                reached.update((i, j))
    return reached != vertices


def graph_data(q):
    def states():
        for edges in connected_graphs():
            if q["family"] == "orbit-characteristic" and len(edges) != 8:
                continue
            cut = sum(disconnected(edges, i) for i in range(7))
            if q["family"] == "sparse-matching":
                d = degrees(edges)
                base = sum(d[i] * d[j] for i, j in edges), sum(d[i] == d[j] for i, j in edges)
                triangles = Counter()
                for t in combinations(range(7), 3):
                    if all(e in edges for e in combinations(t, 2)):
                        triangles.update(t)
                count = sum(len(set(sum(s, ()))) == 6 for s in combinations(edges, 3))
                yield (
                    base,
                    (cut, sum(t * t for t in triangles.values()), tuple(sorted(d.values()))),
                    count >= (8 if q["id"].endswith("many") else 1),
                )
            else:
                match = chi = three = four = 0
                for k in range(9):
                    for subset in combinations(edges, k):
                        deg = degrees(subset)
                        high = max(deg.values(), default=0)
                        match += high <= 1
                        if high <= 2:
                            chi += 1 if k % 2 else -1
                            three += k == len(deg) == 3
                            four += k == len(deg) == 4
                bridges = sum(disconnected(set(edges) - {e}) for e in edges)
                target = 1 if q["id"].endswith("one") else 3
                yield (three, match), (cut, four, bridges), chi % 5 == target

    if q["family"] == "sparse-matching":
        profiles(q, ["deletion", "triangles", "multiset"], states())
    else:
        profiles(q, ["vertices", "four-cycles", "edges whose"], states())


def common_term(q):
    """Hall's condition, applied separately to both complementary sets of variables."""
    V = set(range(8))
    a, b = map(int, q["condition"].split("i+"))
    require(q["condition"] in q["prefix"], "Changed affine map")

    @lru_cache(None)
    def allowed(h, width, factor, shift):
        edges = [{(factor * i + shift + j) % 8 for j in range(width)} for i in h]
        return [(set.union(*part), k) for k in range(1, 5) for part in combinations(edges, k)]

    def fits(s, conditions):
        return all(len(s & permitted) >= k for permitted, k in conditions)

    def works(option):
        pattern = list(map(int, re.search(r"\d{4}", option)[0]))
        orbit = [{(i + t) % 8 for i in pattern} for t in range(8)]
        counts = Counter()
        for h in combinations(range(8), 4):
            good = [s for s in orbit if fits(s, allowed(h, 3, 1, 0))]
            matches = [
                {i for i, s in enumerate(good) if fits(V - s, allowed(h, 4, c, d))}
                for c, d in [(3, 0), (a, b)]
            ]
            require(all(matches), "Failed one-map claim " + option)
            counts[len(set.intersection(*matches))] += 1
        histogram = tup(counts[i] for i in range(9))
        require(
            flat(pattern, "") + " the counts of H by intersection size 0 through 8 are " + histogram
            in q["preference_evidence"],
            "Incorrect common support histogram",
        )
        return counts[0] == 0

    consistent(q, {action: works(action) for action in q["options"].values()})


def common_shifts(q):
    def generate(words):
        for types in product((0, 1, 2), repeat=len(words)):
            if 1 in types:
                yield "".join(("", w, "1" * w.count("2"))[t] for w, t in zip(words, types))

    @lru_cache(None)
    def colour(w):
        return sum(w[:i].count("2") * w[i + 1 :].count("2") for i, x in enumerate(w) if x == "1") % 3

    tails = set(generate(["211", "212", "21"]))
    prefixes = ["", q["condition"].split()[-1]]
    require(len(tails) == 19 and "and " + prefixes[1] + "." in q["prefix"], "Shift premise")

    def works(option):
        # Subset DP over the covered tails, discarding redundant subsets at each step.
        shifts = set(generate(option.split("(")[1].split(")")[0].split(",")))
        covers = {
            frozenset(x for x in tails if all(colour(a + d + x) == colour(a + "12") for a in prefixes))
            for d in shifts
        }
        require(set.union(set(), *covers) == tails, "Individual tails " + option)
        reachable = {frozenset()}
        for _ in range(5):
            unions = {s | c for s in reachable for c in covers}
            if tails in unions:
                return True
            reachable = {s for s in unions if not any(s < t for t in unions)}
        return False

    consistent(q, {action: works(action) for action in q["options"].values()})


def common_sum(q):
    V = range(12)
    outcomes = {}
    for label, action in q["options"].items():
        H = set(map(int, re.findall(r"\d+", action)))
        require({(i - j) % 12 for i in H for j in H} == set(V), "Failed difference premise")
        shifts = [{(h + t) % 12 for h in H} for t in V]
        failures = []
        for A in combinations(V, 8):
            reps = [{x for x in A if (r - x) % 12 in A} for r in V]
            witnesses = [next((r for r in V if len(reps[r] & S) < 2), None) for S in shifts]
            if None not in witnesses:
                failures.append({"A": list(A), "failed_targets": witnesses})
        require(q["certificate"]["options"][label]["conflicts"] == failures, "Failed shifts " + action)
        outcomes[action] = not failures
    consistent(q, outcomes)


def center_chains(q):
    """Check the finite sign frame and exponent balances. See the evidence for the path and integral estimates."""
    signs = [t for t in product((-1, 1), repeat=3) if prod(t) == 1]
    require(all(sum(col) == 0 for col in zip(*signs)), "Missing support direction")
    require(
        all(sum(t[i] * t[j] for t in signs) == 4 * (i == j) for i, j in product(range(3), repeat=2)),
        "Invalid support frame",
    )
    # The lower examples in the proof have diameter comparable to
    # h with budget h^3, or a log(1/a) with budget a^2 log(1/a).
    both = "e(x)+e(y)" in q["state"]
    budget_power, budget_log, diameter_log = (3, 0, 0) if both else (2, 1, 1)
    exponent = F(1, budget_power)
    sharp = (exponent, diameter_log - budget_log * exponent)
    plans = {
        "Use tⱼ=j/N and bound the expected cost by O(1/N + N²ε).": (2, 0),
        "Use tⱼ=√(j/N) and bound the expected cost by O((1+log N)/N + Nε).": (1, 1),
        "Use tⱼ=(j/N)^(2/3) and bound the expected cost by O(1/N + Nε).": (1, 0),
    }
    # Balance log(N)^k/N and N^p times the error budget.
    consistent(q, {a: (F(1, 1 + p), F(k * p, 1 + p)) == sharp for a, (p, k) in plans.items()})


def ordered_tuple(values):
    return tuple(sorted(values))


def flat(values, sep=","):
    return sep.join(map(str, values))


def tup(values, sep=","):
    return "(" + flat(values, sep) + ")"


def verify_statistics(q, choices, states, labels):
    """Check the answer and recompute each stated collision count and example."""
    index = int(q["id"].rsplit("-", 1)[1]) - 1
    evidence = q["preference_evidence"]
    lookup = {row[0]: row[1:] for row in states}
    require(len(states) == len(lookup), "Duplicate instance " + q["id"])
    require(len({row[3][index] for row in states}) > 1, "Constant target " + q["id"])
    outcomes = {}
    for i, (choice, label) in enumerate(zip(choices, labels)):
        groups = defaultdict(dict)
        for name, base, extras, targets in states:
            groups[base, extras[i]].setdefault(targets[index], name)
        clashes = [group for group in groups.values() if len(group) > 1]
        claim = f"The {label} record gives {len(groups)} groups, {len(clashes)} with conflicting answers."
        require(claim in evidence and len(groups) < len(states), q["id"] + " disputed statistic " + label)
        if clashes:
            # A valid example need not be the first clash in an enumeration.
            note = evidence.split(claim, 1)[1]
            example = re.match(
                r" For example (.+?) and (.+?) have the same record and give (.+?) respectively\.", note
            )
            require(example is not None, q["id"] + " missing collision")
            x, y, results = example.groups()
            a, b, u = lookup[x]
            c, d, v = lookup[y]
            require(
                (a, b[i]) == (c, d[i]) and u[index] != v[index] and f"{u[index]} and {v[index]}" == results,
                q["id"] + " invalid collision",
            )
        outcomes[choice] = not clashes
    consistent(q, outcomes)


def secant_points(q):
    tables = {
        a: [tuple(map(int, x)) for x in re.findall(r"\[(\d+),(\d+)\]", a)] for a in q["options"].values()
    }
    failed = Counter()
    step = F(1, 4)
    for v in permutations(range(7)):

        @lru_cache(None)
        def points(a, b):
            m = F(sum(v[a:b]) + sum(v[a + 1 : b + 1]), 2 * (b - a))
            pool = {
                i + (m - v[i]) / (v[i + 1] - v[i])
                for i in range(a, b)
                if min(v[i : i + 2]) <= m <= max(v[i : i + 2])
            }
            return [x for x in pool if a < x < b]

        for action, intervals in tables.items():
            candidates = [points(a, b) for a, b in intervals]
            require(
                all(max(y) - min(x) >= step for x, y in zip(candidates, candidates[1:])),
                "Adjacent spacing failed",
            )
            # Keep all possible partial chains, without the greedy reduction.
            if not any(all(b - a >= step for a, b in zip(c, c[1:])) for c in product(*candidates)):
                failed[action] += 1
    for a in tables:
        require(a[4:-1] + f" there are {failed[a]} failures" in q["preference_evidence"], a)
    consistent(q, {a: failed[a] == 0 for a in tables})


def moment_minors(q):
    nodes = (-8, -3, -1, 2, 4, 5, 6, 7, 9)

    def works(action):
        powers = [0, 1] + list(map(int, re.findall(r"\d+", action.split("{")[1])))

        @lru_cache(None)
        def det(X):
            if not X:
                return 1
            return sum(
                (-1) ** i * x ** powers[5 - len(X)] * det(X[:i] + X[i + 1 :]) for i, x in enumerate(X)
            )

        minors = [abs(det(X)) for X in combinations(nodes, 5)]
        require(min(minors) > 0 and str(min(minors)) in q["preference_evidence"], "Moment rank")
        frequencies = Counter()
        for X in combinations(nodes, 6):
            w = [(-1) ** i * det(X[:i] + X[i + 1 :]) for i in range(6)]
            require(all(sum(t * x**p for x, t in zip(X, w)) == 0 for p in powers), "Kernel equation")
            frequencies[sum(x * y < 0 for x, y in zip(w, w[1:]))] += 1
        require(
            json.dumps(sorted(frequencies.items()), separators=(",", ":")) in q["preference_evidence"],
            "Moment sign changes " + action,
        )
        return min(frequencies) >= 4

    consistent(q, {a: works(a) for a in q["options"].values()})


def triangular_probes(q):
    def triangular(x):
        return isqrt(8 * x + 1) ** 2 == 8 * x + 1

    pairs = [
        (a, b)
        for b in range(2025)
        if triangular(b)
        for a in range(b + 1, 2026)
        if triangular(a + b) and triangular(6 * a + b)
    ]
    require(len(pairs) == 66 and sum(a == 8 * b + 1 for a, b in pairs) == 23, "Triangular base cases")

    def works(action):
        t = int(re.search(r"\d+", action)[0])
        require(triangular(t), action)
        exceptions = [(a, b) for a, b in pairs if triangular(a * t + b) and a != 8 * b + 1]
        require(all(not triangular(3 * a + b) for a, b in exceptions), "Missing witness at 3")
        return not exceptions

    consistent(q, {a: works(a) for a in q["options"].values()})


def membership_frequencies(q):
    def rows():
        for m in combinations_with_replacement(range(11), 7):
            s = [sum(comb(x, j) for x in m) for j in range(1, 7)]
            extra = {f"Use S{suffix}.": t for suffix, t in zip("₄₅₆", s[3:])}
            yield tuple(s[:3]), extra, m

    refinement(q, rows())


def last_move(q):
    def moves(w):
        return {
            tuple(sorted(n for n in w[:i] + w[i + 1 :] + (a, b - a - t) if n))
            for i, b in enumerate(w)
            for t in (1, 2)
            for a in range(b - t + 1)
        }

    @lru_cache(None)
    def lost(w):
        return bool(w) and all(not lost(r) for r in moves(w))

    def states():
        k = 2 if q["id"].endswith("two") else 3
        for n in range(2, 7):
            for w in combinations_with_replacement(range(1, 11), n):
                if sum(w) != 21:
                    continue
                base = sum(t * t for t in w), len(moves(w))
                extra = max(w), sum(t % 5 == 0 for t in w), sum(t >= 5 for t in w)
                yield base, extra, lost(tuple(sorted(w + (k,))))

    profiles(q, ["maximum", "divisible", "at least"], states())


def adjoints(q):
    def states():
        for w in combinations_with_replacement(range(7), 6):
            if len(set(w)) < 3:
                continue
            f = (0,) + w
            g = [max(i for i, x in enumerate(f) if x <= j) for j in range(7)]
            jumps = [b - a for a, b in zip(f, f[1:])]
            base = max(jumps), sum((b - a) ** 2 for a, b in zip(g, g[1:]))
            extra = sum(t % 2 for t in jumps), sum(t * t for t in jumps), jumps.count(1)
            left = sum(g[x] - i for i, x in enumerate(f))
            right = sum(i - f[x] for i, x in enumerate(g))
            yield base, extra, left == right if q["id"].endswith("equal") else left < right

    profiles(q, ["odd", "squared", "equal to one"], states())


def coins(q):
    @lru_cache(None)
    def margin(w):
        return max(w[0] - margin(w[1:]), w[-1] - margin(w[:-1])) if w else 0

    def states():
        for two in combinations(range(12), 6):
            w = tuple(1 + (i in two) for i in range(12))
            common = tuple(sorted((sum(w[:3]), sum(w[-3:])))), sum(margin(w[i : i + 10]) for i in range(3))
            extra = margin(w[1:-1]), margin(w[2:-2]), tuple(sorted((sum(w[:2]), sum(w[-2:]))))
            yield common, extra, margin(w) >= 4 if q["id"].endswith("margin") else margin(w) == extra[0]

    profiles(q, ["one coin", "dropping two", "unordered"], states())


def meet_stability(q):
    def tables(prefix):
        j = len(prefix)
        if j == 8:
            yield prefix
            return
        for y in range(1, 8):
            if all(gcd(prefix[i], y) == prefix[gcd(i, j)] for i in range(1, j)):
                yield from tables(prefix + (y,))

    def states():
        for table in tables((None, 1)):
            w = table[1:]
            sq = tuple(table[t] for t in w)
            common = (
                sum(t % i == 0 for i, t in enumerate(w, 1)),
                sum(i % t == 0 for i, t in enumerate(w, 1)),
            )
            extra = len(set(sq)), len(set(w)), sum(t * t for t in Counter(sq).values())
            yield common, extra, (sq == w if q["id"].endswith("one") else sq == tuple(table[t] for t in sq))

    profiles(q, ["image of f²", "image of f.", "fiber"], states())


def two_matchings(q):
    allowed = {tuple(map(int, t)) for t in re.findall(r"\b\d\d\b", q["problem"])}
    S = set(map(int, re.findall(r"\d+", q["prefix"].split("}")[0])))
    require(len(S) == 4 and len(allowed) == 16, "Boundary data")

    def match(V):
        if not V:
            yield ()
            return
        a = min(V)
        for b in sorted(V - {a}):
            for rest in match(V - {a, b}):
                yield ((a, b),) + rest

    def cycle(E):
        reached = {0}
        for _ in range(7):
            reached.update(j for e in E if reached.intersection(e) for j in e)
        return len(reached) == 8

    def cut(E, S):
        return sum((a in S) != (b in S) for a, b in E)

    right = list(match(set(range(8))))
    left = {E: cut(E, S) for E in right if set(E) <= allowed}
    groups = {action: {} for action in q["options"].values()}
    for R in right:
        scores = {L: score for L, score in left.items() if cycle(R + L)}
        require(bool(scores), "Impossible individual completion")
        opt = {L for L, value in scores.items() if value == max(scores.values())}
        for text, mapping in groups.items():
            k = int(re.search(r"\d", text)[0])
            base = tuple(sorted(b - a for a, b in R))
            key = base, tuple(cut(R, range(j, j + k)) for j in range(9 - k))
            mapping.setdefault(key, set(left)).intersection_update(opt)
    consistent(q, {text: all(mapping.values()) for text, mapping in groups.items()})


def prism_extensions(q):
    def near(a, b):
        return (a - b) % 6 in (0, 1, 5)

    def ring(signature, domain):
        return [
            w
            for w in domain
            if all(near(w[i], w[(i + 1) % 6]) == (s == "−") for i, s in enumerate(signature))
        ]

    outer = ring("−+++−−", ((0,) + z for z in product(range(6), repeat=5)))
    inner = ring("+−−−−−", product(range(6), repeat=6))
    bad = []
    for x in outer:
        violations = {tuple(i for i in range(6) if not near(x[i], y[i])) for y in inner}
        if () not in violations:
            bad.append({t[0] for t in violations if len(t) == 1})
    require((len(outer), len(inner), len(bad)) == (100, 600, 44), "Prism counts")

    def works(action):
        tests = set(map(int, re.findall(r"\d", action)))
        return not any(tests <= passed for passed in bad)

    consistent(q, {a: works(a) for a in q["options"].values()})


def polynomial_history(q):
    def grow(degrees, last, length):
        if not length:
            yield (), degrees
            return
        for j in range(3):
            if j != last:
                d = list(degrees)
                d[j] = sum(d) - d[j]
                for tail, result in grow(d, j, length - 1):
                    yield (j,) + tail, result

    def records():
        for tail, d in grow([2, 3, 1], 1, 8):
            w = (0, 1) + tail
            m = max(d)
            extra = {
                f"Split by the number of indices i with equal letters at i and i+{k}.": sum(
                    a == b for a, b in zip(w, w[k:])
                )
                for k in (3, 4)
            }
            extra["Split by whether the letters at positions 8 and 10 agree."] = w[7] == w[9]
            if q["condition"] == "growth-names":
                value = tuple(moves[0] for moves, end in grow(d, w[-1], 1) if 2 * max(end) > 3 * m)
            else:
                value = sum(max(end) >= 4 * m for _, end in grow(d, w[-1], 3))
            yield (m, w[-1]), extra, value

    refinement(q, records())


def sumfree_extensions(q):
    def sums(S):
        return {(x + y) % 23 for x in S for y in S}

    def allowed(S):
        return {x for x in set(range(1, 23)) - S if not sums(S | {x}) & (S | {x})}

    def records():
        for four in combinations(range(1, 23), 4):
            S = set(four)
            A = sums(S)
            if S & A:
                continue
            U = allowed(S)
            if len(U) < 3:
                continue
            D = {(x - y) % 23 for x in S for y in S}
            counts = [len(allowed(S | {u})) for u in U]
            extra = {
                "Split by |(2·U)∩D|.": len({2 * u % 23 for u in U} & D),
                "Split by |(−S)∩U|.": len({-x % 23 for x in S} & U),
                "Split by |A∩D|.": len(A & D),
            }
            yield (len(A), len(D), len(U), sum(counts) // 2), extra, set(counts)

    refinement(q, records())


def rotation_products(q):
    def add(X, Y):
        return {(x + y) % 20 for x in X for y in Y}

    def records():
        for four in combinations(range(1, 20), 4):
            if gcd(20, *four) != 1:
                continue
            S = {0, *four}
            A = add(S, S)
            if len(A) > 10:
                continue
            B = add(S, A)
            D = add(S, {-x for x in S})
            extra = {
                f"Split by the count of nonidentity Y in S with Y{power} in A.": sum(
                    k * i % 20 in A for i in four
                )
                for power, k in (("³", 3), ("⁻¹", -1), ("⁴", 4))
            }
            yield (len(A), len(B), len(D)), extra, {len(add(A, A | {x})) for x in B - A}

    refinement(q, records())


def filtered_images(q):
    def works(action):
        pairs = [tuple(map(int, s)) for s in re.findall(r"\d\d", action)]
        retained = [w for w in permutations(range(6)) if sum(w[i] > w[j] for i, j in pairs) % 2 == 0]
        require(len(retained) == 360, "Unbalanced permutation filter")
        for k in (1, 2, 3):
            ok = True
            for chosen in combinations(range(6), k):
                counts = Counter(tuple(sorted(w[j] for j in chosen)) for w in retained)
                ok &= len(counts) == comb(6, k) and len(set(counts.values())) == 1
            if k < 3:
                require(ok, "Biased one- or two-set images")
        return ok

    consistent(q, {a: works(a) for a in q["options"].values()})


def nested_faces(q):
    def explore(edges, start, targets):
        wave = {i: 1 for i in start}
        visited = set()
        for length in range(len(edges) + 1):
            if wave.keys() & targets:
                return length, sum(wave.get(i, 0) for i in targets)
            visited.update(wave)
            child = Counter()
            for i, j in edges:
                if i in wave and j not in visited:
                    child[j] += wave[i]
                if j in wave and i not in visited:
                    child[i] += wave[j]
            wave = child
        raise ValueError("Disconnected graph")

    def states():
        for w in product(range(3), repeat=6):
            if w[0] or (2 in w and (1 not in w or w.index(2) < w.index(1))):
                continue
            faces = list(combinations(range(4), 3))[:3]
            face = [1, 2, 3]
            for vertex, slot in enumerate(w + (3,), 4):
                for i in range(3):
                    if i != slot:
                        faces.append(face[:i] + [vertex] + face[i + 1 :])
                if slot != 3:
                    face[slot] = vertex
            incident = defaultdict(list)
            for i, face in enumerate(faces):
                for pair in combinations(sorted(face), 2):
                    incident[pair].append(i)
            d = degrees(incident)
            common = max(d.values()), explore(incident.keys(), [0], {10})[1]
            additions = (
                tuple(sorted(w.count(j) for j in range(3))),
                sum(x >= 7 for x in d.values()),
                sum(len(set(w[i : i + 3])) == 3 for i in range(4)),
            )
            steps, routes = explore(incident.values(), range(3), set(range(len(faces) - 3, len(faces))))
            yield common, additions, steps <= 3 if q["id"].endswith("distance") else routes == 3

    profiles(q, ["frequencies", "degree", "windows"], states())


def graph_update(q):
    def update(edges):
        links = [set() for _ in range(7)]
        for i, j in edges:
            links[i].add(j)
            links[j].add(i)
        counts = {e: len(links[e[0]] & links[e[1]]) for e in combinations(range(7), 2)}
        return {e for e in counts if 1 <= counts[e] <= 2}, Counter(counts.values())

    def states():
        for e in connected_graphs():
            if 7 <= len(e) <= 9:
                d = degrees(e)
                common = sum(d[i] * d[j] for i, j in e), sum(d[i] == d[j] for i, j in e)
                t, z = update(e)
                tt = update(t)[0]
                yes = update(tt)[0] == tt if q["id"].endswith("stationary") else len(tt) == len(e)
                yield common, (len(t - set(e)), z[1], z[2]), yes

    profiles(q, ["absent", "exactly one", "exactly two"], states())


def grid_metric(q):
    grid = list(product(range(5), repeat=2))

    def d(x, y):
        return max(abs(a - b) for a, b in zip(x, y))

    intervals = {
        (x, y): {z for z in grid if d(x, z) + d(z, y) == d(x, y)} for x, y in combinations(grid, 2)
    }

    def expand(points):
        return set().union(*(intervals[e] for e in combinations(sorted(points), 2)))

    def states():
        for w in combinations(grid, 4):
            if any(min(c) != 0 or max(c) != 4 for c in zip(*w)):
                continue
            pairs = list(combinations(w, 2))
            base = sum(0 in x or 4 in x for x in w), sum(d(x, y) ** 2 for x, y in pairs)
            extra = (
                max(len(set(c)) for c in zip(*w)),
                max(len(intervals[p]) for p in pairs),
                sum(len(intervals[p].intersection(w)) > 2 for p in pairs),
            )
            first = expand(w)
            if q["id"].endswith("discard"):
                yes = any(expand(rest) == first for rest in combinations(w, 3))
            else:
                yes = len(expand(first)) >= 23
            yield base, extra, yes

    profiles(q, ["projection", "largest", "other"], states())


CHECKS = {
    "abacusfrontier": paper_abacusfrontier,
    "adjoint-defect": adjoints,
    "balanced-steps-meetings": check_walks,
    "bose-parallel-classes": check_triples,
    "boxlines": paper_boxlines,
    "coin-frontier": coins,
    "colourclosure": paper_colourclosure,
    "commonshifts": common_shifts,
    "commonterm": common_term,
    "componentpowers": paper_componentpowers,
    "convolutionfilter": filtered_images,
    "coprime-windows": check_coprime,
    "cosetorder": paper_cosetorder,
    "cyclefragments": two_matchings,
    "cyclic-averages": check_averaging,
    "decoratedsplit": paper_decoratedsplit,
    "divisibility-triple-partitions": check_witnesses,
    "double-cover-bars": check_tilings,
    "edge-update": graph_update,
    "facetransitions": paper_facetransitions,
    "frequencygaps": paper_frequencygaps,
    "intersection-frequency-distribution": membership_frequencies,
    "laminationpair": joint_segments,
    "last-move": last_move,
    "lineoccupancy": paper_lineoccupancy,
    "linkcycles": paper_linkcycles,
    "maximizingpairs": paper_maximizingpairs,
    "meet-iteration": meet_stability,
    "metric-expansion": grid_metric,
    "moment-sign-variation": moment_minors,
    "movingcenters": center_chains,
    "multipartiteprefix": paper_multipartiteprefix,
    "nested-faces": nested_faces,
    "oppositesplits": opposite_splits,
    "orbit-characteristic": graph_data,
    "ordered-mean-values": secant_points,
    "orders-in-centralizers": check_commuting,
    "partial-divisor-partition": check_divisor_graph,
    "polynomial-slot-growth": polynomial_history,
    "prescribed-rook-colors": check_boards,
    "prime-incidence-deletions": check_divisors,
    "rotation-extension": rotation_products,
    "separated-sums-extension": check_extensions,
    "sharpconditioning": paper_sharpconditioning,
    "shuffleprofile": paper_shuffleprofile,
    "simultaneous-sum-representations": common_sum,
    "slicediscovery": paper_slicediscovery,
    "spokeextensions": prism_extensions,
    "square-remainder-window": check_squares,
    "starbundles": paper_starbundles,
    "sumfree-branching": sumfree_extensions,
    "sumset-midpoint-witnesses": check_midpoints,
    "swaprounds": paper_swaprounds,
    "tensor-support": tensor_spectra,
    "translated-four-sums": check_translates,
    "triangular-map-extension": triangular_probes,
    "twistedmasks": twisted_masks,
    "two-index-disjoint-covers": check_covers,
    "weighted-pile-exchanges": check_exchanges,
    "wordmoments": paper_wordmoments,
}


def verify(items):
    checked = set()
    counts = Counter()
    for q in items:
        check = CHECKS.get(q.get("family"))
        if check:
            check(q)
            checked.add(q["id"])
            counts[q["source"]] += 1
    require(bool(checked), "No matching third-edition checks")
    print("Exact mathematical checks:", len(checked), dict(counts))
    return checked
