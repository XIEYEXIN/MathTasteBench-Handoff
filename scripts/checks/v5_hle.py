"""Offline mathematical checks for the HLE fifth-edition candidates.

check(q) returns True precisely for the mathematically preferred action.
Proofs of the general statements and the source distinctions accompany the
individual questions. All computations here use only the standard library.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb
import re


def _require(condition, details):
    if not condition:
        raise ValueError(details)


def _unique(values):
    _require(sum(values.values()) == 1, values)
    return next(k for k, v in values.items() if v)


def _pivots(lemma):
    vertices = frozenset(range(9))
    edges = '57 58 78 01 03 04 05 13 16 17 24 26 27 35 37 45 46 67'.split()
    choices = (0, 1, 6)

    def scores(links):
        adj = {v: set() for v in vertices}
        for e in links:
            a, b = map(int, e)
            adj[a].add(b)
            adj[b].add(a)
        for v in choices:
            degrees = sorted(len(adj[u] & adj[v]) for u in adj[v])
            _require(degrees == [1, 1, 2, 2], (v, degrees))

        # Union of cliques forbids an induced P3. Complement for the join rule.
        bad = [frozenset(t) for t in combinations(vertices, 3)
               if sum(v in adj[u] for u, v in combinations(t, 2)) == {'U': 2, 'J': 1}[lemma]]

        @lru_cache(None)
        def f(s, h):
            if not h or not any(t <= s for t in bad):
                return 0
            return min(split(s, h, v) for v in s)

        def split(s, h, v):
            return 1 + f(s - {v}, h - 1) + f(s & adj[v], h - 1)

        rows = [tuple(split(vertices, h, v) for v in choices) for h in range(1, 10)]
        _require(all(f(frozenset(adj[v]), 8) == 1 for v in choices), 'inclusion child')
        return rows

    rows = scores(edges)
    _require(rows[:4] == [(i,) * 3 for i in (1, 3, 4, 5)], rows)
    end = {'J': (6, 6, 5), 'U': (7, 5, 6)}[lemma]
    _require(rows[4] == {'J': (6, 6, 5), 'U': (6, 5, 6)}[lemma] and rows[5:] == [end] * 4, rows)
    alt = (set(edges) - {'57'}) | ({'23'} if lemma == 'J' else {'25', '28'})
    _require(scores(alt)[-1] == {'J': (5, 6, 6), 'U': (7, 7, 6)}[lemma], 'remote edge test')
    return {f'Split first at vertex {i}.': c == min(end) for i, c in zip(choices, rows[-1])}


def _forest_bridges(edges):
    # Use edge numbers to retain parallel edges, if present.
    vertices = {u for e in edges for u in e}
    bridges = set()
    for skip in range(-1, len(edges)):
        reach = {'r'}
        before = -1
        while before != len(reach):
            before = len(reach)
            for i, (u, v) in enumerate(edges):
                if i != skip and (u in reach or v in reach):
                    reach.update((u, v))
        if reach != vertices:
            _require(skip >= 0, 'disconnected graph')
            bridges.add(edges[skip])
    return bridges


def _repair():
    tags = 'XYXXZYZYXX', 'CABCCACBBC'
    colours = 'vwvvuuwwuv', 'uuwwvwvuvw'
    forest = [('r', v) for v in 'XYZ']
    old = []
    for side in (0, 1):
        for i, hub in enumerate(tags[side]):
            leaf = (side, i)
            forest.append((leaf, hub))
            old.append((leaf, colours[side][i]))
    _require(Counter(k for _, k in old) == {'u': 6, 'v': 7, 'w': 7}, 'starting degrees')
    _require(not _forest_bridges(forest + old), 'starting connectivity')
    valid = {}
    for word in ('4596013278', '9264105378', '4368702915'):
        _require(sorted(word) == list('0123456789'), 'permutation')
        links = [((0, i), (1, int(j))) for i, j in enumerate(word)]
        diffs = [(colours[0][i], colours[1][j]) for (_, i), (_, j) in links
                 if colours[0][i] != colours[1][j]]
        _require(diffs == [('v', 'w')], diffs)
        pairs = Counter()
        for ((_, i), (_, j)), ((_, k), (_, l)) in combinations(links, 2):
            if tags[0][i] == tags[0][k] and tags[1][j] == tags[1][l]:
                pairs[tags[0][i]] += 1
        _require(sum(pairs.values()) == 6, pairs)
        charge = sum(pairs[h] * w for h, w in zip('XYZ', (1, 2, 3)))
        bad = _forest_bridges(forest + links)
        _require((charge, bad) == {'4596013278': (9, set()), '9264105378': (9, {('r', 'Z')}),
                                   '4368702915': (11, set())}[word], (charge, bad))
        valid[f'Use matching {word}.'] = charge <= 9 and not bad
    return valid


def _bound():
    sizes = (5, 3, 2)
    caps = (2, 3, 5)
    weights = (2, 2, 7)
    rows = [list(x for x in product(*(range(n + 1) for n in caps)) if sum(x) == s) for s in sizes]

    def cost(i, x):
        return weights[i] * sum(comb(n, 2) for n in x)

    cases = [(i, r) for i in range(3) for r in rows[i]
             if all(n in (0, cap) for n, cap in zip(r, caps))]
    cases.sort(key=lambda z: (z[0], -z[1][0]))
    _require(cases == [(0, (2, 3, 0)), (0, (0, 0, 5)), (1, (0, 3, 0)), (2, (2, 0, 0))], cases)
    # Check the actual minimum separately, without the relaxation.
    exact = [999] * len(cases)
    ntables = 0
    for tab in product(*rows):
        if tuple(map(sum, zip(*tab))) != caps:
            continue
        ntables += 1
        amount = sum(cost(i, x) for i, x in enumerate(tab))
        for a, (i, r) in enumerate(cases):
            if tab[i] == r:
                exact[a] = min(exact[a], amount)
    _require(ntables == 40 and exact == [21, 22, 18, 17], (ntables, exact))
    out = {}
    for prices, expected in [((0, 2, 7), (21, 22, 18, 15)),
                             ((0, 5, 9), (21, 21, 15, 17)),
                             ((0, 7, 8), (21, 19, 17, 17))]:
        def rebate(x):
            return sum(a * b for a, b in zip(prices, x))
        bounds = []
        for i, r in cases:
            left = tuple(u - v for u, v in zip(caps, r))
            z = cost(i, r) + rebate(left)
            for j in range(3):
                if i != j:
                    z += min(cost(j, x) - rebate(x) for x in rows[j] if all(a <= b for a, b in zip(x, left)))
            bounds.append(z)
        _require(tuple(bounds) == expected and all(x <= y for x, y in zip(bounds, exact)), bounds)
        out['Use column prices (' + ','.join(map(str, prices)) + ').'] = min(bounds) > 16
    return out



def _calibration(last):
    # Check the retained similarity and the determinant identities.
    left = ((1, 1, 1), (1, 2, 2), (1, 2, 3))
    right = ((2, -1, 0), (-1, 2, -1), (0, -1, 1))

    def dot(v, w):
        return sum(i * j for i, j in zip(v, w))

    def mm(x, y):
        return tuple(tuple(dot(r, col) for col in zip(*y)) for r in x)

    eye = tuple(tuple(int(i == j) for i in range(3)) for j in range(3))
    _require(mm(right, left) == eye == mm(left, right), 'inverse basis')
    # Both displays are affine in the four inputs, so these tests suffice.
    for u, v, w, z in ((0, 0, 0, 0),) + tuple(sorted(set(permutations((1, 0, 0, 0))))):
        mid = ((u, w, 0), (z, v, 0), (0, 0, 1))
        U = tuple((2*u + 2*i*z - w - i*v, 2*w + 2*i*v - u - i*z - j, j - w - i*v)
                  for i, j in ((1, 1), (2, 2), (2, 3)))
        _require(mm(mm(left, mid), right) == U, 'U factorization')
    # Leading determinant of P as a polynomial in y=x5/7 and h=sqrt(98T).
    # Each side has degree at most two in y and one in h.
    for y, h in product((-1, 0, 1), (0, 1)):
        block = ((1-2*y, -4*y-h), (y, 1+2*y))
        _require(_det_integer(block) == 1+y*h, 'P determinant')
    _require(98 == 7**2 * 2, 'common scale')
    r = tuple(dot(t, (2, -4, 5)) for t in right[:2])
    q = tuple(dot(t, (2, 1, last)) for t in right[:2])
    _require((dot(r, r), dot(q, q)) == (17**2, 5**2), 'unit readings')
    rows = (r, (-r[1], r[0]))
    cols = (q, (-q[1], q[0]))
    coeff = mm(mm(rows, ((0, 1), (-1, 0))), tuple(zip(*cols)))
    c, s = coeff[0]
    _require(coeff[1] == (-s, c) and c*c + s*s == 85**2, coeff)
    # Gaussian mixed moment times 85; independently contract the two monomials.
    moment = 2 * (r[0] * q[1] - r[1] * q[0])
    out = {}
    for a, b in ((13, 84), (77, 36), (36, 77)):
        _require(a*a + b*b == 85**2, 'pairwise marginal test')
        out[f'Use (85c,85s)=({a},{b}).'] = ((a, b) == (c, abs(s)) and moment == 2*a)
    return out


def _profiles():
    rules = {
        'Use (a,b,c) = (h,1+2h,0).': lambda h: (h, 1+2*h, 0),
        'Use (a,b,c) = (h,1+2h,2h).': lambda h: (h, 1+2*h, 2*h),
        'Use (a,b,c) = (h,1,2h).': lambda h: (h, 1, 2*h),
    }
    def matches(d, sign, rule):
        types = {tuple(x % d for x in rule(h)) for h in range(d) if 4*h % d == 0}
        for a, b, c in product(range(1, 6), repeat=3):
            k, l, n = a+b-1, b+c-1, a+b+c-1
            feasible = all(z % d == 0 for z in (k + sign*n, l - 2*k, 4*l))
            if feasible != ((a % d, b % d, c % d) in types):
                return False
        return True

    orders = [d for d in range(2, 13) if 12 % d == 0]
    _require(all(matches(d, 1, rule) for d in (2, 3, 6) for rule in rules.values()), 'low orders')
    out = {key: all(matches(d, 1, rule) for d in orders) for key, rule in rules.items()}
    flipped = {key: all(matches(d, -1, rule) for d in orders) for key, rule in rules.items()}
    _require(_unique(flipped) != _unique(out), 'sign control')
    return out


def _det_integer(a):
    # Fraction-free elimination with row pivots.
    a = [list(row) for row in a]
    n = len(a)
    previous = sign = 1
    for j in range(n-1):
        if a[j][j] == 0:
            k = next((i for i in range(j+1, n) if a[i][j]), None)
            if k is None:
                return 0
            a[j], a[k] = a[k], a[j]
            sign *= -1
        for i in range(j+1, n):
            for k in range(j+1, n):
                v = a[j][j] * a[i][k] - a[i][j] * a[j][k]
                _require(v % previous == 0, 'inexact elimination')
                a[i][k] = v // previous
        previous = a[j][j]
    return sign * a[-1][-1]


def _switch():
    old = [tuple(map(int, bits)) for bits in
           '11100001 11010010 11101001 11000110 10010011 00111110 01101100 10110101 11011011 10011100'.split()]
    pairs = tuple(combinations(range(1, 11), 2))
    def deleted(vectors, i, j):
        return _det_integer([v for k, v in enumerate(vectors, 1) if k not in (i, j)])
    _require(all(deleted(old, i, j) for i, j in pairs) and deleted(old, 7, 9) == -1, 'original witness')
    out = {}
    for i, j in ((1, 6), (3, 8), (1, 3)):
        mod = list(map(list, old))
        for k in (6, 8):
            mod[k][i-1], mod[k][j-1] = mod[k][j-1], mod[k][i-1]
        _require(list(map(sum, mod)) == list(map(sum, old)) and
                 list(map(sum, zip(*mod))) == list(map(sum, zip(*old))), 'degree conditions')
        bad = {p for p in pairs if not deleted(mod, *p)}
        _require(all(7 not in p and 9 not in p for p in bad), 'individual replacements')
        _require(bad == {(1, 6): set(), (3, 8): {(3, 5)}, (1, 3): {(5, 6)}}[i, j], bad)
        out[f'Swap positions {i} and {j}.'] = not bad
    return out



def _sectors():
    # Powers of exp(i*pi/3) in the real basis 1,z.  Both sector integrals
    # have a nonzero common geometric factor that cancels in comparisons.
    coeff = [(1, 0)]
    for _ in range(6):
        u, v = coeff[-1]
        coeff.append((-v, u+v))
    _require(coeff.pop() == coeff[0], 'sixth root')
    def signatures(word):
        digits = tuple(map(int, word))
        linear, ratios = [], []
        for powers in zip(*coeff):
            linear.append(sum(a*b for a, b in zip(digits, powers)))
            ratio = Fraction(1)
            for a, b in zip(digits, powers):
                ratio *= Fraction(a)**b
            ratios.append(ratio)
        return tuple(linear), tuple(ratios)
    ref = '138264'
    target = signatures(ref)
    all_matches = {''.join(w) for w in permutations(ref) if signatures(w) == target}
    _require(len(all_matches) == 2 and ref in all_matches, 'rearrangement count')
    _require(signatures(ref[1:] + ref[:1]) != target, 'axes fixed')
    out, profiles = {}, set()
    for word in ('128436', '162834', '146283'):
        _require(Counter(word) == Counter(ref), word)
        checks = tuple(a == b for a, b in zip(signatures(word), target))
        profiles.add(checks)
        out[f'Use sector word {word}.'] = all(checks)
    _require(profiles == {(True, False), (False, True), (True, True)}, profiles)
    return out


def _reserve():
    # A state lists all three 1s, followed by positions of 2,3,... in order.
    cube = frozenset(product(range(3), repeat=3))
    def site(xyz):
        return tuple(map(int, xyz))
    def initial(seed):
        return ((-1,-1,0), (1,1,1), seed) + tuple(map(site, '000 100 210 121 222'.split()))
    def value(point, state):
        return sum(max(1, i-1) for i, other in enumerate(state)
                   if max(abs(a-b) for a, b in zip(point, other)) == 1)
    @lru_cache(None)
    def legal(state):
        return {p for p in cube.difference(state) if value(p, state) == len(state)-1}
    def extend(state, depth):
        if not depth:
            yield ()
        else:
            for p in legal(state):
                for suffix in extend(state + (p,), depth-1):
                    yield (p,) + suffix
    def status(opening, final):
        wins, count = set(), 0
        for move in legal(opening):
            state = opening + (move,)
            paths = tuple(extend(state, final-8))
            count += len(paths)
            survives = all(any(ban not in trail for trail in paths)
                           for ban in cube.difference(state))
            _require(survives == bool(paths and not set.intersection(*map(set, paths))),
                     'adversary quantifier')
            if survives:
                wins.add(move)
        return wins, count
    candidates = ('022', '012', '021')
    board = initial((-1,1,2))
    for b in (board, initial((-1,2,1))):
        _require(all(b[i] in legal(b[:i]) for i in range(3, len(b))), 'prefix legality')
        _require(legal(b) >= set(map(site, candidates)), 'opening legality')
    out = {}
    for word in candidates:
        x = board + (site(word),)
        _require(len(legal(x)) == 3, 'matched local options')
        wins, size = status(x, 11)
        _require((len(tuple(extend(x, 2))), size) ==
                 {'022': (3,4), '012': (4,4), '021': (3,1)}[word], 'horizon counts')
        _require(bool(status(x, 9)[0]), 'at least one response')
        _require(bool(status(x, 10)[0]) == (word != '021'), 'one step short')
        _require(not status(initial((-1,2,1)) + (site(word),), 11)[0], 'seed control')
        if wins:
            _require(wins == {site('201')}, 'unique second commitment')
            tails = tuple(extend(x + (site('201'),), 3))
            _require(any(set(u).isdisjoint(v) for u, v in combinations(tails, 2)),
                     'disjoint completion certificate')
        else:
            _require(all(site('220') in t[1:] for t in extend(x, 4)), 'common blocking site')
        out[f'Place 7 at {word}.'] = bool(wins)
    return out


def _tails():
    # Check reflection and the change of measure against independent exact
    # recursions. All integer weights below have common denominator 3**k.
    down, up = {1: 1}, {1: 1}
    for k in range(41):
        for j in range(1, k+2):
            if (k+j-1) % 2:
                _require(j not in up and j not in down, 'parity')
                continue
            u = (k+j-1)//2
            full = comb(k, u) * 2**u
            count = (comb(k, u) - comb(k, u+1)) * 2**u
            _require(count == up[j] == 2**(j-1) * down[j], 'weighted reflection')
            _require(count * (k+j+1) == 2*j*full, 'surviving fraction')
        frontier = range(1+(k+1)%2, k+3, 2)
        down = {j: down.get(j-1,0) + 2*down.get(j+1,0) for j in frontier}
        up = {j: 2*up.get(j-1,0) + up.get(j+1,0) for j in frontier}

    # On a sqrt(k)-band there are O(k**(1/2-w)) pieces of width k**w.
    # Holder for p>=1, subadditivity for p<1. Negative exponent suffices.
    def exponent(p, alpha, beta):
        w = min(alpha, Fraction(1, 2))
        return beta/p + w*max(0, 1-1/p) - w
    tests = ('2/3, 3/8, 1/4', '4/3, 3/4, 1/2', '3/2, 2/5, 3/8')
    out = {}
    for data in tests:
        p, alpha, beta = (Fraction(s) for s in data.split(', '))
        margin = exponent(p, alpha, beta)
        if margin >= 0:
            # Sparse comb (spacing=N**w, height=N**w) or dense unit block.
            # Exponents exactly check both the hypothesis and the surviving
            # lower bound on N=256**r. All spacings here are integral.
            w = min(alpha, Fraction(1, 2)) if p < 1 else Fraction(0)
            pts_in_test = max(0, min(alpha, Fraction(1, 2))-w)
            _require(pts_in_test + p*w <= beta and (8*w).denominator == 1, data)
            for r in range(1, 6):
                n = 256**r
                step = 2**int(8*r*w)
                width = 16**r
                k = 3*(n-1)
                even_mass = (width//max(2, step) + 1) * step
                _require(2*even_mass >= width and width**2 <= k, 'cluster mass')
                _require(4*n >= k+n+1 and n+width <= k+1, 'survival at cluster')
            _require(margin == 0, 'critical counterexample')
        else:
            _require(margin == -Fraction(1,60) and beta/p == Fraction(1,4),
                     'strict decay and polynomial tails')
        out[f'Use H({data}).'] = margin < 0
    return out


def _support(trace=60):
    # H=F(M) kills b>0.  Strict positive off-diagonals give a strict
    # negative quadratic form on b-perp by the weighted Laplacian identity.
    # Thus remaining eigenvalues lie in [0,a), (a+8,24), (c,c+3).
    # If a high root occurs, one such root plus the other two must give
    # the residual trace. Every pair-sum endpoint is open after adding
    # the open high interval.
    params = ((4,26), (2,27), (1,25))
    witness = {
        60: ((115,14,15), (95,44,5), (101,42,1)),
        62: ((95,52,5), (109,42,1), (101,50,1)),
        57: ((115,10,7), (119,6,7), (95,Fraction(73,2),Fraction(1,2))),
    }
    out = {}
    for (a,c), data in zip(params, witness[trace]):
        roots = a, a+8, 24, c, c+3
        def F(t):
            val = 1
            for root in roots:
                val *= t-root
            return val
        allowed = ((0,a), (a+8,24), (c,c+3))
        for j, (l,r) in enumerate(zip((0,) + roots, roots + (80,))):
            _require((F(Fraction(l+r,2)) < 0) == (j%2 == 0), 'sign chart')
        possible = any(c + u + w < trace-24 < c + 3 + v + z
                       for (u,v), (w,z) in product(allowed, repeat=2))
        # An exact realization is essential whenever the intervals alone
        # leave a loophole.  The same checks guard against vacuous success.
        eig = (24,) + tuple(Fraction(t,4) for t in data)
        basis = ((1,1,1,1), (1,1,-1,-1), (1,-1,0,0), (0,0,1,-1))
        def entry(i,j,f):
            return sum(Fraction(f(t)*b[i]*b[j], sum(x*x for x in b))
                       for t,b in zip(eig,basis))
        _require(min(eig) > 0 and sum(eig) == trace, 'positive definite, right trace')
        _require(all(sum(entry(i,j,lambda x: x) for j in range(4)) == 24 for i in range(4)),
                 'Gram realization with unit weights')
        _require(all(entry(i,j,F) > 0 for i,j in combinations(range(4),2)), 'strict estimate')
        _require((max(eig) > 24) == possible, 'trace obstruction vs witness')
        out[f'Use (a,c) = ({a},{c}).'] = not possible
    return out



@lru_cache(None)
def _solution(slug):
    if slug in ('pivot-linden', 'pivot-alder'):
        values = _pivots('J' if slug == 'pivot-linden' else 'U')
    elif slug == 'repair-spruce':
        values = _repair()
    elif slug == 'repair-willow':
        values = _bound()
    elif slug in ('orbit-hazel', 'orbit-cedar'):
        values = _calibration(4 if slug == 'orbit-hazel' else -4)
    elif slug == 'components-birch':
        values = _profiles()
    elif slug == 'switch-maple':
        values = _switch()
    elif slug == 'sectors-juniper':
        values = _sectors()
    elif slug == 'reserve-poplar':
        values = _reserve()
    elif slug == 'tails-elm':
        values = _tails()
    elif slug == 'support-larch':
        values = _support()
        _require(len({_unique(_support(t)) for t in (57, 60, 62)}) == 3, 'trace control')
    else:
        raise ValueError('Unknown HLE problem: ' + slug)
    return frozenset(values), _unique(values)


def check(q):
    """Validate the supplied answer by option content in any label order."""
    if not q.get('id', '').startswith('hle5-'):
        return False
    slug = q['id'][5:]
    if slug in ('pivot-linden', 'pivot-alder'):
        lemma = 'J' if slug == 'pivot-linden' else 'U'
        if f'Only lemma {lemma} is available' not in q['prefix']:
            return False
    if slug in ('orbit-hazel', 'orbit-cedar'):
        last = 4 if slug == 'orbit-hazel' else -4
        if f'b=(2,1,{last})^T' not in q['prefix']:
            return False
    if slug == 'support-larch' and r'\operatorname{tr} M=60' not in q['prefix']:
        return False
    actions, answer = _solution(slug)
    options = q['options']
    return (len(actions) == len(options) and frozenset(options.values()) == actions
            and options.get(q.get('gold')) == answer)
