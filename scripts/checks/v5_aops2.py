"""Exact certificates for the second wave of adapted AoPS decisions."""
from functools import lru_cache
from itertools import combinations, product, permutations
from fractions import Fraction as F
from math import comb, gcd, isqrt
from collections import Counter, defaultdict
import re


@lru_cache(None)
def chord(words, extra):
    assert len(set(words)) == 16
    assert all(w[0] == '0' and w.count('1') == 3 for w in words)
    opening = ('14', '04', '67')
    ops = opening + ('35', '16', '26', '56', '05', '17', extra)
    base = frozenset(words)
    def parts(s, t):
        a,b = map(int,t)
        yes = frozenset(w for w in s if w[a] == w[b])
        return yes, s - yes
    @lru_cache(None)
    def win(s, r):
        if len(s) <= 1:
            return True
        if len(s) > 2**r:
            return False
        return any(all(win(t,r-1) for t in parts(s,o)) for o in ops)
    actions = {}
    for o in opening:
        branches = parts(base,o)
        assert all(len(s) == 8 and any(len(parts(s,j)[0]) == 4 for j in ops) for s in branches)
        suffixes = [{j for j in ops if all(win(t,2) for t in parts(s,j))} for s in branches]
        if all(suffixes):
            assert not set.intersection(*suffixes)
        actions[f'Compare pair {o}.'] = all(suffixes)
    assert not any(len({tuple(w[int(a)] == w[int(b)] for a,b in subset) for w in base}) == 16
                   for subset in combinations(ops,4))
    return actions


@lru_cache(None)
def interpolation(bonus):
    pts = dict(zip('ABCXYZabcdef', [(0,0),(1,0),(0,1),(-57,46),(-54,44),(-57,48),
                                     (-57,58),(-21,22),(0,8),(0,-28),(-21,0),(-57,0)]))
    def col(i,j,k):
        (a,b),(x,y),(v,w) = [pts[t] for t in (i,j,k)]
        return (x-a)*(w-b) == (v-a)*(y-b)
    lines = {frozenset(k for k in pts if col(i,j,k)) for i,j in combinations(pts,2)}
    lines = {s for s in lines if len(s) >= 3}
    assert lines == set(map(frozenset, ['ABef','ACcd','BCab','XYbc','XZaf','YZde']))
    def moves(s):
        return set().union(*(l-s for l in lines if len(l & s) >= 2))
    def cost(first):
        s = frozenset('Bdf')
        assert first in moves(s)
        states = {s | {first}}
        for n in range(1,10):
            if n == 2:
                states = {s | {bonus} for s in states}
            if any(set('CXZ') <= s for s in states):
                return n
            states = {s | {p} for s in states for p in moves(s)}
        raise AssertionError("Not reachable")
    scores = [cost(x) for x in 'Ae']
    assert scores == {'b':[5,4], 'Y':[4,5]}[bonus]
    return {f'Recover the value at {p}.':cost(p) == 4 for p in 'Ae'}


@lru_cache(None)
def traces(residue):
    def jets(m):
        last=[(0,1,0),(1,m,0)]
        for _ in range(5):
            (a,b,c),(x,y,z)=last[-2:]
            last.append((a*x+1,b*x+a*y,c*x+a*z+b*y))
        assert [h[0] for h in last]==[0,1,1,2,3,7,22]
        return last[5][2],last[6][2]
    v={i:jets(i) for i in range(1,24)}
    assert all((i*i+20*i+5,8*i*i+119*i+49)==v[i] for i in v)
    eligible=[s for s in combinations(v,5) if sum(s)==46]
    a={s for s in eligible if sum(v[i][0] for i in s)%11==1}
    b={s for s in eligible if sum(v[i][1] for i in s)%9==residue}
    def count(hist):
        return tuple(sum(i in s for s in hist)for i in (4,8,10))
    assert count(a)==(21,17,14)
    assert count(b)=={1:(31,15,24),3:(18,23,15)}[residue]
    assert count(a&b)=={1:(1,0,0),3:(0,0,1)}[residue]
    return {f'Include seed {x}.':any(x in s for s in a & b)for x in [4,8,10]}


