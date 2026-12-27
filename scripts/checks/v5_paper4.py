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

@lru_cache(None)
def _lifts(prefix):
    a=re.search(r"sent by (\d{7})",prefix)[1]
    g=next(k for k in ("2416305","3601524")if k in prefix)
    def read(s):return tuple(map(int,s))
    def fill(key,rename):
        b,c,d=map(read,key)
        z=read(rename)
        M=[[z,read("2540613"),tuple(range(7))],[z,read(a),b],[z,c,d]]
        # Test on the lifted graph itself, independently of the permutation formula.
        nb={(i,k):{(j,M[i][j][k])for j in range(3)}for i in range(3)for k in range(7)}
        squares=[(u,v)for u,v in combinations(nb,2) if len(nb[u]&nb[v])>1]
        assert all(u[0] and v[0] and all(j for j,_ in nb[u]&nb[v])for u,v in squares)
        components=[]
        for cut in range(3):
            links={}
            for u in nb:
                for j,k in nb[u]:
                    if (j-u[0])%3==cut:continue
                    v=(j+3,k)
                    links.setdefault(u,set()).add(v)
                    links.setdefault(v,set()).add(u)
            assert len(links)==42 and all(len(s)==2 for s in links.values())
            seen=set()
            stack=[(0,0)]
            while stack:
                x=stack.pop()
                if x not in seen:
                    seen.add(x)
                    stack.extend(links[x]-seen)
            components.append(len(seen))
        return len(squares),components
    out={}
    for s in ("2065314, 1023564, 1430625","2056134, 3021465, 1640325","3562041, 3261054, 5204163"):
        key=s.split(", ")
        q,cc=fill(key,g)
        assert (q,cc)==fill(key,"0123456") and q<=1 and cc.count(42)>=2
        out["("+s+")"]=not q and cc==[42]*3
    return out

_rules["assemble_colour_lift"]=_lifts

def _planes(prefix):
    y=range(64)
    def image(rows,x):
        return int("".join(str(bin(x&r).count("1")%2)for r in rows),2)
    def parts(rows,off=0):
        return [{v for v in y if image(rows,v)^off in pair} for pair in ((0,1),(4,6),(3,7),(2,5))]
    lhs=(38,25,50)
    base=parts(lhs,5 if "offset 101" in prefix else 6)
    probes=[{v,v^37,v^19,v^37^19}for v in y]
    out={}
    for key in ("001110, 101001, 101010","001011, 001110, 010110","000111, 001011, 001110"):
        rhs=tuple(int(z,2)for z in key.split(", "))
        other=parts(rhs)
        for ps in (base,other):
            assert all(len(t)==16 for t in ps) and len(set.union(*ps))==64
        assert all(len({image(m,x)for x in y})==32 for m in combinations(lhs+rhs,5))
        doubled=[max(len(t&w)for w in probes)for t in other]
        common=[x for x in y if all(all((v^x)in t for v in t)for t in base+other)]
        assert sorted(doubled)==[1,1,2,2] and common in ([0],[0,60])
        out["("+key+")"]=doubled==[1,2,1,2] and common==[0]
    return out

_rules["assemble_affine_windows"]=lru_cache(None)(_planes)


def _twists(prefix):
    def mul(a,b):
        c=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):c[i+j]+=x*y
        return tuple(c)
    def diff(a):return tuple(i*x for i,x in enumerate(a) if i)
    out={}
    for key,F,G,H in [
        ("(6−8t−7t², 2+t, 5+3t−23t²)",(6,-8,-7),(2,1),(5,3,-23)),
        ("(3+2t−13t², 1+2t, 2+6t−18t²)",(3,2,-13),(1,2),(2,6,-18)),
        ("(3+2t−14t², 1+2t, 3+4t−18t²)",(3,2,-14),(1,2),(3,4,-18))]:
        M=(0,0,1,-2,1)
        L=mul(M,(0,1,-1))
        f,g,h=mul(M,F),mul(L,G),mul(L,H)
        assert all(z[0]==0 and sum(z)==0 for r in (f,g,h) for z in (r,diff(r)))
        assert 2*sum(map(abs,F))+sum(map(abs,G+H))<180 and any(g)
        zero=sum(Fraction(x,i+1)for i,x in enumerate(h))==0
        assert zero or f==diff(g)
        out[key]=zero and f==diff(g)
    return out

