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

def _partition(s):
    return tuple(sum(1<<j for j,y in enumerate(s) if y == x) for x in s)


def _incompatible(x,y):
    return any(bool(x[i]&y[j]) != bool(y[i]&x[j]) for i,j in combinations(range(8),2))


@lru_cache(None)
def _priority(retain):
    S=dict(zip("RSTUV",map(_partition,("00111000","00110011","00010010","01000011","01000110"))))
    goals=list(map(_partition,"01232041 01222314 01232140 01230142 01234567 01234156 01230456".split()))
    assert {a+b for a,b in combinations(S,2) if _incompatible(S[a],S[b])}=={"RU","RV","ST"}

    def choose(order,i):
        p=order[i]
        for q in order[:i]:
            if _incompatible(q,order[i]):
                p=tuple(a&b for a,b in zip(p,q))
        return p

    def reachable(order,new,k):
        found={new}
        if not k:
            return found
        if retain:
            possibilities=[order[:i]+(new,)+order[i:] for i in range(len(order)+1)]
            for p in possibilities:
                for i in range(len(p)):
                    extra=choose(p,i)
                    if extra not in p:
                        found.update(reachable(p,extra,k-1))
        else:
            present=order+(new,)
            extras=set()
            # Every incompatible subset can precede the receiver in some total order.
            for p in present:
                choices={p}
                for q in present:
                    if _incompatible(p,q):
                        choices.update({tuple(a&b for a,b in zip(z,q)) for z in choices})
                extras.update(choices)
            for extra in extras.difference(present):
                found.update(reachable(present,extra,k-1))
        return found

    sets={}
    for key,r,first,saved,reset in [
        ("USRTV","R","01222011",("25","2456"),("125","123456")),
        ("UTRSV","V","01222110",("23","123456"),("236","123456")),
        ("URVST","T","00120021",("46","24567"),("246","1234567")),
    ]:
        order=tuple(S[c] for c in key)
        new=choose(order,key.index(r))
        assert new not in order and new not in goals and new == _partition(first)
        assert len(set(new))==3
        for k,want in enumerate(saved if retain else reset,1):
            found=reachable(order,new,k)
            ids="".join(str(i+1) for i,p in enumerate(goals) if p in found)
            assert ids==want
        sets[f"Order {' '.join(key)} and refine {r}."]=len(ids)
    return {key:value==max(sets.values()) for key,value in sets.items()}


def _priority_test(prefix):
    assert ("must be retained" in prefix) ^ ("may be changed" in prefix)
    assert "R = 00111000" in prefix and "01234156" in prefix
    return _priority("must be retained" in prefix)


@lru_cache(None)
def _tight(early):
    universe=set("".join(t)for t in combinations("1234567",3))
    def edge_set(w):
        u=w+w[:2]
        return frozenset("".join(sorted(u[j:j+3]))for j in range(7))

    cycles={edge_set("1"+"".join(t)):"1"+"".join(t) for t in permutations("234567") if t[0]<t[-1]}
    assert len(cycles)==360
    first=edge_set("1234567")
    requests=[{a,b}for a,b in (("157","347"),("145","346"),("125","145"),("346","347"),("137","346"),("125","137"))]
    scores={}
    for word,expected,late,third in (
        ("1352674", "123456",4,"1247356"),
        ("1247536", "2456",2,"1437256"),
        ("1263574", "13456",5,"1532746")):
        root=edge_set(word)
        assert not root&first and not set.union(*requests)&(first|root)
        left=universe-first-root
        pool=[q for q in cycles if q<=left]
        assert len(pool)==36
        # Enumerate ordered completions, independently of the least-edge argument.
        ways=[(x,y,z)for x,y,z in permutations(pool,3) if x|y|z==left]
        assert len(ways)==60 and len({x for x,y,z in ways})==22
        coverage={}
        for x,y,z in ways:
            coverage.setdefault(cycles[x],set()).update(str(i+1)for i,q in enumerate(requests)if q<=z)
        attainable=set.union(*coverage.values())
        assert "".join(sorted(attainable))==expected
        assert max(map(len,coverage.values()))==len(coverage[third])==late
        if word=="1352674":
            witness={edge_set(w)for w in ("1263475","1463725","1524637","1257436")}
            assert witness <= {z for x,y,z in ways}
            assert all(any(q<=z for z in witness) for q in requests)
        if word=="1263574":
            assert all(tuple(map(edge_set,(third,x,y))) in ways for x,y in (("1526437","1367254"),("1437625","1364257")))
            assert coverage[third]==set("13456")
            witness={edge_set(w)for w in ("1526437","1367254","1437625","1364257")}
            assert {str(i+1)for i,q in enumerate(requests)if any(q<=z for z in witness)}==coverage[third]
            assert max(sum(q<=z for q in requests) for x,y,z in ways)<5
        scores[f"Record cycle {word}."]=len(attainable) if early else max(map(len,coverage.values()))
    return {key:value==max(scores.values()) for key,value in scores.items()}


