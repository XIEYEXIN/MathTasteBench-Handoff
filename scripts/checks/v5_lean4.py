"""Mathematical certificates for the fourth Lean question draft.

Each action map is keyed by the actual option text. A positive result needs
a verified continuation, not just failure to locate a counterexample.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from functools import lru_cache
from fractions import Fraction as F
from math import factorial, comb, gcd

@lru_cache(None)
def _projection(v):
    # Diagonal blocks forced by AP+PA−2P=A²−A. The projection
    # identities require B=(3/10)U, U orthogonal. Either orientation
    # is available by reversing the last, unobserved row.
    for a in (F(9,5),F(1,5)):
        z=(a*a-a)/(2*a-2)
        assert z==a/2 and z-z*z==F(3,10)**2
    x=tuple(map(int,v))
    def valid(y):
        for use in combinations(range(3),2):
            u,w=(49-sum(r[i]**2 for i in use)for r in [x,y])
            assert u*w>=sum(x[i]*y[i]for i in use)**2 # fill two columns
        c=sum(a*b for a,b in zip(x,y))
        u,w=[49-sum(a*a for a in r)for r in [x,y]]
        assert (u,w)==(28,7) and u*w-c*c in (147,0)
        return c<0 and c*c==u*w
    return {'Use (3/70)·('+','.join(map(str,y)).replace('-','−')+').':valid(y)
        for y in [(4,1,-5),(1,-5,4),(-5,4,1)]}

@lru_cache(None)
def _latin(mark):
    base=tuple((i+j)%4 for i in range(4)for j in range(4))
    ls=[sum(rs,())for rs in product(permutations(range(4)),repeat=4)
        if all(len(set(col))==4 for col in zip(*rs)) and all(a!=b for a,b in zip(base,sum(rs,())))]
    cubes=[]
    for x,y in permutations(ls,2):
        if any(a==b for a,b in zip(x,y)):continue
        z=tuple(6-a-b-c for a,b,c in zip(base,x,y))
        assert z in ls
        cubes.append(x+y+z)
    assert (len(ls),len(cubes))==(29,84)
    def valid(t):
        matches=[]
        for v in cubes:
            observed=tuple((v[i]+j)%4 for j,i in enumerate((9,18,44),1))
            if v[0]==mark:matches.append(tuple(a==b for a,b in zip(observed,t)))
        assert all(any(all(u[i]for i in pair)for u in matches) for pair in combinations(range(3),2))
        return any(all(u) for u in matches)
    return {'Realize ('+','.join(map(str,t))+').':valid(t) for t in [(3,1,3),(1,3,1),(2,2,1)]}

@lru_cache(None)
def _cyclic(mark):
    def rep(i):return min(i,41-i)
    edges={tuple(sorted(set(map(rep,(a,b,a+b)))))for a in range(1,41)for b in range(a,41-a)}
    forbid={sum(1<<i for i in g)for g in edges}
    full=(1<<21)-2; legal=set(); sols=[]
    for row in combinations(range(1,21),5):
        mask=sum(1<<i for i in row)
        if not any(mask&t==t for t in forbid):legal.add(mask)
    groups=[[m for m in legal if m&22==bit]for bit in (2,4,16)]
    for a in groups[0]:
        for b in groups[1]:
            if a&b:continue
            for c in groups[2]:
                if (a|b)&c:continue
                d=full^(a|b|c)
                if d not in legal:continue
                def label(i):return next(j for j,m in enumerate((a,b,c,d))if m&(1<<i))
                sols.append((label(5),tuple(map(label,(8,14,15)))))
    assert len(sols)==132
    def valid(t):
        assert all(any(c==mark and all(t[j]==y[j]for j in pair)for c,y in sols)for pair in combinations(range(3),2))
        return (mark,t) in sols
    return {'Use ('+','.join(map(str,t))+').':valid(t) for t in [(1,3,2),(0,3,1),(1,3,0)]}

@lru_cache(None)
def _levels(_):
    # h=−H on the right. Every interior area is realized: on each
    # interval approximate the bang-bang slopes by continuous slopes
    # in (0,2) ending at 1. Use two nearby switching times giving
    # integrals straddling Δ, then take a convex combination. A second
    # combination adjusts total area. End slopes permit identity tails.
    def bounds(pts):
        lo=hi=0
        for (i,u),(j,v) in zip(pts,pts[1:]):
            assert 0<v-u<20*(j-i)
            lo+=40*u*(j-i)+(v-u)**2
            hi+=40*v*(j-i)-(v-u)**2
        return lo,hi
    def valid(t):
        assert sum(t)==60
        pts=list(enumerate((0,*t,40)))
        for i in range(1,4):
            a,b=bounds(pts[:i]+pts[i+1:])
            assert a<3520<b
        a,b=bounds(pts)
        assert F(3520,400)+8==F(84,5)
        return a<3520<b
    return {'Choose ('+','.join(map(str,t))+').':valid(t) for t in [(6,23,31),(8,24,28),(5,22,33)]}

@lru_cache(None)
def _frames(_):
    def play(word):
        pts=[(0,1),(1,1),(1,0)]
        last=None
        for a,b in zip(word[::2],word[1::2]):
            i,j=int(a),int(b);assert i!=j and i!=last
            pts[i]=tuple(2*y-x for x,y in zip(pts[i],pts[j]));last=i
        return [tuple(x%11 for x in p)for p in pts]
    def tri(a,b):return [(a,b),(a+1,b),(a,b+1)]
    def area(x,y,z):return ((x[0]-z[0])*(y[1]-z[1])-(x[1]-z[1])*(y[0]-z[0]))%11
    def valid(anchor,odd):
        regions=[tri(1,1),tri(1,8),tri(*anchor)]
        assert all(p in r for p,r in zip(play(odd),regions)) and len(odd)%4==2
        assert len(set(sum(regions,[])))==9 # every pair distinct, hence extendible
        if not any(area(*pts)==10 for pts in product(*regions)):return False
        # A pair of alternate jumps translates the pair by twice their
        # initial difference. Eleven repetitions give an identity mod 11.
        for pad in ('','0110'*11):
            assert all(p in r for p,r in zip(play('10210221100221021021'+pad),regions))
        return True
    return {f'Choose ({a},{b}).':valid((a,b),s) for a,b,s in [
        (6,5,'102110012002100221'),(4,6,'011220012101122012'),(5,4,'022112200110210212')]}

@lru_cache(None)
def _lucky(_):
    def unique(a):
        n=sum(a);d=[1]+[0]*n
        for v in a:
            for j in range(v,n+1):d[j]+=d[j-v]
        return d[n]==1
    def residues(a):
        for m in a:
            sums=[0]
            for v in a:
                if v!=m:sums+=[(x+v)%m for x in sums]
            if len(set(sums))!=16:return False
        return True
    def valid(x):
        surviving=[]
        for b,c,d in product(range(30,40),range(40,50),range(50,60)):
            a=(x,b,c,d,216-x-b-c-d)
            if not 60<=a[-1]<=69 or not residues(a):continue
            if all(unique(t)for t in combinations(a,4)):surviving.append(a)
        assert len(surviving)>=2 and all(a[-1]<=68 for a in surviving)
        for a in surviving:
            if not unique(a):
                assert any(u*x+4*a[1]==216 for u in (3,4))
        return any(map(unique,surviving))
    assert unique((25,30,40,57,64))
    return {f'Start with {n}.':valid(n)for n in (23,20,25)}

@lru_cache(None)
def _actions(tag,arg):
    return {
        'projection-split':_projection,
        'latin-tail':_latin,
        'cyclic-edges':_cyclic,
        'paired-levels':_levels,
        'reflected-frame':_frames,
        'lucky-intervals':_lucky,
    }[tag](arg)

def check(q):
    """Return True exactly for the verified choice, including after permutation."""
    options=q['options']
    tag=q['family']
    flags={
        'projection-split':[(v,'(3/70)·('+','.join(v)+').')for v in ['124','241']],
        'latin-tail':[(m,f'Keep F(1,0,0;0)= {m}.')for m in [1,3]],
        'cyclic-edges':[(m,f'c(5)={m}.')for m in [1,3]],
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
