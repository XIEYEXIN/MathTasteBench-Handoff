"""Exact finite checks for the algebraic certificates in the Lean strategy batches. Requires SymPy."""
from itertools import permutations
from math import prod

from sympy import Matrix, Poly, Rational, symbols

x, y, z = symbols("x y z")
X, Y, Z = (Poly(t, x, y, z) for t in (x, y, z))
ordered = (X + Y + Z, Y + Z, Z)
opposite = (Y + Z, X + Y + Z, Z)


def cycle(a, b, c):
    return (a, b, c), (b, c, a), (c, a, b)


def positive(name, f, count=None):
    coefficients = f.coeffs()
    if min(coefficients) < 0 or (count is not None and len(coefficients) != count):
        raise ValueError(name)
    print(name, len(coefficients), "nonzero coefficients, least", min(coefficients))


def check():
    h = X + Y + Z
    weights = [5*a + 7*b + 2*c for a, b, c in cycle(X, Y, Z)]
    terms = [a*h + b*b for a, b, c in cycle(X, Y, Z)]
    f = 121*h*prod(weights) - 350*sum(t*b*c for t, (_, b, c) in zip(terms, cycle(*weights)))
    positive("g295", h**8 * f)

    a, b, c = ordered
    q = a*b + b*c + c*a
    s = a+b+c
    r = 4*s**3*(a*a+b*b+c*c)-27*a*b*c*q
    v = a**3+b**3+c**3
    positive("g1779", 4*q*s**3*v**2-r*sum(i**4*(j+k)**2 for i, j, k in cycle(*ordered)), 72)

    # g1779. Compare the order-two terms at (1,1,1+h).
    h = symbols("h")
    t = cycle(1,1,1+h)
    for weight,expected in [(lambda a,b,c:a*a*(b+c),Rational(5,24)),
                            (lambda a,b,c:a**3,Rational(-1,6)),
                            (lambda a,b,c:a*(b+c)*(a+2*b+2*c),Rational(-19,600))]:
        num = sum(Rational(1)*weight(a,b,c)*a/(b+c) for a,b,c in t)
        den = sum(weight(a,b,c)**2 for a,b,c in t)
        gap = num*num/den+27*(1+h)/(4*(3+h)**3)-(2+(1+h)**2)/(3+2*h)
        assert gap.series(h,0,3).removeO() == expected*h*h

    for chart in (ordered, opposite):
        h = sum(chart)
        triples = cycle(*chart)
        # 384 H^8 times the majorant, at t = 9bc/H^2.
        def upper(b, c):
            t = 9*b*c
            d = t-h*h
            return 96*h**8-24*d*h**6+8*d**2*h**4+t*d**2*(4*h*h-2*t)

        positive("g3593", 288*h**10-9*sum(a*b*upper(b, c) for a, b, c in triples), 61)
        weights = [a+4*b+c for a, b, c in triples]
        d = [(3*a*a+h*h)*w**3 for w, (a, b, c) in zip(weights, triples)]
        mass = sum(b*c*w for w, (_, b, c) in zip(weights, triples))
        num = sum(b*c*e*f for (_, b, c), (_, e, f) in zip(triples, cycle(*d)))
        positive("g459", h**6*prod(d)-108*mass**3*num, 250)

    def square(u, v, w):
        return sum((a-b)**2*(u*a+v*b+w*c)**2 for a, b, c in permutations((x, y, z)))/2

    target = x**4+y**4+z**4-x*y*z*(x+y+z)
    for linear, expected in [((0, 3, 1), (4, 3, 1)), ((3, 1, 0), (-4, 4, 2)), ((1, 0, 3), (20, -2, 2))]:
        basis = [square(1, 1, 0), square(2, 1, 1), square(*linear)]
        system = Matrix([[Poly(f, x, y, z).coeff_monomial(m) for f in basis]
                         for m in (x**4, x**3*y, x**2*y**2)])
        solution = system.inv()*Matrix([1, 0, 0])
        if solution*32 != Matrix(expected) or (sum(a*b for a, b in zip(basis, solution))-target).expand():
            raise ValueError("g396")
        print("g396", linear, list(solution))

    # With B=x, the quadratic interpolation reduces the four terms to two pairs.
    d = (1-x)/2
    t = x*x-2*x/3+Rational(1, 3)
    gap = 6-4*(x+d+2*t)*(x/(x+t)+d/(d+t))
    print("g321", gap.factor())
    if (gap - 2*(2-x)*(3*x-2)**2*(4*x*x-x+1)/((3*x*x+x+1)*(6*x*x-7*x+5))).cancel() != 0:
        raise ValueError("g321")


def check_more():
    # g229. Clear the positive factors in the Cauchy bound.
    u, v, k = x, y, z
    s, q = u+v, u*v
    a, b = 1+k*v*v, 1+k*u*u
    den = u*(1+q+u*s)*a*a+v*(1+q+v*s)*b*b
    factor = 1-2*q+2*k*q*(1-q)-3*k*k*q**3
    expected = q*(3-7*q)*(1+k*q)**2+(u-v)**2*factor
    if ((1-q)*s*(u*a+v*b)**2-q*den-s*expected).expand():
        raise ValueError("g229")
    if ((1+q)**2*factor.subs(k, 3/(1+q)) - (1+6*q-3*q**2-35*q**3)).cancel():
        raise ValueError("g229 slope")
    print("g229 decomposition and slope verified")

    # g3158. The only negative term is absorbed by a quadratic in the two gaps.
    for index, chart in enumerate(((X, X+Y, X+Y+Z), (X, X+Y+Z, X+Y))):
        mass = expense = 0
        for a, b, c in cycle(*chart):
            d, e = a*b+c*c, b*c+a*a
            u, v = 4*a+2*b+4*c, 3*a+6*b+c
            mass += 2*a*u+b*v
            expense += (d+e)*u*u+d*v*v
        f = 2*mass*mass-9*expense
        if index == 0:
            if 77**2 >= 4*110*45:
                raise ValueError("g3158 discriminant")
            f -= Y*Y*(110*Y*Y-77*Y*Z+45*Z*Z)
        positive("g3158", f)

    for index, chart in enumerate((ordered, opposite)):
        h, t = prod(chart), sum(chart)
        triples = cycle(*chart)
        linear = [2*a+b+5*c for a, b, c in triples]
        risks = [w*(3*a*a+(b+c)*t) for w, (a, b, c) in zip(linear, triples)]
        m = sum(a*w for a, w in zip(chart, linear))
        positive("g3209", prod(risks)-m*sum(a*d*e for a, (_, d, e) in zip(chart, cycle(*risks))), 52)

        d = [a**3+(a+b)**3 for a, b, _ in triples]
        m = h*sum(a*a*b for a, b, _ in triples)
        f = m*prod(d)-9*h*h*sum(a**3*v*w for a, (_, v, w) in zip(chart, cycle(*d)))
        positive("g4341 first", f, (102, 101)[index])
        positive("g4341 second", t*t*sum(a**4 for a in chart)-9*m, 25)

    for count, gap, lo in [(187, 3*Z, X+4*Z), (169, 3*X+Z, 4*X)]:
        a, b, c = lo+Y+gap, lo+Y, lo
        pairs = ((a, b, 63), (a, c, 0), (b, c, 0))
        h = sum((u*v)**3*(u+v)*(100*u*v+i*(u-v)**2) for u, v, i in pairs)
        positive("g2134", h*h-120000*(a*b*c)**4*(a**6+b**6+c**6), count)

    a, b, c = ordered
    h = a*b+3*a*c+5*b*c
    f = (9*(a+b+c)**2+9*h)**3-729*prod(9*t*t+h for t in ordered)
    positive("g2302", f, 21)