def _tight_test(prefix):
    assert ("after cycle two" in prefix) ^ ("after cycle three" in prefix)
    assert "1234567" in prefix and "157 with 347" in prefix
    return _tight("after cycle two" in prefix)


_rules.update({"priority-propagation":_priority_test,"tight-cycle-request":_tight_test})


@lru_cache(None)
def _mixture(horizon):
    rows=(("4140353","4645015"),("6222355","6006325"),("2263103","3632120"))
    def apply(word,f):
        return "".join(f[int(i)]for i in word)
    def children(S,r):
        return tuple("".join(sorted(set(apply(S,f))))for f in rows[r])
    word=apply(apply("3512012",rows[0][0]),rows[2][0])
    assert word=="2021121"
    assert apply("331",rows[1][0])=="222"
    start="".join(sorted(set(word)))
    assert start=="012"
    @lru_cache(None)
    def value(S,k):
        return max(scores(S,k)) if k else int(S=="6")
    def scores(S,k):
        return tuple(sum(value(y,k-1)for y in children(S,i))for i in range(3))
    def no_feedback(S,moves):
        if not moves:
            return int(S=="6")
        return sum(no_feedback(x,moves[1:])for x in children(S,moves[0]))
    assert [value(i,2)for i in "0123456"]==[2,3,3,2,3,3,3]
    assert [value(a+b,2)for a,b in combinations("0123456",2)]==[1,1,0,0,0,1,3,1,1,0,0,1,1,0,1,1,2,1,0,1,1]
    assert children("12",1)==("2","0") and scores("12",2)[1]==3
    assert [scores(start,k)for k in range(1,6)]==[(0,0,0),(0,0,0),(2,2,2),(7,3,4),(16,16,20)]
    opt=scores(start,horizon)
    best=opt.index(max(opt))
    child_scores=[scores(S,horizon-1)for S in children(start,best)]
    assert all(sum(col)<max(opt) for col in zip(*child_scores)) # no common optimal response
    fixed=[max(no_feedback(start,(i,)+m)for m in product(range(3),repeat=horizon-1))for i in range(3)]
    if horizon==4:
        assert fixed==[2,2,3] and child_scores==[(2,1,3),(2,4,2)]
    else:
        assert fixed==[10,11,11] and child_scores==[(8,4,7),(10,5,12)]
    return {f"Use row {row}.":v==max(opt) for row,v in zip(("I","II","III"),opt)}


def _mixture_test(prefix):
    assert "3512012" in prefix and "4140353 and then 2263103" in prefix
    assert all(t in prefix for t in ("4140353","4645015","6222355","6006325","2263103","3632120"))
    horizon=re.search(r"There are (four|five) further updates",prefix).group(1)
    return _mixture(4 if horizon=="four" else 5)


_rules["common-map-control"]=_mixture_test


