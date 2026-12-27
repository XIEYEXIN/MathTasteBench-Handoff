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


_rules = {}


def _plus(a,b,c=1):
    return tuple((a[i]if i<len(a)else 0)+c*(b[i]if i<len(b)else 0)for i in range(max(len(a),len(b))))


def _times(a,b):
    return tuple(sum(x*b[k-i]for i,x in enumerate(a) if 0<=k-i<len(b))for k in range(len(a)+len(b)-1))


def _det(M):
    return sum((-1)**sum(i>j for i,j in combinations(s,2))*M[0][s[0]]*M[1][s[1]]*M[2][s[2]]
               for s in permutations(range(3)))


@lru_cache(None)
def _spectral():
    def pair(a,b,c):
        M=((0,b,0),(b,a,c),(0,c,-a))
        def mul(v):
            return tuple(sum(x*y for x,y in zip(row,v))for row in M)
        seq=[(1,0,0)]
        for _ in range(4):
            seq.append(mul(seq[-1]))
        assert _det(seq[:3])==b*b*c!=0
        moments=tuple(v[0]for v in seq)
        assert moments[:2]==(1,0)
        f=(-a*b*b,-(a*a+b*b+c*c),0,1)
        h=(-a*a-c*c,0,1)
        for t in (0,1,2,3):
            U=tuple(tuple((t if i==j else 0)-x for j,x in enumerate(r))for i,r in enumerate(M))
            assert _det(U)==sum(x*t**i for i,x in enumerate(f))
            assert U[1][1]*U[2][2]-U[1][2]*U[2][1]==h[0]+t*t
        return f,h,moments
    invalid=set()
    for r,X,Y,scalar,p,prime,linear in [
        (3,(-4,1,1),(-1,2,5),3,(-12,-14,0,1),7,(0,4,3)),
        (4,(-8,1,5),(0,3,1),8,(-1,-100,1,1),2,(-1,10,11)),
    ]:
        f,h,m=pair(*X)
        g,k,n=pair(*Y)
        assert m[r]==n[r]and f!=g and m[2]!=n[2]
        cross=_plus(_times(f,k),_times(g,h),-1)
        assert cross==tuple(x*scalar for x in p)+(0,0)
        # A cubic over the indicated prime field is irreducible iff rootless.
        assert all(sum(x*j**i for i,x in enumerate(p))%prime for j in range(prime))
        # The common coefficient is (a+b*z)/c with b nonzero, of degree 3.
        # Verify both perturbed characteristic polynomials modulo p(x).
        a,b,c=linear
        assert b and c
        for num,den in ((f,h),(g,k)):
            assert _plus(tuple(c*x for x in num),_times((a,b),den),-1)==tuple((c-b)*x for x in p)
        invalid.add(r)
    # If moments 0 through m coincide, the product of the two degree-three
    # denominators times the resolvent difference has degree <= 6-(m+2).
    out={}
    for r,name in ((2,"two"),(3,"three"),(4,"four")):
        known={0,1,r}
        first=next(j for j in range(5)if j not in known)
        sufficient=6-(first+1)<3
        assert sufficient==(r not in invalid)
        out[f"The moments of order {name} agree."]=sufficient
    return out


def _spectral_test(prefix):
    assert "unit vectors" in prefix and "first moments are both zero" in prefix and "degree" in prefix
    return _spectral()


_rules["cyclic-coupling"]=_spectral_test


def _circuits(n):
    for d in range(2,n+1):
        for rows in permutations(range(n),d):
            if rows[0]!=min(rows):
                continue
            for cols in permutations(range(n),d):
                z=[[0]*n for _ in range(n)]
                for i,r in enumerate(rows):
                    z[r][cols[i]]=1
                    z[r][cols[i-1]]=-1
                yield tuple(tuple(r)for r in z),2*d


def _dot(x,y):
    return sum(a*b for a,b in zip(x,y))