def check_round13():
    from sympy.polys.rings import ring
    from sympy import QQ
    _, i, j, k, l = ring("i,j,k,l", QQ)
    for chart in (ordered, opposite):
        p, q = sum(chart), sum(a*b for a,b,c in cycle(*chart))
        den = [3*p*p*q*(2*a+b) + c*(a*p-q)**2 for a,b,c in cycle(*chart)]
        positive("g3217", prod(den)-3*p*q*q*sum(a*b for a,b,c in cycle(*den)), 123)
        num = cost = 0
        for a,b,c in cycle(*chart):
            u = 3*a*a+b*b+2*c*c
            v = 2*a*a+3*b*b+c*c
            num += 2*a*a*u + a*b*v
            cost += (b*b+c*c+a*c)**2*(2*u*u+v*v)
        positive("g1973", num*num-cost, 42)
    for n, (power, count, least) in enumerate(((0,196,154),(6,695,5),(5,581,5),(0,205,5))):
        vals = [i+j+k+l, j+k+l, k+l, l]
        h = vals.pop(n)
        for a,b,c in (vals, (vals[1], vals[0], vals[2])):
            v = 48*h*h-5*h*sum(vals)-5*sum(t*t for t in vals)
            weights = cost = 0
            for u,w,t in cycle(a,b,c):
                z = u*u+w*w
                weights += z
                cost += z*z*(h*(w+t)**2+4*u*w*t)
            f = (48*h**5*weights**2-v*cost)*(i+j+k)**power
            assert (len(f),min(f.values())) == (count,least)
        print("g1092", n, count, least)
    m = cost = 0
    for a,b,c in cycle(*ordered):
        w = a*(2*a*(b+c)+(b+c)**2+4*b*c)
        m += w*a
        cost += (a*a+b*c)*w*w
    d = prod(a+b for a,b,c in cycle(*ordered))
    positive("g2589", d*m*m+(sum(a**3 for a in ordered)+9*prod(ordered)-3*d)*cost, 63)
    r, t, z = symbols("r t z")
    a = (1-2*r)*(1+r*r*t*t)+4*r*r*t
    b = (1+(1-2*r)*t+r*r*t*t)**2
    u = ((8*b-a*(4+t)**2)/(1-4*r)).cancel()
    v = ((b-a*(1+t)**2)/r).cancel()
    for poly, scale, coeffs in ((u,8,[57600,268800,470848,366480,106807]),
                                (v,2,[57600,187648,204000,74768,841])):
        expr = poly.subs(t,4/(5*(1+r))).subs(r,z/(4+4*z))
        res = (625*(5*z+4)**4*expr/scale).cancel()
        assert Poly(res,z).all_coeffs()[::-1] == coeffs
    print("g2545 threshold polynomials verified")
    d = symbols("d")
    gap = 79*d/84 - d*d/4 - Rational(4,27)
    assert all(gap.subs(d,j) > 0 for j in (Rational(1,6),Rational(2,3)))
    assert Rational(4,9)-Rational(11,28) >= Rational(1,24)
    print("g272 endpoint comparisons verified")


def check_round15():
    from fractions import Fraction as Q
    from sympy import QQ
    from sympy.polys.rings import ring

    def cycle(a,b,c,f):
        return [f(a,b,c),f(b,c,a),f(c,a,b)]

    def gap(i,a,b,c,t):
        u,v,w=t
        S=a+b+c
        A,B,C=cycle(a,b,c,lambda x,y,z:u*x+v*y+w*z)
        if i==2693:
            return 2*S*(a*A+b*B+c*C)**2-3*(a*(3*b*b+c*S)*A*A+b*(3*c*c+a*S)*B*B+c*(3*a*a+b*S)*C*C)
        if i==2805:
            D,E,F=a*a+b*b,b*b+c*c,c*c+a*a
            L,M,N=A*b*c,B*a*c,C*a*b
            return 4*S*(b*L+c*M+a*N)**2*D*E*F-(45*D*E*F-18*(a*a*E*F+b*b*D*F+c*c*D*E))*(a*D*L*L+b*E*M*M+c*F*N*N)
        if i==3499:
            return ((a**4+b*b*c*c)*A+(b**4+c*c*a*a)*B+(c**4+a*a*b*b)*C)**2-2*S*(a**5*(b*b+c*c)*A*A+b**5*(c*c+a*a)*B*B+c**5*(a*a+b*b)*C*C)
        if i==1622:
            h=sum(t)
            def pair(x,y,z):
                L=u*x+v*y+w*z
                return h*L*(x*x+y*z)**2,x*x*(2*L*L+h*h*(y*y+z*z))
            (U,D),(V,E),(W,F)=cycle(a,b,c,pair)
            return U*E*F+V*D*F+W*D*E-S*D*E*F
        if i==1471:
            def pair(x,y,z):
                L=u*x+v*y+w*z+y+z
                M=(x+x+y+z)*L-(y-z)**2
                return x*M*M,4*(x+y)*L*L
            (U,D),(V,E),(W,F)=cycle(a,b,c,pair)
            return (S*S-a*b-b*c-c*a)*D*E*F-U*E*F-V*D*F-W*D*E
        raise ValueError(i)

    def projection968(x,y,u,v,w):
        """Return p,q for the cross-multiplied gap p+q sqrt(2)."""
        t=(x+y)/(1+x*y)
        r=y*t
        U,V,W=[1+h*(1-r) for h in (u,v,w)]
        p=2*x*x*U*U+(y*V+t*W)**2
        q=2*x*(U*(y*V+t*W)-r*(2*U*U+V*V+W*W))
        return p,q

    def gap2922(u,v,t,a,b):
        y=t+2*u
        X=t+2*b*v
        Z=y+2*v+2*a*u
        return X**2*Z**2*y**2-(X**2-2*u*(u+v))*(Z**2-2*v*(u+v))*(y**2+2*u*v)

    def gap3049(a,b,c,r,m,h,n):
        S=a+b+c
        d=n+h*r+m*r*r
        D,E,F=cycle(a,b,c,lambda x,y,z:S+(2*r-1)*x)
        U,V,W=cycle(a,b,c,lambda x,y,z:r*S+(1-r)*x)
        A,B,C=cycle(D,E,F,lambda x,y,z:(d+n)*y+(d-n)*z)
        return d*(2*r+1)*(A*B+B*C+C*A)*U*V*W-r*(U*V+V*W+W*U)*A*B*C

    def charts():
        _,p,q,r,t=ring('p,q,r,t',QQ)
        return ((p+q+r,q+r,r,t),(q+r,p+q+r,r,t))

    m=Q(14,3)
    cases={
     1471: ((m,0,0),((72,Q(12544,9)),(71,1344)),[
        ((0,m,0),(7,2,3),Q(-514662400000,9)),((0,0,m),(2,1,1),Q(-58496000,243))]),
     1622: ((10,2,3),((92,170100),(92,724050)),[
        ((10,1,4),(187,4,3),-4490607309457174438668333),((7,2,1),(6,1,1),-70481250000)]),
     2693: ((3,3,6),((18,18),(18,18)),[
        ((3,1,8),(5,3,1),-6192),((3,4,5),(580,1,282),-3249149820)]),
     2805: ((5,2,3),((123,16),(120,16)),[
        ((7,3,2),(5,2,3),-7445125000),((5,3,1),(5,1,2),-422885600)]),
     3499: ((4,3,8),((63,16),(63,16)),[
        ((3,1,8),(13,12,5),-24545203020),((7,6,10),(3,2,3),-376160)])
    }
    for i,(t,profiles,tests) in cases.items():
        for (a,b,c,_),profile in zip(charts(),profiles):
            F=gap(i,a,b,c,t)
            assert (len(F),min(F.values()))==profile,(i,len(F),min(F.values()))
        for w,pt,expected in tests:
            assert gap(i,*pt,w)==expected<0,(i,w,gap(i,*pt,w))
        print(i,'OK')

    _,h=ring('h',QQ)
    U,V,W=1+4*h,1+h,1+2*h
    assert 4*(1+h)*U**2*(V+W)**2-(2*U**2+V**2+W**2)**2==576*h**5+263*h**4+104*h**3+72*h**2+16*h
    for x,y,u,v,w in [(Q(1,2),Q(2,3),Q(7,2),Q(1,2),0),(Q(3,2),Q(1,2),0,Q(7,2),Q(1,2))]:
        p,q=projection968(x,y,u,v,w)
        assert p>0 and q<0 and p*p<2*q*q
        print(968,'OK',p,q)

    _,u,v,x=ring('u,v,x',QQ)
    y=x+2*u
    z=y+2*v
    Z=z+2*u
    X=x+v
    assert (u+v)*(y*y+2*u*v)-u*z*z==v*(x*x-2*u*(u+v))
    K=(Z*Z-2*v*(u+v))*z*z-4*v*(z+u)*X*X
    assert len(K)==14 and min(K.values())==1
    for k,a,b,expected in [(47,Q(3,5),Q(2,3),-1822233921996497760),(16,Q(3,2),Q(5,12),-3033804314164450)]:
        assert gap2922(10,20*k*k-11,20*k,a,b)==expected<0
    print(2922,'OK')

    for j,(a,b,c,t) in enumerate(charts()):
        F=gap3049(a,b,c,t+1,2,0,3)
        assert len(F)==231 and min(v for v in F.values() if v>0)==32
        neg={k:v for k,v in F.items() if v<0}
        assert neg==({(2,3,0,10):-128} if j==0 else {})
        if j==0:
            assert F[(1,4,0,10)]==160 and F[(3,2,0,10)]==32 and 128**2<4*160*32
    # g3049. Confirm strict positivity on the diagonal and its degree in r.
    _,nu,r=ring("nu,r",QQ)
    d=2*nu**2+3
    assert gap3049(r,r,r,nu,2,0,3)==48*d**3*(nu+1)**2*(2*nu+1)**2*r**5
    for pars in [(1,2,2),(2,2,5)]:
        F=gap3049(200,100,1,100,*pars)
        assert F<0
        print(3049,'OK',F)
    print("Round 15 exact comparisons verified")


