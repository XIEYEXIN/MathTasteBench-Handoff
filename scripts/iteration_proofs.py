"""Exact finite checks for independent pairs. No CLI calls or answer records."""


REGISTERED = {'s51f': 'ca7a3dccc177bb503c85739dd1cf14d4247b15289fdbf9ce0a94a177bef40c40', 's51g': 'ac5c5b41edc594f8c36075aa024254b8ba979d33b27e8b123bf832a69a02b5a4', 's51i': 'a082eb2108141d31952d2b1fffc59302ece58a26c037c8a758cec8c05c7b6f2e', 's51j': '51b824571c21143847959a56ebb9f029587957f0bed928d9902de1985a14000f'}


CASES = {'surplus': 'aops', 'altitudes': 'aops', 'orbitkeys': 'lean', 'envelopes': 'lean', 'green': 'hle', 'modes': 'hle', 'filters': 'hle', 'prior': 'hle', 'queens': 'hle', 'replies': 'hle', 'quintics': 'lean', 'charging': 'lean', 'rings': 'paper', 'observation': 'paper', 'uppermom': 'paper', 'accounts': 'paper', 'silhouette': 'paper', 'cargo': 'paper', 'bundles': 'aops', 'quarterturn': 'aops', 'factorialgap': 'aops2', 'quotienttree': 'aops', 'balances': 'lean', 'residuerays': 'lean'}


