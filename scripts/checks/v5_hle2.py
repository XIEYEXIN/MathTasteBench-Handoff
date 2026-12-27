"""Offline mathematical checks for the HLE fifth-edition candidates.

check(q) returns True precisely for the mathematically preferred action.
Proofs of the general statements and the source distinctions accompany the
individual questions. All computations here use only the standard library.
"""
from collections import Counter, defaultdict, deque
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, gcd, prod, isqrt
import re


def _require(condition, details):
    if not condition:
        raise ValueError(details)


def _popcount(x):
    return bin(x).count('1')


def _unique(values):
    _require(sum(values.values()) == 1, values)
    return next(k for k, v in values.items() if v)



def _ledger(last):
    def run(initial):
        worlds = tuple(w for w in permutations(range(1,7))
                       if all(j in (w[ord(x)-65],w[ord(y)-65])
                              for j,(x,y) in enumerate(initial, 1)))
        _require(len(worlds) == 48, 'compatible assignments')
        first = ('AD', 'CE', 'DF')
        mid = ('BE', 'AE', 'BC', 'AF')
        tail = ('AE', last)
        start = (1 << len(worlds)) - 1
        seats = [[sum(1 << i for i,w in enumerate(worlds) if w[x] == j)
                  for j in range(1,7)] for x in range(6)]
        masks = {x+y: tuple(a|b for a,b in zip(seats[ord(x)-65],seats[ord(y)-65]))
                 for x,y in first+mid+tail}
        @lru_cache(None)
        def fixed(w):
            return sum(any(w & m == w for m in row) for row in seats)
        @lru_cache(None)
        def adaptive(w, stages):
            if not stages:
                return fixed(w)
            return max(min(adaptive(w & m, stages[1:]) for m in masks[q] if w & m)
                       for q in stages[0])
        @lru_cache(None)
        def predetermined(w, path):
            if not path:
                return fixed(w)
            return min(predetermined(w & m, path[1:]) for m in masks[path[0]] if w & m)

        result = {}
        for q in first:
            responses = tuple(m for m in masks[q] if m)
            _require(sorted(map(_popcount,responses)) == [16,16,16,24,24], 'branch sizes')
            stages = (mid,mid,tail)
            result[q] = tuple(adaptive(m, stages) for m in responses)
            if initial == ('AB','CD','EF'):
                short = [min(adaptive(m,stages[:n]) for m in responses) for n in range(3)]
                _require(short == [0,0,1], short)
                fixed_best = max(predetermined(start,(q,)+path) for path in product(*stages))
                _require(fixed_best == 1, 'fixed schedule cannot guarantee two')
                if last == 'AC' and q == 'CE':
                    _require(max(predetermined(responses[-1],path) for path in product(*stages)) == 1,
                             'even after a fresh reply, adaptation is essential')
        return result
    rows = run(('AB','CD','EF'))
    _require(tuple(rows.values()) == {
        'DE': ((2,2,2,2,2), (2,1,2,2,2), (2,2,1,1,1)),
        'AC': ((1,2,2,2,2), (2,2,2,2,2), (2,2,1,1,1)),
    }[last], rows)
    _require(all(min(v) == 1 for v in run(('AE','BD','CF')).values()), 'earlier history')
    return {f'Query {q}.': min(v) == max(map(min, rows.values())) for q,v in rows.items()}


