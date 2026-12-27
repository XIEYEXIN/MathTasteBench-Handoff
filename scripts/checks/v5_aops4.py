"""Constructive and negative checks for fourth-wave joint feasibility cards."""
from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction as F
from itertools import product, permutations, combinations
import re



@lru_cache(None)
def isogonal(shape):
    sides=[(5,6,7),(6,7,8)][shape]
    out={}
    for i,u in enumerate(((20,31,40),(34,35,22))):
        key='Realize ('+','.join(map(str,u))+')/91.'
        assert sum(u)==91
        if shape==i:
            m=[(1,12,8),(3,7,11)][i]
            x=[F(r,sum(m)) for r in m]
            w=[a*a/p for a,p in zip(sides,x)]
            y=[r/sum(w) for r in w]
            assert all(273%p.denominator==0 for p in x+y)
            for j in range(3):
                a,b,c=sides[j],sides[j-2],sides[j-1]
                # Square the distance independently by the cosine law.
                def dist(v):
                    r,s=v[j-2],v[j-1]
                    return r*r*c*c+s*s*b*b+r*s*(b*b+c*c-a*a)
                assert dist(x)*dist(y)==F(b*c*u[j],91)**2
            out[key]=True
        else:
            def h(t):
                r=[F(91-j,91)**2-a*a*t for a,j in zip(sides,u)]
                return 2*sum(v*v for v in r)-sum(r)**2
            c=h(0); b=(h(1)-h(-1))/2; a=h(1)-b-c
            # A rational square with denominator prime to 29 stays square mod 29.
            d=b*b-4*a*c
            assert d>0 and a<0 and c<0 and b>0
            assert d.denominator%29 and d.numerator*pow(d.denominator,-1,29)%29 not in {
                x*x%29 for x in range(29)}
            u0=min(F(91-j,91)**2/y**2 for j,y in zip(u,sides))
            assert h(u0)>0
            out[key]=False
    return out



@lru_cache(None)
def rows():
    def powers(n,p):
        x=0
        while n:
            n//=p
            x+=n
        return x
    def digits(n,p):
        s=0
        while n:
            n,r=divmod(n,p)
            s+=r
        return s
    pr=[p for p in range(2,223)if all(p%q for q in range(2,p))]
    z=[]
    for n in range(70,223):
        x=min(powers(n*n,p)//powers(n,p)-n for p in pr if p<=n)
        y=min((n*n-digits(n*n,p))//(n-digits(n,p))-n for p in pr if p<=n)
        assert x==y
        z.append(x)
    return {j:tuple(n for n,d in enumerate(z,70) if d>=j)for j in [3,4]}


@lru_cache(None)
def factorial(position):
    out={}
    for j,d in enumerate((7,19)):
        checks=[[n+i*d in rows()[3+(i==position)] for i in range(4)]for n in range(70,166)]
        yes=[n for n,z in enumerate(checks,70) if all(z)]
        assert yes==[[[78],[]],[[],[165]]][position][j]
        partial=[sum(all(z[:i]+z[i+1:])for z in checks)for i in range(4)]
        assert partial==[[[5,1,2,1],[6,1,1,1]],[[1,3,2,2],[2,6,2,2]]][position][j]
        assert all(any(all(z[:i]+z[i+1:]) for z in checks[1:]) for i in range(4))
        out['Take spacing '+str(d)+'.']=bool(yes)
    return out



@lru_cache(None)
def hexagon(closer):
    # In homogeneous coordinates (1,t,t^2), division by 1+t^2
    # gives the physical points in the affine chart X+Z=1.
    def values(x,y,z):
        assert x>0 and 0<y<1<z
        def chord(t,u,P,Q):
            def line(p):
                return t*u*p[0]-(t+u)*p[1]+p[2]
            return -line(P)/line(Q)
        A,C,B=(0,0,1),(1,0,0),(F(1,2),)*3
        return (chord(-x,z,C,A)/chord(-x,y,C,A),
                chord(-x,y,B,C)/chord(y,z,B,C),
                chord(-x,z,B,A)/chord(y,z,B,A))
    out={}
    R=4
    for S,T in [(3,6),(6,3)]:
        roots=[F(5,4),F(2)] if S==3 else [F(1,2),F(4,5)]
        def reject(x):
            return S*x*T-R*(T-1-x)*((S-1)*x-1)
        assert all(reject(x)==0 for x in roots)
        assert reject(0)!=0
        valid=[]
        for x in roots:
            y=1-(1+x)/T
            z=R*y
            assert values(x,y,z)==(R,S,T)
            if (x>1)==(closer=='A'):
                valid.append((x,y,z))
        x=F(11 if closer=='A' else 9,10)
        y=1-(1+x)/T
        z=S*x/((S-1)*x-1)
        assert values(x,z/R,z)[:2]==(R,S)
        assert values(x,y,R*y)[::2]==(R,T)
        assert values(x,y,z)[1:]==(S,T)
        assert all(a*b!=1 for a,b in [(y,z),(z/R,z),(y,R*y)])
        assert not valid or any(a*b!=1 for _,a,b in valid)
        out[f'Prescribe (4,{S},{T}).']=bool(valid)
    return out



@lru_cache(None)
def circle(mode):
    nums=(-5,1,2,3,7,10,12,13)
    ok=set()
    for a,b,c in combinations(nums,3):
        x,y,z=F(a+b,a-b),F(b+c,b-c),F(c+a,c-a)
        s=x+y+z
        p=x*y*z
        v=(abs(p-7*s)<=66,abs(7*p-s)<=99)
        assert (x*x+7)*(y*y+7)*(z*z+7)==448+(p-7*s)**2
        assert (7*x*x+1)*(7*y*y+1)*(7*z*z+1)==64+7*(7*p-s)**2
        if v[mode]:ok.update(permutations((a,b,c)))
    surviving=[]
    for w in permutations(nums[1:]):
        if w[0]>w[-1]:continue
        seq=(-5,)+w+(-5,w[0])
        if all(seq[i:i+3]in ok for i in range(8)):
            surviving.append(seq[:8])
    filtered=[t for t in surviving if abs(t.index(3)-t.index(7)) in (2,6)]
    assert (len(surviving),len(filtered))==[(60,14),(26,2)][mode]
    assert (-5,10,1,3,12+mode,7,2,13-mode)in filtered
    assert [sum(z[4]==n for z in surviving)for n in (12,13)]==[[20,6],[6,12]][mode]
    assert [sum(z[4]==n for z in filtered)for n in (12,13)]==[[4,0],[0,2]][mode]
    return {f'Put {n} opposite −5.':any(z[4]==n for z in filtered) for n in (12,13)}


def actions(q):
    f,s = q['family'],q['prefix']
    if f=='isogonal-grid':
        return isogonal(['5:6:7','6:7:8'].index(re.search(r'given ratio is ([0-9:]+)\.',s)[1]))
    if f=='factorial-progression':
        return factorial(['first','second'].index(re.search(r'strong term is the (\w+) one\.',s)[1]))
    if f=='hexagon-records':
        return hexagon(re.search(r'B′ must be closer to ([AC])\.',s)[1])
    if f=='cycle-equality':
        return circle(['first','second'].index(re.search(r'Use only the (\w+) loss',s)[1]))
    raise AssertionError(q['id'])


def check(q):
    d=actions(q)
    assert set(d)==set(q['options'].values()) and sum(d.values())==1
    return d[q['options'][q['gold']]]
