"""Independent arithmetic and combinatorial checks of the AoPS v5 comparisons."""
from functools import lru_cache
from collections import Counter
from itertools import permutations, product, combinations_with_replacement, combinations
from fractions import Fraction as F
from math import comb, factorial, isqrt, gcd
import re


def moves(s, limit):
    return sorted({x+y for x, y in combinations_with_replacement(s, 2) if x+y <= limit} - set(s))


def extend(states, limit):
    # Keep one witness per set, since the entire set remains available.
    return {s | {x}: w + (x,) for s, w in states.items() for x in moves(s, limit)}


def reach(s, t, d):
    if t in s:
        return ()
    if not d or (max(s) << d) < t:
        return None
    opt = moves(s, t)
    if t in opt:
        return (t,)
    if d == 1:
        return None
    for u in reversed(opt):
        witness = reach(s | {u}, t, d-1)
        if witness is not None:
            return (u,) + witness
    return None


@lru_cache(None)
def announcement(start, delay, initial=(1, 4, 7), targets=(56, 47)):
    assert start in moves(initial, max(targets))
    frontier = {frozenset(initial) | {start}: (start,)}
    for _ in range(1, delay):
        frontier = extend(frontier, max(targets))
    for budget in range(7):
        for s, w in frontier.items():
            cont = [reach(s, t, budget) for t in targets]
            if all(x is not None for x in cont):
                return delay+budget, w, cont, len(frontier)
    raise AssertionError("unclosed witness")


def matchword(pairing, tour):
    partner = {x: y for a, b in pairing for x, y in ((a, b), (b, a))}
    return tuple((tour.index(partner[u])-i) % len(tour) for i, u in enumerate(tour))


def conjugate(pairing, tour):
    assert sorted(tour) == list(range(10))
    ref = matchword(pairing, list(range(10)))
    test = matchword(pairing, tour)
    assert sorted(ref) == sorted(test)
    return [j for j in range(10) if ref[j:]+ref[:j] == test]



def beta(a, b):
    return F(factorial(a)*factorial(b), factorial(a+b+1))


@lru_cache(None)
def kernels(first):
    ret = []
    for v,w in product(range(-12,13), repeat=2):
        c = (1, first, v, w, 1)
        if sum(t*beta(6+i, 7-i) for i,t in enumerate(c)):
            continue
        val = sum(x*y*beta(6+i+j, 11-i-j)
                  for i,x in enumerate(c) for j,y in enumerate(c))
        assert val > 0
        ret.append((val, c))
    return sorted(ret)


def envelope(params):
    a,b,c = params
    def cap(m):
        return a*m+b+F(c,m+3)
    def diff(m):
        return (m+3)*(m+4)*((2*m+1)**2*cap(m+1)-4*(m+1)**2*cap(m))
    def goal(m):
        return 2200*m+600-cap(m)
    assert cap(6)*comb(12,6)**2 >= 700*4**12
    assert all(diff(m) >= 0 and goal(m) >= 0 for m in range(6,9))
    if any(diff(m)<0 or goal(m)<0 for m in range(6,31)):
        return False
    # diff is a polynomial of degree at most 3 after cancellation. Verify
    # the claimed coefficients at five points (even degree 4 would suffice).
    assert a==2200 and c>0 and goal(6)>=0
    assert all(diff(x+6)==56*x**3+504*x**2+538*x+1866 for x in range(5))
    return True


def product_margin(params):
    a,b,c=params
    assert b*b<4*a*c and 0<c and max(a,a-b+c)<=40
    def gap(t):
        return (1+t)*(a-b*t+c*t*t)-20
    assert all(gap(t)>0 for t in [0, F(1,2), 1])
    if gap(F(1,3))<0 or gap(F(2,3))<0:
        return False
    # gap = 1 - 9t² + 12t³; derivative 18t(2t-1).
    assert [a-20,a-b,c-b,c] == [1,0,-9,12]
    return True


def newton(mask, toggle):
    sel = set(mask)^set(toggle)
    assert len(sel)==8 and sel<=set(range(1,17))
    return [sum(comb(x+16,h)-comb(x,h) for x in sel)%16 for h in range(11)]


@lru_cache(None)
def rank_cases():
    rows = []
    for a in range(15,651):
        n=2*a*(a+1)
        low=[k for k in range(1,isqrt(n)+1) if n%k==0]
        if len(low)>=18 and low[16:18]==[a,a+1]:
            rows.append((a,n,low[4],len(low)))
    return rows


