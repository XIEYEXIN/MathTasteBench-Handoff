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
        n=len(c)
        def play(t,a):
            z=list(t)
            for i in a:
                z[i]-=2
                z[(i-1)%n]+=1
                z[(i+1)%n]+=1
            return tuple(z)
        def actions(t):
            s=[i for i,x in enumerate(t) if x>=2]
            for i in s:yield (i,)
            for a,b in choose(s,2):
                if 1<b-a<n-1:yield (a,b)
        @lru_cache(None)
        def length(t):
            return min((1+length(play(t,a))for a in actions(t)),default=0)
        return {a:(length(play(c,a))+1,tuple(sorted(play(c,a))),len(list(actions(play(c,a))))) for a in actions(c) if len(a)==2}

    def sums(n,base,horizon):
        @lru_cache(None)
        def legal(s):
            vals={a+b for a,b in choose(s,2)}
            return tuple(i for i in range(1,n+1) if i not in s and not any(i+j in vals for j in s))
        @lru_cache(None)
        def win(s,removed,k):
            if not k:return True
            nxt=set(legal(s))-set(removed)
            if len(nxt)<2:return False
            return all(any(win(tuple(sorted(s+(i,))),tuple(sorted(removed+(ban,))),k-1)
                           for i in sorted(nxt-{ban}))for ban in sorted(nxt))
        out={}
        for i in legal(base):
            s=tuple(sorted(base+(i,)))
            opts=legal(s)
            out[i]=(win(s,(),horizon),len(opts),sum(len(legal(tuple(sorted(s+(x,))))) for x in opts)//2)
        return out

    def schedule(n,divs=(2,3),given=()):
        nodes={}
        def add(v):
            if v<2 or v in nodes:return
            nodes[v]={v//d for d in divs if v//d>=2}
            for w in nodes[v]:add(w)
        add(n)
        def ready(s):
            return [w for w,children in nodes.items()if w not in s and children<=s]
        def live(s):
            return len(s.intersection(set().union(*(deps for x,deps in nodes.items() if x not in s))|{n}))
        @lru_cache(None)
        def cost(s):
            return max(live(s),min((cost(s|{w}) for w in ready(s)),default=0))
        start=frozenset(given)
        assert all(nodes[v]<=start for v in start)
        return {w:(cost(start|{w}),live(start|{w}),len(ready(start|{w})))for w in ready(start)},nodes

    def triple(N,k,init=()):
        start=frozenset(range(1,N+1))-set(init)
        def moves(s):
            if len(s)<4:return
            a=min(s)
            for b,c in choose(sorted(s)[1:k],2):
                d=a+b+c
                if d in s:yield (a,b,c,d)
        @lru_cache(None)
        def score(s):
            return max((1+score(s.difference(m))for m in moves(s)),default=0)
        return {a:(score(start.difference(a))+1,len(list(moves(start.difference(a)))))for a in moves(start)}

    def cubegame(n,targets,k):
        cubes=frozenset(i**3 for i in range(-n,n+1))
        @lru_cache(None)
        def residual(s,k):
            if not k:return frozenset({0})
            return frozenset(sum(x) for x in choose(s,k))
        d={}
        for t in range(-n,n+1):
            pool=cubes-{t**3}
            branches=[residual(pool-{b},k)for b in sorted(pool)]
            d[t]=tuple(sum(y-t**3 not in sol for sol in branches) for y in targets)
        return d

    def descend(S):
        def line(p,q):
            a,b=p[1]-q[1],q[0]-p[0]
            c=-(a*p[0]+b*p[1]);g=gcd(a,b)
            if a<0 or (not a and b<0):g=-g
            return (a//g,b//g,c//g)
        def sq(p,l):
            a,b,c=l
            return F((a*p[0]+b*p[1]+c)**2,a*a+b*b)
        lines={line(p,q) for p,q in choose(S,2)}
        by={l:tuple(q for q in S if not sq(q,l))for l in lines}
        @lru_cache(None)
        def cost(p,l):
            if len(by[l])==2:return 0
            return 1+max(min(cost(q,line(p,r))for q,r in product(sub,repeat=2)
                             if q!=r and sq(q,line(p,r))<sq(p,l))for sub in choose(by[l],3))
        return {(p,l):(cost(p,l),len(by[l]),sq(p,l))for l in lines if len(by[l])>=3 for p in S if sq(p,l)}

    def digit_tests(n,steps,mods):
        bins={}
        for a in range(1,n+1):
            v=a
            for _ in range(steps):v+=sum(map(int,str(v)))
            bins.setdefault(v,[]).append(a)
        def tests(xs):
            def split(s,b):
                t=tuple(x for x in s if (x%b)%2==0)
                return t,tuple(x for x in s if x not in t)
            @lru_cache(None)
            def cost(s):
                if len(s)<2:return 0
                return 1+min((max(map(cost,g))for b in mods for g in [split(s,b)] if all(g)),default=100)
            return {b:(1+max(map(cost,g)),min(map(len,g)))for b in mods for g in [split(tuple(xs),b)] if all(g)}
        return bins,tests

    def chase(a,bag):
        @lru_cache(None)
        def best(x,s,mine):
            if not s:return x
            return (min if mine else max)(best(x*k if x<k else x/k,s-{k},not mine)for k in s)
        return {k:best(a*k if a<k else a/k,frozenset(bag)-{k},False)for k in bag}

    def verify(q):
        tag=q['id'].split('-',1)[-1]
        if tag=='parallel-firings':
            d=firing((1,0,1,1,1,0,2,2,1,0,0,0,2,1,2))
            a=[(7,12),(6,14),(12,14)]
            assert [d[i][0]for i in a]==[13,14,14]and len({d[i][1:]for i in a})==1 and d[a[0]][2]==9
            best='Fire seats 7 and 12 together.'
        elif tag=='distinct-sum-extension':
            d=sums(16,(1,15),3)
            assert [d[i] for i in (4,6,10)]==[(True,12,43),(False,12,43),(False,12,43)]
            best='Commit to 4 as the third member.'
        elif tag=='four-at-a-time':
            d=triple(31,8)
            assert [d[1,i,9-i,10]for i in(2,3,4)]==[(5,21),(4,21),(4,21)]
            best='Start with 1, 2, 7 and remove their sum.'
        elif tag=='floor-recurrence-space':
            d,_=schedule(369,(4,5,7,8))
            assert [d[i]for i in(5,6,7)]==[(8,1,5),(9,1,5),(9,1,5)]
            best='Evaluate the value at index 5 first.'
        elif tag=='five-cube-reserve':
            d=cubegame(7,(1,28,90),4)
            assert [d[x]for x in(-6,-5,-4)]==[(0,0,0),(0,0,1),(1,0,0)]
            best='Enter (−6)³ first.'
        elif tag=='ordinary-line-descent':
            pts=tuple((i,j) for i,a in enumerate(('0134','0134','123','04','1234'))for j in map(int,a))
            d=descend(pts)
            assert [d[(2,2),l] for l in ((1,0,-1),(0,1,-3),(0,1,-1))]==[(2,4,1),(4,4,1),(4,4,1)]
            best='Begin with the line x=1.'
        elif tag=='digit-preimage-tree':
            bins,tests=digit_tests(2700,55,(3,15,17,19,21,29,37))
            xs=bins[2428]
            assert xs==list(range(1592,1674,9))
            d=tests(xs)
            assert [d[i]for i in(15,17,19)]==[(4,4),(5,4),(5,4)]
            best='Ask for the parity with b=15.'
        elif tag=='reciprocal-threshold':
            d=chase(F(9),range(3,10))
            assert [d[x]for x in(5,4,6)]==[F(63,20),F(315,64),F(315,64)]
            best='Use the factor 5 now.'
        else: raise ValueError(tag)
        assert q['options'][q['gold']]==best
    return verify


def _ar1():
    """Finite checks for structural choices, with general algebra in each warrant."""
    from itertools import product
    from fractions import Fraction as F
    def verify(q):
        tag=q['id'].split('-',1)[-1]
        if tag=='sphere-faces':
            d=lambda x,y:sum(a*b for a,b in zip(x,y))
            axes=((1,5,3),(4,2,3),(3,4,1))
            residual=[]
            for i in range(3):
                x,y,z=axes[i:]+axes[:i]
                residual.append(d(x,y)*d(z,z)-d(x,z)*d(y,z))
            assert residual==[0,207,225]
            best='Vary the centers on u and v, fixing w.'
        elif tag=='recurrence-cone':
            def disc(n,x,y,z):
                return [(z-a*y-b*x)**2-4*a*b*x*y for a,b in ((n**4,(n+1)**2),((n+1)**2,n**4),(n**2,n**2*(n+1)**2))]
            assert disc(1,1,1,9)==[0,0,0] and disc(2,1,9,225)==[0,11200,18225]
            # After clearing n^4 the identity has degree <= 18 in n and <=2 in x,y,z.
            for n,x,y,z in product(range(1,21),range(3),range(3),range(3)):
                p=n*n*(n+1)**2+n+2
                t=F((n+1)**2*p*z-(n+2)*(n+1)**4*x,n*n)+(n+2)*p*y
                assert disc(n+1,y,z,t)[0]==F((n+1)**2*(n+2),n**2)**2*disc(n,x,y,z)[0]
            best='Use aₙ=n⁴ and bₙ=(n+1)².'
        elif tag=='cyclic-charge':
            rs=(7,16,31)
            assert all(pow(t,12,45)==1 and (2*t+pow(t,10,45)-3)%45==0 for t in rs)
            assert [(sum(t**i for i in range(12))+t**6-13)%45 for t in rs]==[36,0,0]
            best='Track F(7) modulo 45.'
        elif tag=='coupled-directions':
            phases={((9*j-14*k)%126,(-9*j-14*k)%126)for j,k in product(range(14),range(9))}
            assert [r for r in (55,71,125) if phases=={(i,i*r%126)for i in range(126)}]==[55]
            best='Use the exponent pair (u,55u) modulo 126.'
        else:raise ValueError(tag)
        assert best==q['options'][q['gold']]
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
            n = min(s[i], cap[j]-s[j])
            if j and n:
                v = list(s)
                v[i] -= n
                v[j] += n
                if v[0] >= 9:
                    yield 'XABC'[i]+'XABC'[j], tuple(v)


    def _distances(start, neighbors):
        queue, d = [start], {start: 0}
        for v in queue:
            for w in neighbors(v):
                if w not in d:
                    queue.append(w)
                    d[w] = d[v]+1
        return d


    def _valve():
        # Independent forward searches from each possible pre-ban state.
        root = (27,0,0,0)
        goal = (9,0,9,9)
        ban = "XA XB XC AB AC BA BC CA CB".split()

        @lru_cache(None)
        def dist(s, b):
            return _distances(s, lambda v: (x for m,x in _moves(v) if m != b)).get(goal, float("inf"))

        def worst(s, n):
            if n == 0:
                return max(dist(s, b) for b in ban)
            return min((worst(x, n-1) for _,x in _moves(s)), default=float("inf"))

        first = dict(_moves(root))
        _equal([dist(first["X"+v], "") for v in 'ABC'], [12]*3)
        x = root
        for a in ['XB','BA','AC']:
            x = dict(_moves(x))[a]
        _equal(x, (17,0,3,7))
        _equal([dist(x,b) for b in ban], [10,10,12,10,13,13,10,10,13])
        scores = [worst(first["X"+v],2) for v in 'ABC']
        _equal(scores, [14,13,14])
        return {f"Pour X into {v}.": s+3 <= 16 for v,s in zip('ABC', scores)}


    def _discard():
        def play(w):
            prefixes = [w[:j] for j in range(8)]
            _equal([i for i in range(1,7) if w.endswith(w[:i])], [1])
            _equal(1+sum(x!=y for x,y in zip(w,w[1:])), 5)

            @lru_cache(None)
            def value(t, p, free):
                if p == w:
                    return 6**t
                if not t:
                    return 0
                total = 0
                for roll in "123456":
                    nxt = max((a for a in prefixes if (p+roll).endswith(a)), key=len)
                    keep = value(t-1,nxt,free)
                    total += max(keep, value(t-1,p,False)) if free else keep
                return total
            _equal(value(12,"",False), 46656)
            return value(12,"",True)

        words = ["2322332","2323322","2332232"]
        scores = list(map(play,words))
        _equal(scores, [213602,214017,213308])
        return {f"Use {w}.": v == max(scores) for w,v in zip(words,scores)}


    def _matching():
        edges = "01 06 07 08 09 12 13 14 15 16 17 19 23 25 38 48 49 57 58 78".split()
        N = [set() for _ in range(10)]
        for edge in edges:
            a,b = map(int,edge)
            N[a].add(b)
            N[b].add(a)

        @lru_cache(None)
        def best(S,k):
            S = frozenset(i for i in S if N[i] & S)
            return 0 if k <= 1 or len(S) < 2*k else 1 + min(sum(branch(S,k,i)) for i in S)

        def branch(S,k,i):
            return [best(S-{i}, k)] + [best(S-{i,j},k-1) for j in sorted(S & N[i])]

        S = frozenset(range(10))
        res = {}
        for i, values in [(3,[20,7,12,9]),(4,[20,6,9,14]),(9,[20,9,7,14])]:
            _equal(sorted(len(N[j]) for j in N[i]), [3,5,8])
            costs = branch(S,4,i)
            _equal(costs, values)
            res[f"Pivot at {i}."] = 1+sum(costs) <= 49
        return res


    def _guards():
        E = [frozenset(map(int,t)) for t in "068 024 028 237 457 156 238 168 128 146 347".split()]
        verts = frozenset(range(9))
        G = frozenset(pair for e in E for pair in combinations(sorted(e),2))

        @lru_cache(None)
        def cover(S):
            for k in range(1, len(E)+1):
                if any(S <= frozenset().union(*es) for es in combinations(E,k)):
                    return k
            raise ValueError("Uncovered bag")

        def step(S,H,v):
            nei = frozenset().union(*(e for e in H if v in e)) - {v}
            new = frozenset(combinations(sorted(nei), 2))
            graph = frozenset(e for e in H | new if v not in e)
            return (S-{v},graph), cover(nei|{v}), (len(nei),len(new-H))

        @lru_cache(None)
        def best(S,H):
            return min((at(S,H,v) for v in S),default=0)

        def at(S,H,v):
            state,k,_ = step(S,H,v)
            return max(k,best(*state))

        out = {}
        for v in [0,3,7]:
            (S,H),k,local = step(verts,G,v)
            _equal((sum(v in e for e in E),k,local), (3,2,(4,2)))
            after = {u: max(k,at(S,H,u)) for u in S}
            _equal({u for u in S if after[u]==2}, {5,8} if v==0 else set())
            _equal(set(after.values()), {2,3} if v==0 else {3})
            out[f"Eliminate {v}."] = min(after.values()) <= 2

        S,H = verts,G
        for v,c in zip([0,5,7,1,2,8,3,4,6],[2,2,2,2,2,2,2,1,1]):
            _check(v in S,v)
            (S,H),k,_ = step(S,H,v)
            _equal(k,c)
        return out


    def _units():
        left = "02 10 00 12 04 33 21 20".split()
        A = frozenset("31 14 24".split())
        H = frozenset("13 01 34 32 03".split())
        board = {a+b for a in "0123" for b in "01234"}
        _equal(len(board - set(left) - A - H), 4)

        def compatible(i,x):
            return all(a!=b for a,b in zip(left[i],x))

        @lru_cache(None)
        def advance(i,available,future):
            # Offline choices know the remaining order.
            if i == len(left):
                return True
            return any(advance(i+1,(available-{x})|frozenset(future[:1]),future[1:])
                       for x in available if compatible(i,x))

        @lru_cache(None)
        def online(i,available,hidden):
            if i == len(left):
                return 1
            return max((reveal(i+1,available-{x},hidden)
                        for x in available if compatible(i,x)), default=0)

        def reveal(i,available,hidden):
            if not hidden:
                return online(i,available,hidden)
            return sum(online(i,available|{y},hidden-{y}) for y in hidden)

        out = {}
        for x, count in [('31',112),('14',120),('24',118)]:
            _check(compatible(0,x),x)
            _equal(sum(advance(1,(A-{x})|{order[0]},order[1:]) for order in permutations(H)),120)
            n = reveal(1,A-{x},H)
            _equal(n,count)
            out[f"Pair 02 with {x}."] = (n==120)
        return out


    def _rotation():
        stock = (-2,-2,-1,0,0,1)

        def run(x,seq,back):
            u,v = x
            for a,b in zip(seq,back):
                u,v = (a-u+v,-u) if b else (a-v,u-v)
            return u,v

        def norm(x):
            u,v = x
            return u*u-u*v+v*v

        @lru_cache(None)
        def game(x,S,k):
            return min(action(x,S,k,a) for a in set(S)) if S else norm(x)

        def action(x,S,k,a):
            i = S.index(a)
            return max(game(run(x,[a],[b]),S[:i]+S[i+1:],k-b) for b in range(min(k,1)+1))

        reversals = [s for s in product((0,1),repeat=6) if sum(s)<=2]
        out = {}
        for p, pt, expected in [
                ((0,3,1),(1,3),[21,21,9,9]), ((1,0,3),(2,-1),[21,21,21,21]),
                ((3,0,1),(-2,-3),[12,12,21,36])]:
            x = run((0,0),p,[0]*3)
            _equal((x,norm(x),game(x,stock,0)),(pt,7,0))
            _equal(min(max(norm(run(x,s,b)) for b in reversals) for s in set(permutations(stock))),21)
            costs = [action(x,stock,2,a) for a in sorted(set(stock))]
            _equal(costs,expected)
            out["Start with (" + ",".join(map(str,p)) + ")."] = min(costs)<=9
        return out

    def _ladder():
        # Enumerate the eight outcomes directly, independently of the closed formula.
        types = [(9,4,6),(8,6,5),(6,8,5)]

        @lru_cache(None)
        def weights(z,i):
            w = [0]*4
            for u,l,r in product((0,1),repeat=3):
                p = 1
                for b,a in zip((u,l,r),types[i]):
                    p *= a if b else 12-a
                new = z & (u+2*l)
                if r and new:
                    new = 3
                w[new] += p
            _equal(sum(w),1728)
            return w

        @lru_cache(None)
        def best(z,g):
            if not sum(g):
                return z & 1
            return max(at(z,g,i) for i,n in enumerate(g) if n)

        def at(z,g,i):
            left = g[:i]+(g[i]-1,)+g[i+1:]
            return sum(p*best(j,left) for j,p in enumerate(weights(z,i)))

        for i in range(3):
            a,b,c,d = weights(3,i)
            _equal((a,b+c,d), (288,504,936))
        scores = [at(3,(2,2,2),i) for i in range(3)]
        _equal(scores,[4705635762356355072,4959507457547698176,4963101088049528832])
        for z,u in [(1,0),(2,2),(3,1)]:
            _equal([j for j in range(3) if at(z,(2,2,1),j)==best(z,(2,2,1))], [u])
        return {f"Use {i} first.": w==max(scores) for i,w in zip("LMN",scores)}


    def _rank():
        orders = [p for p in permutations(range(1,7)) if p[0]<p[2]<p[3]<p[5] and p[1]<p[3]]
        _equal(len(orders),18)
        full = frozenset(range(len(orders)))
        C = {(a,b): frozenset(j for j,p in enumerate(orders) if p[a]<p[b])
             for a,b in combinations(range(6),2)}
        D = [frozenset(j for j,p in enumerate(orders) if p[i]<=3) for i in range(6)]

        @lru_cache(None)
        def cost(S,bonus):
            if len(S)<=1:
                return 0
            choices = [2+max(cost(S&M,bonus),cost(S-M,bonus)) for M in C.values() if S&M and S-M]
            if bonus:
                choices.extend(max(1+cost(S&M,False),3+cost(S-M,False)) for M in D if S&M and S-M)
            return min(choices)

        out = {}
        for p,expected in [((0,1),[6,8]),((1,4),[5,8]),((3,4),[6,7])]:
            parts = sorted([C[p],full-C[p]], key=len)
            _equal(list(map(len,parts)),[6,12])
            _equal([cost(S,False) for S in parts],[6,8])
            scores = [cost(S,True) for S in parts]
            _equal(scores,expected)
            out[f"Compare {p[0]} and {p[1]}."] = 2+max(scores)<=9
        return out


    def _ruler():
        V = frozenset(range(12))
        marks = {frozenset(s) for s in combinations(range(12),4)
                 if len({b-a for a,b in combinations(s,2)})==6}
        valid = {''.join('A' if v in A else 'B' if v in B else 'C' for v in range(12))
                 for A in marks for B in marks if not A&B and V-A-B in marks}
        _equal(len(valid),1332)
        initial = 'AABACBCBACCB'
        targets = 'AABABCCBBCAC','CCACABBAABCB'
        _check({initial,*targets} <= valid, initial)

        def swap(x,i,j):
            return x[:i]+x[j]+x[i+1:j]+x[i]+x[j+1:]

        def steps(x):
            for i,j in combinations(range(12),2):
                if x[i]!=x[j]:
                    yield swap(x,i,j)

        def two(x):
            # Unrestricted paths of at most two swaps, for a meet-in-the-middle check.
            d = {y:2 for z in steps(x) for y in steps(z)}
            d.update({y:1 for y in steps(x)})
            d[x] = 0
            return d

        dist = [_distances(t,lambda v: (u for u in steps(v) if u in valid)) for t in targets]
        free = list(map(two,targets))
        out = {}
        for i,j,expected in [(0,4,[4,6]), (0,7,[5,5]), (1,9,[6,4])]:
            x = swap(initial,i,j)
            _check(x in valid and x!=initial,x)
            d = two(x)
            _equal([min(d[z]+f[z] for z in d.keys() & f.keys()) for f in free], [4,4])
            pair = [h[x] for h in dist]
            _equal(pair,expected)
            out[f"Exchange positions {i} and {j}."] = 1+max(pair)<=6
        return out


    def _schedule():
        def product2(x,y):
            a,b,c,d = x
            e,f,g,h = y
            return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h

        def score(word):
            mat = (1,0,0,1)
            for i in word:
                mat = product2(modes[i],mat)
            return sum(t*t for t in mat)

        triples = [(12,41,-9),(12,9,-41),(16,37,-13),(-12,41,-9),(-12,9,-41)]
        modes = {k:(a,b,c,-a) for k,(a,b,c) in zip("LMNPQ",triples)}
        for m in modes.values():
            _equal(product2(m,m),(-225,0,0,-225))
        _equal(len({score(i) for i in modes}),1)
        scores = {}
        for i, expected in [
                ("M",[734128325781250,67156969781250,757193925781250,225855625781250]),
                ("P",[40083925781250,404179177781250,414167017781250,238039763861250]),
                ("Q",[1078633925781250,473326825781250,932663273781250,872163525781250])]:
            others = [j for j in modes if j!=i]
            _equal(max(score(i+j) for j in others),4101250)
            row = []
            for j in others:
                costs = []
                for k in set(others)-{j}:
                    costs.append(max(score(i+j+k+l+m) for l,m in permutations(set(others)-{j,k})))
                row.append(min(costs))
            _equal(row,expected)
            scores[i] = max(row)
        return {f"Begin with {k}.": v==min(scores.values()) for k,v in scores.items()}


    def _symmetry():
        # Exact arithmetic in Z[ω], recording c+dω as (c,d).
        f = [[(1,0),(0,1),(-1,-1)],[(2,5),(4,0),(-3,1)],[(-3,-5),(-4,-1),(4,0)]]
        H = set(product(range(3),repeat=2))

        def fourier(i,j):
            a,b = 0,0
            for s,t in H:
                c,d = f[s][t]
                for _ in range((-i*s-j*t)%3):
                    c,d = -d,c-d
                a,b = a+c,b+d
            return a,b

        spec = {h:fourier(*h) for h in H if fourier(*h)!=(0,0)}
        _equal(spec, {(1,0):(9,0),(1,2):(18,0),(2,0):(-9,0),(2,1):(9,0),(2,2):(-18,0)})
        S = set(spec)
        out = {}
        for expr, m, missing in [
                ("s−t,−t",(1,-1,0,-1),set()),
                ("s,−s−t",(1,0,-1,-1),{(2,2)}),
                ("s+t,−t",(1,1,0,-1),{(1,0)})]:
            a,b,c,d = m

            def alpha(h):
                s,t = h
                return (a*s+b*t)%3,(c*s+d*t)%3

            def dual(w):
                i,j = w
                return (a*i+c*j)%3,(b*i+d*j)%3

            for h in H:
                _equal(alpha(alpha(h)),h)
                x,y = alpha(h)
                _equal(Counter((i*x+j*y)%3 for i,j in H),Counter((i*h[0]+j*h[1])%3 for i,j in H))
                for w in H:
                    u,v = dual(w)
                    _equal((u*x+v*y)%3,(w[0]*h[0]+w[1]*h[1])%3)
            _equal({w for w in S if dual(w) not in S},missing)
            out[f"Use α(s,t)=({expr})."] = {dual(w) for w in S}==S
        return out


    def _excedance():
        D,E = (0,1,3,6),(2,4,5,7)
        out = {}
        for key,bad in [("(05)(14)(26)(37)",()),("(02)(14)(37)(56)",(0,2,1,7)),
                        ("(02)(17)(34)(56)",(0,2,1,4))]:
            p = {}
            for a,b in re.findall(r"(\d)(\d)",key):
                p[int(a)],p[int(b)] = int(b),int(a)
            _equal({p[i] for i in D}, set(E))
            def delta(i,j):
                return int(p[i]<p[j])-int(i<j)
            _equal(sum(abs(delta(i,j)) for i in D for j in E),10)
            if bad:
                _equal(sum(delta(a,b) for a,b in zip(bad,bad[1:]+bad[:1])), -1)
            else:
                _equal([[delta(i,j) for j in E] for i in D], [[0,-1,-1,-1]]*3+[[1,0,0,0]])
            changes = [sum(delta(a,b) for a,b in zip(D+E,r+s))
                       for r in permutations(E) for s in permutations(D)]
            _equal(len(changes),576)
            _equal(all(c==0 for c in changes), not bad)
            out[f"Use p={key}."] = all(c==0 for c in changes)
        return out


    _CASES = {
        "delayed-valve": (_valve, 'revision', 486),
        "discarded-roll": (_discard, 'prim',17),
        "matching-recursion": (_matching,'revision',129),
        "guarded-elimination": (_guards,'prim',163),
        "revealed-units": (_units,'revision',9),
        "reversed-rotation": (_rotation,'prim',125),
        "adaptive-ladder": (_ladder,'revision',370),
        "deferred-rank-query": (_rank,'revision',458),
        "ruler-geodesics": (_ruler,'revision',428),
        "feedback-schedule": (_schedule,'revision',318),
        "joint-translation-symmetry": (_symmetry,'revision',13),
        "excedance-symmetry": (_excedance,'revision',682),
    }


    def verify(q):
        """Recompute the verdict for every offered action, regardless of option order."""
        uid = q["id"]
        _check(uid.startswith("hle4-") and uid[5:] in _CASES,uid)
        recalc, source, row = _CASES[uid[5:]]
        _equal((q["source"],q["source_row"]), (source,row))
        verdict = recalc()
        options = q["options"]
        _equal(set(options), set("ABC"))
        _equal(set(options.values()),set(verdict))
        _equal([k for k,x in options.items() if verdict[x]], [q["gold"]])
        return True
    return verify


def _lp1():
    """Exact, standard-library checks for the first twelve Lean adaptations."""
    from fractions import Fraction as F
    from functools import lru_cache
    from itertools import combinations, permutations, product


    def _midpoint():
        v = [F(x,5) for x in (0,11,12,14,14,20,18,19)]
        v.extend(v[-2::-1])

        def moves(i):
            return {h:1+(v[i-h]+v[i+h])/2 for h in range(1,min(i,14-i,4)+1)}

        # A bounded potential certifies the lower bound, and the policy of equality
        # attains it since the sum of the level masses is then finite.
        assert v[0]==v[-1]==0 and min(v)==0
        for i,h in enumerate((1,2,3,4,3,4,3,4,3,4,3,2,1),1):
            assert moves(i)[h]==min(moves(i).values())==v[i]
        costs = {h:moves(5)[h] for h in (1,3,4)}
        for h in costs:
            assert sum(min(i,14-i)<=4 for i in (5-h,5+h))==1
        assert costs=={1:F(21,5),3:F(4),4:F(41,10)}
        return {f'Split with h={h}.':c<=4 for h,c in costs.items()}


    def _triangular():
        rows = ((3,4),(2,5),(3,4,7),(6,),(5,7,8),(6,),(8,))
        edges = {(i,j) for i,neighbors in enumerate(rows) for j in neighbors}

        def run(order):
            graph = edges.copy()
            costs = []
            for i in order:
                before = {a for a,b in graph if b==i}
                after = {b for a,b in graph if a==i}
                costs.append(len(before)*len(after))
                graph = {(a,b) for a,b in graph if i not in (a,b)}
                graph.update(product(before,after))
            return costs

        grouped = {}
        for order in permutations(range(2,7)):
            if order[0] in (3,5,6):
                costs=run(order)
                assert costs[0]==2
                grouped.setdefault(order[:2],[]).append(sum(costs[1:]))
        assert run((6,3,5,4,2))==[2,2,2,4,2]
        table = {i:[min(grouped[i,j]) for j in range(2,7) if i!=j] for i in (3,5,6)}
        assert table=={3:[12,14,12,11],5:[12,12,13,11],6:[11,10,13,10]}
        assert all(min(run([i,j])[1] for j in range(2,7) if i!=j)==2 for i in table)
        return {f'Eliminate vertex {i}.':2+min(costs)<=12 for i,costs in table.items()}


    def _digits():
        weights = (6,11,12,14,16,22,28,32)
        target = 45

        @lru_cache(None)
        def support(processed):
            # Compute all subset sums directly, independently of the pruning order.
            sums = {0}
            for w in processed:
                sums |= {s+w for s in sums}
            width = sum(weights)-sum(processed)
            return frozenset(s for s in sums if target-width<=s<=target)

        def extend(s):
            return {i:len(support(s|{i})) for i in weights if i not in s}

        sets = [frozenset(p) for p in combinations(weights,4) if len(support(frozenset(p)))<=7]
        assert [tuple(sorted(s)) for s in sets]==[
            (6,22,28,32),(12,16,28,32),(14,22,28,32),(16,22,28,32)]
        assert extend(sets[1])=={6:12,11:11,14:10,22:8}
        assert extend(sets[2])=={6:10,11:11,12:11,16:9}
        order = (6,28,32,22,16,12,14,11)
        assert [len(support(frozenset(order[:i]))) for i in range(1,9)]==[2,4,6,7,7,7,6,1]
        answers={}
        for first in (6,12,14):
            live = {frozenset([first])}
            for depth in range(2,9):
                live = {s|{w} for s in live for w,v in extend(s).items() if v<=7}
                if depth==4:
                    assert len(live)==1
            answers[f'Use weight {first}.']=bool(live)
        return answers


    def _complements():
        mats = ((6,3,0),(2,7,3),(4,1,4),(5,6,5))
        labels = range(4)
        digits = range(8)

        def invertible(d):
            x,y,z=d
            return len({0,x,y,z,x^y,y^z,x^z,x^y^z})==8

        def possible(x,y,z,i,j):
            return all(invertible((x^a,y^b,z^c)) for a,b,c in ((0,0,0),mats[i],mats[j]))

        # Enumerate invertible column triples first, then intersect admissible y.
        triples = [p for p in product(digits,repeat=3) if invertible(p)]
        assert len(triples)==168
        answers={}
        for first in (1,3,7):
            good={}
            for i,j in combinations(labels,2):
                good[i,j]=good[j,i]={y for x,y,z in triples if x==first and possible(x,y,z,i,j)}
                assert good[i,j]  # with both names known
            common=[set.intersection(*(good[i,j] for j in labels if j!=i)) for i in labels]
            if first in (1,7):
                expected = {1:[{2,6},{2,5,7},{5,7}],7:[{1,4},{4,6},{1,5}]}
                assert [good[0,j] for j in (1,2,3)]==expected[first]
            else:
                assert not set.intersection(*common)
                for i,(y,zs) in enumerate(((5,(4,1,1)),(4,(6,5,6)),(2,(6,5,6)),(2,(6,4,6)))):
                    for j,z in zip((k for k in labels if k!=i),zs):
                        assert possible(first,y,z,i,j)
            answers[f'Take x={first}.']=all(common)
        return answers


    def _normals():
        pairs = ((5,8),(6,15),(0,10),(7,12),(3,10))

        def bounded(v):
            t = sorted(set(v))
            return all(b-a<8 for a,b in zip(t,t[1:]+[t[0]+16]))

        worlds = tuple(product(*pairs))
        assert sum(map(bounded,worlds))==20

        def split(worlds,i):
            return [tuple(w for w in worlds if w[i]==k) for k in pairs[i]]

        @lru_cache(None)
        def depth(worlds):
            if len(set(map(bounded,worlds)))==1:
                return 0
            return 1+min(max(map(depth,children)) for i in range(5)
                         for children in [split(worlds,i)] if all(children))

        for w in worlds:
            a,b,c,d,e=w
            if d==7:
                if a==5:
                    predicted = e==10 if c==0 else b==15
                else:
                    predicted = b==15 if e==3 else c==0
            else:
                predicted = (c==0 or e==3) if b==6 else (a==5 or e==3)
            assert predicted==bounded(w)
        table={}
        for i in (1,2,3):
            children=split(worlds,i)
            assert sorted(sum(map(bounded,t)) for t in children)==[8,12]
            table[i]=tuple(map(depth,children))
        assert table=={1:(2,4),2:(4,3),3:(3,3)}
        return {f'Inspect {"ABCDE"[i]}.':1+max(pair)<=4 for i,pair in table.items()}


    def _remainders():
        values = {2:6,4:6,5:3,6:2,8:6}

        @lru_cache(None)
        def admissible(table):
            # Check the Newton coefficient on every initial segment by the
            # Lagrange leading-coefficient formula, independent of branch order.
            for n in range(1,len(table)+1):
                s = 0
                for x,y in table[:n]:
                    term=F(y)
                    for other,_ in table[:n]:
                        if other!=x:
                            term/=x-other
                    s+=term
                if s.denominator!=1:
                    return False
            return True

        def children(table,k):
            return [tuple(sorted(table+((k,d*values[k]),))) for d in (-1,1)]

        @lru_cache(None)
        def cost(table,remaining):
            if not admissible(table):
                return 0
            if remaining==0:
                return float('inf')
            return min((1+sum(cost(t,remaining-1) for t in children(table,k))
                        for k in values if k not in dict(table)),default=float('inf'))

        table={}
        for i in (2,4,5):
            outcomes=[]
            for start in children((),i):
                costs=[]
                for j in values:
                    if i==j:
                        continue
                    cs=children(start,j)
                    assert all(map(admissible,cs))
                    costs.append(1+sum(cost(t,2) for t in cs))
                assert cost(start,3)==min(costs)
                outcomes.append(costs)
            assert outcomes[0]==outcomes[1]
            table[i]=outcomes[0]
        for i,j in combinations(values,2):
            assert all(admissible(t) for s in children((),i) for t in children(s,j))
        inf = float('inf')
        assert table=={2:[5,inf,5,4],4:[5,inf,5,5],5:[inf]*4}
        for s in children((),2):
            for t in children(s,8):
                same=dict(t)[2]==dict(t)[8]
                for u in children(t,4 if same else 5):
                    if admissible(u):
                        assert same and not any(map(admissible,children(u,6)))
        return {f'Split at j={i}.':1+2*min(row)<=9 for i,row in table.items()}


    def _descent():
        start = (1,2,3,7,11,14,15)
        target = (1,2,3,5,7,10,15)

        @lru_cache(None)
        def term(a,b):
            return F((b-a)**2,a*a)

        def energy(state):
            return sum(term(a,b) for a,b in zip(state,state[1:]))

        def step(state,i):
            a,b = state[i-1],state[i+1]
            def score(m):
                return term(a,m)+term(m,b)
            m=min(range(a+1,b),key=score)
            if score(m)<score(state[i]):
                return state[:i]+(m,)+state[i+1:]

        assert all(energy((1,)+xs+(15,))>energy(target)
                   for xs in combinations(range(2,15),5) if xs!=target[1:-1])
        state=start
        for i,value in zip((4,3,4,5,4,5),(10,5,8,11,7,10)):
            state=step(state,i)
            assert state[i]==value
        assert state==target
        answers={}
        for i,counts in ((3,[1,2,3,4,4,3,3]),(4,[1,3,5,6,5,4]),(5,[1,3,4,7,7,5,4])):
            first = step(start,i)
            assert first[i]==start[i]-1
            frontier = {first}
            for depth,n in enumerate(counts,1):
                assert len(frontier)==n
                if target in frontier:
                    break
                frontier={t for s in frontier for j in range(1,6) for t in [step(s,j)] if t}
            assert depth==len(counts) and target in frontier
            answers[f'Update index {i}.']=depth<=6
        return answers



    def _pair_sums():
        S=frozenset((-7,-6,-5,-4,-2,-1,2,3,4,5,6))
        targets=(1,-1,-3,0)

        def pairs(U,k):
            return [(a,b) for a,b in combinations(sorted(U),2) if a+b==k]

        def fixed(U,requests):
            return not requests or any(fixed(U.difference(p),requests[1:])
                                       for p in pairs(U,requests[0]))

        @lru_cache(None)
        def safe(U,requests,n):
            return n==0 or all(can_answer(U,requests,n,t) for t in requests)

        def can_answer(U,requests,n,t):
            return any(safe(U.difference(p),tuple(k for k in requests if k!=t),n-1)
                       for p in pairs(U,t))

        result={}
        for x,y in ((-7,5),(-5,3),(-4,2)):
            assert {x,y}<=S and x+y==-2 and x!=y
            U=S.difference((x,y))
            assert all(fixed(U,t) for t in combinations(targets,3))
            assert safe(U,targets,2)
            if x==-7:
                assert not fixed(U,targets)
                for t,p in zip(targets,((-5,6),(-5,4),(-6,3),(-6,6))):
                    assert p in pairs(U,t)
                    assert safe(U.difference(p),tuple(k for k in targets if k!=t),2)
            else:
                t=0 if x==-5 else 1
                counter={(-6,6):1,(-4,4):1,(-2,2):-1} if x==-5 else {(-5,6):-1,(-2,3):-1}
                assert set(pairs(U,t))==set(counter)
                for p,u in counter.items():
                    assert not can_answer(U.difference(p),tuple(k for k in targets if k!=t),2,u)
            result[f'Remove {{−{-x},{y}}}.']=safe(U,targets,3)
        return result


    def _squaring():
        digits=(-6,1,3,5)
        errors=(-1,2)

        def outcomes(r,d):
            return {2*r+e-d for e in errors}

        lower,upper=min(digits)-max(errors),max(digits)-min(errors)
        S = set(range(lower,upper+1))
        layers=[S]
        while True:
            T={r for r in S if any(outcomes(r,d)<=S for d in digits)}
            if T==S:
                break
            layers.append(T)
            S=T
        assert layers==[set(range(-8,7)),set(range(-6,5)),set(range(-5,4)),
                        set(range(-5,4))-{ -2 },{-4,-3,-1,0,1,2,3}]
        assert all(outcomes(r,d)<=S for r,d in zip(sorted(S),(-6,-6,1,3,1,3,5)))
        assert all(outcomes(0,d)<=layers[1] for d in (1,3,5))
        return {f'Choose d₁={d}.':outcomes(0,d)<=S for d in (1,3,5)}


    def _maximum_order():
        p,q=(2,4,2,8,4),(4,10,4,6,2)
        start=(F(1),)*5

        def moves(c):
            d={}
            for i in range(5):
                v=(p[i]*c[(i+1)%5]+q[i]*c[(i+2)%5])/10
                if v<c[i]:
                    d[i]=c[:i]+(v,)+c[i+1:]
            return d

        def complete(c,steps):
            frontier={c}
            for _ in range(steps):
                frontier |= {s for t in frontier for s in moves(t).values()}
            return min(map(max,frontier))

        table,short={},[]
        for i,c in moves(start).items():
            assert c[i]==F(3,5)
            short.append(min(map(sum,moves(c).values())))
            table[i]={j:10**6*complete(t,4) for j,t in moves(c).items()}
        assert len(set(short))==1
        assert table=={0:{2:804800,4:712640},2:{0:670144,4:804800},4:{0:839360,2:681920}}
        state=start
        for j in (2,0,4,3,2,1):
            state=moves(state)[j]
        assert tuple(10**6*x for x in state)==(440000,670144,263360,564800,376000)
        return {f'Update index {i}.':min(d.values())<=675000 for i,d in table.items()}


    def _graphs():
        def mul(a,b):
            x,y,z,w=a
            e,f,g,h=b
            return x*e+y*g,x*f+y*h,z*e+w*g,z*f+w*h

        def det(a):
            x,y,z,w=a
            return x*w-y*z

        def inv(a):
            x,y,z,w=a
            return tuple(F(k,det(a)) for k in (w,-y,-z,x))

        def sub(a,b):
            return tuple(x-y for x,y in zip(a,b))

        a=(1,2,0,0)
        b=(-1,2,1,2)
        c=(1,0,2,2)
        d=(1,-1,-2,-1)
        assert all(det(sub(x,y)) for x,y in combinations([a,b,c,d],2))

        def h(m):
            return mul(sub(m,a),inv(sub(b,m)))

        def norm(m):
            return mul(inv(h(c)),h(m))

        k=norm(d)
        assert k==(1,F(4,3),F(1,5),F(7,15)) and det(k)
        out={}
        for e in ((1,-2,-1,0),(0,-2,-1,1),(0,-1,-2,1)):
            assert all(det(sub(e,m)) for m in (a,b,c,d))
            assert det(e)==-2 and e[0]+e[3]==1
            m=norm(e)
            if e[0]==0:
                assert m=={ -2:(F(11,9),F(19,9),F(2,9),F(11,18)),
                            -1:(F(11,10),F(17,10),F(3,20),F(11,20)) }[e[1]]
            # If m fails to commute with k, k itself gives a counterexample.
            # Otherwise certify m is a linear combination of k and identity.
            possible=mul(k,m)==mul(m,k)
            if possible:
                assert m==sub(tuple(F(5,4)*x for x in k),(F(1,12),0,0,F(1,12)))
            w,x,y,z=e
            out[f'Take E=[[{w},{x}],[{y},{z}]].']=possible
        return out


    def _circle():
        def square(p):
            coefficients=[0]*(2*len(p)-1)
            for i,x in enumerate(p):
                for j,y in enumerate(p):
                    coefficients[i+j]+=x*y
            return coefficients

        p=[-6,4,0,2]
        results={}
        for a,b in ((6,8),(7,7),(5,6)):
            q=[8,b,a,2,1]
            value=square(q)
            for i,x in enumerate(square(p)):
                value[i]+=x
            # Find the only possible monic square root by descending coefficients.
            root=[F(0)]*4+[F(1)]
            for j in (3,2,1,0):
                root[j]=(value[4+j]-square(root)[4+j])/F(2)
            diff=[x-y for x,y in zip(root,q)]
            assert diff==[14-2*a,-4,2,0,0]
            assert square(root)[0]-q[0]**2=={5:80,6:36,7:0}[a]
            results[f'Use (a,b)=({a},{b}).']=square(root)==value
            if a==6:
                r,s=[3,1,1],[-1,1]
                rs=[sum(x*y for i,x in enumerate(r) for j,y in enumerate(s) if i+j==k)
                    for k in range(4)]
                assert p==[2*x for x in rs]
                assert q==[x-y for x,y in zip(square(r),square(s)+[0,0])]
                assert root==[x+y for x,y in zip(square(r),square(s)+[0,0])]
        # The base Q=(t^2+4)((t+1)^2+1). The two perturbations give
        # Q+(t-1/2)^2-1/4 and (t^2+3)(t+1)^2+t^2+5.
        return results


    _CHECKS={
        'midpoint-toll':_midpoint,
        'triangular-shortcuts':_triangular,
        'weighted-digit-width':_digits,
        'revealed-complements':_complements,
        'normal-inspection':_normals,
        'remainder-branching':_remainders,
        'ratio-descent-time':_descent,
        'successive-pair-sums':_pair_sums,
        'adversarial-squaring':_squaring,
        'maximum-update-order':_maximum_order,
        'invariant-graph-coordinates':_graphs,
        'circle-double-cover':_circle,
    }


    def verify(q):
        """Recompute all three outcomes and match the text at the gold letter."""
        assert q['id'].startswith('lean4-')
        name=q['id'][len('lean4-'):]
        assert name in _CHECKS, name
        by_text=_CHECKS[name]()
        assert set(q['options'])==set('ABC')
        assert len(by_text)==3 and set(by_text)==set(q['options'].values())
        winners=[letter for letter,action in q['options'].items() if by_text[action]]
        assert winners==[q['gold']], (name,winners,q['gold'])
        return True
    return verify


def _pp1():
    """Standalone exact checks of the mathematical decisions in pp1."""
    from collections import Counter, defaultdict
    from fractions import Fraction as F
    from functools import lru_cache
    from itertools import combinations, combinations_with_replacement, permutations, product

    def verify(q):
        key=q['id']
        def check(options,good):
            assert len(options)==len(set(options))==3 and set(options)==set(q['options'].values()),key
            assert len(good)==1 and q['options'][q['gold']]==good[0],key
            return True
        if key=='paper4-fourthcurve':
            r=[1,2,3,4,7,8,10]
            words=['0122310','0112320','0120312']
            opts=['Use the word '+x+'.' for x in words]
            ans=[]
            for x,o in zip(words,opts):
                d=defaultdict(list)
                for i,j in combinations_with_replacement(range(7),2):
                    d[r[i]+r[j],int(x[i])^int(x[j])].append(str(i+1)+str(j+1))
                c=[z for z in d.values() if len(z)>1]
                assert c=={'0122310':[],'0112320':[['16','25']],'0120312':[['36','45']]}[x]
                if len(d)==28:ans.append(o)
            return check(opts,ans)
        if key=='paper4-oddcutbasis':
            triples=[tuple(map(int,x)) for x in '013 024 047 056 057 126 235 236 246 247 256 257 346 356 357 367 456 457'.split()]
            opts=[];ans=[]
            for w,target in [('01 24 35 67',[0,0,0,0]),('01 27 34 56',[0,0,0,2]),('05 16 24 37',[0,2,0,0])]:
                opts.append('Use the pairs '+w+'.')
                a={int(i):(j,(-1)**k) for j,p in enumerate(w.split()) for k,i in enumerate(p)}
                assert sum(len({a[i][0] for i in t})==3 for t in triples)==10
                vals=[]
                for x in product((-1,1),repeat=4):
                    s=[x[a[i][0]]*a[i][1] for i in range(8)]
                    v=sum(s[i] for i,j,k in triples if s[i]==s[j]==s[k])
                    vals.append((x,v))
                c=[sum(x[i]*x[j]*x[k]*v for x,v in vals) for i,j,k in combinations(range(4),3)]
                assert c==[4*t for t in target]
                if not any(c):ans.append(opts[-1])
            return check(opts,ans)
        if key=='paper4-mixedcirculation':
            E={'01','04','05','06','12','13','14','17','24','25','26','37','47'}
            def generate(p):
                i=len(p)
                if i==8:yield p;return
                for j in range(8):
                    if j not in p and (i==j or ''.join(sorted(str(i)+str(j))) in E):
                        yield from generate(p+(j,))
            P=list(generate(()))
            assert len(P)==304
            def z(x,p,tri=False):
                return sum((x[i]<x[j])-(x[i]>x[j]) for i,j in enumerate(p) if not tri or p[p[j]]==i)
            u='02537164';ans=[];opts=[]
            for x,target in [('04635271',0),('06437251',24),('04635721',-360)]:
                opts.append('Use r='+x+'.')
                assert sum(z(x,p)**2 for p in P)==436
                assert sum(z(x,p,True)*z(u,p,True) for p in P)==-56
                v=sum(z(x,p)*z(u,p) for p in P)
                assert v==target
                if not v:ans.append(opts[-1])
            return check(opts,ans)
        if key=='paper4-twoaverages':
            types=[(6,5),(6,2,2,1),(4,3,3,1),(6,4,1),(5,3,3)]
            d=[]
            for t in types:
                f=Counter(sum(x) for n in range(len(t)+1) for x in combinations(t,n))
                assert f[5]==1
                d.append(tuple(f[j]-f[j-1] for j in range(1,6)))
            assert d==[(-1,0,0,0,1),(0,1,0,-1,0),(0,-1,2,1,-2),(0,-1,0,1,0),(-1,0,2,-2,1)]
            opts=[];ans=[]
            for i,j in [(0,1),(0,2),(3,4)]:
                opts.append('Use types '+str(types[i]).replace(' ','')+' and '+str(types[j]).replace(' ','')+'.')
                active=[k+1 for k,(x,y) in enumerate(zip(d[i],d[j])) if x*y]
                assert active==[[],[5],[4]][len(opts)-1]
                if not active:ans.append(opts[-1])
            return check(opts,ans)

        if key=='paper4-twowaythreshold':
            own=('1110','0000','1100','0101')
            other=('1100','0111','1101')
            def deficit(w):
                return max(t.count('0')-t.count('1') for s in (w,w[::-1]) for i in range(len(s)+1) for t in [s[i:]])
            def choose(w,ours,theirs):
                if not ours:return deficit(w)
                return min(max(choose(w+x+y,ours-{x},theirs-{y})for y in theirs) if theirs else deficit(w+x) for x in ours)
            opts=[];ans=[]
            for x in ['1110','1100','0101']:
                opts.append('Open with '+x+'.')
                rem=set(own)-{x}
                possible=[]
                for a,b,c in permutations(other):
                    good={u for u,v,t in permutations(rem) if deficit(x+a+u+b+v+c+t)<=2}
                    assert good
                    if a=='1101': possible.append(good)
                val=[choose(x+y,rem,set(other)-{y})for y in other]
                assert val==([2,2,2] if x=='1110' else [2,2,3])
                if x!='1110':assert possible==[{'0000'},rem-{'0000','1110'}]
                if max(val)<=2:ans.append(opts[-1])
            return check(opts,ans)
        if key=='paper4-postponedminor':
            M=[list(map(int,s)) for s in '10100010 01110100 11100111 01101011 01010001 01001010 00010110'.split()]
            def det(m):
                if not m:return 1
                return sum((-1)**i*x*det([r[:i]+r[i+1:]for r in m[1:]])for i,x in enumerate(m[0]) if x)
            start=tuple((-1)**i*det([r[:i]+r[i+1:]for r in M])for i in range(8))
            assert start==(-5,3,1,-2,-7,-2,4,-1)
            def new(v):return {-x-y for x,y in combinations(v,2)}
            opts=[];ans=[]
            for a,b,t in [(-5,-2,({1,2,3,4,6,7,8,9,12},{8,12})),(-5,-1,({2,3,7,8},{9,12})),(-7,-2,({2,3,7,8},{6,12}))]:
                opts.append(('Use the entries %d and %d in the first row.'%(a,b)).replace('-','−'))
                h=start+(-a-b,)
                assert (a,b) in set(combinations(start,2)) or (b,a) in set(combinations(start,2))
                def valid(last,mass):
                    z=sum(abs(i) for i in h if i<0)-mass
                    return {y for y in new(h) if y>0 and z<0 and z in new(h+(y,)) and last in new(h+(y,z))}
                v,w=valid(2,23),valid(7,32)
                assert (v,w)==t
                if v&w:ans.append(opts[-1])
            return check(opts,ans)
        if key=='paper4-lateclosure':
            def single(seq):
                d=list(range(40))
                def top(i):
                    while d[i]!=i:i=d[i]
                    return i
                for n,t in enumerate(seq):
                    for p in t.split():
                        i,j=map(int,p)
                        d[top(10*n+i)]=top(10*n+j)
                    for j in range(5):d[top(10*n+5+j)]=top((10*n+10+j)%40)
                return len({top(i)for i in range(40)})==1
            E=['06 12 37 45 89','04 15 29 37 68']
            H=['04 18 23 56 79','08 17 25 39 46','07 14 26 39 58']
            opts=[];ans=[]
            for p,t in [('09 12 37 48 56',[[1,2,0],[2,1,0]]),('06 18 25 39 47',[[0,1,1],[1,1,2]]),('06 17 29 35 48',[[1,0,2],[1,1,1]])]:
                opts.append('Start with '+p+'.')
                r=[[sum(single((p,a,b,c))for c in E)for b in H]for a in E]
                assert r==t and sum(map(sum,r))==6
                assert all(any(single((p,a,b,c))for b in H) for a,c in product(E,repeat=2))
                if all(max(u)==2 for u in r):ans.append(opts[-1])
            return check(opts,ans)
        if key=='paper4-finitehorizonmix':
            def fixed(M,h,p):
                a,b,c,d=(h[int(j)]for j in M)
                return min(c+(a-c)*p,d+(b-d)*p)
            def value(M,h):
                a,b,c,d=(h[int(j)]for j in M)
                p=[F(0),F(1)]
                if a-b-c+d:p.append((d-c)/(a-b-c+d))
                return max(fixed(M,h,x)for x in p if 0<=x<=1)
            H=[[F(0)]*5+[F(1),F(0)]]
            for i in range(4):H.append([value(M,H[-1])for M in ['6116','4541','4351','5305','2226']]+[F(1),F(0)])
            assert [h[:5] for h in H[1:]]==[[0,0,0,F(1,2),0],[0,0,F(1,3),F(2,3),0],[0,0,F(2,5),F(3,4),F(1,3)],[0,F(1,3),F(9,17),F(4,5),F(2,5)]]
            ps=[F(1,4),F(1,2),F(3,4)]
            opts=['Play a=0 with probability '+str(p)+'.' for p in ps]
            a,b,c=[[fixed('1240',h,p)for p in ps]for h in H[2:]]
            assert a==[0]*3 and b==[F(1,10),F(1,6),F(1,12)] and c==[F(9,68),F(9,34),F(7,20)]
            return check(opts,[o for o,v in zip(opts,c)if v==max(c)])

        if key=='paper4-mergerqueries':
            w=list(map(int,'000202111022210002221220020202222021'))
            cells=['02','03','24','34','42','43','44']
            def connected(bits,t):
                p=list(range(36))
                def top(i):
                    while p[i]!=i:i=p[i]
                    return i
                def link(i,j):
                    if w[i]<=t and w[j]<=t:p[top(i)]=top(j)
                for i in range(36):
                    if i%6<5:link(i,i+1)
                    if i<30:link(i,i+6)
                    if i%6<5 and i<30:
                        a='%d%d'%divmod(i,6)
                        if a in cells and bits[cells.index(a)]:link(i+1,i+6)
                        else:link(i,i+7)
                return top(0)==top(33)
            allbits=frozenset(product((0,1),repeat=7))
            L,U=[frozenset(b for b in allbits if connected(b,t)) for t in (0,1)]
            assert L<U and (len(L),len(U))==(8,72)
            yes=U-L
            def children(S,i):
                F=frozenset(b for b in S if b[i]);return S-F,F
            @lru_cache(None)
            def depth(S):
                if S<=yes or S.isdisjoint(yes):return 0
                return 1+min(max(map(depth,ch))for i in range(7) for ch in [children(S,i)]if all(ch))
            opts=[];ans=[]
            for x,want,c in [('34',(1,3),32),('02',(4,4),36),('42',(4,4),4)]:
                opts.append('Inspect square '+x+'.')
                i=cells.index(x)
                assert any(b[:i]+(1-b[i],)+b[i+1:] not in yes for b in yes)
                ch=children(allbits,i)
                d=tuple(map(depth,ch))
                assert d==want and len(ch[1]&yes)==c
                if max(d)<=3:ans.append(opts[-1])
            return check(opts,ans)
        if key=='paper4-rainbowcommit':
            words='11000 00110 01010 01101 10011 00111 01011 10010 01001 00000 11100'.split()
            cases=[(2,'0000 0001 0101 1001 1010 1011 1110'),(8,'0000 0001 0110 1001 1010 1011 1110'),(9,'0000 0001 1001 1010 1011 1110 1111')]
            opts=[];ans=[]
            for k,target in cases:
                opts.append('Put colors 1 and %d on cycle 0.'%k)
                assert words[1][0]==words[k][0]=='0'
                free=set(range(11))-{1,k}
                def slack(s):
                    return min(sum(any(words[j][i+1]==s[i]for i in t) for j in free)-2*n for n in range(1,5)for t in combinations(range(4),n))
                scores={''.join(s):slack(s)for s in product('01',repeat=4)}
                def missing(n):
                    return {(i+1,a+b) for i in range(4) for a,b in product('01',repeat=2)
                            if not any(v>=n and s[i]==a and s[(i+1)%4]==b for s,v in scores.items())}
                assert not missing(0)
                assert sorted(s for s,v in scores.items()if v>=1)==target.split()
                m=missing(1)
                assert m=={2:set(),8:{(2,'10')},9:{(1,'01'),(2,'10')}}[k]
                if not m:ans.append(opts[-1])
            return check(opts,ans)
        if key=='paper4-irrevocablerepair':
            forbidden=[frozenset(map(int,w))for w in '478 089 126 278 349 019 028 259 347 469 258 168'.split()]
            orig=frozenset(range(5));incoming=frozenset(range(5,10))
            @lru_cache(None)
            def nextsets(S,x):
                return [T for i in S&orig for T in [(S|{x})-{i}] if not any(f<=T for f in forbidden)]
            @lru_cache(None)
            def online(S,rem):
                return len(rem)==2 or all(any(online(T,rem-{x})for T in nextsets(S,x)) for x in rem)
            def offline(S,p):
                return not p or any(offline(T,p[1:])for T in nextsets(S,p[0]))
            opts=[];ans=[]
            for i,v,w in [(4,[4,2,4,2,2],[3,2,4,2,2]),(1,[4,4,2,2,2],[3,3,1,0,1]),(3,[4,2,4,2,2],[3,0,2,0,0])]:
                opts.append('Delete %d now.'%i)
                S=orig-{i}
                assert all(offline(S,p)for p in permutations(incoming,3))
                a=[len(nextsets(S,x))for x in sorted(incoming)]
                b=[sum(online(T,incoming-{x})for T in nextsets(S,x))for x in sorted(incoming)]
                assert a==v and b==w
                if min(b)>0:ans.append(opts[-1])
            return check(opts,ans)
        if key=='paper4-factorrepair':
            A='567 134 046 017 358 248 127 356 028'.split()
            def gen(p):
                if len(p)==9:yield p;return
                for j in A[len(p)]:
                    if j not in p:yield from gen(p+j)
            P=set(gen(''))
            assert len(P)==50
            def good(p):
                E=[set() for _ in range(18)]
                for i,a in enumerate(A):
                    for j in a:
                        if j!=p[i]:
                            E[i].add(int(j)+9);E[int(j)+9].add(i)
                assert all(len(s)==2 for s in E)
                seen={0};todo=[0]
                while todo:
                    t=E[todo.pop()]-seen
                    seen.update(t);todo.extend(t)
                return len(seen)==18
            H={p for p in P if good(p)}
            assert len(H)==28
            near={p:{q for q in P if 2<=sum(i!=j for i,j in zip(p,q))<=3}for p in P}
            opts=[];ans=[]
            for p,target in [('514038762',[1,1,1,1,1,2,2,1,2]),('610754238',[1,1,2,3,1,1,1,1,2]),('746038152',[1,2,1,1,2,1,1,3,1])]:
                assert p in H
                opts.append('Start with '+p+'.')
                def reach(i):
                    ok={q for q in P if q[i]!=p[i]}
                    S=ok&H
                    for k in range(1,len(P)+1):
                        if S&near[p]:return k
                        step={q for q in ok if near[q]&S}-S
                        if not step:break
                        S|=step
                    return None
                d=[reach(i)for i in range(9)]
                assert d==target and d.count(1)==6
                if max(d)<=2:ans.append(opts[-1])
            return check(opts,ans)
        raise ValueError('Unknown paper decision '+key)
    return verify


CHECKS = {
    "ap1": _ap1(),
    "ar1": _ar1(),
    "hp1": _hp1(),
    "lp1": _lp1(),
    "pp1": _pp1(),
}
