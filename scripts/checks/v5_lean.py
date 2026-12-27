"""Independent finite certificates for the Lean decisions. Use Python without -O.

For open equivalences, the public record's preference_evidence proves the
universal direction. Here we check the algebra and explicit obstructions.
No check reads the gold letter to select a candidate action.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import isqrt
from collections import Counter, defaultdict

def _rank(A):
    B = [list(map(F, row)) for row in A]
    i = 0
    for j in range(len(B[0])):
        k = next((k for k in range(i,len(B)) if B[k][j]),None)
        if k is None:
            continue
        B[k],B[i] = B[i],B[k]
        for k in range(i+1,len(B)):
            if B[k][j]:
                t = B[k][j]/B[i][j]
                B[k] = [x-t*y for x,y in zip(B[k],B[i])]
        i += 1
    return i

def _mul(A,B):
    Bt=list(zip(*B))
    return [[sum(x*y for x,y in zip(row,col)) for col in Bt] for row in A]

def _sub(A,B):
    return [[x-y for x,y in zip(r,s)] for r,s in zip(A,B)]

def _eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]

@lru_cache(None)
def _squares():
    # Enumerate cycles, not just the paths used to motivate the lemma.
    V=range(6)
    E=list(combinations(V,2))
    bit={ij:1<<n for n,ij in enumerate(E)}
    def edge(i,j):
        return bit[min(i,j),max(i,j)]
    full=(1<<len(E))-1
    def bits(m):
        while m:
            h=m&(-m)
            yield h
            m-=h
    square={edge(i,j)|edge(j,k)|edge(k,l)|edge(l,i) for i,j,k,l in permutations(V,4)}
    assert len(square)==45
    @lru_cache(None)
    def parts(m):
        if any(m&c==c for c in square):
            return True,0,0
        almost=anchored=0
        for c in square:
            missing=c&~m
            if missing and missing&(missing-1)==0:
                almost|=missing
                if any(c&edge(4,i) for i in V if i!=4) and not missing&star:
                    anchored|=missing
        return False,almost,anchored
    star=sum(edge(4,i) for i in V if i!=4)
    R=edge(0,2)|edge(4,5)
    B=edge(0,3)|edge(2,4)|edge(2,5)
    first=[edge(0,1),edge(1,2),edge(1,3)]
    @lru_cache(None)
    def close(r,b):
        r4,rm,ra=parts(r)
        b4,bm,ba=parts(b)
        if r4 or b4:
            return (True,True,True)
        u=full^(r|b)
        return bool(u&ra&bm),bool(u&ba&rm),False
    def children(r,b,e):
        return ((r|e,b),(r,b|e))
    @lru_cache(None)
    def cost(r,b):
        stop=close(r,b)
        if all(stop):
            return (0,0,0)
        ans=[0 if t else 99 for t in stop]
        for f in bits(full^(r|b)):
            a,c=[cost(*z) for z in children(r,b,f)]
            for j in range(3):
                ans[j]=min(ans[j],1+max(a[j],c[j]))
        return tuple(ans)
    result={}
    expected=[[(4,4),(5,4),(4,5)],[(4,5),(4,4),(4,5)],[(4,5),(5,5),(5,5)]]
    numbers=[[(8,3),(0,2),(7,0)],[(8,0),(3,2),(5,0)]]
    assert not any(close(R,B))
    for j in range(3):
        ok={}
        for i,e in enumerate(first):
            after=children(R,B,e)
            d=tuple(cost(*pair)[j] for pair in after)
            assert d==expected[j][i]
            seconds=[]
            for r,b in after:
                assert not any(close(r,b))
                good=set()
                for f in bits(full^(r|b)):
                    replies=children(r,b,f)
                    assert not any(any(close(*z)) for z in replies)
                    if max(cost(*z)[j]for z in replies)<=3:
                        good.add(f)
                seconds.append(good)
            if j<2:
                assert tuple(map(len,seconds))==numbers[j][i]
            if i==0 and j==0:
                assert edge(0,4) in seconds[0]&seconds[1]
            if i==j==1:
                assert seconds==[{edge(0,4),edge(1,4),edge(3,4)},{edge(0,1),edge(2,3)}]
            ok[f"Split on edge {('01','12','13')[i]}."]=1+max(d)<=5
            assert 5<=1+max(d)<=6
        result[j]=ok
    assert not any(result[2].values())
    cost.cache_clear()
    close.cache_clear()
    return result

def _shear():
    # W=(d-N)A, including both sides of the excluded zero case.
    for n in range(2,8):
        A=[[-n,0],[1,0]]
        X=_eye(2)
        for d in range(1,12):
            X=_mul(X,[[1,1],[0,1]])
            assert _mul(_mul(A,X),A)==[[(d-n)*v for v in row]for row in A]
    # Check products of all walks of each short length at common endpoints.
    # Here the graph is the bidirected two-leaf star with center 0.
    edges=[(0,1),(1,0),(0,2),(2,0)]
    def test(rho):
        compare={}
        for i in range(3):
            paths={i:{F(1)}}
            for h in range(1,8):
                nxt=defaultdict(set)
                for (u,v),r in rho.items():
                    for p in paths.get(u,()):
                        nxt[v].add(p*r)
                paths=nxt
                for end,vals in paths.items():
                    compare[i,end,h]=len(vals)==1
        return all(compare.values())
    const,alternating,powers=True,True,True
    for ns in product((1,3,4),repeat=4): # N=2, old d=3
        rho={e:F(n-2) for e,n in zip(edges,ns)}
        a=rho[0,1]*rho[1,0]
        b=rho[0,2]*rho[2,0]
        assert test(rho)==(a==b)
        # If the two products agree, the star has h[0]=1 and h[j]=1/rho[j,0].
        h=[F(1),1/rho[1,0],1/rho[2,0]]
        alt=all(v==(a if i==0 else 1)*h[j]/h[i] for (i,j),v in rho.items())
        square=a>0 and isqrt(a.numerator)**2==a.numerator and isqrt(a.denominator)**2==a.denominator
        uniform=a==b and square
        cycle=a*a==b*b
        const &= uniform==(a==b)
        alternating &= alt==(a==b)
        powers &= cycle==(a==b)
        if ns==(4,3,4,3):
            assert alt and not uniform and a==2
        if ns==(1,3,3,3):
            assert cycle and not alt
    # A directed four-cycle alone lacks the bidirected-pair hypothesis.
    # Product 2 is compatible (one walk per start and length), but would
    # need c^2=2 under the alternating formula.
    assert isqrt(2)**2!=2
    return {
        "Use nonzero rational c and hᵢ with ρᵢⱼ=c hⱼ/hᵢ on every directed edge i→j.":const,
        "Use nonzero rational c and hᵢ with ρᵢⱼ=c^[i∈X] hⱼ/hᵢ, where the bracket is 0 or 1.":alternating,
        "Require w(C)^|D| = w(D)^|C| for all pairs C,D of simple directed cycles.":powers,
    }

def _chains():
    # Derive possible t by vanishing of a degree-one determinant, then
    # verify the full matrices rather than trusting the compressed ranks.
    A=[[int(i==j<3) for j in range(18)]for i in range(18)]
    I=_eye(18)
    required=[sum(max(0,s-j)for s in [6,5,3,3,1]) for j in range(1,7)]
    assert required==[13,9,5,3,1,0]
    def matrix(a,order,t):
        B=_eye(18)
        k=3
        for i,n in zip(order,[5,4,3,2,1]):
            B[k][:3]=[1,i,i*i+a[i]*t]
            for j in range(k+1,k+n):
                B[j][j-1]=1
            k+=n
        assert k==18 and _mul(_mul(A,A),B)==A
        return B
    def det3(a,p,t):
        M=[(1,i,i*i+a[i]*t) for i in p[:3]]
        return sum(
            M[0][j]*(M[1][(j+1)%3]*M[2][(j+2)%3]-M[2][(j+1)%3]*M[1][(j+2)%3]) for j in range(3))
    def data(a,p,t):
        B=matrix(a,p,t)
        C=_sub(_mul(A,B),_mul(B,A))
        T=_sub(B,I)
        M=I
        powers=[]
        for _ in required:
            M=_mul(M,T)
            powers.append(_rank(M))
        assert not _rank(_mul(C,C))
        return _rank(C),powers
    ans={}
    for a,witness in [
        ((0,1,3,2,4),(F(-2),F(-2))),
        ((4,0,2,1,3),(F(-1,3),F(-2))),
        ((1,2,4,3,0),(F(-2),F(6,7))),
    ]:
        roots=[]
        for p in [(0,1,2,3,4),(1,3,4,0,2)]:
            c,b=det3(a,p,0),det3(a,p,1)
            assert c!=b
            t=F(c,c-b)
            assert det3(a,p,t)==0 and data(a,p,t)==(3,required)
            assert data(a,p,0)[1][2]!=5
            roots.append(t)
        assert tuple(roots)==witness
        text="Use ("+",".join(map(str,a))+")."
        ans[text]=len(set(roots))==1
    return ans

@lru_cache(None)
def _layouts():
    rows='01234'
    packets=[
       ('03 13','01 02','04 34','23 24','12 14'),
       ('04 34','03 13','23 24','12 14','01 02'),
       ('01 02','12 14','03 13','04 34','23 24')]
    witnesses={'0':'01 02 12 14 13 03 34 04 24 23','1':'34 04 03 13 23 24 14 12 02 01'}
    result={row:{} for row in rows}
    for schedule,expected in zip(packets,('234','124','034')):
        key='Use '+' '.join('('+z+')' for z in schedule)+'.'
        count=0
        good=defaultdict(list)
        for flips in product((1,-1),repeat=5):
            seq=[a for packet,f in zip(schedule,flips) for a in packet.split()[::f]]
            assert sorted(seq)==[''.join(z) for z in combinations(rows,2)]
            count+=all(set(a)&set(b)for a,b in zip(seq,seq[1:]))
            # Close the intervals directly at the two endpoints of each run.
            # Every endpoint lies at a mark. Checking each intervening open
            # interval at one point suffices even when some runs are singletons.
            intervals={}
            for row in rows:
                positions=[i for i,z in enumerate(seq,1)if row in z]
                L=[]
                for t in positions:
                    if L and L[-1][1]==t-1:
                        L[-1][1]=t
                    else:
                        L.append([t,t])
                intervals[row]=L
            for j in range(1,22):
                cover={i for i,L in intervals.items()if any(2*a<=j<=2*b for a,b in L)}
                assert len(cover)<=2
                if j%2==0:
                    assert cover==set(seq[j//2-1])
            assert sum(map(len,intervals.values()))>=11
            for spare in rows:
                if all(len(L)<=2+(row==spare)for row,L in intervals.items()):
                    assert sum(map(len,intervals.values()))==11
                    good[spare].append(' '.join(seq))
        assert count==9 and sorted(good)==list(expected)
        for row in rows:
            assert len(good[row])==(row in expected)
            result[row][key]=bool(good[row])
            if row in witnesses and good[row]:
                assert witnesses[row] in good[row]
    return result

@lru_cache(None)
def _traces():
    # Newton identities kill all odd elementary coefficients when the
    # odd power sums vanish. At exponents 2r,4r the opposite pairs give
    # either three zero rth powers or a scaled equilateral triple.
    from math import gcd
    subs=str.maketrans("0123456789","₀₁₂₃₄₅₆₇₈₉")
    result={}
    for r,s in ((21,27),(9,45),(15,33)):
        powers=sorted([2*r,4*r,2*s])
        assert len(set(powers))==3
        assert all(any(k%j==0 for k in powers+[1,3,5])for j in range(1,7))
        g=gcd(r,s)
        # Compare the two expressions for (y/x)^lcm(r,s) when both
        # (y/x)^r and (y/x)^s must be primitive cube roots.
        incompatible=all((a*(s//g)-b*(r//g))%3 for a,b in product([1,2],repeat=2))
        def vanishes(k,d):
            # Exact trace zeros of diag(1,-1,R(pi/d),-R(pi/d)).
            return k%2==1 or (3*k)%(6*d) in (2*d,4*d)
        if incompatible:
            assert r*s//g==189
            # A permutation 5-cycle plus one zero when p5 is dropped.
            assert all(k%5 for k in [1,3]+powers)
            # Every tested exponent is even and is a multiple of 6.
            assert all(k%6==0 for k in powers)
            # The two doubled probes alone are genuinely insufficient.
            assert all(vanishes(k,3*r) for k in [1,3,5,2*r,4*r])
        else:
            assert all(vanishes(k,3*g) for k in powers+[1,3,5])
            assert 3*g in (9,27)
        key="Assume "+"=".join("p"+str(k).translate(subs) for k in powers)+"=0."
        result[key]=incompatible
    return result

@lru_cache(None)
def _core():
    def occupancies(n):
        for a,b,c in product(range(n+1),repeat=3):
            d=n-a-b-c
            if d>=0:
                yield (a,b,c,d)
    def pairs(v):
        return sum(z*(z-1)//2 for z in v)
    def dot(a,b):
        return sum(x*y for x,y in zip(a,b))
    def options(red,blue,P,Q):
        A=[a for a in occupancies(red) if pairs(a)<=P]
        B=[b for b in occupancies(blue) if pairs(b)<=Q]
        return A,B
    def minimum(red,blue,P,Q):
        A,B=options(red,blue,P,Q)
        return min(dot(a,b) for a in A for b in B)
    A,B=options(12,11,14,15)
    assert len({tuple(sorted(a))for a in A})==3 and len({tuple(sorted(b))for b in B})==7
    assert [min(dot(a,b)for b in B) for a in sorted({tuple(sorted(a))for a in A})]==[28,29,33]
    assert minimum(12,11,14,99)<=27 and minimum(12,11,99,15)<=27
    assert minimum(11,12,14,15)<=27
    # Build all sets explicitly for the two negative cases and an
    # equality-boundary case. The last case also tests the strict cutoff.
    def exhibit(a,b):
        s=set(range(4)); core={4,5}
        i=6
        red=[]; blue=[]
        for L,m in [(red,a),(blue,b)]:
            for x,v in enumerate(m):
                for _ in range(v):
                    L.append(core|{x,i})
                    i+=1
        family=red+blue+[s]
        assert len(red)==12 and len(blue)==11 and not s&core
        assert all(len(z)==4 for z in family)
        assert all(x!=y and x&y for x,y in combinations(family,2))
        sums=[sum(len(x&y-core) for x,y in K) for K in
              [combinations(red,2),combinations(blue,2),product(red,blue)]]
        assert sums==[pairs(a),pairs(b),dot(a,b)]
        return sums
    assert exhibit((2,3,3,4),(4,3,3,1))==[13,12,30]
    assert exhibit((1,3,4,4),(5,4,1,1))==[15,16,25]
    assert exhibit((2,2,4,4),(4,4,3,0))==[14,15,28]
    return {f"Use ({p},{q},{r}).":minimum(12,11,p,q)>r
            for p,q,r in [(13,13,30),(15,16,25),(14,15,27)]}

@lru_cache(None)
def _windows():
    # At any fixed t, put g(t+kh) in 24 slots. The homogeneous equation
    # (T-I) P(T) on this orbit still has the constant vector, since zero
    # continuous mean is independent of the sum on any one orbit.
    n=24
    J=(0,1,4,9)
    E=_eye(n)
    def rotate(x,j):
        return x[j:]+x[:j]
    def eq(x):
        y=[sum(x[(i+j)%n] for j in J) for i in range(n)]
        return [a-b for a,b in zip(rotate(y,1),y)]
    dim=n-_rank([eq(v) for v in E])
    assert dim==4
    assert not any(eq([1]*n))  # the original integral excludes this constant
    result={}
    for p,q in [(3,1),(1,3),(2,2)]:
        U=[[int(i%p==j)for i in range(n)]for j in range(p)]
        V=[[int(i%q==j)*(-1)**(i//q)for i in range(n)]for j in range(q)]
        assert all(rotate(x,p)==x for x in U)
        assert all(rotate(x,q)==[-z for z in x]for x in V)
        assert _rank(U+V)==4
        same=all(not any(eq(x))for x in U+V)
        hp='h' if p==1 else f'{p}h'
        hq='h' if q==1 else f'{q}h'
        result[f"Require u(t+{hp})=u(t) and v(t+{hq})=−v(t)."]=same
        # Exact Fourier tests. A primitive order 6, 4, or 3 shift has
        # quadratic polynomial z^2 + b z + 1 for b=-1,0,1 respectively.
        for k,b in [(4,-1),(6,0),(8,1)]:
            z=[(1,0)]
            for _ in range(10):
                a,c=z[-1]
                z.append((-c,a-b*c))
            assert all(sum(z[j][a]for j in J)==0 for a in (0,1))==(k==4)
            assert (z[p]==(1,0)or z[q]==(-1,0))==(k=={(3,1):8,(1,3):4,(2,2):6}[p,q])
    return result

@lru_cache(None)
def _profile():
    labels=[
        "Permit the exchange if their first steps have opposite directions.",
        "Permit it if the lengths agree or one return has length two.",
        "Permit it if their greatest distances from h differ by at most two.",
    ]
    def H(w):
        h=[len(w)//2]
        for a in w:
            h.append(h[-1]+(1 if a=='U' else -1))
        return h
    def key(w):
        n=len(w)//2
        a=[w[i+1:].count('D') for i in range(2*n)if w[i]=='U']
        assert sorted(a,reverse=True)==a
        u=[v for t,v in zip(w,H(w)[1:]) if t=='U']
        assert u==[i+x for i,x in enumerate(a,1)]
        b=[sum(x>=j for x in a) for j in range(1,n+1)]
        assert sorted(u)==sorted(j+y for j,y in enumerate(b,1))
        return tuple(sorted(u))
    def swaps(w):
        h=H(w)
        for t in set(h):
            visits=[i for i,v in enumerate(h)if v==t]
            for a,b,c in zip(visits,visits[1:],visits[2:]):
                X,Y=w[a:b],w[b:c]
                x=max(abs(z-t) for z in h[a:b])
                y=max(abs(z-t) for z in h[b:c])
                yield w[:a]+Y+X+w[c:],(
                    X[0]!=Y[0],
                    len(X)==len(Y)or min(len(X),len(Y))==2,
                    abs(x-y)<=2)
    for n in range(1,8):
        G=defaultdict(set)
        adj={}
        for up in combinations(range(2*n),n):
            w=''.join('U'if i in up else 'D'for i in range(2*n))
            G[key(w)].add(w)
            adj[w]=list(swaps(w))
        for variants in G.values():
            for i in range(3 if n<=4 else 1):
                w=min(variants)
                seen={w}
                queue=[w]
                for z in queue:
                    for other,tests in adj[z]:
                        if tests[i]and other not in seen:
                            seen.add(other)
                            queue.append(other)
                assert seen==variants
    result={labels[0]:True}
    for i,X,Y in [(1,'DDUU','UUUDDD'),(2,'DU','UUUUDDDD')]:
        assert key(X+Y)==key(Y+X) and X+Y!=Y+X
        choices=list(swaps(X+Y))
        assert len(choices)==1 and choices[0][0]==Y+X and choices[0][1][0]
        result[labels[i]]=choices[0][1][i]
    # Equal-area shapes can differ from the second moment on.
    assert sum((4,2,3))==sum((3,3,3)) and 4**2+2**2+3**2!=3*3**2
    return result

@lru_cache(None)

def _measurements():
    paths=[]
    for upward in combinations(range(2,12),4):
        h=[0,1,2]
        for i in range(2,12):
            h.append(h[-1]+(1 if i in upward else -1))
        A=sum(map(abs,h))
        Q=tuple(x+y for x,y in zip(h,h[1:]))
        # Integer endpoints one apart do not straddle zero.
        assert h[-1]==0 and Q[1]==3 and sum(map(abs,Q))==2*A
        if A!=14:
            paths.append((Q,A>14))
    S=tuple(range(len(paths)))
    assert len(S)==178 and sum(t for q,t in paths)==98
    def decided(group):
        return len({paths[i][1] for i in group})<=1
    def split(group,x):
        result=defaultdict(list)
        for i in group:
            result[paths[i][0][x]].append(i)
        return {z:tuple(t)for z,t in result.items()}
    pending=tuple(range(2,12))  # 0,1 give no information
    def separates(group,indices):
        out={}
        for i in group:
            Q,side=paths[i]
            z=tuple(Q[x]for x in indices)
            if out.setdefault(z,side)!=side:
                return False
        return True
    def win(group,moves):
        if decided(group):
            return True
        if not moves:
            return False
        for x in pending:
            classes=split(group,x)
            if len(classes)>1 and all(win(t,moves-1)for t in classes.values()):
                return True
        return False
    assert not any(separates(S,a)for a in combinations(pending,3))
    assert all(separates(S,a)for a in [(2,4,6,8),(2,5,7,9)])
    possible={}
    for x,table in [(4,{-1:(26,4),1:(26,4),3:(28,24)}),
                    (5,{-3:(8,4),1:(42,6),3:(12,22)}),
                    (3,{1:(52,8),3:(20,26),5:(8,36)})]:
        C=split(S,x)
        assert {k:tuple(sum(paths[i][1]==j for i in t)for j in (0,1))
                for k,t in C.items() if not decided(t)}==table
        assert not all(win(t,1)for t in C.values())
        possible[f'Read cell {x}.']=all(win(t,2)for t in C.values())
    left=set()
    for a,t in split(S,3).items():
        for b,u in split(t,8).items():
            if not decided(u):
                left.add((a,b))
                assert separates(u,[6 if a==1 else 5])
    assert left=={(1,-3),(1,3),(3,-1),(3,1),(3,3),(5,-1),(5,1)}
    for x,replies in [(4,[3,3,1,-1,1,-1,1,-3,-1]),
                      (5,[3,1,1,3,3,3,1,-1,-1])]:
        t=split(S,x)[3]
        for i,z in zip([i for i in pending if i!=x],replies):
            u=split(t,i)[z]
            assert not any(separates(u,[y])for y in range(12))
    return possible

@lru_cache(None)

def _variation():
    def mm(X,Y):
        a,b,c,d=X
        e,f,g,h=Y
        return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
    def det(X):
        a,b,c,d=X
        return a*d-b*c
    def diff(X):
        a,b,c,d=X
        D=(1,0,0,2)
        return tuple(49*s-u for s,u in zip(D,mm((a,c,b,d),mm(D,X))))
    def decreases(X):
        Y=diff(X)
        return Y[0]>0 and det(Y)>0
    def grows(X,x,y,q):
        a,b,c,d=X
        return a*x+b*y>=q*x and c*x+d*y>=q*y
    M=(5,3,0,6)
    assert det(diff(M))==183 and sum(M)==14
    results={}
    for N in [(1,1,6,3),(2,1,3,5),(2,1,7,1)]:
        a,b,c,d=N
        assert sum(N)==11
        # Validate all short-period comparisons independently of the answer.
        words=[(1,0,0,1)]
        for k in range(1,4):
            words=[mm(T,U) for U in words for T in (M,N)]
            q=7**k
            for e,f,g,h in words:
                assert max(e,h)<q and (q-e)*(q-h)>f*g
        good=decreases(M) and decreases(N)
        T=mm(M,mm(M,mm(M,N)))
        # Failure of a particular Lyapunov certificate does not disprove
        # summability. Require a separate, nonzero periodic witness.
        obstruction=any(grows(T,x,y,7**4)for x,y in [(7,5),(3,2)])
        assert good!=obstruction
        if good:
            assert det(diff(N))==245
            assert grows(M[:2]+N[2:],1,1,7)  # rowwise alternative would fail
        elif a==1:
            assert T==(1763,944,1296,648) and grows(T,7,5,7**4)
        else:
            assert T==(2161,398,1512,216) and grows(T,3,2,7**4)
        results[f'Take N with rows ({a},{b}),({c},{d}).']=good
    return results

@lru_cache(None)
def _actions(family,special):
    if family=='square-pairs':
        return _squares()[special]
    if family=='interval-witness':
        return _layouts()[special]
    return {
        'shear-word-weights':_shear,
        'commutator-chain-orders':_chains,
        'sparse-trace-test':_traces,
        'two-sample-core':_core,
        'shifted-window-modes':_windows,
        'profile-exchanges':_profile,
        'unit-cell-readings':_measurements,
        'coupled-variation':_variation,
    }[family]()

def check(q):
    """True on the unique best option and AssertionError on a wrong answer."""
    tag=q['family']
    special=None
    if tag=='square-pairs':
        colors=[f'path lemma at vertex 4 in {c}.' in q['prefix'] for c in ['red','blue']]
        assert sum(colors)==1
        special=colors.index(True)
    if tag=='interval-witness':
        rows=[i for i in "01" if f'The spare interval belongs to row {i}.' in q['prefix']]
        assert len(rows)==1
        special=rows[0]
    possible=_actions(tag,special)
    options=q['options']
    assert set(options)==set('ABC') and set(options.values())==set(possible)
    assert len(possible)==3 and sum(possible.values())==1
    assert q['gold'] in options and possible[options[q['gold']]]
    return True