def check_round16():
    from sympy.polys.rings import ring
    from sympy import QQ
    from fractions import Fraction as Q
    from itertools import permutations

    def weights(v,t):
        return [sum(p*x for p,x in zip(t,v[i:]+v[:i])) for i in range(len(v))]

    def F158(v,t):
        L=weights(v,t)
        S=sum(v)
        h=sum(t)//4
        return 2*h*S*sum(x*y for x,y in zip(v,L))-sum(x*y**2 for x,y in zip(v[1:]+v[:1],L))-h*h*S**3

    def F122(v,t):
        L=weights(v,t)
        S=sum(v)
        return 2*sum(x*y for x,y in zip(v,L))**2-3*sum(x*(S-x)*y**2 for x,y in zip(v,L))

    def charts(n):
        _,*u=ring(' '.join('abcd'[:n]),QQ)
        for seq in permutations(range(1,n)):
            vals=[sum(u[:n-i]) for i in range(n)]
            v=[0]*n
            for i,x in zip((0,)+seq,vals):
                v[i]=x
            yield seq,v

    def profiles(n,t):
        for seq,v in charts(n):
            F=(F158 if n==4 else F122)(v,t)
            yield len(F),min(F.values())

    def F124(s,t):
        u,v,w,z=t
        return 2*(1+u*s)*(1+v*s)*(1+w*s)*(1+z*s)-s*((u+w-v-z)+(u*w-v*z)*s)**2

    def F110(s,t):
        p,q,r=t
        X=2+(p+1)*s+q*s*s
        Y=2+p*s+r*s*s
        return 16*(1+s)*X*Y-(8+4*s-s*s)*(X*X+(1+s)*Y*Y)

    import sympy as s
    r=s.symbols('r')
    def test15(t,J):
        w=((t+Q(1,2))**2,2*(t+Q(1,2))*(Q(1,2)-t),(Q(1,2)-t)**2)
        return 4*sum(a*x*(20-x)*s.prod(10-y*t for j,y in enumerate(J) if j!=i) for i,(a,x) in enumerate(zip(w,J)))
    assert s.expand(test15(r,(17,-3,13)))==95472*r**4-226352*r**3+105432*r**2+7560*r+400
    assert test15(Q(-1,8),(15,-3,15))==Q(-7125,256)
    assert test15(Q(-1,5),(13,-3,16))==Q(-8946,25)
    assert 7560**2<4*105432*400 and 95472//4-226352//2+105432==16124
    assert all(s.isprime(k) for k in [211,223,229])
    assert pow(2,70,211)==196 and pow(68,3,223)==pow(52,3,229)==2
    assert s.expand(F110(r,(2,6,4))-r**3*(16*r**4+4*r**3+56*r**2-3*r+4))==0
    assert F110(Q(1,4),(2,6,3))==Q(-35,16384) and F110(1,(2,5,5))==-2
    assert list(profiles(3,(3,5,8)))==[(12,9),(12,18)]
    assert F122([30,6,1],(2,6,8))==-1689184 and F122([30,10,1],(3,4,9))==-317092
    H=s.expand(F124(r,(11,10,7,2)))
    assert H==3080*r**4-681*r**3-58*r**2+24*r+2
    def coeffs(f):
        return s.Poly(s.cancel(f),r).all_coeffs()[::-1]
    assert coeffs((1+r)**4*H.subs(r,r/(4*(1+r))))==[2,14,Q(211,8),Q(519,64),Q(369,64)]
    assert coeffs(H.subs(r,r+Q(1,4)))==[Q(369,64),Q(957,16),Q(2345,4),2399,3080]
    x,y=Q(1,4),Q(1,400)
    for u,v,w,z,value in [(12,7,6,3,Q(-1231924776137,1024000000000)),(11,8,6,2,Q(-28719050499,20480000000))]:
        A=(1+u*x)*(1+w*x)*(1+v*y)*(1+z*y)
        B=(1+u*y)*(1+w*y)*(1+v*x)*(1+z*x)
        assert 2*(x+y)*A*B-(A-B)**2==value<0
    def D(n,i,j):
        v=[1+(n-1)*Q(u,20) for u in (0,i,j,20)]
        return n*Q(191,504)-sum((b-a)*(1/a+1/b)/2 for a,b in zip(v,v[1:]))
    assert D(2,3,13)==Q(70453,1275120) and D(3,3,13)==Q(13,19320)
    assert D(3,4,7)==D(3,7,16)==Q(-1,2856)
    n=r+4
    assert coeffs(D(n,3,13)*2520*n*(3*n+17)*(13*n+7))==[948679,2089942,1493801,376328,29874]
    assert list(profiles(4,(9,6,2,3)))==[(16,k) for k in [29,24,29,29,24,29]]
    assert F158([9,3,10,1],(8,7,2,3))==-70 and F158([2,2,1,1],(10,7,2,1))==-30
    def endpoint(t,A,B):
        a,b=[sum(k*t**i for i,k in enumerate(v)) for v in (A,B)]
        return 2*(a+t*t*b)**2-(1+t)*(1+t*t)*(a*a+t*b*b)
    H=4*r**6+4*r**5+17*r**4-6*r**3-10*r**2-10*r+9
    assert s.expand(endpoint(r,(3,5,2),(7,1,2))-(1-r)**2*H)==0
    for u,v in [(0,Q(2,3)),(Q(2,3),1)]:
        c=coeffs((1+r)**6*H.subs(r,(u+v*r)/(1+r)))
        assert len(c)==7 and min(c)==Q(253,729)
    assert endpoint(Q(1,2),(2,7,1),(6,3,1))==Q(-27,256)
    assert endpoint(Q(5,7),(2,2,6),(4,2,4))==Q(-7776,5764801)
    print("Round 16 exact comparisons verified")