@lru_cache(None)
def _descents(code,reverse):
    def inverse(x):
        return "".join(str(1+x.index(j))for j in "123456789")
    def desc(x):
        return {i for i in range(1,9)if x[i-1]>x[i]}
    def inversion_count(x):
        return sum(a>b for a,b in combinations(x,2))
    def options(x):
        w=list(x)
        for i in desc(x)&desc(inverse(x)):
            w[i-1],w[i]=w[i],w[i-1]
            a="".join(w)
            w[i-1],w[i]=w[i],w[i-1]
            b=x.translate(str.maketrans(str(i)+str(i+1),str(i+1)+str(i)))
            assert inversion_count(a)==inversion_count(b)==inversion_count(x)-1
            yield i,(a,b)
    # Decode by sorting values using the recorded pairwise comparisons.
    ranks=Counter()
    for (a,b),bit in zip(combinations("123456789",2),code.replace(" ","")):
        ranks[a if bit=="1" else b]+=1
    root="".join(sorted("123456789",key=ranks.__getitem__))
    assert root=="387654921" and inverse(root)=="981654327"
    assert inversion_count(root)==25
    first=dict(options(root))
    assert set(first)=={2,4,5,7} and set(first[4])==set(first[5])
    @lru_cache(None)
    def can(w,d):
        # Search feasibility at fixed height, without minimizing over tree sizes.
        if len(desc(inverse(w) if reverse else w))<=4:
            return True
        return d>0 and any(can(u,d-1)and can(v,d-1)for i,(u,v)in options(w))
    def minimum(x):
        return next(h for h in range(6) if can(x,h))
    heights={i:tuple(map(minimum,first[i])) for i in (2,4,7)}
    assert list(heights.values())==([(1,3),(4,4),(4,1)] if reverse else [(1,4),(4,4),(3,1)])
    assert not can(root,3) and can(root,4)
    result={}
    for i,(a,b) in heights.items():
        result[f"Choose index {i}."]=max(a,b)==3
        if max(a,b)==3:
            continuation=[{j for j,(u,v)in options(x)if can(u,2)and can(v,2)}for x in first[i]]
            assert continuation==([{4,5},{3}] if reverse else [{6},{4,5}])
        for x,h in zip(first[i],(a,b)):
            if x in ("287654931","387654291"):
                scores={j:1+max(minimum(u),minimum(v))for j,(u,v) in options(x)}
                if x=="287654931":
                    assert scores=={3:(3 if reverse else 4),4:4,5:4,7:4}
                else:
                    assert scores=={2:4,4:4,5:4,6:(4 if reverse else 3)}
    return result


def _descent_test(prefix):
    code="11111111 1111111 000000 11110 1110 110 10 0"
    assert code in prefix
    assert ("the current one-line word w" in prefix)^("the current inverse word p" in prefix)
    return _descents(code,"the current inverse word p" in prefix)


_rules["descent-induction"]=_descent_test


@lru_cache(None)
def _parity(rest):
    words=("238417","12584","342617","653742")
    E=[tuple("".join(sorted((c,z[j-1])))for j,c in enumerate(z))for z in words]
    assert [x for x in E[1] if not set("14")&set(x)]==["25","58"]
    all_labels="12345678"
    selections=list(product(*E))
    def counts(x):
        return Counter("".join(x))
    perfect={x for x in selections if counts(x)==Counter(all_labels)}
    assert len(perfect)==10
    assert [sum(x[0]==e for x in perfect)for e in ("23","38","48","14","17","27")]==[2,1,2,2,2,1]
    goal={x for x in perfect if x[0]in ("38","14")}
    assert len(goal)==3
    root=("27","48","16","35")
    assert root in perfect-goal
    paths={}
    for z in all_labels:
        # Independently build the degree-one/two graph for this missing label.
        valid={x for x in selections if set(all_labels)-{z}<=set("".join(x))}
        graph={}
        for x in valid:
            c=counts(x)
            mark=z if x in perfect else next(a for a in c if c[a]==2)
            neighbors=set()
            for i,edge in enumerate(x):
                if mark not in edge:
                    continue
                keep=next(a for a in edge if a!=mark)
                for new in E[i]:
                    if new!=edge and keep in new:
                        neighbors.add(x[:i]+(new,)+x[i+1:])
            assert len(neighbors)==(1 if x in perfect else 2) and neighbors<=valid
            graph[x]=neighbors
        for x in valid:
            assert all(x in graph[y]for y in graph[x])
        for x in perfect:
            seen=[x]
            while len(seen)==1 or seen[-1] not in perfect:
                new,=graph[seen[-1]]-set(seen)
                seen.append(new)
            paths[x,z]=seen[1:]
        for x in perfect:
            y=paths[x,z][-1]
            assert x!=y and paths[y,z][-1]==x
    assert paths[("48","12","37","56"),"6"]==[
        ("48","12","37","35"),("48","12","17","35"),("48","25","17","35"),
        ("48","25","17","37"),("48","25","16","37")]
    def ends(x,i):
        return tuple(paths[x,z][-1]for z in x[i])
    I=range(4)
    u,v,w=(("23","58","16","47"),("23","48","17","56"),("17","48","26","35"))
    assert [ends(root,i) for i in I]==[(w,v),(u,w),(w,v),(v,u)]
    assert goal.isdisjoint((u,v,w))
    @lru_cache(None)
    def can(x,last,d):
        return x in goal or (d>0 and any(
            all(can(y,i,d-1)for y in ends(x,i))for i in I if not rest or i!=last))
    def bound(x,last):
        return next(h for h in range(8) if can(x,last,h))
    def fixed(x,i):
        return 1+max(bound(y,i) for y in ends(x,i))
    tab=[[bound(x,i) for i in I]for x in (u,v,w)]
    costs=[fixed(root,i)for i in I]
    if rest:
        assert tab==[[1]*4,[3,5,3,3],[5]*4] and costs==[6,6,6,4]
        assert [fixed(v,i)for i in range(3)]==[5,3,5]
        assert [fixed(u,i)for i in range(3)]==[1,5,1]
        assert ("17","58","34","26")in ends(w,3)
    else:
        assert tab==[[1]*4,[3]*4,[2]*4] and costs==[4,3,4,4]
        assert [fixed(u,i)for i in I]==[1,4,1,4]
        assert [fixed(w,i)for i in I]==[4,4,4,2]
    assert min(costs)==bound(root,-1)
    return {f"Prescribe index {i+1}.":costs[i]==min(costs)for i in (0,1,3)}