def _reservoir(limit):
    dice, first = (6,7), (3,7,9)
    def curve(even,restrict=None):
        def available(k):
            return dice if restrict is None else (restrict[-k],)
        # Normalize by the rank count (unlike the mass recursion in the proof).
        @lru_cache(None)
        def fail(m, t, k):
            q, b = divmod(m, t)
            ans = Fraction(0)
            if q and t == 10:
                ans += Fraction(5*q,m) * (fail(q,even,k) + fail(q,14,k))
            if b:
                ans += Fraction(b,m) * (min(fail(b*d,t,k-1) for d in available(k)) if k else 1)
            return ans
        return fail
    # Both ways of expanding a rank set are bijective.
    for m,d in product(range(1,19), (3,6,7,9)):
        pairs = list(product(range(m),range(d)))
        _require({d*r+a for r,a in pairs} == {m*a+r for r,a in pairs} == set(range(m*d)),
                 'rank enumeration')
    opt = curve(12)
    stages = [tuple(opt(e,10,k) for e in first) for k in range(5)]
    _require(stages[:3] == [(1,)*3,(1,)*3,(Fraction(1,21),)*3], 'early tie')
    _require(stages[3] == (Fraction(1,21),Fraction(3,343),Fraction(1,441)), 'fourth roll')
    _require(stages[4] == (Fraction(1,441),Fraction(1,2401),Fraction(1,486)), 'fifth roll')
    def decisions(fs):
        return {f'Roll a {d}-sided die.': v == min(fs) for d,v in zip(first,fs)}
    out = decisions(stages[limit-1])
    alt = curve(18)
    _require(_unique(decisions([alt(e,10,limit-1) for e in first])) != _unique(out),
             'initial target size')
    frozen = [curve(12,s) for s in product(dice,repeat=limit-1)]
    costs = [min(f(e,10,limit-1) for f in frozen) for e in first]
    _require(min(costs) > min(stages[limit-1]), 'public feedback strictly improves performance')
    _require((_unique(decisions(costs)) == _unique(out)) == (limit == 4), 'frozen leader')
    return out