@lru_cache(None)
def _perturb():
    p=y=(2,1,3,2)
    A=[[-20,-12,-18,53],[0,0,0,320],[0,0,0,960],[0,0,0,640]]
    gaps=[Fraction(_dot(row,p),64*pi)for row,pi in zip(A,p)]
    eta=tuple(-Fraction(_dot(col,y),64)for col in zip(*A))[:3]
    assert gaps==[0,10,10,10]
    assert eta==(Fraction(5,8),Fraction(3,8),Fraction(9,16))
    def gain(z,k,j):
        return sum(row[j]*a for row,a in zip(z,y))-Fraction(y[j],p[k])*_dot(z[k],p)
    circuits=list(_circuits(4))
    assert len(set(circuits))==len(circuits)==72+192+144
    # Check shortening by equal unnormalized signed row/column traces.
    # The proof extends to every n by retaining at most the two other
    # row ends and the two other column ends. The two ends of matching
    # incident sign accept the same opposite sign on the closing edge.
    def possibly_covers(d,hit):
        for k in range(4):
            def support(z):
                return (z[k],tuple(r[0] for r in z))
            eligible={(support(z),size)for z,size in circuits
                      if size==4 or (size==d and bool(z[k][0])==hit)}
            if not all(not any(z[k])and not any(r[0] for r in z)
                       or any((support(z),s)in eligible for s in (4,d)if s<=size)
                       for z,size in circuits):
                return False
        return True
    classes=[(6,True),(6,False),(8,False)]
    result={}
    for d,hit in classes:
        permitted=possibly_covers(d,hit)
        harmful=False
        for k in range(4):
            for z,b in circuits:
                bad=gain(z,k,0)>=b*(eta[0]+y[0]*gaps[k])
                if bad:
                    assert k==0 and b==6 and z[0][0]==0
                    if b==4 or (b==d and bool(z[k][0])==hit):
                        harmful=True
        assert permitted==harmful
        length="six" if d==6 else "eight"
        word="use" if hit else "avoid"
        result[f"For each k test all normalized circuits on {length} entries that {word} position (k,j)."]=permitted
    example=((0,1,-1,0),(-1,0,1,0),(1,-1,0,0),(0,0,0,0))
    assert (example,6) in circuits and gain(example,0,0)/6==Fraction(2,3)>eta[0]
    gains=[tuple(gain(z,0,j)/b for j in range(3))for z,b in circuits]
    assert all(max(t[j]for t in gains)>eta[j]for j in range(3))
    for i,j in combinations(range(3),2):
        assert max(t[i]+t[j]for t in gains)>=eta[i]+eta[j]
        assert not any(t[i]>=eta[i]and t[j]>=eta[j]for t in gains)
    # A single feasible convex mixture beats columns two and three.
    z=[[Fraction(m,20)for m in row]for row in ((0,5,-5,0),(0,-4,4,0),(0,-1,1,0),(0,0,0,0))]
    assert not any(map(sum,z))and not any(map(sum,zip(*z)))
    assert sum(abs(m)for row in z for m in row)==1
    t=[gain(z,0,j)for j in range(3)]
    assert t==[Fraction(1,2),Fraction(2,5),Fraction(3,5)]
    passed={f"Use columns {i+1} and {j+1}.":t[i]>=eta[i]and t[j]>=eta[j] for i,j in combinations(range(3),2)}
    # Multipliers for each other pair give a strict separating hyperplane.
    for q,r,s,L in (
        ((2,1,0,0),(-12,-3,0,-1),(9,8,0,0),3),
        ((4,0,1,0),(-23,-4,0,0),(18,6,0,0),6)):
        # Potentials and coefficients are doubled to retain integer arithmetic.
        adjusted=[2*y[i]*q[j]-(p[j]*_dot(q,y) if i==0 else 0)-r[i]-s[j]
                  for i,j in product(range(4),repeat=2)]
        assert max(map(abs,adjusted))==L<2*_dot(q,eta)
        assert max(2*_dot(q,h)for h in gains)==L
    return result,passed


def _perturb_test(prefix):
    assert "Every row sum and every column sum of X is zero" in prefix
    assert "L_k" in prefix
    return _perturb()[0]


def _joint_test(prefix):
    assert "Every row sum and every column sum of X is zero" in prefix
    assert "G_j" in prefix and "9/16" in prefix
    return _perturb()[1]


_rules.update({"perturbation-support":_perturb_test,"perturbation-joint":_joint_test})