def _parity_test(prefix):
    assert all(t in prefix for t in ("238417","12584","342617","653742","27 48 16 35","38 or 14"))
    assert ("may be prescribed again" in prefix)^("may not be prescribed again" in prefix)
    return _parity("may not be prescribed again" in prefix)


_rules["parity-path-induction"]=_parity_test


@lru_cache(None)
def _aggregate():
    # For x=2a or 2a+1, encode the polynomial N(x) by its values
    # at a=1,2,3. The resulting identity of quadratics holds for all a.
    N=lambda x:x*x//4
    for parity in (0,1):
        assert all(N(x)-N(x-2)==x-1 for x in (2*a+parity for a in (1,2,3)))
    # One matched pair with t vertices left loses at most 1+(t-2)
    # edges. Its two weights enter the total only once. For every m
    # disjoint deletions sum(K+t-1) telescopes, including m=0.
    for k,n in product(range(10),repeat=2):
        for m in range(n//2+1):
            assert sum(k+n-2*j-1 for j in range(m))==N(k+n)-N(k+n-2*m)

    def witness(weights,edges,k,r,independent_max):
        V=range(len(weights))
        E={tuple(sorted(e)) for e in edges}
        assert all(sum(e in E for e in combinations(I,2))<=2 for I in combinations(V,3))
        reach={0}
        for _ in V:
            reach.update(y for x,y in E if x in reach)
            reach.update(x for x,y in E if y in reach)
        assert len(reach)==len(weights)
        def independent(T):
            return all(e not in E for e in combinations(sorted(T),2))
        q=[max((sum(weights[x]for x in T)for T in combinations(V,d)if independent(T)),default=None)
           for d in range(len(weights)+1)]
        assert [a for a in q if a is not None]==independent_max
        assert all(w is None or r+w<=N(k+d) for d,w in enumerate(q))
        assert r+sum(weights)+len(E)==N(k+len(weights))+1
        margins={(a,b):weights[a]+weights[b]-k for a,b in E}
        def maximal(M):
            covered={a for e in M for a in e}
            return len(covered)==2*len(M)and independent(set(V)-covered)
        one=any(sum(margins[e]for e in M)<=0 for t in range(len(weights)//2+1)
                for M in combinations(E,t)if maximal(M))
        avg=sum(margins.values())<=0
        incident=all(min(v for e,v in margins.items() if x in e)<=0 for x in V)
        return one,avg,incident
    errors=[
        witness([14,14,1,9,9,9,9],[(0,1),(1,2),(2,3),(2,4),(2,5),(2,6)],14,40,[0,14,23,32,41,50]),
        witness([0,2,2,0,2,2],list(product(range(3),range(3,6))),2,0,[0,2,4,4])]
    assert errors==[(False,True,False),(False,False,True)]
    # The first route has the general deletion proof above, the others
    # have counterexamples. Finite testing alone is not a universal proof.
    return {s:not any(c) for s,c in zip((
        "For some maximal matching M, the sum of s(u)+s(v) over its edges uv is at most K times |M|.",
        "Over the whole edge set E, the sum of s(u)+s(v) over its edges uv is at most K times |E|.",
        "For every nonisolated vertex u there is an incident edge uv for which s(u)+s(v) is at most K."),zip(*errors))}


def _aggregate_test(prefix):
    assert "R + sum_{u in I} s(u) <= N(K+|I|)" in prefix
    return _aggregate()


@lru_cache(None)
def _incidence():
    labels="12345678"
    def mask(row):
        return sum(1<<(int(c)-1)for c in row)
    cycle=[mask(labels[i]+labels[i-1]) for i in range(8)]
    choices=[m for m in map(mask,combinations(labels,3))if all(e&m!=e for e in cycle)]
    assert len(choices)==16
    forced="7567813"
    assert all((6+t)**2//4==9+3*t+t*t//4 for t in range(9))
    evidence=list(map(mask,"246 137 258 146 257 368 147 358".split()))
    assert all(x in choices and not x&evidence[i-1]for i,x in enumerate(evidence))
    assert all(evidence[i+1]&mask(c) for i,c in enumerate(forced))
    assert all(sum(bool(r&mask(c))for r in evidence)==3 for c in labels)
    def count(word,adjacency,columns):
        first=mask(word)
        @lru_cache(None)
        def C(i,prev,totals):
            if i==7:
                return int(not adjacency or not (prev&first))
            res=0
            for z in choices:
                if not (z&mask(forced[i])) or (adjacency and z&prev):
                    continue
                new=tuple(t+bool(z&(1<<j))for j,t in enumerate(totals))
                if columns and max(new)>3:
                    continue
                res+=C(i+1,z,new if columns else ())
            return res
        return C(0,first,tuple(int(c in word) for c in labels) if columns else ())
    result={}
    for w,expected in [("248",(0,1,503)),("246",(2,7,503)),("468",(0,1,397))]:
        assert not set(w)&set("73") and mask(w)in choices
        tab=tuple(count(w,a,b)for a,b in ((True,True),(True,False),(False,True)))
        assert tab==expected
        if not tab[0]:
            rows=[w]+["137","258","136","247","358","146","357"]
            assert all(mask(r)in choices and not set(r)&set(rows[i-1]) for i,r in enumerate(rows))
            assert all(c in r for c,r in zip(forced,rows[1:]))
            assert Counter("".join(rows))["3"]==4
        result[f"Use terminals {','.join(w)}."]=tab[0]>0
    return result


def _incidence_test(prefix):
    assert "7,5,6,7,8,1,3" in prefix
    return _incidence()


_rules.update({"track-aggregate":_aggregate_test,"track-mixed-degree":_incidence_test})


def _dihedral_product(x,y):
    def group(a,b,m):
        return ((a[0]+(-1 if a[1] else 1)*b[0])%m,a[1]^b[1])
    return (x[0]+y[0])%9,group(x[1],y[1],9),group(x[2],y[2],15)


_unit=(0,(0,0),(0,0))


def _dihedral_power(x,k):
    a=_unit
    for i in range(k):
        a=_dihedral_product(a,x)
    return a


def _dihedral_order(x):
    a=_unit
    for k in range(1,91):
        a=_dihedral_product(a,x)
        if a==_unit:
            return k
    raise AssertionError("Unrecognized order")


def _even_group(x,y,c):
    times=_dihedral_product
    assert tuple(map(_dihedral_order,(x,y,c)))==(2,18,2)
    z=times(x,y)
    if times(c,z)!=times(z,c):
        return frozenset()
    gens=(x,y,times(times(c,x),c),times(times(c,y),c))
    H={_unit}
    queue=[_unit]
    while queue:
        u=queue.pop()
        for g in gens:
            v=times(u,g)
            if v not in H:
                H.add(v)
                queue.append(v)
    return frozenset(H)


def _images(a,b,d,h,f,cyclic=1):
    return ((0,(a,1),(b,1)),(cyclic,(d,0),(h,1)),(0,(f,1),(0,0)))


@lru_cache(None)
def _projections():
    from math import gcd
    order=9*18*30
    # A sign lift conjugates each rotation to itself or its inverse.
    # For generators of either odd rotation group, the commutator in
    # the reflected coordinate has exponent -2 times that generator.
    # Check all possible exponents. Powers 2 and 9 separate C9 and signs.
    for m in (9,15):
        assert all(gcd(-2*j,m)==1 for j in range(m)if gcd(j,m)==1)
    assert {(2*j)%9 for j in range(9)}==set(range(9))
    assert (9%2,9%9)==(1,0)
    # Compute the pure commutators for every pair of possible generator
    # exponents. Translation components of the lifts cancel identically.
    times=_dihedral_product
    for a,b in product(range(9),range(15)):
        if gcd(a,9)>1 or gcd(b,15)>1:
            continue
        h=(4,(a,0),(b,0))
        for g,order1 in [((0,(1,1),(0,0)),9),((0,(0,0),(1,1)),15)]:
            u=times(times(times(g,h),g),_dihedral_power(h,44))
            assert _dihedral_order(u)==order1 and u[0]==0
            assert (u[2] if order1==9 else u[1])==(0,0)
    def test(X):
        H=_even_group(*X)
        full=len(H)==order
        cyc=len({h[0]for h in H})==9
        signs=len({(u[1],v[1])for a,u,v in H})==4
        both=len({h[1]for h in H})==18 and len({h[2]for h in H})==30
        def component_order(x,m):
            return 2 if x[1]else m//gcd(m,x[0])
        witness=any(component_order(u,9)==9 and component_order(v,15)==15 for _,u,v in H)
        joint=any(_dihedral_order((0,u,v))==45 for _,u,v in H)
        return full,cyc,[both and witness,signs and witness,signs and joint]
    diagonal=((0,(0,1),(0,1)),(1,(0,1),(1,1)),(0,(1,1),(0,0)))
    missing=_images(0,0,1,3,8)
    good=_images(0,0,1,1,8)
    errors=[test(diagonal),test(missing)]
    assert errors==[(False,True,[True,False,False]),(False,True,[False,False,True])]
    assert test(good)==(True,True,[True,True,True])
    assert test(_images(0,0,1,1,8,0))==(False,False,[True,True,True])
    return {text:not any(bad) for text,bad in zip((
        "H projects onto each dihedral factor separately and contains an element with dihedral component orders 9 and 15.",
        "H maps onto the four sign pairs and contains an element with dihedral component orders 9 and 15.",
        "H maps onto the four sign pairs and contains an element of order 45 after projection to the dihedral product."),
        zip(*(t[2]for t in errors)))}


def _projection_test(prefix):
    assert "the projection of H onto C9 is surjective" in prefix
    return _projections()


@lru_cache(None)
def _catalog():
    from math import gcd
    X=[(0,8),(3,4),(5,13),(8,3),(6,12),(2,11)]
    Y=[(0,1),(1,13),(4,4),(2,6),(6,11),(5,10)]
    scores={}
    for f in (0,2,8):
        tab={}
        for i,(a,b) in enumerate(X,1):
            for j,(d,h)in enumerate(Y,1):
                H=_even_group(*_images(a,b,d,h,f))
                assert bool(H)==((a-d-f)%9==0)
                if not H:
                    continue
                first=len({z[1]for z in H})==18
                second=len({z[2]for z in H})==30
                entire=len(H)==9*18*30
                assert first==(gcd(d,9)==1)and second==(gcd(b-h,15)==1)
                assert entire==(first and second)
                tab[i,j]=(first,second,entire)
        assert len(tab)==4
        first,second,whole=[sum(c)for c in zip(*tab.values())]
        assert first==second==2
        if whole:
            assert whole==1 and tab[5,3][-1]
        scores[f"Take f={f}."]=whole==1
    return scores


def _catalog_test(prefix):
    assert all(x in prefix for x in ("(6,12)","(4,4)","c=(0,F_f,I)"))
    return _catalog()


_rules.update({"surface-projection":_projection_test,"surface-incidence":_catalog_test})


@lru_cache(None)
def _regularization():
    # Encode lambda=o(eps^a) as (a,True), big-O by (a,False).
    # delta/lambda has analogous exponent b. The bounds in the proof
    # have exponents a+b, 3a/2, and b. Equality needs strict little-o.
    def enough(power,strict,goal):
        return power>goal or (power==goal and strict)
    def proves(a,strict,b):
        return enough(a+b,True,3) and enough(Fraction(3*a,2),strict,3) and enough(b,True,2)
    def admits(a,strict,b,p,q):
        return (p>a or (p==a and not strict)) and q>p+b
    # Exact certificates at two boundary rates. For all 0<t<1,
    # x^3+3t^2(1-x) minus its value at t is (x-t)^2(x+2t)>=0.
    # Expanding checks all coefficients as a polynomial in x.
    for i in (2,5,40):
        t=Fraction(1,i)
        L=3*t**2
        assert (2*t**3,-3*t**2,0,1)==(3*t**2-t**3-L*(1-t),-L,0,1)
        assert t**3/t**3==1
        # On g=0,f=x the residual at x=1 is lambda.
        L=t**4
        probability=t**2
        assert L*probability==t**6 and probability/t**2==1
        # Without the diameter restriction, even the passing schedules
        # lambda=t^3, delta=t^6 admit X=1/t with probability t^4.
        assert t**3*t**4/t==t**6 and t**4*(1/t)**2==t**2
    result={}
    for a,strict,b in ((2,True,2),(2,False,3),(3,True,1)):
        valid=proves(a,strict,b)
        fails=any(admits(a,strict,b,p,6)for p in (2,4))
        assert valid!=fails
        op="o" if strict else "O"
        rate=f"eps^{b}" if b!=1 else "eps"
        result[f"Require lambda={op}(eps^{a}) and delta=o(lambda {rate})."]=valid
    return result


def _regularization_test(prefix):
    assert "diameter of D is at most one" in prefix
    return _regularization()


_rules["bilevel-moment"]=_regularization_test


@lru_cache(None)
def _truncation():
    # Fractions below any fixed intermediate threshold yield an
    # intersection by the union bound for all sufficiently late m.
    given=Fraction(2,5)
    threshold=Fraction(9,20)
    margin=1-2*threshold
    power=1-Fraction(5,2)/3
    uniform=given<threshold and margin>0 and power>0
    # Boundary: bad fractions exactly one half need not leave a trial.
    assert not (set(range(2)) - {0} - {1})
    def dyadic(t):
        return (t.bit_length()-1)%2
    def indicator(j,t,I,active):
        # Use k=4 so k^(3/2) and both quotient powers are exact.
        return (64 if j==0 else 8) if I==t and active==j else 0
    def verify(t,side,lower):
        # D_j is the positive p_j-th root of 1+the supremum.
        # Every fixed index I supports an error only at t=I.
        errors=[indicator(j,t,t,side)for j in (0,1)]
        assert all(indicator(j,t,t+1,side)==0 for j in (0,1))
        assert all(err==0 or err>1 for err in errors)
        assert (max(errors)>0)==(side is not None)
        # D_1^3=1+errors[0] is bounded by 4^(5/2)+errors[0].
        # D_2^(3/2)=1+errors[1] attains the permitted upper bound.
        return lower<=1 or 1+errors[0]>=lower**3 or (1+errors[1])**2>=lower**3
    no_shared_trial=True
    free_depth=True
    for r in range(10):
        m=2**r
        for t in range(m,2*m):
            # The inactive side has no exceptional trials on this block.
            assert dyadic(t)==r%2
            no_shared_trial&=verify(t,dyadic(t),4)
            for N in (1,m,2*m,3*m):
                side=0 if t>=N else None
                if N>=2*m:
                    assert side is None
                free_depth&=verify(t,side,4 if t>=N else 1)
    # Algebraic counterpatterns hold at every k by scaling nonzero
    # errors to k^(p_j), ensuring D_j >= k where a side is active.
    return {
        "For each k, arbitrarily large N satisfy limsup over m of b_j(k,N,m) at most 2/5 for both j.":uniform,
        "For each k, all sufficiently large N satisfy liminf over m of b_j(k,N,m) equal to zero for both j.":not no_shared_trial,
        "For each k and all sufficiently large m, arbitrarily large N satisfy b_j(k,N,m) equal to zero for both j.":not free_depth,
    }


def _truncation_test(prefix):
    assert "L>=k whenever t>=T(k,N)" in prefix and "D_2" in prefix
    return _truncation()


_rules["quotient-perturbation"]=_truncation_test
