"""Exact finite checks for the algebraic certificates in rounds 4 and 11. Requires SymPy."""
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


if __name__ == "__main__":
    check()
    check_more()