def aops(spec):
    """Exact reconstruction for the six AoPS families. Uses only the standard library."""
    from fractions import Fraction as Q
    from itertools import product,combinations
    from collections import Counter


    def _surplus():
        # For d=3s², the centered roots have sum 0 and polynomial t³-3s²t-u.
        # At the two stationary points ±s it must straddle 0, so u<=2s³.
        # The upper endpoint is attained by (1+2s,1-s,1-s) for every 0<=s<1.
        for k in (2,4):
            good=[]
            for j,h in enumerate((Q(1,2),Q(2,3))):
                def difference(x,y):
                    z=3-x-y
                    d=3-x*y-y*z-z*x
                    u=(x-1)*(y-1)*(z-1)
                    L=sum((a*b-1)**2-(a*b-1+h*(c-1))**2 for a,b,c in ((x,y,z),(y,z,x),(z,x,y)))
                    return L-d*Q(4+k-2*k*d,6),d,u
                # The difference is degree <=4 in each variable after eliminating z.
                for x,y in product(range(-2,3),repeat=2):
                    delta,d,u=difference(x,y)
                    assert delta==(4*h-2*h*h)*d-6*h*u-d*Q(4+k-2*k*d,6)
                s=2*h/k
                assert 0<s<1 and h>0 and k>0
                delta,d,u=difference(1+2*s,1-s)
                minimum=4*h-2*h*h-Q(4+k,6)-4*h*h/k
                assert d==3*s*s and u==2*s**3 and delta==d*minimum
                assert difference(1,1)[0]==0 and minimum<=0
                if minimum==0:
                    good.append(j)
            yield good


    def _altitudes():
        # Write U=1+|a|² and cycle with all off-diagonal products -1.
        # D has Y:Z=V:W, but X has B:C=W:V, so M is diagonal in the
        # two barycentric frames. Derive its powers and exhibit a witness.
        a=((1,0),(-1,1),(-1,-2))
        dot=lambda v,w: sum(x*y for x,y in zip(v,w))
        sub=lambda v,w: tuple(x-y for x,y in zip(v,w))
        dist2=lambda v,w: dot(sub(v,w),sub(v,w))
        def foot(p,b,c):
            t=Q(dot(sub(p,b),sub(c,b)),dist2(b,c))
            return 1-t,t
        H=(0,0)
        I=range(3)
        around=[(i,(i+1)%3,(i+2)%3) for i in I]
        U=[1+dot(v,v) for v in a]
        assert all(dot(a[j],a[k])==-1 for _,j,k in around)
        X=[tuple(-Q(z,u-1) for z in v) for v,u in zip(a,U)]
        P=(1,1,-1)
        assert sum(dist2(X[j],X[k])/P[i] for i,j,k in around)==0
        for ref in ('H','O'):
            powers=[]
            for h in (1,2):
                ratios=[]
                for i,j,k in around:
                    d,e=foot(H,X[j],X[k])
                    b,c=foot(H,a[j],a[k]) if ref=='H' else (Q(1,2),Q(1,2))
                    assert d/e==Q(U[j],U[k]) and b/c==(Q(U[k],U[j]) if ref=='H' else 1)
                    ratios.append(d*U[k]**h*c==e*U[j]**h*b)
                if all(ratios):
                    powers.append(h)
            h,=powers
            # In general |YZ|²=(V+W)/((V−1)(W−1)). The transformed line
            # has coefficients (U−1)/U^h. Both choices are tested at P.
            r=[dist2(a[j],a[k])*U[i]**h*P[i] for i,j,k in around]
            good=[t-1 for t in (1,2) if sum(r[i]*Q(U[i]-1,U[i]**t) for i in I)==0]
            assert good==[h-1]
            yield good


    def _bundles():
        # The sum of two base-three indicator masks has digits in {0,1,2}.
        # Subtracting such a sum from 222...2 entails no borrow.
        packets=(49,51,54,56)
        scores=((537,553,524,556),(537,539,520,574),(537,549,544,540))
        choices=[[] for _ in packets]
        for x in combinations(range(1,15),7):
            if sum(x) in packets:
                choices[packets.index(sum(x))].append((sum(3**(i-1) for i in x),
                                                      sum(i*(20-i) for i in x),x))
        total=3**14-1
        for mark in (0,3,5):
            counts=[]
            for s in scores:
                def count(selected):
                    a,b,c,d=[[m for m,v,x in row if (i not in selected or v==s[i])
                             and (i or not mark or mark in x)] for i,row in enumerate(choices)]
                    right=Counter(t+z for t in c for z in d)
                    return sum(right[total-u-v] for u in a for v in b)
                counts.append(count(range(4)))
                assert all(count(pair)>0 for pair in combinations(range(4),2))
            if mark:
                assert sum(counts)==1
                yield [i for i,c in enumerate(counts) if c]
            else:
                assert counts==[5,3,5]


    def _quarterturn():
        shared=[(0,7),(1,3),(2,9),(4,22),(6,8),(12,19),(13,15),(14,21),(18,20)]
        swaps=[[(5,10),(11,16),(17,23)],[(5,11),(10,17),(16,23)]]
        I=range(24)
        for b in (3,15):
            pair=lambda i:(b+6-i)%24
            assert all(i!=pair(i) and pair(pair(i))==i for i in I)
            # Signed logarithmic steps of an actual array in base 2.
            e=[1 if i< pair(i) else -1 for i in I]
            for i in (22,10):
                e[i],e[pair(i)]=1,-1
            h=[0]
            for x in e:
                h.append(h[-1]+x)
            assert h[-1]==0
            M=lambda i,j: Q(2)**(h[i%24]-h[(j+7)%24])
            for i,j in product(I,repeat=2):
                u,v,w,z=M(i,j),M(i+1,j),M(i+1,j+1),M(i,j+1)
                assert u*M(j+7,b-i)==1
                assert (u/v+v/w+w/z+z/u)*(v/u+w/v+z/w+u/z)==4*(u/w+v/z+w/u+z/v)
            good=[]
            for t,more in enumerate(swaps):
                perm=dict(shared+more)
                perm.update({v:u for u,v in shared+more})
                assert len(perm)==24 and all(perm[perm[i]]==i for i in I)
                if all(perm[pair(i)]==pair(perm[i]) for i in I):
                    good.append(t)
                else:
                    assert e[perm[4]]==e[perm[pair(4)]]==1
            yield good


    def _orbitbound():
        # Use exact rational symmetric elimination, independently of the Fourier proof.
        I=range(16)
        def psd(M):
            while M:
                a=M[0][0]
                if a<0 or (not a and any(M[0])):
                    return False
                M=[[x-(Q(row[0]*y,a) if a else 0) for x,y in zip(row[1:],M[0][1:])]
                   for row in M[1:]]
            return True
        for s,d in [(2,[2,1,-1,-2,0,2,1,-1]),(6,[2,2,1,1,0,-1,-1,-2])]:
            z=d+[-t for t in d]
            assert sum(z)==0
            good=[]
            for t,S in enumerate(((0,1,3,7,11),(0,1,4,6,8))):
                masks={tuple(sorted((i+j)%16 for j in S)) for i in I}
                assert len(masks)==16
                M=[[0]*16 for _ in I]
                for mask in masks:
                    for x,y in product(mask,repeat=2):
                        M[x][y]+=4
                for i in I:
                    j=(i+s)%16
                    M[i][i]-=5
                    M[j][j]-=5
                    M[i][j]+=5
                    M[j][i]+=5
                if psd(M):
                    good.append(t)
                else:
                    # ln x_i=epsilon*z_i makes the leading coefficient negative.
                    assert sum(M[i][j]*z[i]*z[j] for i,j in product(I,repeat=2))==-332
            yield good


    def _quotienttree():
        lemmas=[((5,9),(7,10)),((0,8),(2,9)),((1,6),(9,10)),((0,10),(5,8)),
                ((0,4),(7,8)),((2,10),(4,9)),((0,2),(4,5)),((3,5),(8,9)),((1,4),(6,7))]
        indices=set(range(9))
        late=((4,7),(0,5))
        def connected(s,a,b):
            edges=[a,b]+[e for k in s for e in lemmas[k]]
            known={0}
            for _ in range(10):
                for u,v in edges:
                    if u in known or v in known:
                        known.update((u,v))
            return len(known)==11
        for r in (7,8):
            early=((1,r),(3,8))
            # Four-lemma sets close a branch iff all eleven interpolated values agree.
            full={(a,b):[set(s) for s in combinations(indices,4) if connected(s,a,b)]
                  for a,b in product(early,late)}
            good=[]
            for i,x in enumerate((0,6,1)):
                assert all(any(x in s for s in branch) for branch in full.values())
                works=[y for y in indices-{x}
                       if all(any(all(any({x,y,z}<=s for s in full[a,b]) for b in late)
                                  for z in indices-{x,y}) for a in early)]
                if works:
                    assert len(works)==1
                    good.append(i)
            yield good


    def check(a):
        tests={'surplus':_surplus,'altitudes':_altitudes,'bundles':_bundles,
               'quarterturn':_quarterturn,'orbitbound':_orbitbound,'quotienttree':_quotienttree}
        answer=''
        for result in tests[a['name']]():
            assert len(result)==1
            answer+=list(a['options'])[result[0]]
        assert len(answer)==2 and answer[0]!=answer[1]
        return answer
    return check(spec)


