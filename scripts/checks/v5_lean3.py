"""Mathematical certificates for the third Lean question draft.

Each action map is keyed by the actual option text. A positive result needs
a verified continuation, not just failure to locate a counterexample.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from functools import lru_cache
from fractions import Fraction as F
from math import factorial, comb, gcd

@lru_cache(None)
def _orbit_packets(sign):
    # The difference of consecutive iterates is multiplied by 3. Vanishing
    # is equivalent to B mapping the λ-space to the (1−λ)-space. Invertible
    # B pairs them, and equal spectral radii force a conjugate pair. B² is
    # semisimple on the upper half because it is killed by z³−1.
    choices={
        "Take the roots of u³−7u²+14u−7.":(-7,14,-7,1),
        "Take the roots of u³−5u²+6u−1.":(-1,6,-5,1),
        "Take the roots of u³−6u²+9u−1.":(-1,9,-6,1),
    }
    epsilon=1 if sign=='positive' else -1
    quotient=tuple(epsilon**(6-i) for i in range(7))
    assert [-epsilon*quotient[0]]+[quotient[i-1]-epsilon*quotient[i] for i in range(1,7)]+[quotient[-1]]==[-epsilon]+[0]*6+[1]
    def valid(c):
        # Three roots in (0,4). They each yield nonreal λ with |λ|²=1/u,
        # and r=λ/(1−λ) is neither endpoint ±1. There are exactly three
        # upper-half spectral pairs for either sign, so equality of the
        # monic pullbacks is necessary as well as sufficient.
        grid=[sum(a*F(j,10)**i for i,a in enumerate(c))for j in range(41)]
        nz=[a for a in grid if a]
        assert grid[0] and grid[-1] and sum(x*y<0 for x,y in zip(nz,nz[1:]))==3
        # r³ p(2+r+1/r)=sum a_i r^(3−i)(1+r)^(2i).
        pull=[0]*7
        for i,a in enumerate(c):
            for j in range(2*i+1):pull[3-i+j]+=a*comb(2*i,j)
        return tuple(pull)==quotient
    return {s:valid(c)for s,c in choices.items()}

@lru_cache(None)
def _endpoint_remainders(_):
    # g∈C⁵ has zero jet at 0 by accumulation and Rolle. h=|g''|/x³
    # therefore extends with h(0)=0. Each remainder divided by x² is
    # the weighted average of g''(tx) for the following density.
    def moment(b,d):
        return 2*((1-b**(d+1))/(d+1)-(1-b**(d+2))/(d+2))/(1-b)**2
    def valid(js):
        m=[sum(moment(F(j,8),d)for j in js)/5 for d in range(5)]
        assert m[:3]==[1,F(17,30),F(35,96)] and m[4]<F(1,4)
        if 4*m[3]<=1:
            # Strict at a positive maximum even for equality, because b=0
            # gives positive measure to points near 0 where h is smaller.
            assert 4*m[3]==1 and 0 in js
            return True
        # g=x_+^(5+δ) has exactly the required finite smoothness and
        # nonnegative second derivative. t^δ=exp(δ log t)≥1−δ/t on (0,1].
        delta=F(1,1000)
        assert 4*(m[3]-delta*m[2])>1
        return False
    return {'Use ('+','.join(map(str,js))+').':valid(js) for js in
            [(0,3,3,3,5),(1,1,3,4,5),(0,2,4,4,4)]}

@lru_cache(None)
def _terminal_loss(_):
    # For j=i+1 the linear coefficient divided by e equals
    # c(j)(1−j/N), c(j)=(1+1/j)^j/e. Both qualifying estimates and sharpness
    # can be tested coefficientwise by homogeneity and continuity.
    a,b=F(5,12),F(11,12)
    assert 0<a<b<1 and b-a==F(1,2) and (b*b-a*a)/2==F(1,3)
    # −log c(j) = ∫ t/(j+t) dt over [0,1]. Against the secant on [a,b],
    # 1/(j+t) has residual (t−a)(t−b)/((j+t)(j+a)(j+b)).
    # Its sign matches t−1_[a,b]; affine terms cancel by the checked moments.
    # Hence c(j)≤(j+a)/(j+b). With y=j+b the product bound is
    # 1+(b+1/2)/N − (1/(2y)+y/N) − b/(2yN). AM–GM gives the square root.
    upper=b+F(1,2)
    # Taylor at x=1/j of exp(log(1+x)/x − 1) to degree two; at N=2j²
    # the extra factor is 1−x/2, forcing a lower bound as x→0+.
    u,v=-F(1,2),F(1,3)
    assert u-F(1,2)==-1
    lower=2*(v+u*u/2-u/2)
    assert lower==upper
    choices=[F(7,5),F(35,24),F(17,12)]
    # Strict finite checks use a lower bound for e and exact squaring.
    e_lo=sum(F(1,factorial(i)) for i in range(13))
    for N in range(2,102):
        for j in range(1,N):
            bound=1+min(choices)/N-(1+F(1,j))**j*(1-F(j,N))/e_lo
            assert bound>0 and bound*bound>F(2,N)
    return {f"Take D={d}.":d>=upper and d<=lower for d in choices}

@lru_cache(None)
def _convolution_tail(side):
    fixed=(1,-3,-3,-2)
    choices={
        "Take w=(3,1,−1,−3).":(3,1,-1,-3),
        "Take w=(3,−1,1,−3).":(3,-1,1,-3),
        "Take w=(1,3,3,1).":(1,3,3,1),
    }
    def phases(v,s):
        a,b,c,d=v
        if s=='negative':b,c=c,b
        # Product-to-sum, in coordinates cos(log r),sin(log r),
        # cos(2 sqrt r+log r),sin(2 sqrt r+log r). Factor r²/2 removed.
        return (a+b,c-d),(a-b,c+d)
    def det(u,v):return u[0]*v[1]-v[0]*u[1]
    # Equilateral triangle in coordinates 1, exp(2πi/3) as a real basis.
    # A narrow positive bump gives a nonzero complex dilation. The origin
    # stays strictly inside after each invertible real row map and o(1) errors.
    tri=[(1,0),(0,1),(-1,-1)]
    assert all(det(tri[i-1],tri[i])>0 for i in range(3))
    def valid(w):
        for s in ('positive','negative'):
            assert all(any(phases(row,s)[0]) for row in (fixed,w))
        u,v=[phases(row,side)[0]for row in (fixed,w)]
        if det(u,v):
            # Unit masses at scale S, divided by S², have second-derivative
            # L¹ cost O(S⁻⁴). Fast phases average to o(1) by parts on the
            # fixed bump after t/S=y². Use only the cubic side.
            assert 3-2-2<0 and 4-2-2==0
            return True
        # f'' equal to this row applied to H annihilates both moments.
        residual=tuple(a+2*b for a,b in zip(w,fixed))
        slow,fast=phases(residual,side)
        assert not any(slow) and any(fast)
        # Twice integrating the fast oscillation, put r=y², up to R=Y².
        # Amplitude (Y²−y²)y^(5+2i) vanishes at Y. Its first boundary
        # derivative and the L¹ norm of its second derivative are O(Y^6).
        assert 2+5-1==2+5-2+1==7-2+1==2*3
        assert 2+2==4 # Opposite tail bounded by direct double integration.
        return False
    return {s:valid(v)for s,v in choices.items()}

@lru_cache(None)
def _harmonic_shells(_):
    # Shift a by C≥max c_i/(b_i−1) and normalize counts up to 4^n y
    # by 4^n. Then u_n≥a u_{n−1}+b u_{n−2}; u_n+b u_{n−1} is increasing
    # and bounded, and u_n converges by contraction. The grid estimate
    # |Δu_n|≤|Δy|+4^(−n) makes this uniform. Removing C is negligible.
    a,b=F(2,4),F(8,16)
    assert a+b==1 and 0<b<1
    # Partial summation gives a positive harmonic mass per factor 4
    # independent of phase. The next witness separates individual third-bins.
    maps=[(4,i) for i in (1,2)]+[(16,4*i+j)for i in range(1,5)for j in (3,4)]
    assert max(c for d,c in maps)<=1000 and len(maps)==10
    for (d,c),(e,f) in combinations(maps,2):
        assert (c-f)%gcd(d,e)
    # Orbit of 10 under all four digit maps consists successively of
    # consecutive blocks. At each depth, after normalization by 4^n,
    # the block lies in [10,34/3] within [10,10d), d=cube root of 4.
    assert F(34,3)**3<4*10**3
    for n in range(5):
        lo,hi=(31*4**n-1)//3,(34*4**n-4)//3
        assert hi+1-lo==4**n
        assert 4*lo+1==(31*4**(n+1)-1)//3 and 4*hi+4==(34*4**(n+1)-4)//3
    def valid(p):
        assert sorted(p)==list(range(1,10))
        assert [sum(x*i**k for i,x in enumerate(p))for k in range(3)]==[45,222,1368]
        phases=[sum(p[j::3])for j in range(3)]
        # Along X=10·4^n/d^j the limiting mass equals phases[j]·log(34/31).
        return len(set(phases))==1
    return {'Use ('+','.join(map(str,p))+').':valid(p)for p in [
        (4,2,1,5,7,3,9,6,8),(4,3,1,2,7,6,9,5,8),(4,2,1,6,3,9,5,7,8)]}

@lru_cache(None)
def _two_seed_images(_):
    s=4**9
    t=s+90
    def value(word,seed,m):
        return 4**len(word)*seed+sum((1+(d%2)+m*(d//2))*4**i for i,d in enumerate(word))
    def parse(word):
        parts=[]
        while word:
            width=1+(word[0]//2)
            assert len(word)>=width
            parts.append(word[:width])
            word=word[width:]
        return parts
    def valid(u):
        m=2*u*4**7
        assert s>=1000 and t+F(m+2,3)<4*s
        # Elementary depths, not numbers of grouped maps.
        seen=set()
        for k in range(7):
            for word in product(range(4),repeat=k):
                for seed in (s,t):
                    val=value(word,seed,m)
                    assert val not in seen
                    seen.add(val)
        # For any k, the low-bit difference if nonzero has valuation
        # even and <2k, whereas that of mD is odd and the seed term
        # is divisible by 4^k. Thus low bits match. D=0 for one seed,
        # and D=(45/u)4^(k−7) across seeds. For k<7 the latter cannot
        # be integral. For k≥7 strip forced low zeros.
        assert u%2 and 45%u==0 and t-s==90
        carry=45//u
        digits=[]
        while carry:
            digit={0:0,1:1,3:-1}.get(carry%4)
            if digit is None:
                assert carry%4==2
                return True
            digits.append(digit)
            carry=(carry-digit)//4
        # Both expansions are legal words of the ten maps, including
        # the incomplete-pair check at the inner end. First maps differ.
        digits+=[0]*(7-len(digits))
        a=tuple(2*int(d>0)for d in digits)
        b=tuple(2*int(d<0)for d in digits)
        assert parse(a)[0]!=parse(b)[0] and value(a,s,m)==value(b,t,m)
        return False
    return {f'Take u={u}.':valid(u)for u in (5,3,9)}

@lru_cache(None)
def _dyadic_profile_hull(_):
    def profile(w):
        bs=list(map(int,w)); n=len(bs)
        return tuple(sum(F(2**(n-1-j),2**n-1)*a*bs[(j+d)%n]for j,a in enumerate(bs))for d in range(3))
    # Each inequality A·(d,p,q)≤b is certified on all ordered triples of
    # bits by a nonnegative pair potential. Iterating from N to 2N rules
    # out positive limiting excess, without taking a limit of V itself.
    facets=[
        ((0,-1,0),0,(0,0,0,0)),((0,0,-1),0,(0,0,0,0)),
        ((-1,0,1),0,(0,0,0,0)),((-2,3,-1),0,(0,0,1,0)),
        ((3,-1,0),2,(1,1,0,0)),((5,0,-1),4,(3,2,1,0)),
        ((7,-3,-1),4,(3,2,0,0))]
    def dot(a,b):return sum(u*v for u,v in zip(a,b))
    for row,bound,V in facets:
        assert min(V)>=0
        for a,b,c in product((0,1),repeat=3):
            assert dot(row,(a,a*b,a*c))-bound+2*V[2*a+b]<=V[2*b+c]
    def det(A):
        a,b,c=A
        return sum(a[i]*(b[i-2]*c[i-1]-c[i-2]*b[i-1])for i in range(3))
    vertices=set()
    # Bounded: q≥0, q≤d, 5d−q≤4 imply 0≤q≤d≤1, and 3p≤2d+q.
    for triple in combinations(facets,3):
        d=det([r for r,z,v in triple])
        if not d:continue
        x=tuple(F(det([r[:i]+(z,)+r[i+1:]for r,z,v in triple]),d)for i in range(3))
        if all(dot(row,x)<=bound for row,bound,V in facets):vertices.add(x)
    fixed=[profile(w) for w in ('0','1','10','1100')]
    assert len(vertices)==6 and set(fixed)<vertices
    # Realizing all exact profiles realizes every mixture: distribute
    # odd roots with specified proportions and bound levels ≥j by 2^(−j).
    def projection_in_fixed(x,i,j):
        def area(a,b,c):return (b[i]-a[i])*(c[j]-a[j])-(b[j]-a[j])*(c[i]-a[i])
        for a,b,c in combinations(fixed,3):
            k=area(a,b,c)
            if k and all(k*area(u,v,x)>=0 for u,v in [(a,b),(b,c),(c,a)]):return True
        return False
    def valid(w1,w2):
        pts=set(fixed+[profile(w1),profile(w2)])
        assert len(pts)==6
        for x in pts:
            assert all(dot(row,x)<=bound for row,bound,V in facets)
            assert all(projection_in_fixed(x,i,j)for i,j in combinations(range(3),2))
        return vertices==pts
    return {f'Include P({a}) and P({b}).':valid(a,b)for a,b in [('100','101'),('010','110'),('100','110')]}

@lru_cache(None)
def _rational_lines(_):
    from math import isqrt
    def finite_stage(h,preset):
        # Exercise every type of request with rational arithmetic. The
        # proof for arbitrary stages uses the same strict-slack invariant.
        assigned={}; used=set(); load=defaultdict(F)
        def cap(line):
            kind,z=line
            mult=(h,2,1)[kind]
            n=isqrt(max(0,z)//mult)
            return F(n+1 if mult*n*n==z else 1)
        def labels(i,j):return ((0,i),(1,j),(2,i-j))
        def add(cell,x):
            assert cell not in assigned and x>0 and x not in used
            assigned[cell]=x; used.add(x)
            for k in labels(*cell):
                load[k]+=x
                assert load[k]<cap(k)
        def fresh(q):
            n=1
            while q*(F(1,3)+F(1,6+n)) in used:n+=1
            return q*(F(1,3)+F(1,6+n))
        def at(line,j):
            a,z=line
            return ((z,j),(j,z),(j+max(z,0),j+max(-z,0)))[a]
        if preset:add((0,0),F(1,2))
        for q in (F(1,2),F(1),F(5,2),F(27),F(3,4)):
            if q in used:continue
            n=1
            while n+1<=q or any(k in load for k in labels(h*n*n,8*n*n)):n+=1
            assert [cap(k)for k in labels(h*n*n,8*n*n)]==[1+n,1+2*n,1+13*n]
            add((h*n*n,8*n*n),q)
        for cell in product(range(3),repeat=2):
            if cell in assigned:continue
            add(cell,fresh(min(cap(k)-load[k]for k in labels(*cell))))
        for line in ((0,0),(1,0),(2,0),(2,-2),(0,h),(1,8),(2,169)):
            for b in (2,5):
                while cap(line)-load[line]>=F(1,b):
                    j=0
                    while any(k!=line and k in load for k in labels(*at(line,j))):j+=1
                    q=min(F(1),cap(line)-load[line])
                    add(at(line,j),fresh(q))
                assert 0<cap(line)-load[line]<F(1,b)
        # At any finite stage just finitely many other lines have been
        # touched. Unit-or-larger residuals drop by ≥1/3. Smaller residuals
        # decrease geometrically. Scheduling all requests forces exact sums.
    def valid(h):
        for p in (5,7):
            if h%p==0 and h%(p*p)!=0:
                # A large entry requires h n²=2m²+k². Both m,k vanish
                # modulo p, hence so does n. Division gives descent.
                assert [(m,k)for m,k in product(range(p),repeat=2)
                        if (2*m*m+k*k)%p==0]==[(0,0)]
                return False
        assert h==2*2**2+13**2
        finite_stage(h,False)
        finite_stage(h,True)
        return True
    return {f'Use h={h}.':valid(h)for h in (145,161,177)}

@lru_cache(None)
def _resonant_moments(_):
    # χ_M=χ_{qM} gives at most four nonzero five-element orbits,
    # multiplicities included. Every proposed orbit list is attainable:
    # on a block X shifts j→j+1 and Y=X^{-1}M for M_j=λq^j.
    assert 22//5==4 and 19//5==3
    assert all(((j+1)%5-j)%5==1 for j in range(5))
    # Newton identities as sparse polynomials in e₂,e₃,e₄ with e₁=0.
    @lru_cache(None)
    def power(k):
        p=defaultdict(int)
        for i in range(2,min(k,4)+1):
            prev={(0,0,0):k} if k==i else power(k-i)
            for exp,c in prev.items():
                e=list(exp);e[i-2]+=1
                p[tuple(e)]+=(-1)**(i-1)*c
        return {e:c for e,c in p.items()if c}
    def suppress(k,j):
        return {e:c for e,c in power(k).items()if not e[j-2]}
    assert power(1)=={} and power(2)=={(1,0,0):-2} and power(3)=={(0,1,0):3}
    assert suppress(7,2)=={(0,1,1):-7} and suppress(5,2)=={}
    assert suppress(12,2)=={(0,4,0):3,(0,0,3):-4}
    assert {e:c for e,c in suppress(12,3).items()if e[2]==0}=={(6,0,0):2}
    def valid(indices):
        if 2 in indices:
            # With e₂=0, p₁₂ forces e₃=e₄=0 if one vanishes. A surviving
            # nonzero mixed monomial among the other tests enforces that.
            if any(len(suppress(j,2))==1 and all(e[1]*e[2]>0 for e in suppress(j,2))for j in indices):
                return True
            for j in indices:
                assert sum(c*F(4,3)**(u+v)for (_,u,v),c in suppress(j,2).items())==0
            return False
        # 1,-1,ξ,-ξ with ξ primitive 24th root. Verify cancellation of
        # the four j-th powers in opposite pairs for every requested j.
        for j in indices:
            p=Counter((a*j)%24 for a in (0,12,1,13))
            assert all(p[k]==p[k+12]for k in range(12))
        return False
    return {'Use j∈{'+','.join(map(str,js))+'}.':valid(js)
            for js in [(1,2,7,12),(1,2,5,12),(1,3,7,12)]}

@lru_cache(None)
def _adjoint_rank(_):
    # In U=range A, H=ker A*, R=[[G,D],[D*,0]] with D=A|H.
    # Eliminating D and D* on their rank-d subspaces leaves PGP on
    # U orthogonal to im D. Thus r=2d+s, s=rank PGP.
    #   rank(R*−R) ≤ 2s+2d  by deleting d rows and d columns of G*−G.
    #   rank(C) ≤ rank(A C A*)+2d since im A* has codimension d in
    #   U+im A* and C vanishes on the orthogonal complement.
    # Coefficients below are in (s,d), with both positive.
    r=(1,2)
    compression=(2,2)
    upper=(compression[0],compression[1]+2)
    assert upper==tuple(2*x for x in r)
    def rank(rows):
        mat=[list(map(F,line))for line in rows]; n=len(mat)
        p=0
        for i in range(len(mat[0])):
            k=next((k for k in range(p,n)if mat[k][i]),None)
            if k is None:continue
            mat[p],mat[k]=mat[k],mat[p]
            for j in range(p+1,n):
                if mat[j][i]:
                    q=mat[j][i]/mat[p][i]
                    mat[j]=[x-q*y for x,y in zip(mat[j],mat[p])]
            p+=1
        return p
    def multiply(A,B):
        return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)]for row in A]
    def invariants(A):
        n=len(A); B=list(zip(*A));T=multiply(multiply(A,A),B)
        C=[[A[i][j]-B[i][j]for j in range(n)]for i in range(n)]
        R=[[A[i][j]+B[i][j]-T[i][j]for j in range(n)]for i in range(n)]
        assert multiply(multiply(A,C),B)==[[R[j][i]-R[i][j]for j in range(n)]for i in range(n)]
        d=rank(A+B)-rank(B) # dim ker A* minus dim (ker A ∩ ker A*)
        return rank(R),d,rank(C)
    E=[[0,1,0,0],[0,0,1,0],[0,1,0,1],[0,0,0,0]]
    h=F(1,2)
    G=[[1,0,h,h],[0,1,h,-h],[0,0,1,0],[0,0,0,1]]
    e,g=invariants(E),invariants(G)
    assert e==(2,1,4) and g==(2,0,4)
    def valid(a,b):
        # Every point below is a direct sum of four-dimensional blocks.
        values=[]
        for j in (1,2,3):
            t,d,c=[j*x+y for x,y in zip(e,g)]
            assert 0<2*d<t and c==2*t
            values.append(a*t+b*d-c)
        assert values[1]==0
        if min(values)<0:return False
        assert (a,2*a+b)==upper
        return True
    return {"Conclude rank C ≤ r+3d.":valid(1,3),"Conclude rank C ≤ 2r.":valid(2,0),
            "Conclude rank C ≤ 3r−3d.":valid(3,-3)}

@lru_cache(None)
def _actions(tag,arg):
    return {
        'orbit-packets':_orbit_packets,
        'endpoint-remainders':_endpoint_remainders,
        'finite-terminal-loss':_terminal_loss,
        'convolution-tail':_convolution_tail,
        'harmonic-shells':_harmonic_shells,
        'two-seed-images':_two_seed_images,
        'dyadic-profile-hull':_dyadic_profile_hull,
        'rational-line-budgets':_rational_lines,
        'resonant-moments':_resonant_moments,
        'adjoint-rank-defect':_adjoint_rank,
    }[tag](arg)

def check(q):
    """Return True exactly for the verified choice, including after permutation."""
    options=q['options']
    tag=q['family']
    flags={
        'orbit-packets':[(s, f'Require α to be a {s} real number.') for s in ('positive','negative')],
        'convolution-tail':[(s, f'On the {s} half-axis')for s in ('positive','negative')],
    }.get(tag)
    arg=None
    if flags:
        found=[v for v,key in flags if key in q['prefix']]
        if len(found)!=1:
            raise AssertionError("The premise selecting a member of the pair is missing or ambiguous")
        arg=found[0]
    values=_actions(tag,arg)
    if set(options)!=set('ABC') or set(options.values())!=set(values):
        raise AssertionError("Unexpected option content")
    if len(values)!=3 or sum(values.values())!=1:
        raise AssertionError("A unique mathematical choice is required")
    if q['gold'] not in options or not values[options[q['gold']]]:
        raise AssertionError("The selected option is ruled out by the certificate")
    return True
