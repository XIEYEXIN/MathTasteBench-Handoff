"""Check the paper switch families against their frozen, shuffled decisions.

All tests here use only the Python standard library. See the preference_evidence
fields for the reductions that justify each finite calculation.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
from fractions import Fraction
from math import comb, isqrt
import re

from evaluate import ROOT, read

BASE = ROOT / "outputs" / "official" / "papers"


def check(ok, message):
    if not ok:
        raise ValueError(message)


def nums(text):
    return tuple(map(int, re.findall(r"-?[0-9]+", text.replace("−", "-"))))


def longest(triples):
    """A legal next step depends on the preceding set, regardless of its order."""
    sets = [set(t) for t in triples] + [set("1345")]
    reachable = {0}
    for mask in range(1 << len(triples)):
        if mask not in reachable:
            continue
        earlier = [sets[-1]] + [sets[j] for j in range(len(triples)) if mask >> j & 1]
        for j, t in enumerate(sets[:-1]):
            if mask >> j & 1:
                continue
            gaps = [t - f for f in earlier]
            singles = set().union(*(g for g in gaps if len(g) == 1))
            if all(g & singles for g in gaps):
                reachable.add(mask | 1 << j)
    return max(bin(mask).count("1") for mask in reachable)


def quotients(condition, action):
    triples = "136 167 127 129 128 189 689 239 369 238 237 378 678".split()
    triples[triples.index(condition)] = str(nums(action)[0])
    n = longest(triples)
    check(n >= 7, "short prefix")
    return n == 13, n


def join(condition, action):
    rows = (3, 1, 14, 4, 10, 13, 12, 7, 6)
    cols = nums(condition)
    pi = tuple(map(int, re.search("[0-8]{9}", action)[0]))
    check(sum(rows) == sum(cols) == 70 and sorted(pi) == list(range(9)), "marginals")
    edges = [{i, (i+1) % 9, pi[i]} for i in range(9)]
    reverse = [{i for i in range(9) if j in edges[i]} for j in range(9)]

    def deficit(left, right, graph, size):
        for group in combinations(range(9), size):
            neighbors = set().union(*(graph[i] for i in group))
            yield sum(left[i] for i in group) - sum(right[j] for j in neighbors)

    for k in (1, 2):
        check(max(*deficit(rows, cols, edges, k), *deficit(cols, rows, reverse, k)) <= 0, "small cut")
    gap = max(x for k in range(10) for x in deficit(rows, cols, edges, k))
    return gap == 0, gap


# Bound D*cos(j*pi/16) by integers. Half-angle on [0,pi/2] uses a nonnegative root.
D = 10**12


@lru_cache(None)
def cosine(j):
    j = min(j % 32, -j % 32)
    if j > 8:
        lo, hi = cosine(16-j)
        return -hi, -lo
    if j == 0 or j == 8:
        return (D, D) if j == 0 else (0, 0)
    lo, hi = cosine(2*j)
    return isqrt((D+lo)*D//2), isqrt((D+hi)*D//2)+1


def winding(condition, action):
    q = int(condition)
    spectrum, upper = [], []
    for k in range(1, 17):
        low = high = 0
        for d in (4, 6, 7, 10, 11) + nums(action):
            values = [a*(D-b) for a in cosine(q*d) for b in cosine(k*d)]
            low += min(values)
            high += max(values)
        upper.append(high)
        spectrum.append(low)
    check(min(spectrum[:2]) > 0, "low frequency failure")
    check(min(spectrum) > 0 or min(upper) < 0, "unresolved minimum sign")
    return min(spectrum) > 0, round(min(spectrum)/(D*D), 6)


def inversions(condition, action):
    forbidden = ("345", "354", condition, str(nums(action)[0]))
    words = ["".join(p) for p in permutations("12345")
             if all(sorted(t, key=p.index) != list(t) for t in forbidden)]
    code = {p: {(i, j) for i, j in combinations("12345", 2) if p.index(i) > p.index(j)}
            for p in words}
    worst = 0
    for p in words:
        queue, depth = [p], {p: 0}
        for w in queue:
            worst = max(worst, depth[w] - len(code[w] ^ code[p]))
            for i in range(4):
                u = w[:i]+w[i+1]+w[i]+w[i+2:]
                if u in code and u not in depth:
                    depth[u] = depth[w]+1
                    queue.append(u)
        check(len(depth) == len(words), "disconnected")
    return worst == 0, (len(words), worst)


def eigenlines(condition, action):
    q, r = int(condition), nums(action)[0]
    lines = {2: 30, 3: 20, 5: 12}[r]
    vectors = lines*(q-1) if (q-1) % (2*r) == 0 else q*q-1
    check(vectors % 120 == 0, "orbit size")
    return vectors // 120 * 4 <= q-1, vectors // 120


def le(a, b):
    return a == b or (not a % 2 and (b-a) % 8 in (1, 7))


@lru_cache(None)
def time_columns(x, y):
    paths = [(x,)]
    for t in range(6):
        paths = [p+(z,) for p in paths for z in range(8)
                 if (le(z, p[-1]) if t % 2 else le(p[-1], z))]
    return [p for p in paths if p[-1] == y]


def fence(condition, action):
    a, b = (list(map(int, s)) for s in (condition, re.search("[0-7]{16}", action)[0]))
    for w in (a, b):
        check(all(le(w[j], w[i]) for j in range(0, 16, 2) for i in (j-1, j+1) if i >= 0), "endpoint")
    choices = [time_columns(x, y) for x, y in zip(a, b)]
    check(all(choices), "impossible column")
    prev = choices[0]
    for j, candidates in enumerate(choices[1:], 1):
        prev = [v for v in candidates if any(all(le(x, y) if j % 2 else le(y, x)
                                                for x, y in zip(u, v)) for u in prev)]
        if not prev:
            return False, j
    return True, "ok"


def symmetry(condition, action):
    # A four-cycle distinguishes its two diagonals. Count their six relabelled images.
    cycle = condition.strip("()")
    edges = list(combinations("1234", 2))
    counts = {e: 0 for e in edges}
    for move in ["", "12 34", "123", "132"] + re.findall(r"[1-4]{2}", action):
        image = {i: i for i in "1234"}
        for perm in move.split():
            image.update(zip(perm, perm[1:]+perm[0]))
        for i in range(2):
            counts[tuple(sorted((image[cycle[i]], image[cycle[i+2]])))] += 1
    return set(counts.values()) == {2}, tuple(counts.values())


def correction(condition, action):
    n = next(i for i, word in enumerate(("first", "second", "third"), 1) if word in action)
    word = "ab"*n + "aaaa" + "ab"*(3-n)
    axes = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    x, y, z = axes
    v = [0]*3
    for letter in word:
        if letter == "a":
            x, y, z = x, z, tuple(-i for i in y)
            step = (x, z)
        else:
            x, y, z = tuple(-i for i in z), y, x
            step = (x, y)
        v = [sum(col) for col in zip(v, *step)]
    check([x, y, z] == axes, "constant word")
    w = nums(condition)
    return all(v[i]*w[j] == v[j]*w[i] for i, j in combinations(range(3), 2)), v


def reveal(condition, action):
    words = "begijkm afgkl bcdefghil defklm bcghk cfgik abcehj".split()
    order = action.split()[-1].rstrip(".")
    check(sorted(order) == list("abcdefghijklm"), "reveal order")
    coeff = dict.fromkeys(order, 0)
    terms = {frozenset(): 1}
    for word, sign in zip(words, condition):
        terms.update({s ^ frozenset(word): c*(1 if sign == "+" else -1) for s, c in terms.items()})
    check(len(terms) == 128, "dependent selectors")
    for s, c in terms.items():
        if s:
            # The omitted sign is common to the coefficient at each fixed latest letter.
            coeff[max(s, key=order.index)] += c
    variance = Fraction(sum(x*x for x in coeff.values()), 128**2)
    return variance >= Fraction(1, 256), variance


def splitting(condition, action):
    b, w = nums(condition), nums(action)
    dots = [sum(x*y for x, y in zip(b[-k:]+b[:-k], w)) for k in range(6)]
    check(dots[:2] == [0, 0], "low-order obstruction")
    return dots == [0, 0, 0, 0, 0, -240], (dots[2], dots[5])


def bernstein(coeffs, n):
    """Bernstein coefficients on the 2n subintervals of [-1,1]."""
    for k in range(-n, n):
        a = Fraction(k, n)
        power = [sum(coeffs[h]*comb(h, i)*a**(h-i) for h in range(i, 5)) / n**i for i in range(5)]
        for j in range(5):
            yield sum(power[i]*comb(j, i)/comb(4, i) for i in range(j+1))


def support(condition, action):
    h, g = nums(condition), nums(action)
    for data in (h, g):
        check(sum((i+2)*abs(x) for i, x in enumerate(data)) < 1024, "monotonicity")
    p = [x+y for x, y in zip(h, g)]

    def value(x):
        return sum(c*x**i for i, c in enumerate(p))

    check(all(value(Fraction(i, 2)) > 0 for i in range(-2, 3)), "local/coarse test")
    for n in (1, 2, 4, 8):
        for i in range(-n, n+1):
            x = Fraction(i, n)
            if value(x) < 0:
                return False, ('witness', x)
        lower = min(bernstein(p, n))
        if lower > 0:
            return True, ('lower bound', lower)
    raise ValueError("inconclusive enclosure")


def junction(condition, action):
    tau, = nums(condition)
    a, b, d = nums(action)
    B = tau + b
    # Compute the discriminant sign from p^3 - q^2 rather than using a series for p^(3/2).
    p = [1, 2*a, B]
    q = [1, 3*a, Fraction(3*(B+a*a), 2), Fraction(a*(3*B-a*a), 2), Fraction(6*tau*tau+d, 8)]
    gap = [0]*9
    for i, x in enumerate(p):
        for j, y in enumerate(p):
            for k, z in enumerate(p):
                gap[i+j+k] += x*y*z
    for i, x in enumerate(q):
        for j, y in enumerate(q):
            gap[i+j] -= x*y
    check(not any(gap[:4]) and gap[4], "exceptional series")
    return gap[4] > 0, 4*gap[4]


def window(condition, action):
    # Independent of the proof's product graph. Directly group all length-7 and 8 walks.
    targets = "458615013078234726"
    labels = condition.replace(" ", "")
    require_past = {"two": 2, "five": 5, "six": 6}[action.split()[1]]
    paths = [(i, "", ()) for i in range(9)]
    for length in range(1, 9):
        paths = [(int(targets[2*i+t]), word+labels[2*i+t], tags+(t,))
                 for i, word, tags in paths for t in range(2)]
        if length < 7:
            continue
        seen, different = {}, set()
        for _, word, tags in paths:
            ref = seen.setdefault(word, tags)
            different.update(i for i in range(length) if ref[i] != tags[i])
        valid = sorted(set(range(length)) - different)
        if length == 7:
            check(not valid, "shorter window")
    return require_past in valid, (require_past, valid)


def valley(condition, action):
    pool = {0, 1, 2, 4, 6, 8, 10, 12, 13, 14, 16, 23, 25, 26, 28, 36, 38, 40, 43, 46, 49, 52,
            53, 55, 56, 58, 59, 61, 62, 65, 111, 114, 124, 126, 508}
    pool.remove(int(condition))
    pool.add(nums(action)[0])
    sums, dims = {0}, [0, 0, 1]
    for _ in range(4):
        sums = {x+y for x in sums for y in pool}
        dims.append(len(sums))
    h = [c-2*b+a for a, b, c in zip(dims, dims[1:], dims[2:])]
    check(h[:2] == [1, 33] and h[4] == 147, "Hilbert data")
    return h[2] > h[3] < h[4], h


def packing(condition, action):
    def box(i, j, h, w):
        return set(product(range(i, i+h), range(j, j+w)))

    boxes = [box(2, 0, 1, 8), box(0, 4, 4, 2), box(1, 0, 1, 8), box(7, 0, 1, 8),
             box(4, 4, 2, 4), box(4, 4, 4, 2), box(*nums(condition)), box(*nums(action))]
    cost = [12, 9, 14, 11, 14, 10, 12, 12]
    dyadic = [(i, h) for h in (1, 2, 4, 8) for i in range(0, 8, h)]
    for (i, h), (j, w) in product(dyadic, repeat=2):
        region = box(i, j, h, w)
        check(sum(c for b, c in zip(boxes, cost) if b <= region) <= 2*h*w, "dyadic box")
    excess = 0
    for k in range(1, 9):
        for group in combinations(range(8), k):
            size = len(set().union(*(boxes[i] for i in group)))
            excess = max(excess, sum(cost[i] for i in group)-2*size)
        check(k > 4 or not excess, "small packing obstruction")
    return not excess, excess


def shedding(condition, action):
    edges = set("01 05 07 08 0a 12 13 15 18 24 26 28 2a 36 39 45 47 4a 58 69 78 79 7a 8a".split())
    edge = condition.split()[-1]
    (edges.add if condition.startswith("add") else edges.remove)(edge)
    vertices = frozenset("0123456789a")
    neighbors = {v: {u for u in vertices if u != v and "".join(sorted([u, v])) in edges} for v in vertices}

    @lru_cache(None)
    def maximal(remaining):
        if not remaining:
            return [frozenset()]
        u = min(remaining)
        with_u = [s | {u} for s in maximal(remaining-neighbors[u]-{u})]
        return with_u + [s for s in maximal(remaining-{u}) if s & neighbors[u]]

    @lru_cache(None)
    def depth(remaining):
        if not any(neighbors[u] & remaining for u in remaining):
            return float("inf")
        return max(score(remaining, v) for v in remaining)

    def score(remaining, v):
        if any(not s & neighbors[v] for s in maximal(remaining-{v})):
            return 0
        return 1+min(depth(remaining-{v}), depth(remaining-{v}-neighbors[v]))

    d = score(vertices, action.rstrip(".")[-1])
    check(d >= 4, "shallow rejection")
    return d == float("inf"), d


@lru_cache(None)
def density_maximum(condition):
    p = [Fraction(x, 100) for x in (1, 35, 20, 16, 17, 11)]
    b = [Fraction(x, 10000) for x in (0, int(condition), 1256, 2536, 3626, 9879)]
    check(all(s+r*r < t for s, r, t in zip(b, p, b[1:])), "separation")
    check(max(p)**11 < 2*p[0]**2*p[-1], "cutoff")
    scores = []
    for length in range(12):
        for word in combinations_with_replacement("2345", length):
            x = f = Fraction(1)
            for letter in reversed(word):
                j = int(letter)-1
                x, f = b[j]+p[j]**2*x, sum(p[:j])+p[j]*f
            scores.append((f*f/x, "".join(word)))
    scores.sort(reverse=True)
    check(len(scores) == 1365 and scores[0][0] > scores[1][0], "tie or missing word")
    return scores


def density(condition, action):
    scores = density_maximum(condition)
    winner = next(item for item in scores if item[1].startswith(str(nums(action)[0])))
    return winner == scores[0], winner


def substitution(condition, action):
    images = ("02580371469 14681593702 24702593681 36815937024 47159368024 59258037146 "
              + condition + " 70246937158 80371592468 92469371580").split()
    h = nums(action)
    check(not sum(h) and len(h) == 10, "alphabet score")
    arcs = []
    for i, word in enumerate(images):
        check(sorted(word) == sorted("0123456789"+str(i)), "substitution incidence")
        total = 0
        for letter in word:
            j = int(letter)
            arcs.append((i, j, total))
            total += h[j]
        check(total == h[i], "block sum")
    psi = {j: s for i, j, s in arcs if not i}
    error = max(abs(psi[i]+w-psi[j]) for i, j, w in arcs)
    return not error, error


def blocks(condition, action):
    start = [(int(condition), 4), nums(action)]
    tail = [(26, 4), (10, 25), (19, 28), (21, 2), (7, 29), (22, 14), (10, 10), (30, 19), (30, 5),
            (1, 11), (17, 14), (4, 9), (29, 7), (12, 4), (17, 23), (4, 5), (24, 7), (5, 4)]

    def count(n):
        return sum(all(bin(a & b).count("1") % 2 == 0
                       for (a, _), (_, b) in combinations(start+list(extra), 2))
                   for extra in combinations(tail, n))

    short, long = count(3), count(4)
    check(short >= 2, "short block extension")
    return long > 0, (short, long)


def determinant(A):
    if not A:
        return 1
    return sum((-1)**i * a * determinant([r[:i]+r[i+1:] for r in A[1:]])
               for i, a in enumerate(A[0]) if a)


def columns(condition, action):
    def vector(s):
        return tuple({"0": 0, "+": 1, "−": -1}[x] for x in s)

    pool = "0+−++ 0++++ +−0+− +0+−− +0−−+ +0−−− +0++− ++−0− ++0+−".split()
    start = [vector(condition), vector(action.split()[1][:-1])]
    wins = volume = 0
    for extra in combinations(map(vector, pool), 3):
        cols = start+list(extra)
        M = [[10*sum(x*y for x, y in zip(u, v))-9*(i == j) for j, v in enumerate(cols)]
             for i, u in enumerate(cols)]
        wins += all(determinant([r[:k] for r in M[:k]]) > 0 for k in range(1, 6))
        volume = max(volume, abs(determinant(cols)))
    check(volume > 0, "no basis")
    return wins > 0, (wins, volume)


def palette(condition, action):
    reserve = ((4, 11), (2, 10), (3, 10), (6, 7), (1, 9), (2, 9), (6, 8))

    def value(S, pairs, moves):
        if not moves:
            return len(S)
        return max(min(value(S | {(x+d) % 23 for x in S}, pairs-{p}, moves-1) for d in p)
                   for p in pairs)

    S = set(nums(condition))
    replies = [value(S | {(x+d) % 23 for x in S}, set(reserve), 3) for d in nums(action)]
    return min(replies) == 23, replies


def slides(condition, action):
    twist = dict(zip("abcd", "bcda"))

    def costs(word, allowed):
        for i, letter in enumerate(word):
            u = letter.lower()
            if u not in allowed:
                continue
            j = word.lower().find(u, i+1)
            if j < 0:
                continue
            w = list(word)
            for k in range(j, i+1, -1):
                a, b = w[k-1], w[k]
                if twist[a.lower()] == b.lower():
                    a = a.swapcase()
                elif twist[b.lower()] == a.lower():
                    b = b.swapcase()
                w[k-1], w[k] = b, a
            if w[i] == w[i+1].swapcase():
                yield j-i-1+optimum("".join(w[:i]+w[i+2:]))

    @lru_cache(None)
    def optimum(word):
        return min(costs(word, "abcd"), default=float("inf")) if word else 0

    cost = min(costs(condition, action.rstrip(".")[-1]))
    return cost <= 6, cost


def charts(condition, action):
    x, y = ("xyz".index(s) for s in action.rstrip(".").split()[1::2])
    a, b, c, p, q, r = nums(condition)
    M = ((a, r, q), (r, b, p), (q, p, c))

    def child(A, u, v):
        B = [list(row) for row in A]
        for i in range(3):
            B[i][v] += B[i][u]
        for i in range(3):
            B[v][i] += B[u][i]
        return tuple(map(tuple, B))

    @lru_cache(None)
    def prove(A, n):
        if min(map(min, A)) >= 0:
            return True
        return n > 0 and any(both(A, i, j, n) for i, j in combinations(range(3), 2))

    def both(A, i, j, n):
        return prove(child(A, i, j), n-1) and prove(child(A, j, i), n-1)

    remaining = tuple(next(n for n in range(5) if prove(child(M, u, v), n))
                      for u, v in ((x, y), (y, x)))
    cost = 1 + max(remaining)
    check(cost > 1, "trivial comparison")
    return cost <= 4, (cost, remaining)


def stopping(condition, action):
    rows = "69/67 23/37 35/59 47/48 09/18 39/69 05/34 34/45 47/12 16/25".split()
    S = {condition, str(nums(action)[0])}
    while True:
        grown = S | {str(i) for i, row in enumerate(rows) if all(S & set(p) for p in row.split("/"))}
        if grown == S:
            return len(S) == 10, len(S)
        S = grown

def final_four():
    # These checks rely on the reductions proved in the four item explanations.
    qs = read(BASE / "paper12" / "questions.jsonl")
    all_items = read(ROOT / "outputs" / "official_450.json")[350:]
    counts = defaultdict(int)
    for q in all_items:
        counts[q["problem_id"]] += 1
    check(len(all_items) == 100 and len(qs) == 4 and all_items[-4:] == qs
          and sorted(counts.values()) == [1]*28 + [3]*24
          and all(counts[q["problem_id"]] == 1 for q in qs), "Paper manifest")
    for q in qs:
        scores = {}
        for k, action in q["options"].items():
            if q["id"].endswith("_lattice"):
                a, b, c = (Fraction(t) for t in re.findall(r"-?\d+/\d+", action.replace("−", "-")))
                check(a*a+b*c == 1 and all(12 % x.denominator == 0 for x in (a,b,c)), action)
                trace = 4*a+4*c-3*b/4
                scores[k] = trace.denominator != 1
            elif q["id"].endswith("_orbit"):
                a, b, c, d = nums(action)
                scores[k] = a*a-a*b+b*b != c*c-c*d+d*d
            elif q["id"].endswith("_bridges"):
                # For the two disjoint edges, both energies are 1/2 and the cross term is -1/2.
                value = {"Evaluate E(a)+E(b)−2aᵀJb.": 2, "Evaluate E(a)+E(b)+2aᵀJb.": 0,
                         "Evaluate E(a)+E(b)−2√(E(a)E(b)).": 0}[action]
                scores[k] = value == 2
            elif q["id"].endswith("_starter"):
                i, j = nums(action)[-2:]
                scores[k] = i+j == 2
        check(len(scores) == 3 and [k for k in scores if scores[k]] == [q["gold"]], q["id"])
        print(q["id"], scores, q["gold"])


def verify(family, tests):
    qs = tests[family.__name__]
    check(len(qs) == 3 and {q["gold"] for q in qs} == set("ABC"), family.__name__)
    for q in qs:
        results = {letter: family(q["condition"], action) for letter, action in q["options"].items()}
        check([k for k in results if results[k][0]] == [q["gold"]], q["id"])
        print(q["id"], q["condition"], "A/B/C", [v for _, v in results.values()], q["gold"])


if __name__ == "__main__":
    tests = defaultdict(list)
    for folder in sorted(BASE.glob("paper[0-9][0-9][abc]")):
        for q in read(folder / "questions.jsonl"):
            tests[q["family"]].append(q)
    check(longest("136 167 127 129 128 189 689 239 369 238 237 378 678".split()) == 6, "unrepaired")
    for family in (quotients, join, winding, inversions, eigenlines, fence,
                   symmetry, correction, reveal, splitting, support, junction,
                   window, valley, packing, shedding, density, substitution,
                   blocks, columns, palette, slides, charts, stopping):
        verify(family, tests)
    final_four()
