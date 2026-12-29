"""Finite checks for the incremental releases after 5.1. No predictions or stored keys."""


REGISTERED = {'5.2': {'s52a': 'f98e482c4d06f1308d2c665712d0992864ac96dbd1eb5d36c6300660e93ff27d', 's52b': 'd1e5f80c2c7c1c5cbd02fc7a5edb662296ade7d7eb01a9a5ed366bd4eeec48e7', 's52c': '1b81e797d70bb49c324e0c54f923e1f7c7d8bef3435b2e9ae627e0ade02e0eae', 's52d': '566c257344adb9af486821a15b34401f9d891ec05f4962df3f9397b6f3fe299d', 's52e': '45d8e95b67f3aecf75a655ac0e327c0445f6029aaf4044776237ac32100edc7f', 's52f': 'f38ec0d36106c0aa389f2211c7139a71f21915c8ed612e924f4548b4f7079f62', 's52g': 'fc3e1b52c7b2e61b935b5440b0c87c2971cfde7d3a99d36cf37e2ec662186e30', 's52h': '23343d3221f43923bd16c71e27df57e76e053056a122d16790407e5717ce00bb', 's52i': 'c8a4f761bdd05fe76e320f80da6f345c30acc32ad07ada8a48eac283af8677f5', 's52j': 'bd555bebb9bb8f0c907699b59b41508483505d7b81729de756d63935edebfedd', 's52k': '5b5c069be6d5091d88f29ac95afbfcc66ad0e527ff418709d4d88083d082b782', 's52l': 'd0b672449502b8bf98a0e00699f50c00664203380af76c740fb3af48dab16c67', 's52m': '07fc76991ddbcaccd5c50703c464a9b80927a5ec7b25efefe03661a005580d3f', 's52n': 'a8ab413b32d2a3da06cae03a3b6328ab17a9dcaaf28031eb03ef2494978e1cf7', 's52o': '6372a2bdd0ab5f913536a65af95076d940235b78597e244fb2f422d829020f43', 's52p': 'b83296c4615da510220aa2b1924ac8f0bf8d523b860a9dd2f271f5350812e9ef', 's52q': 'd09ef32211f08f5976d6861acb3d263e2261cf1a065f59ac693f3da17babce41', 's52r': '24bad300a413e86db43e3f90e6cf83a0cbaea6f0f38e3cec3232598792f5c34d', 's52s': '85bfbc9740be07de979c9084a7cdd9ee8dd4b9a1a989fc9e4f62f7778302d50b', 's52t': 'a17c348cebc02f8db51a853c7d2ceb716924dc32809fc0250443b80763a5b0e3', 's52u': '34871b75651bccd685250bf64fb4c62a2c11739f60b1f4e62e59a7ef122a47d1', 's52v': 'a049663a2eb6cc312b3a1c4a0c7556ef08097e61df276baa81d053cd44269fd0', 's52w': '93a8cf7ec1764a2ffd18bb6bdc4ef49159cd15750432e70d0c1913d4423562f5', 's52x': '04b422d434bad239afdf5f1d954c649be676c9ce65ae559746d9745e5af63b21'}}


CASES = {'chordplan': 'r52_aops', 'rootcycle': 'r52_aops', 'rosettes': 'r52_paper', 'integralsquare': 'r52_lean', 'fanloops': 'r52_hle', 'compressions': 'r52_hle', 'wireweights': 'r52_paper', 'nestings': 'r52_hle', 'slopeforms': 'r52_paper', 'squarering': 'r52_hle', 'eigenflag': 'r52_lean', 'anglecuts': 'r52_aops', 'cutedges': 'r52_paper', 'squaretracks': 'r52_lean', 'splitmass': 'r52_hle', 'holderframe': 'r52_aops', 'fieldcounts': 'r52_lean', 'reflectionpairs': 'r52_lean', 'prisms': 'r52_paper', 'relativebasis': 'r52_lean', 'weaklinks': 'r52_paper', 'conicchart': 'r52_aops', 'triadgap': 'r52_aops', 'firstreturn': 'r52_hle', 'cofactors': 'r52_paper', 'oddwindows': 'r52_lean', 'kernelorder': 'r52_lean', 'diagonaldata': 'r52_aops', 'multipliers': 'r52_hle', 'normorders': 'r52_paper', 'tails': 'r52_paper', 'boundarybarrier': 'r52_lean', 'sharedsums': 'r52_lean', 'responses': 'r52_hle', 'landings': 'r52_paper', 'resonance': 'r52_hle', 'twopencils': 'r52_aops', 'detsteps': 'r52_lean', 'colorcases': 'r52_lean', 'saddleclock': 'r52_hle', 'cubecases': 'r52_aops', 'quadraticlift': 'r52_leanb', 'signedlifts': 'r52_paperb', 'powerreserve': 'r52_aopsb', 'powerchart': 'r52_aopsb', 'nestedgaps': 'r52_leanb', 'crimps': 'r52_hleb', 'pixelproof': 'r52_hleb', 'sylowlabels': 'r52_leanb', 'midpointnets': 'r52_paperb', 'movingcuts': 'r52_paperb', 'jointarcs': 'r52_leanb', 'tangentslots': 'r52_paperb', 'poleframes': 'r52_hleb', 'carryjoins': 'r52_leanb', 'ceviancontact': 'r52_leanb', 'indexproof': 'r52_hleb', 'chordchart': 'r52_aopsb', 'waxbars': 'r52_hleb', 'gridorbits': 'r52_hleb', 'stopdeficit': 'r52_hleb', 'productstrip': 'r52_aopsb', 'stripproof': 'r52_paperb', 'squaremargin': 'r52_aopsb', 'orbitpolys': 'r52_leanb', 'pairing19': 'r52_paperb', 'conictransfer': 'r52_leanb', 'latticeex': 'r52_aopsb', 'compactimages': 'r52_leanb', 'roottallies': 'r52_paperb', 'conesplits': 'r52_paperc', 'rhombusreadout': 'r52_leanc', 'eulerpoint': 'r52_aopsc', 'signrows': 'r52_hlec', 'layerpacking': 'r52_leanc', 'liftorder': 'r52_aopsc', 'sidecredits': 'r52_paperc', 'jumporder': 'r52_leanc', 'gapcurves': 'r52_hlec', 'reflectedfeet': 'r52_aopsc', 'conjugatebound': 'r52_leanc', 'firefront': 'r52_paperc', 'chordfork': 'r52_aopsc', 'inversebrackets': 'r52_leanc', 'logtails': 'r52_hlec', 'jettransport': 'r52_paperc', 'ringlayers': 'r52_hlec', 'unitrows': 'r52_paperd', 'trailcodes': 'r52_hled', 'bisectorcode': 'r52_aopsd', 'stripdescent': 'r52_leand', 'squareplates': 'r52_hled', 'driftestimate': 'r52_leand', 'medianproof': 'r52_aopsd', 'middlescale': 'r52_paperd', 'returnratios': 'r52_leand', 'widthcheck': 'r52_hled', 'restrictedtype': 'r52_paperd', 'strengthening': 'r52_paperd', 'movingpole': 'r52_aopsd', 'sampledroots': 'r52_hled', 'foldedforces': 'r52_leand', 'secantbalance': 'r52_aopsd', 'turnbox': 'r52_aopse', 'celllemmas': 'r52_papere', 'stripsplice': 'r52_hlee', 'meshlemma': 'r52_papere', 'nestedtriple': 'r52_hlee', 'mellinbridge': 'r52_aopse', 'hornlift': 'r52_papere', 'tracegluing': 'r52_leane', 'badsplice': 'r52_hlee', 'fiberdescent': 'r52_leane', 'tracestability': 'r52_leane', 'cyclicweights': 'r52_aopsf', 'linetrail': 'r52_paperf', 'squarepath': 'r52_paperf', 'rollefork': 'r52_leanf', 'idealpath': 'r52_paperf', 'wordfork': 'r52_leanf', 'coverresolution': 'r52_leanf', 'factorcases': 'r52_leang', 'quotientrelay': 'r52_hleg', 'liftpencil': 'r52_leang', 'sectorreserve': 'r52_hleg', 'invariantchain': 'r52_paperg'}


def r52_aops(spec):
    """Recompute source-independent decisions from variant and action data."""


    def check(a):
        import re
        from itertools import combinations, permutations, product
        from fractions import Fraction as F
        from functools import lru_cache
        from math import gcd, isqrt

        def nums(s):
            return tuple(map(int,re.findall('[0-9]+',s)))

        def chordplan(v, labels):
            edges={str(i)+str(j):1<<k for k,(i,j) in enumerate(combinations(range(10),2))}
            seed=sum(edges[z] for z in '01 12 23 34 45 56 67 78 89 09 03 13 35 39 57 58 59'.split())
            rules=[sum(edges[str(i)+str(j)] for i,j in combinations(r,2))
                   for r in combinations(range(10),4)]
            goals=edges['08']|edges['17']|edges[str(v)]
            def fresh(m):
                return {u for q in rules if (u:=q&~m) and not u&(u-1)}
            win=[]
            for i,l in enumerate(labels):
                x=edges[str(nums(l)[0])]
                assert x in fresh(seed)
                start=seed|x
                assert len(fresh(start))==8 and not goals&sum(fresh(start))
                states={start}
                # Prune only if neither any two goals in six nor all in seven
                # can be covered by the available remaining single steps.
                for depth in range(2,7):
                    states={m|u for m in states if bin(goals&~m).count('1')<=8-depth
                            for u in fresh(m)}
                assert all(any(m&g==g for m in states) for g in
                           (goals^t for t in edges.values() if t&goals))
                if any(goals&m==goals for m in states):
                    win.append(i)
                else:
                    assert any(goals&~m in fresh(m) for m in states)
            return win

        def cubecases(v, labels):
            triples=[tuple(map(int,str(t))) for t in (124,135,235,245,256,456,v)]
            # p[i] is the rank of x_i. The two original product comparisons
            # cancel positive common factors. Every remaining order is realizable.
            orders=[(0,)+p for p in permutations(range(1,7)) if p[0]<p[1]<p[2]]
            full=(1<<len(orders))-1
            masks={ij:sum(1<<k for k,p in enumerate(orders) if p[ij[0]]<p[ij[1]])
                   for ij in combinations(range(1,7),2)}
            table={}
            for i,p in enumerate(orders):
                outcome=tuple(max(t,key=p.__getitem__) for t in triples)
                table[outcome]=table.get(outcome,0)|(1<<i)
            assert len(table)==29 and len(orders)==120
            @lru_cache(None)
            def cost(S):
                if any(S&M==S for M in table.values()):
                    return 1
                return min(cost(S&M)+cost(S&~M) for M in masks.values() if S&M and S&~M)
            counts=[]
            for label in labels:
                M=masks[nums(label)]
                assert bin(M).count('1')==60
                assert all(len({outcome[j] for outcome,bits in table.items() if bits&side})>=2
                           for side in (M,full^M) for j in range(7))
                counts.append(cost(M)+cost(full^M))
            assert sorted(counts)==[33,35,36]
            return [i for i,c in enumerate(counts) if c<=33]

        def triadgap(v, labels):
            k=F(v,100)
            # The scaled roots x_i=a_i/sqrt(2) have sum 1, pair sum 1/4
            # and product u/2. Discriminant (u/4)*(1-27u).
            q=F(1,4)
            assert q*q-4*q**3==0 and (18*q-4)/2==F(1,4)
            h=F(1,27)
            good=[]
            for i,label in enumerate(labels):
                t=F(*nums(label))
                b,c=3-4*t*t,4+8*t
                assert 0<t<h and b>0 and c>0 and 3-4*h>0
                assert b+c*t==3+4*t+4*t*t
                # Clear the denominator. Slack is concave since -k*c<0.
                def slack(u):
                    return (F(3811,4000)-k*(u-h/2))*(b+c*u)-(3-4*u)
                assert -k*c<0
                if min(slack(0),slack(h))>=0:
                    good.append(i)
                else:
                    assert min(slack(h/100000),slack(h))<0
            return good

        def conicchart(v, labels):
            # The polar matrix has determinant 60.
            r=F(3*v+5*29-2*44,30)
            p=(29-3*r)/2
            q=(44-5*p)/3
            assert (2*q+5*r,2*p+3*r,5*p+3*q)==(v,29,44) and min(p,q,r)>0
            cond=(q*r,p*r,p*q)
            def medial(x):
                return tuple(sum(x)-2*t for t in x)
            target=tuple(sum(cond)-t for t in cond)
            u,w,z=p,q,-2*r
            D=medial((u,w,z))
            center=tuple(i*j for i,j in zip((u,w,z),D))
            assert sum(center) and all(D)
            good=[]
            for i,s in enumerate(labels):
                weights=medial(nums(s))
                assert all(weights)
                ok=len({F(a,b) for a,b in zip(weights,target)})==1
                transformed=[F(a,b) for a,b in zip(medial(center),weights)]
                x,y,t=transformed
                assert (x*y+y*t+t*x==0)==ok
                if ok:
                    good.append(i)
            return good

        solve={'chordplan':chordplan,'cubecases':cubecases,'triadgap':triadgap,
               'conicchart':conicchart}
        def diagonaldata(v,labels):
            good=[]
            C=F(4,315)
            for i,s in enumerate(labels):
                M,N,P,Q=map(int,re.findall('-?[0-9]+',s.replace('−','-')))
                H=F(-P,M)
                assert H>1 and N<0 and Q<0 and M>0 and N!=Q
                # a=A/cos(theta), b=B/cos(theta) in the sense A=a*c, B=b*c.
                A=-(H-1)/(2*Q)
                B=-(H-1)/(2*N)
                assert A*B==C*H and A+B==-2*C*P
                assert (A+B)/(2*A*B)==M
                assert -(H-1)/(2*B)==N and -(H-1)/(2*A)==Q
                # Perpendicular bisectors of AC, BD.
                d=A/C-1/A
                e=B/C-1/B
                x=(d+e)/4
                y2=C*(d-e)**2/(16*(1-C))
                assert x==4 and y2>0
                if 1+x*x+y2==F(v,311):
                    good.append(i)
            return good
        solve['diagonaldata']=diagonaldata
        def rootcycle(v,labels):
            edges=(24,32,40,50,90,54)
            m=[F(6)]
            for x in edges[:-1]:
                m.append(x/m[-1])
            assert m[-1]*m[0]==edges[-1]
            A=sum(m[::2])+(v-1)*m[0]
            B=sum(m[1::2])
            def point(t):
                return [(z*t if j%2==0 else z/t)/24 for j,z in enumerate(m)]
            t=F(1)
            s=B/(A*t)
            x,y=point(t),point(s)
            assert x!=y and min(x+y)>0 and max(x+y)<1
            for z in (x,y):
                assert all(576*z[j]*z[(j+1)%6]==edges[j] for j in range(6))
            assert sum(x)+(v-1)*x[0]==sum(y)+(v-1)*y[0]
            good=[]
            for i,label in enumerate(labels):
                a,b,c,d=(int(j)-1 for j in re.findall(r'[1-6]',label))
                assert a%2==b%2==0 and c%2==d%2==1
                test=lambda z:z[a]*z[b]+z[c]*z[d]
                # The two Laurent coefficients have the same ratio to those of H^2.
                ok=m[a]*m[b]*B**2==m[c]*m[d]*A**2
                assert ok==(test(x)==test(y))
                if ok:
                    good.append(i)
            return good
        solve['rootcycle']=rootcycle
        def holderframe(v,labels):
            w={(0,5):v,(3,5):5-v,(0,1):1,(0,3):4,(2,4):1,
               (0,2):4,(3,4):4,(1,4):1,(1,3):4}
            assert max(sum(t for e,t in w.items() if j in e) for j in range(6))<=16
            def positive(rows):
                H=[[F(0) for j in range(6)] for i in range(6)]
                for (i,j),t in list(w.items())+[(e,-2) for e in rows]:
                    H[i][i]+=t
                    H[j][j]+=t
                    H[i][j]-=t
                    H[j][i]-=t
                assert all(sum(r)==0 for r in H)
                for i in range(5):
                    if H[i][i]<=0:
                        return False
                    for j in range(i+1,5):
                        for k in range(i+1,5):
                            H[j][k]-=H[j][i]*H[i][k]/H[i][i]
                return True
            good=[]
            for i,s in enumerate(labels):
                pairs=[divmod(k,10) for k in nums(s)]
                assert sorted(w.get(e,0) for e in pairs)==[0,1,4]
                assert all(positive(t) for t in combinations(pairs,2))
                if positive(pairs):
                    good.append(i)
                else:
                    x=(9,4,14,5,7,1) if v==1 else (2,5,1,4,4,1)
                    gap=sum(t*(x[j]-x[k])**2 for (j,k),t in w.items())
                    assert gap<2*sum((x[j]-x[k])**2 for j,k in pairs)
            return good
        solve['holderframe']=holderframe
        def twopencils(v,labels):
            def fit(a,b,c):
                det=lambda x,y:x[0]*y[1]-x[1]*y[0]
                scale=(det(b,c),det(c,a),det(a,b))
                assert all(scale)
                vec=[(x*x-y*y,2*x*y) for x,y in (a,b,c)]
                U,V=(sum(t*j for t,j in zip(scale,co)) for co in zip(*vec))
                assert V
                u,w=1,F(-U,V)
                def line(p):
                    x,y=p
                    return 2*(u*x+w*y),2*(w*x-u*y),u*(x*x-y*y)+2*w*x*y
                x,y,z=line(a)
                h,i,j=line(b)
                P=((z*i-y*j)/(x*i-y*h),(x*j-z*h)/(x*i-y*h))
                for p in (a,b,c):
                    m,n,k=line(p)
                    assert k and m*P[0]+n*P[1]==k
                return w,P
            axis,point=fit((-5,3),(-2,4),(v,1))
            good=[]
            for i,s in enumerate(labels):
                p=tuple(map(int,re.findall('-?[0-9]+',s.replace('−','-'))))
                assert sum(t*t for t in p)==26
                direction,crossing=fit((2,1),(-1,3),p)
                if direction==axis and crossing!=point:
                    good.append(i)
            return good
        solve['twopencils']=twopencils
        def anglecuts(v,labels):
            word='aaabbb'+'ab'[v-1]+'abab'
            @lru_cache(None)
            def shape(s):
                return s.count('a'),s.count('b')
            @lru_cache(None)
            def costs(s):
                if len(s)==1:
                    return {frozenset()}
                return set().union(*(join(s,k) for k in range(1,len(s))))
            def join(s,k):
                u,t=s[:k],s[k:]
                pair=frozenset([tuple(sorted((shape(u),shape(t))))])
                return {a|b|pair for a in costs(u) for b in costs(t)}
            good=[]
            for i,label in enumerate(labels):
                k,=nums(label)
                a,b=costs(word[:k]),costs(word[k:])
                x,y=min(map(len,a)),min(map(len,b))
                assert 1+x+y==8
                best=min(map(len,join(word,k)))
                assert best in (6,7)
                if best==6:
                    local=min(1+len(l|r) for l in a for r in b if len(l)==x and len(r)==y)
                    assert local==6+(v==1)
                    good.append(i)
            return good
        solve['anglecuts']=anglecuts
        keys,labels=zip(*a['options'].items())
        answer=''
        for line in a['opening']:
            v=nums(line)[0]
            result=solve[a['name']](v,labels)
            assert len(result)==1
            answer+=keys[result[0]]
        assert len(answer)==2 and answer[0]!=answer[1]
        return answer
    return check(spec)