_rules["assemble_twist_support"]=_twists

@lru_cache(None)
def _balls(prefix):
    palette=([100+i*i for i in range(1,10)]if "k²" in prefix else [100+10*i for i in range(1,10)])
    assert len(set(palette))==9 and 2*min(palette)>max(palette)
    out={}
    for key in ("05123, 43012","05132, 41320","01532, 41302"):
        rows=[list(map(int,r))for r in ["43125","43052","30154","01245",*key.split(", ")]]
        assert all(len({rows[t].index(u)<rows[t].index(v) for t,u,v in [(i,j,k),(j,k,i),(k,i,j)]})==2
                   for i,j,k in combinations(range(6),3))
        profile=[len({frozenset((i,*r[:k]))for i,r in enumerate(rows)})for k in range(1,5)]
        assert profile[:3]==[5,6,4]
        pending=[r[:]for r in rows]
        lengths={}
        for d in palette:
            layer=[(i,j)for i,j in combinations(range(6),2)if pending[i][:1]==[j] and pending[j][:1]==[i]]
            for i,j in layer:
                lengths[i,j]=lengths[j,i]=d
                pending[i].pop(0)
                pending[j].pop(0)
        if any(pending):
            # A strict cycle remains regardless of choices of tied distances.
            assert rows[3].index(4)<rows[3].index(5) and rows[5].index(3)<rows[5].index(2)
            assert rows[2].index(5)<rows[2].index(4) and rows[4].index(2)<rows[4].index(3)
        else:
            assert set(lengths.values())==set(palette)
            assert all(sorted(r,key=lambda j:lengths[i,j])==r for i,r in enumerate(rows))
        out["("+key+")"]=not any(pending) and sum(profile)==19
    return out

_rules["assemble_ball_orders"]=_balls


@lru_cache(None)
def _circuit(prefix):
    out={}
    for code in ("20361475","23405671","20415673"):
        edges=[(int(i),8+int(j)) for a,b in zip(("05","17","24","36"),("13","26","07","45"))
               for i in a for j in b]+[(i,8+int(j))for i,j in enumerate(code)]
        assert len(set(edges))==24
        col=(0,11 if "voter 03" in prefix else 9)
        table=[tuple(int((v in e)^(e==col))for e in edges)for v in range(16)]
        assert len(set(table))==16 and all(sum(x[:8])==sum(x[8:])for x in zip(*table))
        adj=[{t for e in edges if v in e for t in e if t!=v}for v in range(16)]
        assert all(len(a)==3 for a in adj)
        def assign(support):
            z={0:0}
            stack=[0]
            while stack:
                x=stack.pop()
                for y in adj[x]:
                    h=int((min(x,y),max(x,y))in support)-z[x]
                    if y in z:
                        if z[y]!=h:return None
                    else:
                        z[y]=h
                        stack.append(y)
            return z
        unique=len(assign(()))==16
        extra=[]
        if unique:
            for triples in combinations(edges,3):
                z=assign(triples)
                if z is None:continue
                assert sum(z.values())==1
                pt=tuple(int((e in triples)^(e==col))for e in edges)
                if pt not in table:extra.append(pt)
            if extra:
                assert tuple(int((e in ((0,9),(5,9),(1,8)))^(e==col))for e in edges) in extra
        else:
            assert set(assign(()))=={0,1,5,7,9,10,11,14}
        out[code]=unique and not extra
    return out

_rules["assemble_tie_columns"]=_circuit
