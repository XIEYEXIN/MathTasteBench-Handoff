"""Offline mathematical checks for the HLE fifth-edition candidates.

check(q) returns True precisely for the mathematically preferred action.
Proofs of the general statements and the source distinctions accompany the
individual questions. All computations here use only the standard library.
"""
from collections import Counter, defaultdict, deque
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, gcd, prod, isqrt
import re


def _require(condition, details):
    if not condition:
        raise ValueError(details)


def _popcount(x):
    return bin(x).count('1')


def _unique(values):
    _require(sum(values.values()) == 1, values)
    return next(k for k, v in values.items() if v)



def _chair(height):
    F=Fraction
    a=(1,4,24)
    def verify(d):
        w=tuple((x-d)*(x-8*d)/prod(x-y for y in a if x!=y) for x in a)
        _require(sum(w)==1 and min(w)>0,'positive normal squares')
        p=sum(v/x for v,x in zip(w,a))
        q=sum(v/x**2 for v,x in zip(w,a))
        _require(p==d*d/12 and q/p==F(31,24)-F(9,8)/d,'section identities')
        return (30-9*d)*p,(30-9*d)*q/p
    def possible(radius,roots):
        # The radius equation after clearing d is quadratic with nonzero
        # leading term. Two distinct roots exhaust all possible spectra.
        vals=[verify(d) for d in roots]
        _require(roots[0]!=roots[1] and all(y==radius for _,y in vals),'root coverage')
        return any(x==height for x,_ in vals)
    return {
        'Place C at squared distance 143/16.':possible(F(143,16),(F(3,2),F(60,31))),
        'Place C at squared distance 101/16.':possible(F(101,16),(F(5,2),F(36,31))),
    }


@lru_cache(None)
def _patch_data():
    seeds=(((0,0),(1,1),(2,2),(3,0),(3,1)),((0,1),(1,0),(2,2),(3,0),(3,1)))
    probes=((3,0,3,0),(4,4,2,1),(5,4,2,1),(6,1,-1,0),(7,0,1,0))
    data=defaultdict(list)
    for i,seed in enumerate(seeds):
        for axis,counts in enumerate(((1,1,1,2),(2,2,1))):
            _require([sum(p[axis]==k for p in seed) for k in range(len(counts))]==list(counts),'inventory')
        for rest in combinations(range(2,10),4):
            rule=(1,)+rest
            cells=set(seed)
            mismatch=[]
            for t in range(1,8):
                sums=Counter((x+a,y+b) for x,y in cells for a,b in product((-1,0,1),repeat=2))
                cells={pos for pos,s in sums.items() if s in rule}
                mismatch.extend(t for time,x,y,bit in probes if time==t and int((x,y) in cells)!=bit)
            data[i,int(3 in rule),tuple(mismatch)].append(rule)
    return seeds,data


def _patch(bit):
    seeds,data=_patch_data()
    ans={}
    for i,seed in enumerate(seeds):
        good=data[i,bit,()]
        if not good:
            _require(all(data[i,bit,(t,)] for t in range(3,8)) and data[i,1-bit,()],
                     'every individual reading is essential')
        else:
            _require({4 in s for s in good}=={True,False},'extra calibration')
        ans['Use {'+','.join('(%d,%d)'%p for p in seed)+'}.']=bool(good)
    return ans


def _impulse():
    F=Fraction
    def ok(a,b):
        m=[F(1,k+3)-(a+b)/(k+2)+a*b/(k+1) for k in range(4)]
        det=m[0]*m[2]-m[1]**2
        _require(det!=0,'unique missing factor')
        S=(m[0]*m[3]-m[1]*m[2])/det
        P=(m[1]*m[3]-m[2]**2)/det
        def Q(x):
            return x*x-S*x+P
        _require(0<S<2 and Q(0)>0 and Q(1)>0 and Q(S/2)<0 and Q(a)*Q(b)!=0,
                 'distinct interior times')
        def weight(x,y):
            return (F(1,4)-(y+S)/3+(y*S+P)/2-y*P)/((x-y)*Q(x))
        u,v=weight(a,b),weight(b,a)
        mass=1-u-v
        _require(u>0 and v>0,'both fixed weights positive')
        # Positive weights at the remaining nodes iff residual mass is
        # positive and its normalized first moment lies between the roots.
        return mass>0 and Q((F(1,2)-a*u-b*v)/mass)<0
    _require(ok(F(1,6),F(1,24)) and ok(F(5,12),F(13,24)),'each booking alone')
    return {'Book times 1/12 and 1/3.':ok(F(1,12),F(1,3)),
            'Book times 1/6 and 5/12.':ok(F(1,6),F(5,12))}


