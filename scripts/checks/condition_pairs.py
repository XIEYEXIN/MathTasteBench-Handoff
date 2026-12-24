"""Verify the changed-condition pairs against their mathematical criteria.

The checks reproduce the finite steps of the arguments in preference_evidence.
Analytic reductions (for example, interlacing or convexity) are documented there.
Only the last comparison uses the stored answer. All arithmetic is exact.
"""
import ast
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, factorial, prod
import re

from audit_studies import require
from checks.challenge_certificates import consistent, refinement


def ints(text):
    return tuple(map(int, re.findall(r"-?[0-9]+", text)))


def powerset(seq):
    for n in range(len(seq)+1):
        yield from combinations(seq, n)


def eliminate(rows):
    """Row elimination over the rationals. Return the normalized pivot rows."""
    pivots = {}
    for data in rows:
        row = list(map(F, data))
        for i in range(len(row)):
            if not row[i]:
                continue
            if i not in pivots:
                pivots[i] = [x/row[i] for x in row]
                break
            row = [x-row[i]*y for x, y in zip(row, pivots[i])]
    return pivots


def airports(q):
    """Translation-invariant primal fares or a dual bound on mean route cost."""
    def canonical(s):
        return min(tuple(sorted((x-j) % 5 for x in s)) for j in range(5))

    def edge(s, i):
        return tuple(sorted((x-i) % 5 for x in s if x != i))

    def route(order):
        labels = tuple(map(int, order))
        return Counter(edge(labels[:i], j) for i, j in enumerate(labels))

    types = sorted(powerset(range(1, 5)))
    vertices = sorted(set(canonical(s) for s in powerset(range(5))))
    incident = [Counter(edge(v, i) for i in range(5)) for v in vertices]
    base = set(re.findall(r"\b[0-4]{5}\b", q["prefix"]))
    require(len(base) == 10, q["id"])
    outcomes = {}
    for label, action in q["options"].items():
        note = q["preference_evidence"][label]
        orders = base | {action.split()[1]}
        vector = list(map(F, ast.literal_eval(re.search(r"\[.*?\]", note)[0])))
        if "Set the 16 fares" in note:
            require(len(vector) == 16 and min(vector) >= 0, action)
            cost = lambda r: sum(r[e]*f for e, f in zip(types, vector))
            require(max(map(cost, incident)) <= 1 < min(cost(route(o)) for o in orders), action)
            outcomes[action] = False
        else:
            mix = ast.literal_eval(re.search(r"\{.*?\}", note)[0])
            weights = {k: F(v) for k, v in mix.items()}
            require(weights.keys() <= orders and len(vector) == 8 and
                    min(vector + list(weights.values())) >= 0 and sum(vector) == sum(weights.values()) == 1, action)
            for e in types:
                expected = sum(route(k)[e]*w for k, w in weights.items())
                require(expected <= sum(r[e]*w for r, w in zip(incident, vector)), action)
            outcomes[action] = True
    consistent(q, outcomes)


def rainbow(q):
    def cycles(p):
        remaining = set(range(6))
        result = []
        while remaining:
            i = min(remaining)
            n = 0
            while i in remaining:
                remaining.remove(i)
                n += 1
                i = p[i]
            result.append(n)
        return sorted(result)

    known = [tuple(map(int, s)) for s in re.findall(r"[0-5]{6}", q["prefix"])]
    shape = ints(q["prefix"].split("cycle lengths ")[1])
    hidden = [p for p in permutations(range(6)) if p not in known and cycles(p) == sorted(shape)]
    outcomes = {}
    for action in q["options"].values():
        x, y = ints(action)
        free = set(range(6)) - {x}
        cells = set()
        for rows in permutations(free):
            used = {y} | {p[i] for p, i in zip(known[1:], rows)}
            if len(used) == 5:
                cells.add((rows[-1], 15-sum(used)))
        outcomes[action] = all(any(p[i] == j for i, j in cells) for p in hidden)
    consistent(q, outcomes)