def check_round17():
    import sympy as sp

    def cyc(x, y, z):
        return ((x, y, z), (y, z, x), (z, x, y))

    def pr(V):
        return V[0] * V[1] * V[2]

    def F(n, x, y, z, w):
        C = cyc(x, y, z)
        p = x + y + z
        q = x * y + y * z + z * x
        L = [w(a, b, c) for (a, b, c) in C]
        if n == 432:
            return 2 * p * q * sum((a * u for ((a, b, c), u) in zip(C, L))) ** 2 - 27 * x * y * z * sum(((a * a + c * c) * u ** 2 for ((a, b, c), u) in zip(C, L)))
        A = [b + c for (a, b, c) in C]
        Q = pr(A)
        if n == 457:
            return Q * sum((a * u for (a, u) in zip(A, L))) ** 4 - 2 * sum((a * a for a in A)) ** 2 * sum((a * u * u for (a, u) in zip(A, L))) * sum((a * t * u * u for (a, (t, h, j), u) in zip(A, C, L)))

    def lin(v):
        return lambda x, y, z: v[0] * x + v[1] * y + v[2] * z
    (I, J, K) = sp.symbols('i j k')
    (i, j, k) = [sp.Poly(t, I, J, K) for t in (I, J, K)]

    def F4(n, a, b, c, d, w):
        p = a + b + c + d
        if n == 616:
            (u, v, r, s) = w
            C = [(a, b, c, d), (b, c, d, a), (c, d, a, b), (d, a, b, c)]
            L = [u * x + v * y + r * z + s * t for (x, y, z, t) in C]
            D = [L[i] ** 2 * (p - y) * (p - z) * (p - t) for (i, (x, y, z, t)) in enumerate(C)]
            return 64 * D[0] * D[1] * D[2] * D[3] - 27 * (sum(w) * p) ** 2 * sum((y * z * t * D[(i + 1) % 4] * D[(i + 2) % 4] * D[(i + 3) % 4] for (i, (x, y, z, t)) in enumerate(C)))

    def C4(n, w, cyclic=True):
        l = sp.Symbol('l')
        (ii, jj, kk, ll) = [sp.Poly(h, I, J, K, l) for h in (I, J, K, l)]
        R = (ii + jj + kk + ll, jj + kk + ll, kk + ll, ll)
        V = []
        for Y in permutations(R[:3]) if cyclic else [R[:3]]:
            P = F4(n, *Y, ll, w)
            V.append((len(P.coeffs()), min(P.coeffs())))
        return V

    def quad(v):
        return lambda x, y, z: v[0] * x * x + v[1] * x * (y + z) + v[2] * (y * y + z * z) + v[3] * y * z

    def W707(x, y, z, v):
        C = cyc(x, y, z)
        p = x + y + z
        L = [lin(v)(*u) for u in C]
        return 16 * p ** 8 * pr(L) - 729 * sum((a * a * (b + c) ** 4 * e * f for ((a, b, c), (d, e, f)) in zip(C, cyc(*L)))) * sum((b * b * u for ((a, b, c), u) in zip(C, L)))

    def W1255(x, y, z, v):
        p = x * x + y * y + z * z
        r = x * y * z
        C = cyc(x, y, z)
        (m, n, h) = v
        D = [h * (a ** 5 + r * (b * b + c * c)) - m * a * (a * a - b * c) ** 2 - n * r * (b - c) ** 2 for (a, b, c) in C]
        return 3 * pr(D) - h * p * r * sum((b * c for (a, b, c) in cyc(*D)))

    def grade3(func, v):
        return [(len(P.coeffs()), min(P.coeffs())) for P in [func(*X, v) for X in ((i + j + k, j + k, k), (j + k, i + j + k, k))]]

    def H434(x, y, z, w):
        C = cyc(x, y, z)
        A = [y + z for (x, y, z) in C]
        p = x + y + z
        L = [lin(w[0])(x, y, z) for (x, y, z) in C]
        M = [lin(w[1])(x, y, z) for (x, y, z) in C]
        D = [a * l * l + 2 * x * m * m for (a, l, m, (x, y, z)) in zip(A, L, M, C)]
        return 2 * sum((a ** 3 * l * m * e * f for (a, l, m, (d, e, f)) in zip(A, L, M, cyc(*D)))) ** 2 - 3 * p * pr(A) * pr(D) ** 2

    def X432(x, y, z, v):

        def w(a, b, c):
            return a * b + b * c + c * a + [a * a, b * b, c * c, a * b, b * c, c * a][v]
        return F(432, x, y, z, w)

    def R680(x, y, z, v):

        def w(x, y, z):
            p = x + y + z
            return p * p + v[0] * x * x + v[1] * x * (y + z) + v[2] * (y - z) ** 2
        C = cyc(x, y, z)
        A = [y + z for (x, y, z) in C]
        Q = pr(A)
        p = x + y + z
        L = [w(*t) for t in C]
        M = [2 * b * b + 2 * c * c - a * a for (a, b, c) in cyc(*A)]
        return p * (16 * x * y * z + Q) * Q * pr(L) - 2 * x * y * z * sum((b * c * u * (h * r * r + j * v * v) for ((a, b, c), (u, v, r), (d, h, j)) in zip(cyc(*A), cyc(*L), cyc(*M))))

    def W457(x, y, z, v):
        return F(457, x, y, z, quad(v))

    def W616(x, y, z, t, v):
        return F4(616, x, y, z, t, v)

    def check(n, fun, good, count, mins, neg1, neg2):
        if n == 616:
            values = C4(n, good)
            assert values == [(count, mins[0])] * 6, values
        else:
            values = grade3(fun, good)
            assert values == [(count, m) for m in mins], values
        for (v, x, target) in (neg1, neg2):
            actual = fun(*x, v)
            assert actual == target < 0, (n, actual, target)
        print(n, 'OK', flush=True)
    check(432, X432, 3, 46, [8, 2], (4, (1, 1, 2), -1202), (5, (1, 1, 2), -1188))
    check(434, H434, ((1, 2, 0), (0, 1, 2)), 263, [1152, 512], (((1, 2, 0), (2, 0, 1)), (1, 3, 2), -65575446980547168), (((1, 2, 0), (1, 0, 2)), (1, 5, 2), -3155429244139020288))
    check(457, W457, (0, 2, 2, 1), 123, [64, 64], ((0, 1, 2, 2), (1, 1, 2), -7484800), ((0, 2, 1, 2), (1, 1, 2), -13706496))
    check(680, R680, (2, 1, 2), 95, [27, 27], ((1, 2, 2), (1, 1, 6), -947066400), ((2, 2, 3), (1, 1, 8), -1676717280))
    check(707, W707, (2, 4, 3), 75, [384, 384], ((1, 3, 2), (1, 1, 2), -1206909), ((2, 5, 3), (1, 1, 2), -6094800))
    check(1255, W1255, (2, 1, 3), 99, [3, 3], ((1, 1, 2), (1, 1, 3), -55200), ((3, 1, 4), (2, 2, 3), -472560))
    check(616, W616, (1, 2, 3, 2), 1757, [9216], ((2, 2, 3, 1), (1, 2, 1, 2), -57147161477120000), ((1, 2, 4, 1), (1, 2, 1, 2), -57147161477120000))