@lru_cache(None)
def lucas():
    A=(10,12,14,16,18,20)
    rows=[]
    for B in permutations((6,8,10,14,16,18)):
        diffs={a+b:a-b for a,b in zip(A,B)}
        if set(diffs)=={20,24,26,28,30,34} and 0 not in diffs.values():
            rows.append((B,diffs[24],diffs[28]))
    assert len(rows)==7
    return rows


def rounding(params):
    c,d=params
    assert c>=0 and d>=1
    if (c,d)==(1,2):
        # E>=6 gives 8n >= (E-3)² + 8(E-1) = (E+1)².
        assert all((E-3)**2+8*(E-1)==(E+1)**2 for E in (6,8,9))
        return True
    q,e=13,7
    r=e*(e+1)-c
    assert 0<=r<=4*q+d and (2*e+1)**4>=128*(2*q*q+r)
    return False


@lru_cache(None)
def probes(lo,hi):
    # A useful final centre lies within (9*hi)^(1/4) of at least one input.
    bound=hi+isqrt(isqrt(9*hi))+1
    pool=[set(),set()]
    for p in range(isqrt(bound)+1):
        for q in range(isqrt(bound//2)+1):
            x=p*p+2*q*q
            if x<=bound:
                pool[q%2].add(x)
    centres=pool[0]|pool[1]
    @lru_cache(None)
    def depth(i,j,parity):
        # The quartic loss minus the allowed fourth power is convex in n.
        if any(max((x-i)**4-9*i,(x-j)**4-9*j)<0 for x in centres):
            return 0
        return min([1+max(depth(i,x-1,1-parity),depth(x,j,1-parity))
                    for x in pool[parity] if i<x<=j]+[100])
    assert {41,44,57} <= pool[0]
    return {k:(depth(lo,k-1,1),depth(k,hi,1)) for k in [41,44,57]}


def ints(s):
    return tuple(map(int, re.findall(r'-?\d+',s)))


def check(q):
    """Options are evaluated by action, never by position."""
    fam=q['family']
    text=q['prefix']
    opts=list(q['options'].values())
    if fam=='sum-feedback':
        delay=int(re.search(r'after new line (\d)',text)[1])
        assert delay in (1,4)
        costs=[announcement(ints(o)[0],delay,(1,4),(33,27))[0]for o in opts]
        ok=[v==min(costs)for v in costs]
    elif fam=='quartic-orbit':
        row=re.search(r'five pairs on the saved sheet are ([0-9 ]+)\.',text)[1]
        m=[tuple(map(int,t))for t in row.split()]
        ok=[bool(conjugate(m,list(map(int,re.search(r'\d{10}',o)[0]))))for o in opts]
    elif fam=='beta-kernel':
        ret=[kernels(ints(o)[0]) for o in opts]
        assert all(ret)
        ok=[row[0][0]<F(1,100000) for row in ret]
    elif fam=='central-induction':
        ok=[envelope(ints(o)) for o in opts]
    elif fam=='engel-margin':
        ok=[product_margin(ints(o)) for o in opts]
    elif fam=='shift-module':
        mask=ints(re.search(r'initial mask is ([0-9, ]+)\.',text)[1])
        vals=[newton(mask,ints(o)) for o in opts]
        assert all(not any(row[:6])for row in vals)
        ok=[not any(row) for row in vals]
    elif fam=='adjacent-divisors':
        ok=[]
        for o in opts:
            v=[(a,k) for a,n,d,k in rank_cases() if d==ints(o)[0]]
            assert any(a%8==7 for a,k in v) and any(k==18 for a,k in v)
            ok.append(any(a%8==7 and k==18 for a,k in v))
    elif fam=='lucas-coupling':
        ok=[]
        for o in opts:
            v=[(s,t) for p,s,t in lucas() if p[-1]==ints(o)[-1]]
            assert v
            ok.append(any(s>0 and t>0 for s,t in v))
    elif fam=='rounding-strength':
        ok=[rounding(ints(o))for o in opts]
    elif fam=='ellipse-planning':
        low,high=map(int,re.search(r'sealed in \[(\d+),(\d+)\]',text).groups())
        costs=[max(probes(low,high)[ints(o)[0]])for o in opts]
        ok=[v==min(costs)for v in costs]
    else:
        raise AssertionError(fam)
    assert sum(ok)==1 and opts[ok.index(True)]==q['options'][q['gold']]
    return True