def aops2(spec):
    """Exact checks for the additional AoPS families, independent of the written keys."""
    from fractions import Fraction as Q
    from itertools import product, combinations


    def _factorialgap():
        groups=[((1,4),(2,3),(5,6),(7,8)),((1,3),(2,5),(4,8),(6,7))]
        for t in (13,15):
            w=[0,t,18-t,9,2,8,3,6,11]
            good=[]
            for option,pairs in enumerate(groups):
                c=[w[i]+w[j] for i,j in pairs]
                assert sum(c)==57 and all(0<x<60 for x in c)
                # On [k,k+1) the minimum occurs just to the left of k+1.
                # For x>=20, floor(x)>x-1>=57x/60.
                mins=[k-sum((x*(k+1)-1)//60 for x in c) for k in range(1,20)]
                assert min(mins)>=0
                if min(mins):
                    good.append(option)
                else:
                    k=mins.index(0)+1
                    for p in (61,101,1009):
                        n=(k+1)*p-1
                        assert n<p*p and n//p==sum((x*n//60)//p for x in c)
            yield good


    def _momentpath():
        A=frozenset((0,8,24,32))
        def advance(s):
            return {s|{j} for j in {(u+v)//2 for u,v in combinations(s,2) if (u+v)%2==0}-s}
        def layer(s,k):
            sets={s}
            for _ in range(k):
                sets={t for u in sets for t in advance(u)}
            return sets
        for r in (23,25):
            requests=[{7,27},{9,31},{5,r}]
            good=[]
            for i,b in enumerate((12,20,4)):
                assert A|{b} in advance(A)
                cover=[]
                for s in layer(A|{b},2):
                    # The inference set grows monotonically. Here all routes
                    # extend to six, so earlier completion is included.
                    last=layer(s,3)
                    assert last
                    cover.append({j for j,t in enumerate(requests) if any(t<=u for u in last)})
                assert all(any(set(p)<=c for c in cover) for p in combinations(range(3),2))
                if any(len(c)==3 for c in cover):
                    good.append(i)
            yield good


    def check(a):
        tests={'factorialgap':_factorialgap,'momentpath':_momentpath}
        answer=''
        for result in tests[a['name']]():
            assert len(result)==1
            answer+=list(a['options'])[result[0]]
        assert len(answer)==2 and answer[0]!=answer[1]
        return answer
    return check(spec)


def hle(spec):
    """Exact checks of the six HLE transfers. Only Python's standard library is used."""
    from fractions import Fraction as Q
    from itertools import permutations, product
    from functools import lru_cache
    from collections import Counter
    import re


    def _pick(items):
        wins = [k for k, yes in items if yes]
        if len(wins) != 1:
            raise ValueError("Not uniquely decided")
        return wins[0]


    def _ints(text):
        return tuple(map(int, re.findall(r"-?\d+",text)))


    def _green(a):
        D = ((1,2,9), (9,1,2), (10,1,1))
        def row_bound(s, d, w, w_i):
            # A fixed h slices the box in a polytope. A maximizing vertex has
            # at most one fractional coordinate. Scan every edge, even nongreedy ones.
            vals = []
            for k in range(3):
                i,j = [z for z in range(3) if z != k]
                for x,y in product((0,d[i]),(0,d[j])):
                    c,b = s-x-y, w[i]*x+w[j]*y
                    edge = lambda t: abs((c-t)*(b+w[k]*t))/Q(w_i)
                    assert max(edge(0),edge(d[k])) < 78
                    t = Q(c*w[k]-b, 2*w[k])
                    vals.append(edge(max(0, min(d[k], t))))
                    vals.extend([edge(0),edge(d[k])])
            return max(vals)
        def score(s,w):
            return max(row_bound(*z,w,p) for z,p in zip(zip(s,D),w))
        return ''.join(_pick((k,score(_ints(o),_ints(t)) < 78) for k,t in a["options"].items())
                       for o in a["opening"])


    def _modes(a):
        # Recover characters on all classes, using exact traces of projector terms.
        dims = tuple(map(_ints,a["options"].values()))
        def chars(g):
            x = sum(i==j for i,j in enumerate(g))-1
            y = sum(i==g[j] for i,j in enumerate(g))-1
            e = (-1)**sum(v>u for i,v in enumerate(g) for u in g[i+1:])
            w = (x*x+y)//2-1-x
            return 1,e,x,e*x,w,e*w,(x*x-y)//2
        reps = [(0,1,2,3,4),(1,0,2,3,4),(1,0,3,2,4),(1,2,0,3,4),
                (1,2,0,4,3),(1,2,3,0,4),(1,2,3,4,0)]
        def target(q,g):
            x=chars(g)[2]
            z=sum(i==g[g[g[i]]] for i in range(5))-1
            num=0
            for slot,move in product(range(2),repeat=2):
                fixed=0
                for p in permutations(range(5)):
                    r=p[2:3]+p[:2]+p[3:] if slot else p
                    if move:
                        r=r[:3]+r[3:][::-1]
                    fixed+=all(g[j]==i for i,j in zip(p,r))
                coef=sum(((-1)**(j==q))**move * ((2 if j==0 else -1) if slot else 1)
                         for j in range(3))
                num+=fixed*coef*(z if slot else x**3)
            assert num%6==0
            return num//6
        C = [tuple(sum(x*y for x,y in zip(m,chars(g))) for g in reps) for m in dims]
        assert [len(set(v)) for v in zip(*C)] == [1,1,1,1,3,1,1]
        return ''.join(_pick((k,v==tuple(target(_ints(o)[0],g) for g in reps))
                             for k,v in zip(a["options"],C)) for o in a["opening"])


    def _rank(rows):
        piv = {}
        for row in rows:
            v = list(map(Q,row))
            for i in range(len(v)):
                if v[i]:
                    if i not in piv:
                        piv[i] = [u/v[i] for u in v]
                        break
                    v = [u-v[i]*t for u,t in zip(v,piv[i])]
        return len(piv)


    def _filters(a):
        n=11
        def shift(v,k):
            return v[-k:]+v[:-k]
        def mul(u,v):
            return [sum(t*v[(i-j)%n] for j,t in enumerate(u)) for i in range(n)]
        def rows(k):
            return [[row[(i*k)%n] for i in range(n)] for row in
                    ([1,1,0,1,0,0,0,0,0,0,0],[0,0,1,0,-1,1,0,0,0,0,0])]
        def profile(C):
            assert all(_rank([shift(row,i) for i in range(n)])==n for row in C)
            assert [_rank([shift(row,i) for row in C for i in range(m)]) for m in range(1,7)]==[2,4,6,8,10,11]
        choices = {letter:(_ints(t)[:11], _ints(t)[11:]) for letter,t in a["options"].items()}
        for C in choices.values():
            profile(C)
        yes={}
        for k,h,M in [(4,[1,-2,0,2,0,-2,-2,2,2,-1,-1],[(2,-1),(-1,2)]),
                      (5,[1,-1,-2,1,0,0,0,0,0,0,0],[(1,2),(1,-2)]),
                      (6,[2,-2,2,1,0,0,1,0,-1,-1,-1],[(1,-2),(2,-1)])]:
            P=rows(k)
            profile(P)
            assert _rank(M)==2 and _rank([shift(h,i) for i in range(n)])==n
            W=tuple(tuple(mul(h,[x*p+y*q for p,q in zip(*P)])) for x,y in M)
            # Failures have no linear relation among the four cross-products.
            for C in choices.values():
                assert _rank([mul(v,w) for v in P for w in C]) == (3 if C==W else 4)
            yes[k]=_pick((letter, C==W) for letter,C in choices.items())
        return ''.join(yes[_ints(o)[0]] for o in a["opening"])


    def _prior(a):
        from math import comb, factorial
        # Check every centered likelihood by integration by parts, including signs.
        def integral(p,d):
            if p<d:
                return 0
            return Q(factorial(p)*factorial(p-d+9)*factorial(9),factorial(p-d)*factorial(p-d+19))
        def cell(c,i,j,u,v):
            terms=[comb(5,k)*sum(t*A**k*B**(5-k) for t,(A,B) in
                                zip(c,[(1,2),(2,1),(-1,3),(3,2)])) for k in range(6)]
            return -sum((-1)**(p+q)*comb(4-i,p)*comb(4-j,q)*terms[k]*
                        integral(i+p+u,2+k)*integral(j+q+v,7-k)
                        for p in range(5-i) for q in range(5-j) for k in range(6))
        solved={}
        for label,t in a["options"].items():
            c=_ints(t)
            assert all(cell(c,i,j,0,0)==0 for i,j in product(range(5),repeat=2))
            for z in "xy":
                # The uncentered first moment suffices since the predictive perturbation is zero.
                errors=[cell(c,i,j,int(z=="x"),int(z=="y")) for i,j in product(range(5),repeat=2)]
                assert sum(bool(w) for w in errors) in (0,25)
                solved[z,label]=not any(errors)
        return ''.join(_pick((k,solved[o[-2],k]) for k in a["options"]) for o in a["opening"])


    def _queens(a):
        R = (1,3,5,8,9,11,13)
        def one_axis(pairs,k):
            c = Counter(p[k] for p in pairs)
            return sum(max(c[i],c[-i]) for i in range(1,14))
        def best(C,barred):
            assert all(15-i not in C for i in C)
            pts=[(r-c,r+c-15) for r,c in product(R,C) if r!=c and r+c!=15 and r-c!=barred]
            assert min(one_axis(pts,i) for i in (0,1))>=22
            # Enumerate signs on d instead of e to cross-check the stated argument.
            ds={d for d,e in pts}
            both=[d for d in ds if d>0 and -d in ds]
            free={d for d in ds if -d not in ds}
            return max(one_axis([(d,e) for d,e in pts if d in keep],1)
                       for choices in product(*[(d,-d) for d in both])
                       for keep in [free.union(choices)])
        result=""
        for o in a["opening"]:
            ban=_ints(o.replace("−","-"))[0]
            nums={k:best(_ints(t),ban) for k,t in a["options"].items()}
            assert sorted(nums.values())==[17,17,18]
            label=_pick((k,z>=18)for k,z in nums.items())
            pattern="J AB CI BC ABCH ACJ AHJK" if ban<0 else "BGJ AGI CK ACI ABG A CJK"
            W={(r,ord(t)-64)for r,row in zip(R,pattern.split())for t in row}
            assert len(W)==18 and all(c in _ints(a["options"][label]) and r-c!=ban for r,c in W)
            assert all(x+y!=15 and u+v!=15 and abs(x+y-15)!=abs(u+v-15)
                       for (x,u),(y,v) in product(W,repeat=2))
            result+=label
        return result


    def _replies(a):
        def mask(*coords):
            return sum(1<<i for i in coords)
        lines=[mask(*range(i,i+4))for i in range(0,16,4)]
        cols=[mask(*range(i,16,4))for i in range(4)]
        lines+=cols+[mask(0,5,10,15),mask(3,6,9,12)]
        def win(x):
            return any(x&z==z for z in lines)
        def vacant(x,y):
            return [i for i in range(16) if not ((x|y)>>i)&1]
        @lru_cache(None)
        def after_x(x,y,moves,col,horizon):
            if win(x):
                return True
            if moves>=horizon:
                return False
            legal=vacant(x,y)
            if moves==3 and col>=0:
                legal=[i for i in legal if i%4==col] or legal
            return all(after_y(x,y|(1<<i),moves,col,horizon) for i in legal)
        @lru_cache(None)
        def after_y(x,y,moves,col,horizon):
            return not win(y) and any(after_x(x|(1<<i),y,moves+1,col,horizon) for i in vacant(x,y))
        answer=""
        for o in a["opening"]:
            col=_ints(o)[0]
            scores={}
            for k,t in a["options"].items():
                i=_ints(t)[0]
                x,y=mask(0,6,11,i),mask(2,4,8)
                assert not after_x(x,y,1,col,3) and not after_x(x,y,1,-1,4)
                replies=vacant(x,y)
                losing=[j for j in replies if not after_y(x,y|(1<<j),1,col,4)]
                assert losing=={2:{13:[10,14],9:[],5:[10,14]},3:{13:[],9:[5],5:[9]}}[col][i]
                scores[k]=after_x(x,y,1,col,4)
                if scores[k]:
                    second={2:[3,5,3,1,3,5,3,3,1],3:[12,5,12,5,15,9,5,5,9]}[col]
                    assert all(h in vacant(x,y|(1<<j)) and after_x(x|(1<<h),y|(1<<j),2,col,4)
                               for j,h in zip(replies,second))
            answer+=_pick(scores.items())
        return answer


    def check(a):
        return {"green":_green,"modes":_modes,"filters":_filters,"prior":_prior,
                "queens":_queens,"replies":_replies}[a["name"]](a)
    return check(spec)


def lean(spec):
    """Exact checkers for the six Goedel adaptations. No external packages or answer keys."""
    from itertools import product, combinations, combinations_with_replacement
    from collections import Counter
    from fractions import Fraction as Q
    from functools import lru_cache
    import re
    from math import comb


    def _winners(rows):
        result = []
        for row in rows:
            good = [k for k, value in row.items() if value]
            if len(good) != 1:
                raise ValueError('Expected a unique admissible action')
            result.append(good[0])
        if len(result) != 2 or result[0] == result[1]:
            raise ValueError('Counterfactual did not switch')
        return ''.join(result)


    def _orbits(a, opening):
        vec = list(product(range(3), repeat=2))
        zero = (0, 0)
        def act(code, z):
            u, v, w, t = map(int, code)
            x, y = z
            return (u*x+v*y)%3, (w*x+t*y)%3
        def planes(m, n, d, matrices):
            assert len({act(m, z) for z in vec}) == len({act(n, z) for z in vec}) == 9
            kernels = [set() for _ in range(10)]
            for x, y in product(vec,repeat=2):
                u, v = act(m, x), act(n, y)
                flags = [u == zero, v == zero] + [act(h,act(d,u)) == v for h in matrices]
                assert sum(flags) == (10 if x == y == zero else 1)
                for p, flag in zip(kernels, flags):
                    if flag:
                        p.add(x+y)
            assert all(len(p) == 9 for p in kernels)
            return set(map(frozenset, kernels))
        def restrict(s, i):
            return Counter(frozenset(w for w in p if w[i] == 0) for p in s)
        left, right = [s.split(',') for s in re.findall(r'\{([012,]+)\}',a['history'][0])]
        old = planes('1001','1001','1'+re.search(r'd = ([12])',opening)[1]+'01',left)
        out = {}
        for k, option in a['options'].items():
            m,n = re.findall('[012]{4}',option)
            new = planes(m,n,'1001',right)
            assert all(restrict(old,i) == restrict(new,i) for i in range(4))
            out[k] = old == new
        return out


    def _envelopes(a, opening):
        d = int(re.search('d = ([02])',opening)[1])
        c = (8,6,4-d,2+2*d,7-d,4,5,8)
        assert sum(c) == 44 and sum(i*w for i,w in enumerate(c)) == 154
        guide = ("00 00 00 11 11 00 11 22 45 44 66" if d == 0 else
                 "11 00 00 00 23 00 11 23 35 44 66")
        trials = ("01220100","00110210","01201100","00332210")
        out = {}
        for k,option in a['options'].items():
            omit = dict(enumerate(map(int,re.search('[0-7]{7}',option)[0]),4))
            assert all(0 <= i <= t-i <= 7 for t,i in omit.items())
            table = {t: [(i,t-i) for i in range(max(0,t-7), t//2+1) if i != omit.get(t)]
                     for t in range(2,13)}
            def gap(f):
                return (2*sum(min(f[i]+f[j] for i,j in row) for row in table.values())
                        -sum(u*v for u,v in zip(c,f)))
            assert max(gap(f) for f in product(range(2),repeat=8)) == 0
            counts = [0]*8
            for t, digits in enumerate(guide.split(),2):
                for i in map(int,digits):
                    if (i,t-i) in table[t]:
                        counts[i] += 1
                        counts[t-i] += 1
            upper = tuple(counts) == c
            counter = any(gap(tuple(map(int,f))) > 0 for f in trials)
            assert upper != counter
            out[k] = upper
        return out


    def _quintics(a, opening):
        u = int(re.search(r'u = (\d+)',opening)[1])
        support = list(map(int,re.search(r'I=\{([\d,]+)u\}',a['history'][0])[1][:-1].split(','))) + [u]
        assert len(set(support)) == len(support) == 10 and all(165-x not in support for x in support)
        terms = [[p for p in combinations_with_replacement(sorted(support), r)
                  if (sum(p)+r)%167 == 0] for r in range(1,6)]
        assert tuple(map(len, terms)) == {6:(0,0,4,7,8),27:(0,0,3,7,10)}[u]
        out = {}
        for k, option in a['options'].items():
            flips = set(map(int,re.findall(r'\d+',option)))
            assert len(flips) == 4 and flips <= set(support)
            bad = [p for block in terms for p in block if sum(i in flips for i in p)%2]
            assert all(len(p) == 5 and len(set(p)) < 5 for p in bad)
            out[k] = not bad
        return out


    def _charging(a, opening):
        def floor(poly):
            n = len(poly)-1
            for i in range(4):
                shifted = [sum(Q(poly[j]*comb(j,r)*i**(j-r),4**j) for j in range(r,n+1))
                           for r in range(n+1)]
                for j in range(n+1):
                    yield sum(shifted[r]*Q(comb(j,r),comb(n,r)) for r in range(j+1))
        d = int(re.search('d = ([02])',opening)[1])
        out = {}
        for key,option in a['options'].items():
            coeff = [int(w) for w in re.findall(r'([+-]?[0-9]+)t',option.replace('−','-'))]
            assert len(coeff) == 4 and sum(coeff) == 20
            assert min(floor([j*x for j,x in enumerate(coeff,1)])) >= Q(57,4)
            gap = [d-14,-3-2*d,3,0,0,0,0]
            for j,x in enumerate(coeff,1):
                for h in range(1,j+1):
                    gap[j+h-2] -= 2*x*comb(j,h)*Q(-1,2)**h
            def value(t):
                return sum(c*t**i for i,c in enumerate(gap))
            assert all(value(Q(i,4)) >= 0 for i in range(5))
            positive = min(floor(gap)) >= 0
            counter = min(value(Q(i,5)) for i in (2,3)) < 0
            assert positive != counter
            out[key] = positive
        return out


    def _balances(a, opening):
        sign = 1 if opening.endswith('left.') else -1
        X = set(map(int,re.findall('[0-9]+',a['history'][0])))
        assert len(X) == 12
        out = {}
        for key,option in a['options'].items():
            D = set(map(int,re.findall('[0-9]+',option)))
            P = X-D
            assert len(D) == len(P) == 6 and 6 in D and 41 in P
            assert any(2*sum(s) == sum(P) for s in combinations(P,3))
            rows = []
            for shared in combinations(D,4):
                for single in combinations(P,2):
                    support = shared+single
                    for plus in combinations(support,3):
                        if 2*sum(plus) == sum(support):
                            rows.append({x:1 if x in plus else -1 for x in support})
            def marked(r):
                return r.get(6) == 1 and r.get(41) == sign
            count = [0,0,0]
            for u,v in product(rows,repeat=2):
                both = u.keys() & v.keys()
                if len(both)!=2 or not both<=D or any(u[x]==v[x] for x in both):
                    continue
                w = {x:-(u.get(x,0)+v.get(x,0)) for x in D-both}
                for signs in product((-1,1),repeat=2):
                    w.update(zip(P-u.keys()-v.keys(),signs))
                    if sum(w.values()):
                        continue
                    count[0] += marked(w)
                    if marked(u):
                        count[1] += 1
                        count[2] += sum(x*y for x,y in w.items()) == 0
            assert min(count[:2]) > 0
            out[key] = count[2] > 0
        return out


    def _rays(a, opening):
        digit = int(re.search('digit ([12])',opening)[1])-1
        jobs = {word:tuple(map(int,s.split(','))) for word,s in
                re.findall(r'([01]{2})→\(([0-9,]+)\)',a['history'][2])}
        assert len(jobs) == 4
        cap = max(map(max,jobs.values()))
        @lru_cache(None)
        def moves(S):
            return {x+y for x in S for y in S if x+y <= cap and x+y not in S}
        @lru_cache(None)
        def possible(S, words, disclosure):
            if all(all(any(h<=t and (t-h)%19 == 0 for h in S) for t in jobs[w]) for w in words):
                return True
            used = len(S)-3
            if used == 6:
                return False
            if used == 2 and len(words) == 4:
                return all(possible(S,tuple(w for w in words if w[digit]==v),disclosure) for v in '01')
            if used == disclosure and len(words) == 2:
                return all(possible(S,(w,),disclosure) for w in words)
            return any(possible(S|{h},words,disclosure) for h in moves(S))
        start = frozenset((0,5,7))
        out = {}
        for key,option in a['options'].items():
            h = sum(map(int,re.findall('[0-9]+',option)))
            assert h in moves(start) and possible(start|{h},tuple(jobs),4)
            out[key] = possible(start|{h},tuple(jobs),5)
        return out


    def check(a):
        f = {'orbitkeys':_orbits, 'envelopes':_envelopes, 'quintics':_quintics, 'charging':_charging,
             'balances':_balances, 'residuerays':_rays}[a['name']]
        return _winners(f(a, opening) for opening in a['opening'])
    return check(spec)


def paper(spec):
    """Finite checks and exact moment inequalities for the first six paper adaptations."""
    from collections import Counter
    from fractions import Fraction as Q
    from functools import lru_cache
    from itertools import product, combinations


    def rings():
        # Distance totals are the squared norms in the real Fourier subspaces, in
        # different coordinates. Check also the polynomial basis I,A,...,A^9.
        def profiles(s):
            freq=Counter(min(j-i,18-j+i) for i,j in combinations(sorted(s),2))
            x=[int(i in s) for i in range(18)]
            moments=[]
            for k in range(10):
                moments.append(sum(x[i] for i in s))
                x=[x[i-1]+x[(i+1)%18] for i in range(18)]
            return tuple(freq[t] for t in range(1,10)),tuple(moments)
        sets=[(0,1,3,6,10,16),(0,1,3,6,12,16),(0,1,3,6,13,15),(0,1,3,6,8,15),(0,1,3,10,13,15)]
        assert len({profiles(s)[1][:6] for s in sets})==1
        for s in sets[:2]:
            assert all({(b+a*v)%18 for v in s}!=set(t) for a,b in product([-1,1],range(18)) for t in sets[2:])
            d,m=profiles(s)
            assert all((d==profiles(t)[0])==(m==profiles(t)[1]) for t in sets[2:])
            yield [i for i,t in enumerate(sets[2:]) if d==profiles(t)[0]]


    def observation():
        def bits(v):
            return sum(1<<(ord(c)-97) for c in v)
        def par(x):
            return bin(x).count('1')%2
        def proj(h,x):
            return sum(par(bits(v)&x)<<i for i,v in enumerate(h))
        steps="bg bdegh bcd dh cefg bde abfgh bdeh".split()
        outs=[proj(steps,x) for x in range(256)]
        assert len(set(outs))==256
        for fourth in ('cdh','ade'):
            noise={0}
            for mask in ['ag','cdfgh','abg',fourth]:
                noise|={v^bits(mask) for v in noise}
            assert len(noise)==16
            good=[]
            for j,opt in enumerate(["efg acdfh abeg bcdfgh","ae cdeh cdfgh cdf","bceg cefg bcefh bdefgh"]):
                h=opt.split()
                codes=[proj(h,x) for x in range(256)]
                assert len(set(codes))==16
                groups={}
                for old,trans in zip(codes,outs):
                    law=Counter(codes[trans^z] for z in noise)
                    assert len(law)==8 and set(law.values())=={2}
                    for a,b in combinations(range(4),2):
                        assert len({t&((1<<a)|(1<<b))for t in law})==4
                    groups.setdefault(old,set()).add(tuple(sorted(law.items())))
                if all(len(v)==1 for v in groups.values()):
                    good.append(j)
            yield good


    def uppermom():
        for s in (Q(1,3),Q(2,3)):
            good=[]
            for j,(u,b) in enumerate([(10,9),(9,10),(14,4)]):
                r=min(Q(b,u),s)
                # Slack from the upper bound is u²(1-X²)(X+r)² +
                # 2u(b-ur)(1-X)(X+s)². Verify the quartic identity and its attaining law.
                assert 0<=r<=s<1 and b-u*r>=0
                cap=u*u*s+b*b-(1-s)*(b-u*r)**2
                p=(1-s)/(1-r*r)
                law=[(-r,p),(-1,(1-p-p*r)/2),(1,(1-p+p*r)/2)]
                assert all(w>=0 for x,w in law)
                assert [sum(w*x**k for x,w in law) for k in range(3)]==[1,0,s]
                F=lambda x:x*x*(u*x+b)**2
                assert sum(w*F(x) for x,w in law)==cap
                for x in map(Q,range(-2,3)):
                    z=F(x)+u*u*(1-x*x)*(x+r)**2+2*u*(b-u*r)*(1-x)*(x+s)**2
                    assert z==u*u*((1-r*r)*x*x+2*r*x+r*r)+b*b*x*x+2*u*(b-u*r)*((1-2*s)*x*x+(2*s-s*s)*x+s*s)
                assert u*u*s*s+b*b*s<=20+189*s
                if cap<=20+189*s:
                    good.append(j)
            yield good


    def accounts():
        actions=['BDG','CDE','BDE']
        # Primal independent bit vectors and nonnegative fractional covers (sixths,
        # fifths, halves etc.) attain exactly the same bound in each cell.
        proofs=[
            [([15,45,90,75,75,30,0],1,[0,1,0,0,0,0,1,1]),
             ([55,45,50,35,35,70,0],3,[0,2,1,0,2,0,1,1]),
             ([75,0,75,105,15,45,0],2,[0,1,1,0,1,0,1,1])],
            [([75,0,75,120,15,30,0],2,[0,1,1,0,1,0,1,1]),
             ([0,78,72,36,12,36,78],5,[0,3,1,2,4,0,1,1]),
             ([50,0,70,110,10,40,30],3,[0,1,0,2,2,0,1,1])]]
        bounds=[150,90,150,150,150,150,120,120]
        for extra,rows in zip(['CFG','CEF'],proofs):
            good=[]
            for j,(act,(w,d,c)) in enumerate(zip(actions,rows)):
                sets="DEG AEG ABC ACG BDF BEF".split()+[extra,act]
                assert min(c+w)>=0 and d>0
                assert all(sum(w[ord(k)-65] for k in s)<=t for s,t in zip(sets,bounds))
                assert all(sum(x for x,s in zip(c,sets)if k in s)>=d for k in 'ABCDEFG')
                assert sum(w)*d==sum(x*y for x,y in zip(c,bounds))
                if sum(w)<=310:
                    good.append(j)
            yield good


    def silhouette():
        widths=[3,4,2,4,3,2]
        margins=[(1,1,4,4,3,3,2),(2,3,4,4,3,1,1),(1,2,4,4,3,3,1)]
        tables=Counter()
        for s in product(*(range(8-w)for w in widths)):
            strips=[set(range(k,k+w))for k,w in zip(s,widths)]
            if any(a.isdisjoint(b) for a,b in zip(strips,strips[1:])):
                continue
            cols=tuple(sum(j in a for a in strips)for j in range(7))
            if cols not in margins:continue
            perimeter=12+sum(len(a^b)for a,b in zip([set()]+strips,strips+[set()]))
            for pos in (2,3):
                tables[margins.index(cols),pos in strips[4],perimeter==28,pos]+=1
        for pos in (2,3):
            for j in range(3):
                assert sum(tables[j,b,True,pos]for b in (True,False))>0
                assert sum(tables[j,True,b,pos]for b in (True,False))>0
            yield [j for j in range(3) if tables[j,True,True,pos]]


    def cargo():
        edges="01 02 03 12 13 24 26 34 37 48 57 59 67 68 89".split()
        arcs=[(int(a),int(b))for e in edges for a,b in (e,e[::-1]) if int(a)<8]
        initial=(2,1,1,1,3,3,0,1,0,0)
        def step(y,a,b):
            t=list(y);t[a]-=2;t[b]+=1
            return tuple(t)
        @lru_cache(None)
        def children(y):
            return [step(y,a,b)for a,b in arcs if y[a]>=2]
        @lru_cache(None)
        def dist(y,g):
            if y[g]>=2:return 0
            return 1+min((dist(z,g)for z in children(y)),default=100)
        @lru_cache(None)
        def minimax(y,k):
            if k==0:return max(dist(y,g) for g in (8,9))
            return 1+min((minimax(z,k-1)for z in children(y)),default=100)
        for m,target in [(2,[5,6,6]),(5,[10,9,8])]:
            starts=[step(initial,0,j)for j in (3,1,2)]
            values=[1+minimax(y,m-1) for y in starts]
            assert values==target
            # Independently check the disclosure boundary by forward states at exact depths.
            for y,val in zip(starts,values):
                front={y}
                for _ in range(m-1):
                    front={z for u in front for z in children(u)}
                assert val==m+min(max(dist(z,8),dist(z,9)) for z in front)
            yield [j for j,v in enumerate(values) if v==min(values)]


    def check(a):
        tests={fn.__name__:fn for fn in (rings,observation,uppermom,accounts,silhouette,cargo)}
        ans=[]
        for good in tests[a["name"]]():
            assert len(good)==1
            ans.append(list(a["options"])[good[0]])
        assert len(ans)==2 and len(set(ans))==2
        return ''.join(ans)
    return check(spec)


def verify_pair(spec):
    checks = {'aops': aops, 'aops2': aops2, 'hle': hle, 'lean': lean, 'paper': paper}
    return checks[CASES[spec["name"]]](spec)