def r52_aopsb(spec):
    """Check candidate actions in the displayed order with no reference decisions."""


    def check(a):
        import re
        from fractions import Fraction as F
        from itertools import combinations, permutations, product
        from functools import lru_cache
        from math import gcd
        def nums(s):
            return tuple(map(int,re.findall('-?[0-9]+',s.replace('−','-'))))

        def powerchart(k,labels):
            valid={(x,y) for x,y in product(range(36),repeat=2)
                   if (x+3*y)%4==0 and (k*x+2*y)%9==0}
            assert len(valid)==36
            good=[]
            for i,s in enumerate(labels):
                a,b,c,d,e,f=nums(s)
                p,q,r,t=e-a,f-b,e-c,f-d
                det=p*t-q*r
                assert abs(det)==36
                image={((p*j+q*h)%36,(r*j+t*h)%36) for j,h in product(range(36),repeat=2)}
                assert len(image)==36 and all((x+3*y)%4==(k*x+2*y)%3==0 for x,y in image)
                if image==valid:
                    # The inverse sends every allowed exponent pair to integers.
                    assert all((t*x-q*y)%det==(p*y-r*x)%det==0 for x,y in valid)
                    good.append(i)
                else:
                    assert image-valid and valid-image
                    assert (k*p+2*r)%9
            return good
        solve={'powerchart':powerchart}
        def squaremargin(k,labels):
            from math import comb
            def nonnegative(c):
                # t=1+u on the right ray. On [0,2] use t=2u/(1+u)
                # and clear (1+u)^6. All coefficients must be nonnegative.
                if k==1:
                    return all(sum(c[i]*comb(i,d) for i in range(d,7))>=0 for d in range(7))
                assert k==2
                return all(sum(c[i]*2**i*comb(6-i,d-i) for i in range(d+1))>=0 for d in range(7))
            good=[]
            for i,label in enumerate(labels):
                j,=nums(label)
                assert j in (1,3)
                def D(t):
                    q=1+t**j
                    return q*q-(1+3*t*t)*q+4*t**3
                left=[0]*7  # 4t^3-q^2
                left[3]=4
                left[0]-=1
                left[j]-=2
                left[2*j]-=1
                rem=left.copy()
                rem[3]-=8  # -D = -q^2+(1+3t^2)q-4t^3
                for n in (0,j):
                    rem[n]+=1
                    rem[n+2]+=3
                quotient=[0]*7
                for n in range(6,1,-1):
                    b=quotient[n-2]=rem[n]
                    rem[n]-=b
                    rem[n-1]+=2*b
                    rem[n-2]-=b
                assert not any(rem)
                for t in range(7):
                    assert sum(z*t**d for d,z in enumerate(quotient))*(t-1)**2==-D(t)
                    assert (1-4*t**3+3*t**4)==(t-1)**2*(3*t*t+2*t+1)
                # Either the vertex is below the feasible endpoint everywhere,
                # or the unconstrained minimum is already nonnegative.
                if nonnegative(left) or nonnegative(quotient):
                    good.append(i)
                else:
                    t=next(t for t in (F(1,4),F(3)) if (t>=1 if k==1 else t<=2) and D(t)>0)
                    assert (t>=1 if k==1 else t<=2)
                    q=1+t**j
                    assert q*q>4*t**3 and D(t)>0
                    assert (q-1)**2+3*t*t-4*t**3<(1-1/q)*(q*q-4*t**3)
            return good
        solve['squaremargin']=squaremargin
        def powerreserve(k,labels):
            def rank(rows):
                basis={}
                for t,a,b in rows:
                    x=[F(0)]*12
                    x[2*a:2*a+2]=[F(1),F(t)]
                    x[2*b:2*b+2]=[F(-1),F(-t)]
                    for j in range(12):
                        z=x[j]
                        if not z:
                            continue
                        if j not in basis:
                            basis[j]=[v/z for v in x]
                            break
                        x=[v-z*w for v,w in zip(x,basis[j])]
                return len(basis)
            start=[(2,0,4),(2,2,3),(1,3,4),(2,1,3),(0,4,5),(0,0,3),(3,k,5)]
            spare=[(1,0,5),(2,2,4),(0,2,3),(0,1,4),(0,0,4),(1,0,3),(2,1,5)]
            assert rank(start)==7
            good=[]
            for i,s in enumerate(labels):
                t,z=nums(s)
                taken=start+[(t,z//10,z%10)]
                assert rank(taken)==8
                wins=[p for p in combinations(spare,2) if rank(taken+list(p))==10]
                assert wins and all(rank(taken+[p])<10 for p in spare)
                if all(any(all(t!=b for t,_,_ in p) for p in wins) for b in range(3)):
                    good.append(i)
                else:
                    # Even using every surviving lemma together leaves an affine mode.
                    allowed=taken+[p for p in spare if p[0]!=0]
                    assert rank(allowed)<10
                    assert all(t==2 or (3-k not in (u,v)) for t,u,v in allowed)
            return good
        solve['powerreserve']=powerreserve
        def productstrip(k,labels):
            R=4-F(1,4**k)
            lo,mid,hi=([4630,4700,4880] if k==2 else [4988,4992,4993])
            lo,mid,hi=(F(v,10000) for v in (lo,mid,hi))
            def S(h):
                return 3/(1-h*h)
            def second(h):
                x=S(h)
                return (x*x*(4-x))**2*3**(3*k-4)
            assert 0<lo<mid<hi<F(1,2)
            assert S(mid)<R<S(hi) and second(mid)<R**3<second(lo)
            def bound(h,d):
                return 1-3*h*h+d*2*h**3
            sign=1 if k==2 else -1
            y,z=S(mid)*(1-sign*mid)/3,S(mid)*(1+sign*2*mid)/3
            assert y>0 and z>0 and 2*y+z==y*y+2*y*z==S(mid)
            witness=27*y*y*z/S(mid)**3
            assert witness==bound(mid,sign)
            good=[]
            for i,s in enumerate(labels):
                a,b=nums(s)
                assert b-a==510
                if a<=1000*bound(hi,-1) and 1000*bound(lo,1)<=b:
                    good.append(i)
                else:
                    assert not a<=1000*witness<=b
            return good
        solve['productstrip']=productstrip
        def latticeex(k,labels):
            r=8
            good=[]
            for i,label in enumerate(labels):
                a,=nums(label)
                u=F(a,2)
                d=a*a-12*r*r
                from math import isqrt
                assert d>0 and isqrt(d)**2==d
                v,w=F(a+isqrt(d),2),F(a-isqrt(d),2)
                possible=False
                for v1,w1 in ((v,w),(w,v)):
                    s=u+v1+w1
                    assert s==3*u and u*v1*w1==s*r*r and min(u,v1,w1)>0
                    b,c=u+w1,u+v1
                    assert all(z.denominator==1 for z in (u,v1,w1,b,c))
                    # Compute C by projecting onto AB via the cosine law.
                    run=(b*b+c*c-a*a)/(2*c)
                    x=u-run
                    y=r-2*s*r/c
                    assert (x-u)**2+(y-r)**2==b*b and (x+v1)**2+(y-r)**2==a*a
                    # Weighted barycentric coordinates give I and J independently.
                    assert a*u-b*v1+c*x==0 and (a+b)*r+c*y==0
                    assert (-a*u-b*v1+c*x)/(-a+b+c)==-2*u
                    assert ((-a+b)*r+c*y)/(-a+b+c)==-2*r
                    possible|=(x*k).denominator==(y*k).denominator==1
                if possible:
                    good.append(i)
            return good
        solve['latticeex']=latticeex
        def chordchart(k,labels):
            def mul(P,Q):
                a,b,c,d=P
                e,f,g,h=Q
                return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
            M=(1,0,0,1)
            for x,y,z in ((-2,-1,3),(-1,-3,7),(3,-2,5),(k,1,5)):
                assert x*x+y*y<z*z
                R=y,x-z,x+z,-y
                s=x*x+y*y-z*z
                assert mul(R,R)==(s,0,0,s)
                M=mul(R,M)
            good=[]
            for i,label in enumerate(labels):
                a,b,c=nums(label)
                H=a,b,-c,b
                inv=b,-b,c,a
                det=b*(a+c)
                assert det>0 and mul(H,inv)==(det,0,0,det)
                p,q,r,s=mul(mul(H,M),inv)
                if q==r==0 and p*s>0 and F(p,s)>1:
                    good.append(i)
                else:
                    assert q or r
            return good
        solve['chordchart']=chordchart
        keys,labels=zip(*a['options'].items())
        answer=''
        for line in a['opening']:
            result=solve[a['name']](nums(line)[0],labels)
            assert len(result)==1
            answer+=keys[result[0]]
        assert len(answer)==2 and answer[0]!=answer[1]
        return answer
    return check(spec)


def r52_aopsc(spec):
    """Independent checks on the options and changed premise only."""


    def check(a):
        from fractions import Fraction as F
        from math import gcd,isqrt
        from itertools import combinations,permutations,product
        from functools import lru_cache
        import re

        def nums(s):
            return tuple(map(int,re.findall('-?[0-9]+',s.replace('−','-'))))

        def root(q):
            a,b=isqrt(q.numerator),isqrt(q.denominator)
            assert F(a*a,b*b)==q
            return F(a,b)

        def chordfork(v,labels):
            R2=F(*v)
            t=F(2,5)
            h=1-t
            d=root(1-4*t*h*R2)
            good=[]
            candidates=[]
            for k in ((1+d)/2,(1-d)/2):
                assert k*(1-k)==t*h*R2
                if not 0<k<h:
                    continue
                for f in (k/h,(t-k)/h):
                    z=(1+f)/2  # R cos gamma
                    assert z*z<R2 and f>0 and f!=1
                    assert f*f+t*t*R2-2*f*t*z==k*k
                    assert (1-t)*t*R2==k*(1-k)
                    # Dot products and positive sines decide theta=2 gamma.
                    doubled=(f-t*z)/k==2*z*z/R2-1 and t*R2==2*k*z
                    # R cos(gamma-theta/2)=cos(theta/2), after
                    # division by cos(theta/2) and rationalizing the half angle.
                    other=z+t*(R2-z*z)/(k+f-t*z)==1
                    assert doubled!=other
                    candidates.append((f,doubled))
                    if 3*f<1:
                        good.append([j for j,s in enumerate(labels) if s.startswith('Retain')==doubled])
            assert len(good)==1 and len(candidates)==2 and len({u for f,u in candidates})==2
            return good[0]

        solve={'chordfork':chordfork}
        def reflectedfeet(v,labels):
            def plus(x,y):
                return x[0]+y[0],x[1]+y[1]
            def scale(k,x):
                return k*x[0],k*x[1]
            def sub(x,y):
                return plus(x,scale(-1,y))
            def mul(x,y):
                return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
            def conj(x):
                return x[0],-x[1]
            def norm(x):
                return mul(x,conj(x))[0]
            def inv(x):
                return scale(1/norm(x),conj(x))
            def cross(x,y):
                return mul(conj(x),y)[1]
            a=(F(1,2),F(3,2))
            B,C=(F(-1),F(0)),(F(1),F(0))
            def foot(X):
                d=sub(a,X)
                return sub(X,scale(mul(X,conj(d))[0]/norm(d),d))
            E,Ft=foot(C),foot(B)
            q=mul(plus(E,Ft),inv(sub(E,Ft)))
            assert norm(q)==F(2,5)
            d=(F(3),F(-1))
            assert sub(mul(sub(q,E),sub(q,E)),mul(sub(C,E),sub(C,E)))==scale(F(3,50),mul(d,d))
            assert sub(mul(sub(q,Ft),sub(q,Ft)),mul(sub(B,Ft),sub(B,Ft)))==scale(F(3,50),mul(d,d))
            assert all(cross(sub(q,r),d) for r in (E,Ft))
            values={'neither':norm(q)}
            for name,e,f,b,c in [('first',E,Ft,B,C),('second',Ft,E,C,B)]:
                s=norm(sub(c,e))
                delta=sub(e,f)
                H=sub(mul(delta,delta),mul(sub(b,f),sub(b,f)))
                D=norm(H)-s*s
                assert D
                z=scale(-2/D,sub(mul(conj(H),delta),scale(s,conj(delta))))
                assert plus(mul(H,z),scale(s,conj(z)))==scale(-2,delta)
                w=inv(z)
                assert norm(w)>s and cross(w,sub(c,e)) and cross(w,delta)
                values[name]=norm(plus(e,w))
            k,=v
            return [i for i,s in enumerate(labels) if k<25*values[s.split()[1]]<k+1]
        solve['reflectedfeet']=reflectedfeet
        def liftorder(v,labels):
            w,=v
            base={5,13,17,131,443,1021,4421,17681}
            options=(w,469006207)
            for p in base|set(options):
                assert p>1 and 2016%p and all(p%j for j in range(2,isqrt(p)+1))
            def rounds(eligible,S):
                # Simultaneous and earlier proof moduli have to pass Claim 1.
                # All ten steps must be used to prove either target.
                for block in combinations(sorted(eligible-S),2):
                    # Also discard an early choice that permanently prevents
                    # an unstarted mandatory prime from passing the same test.
                    if all((p-1)%gcd(p*(p-1),q*(q-1))==0
                           for p in block for q in S|set(block) if p!=q) and all(
                           (p-1)%q for p in block for q in eligible-S-set(block)):
                        yield S|set(block)
            good=[]
            for i,label in enumerate(labels):
                a,b=nums(label)
                start={a,b}
                assert start in list(rounds(base,set()))
                second=list(rounds(base,start))
                assert len(second)==1
                third=list(rounds(base,second[0]))
                assert len(third)==6
                feasible=[]
                for p in options:
                    # The fourth round must include p, so the fifth can lift p.
                    # p divides no earlier q-1, so lifting keeps every agreement.
                    assert all((q-1)%p for q in base)
                    allowed=base|{p}
                    possibilities=set()
                    for S in third:
                        for T in rounds(allowed,S):
                            if p not in T:
                                continue
                            q,=allowed-T
                            if all((q-1)%gcd(q*(q-1),u*(u-1))==0 for u in T):
                                possibilities.add(frozenset(S))
                    assert possibilities
                    feasible.append(possibilities)
                if feasible[0]&feasible[1]:
                    assert len(feasible[0]&feasible[1])==1
                    good.append(i)
            return good
        solve['liftorder']=liftorder
        def eulerpoint(v,labels):
            t=F(*v)
            # A unit-circumradius isosceles witness with sin(A/2)=z.
            z=(1-root(1-2*t))/2
            assert 0<z<F(1,2)
            y=2*z*z-1
            assert 4*z*z*(1-z*z)+y*y==1
            I=(z+y)/(1+z)
            H=1+2*y
            assert I-y==t
            extremal=4*(1+z)**2*(1-z*z)
            def gram(L):
                p=L+t*t+4*t
                return 9-4*L+2*p,1-2*t,3-p/2+3*t
            assert gram(extremal)==(H*H,I*I,H*I)
            good=[]
            for i,s in enumerate(labels):
                lam=F(*nums(s))
                c=(2+lam)/6
                def gap(L):
                    a,b,d=gram(L)
                    return c*c*a+b-2*c*d
                slope=gap(F(1))-gap(F(0))
                assert slope<0
                upper=-gap(F(0))/slope
                assert extremal<=upper<4+4*t+3*t*t
                assert gap(extremal)==(c*H-I)**2
                if upper==extremal:
                    good.append(i)
            return good
        solve['eulerpoint']=eulerpoint
        keys,labels=zip(*a['options'].items())
        answer=''
        for s in a['opening']:
            indices=solve[a['name']](nums(s),labels)
            assert len(indices)==1
            answer+=keys[indices[0]]
        assert len(answer)==2 and len(set(answer))==2
        return answer
    return check(spec)


def r52_aopsd(spec):
    # Recompute from premises and option text, independently of the recorded key.

    def check(a):
        from fractions import Fraction as F
        from itertools import combinations, permutations, product
        from functools import lru_cache
        from math import isqrt
        import re
        def nums(s):
            return tuple(map(int,re.findall('-?[0-9]+',s.replace('−','-'))))

        def movingpole(p,labels):
            # A witness to the three source identifications before chart changes.
            U,V,W=(F(4,5),F(3,5)),(F(-3,5),F(4,5)),(0,-1)
            plus=lambda a,b:tuple(x+y for x,y in zip(a,b))
            dot=lambda a,b:sum(x*y for x,y in zip(a,b))
            times=lambda s,a:tuple(s*x for x in a)
            inv=lambda a:times(F(1,dot(a,a)),a)
            R=plus(U,V)
            A,B,P=(-3,-1),(2,-1),(F(-1,2),F(-7,2))
            M,N=times(F(1,2),A),times(F(1,2),B)
            assert inv(N)==plus(U,W) and inv(M)==plus(V,W)
            assert inv(P)==times(dot(R,inv(M))/dot(R,R),R)
            assert dot(P,M)==dot(M,M) and dot(P,N)==dot(N,N)
            coords={'D(V+W)':inv(P),'U+W':plus(U,W),'V+W':plus(V,W)}
            roots=[(inv(P),inv(N),inv(M)).index(coords[v[5:-1]])+1 for v in labels]
            assert set(roots)=={1,2,3}
            extra={'A':14,'B':15}[p[-2]]
            pairs=[frozenset(divmod(z,10)) for z in (1,2,3,4,5,12,13,24,35,extra)]
            @lru_cache(None)
            def win(S,e,bars):
                if len(S)==6:return True
                return sum(1 for f in pairs if e&f and f-S and win(S|f,f,bars))>bars
            def replies(k):
                e=pairs[k-1]
                assert win(e,e,0)
                return [f for f in pairs if e&f and f-e and win(e|f,f,1)]
            good=[replies(k) for k in roots]
            assert sorted(map(len,good))==[0,1,2]
            assert len({sum(bool(f&e and f-e) for f in pairs)for e in pairs[1:3]})==1
            return [j for j,q in enumerate(good) if len(q)>1]

        def medianproof(p,labels):
            def real(s):
                x,y,z=s
                return min(s)>0 and (x+y-z)**2<4*x*y
            def rad(t):
                assert real(t)
                q=tuple((2*sum(t)-3*x)//9 for x in t)
                assert all(9*y==2*sum(t)-3*x for x,y in zip(t,q)) and real(q)
                return q
            rows=[(84,168,36,49,103,178),(132,27,102,78,162,102),nums(p)]
            qs=tuple(rad(x[:3])+rad(x[3:]) for x in rows)
            def merge(s,i,j):
                return tuple(z for k,z in enumerate(s) if k not in (i,j))+(2*(s[i]+s[j]),)
            def costs(s):
                if len(s)==1:
                    yield s[0]
                else:
                    for pair in combinations(range(len(s)),2):
                        yield from costs(merge(s,*pair))
            opts=[tuple(ord(ch)-97 for ch in re.findall(r'\b[a-f]\b',s))for s in labels]
            assert sorted(sum(opts,()))==list(range(6))
            values=[]
            for pair in opts:
                after=tuple(merge(q,*pair)for q in qs)
                # Every single row is possible. One fixed full tree for all rows is impossible.
                trees=tuple(tuple(costs(x))for x in after)
                assert max(map(min,trees))<=1264<min(map(max,zip(*trees)))
                v=[max(min(costs(merge(x,*p)))for x in after)for p in combinations(range(5),2)]
                values.append(min(v))
            assert sorted(values)[1]==1284
            assert min(values)<=1264
            return [i for i,v in enumerate(values)if v<=4*316]

        def secantbalance(p,labels):
            h2=F(*nums(p))
            good=[]
            for j,s in enumerate(labels):
                t=F(*nums(s))
                L2=h2*(1+t)**2
                delta=2*(1-L2)-t*t
                if delta<0 or delta>=t*t or not 0<L2<=1:continue
                # Exact arithmetic in Q[d] / (d^2-delta). Write vertical coordinates in units of L.
                if delta==0:
                    x=y=(t/2,0)
                else:
                    x,y=(t/2,F(1,2)),(t/2,F(-1,2))
                unit=(F(1),F(0))
                def add(a,b):return a[0]+b[0],a[1]+b[1]
                def neg(a):return -a[0],-a[1]
                def mul(a,b):return a[0]*b[0]+delta*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
                def div(a,b):
                    z=mul(a,(b[0],-b[1]))
                    n=b[0]**2-delta*b[1]**2
                    return z[0]/n,z[1]/n
                def pos(v):return v[0]>0 and v[0]**2>delta*v[1]**2
                def norm(a,b):return add(mul(a,a),mul((L2,0),mul(b,b)))
                q,v=div(unit,add(unit,neg(x))),div(unit,add(unit,neg(y)))
                p0,u=mul(neg(y),q),mul(x,v)
                S,T=norm(u,v),norm(p0,q)
                assert pos(add(S,neg(unit))) and pos(add(T,neg(unit)))
                assert add(div(add(S,neg(unit)),add(S,unit)),div(add(T,neg(unit)),add(T,unit)))==(t,0)
                assert div(q,add(T,neg(p0)))==div(v,add(S,u))==(1/(1+t),0)
                assert mul(add(u,neg(S)),q)==mul(v,add(p0,neg(unit)))
                assert mul(add(p0,T),v)==mul(q,add(u,unit))
                for b in (unit,neg(unit)):
                    assert pos(add(mul(add(u,b),q),neg(mul(add(p0,b),v))))
                good.append(j)
            return good

        def bisectorcode(p,labels):
            r,=nums(p)
            H,L=2*r,isqrt(1+3*r*r)
            assert L*L==1+3*r*r and r>1
            def record(U,k):
                assert L<abs(U)<=H
                w=1+F(U+1,r*r)  # z^2
                b=w/2
                zd=(r*r*(1-w)**2-1-w)/2
                assert 0<w<4 and w!=1 and zd>w/2 and zd*zd<=w
                S=b-zd
                assert S<0 and S==F(3*r*r+1-U*U,2*r*r)
                # Reduce both ratios (16),(17) modulo the quadratic for a,c.
                total,prod=S+2-b,S*S/(2*b)
                assert total>0 and total**2>=4*prod
                h=1-2*b
                assert (2*h+4*b)*S*S==4*b*prod
                assert h*h*(1-r*r)-2*S*h-8*b*S+4*b*total==0
                return 4*S-k*b
            good=[]
            for j,s in enumerate(labels):
                u,c=nums(s)
                assert u==4 and c<0
                target=F(c,4)
                for endpoint in (F(H),F(-H),F(H+L,2),F(-H-L,2)):
                    record(endpoint,-c)
                if abs(target)<H-L:
                    x=(H+L+target)/2
                elif 2*L<abs(target)<2*H:
                    x=target/2+min(abs(target)/2-L,H-abs(target)/2)/2
                else:
                    good.append(j)
                    continue
                y=target-x
                assert x!=y and record(x,-c)==record(y,-c)
            return good

        solver=locals()[a['name']]
        answers=[]
        for p in a['opening']:
            winners=solver(p,list(a['options'].values()))
            assert len(winners)==1
            answers.append(list(a['options'])[winners[0]])
        assert len(set(answers))==2
        return ''.join(answers)
    return check(spec)


def r52_aopse(spec):
    """Three analytic induction checks, using no stored answer or assessor data."""
    def check(a):
        from fractions import Fraction as F
        from itertools import product,combinations
        from re import fullmatch
        ctx='\n'.join([a.get('problem',''),*a.get('history',[])])
        def ladder(p,offers):
            b=int(fullmatch(r'The middle parameter is b=(\d+)\.',p)[1])
            if ctx.strip():
                assert 'c=3 and a=b+9' in ctx and '4H_(n+2)−4(p−1)H_(n+1)+(p−1)²H_n' in ctx
            a0,c=b+9,3
            P,Q,R=a0+b+c,a0*b+b*c+c*a0,a0*b*c
            def H(n):
                return F(sum(x*x*(y**(n+3)-z**(n+3)) for x,y,z in [(a0,b,c),(b,c,a0),(c,a0,b)]),
                         (a0-b)*(b-c)*(c-a0))
            h,i,j=map(H,range(3))
            assert (h,i,j)==(Q,P*Q-R,(P*P-Q)*Q-P*R)
            assert H(3)==P*j-Q*i+R*h
            out=[]
            for key,v in offers:
                s=int(fullmatch(r'First prove H_\(n\+1\)≥(\d+)H_n\.',v)[1])
                u=i-s*h
                assert u>0
                def seed(t):return j-s*i-t*u
                # Apply the actual recurrence to each ray of the nonnegative induction cone.
                def rays(t):
                    ret=[]
                    for x,y,z in ((1,0,0),(0,1,0),(0,0,1)):
                        B=s*x+y
                        C=s*B+t*y+z
                        D=P*C-Q*B+R*x
                        step=(B,C-s*B,D-s*C-t*(C-s*B))
                        final=4*C-4*(P-1)*B+(P-1)**2*x
                        ret.append((min(step),final))
                    return ret
                assert seed(b)>0 and all(m>=0 for m,g in rays(b))
                # The middle ray forces a lower bound for any real t, the seed forces an upper bound.
                low=max(F(0),F(P-1-s))
                high=(j-s*i)/u
                assert seed(high)==0 and rays(low)[1][1]==0 and rays(low-1)[1][1]==-4
                if low>high:
                    assert seed(low)<0
                else:
                    assert seed(low)>=0 and all(min(z)>=0 for z in rays(low))
                    out.append(key)
            return out

        def box(p,offers):
            orient=fullmatch(r'Use the (horizontal|vertical) component as U and the (horizontal|vertical) component as V\.',p)
            assert orient[1]!=orient[2]
            if ctx.strip():
                assert '(12,0)' in ctx and '12−t(u+v)' in ctx and '≤30' in ctx and '≤1/3' in ctx
            wx,wy=(3,1) if orient[1]=='horizontal' else (1,3)
            out=[]
            for key,v in offers:
                a0,b=map(int,fullmatch(r'Center the induction at \((\d+),(\d+)\)\.',v).groups())
                r,s=abs(12-a0),abs(b)
                constraints=[(-1,0,-r),(0,-1,-s)]
                first=[r,s]
                # At t=1/3 impose both signs for both coordinates at all four corners.
                # At t=0 the image is the seed. Each intermediate image is affine in t.
                for i,j,l in product((-1,1),repeat=3):
                    errors=[(-i,-j,36-4*a0-b),(i,-j,a0-4*b)]
                    for z,(u,w,d) in enumerate(errors):
                        first[z]=max(first[z],F(l*(d+u*r+w*s),3))
                        constraints.append((l*u-3*(z==0),l*w-3*(z==1),-l*d))
                assert max(3*first[0]+first[1],first[0]+3*first[1])<=15
                # The polyhedron is bounded below in both coordinates and the objective
                # is strictly increasing. Its minimum is attained at a vertex.
                corners=set()
                for (i,j,k),(x,y,z) in combinations(constraints,2):
                    D=i*y-j*x
                    if not D:continue
                    R,S=F(k*y-j*z,D),F(i*z-k*x,D)
                    if all(a*R+b0*S<=c for a,b0,c in constraints):
                        corners.add((R,S))
                assert corners
                if min(2*(wx*R+wy*S) for R,S in corners)<=30:out.append(key)
            return out

        def bridge(p,offers):
            h=int(fullmatch(r'The outside weight in the second operator uses h=(\d+)\.',p)[1])
            if ctx.strip():
                assert 'f(y/x⁴)⁴' in ctx and 'f(y/x²)^12' in ctx and 'x^(−h)' in ctx
            # Sharp powers of t/(1+t^2) at zero and infinity are +1 and -1.
            def ends(m,a,k,u):
                # y=x^k t. End exponents of x^a f(x) integral f(t)^m y^u dt/t.
                assert m+u>0 and -m+u<0
                return (a+1+k*u,a-1+k*u)
            init=ends(4,0,4,3)[0],ends(4,0,4,-3)[1]
            assert init[0]>=11 and init[1]<=-11
            one=ends(12,-h,2,11)[0],ends(12,-h,2,-11)[1]
            out=[]
            for key,v in offers:
                q=int(fullmatch(r'Start the induction with q=(\d+)\.',v)[1])
                assert -4<=q<=4 and one[1]<=q<=one[0]
                above,below=ends(4,0,4,q)
                # Exact upper and lower inequalities on the one real intermediate exponent.
                # L applied to the power must be O(x^q) at both ends as well.
                zero,inf=ends(12,-h,2,0)
                low,high=F(q-zero,2),F(q-inf,2)
                assert low<=high and low<12 and high>-12
                left,right=max(low,below),min(high,above)
                if left<=right and left<12 and right>-12:
                    s=F(max(-12,left)+min(12,right),2)
                    z,t=ends(12,-h,2,s)
                    assert z>=q>=t and below<=s<=above
                    out.append(key)
                else:
                    assert high<below or low>above or right<=-12 or left>=12
            return out
        offers=list(a['options'].items())
        method={'First':ladder,'Center':box,'Start':bridge}[offers[0][1].split()[0]]
        labels=[]
        for p in a['opening']:
            (letter,)=method(p,offers)
            labels.append(letter)
        assert len(labels)==len(set(labels))==2
        return ''.join(labels)
    return check(spec)


def r52_aopsf(spec):
    """Recover both proof choices using only each visible opening and the proposed first actions."""
    def check(a):
        from functools import lru_cache
        from itertools import combinations_with_replacement,product
        from re import fullmatch
        ctx='\n'.join([a.get('problem',''),*a.get('history',[])])
        options=a['options']
        if a['opening'][0].startswith('The second factor'):
            if ctx.strip():
                assert 'u=(−5,3,2)' in ctx and 'M(8,−8,0)=A' in ctx and 'at most four' in ctx
            # Twice the displayed index coordinates and 16 times the exponent of A.
            # These scales exactly represent every possible line through depth four.
            def point(s):return tuple(2*int(c.replace('−','-')) for c in s.split(','))
            U=point('−5,3,2')
            V=[point(fullmatch(r'The second factor uses v=\(([^)]+)\)\.',s)[1]) for s in a['opening']]
            @lru_cache(None)
            def images(line):
                x,y,z,t=line
                rot=[(x,y,z,t),(y,z,x,t),(z,x,y,t)]
                perm=rot+[(b,a,c,16-q) for a,b,c,q in rot]
                return frozenset(perm+[(-a,-b,-c,16-q) for a,b,c,q in perm])
            def mean(x,y):
                assert all((a+b)%2==0 for a,b in zip(x,y))
                return min(images(tuple((a+b)//2 for a,b in zip(x,y))))
            @lru_cache(None)
            def join(x,y):
                # Simultaneous symmetry commutes with averaging. Fix the first representative.
                return frozenset(mean(x,z) for z in images(y))
            initial=point('8,−8,0')+(16,)
            base=min(images(initial))
            @lru_cache(None)
            def targets(x):
                return [frozenset(z[3]for z in images(x)if z[:3]==t)for t in [U,*V]]
            winners=[[],[]]
            for k,s in options.items():
                left,right=fullmatch(r'Pair M\(([^)]+)\) with M\(([^)]+)\)\.',s).groups()
                first,second=[next(z for z in images(initial) if z[:3]==point(row)) for row in (left,right)]
                new=mean(first,second)
                assert new!=base
                seen=[set(),set(),set()]
                joint=[set(),set()]
                def grow(state):
                    W=[set().union(*row) for row in zip(*(targets(x) for x in state))]
                    for i,z in enumerate(W):seen[i].update(z)
                    for i in range(2):joint[i].update(product(W[0],W[i+1]))
                    if len(state)==5:return
                    nxt=set().union(*(join(x,y)for x,y in combinations_with_replacement(state,2)))
                    for z in nxt.difference(state):grow(state+(z,))
                grow((base,new))
                assert all(seen)
                for j,pairs in enumerate(joint):
                    if any(x+y==16 for x,y in pairs):winners[j].append(k)
                    else:assert all(x+y!=16 for x,y in pairs)
            images.cache_clear()
            join.cache_clear()
            targets.cache_clear()
        else:
            if ctx.strip():
                assert 'N_0=11' in ctx and 'J(2), J(3)' in ctx
            M=[int(fullmatch(r'Take the multiplier m=(\d+)\.',p)[1]) for p in a['opening']]
            def deduce(K):
                return ({x*y for x,y in combinations_with_replacement(K,2)}|{x-1 for x in K if x>2})-K
            winners=[[],[]]
            for k,s in options.items():
                a1,b=fullmatch(r'Prove J\((\d+)\) by grouping into (two|three) blocks\.',s).groups()
                x,r=int(a1),{'two':2,'three':3}[b]
                D={2,3,4}
                assert r in D and x%r==0 and x//r in D and x not in D
                def symbolic(K,m,budget):
                    # Current symbolic arity = p*N_k - q; both p and q are nondecreasing.
                    states={(1,0)}
                    for _ in range(budget):
                        states={(u,v)for p,q in states for u,v in ([(p*t,q*t)for t in K]+[(p,q+1)])
                                if m%u==0 and v<=1}
                        if (m,1) in states:return True
                    return False
                def replay(seq):
                    K=set(D)
                    for t in seq:
                        assert t in deduce(K)
                        K.add(t)
                    return K
                base=replay([x,12,11])
                # 11 prime requires 12. These two lines can always be moved immediately after x.
                assert all(11%d for d in range(2,11))
                states={frozenset(base)}
                for fixed in range(3,6):
                    for j,m in enumerate(M):
                        possible=any(symbolic(K,m,7-fixed) for K in states)
                        if possible:
                            assert not any(symbolic(K,m,6-fixed) for K in states)
                            if k not in winners[j]:winners[j].append(k)
                    if fixed<5:states={K|{z} for K in states for z in deduce(K)}
                # In isolation each symbolic step can be obtained in six lines.
                for m,S in [(55,[8,7,56,55]),(90,[6,5,15])]:
                    K=replay(S)
                    assert 11 not in K and symbolic(K,m,6-len(S))
        (u,),(v,)=winners
        assert u!=v
        return u+v
    return check(spec)


def r52_hle(spec):
    """HLE mathematical verifiers, entirely offline and independent of the author's labels."""


    def _pick(cases):
        won=[letter for letter,eligible in cases if eligible]
        if len(won)!=1:
            raise ValueError("No unique action")
        return won[0]


    def _rank(rows):
        from fractions import Fraction
        piv={}
        for row in rows:
            r=list(map(Fraction,row))
            for i in range(len(r)):
                if not r[i]:
                    continue
                if i not in piv:
                    piv[i]=[x/r[i] for x in r]
                    break
                r=[x-r[i]*y for x,y in zip(r,piv[i])]
        return len(piv)


    def _multipliers(a):
        from itertools import combinations
        def formal(indices):
            v=[0]*17
            for j in indices:
                if abs(j)==18:
                    continue
                u=min(abs(j),36-abs(j))
                v[u-1]+=(1 if j>0 else -1)*(1 if abs(j)<18 else -1)
            return v
        data=[(2,1),(2,2),(2,4),(2,5),(2,8),(4,1),(4,4)]
        rows={letter:formal([k+i*36//d for i in range(d)]+[-d*k])
              for letter,(d,k) in zip("abcdefg",data)}
        targets={"common":[1,-8,-14,-16,-17], "X":[1,-2,5,-8,-13,16,-17],
                 "Y":[1,-2,4,-5,-8,10,13,-14,-17]}
        pairs={}
        for name,t in targets.items():
            triples=[]
            for support in combinations(rows,3):
                r=[rows[k]for k in support]
                if _rank(r)==_rank(r+[formal(t)]):
                    triples.append(support)
            assert len(triples)==3 and set().union(*map(set,triples))==set(rows)
            pairs[name]={u for p in triples for u in combinations(p,2)}
        def choose(o):
            works=pairs["common"] & pairs[o[-2]]
            assert len(works)==2
            return _pick((k,any(v[-2] in u for u in works))for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _compressions(a):
        from itertools import combinations
        moves=dict(zip("abcdefghi",("51","62","73","84","31","42","75","86","83")))
        def works(X,Y,letters):
            todo=[set(X)]
            seen=set()
            while todo:
                A=todo.pop()
                if frozenset(A) in seen:
                    continue
                seen.add(frozenset(A))
                if len(A & set(Y))<2:
                    return True
                for k in letters:
                    x,y=moves[k]
                    if x in A and y not in A:
                        todo.append(A-{x}|{y})
            return False
        def choose(o):
            records=[("2347","3467"),("3458","3456"),("3468",o[-5:-1])]
            legal=[{t for t in combinations(moves,4) if works(x,y,t)} for x,y in records]
            good=set.intersection(*legal)
            assert good
            options={k:t.split(",")[0][-1] for k,t in a["options"].items()}
            for u in options.values():
                assert all(any(u in t for t in family) for family in legal)
                for x,y in records:
                    assert len(set(x)&set(y))==3
                    i,j=moves[u]
                    assert i not in x or j in x
            return _pick((k,any(u in t for t in good)) for k,u in options.items())
        return "".join(map(choose,a["opening"]))


    def _resonance(a):
        from fractions import Fraction as F
        from math import comb
        def moment(f,m=0):
            return sum(F(x,j+m+1)for j,x in enumerate(f))
        def D(f):
            return [moment(f,m) for m in (2,1,0)]
        W=D([6,12])
        W[0]-=F(25,2)
        assert not moment(W) and moment(D([1]))==F(11,12)
        def choose(o):
            r=int(o[-2])
            h=[0]*(r-2)+[140*(-1)**i*comb(4,i)*(r+i)*(r+i-1)for i in range(5)]
            c,y,z=D(h)
            assert not y and not z and moment(D(W))==F(293,120)
            v=[W[0]+c]+W[1:]  # v(t)=t*v
            u0=-F(403,120)
            u2=moment(D(v))   # (1-t)Pu=u0+t^2*u2
            residue=u0+u2
            assert residue in {0,-F(55,108)}
            return _pick((k,bool(residue)==s.startswith("Rule out")) for k,s in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _responses(a):
        from fractions import Fraction as F
        def choose(o):
            J=F(o.split("=")[1].rstrip("."))
            K={F(5,16):F(1,15),F(11,32):F(1,18)}[J]
            g=lambda s:F(1,s)+F(33,64)*s-J*max(s-2,0)
            def passes(e):
                slack=lambda s:F(1,16)+K*abs(e-s)-abs(g(s)-g(e))
                if min(map(slack,[1,2,4]))<0:
                    return False
                for left,right in ((1,2),(2,4)):
                    A=F(33,64)-(J if left==2 else 0)+(K if e<=left else -K)
                    B=g(left)-g(e)+F(1,16)+K*abs(left-e)-F(1,left)-A*left
                    if A*left**2<1<A*right**2 and B<0 and B*B>4*A:
                        assert slack(F(3,2))<0
                        return False
                return True
            states={e:passes(e) for e in (1,2,4)}
            # Piecewise convexity reduces the full threshold to the maximum of these three.
            assert sum(states.values())==2
            return _pick((k,not states[int(v.split("{")[1][0])])for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _saddleclock(a):
        from math import comb
        from fractions import Fraction as F
        def C(n,k):
            return comb(n,k) if 0<=k<=n else 0
        def seq(op,n):
            if "(−1)" in op:
                return sum((-1)**(n+k)*C(2*n,k)*C(4*n,3*n-k)for k in range(2*n+1))
            if "C(n,k)²" in op:
                return sum(C(n,k)**2*C(2*n,n) for k in range(n+1))
            assert "3n−2k" in op
            return sum(C(2*n,k)*C(2*n,3*n-2*k)for k in range(2*n+1))
        def choose(o):
            sign=-1 if "a=−1" in o else 1
            def mul(x,y):
                out=[0]*(len(x)+len(y)-1)
                for i,u in enumerate(x):
                    for j,v in enumerate(y):
                        out[i+j]+=u*v
                return out
            p=[F(1,2),F(1,2)]
            Z=[-F(1,2),F(1,2)]
            q=mul([1,1],[(1+sign)*u+(3-sign)*v for u,v in zip(mul(p,p),mul(Z,Z))])
            fac=mul([1,1],([1,-2,1] if sign==-1 else [1,0,1]))
            assert q==fac
            # Formal proof by factorization above and binomial expansion. Distinguish wrong series at n=2.
            w=[1]
            c=[]
            for n in range(6):
                c.append(w[3*n])
                w=mul(mul(w,q),q)
            assert all(seq(op,1)==4 for op in a["options"].values())
            assert len({seq(op,2) for op in a["options"].values()})==3
            return _pick((k,[seq(op,n)for n in range(len(c))]==c)for k,op in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _nestings(a):
        from itertools import combinations,product
        blocks="0246 1357 0145 2367 0347 1256 0123 4567 0257 1346 0167 2345 0356 1247".split()
        assert all(sum(set(t)<=set(b)for b in blocks)==1 for t in combinations("01234567",3))
        def splits(b):
            w,x,y,z=b
            return [{w+x,y+z},{w+y,x+z},{w+z,x+y}]
        def covers(i,used,path):
            if i==len(blocks):
                assert len(used)==28
                yield path
                return
            for s in splits(blocks[i]):
                if not s & used:
                    yield from covers(i+1,used|s,path+[s])
        rows=list(covers(0,set(),[]))
        records=[]
        for r,b in product(rows,rows):
            if "02" in r[0] and "01" in r[2] and all(x!=y for x,y in zip(r,b)):
                rem,=[t for t in splits("2345") if t not in (r[11],b[11])]
                records.append((b[9],rem))
        assert len(rows)==24 and len(records)==4
        assert all(any(t==r for _,r in records) for t in splits("2345"))
        def choose(o):
            blank=[r for b,r in records if o[-3:-1] in b]
            return _pick((k,any(op.split()[2] in r for r in blank))for k,op in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _fanloops(a):
        def move(j,c):
            return c[(c.index(j)+1)%len(c)] if j in c else j
        def choose(o):
            m=o.split("(")[1].split(")")[0]
            graph={str(i)+s:set()for i in range(1,7)for s in "LH"}
            for word in (["123456"],["15",m,"13526"],["16352",m,"1623"]):
                p={}
                for j in "123456":
                    v=j
                    for c in word:
                        v=move(v,c)
                    graph[j+"L"].add(v+"H")
                    graph[v+"H"].add(j+"L")
                    p[j]=v
                cur="1"
                for _ in range(5):
                    cur=p[cur]
                    assert cur!="1"
                assert p[cur]=="1"
            todo=["1L"]
            seen=set()
            while todo:
                i=todo.pop()
                seen.add(i)
                todo.extend(graph[i]-seen)
            x="".join(sorted(v[0]for v in seen if v[1]=="L"))
            y="".join(i for i in "123456" if i not in x)
            assert len(x)==3
            todo=[y[0]+"L"]
            while todo:
                i=todo.pop()
                seen.add(i)
                todo.extend(graph[i]-seen)
            assert len(seen)==12
            return _pick((k,x in v and y in v) for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _splitmass(a):
        from fractions import Fraction as F
        from itertools import product
        tree=[(7,9),(7,4),(7,10),(7,2),(9,1),(9,6),(4,11),(4,12),(4,3),(10,8),(10,13),(2,5)]
        root={7:[0]*12}
        for i,(x,y) in enumerate(tree):
            v=root[x].copy()
            v[i]=1
            root[y]=v
        def dot(x,y):
            return sum(a*b for a,b in zip(x,y))
        def choose(o):
            last=tuple(map(int,o.split("{")[1].split("}")[0].split(",")))
            pairs=[(1,11),(12,8),last]
            P=[[x-y for x,y in zip(root[i],root[j])]for i,j in pairs]
            G=[[dot(r,t) for t in P]for r in P]
            assert all(abs(x)==(4 if i==j else 1)for i,row in enumerate(G)for j,x in enumerate(row))
            # Each Gram matrix is sign-conjugate to 5I-J or 3I+J, J the all-ones matrix.
            pos=G[0][1]*G[1][2]*G[2][0]
            assert any(all(G[i][j]*s[i]*s[j]==pos for i in range(3) for j in range(i))for s in product([-1,1],repeat=3))
            penalty=F(3,16)
            valid=penalty*(5 if pos<0 else 6)<=1
            assert 5*penalty<1
            def slack(h):
                return sum((h[i]-h[j])**2 for i,j in tree)-penalty*sum((h[i]-h[j])**2 for i,j in pairs)
            test=[]
            for s in product([-1,1],repeat=3):
                w=[dot(t,s)for t in zip(*P)]
                h={i:dot(r,w)for i,r in root.items()}
                lo,hi=min(h.values()),max(h.values())
                test.append(slack({i:F(v-lo,hi-lo)for i,v in h.items()}))
            assert (min(test)>=0)==valid
            return _pick((k,v.startswith("Verify")==valid) for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _squarering(a):
        from itertools import product
        from math import isqrt
        def codes(n):
            return [complex(i,j)for i in range(1,isqrt(n)+1)for j in range(1,isqrt(n)+1) if i*i+j*j==n]
        sides=[codes(n)for n in (65,250,170,325)]
        assert list(map(len,sides))==[4,4,4,6]
        def choose(o):
            x0=complex(*map(int,o.split("(")[1].split(")")[0].split(",")))
            viable=set()
            fits=set()
            closes=set()
            for seq in product(*sides):
                es=[z*1j**i for i,z in enumerate(seq)]
                x=x0
                corners=[]
                for e in es:
                    corners.extend((x,x+e,x-e*1j,x+e-e*1j))
                    x+=e
                if x==x0:
                    closes.add(seq[0])
                    assert all((e.conjugate()*f).imag>0 for e,f in zip(es,es[1:]+es[:1]))
                if all(0<=v.real<=48 and 0<=v.imag<=48 for v in corners):
                    fits.add(seq[0])
                    if x==x0:
                        viable.add(seq[0])
            opts={k:complex(*map(int,v.split("(")[1].split(")")[0].split(",")))for k,v in a["options"].items()}
            assert len(viable)==1 and set(opts.values())<=fits & closes
            return _pick((k,x in viable)for k,x in opts.items())
        return "".join(map(choose,a["opening"]))


    def _firstreturn(a):
        from fractions import Fraction as F
        import re
        rows=re.findall(r"(?m)^[A-L]\s+([+-]{7})\s+(\d+)$","\n".join(a["history"]))
        assert len(rows)==12
        yes=set()
        for i,(s,n) in enumerate(rows):
            diff=den=F(1)
            for sign in s:
                diff*=2 if sign=="+" else F(1,2)
                den+=diff
            assert 8*den==int(n)
            if den<=9:
                yes.add(i)
        def cells(T,j):
            P={i for i in T if rows[i][0][j-1]=="+"}
            return P,T-P
        def close(T,pool,k):
            if not T-yes or not T&yes:
                return True
            return k>0 and any(all(close(t,pool-{j},k-1)for t in cells(T,j))for j in pool)
        def choose(o):
            allowed=set(range(1,8))-{int(o.split("lead ")[1][0])}
            def works(j):
                assert j in allowed
                ts=cells(set(range(12)),j)
                assert all(len(t)==6 and len(t&yes)==3 for t in ts)
                nxt=allowed-{j}
                menus=[{x for x in nxt if all(close(z,nxt-{x},1)for z in cells(t,x))}for t in ts]
                assert any(menus) and not set.intersection(*menus)
                return all(menus)
            return _pick((k,works(int(s[-2])))for k,s in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def check(a):
        return {"multipliers":_multipliers,"compressions":_compressions,"resonance":_resonance,
                "responses":_responses,"saddleclock":_saddleclock,"nestings":_nestings,
                "fanloops":_fanloops,"splitmass":_splitmass,"squarering":_squarering,
                "firstreturn":_firstreturn}[a["name"]](a)
    return check(spec)


def r52_hleb(spec):
    """Second HLE group. Compute decisions from the mathematical constraints only."""


    def _pick(cases):
        won=[letter for letter,eligible in cases if eligible]
        if len(won)!=1:
            raise ValueError("No unique action")
        return won[0]


    def _gridorbits(a):
        import re
        def move(K,d):
            u,v=d
            return frozenset(((x+u)%60,(y+v)%60,z)for x,y,z in K)
        def reps(D):
            return min(tuple(sorted(move(D,(-x,-y))))for x,y,z in D if z=="O")
        def choose(o):
            block=[1,5,9,int(o[-3:-1])]
            y=0
            K=set()
            for i in range(20):
                K.add((3*i,3*y,"O"))
                y=(y+block[i%4])%20
                K.add((3*i,3*y,"X"))
            assert y==0 and len({v for _,v,z in K if z=="O"})==20
            def diagram(u,v):
                blocks=[move(K,p) for p in [(0,0),u,v]]
                D=frozenset.union(*blocks)
                assert all(len({p[i] for p in D if p[2]==s})==60 for s in "OX" for i in (0,1))
                return D,sorted(reps(blocks[i]|blocks[i-1]) for i in range(3))
            ref,pairs=diagram((16,28),(32,44))
            matches=set()
            for _ in range(4):
                matches.add(reps(ref))
                ref={(-y%60,x,z) for x,y,z in ref}
            assert len(matches)==4
            def valid(s):
                x,y,u,v=map(int,re.findall(r"\d+",s))
                D,P=diagram((x,y),(u,v))
                assert P==pairs
                return reps(D) in matches
            return _pick((k,valid(t))for k,t in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _crimps(a):
        from functools import lru_cache
        from itertools import combinations
        @lru_cache(None)
        def reduce(gaps,marks):
            if len(gaps)==2:
                assert gaps==(60,60)
                return int(gaps[0]==gaps[1]>0 and marks in ("MM","??"))
            count=0
            for i in range(len(gaps)):
                g=gaps[i:]+gaps[:i]
                m=marks[i:]+marks[:i]
                if g[0]<=min(g[-1],g[1]) and (m[0]!=m[1] or m[0]=="?"):
                    nxt=g[2:-1]+(g[-1]-g[0]+g[1],)
                    count+=reduce(nxt,m[2:])
            return count
        A=(35,35,55,40,40,25,25,20,25,60)
        B=(40,20,25,50,30,30,30,40,55,40)
        assert (reduce(A,"?"*10),reduce(B,"?"*10))==(48,36)
        words={"".join("M" if i in t else "V"for i in range(10))for t in combinations(range(10),6)}
        first={w for w in words if reduce(A,w)}
        second={w for w in words if reduce(B,"".join(w[int(j)] for j in "0425968173"))}
        def choose(o):
            tests=[]
            for k,v in a["options"].items():
                prefix=v.split()[1].replace(",","")
                choices={w for w in words if w.startswith(prefix)and (w[3]==w[6])==("equal" in o)}
                assert choices & first and choices & second
                tests.append((k,bool(choices&first&second)))
            return _pick(tests)
        return "".join(map(choose,a["opening"]))


    def _stopdeficit(a):
        from fractions import Fraction as F
        from math import comb
        import re
        m=F(32,5)
        def choose(o):
            k=int(o[-2])
            # Count position sets by the position of the k-th one, independently of the gap argument.
            f=[sum(F((16-t)*comb(t-1,k-1)*comb(16-t,s-k),comb(16,s))
                   for t in range(k,17))if s>=k else 0 for s in range(17)]
            oks=[]
            bounds={}
            for key,op in a["options"].items():
                p,q,r=map(int,re.findall(r"\d+",op))
                cyc=[(p,q,r),(q,r,p),(r,p,q)]
                w={x:(F(192,5)+m-(y+z)*m+y*z)/((x-y)*(x-z)) for x,y,z in cyc}
                assert min(w.values())>0 and sum(w.values())==1
                assert sum(x*w[x]for x in w)==m and sum(x*(x-1)*w[x]for x in w)==F(192,5)
                def Q(t):
                    return sum(F(f[x]*(t-y)*(t-z),(x-y)*(x-z))for x,y,z in cyc)
                assert all(Q(t)>=f[t]for t in (0,16))
                oks.append((key,all(Q(t)>=f[t]for t in range(17))))
                bounds[key]=sum(w[t]*f[t]for t in w)
            winner=_pick(oks)
            assert all(bounds[winner]>b for j,b in bounds.items() if j!=winner)
            return winner
        return "".join(map(choose,a["opening"]))


    def _indexproof(a):
        import re
        s=[0,1,1]
        dep={}
        records=[]
        for i in range(3,51):
            x=i-s[i-1]-1
            y=i-s[i-2]-1
            assert min(x,y)>0
            s.append(s[x]+s[y])
            dep[i]={j for j in (x,y) if j>4}
            if i>4 and i in [int(r.split("|")[0]) for r in a["history"][1].splitlines()]:
                records.append([i,x,y,s[i]])
        assert records==[list(map(int,re.findall(r"\d+",r))) for r in a["history"][1].splitlines()]
        def choose(o):
            goals=set(map(int,re.findall(r"\d+",o)))
            V=set(goals)
            while any(dep[i]-V for i in V):
                V|=set.union(*(dep[i]for i in V))
            assert len(V)==13 and V<={r[0] for r in records}
            def possible(first):
                assert not dep[first] and first in V
                states={frozenset([first])}
                for step in range(2,len(V)+1):
                    new=set()
                    for S in states:
                        for i in V-S:
                            if dep[i]-S:
                                continue
                            done=S|{i}
                            needed=goals.union(*(dep[t]for t in V-done))
                            if len(done&needed)<=3:
                                new.add(done)
                    states=new
                    if step<=6:
                        assert states
                return bool(states)
            return _pick((k,possible(int(v[-2])))for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _waxbars(a):
        from itertools import product
        import re
        def possible(r):
            # Enumerate actual horizontal placements independently of the monotone-height argument.
            all_counts=set()
            final=[]
            for starts in product(*(range(max(1,5-k),min(4,9-k)+1)for k in r)):
                red=[set(range(j,j+k)) for j,k in zip(starts,r)]
                cols=[[i for i in range(7) if j not in red[i]]for j in range(1,9)]
                if sorted(map(len,cols))!=list(range(8)) or cols[3]:
                    continue
                if any(t and t[-1]-t[0]+1!=len(t)for t in cols):
                    continue
                n=sum(i+2 in t for i,t in enumerate(red))
                all_counts.add(n)
                if sum(i+1 in t for i,t in enumerate(red))==4 and sum(8-i in t for i,t in enumerate(red))==3:
                    final.append(n)
            assert final and {4,5}<=all_counts
            return final
        data={k:possible(list(map(int,re.findall(r"\d",v)))) for k,v in a["options"].items()}
        assert sorted(map(len,data.values()))==[4,5,7]
        def choose(o):
            n=4 if "four" in o else 5
            return _pick((k,n in counts) for k,counts in data.items())
        return "".join(map(choose,a["opening"]))


    def _poleframes(a):
        import re
        # A product acts on angles, measured in twelfths of a turn, by x -> s*x+r.
        def product(word):
            r,s=0,1
            for t in word:
                r=(r+s*int(t[1:]))%12
                if t[0]=="F":
                    s=-s
            assert s==1
            return r
        def choose(o):
            j=int(re.search(r"j=(\d+)",o).group(1))
            old=[product(["F1","R"+str(j),"F3","R5"]),product(["R4","F2","R5","F3"])]
            def works(t):
                word=re.findall("[RF][0-9]",t.translate(str.maketrans("₀₁₂₃₄₅₆₇₈₉","0123456789")))
                assert len(word)==8
                new=[product(word[:4]),product(word[4:])]
                assert all(v in (u,-u%12) for u,v in zip(old,new))
                return any(all((s*u-v)%12==0 for u,v in zip(old,new)) for s in [-1,1])
            return _pick((k,works(v))for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _pixelproof(a):
        import re
        from itertools import combinations
        def label(i,j):
            return "ABCDE"[i]+str(j+1)
        sites={label(i,j):{label(p,q)for p,q in ((i,j),(i+1,j),(i,j+1),(i-1,j),(i,j-1))
                           if 0<=p<5 and 0<=q<5}for i in range(5)for j in range(5)}
        def step(X):
            return {j for j,S in sites.items()if len(X&S)>=3}
        inputs=re.findall("[A-E][1-5]",a["history"][0])
        assert len(inputs)==len(set(inputs))==13
        # Every proof using fewer inputs can be padded to eight for this monotone rule.
        branches={k:[] for k in a["options"]}
        for T in combinations(inputs,8):
            t1=step(set(T))
            t3=step(step(t1))
            for k,v in a["options"].items():
                if set(re.findall("[A-E][1-5]",v))<=t3:
                    branches[k].append(t1)
        assert sorted(map(len,branches.values()))==[3,11]
        assert all(sum("C5" in X for X in arr)==1 for arr in branches.values())
        def choose(o):
            goals=set(re.findall("[A-E][1-5]",o))
            assert len(goals)==2 and all(not goals<=x for arr in branches.values()for x in arr)
            return _pick((k,goals<=set.union(*arr))for k,arr in branches.items())
        return "".join(map(choose,a["opening"]))


    def check(a):
        return {"gridorbits":_gridorbits,"crimps":_crimps,"stopdeficit":_stopdeficit,
                "indexproof":_indexproof,"waxbars":_waxbars,"poleframes":_poleframes,
                "pixelproof":_pixelproof}[a["name"]](a)
    return check(spec)


def r52_hlec(spec):
    """Small mathematical certificates for the third HLE group. No corpus access."""


    def _pick(cases):
        won=[letter for letter,eligible in cases if eligible]
        if len(won)!=1:
            raise ValueError("No unique action")
        return won[0]


    def _logtails(a):
        from fractions import Fraction as F
        import re
        # Exponents of s, log(1/s), log log(1/s), log log log(1/s) near 0.
        # At the first unequal exponent after s^-1 the log factor must have power below -1.
        def finite(v):
            if v[0]!=-1:
                return v[0]>-1
            return next((x for x in v[1:] if x!=-1),-1)<-1
        def add(*terms):
            return tuple(sum(x) for x in zip(*terms))
        def choose(o):
            p=int(re.search(r"a=(\d+)",o).group(1))
            weight=(1,3,p,0)
            kernel=(0,1,0,0)  # integrated twice, log(b/s)-1+s/b comparable to log(1/s)
            prop=(-1,-2,-1,-1)
            inv=tuple(-x for x in weight)
            assert finite(inv) and not finite((-1,-1,-F(p,2),0))
            upper=finite(add(kernel,kernel,inv))
            witness=finite(add(weight,prop,prop)) and not finite(add(kernel,prop))
            assert upper!=witness
            return _pick((k,upper if "uniform" in v else witness)for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _signrows(a):
        import re
        from itertools import product,combinations
        from fractions import Fraction as F
        def test(d):
            # Twenty times the prescribed moment matrix before any coordinate changes.
            M=[[20 if i==j else 20-d[tuple(sorted((i,j)))]for j in range(1,6)]for i in range(1,6)]
            A=[list(map(F,r))for r in M]
            while A:
                assert A[0][0]>0
                A=[[A[i][j]-A[i][0]*A[0][j]/A[0][0]for j in range(1,len(A))]for i in range(1,len(A))]
            for S in combinations(range(5),4):
                lo,hi=-20,20
                for v in product((-1,1),repeat=3):
                    z=dict(zip(S,(1,)+v))
                    n=20+sum(M[i][j]*z[i]*z[j]for i,j in combinations(S,2))
                    if v[0]*v[1]*v[2]>0:
                        lo=max(lo,-n)
                    else:
                        hi=min(hi,n)
                assert lo<=hi
            r=[M[i][4]*(1 if i<2 else -1)for i in range(4)]
            if abs(sum(r))>4:
                # Every even T satisfies 2|T|<=T^2. Here E[T^2]=2/5.
                return False
            data=[]
            for x,y in product((1,-1),repeat=2):
                h=(1,x,y,x*y)
                m=4 if sum(h)==4 else 52
                u=sum(v*w for v,w in zip(h,r))
                for z in [-1,1]:
                    data.append(((1,x,-y,-x*y,z),m//2+z*u))
            assert min(t for _,t in data)>=0 and sum(t for _,t in data)==160
            return all(sum(t for w,t in data if w[i-1]!=w[j-1])==4*n for (i,j),n in d.items())
        def choose(o):
            d={(1,2):26,(3,4):26,(1,3):14,(1,4):14,(2,3):14,(2,4):14,(1,5):int(o[-3:-1])}
            return _pick((k,test({**d,**dict(zip(((2,5),(3,5),(4,5)),map(int,re.findall(r"\d+",t))))}))
                         for k,t in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _gapcurves(a):
        from collections import Counter
        import re
        def histogram(X):
            assert len(set(X))==len(X)==12
            D=Counter(x-y for x in X for y in X)
            assert {k for k in D if k>0}==set(range(1,21))|{22,24,26}
            assert sum(k*k*n for k,n in D.items())==16678
            return D
        choices={k:histogram(list(map(int,re.findall(r"\d+",v))))for k,v in a["options"].items()}
        assert sorted(d[1]for d in choices.values())==[3,4,5]
        def choose(o):
            m=int(re.search(r"m=(\d+)",o).group(1))
            d=histogram([0,2,6,7,9,13,20,22,26,m,m+2,m+6])
            assert d==histogram([30+6-i+j for i in [0,2,6]for j in [0,7,m,20]])
            return _pick((k,x==d)for k,x in choices.items())
        return "".join(map(choose,a["opening"]))


    def _ringlayers(a):
        from fractions import Fraction as F
        from itertools import product
        import re
        for i in range(9):
            h=1+F(4*i,5)
            assert 1<=h<=F(42,5)-1
        # 144 sin²(pi/24) = 72-18*(sqrt(6)+sqrt(2)).
        assert F(6)>F(2449,1000)**2 and F(2)>F(1414,1000)**2
        assert 72-18*F(3863,1000)<3 and 72-18*F(3865,1000)>2
        assert F(6)<F(2450,1000)**2 and F(2)<F(1415,1000)**2
        assert 72-36*F(7,4)>4 and F(8,5)**2+2>4 and F(4,5)**2+3<4 and F(12,5)>2
        P=(0,4,13)
        def near(d,span):
            return all(min((d+x-y)%24,(y-x-d)%24)>=(2 if span==1 else 1) for x in P for y in P)
        moves=[d for d in range(24) if near(d,1)]
        assert moves==[2,6,7,17,18,22]
        join={(p,q) for p in moves for q in moves if near(p+q,2)}
        ends=[set() for _ in range(24)]
        for path in product(moves,repeat=4):
            if all(z in join for z in zip(path,path[1:])):
                ends[sum(path)%24].add(path[-1])
        def choose(o):
            top=int(o[-3:-1])
            def valid(t):
                p=int(re.search(r"phase (\d+)",t).group(1))
                left,right=ends[p],ends[(top-p)%24]  # reversibility of increment order
                assert len(left)==len(right)==2
                return any((i,j)in join for i in left for j in right)
            return _pick((k,valid(v))for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def check(a):
        return {"logtails":_logtails,"signrows":_signrows,"gapcurves":_gapcurves,
                "ringlayers":_ringlayers}[a["name"]](a)
    return check(spec)


def r52_hled(spec):
    """Late HLE group. Recompute decisions directly from the mathematical constraints."""


    def _pick(cases):
        won=[letter for letter,eligible in cases if eligible]
        if len(won)!=1:
            raise ValueError("No unique action")
        return won[0]


    def _sampledroots(a):
        from itertools import product
        from math import prod
        def choose(o):
            s=int(o[-2])
            # At least one root per residue by the signs at infinity. The fifth is integral
            # by Vieta, so the bound on squared sum confines every root to [-6,6].
            reps=[[x for x in range(-6,7) if x%4==j]for j in range(4)]
            possible=set()
            near=set()
            for u in product(*reps):
                t=u+(s-sum(u),)
                if sum(x*x for x in t)>38:
                    continue
                P=lambda n:prod(n-r for r in t)
                bad=[n for n in range(min(t)-4,max(t)+1) if P(n)*P(n+4)<0]
                if not any(-5<=n<=2 for n in bad):
                    near.add(bool(P(0)))
                if not bad:
                    possible.add(bool(P(0)))
            assert near=={True,False} and False in possible
            return _pick((k,t.startswith("Admit")==(True in possible))for k,t in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _trailcodes(a):
        from collections import Counter
        from itertools import combinations
        words=["".join(t.split()[1:])for t in a["history"][0].splitlines()if t.startswith(("Old ","New "))]
        def path(w):
            adj={x:set()for x in w}
            for x in w:
                assert w.count(x)==2
                inside=w[w.index(x)+1:w.rindex(x)]
                adj[x]={y for y in w if inside.count(y)==1}
            assert sorted(map(len,adj.values()))==[1,1]+[2]*9
            p=[next(x for x in w if len(adj[x])==1)]
            while len(p)<11:
                y,=adj[p[-1]]-set(p)
                p.append(y)
            return p
        def table(w,p):
            pair=[(w.index(x),w.rindex(x))for x in p]
            counts={}
            for n in range(12):
                for S in combinations(range(11),n):
                    succ=list(range(1,len(w)))+[0]
                    for j in S:
                        x,y=pair[j]
                        succ[x],succ[y]=succ[y],succ[x]
                    seen=set()
                    circuits=0
                    for y in range(len(w)):
                        if y in seen:
                            continue
                        circuits+=1
                        while y not in seen:
                            seen.add(y)
                            y=succ[y]
                    counts[S]=circuits-1
            return counts
        old,new=map(path,words)
        t=table(words[0],old)
        assert t==table(words[1],new)
        assert all(t[S]==v for k,v in t.items()for S in [tuple(10-i for i in reversed(k))])
        def distance(i):
            assert Counter(v for S,v in t.items()if i in S and len(S)==2)=={0:2,2:8}
            assert Counter(v for S,v in t.items()if i in S and len(S)==4)=={0:14,2:82,4:24}
            return min(i,10-i)
        def choose(o):
            d=distance(old.index(o[-2]))
            return _pick((k,distance(new.index(v[-2]))==d)for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _squareplates(a):
        from fractions import Fraction as F
        from itertools import combinations
        import re
        def dot(x,y):
            return x[0]*y[0]+x[1]*y[1]
        def plus(x,y,s=1):
            return x[0]+s*y[0],x[1]+s*y[1]
        def J(x):
            return -x[1],x[0]
        def centers(A,B):
            h=plus(A[0],A[1])
            D=J(plus(h,plus(B[0],B[1]),-1))
            assert dot(D,D)>0
            t=F(dot(D,h),dot(D,D))
            return {(0,0),(t*D[0],t*D[1])}
        def fits(A,X,strict=True):
            p,q,r=A
            assert dot(p,q)==0
            U=plus(X,q,-1)
            if not dot(U,U):
                U=J(plus(X,p,-1))
            if dot(U,r)<0:
                U=tuple(-t for t in U)
            V=J(U)
            h=dot(U,r)
            if h<=0:
                return False
            for c,z,n,t in ((p,r,U,V),(q,J(r),V,U)):
                for s in [-1,1]:
                    y=plus(plus(c,z,s),X,-1)
                    if dot(y,n)!=s*h or (strict and abs(dot(y,t))>=h):
                        return False
            return True
        def choose(o):
            a1=((-1,-3),(9,-3),(1,30))
            a2=((0,8),(int(re.search(r"k=(\d+)",o).group(1)),0),(48,18))
            def ok(op):
                x,y,z,w=map(int,re.findall(r"-?\d+",op.replace("−","-")))
                plates=(a1,a2,((x,y),(z,w),(48,18)))
                assert all(fits(A,(0,0),False)for A in plates)
                for A,B in combinations(plates,2):
                    assert any(fits(A,X) and fits(B,X)for X in centers(A,B))
                return any(all(fits(A,X) for A in plates)for X in centers(a1,a2))
            return _pick((k,ok(v))for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _widthcheck(a):
        from fractions import Fraction as F
        import re
        # Square F(t) at x=t². Isolate both roots of the stationary quadratic rationally.
        C=lambda x:x*(1-x)**2*(1-3*x)**4
        Q=lambda x:1-18*x+21*x*x
        lo,hi=F(797,1000),F(798,1000)
        assert Q(0)>0>Q(F(1,16)) and Q(lo)<0<Q(hi)
        assert hi<F(894,1000)**2
        cap=max(F(1,16),hi*(1-lo)**2*(3*hi-1)**4)
        def choose(o):
            k=F(re.search(r"a=(\d+/\d+)",o).group(1))
            assert 128-3*k-F(25+2*32**2+2*5*224,64)>0
            assert all(C(F(j,20)**2)<k*k for j in range(1,21))
            passes=cap<k*k
            fails=C(F(4,5))>k*k
            assert passes!=fails
            return _pick((j,passes if v.startswith("Certify") else fails)for j,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def check(a):
        return {"sampledroots":_sampledroots,"trailcodes":_trailcodes,"squareplates":_squareplates,
                "widthcheck":_widthcheck}[a['name']](a)
    return check(spec)


def r52_hlee(spec):
    """Finite checks for proof continuations, using the visible problem, history, options and premise."""


    def check(a):
        from fractions import Fraction as F
        from itertools import product,combinations
        import re

        text=" ".join(" ".join(a["history"]).split())
        opts=a["options"]

        def sole(flags):
            result,=[key for key,valid in flags.items()if valid]
            return result

        def strip():
            # Walk the actual connector graph. No advance assumption about how
            # often a walk may change rows in the same direction.
            assert "self-avoiding" in a["problem"] and "five-edge" in text
            assert "2L_n+5" in text and "i↦5−i" in text and "undirected" in text
            M=int(re.search(r"rows 0 through (\d+)",text,re.I)[1])
            j,k=map(int,re.search(r"d,(\d+),(\d+) respectively",text).groups())
            def pair(s):return tuple(map(int,s))
            core=[pair(v)for v in re.search(r"(\d\d), (\d\d), (\d\d) and",text).groups()]
            additions={key:pair(re.search(r"Add (\d\d)",t)[1])for key,t in opts.items()}
            def copies(pairs):
                return set(pairs)|{(M-x,M-y)for x,y in pairs}
            def choose(d):
                rows=range(M+1)
                adj={(i,r):set()for i in range(4)for r in rows}
                for i,w in enumerate((d,j,k)):
                    for r,s in product(rows,repeat=2):
                        if abs(r-s)==w:
                            adj[i,r].add((i+1,s))
                            adj[i+1,s].add((i,r))
                def extend(w):
                    if len(w)==6:
                        if w[-1][0]==3:yield w[0][1],w[-1][1]
                        return
                    for v in adj[w[-1]]:
                        if v in w or (len(w)<5 and v[0]not in (1,2)):continue
                        yield from extend(w+[v])
                links={p for x in rows for p in extend([(0,x)])}
                def join(S):
                    return {(i,b)for i,x in S for y,b in S if (x,y)in links}
                # Even the competing promises hold at every level under a
                # joint induction. Test which statement can be reused on its own.
                whole=copies([*core,*additions.values()])
                assert whole<=join(whole)
                flags={}
                for key,p in additions.items():
                    S=copies([*core,p])
                    res=join(S)
                    assert core[0]in res and p in res and len(S)==8
                    flags[key]=S<=res
                    if not flags[key]:assert len(S-res)==2
                return sole(flags)
            assert len({choose(i)for i in (1,2,3)})==3
            return "".join(choose(int(re.search(r"d=(\d+)",s)[1]))for s in a["opening"])

        def triple():
            # Form the Jacobian of all three right sides. Solve each candidate
            # pair's linearized equations before testing the derivative on return.
            assert "x=A+p T(y)+T(z)" in text and "y=B+T(x)" in text
            assert "z=C+q T(x)−r T(y)" in text and "T′(0)=1" in text
            q,r=map(F,re.search(r"q=([\d/]+) and r=([\d/]+)",text).groups())
            def choose(p,q):
                flags={}
                for key,words in opts.items():
                    i,j,k=["xyz".index(v)for v in re.search(r"for (.) and (.) with (.) free",words).groups()]
                    assert sorted([i,j,k])==[0,1,2]
                    # After solving, each column contains a single derivative
                    # variable. All determinant numerators are multi-affine in
                    # those three slopes. Positive denominators allow the same
                    # corner test on denominator ± numerator.
                    bounds=[]
                    for u,v,w in product((F(0),F(1)),repeat=3):
                        J=((0,p*v,w),(u,0,0),(q*u,-r*v,0))
                        det=1-J[i][j]*J[j][i]
                        assert 0<det<2
                        di=J[i][k]+J[i][j]*J[j][k]
                        dj=J[j][k]+J[j][i]*J[i][k]
                        num=J[k][i]*di+J[k][j]*dj
                        bounds.append(abs(num)/det)
                    flags[key]=max(bounds)<1
                    # The final corner occurs for zero translations and parameter.
                    if not flags[key]:assert bounds[-1]>1
                return sole(flags)
            assert len({choose(x,y)for x,y in ((-q,q),(q,q),(q,-q))})==3
            return "".join(choose(F(re.search(r"is ([\d/−]+)",s)[1].replace("−","-")),q)
                           for s in a["opening"])

        def bad():
            # Enumerate all short nonempty gaps that obey the relevant end rule.
            # Empty and length-four-or-longer gaps are accepted at all positions.
            alph=re.search(r"([a-e]{5}) and (?:the lower order is )?([a-e]{5})",text).groups()
            assert "increasing" in text and "decreasing" in text and "at least four" in text
            assert "first" in text and "final" in text and "modulo 5" in text
            ranks=[int(s)for s in re.search(r"\(([\d,]+)\) with s added",text)[1].split(",")]
            assert all(sorted(row)==list("abcde")for row in alph)and sorted(ranks)==list(range(5))
            def choose(s):
                order={x:(t+s)%5 for x,t in zip("abcde",ranks)}
                def allowed(g,alpha,kind):
                    if not g or len(g)>=4:return True
                    if kind=="inside":
                        return any(order[x]<order[y]for x,y in combinations(g,2))
                    if len(g)!=3:return False
                    keys=[alpha.index(x)for x in g]
                    if kind=="final":keys.reverse()
                    return keys[0]<keys[1]<keys[2]
                table={}
                for row,alpha in enumerate(alph):
                    for end in ("first","final"):
                        eligible=["".join(g)for n in (1,2,3)for g in product(alpha,repeat=n)
                                  if allowed(g,alpha,end)]
                        assert len(eligible)==10
                        bad=[g for g in eligible if not allowed(g,alpha,"inside")]
                        # All witnesses have a valid comparison after shortening.
                        # In the failing row every old letter is forced in the
                        # longer word, leaving precisely the bad internal gap.
                        for gap in bad:
                            letter=next(x for x in alpha if x not in gap)
                            a,b=(4,5)if end=="first"else (5,4)
                            x=letter*9
                            y=letter*a+gap+letter*b
                            assert x[:4]==y[:4] and x[-4:]==y[-4:] and y.count(letter)==len(x)
                            trim=slice(4,None)if end=="first"else slice(None,-4)
                            assert y[trim]==(gap+x[trim] if end=="first"else x[trim]+gap)
                            assert allowed(gap,alpha,end)and not allowed(gap,alpha,"inside")
                        table[row,end]=not bad
                flags={}
                for key,words in opts.items():
                    upper,lower=re.findall(r"(first|final) four",words)
                    flags[key]=table[0,upper]and table[1,lower]
                return sole(flags)
            assert len({choose(i)for i in (0,2,3)})==3
            return "".join(choose(int(re.search(r"s=(\d+)",s)[1]))for s in a["opening"])

        if "crossing lemma" in a["problem"]:return strip()
        if "coupled fixed point" in a["problem"]:return triple()
        if "minimal bad sequence" in a["problem"]:return bad()
        raise ValueError("Unrecognized proof problem")
    return check(spec)


def r52_hleg(spec):
    """Reconstruct the two proof games from their visible statements."""
    def check(a):
        from fractions import Fraction as F
        from itertools import product,combinations
        import re
        text=" ".join(" ".join(a["history"]).split())
        opts=a["options"]
        def sole(flags):
            ans,=[k for k,x in flags.items() if x]
            return ans
        def carry():
            assert "base-five" in a["problem"] and "x+v=y+5u" in text and "0,1,2,3" in text
            def read(s):
                return set(map(int,s.replace("−","-").split(",")))
            D=read(re.search(r"D=\{([^}]+)\}",text)[1])
            extra="also permits −5" in text
            if extra:D.add(-5)
            X=set(range(4))
            windows={k:read(re.search(r"W=\{([^}]+)\}",v)[1]) for k,v in opts.items()}
            def proof(W,classes):
                # At a disclosed word the reachable carry set evolves by union.
                E={(x,v):{u for u in W if x+v-5*u in D} for x in X for v in W}
                seen={frozenset({0})}
                while True:
                    more={frozenset(u for v in S for u in E[x,v]) for S in seen for x in X}
                    assert frozenset() not in more
                    if more<=seen:break
                    seen|=more
                if not extra:assert len(seen) in (4,5,7)
                # A causal proof requires a shared continuation before the
                # universal choice of the next remainder. Iterate to closure.
                S={x:W for x in X}
                for m in range(1,len(W)*len(X)+2):
                    nxt={x:{v for v in W if all(any(all(u in S[z] for z in H) for u in E[x,v])
                                                 for H in classes)} for x in X}
                    assert all(nxt[x]<=S[x] for x in X)
                    if any(0 not in t for t in nxt.values()):return -m
                    if S==nxt:return m
                    S=nxt
                raise AssertionError("nondecreasing iteration")
            def winner(groups):
                classes=[set(map(int,p)) for p in groups]
                assert set.union(*classes)==X and sum(map(len,classes))==4
                return sole({k:proof(W,classes)>0 for k,W in windows.items()})
            assert all(proof(W,[X])==-2 for W in windows.values())
            assert len({winner(g) for g in (("01","23"),("02","13"),("03","12"))})==3
            return "".join(winner(re.findall(r"\d\d",line))for line in a["opening"])

        def envelope():
            from functools import lru_cache
            assert "G=2xd+k(d²−2a²/3)" in text and "2a²/3" in text
            assert "three" in text.lower() and "half their sum" in text
            C=F(re.search(r"\((\d+/\d+)\)",a["problem"])[1])
            K={k:F(re.search(r"k=(\d+/\d+)",v)[1]) for k,v in opts.items()}
            A=tuple(map(int,re.search(r"from \{(\d+),(\d+)\}",text).groups()))
            if "negative of either" in text:A=A+tuple(-s for s in A)
            assert "{−1,0,1}" in text
            def score(k,rho,N=3,plan=None,c=C):
                @lru_cache(None)
                def value(i,x,q):
                    if i==N:return x**4-c*q**2
                    def branch(s):
                        rows=[]
                        for d in (-s,0,s):
                            m=F(2*s*s,3)
                            y=2*x*d+k*(d*d-m)
                            w=value(i+1,x+d,q+rho*d*d+(1-rho)*m)
                            rows.append((y,w))
                        # Independently reconstruct the minimizing coefficient by
                        # intersecting affine lines. G averages to zero, so their
                        # upper envelope is coercive unless every slope is zero.
                        assert sum(y for y,w in rows)==0
                        slopes=[(u-v)/(p-r) for (p,u),(r,v) in combinations(rows,2) if p!=r]
                        best=min(max(w-b*y for y,w in rows) for b in slopes+[F(0)])
                        assert all(w<=best for y,w in rows if not y)
                        assert max((w-best)/y for y,w in rows if y>0)<=min(
                               (w-best)/y for y,w in rows if y<0)
                        return best
                    return max(branch(s)for s in (A if plan is None else (plan[i],)))
                return value(0,0,0)
            def choose(label):
                rho=F(1,2) if "averaged" in label else F(1)
                flags={}
                for key,k in K.items():
                    # Negating an amplitude only exchanges the two outside draws.
                    assert all(score(k,rho,n)<0 for n in (1,2))
                    assert all(score(k,rho,plan=w)<0 for w in product(A[:2],repeat=3))
                    flags[key]=score(k,rho)<=0
                return sole(flags)
            assert sum(score(k,F(1,3),c=F(4))<=0 for k in K.values())==1
            return "".join(choose(label) for label in a["opening"])

        if "base-five" in a["problem"]:return carry()
        if "sector" in a["problem"]:return envelope()
        raise ValueError("Unknown lemma")
    return check(spec)


def r52_lean(spec):
    def check(a):
        from itertools import combinations, product, permutations
        from functools import lru_cache
        from fractions import Fraction as F
        from math import gcd
        import re

        def nums(s):
            return tuple(map(int,re.findall(r'-?\d+',s.replace('−','-'))))

        def rank(rows):
            pivots = {}
            for raw in rows:
                row = list(map(F,raw))
                for j in range(len(row)):
                    if row[j] and j in pivots:
                        row = [x-row[j]*y for x,y in zip(row,pivots[j])]
                    elif row[j]:
                        pivots[j] = [x/row[j] for x in row]
                        break
            return len(pivots)

        tag = a['name']
        opts = list(a['options'].items())
        out = ''
        for line in a['opening']:
            if tag=='squaretracks':
                r,=nums(line)
                def orbit(v):
                    def step(row):
                        def tri(x,y,z):return (z,y+2*r*z,x+r*y+r*r*z)
                        return tri(*row[:3])+tri(*row[3:])
                    rows=[v,step(v),step(step(v))]
                    assert rank(rows)==rank(rows+[step(rows[-1])])==3
                    return rows
                Q = [orbit(y) for y in [(0,-1,0,-1,1,-1),(-1,-1,1,0,-2,0)]]
                sizes={k:[rank(orbit(nums(s))+q) for q in Q] for k,s in opts}
                assert all(min(t)<=5 for t in sizes.values()) and max(map(max,sizes.values()))==6
                good=[k for k,t in sizes.items() if max(t)<=5]
            elif tag=='eigenflag':
                h,=nums(line)
                G=(4,6,8,10,11,12,14,15,16,17)
                @lru_cache(None)
                def viable(g,d):
                    if not g:return True
                    return any(viable(rest,d) for p,rest in moves(g,d))
                def moves(g,d):
                    avail=[x for x in g if x-5 not in g and x-d not in g]
                    for p in combinations(avail,2):
                        yield p,tuple(x for x in g if x not in p)
                def second(p,d):
                    g=dict(moves(G,d))[p]
                    return {q for q,t in moves(g,d) if viable(t,d)}
                good=[]
                for k,s in opts:
                    p=nums(s)
                    one,two=second(p,1),second(p,h)
                    assert len(one)==1 and two
                    if one&two:good.append(k)
            elif tag=='colorcases':
                X=(1,1);Y=(3,0);Z=nums(line)
                points=[(4,2),(0,2),(3,1),(1,3),(4,1),(4,3),(0,0),X,Y,Z]
                def right(i,j,k):
                    A,B,C=(points[l] for l in (i,j,k))
                    return sum((x-y)*(z-y)for x,y,z in zip(A,B,C))==0
                tri=[t for t in combinations(range(10),3) if any(right(*p) for p in permutations(t))]
                initial=(-1,)*7+(0,1,2)
                def children(s,i):
                    return [s[:i]+(c,)+s[i+1:] for c in range(3)]
                @lru_cache(None)
                def win(s,r):
                    if any({s[i],s[j],s[k]}=={0,1,2} for i,j,k in tri):return True
                    return r>0 and any(all(win(t,r-1) for t in children(s,i)) for i,c in enumerate(s) if c<0)
                good=[]
                assert not win(initial,2)
                for k,s in opts:
                    idx='abcdefg'.index(s[-2])
                    depths=[next(n for n in range(4) if win(t,n)) for t in children(initial,idx)]
                    assert depths.count(0)==1
                    if max(depths)<=2:good.append(k)
            elif tag=='kernelorder':
                h=line.split(' = ')[-1][0]
                uvw=dict(zip('UVW',[t.split() for t in ('pq qs qr pr ps qr','pq qs ps pr rs qs','qs qs qr rs pq qs')]))
                def edge(t):
                    return tuple((1 if x==t[0] else -1 if x==t[1] else 0) for x in 'pqrs')
                @lru_cache(None)
                def dim(g,subset):
                    return rank([edge(uvw[g][j]) for j in subset])
                good=[]
                for k,s in opts:
                    i='₁₂₃₄₅₆'.index(s[5])
                    assert dim('U',(i,))==1
                    paths=[(i,)]
                    for g in 'VU'+h+'VW':
                        paths=[p+(j,) for p in paths for j in range(6) if j not in p
                               and dim(g,tuple(sorted(p+(j,))))>dim(g,tuple(sorted(p)))]
                        if g=='V' and paths and len(paths[0])==2:assert len(paths)==5
                    if paths:good.append(k)
            elif tag=='fieldcounts':
                h,=nums(line)
                def partitions(n,lo):
                    if n==0:yield ()
                    for j in range(lo,n+1):
                        for rest in partitions(n-j,j):yield (j,)+rest
                def cnt(p,e):return sum(gcd(j,e) for j in p)
                Q=list(partitions(11,2))
                assert len(Q)==14
                good=[]
                for k,s in opts:
                    e,=nums(s)
                    groups=[[p for p in Q if cnt(p,e)==c] for c in {cnt(p,e)for p in Q}]
                    assert len(groups)==5
                    second=[{z for z in [h,28] if len({cnt(p,z) for p in g})==len(g)} for g in groups]
                    assert not set.intersection(*second)
                    if all(second):good.append(k)
            elif tag=='boundarybarrier':
                from math import prod,comb
                b,=nums(line)
                good=[]
                for k,s in opts:
                    roots=[F(x,8) for x in (*nums(s),-8,0,8)]
                    assert prod(2-abs(x)for x in roots)>=3 and b in roots and 0 in roots
                    def bound(j,r):
                        l,t=F(b*j,4),F(b*(j+1),4)
                        return abs(sum(prod((t if z in sub else l)-x for z,x in enumerate(roots))
                                       for sub in combinations(range(6),r))/comb(6,r))
                    if max(bound(j,r)for j in range(4) for r in range(7))<F(9,100):
                        good.append(k)
                    else:
                        assert any(prod(abs(F(i*b,16)-x) for x in roots)>=F(9,100) for i in range(1,16))
            elif tag=='detsteps':
                h,=nums(line)
                X,Y=(1,2,5,7),(h,10,11,12)
                good=[]
                for k,s in opts:
                    strides=nums(s)
                    reach={0}
                    for t in range(1,12):
                        if any(t-j in reach for j in strides):reach.add(t)
                    assert all(any(y-x in reach for y in Y) for x in X)
                    assert all(any(y-x in reach for x in X) for y in Y)
                    if any(all(y-x in reach for x,y in zip(X,Q)) for Q in permutations(Y)):
                        good.append(k)
                    else:
                        def defeats(T):
                            R=[1+any(j-x in reach for x in T) for j in range(1,13)]
                            assert all(u<=v for t in strides for u,v in zip(R,R[t:]))
                            return sum(R[x-1] for x in X)>sum(R[y-1] for y in Y)
                        assert any(defeats(T) for n in range(2,5) for T in combinations(X,n))
            elif tag=='oddwindows':
                h,=nums(line)
                good=[]
                for k,s in opts:
                    parts=nums(s.replace('−r²','−1r²').replace('−','-'))
                    p,q,b,d,e,g=parts
                    c=F(-p,q)
                    def poly(r):return -c*r*r+F(b,d)*r+F(e,g)
                    assert min(poly(F(i,2)) for i in (3,13))>0
                    t,=[F(i,2) for i in range(3,6) if poly(F(i,2)**2)==F(i,2) and F(b,d)-2*c*F(i,2)**2==F(1,i)]
                    assert c>1/(2*t*(1+t)**2)
                    if abs(t*t-h)>F(3,2):good.append(k)
                    else:
                        assert t*t>1 and all(sum(x**(2*n)*(x+poly(-x)**2)for x in (1,-t*t))>=0 for n in [1,2,9])
            elif tag=='relativebasis':
                m,=nums(line)
                A=(0,-1,1,0)
                B=(m,1,m-m*m-1,1-m)
                I=(1,0,0,1)
                def mul(U,V):
                    return tuple(sum(U[2*i+j]*V[2*j+l] for j in range(2)) for i in range(2) for l in range(2))
                def det(t):return t[0]*t[3]-t[1]*t[2]
                def add(u,v,sg=1):return tuple(x+sg*y for x,y in zip(u,v))
                assert mul(A,A)==mul(mul(B,B),B)==(-1,0,0,-1)
                basis=I,A,B,mul(A,B)
                assert rank(basis)==4
                good=[]
                for k,s in opts:
                    S=tuple(sum(x*y for x,y in zip(v,nums(s))) for v in zip(*basis))
                    assert det(S)
                    # P=S(xI+yA) must commute with B. Every nonzero xI+yA is invertible over Q.
                    assert det(A)==1 and A[0]+A[3]==0
                    if rank([add(mul(T,B),mul(B,T),-1) for T in [S,mul(S,A)]])<2:
                        good.append(k)
            elif tag=='reflectionpairs':
                h,=nums(line)
                V=[(0,0,0),(6,1,5),(4,1,6),(1,2,1),(1,5,h)]
                def diff(P,i,j):
                    return tuple((a-b)%7 for a,b in zip(P[i],P[j]))
                good=[]
                assert len({diff(V,i,j)for i,j in product(range(5),repeat=2)})==21
                for label,s in opts:
                    u,v=nums(s)
                    W=[((x+u*z)%7,(y+v*z)%7) for x,y,z in V]
                    assert len(set(W))==5
                    failures=[]
                    for i,j,k,l in product(range(5),repeat=4):
                        old=diff(V,i,j)==diff(V,k,l)
                        new=diff(W,i,j)==diff(W,k,l)
                        if old!=new:
                            assert new and len({i,j,k,l})==4 and 4 in (i,j,k,l)
                            failures.append((i,j,k,l))
                    if not failures:good.append(label)
            elif tag=='integralsquare':
                from math import isqrt
                h,=nums(line)
                good=[]
                for k,s in opts:
                    p,q,r,t=nums(s)
                    assert p*t-q*r==1
                    x,y,z,w=p+2*h*r,q+2*h*t,r,t
                    assert x+w==158+96*h
                    d=isqrt(x+w+2)
                    assert d*d==x+w+2 and d
                    a0,b,c,v=(F(i,d) for i in (x+1,y,z,w+1))
                    assert a0*v-b*c==1
                    assert (a0*a0+b*c,b*(a0+v),c*(a0+v),b*c+v*v)==(x,y,z,w)
                    if all(e.denominator==1 for e in (a0,b,c,v)):good.append(k)
            elif tag=='sharedsums':
                m,=nums(line)
                def solve(words,vals):
                    rows=[[F(c in w)for c in 'abcdef']+[F(y)]for w,y in zip(words,vals)]
                    for j in range(6):
                        z=next(i for i in range(j,6)if rows[i][j])
                        rows[j],rows[z]=rows[z],rows[j]
                        rows[j]=[x/rows[j][j]for x in rows[j]]
                        for i in range(6):
                            if i!=j:rows[i]=[x-rows[i][j]*y for x,y in zip(rows[i],rows[j])]
                    vec=[r[-1]for r in rows]
                    assert all(sum(x for x,t in zip(vec,'abcdef')if t in w)==y for w,y in zip(words,vals))
                    return vec
                def integral(v):return len(set(v))==6 and all(x.denominator==1 for x in v)
                good=[]
                for k,s in opts:
                    words=s.split('order ')[1].rstrip('.').split(', ')
                    vals=[m**j for j in range(1,7)]
                    v=solve(words,vals)
                    assert len(set(v))==6
                    if integral(v):good.append(k)
                    for i in range(6):
                        assert any(integral(solve(words,vals[:i]+[vals[i]+d]+vals[i+1:])) for d in range(1,6))
            else:
                raise KeyError(tag)
            assert len(good)==1
            out += good[0]
        assert len(set(out))==len(out)==2
        return out
    return check(spec)


def r52_leanb(spec):
    def check(a):
        from itertools import combinations, product, permutations
        from functools import lru_cache
        from fractions import Fraction as F
        import re

        def nums(s):
            return tuple(map(int,re.findall(r'-?\d+',s.replace('−','-'))))

        tag = a['name']
        opts = list(a['options'].items())
        out = ''
        for line in a['opening']:
            if tag=='quadraticlift':
                h,=nums(line)
                def add(u,v):
                    return tuple((a+c,b+d) for (a,b),(c,d) in zip(u,v))
                def mul(u,v):
                    def coeff(t):
                        real=imag=0
                        for j in range(t+1):
                            a,b=u[j];c,d=v[t-j]
                            real+=a*c-b*d
                            imag+=a*d+b*c
                        return real,imag
                    return tuple(coeff(t) for t in range(3))
                zero=(0,0)
                one=((1,0),zero,zero)
                good=[]
                for k,s in opts:
                    v,b=nums(s)
                    t=((0,1),(v,0),(5,b))
                    inv=((0,-1),(v,0),(5,b+v*v))
                    assert mul(t,inv)==one
                    p=add(one,mul(t,t))
                    assert p[0]==zero and p[1]!=zero and mul(mul(p,p),p)==(zero,)*3
                    lhs=add(inv,mul(((h,0),zero,zero),mul(t,mul(p,p))))
                    rhs=tuple((x,-y) for x,y in t)
                    assert lhs[:2]==rhs[:2]
                    if lhs==rhs:good.append(k)
            elif tag=='orbitpolys':
                h,=nums(line)
                good=[]
                for k,s in opts:
                    c,=nums(s)
                    radii={}
                    for r in (1,2,h):
                        v,t=r*(c-r*r),c-3*r*r
                        assert v and t
                        radii[r]=abs(v)
                    def dimension(mode,S):
                        orders={}
                        for r,m in zip((1,2,h),mode):
                            d=radii[r] if S else r
                            orders[d]=max(orders.get(d,0),m)
                        return 2*sum(orders.values())
                    modes=list(product((0,1,2),repeat=3))
                    assert all(dimension(m,True)<=dimension(m,False) for m in modes)
                    if all(dimension(m,True)==dimension(m,False) for m in modes):good.append(k)
                    else:assert dimension((2,2,2),True)<12
            elif tag=='jointarcs':
                h,=nums(line)
                def legal(V,i):
                    W=V[i:]+V[:i]
                    P=[0]
                    for z in W:P.append(P[-1]+z)
                    def ok(j,l):
                        trio=(P[j],P[l]-P[j],P[10]-P[l])
                        return max(trio)-min(trio)<=10
                    return {p for p in combinations(range(1,10),2) if ok(*p)}
                good=[]
                for k,s in opts:
                    i,=nums(s)
                    U=legal([6,8,4,5,9,7,7,5,6,4],i)
                    V=legal([10,5,7,8,2,3,4,2,3,h],i)
                    assert min(len(U),len(V))>=2
                    assert all({p[t]for p in U}&{p[t]for p in V}for t in (0,1))
                    if U&V:good.append(k)
            elif tag=='ceviancontact':
                h=F(*nums(line))
                good=[]
                for k,s in opts:
                    ratio=F(*nums(s))
                    u=1/(2+ratio)
                    v=ratio/(1+2*ratio)
                    assert u/(1-u)+v/(1-v)==1
                    assert (v*v-h)/(h-u*u)>0
                    # Set AC²=1, cos(A)=0. Cyclicity also makes the cosine terms cancel at every angle.
                    r=v/u
                    assert (r+v*v)*(1+u*u*r)==(1-u)**2*(1-v)**2*r+(1+r)*(r*u*u+v*v)+2*(1-u)*(1-v)*(1+r)*v
                    assert (u*u*r+v*v)/(1+r)==u*v
                    if u*v==h:good.append(k)
            elif tag=='carryjoins':
                _,h=nums(line)
                edges=((0,7),(1,7),(2,6),(3,6),(4,8),(6,7),(6,8),(7,8),(7,9),(7,11),(8,9),(8,11),
                       (8,15),(9,12),(9,14),(11,13),(11,16))
                ends=(15,h,12,16,27-h)
                def routes(j,t,E):
                    if j==t:
                        yield ()
                    for e in E:
                        if e[0]==j and e[1]<=t:
                            for path in routes(e[1],t,E):yield (e,)+path
                def solve(j,E):
                    if j==5:return not E
                    for path in routes(j,ends[j],E):
                        rest=E.copy()
                        for step in path:rest.remove(step)
                        if solve(j+1,rest):return True
                    return False
                good=[]
                for k,s in opts:
                    x,y,j,z=nums(s)
                    assert y==j
                    E=list(edges)
                    E.remove((x,y));E.remove((y,z));E.append((x,z))
                    assert len(E)==16 and any((x,z) in p for i,t in enumerate(ends) for p in routes(i,t,E))
                    if solve(0,E):good.append(k)
            elif tag=='compactimages':
                t,=nums(line)
                good=[]
                for k,s in opts:
                    p,q,r=nums(s.replace('=x²','=1x²'))
                    val=p*t*t+q*t+r
                    assert val
                    # The sign is fixed on this explicit neighborhood of the initial coordinate.
                    delta=F(1,100)
                    assert abs(2*p*t+q)*delta+abs(p)*delta**2<abs(val)
                    if val>0:good.append(k)
                    else:
                        x=t+delta
                        assert x!=t and (x-1)*(x-3)!=0 and p*x*x+q*x+r<0
            elif tag=='conictransfer':
                h,=nums(line)
                good=[]
                for k,s in opts:
                    u,v,w=nums(s)
                    # F(m,n) = m (vn+w)/(vm+w), obtained from y/z and x/z on the two lines.
                    # After clearing denominators the difference is affine in each variable.
                    def same(m,n):
                        return (w*m+v*h)*(5*n+6)==(w*n+v*h)*(5*m+6)
                    assert all(j>0 for j in (u,v,w)) and same(1,1) and same(2,2)
                    if all(same(i,j) for i,j in product((1,2),repeat=2)):good.append(k)
                    else:assert not same(1,2)
            elif tag=='nestedgaps':
                h,=nums(line)
                goals=set()
                r=1
                for size in (5,4,4,h,4):
                    goals.add((r,size))
                    r=(r+size)%7
                assert len(goals)==5
                @lru_cache(None)
                def size_of(W):
                    for j,l in sorted(W,key=lambda e:(-e[1],e[0])):
                        pred={(j,l-1),((j+1)%7,l-1)}
                        if l>2 and not W&pred:
                            return min(size_of(W|{x})for x in pred)
                    return len(W)
                good=[]
                for k,s in opts:
                    j,l=nums(s)
                    assert l==2 and sum((j-r)%7<=t-l for r,t in goals)==2
                    n=size_of(frozenset(goals|{(j,l)}))
                    assert 11<=n<=12
                    if n<=11:good.append(k)
            elif tag=='sylowlabels':
                h,=nums(line)
                edges=list(combinations(range(4),2))
                def order(word):
                    t=list(range(4))
                    for x in word:
                        i,j=labels[x]
                        t[i],t[j]=t[j],t[i]
                    power=list(range(4))
                    for m in range(1,5):
                        power=[t[i] for i in power]
                        if power==list(range(4)):return m
                    raise ValueError(word)
                V=set()
                all_orders=set()
                for rest in permutations(edges[1:]):
                    labels=dict(zip('abcdef',[edges[0],*rest]))
                    triple=tuple(order(x) for x in ('abcd','acde','adef'))
                    all_orders.add(triple)
                    if sum(order(s)==2 for s in ('abcf','bcd','abe','be','ace','def'))==h:
                        V.add(triple)
                good=[]
                for k,s in opts:
                    triple=nums(s)
                    assert triple in all_orders
                    assert all(any(all(v[i]==triple[i] for i in sub) for v in V) for sub in combinations(range(3),2))
                    if triple in V:good.append(k)
            else:
                raise KeyError(tag)
            assert len(good)==1
            out += good[0]
        assert len(set(out))==len(out)==2
        return out
    return check(spec)


def r52_leanc(spec):
    def check(a):
        from itertools import permutations, combinations
        from functools import lru_cache
        from fractions import Fraction as F
        import re

        def nums(s):
            return tuple(map(int,re.findall(r'-?\d+',s.replace('−','-'))))

        tag=a['name']
        out=''
        opts=list(a['options'].items())
        for line in a['opening']:
            good=[]
            if tag=='jumporder':
                enabled=' is enabled.' in line
                # Every order used in the decision problem comes from a genuine positive solution.
                U=[]
                for x,y,z,e in permutations((1,3,8,71)):
                    if e==71:continue
                    d=3*x*y*z-e
                    assert x*x+y*y+z*z+d*d==3*(1+x*y*z*d) and d>max(x,y,z)
                    def value(t):return t*t-3*x*y*z*t+x*x+y*y+z*z-3
                    assert value(e)==value(d)==0 and e<max(x,y,z)
                    labels=dict(a=x,b=y,c=z,e=e)
                    order=''.join(sorted(labels,key=labels.get,reverse=True))
                    l=order[0]
                    next_root=3*1*3*8-71
                    labels[l]=next_root
                    assert max(labels,key=labels.get)==order[1]
                    U.append((order,value(y)>0 or (enabled and value(x)>0)))
                assert len({t for t,b in U})==18
                def split(W,p):
                    return tuple(tuple(x for x in W if (x[0].index(p[0])<x[0].index(p[1]))==b)
                                 for b in (False,True))
                @lru_cache(None)
                def depth(W):
                    if len({o[:2]for o,b in W})<=1:return 0
                    return 1+min(max(depth(v)for v in sides)for p in combinations('abce',2)
                                 if all(sides:=split(W,p)))
                for k,s in opts:
                    pair=re.findall(r'\b[abc]\b',s)
                    branches=split(U,pair)
                    assert all(len(z)==9 for z in branches)
                    tail=max(depth(tuple(v for v in z if v[1]==b))for z in branches for b in (0,1))
                    assert tail<=3
                    if tail<=2:good.append(k)
            elif tag=='rhombusreadout':
                h,=nums(line)
                U,V=F(h*h),F(36)
                H=1/U+1/V
                # The active branch parametrizes all 0<t<2, with |p-q|<1/2 even at t=2.
                assert 2*abs(V-U)<U+V
                def points(t):
                    z=t/H
                    p,q=z/(2*U)-F(1,4),z/(2*V)-F(1,4)
                    r,s=p+F(1,2),q+F(1,2)
                    assert p*U-q*V==(V-U)/4 and r*U-s*V==(U-V)/4
                    assert (p*p-r*r)*U+(q*q-s*s)*V+(p+r)*U==0
                    assert (abs(p)+abs(q)<F(1,2))==(0<t<2)
                    assert abs(r)+abs(s)>=F(1,2)
                    return h*(p+r),6*(q+s)
                for k,s in opts:
                    a,b=nums(s)
                    def measure(t):
                        x,y=points(t)
                        return (x-a)**2+b*b+a*a+(y-b)**2
                    f0,f1,f2=map(measure,map(F,[0,1,2]))
                    c2=(f2-2*f1+f0)/2
                    assert c2>0
                    center=-(f1-f0-c2)/(2*c2)
                    if 0<center<2:
                        d=min(center,2-center)/2
                        assert measure(center-d)==measure(center+d) and points(center-d)!=points(center+d)
                    else:good.append(k)
            elif tag=='conjugatebound':
                h=1 if line.endswith('= 1.') else 2
                def scale(x,t):return (x if t&1 else 0)^([0,2,3,1][x] if t&2 else 0)
                def pack(row):return sum(v<<(2*i) for i,v in enumerate(row))
                def shift(x):return pack([scale((x>>(2*i))&3,2) for i in range(4)])
                Z={pack((x,y,x^y,x^scale(y,h))) for x in range(4) for y in range(4)}
                assert len(Z)==16 and {shift(a) for a in Z}==Z
                for k,s in opts:
                    v,t=(pack(['01wu'.index(z) for z in row.split(',')])for row in re.findall(r'\(([1wu,]+)\)',s))
                    assert not {v,t,v^t}&Z and t not in {v,shift(v),shift(shift(v))}
                    S=set(Z)
                    for b in (v,t,shift(v),shift(t)):
                        S.update([x^b for x in S])
                    if len(S)==256:good.append(k)
                    else:
                        assert {shift(a)for a in S}==S
                        ell=next(y for y in range(1,256)if all(bin(x&y).count('1')%2==0 for x in S))
                        def signs(a):
                            return tuple(bin(x&ell).count('1')%2 for x in (a,shift(a),shift(shift(a))))
                        assert all(signs(a)==(0,0,0)for a in S)
                        generators=[signs(1<<j)for j in range(8)]
                        assert all(any(x[i]for x in generators)for i in range(3))
                        for j,x in enumerate(generators):
                            assert signs(shift(1<<j))==x[1:]+x[:1]
            elif tag=='inversebrackets':
                from collections import deque
                def parse(w):
                    it=iter(w)
                    def read():
                        x=next(it)
                        if x!='(':return x
                        v=read(),read()
                        assert next(it)==')'
                        return v
                    t=read()
                    assert next(it,None) is None
                    return t
                def step(t,h=None):
                    if type(t)==str:return
                    l,r=t
                    if type(r)==tuple:yield ((l,r[0]),r[1])
                    if type(l)==tuple:yield (l[0],(l[1],r))
                    if r=='e':yield l
                    if t==h or t in (('a','A'),('b','B'),('c','C')):yield 'e'
                    for a0 in step(l,h):yield (a0,r)
                    for b in step(r,h):yield (l,b)
                initial=parse('(X(a(b(c(C(B(AS)))))))')
                def distances(h):
                    # Generate descendants, then run BFS backwards. A contraction has no forward inverse.
                    parents={initial:[]}
                    stack=[initial]
                    while stack:
                        x=stack.pop()
                        for y in step(x,h):
                            if y not in parents:parents[y]=[];stack.append(y)
                            parents[y].append(x)
                    goal=('X','S')
                    d={goal:0}
                    queue=deque([goal])
                    while queue:
                        x=queue.popleft()
                        for y in parents[x]:
                            if y not in d:d[y]=d[x]+1;queue.append(y)
                    return d
                common=distances(parse('(b(c(CB)))'))
                other=distances(parse(line.split(' is ')[1].rstrip('.')))
                def contains(t,p):
                    return t==p or (type(t)==tuple and (contains(t[0],p)or contains(t[1],p)))
                for k,s in opts:
                    pair=parse(s.split()[1])
                    x,=[y for y in step(initial) if contains(y,pair)]
                    def worst(y):return max(common.get(y,999),other.get(y,999))
                    assert worst(x)+1<=12
                    cost=3+min(worst(z) for y in step(x) for z in step(y))
                    if cost<=12:good.append(k)
            elif tag=='layerpacking':
                large_x='nonincreasing' in line
                # D for a same-parity pair. Either t=1 or t is the smaller/larger ratio in [0,1/4].
                assert (1-2*F(1,4))*(2-F(1,4))/(4*(1+F(1,4))**2)>=F(1,16)
                assert F(abs((1-2)*(2-1)),4*(1+1)**2)==F(1,16)
                for k,s in opts:
                    a,b,c=nums(s)
                    assert a<=9 and b<=24 and c<=16 and a+b+c<49
                    # Compare the radicand coefficient by coefficient against two squares.
                    below_x=a>=4 and b>=16 and c>=16
                    below_y=a>=9 and b>=18 and c>=9
                    assert below_x or below_y
                    dominant=9-a if large_x else 16-c
                    if dominant>0:
                        delta=F(dominant,14*16*2)
                        assert delta>0
                        bound=2*(1+delta)**2/delta**2
                        assert bound>0
                        good.append(k)
                    else:
                        assert (below_y if large_x else below_x)
                        # Each odd lattice has scale-independent mass, and a coarse point
                        # in finer units has even coordinates, at least one unit away.
                        for n in (2,3,6,17):
                            side=2**(n-2)
                            unit=F(1,2**n)
                            assert (2*side-1)*unit<F(1,2)<(2*side+1)*unit
                            assert side**2*unit**2==F(1,16)
                            assert all(((2*j+1)*2**d)%2==0 for d in (1,2,n)for j in (0,side-1))
            else:
                raise KeyError(tag)
            assert len(good)==1
            out+=good[0]
        assert len(out)==len(set(out))==2
        return out
    return check(spec)


def r52_leand(spec):
    def check(a):
        import re
        from functools import lru_cache
        from fractions import Fraction as F
        from itertools import product
        def nums(s):
            return tuple(map(int,re.findall(r'-?\d+',s.replace('−','-'))))
        tag=a['name']
        opts=a['options'].items()
        out=''
        for line in a['opening']:
            good=[]
            if tag=='stripdescent':
                t,=nums(line)
                @lru_cache(None)
                def close(i,D,n,s):
                    if not n:return D==1 and (i-s)%6<3
                    return any(all(close(2*i+d,u,n-1,s) or close(2*i+d+1,D-u,n-1,s)
                                   for u in range(1,D))for d in (0,1))
                for k,option in opts:
                    d,=nums(option)
                    j=6+d
                    def works(u,s):
                        return (close(j,u,2,s),close(j+1,13-u,2,s))
                    rows=[[works(u,s)for s in (0,t)]for u in range(1,13)]
                    assert all(any(z)for row in rows for z in row)
                    if all(any(all(pair)for pair in zip(*row))for row in rows):good.append(k)
            elif tag=='returnratios':
                from itertools import permutations
                t,=nums(line)
                steps={'X':(4,4),'Y':(7,11),'Z':(9,17)}
                def impossible(word,end):
                    seq=[steps[x] for x in word]+[end]
                    a,b,c,d=1,0,0,1
                    for A,B in seq:
                        a,b,c,d=A*a-B*c,A*b-B*d,a,b
                    assert c>0 and a*d-b*c==748*end[1]
                    x=F(a-d,2*c)
                    y=x
                    for A,B in seq:
                        assert y>0
                        y=A-B/y
                    assert y>0 and c*x+d>0 and (c*x+d)*y==a*x+b
                    # Q has its minimum at x. If that minimum is nonpositive the return can be reset to x.
                    low=c*x*x+(d-a)*x-b
                    assert (y>=x)==(low<=0)
                    return low>0
                endings=[(10,21),(t,(t-1)*(t-2)//2)]
                plans=[{p for p in permutations(steps) if impossible(p,end)}for end in endings]
                assert not plans[0]&plans[1] and all(len({p[0] for p in ps})>=2 for ps in plans)
                for k,option in opts:
                    first=option[-2]
                    if all(any(p[0]==first for p in ps)for ps in plans):good.append(k)
            elif tag=='foldedforces':
                n,=nums(line)
                e=n-8
                assert e in (0,1)
                # Half the log derivative of the full product. Each endpoint pair
                # contributes (1-u)^2, a center u, each other pair (u-v)^2.
                alpha=F(1+2*e,4)
                # Coefficients of D times alpha/(T-1)+1/(T+1)-(4+alpha)/(T+3).
                poly=tuple(alpha*a+b-(4+alpha)*c for a,b,c in
                           zip((1,4,3),(1,2,-3),(1,0,-1)))
                tests=[]
                for den in (5,9):
                    radii=[F(i,den)for i in range(1,5)]
                    old=[-1,1]+radii+[-v for v in radii]+[0]*e
                    assert len(set(old))==n+2
                    for x in old[2:]:
                        force=lambda v:sum(F(1)/(v-w)for w in old if w!=v)
                        assert force(x)==-force(-x)
                    ts=[(1-3*r*r)/(1+r*r)for r in radii]
                    assert all(-1<t<1 for t in ts) and ts==sorted(ts,reverse=True)
                    for t,r in zip(ts,radii):
                        assert (1-t)/(3+t)==r*r
                        dr=-2/(r*(3+t)**2)
                        extra=dr*force(r)-sum(1/(t-y)for y in ts if y!=t)
                        u=extra*(t*t-1)*(t+3)
                        assert poly[0]*t*t+poly[1]*t+poly[2]==u
                        tests.append((t,u))
                for k,option in opts:
                    a,b,c=nums(option)
                    assert a==-3 and a-b+c==-4
                    if (a,b,c)==poly:good.append(k)
                    else:assert all(a*t*t+b*t+c!=u for t,u in tests)
            elif tag=='driftestimate':
                n,=nums(line)
                def inverse(a,b,avg):
                    # Solve a cyclic convolution with a unit impulse. The design uses
                    # forward shifts, so the coefficients act as v_i times S^i.
                    h=[F((i==0)-(i==a)+(i==b))-avg for i in range(n)]
                    M=[[h[(i-j)%n]for j in range(n)]+[F(i==0)]for i in range(n)]
                    for j in range(n):
                        l=next(i for i in range(j,n)if M[i][j])
                        M[j],M[l]=M[l],M[j]
                        M[j]=[x/M[j][j]for x in M[j]]
                        for i in range(n):
                            if i!=j:M[i]=[u-M[i][j]*v for u,v in zip(M[i],M[j])]
                    q=[r[-1]for r in M]
                    assert all(sum(q[j]*h[(i-j)%n]for j in range(n))==(i==0)for i in range(n))
                    return q
                for k,option in opts:
                    a,b=nums(option)
                    p=inverse(a,b,F(0))
                    q=inverse(a,b,F(1,2*n))
                    assert min(p)<0 and sum(q)==2 and all(v-u==F(1,n) for u,v in zip(p,q))
                    if min(q)>=0:good.append(k)
                    else:
                        # Translate a single positive bump, sampled at the integers.
                        w=[q[-i%n]for i in range(n)]
                        assert min(w)<0 and sum(w)/2==1
                        assert all(w[i]-w[(i+a)%n]+w[(i+b)%n]-sum(w)/(2*n)==(i==0) for i in range(n))
            else:raise KeyError(tag)
            assert len(good)==1
            out+=good[0]
        assert len(out)==len(set(out))==2
        return out
    return check(spec)


def r52_leane(spec):
    def check(a):
        import re
        from fractions import Fraction as F
        from itertools import product
        def nums(s):return tuple(map(int,re.findall(r'-?\d+',s.replace('−','-'))))
        text='\n'.join(a.get('history',[]))
        out=''
        for opening in a['opening']:
            h,=nums(opening)
            good=[]
            if a['name']=='tracegluing':
                if text:
                    assert 'dimension 11' in text and 'A³×B^h' in text
                    assert 'wrapping from last to first' in text and 'trace 1' in text
                for label,s in a['options'].items():
                    req=set(nums(s))
                    leaf={sum(v)for v in product((1,-1),repeat=11)}
                    assert len(req)==4 and 1 in req and req<=leaf
                    def available(A):
                        return {t for t in A if any((t-h*v)%3==0 and abs((t-h*v)//3)in A for v in A|{-i for i in A})}
                    layer=available(req)
                    assert 1 in layer
                    if layer==req:
                        good.append(label)
                    else:
                        # Even starting from trace one, the weaker nested
                        # demands eventually encounter an unsupported trace.
                        while available(layer)!=layer:layer=available(layer)
                        assert 1 not in layer
            elif a['name']=='fiberdescent':
                if text:
                    assert '9−2h' in text and '0,2,2,5,5,5' in text
                for label,s in a['options'].items():
                    row=nums(s)
                    assert len(row)==6
                    def bound(r):return -1 if r<0 else row[r%6]+8*(r//6)
                    assert all(x>=y for x,y in zip(row,(0,2,2,5,5,5)))
                    assert all(bound(i)>=bound(i-1) for i in range(13))
                    # Nonempty rank loci have dimension >=0.  Negative upper
                    # bounds all mean the empty locus.  Work with entire profiles.
                    def trial(m):
                        d={j:bound(2*m-j)for j in range(1,2*m+4)}
                        e={j:max(-1,d[j+2],d[j+1]-h,d[j]-(9-2*h))for j in range(1,2*m+2)}
                        assert all(e[j]>=e[j+1]for j in range(1,2*m+1))
                        return all(e[j]<=bound(2*m-2-j)for j in e)
                    assert trial(1)
                    # m=4 includes slacks 0,1 and all six periodic interior
                    # cases 2..7.  For larger slack both finite sides rise by 8.
                    if all(trial(m)for m in range(2,5)):good.append(label)
            elif a['name']=='tracestability':
                if text:
                    assert 'τ(Y^(6/h))' in text and 'τ(X^h)' in text
                    assert 'τ(|X−I|^p)' in text and 'τ(|Z|^p)' in text
                r=F(6,h)
                assert h>1 and r>1
                for label,s in a['options'].items():
                    p=F(re.search(r'p=(\d+(?:/\d+)?)',s)[1])
                    assert p>1
                    # One eigenvalue n^a. Others n^(-a/(n-1)) normalize
                    # the determinant while converging uniformly to 1.
                    a0=F(1,h)
                    assert h*a0==1 and a0-1<0
                    err=p*a0-1
                    first=err<0
                    if first:assert p-h<0  # large-eigenvalue tail estimate
                    # Diagonal one-entry sequences corresponding to a paired
                    # trace of exactly one and r-moment of Y exactly one.
                    b=1/r
                    c=1-b
                    assert b*r==1 and b+c==1
                    second=p*c-1>=0
                    assert second==(1/p+1/r<=1)
                    if first and second:good.append(label)
            else:raise KeyError(a['name'])
            assert len(good)==1,(a['name'],h,good)
            out+=good[0]
        return out
    return check(spec)


def r52_leanf(spec):
    def check(a):
        import re
        from functools import lru_cache
        from itertools import combinations,product
        from collections import deque
        text='\n'.join(a.get('history',[]))
        def nums(s):return tuple(map(int,re.findall(r'-?\d+',s.replace('−','-'))))
        out=''
        if a['name']=='rollefork':
            first=frozenset((-2,-1,1,3,4,6))
            second=frozenset((-2,-1,1,3,8,9))
            if text:
                assert '−2,−1,1,3,4,6' in text and '−2,−1,1,3,8,9' in text
                assert '(0,1,13,h)' in text and '(0,1,7)' in text
                assert 'nine' in text and 'three distinct zeros' in text
            def witness(h,i):
                @lru_cache(None)
                def extra(s):
                    # Multiply the constant-coefficient operators on formal jets.
                    p=[1]
                    for v in s:p=[x-v*y for x,y in zip([0]+p,p+[0])]
                    def vanishes(data):
                        return len(p)<=len(data) and sum(x*y for x,y in zip(data,p))==0
                    return int(vanishes((0,1,13,h)))+int(vanishes((0,1,7)))
                @lru_cache(None)
                def gain(u,v):
                    if u==v:return 0
                    return extra(u)-1+max(gain(u|{x},v)for x in v-u)
                left=first-{i}
                assert extra(left)==0 and i in first&second
                # Compute the strongest common line at each possible branch point.
                possible=[]
                for n in range(len(left&second)+1):
                    for t in combinations(left&second,n):
                        b=frozenset(t)
                        bound=6+gain(frozenset(),b)
                        x=bound+gain(b,left)+extra(left)-1
                        y=bound+gain(b,second)
                        if min(x,y)>=3:possible.append(12-n)
                assert 12 in possible
                return min(possible)
            for line in a['opening']:
                h,=nums(line)
                scores={k:witness(h,nums(s)[0])for k,s in a['options'].items()}
                assert sorted(scores.values())==[9,11,11]
                out+=next(k for k in scores if scores[k]<=9)
        elif a['name']=='wordfork':
            w='aabbaabbaaa'
            fixed='aabbabaab'
            if text:
                assert w in text and fixed in text and 'XYYX' in text and 'seven' in text
            @lru_cache(None)
            def edges(t):
                result=set()
                for i in range(len(t)):
                    for j in range(i+1,len(t)+1):
                        x=t[i:j]
                        if t.startswith(x*3,i):result.add(t[:i]+x+t[i+3*len(x):])
                        for e in range(j+1,i+(len(t)-i)//2+1):
                            y=t[j:e]
                            if t.startswith(x+y+y+x,i):
                                result.add(t[:i]+y+x+x+y+t[i+2*len(x+y):])
                return result-{t}
            def dist(u,arcs):
                q=deque([u]);d={u:0}
                while q:
                    z=q.popleft()
                    for v in arcs[z]:
                        if v not in d:d[v]=d[z]+1;q.append(v)
                return d
            forward={};back={};todo=[w]
            while todo:
                u=todo.pop()
                if u in forward:continue
                forward[u]=edges(u);back.setdefault(u,set())
                for v in forward[u]:
                    back.setdefault(v,set()).add(u)
                    if v not in forward:todo.append(v)
            d1=dist(fixed,back)
            assert len(forward)==116
            for line in a['opening']:
                t=re.search(r'\b[ab]{5}\b',line)[0]
                d2=dist(t,back)
                scores={}
                for k,s in a['options'].items():
                    x,y,j=re.search(r'X=([ab]+), Y=([ab]+).*?(\d+)',s).groups()
                    i=int(j)-1
                    assert w.startswith(x+y+y+x,i)
                    u=w[:i]+y+x+x+y+w[i+2*len(x+y):]
                    assert u in forward[w]
                    d=dist(u,forward)
                    assert 1+max(d[fixed],d[t])<=7
                    scores[k]=1+min(d[z]+d1[z]+d2[z]for z in d.keys()&d1.keys()&d2.keys())
                assert sorted(scores.values())==[7,8,8]
                out+=next(k for k in scores if scores[k]<=7)
        elif a['name']=='coverresolution':
            dom=['AC','ABC','AB','AB','ABC','BC']
            shared='13A 15A 24A 25ABC 26BC 34AB 35AB 45AB 46B 56C'
            if text:
                assert ', '.join(dom) in text and shared in text and 'ten' in text
            def remove(f,i):
                carry={row for row in f if i not in dict(row)}
                choices=[[r-{(i,c)}for r in f if (i,c)in r]for c in dom[i-1]]
                candidates=set(carry)
                for pieces in product(*choices):
                    u=frozenset.union(*pieces)
                    if len(dict(u))==len(u):candidates.add(u)
                kept=frozenset(v for v in candidates if not any(z<v for z in candidates))
                return kept,len(kept-carry)
            @lru_cache(None)
            def cost(f,I):
                if frozenset()in f:return 0
                assert I
                return min(opening(f,I,i)for i in I)
            def opening(f,I,i):
                g,n=remove(f,i)
                return n+cost(g,I-{i})
            for line in a['opening']:
                special=re.search(r'\b12[AC]+\b',line)[0]
                tags=(special+' '+shared).split()
                rows=frozenset(frozenset(((int(t[0]),z),(int(t[1]),z)))for t in tags for z in t[2:])
                assert all(any(all(word[j-1]==c for j,c in r)for r in rows)for word in product(*dom))
                I=frozenset(range(1,7))
                scores={}
                for k,s in a['options'].items():
                    i,=nums(s)
                    g,n=remove(rows,i)
                    assert 1<n<5 and all(len(v)>=2 for v in g)
                    scores[k]=opening(rows,I,i)
                assert sorted(scores.values())==[10,11,11]
                out+=next(k for k in scores if scores[k]<=10)
        else:raise KeyError(a['name'])
        return out
    return check(spec)


def r52_leang(spec):
    def check(a):
        from itertools import product
        import re
        text='\n'.join(a.get('history',[]))
        out=''
        def degrees(p,L):
            # A squarefree polynomial's gcd with X^(p^i)-X counts all
            # irreducible factors of degrees dividing i, with their degrees.
            def rem(a,b):
                a=list(a)
                while len(a)>=len(b):
                    c=a[-1]
                    for i,v in enumerate(reversed(b)):a[-1-i]=(a[-1-i]-v*c)%p
                    while a and not a[-1]:a.pop()
                return a
            def gcd(a,b):
                while b and not b[-1]:b.pop()
                while b:
                    c=pow(b[-1],-1,p)
                    b=[x*c%p for x in b]
                    a,b=b,rem(a,b)
                return a
            f=[p-1]+[0]*9+list(L)+[1]
            assert len(gcd(f,[((i+1)*q)%p for i,q in enumerate(f[1:])]))==1
            z=[0,1];counts=[]
            for i in range(1,9):
                z=rem([z[k//p] if k%p==0 else 0 for k in range((len(z)-1)*p+1)],f)
                v=z+[0,0];v[1]=(v[1]-1)%p
                m=len(gcd(f,v))-1
                counts.extend([i]*((m-sum(j for j in counts if i%j==0))//i))
            if sum(counts)<16:counts.append(16-sum(counts))
            return counts
        for line in a['opening']:
            h=int(re.search(r'h=(\d)',line)[1])
            good=[]
            if a['name']=='factorcases':
                rows=['000111','000103','001003'] if h==0 else ['000001','000130','000021']
                for k,s in a['options'].items():
                    p=int(re.search(r'prime (\d)',s)[1])
                    digits=rows[[3,5,7].index(p)]
                    ls=degrees(p,map(int,digits))
                    if text:assert f'{h} {p} {digits} '+','.join(map(str,ls)) in text
                    D={0}
                    for n in ls:D|={u+n for u in D}
                    D={i for i in D if 1<=i<=8}
                    sq={d for d in D if 2*d<10}
                    add={d for d in D if 16-d<10}
                    assert sq and add
                    if sq|add==D:good.append(k)
            elif a['name']=='liftpencil':
                if text:assert '(w,v,u,u+v+w,hu+v−w)' in text
                T=list(product(range(3),repeat=3))
                def move(t):
                    u,v,w=t
                    return w,v,u,(u+v+w)%3,(h*u+v-w)%3
                def unit(y,d):return all((z+r)%3 for z,r in zip(y,d))
                assert all(any(unit(y,move(t))for t in T)for y in product(range(3),repeat=4))
                for k,s in a['options'].items():
                    form=re.search(r'ℓ\(t\)=(\S+)',s)[1]
                    coeff={'u−w':(1,0,-1),'v':(0,1,0),'u+v+w':(1,1,1)}[form]
                    U=[move(t)for t in T if sum(a*b for a,b in zip(coeff,t))%3==0]
                    ok=[any(unit(y+(0,),d)for d in U)for y in product((1,2),repeat=4)]
                    assert sum(ok)in (12,16)
                    if all(ok):good.append(k)
            else:raise KeyError(a['name'])
            assert len(good)==1
            out+=good[0]
        return out
    return check(spec)


def r52_paper(spec):
    def check(spec):
        from functools import lru_cache
        from itertools import product, permutations, combinations
        from collections import Counter
        from math import comb
        from fractions import Fraction as Q
        from re import fullmatch, findall
        tag=spec['name']
        rows=[]
        def unique(r):
            low=min(r.values())
            (key,)=[k for k,v in r.items() if v==low]
            rows.append(key)
        menu=spec['options']
        if tag=='prisms':
            axes='xyz'
            marked={(i,j,2) for i,j in product((0,4),repeat=2)}
            marked.update((i,2,j) for i,j in product((0,4),repeat=2) if (i,j)!=(4,4))
            marked.update((2,i,j) for i,j in product((0,4),repeat=2) if (i,j)!=(0,4))
            # For each new control index k, half restriction averages over the old
            # binomial indices. Coefficients on the right half are reflected.
            def weights(h,k):
                if h==2:
                    return {k:Q(1)}
                n=k if h==0 else 4-k
                return {(j if h==0 else 4-j):Q(comb(n,j),2**n) for j in range(n+1)}
            minimum={}
            for state in product(range(3),repeat=3):
                least=1
                for inds in product(range(5),repeat=3):
                    a,b,c=[weights(h,k) for h,k in zip(state,inds)]
                    mass=sum(a.get(i,0)*b.get(j,0)*c.get(k,0) for i,j,k in marked)
                    least=min(least,1-2*mass)
                minimum[state]=least
            assert min(v for t,v in minimum.items() if 2 not in t)==Q(1,4)
            assert {t for t,v in minimum.items() if 2 in t and v>=0}=={(1,2,1),(2,0,1)}
            for opening in spec['opening']:
                t=fullmatch(r'The archived prism proof covers xy = ([01])\1\.',opening)
                h=int(t.group(1))
                def split(s,i):
                    assert s[i]==2
                    return 1+sum(cost(s[:i]+(bit,)+s[i+1:]) for bit in range(2))
                @lru_cache(None)
                def cost(s):
                    if minimum[s]>=0 or s[:2]==(h,h):
                        return 0
                    return min(split(s,i) for i in range(3) if s[i]==2)
                tests={k:split((2,2,2),axes.index(fullmatch(r'Bisect in ([xyz])\.',v)[1])) for k,v in menu.items()}
                assert sorted(tests.values())==[5,6,6]
                # A fixed second direction in both branches always wastes one split.
                for i,j in permutations(range(3),2):
                    assert 1+sum(split(tuple(bit if x==i else 2 for x in range(3)),j) for bit in range(2))==6
                unique(tests)
        elif tag=='cofactors':
            alphabet='UVWT'
            cols='abcd'
            def pair(al,x,y):
                return ''.join(z for z in al if z in (x,y))
            for opening in spec['opening']:
                h=fullmatch(r'The distinguished column in the earlier UV calculation was ([bc])\.',opening)[1]
                bank={'UV':[pair(cols,h,c) for c in cols if c!=h],
                      'UW':['ab','ac','ad'],'UT':['ac','ad','bd'],
                      'VW':['ab','ac','ad'],'VT':['ab','ad','cd'],'WT':['bc','bd','cd']}
                values={}
                for k,v in menu.items():
                    r=fullmatch(r'Expand in row ([UVW])\.',v)[1]
                    others=alphabet.replace(r,'')
                    def needed(c,s):
                        group=pair(alphabet,r,s)
                        return {(group,pair(cols,c,z)) for z in cols if z!=c and pair(cols,c,z) not in bank[group]}
                    opt=[];separate=[]
                    for choice in product(others,repeat=4):
                        req=[needed(c,s) for c,s in zip(cols,choice)]
                        opt.append(len(set.union(*req)))
                        separate.append(sum(map(len,req)))
                    assert len(opt)==81 and min(separate)==3
                    if min(opt)==2:
                        assert opt.count(2)==1
                    values[k]=min(opt)
                assert sorted(values.values())==[2,3,3]
                unique(values)
        elif tag=='landings':
            for opening in spec['opening']:
                first=int(fullmatch(r'The throw at beat zero has height ([48])\.',opening)[1])
                tests={}
                for key,option in menu.items():
                    nxt=int(fullmatch(r'Set the next height to ([126])\.',option)[1])
                    remaining=[1,1,2,2,4,4,6,8,8]
                    for v in [first,nxt,1]:
                        remaining.remove(v)
                    counts=Counter()
                    for rest in sorted(set(permutations(remaining))):
                        seq=(first,nxt)+rest[:3]+(1,)+rest[3:]
                        to=tuple((i+h)%9 for i,h in enumerate(seq))
                        if len(set(to))!=9:
                            continue
                        seen=set()
                        i=0
                        while i not in seen:
                            seen.add(i)
                            i=to[i]
                        single=len(seen)==9
                        spaced=not any(h>=6 and seq[to[i]]>=6 for i,h in enumerate(seq))
                        counts.update(all=1,orbit=single,safety=spaced,both=single and spaced)
                    assert counts['orbit'] and counts['safety'] and counts['both']<=1
                    tests[key]=-counts['both']
                assert sorted(tests.values())==[-1,0,0]
                unique(tests)
        elif tag=='wireweights':
            baseline=set('U3 V2 V3 W1 W2 X1 X2 aW aX bU bV bX cW cX'.split())
            for opening in spec['opening']:
                allowed=baseline|{fullmatch(r'The extra wire accepted in the diagram was (c[UV])\.',opening)[1]}
                triples=[]
                for p in permutations("UVWX",3):
                    for q in permutations("123"):
                        arcs={x+y for x,y in zip('abc',p)} | {x+y for x,y in zip(p,q)}
                        if arcs<=allowed:
                            parity=sum(a>b for i,a in enumerate(q) for b in q[i+1:])%2
                            triples.append((arcs,parity))
                assert len(triples)==12
                tests={}
                for k,s in menu.items():
                    marks=set(findall(r'[abc][UVWX]|[UVWX][123]',s))
                    assert len(marks)==3 and marks<=baseline
                    tests[k]=sum((len(arcs&marks)+d)%2 for arcs,d in triples)
                assert sorted(tests.values())==[0,1,2]
                unique(tests)
        elif tag=='normorders':
            def reachable(p):
                start=tuple(range(1,10))
                todo=[start];seen={start}
                while todo:
                    t=todo.pop()
                    for i in range(8):
                        if p[t[i]-1]<p[t[i+1]-1]:
                            z=t[:i]+(t[i+1],t[i])+t[i+2:]
                            if z not in seen:
                                seen.add(z)
                                todo.append(z)
                return seen
            a=reachable((3,5,2,8,7,6,10,9,4))
            for opening in spec['opening']:
                tau=Q(fullmatch(r'The recorded value of t is (\d+(?:/\d+)?)\.',opening)[1])
                b=reachable((5,4,tau,7,6,9,2,10,8))
                assert len(a)==len(b)
                tests={}
                for k,v in menu.items():
                    f=tuple(map(int,fullmatch(r'Relabel the variables by (\d{9})\.',v)[1]))
                    assert set(f)==set(range(1,10))
                    tests[k]=len({tuple(f[z-1] for z in r)for r in a}^b)
                assert tests and min(tests.values())==0
                unique(tests)
        elif tag=='tails':
            # When the second window falls just short of the first, subtract to
            # isolate the first term. In the remaining even/even case both window
            # polynomials vanish at -1. The alternating logarithmic witness is
            # slow enough to separate the strict summability threshold.
            for opening in spec['opening']:
                t=int(fullmatch(r'The index set for this estimate uses t = (\d+)\.',opening)[1])
                tests={}
                for k,v in menu.items():
                    r,s,p=fullmatch(r'Take r = (\d+), s = (\d+), p = (t|5-t|2t)\.',v).groups()
                    r,s,p=int(r),int(s),{'t':t,'5-t':5-t,'2t':2*t}[p]
                    assert r==s+1 or r%2==s%2==0
                    tests[k]=int(r!=s+1 or p<=2)
                assert min(tests.values())==0
                unique(tests)
        elif tag=='weaklinks':
            # All probabilities are thousandths. Evaluate the signed independence
            # polynomial on every subset, using the same 1000^8 denominator.
            for opening in spec['opening']:
                t=int(fullmatch(r'The other endpoint of the pending edge was vertex (\d+)\.',opening)[1])
                graph=[{(i-1)%8,(i+1)%8} for i in range(8)]
                for x,y in [(0,2),(1,4),(t-1,6)]:
                    graph[x].add(y)
                    graph[y].add(x)
                subsets=[set(i for i in range(8) if (mask>>i)&1) for mask in range(256)]
                independent=[I for I in subsets if all(not graph[i]&I for i in I)]
                tests={}
                for k,v in menu.items():
                    h=int(fullmatch(r'Improve the bound at vertex (\d+)\.',v)[1])-1
                    def val(A):
                        return sum((-1)**len(I)*1000**(8-len(I))*215**len(I-{h})*(137 if h in I else 1)
                                   for I in independent if I<=A)
                    assert min(map(val,subsets[:-1]))>0
                    score=val(subsets[-1])
                    assert score!=0
                    tests[k]=int(score<0)
                assert min(tests.values())==0
                unique(tests)
        elif tag=='rosettes':
            def designs(n,pool,amount):
                # Divide P(x)=sum x^s by Phi_n. The vector of coefficients is low first.
                phi={60:{16:1,14:1,10:-1,8:-1,6:-1,2:1,0:1},48:{16:1,8:-1,0:1}}[n]
                for t in combinations(pool,amount):
                    if min(b-a for a,b in zip(t,t[1:]+(t[0]+n,)))<2:
                        continue
                    p=[int(i in t)for i in range(n)]
                    for i in range(n-1,15,-1):
                        c=p[i]
                        for deg,value in phi.items():
                            p[i-16+deg]-=c*value
                    if not any(p):
                        yield t
            squares=list(designs(60,(4,5,12,14,18,27,28,34,35,42,44,58),4))
            pentagons=list(designs(48,(1,3,6,7,9,14,17,25,27,28,31,33,38,39,41),6))
            def space(A,B):
                return min(min((a-b)%12,(b-a)%12)for a in A for b in B)
            assert (len(squares),len(pentagons))==(9,20)
            for opening in spec['opening']:
                t=int(fullmatch(r'The first pentagon has offset (\d+)\.',opening)[1])
                tests={}
                for k,v in menu.items():
                    h=int(fullmatch(r'Use the square at offset (\d+)\.',v)[1])
                    clear=[space(A,B)for A in squares for B in pentagons if h in A and t in B]
                    assert max(clear)>=1
                    tests[k]=int(max(clear)<2)
                assert min(tests.values())==0
                unique(tests)
        elif tag=='slopeforms':
            # A strip is exhausted by advancing the left endpoint, the right
            # endpoint, or both. Tiles have nonnegative end slopes.
            def strips(i,j,m):
                if i==j==m:
                    yield ()
                    return
                for a,b in ((0,1),(1,0),(1,1)):
                    if i+a<=j+b<=m and i+a<=m:
                        for rest in strips(i+a,j+b,m):
                            yield ((j-i,j+b-i-a,a==b),)+rest
            for text in spec['opening']:
                weight={'Use the same mass for every tile, namely one.':1,
                        'Use mass equal to twice the Euclidean area of each tile.':2}[text]
                def measure(t,plus):
                    d=A=D=B=0
                    for a,b,isquad in t:
                        a+=plus
                        b+=plus
                        A+=a+b
                        if isquad:
                            d+=1
                            D+=a+b
                        B+=(a*a+b*b)*(weight if isquad else 1)
                    return d,A,D,B
                tests={}
                for k,v in menu.items():
                    u,w=map(int,fullmatch(r'Take \(u,v\) = \((-?\d+),(-?\d+)\)\.',v).groups())
                    # The two columns (d,D)=(1,0),(1,2) span both parameters.
                    # The test includes those witnesses and several larger strips.
                    bad=0
                    for m in range(1,6):
                        for t in strips(0,0,m):
                            d,A,D,B=measure(t,0)
                            bad+=measure(t,1)!=(d,A+4*m-2*d,D+2*d,B+4*m+2*A+u*d+w*D)
                    tests[k]=int(bad>0)
                assert min(tests.values())==0
                unique(tests)
        elif tag=='cutedges':
            # Encode simple edges as unordered pairs, contract onto the earlier
            # letter, and ignore isolated vertices in the terminal test.
            @lru_cache(None)
            def terminal(G):
                if not G:
                    return True
                for i in sorted(set(''.join(G))):
                    nbr=[e.replace(i,'') for e in G if i in e]
                    if all(''.join(sorted(x)) in G for x in combinations(nbr,2)):
                        return terminal(tuple(e for e in G if i not in e))
                return False
            def branch(G,e):
                a,b=e
                without=tuple(x for x in G if x!=e)
                smaller=tuple(sorted({''.join(sorted(x.replace(b,a))) for x in without}))
                return without,smaller
            @lru_cache(None)
            def possible(G,n):
                return terminal(G) or (n>0 and any(all(possible(H,n-1) for H in branch(G,e)) for e in G))
            for text in spec['opening']:
                extra=fullmatch(r'The edge bd is (absent|present)\.',text)[1]=='present'
                G=tuple(sorted('ab ad af ag bc be bf cd ce cf cg de ef'.split()+['bd']*extra))
                tests={}
                for k,v in menu.items():
                    e=fullmatch(r'Split on edge ([a-g]{2})\.',v)[1]
                    assert e in G
                    child=branch(G,e)
                    assert not any(terminal(H)for H in child)
                    tests[k]=int(not all(possible(H,2)for H in child))
                assert min(tests.values())==0
                unique(tests)
        else:
            raise ValueError(tag)
        assert len(rows)==2 and rows[0]!=rows[1]
        return ''.join(rows)
    return check(spec)


def r52_paperb(spec):
    def check(spec):
        from functools import lru_cache
        from itertools import product, permutations, combinations
        from collections import Counter
        from math import comb
        from fractions import Fraction as Q
        from re import fullmatch, findall
        tag=spec['name']
        rows=[]
        def unique(r):
            low=min(r.values())
            (key,)=[k for k,v in r.items() if v==low]
            rows.append(key)
        menu=spec['options']

        if tag=='tangentslots':
            # The proof uses Laurent coefficients. Independently test that the eight
            # quotient values have vanishing fifth differences on the unit grid.
            slopes={-8,-6,-4,-2,2,3,6,9}
            den=[(-1)**(7-i)*5040//comb(7,i) for i in range(8)]
            for text in spec['opening']:
                t=int(fullmatch(r'The entry recorded at node zero was (\d+)\.',text)[1])
                tests={}
                for k,v in menu.items():
                    h=int(fullmatch(r'Enter (-?\d+) at node five\.',v)[1])
                    assert h in slopes and t in slopes and h!=t
                    flags=[0,0,0]
                    for sub in permutations(sorted(slopes-{t,h})):
                        values=(t,*sub[:4],h,*sub[4:])
                        dif=[x*d for x,d in zip(values,den)]
                        for _ in range(5):
                            dif=[b-a for a,b in zip(dif,dif[1:])]
                        mom=[sum(i**p*d for i,d in enumerate(values))==0 for p in (1,2)]
                        assert all(mom)==(not any(dif))
                        flags[0]+=mom[0]
                        flags[1]+=mom[1]
                        flags[2]+=all(mom)
                    assert min(flags[:2])>0
                    tests[k]=int(not flags[-1])
                assert min(tests.values())==0
                unique(tests)
        elif tag=='midpointnets':
            base={(0,0),(0,12),(12,0)}
            pool=((0,2),(0,6),(0,10),(2,2),(2,4),(2,8),(4,0),(4,2),
                  (4,6),(4,8),(6,2),(6,6),(8,0),(8,4),(10,0),(10,2))
            admissible=[]
            for S in combinations(pool,4):
                sums={(a+b,c+d) for (a,c),(b,d) in combinations(base.union(S),2)}
                if all((2*x,2*y)in sums for x,y in S):
                    admissible.append((S,sums))
            for text in spec['opening']:
                t=tuple(map(int,fullmatch(r'The recorded target is \((\d+),(\d+)\)\.',text).groups()))
                required={(2*x,2*y)for x,y in (t,(3,3),(5,1))}
                tests={}
                for k,v in menu.items():
                    h=tuple(map(int,fullmatch(r'Include \((\d+),(\d+)\)\.',v).groups()))
                    valid=[s for a,s in admissible if h in a]
                    assert all(any(required-{r}<=s for s in valid)for r in required)
                    tests[k]=int(not any(required<=s for s in valid))
                assert min(tests.values())==0
                unique(tests)
        elif tag=='pairing19':
            for text in spec['opening']:
                a,b=map(int,fullmatch(r'The accepted pair was \((\d+),(\d+)\)\.',text).groups())
                tests={}
                for k,v in menu.items():
                    c,d=map(int,fullmatch(r'Pair (\d+) with (\d+)\.',v).groups())
                    available=set(range(1,19))-{a,b,c,d}
                    assert len(available)==14 and b-a==8 and d-c==4
                    tally=Counter()
                    def visit(E,remaining,sums):
                        if not E:
                            tally[0 not in sums,len(set(sums))==9]+=1
                            return
                        left=min(E)
                        for delta in remaining:
                            right=left+delta
                            if right in E:
                                visit(E-{left,right},remaining-{delta},sums+[(left+right)%19])
                    visit(available,{1,2,3,5,6,7,9},[(a+b)%19,(c+d)%19])
                    assert tally[False,True] and tally[True,False]
                    tests[k]=int(tally[True,True]==0)
                assert min(tests.values())==0
                unique(tests)
        elif tag=='movingcuts':
            # Band mass perturbations are (u,v-u,-v), so A=u+v and B=v-u.
            # An exponentially small estimate kills exactly one linear direction.
            # A witness in its nullspace can spend the ordinary n^-5 tolerance.
            for text in spec['opening']:
                t=Q(fullmatch(r'The recorded parameter is t = (1/2|2)\.',text)[1])
                exponents=[t,1/t]
                tests={}
                for k,v in menu.items():
                    e,h=fullmatch(r'Take X = (A-B|A\+B|A) and Y = (A-B|A\+B|B)\.',v).groups()
                    op={'A-B':(2,0),'A+B':(0,2),'A':(1,1),'B':(-1,1)}
                    (a,b),(c,d)=op[e],op[h]
                    assert a*d!=b*c and min(exponents)<1<max(exponents)<3
                    witness=(b,-a)
                    assert a*witness[0]+b*witness[1]==0
                    assert 0<abs(c*witness[0]+d*witness[1])<=4
                    tests[k]=int(any(z and q>=1 for z,q in zip(witness,exponents)))
                assert min(tests.values())==0
                unique(tests)
        elif tag=='roottallies':
            def distributions(n,k):
                if k==1:
                    yield (n,)
                    return
                for i in range(n+1):
                    for tail in distributions(n-i,k-1):
                        yield (i,)+tail
            limits=(-3,-1,0,1,3)
            def sig(t,S):
                return sum(q*(-1)**sum(b in S for b in limits[i:])for i,q in enumerate(t))
            def multiply(p,r):
                w=[0]*(len(p)+len(r)-1)
                for i,a in enumerate(p):
                    for j,b in enumerate(r):
                        w[i+j]+=a*b
                return w
            examples=((-4,-5,-6),(-2,Q(-3,2),Q(-5,2)),(Q(-1,2),Q(-1,3),Q(-2,3)),
                      (Q(1,2),Q(1,3),Q(2,3)),(2,Q(3,2),Q(5,2)),(4,5,6))
            def realize(t):
                if max(t)>3:
                    return False
                for adds in ([()] if sum(t)==10 else [(1,-1),(-1,-2)]):
                    p=[1]
                    for n,B in zip(t,examples):
                        for a in B[:n]:
                            p=multiply(p,[-a,1])
                    for b in adds:
                        p=multiply(p,[b*b+1,-2*b,1])
                    if len(p)==11 and 0 not in p and sum(a*b<0 for a,b in zip(p,p[1:]))==6:
                        return True
                return False
            pool=[t for total in (6,10) for t in distributions(total,6)
                  if sum(t[:3])<=4 and sum(t[3:])<=6 and sum(t[:3])%2==0
                  and sig(t,(-3,-1,3))==0 and sig(t,(-3,-1,0))==6]
            for text in spec['opening']:
                value=int(fullmatch(r'The tally for \(-3,1\) is (\d+)\.',text)[1])
                tests={}
                for k,v in menu.items():
                    info=fullmatch(r'The tally for \(([-0-9,]+)\) is (-?\d+)\.',v)
                    points=tuple(map(int,info[1].split(',')))
                    good=[t for t in pool if sig(t,(-3,1))==value and sig(t,points)==int(info[2])]
                    assert any(realize(t)for t in good)
                    failing=[t for t in good if sum(t)<10]
                    assert not failing or any(realize(t)for t in failing)
                    tests[k]=int(bool(failing))
                unique(tests)
        elif tag=='stripproof':
            start=(2,2,1,0,0)
            factors=('H1','H2','V2','H3','V3')
            def solve(target):
                @lru_cache(None)
                def following(shape,item):
                    axis=item[0]
                    n=int(item[1])
                    out=set()
                    for idx in combinations(range(5+n-1),n):
                        sizes=Counter(v-i for i,v in enumerate(idx))
                        if axis=='V' and len(sizes)<n:
                            continue
                        new=tuple(v+sizes[i] for i,v in enumerate(shape))
                        if any(a>b for a,b in zip(new,target)) or tuple(sorted(new,reverse=True))!=new:
                            continue
                        if axis=='H' and any(shape[i]<new[i+1]for i in range(4)):
                            continue
                        out.add(new)
                    return out
                entry={}
                for order in permutations(factors):
                    current={start}
                    sizes=[]
                    for item in order:
                        current=set().union(*(following(p,item)for p in current))
                        sizes.append(len(current))
                    assert current=={target}
                    entry.setdefault(order[0],[]).append((max(sizes),order,sizes))
                return {k:min(v)for k,v in entry.items()}
            for text in spec['opening']:
                m=fullmatch(r'The target shape is \(([0-9,]+)\)\.',text)
                target=tuple(map(int,m[1].split(',')))
                table=solve(target)
                tests={}
                for k,v in menu.items():
                    pos=fullmatch(r'Expand ([HV][123]) first\.',v)[1]
                    best=table[pos]
                    assert best[2][0]<=10
                    tests[k]=int(best[0]>10)
                assert min(tests.values())==0
                unique(tests)
        elif tag=='signedlifts':
            # Necessity is by the exact coefficient recurrence for both signs.
            # Check failures by real two-element posets in addition.
            for text in spec['opening']:
                flag=int(fullmatch(r'The parity tag stored for the whole diagram was (\d+)\.',text)[1])
                tests={}
                for k,v in menu.items():
                    loc,cond=fullmatch(r'Count (earlier|later) positions with sign (equal|opposite) to their color\.',v).groups()
                    def admits(a,b,m):
                        for seq in (((0,a),),((1,b),),((0,a),(1,b))):
                            for signs in product((-1,1),repeat=len(seq)):
                                val=0
                                for i,((_,y),s)in enumerate(zip(seq,signs)):
                                    num=sum((j<i if loc=='earlier' else j>i)
                                        and ((signs[j]==(-1)**color)==(cond=='equal'))
                                        for j,(color,_)in enumerate(seq))
                                    val+=s*2**(len(seq)-1-i)*3**num*y
                                if val>2**len(seq)*m:return False
                        return True
                    # For a two-element chain the upper color is +1.
                    bad=0
                    for a,b,m in product(range(-4,5),range(-4,5),[1,2]):
                        h=Q(abs(b),2)
                        actual=h+abs(Q(a,2)-(-1)**flag*h/2)<=m
                        bad+=admits(a,b,m)!=actual
                    consistent=loc=='earlier' and all(3**int((sign==color)==(cond=='equal'))==
                        2-sign*color*(-1)**flag for sign,color in product((-1,1),repeat=2))
                    assert consistent==(bad==0)
                    tests[k]=int(not consistent)
                unique(tests)
        else:
            raise ValueError(tag)
        assert len(rows)==2 and rows[0]!=rows[1]
        return ''.join(rows)
    return check(spec)


def r52_paperc(spec):
    def check(spec):
        from functools import lru_cache
        from itertools import product, permutations, combinations
        from collections import Counter
        from math import comb
        from fractions import Fraction as Q
        from re import fullmatch, findall
        tag=spec['name']
        rows=[]
        def unique(r):
            (key,)=[k for k,v in r.items() if v==min(r.values())]
            rows.append(key)
        menu=spec['options']

        if tag=='conesplits':
            # Use explicit ray triples, independent of the recurrence on Gram entries.
            import re
            a,b,c,d=[tuple(map(int,g.split(','))) for g in re.findall(
                r'\(([-\d]+,[-\d]+,[-\d]+)\)',spec['history'][0].replace('−','-'))]
            mats=[((s[0],t[0],t[2]),(t[0],s[1],t[1]),(t[2],t[1],s[2])) for s,t in ((a,c),(b,d))]
            E=((1,0,0),(0,1,0),(0,0,1))
            def children(r,i,j):
                mid=tuple(x+y for x,y in zip(r[i],r[j]))
                return [tuple(mid if k==index else v for k,v in enumerate(r)) for index in (i,j)]
            @lru_cache(None)
            def leaves(m,r,h):
                if all(sum(u[i]*m[i][j]*v[j] for i in range(3) for j in range(3))>=0
                       for u in r for v in r):return 1
                if not h:return float('inf')
                return min(sum(leaves(m,c,h-1) for c in children(r,i,j)) for i,j in combinations(range(3),2))
            for text in spec['opening']:
                h={'three':3,'four':4}[fullmatch(
                    r'Each chain from root to leaf may use at most (three|four) splits\.',text)[1]]
                cost={}
                for k,v in menu.items():
                    i,j=map('UVW'.index,fullmatch(r'Split at ([UVW]) and ([UVW])\.',v).groups())
                    cost[k]=sum(leaves(m,t,h-1)for m in mats for t in children(E,i,j))
                assert min(cost.values())<float('inf')
                unique(cost)
            leaves.cache_clear()
        elif tag=='sidecredits':
            # Check the sufficient chain rule and exhibit an actual entropy violation
            # for each bad ordering. Compare products of cell counts, with no logarithms.
            def refute(j):
                seen=[]
                u=2
                while u>=2 and u not in seen:
                    seen.append(u)
                    u=j[u]
                if u<2:return False
                cycle=seen[seen.index(u):]
                m=len(cycle)
                support=[]
                for a,b in product(range(m),repeat=2):
                    r=[a,a]+[0]*7
                    for t,i in enumerate(cycle):r[i]=(b+t*a)%m
                    support.append(r)
                def power(*ids):
                    # exp(n H) for uniform samples (including repetitions).
                    sizes=Counter(tuple(r[i] for i in ids) for r in support)
                    n=len(support)
                    den=1
                    for c in sizes.values():den*=c**c
                    return Q(n**n,den)
                index=power(0,1)
                for i in range(2,9):
                    t=j[i]
                    index*=power(i)*power(t)*power(0,i,t)/(power(i,t)*power(0,t))
                return index<power(*range(9))
            for text in spec['opening']:
                k=int(fullmatch(r'The previously retained term uses index (\d) as its conditioning index\.',text)[1])
                tests={}
                for key,v in menu.items():
                    j=[None,None,k]+list(map(int,findall(r'\d',v)))
                    assert len(j)==9 and sorted(j[3:])==[1,2,3,3,6,7]
                    settled={0,1}
                    for _ in range(7):
                        settled.update(i for i in range(2,9) if j[i] in settled)
                    bad=refute(j)
                    assert bad==(len(settled)<9)
                    tests[key]=int(bad)
                unique(tests)
        elif tag=='jettransport':
            # Direct evaluation on a spanning jet basis. All entries below are exact.
            # At each s the difference is determined by derivatives through order two.
            # Substitution of 1,p,q,p²,pq,q² gives polynomials of degree at most two.
            for text in spec['opening']:
                m=int(fullmatch(r'The first strip was sampled with setting m=(\d)\.',text)[1])
                tests={}
                for key,v in menu.items():
                    x,y,z=map(int,fullmatch(r'Use J\(s\)=(\d+)s²([+-]\d+)s([+-]\d+)\.',v.replace('−','-')).groups())
                    bad=0
                    for s in (Q(1,3),Q(1,2),Q(2,3)):
                        a=5*m*s+4-m
                        # Zeroth edge derivative, first and second tangential derivatives,
                        # first transverse sample and its derivative, second oblique sample,
                        # final coefficient obtained directly from the six test polynomials.
                        f=3*s+1
                        g=2*f
                        b=s-1
                        c=2-3*s
                        cases=((1,0,0,0,0,0,0),(s,1,0,a,5*m,c,g),(0,0,0,1,0,0,10),
                               (s*s,2*s,2,2*s*a,2*a+10*m*s,b*b+2*s*c,f*f+2*s*g),
                               (0,0,0,s,1,b,10*s-2*f),(0,0,0,0,0,1,4))
                        for f0,f1,f2,l,dl,val,raw in cases:
                            u=l+s*f0
                            du=dl+f0+s*f1
                            got=4*val+(2-10*s)*(du-f0-s*f1)+10*(u-s*f0)+(18*s-46)*f1+(x*s*s+y*s+z)*f2/2
                            bad+=got!=raw
                    tests[key]=bad
                assert min(tests.values())==0
                unique(tests)
        elif tag=='firefront':
            edges=[tuple(map(int,e))for e in findall(r'\((\d+),(\d+)\)',spec['history'][1])]
            vertices=set(range(15))
            def spread(burnt,protected):
                return burnt|({u for e in edges for u,v in (e,e[::-1]) if v in burnt}-protected)
            def tail(burnt,protected):
                while True:
                    following=spread(burnt,protected)
                    if following==burnt:return len(burnt)
                    burnt=following
            costs={}
            for k,text in menu.items():
                i=int(fullmatch(r'Protect ([123])\.',text)[1])
                f=spread({0},{i})
                assert len(f)==3
                cases=[]
                for j in sorted(vertices-f-{i}):
                    p={i,j}
                    g=spread(f,p)
                    def value(z):
                        live=g|({z}-p)
                        return min(tail(live,p|{l}) for l in vertices-live-p)
                    cases.append((value(10),value(13)))
                costs[k]=[max(map(min,zip(*cases))),min(map(max,cases))]
            for text in spec['opening']:
                h=fullmatch(r'The report comes just (before|after) the second placement\.',text)[1]
                unique({k:z[int(h=='after')] for k,z in costs.items()})
        else:
            raise ValueError(tag)
        assert len(rows)==2 and rows[0]!=rows[1]
        return ''.join(rows)
    return check(spec)


def r52_paperd(spec):
    def check(spec):
        from itertools import permutations, combinations, product
        from functools import lru_cache
        from fractions import Fraction as Q
        from re import fullmatch, findall
        from collections import Counter
        tag=spec['name']
        menu=spec['options']
        found=[]
        def winner(ok):
            (one,)=ok
            found.append(one)
        if tag=='unitrows':
            # Check via actual substitution, independently from the flag of unit minors.
            raw=spec['history'][0].replace('−','-')
            system=dict(zip('JKLMNT',[tuple(map(int,t.split(','))) for t in findall(r'\(([-\d,]+)\)',raw)]))
            assert len(system)==6 and all(len(v)==6 for v in system.values())
            def proofs(rows,cols,partial):
                if not cols:
                    yield partial
                    return
                j='xyzuvw'.index(cols[0])
                for r,u in rows.items():
                    if abs(u[j])!=1 or (not partial and r not in 'JKL'):
                        continue
                    new={t:tuple(a-u[j]*v[j]*b for a,b in zip(v,u)) for t,v in rows.items() if t!=r}
                    yield from proofs(new,cols[1:],partial+r)
            def leads(s):
                return {p[:3] for p in proofs(system,'xyz'+s,'')}
            fixed=leads('wuv')
            for t in spec['opening']:
                alt=fullmatch(r'The alternative ending is ([uvw],[uvw],[uvw])\.',t)[1].replace(',','')
                good={p[0] for p in fixed&leads(alt)}
                winner(k for k,v in menu.items() if fullmatch(r'Start with row ([JKL])\.',v)[1] in good)
        elif tag=='middlescale':
            def triples(s):
                return [tuple(map(int,v.split(',')))for v in findall(r'\((\d+,\d+,\d+)\)',s)]
            x,z=triples(spec['history'][0])
            def bound(a,b,c):
                return sum(a)+sum(b)==sum(c) and all(
                    (i+j>=3 or c[i+j]<=a[i]+b[j]) and (i+j<2 or c[i+j-2]>=a[i]+b[j])
                    for i,j in product(range(3),repeat=2))
            def diagonal(a,b,c):
                return any(tuple(sorted((v+w for v,w in zip(p,b)),reverse=True))==c for p in permutations(a))
            for t in spec['opening']:
                h=int(fullmatch(r'The largest scale of Y is h = (\d+)\.',t)[1])
                ys=[(h,m,16-h-m)for m in range(h+1)if 0<=16-h-m<=m]
                good=[]
                for k,text in menu.items():
                    a,b=triples(text)
                    assert any(diagonal(x,y,a)for y in ys) and any(diagonal(z,y,b)for y in ys)
                    possible=[y for y in ys if bound(x,y,a) and bound(y,z,b)]
                    witness=[y for y in ys if diagonal(x,y,a) and diagonal(z,y,b)]
                    assert witness==possible
                    if witness:good.append(k)
                winner(good)
        elif tag=='strengthening':
            # Test barycentric coordinates for each triangle, without rounding.
            def data(s):
                return [tuple(map(int,u.split(',')))for u in findall(r'\(([-\d]+(?:,[-\d]+)+)\)',s.replace('−','-'))]
            matrices=dict(zip(['Ash','Birch','Elm'],data(spec['history'][1])))
            indices=data(spec['history'][2])
            assert indices[0]==(0,0)
            second,third=indices[1:4],indices[4:]
            assert len(second)==len(third)==3
            def turn(a,b,c):
                return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
            def inside(points,p):
                for x,y,z in combinations(points,3):
                    d=turn(x,y,z)
                    if d and min(d*turn(x,y,p),d*turn(y,z,p),d*turn(z,x,p))>=0:return True
                return False
            @lru_cache(None)
            def possible(name,u,v):
                a,b,c,d,e,f,g=matrices[name]
                res=set()
                for w in third:
                    pts=((0,0),u,v,w)
                    assert all(min(x,y)>=-1 for x,y in pts)
                    if all(inside(pts,(Q(a*x+b*y+c,g),Q(d*x+e*y+f,g)))for x,y in pts):res.add(w)
                return res
            for t in spec['opening']:
                update=fullmatch(r'The second possible update is (Birch|Elm)\.',t)[1]
                good=[]
                for k,text in menu.items():
                    u,=data(text)
                    assert all(any(possible(h,u,v)for v in second)for h in ('Ash',update))
                    shared=[v for v in second if possible('Ash',u,v) and possible(update,u,v)]
                    assert all(not possible('Ash',u,v)&possible(update,u,v) for v in shared)
                    if shared:good.append(k)
                winner(good)
        elif tag=='restrictedtype':
            # Exhaust both families of subset tests on each extremal rank-one matrix.
            profiles={}
            for k,text in menu.items():
                u,v=[tuple(map(int,t.split(',')))for t in findall(r'\(([0-9,]+)\)',text)]
                assert len(u)==len(v)==6 and all(x<=y<=4*x for x,y in zip(u,v))
                profiles[k]=u,v
            for line in spec['opening']:
                h=int(fullmatch(r'The conclusion will be needed for h = ([14])\.',line)[1])
                root={1:1,4:2}[h]
                good=[]
                for k,(u,v) in profiles.items():
                    w=tuple(Q(a,root)for a in (u if h==1 else v))
                    delta=[a-b for a,b in zip(w,(0,)+w)]
                    assert delta==sorted(delta,reverse=True) and min(delta)>=0
                    bound=sum(a/i for i,a in enumerate(delta,1))
                    assert sum(a/i for i,a in enumerate(delta[:4],1))<=22
                    M=[[a/root if j<h else Q(0) for a in delta] for j in range(6)]
                    for m in range(1,7):
                        for E in combinations(range(6),m):
                            y=sorted((sum(r[i]for i in E)for r in M),reverse=True)
                            assert y[0]<=u[m-1] and sum(y[:4])<=v[m-1]
                    y=sorted([sum(a/i for i,a in enumerate(r,1))for r in M],reverse=True)
                    assert sum(y[:h])/root==bound
                    if bound<=22:good.append(k)
                winner(good)
        else:raise ValueError(tag)
        assert len(found)==2 and found[0]!=found[1]
        return ''.join(found)
    return check(spec)


def r52_papere(spec):
    def check(spec):
        from itertools import product,combinations,permutations
        from collections import Counter
        from math import gcd,comb
        from fractions import Fraction as Q
        from re import fullmatch,findall
        tag=spec['name']
        menu=spec['options']
        found=[]
        def winner(ok):
            one,=ok
            found.append(one)
        if tag=='celllemmas':
            def pairs(s):return [tuple(map(int,a))for a in findall(r'\((\d+),(\d+)\)',s)]
            total,den=map(int,findall(r'\d+',spec['problem']))
            assert den==16 and spec['history'][1].count('D³')==3
            for op in spec['opening']:
                pri=pairs(op)+pairs(spec['history'][1])
                assert len(pri)==3
                good=[]
                for k,v in menu.items():
                    (p,q),=pairs(v)
                    assert p+q==total
                    # Compare both two-generation costs exactly at D=4^den.
                    # If the bound fails here, verify that a return coefficient
                    # is at least one at every D, not just at this sample.
                    costs=[Q(4)**(den*3-i*p-j*q)for i,j in pri]
                    A,B,C=costs
                    assert max(costs)>=1
                    if A*(B+C)<1:
                        K=(1+2*A)/(1-A*(B+C))
                        assert 1+A*((1+B*K)+(1+C*K))==K and K>=1
                        good.append(k)
                    else:
                        assert A*max(B,C)>=1
                        assert any((i+pri[0][0])*p+(j+pri[0][1])*q<=6*den for i,j in pri[1:])
                winner(good)
        elif tag=='meshlemma':
            assert 'n^s/k^6 + k^6/n^(s+1)' in spec['history'][1]
            assert 'k^a/n^3 + 1/k^b' in spec['history'][2]
            # Discrete Green kernel. On each half it is affine and the slope jump at n/2 is -2.
            for n in (2,4,6,8,22):
                w=tuple(min(i,n-i)for i in range(n+1))
                assert [w[i-1]-2*w[i]+w[i+1]for i in range(1,n)]==[-2*(i==n//2)for i in range(1,n)]
                assert sum(t*t for t in w)*12==n**3+2*n
            for op in spec['opening']:
                s={'two':2,'three':3}[fullmatch(r'The approximation index s equals (two|three)\.',op)[1]]
                good=[]
                for key,v in menu.items():
                    a,b=map(int,findall(r'\d+',v))
                    # All residual powers u*t+v are strictly negative. Check the intervals between roots.
                    terms=[(-6,s),(6,-s-1),(2*a,-3),(-2*b,3)]
                    points=sorted({Q(0)}|{Q(-c,d)for d,c in terms})
                    if any(all(d*(x+y)+2*c<0 for d,c in terms)for x,y in zip(points,points[1:])):good.append(key)
                winner(good)
        elif tag=='hornlift':
            def pairs(s):return [tuple(map(int,w))for w in findall(r'\((\d+),(\d+)\)',s)]
            w,=pairs(spec['history'][2])
            assert len({w}|{a for v in menu.values()for a in pairs(v)})==7
            for op in spec['opening']:
                m,n=fullmatch(r'The substitution M sends \(u,v\) to \(2u\+(\d*)v,u\+(\d*)v\)\.',op).groups()
                m,n=int(m or 1),int(n or 1)
                assert 2*n-m==1
                good=[]
                for key,v in menu.items():
                    S=[w]+pairs(v)
                    assert len(S)==3
                    imgs=[(2*i+m*j,i+n*j)for i,j in S]
                    def det(u,v):return u[0]*v[1]-v[0]*u[1]
                    assert all(min(det(x,y)for x in S)<=0<=max(det(x,y)for x in S)for y in imgs)
                    # Exact additive closure up to a coordinatewise bound on all three requested images.
                    a,b=map(max,zip(*imgs));ok={(0,0)}
                    for i in range(a+1):
                        for j in range(b+1):
                            if any((i-u,j-v)in ok for u,v in S):ok.add((i,j))
                    assert imgs[0] in ok
                    if set(imgs)<=ok:good.append(key)
                winner(good)
        else:raise ValueError(tag)
        assert len(found)==2 and found[0]!=found[1]
        return ''.join(found)
    return check(spec)


def r52_paperf(spec):
    def check(spec):
        from functools import lru_cache
        from fractions import Fraction as Q
        from itertools import combinations,permutations,product
        from re import findall,fullmatch
        tag=spec['name']
        menu=spec['options']
        found=[]
        def winner(ok):
            one,=ok
            found.append(one)
        if tag=='squarepath':
            hist=spec['history'][0]
            initial=tuple(map(int,findall(r'\d+',hist.split('Start at (')[1].split(')')[0])))
            fixed=tuple(map(int,findall(r'\d+',hist.split('lower form lists ')[1])))
            centre=fixed[-1]
            assert fixed[-2]==centre and len(fixed)==7 and 'at most four' in spec['history'][2]
            @lru_cache(None)
            def reverse(state,left):
                # Construct predecessors from two equal entries. No forward layer counts.
                if left==0:return frozenset([state])
                bag={state}
                for v in set(state):
                    if state.count(v)<2:continue
                    t=list(state);t.remove(v);t.remove(v)
                    for j in range(1,1+min(v-min(initial),max(initial)-v)):
                        bag.update(reverse(tuple(sorted(t+[v-j,v+j])),left-1))
                return frozenset(bag)
            for op in spec['opening']:
                rad={'three':3,'four':4}[fullmatch(r'Use radius (three|four) in the lower form\.',op)[1]]
                end=tuple(sorted(fixed[:-2]+(centre-rad,centre+rad)))
                good=[]
                for k,v in menu.items():
                    i,j=map(int,findall(r'U_(\d+)',v))
                    assert i!=j and not (i+j)%2
                    p=list(initial);p.remove(i);p.remove(j)
                    nxt=tuple(sorted(p+[(i+j)//2]*2))
                    assert sum(nxt)==sum(end) and all(sum(nxt[:d])<=sum(end[:d])for d in range(7))
                    if nxt in reverse(end,3):good.append(k)
                winner(good)
        elif tag=='linetrail':
            p=5
            def points(v):return {(int(i),int(j)) for i,j in findall(r'\((\d+),(\d+)\)',v)}
            U,G=map(points,spec['history'][0].split('The three other targets are'))
            assert len(U)==7 and len(G)==3
            # Generate lines from pairs, including all vertical directions automatically.
            def line(x,y):return frozenset(tuple((a+t*(b-a))%p for a,b in zip(x,y))for t in range(p))
            @lru_cache(None)
            def nextsteps(S):
                ls={line(x,y)for x,y in combinations(sorted(S),2)}
                return [S|L for L in ls if 3<=len(S&L)<5]
            @lru_cache(None)
            def can(S,F,k):
                if F<=S:return True
                if k==0 or len(F-S)>2*k:return False
                return any(can(T,F,k-1)for T in nextsteps(S))
            for op in spec['opening']:
                targets=frozenset(G|points(op))
                assert len(targets)==4 and not U&targets
                good=[]
                for c,v in menu.items():
                    f=fullmatch(r'Use y=(?:(\d)x(?:\+(\d))?|0)\.',v)
                    a,b=map(int,[f[1]or 0,f[2]or 0])
                    L={(i,(a*i+b)%p)for i in range(p)}
                    assert len(U&L)==3 and not L&targets
                    s=frozenset(U|L)
                    assert all(can(s,targets-{x},3)for x in targets)
                    if can(s,targets,3):good.append(c)
                winner(good)
        elif tag=='idealpath':
            a,b,c,d=[tuple(map(int,u)) for u in findall(r'M\((\d{3})\)',spec['history'][0])]
            assert (a,b,c,d)==((2,2,2),(4,1,2),(1,1,1),(4,1,1))
            assert ' - 2T.' in spec['history'][0] and 'six' in spec['history'][2]
            def norm(terms):
                from collections import Counter
                total=Counter()
                for p,s in terms:total[p]+=s
                return tuple(sorted((p,s)for p,s in total.items() if s))
            def edge(t,p,i):
                assert p[i]>1
                return norm([((tuple(n-(k==i) for k,n in enumerate(q)) if q==p else q),v)for q,v in t])
            @lru_cache(None)
            def cost(t,left):
                if not t:return 0
                if not left:return 10
                return 1+min((cost(edge(t,q,i),left-1) for q,_ in t for i,h in enumerate(q) if h>1),default=10)
            for op in spec['opening']:
                xy=tuple(map(int,findall(r'\d+',op)))
                assert len(xy)==3
                start=norm(zip([a,b,c,d,xy],[1,-1,1,1,-2]))
                viable=[]
                for k,v in menu.items():
                    i='xyz'.index(fullmatch(r'Use the generator in ([xyz])\.',v)[1])
                    t=edge(start,a,i)
                    assert len(t)==5
                    n=cost(t,6)
                    assert n<=6
                    if n<6:viable.append(k)
                winner(viable)
        else:raise ValueError(tag)
        assert len(found)==2 and found[0]!=found[1]
        return ''.join(found)
    return check(spec)


def r52_paperg(spec):
    def check(spec):
        from functools import lru_cache
        from fractions import Fraction as Q
        from itertools import combinations,permutations,product
        from re import findall,fullmatch
        tag=spec['name']
        menu=spec['options']
        found=[]
        def winner(ok):
            one,=ok
            found.append(one)
        if tag=='invariantchain':
            def points(s):
                return tuple((int(a),int(b))for a,b in findall(r'\((-?\d+),(-?\d+)\)',s.replace('−','-')))
            zero,goal=(0,0),(6,0)
            assert points(spec['history'][0])==((0,4),goal,zero)
            lib=points(spec['history'][3])
            assert len(set(lib))==6 and 'At most two' in spec['history'][3]
            for op in spec['opening']:
                t=int(findall(r't=(\d+)',op)[0])
                def valid(p,S):
                    # Strict separation test by supporting lines between pairs of known rows.
                    a,b=p
                    target=(-3*b,4*a+t*b)
                    def side(q,r,x):
                        return (r[0]-q[0])*(x[1]-6*q[1])-(r[1]-q[1])*(x[0]-6*q[0])
                    for q,r in permutations(S,2):
                        if side(q,r,target)>=0:continue
                        if all(side(q,r,(6*i,6*j))>=0 for i,j in S):return False
                    return True
                def finish(p,S,d):
                    if valid(p,S):return True
                    return d>0 and any(valid(p,S+(v,)) and finish(v,S+(v,),d-1)for v in lib if v not in S)
                good=[]
                for c,text in menu.items():
                    p,=points(text)
                    S=(zero,goal,p)
                    assert p[1]!=0 and min(20+i+j for i,j in S+lib)>0 and valid(goal,S)
                    assert sum(valid(p,S+(x,)) for x in lib)>1
                    assert not finish(p,S,1)
                    if finish(p,S,2):good.append(c)
                winner(good)
        else:raise ValueError(tag)
        assert len(found)==2 and found[0]!=found[1]
        return ''.join(found)
    return check(spec)


def verify_pair(spec):
    checks = {'r52_aops': r52_aops, 'r52_aopsb': r52_aopsb, 'r52_aopsc': r52_aopsc, 'r52_aopsd': r52_aopsd, 'r52_aopse': r52_aopse, 'r52_aopsf': r52_aopsf, 'r52_hle': r52_hle, 'r52_hleb': r52_hleb, 'r52_hlec': r52_hlec, 'r52_hled': r52_hled, 'r52_hlee': r52_hlee, 'r52_hleg': r52_hleg, 'r52_lean': r52_lean, 'r52_leanb': r52_leanb, 'r52_leanc': r52_leanc, 'r52_leand': r52_leand, 'r52_leane': r52_leane, 'r52_leanf': r52_leanf, 'r52_leang': r52_leang, 'r52_paper': r52_paper, 'r52_paperb': r52_paperb, 'r52_paperc': r52_paperc, 'r52_paperd': r52_paperd, 'r52_papere': r52_papere, 'r52_paperf': r52_paperf, 'r52_paperg': r52_paperg}
    return checks[CASES[spec["name"]]](spec)