def check_round18():
    from itertools import product
    from fractions import Fraction
    import sympy as s
    (A, B, C, D0, X) = s.symbols('A B C D X')
    g = s.expand((B - X * A) ** 3 * (D0 - X * C) ** 3)
    assert s.expand(sum((X ** i * g.diff(t) for (i, t) in enumerate((A, B, C, D0))))) == 0
    R = range(3)
    G = list(product(R, R, range(9)))

    def mul(u, v):
        (a, b, c) = u
        (d, e, f) = v
        return ((a + d) % 3, (b + e) % 3, (c + f + 3 * a * e) % 9)

    def cube(x):
        return mul(mul(x, x), x)
    for x in G:
        assert cube(x) == (0, 0, 3 * x[2] % 9)
        for y in G:
            assert mul(cube(x), cube(y)) == cube(mul(x, y))
    for j in (2, 4):
        assert all((sum(((-1) ** ((i + j * h) % 14) for h in R)) % 3 == 0 for i in range(14)))
    for (p, q, c, d, i, j) in ((5, 19, 2, 3, 3, 11), (7, 41, 1, 2, 5, 29)):
        assert (p * p + c, q * q + c) == (d * i * i, d * j * j)
    for r in range(4):
        z = {pow(a, 12 ** r, 11) for a in [3, 4, 5, 9]}
        assert z == {3, 4, 5, 9}
        assert any(((x ** 4 + x * x - 1) % 11 == 0 for x in z))
        assert any(((x ** 4 - x + 1) % 11 == 0 for x in z))
        assert not any(((x ** 4 - x * x + 1) % 11 == 0 for x in z))
    for q in range(2, 8):
        for gaps in product(range(1, 5), repeat=q - 1):
            score = gaps[0] + gaps[-1] + sum(map(min, gaps, gaps[1:]))
            assert score * (q - 1) <= q * sum(gaps)
    for rule in [max, lambda x, y: abs(x - y)]:
        lengths = list(map(Fraction, [4, 1, 1, 1]))
        for _ in range(160):
            scores = [h * rule(lengths[i - 1], lengths[(i + 1) % len(lengths)]) for (i, h) in enumerate(lengths)]
            assert max(scores) == max(scores[1:])
            i = scores.index(max(scores), 1)
            lengths[i:i + 1] = [lengths[i] / 2] * 2
    print('Round 18 finite checks passed.')


def check_round19():
    from sympy import QQ
    from sympy.polys.rings import ring
    _, i,j,k = ring("i,j,k",QQ)
    charts = [(i+j+k,j+k,k),(j+k,i+j+k,k)]

    def verify(name, f, n, lo):
        assert (len(f),min(f.values())) == (n,lo), (name,len(f),min(f.values()))
        print(name,n,lo)

    # t1664. Two variables on the same side of 1.
    for inverted in (False,True):
        p,q = 1+i+j,1+j
        E = [a*a+5*b*b if inverted else 5*a*a+b*b for a,b in [(p,1),(q,1),(1,p*q)]]
        F = prod(E)-2*sum(n*b*c for n,(_,b,c) in zip((p,q,p*q),cycle(*E)))
        if inverted:
            for y,d,n,lo in [(j,1+2*j,42,8),(1+2*j,2,35,493)]:
                G = sum(v*i**a*y**b*d**(8-b) for (a,b,_),v in F.items())
                verify("t1664",G,n,lo)
        else:
            verify("t1664",F,32,8)

    a,b,c = charts[0]
    sides = (b+c,c+a,a+b)
    s = sum(sides)
    q = sum(x*y for x,y,z in cycle(*sides))
    m = sum(x**3 for x in sides)
    v = sum(x*x for x in sides)
    ls = [(2*x+y+z)**2-x*(y+z) for x,y,z in cycle(a,b,c)]
    F = 2*v*q*sum(ls)**2-(9*m+3*s*q)*sum(x*l*l for x,l in zip(sides,ls))
    verify("g391",F,40,96)

    for index,chart in enumerate(charts):
        t = cycle(*chart)
        s = sum(chart)
        w = [x*y+2*y*z+3*z*x for x,y,z in t]
        V = sum(x*l for x,l in zip(chart,w))
        D = sum(x*l*l*(2*s**3+27*y**3) for (x,y,z),l in zip(t,w))
        verify("t1489",18*s**5*V**2-(5*s**3+27*prod(chart))*D,72,(8,72)[index])
        w = [z*(3*x+y+2*z) for x,y,z in t]
        A = sum((4*x-3*y)*l for (x,y,z),l in zip(t,w))**2-5*sum((y*l)**2 for (x,y,z),l in zip(t,w))
        B = 2*sum((y*z*l)**2 for (x,y,z),l in zip(t,w))
        K,T = sum(x**4 for x in chart),sum(x**2 for x in chart)
        verify("g3884",(T*T+3*K)*A+6*T*B,60,(80,112)[index])
        d = [2*y*z*(2*x+y)**2+(y*y+z*z)*(x+2*y)**2 for x,y,z in t]
        Q = sum(x*y for x,y,z in t)
        F = 4*Q*sum((2*x+y)*(x+2*y)*h*g for (x,y,z),(_,h,g) in zip(t,cycle(*d)))-9*prod(d)
        verify("t1505",F,82,(32,128)[index])

    t = cycle(i,j,k)
    L = [(2*y+z)*(x+2*z) for x,y,z in t]
    E = [l*(1+x**3+(y*z)**3) for (x,y,z),l in zip(t,L)]
    F = 9*prod(E)-sum(L)*sum(x*x*(2*y+z)*e*f for (x,y,z),(_,e,f) in zip(t,cycle(*E)))
    G = sum(v*(i+1)**(13-x)*(j+1)**(13-y)*(k+1)**(13-z) for (x,y,z),v in F.items())
    verify("t1349",G,2606,36)

    t = charts[0]
    S,P,Q = sum(t),prod(t),sum(x*y for x,y,z in cycle(*t))
    n,d = sum(x**3 for x in t)+3*P,2*sum(x*x for x in t)
    verify("t1366",(Q*Q-4*P*S)*(P*S*d*d+Q*n*n)+6*P*P*S*n*d,80,1)
    u,w = i,j
    A = (1+u)**2
    B = 63*A**3+81*w*A*A+(9*w-A)**2*(A-2*w)
    for K,profiles in [(1,[(68,16),(68,4096),(70,16)]),(16,[(69,32),(72,103432),(72,256)])]:
        F = (1+2*u-w)*(8*(8+K*(A-w))*A**4+2*w*B)-8*(8+K)*(A-w)*A**4
        for (a,b),profile in zip([(i,1+i),(1+2*i,1+i),(2+i,1)],profiles):
            G = sum(v*a**x*b**(11-x)*j**y*(1+j)**(5-y) for (x,y,_),v in F.items())
            verify("g3046",G,*profile)


