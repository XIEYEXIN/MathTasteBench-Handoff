"""Rebuild the v5.1 research pool, adjudication and paired CLI scores offline."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product, permutations, combinations
from math import comb
from pathlib import Path
import argparse
import gzip
import json
import re

import fifth as f
import fifth_results as fr
from fifth import ORDERS, digest, encode, obj, require

OUT = f.D.parent / "v5_1" / "research.json"
SOL = "gpt-5.6-sol"
REVIEWER = "gpt-6.2-sol"
LABELS = "ABC"
# Bind each mathematical checker to its registered wording, option order, and source.
REGISTRATIONS = {
    "s51a1": "efad17af16929afad8047d418e8664564cb4bdcba8df1d9b335f87916beebafa",
    "s51b1": "a05eb58401e7db037f1e36991c87f965dffae4e90883e984f0b088cab679055a",
    "s51c1": "2244f001a59f91b11459dababae16ebc5f377d892714dc5d19463d58beffe459",
    "s51d1": "ea69365d302dd51ea23a02ea64cc72315927f3f8abbf9dc1e06f9c6fe75f4021",
    "s51e1": "0959ec98614a666786aea1d00353f9c59b55fc966cafc2057f200cd7554bfba4",
}


def signature(x):
    return digest(encode(x))


def card(a, i, view="full"):
    """Two variants share all but one premise. Do not expose the internal identifiers."""
    prefix = [a["opening"][i], *a["history"], a["task"]]
    if view == "short":
        prefix = [prefix[0], a["recap"], prefix[-1]]
    elif view == "neutral":
        prefix.insert(-1, a["neutral"])
    elif view == "trim":
        prefix = [prefix[0], *a["history"], prefix[-1]]
        j, sentence = a["trim"]
        require(prefix[j].count(sentence) == 1, a["name"])
        prefix[j] = prefix[j].replace(sentence, "", 1).strip()
    elif view in ("boards", "bound"):
        require(a["name"] == "tiles", "Diagnostic must not cross families")
        hints = {
            "boards": ("An archive of successful removals without a signed entry or column margins "
                       "contains these two layouts. Each space separates rows, and each digit names "
                       "a removed column in that row.\n"
                       "5 27 47 16 38 56 24\n4 27 25 38 16 34 57\n"
                       "The archive need not be complete."),
            "bound": ("You may use this necessary inequality, valid for every legal layout with these "
                      "row counts. Keep the original coordinates if the signed cell lies "
                      "in column 2, and mirror left to right if it lies in column 7. In the resulting "
                      "coordinates, writing c_j for the removed count of column j, one has "
                      "206 ≤ 180 + 2 c_2 + 19 c_3 + c_4. The original logs still use the original "
                      "column order.")}
        prefix.insert(-1, hints[view])
    elif view == "stem":
        prefix = []
    else:
        require(view == "full", view)
    return dict(id="next-"+a["name"]+"-"+str(i), source=a["source"], problem_id=a["problem_id"],
                subject=a["subject"], problem=a["problem"], prefix="\n\n".join(prefix),
                options=a["options"], gold=a["gold"][i], preference_evidence=a["preference_evidence"])


def projection():
    """Polynomial positivity by exact Bernstein conversion and explicit two-plane blocks."""
    F = (2, 4, -10, -8, 8)
    G = [(-1, -8, 3, 11, -1), (-1, -5, 11, -3, 6), (-2, -10, -2, 5, -8)]
    def eval_at(poly, x):
        return sum(v*x**i for i, v in enumerate(poly))
    def min_bernstein(poly, n):
        # On [(j/n), (j+1)/n] set x=(j+s)/n. Then expand s^k in B_{i,4}(s).
        coefs = []
        for j in range(-n, n):
            q = [sum(v*comb(i, k)*Q(j, n)**(i-k)/n**k
                     for i, v in enumerate(poly) if i >= k) for k in range(5)]
            coefs.extend(sum(q[k]*Q(comb(i, k), comb(4, k)) for k in range(i+1)) for i in range(5))
        return min(coefs)
    S = [Q(0), Q(-1, 2), Q(1, 2)]
    fail = {(0, 0): ([Q(-1, 2), Q(1, 4), Q(3, 4)], [49, 28, 36]),
            (0, 2): (S, [6, 17, 1]), (1, 0): (S, [141, 94, 10]), (1, 1): (S, [3, 2, 8])}
    result = []
    for c in (0, 1):
        base = (F[0]-c, *F[1:])
        valid = []
        for j, g in enumerate(G):
            co = [(1-2*c)*(x+y) for x, y in zip(base, g)]
            low = min_bernstein(co, 2+2*c)
            if low > 0:
                require(low == [Q(3, 32), Q(43, 256)][c], "Bernstein margin")
                valid.append(j)
                continue
            pts, weights = fail[c, j]
            require(all(abs(t) < 1 and w > 0 for t, w in zip(pts, weights)), "Interior")
            for poly in [base, g]:
                require(sum(w*(1-x*x)*eval_at(poly, x) for x, w in zip(pts, weights)) == 0, "Trace")
        result.append(valid)
    return result


def moments():
    """Check positive Hölder certificates and matching concentration counterexamples."""
    common = [(6, 0, 5), (0, 6, 4), (3, 4, 1), (6, 1, 3)]
    opts = [(1, 4, -4), (2, 1, -2), (5, 1, -3)]
    fail = {(0, 0): (16, -27, 0, 23), (0, 1): (0, 1, 3, 1),
            (1, 1): (-3, 12, 28, 11), (1, 2): (-5, 9, 14, 10)}
    result = []
    for c in (0, 1):
        valid = []
        for j, opt in enumerate(opts):
            bounds = common+[(c, 2-c, -1), opt]
            if (c, j) in fail:
                a, b, t, den = fail[c, j]
                require(t >= 0 and all(a*x+b*y-t <= den*z for x, y, z in bounds), "Moment bound")
                require(2*a+2*b-t >= -den, "Divergent power")
            else:
                w = [(2, 7, 4), (3, 7, 5)][c]
                terms = [bounds[2+c], *bounds[-2:]]
                point = [Q(sum(a*b for a, b in zip(w, col)), sum(w)) for col in zip(*terms)]
                require(point[:2] == [2, 2] and point[2] == [Q(-17, 13), Q(-6, 5)][c] < -1,
                        "Interpolation")
                valid.append(j)
        result.append(valid)
    return result


def extensions():
    """Backwards DP on pending facts. A separate union-of-chains check uses no DP states."""
    def parents(m):
        return [p for p in range(1, m) if m <= 2*p and (p-1).bit_length()+1 == (m-1).bit_length()]
    @lru_cache(None)
    def chains(m):
        if m == 1:
            return (frozenset(),)
        return tuple(path | {m} for p in parents(m) for path in chains(p))
    @lru_cache(None)
    def dp(todo, fixed):
        m = max(todo)
        if m == 1:
            return 0
        return 1+min(dp((todo-{m}) | {p}, fixed) for p in parents(m) if dict(fixed).get(m, p) == p)
    def costs(p, q=None):
        roots = [(17, 5), (15, 25), (13, 9), (24, 6), (32, 26)]
        fixed = ((18, p),) if q is None else ((18, p), (p, q))
        base = frozenset(dict(fixed))
        out = []
        for a, b in roots:
            cost = dp(frozenset((18, a, b)), fixed)
            other = min(len(base | u | v | w) for u, v, w in
                        product(chains(q or p), chains(a), chains(b)))
            require(cost == other, "Proof-sharing disagreement")
            out.append(cost)
        return out
    action = (11, 13, 9)
    require(set(action) <= set(parents(18)), "Invalid start")
    immediate = [sum(costs(p)) for p in action]
    late = [[sum(costs(p, q)) for q in parents(p)] for p in action]
    require(immediate == [36, 35, 34] and late == [[39, 39, 37], [37, 35], [38, 38, 38, 36]],
            ("Timing counterfactual", immediate, late))
    return minima((immediate, list(map(min, late))))


def minima(rows):
    return [[i for i, v in enumerate(r) if v == min(r)] for r in rows]


CERT = {"pebble": projection, "slope": moments, "ladder": extensions}


def alternating():
    """Label-preserving mutation test, enumerating all degree-compatible maps."""
    def crossings(word):
        require(all(word.count(a) == 2 for a in word), "Bad chord")
        return {a: {b for b in word if word[word.index(a)+1:word.rindex(a)].count(b) == 1}
                for a in sorted(set(word))}
    x = crossings("dabcglmfnehjklbcadingmejfkih")
    y = crossings("NDFAJGCBIDHENMKALJBFGHCILKME")
    def profile(g, u):
        return (tuple(sorted(len(g[v]) for v in g[u])),
                sum(b in g[a] for a, b in combinations(g[u], 2)))
    require(len({profile(x, i) for i in "ekm"} | {profile(y, j) for j in "GIJ"}) == 1, "Local cue")
    def extend(m):
        if len(m) == len(x):
            yield dict(m)
            return
        a = min(set(x)-set(m), key=lambda v: (sum(len(y[b]) == len(x[v]) for b in y), v))
        for b in sorted(set(y)-set(m.values())):
            if len(y[b]) == len(x[a]) and all((u in x[a]) == (v in y[b]) for u, v in m.items()):
                yield from extend({**m, a: b})
    maps = list(extend({}))
    require(len(maps) == 4 and dict(zip(sorted(x), "MNEKGBAHDCILJF")) in maps, "Chord maps")
    # A correct label can still cite a false degree. Check both claims from the full-view pair.
    require(len(y["F"]) == len(y["B"]) == 10 and profile(y, "F")[1] == profile(y, "B")[1] == 28,
            "Decoy degree")
    require(dict(zip(sorted(x), "KNEMGBAHDCILJF")) in maps, "Rotated certificate")
    return [[i for i, b in enumerate("JIG") if any(m[u] == b for m in maps)] for u in "em"]


def forcing():
    """Adversarial one-fill variant. Check both exact cost and bounded reachability."""
    V = frozenset(range(12))
    edges = [(0, 1), (0, 3), (0, 4), (1, 2), (1, 3), (1, 9), (1, 11),
             (2, 6), (2, 7), (2, 10), (3, 8), (4, 5), (4, 6), (6, 11), (7, 10), (8, 11), (9, 11)]
    adj = {i: {q for a, b in edges for p, q in [(a, b), (b, a)] if p == i} for i in V}
    @lru_cache(None)
    def moves(s):
        rem = V-s
        def force(u):
            return frozenset(v for a in s if len(adj[a] & u) == 1 for v in adj[a] & u)
        parts, unseen = [], set(rem)
        while unseen:
            c = {min(unseen)}
            while True:
                new = c | (set.union(*(adj[u] for u in c)) & rem)
                if c == new:
                    break
                c = new
            unseen -= c
            parts.append(c)
        queries = [(force(a), force(b), force(a | b)) for a, b in combinations(parts, 2)]
        return force(rem), [t for t in queries if all(t)]
    start = [frozenset([4, 7, u]) for u in (0, 11, 6)]
    require(all(not any(moves(s)) for s in start), "Shortcut before second commitment")
    costs = []
    for key in (3, 10):
        pay = {5, 8, 9, key}
        @lru_cache(None)
        def value(s, oracle=True):
            if s == V:
                return 0
            free, offers = moves(s)
            options = [value(s | {e}, oracle) for e in free]
            if oracle:
                options.extend(max(min(value(s | {e}) for e in reply) for reply in offer)
                               for offer in offers)
            options.extend(1 + value(s | {e}, oracle) for e in pay-s)
            return min([99]+options)
        @lru_cache(None)
        def win(s, budget):
            if s == V:
                return True
            free, offers = moves(s)
            return (any(win(s | {u}, budget) for u in free)
                    or any(all(any(win(s | {u}, budget) for u in reply) for reply in offer)
                           for offer in offers)
                    or bool(budget and any(win(s | {u}, budget-1) for u in pay-s)))
        row = [value(s) for s in start]
        for s, optimum in zip(start, row):
            require(value(s, False) == 2 and win(s, optimum) and not win(s, optimum-1), "Budget")
        require(all(win(s | {e}, 0) == (optimum == 1 and e == key)
                    for s, optimum in zip(start, row) for e in pay), "Second move")
        costs.append(row)
    require(costs == [[1, 2, 2], [2, 2, 1]], "Forcing valuation")
    return minima(costs)


def column_bound():
    """One integer inequality excludes the four distractors, including after reflection."""
    weights = {
        "H": {11: 5, 12: 10, 14: 17, 22: 3, 23: 5, 33: 5, 34: 17, 42: 1, 51: 1},
        "V": {11: 14, 13: 15, 16: 5, 17: 8, 18: 14, 33: 17},
        "D": {11: 13, 12: 10, 13: 7, 14: 1},
        "A": {17: 1, 18: 1, 36: 2, 37: 1}}
    sums = Counter({(3, 2): 33})
    total = 33
    for key, (dr, dc) in zip("HVDA", [(0, 1), (1, 0), (1, 1), (1, -1)]):
        for start, coeff in weights[key].items():
            row, col = divmod(start, 10)
            total += coeff
            for i in range(5):
                r, c = row+dr*i, col+dc*i
                require(1 <= r <= 7 and 1 <= c <= 8 and coeff > 0, "Invalid window")
                sums[r, c] += coeff
    rows = (32, 14, 31, 14, 15, 0, 0)
    cols = (0, 2, 19, 1, 0, 0, 0, 0)
    require(total == 206 and all(sums[r+1, c+1] <= rows[r]+cols[c]
                                 for r in range(7) for c in range(8)), "Invalid dual bound")
    require(rows[0]+2*sum(rows[1:])+2*cols[1]+cols[2]+2*cols[3] == 205, "No contradiction")
    return total


def lines_of_five():
    """Enumerate all hitting sets consistent with both margins. Keep slope relaxations."""
    columns = [(2, 2, 1, 2, 2, 1, 2, 1), (1, 2, 1, 2, 2, 2, 2, 1), (1, 2, 2, 2, 2, 1, 2, 1)]
    rows = (1, 2, 2, 2, 2, 2, 2)
    def segments(a, b):
        return [{8*(r+i*a)+c+i*b for i in range(5)} for r in range(7) for c in range(8)
                if 0 <= r+4*a < 7 and 0 <= c+4*b < 8]
    hor, vert, pos, neg = [segments(a, b) for a, b in [(0, 1), (1, 0), (1, 1), (1, -1)]]
    require(list(map(len, (hor, vert, pos, neg))) == [28, 24, 12, 12], "Windows")
    menu = [[set(p) for p in combinations(range(i*8, i*8+8), number)
             if all(set(p) & w for w in hor if min(w)//8 == i)] for i, number in enumerate(rows)]
    def boards(c, anchor, windows):
        def walk(i, marked, remaining):
            if i == 7:
                yield frozenset(marked)
                return
            for r in menu[i]:
                if i == 2 and anchor not in r:
                    continue
                left = tuple(n - int(8*i+j in r) for j, n in enumerate(remaining))
                if min(left) < 0 or max(left) > 6-i:
                    continue
                u = marked | r
                if all(u & w for w in due[i]):
                    yield from walk(i+1, u, left)
        due = [[w for w in windows if max(w)//8 == i] for i in range(7)]
        return walk(0, set(), c)
    # Independently obtained by branching on the smallest unsatisfied margin and
    # propagating forced cells. Check the exact sets, not just the optimal column.
    witnesses = {17: {"4 27 25 38 16 34 57", "5 27 24 16 38 35 47"},
                 22: {"4 27 57 38 16 46 25", "5 27 47 16 38 56 24"}}
    out = []
    for z in [17, 22]:
        counts = []
        for c in columns:
            for slope in (pos, neg):
                require(next(boards(c, z, vert+slope), None) is not None, "Relaxed margins")
            hit = list(boards(c, z, vert+pos+neg))
            if hit:
                enc = {" ".join("".join(str(j+1) for j in range(8) if 8*i+j in b)
                                for i in range(7)) for b in hit}
                require(enc == witnesses[z], "Independent boards disagree")
            for b in hit:
                require(len(b) == 13 and z in b and all(w & b for w in hor+vert+pos+neg), "Coverage")
                require(tuple(sum(p % 8 == j for p in b) for j in range(8)) == c, "Column counts")
                require(all(any(p not in b and (p//8+a*(p % 8)) % 5 == d for p in range(56))
                            for a in (2, 3) for d in range(5)), "Periodic shortcut")
            counts.append(len(hit))
        out.append(counts)
    require(out == [[0, 0, 2], [0, 2, 0]], "Margin counts")
    column_bound()
    good = [[i for i, n in enumerate(z) if n] for z in out]
    for k, direction in enumerate([1, -1]):
        oriented = [c[::direction] for c in columns]
        require(all(max(c) <= 2 for c in oriented) and
                [j for j, c in enumerate(oriented) if c[2] == 2] == good[k], "Dual and primal disagree")
    return good


def aggregated_flow():
    """One-dimensional nullspaces after dropping zero cycle edges, using signed minors."""
    edges = [(1, 0), (2, 0), (0, 3), (3, 4), (5, 1), (6, 5), (6, 7), (0, 8)]
    common = ["0247", "0123", "0148", "0178", "1346"]
    def cut(code):
        s = set(map(int, code))
        return tuple(int(v in s)-int(u in s) for u, v in edges)
    @lru_cache(None)
    def det(a):
        if not a:
            return 1
        return sum((1-2*(j % 2))*v*det(tuple(r[:j]+r[j+1:] for r in a[1:]))
                   for j, v in enumerate(a[0]) if v)
    result = []
    for row in ("0467", "0457"):
        good = []
        for j, candidate in enumerate(("1257", "0257", "0278")):
            m = list(map(cut, common+[row, candidate]))
            kernel = [(1-2*(i % 2))*det(tuple(r[:i]+r[i+1:] for r in m)) for i in range(8)]
            require(any(kernel) and all(sum(u*v for u, v in zip(r, kernel)) == 0 for r in m), "Cofactors")
            if min(kernel) < 0 < max(kernel):
                good.append(j)
            else:
                require(sum(v != 0 for v in kernel) >= 5, "Local obstruction")
        result.append(good)
    return result


CERT.update({"weave": alternating, "orchard": forcing, "tiles": lines_of_five, "banks": aggregated_flow})


def oblique_lines():
    """Gaussian integer arithmetic. Compare all six coefficients and exhibit counterexamples."""
    # All intermediate real and imaginary components have magnitude below 2**30.
    u, v, w = 7-2j, 2+1j, -1+3j
    pairs = [(-13-9j, 5-10j), (5-15j, 11+2j), (-15-5j, 2-11j)]
    conj = complex.conjugate
    out = []
    for t, s in [(2, 3-4j), (-3, 4+3j)]:
        require(s*(1-t*1j) == -5*(1+t*1j) and s*conj(s) == 25, "Direction ratio")
        # Coefficients of ab,ac,ad,bc,bd,cd after clearing denominators.
        left = [25*u, 25*v, 25*w, 5*s*conj(w), 5*s*conj(v), 5*s*conj(u)]
        k = -v+1j*w
        num, den = -(5*k-1j*s*conj(u)), 5*u-1j*s*conj(k)
        require(den and num*conj(num) == den*conj(den) and
                num not in [den, -den, 1j*den], "Distinct cyclic points")
        terms = [num, -den, 1j*den, -num, 1j*num, -1j*den]  # a=1, b=num/den, c=-1, d=i
        def zero(row):
            return sum(x*y for x, y in zip(terms, row)) == 0
        require(zero(left), "First perpendicular")
        good = []
        for i, (p, q) in enumerate(pairs):
            right = [25*u, s*conj(q), s*conj(p), 5*p, 5*q, 5*s*conj(u)]
            require(zero(right) == (right == left), "Spurious perpendicular")
            if right == left:
                good.append(i)
        out.append(good)
    return out


CERT.update({"pedal": oblique_lines})


def extrapolation():
    """Enclose the entire interval, with simultaneous extremizers for failed implications."""
    from math import isqrt

    def h(x, up):
        n = 10**6
        y = (x*x-1)*n*n
        k = isqrt(y.numerator//y.denominator)
        require(k*k <= y < (k+1)**2, "Bad radical interval")
        return x + Q(k+int(up), n)

    require(2404**1024 > 4*2400**1024, "Extremal witness")
    out = []
    for r, tests, upper in [(3, [None, 117, 141], 2339), (4, [223, 191, None], 2380)]:
        good = []
        for i, (left, right) in enumerate([(Q(4, 5), Q(11, 7)), (Q(4, 3), Q(17, 15)), (1, Q(7, 5))]):
            c, d = Q(2)/left, Q(2)/(right-1)
            def base(a, b, up):
                return h(1+c*Q(a, 256), up)**r * h(1+d*Q(256-b, 256), up)**(5-r)
            require(max(base(u, u, True) for u in (0, 256)) < 2400 < base(256, 0, False),
                    "Endpoint control")
            if tests[i] is None:
                require(max(base(j+1, j, True) for j in range(256)) < upper, "Gap not covered")
                good.append(i)
            else:
                require(base(tests[i], tests[i], False) > 2404, "Counterexample")
        out.append(good)
    return out


CERT.update({"gap": extrapolation})


def sparse_pivots():
    """Compare path-based dynamic programming to exhaustive direct elimination."""
    left, interface, numbered = (3, 5, 6, 7, 8, 9), (4, 10, 1), set(range(11))
    past = (11, 15, 14, 13, 16, 12)  # p,u,s,r,v,q
    graph = {(0, 10), (1, 3), (1, 5), (2, 4), (4, 7), (5, 7), (5, 8), (6, 9), (7, 10),
             (11, 12), (12, 13), (15, 16), (0, 11), (3, 11), (9, 12), (2, 13), (2, 14),
             (3, 14), (8, 14), (6, 15), (8, 16)}

    def direct(edges, w):
        neighbors = sorted(a+b-w for a, b in edges if w in (a, b))
        delta = set(combinations(neighbors, 2)) - edges
        return {e for e in edges if w not in e} | delta, len(delta)

    @lru_cache(None)
    def paths(done):
        remain = numbered - done
        reached = set()
        for a in remain:
            q, visit = [a], {a}
            while q:
                w = q.pop()
                for u, v in graph:
                    if w not in (u, v):
                        continue
                    t = u+v-w
                    if t in remain:
                        if a < t:
                            reached.add((a, t))
                    elif t not in visit:
                        q.append(t)
                        visit.add(t)
        return reached
    start = paths(frozenset())
    require(start == {(0, 2), (0, 3), (0, 9), (0, 10), (1, 3), (1, 5), (2, 3), (2, 4), (2, 8),
                      (2, 9), (3, 8), (3, 9), (4, 7), (5, 7), (5, 8), (6, 8), (6, 9), (7, 10)},
            "Checkpoint graph")
    for order in (past, past[::-1]):
        edges = graph
        for w in order:
            edges = direct(edges, w)[0]
        require(edges == start and len(edges) == 18, "Original pivots")
    costs = []
    for u, v in ((0, 2), (2, 0)):
        @lru_cache(None)
        def best(done):
            if done == numbered:
                return 0
            k = len(done)+1
            choices = {4: {u}, 7: {v}}.get(k, set(left) if k < 7 else numbered) - done
            return min(len(paths(done | {i}) - paths(done)) + best(done | {i}) for i in choices)
        row = []
        for first in interface:
            low, count = [99]*11, 0
            for a, b, c, d in permutations(left, 4):
                prefix = (first, a, b, u, c, d, v)
                g, cost = start, 0
                for k, w in enumerate(prefix):
                    g, add = direct(g, w)
                    cost += add
                    low[k] = min(low[k], cost)
                for tail in permutations(numbered-set(prefix)):
                    count += 1
                    h, total = g, cost
                    for k, w in enumerate(tail, 7):
                        h, add = direct(h, w)
                        total += add
                        low[k] = min(low[k], total)
            require(count == 8640 and low[:6] == [1, 2, 3, 6, 8, 8 if first == 1 else 9], "Prefix")
            require(low[-1] == 1 + best(frozenset({first})), "Pivot optimum")
            row.append(low[-1])
        costs.append(row)
    require(costs == [[9, 10, 10], [10, 9, 10]], "Reserved order")
    return minima(costs)


CERT.update({"pivot": sparse_pivots})


def involutions():
    """Verify the singleton obstruction and block construction with rational squared entries."""
    logs = [(2, 9, 5, 9, 2), (7, 6, 1, 7, 6), (2, 7, 2, 9, 7)]
    out = []
    for a, b in ((Q(1, 2), Q(3, 10)), (Q(3, 10), Q(3, 10))):
        lo, hi = (a-b)**2, (a+b)**2
        good = []
        for i, seq in enumerate(logs):
            freq = Counter(Q(k, 25) for k in seq)
            require(sum(seq) == 27 and all(lo <= x <= hi and x < 1 for x in freq), "Local bounds")
            # The non-real eigenvalues of an orthogonal matrix occur in conjugate pairs.
            if any(n % 2 and lo < x < hi for x, n in freq.items()):
                continue
            for x, n in freq.items():
                if n % 2:
                    require((a+(b if x == hi else -b))**2 == x, "Singleton")
                if n >= 2:
                    c = (x-a*a-b*b)/(2*a*b)
                    s2 = 1-c*c
                    require(s2 >= 0 and (a+b*c)**2 + b*b*s2 == x, "Reflection pair")
                # On each equal-value block M^2=xI and N=sqrt(1-x)I.
                require(1-x > 0, "Completion")
            good.append(i)
        out.append(good)
    return out


CERT.update({"mirror": involutions})


def reciprocal_readings():
    """Use exact isolating intervals for the only feasible sum and for the cubic discriminant."""
    def check(x, y):
        def R(t, Y, p, z):
            return (Y-3+(2-Y)*t*p+(Y-1)*t*t*(z*z-3)/2)/(Y*t**3)
        def difference(p):
            return R(Q(1, 3), x, p, p)-R(Q(1, 2), y, p, p)
        a, b = Q(2), Q(3)
        require(difference(a)*difference(b) < 0 and difference(b)*difference(5) < 0, "Root count")
        for _ in range(60):
            u = (a+b)/2
            if difference(u) == 0:
                a = b = u
                break
            if difference(a)*difference(u) < 0:
                b = u
            else:
                a = u
        q, B = (a*a-3)/2, (b*b-3)/2
        r, C = R(Q(1, 3), x, b, a), R(Q(1, 3), x, a, b)
        require(0 < r <= C < 1 and q > 0 and q*q >= 3*b*C, "Local moment conditions")
        def positive(p, q, r):
            return p*p*q*q + 18*p*q*r
        def negative(p, q, r):
            return 4*q**3 + 4*p**3*r + 27*r*r
        return positive(a, q, r)-negative(b, B, C), positive(b, B, C)-negative(a, q, r)
    out = []
    for x, floors in [(Q(111, 25), [-13, 378, -81]), (Q(112, 25), [4, -85, -14])]:
        good = []
        for i, y in enumerate((Q(31, 5), Q(9), Q(61, 10))):
            lo, hi = check(x, y)
            require(floors[i] < 1000*lo <= 1000*hi < floors[i]+1, "Discriminant interval")
            if lo > 0:
                good.append(i)
        out.append(good)
    require(check(Q(9, 2), Q(61, 10))[0] > 0, "Isolated reading")
    return out


CERT.update({"readings": reciprocal_readings})


def path_ranks():
    """Enumerate the multiset of seven colored paths using actual successor maps."""
    from itertools import combinations_with_replacement
    options = [(3, 3), (2, 4), (3, 4)]
    types = [s+str(n) for s in "RB" for n in range(1, 10)]
    def evaluate(parts):
        colors, edges, tally = {}, {}, 0
        for path, label in enumerate(parts):
            n = int(label[1])
            color = [(int(label[0] == "B")+i) % 2 for i in range(n)]
            tally += color.count(0)*color.count(1)
            for i in range(n):
                colors[path, i] = color[i]
                if i:
                    edges[path, i-1] = (path, i)
        data = []
        for side in (0, 1):
            image = {k for k in colors if colors[k] == side}
            ranks = []
            for _ in range(5):
                ranks.append(len(image))
                image = {edges[k] for k in image if k in edges}
            data.append(ranks)
        return list(zip(*data)), tally

    fixed = [(14, 14), (11, 10), (7, 8), (5, 4)]
    all_logs, relaxed = defaultdict(set), defaultdict(set)
    for lengths in combinations_with_replacement(range(1, 10), 7):
        if sum(lengths) != 28:
            continue
        for starts in product("BR", repeat=7):
            if any(i == j and a > b for i, j, a, b in zip(lengths, lengths[1:], starts, starts[1:])):
                continue
            values, tally = evaluate([a+str(b) for a, b in zip(starts, lengths)])
            if values[:3] == fixed[:3] and values[-1] in options:
                relaxed[values[-1]].add(tally)
                if values[3] == fixed[3]:
                    all_logs[values[-1]].add(tally)
    require(all({35, 37} <= relaxed[k] for k in options), "Marginal checks")
    require([all_logs[k] for k in options] == [{33, 34, 35, 36}, {33, 34, 36}, {36, 37}], "Ranks")
    for code, tally, pair in [("R1 R3 R3 B3 B3 R6 B9", 37, (3, 4)),
                              ("R1 R3 B3 B3 R4 R6 B8", 35, (3, 3))]:
        require(evaluate(code.split()) == (fixed+[pair], tally), "Path witness")
    # Explicit witnesses for the four contested relaxations. Only rank at step 3 is free.
    for tally, pair, code in [(35, (2, 4), "R1 R2 R3 R4 B4 B7 B7"),
                              (35, (3, 4), "R1 R2 R2 R5 B5 B6 B7"),
                              (37, (2, 4), "R1 R2 R3 R4 B4 B5 B9"),
                              (37, (3, 3), "R1 R2 B3 R4 B4 R5 B9")]:
        values, score = evaluate(code.split())
        require(values[:3] == fixed[:3] and values[3] != fixed[3] and
                values[4] == pair and score == tally, "Relaxed witness")
    return [[i for i, k in enumerate(options) if t in all_logs[k]] for t in (37, 35)]


CERT.update({"chains": path_ranks})


def trial_projections():
    """Fixed spectra and multiplicities versus universal exclusion with the same tests."""
    require(projection()[0] == [1], "Universal trace test")
    traces = [(128, -48, 48), (-64, 111, -141), (-128, 66, -354), (-64, 240, -36)]
    def zero(multiplicities, coeffs):
        return sum(k*v for k, v in zip(multiplicities, coeffs)) == 0
    trial = [(i, j, 24-i-j) for i in range(25) for j in range(25-i)
             if zero((i, j, 24-i-j), traces[0])]
    require(trial == [(0, 12, 12), (6, 17, 1)], "Calibration")
    solutions = [[counts for counts in trial if zero(counts, z)] for z in traces[1:]]
    require(solutions == [[], [(6, 17, 1)], []], "Trial")
    require(all(zero((15, 156, 116), v) for v in traces[:2]), "Additional unrestricted example")
    return [[2], [1]]  # old B is now C, old C is now B


def constant_blocks():
    """Distinguish blockwise existence from a bound for all possible concentrations."""
    require(moments()[0] == [2], "Universal estimate")
    # The failure for the old A (now B) uses the whole block, with no concentration.
    require(Q(2*16-2*27, 23) == Q(-22, 23) > -1, "Divergence")
    # For C, constants give <X²Y²> = <X²Y> sqrt(<Y²>), unlike the sparse example.
    require(-2-Q(1, 2) < -1 and 2*1-3 == -1, "Constancy matters")
    return [[1], [0]]


CERT.update({"panes": trial_projections, "blocks": constant_blocks})


def verify_answers(a):
    decisions = CERT[a["name"]]()
    for i, good in enumerate(decisions):
        require(len(good) == 1, "Tie or no valid action")
        key = LABELS[good[0]]
        require(a["gold"][i] == key and a["rival"][i] != key, "Witness or rival")
        q = card(a, i)
        for order in permutations(q["options"]):
            shown = dict(zip(LABELS, order))
            accept = {letter for letter in LABELS if LABELS.index(shown[letter]) in good}
            require(accept == {LABELS[order.index(key)]}, "Permuted witness")
    require(len(decisions) == 2 and decisions[0] != decisions[1], "Failed switch")


def cli_answer(q, order, view, reply):
    """Current Codex CLI only. Read the final assistant message and keep raw text separately."""
    def distinct(obj):
        if len(obj) != len(dict(obj)):
            raise ValueError("Duplicate key")
        return dict(obj)
    a = None
    if not reply.get("invalid"):
        try:
            a = json.loads(reply["raw"], object_pairs_hook=distinct)
        except ValueError:
            pass
    valid = (type(a) is dict and set(a) == {"reason", "answer"}
             and isinstance(a["reason"], str) and bool(a["reason"].strip())
             and isinstance(a["answer"], str) and a["answer"] in q["options"])
    s = f.score_choice(q, order, a["answer"] if valid else "", view)
    return dict(s, valid=valid)


def check_cli(q):
    """Exercise parsing separately from live results. No limit on reason length."""
    from evaluate_paired import rotate
    for order in ORDERS:
        shown = rotate(q) if order == "rotated" else q
        answer = next(k for k, s in shown["options"].items() if s == q["options"][q["gold"]])
        raw = json.dumps({"answer": answer, "reason": "one fact " * 1500})
        for view in ("full", "stem"):
            result = cli_answer(q, order, view, {"raw": raw})
            require(result["valid"] and result["restored"] == q["gold"] and
                    result["correct"] is (None if view == "stem" else True), "Mapping")
        for bad in [answer, raw[:-1], raw + raw, "text " + raw,
                    '{"answer":"A","reason":"x","answer":"B"}',
                    '{"reason":"   ","answer":"B"}', '{"reason":"x","answer":"D"}',
                    '{"reason":"x","answer":["A"]}', '{"reason":"x","answer":"a"}']:
            invalid = cli_answer(q, order, "full", {"raw": bad})
            require(not invalid["valid"] and not invalid["correct"], "Invalid CLI JSON")
        require(not cli_answer(q, order, "full", {"raw": raw, "invalid": True})["valid"],
                "Interrupted message")


def material(families):
    return {card(a, i)["id"]: (a, i) for a in families for i in range(2)}


PIVOT_VIEWS = ("swap", "repeat", "unlisted", "compact", "checkpoint")


def question(db, uid, view="full"):
    a, i = db[uid]
    if view not in PIVOT_VIEWS:
        return card(a, i, view)
    # The compressed view starts at the current graph. Others change only the late sentence.
    require(a["name"] == "pivot", "Reservation control")
    if view == "compact":
        return card(a, i, "short")
    q = card(a, i)
    src = "Rows 0 and 2 occupy steps 4 and 7 in their reserved order."
    require(q["prefix"].count(src) == 1, "Ambiguous substitution")
    first, second = (0, 2) if i == 0 else (2, 0)
    if view == "swap":
        dst = "Rows 2 and 0 occupy steps 4 and 7 in their reserved order."
    elif view in ("unlisted", "checkpoint"):
        dst = "The two reserved rows occupy steps 4 and 7 in their reserved order."
    else:
        dst = f"Row {first} occupies step 4 and row {second} occupies step 7 as reserved."
    prefix = q["prefix"].replace(src, dst)
    if view == "checkpoint":
        summary = a["recap"].split(" A pivot joins", 1)[0]
        require(summary.endswith("their two endpoints."), "Missing graph summary")
        prefix = prefix.replace("For the remainder number the steps", summary +
                                "\n\nFor the remainder number the steps", 1)
        require(prefix.count(summary) == 1, "Checkpoint not inserted")
    return dict(q, prefix=prefix)


LABEL_CONTROLS = ("alone", "permuted", "renamed")
REVIEWS = ("blind", "audit", *LABEL_CONTROLS, "clarified")


def clarify(q):
    """Post hoc review with explicit checks. Never replace original evidence or votes."""
    uid, proof = q["id"], q["preference_evidence"]
    if uid.startswith("next-mirror-"):
        src = "It must be 1 for the first allocation or 9 for the second in instrument units."
        require(proof.count(src) == 1, "Endpoint note")
        if uid.endswith("-0"):
            text = ("Here α=1/2 and β=3/10. In instrument units the endpoints are "
                    "25(α−β)²=1 and 25(α+β)²=16. Only record B has a singleton at an endpoint, 1.")
        else:
            text = ("Here α=β=3/10. In instrument units the endpoints are "
                    "25(α−β)²=0 and 25(α+β)²=9. Only record C has a singleton at an endpoint, 9.")
        proof = proof.replace(src, text)
    elif uid.startswith("next-chains-"):
        proof += (" Here are the remaining four witnesses with only the step-three test dropped. "
                  "For tally 35 and (2,4) use R1 R2 R3 R4 B4 B7 B7. For tally 35 and (3,4) use "
                  "R1 R2 R2 R5 B5 B6 B7. For tally 37 and (2,4) use R1 R2 R3 R4 B4 B5 B9. "
                  "For tally 37 and (3,3) use R1 R2 B3 R4 B4 R5 B9. Their step-three pairs "
                  "respectively are (5,5), (5,6), (5,5), (5,5). Paths on two vertices can appear "
                  "when the step-three restriction is removed.")
    elif uid.startswith("next-tiles-"):
        proof += (" A shorter exclusion certificate: mirror horizontally if the signed square is "
                  "(3,7), reversing the column record too. Notation rc:k means weight k on a window "
                  "starting at row r and column c. Rightward use 11:5 12:10 14:17 22:3 23:5 33:5 "
                  "34:17 42:1 51:1. Downward use 11:14 13:15 16:5 17:8 18:14 33:17. Down-right "
                  "use 11:13 12:10 13:7 14:1. Down-left use 17:1 18:1 36:2 37:1. The weighted "
                  "number of removed cells in these windows is at least 173. Add 33 times the "
                  "indicator of the signed square (now 3,2), obtaining at least 206. Each cell's "
                  "coefficient is at most its row weight (32,14,31,14,15,0,0) plus its column "
                  "weight (0,2,19,1,0,0,0,0). Hence 206 ≤ 180 + 2c₂ + 19c₃ + c₄. As all "
                  "columns have at most two removals, c₃=1 would give at most 205.")
    else:
        raise ValueError("No evidence amendment")
    return dict(q, preference_evidence=proof)


def display_card(db, uid, role):
    from evaluate_paired import rotate
    q = question(db, uid)
    if role == "clarified":
        return clarify(q)
    if role == "permuted":
        return rotate(q)
    if role == "renamed":
        return dict(q, options=dict(zip("XYZ", q["options"].values())),
                    gold="XYZ"[LABELS.index(q["gold"])])
    return q


def review_fields(raw, key, db, uid, role):
    displayed = display_card(db, uid, role)
    v = f.fields(raw, key, displayed, "audit" if role in ("audit", "clarified") else "blind")
    if role in LABEL_CONTROLS:
        back = {val: k for k, val in question(db, uid)["options"].items()}
        v["restored"] = back.get(displayed["options"].get(v.get("choice")))
    return v


def render(job, db, previous):
    if job["role"] in REVIEWS:
        code = job["code"]
        group = [display_card(db, k, job["role"]) for k in job["ids"]]
        old = None
        if job["role"] in ("audit", "clarified"):
            old = {f.card_key(code, uid): previous[code, uid] for uid in job["ids"]}
        return f.packet(group, code, "final", old)
    return fr.next_prompt(question(db, job["id"], job["view"]), job["order"])


def grade(job, db, reply, previous):
    role = job["role"]
    if role not in REVIEWS:
        return cli_answer(question(db, job["id"]), job["order"], job["view"], reply)
    code = job["code"]
    raw = "" if reply.get("invalid") else reply["raw"]
    result = {}
    for uid in job["ids"]:
        key = f.card_key(code, uid)
        if role == "blind":
            previous[code, uid] = f.keyed(raw, key)
        result[uid] = review_fields(raw, key, db, uid, role)
    return result


def source_check(a, cache):
    """Validate the exact source segment. The adapted text is not a literal transcript."""
    if a["source"] == "goedel":
        from lean_detour_source import render as transcript
        path = cache/"gs"/(a["trajectory_key"]+".gz")
        r = json.loads(gzip.decompress(path.read_bytes()))
        require(all(r[k] == v for k, v in a["source_record"].items()), "Wrong source metadata")
        require(r["key"] == a["problem_id"], "Wrong source")
        text = transcript(r["messages"])
    elif a["source"] == "aops":
        ref = a["source_record"]
        require(ref["source_problem_id"] == a["problem_id"] and ref["uuid"] == a["trajectory_key"],
                "AoPS source ID")
        with gzip.open(f.ROOT / ref["file"]) as stream:
            row = next(json.loads(line) for i, line in enumerate(stream) if i == ref["row_zero_based"])
        rec = row["record"]
        require(rec["source"] == "AoPS" and rec["uuid"] == ref["uuid"] and
                row["revision"] == ref["revision"] and row["source"] == ref["dataset"] and
                rec["metadata"]["problem_idx"] == a["problem_id"] and
                digest(rec["metadata"]["problem"]) == ref["problem_sha256"] == digest(a["origin_text"]),
                "AoPS source")
        text = rec["messages"][-1]["content"]
    elif a["source"] == "arxiv":
        ref = a["source_record"]
        path = cache.parent/"tmp/five27/papers51"/(a["trajectory_key"]+".pdf")
        require(digest(path) == ref["pdf_sha256"], "Wrong PDF")
        text = path.with_suffix(".txt").read_text("utf8")
        require(ref["version"] in text and ref["version"].startswith(a["trajectory_key"]), "Edition")
    elif a["source"] == "revision":
        ref = a["source_record"]
        row = fr.fs.hle_sources()["revision"][ref["row_zero_based"]]
        require(a["problem_id"] == row["id"] and digest(row["question"]) == ref["problem_sha256"],
                "HLE source")
        text = row["rationale"]
        for field, offset, excerpt in ref["route_anchors"]:
            require(row[field][offset:offset+len(excerpt)] == excerpt and
                    digest(row[field]) == ref[field+"_sha256"], "HLE evidence")
    else:
        raise ValueError("No source checker")
    require(len(text) == a["source_chars"] and digest(text) == a["sha256"], "Transcript")
    for index, start, end, excerpt in a["events"]:
        require(text[start:end] == excerpt and 0 <= start < end <= a["cut"], "Cut")
        if a["source"] == "goedel":
            require(text[:start].count("\n── message ")-1 == index, "Message")
        elif a["source"] == "arxiv":
            require(text[:start].count("\f")+1 == index, "Page")
    require(a["cut"] == max(e[2] for e in a["events"]), "Last anchor")


def validate(a, cache=None):
    require(list(a["options"]) == list(LABELS) and len(set(a["options"].values())) == 3, "Options")
    require(a["intent"] in f.AXES and a["split"] in ("development", "heldout"), "Design")
    require(a["level"] in (1, 2, 3) and len(a["opening"]) == 2, "Level")
    require(a["cut"] <= a["source_chars"], "Source length")
    if cache:
        source_check(a, cache)
    diagnostic = ["boards", "bound"] if a["name"] == "tiles" else []
    for view in ["full", "short", "trim", "neutral", "stem", *diagnostic]:
        q0, q1 = [card(a, i, view) for i in (0, 1)]
        if view == "stem":
            require(not q0["prefix"] and not q1["prefix"], "Masked history")
        else:
            x, y = a["opening"]
            require(q0["prefix"].count(x) == q1["prefix"].count(y) == 1 and
                    q0["prefix"].replace(x, y, 1) == q1["prefix"] and x != y, "Single factor")
        for q in (q0, q1):
            for order in ORDERS:
                old = f.prompt_for(q, order)
                prompt = fr.next_prompt(q, order)
                require(prompt.split("\n\n", 2)[2] == old.split("\n\n", 2)[2], "Prompt drift")
    verify_answers(a)


LOCKS = {  # SHA-256 of each pre-Sol manifest
    "hold-01": "976cbbfab834240fb707cf028691b51640e05cbaea83b1edef1c9cbd85a356e5",
    "hold-02": "10f6aa07018ff7c9ec58f596665d5577e741519b92f6ef2fed5092109cfec5d6",
}


def adjudicate(a, votes):
    """Use evidence votes alone, without any tested-model responses. Keep pairs intact."""
    rows = []
    for i in range(2):
        q = card(a, i)
        uid = q["id"]
        blind, audit = [votes[role, uid] for role in ("blind", "audit")]
        require(all(set(z) == set("xyz") for z in (blind, audit)), "Incomplete panel")
        def labels(rr, field):
            return [rr[k].get(field) for k in "xyz"]
        primary = f.majority(labels(audit, "primary"))
        secondary = f.majority([z["secondary"] for z in audit.values() if z.get("primary") == primary
                                and z.get("secondary") in list(f.AXES) and z["secondary"] != primary])
        risk = labels(audit, "risk")
        rivals = Counter(r for r in labels(audit, "rival") if r)
        rival = min(rivals, key=lambda k: (-rivals[k], k)) if rivals else None
        anchors = sorted((z["distance"] for z in audit.values() if z.get("anchor") and
                          not any(z["anchor"] in t for t in [q["problem"], *q["options"].values()])),
                         reverse=True)
        why = []
        if primary not in list(f.AXES):
            why.append("no majority")
        if not rival:
            why.append("missing rival")
        if set(risk) & {"TIE", "WRONG", "CUE", "GAP"}:
            why.append("objection")
        if risk.count("OK") < 2:
            why.append("insufficient evidence votes")
        rows.append(dict(id=uid, card_sha256=signature(q), gold=q["gold"], primary=primary,
                         secondary=None if secondary == "?" else secondary, rival=rival,
                         initial=labels(blind, "primary"), final=labels(audit, "primary"), risk=risk,
                         distance=anchors[1] if len(anchors) > 1 else None, exclude=why))
    if rows[0]["primary"] != rows[1]["primary"]:
        for row in rows:
            row["exclude"].append("different primary labels")
    return dict(name=a["name"], split=a["split"], rows=rows,
                eligible=not any(r["exclude"] for r in rows))


def locked_panel(ledger, votes, name, cohorts, batches, frozen_at):
    """Reconstruct the small held-out study, including exclusions and unscored plans."""
    import inspect
    from evaluate import answer
    from evaluate_paired import rotate
    regs = [c for c in ledger["cohorts"] if c["name"] in cohorts]
    require([c["name"] for c in regs] == cohorts, "Unknown or duplicate cohort")
    panels = [adjudicate(a, votes) for c in regs for a in c["families"] if a["split"] == "heldout"]
    ids = [q["id"] for h in panels if h["eligible"] for q in h["rows"]]
    jobs, plans = [], {}
    for b in ledger["batches"]:
        if b["name"] in batches:
            require(b["role"] == "locked" and b["created"] <= frozen_at, "Invalid manifest")
            plans[b["name"]] = b["sha256"]
            for r in b["records"]:
                j = r["job"]
                jobs.append((j["id"], j["order"]))
                require(all(u["started"] >= frozen_at for u in
                            r.get("failures", []) + ([r["reply"]] if "reply" in r else [])),
                        "Run started before lock")
    require(ids and list(plans) == batches and Counter(jobs) == Counter(product(ids, ORDERS)),
            "Incomplete held-out plan")
    code = [card, f.prompt_for, fr.next_prompt, rotate, answer, f.score_choice, cli_answer,
            grade, adjudicate, locked_panel]
    return dict(name=name, frozen_at=frozen_at, cohorts=cohorts, batches=batches, plans=plans,
                registered=[c["fingerprint"] for c in regs], panels=panels, ids=ids,
                model=SOL, effort="medium", orders=list(ORDERS), prompt=fr.NEXT_FORMAT,
                code_sha256=signature([inspect.getsource(fn) for fn in code]))


def verify(ledger, cache=None):
    require(ledger["digest"] == signature({k: a for k, a in ledger.items() if k != "digest"}), "Ledger")
    require(digest(f.D/"candidate.json") == fr.LOCK_HASH == ledger["v5_lock"] and
            digest(f.D/"external.jsonl") == ledger["prior_external"], "Previous lock")
    require(ledger["prompt"] == fr.NEXT_FORMAT, "Wrong prompt")
    old = {z["mother"] for z in obj(f.D/"candidate.json")["items"]}
    db, cohorts, prior = {}, {}, {}
    for c in ledger["cohorts"]:
        require(signature(c["families"]) == c["fingerprint"] == REGISTRATIONS.get(c["name"]),
                "Broken registration")
        sub = material(c["families"])
        require(len(sub) == len(c["families"])*2 and not set(db) & set(sub), "ID collision")
        require(c["name"] not in cohorts, "Cohort collision")
        for a in c["families"]:
            validate(a, cache)
            require(a["problem_id"] not in old, "Old task")
            if a["problem_id"] in prior:
                require(a["split"] == prior[a["problem_id"]], "Source crosses split")
            prior[a["problem_id"]] = a["split"]
        db.update(sub)
        cohorts[c["name"]] = (c["utc"], sub)
    require(cohorts.keys() == REGISTRATIONS.keys(), "Missing registration")
    for a, i in db.values():
        if "comparison" in a and i == 0:
            base, _ = db["next-"+a["comparison"]+"-0"]
            require(base["problem_id"] == a["problem_id"] and a["split"] == "development" and
                    sorted(a["intent_by_version"]) == ["B", "C"] and
                    set(base["options"].values()) == set(a["options"].values()),
                    "Unmatched objective comparison")
    check_cli(question(db, next(iter(db))))
    seen, prompts, previous, plans = set(), set(), {}, set()
    for filename in ("reviews.jsonl", "responses.jsonl", "external.jsonl"):
        for r in f.read(f.D/filename):
            for k in ("reply", "overlap"):
                if k in r:
                    seen.add(r[k]["agent"])
    votes, answers, use = defaultdict(dict), defaultdict(dict), Counter()
    remaining, counted = {}, 0
    for b in ledger["batches"]:
        name, role = b["name"], b["role"]
        require(name not in plans and role in (*REVIEWS, "dev", "control", "locked", "post", "contrast"), "Batch")
        plans.add(name)
        created, scope = cohorts[b["cohort"]]
        require(created <= b["created"], "Batch predates registration")
        review = role in REVIEWS
        require(b["model"] == (REVIEWER if review else SOL) and b["effort"] == "medium", "Model")
        jobs = [r["job"] for r in b["records"]]
        require(jobs and signature(jobs) == b["sha256"], "Plan")
        if review:
            planned = Counter((k, j["rater"]) for j in jobs for k in j["ids"])
            ids = set(scope) if role in ("blind", "audit") else {k for k, _ in planned}
            require(planned == Counter(product(ids, "xyz")), "Incomplete review panel")
        else:
            planned = Counter((j["id"], j["view"], j["order"]) for j in jobs)
            pairs = {(uid, view) for uid, view, _ in planned}
            if role in ("dev", "contrast"):
                require(pairs == {(k, "full") for k, (a, _) in scope.items()
                                  if a["split"] == "development"}, "Incomplete development panel")
            require(planned == Counter((k, v, o) for k, v in pairs for o in ORDERS),
                    "Incomplete or repeated order")
        for pos, row in enumerate(b["records"], 1):
            j = row["job"]
            require(j["num"] == pos and j["role"] == role and j["phase"] == "v51", "Position")
            if review:
                require(j["rater"] in "xyz" and j["code"].endswith(j["rater"]), "Reviewer")
                require(set(j["ids"]) <= set(scope) and
                        len({db[k][0]["problem_id"] for k in j["ids"]}) == len(j["ids"]), "Paired cards")
                if role in ("audit", "clarified"):
                    require(all((j["code"], k) in previous for k in j["ids"]), "No blind pass")
            else:
                uid, view, order = j["id"], j["view"], j["order"]
                require(uid in scope and order in ORDERS, "Unknown case")
                a, i = db[uid]
                require(a["split"] == ("heldout" if role in ("locked", "post") else "development"),
                        "Wrong split")
                if view == "full":
                    require(j["tokens"] == a["input_tokens"][i][ORDERS.index(order)], "Input size")
                require((role in ("control", "post")) == (view != "full"), "Protocol")
                require((role == "contrast") == ("comparison" in a), "Wrong diagnostic panel")
                if role == "post":
                    require(view in PIVOT_VIEWS and a["name"] == "pivot", "Post-lock diagnostic")
                    prior_rows = [z for old_batch in ledger["batches"] if old_batch["role"] == "locked"
                                  for z in old_batch["records"] if z["job"]["id"] == uid]
                    require(len(prior_rows) == 2 and all("reply" in z for z in prior_rows)
                            and set(answers["locked", uid, "full"]) == set(ORDERS),
                            "Post-lock diagnostic before original")
                    require(all(z["reply"]["started"] < b["created"] for z in prior_rows),
                            "Diagnostic predates primary")
            prompt = render(j, db, previous)
            ph = digest(prompt)
            require(ph == j["prompt_sha256"] and (role, ph) not in prompts, "Missing or duplicate input")
            prompts.add((role, ph))
            for r in row.get("failures", []) + ([row["reply"]] if "reply" in row else []):
                require(r["model"] == b["model"] == r.get("event_model", b["model"]) and
                        r["num"] == j["num"] and r["batch"] == name and r["started"] >= b["created"] and
                        r["prompt_sha256"] == ph and r["effort"] == b["effort"] and r["strict"], "Session")
                if r.get("agent"):
                    require(r["agent"] not in seen, "Reused session")
                    seen.add(r["agent"])
                use.update(r.get("usage", {}))
            if "reply" not in row:
                remaining.setdefault(name, pos)
                require("score" not in row, "Unanswered task was scored")
                continue
            r = row["reply"]
            require(r.get("agent") and not r.get("failure") and r["usage"]["input_tokens"] >= j["tokens"],
                    "Context failure")
            s = grade(j, db, r, previous)
            require(s == row["score"] and signature([r, s]) == row["sha256"], "Replay")
            counted += 1
            if review:
                for uid in j["ids"]:
                    entry = votes[role, uid]
                    require(j["rater"] not in entry, "Duplicate reviewer")
                    entry[j["rater"]] = s[uid]
            else:
                entry = answers[role, uid, view]
                require(order not in entry, "Repeated order")
                entry[order] = s
    planned = [b["name"] for b in ledger["batches"] if b["role"] == "locked"]
    require([k for h in ledger["decisions"] for k in h["batches"]] == planned, "Unregistered assessment")
    require([h["name"] for h in ledger["decisions"]] == list(LOCKS), "Missing assessment")
    for h in ledger["decisions"]:
        panel = locked_panel(ledger, votes, h["name"], h["cohorts"], h["batches"], h["frozen_at"])
        require(panel == h and signature(panel) == LOCKS[h["name"]], "Changed assessment")
        print(h["name"], "frozen", len(h["ids"]), "of", 2*len(h["panels"]), "held out", signature(h))
        done = [answers.get(("locked", k, "full"), {}) for k in h["ids"]]
        correct = Counter(sum(z["correct"] for z in t.values()) for t in done if len(t) == 2)
        print(h["name"], "both/one/neither", [correct[i] for i in (2, 1, 0)],
              "pending orders", 2*len(done)-sum(map(len, done)))
    recorded = [e for e in ledger["quota"] if "cumulative" in e]
    if recorded:
        require(recorded[-1]["cumulative"] == dict(use), "Usage")
    print(len(db), "research cards", len(prior), "mothers", counted, "sessions", dict(use), "next", remaining)
    return db, votes, answers


def audit_summary(ledger, db, votes):
    """Coverage, not extra scores. Reasoning usage is included in total output."""
    usage = defaultdict(Counter)
    for b in ledger["batches"]:
        s = usage[b["model"], b["role"]]
        for row in b["records"]:
            s["planned"] += 1
            s["complete"] += int("reply" in row)
            for t in row.get("failures", []) + ([row["reply"]] if "reply" in row else []):
                s.update(t.get("usage", {}))
                s["sessions_with_reconnect"] += int(bool(t.get("transport")))
    for key, n in sorted(usage.items()):
        print(*key, n["complete"], "/", n["planned"], "in/cached/out/reason/reconnect",
              n["input_tokens"], n["cached_input_tokens"], n["output_tokens"],
              n["reasoning_output_tokens"], n["sessions_with_reconnect"])
    for role in ("blind", "audit", "clarified"):
        subset = [v for (r, uid), panel in votes.items() if r == role for v in panel.values()]
        print(role, "risk", dict(Counter(v.get("risk") for v in subset)))
    by_pair = [adjudicate(a, votes) for a, i in db.values() if i == 0 and
               all(len(votes.get((role, card(a, k)["id"]), {})) == 3
                   for k in (0, 1) for role in ("blind", "audit"))]
    print("Paired sources with complete reviews", len(by_pair), "two anchors >=1000 chars",
          sum((r["distance"] or 0) >= 1000 for h in by_pair for r in h["rows"]), "/", 2*len(by_pair))
    for uid in db:
        if votes.get(("clarified", uid)):
            print("Evidence diagnostic", uid, "before/after",
                  *[[votes[role, uid].get(k, {}).get("risk") for k in "xyz"]
                    for role in ("audit", "clarified")])
    print("Account used (integer %, all activity)", ledger["quota"][0]["used"],
          "to", ledger["quota"][-1]["used"], "as of", ledger["quota"][-1]["utc"])


def report(db, votes, answers, details):
    def labels(role, uid, key):
        return "".join(votes.get((role, uid), {}).get(r, {}).get(key) or "?" for r in "xyz")
    for role in REVIEWS:
        seq = [labels(role, uid, "primary") for uid in db]
        triples = [s for s in seq if "?" not in s]
        if not triples:
            continue
        if role in LABEL_CONTROLS:
            for uid, t in zip(db, seq):
                if t != "???":
                    print("Reviewer control", role, uid, t, labels(role, uid, "choice"),
                          "restored", labels(role, uid, "restored"))
        dist = Counter("".join(triples))
        p0 = sum((s[0] == s[1])+(s[0] == s[2])+(s[1] == s[2]) for s in triples)/(3*len(triples))
        pe = sum((n/(3*len(triples)))**2 for n in dist.values())
        both = Counter(a.get("intent_by_version", a["intent"]*2)[i]+f.majority(t)
                       for (a, i), t in zip(db.values(), seq) if "?" not in t)
        print(role, "complete", len(triples), "unanimous", sum(len(set(s)) == 1 for s in triples),
              "kappa", round((p0-pe)/(1-pe), 5) if pe < 1 else None, "intent to consensus", dict(both))
    for uid in db:
        if details:
            print(uid, "key", question(db, uid)["gold"], "blind", labels("blind", uid, "choice"),
                  labels("blind", uid, "primary"), "audit", labels("audit", uid, "primary"),
                  "secondary", labels("audit", uid, "secondary"), "rival", labels("audit", uid, "rival"),
                  [v.get("risk") for v in votes.get(("audit", uid), {}).values()],
                  [v.get("distance") for v in votes.get(("audit", uid), {}).values()])
    for phase, view in sorted({(p, v) for p, _, v in answers}):
        mapped = {k: a for (p, k, v), a in answers.items() if v == view and p == phase}
        complete = {k: a for k, a in mapped.items() if len(a) == 2}
        bad = sum(not b["valid"] for a in mapped.values() for b in a.values())
        print(phase, view, "orders", sum(map(len, mapped.values())), "invalid", bad,
              "complete", len(complete))
        if view == "stem":
            continue
        totals, switch, success, diff = Counter(), 0, 0, 0
        for k, t in complete.items():
            restored = "".join(t[o]["restored"] or "?" for o in ORDERS)
            n = sum(a["correct"] for a in t.values())
            totals[n] += 1
            diff += len(set(restored)) > 1
            if details:
                print(phase, view, k, restored, n)
            if k.endswith("-0") and k[:-1]+"1" in complete:
                other = complete[k[:-1]+"1"]
                switch += all(other[o]["valid"] and t[o]["valid"] and
                              other[o]["restored"] != t[o]["restored"] for o in ORDERS)
                success += n == 2 and all(r["correct"] for r in other.values())
        denom = sum(k.endswith("-0") and k[:-1]+"1" in complete for k in complete)
        print("both/one/neither", [totals[i] for i in (2, 1, 0)], "order changes", diff,
              "families", denom, "switches", switch, "all four correct", success)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source-cache", type=Path)
    ap.add_argument("--detail", action="store_true")
    ap.add_argument("--coverage", action="store_true", help="Audit status and recorded CLI usage by role")
    args = ap.parse_args()
    ledger = obj(OUT)
    db, votes, answers = verify(ledger, args.source_cache)
    report(db, votes, answers, args.detail)
    if args.coverage:
        audit_summary(ledger, db, votes)