def _trace_examples():
    # Use index +i for e_i and -i for f_i. Every subspace below is a
    # coordinate span, so all calculations are exact set operations.
    ambient=set(range(1,9))|set(range(-8,0))
    def perp(U):
        return ambient-{-i for i in U}
    def rad(U):
        return U&perp(U)
    def rank(U):
        return len(U)-len(rad(U))
    Y={1,2,-1,-2,3,4}
    for X,L,radical in [
        ({3,5,6,7},{6,7},{3,5,6,7}),
        ({3,5,6,7},{6,7},{3,4,5,6}),
        ({3,4,5,6},{5,6},{3,4,5,7}),
    ]:
        T=radical|{8,-8}
        W=X|Y
        assert X<=perp(W) and T<=perp(W)
        assert len(L)==2 and L<=X
        assert len(T)==len(Y)==8-len(L)
        assert rank(T)==rank(Y)-2
        kernel=X-L
        assert X&Y<=kernel and rad(W)==rad(perp(W))==X|rad(Y)
        tests=[bool(rad(Y)-(X|rad(T))),bool(X-(rad(Y)|rad(T))),bool(rad(T)-(X|rad(Y)))]
        if tests[-1]:
            a=next(iter(rad(T)-(X|rad(Y))))
            assert -a in perp(W) and rank(T|{-a})==rank(T)+2
            assert len(W)==8
        yield tests,kernel==X&Y


@lru_cache(None)
def _trace():
    # General proof: rad(T) not contained in rad(W-perp) grants a
    # nonzero new pairing. Left and right row/column elimination adds
    # exactly two dimensions to the alternating rank. The common radical
    # cancels in r(W-perp)-r(W)=2M-2 dim(W), giving dim(W)<=M.
    cases=list(_trace_examples())
    assert cases==[([True,False,False],False),([False,True,False],False),([False,True,True],True)]
    tests=[
        "Some vector in rad(Y) lies outside X + rad(T).",
        "Some vector in X lies outside rad(Y) + rad(T).",
        "Some vector in rad(T) lies outside X + rad(Y)."]
    return {t:all(not test[i] or conclusion for test,conclusion in cases) for i,t in enumerate(tests)}


def _trace_test(prefix):
    assert "surjective linear map Phi from X" in prefix and "r(T)=r(Y)-2" in prefix
    return _trace()


_rules["trace-rank-loss"]=_trace_test


@lru_cache(None)
def _transfer(horizon):
    vertices=tuple(range(9))
    missing=[tuple(map(int,s))for s in "02 06 07 13 15 23 25 35 36 45 46 48 58 68".split()]
    edges=set(combinations(vertices,2))-set(missing)
    def is_clique(S):
        return set(combinations(S,2))<=edges
    assert [t for t in combinations(vertices,4)if is_clique(t)]==[(1,2,4,7),(1,2,6,7),(1,2,7,8)]
    assert not any(is_clique(t)for t in combinations(vertices,5))
    assert max(sum(a*b for a,b in combinations(m,2))for m in product(range(14),repeat=4)if sum(m)==13)==63
    def value(w):
        return sum(w[i]*w[j]for i,j in edges)
    @lru_cache(None)
    def steps(w):
        # Compare the objective at both endpoints directly.
        result={}
        for a,b in missing:
            if min(w[a],w[b])==0:
                continue
            children=[]
            for x,y in ((a,b),(b,a)):
                u=list(w)
                u[x]+=u[y]
                u[y]=0
                children.append(tuple(u))
            best=max(map(value,children))
            assert value(w)<=best<=63
            result[str(a)+str(b)]=[z for z in children if value(z)==best]
        return result
    @lru_cache(None)
    def can(w,t,h):
        return value(w)>=h or (t>0 and any(all(can(z,t-1,h)for z in out)for out in steps(w).values()))
    def optimum(w,t):
        return next(h for h in range(63,value(w)-1,-1) if can(w,t,h))
    start=(1,3,1,1,1,1,2,1,2)
    assert value(start)==47 and sum(start)==13
    assert [sum(start[j]for j in vertices if tuple(sorted((i,j)))in edges)for i in vertices]==[8,8,9,5,7,4,6,11,7]
    first={}
    scores={}
    for action,word,sorted_second,third,fourth in [
        ("06","331111012",[51,51,52,52,54,54,54,55,56,56],
         [56,60,57,58,56,60,57,59,56,59],[56,63,62,62,56,63,63,62,60,62]),
        ("15","141110212",[51,52,53,54,54,55,55,55,56],
         [59,58,60,57,60,56,58,56,58],[59,62,60,59,60,59,60,60,60]),
        ("23","132011212",[51,51,51,51,53,54,54,55,56,56],
         [59,57,61,60,61,58,56,56,58,57],[59,57,61,60,61,62,61,61,62,61]),
    ]:
        w,=steps(start)[action]
        assert w==tuple(map(int,word))and value(w)==51
        first[action]=w
        following=steps(w)
        assert sorted(value(out[0])for out in following.values())==sorted_second
        for t,want in ((1,third),(2,fourth)):
            assert [min(optimum(z,t) for z in out)for out in following.values()]==want
        scores[f"Select pair {action}."]=optimum(w,horizon-1)
    assert sorted(optimum(z,2)for z in steps(first["23"])["06"])==[57,63]
    for route,want in [(("06","07","23","25"),63),(("23","07","25"),61)]:
        w=start
        for action in route:
            w,=steps(w)[action]
        assert value(w)==want
    assert max(scores.values())>max(optimum(w,horizon-2)for w in first.values())
    return {s:x==max(scores.values())for s,x in scores.items()}