def check_round20():
    from fractions import Fraction as Q
    from math import comb

    assert [comb(2*d,d) % 17 for d in (1,4,8)] == [2,2,1]
    assert pow(10,13,53) == 1
    residues = {a*a % 17 for a in range(1,17)}
    for sign in (-1,0,1):
        assert len({(d*((2 if d in residues else 9)+sign)) % 17 for d in range(17)}) == 17

    def energy(seq, weights):
        return sum(sum(w*v for w,v in zip(weights,seq[i:]+seq[:i]))**2 for i in range(5))

    for w,values in [((-1,-2,0,2,1),(38,46)),((-2,-1,0,2,1),(42,44))]:
        assert (energy([-1,0,0,0,2],w),energy([1,-1,0,0,1],w)) == values
    for seq,values in [((1,5,7,12),[Q(73,60),Q(121,84),Q(101,84)]),
                       ((1,6,8,15),[Q(164,161),Q(76,63),Q(57,56)])]:
        a,b,c,d = seq
        def cost(u,v):
            return Q(v-u,v if a+b == 6 else v+u)
        assert [cost(a,b)+cost(c,d),cost(a,c)+cost(b,d),cost(a,d)+cost(b,c)] == values
        assert min(values) == values[2]
        assert d*d+c*c-a*a-b*b < (c+d-a-b)**2

    for seq in ([1,2,3,2],[1,3,1,3,1,3]):
        assert all(sum((seq+seq)[i:i+k]) != len(seq)
                   for i in range(len(seq)) for k in range(1,len(seq)+1))
    for p,A,counts in [(29,[1,4,5,6,7],[2]*5),(53,[8,45,7,15,21,32,38,46],[5,5]+[7]*6)]:
        ts = [i*i if p==29 else i*(i+1)//2 for i in range(1,(p+1)//2)]
        assert [sum(p < 3*(t*x % p) < 2*p for t in ts) for x in A] == counts
    print("Round 20 finite examples verified")


def check_round21():
    from sympy.polys.rings import ring
    from sympy import QQ

    def charts():
        (_, i, j, k) = ring('i,j,k', QQ)
        yield (i + j + k, j + k, k)
        yield (j + k, i + j + k, k)

    def process(key, a, b, c, t):
        p = a + b + c
        q = a * b + b * c + c * a
        r = a * b * c
        rot = [(a, b, c), (b, c, a), (c, a, b)]
        if key == 'g3593':
            M = N = 0
            for (a, b, c) in rot:
                u = t[0] * a * b + t[1] * b * c + t[2] * c * a
                M += b * u
                N += b * (p * p + 3 * b * c) * u * u
            return 12 * r * M * M - (4 * q - p * p) * N
        if key == 'g3158':
            D = []
            N = []
            for (a, b, c) in rot:
                U = t[0] * a + t[1] * b + t[2] * c
                V = t[0] * b + t[1] * c + t[2] * a
                A = a * b + c * c
                B = b * c + a * a
                D += [(A * U * U + B * V * V) * A]
                N += [4 * a * a * U * V * A + b * b * (A * U * U + B * V * V)]
            return 2 * (N[0] * D[1] * D[2] + N[1] * D[0] * D[2] + N[2] * D[0] * D[1]) - 9 * D[0] * D[1] * D[2]
        if key == 'g1471':
            D = []
            N = []
            for (a, b, c) in rot:
                U = t[0] * a + t[1] * b + t[2] * c
                V = t[0] * b + t[1] * c + t[2] * a
                D += [(a + b) * (b + c) ** 2 * U * V]
                N += [a * (a * V + b * U) * (a * (b + c) ** 2 * U + 4 * b * c * c * V)]
            return (p * p - q) * D[0] * D[1] * D[2] - (N[0] * D[1] * D[2] + N[1] * D[0] * D[2] + N[2] * D[0] * D[1])
        if key == 'g1622':
            M = N = P = 0
            for (a, b, c) in rot:
                U = t[0] * a + t[1] * b + t[2] * c
                V = t[3] * a + t[4] * b + t[5] * c
                M += a * a * U + b * c * V
                W = a * a * (U * U + V * V)
                N += W
                P += W * (b * b + c * c)
            return M ** 4 - 2 * p * p * N * P
        if key == 'g3217':
            D = []
            N = []
            for (a, b, c) in rot:
                d = sum(t)
                U = t[0] * a + t[1] * b + t[2] * c
                H = q * q + p * q * b
                D += [(d * H + p * p * a * U) ** 2]
                N += [q * q * (d * d * H + p * p * U * U)]
            return D[0] * D[1] * D[2] - (N[0] * D[1] * D[2] + N[1] * D[0] * D[2] + N[2] * D[0] * D[1])
        if key == 't432':
            V = (a * a - b * b) * (b * b - c * c) * (a * a - c * c)
            D = (a * a + b * b) * (b * b + c * c) * (c * c + a * a)
            M = sum(((t[0] * a + t[1] * b + t[2] * c) * a * (b - c) ** 2 for (a, b, c) in rot))
            return 3 * M * D - 4 * p * p * q * V
        if key == 't707':

            def f(x, y, z):
                return y * x ** 3 + z * y ** 3 + x * z ** 3 + 3 * (x + y + z) * x * y * z
            (x, y, z) = rot[t]
            return f(x + y, x + y, 2 * z) - 16 * f(x, y, z)
        if key == 'g2922':

            def gap(a, b, c):
                return ((a + b - c) * (b + c - a) * (c + a - b)) ** 2 - (a * a + b * b - c * c) * (b * b + c * c - a * a) * (c * c + a * a - b * b)
            (x, y, z) = rot[t]
            return 64 * gap(x, y, z) - gap(x + y, x + y, 2 * z)
    cases = {'g3593': [(2, 1, 0), (0, 2, 1), (1, 0, 2)], 'g3158': [(3, 1, 0), (1, 0, 3), (1, 3, 0)], 'g1471': [(2, 1, 2), (3, 1, 1), (1, 1, 3)], 'g3217': [(1, 1, 0), (1, 0, 1), (1, 3, 0)], 'g1622': [(1, 3, 2, 1, 2, 3), (1, 2, 3, 1, 2, 3), (2, 1, 3, 1, 2, 3)]}
    cases.update({'g2922': [0, 1, 2], 't432': [(1, 1, 4), (1, 4, 1), (4, 1, 1)], 't707': [2, 0, 1]})

    def domains(key):
        (_, i, j, k) = ring('i,j,k', QQ)
        if key == 'g3593':
            yield (i + 2 * j + k, j + k, k)
            yield (2 * i + j + k, i + j + k, k)
            yield (j + k, i + j + k, k)
        elif key in ('t432', 't707', 'g2922'):
            yield (i + j + k, j + k, k)
        else:
            yield from charts()
    checks = {'g3593': ([(49, 1), (50, 15), (47, 4)], [((1, 2, 2), -4512), ((1, 6, 6), -949500)]), 'g3158': ([(176, 162), (174, 18)], [((1, 3, 2), -55555988222), ((6, 1, 6), -24181640760614400)]), 'g1471': ([(158, 16), (158, 16)], [((1, 1, 18), -63922153550295040), ((1, 2, 8), -281586139614000)]), 'g3217': ([(301, 7), (301, 47)], [((1, 1, 7), -9775470613966700544), ((1, 5, 4), -860321152211569001472)]), 'g1622': ([(88, 1), (88, 1)], [((7, 1, 12), -19536855799664), ((1, 14, 10), -77856621810024)]), 'g2922': ([(15, 96)], [((6, 5, 4), -56448), ((12, 11, 5), -1243424)]), 't432': ([(57, 8)], [((7, 3, 1), -5653440), ((35, 4, 1), -21062396364)]), 't707': ([(12, 1)], [((3, 2, 1), -53), ((4, 2, 1), -71)])}
    for k in cases:
        (t, *errs) = cases[k]
        (profiles, negative) = checks[k]
        polys = [process(k, *pt, t) for pt in domains(k)]
        assert [(len(F), min(F.values())) for F in polys] == profiles
        assert min((m for (n, m) in profiles)) > 0
        for (w, (pt, v)) in zip(errs, negative):
            assert process(k, *pt, w) == v < 0, (k, w, pt, process(k, *pt, w))
            if k == 'g2922':
                assert pt[0] ** 2 < pt[1] ** 2 + pt[2] ** 2
        print(k, 'verified', profiles)
    (_, a, b, c) = ring('a,b,c', QQ)
    p = a + b + c
    q = a * b + b * c + c * a
    D = (a * a + b * b) * (b * b + c * c) * (c * c + a * a)
    V = (a * a - b * b) * (b * b - c * c) * (a * a - c * c)
    assert 2 * (a * a * (a * a + b * b) * (b * b + c * c) + b * b * (b * b + c * c) * (c * c + a * a) + c * c * (c * c + a * a) * (a * a + b * b)) == 3 * D - V
    assert p * q - 9 * a * b * c == a * (b - c) ** 2 + b * (c - a) ** 2 + c * (a - b) ** 2

    def f(x, y, z):
        return y * x ** 3 + z * y ** 3 + x * z ** 3 + 3 * (x + y + z) * x * y * z
    assert f(a, b, c) - f(b, a, c) == p * (a - b) * (b - c) * (a - c)
    assert 4 * (2 * a + b) ** 4 - 27 * f(a, b, a) == (a - b) ** 2 * (37 * a * a + 13 * a * b + 4 * b * b)
    assert (2 * a - b) ** 2 * b ** 4 - (2 * a * a - b * b) * b ** 4 == 2 * b ** 4 * (a - b) ** 2
    print('Auxiliary identities verified')
    from fractions import Fraction as Q

    def direct(key, pt, t):
        (a, b, c) = map(Q, pt)
        (p, q, r) = (a + b + c, a * b + b * c + c * a, a * b * c)
        S = M = N = P = 0
        for (a, b, c) in [(a, b, c), (b, c, a), (c, a, b)]:
            (u, v, w) = t[:3]
            U = u * a + v * b + w * c
            V = u * b + v * c + w * a
            if key == 'g3593':
                U = u * a * b + v * b * c + w * c * a
                M += b * U
                N += b * (p * p + 3 * b * c) * U ** 2
            elif key == 'g3158':
                A = a * b + c * c
                B = b * c + a * a
                S += 4 * a * a / (A * U / V + B * V / U) + b * b / A
            elif key == 'g1471':
                h = 2 * b * c / (b + c)
                T = b * U / V
                S += a * (a + T) * (a + h * h / T) / (a + b)
            elif key == 'g3217':
                (x, y, T) = (p * a / q, p * b / q, p * U / (q * sum(t)))
                S += (T * T + y + 1) / (x * T + y + 1) ** 2
            elif key == 'g1622':
                V = t[3] * a + t[4] * b + t[5] * c
                W = a * a * (U * U + V * V)
                M += a * a * U + b * c * V
                N += W
                P += 2 * W * (b * b + c * c)
            elif key == 't432':
                S += a * (b - c) ** 2 * U / (4 * p)
                M += 2 * a * a / (a * a + c * c)
        if key == 'g3593':
            return Q(3, 4) - (3 * q - 9 * r * M * M / N) / (p * p)
        if key == 'g3158':
            return S - Q(9, 2)
        if key == 'g1471':
            return p * p - q - S
        if key == 'g3217':
            return 1 - S
        if key == 'g1622':
            return M ** 4 - p * p * N * P
        if key == 't432':
            return 3 * S - p * q * (3 - M)
    for k in ('g3593', 'g3158', 'g1471', 'g3217', 'g1622', 't432'):
        for (t, (pt, _)) in zip(cases[k][1:], checks[k][1]):
            assert direct(k, pt, t) < 0 <= direct(k, pt, cases[k][0])
    print('Rational bounds verified before clearing denominators')


def check_round22():
    from fractions import Fraction as Q
    from sympy import discriminant, QQ
    from sympy.polys.rings import ring

    u,v,w = symbols("u v w")
    x,y = w+u+v,w+u
    H = u*u+u*v+v*v
    F = x*y*w*H-(4*y*w-(w-v)**2)*u*v*(u+v)
    expected = 4*u*v*(u+v)*H*(u**3-3*u*u*v-6*u*v*v-v**3)*(u**3+u*u*v-2*u*v*v-v**3)**2
    assert (discriminant(F,w)-expected).expand() == 0
    assert discriminant(F.subs({v:2,w:3}),u) == 559054704
    assert discriminant(F.subs({u:1,w:1}),v) == 788

    def projected(a,b,c,index):
        s,q,r = a+b+c,a*b+b*c+c*a,a*b*c
        P,E = [],[]
        for x,y,z in cycle(a,b,c):
            n,d = [(4*x*x+2*x*(y+z)+2*y*z,2*x+y+z),(4*x*(y+z)+2*y*z,2*x+y+z),
                   (3*x*x+2*y*z,y+z)][index]
            P.append(2*x*(n*n-y*z*d*d)+2*y*z*n*d)
            E.append(n*n+y*z*d*d)
        m = sum(u*v*w for u,(_,v,w) in zip(P,cycle(*E)))
        return m,q*s*s*m*m-(5*s*q-12*r)**2*prod(E)**2

    _,i,j,k = ring("i,j,k",QQ)
    M,G = projected(i+j+k,j+k,k,0)
    assert (len(M),min(M.values()),len(G),min(G.values())) == (101,32,476,1024)
    assert projected(3,3,1,1)[1] == -68289891437514105815040
    assert projected(2,1,1,2)[1] == -20633001144320

    def gap(index):
        value = 0
        for a,b,c in cycle(2,1,1):
            L = [a+b,Q(a+b+2*c,2),Q(4*a*b,a+b)][index]
            B = c*(a+b)
            value += Q(a*b*(L*L-B)+2*L*B,L*L+B)
        return 12+4*value-40

    assert [gap(j) for j in range(3)] == [0,Q(-232,481),Q(-76,91)]
    points = [(1,0),(0,1),(1,1)]
    for _ in range(8):
        points = [(b,t*(b-a)) for a,b in points for t in (Q(5,11),Q(3,5))]
    assert max(max(abs(a),abs(b),abs(a-b)) for a,b in points) == Q(11016,75625)
    assert Q(11016,75625)**10 * 10**8 < 1
    for word,value in [("RRRRR",Q(1143,3125)),("RRRRRRLRRR",Q(213192,1953125))]:
        a,b = 0,1
        for letter in word:
            a,b = b,(Q(5,11) if letter=="L" else Q(3,5))*(b-a)
        assert max(abs(a),abs(b),abs(a-b)) == value
        assert value**10 * 10**len(word) > 1
    rest = [-1]*673 + [Q(1,2)]*1345 + [Q(-1,2)]
    assert len(rest) == 2019 and sum(rest) == -1
    assert 1+sum(x*x for x in rest) == Q(2021,2)
    assert Q(2021,2020) < Q(2020,2019)
    print("Round 22 exact comparisons verified")


def check_round23():
    import sympy as S
    (u, v, t) = S.symbols('u v t')

    def E(x, y, z):
        return x * x * y * (x - y) + y * y * z * (y - z) + z * z * x * (z - x)
    (x, y, z) = (t + v, t + v + u, t + u + v + v)
    assert S.expand(E(x, y, z) - t * t * (u * u + u * v + v * v) - t * (u ** 3 + 2 * u * u * v + 3 * u * v * v + 3 * v ** 3) - 2 * u * v ** 3 - 2 * v ** 4) == 0
    assert S.expand(E(x, z, y) - E(x, y, z) - u * v * (u + v) * (3 * t + 2 * u + 4 * v)) == 0
    assert [E(*p) for p in [(2, 6, 7), (3, 7, 7), (3, 6, 6)]] == [142, 336, 162]
    for (board, i, j, c, d) in [('010101 111000 101001 010011 001110 100110', 1, 2, 1, 5), ('0011 1100 1010 0101', 1, 0, 1, 3)]:
        b = board.split()
        assert all((r.count('1') == len(b) // 2 for r in b + list(zip(*b))))
        assert b[j][c] + b[j][d] == '01'
        assert [h for (h, r) in enumerate(b) if r[c] + r[d] == '10'] == [i]
    X = S.symbols('X')
    P = X ** 2 + X
    for (prime, Y) in [(2, P - (X ** 2 + 3 * X + 2)), (3, (P + 1) ** 2 - (2 * P + 2) ** 2)]:
        assert S.Poly(Y, X, modulus=prime).is_zero
    print("Round 23 finite examples checked")


def check_added_combinatorics():
    """Q51 and Q55. Enumerate the orbits and all tie-breaking paths."""
    from functools import lru_cache
    from fractions import Fraction
    from itertools import combinations
    from math import gcd
    triples = set(combinations(range(6), 3))
    pairs = list(combinations(range(6), 2))

    def designs(second):
        unseen = triples.copy()
        orbits = []
        while unseen:
            orbit = {min(unseen)}
            while True:
                step = {tuple(sorted(perm[v] for v in t)) for t in orbit
                        for perm in ((1, 0, 3, 2, 4, 5), second)}
                if not step - orbit:
                    break
                orbit |= step
            orbits.append(orbit)
            unseen -= orbit
        good = []
        for mask in range(1 << len(orbits)):
            family = set().union(*(s for i, s in enumerate(orbits) if (mask >> i) & 1))
            if len(family) == 10 and all(sum(x in t and y in t for t in family) == 2
                                         for x, y in pairs):
                assert all(sum(x not in t and y not in t for t in family) == 2 for x, y in pairs)
                good.append(family)
        return good

    assert not designs((2, 3, 0, 1, 4, 5))
    witness = {tuple(map(int, t)) for t in "014 015 023 024 035 123 125 134 245 345".split()}
    assert witness in designs((3, 4, 2, 0, 1, 5))
    assert not designs((1, 0, 4, 3, 2, 5))

    start = frozenset(range(1, 17))

    def best(vertices, rule):
        adjacent = {i: {j for j in vertices if i != j and gcd(i, j) > 1} for i in vertices}
        degree = {i: len(n) for i, n in adjacent.items()}
        value = {}
        for i, neighbors in adjacent.items():
            if not neighbors:
                continue
            total = sum(degree[j] for j in neighbors)
            value[i] = (Fraction(total, degree[i]), sum(Fraction(1, degree[j]) for j in neighbors),
                        total)[rule]
        return {i: v for i, v in value.items() if v == max(value.values())}

    @lru_cache(None)
    def minimum(vertices, rule):
        choices = best(vertices, rule)
        if not choices:
            return len(vertices)
        return min(minimum(vertices - {i}, rule) for i in choices)

    minima = [minimum(start, r) for r in range(3)]
    assert [n >= 7 for n in minima] == [False, True, False]
    for rule, path, scores in [(2, [6, 12, 10, 2, 4, 3, 8, 5], [69, 50, 32, 17, 10, 5, 5, 2]),
                               (0, [2, 4, 8, 16], [Fraction(58, 7), Fraction(45, 6),
                                                   Fraction(34, 5), Fraction(25, 4)])]:
        remaining = start
        for v, score in zip(path, scores):
            assert best(remaining, rule)[v] == score
            remaining -= {v}
    print("Q51 orbit families verified. Q55 minimum survivors", minima)


def check_added_algebra():
    """Q52, Q53, Q54. Verify sharp p-adic obstructions, matrices and energy derivatives."""
    from sympy import cancel, diff
    schedules = ["PBPPBBPBPP", "PPBPBPBPBP", "PBPPBPBPBP"]

    def run(schedule):
        # Compute exactly modulo 11^37, tracking certified universal lower bounds separately.
        modulus = 11**37
        f, g, r, s, h = 1, 1, 2, -12, 12
        i, j = 1, 1
        for action in schedule:
            e, d = (h - f*g) % modulus, (1 - r*f - s*g) % modulus
            if action == "P":
                f, g = (f + s*e) % modulus, (g + r*e) % modulus
                i, j = i + min(i, j), min(i, j)
            else:
                r, s = ((1+d)*r) % modulus, ((1+d)*s) % modulus
                j *= 2
            assert (h-f*g) % 11**i == (1-r*f-s*g) % 11**j == 0
        return i, (h-f*g) % 11**(i+1)

    results = [run(s) for s in schedules]
    assert [v for v, _ in results] == [36, 33, 34]
    assert all(remainder != 0 for _, remainder in results[1:])

    a = Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
    b = Matrix([[0, 1, 0], [0, 0, 0], [1, 0, 0]])
    for m in (a, b):
        assert m.rank() == 2 and (m**3).is_zero_matrix
    assert ((a*b)**2).is_zero_matrix and (b*a)**2 == Matrix([[0, 1, 0], [0, 0, 0], [0, 0, 0]])

    u, v, t, c, d = symbols("u v t c d")
    energy = t*(u**2 + v**2) + u*v + (c*u**2 + d*v**2)/t
    dt = diff(energy, t) + v*diff(energy, u) - (u+v/t)*diff(energy, v)
    assert cancel(dt - (2*c-2*d-1)*u*v/t + (c*u**2+3*d*v**2)/t**2) == 0
    assert cancel(4*t**2*dt.subs({c: Rational(3, 4), d: Rational(1, 4)}) + 3*(u**2+v**2)) == 0
    assert cancel(4*t**2*dt.subs({c: Rational(1, 4), d: Rational(-1, 4), u: 0, v: 1})) == 3
    assert cancel(4*t**2*dt.subs({c: Rational(1, 4), d: Rational(3, 4), u: 1, v: -1}) - 8*t + 10) == 0
    print("Q52, Q53 and Q54 verified")


def check_added_examples():
    """Verify the finite calculations used in Q56 to Q60."""
    from itertools import product
    from math import gcd, isqrt
    from sympy import isprime, primefactors

    # Q56. All pairs in the nonabelian 81-element example.
    elements = list(product(range(3), range(3), range(9)))

    def mul(g, h):
        a, b, c = g
        x, y, z = h
        return ((a+x) % 3, (b+y) % 3, (c+z+3*a*y) % 9)

    def cube(g):
        return mul(g, mul(g, g))

    assert all(cube(g) == (0, 0, 3*g[2] % 9) for g in elements)
    assert all(cube(mul(g, h)) == mul(cube(g), cube(h)) for g in elements for h in elements)
    commutator = mul(mul((1, 0, 0), (0, 1, 0)), mul((2, 0, 0), (0, 2, 0)))
    assert commutator == (0, 0, (-6) % 9)
    assert 30*29//2 == 435 and all(30 % k == 0 for k in (1, 2, 3, 5))

    # Q57. The moving roots in F_11.
    fifth = {3, 4, 5, 9}
    assert {pow(t, 12, 11) for t in fifth} == fifth
    assert all(pow(t, 5, 11) == 1 for t in fifth)
    assert (5**4+5**2-1) % 11 == (4**4-4+1) % 11 == 0
    assert Poly((x**4-x**2+1)*(x**2+1)-(x**6+1), x).is_zero

    # Q58. Exercise the bit construction on coordinates with many divisibility relations.
    assigned = {i: i % 4 for i in range(1, 25)}
    primes = iter(p for p in range(25, 251) if isprime(p))
    positions = {i*next(primes) for i, count in assigned.items() for _ in range(count)}
    assert len(positions) == sum(assigned.values())
    for i, count in assigned.items():
        assert sum(m % i == 0 and len(primefactors(m//i)) == 1 for m in positions) == count

    def squarefree(k):
        return all(k % (i*i) != 0 for i in range(2, isqrt(k)+1))

    for s in range(1, 501):
        if squarefree(s):
            assert squarefree(2*s) or (s % 2 == 0 and squarefree(s//2))
        assert isqrt(4*s*s) == 2*s

    # Q59. The local assignment is intentionally not a global solution.
    f = {5: 12, 6: 4, 12: 3, 11: 20, 20: 2, 4: 8, 3: 18}
    assert [j for j in (5, f[5]) if f[j] < j] == [12]
    assert all(f[f[j-1]] < f[j] < j for j in (6, 12))
    assert [(f[i]+f[i-1], f[i]+f[f[i]], f[i]+f[f[i-1]]) for i in (6, 12)] == [(16, 12, 7), (23, 21, 5)]

    # Q60. Count evaluation points by the possible exact orders of roots of unity.
    def distinct(orders, p):
        return sum(sum(gcd(a, d) == 1 for a in range(1, d+1))
                   for d in range(1, max(orders)+1)
                   if (not p or d % p) and any(n % d == 0 for n in orders))

    assert [distinct((6, 16, 21), p) for p in (2, 3, 7, 0)] == [21, 22, 20, 38]
    assert distinct((9, 10, 24), 2) == 13 and distinct((10, 12, 21), 3) == 18
    print("Q56 to Q60 finite calculations verified")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to keep certificate assertions active")
    check()
    check_more()
    check_round13()
    check_round15()
    check_round16()
    check_round17()
    check_round18()
    check_round19()
    check_round20()
    check_round21()
    check_round22()
    check_round23()
    check_added_combinatorics()
    check_added_algebra()
    check_added_examples()
    print("All symbolic and finite checks passed.")
