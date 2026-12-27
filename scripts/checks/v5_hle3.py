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



def _return_map(m):
    # For a block with 2^a margins a and one margin -a, differentiate
    # sigma'(s)=sigma(s)(1-sigma(s)) at a*log(2). Both blocks have zero
    # first derivative. C,D,E are derivatives of the sum, not the mean.
    def block(a):
        p = Fraction(2**a,1+2**a)
        c = (1+2**a)*a*a*p*(1-p)
        _require((1+2**a)*p==2**a, 'block optimum')
        return c,a*c*(1-2*p),a*a*c*(1-6*p*(1-p))
    def drift(k):
        c,d,e = (k*x+y for x,y in zip(block(1),block(6)))
        # The endpoint expansion T(z)=-z+b*z^2+f*z^3+... has
        # T(T(z))=z-2*(b^2+f)*z^3+... . The inverse of the gradient
        # has third derivative N^3*(3*d^2-e*c)/c^5 at zero.
        b,f = -d/c,-e/(3*c)
        _require(-2*(b*b+f)==-2*(3*d*d-e*c)/(3*c*c), 'composition')
        _require(c>0 and d<0 and e>0, 'same derivative signs')
        return (3*d*d-e*c)/(c*c)
    _require(drift(160)>Fraction(1,2) and drift(320)<-Fraction(1,2), 'separation')
    _require(drift(200)>0>drift(201), 'first change across adjacent counts')
    delta = drift(m)
    return {
        'Establish shrinking two-cycles just above the endpoint and convergence at the endpoint from every sufficiently close initial point.': delta>0,
        'Establish shrinking two-cycles just below the endpoint and escape at the endpoint from every sufficiently close nonoptimal point.': delta<0,
    }


