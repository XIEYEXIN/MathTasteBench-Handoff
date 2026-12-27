"""Mathematical certificates for the second Lean question draft.

Each action map is keyed by the actual option text. A positive result needs
a verified continuation, not just failure to locate a counterexample.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from functools import lru_cache
from fractions import Fraction as F
from math import factorial, comb, gcd

@lru_cache(None)
def _projection(col):
    S=[frozenset(map(int,s)) for s in ['35','02','46','56','23','14','26']]
    all_labels=frozenset(range(7))
    shifts=frozenset(range(4))
    def Z(I,r):
        return frozenset().union(*(S[(i+r)%7]for i in I))
    V={r:{frozenset(t)for t in combinations(all_labels,4)if len(Z(t,r))==7}for r in shifts}
    assert V[0]=={frozenset(map(int,t))for t in ['0125','0135','1345','0156']}
    assert not set.intersection(*V.values())
    assert not any(all(len(Z(I,r))==7 for r in shifts)for I in combinations(all_labels,6))
    assert {''.join(map(str,p))for p in combinations(range(7),2)
            if all(any(set(p)<=v for v in V[r])for r in shifts)}=={'34','05','45','56'}
    def reports(I,R):
        replies=defaultdict(set)
        for r in R:
            zeros=Z(I,r)
            replies[7-len(zeros),None if len(I)==1 else col in zeros].add(r)
        return {reply:frozenset(group) for reply,group in replies.items()}
    def after(I,R,x,d):
        J=I|{x}
        return all(win(J,r,d-1) for r in reports(J,R).values())
    @lru_cache(None)
    def win(I,R,d):
        if all(len(Z(I,r))==7 for r in R):
            return True
        return d>0 and any(after(I,R,x,d)for x in all_labels-I)
    steps={}
    for x in [6,3,4]:
        assert reports({x},shifts)=={(5,None):shifts}
        steps[x]=next(d for d in range(3,8)if after(frozenset(),shifts,x,d))
    assert tuple(steps.values())==((4,5,5) if col==0 else (5,5,4))
    # Directly execute the winning policy, including all final observations.
    first,more=((6,{False:(0,1,4),True:(4,2,3)})if col==0 else
                (4,{False:(3,1,2),True:(6,0,3)}))
    for (_,tested),R in reports({first,5},shifts).items():
        idx,y,z=more[tested]
        J={first,5,idx}
        for (rank,_),r in reports(J,R).items():
            assert rank in [1,2] and J|{y if rank==1 else z} in V[next(iter(r))]
            assert all(J|{y if rank==1 else z}in V[i]for i in r)
    for I in [{3,4},{3,4,5}]:
        assert len(reports(I,[0,2]))==1
    return {f'Multiply by A{str(i).translate(str.maketrans("346","₃₄₆"))}.':d<=4
            for i,d in steps.items()}

@lru_cache(None)

def _insertion(marker):
    edges=[(0,2),(2,3),(2,4),(1,3),(1,5)]
    labels=tuple(range(6))
    orders=tuple(p for p in permutations(labels)if all(p[i]<p[j]for i,j in edges))
    assert len(orders)==26
    def split(U,i,I):
        G=defaultdict(list)
        for p in U:
            G[tuple(x for x in I if p[x]<p[i])].append(p)
        return {s:tuple(t)for s,t in G.items()}
    def moves(U,L,x,q,h):
        I=tuple(i for i in labels if L[i])
        child={}
        for s,T in split(U,x,I).items():
            choices=[]
            # All established consecutive gaps already suffice in every order.
            # Only the two gaps adjacent to x need to be checked.
            left=max(s,key=L.__getitem__)if s else None
            r=[i for i in I if i not in s]
            right=min(r,key=L.__getitem__)if r else None
            low=max((L[left] if s else 0)+p[x]-(p[left] if s else -1)for p in T)
            high=min((L[right] if r else q+1)+p[x]-(p[right] if r else 6)for p in T)
            for j in range(low,high+1):
                L2=L[:x]+(j,)+L[x+1:]
                groups=split(T,marker,labels).values() if len(I)==1 else [T]
                if all(viable(B,L2,q,h-1)for B in groups):
                    choices.append(j)
            child[s]=choices
        return child
    @lru_cache(None)
    def viable(U,L,q,h):
        if h==0 or L.count(0)<=1 or len(U)==1:
            return True
        return any(all(moves(U,L,x,q,h).values())for x in labels if not L[x])
    start=(0,)*6
    def first(q,h):
        return tuple(moves(orders,start,x,q,h)[()]for x in [4,5,2])
    assert first(12,4)==(([8,9],[7,8],[4,5,6])if marker==1 else([9],[8],[5,6,7]))
    best=first(12,5)
    assert best==first(12,6)
    if marker==1:
        assert best==([],[7],[])
        assert moves(orders,(0,0,0,0,0,7),3,12,5)=={():[5],(5,):[11]}
        for T in split(orders,3,(5,)).values():
            assert set(split(T,1,labels))=={(),(0,),(0,2),(0,2,4)}
    else:
        assert best==([],[],[6])
        assert moves(orders,(0,0,6,0,0,0),0,12,5)=={():[3]}
        assert {p[3:]:len(U)for p,U in split(orders,3,labels).items()}=={
            ():6,(4,):4,(5,):6,(4,5):10}
    assert not any(first(11,6)) and all(first(13,6))
    return {f'Begin with {letter}.':bool(slots) for letter,slots in zip('efc',best)}

@lru_cache(None)

def _collision(length):
    G=frozenset('ad ai bc bd bf bg bh ci df dg ef eh gh gi hi'.split())
    def vertices(T):
        return sorted(set(''.join(T)))
    @lru_cache(None)
    def residual(T):
        # Isolated vertices can be forgotten. Their factors are exactly one.
        X=T
        while X:
            for u in vertices(X):
                J=sorted(e.replace(u,'')for e in X if u in e)
                if all(i+j in X for i,j in combinations(J,2)):
                    X=frozenset(e for e in X if u not in e)
                    break
            else:break
        return X
    def image(e,x):
        return ''.join(sorted(x.replace(e[1],e[0])))
    @lru_cache(None)
    def children(T,e):
        D=T-{e}
        return D,frozenset(image(e,x)for x in D)
    @lru_cache(None)
    def count(T):
        # Independent expansion down to edgeless leaves with no cycle shortcut.
        if not T:return 1
        return sum(count(U)for U in children(T,min(T)))
    def terminal(T,k):
        H=residual(T)
        if not H:return True
        V=vertices(H)
        return len(V)==len(H)==k and all(sum(x in e for e in H)==2 for x in V)
        # k is 4 or 5. In either case a simple 2-regular graph is connected.
    @lru_cache(None)
    def feasible(T,k,d):
        if terminal(T,k):return True
        return d>0 and any(all(feasible(U,k,d-1)for U in children(T,e))for e in sorted(T))
    def next_edges(T,d):
        return [e for e in sorted(T)if all(feasible(U,length,d-1)for U in children(T,e))]
    def follows(T,seq):
        if terminal(T,length):return True
        if not seq or seq[0]not in T:return False
        e=seq[0]
        D,C=children(T,e)
        return follows(D,seq[1:]) and follows(C,[image(e,x)for x in seq[1:]])
    assert count(G)==6300 and not feasible(G,0,4)
    choices=['eh','ad','ci']
    assert [tuple(map(count,children(G,e)))for e in choices]==[
        (3672,2628),(3720,2580),(3828,2472)]
    for e in choices:
        assert sorted(sum(v in z for z in G)for v in e)==[2,4]
        assert all(len(T)==14 for T in children(G,e))
    scores=[tuple(next(d for d in range(5)if feasible(U,length,d))
                  for U in children(G,e))for e in choices]
    assert scores==([(3,4),(3,3),(4,3)]if length==4 else[(2,3),(3,4),(4,3)])
    first=choices[next(i for i,p in enumerate(scores)if max(p)<=3)]
    D,C=children(G,first)
    if length==4:
        assert next_edges(D,3)=='bc ci df dg ef eh gi hi'.split()
        assert next_edges(C,3)==['ag','gh']
    else:
        assert 'df'in next_edges(D,3)
        assert next_edges(C,3)==['df','ef','ei']
    assert not any(follows(G,(first,)+s)for s in permutations(G-{first},3))
    return {f'Split on {e}.':max(p)<=3 for e,p in zip(choices,scores)}

@lru_cache(None)

def _prediction(ban):
    T=tuple(map(''.join,combinations('abcdef',3)))
    P=tuple(map(''.join,combinations('abcdef',2)))
    cost={(t,x):tuple(i for i,p in enumerate(P)if x in p and set(p)<=set(t))for t in T for x in t}
    adj={t:[y for y in T if len(set(y)&set(t))==2] for t in T}
    def apply(R,t,x):
        return tuple(v+int(i in cost[t,x])for i,v in enumerate(R))
    R0=apply(apply((0,)*15,'adf','f'),'bef','f')
    assert R0==apply(apply((0,)*15,'bef','f'),'adf','f')
    assert [p for p,v in zip(P,R0)if v]==['af','bf','df','ef']
    prior=frozenset({'adf','bef'})
    def allowed(U,t):
        return [s for s in adj[t]if s not in U and(len(U)<4 or ban not in s)]
    def safe(U,R,t,d,x):
        Q=apply(R,t,x)
        if max(Q)>2:return False
        if d==1:return True
        V=U|{t}
        return all(win(V,Q,y,d-1)for y in allowed(V,t))
    @lru_cache(None)
    def win(U,R,t,d):
        return any(safe(U,R,t,d,x)for x in t)
    def choices(U,R,t,d):
        return ''.join(x for x in t if safe(U,R,t,d,x))
    assert choices(prior,R0,'abc',5)=='abc' and choices(prior,R0,'abc',7)==''
    ans=choices(prior,R0,'abc',6)
    assert len(ans)==1
    U=prior|{'abc'}
    table=[choices(U,apply(R0,'abc',ans),s,5)for s in allowed(U,'abc')]
    if ban=='d':
        assert table=='d e ab acd a c d e bc'.split()
        forced=[('abc','b'),('ace','a'),('aef','e'),('abe','b')]
        assert not choices(U,apply(R0,'abc','a'),'abe',5)
    else:
        assert table=='d e ab d e ac b bce c'.split()
        forced=[('abc','a'),('bcd','b'),('bdf','d'),('abd','a')]
        assert not choices(U,apply(R0,'abc','b'),'abd',5)
    assert not choices(U,apply(R0,'abc','c'),'abf',5)
    # The final input below cannot receive the same response as at round 2.
    assert forced[-1][1]not in table[allowed(U,'abc').index(forced[-1][0])]
    U,R=prior,R0
    for j,(s,y)in enumerate(forced):
        if j:assert s in allowed(U,forced[j-1][0])
        assert choices(U,R,s,6-j)==y
        U=U|{s}
        R=apply(R,s,y)
    return {f'Predict {x}.':x in ans for x in 'abc'}

@lru_cache(None)

def _orbit(schedule):
    from math import isqrt
    # Enclose each radical in integer units of 2^-20, rounding outwards.
    N=2**20
    def D(p):return (p,p)
    def clip(A,x):return max(A[0],x),max(A[1],x)
    def tr(A):return tuple(t-N//2 for t in A)
    def sqrt(A):
        a,b=A
        y=isqrt(b*N)
        return isqrt(a*N),y+int(y*y<b*N)
    def lt(A,B):
        if A[1]<B[0]:return True
        assert A[0]>=B[1]  # require proof that ordering is resolved exactly
        return False
    cells={'':(D(0),D(N))}
    for t in range(6):
        temp={}
        for w,(A,B) in cells.items():
            if lt(D(N//2),B):temp['L'+w]=tr(clip(A,N//2)),tr(B)
            if lt(D(N//4),B):temp['R'+w]=sqrt(clip(A,N//4)),sqrt(B)
        cells=temp
    words=sorted(cells)
    assert words==('LRLRRL LRLRRR LRRLRR LRRRLR LRRRRL LRRRRR '
                   'RLRRLR RLRRRL RLRRRR RRLRRL RRLRRR RRRLRR RRRRLR RRRRRL RRRRRR').split()
    def cases(top):
        pairs=[]
        for i,x in enumerate(words):
            A,B=cells[x]
            lo=clip(A,N//4)
            if not lt(lo,B)or not lt(lo,D(3*N//4)):continue
            for j,y in enumerate(words):
                C,Dy=cells[y]
                if not lt(C,D(top)):continue
                z=tuple(a+N//8 for a in lo)
                if lt(z,Dy)and lt(z,D(top)):pairs.append((i,j))
        return pairs
    pairs=cases(N)
    assert pairs==cases(63*N//64)
    assert len(pairs)==64 and pairs==[(i,j)for i,l in enumerate([3,5,6,6,7,9,10,10],2)
                                     for j in range(l,15)]
    def group(P,times):
        buckets=defaultdict(list)
        for i,j in P:
            if all(words[i][x]==words[j][x]for x in times):
                buckets[''.join(words[i][x]for x in times)].append((i,j))
        return {z:tuple(t)for z,t in buckets.items()}
    @lru_cache(None)
    def viable(P,A,plan):
        if not P:return True
        if not plan:return False
        return any(after(P,A,I,plan[1:])for I in combinations(A,plan[0]))
    def after(P,A,I,rest):
        return all(viable(Q,A-set(I),rest)for Q in group(P,I).values())
    init=tuple(pairs)
    A=frozenset(range(6))
    assert not viable(init,A,(4,)) and not viable(init,A,(1,1,1))
    plan=tuple(map(int,schedule.split('+')))
    checks={i:after(init,A,(i,),plan[1:])for i in [1,3,4]}
    if plan[1]==2:
        first=group(init,[4])
        assert not group(first['L'],[0,1])
        later=group(first['R'],[0,2])
        assert set(later)=={'LR','RL','RR'}
        for z,i in [('LR',3),('RL',5),('RR',1)]:
            assert not group(later[z],[i])
        rivals=[1,3]
    else:
        first=group(init,[1])
        assert not group(first['L'],[4])
        later=group(first['R'],[0])
        assert not group(later['L'],[3,4])and not group(later['R'],[2,5])
        rivals=[4,3]
    for i in rivals:
        assert not viable(group(init,[i])['R'],A-{i},plan[1:])
    return {f'Inspect time {i}.':result for i,result in checks.items()}

@lru_cache(None)

def _popular(special):
    rows='48/68 48/57 46/25 18/ /27 2/ 17/3 0/6 4/6'.split()
    menu=[tuple(set(map(int,col))for col in row.split('/'))for row in rows]
    phases=[(0,0),(1,0),(1,1),(2,0),(2,1)]
    def legal(phase):
        t,n=phase
        for i,c in enumerate('XY'):
            z=n+int(c==special)
            if z<=1 and z+2-t>=1:
                yield i,((t+1,z)if t<2 else(0,0))
    old={p:set(range(9))for p in phases}
    loss={}
    for k in range(1,47):
        nxt={p:{x for x in range(9)if all(menu[x][i]&old[q]for i,q in legal(p))}
             for p in phases}
        for p in phases:
            assert nxt[p]<=old[p]
            for x in old[p]-nxt[p]:loss[x,p]=k
        if nxt==old:break
        old=nxt
    else:raise AssertionError('finite descent did not stabilize')
    delays=[loss.get((x,(0,0)))for x in [1,2,0]]
    if special=='X':
        assert delays==[11,None,14]
        assert list(nxt.values())==[{2},{1,2},{2,4},{5},{2,4}]
        x=2
        path='YY'
        forced=[2,5]
    else:
        assert delays==[8,11,None]
        assert list(nxt.values())==[{0,7},{0,1,8},{2,6},{1,4},{6,7}]
        x=0
        path='XXYXX'
        forced=[8,4,7,0,4]
    p=(0,0)
    for ch,y in zip(path,forced):
        i='XY'.index(ch)
        q=dict(legal(p))[i]
        assert menu[x][i]&old[q]=={y}
        x,p=y,q
    return {f'Choose type {i}.':i in nxt[0,0]for i in [1,2,0]}

@lru_cache(None)

def _surplus(_):
    def tree(x,m):
        n=len(x)
        I={}
        for i in range(n):
            S=set()
            t=0
            for k in range(m):
                j=(i+k)%n
                S.add(j)
                t+=x[j]
                if t>=0:
                    I[i]=S
                    break
        for i in I:
            for j in I[i]-{i}:
                assert I[j]<I[i]
        C={i:[j for j in I if I[j]<I[i]and not any(I[j]<I[l]<I[i]for l in I)]for i in I}
        R=[i for i in I if not any(I[i]<I[l]for l in I)]
        for i in C:
            assert Counter(z for j in C[i]for z in I[j])==Counter(I[i]-{i})
        assert Counter(z for i in R for z in I[i])==Counter(I.keys())
        return I,C
    def run(x,w,m,p):
        I,C=tree(x,m)
        r={i:sum(x[j]for j in I[i])for i in I}
        g={i:sum(max(x[j],0)for j in I[i])for i in I}
        t={}
        passed=True
        for i in sorted(I,key=lambda j:len(I[j])):
            if not C[i]:
                t[i]=w[i]
            else:
                J=[j for j in C[i]if r[j]]
                M=sum(r[j]for j in J)
                assert M>0 and r[i]==M+x[i]
                av=sum(r[j]*t[j]for j in J)/M
                passed &= av>=w[i]
                wgt={j:F(g[j])*F(r[j],g[j])**p for j in J}
                t[i]=sum(wgt[j]*t[j]for j in J)/sum(wgt.values())
                if p==1 and passed:
                    assert sum(w[j]*x[j]for j in I[i])>=r[i]*t[i]
        return passed,sum(x[i]*w[i]for i in I),t
    # Symbolic induction certificate. With M=sum r_j and d=-a_i, the gap
    # Mt_i-dw_i-(M-d)t_i equals d(t_i-w_i). Track Mt_i, dt_i, dw_i.
    assert tuple(a-b for a,b in zip((1,0,-1),(1,-1,0)))==(0,1,-1)
    x=(-2,-3,-2,3,4,-1)
    assert set(tree(x,5)[0])==set(range(5))
    results={}
    for p,option in [(0,'Use coefficients gⱼ.'),(1,'Use coefficients rⱼ.'),(2,'Use coefficients rⱼ²/gⱼ.')]:
        bad=[]
        for y in [(4,2,8,8,1,1),(10,9,1,1,11,1)]:
            for scale in [F(1),F(1,sum(y))]:
                ok,s,t=run(x,[a*scale for a in y],5,p)
                assert s==-2*scale
                if ok:bad.append(t[1]/scale)
        assert bad=={0:[4,4],1:[],2:[F(133,13)]*2}[p]
        results[option]=p==1 and not bad
    # Independent geometric boundary tests include all marks, no marks, zero
    # remainders, wraparound, isolated zero leaves, and thresholds 1 through n-1.
    for x in product([-1,0,1],repeat=5):
        for m in range(1,5):
            run(x,list(map(F,[1,3,2,4,1])),m,1)
    return results

@lru_cache(None)

def _oscillation(_):
    # For v=-y'/y on a zero-free half-line, -q=v'-v^2.
    # Averaging from the right produces w v-W v^2, W(s)=integral_0^s w.
    # Four W times this expression is w^2-(2Wv-w)^2.
    # Coefficients are encoded on w^2, W v w, W^2 v^2.
    assert tuple(x-y for x,y in zip((1,0,0),(1,-4,4)))==(0,4,-4)
    # A cutoff spike with v(T-s)=c/(s+epsilon), c=1/2, contributes
    # (c-c^2)/(s+epsilon) up to a bounded term depending on prior spikes.
    # c=1 would lose the principal term. The cutoff can be chosen in C^1
    # by using 3t^2-2t^3 on both transition intervals.
    c=F(1,2)
    assert c-c*c==F(1,4) and 1-1**2==0
    for t in (0,1):
        assert 3*t**2-2*t**3==t and 6*t-6*t*t==0
    def certificates(a,b,d):
        # w=L^-a R^-b (1+log L)^-d, a,b>0. On [s/2,s] its ratio
        # to w(s) is at least 2^(-a-d), hence W >= s*w/2^(1+a+d).
        # Finite iff integral w(s) ds/s converges. Otherwise the spike
        # construction forces arbitrarily large averages with y>0.
        assert a>=1 and b>=1 and d>=0
        upper=2**(1+a+d)
        integrable=(a>1) or (a==1 and d>1)
        # Independent check by dyadic shells in L: shell k contributes
        # a quantity comparable to 2^((1-a)k)/(1+k)^d.
        spike=(1-a==0 and d<=1)or 1-a>0
        assert integrable!=spike
        return integrable,upper
    A={'Use w(s)=1/(L R²).':(1,2,0),
       'Use w(s)=1/(L R (1+log L)).':(1,1,1),
       'Use w(s)=1/(L² R).':(2,1,0)}
    assert certificates(2,1,0)==(True,8)
    assert certificates(1,1,2)[0] and not certificates(1,1,1)[0]
    assert [certificates(b,a,0)[0]for a,b in [(1,2),(2,1)]]==[True,False]
    return {s:certificates(*p)[0]for s,p in A.items()}

@lru_cache(None)

def _symmetry(_):
    T='ABE CDE ACF BDF ADG BCG CDH FGH ADI BHI AHJ BCJ BDK CIK'.split()
    choices=['EGK','EFJ','EIJ']
    def cross(a,b):
        x,y,z=a
        u,v,w=b
        return (y*w-z*v,z*u-x*w,x*v-y*u)
    def dot(x,y):return sum(a*b for a,b in zip(x,y))
    def col(A,i,j,k):return dot(cross(A[i],A[j]),A[k])==0
    labels='ABCDEFGHIJK'
    # Degeneracy propagation from any three distinct collinear base points.
    for triple in combinations('ABCD',3):
        S=set(triple)
        while True:
            Z=S|set().union(*(set(t)for t in T if len(set(t)&S)>=2))
            if Z==S:break
            S=Z
        assert S==set(labels)
    # If no three frame points lie on one line, rescale basis to make D all ones.
    X=dict(zip(labels,[(1,0,0),(0,1,0),(0,0,1),(1,1,1)]))
    for c,(u,v)in zip('EFGHIJK',zip(T[::2],T[1::2])):
        assert u[2]==v[2]==c
        A=cross(X[u[0]],X[u[1]])
        B=cross(X[v[0]],X[v[1]])
        Z=cross(A,B)
        k=next(t for t in Z if t)
        X[c]=tuple(F(t,k)for t in Z)
        assert all(t.denominator==1 for t in X[c])
    assert all(col(X,*t)for t in T)
    assert dot(cross(X['E'],X['F']),X['J'])==-3
    assert all(sorted(sum(i in s for s in T)for i in t)==[2,2,3]for t in choices)
    assert all(not any(set(e)<=set(s) for s in T)for t in choices for e in combinations(t,2))
    def chart(v):
        a,b,c=v
        return (F(a+4*b,a+b+c),F(b,100*(a+b+c)),1)
    Y={i:chart(v) for i,v in X.items()}
    assert len({u[0]for u in Y.values()})==11
    assert all(col(Y,*t)for t in T) and not col(Y,'A','B','C')
    score={}
    for i,j in combinations(labels,2):
        x,y,_=Y[i];u,v,_=Y[j]
        p=(y-v)/(x-u)
        q=y-p*x
        score[i+j]=p*p+q*q
        for a,b in [(x,y),(u,v)]:
            # HM off-diagonal entries, with H=[1-p,q;q,1+p].
            assert (1-p)*(a+b)-q == q+(1+p)*(a-b)
    assert max(score.values())==score['HJ']==F(1,5000)
    # Removing distinctness would allow two exceptional points and all other
    # labels coincident, satisfying even the added test if the exceptions never meet.
    assert any(not any(set(e)<=set(t)for t in T+['EFJ']) for e in combinations(labels,2))
    bad={t:col(Y,*t)for t in choices}
    assert all(bad[t]==col(X,*t)for t in choices)
    return {f'Test {t}.':not bad[t] for t in choices}

@lru_cache(None)

def _secants(_):
    def V(x,t):
        z=1
        for j in range(10):z*=x-t-j
        return z
    def row(t,a,b):
        return tuple(V(b,t)*b**j - V(a,t)*a**j for j in range(3))
    def det(U,t):
        (a,b,c),(d,e,f),(g,h,i)=[row(t,x,y)for x,y in zip((0,1,3),U)]
        return a*(e*i-f*h)+b*(f*g-d*i)+c*(d*h-e*g)
    result={}
    schedules=[(18,16,19),(19,16,18),(16,18,19)]
    assert 2000+19<factorial(10)
    # A coefficient vector of length 3 gives independent residual equations
    # precisely when det != 0. A nonzero residue at every shift mod 29 is
    # sufficient for all integer shifts. Failure needs a separate polynomial.
    for U in schedules:
        assert det(U,0)!=0
        residues=[det(U,t)%29 for t in range(29)]
        assert residues==[det(U,t-29)%29 for t in range(29)]
        ok=all(residues)
        if ok:
            assert residues==[8,8,27,27,24,19,3,5,4,27,8,7,14,10,21,6,19,21,3,15,28,18,7,19,6,21,10,14,7]
        else:
            assert det(U,5)==0
            vector={(19,16,18):(84,-95,5),(16,18,19):(8,285,-15)}[U]
            a,b,c=vector
            def P(x):return x-4+V(x,5)*(a+b*x+c*x*x)
            assert c!=0 and [P(x)for x in range(5,15)]==list(range(1,11))
            for x,y in zip((0,1,3),U):
                assert V(x,5)*V(y,5)!=0
                assert P(y)-P(x)==y-x<1000
        result['Use ('+','.join(map(str,U))+').']=ok
    # Distinctness forces a constant direction for a sequence of unit steps.
    for step in product((-1,1),repeat=9):
        p=[0]
        for d in step:p.append(p[-1]+d)
        assert (len(set(p))==10)==(len(set(step))==1)
    return result

@lru_cache(None)

def _reciprocal(_):
    def match(U):
        if not U:
            yield ()
        else:
            x,*tail=sorted(U)
            for y in tail:
                for t in match(U-{x,y}):
                    yield ((x,y),)+t
    def tables():
        for M in match(set(range(1,9))):
            for signs in product([-1,1],repeat=8):
                A=[None]*9
                for k,(x,y) in enumerate(M):
                    s,r=signs[k],signs[k+4]
                    for a,b,w in [(x,y,s),(y,x,-s)]:
                        A[a]=(w*(b-1),w*b)if r==1 else (w*b,w*(b-1))
                yield A
    def extension(T,C,vertex=True):
        W={}
        pres=[(8,4)]if vertex else[]
        for i in C:
            z=T[i][1]
            if i<8 and T[i+1][0]!=z:return None
            pres.append((i,z))
        for i,z in pres:
            if z==0:return None
            if W.setdefault(i,z)!=z:return None
            if W.setdefault(abs(z),-i if z>0 else i)!=(-i if z>0 else i):return None
        U=set(range(1,9))-set(W)
        for x,y in next(match(U)):
            W[x]=y; W[y]=-x
        assert all((1 if z>0 else-1)*W[abs(z)]==-i for i,z in W.items())
        return W
    groups=[(2,5,7,8),(2,5,6,8),(2,3,5,8)]
    T=list(tables())
    forced=[t for t in T if t[1]==(4,5)]
    assert len(T)==105*4**4 and len(forced)==15*4**3
    results={}
    for C in groups:
        ok=any(extension(t,C) for t in forced)
        for Z in combinations(C,3):
            assert any(extension(t,Z)for t in forced)
        assert any(extension(t,C,False)for t in forced)
        assert any(extension(t,C)for t in T)
        results['Require '+','.join(map(str,C))+'.']=ok
    def piece(x):
        if x<0:return -piece(-x)
        if x==int(x):return [0,5,6,-7,-8,-1,-2,3,4][int(x)]
        return x+4 if x<3 else -x-4 if x<4 else 4-x if x<7 else x-4
    # Agreement at all vertices and two interior points of every cell suffices
    # since on each cell the composition is affine.
    for k in range(-24,25):
        x=F(k,3)
        assert piece(piece(x))==-x
    T0=[None]+[(2*piece(k+F(1,3))-piece(k+F(2,3)),
                2*piece(k+F(2,3))-piece(k+F(1,3)))for k in range(8)]
    assert T0 in forced and extension(T0,groups[1])
    for i in groups[1]:
        assert T0[i][1]==piece(i)and(i==8 or T0[i+1][0]==piece(i))
    return results

@lru_cache(None)

def _packing(_):
    S=(1,2,3,4,5,6,9,10,15,20,30,31,32,108)
    assert len(S)==14 and len(set(S))==14 and sum(S)==276
    choices=[(1,0,1),(1,1,0),(0,1,1)]
    groups={m:[frozenset(t)for t in combinations(S[:-1],m-1)if sum(t)==30]for m in range(2,8)}
    assert [len(groups[m])for m in range(2,8)]==[1,1,4,9,7,3]
    overlap=Counter()
    slack=set()
    for U2,U3,U4,U5,U6,U7 in product(*(groups[m]for m in range(2,8))):
        all_rows=[U2,U3,U4,U5,U6,U7]
        entry=(len(U3&U7),len(U4&U5),len(U4&U6))
        cnt=Counter(x for R in all_rows for x in R)
        if max(cnt.values())<=3:slack.add(entry)
        if max(cnt.values())<=2:
            assert {cnt[x]for x in S[:10]}=={2}
            if entry[0]==1:
                assert (len(U4&U3)+len(U4&U7))%2==1
                assert sum(entry[1:])%2==0
            overlap[entry]+=1
    assert sum(overlap.values())==20
    assert all(t in slack for t in choices)
    for t in choices:
        for i,j in combinations(range(3),2):
            assert any(u[i]==t[i]and u[j]==t[j]for u in overlap)
    witness=[{30},{10,20},{6,9,15},{1,3,6,20},{2,4,5,9,10},{1,2,3,4,5,15}]
    assert all(t in groups[i]for i,t in enumerate(witness,2))
    assert max(Counter(x for t in witness for x in t).values())==2
    return {'Realize ('+','.join(map(str,t))+').':bool(overlap[t])for t in choices}

@lru_cache(None)
def _actions(tag,arg):
    return {
        'dense-insertion':_insertion,
        'collision-count':_collision,
        'addition-errors':_prediction,
        'orbit-batches':_orbit,
        'popular-branch':_popular,
        'return-surplus':_surplus,
        'oscillation-averages':_oscillation,
        'local-symmetrizers':_symmetry,
        'witness-block-secants':_secants,
        'reciprocal-boundaries':_reciprocal,
        'half-sum-overlaps':_packing,
        'projection-path':_projection,
    }[tag](arg)

def check(q):
    """Return True exactly for the verified choice, including after permutation."""
    options=q['options']
    tag=q['family']
    flags={
        'dense-insertion':[(i,f'set of elements strictly below {m} is announced.')for i,m in [(1,'b'),(3,'d')]],
        'collision-count':[(n,f'residual cycle of length {n}.')for n in (4,5)],
        'addition-errors':[(x,f'presented triples must omit {x}.')for x in 'de'],
        'orbit-batches':[(K,f'batches of sizes {K} in that order.')for K in ('1+2+1','1+1+2')],
        'popular-branch':[(x,f'block of three requests must contain exactly one {x}.')for x in 'XY'],
        'projection-path':[(c,f'the extra observation is whether column {c} of') for c in (0,6)],
    }.get(tag)
    arg=None
    if flags:
        found=[v for v,key in flags if key in q['prefix']]
        assert len(found)==1
        arg=found[0]
    values=_actions(tag,arg)
    assert set(options)==set('ABC') and set(options.values())==set(values)
    assert len(values)==3 and sum(values.values())==1
    assert q['gold'] in options and values[options[q['gold']]]
    return True
