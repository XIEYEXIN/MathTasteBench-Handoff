"""Pure-Python decision certificates for the paper candidates.

check(q) is invariant under the permutation of action texts. Mathematical
arguments for the universal statements are in each preference_evidence.
"""
from functools import lru_cache
from itertools import combinations, permutations, product
from fractions import Fraction
from collections import Counter
import re


def check(q):
    """Return False for an incorrect label, duplicated or unknown options."""
    opts = q["options"]
    if set(opts) != set("ABC") or len(set(opts.values())) != 3 or q.get("gold") not in opts:
        return False
    answers = _rules[q["family"]](q["prefix"])
    return set(answers) == set(opts.values()) and sum(answers.values()) == 1 and answers[opts[q["gold"]]]


@lru_cache(None)
def _tree(T, F, use_five):
    """Return all fixed-root costs and check the witness at the optimum."""
    rows = T + (F if use_five else ())
    free = "?"
    letters = "ABCDEFG"
    root = free * 7
    assert len(T) == 15 and len(F) == 10 and len(set(T + F)) == 25
    assert min(7 - r.count(".") for r in T + F) == 3
    for j in (0, 4, 6):
        assert sorted(sum(w[j] == b for w in T + F) for b in "01") == [5, 8]

    def set_col(x, j, v):
        return x[:j] + v + x[j + 1:]

    def covered(x, w):
        return all(d == "." or d == c for c, d in zip(x, w))

    @lru_cache(None)
    def height(x):
        if any(covered(x, w) for w in rows):
            return 0
        return min((cost(x, i) for i, c in enumerate(x) if c == free), default=float("inf"))

    def cost(x, i):
        return 1 + max(height(set_col(x, i, c)) for c in "01")

    def next_choices(x):
        return "".join(letters[i] for i, c in enumerate(x) if c == free and cost(x, i) == height(x))

    costs = tuple(cost(root, i) for i in range(7))
    assert costs == ((5, 5, 5, 5, 5, 5, 4) if use_five else (6, 6, 6, 6, 5, 6, 6))
    start = costs.index(min(costs))
    assert tuple(next_choices(set_col(root, start, c)) for c in "01") == (
        ("EF", "AB") if use_five else ("BCFG", "AD"))
    # No fixed set of six tests is sufficient. This also rules out shorter fixed orders.
    for j in range(7):
        assert any(height(set_col("".join(x), j, free)) != 0 for x in product("01", repeat=7))
    # Every binary completion closes. Removing the selected early fact is material.
    assert all(height("".join(x)) == 0 for x in product("01", repeat=7))
    if use_five:
        reduced = tuple(w for w in rows if w != ".0.0..1")
        height.cache_clear()
        rows = reduced
        assert tuple(cost(root, i) for i in range(7)) == (5,) * 7
    else:
        assert any([w for w in T if covered(x, w)] == ["....000"] for x in product("01", repeat=7))
    return costs


def _cycles(prefix):
    T, F = prefix.split("Triangles\n")[1].split("\nFive-cycles\n")
    T = tuple(T.split())
    F = tuple(F.split("\n\n")[0].split())
    assert ("Allowed lengths: 3 and 5." in prefix) ^ ("Allowed lengths: 3 only." in prefix)
    costs = _tree(T, F, "Allowed lengths: 3 and 5." in prefix)
    return {f"Split first at {j}.": costs["ABCDEFG".index(j)] == min(costs) for j in "GAE"}


_rules = {"cycle-lists": _cycles}

def _cuts(rows):
    out = {}
    for size in range(1, 7):
        for S in combinations("abcdef", size):
            out["".join(S)] = sum(min(3, sum(bool(set(S) & set(pair)) for pair in row))
                                  for row in rows) - 2 * size
    return out


@lru_cache(None)
def _row_variants(row):
    # Enumerate actual legal assignments, independently of the flow criterion.
    return {tuple(s.count(c) for c in "abcdef") for s in product(*(p + "z" for p in row))
            if s.count("z") == 3 and all(s.count(c) <= 2 for c in "abcdef")}