def _layers():
    def closes(w):
        a=prod(w[::2])==prod(w[1::2])
        # For L=4 multiply each layer matrix by 12 for integer arithmetic.
        x,y,z,t=1,0,0,1
        for m in w:
            x,y,z,t=(6*x+(6//m)*z,6*y+(6//m)*t,6*z-18*m*x,6*t-18*m*y)
        return a,x+t==2*12**12
    result={}
    for prefix in ('131132','211313','113132'):
        outcomes={w:closes(tuple(map(int,prefix))+w)
                  for w in set(permutations((1,2,2,2,3,3)))}
        _require(len(outcomes)==60 and all(any(r[i] for r in outcomes.values()) for i in (0,1)),
                 'separate resonances')
        works=[w for w,r in outcomes.items() if all(r)]
        _require(all(w[1]==2 for w in works),'eighth layer restriction')
        result['Install '+prefix+'.']=bool(works)
    return result


def _weather():
    target=Counter({(i,b):1+int(i>0) for b in (0,1) for i in range(5)})
    answers={}
    for am in ('101101100','011010110','101110100'):
        rows=[]
        for rain in combinations(range(9),4):
            pm=''.join(str(int(j in rain)) for j in range(9))
            w=''.join(a+b for a,b in zip(am,pm))
            x=2
            freq=Counter()
            for b in map(int,w):
                freq[x,b]+=1
                x=4-x+(b if x else 0)
            if x!=2 or freq!=target:
                continue
            pairs=[sum((w+w)[i:i+2]=='11' for i in range(k,18,2)) for k in (0,1)]
            triples=sum((w+w)[i:i+3]=='101' for i in range(18))
            rows.append((tuple(pairs)+(triples,),w))
        goal=(2,2,3)
        _require(len(rows)==5 and all(any(all(t[j]==goal[j] for j in subset) for t,w in rows)
                  for subset in combinations(range(3),2)),'every two weather conditions')
        works=[w for t,w in rows if t==goal]
        _require(all('111' in w+w for w in works),'extra run')
        answers['Use morning word '+am+'.']=bool(works)
    return answers


def _mesh():
    supply={3:7,4:5,5:1,7:2}
    hist=defaultdict(Counter)
    anchored=Counter()
    def visit(succ,used):
        i=len(succ)
        if i<15:
            for k,n in supply.items():
                j=(i+k)%15
                if n and j not in used:
                    supply[k]-=1
                    visit(succ+(j,),used|{j})
                    supply[k]+=1
            return
        rem=set(used)
        cycles=[]
        while rem:
            v=min(rem)
            m=0
            while v in rem:
                rem.remove(v)
                v=succ[v]
                m+=1
            cycles.append(m)
        shape=tuple(sorted(cycles))
        if shape not in ((4,11),(3,12)):
            return
        g=[{(v+a)%15 for a in (-2,-1,1,2)} for v in range(15)]
        for v,w in enumerate(succ):
            g[v].add(w)
            g[w].add(v)
        _require(all(len(s)==6 for s in g),'degree')
        tri=sum(u in g[v] for s in g for u,v in combinations(s,2))//3
        far=sum(v not in g[u] and g[u].isdisjoint(g[v]) for u,v in combinations(range(15),2))
        hist[shape][tri,far]+=1
        if succ[0]==5 and (tri,far)==(35,2):
            anchored[shape]+=1
    visit((),set())
    answers={}
    for shape,c in hist.items():
        _require(any(t==35 for t,f in c) and any(f==2 for t,f in c),'separate means')
        _require(15*anchored[shape]==c[35,2],'unique jump rotation')
        answers['Use cycles of lengths %d and %d.'%shape]=bool(c[35,2])
    return answers


@lru_cache(None)
def _ticket_tables():
    rows=[{0:36}]
    for i in range(5):
        out=[]
        for r in rows:
            cols=[a for a in r if a and a&(a-1)]
            def choose(j,x,req):
                if min(req)<0:return
                if j==len(cols):
                    y=x.copy()
                    req[-1]-=sum(req[:-1])
                    if req[-1]<0:return
                    for a,n in [(0,req[-1])]+[(1<<s,req[s]) for s in range(i)]:
                        old=r.get(a,0)
                        if n>old:return
                        if old>n:y[a]=old-n
                        if n:y[a|1<<i]=n
                    out.append(y);return
                a=cols[j];n=r[a]
                cells=[i]+[s for s in range(i)if a&(1<<s)]
                for m in range(min([n]+[req[s]for s in cells])+1):
                    y=x.copy()
                    if n>m:y[a]=n-m
                    if m:y[a|1<<i]=m
                    rem=req[:]
                    for s in cells:rem[s]-=m
                    choose(j+1,y,rem)
            choose(0,{},[(i+1)*(s+1)for s in range(i)]+[(i+1)*6])
        rows=out
        _require(len(rows)==(1,1,3,76,2790)[i], "partial table counts")
    return rows

def _tickets(total):
    def signature(r):
        return (sum(n for s,n in r.items() if _popcount(s)==3),)+tuple(
            sum(n for s,n in r.items() if not s&mask) for mask in (13,11,26,21,19))
    sig=Counter(signature(r) for r in _ticket_tables())
    target=(total,5,7,0)
    result={}
    for n in (2,3):
        goal=target+(n,)
        counts=[sum(v for t,v in sig.items() if all(t[j]==goal[j] for j in range(5) if j!=k))
                for k in range(4)]
        good=sum(v for t,v in sig.items() if t[:5]==goal)
        if good:
            _require(good==3 and 0<sig[goal+(4,)]<good,'extra inspection')
        else:
            _require(min(counts)>0,'every earlier count is needed')
        result[f'With A,C,E entering, {n} tickets give no winner.']=bool(good)
    return result


_SOLVERS = {
    'hle5-chair-sage': lambda: _chair(Fraction(99,32)),
    'hle5-chair-reed': lambda: _chair(Fraction(125,32)),
    'hle5-patch-violet': lambda: _patch(0),
    'hle5-patch-iris': lambda: _patch(1),
    'hle5-impulse-myrtle': lambda: _impulse(),
    'hle5-layers-birch': lambda: _layers(),
    'hle5-weather-moss': lambda: _weather(),
    'hle5-mesh-garnet': lambda: _mesh(),
    'hle5-tickets-fir': lambda: _tickets(4),
    'hle5-tickets-ash': lambda: _tickets(19),
}

_MARKERS = {
    'hle5-chair-sage': "$h^2=99/32$",
    'hle5-chair-reed': "$h^2=125/32$",
    'hle5-patch-violet': "cell (0,2) at time 2 reads 0",
    'hle5-patch-iris': "cell (0,2) at time 2 reads 1",
    'hle5-impulse-myrtle': "All four impulses must be strictly positive.",
    'hle5-layers-birch': "The two required eigenvalues are 4 and 9.",
    'hle5-weather-moss': "Exactly three cyclic occurrences of 101 are required",
    'hle5-mesh-garnet': "$167/105$",
    'hle5-tickets-fir': "Exactly 4 tickets have three successes",
    'hle5-tickets-ash': "Exactly 19 tickets have three successes",
}


@lru_cache(None)
def _solution(slug):
    values = _SOLVERS[slug]()
    return frozenset(values), _unique(values)


def check(q):
    """Check the optimal action by its content, independent of option order."""
    slug = q.get('id', '')
    if slug not in _SOLVERS:
        return False
    if slug in _MARKERS and _MARKERS[slug] not in q['prefix']:
        return False
    actions, answer = _solution(slug)
    options = q['options']
    return (len(options) == len(actions) and frozenset(options.values()) == actions
            and options.get(q.get('gold')) == answer)
