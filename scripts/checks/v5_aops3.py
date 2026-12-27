"""AoPS rework. Finite witnesses support the analytic claims on each card."""
from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction as F
from itertools import product, permutations, combinations
import re


def distribution(v):
    out = Counter({0:1})
    for j in v:
        step = Counter()
        for x,n in out.items():
            step[x-j] += n
            step[x+j] += n
        out = step
    return out


@lru_cache(None)
def reserve_signs():
    options = [(1,2,6,7,10,13,14,15),(1,2,5,8,11,12,14,15)]
    ok = []
    for c in options:
        assert sum(c)==68 and sum(t*t for t in c)==780
        free = distribution(sorted(set(range(1,16))-set(c)))
        reserve = distribution(c)
        assert max(free)==52 and reserve[52]==2 and all(reserve[t] for t in free)
        ok.append(sorted({abs(t) for t in free if reserve[t]<2}))
    assert ok==[[44,46],[]]
    return {'Reserve '+','.join(map(str,v))+'.':not wrong for v,wrong in zip(options,ok)}


@lru_cache(None)
def sign_policy(last):
    assert last in ('6,7','10')
    blocks = ((2,3),(8,12))+(((6,7),(10,)) if last=='10' else ((10,),(6,7)))
    c = (1,4,5,9,11,13,14,15)
    assert sorted(c+sum(blocks,()))==list(range(1,16))
    draws = [set(distribution(v)) for v in blocks]

    @lru_cache(None)
    def good(i,remaining):
        if i==3:
            attainable = set(distribution(remaining))
            return set.intersection(*({x-v for x in attainable} for v in draws[i]))
        return set.union(*(pre(i,remaining,k) for k in remaining))

    @lru_cache(None)
    def pre(i,remaining,k):
        future = good(i+1,tuple(x for x in remaining if x!=k))
        revise = {z+t for z in future for t in (-k,k)}
        return set.intersection(*({x-v for x in revise} for v in draws[i]))

    legal = [k for k in c if 0 in pre(0,c,k)]
    assert legal==([5] if last=='10' else [4])
    for k in (4,5):
        rest = tuple(x for x in c if x!=k)
        # If all remaining signs were disclosed before further commitments, both would work.
        assert all(any(all(x+t+y in distribution(rest) for y in distribution((6,7,8,10,12)))
                       for t in (-k,k)) for x in draws[0])
        b = {x: [(t,j) for t in (-k,k) for j in rest if x+t in pre(1,rest,j)] for x in (1,5)}
        assert bool(b[1])==(k in legal) and b[5]
        if k in legal:
            assert b[1]==([(5,14)] if k==5 else [(-4,14),(4,14)])
    for order in permutations(c,3):
        pool = set(distribution(set(c)-set(order)))
        for i in (3,2,1,0):
            prev = pool if i==3 else {x+t for x in pool for t in [-order[i],order[i]]}
            pool = set.intersection(*({x-y for x in prev} for y in draws[i]))
        assert 0 not in pool
    return {f'Name {k} first.':k in legal for k in (4,5)}


@lru_cache(None)
def sweep(t):
    first = ['18 24 37 56','15 27 34 68']
    second = ['13 27 45 68','18 25 36 47']
    third = ['13 27 48 56','15 26 37 48','13 26 45 78','14 27 35 68']
    last = ['12 34 56 78', '13 28 45 67', '12 37 46 58']
    assert t in (1,2)
    def update(rows,match):
        assert sorted(match.replace(' ',''))==list('12345678')
        nxt = [None]*8
        for x in match.split():
            i,j = int(x[0])-1,int(x[1])-1
            nxt[i] = nxt[j] = tuple(a+b for a,b in zip(rows[i],rows[j]))
        return nxt
    initial = [tuple(int(i==j) for j in range(8)) for i in range(8)]
    ok = {}
    for a,p in enumerate(first):
        good = []
        for b,q in enumerate(second):
            possibilities = [set() for _ in last]
            for c,r in enumerate(third):
                rows = initial
                for m in (p,q,r):
                    rows = update(rows,m)
                assert rows!=[(1,)*8]*8
                for k,s in enumerate(last):
                    if update(rows,s)==[(2,)*8]*8:
                        possibilities[k].add(c+1)
            assert possibilities==[[[{2},{4},set()],[set(),{4},{1}]],
                                   [[{2},set(),{3}],[set(),{4},{1}]]][a][b]
            if possibilities[0] and possibilities[t]:
                assert not possibilities[0] & possibilities[t]
                good.append(b)
        ok['Begin with '+p+'.'] = bool(good)
    return ok