def _transfer_test(prefix):
    assert "02 06 07 13 15 23 25 35 36 45 46 48 58 68" in prefix and "1 3 1 1 1 1 2 1 2" in prefix
    h=re.search(r"A limit of (three|four) transfers in total",prefix).group(1)
    return _transfer(3 if h=="three" else 4)


_rules["weighted-transfer"]=_transfer_test


@lru_cache(None)
def _incidence():
    # Exact finite tests, balanced by the initial value. Include short
    # supports and both signs. Beyond the support the tail formula vanishes.
    h=lambda n:Fraction(1,n+1)
    for n in range(36):
        assert Fraction(n+1,n+2)*h(n)==h(n+1)
        assert n+2-Fraction((n+1)**2,n+2)==2-h(n+1)
        for k in range(n+1,40):
            assert (n+2)*(k+1)*(h(k)**2-h(k+1)**2)<=2*h(k)
    for data in product((-1,0,1),repeat=5):
        D=[-sum(v*h(i+1)**2 for i,v in enumerate(data)),*data,0]
        assert sum(v*h(i)**2 for i,v in enumerate(D))==0
        c=[]
        for n,v in enumerate(D):
            last=c[-1]if c else 0
            c.append((last-v*h(n))*Fraction(n+2,n+1))
            assert c[n]==(n+2)*sum(D[k]*h(k)**2 for k in range(n+1,len(D)))
            assert sum(D[:n+1])==-Fraction((n+1)**2,n+2)*c[n]+sum((2-h(j+1))*c[j]for j in range(n))
        assert c[-1]==0
    # Asymptotic exponents from a triangular primitive in a block of
    # length R=2^m, with L leading terms of either sign. The primitive
    # returns to zero at block endpoints. Its squared sum is (2L^3+L)/3,
    # and denominators lie between R^2 and 4R^2. The balancing shift
    # D_0 is harmless in all three tests by the triangle inequality.
    for m in range(2,16):
        R=2**m
        for L in (R//2,2**(m//2)):
            assert 2*L<=R
            energy=L*L+2*sum(u*u for u in range(L))
            assert 3*energy==2*L**3+L
            if L==R//2:
                assert 48*energy>=4*R**3
            if L==2**(m//2):
                assert R<=2*L**2 and L**2<=R
    # For L of order R^alpha, the full-test block has order
    # R^(3 alpha-2), while the maximum gives R^(2 alpha-1).
    def results(a):
        return (2*a-1<0,3*a-2<0,True)
    assert results(1)==(False,False,True)
    assert results(Fraction(1,2))==(False,True,True)
    options=(
        "Require the sum over m>=0 of 2^(-m) times the maximum of S_n^2 on B_m to be finite.",
        "Require the sum over n>=0 of (n+1)^(-2) times S_n^2 to be finite.",
        "Require the sum over m>=0 of 2^(-m) times S_(2^m-1)^2 to be finite.")
    # The two Hardy estimates in the proof give both implications for
    # the full test. The examples refute the two proposed replacements.
    return {s:all(results(a)[i]==results(a)[1]for a in (1,Fraction(1,2))) for i,s in enumerate(options)}


def _incidence_test(prefix):
    assert "a_n=(n+1)/(n+2)" in prefix and "N" in prefix
    return _incidence()


_rules["primitive-quotient"]=_incidence_test


@lru_cache(None)
def _variations():
    # The ratio Var(T)/M_t^2 for the trial family is O(t^(b-1)).
    # At t=k^4 its exponent in k is 4(b-1). Summability is tested
    # against -1, including the failed endpoint b=1.
    def summable(b):
        return 4*(b-1)<-1
    assert summable(Fraction(1,2)) and not summable(Fraction(3,4))
    # Counterlaw with D_i=Z(a_i+sign_i). At two square indices the
    # full joint distribution and covariance can be checked rationally.
    for i,j in ((1,2),(2,5),(5,12)):
        a=Fraction(1,i)
        b=Fraction(1,j)
        outcomes=[(z*(a+x),z*(b+y))for z,x,y in product((0,2),(-1,1),(-1,1))]
        assert sum(x for x,y in outcomes)==8*a and sum(y for x,y in outcomes)==8*b
        assert sum((x-a)**2 for x,y in outcomes)==8*(2+a*a)
        assert sum((x-a)*(y-b)for x,y in outcomes)==8*a*b
        assert sum(x==y==0 for x,y in outcomes)>=4
        for r,s in product(range(-2,3),repeat=2):
            assert sum((r*(x-a)+s*(y-b))**2 for x,y in outcomes)==8*(2*(r*r+s*s)+(r*a+s*b)**2)
    # L<=1+t(1-z), Q>=max(1,t(1-z^2)/2), z=N^(-1/t) in [0,1].
    # Therefore L<=1+2Q<=3Q and L<=1+t, so R<=2+3(1+t).
    for t,z in product((2,3,13,100),[Fraction(i,8)for i in range(9)]):
        Q=max(1,t*(1-z*z)/2)
        L=1+t*(1-z)
        assert L*L<=3*(1+t)*Q
    # For signed sets the largest possible absolute sum of means on m
    # indices is attained on the first m with one sign, at most 2 sqrt m.
    # Hence R<=2+4 on that entire class for the same failing law.
    # For the power weights the same counterlaw has R=2+L^2/Q of
    # order t at N=ceil(exp(t^2)), since there L>=t/2 and Q<=t.
    # Its sharp growth exponents are thus 0 on signs, 1 on the other
    # two families. Check that either the subsequence proof applies
    # or the explicit law satisfies the proposed test and refutes it.
    result={}
    for action,exponent,power_weights in [
        ("Bound R(u(t,N)) by C sqrt(t) for every t at the single horizon N=ceil(exp(t^2)).",Fraction(1,2),True),
        ("Bound R(u) by C for every nonzero finite vector with all entries in {-1,0,1}.",0,False),
        ("Bound R(u(t,N)) by C t for every t at every finite horizon N.",1,True),
    ]:
        proven=power_weights and summable(exponent)
        refuted=exponent>=(1 if power_weights else 0)
        assert proven!=refuted
        result[action]=proven
    return result


def _variation_test(prefix):
    assert "a_r=1/sqrt(r)" in prefix and "1/2-1/t" in prefix
    return _variations()


_rules["variation-discrepancy"]=_variation_test


@lru_cache(None)
def _markings():
    from math import factorial
    b=[Fraction(1)]
    for j in range(1,5):
        b.append((b[-1]+(b[-2]if j>1 else 0))/j)
    weights=[factorial(j)*t*t for j,t in enumerate(b)]
    assert weights==[1,1,2,Fraction(8,3),Fraction(25,6)]
    def primitive(obs):
        vals=[]
        for i,value in enumerate(obs):
            vals.append(value-sum(weights[j]*vals[i-j]for j in range(1,i+1)))
        return vals
    xnorm=[2,4,8,Fraction(40,3),Fraction(65,3)]
    ynorm=[18,36,72,120,195]
    assert primitive(xnorm)==[2]*5 and primitive(ynorm)==[18]*5
    x=(1,1,0)
    y={0:(3,-3,0),2:(1,1,4),3:(4,-1,1),5:(4,1,1)}
    y.update({-d:tuple(-v for v in y[d])for d in (2,3,5)})
    # No primitive rational solution to u^2+2v^2=35 or 20.
    # Modulo five both numerators vanish, hence a denominator vanishes
    # modulo five as well because each constant has valuation exactly one.
    assert all((u*u+2*v*v)%5 for u,v in product(range(5),repeat=2)if u or v)
    valid={}
    for z in (5,6,8):
        obs=[0,3,z,9,18]
        assert all(a*b>v*v for a,b,v in zip(xnorm,ynorm,obs))
        D=primitive(obs)
        assert D==[0,3,z-3,6-z,10-z] and all(d*d<36 for d in D)
        fail=[]
        for i,d in enumerate(D):
            if d in y:
                assert _dot(x,x)==2 and _dot(x,y[d])==d and _dot(y[d],y[d])==18
            else:
                value=36-d*d
                assert value%5==0 and value%25!=0
                fail.append(i)
        valid[f"Set z={z}."]=not fail
        if not fail:
            for n in range(5):
                a=[x]*(n+1)
                q=[y[d]for d in D[:n+1]]
                def gram(u,v):
                    return sum(factorial(n-i)*b[n-i]**2*_dot(ui,vi)for i,(ui,vi)in enumerate(zip(u,v)))
                assert (gram(a,a),gram(q,q),gram(a,q))==(xnorm[n],ynorm[n],obs[n])
        else:
            assert fail==([3]if z==5 else [4])
    return valid


def _markings_test(prefix):
    assert "coordinates in the prescribed basis must be rational" in prefix and "40/3" in prefix
    return _markings()


_rules["pair-markings"]=_markings_test


@lru_cache(None)
def _height():
    # A positive discrepancy (# available labels at height d) - d gives
    # the open-ball certificate on finitely many derivative layers.
    # If the discrepancy is never positive, every kth smallest bound
    # is >= k. The increasing-label tree in the proof realizes that
    # entire profile. The discrepancy is 6-periodic exactly.
    slopes=(2,3,6)
    assert sum(6//q for q in slopes)==6 and all(6%q==0 for q in slopes)
    result={}
    def label(a,b):
        return f"{a}n-{b}" if b else f"{a}n"
    for offsets,counts in [
        ((0,2,1),(1,2,2,4,5,6)),
        ((1,1,2),(1,2,3,4,6,6)),
        ((0,0,5),(1,2,3,4,4,6))]:
        count=lambda d:sum((d+b)//q for q,b in zip(slopes,offsets))
        assert all(0<=b<q for q,b in zip(slopes,offsets))
        assert tuple(count(d)for d in range(1,7))==counts
        assert all(count(d+6)-count(d)==6 for d in range(6))
        sufficient=any(count(d)>d for d in range(1,7))
        profile=sorted(q*n-b for q,b in zip(slopes,offsets) for n in range(1,61))
        if sufficient:
            assert profile[:6]==[1,2,3,4,5,5]
        else:
            assert all(k<=v for k,v in enumerate(profile,1))
        forms=", ".join(label(a,b)for a,b in zip(slopes,offsets))
        result[f"Bound the heights at A_n, B_n, C_n respectively by {forms}."]=sufficient
    # Private intervals at relative offsets 2^-j have length 2^(-j-2).
    # Consecutive child intervals are disjoint and all fit. Labelling
    # child j by i+1+the power of 2 dividing j yields unboundedly late
    # children of every specified higher label.
    assert Fraction(1,2)+Fraction(1,8)<1
    for i in (1,5,10):
        for target in range(i+1,i+12):
            for d in (0,1,20,1000):
                j=(2*d+1)*(2**(target-i-1))
                assert i+(j&-j).bit_length()==target
    return result


def _height_test(prefix):
    assert "at most one label" in prefix and "U_m" in prefix
    return _height()


_rules["cofinite-height"]=_height_test


@lru_cache(None)
def _energy():
    # A rotation of columns preserves their total norm and the trace
    # and alternating area of the two pairings. The Fourier identity
    # sums the r+1,r terms only since 1+r-s=0 exactly when s=r+1.
    for m in range(2,17):
        assert [(s,r)for s,r in product(range(1,m+1),repeat=2)if 1+r-s==0]==[(r+1,r)for r in range(1,m)]
    c=((1,Fraction(4,5)),(Fraction(-4,5),Fraction(1,5)))
    def apply(A,x):
        return tuple(_dot(row,x)for row in A)
    def bilinear(x,A,y):
        return _dot(x,apply(A,y))
    def scalar(A,u,v):
        a=bilinear(u,A,u)+bilinear(v,A,v)
        b=bilinear(u,A,v)-bilinear(v,A,u)
        return (a*a+b*b)-(_dot(u,u)+_dot(v,v))**2
    assert scalar(c,(1,0),(0,1))==0
    assert scalar(c,(2,0),(0,1))>0
    # In dimension two the trace and the absolute alternating area
    # are the same in every orthonormal basis. H and K have norms 1,4/5.
    # A rational zero-sum witness, with no end-to-start contribution.
    block=((20,0),(14,-7),(0,-10),(-14,-7),(-20,0),(-14,7),(0,10),(14,7))
    assert not any(map(sum,zip(*block)))
    def Q(x):
        return sum(bilinear(u,c,v)for u,v in zip(x[1:],x))-sum(_dot(v,v)for v in x)
    assert Q(block*4)==-24 and Q(block*5)==68
    # For [[0,b],[0,0]], twice-product bounds every mixed sum by
    # b/2 times the total diagonal cost. Both initial norms are b/2.
    b=Fraction(3,2)
    assert b/2<1 and b*b>2
    return {
        "Check (*) for all real u,v with u^T H v=0, allowing their Euclidean lengths to differ.":scalar(c,(2,0),(0,1))>0 and Q(block*5)>0,
        "Check (*) for all real u,v with u^T v=0 and equal Euclidean lengths, and on all parallel pairs.":Q(block*5)<=0,
        "Check ||C u||^2+||C^T u||^2<=2||u||^2 for every real u, allowing arbitrary directions.":b*b<=2,
    }


def _energy_test(prefix):
    assert "m>=2 has no upper bound" in prefix and "C-C^T" in prefix
    return _energy()


_rules["energy-chain"]=_energy_test


def _rational_rank(rows):
    work=[list(map(Fraction,row))for row in rows]
    i=0
    for j in range(len(work[0])):
        k=next((k for k in range(i,len(work))if work[k][j]),None)
        if k is None:
            continue
        work[i],work[k]=work[k],work[i]
        for k in range(i+1,len(work)):
            scale=work[k][j]/work[i][j]
            work[k]=[a-scale*b for a,b in zip(work[k],work[i])]
        i+=1
    return i


@lru_cache(None)
def _poisson():
    def hess(u):
        i,j,k=u
        return i*(i-1),j*(j-1),k*(k-1),i*j,i*k,j*k
    def groups(w):
        out={}
        for u in product(range(10),repeat=3):
            if 2<=sum(u)<=9:
                out.setdefault(_dot(w,u),[]).append(u)
        return out
    # Direct linear algebra, independent of the interpolation proof.
    # Multiplying each derivative by its own two variables places all
    # entries belonging to one monomial at its original power of t.
    scores={}
    for w in ((4,5,13),(4,7,13),(5,7,13)):
        blocks=groups(w)
        assert sum(map(len,blocks.values()))==216
        assert max(map(len,blocks.values()))==5
        assert sum(len(v)==5 for v in blocks.values())==3
        for d in (2,3):
            weights=[_dot(w,u)for u in product(range(4),repeat=3)if sum(u)<=d]
            assert (len(set(weights))==len(weights))==(d==2 or w==(5,7,13))
        unrestricted=True
        for rows in blocks.values():
            H=[hess(u)for u in rows]
            unrestricted&=(_rational_rank(H)==len(H))
            # All three choices still work at the lower degree cut.
            low=[hess(u)for u in rows if sum(u)<=8]
            assert not low or _rational_rank(low)==len(low)
        if not unrestricted:
            a,b={ (4,5,13):((2,1,0),(0,0,1)),(4,7,13):((2,0,1),(0,3,0)) }[w]
            u=[tuple((3-j)*x+j*y for x,y in zip(a,b))for j in range(4)]
            assert len(set(u))==4 and len({_dot(w,t)for t in u})==1
            assert max(map(sum,u))==9
            assert all(_dot((1,-3,3,-1),row)==0 for row in zip(*map(hess,u)))
        scores[f"Use ({w[0]},{w[1]},13)."]=unrestricted
    return scores


def _poisson_test(prefix):
    assert "one fixed real polynomial of total degree at most nine" in prefix and "t^a" in prefix
    return _poisson()


_rules["poisson-hessian"]=_poisson_test