@lru_cache(None)
def alternant(word):
    # F is denoted by 0. Determinants with distinct sorted column sets are independent.
    if not word:
        return {tuple((i, 0) for i in range(8)): 1}
    result = Counter()
    r = int(word[-1])
    for powers, coeff in alternant(word[:-1]).items():
        for i, (a, b) in enumerate(powers):
            if a < r or (r == 0 and not b):
                continue
            term = list(powers)
            term[i] = (a-r, b+1) if r else (a+1, b-1)
            if len(set(term)) == len(term):
                sign = (-1)**sum(u > v for u, v in combinations(term, 2))
                result[tuple(sorted(term))] += sign*coeff*(factorial(a)//factorial(a-r) if r else b)
    return {m: c for m, c in result.items() if c}


def starter(q):
    before = re.findall(r"\b[1-7]{4}\b", q["prefix"])

    def rank(words):
        columns = [alternant(w) for w in words]
        return len(eliminate([col.get(t, 0) for col in columns] for t in set().union(*columns)))

    def test(action):
        words = before + [str(ints(action)[0])]
        require(len(words) == rank(words) == 3, action)
        images = [w + "0" for w in words]
        return rank(images) == 2 and all(rank(pair) == 2 for pair in combinations(images, 2))
    consistent(q, {a: test(a) for a in q["options"].values()})


def survival(q):
    other = ints(re.search(r"100r=\((.*?)\)", q["prefix"])[1])
    unit = 10**6
    threshold = 193*unit//200
    outcomes = {}
    for k, a in q["options"].items():
        schedule = ints(a)[1:]

        def step(v):
            return [unit*(1-(1-F(s*r**3, 100**4)*F(v[(i+1) % 7], unit)**3)**3)
                    for i, (s, r) in enumerate(zip(schedule, other))]

        v = list(ast.literal_eval(re.search(r"\[.*?\]", q["preference_evidence"][k])[0]))
        require(len(other) == len(schedule) == len(v) == 7, a)
        if min(v) >= threshold:
            require(max(v) <= unit and all(x >= y for x, y in zip(step(v), v)), a)
            outcomes[a] = True
        else:
            bounds = [unit]*7
            for _ in range(100):
                bounds = [-(-x//1) for x in step(bounds)]
                if min(bounds) < threshold:
                    break
            require(min(bounds) < threshold, a)
            outcomes[a] = False
    consistent(q, outcomes)


def progression(q):
    initial = frozenset(range(1, 23)) - {2, 17}
    lines = [frozenset(range(i, i+4*d, d)) for d in range(1, 8) for i in range(1, 23-3*d)]
    depth = "two branching decisions" in q["prefix"]

    @lru_cache(None)
    def optimum(rest, first=None):
        if not rest:
            return 0
        choices = {i: [line for line in lines if i in line and line <= rest] for i in sorted(rest)}
        m = min(choices, key=lambda i: len(choices[i]))
        if not choices[m]:
            return 0
        if len(choices[m]) == 1:
            return optimum(rest - choices[m][0])
        return 1 + min((max if depth else sum)(optimum(rest-line) for line in choices[i])
                       for i in ([first] if first else choices))

    consistent(q, {a: optimum(initial, ints(a)[0]) <= (2 if depth else 5) for a in q["options"].values()})


def moment(q):
    # For moment k, sum dyadic masses times m^(k-1), m comparable to n² log^(s+t).
    k = ints(q["problem"].split("E[τ^")[-1])[0]
    d, loss = ints(q["problem"].split("D_n=")[1].split(".")[0].replace("−", "-"))
    require(d == 1-2*k and k in (2, 3), q["id"])
    consistent(q, {a: loss + k*s + (k-1)*t < -1 for a in q["options"].values() for s, t in [ints(a)]})


def rungs(q):
    chords = [ints(s) for s in re.findall(r"\(\d+, \d+\)", q["prefix"])]
    require(len(chords) == 5, q["id"])

    def positive(a):
        # Sylvester test by positive Schur pivots without division.
        while a:
            if a[0][0] <= 0:
                return False
            a = [[a[0][0]*x - row[0]*y for x, y in zip(row[1:], a[0][1:])] for row in a[1:]]
        return True

    def test(action):
        # Operator norm is convex on each segment. Check all endpoints, both signs.
        for skip, sign in product(range(6), (-5, 5)):
            a = [[13*(i == j) + sign*((i-j) % 10 in (1, 9)) for j in range(10)] for i in range(10)]
            for k, (i, j) in enumerate(chords, 1):
                if k != skip:
                    a[i][j] = a[j][i] = -sign if k in ints(action) else sign
            if not positive(a):
                return False
        return True
    consistent(q, {a: test(a) for a in q["options"].values()})


@lru_cache(None)
def primes(mask):
    cubes = []
    for fixed in range(16):
        for pattern in range(16):
            if pattern & ~fixed:
                continue
            sub = sum(1 << i for i in range(16) if i & fixed == pattern)
            if sub & mask == sub:
                cubes.append(sub)
    return [s for s in cubes if not any(s != t and s & t == s for t in cubes)]


def slices(q):
    n, k, target = ints(q["problem"].split("exactly ")[1])[:2] + ints(q["problem"].split("at least ")[1])
    choices = [sum(1 << i for i in idx) for idx in combinations(range(16), n)]
    choices = [b for b in choices if len(primes(b)) == k]

    def glued(a, b):
        return (len(primes(a & b)) + sum(bool(p & ~b) for p in primes(a))
                + sum(bool(p & ~a) for p in primes(b)))

    outcomes = {}
    for action in q["options"].values():
        a = sum(1 << i for i in ints(action))
        require(len(primes(a)) == 7, action)
        outcomes[action] = max(glued(a, b) for b in choices) >= target
    consistent(q, outcomes)


def multiply(p, a, b):
    """Low degree first. Multiply by a + bx."""
    return [a*x + b*y for x, y in zip(p + [0], [0] + p)]


def ehrhart(q):
    start = ints(re.search(r"h=\(([0-9,]+)\)", q["prefix"])[1])

    def brackets(h, centers):
        # Compute 9! P(-1+y) = y Q(-y²).
        p = [0]*10
        for i, coeff in enumerate(h+h[-2::-1]):
            term = [coeff]
            for j in range(-i, 9-i):
                term = multiply(term, j, 1)
            p = [a+b for a, b in zip(p, term)]
        poly = [a*(-1)**i for i, a in enumerate(p[1::2])]
        require(not any(p[::2]) and poly[-1] > 0, q["id"])
        value = lambda t: sum(c*t**i*1000**(4-i) for i, c in enumerate(poly))
        require(len(centers) == 4 and centers[0] > 1 and all(value(r-1)*value(r+1) < 0 for r in centers)
                and all(b-a > 2 for a, b in zip(centers, centers[1:])), q["id"])
        return centers

    outcomes = {}
    for k, action in q["options"].items():
        x, y = [ints(s) for s in re.findall(r"root centers \((.*?)\)", q["preference_evidence"][k])]
        a, b = brackets(start, x), brackets(ints(action), y)
        # A common interlacer exists iff all three corresponding gaps overlap.
        gaps = [min(a[i+1], b[i+1])-max(a[i], b[i]) for i in range(3)]
        require(min(map(abs, gaps)) > 2, action)
        outcomes[action] = min(gaps) > 0
    consistent(q, outcomes)


def egyptian(q):
    m, length, limit = ints(q["problem"].split("modulo ")[1])

    def test(action):
        sets = {frozenset(ints(action))}
        for _ in range(length-4):
            nxt = set()
            for terms in sets:
                for d in terms:
                    for r in range(1, d):
                        s, rem = divmod(d*d, r)
                        if not rem and d+s <= limit and not terms & {d+r, d+s}:
                            nxt.add(terms - {d} | {d+r, d+s})
            sets = nxt
        return len({sum(row) % m for row in sets}) == m
    consistent(q, {a: test(a) for a in q["options"].values()})


def renewal(q):
    lo, hi = map(F, re.search(r"\[([0-9/]+), ([0-9/]+)\]", q["prefix"]).groups())

    def loss(action):
        # The common tail cancels. Integrate each product on its simplex.
        total, poly = [F(0)]*11, [1]
        for i, p in enumerate(ints(action)[:5], 1):
            poly = multiply(poly, 20-p, 2*p)
            for j, c in enumerate(poly):
                total[i+j] += F(c, factorial(i+j)*20**i)
        return total

    def lower(p, r):
        delta = [x-y for x, y in zip(p, r)]
        power = [sum(delta[j]*comb(j, k)*lo**(j-k)*(hi-lo)**k for j in range(k, 11)) for k in range(11)]
        bernstein = [sum(power[k]*F(comb(i, k), comb(10, k)) for k in range(i+1)) for i in range(11)]
        return max(bernstein) < 0

    values = {a: loss(a) for a in q["options"].values()}
    consistent(q, {a: all(lower(p, v) for b, v in values.items() if b != a) for a, p in values.items()})


def directions(q):
    t = ints(re.search(r"=\(([\d,]+)\)", q["prefix"])[1])
    outcomes = {}
    for a in q["options"].values():
        rows = []
        for pair in re.findall(r"\b[0-5]{2}\b", a):
            x, y = [t[int(i)] for i in pair]
            rows.append([x**i*y**j - x**j*y**i for i, j in combinations(range(4), 2)])
        outcomes[a] = len(eliminate(rows)) == 6
    consistent(q, outcomes)


def projections(q):
    width, height = map(int, re.findall(r"0 to (\d+)", q["problem"]))

    def test(a):
        # All zero line sums force divisibility by the product of the directional
        # binomials. Here the quotient is linear in one variable at most.
        poly = {(0, 0): 1}
        for s, t in [(1, 0), (0, 1)] + list(map(ints, re.findall(r"\(.+?\)", a))):
            nxt = Counter()
            for (i, j), v in poly.items():
                nxt[i+s, j+max(t, 0)] += v
                nxt[i, j+max(-t, 0)] -= v
            poly = {k: v for k, v in nxt.items() if v}
        u = width-max(i for i, j in poly)
        v = height-max(j for i, j in poly)
        require((u, v) in ((0, 1), (1, 0)), a)
        # By reflection symmetry and convexity the minimum occurs for 1 or 1±Z.
        norms = []
        for sign in (0, 1, -1):
            total = Counter(poly)
            for (i, j), c in poly.items():
                total[i+u, j+v] += sign*c
            norms.append(sum(abs(x) for x in total.values())//2)
        return min(norms) > 24
    consistent(q, {a: test(a) for a in q["options"].values()})


def triples(q):
    for word in combinations_with_replacement(range(1, 8), 6):
        if len(set(word)) != 4:
            continue
        sums, gaps = [0]*8, [0]*5
        for x, y in combinations(word, 2):
            sums[(x+y) % 8] += 1
            gaps[min(y-x, 8+x-y)] += 1
        common = abs(sum(word)-24), tuple(sorted(sums)), tuple(sorted(gaps))
        covered = {i for hit in combinations(range(6), 3) if not sum(word[j] for j in hit) % 8 for i in hit}
        yield common, {"Keep ∑ᵢ(aᵢ−4)².": sum((x-4)**2 for x in word),
                       "Keep ∑ᵢ min(aᵢ,8−aᵢ).": sum(min(x, 8-x) for x in word),
                       "Keep max aᵢ−min aᵢ.": word[-1]-word[0]}, (
            len(covered) == 6 if "every position" in q["local_goal"] else bool(covered))


@lru_cache(None)
def binomial_rows(action):
    checks = set(ints(action)) | set(range(8)) | {13, 14}
    states = {()}
    for k in range(15):
        weights = [comb(k, i) for i in range(k+1)]
        following = set()
        for row in states:
            need = 2**k - sum(weights[i] for i in row)
            following.update(tuple(sorted(row+(x,))) for x in range(k+1) if k not in checks or weights[x] == need)
        states = following
    return states


def binomial(q):
    def goal(row):
        if "more than twice" in q["local_goal"]:
            return max(Counter(row).values()) <= 2
        return set(range(8)) <= set(row)
    consistent(q, {a: all(map(goal, binomial_rows(a))) for a in q["options"].values()})


def strict_gap(q):
    def legal(row):
        return all(row[i]+row[i+5] > row[i+2]+row[i+3] for i in range(len(row)-5))
    for p in product(range(3), repeat=8):
        if 0 in p and 2 in p and legal(p):
            a, b, c, d, e = p[-5:]
            count = sum(legal(p[-5:]+r) for r in product(range(3), repeat=3))
            yield (tuple(sorted([b-a, c-b, d-c, e-d])),
                   {"Record b+c+d.": b+c+d, "Record d+e.": d+e, "Record b+d.": b+d},
                   count == 1 if "exactly" in q["local_goal"] else count > 0)


def pairing(q):
    def match(v):
        if not v:
            yield set()
        else:
            for i in sorted(v - {min(v)}):
                for m in match(v - {min(v), i}):
                    yield m | {(min(v), i)}

    def connected(edges):
        reached = {0}
        while True:
            nxt = reached | {u for e in edges if reached.intersection(e) for u in e}
            if reached == nxt:
                return all(reached.issuperset(e) for e in edges)
            reached = nxt

    vertices = set(range(8))
    all_edges = set(combinations(range(8), 2))
    matchings = list(match(vertices - {0, 2}))
    for missing in combinations(sorted(all_edges - {(0, 2)}), 5):
        deg = Counter(v for edge in missing for v in edge)
        # Prefix has degrees 7-d_i + [i=0 or i=2] and odd endpoints 0,1.
        if any((7-deg[i]+(i in (0, 2))) % 2 != (i in (0, 1)) for i in vertices):
            continue
        edges = set(missing)
        if not connected(all_edges-edges):
            continue
        common = deg[0]+deg[1]-((0, 1) in edges), deg[0]*deg[2]
        choices = [m for m in matchings if connected(edges | m)]
        value = len(choices) == len(matchings) if "every perfect" in q["local_goal"] else any(
            edges & m for m in choices)
        yield common, {"Count the nonisolated vertices of F.": len(deg),
                       "Count common neighbors of 0 and 1 in F.":
                           sum((0, i) in edges and (1, i) in edges for i in range(2, 8)),
                       "Record whether 01 is in F.": (0, 1) in edges}, value


def paths(q):
    for removed in combinations(sorted(set(product(range(5), repeat=2)) - {(0, 0), (2, 0), (4, 4), (4, 2)}), 2):
        def totals(block):
            def count(start, end):
                dp = Counter()
                for x, y in product(range(start, 5), range(end+1)):
                    if (x, y) not in block:
                        dp[x, y] = int((x, y) == (start, 0)) + dp[x-1, y] + dp[x, y-1]
                return dp[4, end]
            return count(0, 4), count(2, 2), count(0, 2), count(2, 4)

        a, b, c, d = totals(removed)
        if not a*b:
            continue
        n = a*b-c*d
        u, v, w, z = totals(removed + ((2, 2),))
        yield ((a+b, sum(x > y for x, y in removed)),
               {"Record min(c,d).": min(c, d), "Record max(c,d).": max(c, d), "Record c+d.": c+d},
               bool(n % 2) if "odd" in q["local_goal"] else n > u*v-w*z)


def nilpotent(q):
    def partitions(n, m=1):
        if not n:
            yield ()
        for k in range(m, n+1):
            for tail in partitions(n-k, k):
                yield (k,)+tail

    parts = list(partitions(16))
    exponent = 3 if "cube" in q["local_goal"] else 4
    fibers = Counter(tuple(sorted(len(range(j, size, exponent)) for size in p
                                  for j in range(min(exponent, size)))) for p in parts)
    for p in parts:
        common = len(p), sum(min(i, j) for i in p for j in p)
        yield common, {"Also record the number of Jordan blocks of size at least five.": sum(i >= 5 for i in p),
                       "Also record the dimension of ker T⁴.": sum(min(4, i) for i in p),
                       "Also record the number of Jordan blocks of size exactly four.": p.count(4)}, (
            fibers[p] == 1 if exponent == 3 else fibers[p] > 0)


def cyclotomic(q):
    def divide(p, d):
        r = list(p)
        quot = [0]*(len(r)-len(d)+1)
        for i in reversed(range(len(quot))):
            quot[i] = r[i+len(d)-1]
            for j, c in enumerate(d):
                r[i+j] -= quot[i]*c
        return quot, tuple(r[:len(d)-1])

    @lru_cache(None)
    def phi(n):
        p = [-1]+[0]*(n-1)+[1]
        for k in range(1, n):
            if n % k == 0:
                p, rem = divide(p, phi(k))
                require(not any(rem), q["id"])
        return p

    def test(action):
        first = {"Use 1+X⁴.": (0, 4), "Use X²+X⁴.": (2, 4), "Use X²+X³.": (2, 3)}[action]
        # A monic polynomial fixes the low coefficients once all higher ones are chosen.
        for high in product((0, 1), repeat=9):
            delta = [-(j % 2) for j in range(12)] + [x-(j % 2) for j, x in enumerate(high, 12)]
            low = [-x for x in divide(delta, phi(42))[1]]
            if any(x not in (0, 1) for x in low) or tuple(i for i in range(5) if low[i]) != first:
                continue
            p = low + list(high)
            if "balance" in q["local_goal"]:
                if abs(sum(p[::2])-sum(p[1::2])) <= 1:
                    return True
            else:
                r = multiply(p, 1, -1)
                r[0] -= 1
                if not any(divide(r, phi(14))[1]):
                    return True
        return False
    consistent(q, {a: test(a) for a in q["options"].values()})


def windows(q):
    for positions in combinations(range(14), 5):
        word = [int(i in positions) for i in range(14)]*2
        profile = lambda n: tuple(sorted(sum(word[i:i+n]) for i in range(14)))
        starts = [i for i in range(14) if sum(word[i:i+3]) == sum(word[i+3:i+6])]
        common = sum(word[i]*word[i+1] for i in range(14)), profile(4)
        value = (any(6 <= b-a <= 8 for a, b in combinations(starts, 2))
                 if "disjoint" in q["local_goal"] else len(starts) >= 2)
        yield common, {"Keep the multiset of length-seven window sums.": profile(7),
                       "Keep the multiset of length-five window sums.": profile(5),
                       "Keep the number of indices i with aᵢ=aᵢ₊₄=1.": sum(word[i]*word[i+4] for i in range(14))}, value


def grouped(generator):
    return lambda q: refinement(q, generator(q))


def arc_switch(q):
    gates = list(map(ints, re.findall(r"\(\d+,\d+\)", q["problem"])))
    require(len(gates) == 8, q["id"])
    scores = {}
    for action in q["options"].values():
        if "consecutive" in action:
            pairs = [(i, i+1) for i in range(0, 8, 2)]
        elif "opposite" in action:
            pairs = [(i, i+4) for i in range(4)]
        else:
            pairs = [(i, 7-i) for i in range(4)]
        mat = []
        for choice in product(*gates):
            losses = [(choice[i]+choice[j])//2 for i, j in pairs]
            row = []
            for reserved in range(4):
                n = 7  # independent half-losses 1, 2, 4
                for x in sorted(losses[:reserved]+losses[reserved+1:]):
                    if x > n+1:
                        break
                    n += x
                row.append(n)
            mat.append(row)
        scores[action] = (max(map(min, mat)) if "before learning" in q["prefix"]
                          else min(map(max, zip(*mat))))
    consistent(q, {a: n == max(scores.values()) for a, n in scores.items()})


def dfs(q):
    adj = [set(map(int, s)) for s in re.findall(r"\b[0-6]{2,3}\b", q["problem"])]
    require(len(adj) == 7, q["id"])
    covers = []
    for tail in permutations(range(1, 7)):
        p = (0,)+tail
        for k in range(1, 7):
            if (p[k] != 3 if "initial vertices" in q["problem"] else k != 4):
                continue
            arcs = [(p[i], p[i+1]) for i in range(6) if i != k-1]
            if all(j in adj[i] for i, j in arcs):
                covers.append(set(arcs))

    def search(action, stack, seen, removed):
        if not stack:
            return any(not edges & removed for edges in covers)
        i = stack[-1]
        options = adj[i] - seen
        if not options:
            return search(action, stack[:-1], seen, removed)

        def priority(j):
            if "common" in action:
                return len(adj[j] & adj[i])
            return (-1 if "maximum" in action else 1)*len(adj[j])
        best = min(map(priority, options))
        return all(search(action, stack+[j], seen | {j}, removed | {(j, k) for k in stack})
                   for j in options if priority(j) == best)
    consistent(q, {a: search(a, [0], {0}, set()) for a in q["options"].values()})


def energy(q):
    b = [F(x, 8) for x in (1, 3, 3, 1)]
    c = [F(x, 3) for x in range(4)]
    ids = range(4)

    def matrix(a):
        return [[b[i]*a[4*i+j] + b[j]*a[4*j+i] - b[i]*b[j] for j in ids] for i in ids]

    def constraints(a, action):
        # M positive semidefinite forces the two zero quadratic forms to be null vectors.
        m = matrix(a)
        for i in ids:
            yield a[12+i]-b[i]
            yield sum(a[4*i:4*i+4])-c[i]
            yield sum(a[4*i+j]*c[j] for j in ids)-c[i]**2/2
            yield sum(m[i])
            yield sum(m[i][j]*c[j] for j in ids)
        yield a[9]-a[8] if "a₃₁=a₃₂" in q["prefix"] else a[9]
        yield a[4] if "a₂₁=0" in action else (a[5]-a[10] if "a₂₂=a₃₃" in action else a[9]-a[11])

    def works(action):
        zeros = list(constraints([0]*16, action))
        cols = [constraints([int(i == j) for i in range(16)], action) for j in range(16)]
        rows = eliminate([x-z for x in row]+[-z] for row, z in zip(zip(*cols), zeros))
        require(set(rows) == set(range(16)), action)
        x = [0]*16
        for i in range(15, -1, -1):
            x[i] = rows[i][-1]-sum(a*b for a, b in zip(rows[i], x))
        require(not any(constraints(x, action)), action)
        m = matrix(x)
        # e1 and e4 span a complement to the null vectors.
        return m[3][3] > 0 and m[0][0]*m[3][3] >= m[0][3]**2
    consistent(q, {a: works(a) for a in q["options"].values()})


def fan(q):
    original = tuple(map(ints, re.findall(r"\(\d+,\d+\)", q["problem"])))
    require(len(original) == 9, q["id"])

    def moves(state, i):
        a, b = original[i]
        targets = sorted((j for j, (x, _) in enumerate(original) if x > b), key=lambda j: state[j][0])
        yield state, 0
        for chosen in powerset(targets):
            if not chosen:
                continue
            x, y = zip(*(state[j] for j in chosen))
            if x[0] <= b or tuple(sorted(y)) != y:
                continue
            new = list(state)
            new[i] = a, x[-1]
            for j, u, v in zip(chosen, (b,)+x, y):
                new[j] = u, v
            yield tuple(new), len(chosen)

    histories = {(original, 0)}
    for i in range(8, 1, -1):
        histories = {(z, used+r) for s, used in histories for z, r in moves(s, i)}
    for s, used in histories:
        rest = s[2:]
        left = tuple(sorted(x for x, y in rest))
        common = used, sum(x > 2 for x in left), sum(x > 5 for x in left)
        nest = tuple(sum((a-x)*(b-y) < 0 for x, y in rest) for a, b in rest)
        cross = tuple(sum(a < x < b < y or x < a < y < b for x, y in rest) for a, b in rest)
        more = Counter(r+t for z, r in moves(s, 1) for _, t in moves(z, 0))
        verdict = (sum((-1)**j*n for j, n in more.items()) if "signed sum" in q["local_goal"]
                   else more[max(more)] % 2)
        yield common, {"Keep each label's number of nesting partners.": nest,
                       "Keep each label's number of crossing partners.": cross,
                       "Keep the unlabelled set of left endpoints and the total numbers of nesting and crossing pairs.":
                           (left, sum(nest), sum(cross))}, verdict


def quotients(q):
    original = tuple(map(frozenset, "123 126 135 145 146 234 245 256 346 356".split()))
    extra = tuple(map(frozenset, "134 235 236 237 567".split()))
    final = frozenset("1247")

    def features(before, t):
        gaps = {s-t for s in before}
        single = frozenset().union(*(g for g in gaps if len(g) == 1))
        return sum(not (g & single) for g in gaps), single

    def legal(before, t):
        return not features(before, t)[0]

    reachable = {frozenset()}
    for x in sorted(powerset(original), key=len):
        prior = frozenset(x)
        if not any(prior-{t} in reachable and legal(prior-{t}, t) for t in x):
            continue
        reachable.add(prior)
        counts, singles = zip(*(features(prior, t) for t in extra))
        now = tuple(i for i, n in enumerate(counts) if not n)
        if not now:
            continue
        dp = {frozenset(): 1}
        for k in range(1, 5):
            for subset in combinations(extra, k):
                s = frozenset(subset)
                dp[s] = sum(dp[s-{t}] for t in s if legal((prior | s)-{t}, t))
        ways = {s: n if legal(prior | s, final) else 0 for s, n in dp.items()}
        choices = [s for s in dp if len(s) == 4]
        value = (max(ways[s] for s in choices) if "maximum" in q["prefix"]
                 else sum(bool(ways[s]) and all(ways[s-{t}] for t in s) for s in choices))
        yield (len(x), now), {
            "For every candidate keep the number of distinct gaps not meeting its current singleton set.": counts,
            "For every candidate keep the number of old supports that intersect it.":
                tuple(sum(bool(t & u) for u in prior) for t in extra),
            "For each currently legal candidate keep the identities of its singleton elements.":
                tuple(singles[i] for i in now)}, value


def equalizer(q):
    arcs = [tuple(map(int, s)) for s in re.findall(r"\b[0-9]{2}\b", q["prefix"])]
    required = {i for i, j in arcs} - set(ints(q["prefix"].split("except ")[1]))

    def works(a):
        parts = [frozenset(map(int, s)) for s in re.findall(r"\b\d\d\b", a)]
        for subset in powerset(parts):
            x = set().union(*subset)
            while True:
                y = x - {j for i, j in arcs if i not in x} - (required - {i for i, j in arcs if j in x})
                if x == y:
                    break
                x = y
            if any(len(x & part) == 1 for part in parts):
                return False
        return True
    consistent(q, {a: works(a) for a in q["options"].values()})


@lru_cache(None)
def logarithm(x):
    """Bounds for log2(x), x >= 1, from the positive atanh series."""
    def bounds(u):
        t = (u-1)/(u+1)
        v = 2*sum(t**k/k for k in range(1, 40, 2))
        return v, v + 2*t**41/(41*(1-t*t))
    shift = 0
    while x > 2:
        x /= 2
        shift += 1
    require(1 <= x <= 2, "Expected a scaled probability in [1,2]")
    a, b = bounds(x)
    c, d = bounds(F(2))
    return shift+a/d, shift+b/c


def references(q):
    def dot(a, b):
        return sum(x*y for x, y in zip(a, b))

    def vertices(grid):
        # With z=1-x-y each boundary has the form ax+by=c.
        edges = [(1, 0, F(1, 9)), (-1, 0, F(-4, 5)), (0, 1, F(1, 18)),
                 (0, -1, F(-2, 3)), (-1, -1, F(-11, 12)), (1, 1, F(3, 10))]
        points = set()
        for coord in grid:
            planes = edges[:]
            for other in grid - {coord}:
                i, j, k = (a-b for a, b in zip(coord, other))
                planes.append((i-k, j-k, -k))
            for (a, b, c), (d, e, f) in combinations(planes, 2):
                det = a*e-b*d
                if not det:
                    continue
                x, y = F(c*e-b*f, det), F(a*f-c*d, det)
                if all(i*x+j*y >= k for i, j, k in planes):
                    points.add((x, y, 1-x-y))
        require(len(points) == 12, q["id"])
        return points

    def losses(a):
        grid = set(permutations((4, 0, 0))) | {tuple(p.bit_length()-1 for p in ints(a)[:3])}
        line = (1, -1, 0) if "m₁=m₂" in q["local_goal"] else (3, 2, -4)
        points = []
        for p in vertices(grid):
            offset = max(dot(p, v) for v in grid)
            loss = [sum(x*logarithm(18*x)[i] for x in p)-offset for i in (0, 1)]
            points.append((dot(p, line), loss))
        # Convexity on each cell reduces to these vertices. One mean
        # constraint in addition to normalization needs at most two atoms.
        values = [loss for h, loss in points if not h]
        for (x, left), (y, right) in combinations(points, 2):
            if x*y < 0:
                values.append([(y*u-x*v)/(y-x) for u, v in zip(left, right)])
        return tuple(map(max, zip(*values)))

    worst = {a: losses(a) for a in q["options"].values()}
    consistent(q, {a: all(hi < low for b, (low, _) in worst.items() if b != a) for a, (_, hi) in worst.items()})


def samples(q):
    def probes(s):
        return [(x, int(r)) for x, r in re.findall(r"\(([abc]),(\d)\)", s)]

    def safe(a):
        rows = [(i, 0) for i in "abc"] + probes(q["local_goal"]) + probes(a)
        require(len(rows) == 7, a)
        # Normalize a=1. First collect powers of b,c in the determinant.
        det = Counter()
        for perm in permutations((0, 2, 3, 4, 5, 6, 7)):
            if any(j < r for j, (_, r) in zip(perm, rows)):
                continue
            inv = sum(x > y for x, y in combinations(perm, 2))
            factor = prod(factorial(j)//factorial(j-r) for j, (_, r) in zip(perm, rows))
            key = tuple(sum(j-r for j, (i, r) in zip(perm, rows) if i == name) for name in "bc")
            det[key] += (-1)**inv*factor
        # Substitute b=1+x, c=b+y. Equal nonzero signs certify all x,y>0.
        poly = Counter()
        for (r, s), coeff in det.items():
            for j in range(s+1):
                for i in range(r+s-j+1):
                    poly[i, j] += coeff*comb(s, j)*comb(r+s-j, i)
        low, high = min(poly.values()), max(poly.values())
        if (low >= 0 and high > 0) or (low < 0 and high <= 0):
            return True
        values = [sum(c*x**i*y**j for (i, j), c in poly.items()) for x, y in product(range(1, 10), repeat=2)]
        require(min(values) <= 0 <= max(values), a)
        return False
    consistent(q, {a: safe(a) for a in q["options"].values()})


def overlap(q):
    n = int(re.search(r"length (\d)", q["problem"])[1])
    words = [tuple(int(i in positions) for i in range(n)) for positions in combinations(range(n), 3)]

    def shifts(a, b):
        return tuple(j for j in range(1, n) if a[j:] == b[:-j])

    for a, b in permutations(words, 2):
        u, v = shifts(a, b), shifts(b, a)
        common = shifts(a, a), shifts(b, b), tuple(sorted(u+v))
        diff = lambda f: abs(sum(map(f, u))-sum(map(f, v)))
        # Reversing a marked cluster swaps the two directions. With fixed
        # sum, different unordered pairs have distinct overlap products.
        yield common, {
            "Keep the absolute difference between the sums of j mod 4 on U and on V.": diff(lambda j: j % 4),
            "Keep the absolute difference between the sums of ⌈j/2⌉ on U and on V.": diff(lambda j: (j+1)//2),
            "Keep the absolute difference between the sums of ⌊j/2⌋ on U and on V.": diff(lambda j: j//2)
        }, tuple(sorted((u, v)))


CHECKS = {
    "opposite-airports": airports,
    "unseen-rainbow": rainbow,
    "alternant-closure": starter,
    "periodic-safety": survival,
    "index-partition": progression,
    "clock-moment": moment,
    "rung-spectrum": rungs,
    "slice-primes": slices,
    "ehrhart-path": ehrhart,
    "egyptian-splits": egyptian,
    "renewal-order": renewal,
    "twisted-directions": directions,
    "simultaneous": projections,
    "zero-sum-triples": grouped(triples),
    "partial-binomial-rows": binomial,
    "strict-gap-continuations": grouped(strict_gap),
    "optimal-pair-cover": grouped(pairing),
    "punctured-paths": grouped(paths),
    "nilpotent-roots": grouped(nilpotent),
    "cyclotomic-support": cyclotomic,
    "periodic-window-hits": grouped(windows),
    "arcswitch": arc_switch,
    "dfscover": dfs,
    "stageclosure": energy,
    "fanstate": grouped(fan),
    "colonrepair": grouped(quotients),
    "equalizerdescent": equalizer,
    "referencegrid": references,
    "mmsejets": samples,
    "uniform-overlap-marks": grouped(overlap),
}


def verify(pairs, already_checked):
    """The remaining four families use checks shared with unselected candidates."""
    checked = set()
    for source, (a, b) in pairs:
        require(a["family"] == b["family"], a["id"] + " family mismatch")
        for q in (a, b):
            if q["id"] not in already_checked:
                CHECKS[q["family"]](q)
            checked.add(q["id"])
    require(len(checked) == 68, "Unexpected condition-pair coverage")
    print("Checked mathematical criteria for", len(checked)//2, "condition pairs.",
          len(checked | already_checked), "distinct new candidates including other checks.")