def _caps(absolute):
    # The argument in the proof reduces signed moments to balanced-sign
    # variance, and absolute moments to the sum of the positive tail logs.
    # Check the exact moment identities on all small arrays with repeats.
    # The positive third tail integral has exactly one logarithmic
    # term since x^3=(1+x)^3-3(1+x)^2+3(1+x)-1. The other powers,
    # divided by (1+x)^4, are integrable at infinity. A clipping atom
    # has third contribution below 1/2 for any finite cutoff.
    for x in (1,2,8,1024):
        _require(x**3==(1+x)**3-3*(1+x)**2+3*(1+x)-1,'tail logarithm')
        _require(Fraction(x**3,2*(1+x)**3)<Fraction(1,2),'clipping atom')
    for n in (2,4,6):
        columns = tuple(combinations(range(n),n//2))
        for d in product((-2,0,1),repeat=n):
            h = sum(t*t for t in d)-Fraction(sum(d)**2,n)
            draws = [2*sum(d[j] for j in col)-sum(d) for col in columns]
            _require(Fraction(sum(y*y for y in draws),len(columns))==n*h/(n-1),
                     'balanced sign variance')
            _require(Fraction(sum(y**4 for y in draws),len(columns))<=12*h*h,
                     'fourth moment bound')
            if h:
                _require(48*sum(2*y*y>=h for y in draws)>=len(draws),
                         'nonvanishing fluctuations')
    # For log(a)=n^p and log(b)=n^q, optionally swap the long tail
    # in half the row. Equality of powers fails every little-o test.
    # Signed fluctuations have scale n^max(p,q)/n if unequal shifts
    # are swapped, zero otherwise. Absolute tails have scale
    # n^max(p,q)/sqrt(n) irrespective of signs or swapping.
    cases=[]
    outcomes=[]
    powers=(Fraction(1,4),Fraction(1,2),Fraction(3,4),1,2)
    for p,q,swap in product(powers,powers,(False,True)):
        r=max(p,q)
        centered=1+2*r if swap and p!=q else 0
        cases.append((centered<3,1+2*r<3,1+r<Fraction(3,2)))
        if absolute:
            outcomes.append(r<Fraction(1,2))
        else:
            outcomes.append(p==q or not swap or r<1)
    _require(set(cases)=={(True,False,False),(True,True,False),
                          (False,False,False),(True,True,True)},'thresholds')
    return {text:all(c[i]==ok for c,ok in zip(cases,outcomes)) for i,text in enumerate((
        'Require sum_i (d_i - dbar)^2 = o(n^3).',
        'Require sum_i t_i^2 = o(n^3).',
        'Require sum_i t_i = o(n^(3/2)).'))}


def _tree():
    def mul(x,y):
        a,b,c,d=x
        u,v,w,z=y
        return a*u+b*w,a*v+b*z,c*u+d*w,c*v+d*z
    words=('AAAABABBBABABB','AAAABABBABABBB','AAAABABABBABBB')
    alphabet={'A':(1,1,0,1),'B':(1,0,-1,1)}
    def counts(w):
        return Counter((w+w)[i:i+4] for i in range(len(w)))
    _require(all(len(w)==14 and counts(w)==counts(words[0]) for w in words),
             'same four-letter cyclic counts')
    def trace(w):
        p=(1,0,0,1)
        for letter in w:
            p=mul(p,alphabet[letter])
        a,b,c,d=p
        _require(a*d-b*c==1 and a+d>2, 'positive reciprocal roots')
        return a+d
    # At depths 14k the operator from descendants to a parent uses
    # normalized averaging (norm one), followed by (P/11)^k.
    # A minus between children merely changes each descendant's sign.
    # Conversely splitting equally up to these signs realizes the bound
    # on an eigenline. For dominant root r, square summability is r>11.
    def viable(t,k):
        return t>k+Fraction(1,k)
    _require(not viable(Fraction(122,11),11), 'equality gives no summable field')
    _require(sum(viable(trace(w),9) for w in words)==2, 'weaker calibration')
    return {'Use W = '+w+'.':viable(trace(w),11) for w in words}


def _delay():
    # H'=2(a-s)(a-r)/a^2, s=3+sqrt(3), r=3-sqrt(3).
    # Work in Q[sqrt(3)] to check the normalization of the time exponent.
    def mul(x,y):
        a,b=x
        u,v=y
        return (a*u+3*b*v,a*v+b*u)
    s,r=(3,1),(3,-1)
    _require(mul(s,r)==(6,0) and s[0]+r[0]==6,'turning locations')
    inv=(Fraction(1,2),Fraction(-1,6))
    k=mul((0,2),mul(inv,inv))
    _require(mul(mul(s,s),mul(s,k))==mul((0,2),s),'s^3 k=lambda^2')
    # H(1)=12 log(s)-4 sqrt(3)-10. Since (s-1)/(s+1)>7/11,
    # log(s)>2*(7/11+(7/11)^3/3). Also H'<=3 on [.99,1].
    y=Fraction(7,11)
    _require(24*(y+y**3/3)-17>Fraction(3,100),'positive launch height')
    # The time on each half is log(1/d)/(2 lambda)+O(1); this follows
    # by integrating (d+k z^2)^(-1/2). Inverting u^p log^q(e/u)
    # yields width v^(1/p) log^(-q/p)(1/v) up to constant factors.
    def tail(halves,p,q):
        return ((1+Fraction(1,p))*Fraction(2,halves),Fraction(q,p))
    _require(tail(1,2,2)==(3,1) and tail(2,2,4)==(Fraction(3,2),2),
             'missing half and changed launch shape')
    actual=tail(2,2,2)
    return {
        'Compare with exp(-3 lambda T) / T.': actual==(3,1),
        'Compare with exp(-3 lambda T / 2) / T^2.': actual==(Fraction(3,2),2),
        'Compare with exp(-3 lambda T / 2) / T.': actual==(Fraction(3,2),1),
    }


def _forest():
    # Enumerate every labelled tree through six vertices by Pruefer codes.
    # This locates the smallest component giving a genuine double saving,
    # computes its symmetry factor and checks the exact deletion cost.
    def decode(code,n):
        degrees = [1]*n
        for v in code:
            degrees[v]+=1
        edges=[]
        for v in code:
            u=degrees.index(1)
            edges.append((u,v))
            degrees[u]-=1
            degrees[v]-=1
        edges.append(tuple(i for i,d in enumerate(degrees) if d==1))
        return edges
    def stats(n,edges):
        degree=Counter(v for edge in edges for v in edge)
        penalty=sum(max(0,d-2) for d in degree.values())
        joint=sum(degree[u]>2 and degree[v]>2 for u,v in edges)
        # Any subset of a tree is acyclic, so degree at most two suffices.
        for k in range(n-1,-1,-1):
            if any(max(Counter(v for edge in subset for v in edge).values(),default=0)<=2
                   for subset in combinations(edges,k)):
                return k-(len(edges)-penalty),joint
    positive,shared=Counter(),Counter()
    for n in range(2,7):
        for code in product(range(n),repeat=n-2):
            saving,joint=stats(n,decode(code,n))
            _require(saving==joint and saving in (0,1),'small tree correction')
            positive[n]+=saving
            shared[n]+=joint
    _require([positive[n] for n in range(2,7)]==[0,0,0,0,90],
             'first possible saving')
    # p = 2 m^-a, mu ~ m^(2-a). Six vertices are critical, while
    # components containing an additional incident edge are negligible.
    a=Fraction(10,9)
    sd=(2-a)/2
    _require(a>1 and 6-5*a==sd and 7-6*a<sd,'critical component size')
    _require(max(11-j-(10-j)*a for j in range(1,6))<2*sd,'overlap variance')
    _require(max(1+3*(1-a),2-a+4*(1-a))<2*sd,'degree variance')
    _require(6-5*Fraction(6,5)==0,'sparser comparison')
    effect=Fraction(positive[6]*2**5,prod(range(1,7)))
    retained=Fraction(shared[6]*2**5,prod(range(1,7)))
    _require(effect==4,'normal-scale displacement')
    # A continuous normal law distinguishes any nonzero residual shift.
    return {
        'Use the event E - D + J >= k.': retained==effect,
        'Use the event E - D >= k.': effect==0,
    }


def _climb():
    # Maximize the two-coordinate quartic on r+t=1. On the full sphere,
    # the difference of its product-weight average from Q is the sum of
    # two nonnegative concentration deficits, as proved in the evidence.
    def peak(a,b,c):
        vals=[a,c]
        if 2*b>a+c:
            r=Fraction(b-c,2*b-a-c)
            if 0<r<1:
                vals.append(a*r*r+2*b*r*(1-r)+c*(1-r)**2)
        return max(vals)
    for a,b,c in product(range(1,6),repeat=3):
        for k in range(2*max(a,c),11):
            L=Fraction(k,2)
            in_set=b>L and (b-L)**2>(L-a)*(L-c)
            _require((peak(a,b,c)>L)==in_set, 'strict pair test including ties')
    # Infinite diagonal family. All self and off-diagonal coefficients one;
    # b_11=first, b_ii=rest at every i>1. A norm-compact mixed optimum
    # requires a strict gap between the exceptional pair and infinite tail.
    profiles=[]
    for first,rest in product(range(1,6),repeat=2):
        e,d=peak(1,first,1),peak(1,rest,1)
        compact=e>max(1,d)
        rowwise=max(e,d)>1
        near_floor=max(e,d)>1 and d<=1
        levels={Fraction(x+y,2) for x,y in product((1,e,d),repeat=2) if x<y}
        finite=any(1<L<e and d<=L for L in levels)
        profiles.append((compact,(rowwise,near_floor,finite)))
    _require(peak(1,3,1)==2 and peak(1,5,1)==3, 'diagonal gaps')
    return {action:all(values[i]==target for target,values in profiles)
            for i,action in enumerate((
        'For some L > S, T_L is nonempty and each fixed row and each fixed column meets it in finitely many pairs.',
        'For every sufficiently small h > 0, T_(S+h) is nonempty and contains only finitely many pairs.',
        'For some L > S, T_L is nonempty and contains only finitely many pairs.'))}


def _sphere():
    # For g=1/r-cot r and q=a*r+b*r^3, the constant and r^2 terms
    # in 1-2q/r+q^2-q' vanish, and the rest have positive coefficients.
    a,b=Fraction(1,3),Fraction(1,45)
    _require(1-3*a==a*a-5*b==0 and 2*a*b>0 and b*b>0,'sinc inequality')
    _require(15*a/2==Fraction(5,2),'quadratic cancellation')
    vertices=tuple(product(range(4),repeat=2))
    def differences(gens):
        return {(t*x%4,t*y%4) for x,y in gens for t in (1,-1)}
    def clique(gens):
        allowed=differences(gens)
        adj={v:{((v[0]+x)%4,(v[1]+y)%4) for x,y in allowed} for v in vertices}
        _require(all(len(s)==6 for s in adj.values()),'degree')
        _require(all(len(adj[i]&adj[j])==2 for i,j in combinations(vertices,2)),
                 'common neighbors')
        # Translate one vertex to zero, then enumerate neighbor cliques.
        return 1+max(k for k in range(1,7) if any(
            all(u in adj[v] for u,v in combinations(s,2))
            for s in combinations(allowed,k)))
    actions={
        'Use S = {±(1,1), ±(1,2), (2,2), (2,0)}.': ((1,1),(1,2),(2,2),(2,0)),
        'Use S = {±(1,1), ±(1,2), ±(2,3)}.': ((1,1),(1,2),(2,3)),
    }
    # Merging nonadjacent weights reduces to an equal-weight clique.
    # The log acceptance ratio is then <= r^4 times this coefficient,
    # and that bound is sharp as r tends to zero.
    def coefficient(k,eta):
        return eta*Fraction(k-1,2*k)-15*b/4
    _require(coefficient(3,Fraction(1,4))==0 and coefficient(4,Fraction(1,4))>0,
             'critical support')
    _require(all(coefficient(clique(g),Fraction(1,5))<0 for g in actions.values()),
             'weaker quartic')
    return {action:coefficient(clique(g),Fraction(1,4))<=0 for action,g in actions.items()}


def _phase(scale_sq):
    # In the unscaled frame, four times minus the second correction is
    # A+2 Re(M) cos(2 alpha)-2 Im(M) sin(2 alpha). To become constant
    # in the scaled frame it must be proportional to
    # 1+c^2+(1-c^2)cos(2 alpha). This is an equality of real functions.
    def ratio(c2):
        return Fraction(1-c2,2*(1+c2))
    _require(ratio(1)==0 and ratio(Fraction(1,2))==-ratio(2),
             'canonical and reciprocal scales')
    # Independent Fourier verification for f=cos(3t)+b cos(5t).
    # Fourier coefficients of F are f_k/(i k), those of Z' are f_(k-2).
    # The constants in F,Z cancel by the absent harmonics and closure.
    def moments(b):
        f={k:Fraction(1 if abs(k)==3 else b,2) for k in (-5,-3,3,5)}
        m=-2*sum(f[j]*f[k]/(j*k) for j,k in product(f,repeat=2) if j+k==-2)
        area=2*sum(f[k]**2/(k+2) for k in f)
        _require(m==Fraction(b,15) and area==-Fraction(2,5)-Fraction(2*b*b,21),
                 'integrals divided by pi')
        return m,area
    vals={b:moments(b) for b in range(-2,3)}
    _require(all(a<0 for m,a in vals.values()),'nonzero signed area')
    # Evaluate at b=(21-sqrt(21))/10 and its negative in Q[sqrt(21)].
    # Both signs are realized with exactly the same A, which is nonzero.
    r=(Fraction(21,10),Fraction(-1,10))
    r2=(r[0]*r[0]+21*r[1]*r[1],2*r[0]*r[1])
    area=(-Fraction(2,5)-2*r2[0]/21,-2*r2[1]/21)
    _require(area!=(0,0) and vals[0][0]==0,'separate M=0 from frame test')
    for sign in (-1,1):
        m=tuple(sign*v/15 for v in r)
        canonical=all(x==ratio(2)*a for x,a in zip(m,area))
        reciprocal=all(x==ratio(Fraction(1,2))*a for x,a in zip(m,area))
        _require(canonical==(sign==1) and reciprocal==(sign==-1),'same input flip')
    actual=ratio(scale_sq)
    return {
        'Test whether 6 M + A = 0.': actual==Fraction(-1,6),
        'Test whether 6 M - A = 0.': actual==Fraction(1,6),
        'Test whether M = 0.': actual==0,
    }


_SOLVERS = {
    'hle5-return-cypress': lambda: _return_map(160),
    'hle5-return-alder': lambda: _return_map(320),
    'hle5-caps-marble': lambda: _caps(False),
    'hle5-caps-lime': lambda: _caps(True),
    'hle5-tree-cedar': lambda: _tree(),
    'hle5-delay-russet': lambda: _delay(),
    'hle5-forest-pine': lambda: _forest(),
    'hle5-climb-jade': lambda: _climb(),
    'hle5-sphere-tamarind': lambda: _sphere(),
    'hle5-phase-elm': lambda: _phase(2),
    'hle5-phase-birch': lambda: _phase(Fraction(1,2)),
}

_MARKERS = {
    'hle5-return-cypress': "$m=160$",
    'hle5-return-alder': "$m=320$",
    'hle5-caps-marble': "$\\phi(z)=z^3$",
    'hle5-caps-lime': "$\\phi(z)=|z|^3$",
    'hle5-tree-cedar': "$c_n=1/11$",
    'hle5-delay-russet': "g(u)=u^2\\log^2(e/u)",
    'hle5-forest-pine': "$p=2m^{-10/9}$",
    'hle5-climb-jade': "every sequence of almost optimal unit directions",
    'hle5-sphere-tamarind': "$\\eta=1/4$",
    'hle5-phase-elm': "$c=\\sqrt{2}$",
    'hle5-phase-birch': "$c=1/\\sqrt{2}$",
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