@lru_cache(None)
def _reserve_lists(base):
    last = ("ab cd ce df ef ef", "ac bd ce df ef ef", "ac bc de df ef ef")
    result = {}
    marginal, negative = set(), []
    for ending in last:
        rows = base + (tuple(ending.split()),)
        margin = _cuts(rows)
        negative.append({s: v for s, v in margin.items() if v < 0})
        marginal.add(tuple(sum(c in p for row in rows for p in row) for c in "abcdef"))
        seen = {(0,) * 6}
        for row in rows:
            reachable = _row_variants(row)
            assert any(max(t) <= 1 for t in reachable)
            seen = {t for h in seen for r in reachable for t in [tuple(x+y for x, y in zip(h, r))] if max(t) <= 2}
        feasible = (2,) * 6 in seen
        assert feasible == (min(margin.values()) >= 0)
        result["Use " + ending + "."] = feasible
    assert len(marginal) == 1 and negative == [{"ab": -1}, {}, {"abc": -1}]
    witness = ("abczzz", "dzzfez", "dzfzze", "abczzz")
    assert all(c in p + "z" for word, row in zip(witness, base + (last[1].split(),)) for c, p in zip(word, row))
    assert all(w.count("z") == 3 for w in witness)
    assert all("".join(witness).count(c) == 2 for c in "abcdef")
    return result


def _list_case(prefix):
    rows = tuple(tuple(r.split()) for r in prefix.split("The first three outer lists, in order, are\n")[1].split("\n\n")[0].splitlines())
    assert len(rows) == 3
    return _reserve_lists(rows)