@lru_cache(None)
def angles():
    r={}
    for b,c in [(175,101),(182,187),(124,66)]:
        terms=[(-2000,0,6),(8*290,0,4),(-290,0,7),(-32*b,1,2),
               (b,1,7),(128*c,2,0),(-c,2,7)]
        def Q(z):
            return sum(coef*z**i*(1-z)**j for coef,i,j in terms)
        def close(w):
            return 4+(b-169)*w+(167-c)*w*w
        for z in (F(0),F(1,64),F(1,9)):
            assert min(Q(z),close(4*z/(1-z)**2))>0
        # Coefficients of (1+u)^9 Q(u/(9(1+u))).
        coefs=[sum(x*(-1)**j*comb(m,j)*comb(9-k-j,i-k-j)*F(1,9)**(k+j)
                   for x,k,m in terms for j in range(m+1) if k+j<=i) for i in range(10)]
        local=min(coefs)>0
        strength=(b>=169 and (167>=c or close(F(9,16))>0))
        if not local:
            assert Q(F(1,16))<0
        if not strength:
            assert close(F(64,225))<0
        r[f'Use (b,c)=({b},{c}).']=local and strength
    return r


@lru_cache(None)
def stationary(a,b,c):
    U,V,W = b*b+c*c-a*a, c*c+a*a-b*b, a*a+b*b-c*c
    assert min(U,V,W)>0
    M=((2*c*c*(U+V),V*V,U*U),(V*V,2*a*a*(V+W),W*W),
       (U*U,W*W,2*b*b*(W+U)))
    def evaluate(x,y,z):
        p,q,r=F(1,2)+x,F(1,2)+y,F(1,2)+z
        NP=(1-r)**2*b*b+p*p*c*c-p*(1-r)*U
        PM=(1-p)**2*c*c+q*q*a*a-q*(1-p)*V
        MN=(1-q)**2*a*a+r*r*b*b-r*(1-q)*W
        return 2*(U*NP+V*PM+W*MN)
    # A quadratic identity is determined by these unisolvent data.
    for vec in product((F(-1,2),0,F(1,2)),repeat=3):
        assert evaluate(*vec)-evaluate(0,0,0)==sum(M[i][j]*vec[i]*vec[j]
                                                    for i,j in product(range(3),repeat=2))
    out={}
    for u in ((55,-49,38),(38,-55,49)):
        X=[[M[i][j]-2*u[i]*u[j] for j in range(3)] for i in range(3)]
        for i,j in combinations(range(3),2):
            assert X[i][i]>0 and X[i][i]*X[j][j]>X[i][j]**2
        (x,d,e),(_,y,f),(_,_,z)=X
        det=x*y*z+2*d*e*f-x*f*f-y*e*e-z*d*d
        assert det!=0
        if det<0:
            w=(d*f-y*e,d*e-x*f,x*y-d*d)
            assert sum(X[i][j]*w[i]*w[j]for i,j in product(range(3),repeat=2))<0
        out['Pass u=('+','.join(map(str,u))+').']=det>0
    return out


@lru_cache(None)
def calibration(t):
    from math import prod
    # Cosines of the acute angles of a 7,8,9 triangle, by opposite side.
    cos = [F(2,3),F(11,21),F(2,7)]
    def loss(word, injected):
        w=word[:t]+(injected,)+word[t:]
        return prod(cos[3-i-j] if i!=j else F(1) for i,j in zip(w,w[1:]))
    groups=defaultdict(list)
    for word in set(permutations((0,0,1,1,2,2))):
        if all(i!=j for i,j in zip(word,word[1:])):
            groups[word[:t]].append([loss(word,0),loss(word,1)])
    assert sum(map(len,groups.values()))==30
    def best(p):
        return max(min(column) for column in zip(*groups[p]))
    fixed=min(max(v)for choices in groups.values() for v in choices)
    a=tuple(min(best(p)for p in groups if p[0]==i) for i in range(3))
    assert a=={2:(F(352,27783),F(10648,1361367),F(176,21609)),
               4:(F(352,27783),F(1936,194481),F(352,64827))}[t]
    assert fixed==F(176,21609)>min(a)
    return {f'Start on side {x}.':a[i]==min(a)for i,x in enumerate('abc')}