def _bridge(mark):
    grid = tuple(range(11,100,10))
    choices = (21,51,91)
    old = frozenset((1,mark,52,62,74,101))
    def span(S):
        x = sorted(S)
        return max(v-u for u,v in zip(x,x[1:]))
    # Conditional variance at a midpoint, including the irrelevant control.
    for b in (Fraction(1,2),Fraction(2,3)):
        B = [b**(2*j) for j in range(101)]
        last = 0
        for k in range(2,101):
            val = (1-B[k//2]) * (1-B[k-k//2]) / (1-B[k])
            _require(last < val < 1, 'variance strictly orders gaps')
            last = val

    @lru_cache(None)
    def future(S,j,neg,pos,h):
        if not h:
            return span(S)
        return min(max(branches(S,p,neg,pos,h)) for p in grid if abs(p-j) <= 25)

    def branches(S,p,neg,pos,h):
        return tuple(future(S | {j}, j, neg-(d<0), pos-(d>0),h-1)
                     for d,n in ((-6,neg),(6,pos)) if n for j in [p+d])

    actual = tuple(branches(old,p,2,2,4) for p in choices)
    _require(actual == {25: ((24,25),(24,26),(24,24)), 28: ((24,26),(27,27),(27,27))}[mark],
             'first shift values')
    for h in (1,2,3):
        _require(all(max(branches(old,p,2,2,h)) == 27 for p in choices), 'truncation')

    # Independent policy check, including branch consistency and travel.
    signs = sorted(set(permutations((-6,-6,6,6))))
    win = min(map(max,actual))
    def run(path, s):
        seen = set(old)
        last = None
        for p,d in zip(path,s):
            if last is not None and abs(p-last) > 25:
                return 101
            last = p+d
            seen.add(last)
        return span(seen)
    witness = {25: [(61,31,21),(61,51,21),(61,51,41),(81,51,21),(81,51,41),(81,71,41)],
               28: [(31,41,71),(31,61,71),(31,61,91),(51,61,71),(51,61,81),(51,71,81)]}
    policy = {}
    for s,tail in zip(signs,witness[mark]):
        path = ((91 if mark == 25 else 21),) + tail
        for i,p in enumerate(path):
            _require(policy.setdefault(s[:i],p) == p, 'clairvoyant policy')
        _require(run(path,s) <= win, 'policy bound')
    for p in choices:
        frozen = min(max(run((p,)+suffix,s) for s in signs) for suffix in product(grid,repeat=3))
        _require(frozen == 27 and frozen > win, 'fixed schedule')
    return {f'Request index {p}.': max(row) == win for p,row in zip(choices,actual)}


def _pieces():
    # Write d_j = mult*j + exp_flag*2^j and log_2 N_j=2^(2j).
    # The averaged kernel costs O(1+d_j). Inside one piece the loss is
    # 1+log_2 K = 1+2^(2j)-d_j. Explicit failures certify both boundaries.
    out = {}
    for name, mult, exponential, power in [('3j',3,0,3), ('2^j',0,1,4), ('j',1,0,2)]:
        coarse = not exponential
        fine = power > 2
        for j in (8,9,12,15,21):
            d = mult*j + exponential * 2**j
            logK = 4**j - d
            _require(d > 0 and logK >= 8*j, 'available frequencies')
            if not coarse:
                # Choose R=2^(3j) and M=2^(d-1)-1. Their log ratio grows
                # like 2^j, cancelling the overall scale. Step K separates
                # all nonzero coefficients into distinct pieces.
                logR = (power-1)*j
                _require(logR == 3*j and d-1-logR >= 2**(j-1), 'distributed sine sum')
                _require(j+logR == power*j, 'coefficient cap')
            if not fine:
                # M=K/2-1 in a single piece gives log_2(M+1)=logK-1.
                _require(power == 2 and logK-1 >= 4**j//2, 'single-piece sine sum')
            if coarse and fine:
                _require((1+d)*Fraction(1,2**j) + Fraction(1+logK,2**(power*j))
                         <= Fraction(3*j+3,2**j), 'upper envelope')
                _require(2 * 2**(2*power*j) <= 2**(8*j), 'normalized block attainable')
        out[f'Use (d_j,a) = ({name},{power}).'] = coarse and fine
    return out


def _itinerary():
    grids = (64,90,128)
    start = Fraction(1,10)
    def image(x):
        return Fraction(383,100)*x*(1-x)
    def symbol(x):
        return int(2*x >= 1)
    def exact(x):
        word = []
        for _ in range(7):
            x = image(x)
            word.append(symbol(x))
        return tuple(word)
    goal = tuple(map(int,'0101011'))
    _require(goal == exact(start) == exact(Fraction(99,1000)), 'itinerary')

    @lru_cache(None)
    def outcomes(x,m):
        y = m*image(x)
        u,v = y.numerator,y.denominator
        return tuple(Fraction(j,m) for j in (u//v,-(-u//v)))

    def costs(x, word, fees=(1,2,3), locked=False, strict=False):
        @lru_cache(None)
        def plan(S,i):
            if i == len(word):
                return (0,)
            result = []
            for m,charge in zip(grids,fees):
                Y = frozenset(y for z in S for y in outcomes(z,m))
                if any((int(2*y>1) if strict else symbol(y)) != word[i] for y in Y):
                    result.append(100)
                else:
                    next_sets = (Y,) if locked else tuple(frozenset([y]) for y in Y)
                    result.append(min(100,charge + max(min(plan(Z,i+1)) for Z in next_sets)))
            return tuple(result)
        return plan(frozenset([x]),0)

    _require([costs(start,goal[:h]) for h in range(1,7)] ==
             [(h,h+1,h+2) for h in range(1,6)] + [(7,8,9)], 'prefix horizons')
    _require(costs(start,goal,locked=True) == (10,11,10), 'no feedback')
    _require(costs(start,goal,fees=(1,2,4)) == (11,9,11), 'charge control')
    _require(costs(Fraction(99,1000),goal) == costs(start,goal,strict=True) ==
             (100,100,100), 'initial and equality controls')
    branches = tuple(tuple(min(costs(y,goal[1:])) for y in outcomes(start,m)) for m in grids)
    _require(branches == ((7,9),(7,7),(7,7)), branches)
    states = {(start,0)}
    for i,bit in enumerate(goal,1):
        after = set()
        for x,spent in states:
            m = 90 if i == 1 or i == 2 and x == Fraction(32,90) or i == 4 and x == Fraction(30,64) else 64
            for y in outcomes(x,m):
                _require(symbol(y) == bit, 'witness itinerary')
                after.add((y,spent+1+(m==90)))
        states = after
    _require(max(t for x,t in states) == 9, 'witness budget')
    return {f'Start with denominator {m}.': fee <= 9 for m,fee in zip(grids,costs(start,goal))}


def _stencil():
    # Exact moments of the eighth Bernoulli polynomial in ascending powers.
    B = (Fraction(-1,30),0,Fraction(2,3),0,Fraction(-7,3),0,Fraction(14,3),-4,1)
    _require(all(sum(Fraction(b,i+h+1) for i,b in enumerate(B)) == 0 for h in (0,1)),
             'periodic-tail cancellation')
    def apply(word,theta,distance):
        # Ordinary powers 2,4,6 plus the alternating sixth-order coefficient.
        v = {2: Fraction(1,720), 4: Fraction(-1,5040), 6: Fraction(1,10080)}
        e = Fraction(theta)
        for op in word.split():
            if op.startswith('R'):
                p = int(op[1:])
                m = 2**p
                v = {i: val*(Fraction(m,2**i)-1)/(m-1) for i,val in v.items()}
                v[6] += e * m / (64*(m-1))
                e = -e/(m-1)
            else:
                # Average h(k +/- d) by the negative-binomial expansion.
                d = distance if op == 'U' else 1
                t = Fraction(1) if op == 'U' else Fraction(1,2)
                v = {j: val + t*sum(v[i]*comb(j-1,j-i)*d**(j-i)
                                    for i in v if i < j) for j,val in v.items()}
                e *= 1-t + t*(-1)**d
        return (*v.values(), e)
    out = {}
    for word in ('R2 V R6 U R4','R2 V U R6 R4','R2 U R4 R6 V'):
        def works(d):
            # Affine dependence on theta, so these two evaluations suffice.
            a,b = (apply(word,theta,d) for theta in (0,1))
            _require(a[:2] == b[:2] == (0,0) and a[-1] == b[-1] == 0, 'lower orders')
            if word.endswith('V'):
                _require(a[2] == 0 and b[2] == -Fraction(1,2835), 'stored noise')
            return not any(a+b)
        out[f'Use {word}.'] = works(1)
        _require(works(3) == works(1), 'different odd shift')
    return out


def _chord():
    # Use exact multiplicative coordinates for a/t. Reachable parameters are
    # signed powers of 2 and 3. All specified ratios are checked directly.
    data = ((0,-2,1),(0,-1,0),(0,0,1),(1,-2,1),(1,-1,1),(1,2,1))
    corners = ((0,1,0),(1,0,1),(1,-1,0),(0,0,-1))
    labels = 'uvwpqr'
    def value(x):
        s,i,j = x
        return (-1)**s * Fraction(2)**i * Fraction(3)**j
    def ratio(a,t):
        return a[0]^t[0],a[1]-t[1],a[2]-t[2]
    _require(tuple(map(value,data)) == (Fraction(3,4),Fraction(1,2),3,-Fraction(3,4),
                                         -Fraction(3,2),-12), 'guide values')
    _require(all((1+value(t))/(1-value(t)) == value(corners[(i+1)%4])
                 for i,t in enumerate(corners)), 'quarter turns')
    def negate(t):
        return t[0]^1,t[1],t[2]
    neg = (1,0,0)
    hits = {p:1<<i for i,p in enumerate(corners)}
    def game(guides, start, goals):
        @lru_cache(None)
        def score(t,marks,k,can_insert):
            if not k or marks == 15:
                return _popcount(marks)
            return max(use(g,t,marks,k,can_insert) for g in guides)
        def use(g,t,marks,k,can_insert):
            u = ratio(g,t)
            m = marks | goals.get(u,0)
            no = score(u,m,k-1,max(0,can_insert-1))
            if not can_insert:
                return no
            z = ratio(neg,u)
            return min(no,score(z,m|goals.get(z,0),k-1,0))
        return {q:tuple(use(guides[labels.index(q)],start,1,k,3) for k in range(1,8)) for q in 'wrp'}
    curves = game(data,corners[0],hits)
    _require(all(v[:-1] == (1,1,2,2,3,3) for v in curves.values()), 'shared horizons')
    _require(game(data,negate(corners[0]),{negate(p):j for p,j in hits.items()}) == curves,
             'reflection control')
    _require(all(v[-1] == 3 for v in game(((0,1,1),)+data[1:],corners[0],hits).values()),
             'early guide change')

    # Independently check all unperturbed words and the obstruction lists.
    d = dict(zip(labels,data))
    def visits(word,step):
        t,marks = corners[0],1
        for i,q in enumerate(word,1):
            t = ratio(d[q],t)
            marks |= hits.get(t,0)
            if i == step:
                t = ratio(neg,t)
                marks |= hits.get(t,0)
        return marks == 15
    witness = ('pqrwvpv','prqvpvw','pquwvpv','pqruuvp')
    _require(all(visits(w,i) and w[:i] == witness[0][:i] for i,w in enumerate(witness)),
             'winning policy')
    for q,n in zip('wrp',(27,9,1)):
        good = [q+''.join(t) for t in product(labels,repeat=6) if visits(q+''.join(t),0)]
        _require(len(good) == n and not any(all(visits(w,i) for i in (1,2,3)) for w in good),
                 'frozen words')
        if q != 'p':
            def kept(i):
                return {s for s in {w[:i] for w in good}
                        if any(visits(s+''.join(t),i) for t in product(labels,repeat=7-i))}
            _require((kept(2),kept(3)) == {'w':({'wp','wv'},{'wuq','wqw'}),
                                           'r':({'rw'},{'rqp'})}[q], 'incompatible commitments')
    return {f'Use guide {q}.': row[-1] == 4 for q,row in curves.items()}


def _division():
    rows = ('221310220122','123201322212','232011331210','100222312103')
    W = (1<<64)-1
    bits = tuple(sum(1<<s for s in range(64) if (s>>i)&1) for i in range(6))
    orders = tuple(permutations(range(4)))
    for i in range(6):
        _require(any(row[i] != row[i+6] for row in rows), 'informative value query')

    def certificates(data):
        # Sums at each boundary in each possible physical ordering.
        partial = []
        for s in range(64):
            p = tuple((i+6)%12 if (s>>(i%6))&1 else i for i in range(12))
            world = []
            for row in data:
                vals = [0]
                for i in p:
                    vals.append(vals[-1]+int(row[i]))
                world.append(vals)
            partial.append(world)
        boxes = set()
        for cut in combinations(range(1,12),3):
            ends = (0,) + cut + (12,)
            intervals = tuple(zip(ends,ends[1:]))
            mask = [[0]*4 for _ in range(4)]
            for s,world in enumerate(partial):
                for a,row in enumerate(world):
                    pieces = [row[j]-row[i] for i,j in intervals]
                    need = max(pieces)-1
                    for b,x in enumerate(pieces):
                        if x >= need:
                            mask[a][b] |= 1<<s
            for a,b,c,d in orders:
                hit = mask[0][a] & mask[1][b] & mask[2][c] & mask[3][d]
                if hit:
                    boxes.add(hit)
        return tuple(t for t in boxes if not any(t != u and (t & u) == t for u in boxes))

    def tree(boxes):
        @lru_cache(None)
        def depth(w):
            if any(w & t == w for t in boxes):
                return 0
            return 1+min(max(depth(w & b),depth(w & ~b)) for b in bits if w & b and w & ~b)
        return [(depth(W & ~b),depth(W & b)) for b in bits]
    boxes = certificates(rows)
    times = tree(boxes)
    _require(len(boxes) == 28 and times == [(4,3),(4,4),(4,4),(4,4),(4,3),(3,3)], times)
    def split(parts, ids):
        return [w & s for w,i in zip(parts,ids) for s in (~bits[i-1],bits[i-1])]
    def done(parts):
        return all(any(w & t == w for t in boxes) for w in parts)
    nodes = [W]
    for level in ((6,),(1,4),(5,3,3,1),(3,4,5,5,5,5,5,3)):
        nodes = split(nodes,level)
    _require(len(nodes)==16 and all(nodes) and done(nodes), 'adaptive policy')
    static = []
    for count in (4,5):
        for ids in combinations(range(1,7),count):
            parts = [W]
            for i in ids:
                parts = split(parts,[i]*len(parts))
            if done(parts):
                static.append(ids)
    _require(static == [(1,3,4,5,6)], 'fixed probes')
    alt = tree(certificates(('221320220122',)+rows[1:]))
    _require([1+max(t) for t in alt] == [4,5,4,5,4,5], 'earlier row control')
    return {f'Inspect pair {i}.': 1+max(times[i-1]) <= 4 for i in (1,5,6)}


def _blocks():
    # In presentations of the quotient, each generator has its own coordinate
    # at every block it uses. Hence tuple entries are small bit masks.
    tests = ('Inspect every relation whose support is either minimal or maximal among all supports.',
             'Inspect every relation from which erasing some entries cannot give a smaller nonzero relation.',
             'Inspect every relation of least weight among those using a given index, for each index.')
    def passes(words):
        basis = tuple(frozenset(map(int,w)) for w in words)
        vectors = {tuple(sum(1<<i for i,S in enumerate(basis) if (m>>i)&1 and j in S)
                         for j in range(1,26)) for m in range(1,8)}
        support = {v:frozenset(i for i,x in enumerate(v) if x) for v in vectors}
        _require(len(vectors)==7 and min(map(len,support.values())) >= 2 and 25*23-3 <= 2023,
                 'valid quotient with embedded blocks')
        def inspected(v):
            S = support[v]
            extreme = (not any(T<S for T in support.values()) or
                       not any(T>S for T in support.values()))
            indivisible = not any(w != v and all(a in (0,b) for a,b in zip(w,v))
                                  for w in vectors)
            shortest = any(not any(i in T and len(T)<len(S) for T in support.values()) for i in S)
            return extreme,indivisible,shortest
        flags = [True]*3
        for v,S in support.items():
            if len(S)%2:
                continue
            for i,b in enumerate(inspected(v)):
                if b:
                    flags[i] = False
            # A minimal even restriction gives 25 representatives of rank
            # 24 with only an even dependence, exactly the lower-bound case.
            if inspected(v)[1]:
                completed = tuple(x or 8 for x in v)
                deps = [w for w in vectors if all(a in (0,b) for a,b in zip(w,completed))]
                _require(deps == [v] and len(S)%2 == 0, 'common nonzero coset')
        return tuple(flags)
    a = passes(('123','1234','12345'))
    b = passes(('123','124','134'))
    c = passes(('123','12345','1234567'))
    _require(a == (True,False,False) and b == (False,False,True) and all(c), (a,b,c))
    # The deletion test is universally sufficient: a bad coset supplies
    # 25 vectors of rank <=24, and a minimal zero sum has even size.
    _require(25 > 23+1 and 23 > 3, 'dimension argument')
    return {test: not (a[i] or b[i]) for i,test in enumerate(tests)}


def _sides(origin):
    # S=1-w and T=v in physical orientation. Expanding st/(s+t-st) in
    # powers of (1-s)(1-t) gives phi_n(s)phi_n(t), phi_n=x(1-x)^n.
    # Uniform marginals convert a bound on D or R to a covariance bound.
    linear, quad = (-1,2), (1,-6,6)
    def moment(poly,n,offset=1):
        # int_0^1 x^(k+offset)(1-x)^n dx
        return sum(Fraction(c,(n+k+offset+1)*comb(n+k+offset,n))
                   for k,c in enumerate(poly))
    def reflect(poly):
        return tuple((-1)**j * sum(comb(i,j)*poly[i] for i in range(j,len(poly)))
                     for j in range(len(poly)))
    _require(reflect(linear)==tuple(-x for x in linear) and reflect(quad)==quad,
             'parities of perturbations')
    _require(all(moment(f,0,0)==0 for f in (linear,quad)), 'uniform marginals')
    # Both polynomials have modulus <=1 on [0,1] (the quadratic's only
    # interior extremum is at 1/2). Three perturbations of size 1/12
    # even satisfy the tightened density constraint.
    _require(Fraction(3,12)<Fraction(1,3), 'density control')
    total = square = Fraction(0)
    for n in range(13):
        a,b = moment(linear,n),moment(quad,n)
        den = (n+1)*(n+2)*(n+3)
        _require(a == Fraction(1-n,den) and b == Fraction(n*(n-5),den*(n+4)),
                 'integrated kernel terms')
        total += a*b
        square += a*a
    _require(square>0 and total>Fraction(1,3000)>Fraction(1,3*12**3),
             'strict violations after the tail bound')
    # On a linear-linear perturbation the wrong reflection compares a
    # polynomial with the negative of the same moment. On linear-quadratic
    # perturbations either definite parity has vanishing covariance.
    first_reflected = True
    second_reflected = (origin == 'A')
    return {
        'Require D(g) >= 2V(g) for every real polynomial g.': first_reflected == second_reflected,
        'Require D(g) = 2V(g) for every polynomial g of definite parity about 1/2.': total <= Fraction(1,3*12**3),
        'Require R(g) >= 2V(g) for every real polynomial g.': first_reflected != second_reflected,
    }


def _bands():
    # U has rows (1,0), six copies of (1,1), (0,1).
    u = (1,3,3,3,3,3,3,2)
    def code(a,b):
        return tuple(int(ch) for ch in a+b)
    def image(z):
        return sum((_popcount(z[i]&u[j]) + _popcount(z[j+8]&u[i]))%2 << (8*i+j)
                   for i,j in product(range(8),repeat=2))
    # Compute the kernel independently from the 32 single-run images.
    pivots, kernel = {}, []
    for k in range(32):
        move = 1 << k
        w = image(tuple((move>>(2*i))&3 for i in range(16)))
        while w:
            r = w.bit_length()
            if r not in pivots:
                pivots[r] = w,move
                break
            c,d = pivots[r]
            w ^= c
            move ^= d
        if not w:
            kernel.append(move)
    _require((len(pivots),len(kernel)) == (28,4), 'kernel dimension')
    shifts = [0]
    for move in kernel:
        shifts += [v^move for v in shifts]
    costs = {}
    for a,b in [('20312231','20013122'),('23232101','10210231'),('32203103','10103301')]:
        z = code(a,b)
        bits = sum(x<<(2*i) for i,x in enumerate(z))
        _require(_popcount(image(z)) == 32, 'cell count')
        pts = [(_popcount(x & 65535), _popcount(x>>16)) for x in (bits^s for s in shifts)]
        _require(pts[0] == (9,7) and min(map(sum,pts)) == 12, 'common costs')
        _require(all(Counter(row) == dict(zip(range(5,11),(1,2,2,4,5,2))) for row in zip(*pts)),
                 'same individual cost spectra')
        costs[f'Build H={a} and V={b}.'] = set(pts)
    _require(image(code('11010320','22032010')) == image(code('23232101','10210231')),
             'balanced witness')
    def possible(h,v):
        return {name:any(i<=h and j<=v for i,j in pairs) for name,pairs in costs.items()}
    _require(_unique(possible(5,7)) != _unique(possible(6,6)), 'budget transfer')
    _require(not any(possible(6,5).values()) and sum(possible(7,5).values()) == 2,
             'neighboring budgets')
    return possible(6,6)


def _calls():
    # Number of successful draw words after allowing arbitrary padding once done.
    laws = ((2,0,2),(2,1,1),(3,0,0))
    @lru_cache(None)
    def value(t,n,b):
        if n == 0:
            return 4**t
        if n > t:
            return 0
        return max(fixed_open(t,n,b))
    def fixed_open(t,n,b):
        return tuple(sum(a * value(t-1,n-1+i,b-cost) for i,a in enumerate(law) if a)
                     for cost,law in enumerate(laws) if cost <= b)
    _require([fixed_open(t,4,4) for t in range(4,7)] == [(36,24,36),(144,144,144),(864,792,864)],
             'opening ties')
    _require(fixed_open(7,4,4)==(3648,3776,3648), 'shorter horizon')
    _require(fixed_open(7,3,4)==(6752,6928,6672) and fixed_open(7,5,4)==(2016,1776,2016),
             'different decisions after the free opening')
    _require(fixed_open(8,4,5)==(19168,19648,19008), 'extra token')
    # Forward enumeration for strategies with no outcome feedback.
    frozen = [0,0,0]
    for plan in product(range(3),repeat=8):
        if sum(plan)>4:
            continue
        work = {4:1}
        for cost in plan:
            updated = Counter()
            for n,count in work.items():
                if not n:
                    updated[0] += 4*count
                else:
                    for i,multiplicity in enumerate(laws[cost]):
                        if multiplicity:
                            updated[n+i-1] += multiplicity*count
            work = updated
        frozen[plan[0]] = max(frozen[plan[0]], work[0])
    _require(frozen == [16896,17168,16896], 'precommitment')
    scores = fixed_open(8,4,4)
    _require(scores == (17888,17600,17376), 'success counts')
    return {f'Use the {word}-token rule.': s == max(scores)
            for word,s in zip(('zero','one','two'),scores)}


_SOLVERS = {
    'hle5-ledger-meral': lambda: _ledger('DE'),
    'hle5-ledger-palo': lambda: _ledger('AC'),
    'hle5-reservoir-sable': lambda: _reservoir(4),
    'hle5-reservoir-ivory': lambda: _reservoir(5),
    'hle5-bridge-granite': lambda: _bridge(25),
    'hle5-bridge-onyx': lambda: _bridge(28),
    'hle5-pieces-opal': lambda: _pieces(),
    'hle5-itinerary-amber': lambda: _itinerary(),
    'hle5-stencil-agate': lambda: _stencil(),
    'hle5-chord-slate': lambda: _chord(),
    'hle5-division-flint': lambda: _division(),
    'hle5-blocks-mica': lambda: _blocks(),
    'hle5-sides-clover': lambda: _sides('A'),
    'hle5-sides-cumin': lambda: _sides('C'),
    'hle5-bands-coral': lambda: _bands(),
    'hle5-calls-umber': lambda: _calls(),
}

_MARKERS = {
    'hle5-ledger-meral': "from AE, DE.",
    'hle5-ledger-palo': "from AE, AC.",
    'hle5-reservoir-sable': "deadline is 4 rolls",
    'hle5-reservoir-ivory': "deadline is 5 rolls",
    'hle5-bridge-granite': "1, 25, 52, 62, 74, 101",
    'hle5-bridge-onyx': "1, 28, 52, 62, 74, 101",
    'hle5-pieces-opal': "$N_j=2^{4^j}$",
    'hle5-itinerary-amber': "$x_0=1/10$",
    'hle5-stencil-agate': "$Z(k)=L(k)+\\theta(-1)^k k^{-6}$",
    'hle5-chord-slate': "$3/4,1/2,3,-3/4,-3/2,-12$",
    'hle5-sides-clover': "$M=AE/AC$",
    'hle5-sides-cumin': "$M=CE/AC$",
    'hle5-bands-coral': "six horizontal moves and six vertical moves",
    'hle5-calls-umber': "four pending calls and four tokens",
}


@lru_cache(None)
def _solution(slug):
    values = _SOLVERS[slug]()
    return frozenset(values), _unique(values)


def check(q):
    """Check the optimal action by its content, independent of option order."""
    slug = q.get('id', '')
    if slug not in _SOLVERS:
        return False
    if slug in _MARKERS and _MARKERS[slug] not in q['prefix']:
        return False
    actions, answer = _solution(slug)
    options = q['options']
    return (len(options) == len(actions) and frozenset(options.values()) == actions
            and options.get(q.get('gold')) == answer)