@lru_cache(None)
def _bounds(_prefix):
    # For k tested colors, a row with h hits has at most h+min(h,p*C(k,2))
    # incidences, and at most p*C(6-k,2) misses. Relax all other restrictions.
    answer = {}
    examples = {
        (3, 1): ["ac ad ae bc bd bf"] + ["cd ce cf de df ef"] * 3,
        (5, 2): ["ab ab ac ac bc bc", "ab ac de de df ef"] + ["de de df df ef ef"] * 2,
    }
    for r, p in ((3, 1), (5, 2), (6, 3)):
        lows = []
        for k in range(1, 7):
            possible = [h for h in range(7) if 6-h <= p*(6-k)*(5-k)//2]
            lows.append(min(sum(min(3,h) for h in H)
                            for H in product(possible, repeat=4)
                            if sum(h+min(h, p*k*(k-1)//2) for h in H) >= k*r) - 2*k)
        ok = min(lows) >= 0
        if not ok:
            # The relaxation alone cannot refute a claim. Check actual arrays.
            rows = [s.split() for s in examples[r, p]]
            assert len(rows) == 4 and all(len(row) == 6 for row in rows)
            assert all(len(set(x)) == 2 and "".join(sorted(x)) == x for row in rows for x in row)
            assert all(max(Counter(row).values()) <= p for row in rows)
            assert min("".join(sum(rows, [])).count(c) for c in "abcdef") >= r
            cuts = _cuts(rows)
            assert cuts["ab" if r == 3 else "abc"] == -1 and min(cuts[c] for c in "abcdef") >= 0
            if r == 5:
                assert min(v for s, v in cuts.items() if len(s) == 2) >= 0
        else:
            assert lows == [1, 1, 0, 4, 2, 0]
        answer[f"Use r = {r} and p = {p}."] = ok
    return answer


_rules.update({"reserve-lists": _list_case, "reserve-bounds": _bounds})

def _arrays(word, p):
    return tuple(word[i:] + word[:i] for i in range(0, 12, 12 // p))


def _shape(letter, u, v):
    if letter == ".":
        return ()
    size = u if letter.lower() == "x" else v
    return (size, size) if letter.islower() else (2*size,)


def _degree(array):
    # Extract the valuation and sign directly from the specialized product.
    sign = (-1)**sum(map(sum, array))
    d = 0
    for i, lam in enumerate(array):
        ts = [a + len(lam)-j-1 for j, a in enumerate(lam)]
        d += i * sum(lam)
        for a, b in combinations(ts, 2):
            assert a > b
            sign *= -1
            d += 12*b
        sign *= (-1)**sum(ts)
    assert sign == 1
    return d


def _profile(word, p, u, v):
    labels = {tuple(_shape(c, u, v) for c in seq) for seq in _arrays(word, p)}
    exponents = [_degree(array) for array in labels]
    return min(exponents), exponents.count(min(exponents)), p // len(labels)


@lru_cache(None)
def _first_terms(p):
    words = (".x..yyYXX.YX", "XYXY.X..x.yy", "xx.XyXY...YY", "y.X.YYx.X.YX")
    ratios = {Fraction(1)}
    assert p in (4, 6)
    for word in words:
        assert Counter(word.lower()) == Counter("xxxxyyyy....")
        coeffs = []
        for rotated in _arrays(word, p):
            degrees = [_degree([_shape(c, u, v) for c in rotated]) for u,v in ((1,1), (2,1))]
            coeffs.append((degrees[1]-degrees[0], 2*degrees[0]-degrees[1]))
        for (a,b), (c,d) in combinations(coeffs, 2):
            if a != c and Fraction(d-b, a-c) > 0:
                ratios.add(Fraction(d-b, a-c))
    # Homogeneity makes a test on every open interval and every crossing sufficient.
    cuts = sorted(ratios)
    samples = cuts + [cuts[0]/2, cuts[-1]+1] + [(a+b)/2 for a,b in zip(cuts, cuts[1:])]
    profiles = []
    for t in sorted(samples):
        u, v = t.numerator, t.denominator
        terms = [_profile(word, p, u, v) for word in words]
        degree = min(42*u+74*v, (58*u+42*v if p == 6 else 66*u+50*v))
        assert {d for d, _, _ in terms} == {degree}
        assert [h for _, _, h in terms] == [1, 1, 1, 2 if u == v else 1]
        mult = tuple(x[1] for x in terms)
        if p == 6:
            expect = ((1,1,1,1 if u == v else 2) if u < 2*v else
                      (2,3,2,5) if u == 2*v else (1,1,1,1))
        else:
            expect = ((1,1,2,3) if u < v else (2,2,3,2) if u == v else (1,1,1,1))
        assert mult == expect
        profiles.append(tuple(x[:2] for x in terms))
    return {f"Use the word [{word}].": all(row[j] == row[0] for row in profiles)
            for j, word in enumerate(words) if j}


def _necklace(prefix):
    assert ".x..yyYXX.YX" in prefix
    return _first_terms(int(re.search(r"\bp = (\d+)", prefix).group(1)))


_rules["necklace"] = _necklace

@lru_cache(None)
def _circulant(prefix):
    old = tuple(map(int, "00101110020122"))
    assert "00101110020122" in prefix and ("5kj" in prefix or "5k modulo" in prefix)

    def diff(x, h):
        return Counter(x[(i+h) % 14] - b for i,b in enumerate(x))

    def abs_diff(q, h):
        return Counter(map(abs, diff(q, h).elements()))

    def adjacent(x):
        return Counter(zip(x, x[1:]+x[:1]))

    def freqs(x, h):
        return "".join(str(diff(x, h)[i]) for i in range(-2,3))

    assert [freqs(old, h) for h in range(1,8)] == "22541 23432 14441 14441 23432 15332 03830".split()
    out = {}
    for word, changes, row in (("02102000111201", [4,10], "06422"),
                               ("01102000211201", [3,11], "22460"),
                               ("02002110100112", [], "")):
        raw = tuple(map(int, word))
        q = tuple(raw[3*i % 14] for i in range(14))
        assert all(q[5*i % 14] == v for i, v in enumerate(raw))
        assert Counter(q) == Counter(old) and adjacent(q) == adjacent(old)
        assert all(abs_diff(q,h) == abs_diff(old,h) for h in range(14))
        assert any(diff(raw,h) != diff(old,h) for h in range(14))
        assert all(q != x[i:] + x[:i] for x in (old, old[::-1]) for i in range(14))
        bad = [h for h in range(14) if diff(q,h) != diff(old,h)]
        assert bad == changes and (not bad or freqs(q,bad[0]) == row)
        out["Use " + word + "."] = not bad
    return out


@lru_cache(None)
def _periodic_covers(points):
    def tile(r, x, y):
        s = set()
        for a,b in points:
            if r:
                a,b = -b,a
            s.add(((a+x) % 8) + 8*((b+y) % 8))
        assert len(s) == 8
        return sum(1 << z for z in s)

    assert {(5-x,5-y) for x,y in points} == set(points)
    alltiles = {tile(r,x,y):r for r,x,y in product(range(2), range(8), range(8))}
    assert len(alltiles) == 128
    full = (1 << 64) - 1
    witness = [[(0,0), (0,4), (2,1), (2,5)], [(1,3), (1,7), (3,2), (3,6)]]
    mask = 0
    for r, row in enumerate(witness):
        for x,y in row:
            block = tile(r,x,y)
            assert not mask & block
            mask |= block
    assert mask == full

    def counts(s, t):
        initial = tile(0,0,0)
        fixed = tile(1,s,t)
        assert not initial & fixed
        initial |= fixed
        available = [(a,b) for a,b in alltiles.items() if not a & initial]
        assert Counter(b for a,b in available) == Counter({0:24, 1:24})
        assert min(sum(bool(a & 1 << i) for a,b in available) for i in range(64)
                   if not (initial & 1 << i)) == 2

        nums = [0] * 7
        def visit(z, start, x, y):
            nums[x+y] += 1
            if x+y == 6:
                assert z == full
                return
            for i in range(start, len(available)):
                a,r = available[i]
                if not z & a and (y if r else x) < 3:
                    visit(z|a, i+1, x+1-r, y+r)
        visit(initial, 0, 0, 0)

        # Independent exact cover recursion with no order on translates.
        @lru_cache(None)
        def cover(rest, x, y):
            if not rest:
                return int(x == 0 and y == 0)
            need = rest & -rest
            return sum(cover(rest ^ a, x-1+r, y-r) for a,r in available
                       if a & need and (a & rest) == a and (y if r else x) > 0)
        assert cover(full ^ initial, 3, 3) == nums[-1]
        return tuple(nums)

    expected = {(6,5):(1,48,527,1256,368,7,0), (1,3):(1,48,526,1242,435,22,1),
                (5,4):(1,48,516,1092,284,2,0)}
    actual = {t: counts(*t) for t in expected}
    assert actual == expected
    return {f"Require RF + ({x},{y}).": bool(z[-1]) for (x,y),z in actual.items()}


def _periodic(prefix):
    F = re.search(r"F = \{([^}]*)\}", prefix).group(1)
    return _periodic_covers(tuple((int(a),int(b)) for a,b in re.findall(r"\((\d),(\d)\)", F)))


_rules.update({"circulant-table": _circulant, "periodic-copies": _periodic})

def _flip_instance(prefix):
    assert "L = 04 05 14 24 59 69 79" in prefix and "R = 02 03 39 49 57 58 59" in prefix
    assert ("in order, 04, 05, 03, 02, 06, 07" in prefix or "08 16 17 18 26 35 36" in prefix)
    return _flip_data()


@lru_cache(None)
def _flip_data():
    from collections import deque
    size = 10
    diagonals = {str(i)+str(j) for i,j in combinations(range(size),2)
                 if j-i not in (1,size-1)}

    @lru_cache(None)
    def triangulate(i,j):
        if j == i+1:
            return (frozenset(),)
        out = []
        for h in range(i+1,j):
            sides = diagonals & {str(i)+str(h), str(h)+str(j)}
            out.extend(x | y | sides for x in triangulate(i,h) for y in triangulate(h,j))
        return tuple(out)

    def cross(d,e):
        a,b = d
        c,t = e
        return a<c<b<t or c<a<t<b

    vertices = triangulate(0,9)
    assert len(set(vertices)) == len(vertices) == 1430
    crossing = {d: {t for t in diagonals if cross(d,t)} for d in diagonals}
    graph = {}
    for T in vertices:
        out = {}
        for e in diagonals-T:
            lost = crossing[e] & T
            if len(lost) == 1:
                d, = lost
                out[d] = T-lost | {e}
        assert len(out) == 7
        graph[T] = out
    assert all(v in graph[w].values() for v in graph for w in graph[v].values())

    def replay(T, seq):
        for d in seq.split():
            T = graph[T][d]
        return T

    def bfs(target):
        todo, dist = deque([target]), {target:0}
        while todo:
            v = todo.popleft()
            for w in graph[v].values():
                if w not in dist:
                    dist[w] = 1+dist[v]
                    todo.append(w)
        assert len(dist) == len(vertices)
        return dist

    start = replay(frozenset("02 03 04 05 06 07 08".split()), "04 05 03 02 06 07")
    assert start == set("08 16 17 18 26 35 36".split())
    L, R = [frozenset(t.split()) for t in ("04 05 14 24 59 69 79","02 03 39 49 57 58 59")]
    x,y = bfs(L),bfs(R)
    assert x[start] == y[start] == 10
    @lru_cache(None)
    def budget(T,k):
        if not k:
            return max(x[T],y[T])
        return 1+min(budget(w,k-1) for w in graph[T].values())

    result = {}
    for d,b in (("17","18"), ("36","26"), ("18","17")):
        t = graph[start][d]
        assert x[t] == y[t] == 9 and not t & (L|R)
        assert [z for z,w in graph[t].items() if budget(w,0)<=8] == [b]
        s = graph[t][b]
        assert x[s] == y[s] == 8
        assert budget(t,0) == budget(t,1) == 9
        assert min(budget(w,0) for w in graph[s].values()) == (7 if d == "17" else 8)
        result[f"Remove diagonal {d}."] = 1+budget(t,2) <= 10
    common = replay(start,"17 18 08")
    assert common == set("06 16 26 35 36 68 69".split())
    assert replay(common,"35 36 26 16 46 06 68") == L
    assert replay(common,"16 26 06 36 35 69 68") == R
    return result


def _tetrahedron(prefix):
    masks = tuple(re.findall(r"(?m)^([01]{8})$", prefix))
    assert len(masks) == 5 and "t[(a−2b) mod 8]" in prefix
    return _tetra_data(masks)


@lru_cache(None)
def _tetra_data(masks):
    # Also check orthogonality independently in Z[z]/(z^4+1) at all 2016 pairs.
    def zero_factor(q,h):
        counts = Counter((8*x//h) % 8 for x in (0,)+q)
        return all(counts[i] == counts[i+4] for i in range(4))

    def zero(q):
        return any(zero_factor(q,h) for h in (2,4,8))

    I = tuple(product(range(8), repeat=2))
    def normalized(row, s, t):
        return [[row[a][b] ^ s[(a+b) % 8] ^ t[(a-2*b) % 8] for b in range(8)] for a in range(8)]

    def collapses(E):
        return all(E[a][b] == E[a%4][b%4] for a,b in I)

    def normal(v):
        return tuple(map(int, v))

    def xor(row,u,v):
        def pick(w):
            b = 3*(u-w) % 8
            return row[(u-b)%8][b]
        return pick(v)^pick(v+4)

    assignments = [(normal("0000"+s), normal("0000"+t)) for s,t in product(
        [f"{i:04b}" for i in range(16)], repeat=2)]
    out = {}
    marginal = set()
    prefixes = ("01111100 00110100 11000010", "01011110 00110100 11100000", "01111100 00010110 11100000")
    for j,data in enumerate(prefixes):
        row = list(map(normal, tuple(data.split()) + masks))
        marginal.add(tuple(map(sum,row)) + tuple(map(sum,zip(*row))))
        assert all(sum(row[a+i][b+k] for i,k in product((0,4),repeat=2))%2 == 0
                   for a,b in product(range(4),repeat=2))
        ok = [(s,t) for s,t in assignments if collapses(normalized(row,s,t))]
        if j == 1:
            assert [xor(row,u,0) for u in (0,2)] == [1,0]
        if j == 2:
            assert [xor(row,u,1) for u in (0,3)] == [0,1]
        if ok:
            assert ok == [(normal("00001011"),normal("00001010"))]
            E = normalized(row,*ok[0])
            points = [(a,b,a+b+4*E[a][b]) for a,b in I]
            assert all(zero(tuple(r-l for r,l in zip(x,y))) for x,y in combinations(points,2))
        out["Take " + data + "."] = bool(ok)
    assert len(marginal) == 1
    # Verify the reduced condition for all two-position inputs and bit values.
    for (a,b),(c,d) in combinations(I,2):
        for offset in (-4,0,4):
            assert zero((a-c,b-d,a+b-c-d+offset)) == (
                ((a-c)%4,(b-d)%4) != (0,0) or offset == 0)
    return out


_rules.update({"delayed-flips": _flip_instance, "tetrahedral-frequencies": _tetrahedron})

@lru_cache(None)
def _discharge():
    # A gap of 12 sides already suffices. With smaller gaps each proposal
    # forces u*a+v*b+w*c<=44, including faces with at most one distinct label.
    results = {}
    for u,v,w in ((24,12,7), (23,15,5), (22,15,6)):
        assert max(u,v,w) <= 44
        assert max(Fraction(x,y) for x,y in zip((6,4,2),(u,v,w))) * 44 < 18
        # Thus all d >= 30 are covered, regardless of the special caps.
        bounds = []
        for d in range(14,30,2):
            best = 0
            for a,b,c in product(*(range(1+44//x) for x in (u,v,w))):
                if (d<18 and a) or (d<16 and b):
                    continue
                rhs = (u*a+v*b+w*c) if a+b+c >= 2 else 0
                if rhs > 44:
                    continue
                # Enumerate every permitted count, independently of the greedy proof.
                for h in range(a, min(d, (3 if d==18 else 6)*a)+1):
                    for o in range(b, min(d-h, (4 if d==16 else 8)*b)+1):
                        for t in range(c, min(d-h-o, {14:5,16:6}.get(d,10)*c)+1):
                            g = d-h-o-t
                            if g<12 and 4*g >= rhs:
                                best = max(best,10*h+5*o+2*t)
            bounds.append(best)
        ok = all(peak <= 10*(d-12) for d,peak in zip(range(14,30,2),bounds))
        assert all(peak <= 10*(d-12) for d,peak in zip((14,16,18),bounds))
        if ok:
            assert bounds == [20,40,55,80,90,100,102,106]
            # Dropping the early cap for 14-faces would allow 11 marked sides.
            assert 4*(14-11) >= 2*w and 11*2>20
        elif u == 24:
            assert 4*(20-6-5) == u+v and 10*6+5*5 == bounds[3] > 80
        else:
            assert 4*(20-9) == 2*u and 10*9 == bounds[3] > 80
        results[f"Use coefficients ({u},{v},{w})."] = ok
    return results


def _face_gaps(prefix):
    assert "at most five" in prefix or "(14,10) five" in prefix
    return _discharge()


@lru_cache(None)
def _deletion():
    # Exponents in M^p sum U_(r,m)^q <= K/k^a.
    # The analytic argument reduces exactly to the powers below.
    rows = (
        ("Use M³ sum_m U_(2,m)² <= K/k².", 2, 3, 2, 2),
        ("Use M⁷ sum_m U_(8,m)⁴ <= K/k⁴.", 8, 7, 4, 4),
        ("Use M⁵ sum_m U_(6,m)³ <= K/k⁴.", 6, 5, 3, 4),
    )
    result = {}
    for text, r, p, q, a in rows:
        # Outer m, Holder between m's, then the block bound.
        power_M = 1 + Fraction(q-1,q) - Fraction(p,q)
        power_k = Fraction(a,q)
        assert r > 0 and power_M == 0
        result[text] = power_k > 1
        if power_k > 1:
            assert power_k == Fraction(4,3)
        else:
            # Rare all-or-none draws give U=w and D>=w/2 at every level.
            # M^p * M * (1/(k M^2))^q <= k^(-a).
            assert p+1 == 2*q and a == q
            # m>=2 gives (m-1)/(2(2m-1)) >= 1/6 by 2m-4>=0.
            assert 6*(2-1) == 2*(2*2-1) and 6>2*2
            # Exact boundary checks, including the smallest admissible pair.
            for k in range(1,6):
                M = 2**k
                moment = tail = Fraction(0)
                for m in range(M,2*M):
                    w = Fraction(1,k*m*m)
                    pmf = {0:w/2, 2*m:w/2, m:1-w}
                    assert sum(pmf.values()) == 1
                    assert sum(n*z for n,z in pmf.items()) == m
                    assert (1-w)*Fraction(m-1,2*(2*m-1))+w/2 >= Fraction(1,6)
                    U = sum(z*abs(1-Fraction(n,m))**r for n,z in pmf.items())
                    assert U == w
                    moment += U**q
                    tail += m*sum(z*Fraction(1,2**n) for n,z in pmf.items())
                assert M**p*moment <= Fraction(1,k**a)
                assert tail >= Fraction(1,4*k)
    return result


def _shells(prefix):
    assert "m separate frequency shells" in prefix or "m shells." in prefix
    return _deletion()


_rules.update({"face-gaps": _face_gaps, "correlated-deletion": _shells})