@lru_cache(None)
def gap_cert(a, kind):
    b,c=16-a,6
    assert a in (4,6)
    def pairs(r,s):
        return [(u,v) for u in range(1,22) for v in range(1,22) if r*v+s*u==u*v]
    # U,V and 22-P,Q and 22-H,22-I are independent within their own lines.
    L=[pairs(b,c), pairs(a,c), pairs(a,b)]
    assert list(map(len,L))=={6:[4,5,4],4:[3,6,4]}[a]
    feasible={(u+p-22,v+h-22,q+i-22) for (u,v),(p,q),(h,i) in product(*L)}
    assert len(feasible)=={4:72,6:79}[a] and min(map(min,feasible))>0
    views=[{t[:j]+t[j+1:]for t in feasible}for j in range(3)]
    if kind=='grid-intercepts':
        targets=((5,8,10),(3,12,8))
        assert all(t[:j]+t[j+1:] in views[j] for j in range(3) for t in targets)
        return {f'Realize gaps ({x},{y},{z}).':(x,y,z) in feasible for x,y,z in targets}
    assert a==4 and kind=='projected-area-bound'
    def score(t):
        return 484*sum(F(1,x*y) for x,y in zip(t,(c,b,a)))
    assert min(map(score,feasible))==F(5489,180)
    results={}
    for i,j,desc in [(1,2,'xz and xy'),(0,1,'yz and xz'),(0,2,'yz and xy')]:
        val=min(score(t) for t in product(*(set(x) for x in zip(*feasible)))
                if t[:i]+t[i+1:] in views[i] and t[:j]+t[j+1:] in views[j])
        assert val=={(1,2):F(3751,144),(0,1):F(242,9),(0,2):F(847,45)}[i,j]
        results['Keep the '+desc+' tables.']=val>=F(53,2)
    return results


@lru_cache(None)
def vieta(t):
    assert t in (10,11)
    h=4*t*t-2
    # Polynomial identities in X,Y, evaluated on a unisolvent grid.
    def norm(x,y):
        return x*x+y*y-h*x*y
    for x,y in product(range(3),repeat=2):
        assert norm(y,h*y-x)==norm(x,y)==norm(y,x)
        if x>0: assert norm(x,-1)>t*t
    ans={}
    for r in (37,38):
        x,y=0,1
        states=[]
        for _ in range(18):
            states.append((x,y))
            x,y=y,(h*y-x)%r
        assert (x,y)==(0,1)
        period=len(set(states))
        assert period=={(10,37):18,(10,38):6,(11,37):6,(11,38):18}[t,r]
        assert all((states[i]==states[j]) ==
                   ((i-j)%period==0)
                   for i,j in product(range(18),repeat=2))
        ans[f'Sort the scaled entries, then reduce in that order modulo {r}.']=period==18
    return ans


def actions(q):
    s=q['prefix']
    if q['family']=='chord-sensors':
        extra=re.search(r'spare comparison is (\d\d)\.',s)[1]
        words=tuple(re.findall(r'(?<!\d)[01]{8}(?!\d)',s))
        return chord(words,extra)
    if q['family']=='interpolation-clock':
        bonus=re.search(r'free value will be ([bY])\.',s)[1]
        return interpolation(bonus)
    if q['family']=='joint-jets':
        return traces(int(re.search(r'second total is (\d) modulo 9',s)[1]))
    if q['family']=='angle-envelope':
        return angles()
    if q['family']=='medial-slack':
        t=tuple(map(int,re.search(r'length data are \((\d+),(\d+),(\d+)\)',s).groups()))
        return stationary(*t)
    if q['family']=='projected-centroid':
        return calibration(int(re.search(r'after scheduled projection (\d)\.',s)[1]))
    if q['family'] in ('grid-intercepts','projected-area-bound'):
        return gap_cert(int(re.search(r'mass at A is (\d) units\.',s)[1]),q['family'])
    if q['family']=='vieta-orbit':
        return vieta(isqrt(int(re.search(r'parameter k is (\d+)\.',s)[1])+1))
    raise AssertionError(q['id'])


def check(q):
    table=actions(q)
    assert len(table)==len(q['options']) and set(table)==set(q['options'].values())
    assert sum(table.values())==1
    return bool(table[q['options'][q['gold']]])