@lru_cache(None)
def geometric_mixture(sign):
    assert sign in (-1,1)
    p=[(-4,2),(2,-4),(2,2),(0,0),(0,0)]
    options=[((-1,0),(-1,1),(0,-1),(0,1),(2,-1)),((-1,-1),(0,-1),(0,1),(0,2),(1,-1))]
    def subsums(v,n):
        return {tuple(map(sum,zip(*s))) for s in combinations(v,n)}
    def in_triangle(a,b,c,x):
        def cross(p,q,r):
            return (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
        s=[cross(u,v,x)for u,v in ((a,b),(b,c),(c,a))]
        return cross(a,b,c)!=0 and (max(s)<=0 or min(s)>=0)
    result={}
    for opt in options:
        q=[(x,sign*y)for x,y in opt]
        assert subsums(q,5)=={(0,0)}
        for n in (1,2):
            hull=list(combinations(subsums(p,n),3))
            assert all(any(in_triangle(*t,x)for t in hull)for x in subsums(q,n))
        def g(x,y):
            return max(x,y,-x-y)
        weights=[]
        for x,y in q:
            r=g(x,y)
            weights.append([2*(r-x),2*(r-y),2*(r+x+y),6-3*r,6-3*r])
        assert all(min(w)>=0 and sum(w)==12 for w in weights)
        assert [[sum(a*b for a,b in zip(w,k))for k in zip(*p)]for w in weights]==[
            [12*x,12*y]for x,y in q]
        ok=all(sum(w)==12 for w in zip(*weights))
        assert sum(g(*v)for v in q)==(6 if ok else 7)
        result['Produce '+' '.join(f'({x},{y})'for x,y in opt)+'.']=ok
    return result


@lru_cache(None)
def engel():
    def blend(p,q,k):
        z=F(q,p)
        a=F(p*p,2*q)+F(q*q,2*p)
        b=F((p*p-q)**2,p*p*q-2*q*q+p)
        g=1-F(3,(p-1)**2)
        return (2*g*a+z**k*b)/(2*g+z**k)
    # Check the factorization before division by 2g+z². After clearing zD(p−1)²
    # it is polynomial of degree at most 7 separately in p and z.
    for p,z in product(range(25,34),range(1,10)):
        D=p*p*z-2*p*z*z+1
        q=p*z
        g=1-F(3,(p-1)**2)
        K=(z-1)*p*p+2*p*(2*z+1)+z+2
        a=(blend(p,q,2)-p)*(2*g+z*z)
        b=F((q-p)*(z-1),z*(p-1)**2*D)*((p*p-2*p-2)*D+z*z*K)
        assert a==b
    # On p>=3 and p>=3z the two terms of the bracket need only be compared
    # for z<1. D>=zp²/3 and p²−2p−2>=1. Then 1/3>z(1−z).
    assert F(1,3)>F(1,4)
    p,q=F(55,9),F(29,3)
    assert blend(p,q,3)<p<blend(p,q,2)
    p,q=F(17,4),F(5)
    assert min(blend(p,q,k)for k in (2,3))>p
    return {f'Use the weights 2g and z^{k} on A and B, respectively.':k==2 for k in (2,3)}


@lru_cache(None)
def face_test(t):
    from math import comb
    assert t in (1,-1)
    out={}
    for c in [(4,-6,2,5,-6,2,-1),(4,-1,-7,4,1,2,-3)]:
        g=[x+t*y for x,y in zip(c,(0,1,-1,-2,2,0,0))]
        assert sum(g)==0 and sum(i*(i-1)*x for i,x in enumerate(g,1))==-42+12*t
        v=[sum(x*F(10**k*comb(r,k),r**k*comb(10,k)) for k,x in enumerate(g,1))
           for r in range(1,11)]
        assert v[0]==4 and v[-1]==0 and v[1]>0 and v[-2]>0
        bad=[(r,x)for r,x in enumerate(v,1)if x<0]
        assert bad in ([],[(5,F(-4,21))] if t==1 else [(3,F(-7,27))])
        out['Use c=('+','.join(map(str,c))+').']=not bad
    return out



@lru_cache(None)
def reflected(frame):
    # Exact symbolic polynomials in a,b,c,p,conj(p); a simple sparse ring.
    from collections import Counter
    class P(dict):
        def __add__(x,y):
            if type(y)==int:y=P({'':y})
            t=Counter(x)
            t.update(y)
            return P({k:v for k,v in t.items() if v})
        __radd__=__add__
        def __neg__(x):return P({k:-v for k,v in x.items()})
        def __sub__(x,y):return x+-y
        def __rsub__(x,y):return -x+y
        def __mul__(x,y):
            if type(y)==int:y=P({'':y})
            t=Counter()
            for i,v in x.items():
                for j,w in y.items():
                    t[''.join(sorted(i+j))]+=v*w
            return P({k:v for k,v in t.items() if v})
        __rmul__=__mul__
    a,b,c,p,r=(P({z:1}) for z in 'abcpr')
    h=a+b+c
    d=a*b*c
    e=a*b+a*c+b*c
    m=p*p-h*p+e-d*r
    mb=d*r*r-e*r+h-p
    u,v=1-c*r,c-p
    x,y=b*u+v,a*u+v
    assert x*y-c*(1-p*r)*v==u*m
    assert b*(1-a*r)*x-a*(1-b*r)*y==(b-a)*mb
    reflected_p=h-p
    assert reflected_p*reflected_p-h*reflected_p+e-(e-d*r)==p*p-p*h+d*r
    # a=1,b=i,c=-1, k=(2+3i)/10. The two complex numerators times 100.
    assert (-45)*(-28)!=12*(-5)
    return {'Use M=k²−hk+d '+s+' as the normal form.':i==frame
            for i,s in enumerate(['conj(h−k)','conj(k)'])}



@lru_cache(None)
def divisor_requests(t):
    X,Y,Z=('345','356'),('456','235','236'),('346','123','135','234','136')
    # Every row uses a distinct fresh prime and the primes on its predecessor
    # closure. Inclusion of prime supports therefore detects every divisor.
    def counts(x,y,z):
        d=[frozenset([i])for i in range(1,7)]
        for i,indices in enumerate([x,y,z,(4,7,9),(3,8,9),(5,7,8,9)],7):
            d.append(frozenset([i]).union(*(d[int(j)-1]for j in indices)))
        for now,row in enumerate(d,1):
            assert {j for j,s in enumerate(d,1)if s<=row}==row
        return tuple(len(s)-1 for s in d[-3:])
    rows={}
    for target in ((6,6,8),(6,7,8),(7,7,8)):
        rows[target]=[[ ''.join(str(j+1)for j,z in enumerate(Z)if counts(x,y,z)==target)
            for y in Y] for x in X]
    assert list(rows.values())==[
        [['','3','14'],['','','1']],
        [['34','1',''],['','1','']],
        [['5','',''],['345','5','3']]]
    assert t in (6,7)
    return {f'Choose {x} for term 7.':any(u and v for u,v in
            zip(rows[(6,6,8)][i],rows[(t,7,8)][i])) for i,x in enumerate(X)}



@lru_cache(None)
def loop(base):
    def multiply(n,m):
        a,b,c,d=n
        w,x,y,z=m
        return a*w+b*y,a*x+b*z,c*w+d*y,c*x+d*z
    def adj(m):
        a,b,c,d=m
        return d,-b,-c,a
    def step(u,v,b):
        return multiply(adj((v,-1,1,v)),(u,-1,1,u)) if b=='B' else (1,0,0,1)
    # Coefficients have degree <= 4 in each input. A 6 by 6 grid is unisolvent.
    for u,v in product(range(1,7),range(7,13)):
        mat=multiply(step(v,u,'A'if base=='B'else 'B'),
                     multiply((-1,-2*v,0,1),multiply(step(u,v,base),(-1,-2*u,0,1))))
        a,b,c,d=mat
        h=u+(v if base=='B' else -v)
        assert c==u-v and d-a==2*c*h and -b==c*(h*h-u*u-v*v-1)
        assert a*d-b*c==(1+u*u)*(1+v*v)
    return {'Use z=(w+h−R)/(w+h+R) with h=u'+s+'v.':base==t
            for s,t in [('+','B'),('−','A')]}



@lru_cache(None)
def arcs(t):
    assert t in (9,10)
    out={}
    for i,x in enumerate([(1,2,5,3,4),(1,2,3,5,4)]):
        A=[sum(x[:j]) for j in range(5)]
        direct=Counter(sum((x+x)[j:j+k])for j in range(5)for k in range(1,5))
        scores=Counter()
        for p in combinations(range(1,t),3):
            B=(0,)+p+(t,)
            vals=Counter((a-b)%15 for a in A for b in B)
            s=sum(v*(v-1)//2 for v in vals.values())
            assert s==sum(direct[b-a]for a,b in combinations(B,2))
            scores[s]+=1
        assert (min(scores),scores[10],sum(scores.values()))=={
            9:[(11,0,56),(10,2,56)],10:[(10,2,84),(12,0,84)]}[t][i]
        y=(1,3,2,4) if t==10 else (1,1,6,1)
        assert (sum(direct[sum(y[j:k])]for j,k in combinations(range(5),2))==10)==bool(scores[10])
        out['Place X in the order '+','.join(map(str,x))+'.']=bool(scores[10])
    return out


def actions(q):
    f,s = q['family'],q['prefix']
    if f=='adaptive-signs':
        return sign_policy(re.search(r'last free block is \{([0-9,]+)\}',s)[1])
    if f=='reserve-multiplicity':
        return reserve_signs()
    if f=='exact-averaging':
        return sweep({'13 28 45 67':1,'12 37 46 58':2}[
            re.search(r'alternative last matching is ([0-9 ]+)\.',s)[1]])
    if f=='cyclic-geometric-mixture':
        return geometric_mixture({'+1':1,'−1':-1}[re.search(r'orientation parameter is ([+−]1)\.',s)[1]])
    if f=='engel-mixing':
        return engel()
    if f=='symmetric-face':
        return face_test({'+1':1,'−1':-1}[re.search(r'correction multiplier is ([+−]1)\.',s)[1]])
    if f=='reflected-phase':
        return reflected(int('K is the image of P' in s))
    if f=='divisibility-requests':
        return divisor_requests(int(re.search(r'alternative request is \(([67]),7,8\)',s)[1]))
    if f=='chord-loop':
        return loop(re.search(r'first transfer is through ([AB])\.',s)[1])
    if f=='arc-construction':
        return arcs(int(re.search(r'sum of Y is ([0-9]+)\.',s)[1]))
    raise AssertionError(q['id'])


def check(q):
    d=actions(q)
    assert set(d)==set(q['options'].values()) and sum(d.values())==1
    return d[q['options'][q['gold']]]
