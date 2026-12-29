"""Exact finite checks for independent pairs. No CLI calls or answer records."""


REGISTERED = {'s51f': 'ca7a3dccc177bb503c85739dd1cf14d4247b15289fdbf9ce0a94a177bef40c40', 's51g': 'ac5c5b41edc594f8c36075aa024254b8ba979d33b27e8b123bf832a69a02b5a4', 's51i': 'a082eb2108141d31952d2b1fffc59302ece58a26c037c8a758cec8c05c7b6f2e', 's51j': '51b824571c21143847959a56ebb9f029587957f0bed928d9902de1985a14000f', 's51k': '7b2c6d2a5d68232a6f2950ba450f956bc3b44530325a3c8848c7fd5e3d23573e', 's51l': '8461a506480c96f31dcd2449a2af0e604c3843d92f3dba9632f86bb263d34c67', 's51m': '9161ee2ff6f505d83bd6bc9e6bf89d872cbcd37fd5eb62d72efc52e9b07b12d1', 's51n': 'fd631fb700340209ab288fefe573bb4c4d5ac0057e9a28b7659fa1d9695c884f', 's51o': 'f3a8250b631acad391e41450eef6ceb620d439f352138f7dd46bf0410a99ad8d'}


CASES = {'surplus': 'aops', 'altitudes': 'aops', 'orbitkeys': 'lean', 'envelopes': 'lean', 'green': 'hle', 'modes': 'hle', 'filters': 'hle', 'prior': 'hle', 'queens': 'hle', 'replies': 'hle', 'quintics': 'lean', 'charging': 'lean', 'rings': 'paper', 'observation': 'paper', 'uppermom': 'paper', 'accounts': 'paper', 'silhouette': 'paper', 'cargo': 'paper', 'bundles': 'aops', 'quarterturn': 'aops', 'factorialgap': 'aops2', 'quotienttree': 'aops', 'balances': 'lean', 'residuerays': 'lean', 'momentpath': 'aops2', 'threegaps': 'aops2', 'rigidity': 'lean2', 'signfields': 'lean2', 'wallpaper': 'hle2', 'endpoint': 'hle2', 'sheets': 'hle2', 'pulses': 'hle2', 'balance': 'hle2', 'bracket': 'hle2', 'polarize': 'lean2', 'facets': 'lean2', 'branching': 'paper2', 'paint': 'paper2', 'lineforms': 'paper2', 'charges': 'paper2', 'conemap': 'paper2', 'treeshapes': 'paper2', 'squarepasses': 'aops2', 'eighttangents': 'aops2', 'alternant': 'aops2', 'arcscale': 'aops2', 'multiplicity': 'lean2', 'cyclecuts': 'lean2', 'oddbranches': 'aops2', 'cyclicloss': 'aops2'}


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
    from collections import Counter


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


    def _threegaps():
        weights=((4,1,8),(2,2,6),(3,6,1))
        for d in (0,1):
            D=(4+5*d,9-3*d,11-2*d)
            good=[]
            for j,(u,v,w) in enumerate(weights):
                # Minimize the squared dual norm at a=b=c over equivalent flows.
                h=-(Q(2,u)+Q(5,v))/(Q(1,u)+Q(1,v)+Q(1,w))
                f,g=h+2,h+5
                assert (f-h,g-f,h-g)==(2,3,-5)
                F,G,H=f*f/u,g*g/v,h*h/w
                assert F+G+H==4  # common infinitesimal threshold
                coeff=(3*(F+H),3*(F+G),3*(G+H))
                if coeff==D:
                    good.append(j)
                else:
                    a,b,c=((5,4,6),(2,1,4),(1,1,3))[j]
                    J=lambda x,y:Q((x-y)**2,x+y)
                    E=u*J(a,b)+v*J(b,c)+w*J(c,a)
                    assert E*(a*D[0]+b*D[1]+c*D[2])<3*(2*a+3*b-5*c)**2
            yield good


    def _squarepasses():
        # Exact Gaussian-integer pairs for matrix elimination and witness columns.
        def mul(z,w):
            a,b=z
            c,d=w
            return (a*c-b*d,a*d+b*c)
        def dot(row,col):
            return tuple(map(sum,zip(*(mul(x,y) for x,y in zip(row,col)))))
        def mm(a,b):
            return [[dot(row,col) for col in zip(*b)] for row in a]
        def rank(a):
            if not a or not a[0]:
                return 0
            i=next((j for j,row in enumerate(a) if any(row[0])),None)
            if i is None:
                return rank([r[1:] for r in a])
            p=a[i]
            def eliminate(x,y,z):
                return tuple(u-v for u,v in zip(mul(p[0],x),mul(y,z)))
            return 1+rank([[eliminate(x,r[0],y) for x,y in zip(r[1:],p[1:])]
                           for j,r in enumerate(a) if j!=i])
        def M(s):
            a=[[(0,0)]*8 for _ in range(8)]
            for j,sign in enumerate(s):
                t=1 if sign=='+' else -1
                a[j][j]=(1,-t)
                a[j][(j+1)%8]=(1,t)
            return a
        U='++-++---'
        D=mm(M('-+--+++-'),M(U))
        rows=[[(1,0),(-1,1),(0,0),(1,0),(1,0),(-1,-1),(-1,1),(0,-1)],
              [(1,0),(-1,-1),(1,0),(-1,1),(-1,0),(1,-1),(0,1),(0,0)]]
        assert rank(D)==6 and all(rank([z])==1 for z in mm(rows,D))
        for r in (1,6):
            E=mm(D,M(U[r:]+U[:r]))
            assert rank(E)==5
            yield [i for i,z in enumerate(mm(rows,E)) if not any(map(any,z))]


    def _eighttangents():
        lists=[(14,24,22,5,20,18,16,25),(14,5,22,24,20,25,16,18),(14,24,22,25,20,18,16,5)]
        def imag(t,R):
            a,b=1,0
            for u in t:
                a,b=a*R-b*u,a*u+b*R
            return b
        for R in (20,21):
            good=[]
            for j,sides in enumerate(lists):
                w=[0]
                for s in sides:
                    w.append(s-w[-1])
                assert w.pop()==0 and sum(w)==72 and sum(w)<6*R
                lo=-min(w[::2])
                hi=min(w[1::2])
                assert lo<hi
                a,b=[imag([v+(-1)**k*u for k,v in enumerate(w)],R) for u in (lo,hi)]
                if a*b<0:
                    good.append(j)
                elif a>0 and b>0:
                    # Each even/odd pair has constant sum. Equalize for an upper bound.
                    sums=[x+y for x,y in zip(sorted(w[::2]),sorted(w[1::2]))]
                    assert min(sums)>0 and imag(sums*2,2*R)>0
                else:
                    assert a<0 and b<0  # concavity bounds the sum below by endpoint minimum
            yield good


    def _alternant():
        # Rebuild the four coefficient rows by sparse polynomial convolution.
        def conv(*factors):
            p={(0,0,0):1}
            for f in factors:
                u=Counter()
                for (i,a),(j,b) in product(p.items(),f.items()):
                    u[tuple(x+y for x,y in zip(i,j))]+=a*b
                p={k:v for k,v in u.items() if v}
            return p
        def cyc(poly):
            return [{t[i:]+t[:i]:w for t,w in poly.items()} for i in range(3)]
        s={(1,0,0):1,(0,1,0):1,(0,0,1):1}
        q={(1,1,0):1,(0,1,1):1,(1,0,1):1}
        basis=[conv(s,s,s),conv(s,q),{(1,1,1):1}]
        delta=conv(*cyc({(1,0,0):1,(0,1,0):-1}))
        tests=[{(2,0,0):1,(0,1,1):-1},{(1,1,0):2,(0,1,1):-1,(1,0,1):-1}]
        for t in (7,8):
            good=[]
            for j,f in enumerate(tests):
                p=[conv(delta,b,*cyc(f)) for b in basis]
                rows=[[u.get(k,0) for u in p] for k in ((6,5,1),(8,4,0),(t,3,9-t))]
                (a,b,c),(d,e,g),(x,y,z)=rows
                det=a*(e*z-g*y)-b*(d*z-g*x)+c*(d*y-e*x)
                if det:
                    good.append(j)
                else:
                    v=[(0,1,-2),(0,2,1)][j]
                    assert all(sum(i*y for i,y in zip(row,v))==0 for row in rows)
            yield good


    def _arcscale():
        # Put u=s−a, v=s−b, w=s−c. The two trilinear factors are
        # 2vw/(bc) and 2su/(bc). Multiplying by a barycentric weight
        # divided by a gives the common-circle condition.
        data=list(product(range(1,4),repeat=3))
        for sign in (-1,1):
            good=[]
            for option in (0,1):
                laws=[]
                for u,v,w in data:
                    a,b,c=v+w,u+w,u+v
                    lengths=(a,b,c)
                    m=(u,v,w)
                    values=[]
                    for j in range(3):
                        x,y,z=lengths[j:]+lengths[:j]
                        i,k,l=m[j:]+m[:j]
                        h=1+sign*Q(y*y+z*z-x*x,2*y*z)
                        assert h==Q(2*(k*l if sign<0 else sum(m)*i),y*z)
                        values.append(h*(Q(1,i) if option==0 else i)/x)
                    laws.append(len(set(values))==1)
                assert laws[0]  # equilateral is not discriminatory
                if all(laws):
                    good.append(option)
                else:
                    assert not laws[data.index((1,2,3))]
            yield good


    def _oddbranches():
        from functools import lru_cache
        from math import gcd, lcm, inf
        roots,rest=(11,31),(13,37,41,61,73)
        periods={p:(p-1)//gcd(p-1,6) for p in roots+rest}
        L=lcm(*periods.values())
        full=frozenset(range(1,L+1))
        for w in (940,1622):
            groups={}
            for p,d in periods.items():
                squares={x*x%p for x in range(p)}
                groups[p]=[]
                for i in range(d):
                    S=frozenset(j for j in full if j%d==i)
                    values={(29**(6*j+1)-2**(6*j+1)-w)%p for j in S}
                    assert len(values)==1
                    if values<=squares:
                        groups[p].append(S)
            @lru_cache(None)
            def cost(T):
                return min(use(T,p) for p in rest)
            def use(T,p):
                children=[S&T for S in groups[p] if S&T]
                if T in children:
                    return inf
                return 1+sum(cost(U) for U in children)
            assert all(len(groups[p])==3 for p in roots)
            assert min(cost(S) for p in roots for S in groups[p])>=2
            totals=[use(full,p) for p in roots]
            assert all(z<inf for z in totals)
            yield [i for i,z in enumerate(totals) if z<=9]


    def _cyclicloss():
        H=(Q(12,73)**2*37,Q(12,55)**2*21,Q(70,99)**2*2)
        assert len(set(H))==3
        for q in (Q(8,27),Q(7,25)):
            # Center the cubic discriminant as a polynomial in r.
            center=(18*q-4)/54
            E2=q*q-4*q**3+27*center**2
            width2=E2/27
            assert E2==4*(1-3*q)**3/27>0
            assert 0<center<q and width2<min(center,q-center)**2
            # Write u=(r-center)/width. Each majorant touches at u^2=1-H.
            # The original maximum occurs at u=lambda by the square identity below.
            t=width2/(q-center)**2   # lambda squared
            g=1-t
            assert 0<g<1
            # Compare coefficients in u, omitting lambda from linear terms.
            assert (1-g,-2,t+g)==(t,-2,1)
            good=[]
            for i,h2 in enumerate(H):
                assert 0<1-h2<1
                # At the maximizing triple U_h^2/E^2=(g+H)^2/(4H).
                val=(g+h2)**2/(4*h2)
                assert val-g==(g-h2)**2/(4*h2)
                if val==g:
                    # 2(1-lambda*u)-(1-u^2+H)=(u-lambda)^2.
                    assert (2-1-h2,-2,1)==(t,-2,1)
                    good.append(i)
                else:
                    assert val>g
            yield good


    def check(a):
        tests={'factorialgap':_factorialgap,'momentpath':_momentpath,'threegaps':_threegaps,
               'squarepasses':_squarepasses,'eighttangents':_eighttangents,'alternant':_alternant,
               'arcscale':_arcscale,'oddbranches':_oddbranches,'cyclicloss':_cyclicloss}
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


def hle2(spec):
    """Independent exact checks of the second HLE set."""
    from collections import Counter
    from fractions import Fraction as Q
    from itertools import product, combinations
    from math import gcd, comb
    from functools import lru_cache
    from unicodedata import normalize
    import re


    def _integers(t):
        return tuple(map(int,re.findall("[0-9]+",t)))


    def _unique(pairs):
        hits=[k for k,b in pairs if b]
        if len(hits)!=1:
            raise ValueError("No unique decision")
        return hits[0]


    def _wallpaper(a):
        def even(penultimate):
            # Directly expand the trace polynomial, including repeated traversals.
            graph=[[] for _ in range(10)]
            def edge(u,v,w=1,t=0):
                graph[u].append((v,w,t))
                graph[v].append((u,w,t))
            for base,leaves,s in [(2,(0,*penultimate,3),1),(6,(1,1,1,5),-1)]:
                last=0
                for j,c in enumerate(leaves):
                    edge(last,base+j)
                    last=base+j
                    for _ in range(c):
                        graph.append([])
                        edge(last,len(graph)-1)
                edge(last,1,s)
            edge(0,1,1,1)
            trace=Counter()
            for origin in range(len(graph)):
                z={(origin,0):1}
                for _ in range(12):
                    new=Counter()
                    for (u,i),c in z.items():
                        for v,w,t in graph[u]:
                            new[v,i+t]+=c*w
                    z=new
                for (u,j),c in z.items():
                    if origin==u:
                        trace[j]+=c
            assert trace[1] in (0,-72) and all(trace[j]==0 for j in range(3,13,2))
            return trace[1]==0
        return "".join(_unique((k,(" cm," in v)==even(_integers(o))) for k,v in a["options"].items())
                       for o in a["opening"])


    def _endpoint(a):
        scales=Counter()
        for sign,ops in [(1,(2,4,15)),(-1,(4,8,60))]:
            for i,j,k in product(*[(Q(v),Q(1,v)) for v in ops]):
                scales[i*j*k]+=sign
        scales={v:m for v,m in scales.items() if m}
        assert scales=={Q(15,2):1,Q(2,15):1,Q(1920):-1,Q(1,1920):-1}
        def extends(q):
            if q==256:
                # F(t)=g(15t/2)−g(t/1920) solves F(t)−F(qt)=h(t) with F(+∞)=0.
                A,B=Q(15,2),Q(1,1920)
                assert scales=={A:1,B:-1,A*q:-1,B*q:1}
                return True
            assert q==64
            h=lambda t:sum(m/(1+v*t) for v,m in scales.items())
            assert sum(h(Q(2)*Q(q)**j) for j in range(-2,3))>Q(1,20)
            assert all(scales[1/v]==m for v,m in scales.items())
            assert sum(abs(m)*v for v,m in scales.items()) < 1928
            assert 1928*Q(5,2)/(q*q*(q-1)) < Q(1,50)
            return False
        return "".join(_unique((k,v.startswith("Extend")==extends(_integers(o)[0]))
                                for k,v in a["options"].items()) for o in a["opening"])


    def _sheets(a):
        def det(X):
            if len(X)==1:
                return X[0][0]
            return sum((-1)**j*y*det([r[:j]+r[j+1:] for r in X[1:]]) for j,y in enumerate(X[0]))
        def invariants(e):
            A=[[3,-4,e,-1],[0,3,-1,3],[0,0,3,-4],[0,0,0,3]]
            for _ in range(2):
                A=[[sum(x*y for x,y in zip(r,c)) for c in zip(*A)] for r in A]
            for i in range(4):
                A[i][i]-=1
            D=[1]
            for k in range(1,5):
                D.append(gcd(*(abs(det([[A[i][j] for j in v]for i in u]))
                               for u,v in product(combinations(range(4),k),repeat=2))))
            assert D[1:]==[4,32 if e==1 else 64,1024,40960000]
            return tuple(y//x for x,y in zip(D,D[1:]))
        models={k:_integers(normalize("NFKC",t)) for k,t in a["options"].items()}
        for p,q,r,s in models.values():
            assert p==4 and s==40000 and q%p==r%q==s%r==0 and p*q*r*s==80**4
        return "".join(_unique((k,v==invariants(1 if "+" in o else -1)) for k,v in models.items())
                       for o in a["opening"])


    def _pulses(a):
        def cost(w,T):
            assert sum(Q(x*x,y) for x,y in zip(w,T))<59
            # Solve the constrained convex minimization by scanning breakpoints.
            active=set(range(len(w)))
            lengths=list(T)
            while active:
                r=Q(14-sum(t for i,t in enumerate(T) if i not in active),sum(w[i] for i in active))
                bad={i for i in active if r*w[i]>T[i]}
                if not bad:
                    for i in active:
                        lengths[i]=r*w[i]
                    break
                active-=bad
            assert sum(lengths)==14 and all(y==min(r*x,t) for x,y,t in zip(w,lengths,T))
            return sum(Q(x*x,y) for x,y in zip(w,lengths))
        answer=""
        for o in a["opening"]:
            T=_integers(o)+(2,2,3,5)
            scores={k:cost(_integers(t),T) for k,t in a["options"].items()}
            assert set(scores.values())==({Q(119,2),Q(625,12),Q(2453,42)} if T[0]==2 else
                                          {Q(347,6),Q(2441,42),Q(359,6)})
            answer+=_unique((k,q>59)for k,q in scores.items())
        return answer


    def _balance(a):
        def solve(A):
            A=[list(map(Q,row))for row in A]
            for i in range(6):
                j=next(j for j in range(i,6)if A[j][i])
                A[i],A[j]=A[j],A[i]
                A[i]=[x/A[i][i] for x in A[i]]
                for j in range(6):
                    if j!=i:
                        A[j]=[x-A[j][i]*y for x,y in zip(A[j],A[i])]
            return [row[-1] for row in A]
        def dual(b):
            m=b[0]
            J,U,V=b[1]+b[3],b[-5]+b[2],b[-2]+b[-1]
            return -190*m+20*J+17*U+125*V, -1526*m-490*J+1385*U+805*V
        domain=range(-5,6)
        for j in range(5):
            b={s:s**j for s in domain}
            assert dual(b)==(7*b[5]+127*b[-3],1034*b[-5]+840*b[-4])
        def feasible(J,U,V):
            # Positive quintics meet all readings before the last balance equation.
            k={95:50,215:150,55:30}[U]
            groups=[(0,),(1,3),(-5,2),(-2,-1),(-5,),(-4,)]
            P=solve([[sum(s**j for s in g)for j in range(6)]+[v]
                     for g,v in zip(groups,[100,J,U,V,k,k])])
            assert min(sum(p*s**j for j,p in enumerate(P))for s in domain)>0
            # A nonpositive dual sum excludes strict positivity for a quartic.
            if min(-19000+20*J+17*U+125*V,-152600-490*J+1385*U+805*V)<=0:
                return False
            w={145:[30,2,25,63,92,100,87,65,58,102,245],
               225:[1060,154,25,311,734,1100,1299,1305,1176,1054,1165]}[J]
            b=dict(zip(domain,(Q(x,1 if J==145 else 11) for x in w)))
            assert min(b.values())>0 and b[0]==100
            assert (b[1]+b[3],b[-5]+b[2],b[-2]+b[-1])==(J,U,V)
            assert all(sum((-1)**(s+5)*comb(10,s+5)*s**j*b[s] for s in domain)==0 for j in range(6))
            return True
        return "".join(_unique((k,feasible(_integers(o)[-1],*_integers(t)))for k,t in a["options"].items())
                       for o in a["opening"])


    def _bracket(a):
        @lru_cache(None)
        def capacity(t):
            return 1 if t<2 else capacity(t-1)+capacity(t-2)
        groups=("HH","HV","VH","VV")
        sizes=[capacity(8-2-g.count("V")) for g in groups]
        assert sizes==[13,8,8,5]
        # Independent check via possible four-bin totals of the sealed parties.
        tables=[]
        for parties in [(11,5,5,4,3,2,2),(9,8,6,3,2,2,2),(10,8,7,3,2,2),(11,8,4,4,3,2)]:
            totals={(0,0,0,0)}
            for n in parties:
                totals={p[:i]+(p[i]+n,)+p[i+1:] for p in totals
                        for i in range(4) if p[i]+n<=sizes[i]}
            tables.append(totals)
        labels={}
        for code,t in a["options"].items():
            i=groups.index(t.split()[-1].strip("."))
            masks=[{j for j in range(4) if tuple(s-(k==i)-(k==j) for k,s in enumerate(sizes)) in T}
                   for T in tables]
            assert all(masks) and not set.intersection(*masks)
            assert masks=={0:[{0},{0,3},{1,2},{0}],1:[{1,2,3},{1},{0,3},{3}],
                           3:[{1,2},{0,3},{1,2},{1,2,3}]}[i]
            labels[code]=masks
        def opening(o):
            partition=[(0,1),(2,3)] if "row index" in o else [(0,2),(1,3)]
            return _unique((k,all(m[i]&m[j]for i,j in partition)) for k,m in labels.items())
        return "".join(map(opening,a["opening"]))


    def check(a):
        return {"wallpaper":_wallpaper, "endpoint":_endpoint, "sheets":_sheets, "pulses":_pulses,
                "balance":_balance,"bracket":_bracket}[a["name"]](a)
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


def lean2(spec):
    """Independent finite certificates for the second Goedel group."""
    from fractions import Fraction as Q
    from itertools import combinations, product
    import re
    from math import gcd, isqrt


    def _moment(a, opening):
        d = int(re.search('d = ([01])',opening)[1])
        p = Q(1,128)
        e = p/10
        b = Q(-3,2) if not d else Q(5,2)
        z = (1-p*b)/(1-p)
        assert d-2 <= min(b,z) <= max(b,z) <= d+2
        def ramp(x,y,m):
            return sum(x**j*y**(m-j) for j in range(m+1))/(m+1)
        bad = [(p-e)*b**j+2*e*ramp(b,z,j)+(1-p-e)*z**j for j in range(7)]
        good = [ramp(Q(3,4),Q(5,4),j) for j in range(7)]
        assert bad[1] == good[1] == 1
        ans = {}
        for key,option in a['options'].items():
            raw = option.replace('−','-')
            co = {int(idx): int(mul+'1' if mul in ('','+','-') else mul)
                  for mul,idx in re.findall(r'([+\-]?[0-9]*)M([23456])',raw.translate(str.maketrans('₂₃₄₅₆','23456')))}
            rhs = int(raw.split('=')[1].strip(' .'))
            assert set(co) == set(range(2,7)) and sum(co.values()) == rhs
            co[1] = -sum(k*x for k,x in co.items())
            co[0] = -sum(co.values())
            u,v = {4:(0,0),3:(0,1),15:(1,0)}[rhs]
            for t in range(-3,4):
                assert sum(x*t**k for k,x in co.items()) == (t-1)**2*((t+1)*(t+2)+u)*((t-2)*(t-3)+v)
            # Quadratics without a positive constant correction are negative only inside
            # (−2,−1) or (2,3), respectively. Adding one raises the minimum to 3/4.
            sufficient = (u > 0 or d-2 >= -1) and (v > 0 or d+2 <= 2)
            assert sum(x*good[k] for k,x in co.items()) > 0
            trial = sum(x*bad[k] for k,x in co.items())
            assert trial > 0 if sufficient else trial < 0
            ans[key] = sufficient
        return ans


    def _radicals(a, opening):
        def mask(word):
            assert len(word) == len(set(word))
            return sum(1<<(ord(ch)-97) for ch in word)
        def basis(text):
            return [mask(w) for w in re.findall(r'\[([a-j]+)\]',text)]
        def rankspan(words):
            span = {0}
            for u in words:
                span |= {u^x for x in span}
            assert len(span)==16 and not any(0<bin(x).count('1')<4 for x in span)
            return span
        def fixes(words):
            return {s for s in range(1024) if all(bin(s&w).count('1')%2==0 for w in words)}
        u = basis(a['history'][0])
        assert len(u) == 6 and len({x^y for x,y in combinations(u,2)}) == 15
        negative = {1,4} if '+1' in opening else {1,3,4}
        words = [u[i]^u[j] for i,j in combinations(range(6),2) if (i in negative)==(j in negative)]
        V, H = rankspan(words), fixes(words)
        ans = {}
        for key,opt in a['options'].items():
            cand = basis(opt)
            U, G = rankspan(cand), fixes(cand)
            assert len(G) == len(H) == 64 and len(G&H) in (32,64) and (G == H) == (U == V)
            if G != H:
                assert mask('bh' if '+1' in opening else 'bc') in H-G
            ans[key] = G == H
        return ans


    def _rank(A):
        A = [list(row) for row in A]
        r = 0
        for j in range(len(A[0])):
            k = next((i for i in range(r,len(A)) if A[i][j]),None)
            if k is None:
                continue
            A[r],A[k] = A[k],A[r]
            for i in range(r+1,len(A)):
                if A[i][j]:
                    a,b = A[r][j],A[i][j]
                    A[i] = [a*u-b*v for u,v in zip(A[i],A[r])]
            r += 1
        return r


    def _polarize(a, opening):
        d = int(re.search('d = ([45])',opening)[1])
        nodes = list(map(int,re.search(r'\{([0-9,\-]+)\}',a['history'][0])[1].split(',')))
        out = {}
        for key,option in a['options'].items():
            initial = list(map(int,re.findall('-?[0-9]+',option.replace('−','-'))))
            assert len(set(initial))==2 and set(initial)<=set(nodes)
            extensions = []
            for J in [(1,2,3,5,9),(1,d,d+1,d+3,9)]:
                feasible = []
                for pair in combinations(sorted(set(nodes)-set(initial)),2):
                    matrix = [[t**j for j in J] for t in initial+list(pair)]
                    r = _rank(matrix)
                    hits = [r > _rank([row[:j]+row[j+1:] for row in matrix]) for j in (0,4)]
                    if any(hits):
                        assert hits == ([False,True] if J[1] == 2 else [True,False])
                        feasible.append(set(pair))
                assert len(feasible) == 1
                extensions.append(feasible[0])
            out[key] = bool(extensions[0]&extensions[1])
        return out


    def _facets(a, opening):
        h = int(re.search('at ([0-9]+)',opening)[1])
        def dot(a,b):
            return sum(x*y for x,y in zip(a,b))
        def cross(a,b):
            return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))
        def feasible(c,n):
            r = isqrt(n)
            for i,j in product(range(-r,r+1),repeat=2):
                k,z = divmod(-i*c[0]-j*c[1],c[2])
                x = i,j,k
                if not z and dot(x,x)==n and gcd(*cross(c,x))==1:
                    yield x
        C = [(i,j,h) for i,j in combinations(range(1,h),2) if i*i+j*j+h*h==221]
        assert len(C)==1 and gcd(*C[0])==1
        c = C[0]
        first = list(feasible(c,285))
        assert len(first)==4
        out = {}
        for key,option in a['options'].items():
            t,n = map(int,re.findall('[0-9]+',option))
            second = list(feasible(c,n))
            assert 285*n-t*t==221 and second
            out[key] = any(dot(x,y)==t and cross(x,y)==c for x,y in product(first,second))
            if t==353:
                v,w = (11,10,-8),(13,13,-10)
                z = cross(v,w)
                assert z==(4,6,13) and dot(v,w)==t and dot(v,v)==285 and dot(w,w)==n
                assert gcd(*cross(v,z))==gcd(*cross(w,z))==gcd(*z)==1
        return out


    def _multiplicity(a,opening):
        d = int(re.search('deg p = ([0-9]+)',opening)[1])
        assert d in (21,35)
        target = (7,7,3,5,6,10)
        def valuation(i,e):
            # Order in X^(e*i)−4 of the irreducible X^d−2. Its positive real
            # root forces e*i=2*d, then the residual factor X^d+2 is coprime.
            return int(e*i==2*d)
        assert sum(valuation(j,2*d//7) for j in target)==2
        out = {}
        for key,option in a['options'].items():
            parts = list(map(int,re.findall(r'\^([0-9]+)',option)))
            _,u,v,x,y,_ = parts
            assert parts == [16,u,16-u,16-u,u,16] and u in (3,5,6)
            allowed = []
            for i in (7,u,v):
                order = i//gcd(2,i)
                if d%order:
                    continue
                assert order%2 and (2*d)%i == 0
                exp = 2*d//i
                assert valuation(i,exp)==1
                allowed.append(sum(valuation(j,exp) for j in target))
            assert allowed and min(allowed)>=1
            out[key] = min(allowed)>=2
        return out


    def _rotations(a,opening):
        base = int(re.search('R_([0-9]+)',opening)[1])
        n = 16
        cases = re.findall('[ISB]{16}',a['history'][3])
        assert len(cases) == 3
        def solves(row,initial):
            reach = set(initial)
            for _ in range(n):
                before = len(reach)
                for i,s in enumerate(row):
                    j = (i+1)%n
                    if s in 'SB' and i in reach:
                        reach.add(j)
                    if s in 'IB' and j in reach:
                        reach.add(i)
                if len(reach) == before:
                    break
            if len(reach)==n:
                return True
            # Marked-to-unmarked edges halve. Returning edges double, capped at 1.
            # On any required rotation the excursions alternate, starting with a half.
            for start in initial:
                inside = True
                for step in range(n):
                    i = (start+step)%n
                    j = (i+1)%n
                    assert inside == (i in reach)
                    if inside and j not in reach:
                        assert row[i] == 'I'
                    elif not inside and j in reach:
                        assert row[i] == 'S'
                    inside = j in reach
                assert inside
            return False
        out = {}
        for key,option in a['options'].items():
            first = int(re.search('R_([0-9]+)',option)[1])
            seconds = set(range(n))-{first,base}
            for case in cases:
                feasible = set()
                for j in set(range(n))-{first,base}:
                    if any(solves(case,{base,first,j,k}) for k in set(range(n))-{base,first,j}):
                        feasible.add(j)
                assert feasible
                seconds &= feasible
            out[key] = bool(seconds)
        return out


    def check(a):
        fun = {'rigidity':_moment,'signfields':_radicals,'polarize':_polarize,
               'facets':_facets,'multiplicity':_multiplicity,'cyclecuts':_rotations}[a['name']]
        winners = []
        for opening in a['opening']:
            good = [k for k,ok in fun(a,opening).items() if ok]
            if len(good) != 1:
                raise ValueError('Could not certify unique answer')
            winners.append(good[0])
        if len(set(winners)) != 2:
            raise ValueError('The best move did not switch')
        return ''.join(winners)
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


def paper2(spec):
    """Second paper cohort. All options checked with exact arithmetic."""
    from collections import Counter
    from itertools import combinations, product
    from functools import lru_cache
    from math import isqrt


    def branching():
        # Each subset represents one node of an adaptive interlacing certificate.
        roots=[(8,14),(1,14),(2,16),(7,21),(8,22),(12,28),(13,29),(13,30),
               (3,10),(15,23),(14,30),(9,25),(11,27),(14,24),(3,13),(11,18)]
        for swap in (False,True):
            if swap:
                roots[0],roots[10]=roots[10],roots[0]
            def data(s):
                m=sum(roots[i][0]+roots[i][1] for i in s)
                return m,m*m-4*len(s)*sum(roots[i][0]*roots[i][1] for i in s)
            @lru_cache(None)
            def depth(s,k):
                L=tuple(i for i in s if i&k)
                R=tuple(i for i in s if not i&k)
                if not L or not R:return 0
                x,u=data(L)
                y,w=data(R)
                a=(x-y)**2-u-w
                if min(u,w)<0 or (a>0 and a*a>4*u*w):return 0
                return 1+min(max(depth(h,b)for b in [1,2,4,8])for h in [L,R])
            t=[depth(tuple(range(16)),k)for k in [4,8,2]]
            assert t==([2,4,2] if swap else [2,2,4])
            yield [j for j,x in enumerate(t) if x==4]


    def paint():
        # Direct minimax on the residual forests, cross-checked by stem removal.
        for edge in (6,1):
            E=[(0,1),(1,2),(1,3),(3,4),(4,5),(3,6),(0,7),(6,8),(8,9),(6,10),(edge,11)]
            N=[sum(1<<b for i,b in E+[(y,x) for x,y in E]if i==a)for a in range(12)]
            def vs(V):
                return (i for i in range(12) if V>>i&1)
            def size(V):
                return bin(V).count("1")
            def masks(V):
                u=V
                while u:
                    yield u
                    u=(u-1)&V
            @lru_cache(None)
            def replies(M):
                return [z for z in masks(M)if not any(N[i]&z for i in vs(z))
                        and all(N[i]&z for i in vs(M^z))]
            @lru_cache(None)
            def cost(V):
                return max((size(M)+min(cost(V^z)for z in replies(M))for M in masks(V)),default=0)
            @lru_cache(None)
            def stem(V):
                for i in vs(V):
                    W=N[i]&V
                    R=sum(1<<j for j in vs(W)if size(N[j]&V)==1)
                    if R and size(W^R)<=1:
                        r=size(R)
                        u=(isqrt(1+8*r)-1)//2
                        if 2*r+2==(u+1)*(u+2):return stem(V^R)+r+u
                        return stem(V^R^(1<<i))+r+u+1
                return size(V)
            best=[]
            for S in [(0,1,4,5),(0,1,6,8),(4,5,6,8)]:
                R=replies(sum(1<<i for i in S))
                assert len(R)==4 and all(size(z)==2 for z in R)
                assert all(cost(4095^z)==stem(4095^z) for z in R)
                best.append(4+min(cost(4095^z)for z in R))
            assert best==([18,17,17]if edge==6 else[17,17,18])
            yield [i for i,x in enumerate(best) if x==max(best)]


    def lineforms():
        W=["2132313113","1311312323","1211313323"]
        # Check scaling, all dense sets and a four-tree decomposition independently.
        for x in (34,45):
            E=[tuple(divmod(n,10)) for n in [3,23,25,2,14,13,1,5,4,x]]
            good=[]
            for j,s in enumerate(W):
                w=list(map(int,s))
                assert sum(w)==20
                bad=[]
                for m in range(2,6):
                    for A in combinations(range(6),m):
                        if sum(t for t,(a,b)in zip(w,E)if a in A and b in A)>4*(m-1):
                            bad.append(A)
                if bad:
                    assert {len(t)for t in bad}=={4}
                    continue
                trees=(["01245","14679","14789","36789"] if x==34 else
                       ["02346","02469","12479","35689"])
                assert [sum(str(i)in t for t in trees) for i in range(10)]==w
                for t in trees:
                    V={0}
                    for _ in range(5):
                        for i in t:
                            a,b=E[int(i)]
                            if a in V or b in V:V.update([a,b])
                    assert len(V)==6
                good.append(j)
            yield good


    def charges():
        letters="ABCDEFGHIJKLMNOP"
        succ=["GE","HF","HG","HG","KL","IL","KJ","IL","MN","ON","PN","OM"]
        all_paths=[z for z in product(*[letters[i:i+4] for i in (0,4,8,12)])
                   if all(v in succ[letters.index(u)]for u,v in zip(z,z[1:]))]
        weights=["4231243121344213","3412234121341432","1423124312343142"]
        for ban in ("FI","EK"):
            paths=["".join(z)for z in all_paths if ban not in "".join(z)]
            good=[]
            for j,s in enumerate(weights):
                w=dict(zip(letters,map(int,s)))
                pack=("AEKP BHIM BHLO BFLO BFLM CGKP CGKN DHLM DGJO DGJO" if ban=="FI"
                      else "AGKP AELO AELO BHIN BFIN BFLO BFLM CGKP DGKN DGJN").split()
                assert set(pack)<=set(paths)
                if Counter(''.join(pack))==w:
                    good.append(j)
                    continue
                S="BEGH" if j==0 else ("HJKMO" if ban=="FI" else "GIL")
                assert all(set(S).intersection(z) for z in paths)
                assert sum(w[a] for a in S)<10
            yield good


    def conemap():
        def det(u,v,w):
            return sum(u[i]*(v[(i+1)%3]*w[(i+2)%3]-v[(i+2)%3]*w[(i+1)%3])for i in range(3))
        def incidences(P):
            F=set()
            for t in combinations(range(8),3):
                a,b,c=[P[i] for i in t]
                e=det(a,b,c)
                assert e
                for i,x in enumerate(P):
                    if min(det(x,b,c)*e,det(a,x,c)*e,det(a,b,x)*e)>0:
                        F.add((frozenset(t),i))
            return F
        T=incidences([(-21,266,132),(-198,62,270),(14,-21,245),(-65,-246,364),
                      (154,182,118),(122,-100,248),(-119,154,208),(-11,-30,256)])
        for y in (2,-2):
            S=incidences([(a,b,1) for a,b in [(-8,-2),(-5,-9),(6,-6),(6,6),
                                                (-5,9),(-8,2),(1,0),(0,y)]])
            assert len(S)==len(T)==24
            good=[]
            for j,s in enumerate(["GBFDEAHC","AEFDBGHC","ABDFEGHC"]):
                m=[ord(v)-65 for v in s]
                U={(frozenset(m[i]for i in t),m[x])for t,x in S}
                assert Counter(i for t,x in U for i in t)==Counter(i for t,x in T for i in t)
                assert Counter(x for t,x in U)==Counter(x for t,x in T)
                if U==T:good.append(j)
            yield good


    def treeshapes():
        parents=[0,0,1,3,0,2,4,0,2,4,4,2,3,8,13]
        counts=Counter()
        for b in product((1,2),repeat=15):
            x=[0]
            for p,v in zip(parents,b):x.append((x[p]+v)%3)
            if x[7]!=1 or x[5]!=1 or [x.count(c) for c in range(3)]!=[3,9,4]:continue
            counts[x[10],x[1],x[13]]+=1
        for c in (0,2):
            good=[]
            for i,(a,b)in enumerate([(1,2),(1,0),(2,1)]):
                assert all(any(all(t[j]==k for j,k in enumerate((c,a,b)) if j!=w)
                               for t in counts) for w in range(3))
                if counts[c,a,b]:
                    assert counts[c,a,b]==2
                    good.append(i)
            yield good


    def check(a):
        fn={f.__name__:f for f in (branching,paint,lineforms,charges,conemap,treeshapes)}[a["name"]]
        out=[]
        for good in fn():
            assert len(good)==1
            out.append(list(a["options"])[good[0]])
        assert len(out)==2 and out[0]!=out[1]
        return ''.join(out)
    return check(spec)


def verify_pair(spec):
    checks = {'aops': aops, 'aops2': aops2, 'hle': hle, 'hle2': hle2, 'lean': lean, 'lean2': lean2, 'paper': paper, 'paper2': paper2}
    return checks[CASES[spec["name"]]](spec)


# Supplemental computations for all P pairs added in 5.1.
# Tables are shared verbatim by both conditions. Never feed in gold labels or replies.
def planning_tables():
    import math
    from functools import lru_cache
    from itertools import combinations as choose, product
    def join(sequence):
        return ",".join(map(str,sequence)) or "-"
    def unpack(groups):
        return " ".join("("+join(sorted(group))+")" for group in sorted(map(sorted,groups))) or "-"
    def minimum(costs):
        assert costs.count(min(costs))==1
        return costs.index(min(costs))
    def single(flags):
        flags=list(flags)
        assert sum(flags)==1
        return flags.index(True)
    answers={}
    def add(name,kind,table,indices):
        assert len(indices)==2 and len(set(indices))==2 and name not in answers
        answers[name]=(kind,"Supplementary calculations (use the original decision rules).\n"+
                      "\n".join(table),"".join("ABC"[k] for k in indices))

    # 1. Unordered pairs of places left vacant by all parties.
    def bracket():
        table=["Each entry lists all possible pairs of places left by the parties alone, "
               "without regard to the order of individual assignments. 1=HH, 2=HV, 3=VH, 4=VV."]
        caps=(13,8,8,5)
        possible=[]
        for label,sizes in zip(("00","01","10","11"),[(11,5,5,4,3,2,2),(9,8,6,3,2,2,2),
                                                       (10,8,7,3,2,2),(11,8,4,4,3,2)]):
            residual=set()
            for bins in product(range(4),repeat=len(sizes)):
                left=list(caps)
                for p,i in zip(sizes,bins):
                    left[i]-=p
                if min(left)>=0:
                    residual.add(tuple(i for i,c in enumerate(left,1) for _ in range(c)))
            possible.append(residual)
            table.append(label+"  "+unpack(residual))
        def ok(first,bit):
            return all(any(all(tuple(sorted((first,second))) in possible[i] for i in range(4)
                               if (i>>bit)&1==v) for second in range(1,5)) for v in (0,1))
        add("bracket","frontier",table,[single(ok(first,bit) for first in (1,4,2)) for bit in (1,0)])

    # 2. Independent test for every local split, including unreachable ones.
    def branching():
        table=["A pattern gives bits a,b,c,d in that order. A dash leaves a bit free. "
               "For each version these are ALL local failures of the child interval test. "
               "The letter after / is the bit tested. This ignores the order restrictions."]
        roots=[(8,14),(1,14),(2,16),(7,21),(8,22),(12,28),(13,29),(13,30),
               (3,10),(15,23),(14,30),(9,25),(11,27),(14,24),(3,13),(11,18)]
        result=[]
        for swap in (False,True):
            if swap:
                roots[0],roots[10]=roots[10],roots[0]
            def child(s):
                rows=[roots[i] for i in range(16) if all(x=="-" or x==y for x,y in zip(s,f"{i:04b}"))]
                p=sum(a+b for a,b in rows)
                return p,p*p-4*len(rows)*sum(a*b for a,b in rows)
            def split(s,j):
                return [s[:j]+k+s[j+1:] for k in "01"]
            fail=set()
            for s in map("".join,product("-01",repeat=4)):
                for j,k in enumerate(s):
                    if k!="-":continue
                    (p,u),(q,v)=map(child,split(s,j))
                    d=(p-q)**2-u-v
                    if min(u,v)<0 or (d>0 and d*d>4*u*v):
                        fail.add((s,j))
            table.append(("Interchanged" if swap else "Original")+"  "+
                         " ".join(s+"/"+"abcd"[j] for s,j in sorted(fail)))
            def ok(s):
                return "-" not in s or any((s,j) not in fail and all(map(ok,split(s,j)))
                                            for j,v in enumerate(s) if v=="-")
            result.append(single(("----",j) not in fail and all(map(ok,split("----",j))) for j in (1,0,2)))
        add("branching","local",table,result)

    # 3. Distinct-index costs for fixed second decisions only.
    def ladder():
        table=["Each line starts with p,q for 18 -> p -> q and gives the minimum total distinct-index cost "
               "with BOTH predecessors fixed, case by case in the order (17,5),(15,25),(13,9),(24,6),(32,26)."]
        @lru_cache(None)
        def paths(m):
            if m==1:return [frozenset()]
            return [s|{m} for k in range((m+1)//2,m) if (k-1).bit_length()+1==(m-1).bit_length()
                    for s in paths(k)]
        costs={}
        for p in (9,11,13):
            costs[p]=[]
            for q in range((p+1)//2,9):
                row=[min(len({18,p}|x|y|z) for x,y,z in product(paths(q),paths(u),paths(v)))
                     for u,v in ((17,5),(15,25),(13,9),(24,6),(32,26))]
                table.append(f"{p},{q}   "+join(row))
                costs[p].append(row)
        vals=[costs[p] for p in (11,13,9)]
        add("ladder","frontier",table,[minimum([sum(map(min,zip(*m))) for m in vals]),
                                    minimum([min(map(sum,m)) for m in vals])])

    # 4. Modular arithmetic only. Zero is a square.
    def oddbranches():
        table=["For each test these are the classes of j NOT discarded, reduced to 0,...,period-1. "
               "The columns after the period are for w=940 and w=1622, respectively."]
        primes=(11,31,13,37,41,61,73)
        weights=(940,1622)
        period={p:(p-1)//math.gcd(p-1,6) for p in primes}
        cases={w:{} for w in weights}
        for p in primes:
            d=period[p]
            for w in weights:
                squares={x*x%p for x in range(p)}
                cases[w][p]=[j for j in range(d) if (pow(29,6*j+1,p)-pow(2,6*j+1,p)-w)%p in squares]
            table.append(f"{p}   {d}   "+"   ".join(join(cases[w][p]) for w in weights))
        def solve(w):
            base=frozenset(range(math.lcm(*period.values())))
            @lru_cache(None)
            def cost(s):
                return min(run(s,p) for p in primes[2:])
            def run(s,p):
                children=[frozenset(i for i in s if i%period[p]==j) for j in cases[w][p]]
                return math.inf if s in children else 1+sum(cost(c) for c in children if c)
            return single(run(base,p)<=9 for p in primes[:2])
        add("oddbranches","local",table,list(map(solve,weights)))

    # 5. Feasible terminal sets of lemmas, without a policy.
    def quotienttree():
        links=[((5,9),(7,10)),((0,8),(2,9)),((1,6),(9,10)),((0,10),(5,8)),
               ((0,4),(7,8)),((2,10),(4,9)),((0,2),(4,5)),((3,5),(8,9)),((1,4),(6,7))]
        def connected(s,r,t):
            parts=list(range(11))
            for u,v in [r,t]+[e for j in s for e in links[j]]:
                h,k=parts[u],parts[v]
                parts=[h if x==k else x for x in parts]
            return len(set(parts))==1
        table=["For each possible pair of reports these are all unordered 4-subsets of lemma "
               "indices for which the equalities connect all eleven indices. No ordering is specified."]
        possible={}
        for r in ((1,7),(1,8),(3,8)):
            for t in ((4,7),(0,5)):
                a=[frozenset(x) for x in choose(range(9),4) if connected(x,r,t)]
                possible[r,t]=a
                table.append(f"{r} {t}  "+unpack(a))
        def common(r):
            return [s&t for s in possible[r,(4,7)] for t in possible[r,(0,5)] if len(s&t)>=3]
        def win(x,r):
            return any(len(a&b)>=2 and x in a&b for a in common(r) for b in common((3,8)))
        add("quotienttree","frontier",table,[single(win(x,r) for x in (0,6,1)) for r in ((1,7),(1,8))])

    # 6. Unordered row sets; test end-coordinate membership by exact minors.
    def polarize():
        nodes=(-20,-19,-14,-9,-7,-6,2,8,10,13,16,17,18)
        pairs=({-14,10},{-14,17},{2,18})
        def det(A):
            if len(A)==1:return A[0][0]
            return sum((-1)**i*t*det([r[:i]+r[i+1:] for r in A[1:]]) for i,t in enumerate(A[0]))
        table=["Among unordered sets of four distinct nodes that contain at least one "
               "proposed pair, the following precisely allow row-span isolation of an end "
               "coefficient for the indicated unknown set U. No order of choice is imposed here."]
        good=[]
        for U in ((1,2,3,5,9),(1,5,6,8,9),(1,4,5,7,9)):
            a=[]
            for T in choose(nodes,4):
                if not any(p<=set(T) for p in pairs):continue
                cof=[det([[t**k for k in U if k!=j] for t in T]) for j in U]
                assert any(cof)
                if cof[0]==0 or cof[-1]==0:
                    a.append(set(T))
            table.append("U=("+join(U)+")  "+unpack(a))
            good.append(a)
        def ok(p,h):
            return any(p<=s&t and len(s&t)>=3 for s in good[0] for t in good[h])
        add("polarize","frontier",table,[single(ok(p,h) for p in pairs) for h in (1,2)])

    # 7. Reachability from individual rotation hypotheses, not from candidate combinations.
    def cyclecuts():
        table=["The three rows below use the rows of hypotheses in the same order. "
               "From R_i one may mark the cuts reached by moving forward over S or B and "
               "backward over I or B. Each entry lists i and all cuts reachable from i alone."]
        covers=[]
        n=16
        S=set(range(n))
        for ix,row in enumerate(("SISSSSSISSSSIIBB","IBBSSBSSSIBBSIIS","BSBIBBSIBBSIIBII"),1):
            reach=[{i} for i in range(n)]
            for i,c in enumerate(row):
                j=(i+1)%n
                if c!="I":reach[i].add(j)
                if c!="S":reach[j].add(i)
            for j in range(n):
                for i in range(n):
                    if j in reach[i]:reach[i].update(reach[j])
            table.append("Row "+str(ix)+"  "+"  ".join(f"{i}→("+join(sorted(t))+")" for i,t in enumerate(reach)))
            covers.append(reach)
        def win(i,j):
            return any(all(any(g[i]|g[j]|g[k]|g[h]==S for h in S-{i,j,k}) for g in covers) for k in S-{i,j})
        add("cyclecuts","local",table,[single(win(i,j) for j in (10,1,3)) for i in (0,8)])

    # 8. Candidates at the announcement with a *single* terminal task tested at a time.
    def momentpath():
        base=frozenset((0,8,24,32))
        def grow(layer):
            return {s|{(x+y)//2} for s in layer for x,y in choose(s,2)
                    if (x+y)%2==0 and (x+y)//2 not in s}
        T=((7,27),(9,31),(5,23),(5,25))
        good=[set() for _ in T]
        for s in grow(grow(grow({base}))):
            end=grow(grow(grow({s})))
            assert end
            for i,t in enumerate(T):
                if any(set(t)<=u for u in end):
                    good[i].add(s-base)
        table=["For each target pair, here are ALL unordered sets of three new indices "
               "obtainable in three steps and from which that pair alone is reachable "
               "within another three. This does not indicate which index was added first."]
        table.extend(f"{pair}  "+unpack(v) for pair,v in zip(T,good))
        def win(x,i):
            return any(u in good[0]&good[1]&good[i] for u in (s-base for s in grow(grow({base|{x}}))))
        add("momentpath","frontier",table,[single(win(x,i) for x in (12,20,4)) for i in (2,3)])

    # 9. Scores on residual forests, not scores of first marks.
    def paint():
        table=["Z is an independent deletion contained in at least one listed marking. "
               "The following are residual forest scores S(F−Z), before adding the "
               "first-round score. Columns use attachment at 6 and 1, in that order."]
        marks=[{0,1,4,5},{0,1,6,8},{4,5,6,8}]
        E=[(0,1),(1,2),(1,3),(3,4),(4,5),(3,6),(0,7),(6,8),(8,9),(6,10)]
        Z=sorted({z for M in marks for n in range(1,5) for z in choose(sorted(M),n)
                  if all(not set(e)<=set(z) for e in E)})
        V=set(range(12))
        def count(vertices,edges):
            g={v:{x for x in vertices if (x,v) in edges or (v,x) in edges} for v in vertices}
            if not any(g.values()):return len(vertices)
            for v,nbr in g.items():
                leaves={w for w in nbr if len(g[w])==1}
                if not leaves or len(nbr-leaves)>1:continue
                r=len(leaves)
                u=max(k for k in range(r+1) if k*(k+1)<=2*r)
                if (u+1)*(u+2)==2*r+2:
                    return r+u+count(vertices-leaves,edges)
                return r+u+1+count(vertices-leaves-{v},edges)
            raise AssertionError("Missing stem")
        value={}
        for z in Z:
            value[z]=[count(V-set(z),E+[(a,11)]) for a in (6,1)]
            table.append(f"Z=({join(z)})   "+join(value[z]))
        add("paint","frontier",table,[single(min(value[z][i]+len(M) for z in Z if set(z)<=M)>=18
                                          for M in marks) for i in range(2)])

    # 10. Coverage by offsets after a third line, not by an opening.
    def residuerays():
        targets={"00":(15,32,47),"01":(17,20,51),"10":(36,41,50),"11":(21,34,39)}
        start=frozenset((0,5,7))
        def grow(S):
            return {S|{t} for t in {u+v for u in S for v in S}-S if t<=51}
        def covers(S,w):
            return all(any((t-h)%19==0 and t>=h for h in S) for t in targets[w])
        second={x:grow(start|{x}) for x in (10,12,14)}
        third={s for states in second.values() for p in states for s in grow(p)}
        table=["For this table consider only offsets ≤51. For each listed pair of remaining words, "
               "an entry is an unordered triple of new offsets reachable in three lines. "
               "All and only the triples from which the two words can both be handled are "
               "listed, allowing two further common lines and one final word-specific line."]
        pairs=(("00","01"),("10","11"),("00","10"),("01","11"))
        success=[set() for _ in pairs]
        for s in third:
            for fifth in {y for v in grow(s) for y in grow(v)}:
                last=grow(fifth)
                done={w for w in targets if covers(fifth,w) or any(covers(y,w) for y in last)}
                for i,t in enumerate(pairs):
                    if set(t)<=done:
                        success[i].add(s)
        for pair,ss in zip(pairs,success):
            table.append("/".join(pair)+"  "+unpack(s-start for s in ss))
        def win(x,i):
            return any(all(grow(y)&success[k] for k in (i,i+1)) for y in second[x])
        add("residuerays","frontier",table,[single(win(x,i) for x in (12,10,14)) for i in (0,2)])

    # 11. Continuation values after X's second mark, represented without time order.
    def replies():
        V=frozenset(range(16))
        X=frozenset((0,6,11))
        O=frozenset((2,4,8))
        free=V-X-O
        starts={5,9,13}
        lines=[set(range(i,i+4)) for i in (0,4,8,12)]+[set(range(i,16,4)) for i in range(4)]
        lines.extend([{0,5,10,15},{3,6,9,12}])
        def wins(s):
            return any(u<=s for u in lines)
        assert not any(wins(X|{j}) or wins(O|{j}) for j in free)
        @lru_cache(None)
        def value(x,y,c):
            if wins(x):return True
            if wins(y) or len(x)>=7:return False
            moves=V-x-y
            if len(x)==len(y):
                return any(value(x|{j},y,c) for j in moves)
            if len(y)==5:
                moves={j for j in moves if j%4==c} or moves
            return all(value(x,y|{j},c) for j in moves)
        table=["Fix the unordered pair of new X marks after X's second turn (at least one "
               "listed opening in the pair). For each pair the next two lists give every "
               "first O reply between those turns for which the resulting position is a "
               "guaranteed X win by turn four. Columns use column 2 and column 3, respectively. "
               "A dash means an empty list."]
        good={}
        for t in choose(sorted(free),2):
            if not starts&set(t):continue
            good[t]=[{j for j in free-set(t) if value(X|set(t),O|{j},c)} for c in (2,3)]
            table.append(f"({join(t)})   "+"   ".join(join(sorted(s)) for s in good[t]))
        def win(x,i):
            return set().union(*(rows[i] for t,rows in good.items() if x in t))==free-{x}
        add("replies","frontier",table,[single(win(x,i) for x in (13,9,5)) for i in range(2)])

    # 12. Five filled vertices, only zero-payment feasibility.
    def orchard():
        V=frozenset(range(12))
        base=frozenset((4,7))
        E=[(0,1),(0,3),(0,4),(1,2),(1,3),(1,9),(1,11),(2,6),(2,7),(2,10),(3,8),
           (4,5),(4,6),(6,11),(7,10),(8,11),(9,11)]
        g={i:{v for v in V if (i,v) in E or (v,i) in E} for i in V}
        def successors(s,finish):
            U=V-s
            def force(nodes):
                return set().union(*(g[v]&nodes for v in s if len(g[v]&nodes)==1))
            if any(finish(s|{u}) for u in force(U)):
                return True
            parts=[]
            unseen=set(U)
            while unseen:
                front={min(unseen)}
                C=set()
                while front:
                    v=front.pop()
                    C.add(v)
                    front.update((g[v]&U)-C)
                unseen-=C
                parts.append(C)
            return any(all(any(finish(s|{u}) for u in force(W)) for W in (a,b,a|b))
                       for a,b in choose(parts,2))
        @lru_cache(None)
        def close(s):
            return s==V or successors(s,close)
        win5={s for s in (base|set(t) for t in choose(V-base,3)) if close(s)}
        table=["For a filled set of size five containing 4 and 7, the following triples "
               "list exactly the additional filled vertices for which the game can be "
               "finished without further payments, including against all replies to offers.",
               unpack(s-base for s in win5)]
        def win(x,p):
            s=base|{x}
            assert not successors(s,lambda u:True)
            return any(successors(s|{u},lambda t:t in win5) for u in {5,8,9,p}-s)
        add("orchard","frontier",table,[single(win(x,p) for x in (0,11,6)) for p in (3,10)])

    for fn in (bracket,branching,ladder,oddbranches,quotienttree,polarize,cyclecuts,momentpath,
               paint,residuerays,replies,orchard):
        fn()
    return answers
