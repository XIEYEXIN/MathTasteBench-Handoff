"""Replay exact polynomial certificates for the Lean extension and finite paper checks.

Use the same variables, term orders and denominators as each preference_evidence.
All expansions are over Z. This is a check of the computations, not a Lean kernel check.
"""
from itertools import permutations, product
from math import prod

from sympy import Matrix, Rational, ZZ, symbols
from sympy.polys.rings import ring


def cycle(a, b, c):
    return (a, b, c), (b, c, a), (c, a, b)


def cross(numerators, denominators):
    return sum(n*y*z for n, (_, y, z) in zip(numerators, cycle(*denominators)))


def gap(key, a, b, c, t, exponent=4):
    """Return the numerator of the comparison after clearing positive factors."""
    s, q, r = a+b+c, a*b+b*c+c*a, a*b*c
    S, cubes = s*s-2*q, a**3+b**3+c**3
    if key == "g853":
        x, y, z = t
        L = 9*((x*S+y*q)*s+3*z*r)
        J = (3*x+3*y+z)*s*s
        return L*J*(15*r*s+S*S)-9*r*(3*S*J*J+L*L)
    H = s*(s-2*a)*(s-2*b)*(s-2*c)
    m = w = 0
    N, D = [], []
    for a, b, c in cycle(a, b, c):
        if len(t) == 3:
            basis = a, b, c
        elif len(t) == 4:
            basis = a*a, b*b+c*c, a*(b+c), b*c
        else:
            basis = a*a, b*b, c*c, a*b, b*c, c*a
        v = sum(x*y for x, y in zip(t, basis))
        if key == "g1965":
            h = sum(t)
            A = a*(a+b)*h*h+2*v*v
            N.append(a*A)
            D.append(s*A+6*a*(a+b)*v*h)
        elif key == "g223":
            m += a*v
            w += (a*a+b*c)*v*v
        elif key == "g2684":
            m += v
            w += (a**3+b**3)*v*v
        elif key == "g3207":
            m += v
            w += (b+c)**2*v*v
        elif key == "t1170":
            m += a*(2*a+b)*v
            w += a*(2*a+b)*(a+2*b+3*c)**2*v*v
        elif key in ("g1956", "g565"):
            M = 2*b*b+2*c*c-a*a
            m += v
            N.append(H*(b+c)**2 if key == "g565" else a*a*M*H)
            D.append(4*b*b*c*c*M*v if key == "g565" else v)
        elif key == "g2851":
            m += v
            w += (a*a+b*c)*v*v
            D.append((b+c)**2)
        elif key == "g1357":
            m += v
            w += v*v*(s**4 + (3*a)**exponent*s**(4-exponent)+27*s*r)
        elif key == "g2719":
            J, L, E = sum(t)*s, 3*v, b*b+c*a
            N.append(3*L**4*E+a*(a+b)*J**4)
            D.append(L**3*E*J)
        elif key == "g2734":
            h, A, B = sum(t), 9*v, (2*a+b)*(2*s*s+9*a*b)
            N.append(2*a*A*h)
            D.append(h*h*a*B+A*A)
        elif key == "g1418":
            A, B = sum(t)*a, v
            N.append(45*A*a**4*B**4)
            D.append(A**5*q*(b*b+b*c+c*c)+36*a**4*B**5)
        else:
            raise ValueError(key)
    if key == "g1965":
        return prod(D)-2*cross(N, D)
    if key == "g223":
        return 6*cubes*m*m-s**3*w
    if key == "g2684":
        return (4*S-2*q)*s*m*m-27*w
    if key == "g3207":
        return 4*q*m*m-9*w
    if key == "t1170":
        return 4*m*m-w
    if key == "g565":
        return 9*prod(D)-m*cross(N, D)
    if key == "g1956":
        return (H+2*r*s)**2*prod(D)-m*cross(N, D)
    if key == "g2851":
        return 3*S*m*m*prod(D)-2*s*s*w*sum(y*z for _, y, z in cycle(*D))
    if key == "g1357":
        return s**4*m*m-w
    if key == "g2719":
        return 2*(s*q-3*r)*prod(D)-r*cross(N, D)
    if key == "g2734":
        return 3*S*cross(N, D)-s*prod(D)
    return cross(N, D)-3*prod(D)


def sides(x, y, z):
    return y+z, z+x, x+y


def stats(poly):
    return len(poly), int(min(poly.values()))


def three_variable_checks():
    # Each row gives the accepted parameters, expansion statistics and two failures.
    cases = {
        "g223": ((1,1,0,0,1,0), (52,5), [
            ((1,0,2,0,1,0),(23,1,14),-46696816504), ((1,1,0,0,2,0),(14,11,1),-1568189416)]),
        "g2684": ((0,0,1,1,0,0), (31,4), [
            ((0,0,1,0,1,1),(6,1,6),-490100), ((0,0,1,2,0,0),(1,2,2),-3596)]),
        "g1965": ((3,5,2), (52,24800), [
            ((2,5,1),(5,2,3),-74072002560), ((3,2,5),(2,1,1),-178176000)]),
        "g3207": ((2,0,0,2,1,2), (22,16), [
            ((1,0,0,3,1,3),(2,1,1),-112), ((6,1,1,1,0,1),(23,1,1),-80773792)]),
        "t1170": ((1,1,0,1,0,0), (42,14), [
            ((1,0,1,0,0,1),(2,1,2),-48), ((0,1,1,0,1,0),(2,1,1),-3897)]),
        "g1956": ((1,0,0,2,0,2), (109,576), [
            ((2,0,0,1,0,1),(3,1,3),-1436400), ((0,0,0,3,1,3),(11,1,11),-556825979600)]),
        "g565": ((2,0,0,1,1,1), (310,20736), [
            ((1,0,0,1,1,1),(3,2,2),-3665958912000), ((1,0,0,1,2,1),(2,1,2),-565125120)]),
        "g2851": ((1,2,0,-1), (87,216), [
            ((1,2,-1,-2),sides(3,2,3),-393050592), ((1,2,2,1),sides(15,1,15),-145404445558579200)]),
        "g1357": ((0,1,1,0,2,0), (42,2), [
            ((0,1,2,0,2,0),(2,1,2),-4784), ((0,0,1,0,4,0),(2,1,2),-1500)]),
        "g2719": ((2,1,3), [(243,918330048),(243,1836660096)], [
            ((2,3,3),(1,5000,10),None), ((2,5,1),(1,5000,10),None)]),
        "g2734": ((1,0,1,1,0,0), [(98,65610),(101,65610)], [
            ((1,1,0,0,2,0),(38,30,1),-656757288169650365861520), ((1,2,0,0,1,0),(4,1,4),-81650565006912)]),
        "g1418": ((3,2,3), (287,29386561536), [
            ((2,5,4),(49,1,44),None), ((3,5,3),(9,1,9),None)]),
        "g853": ((2,-1,1), (52,72), [
            ((5,-1,-4),(2,1,1),-71712), ((3,-2,1),(2,1,1),-17928)]),
    }
    _, i, j, h = ring("i,j,h", ZZ)
    for key, (winner, expected, failures) in cases.items():
        charts = [(i+j+h,j+h,h), (j+h,i+j+h,h)]
        if key in {"g1956", "g565", "g2851"}:
            charts = [sides(*x) for x in charts]
        for exponent in (range(1,5) if key == "g1357" else [4]):
            got = [stats(gap(key, *x, winner, exponent)) for x in charts]
            assert got == (expected if isinstance(expected, list) else [expected]*2), (key, got)
        for t, point, target in failures:
            value = gap(key, *point, t)
            assert value < 0 and (target is None or value == target), (key, value)
    print("Verified", len(cases), "three-variable polynomial tests")

def higher_dimensional_checks():
    def powers(V, weights):
        s = sum(V[:3])
        m = w = 0
        for (a,b,c), (x,y,z) in zip(cycle(*V[:3]), cycle(*V[3:])):
            L = sum(i*j for i,j in zip(weights, (a,b,c)))
            U = a*x
            m += a*U*L
            w += L*L*U*(a*U+s*(b*y+c*z))
        return 7*m*m-s*w

    _, a,b,c,x,y,z = ring("a,b,c,x,y,z", ZZ)
    charts = [(a+b+c,b+c,c,x+y+z,y+z,z), (b+c,a+b+c,c,y+z,x+y+z,z)]
    assert [stats(powers(v, (1,0,2))) for v in charts] == [(163,5),(163,6)]
    assert powers((1,1,4,1,1,1), (0,1,2)) == -27
    assert powers((1,12,5,1,1,1), (1,0,5)) == -338567

    def four(V, i, j, k):
        a,b,c,d = V
        gap = 4*(a+b)*(b+c)*(c+d)*(d+a)
        for t in range(4):
            v = V[t:]+V[:t]
            gap -= 2*v[i]*v[j]*(2*v[0]+v[1]+v[2])*(v[k]+v[(k+1)%4])
        return gap

    _, i,j,k,h = ring("i,j,k,h", ZZ)
    perms = permutations((i+j+k+h,j+k+h,k+h))
    results = [stats(four(v+(h,), 2,3,0)*(i+j+k)**p) for v,p in zip(perms, (0,0,1,0,1,0))]
    assert results == [(23,2),(27,4),(38,2),(27,4),(38,2),(23,2)]
    assert four((1,1,4,3), 1,2,3) == -8
    assert four((1,1,1,2), 1,3,0) == -4
    print("Verified g3967 and g4342")


def paper_checks():
    trees = set()
    for z,v,a in product("rav", "zra", "vr"):
        parent = dict(z=z, v=v, a=a, r="r")
        if all(parent[parent[parent[t]]] == "r" for t in "zva"):
            trees.add(z+v+a)
    listing = "rzv rzr rar var aar azr arr rrr rrv arv vrv vrr".split()
    assert set(listing) == trees and len(trees) == 12
    assert all(sum(x != y for x,y in zip(a,b)) == 1 for a,b in zip(listing,listing[1:]))
    assert {t for t in trees if t[1] == "r" and (t[0]=="v" or t[::2]=="av")} == set(listing[-3:])

    z = symbols("z")
    a, g = z**4, z+z**2+z**3
    b, r = a*g, Rational(128,253)
    for d in (a,b,g):
        residual = ((1-g)-(1-d)*(1+a)*(1+b)).expand()
        lower = 1-d.subs(z,r)+sum(min(0,residual.coeff(z,i))*r**i for i in range(18))
        assert (lower > 0) == (d == g)

    base = ["1001010","0011110","0111110","1100110","1101000","1010100","0110011","1001011"]
    for last, det, d, v in [("11001010",12,6,[3,1,2,1,1,1,1,1]),
                            ("11001000",10,10,[5,2,4,1,1,2,2,2]),
                            ("11001100",8,8,[3,2,2,1,1,2,2,2])]:
        matrix = Matrix([list(map(int,row+bit)) for row,bit in zip(base,last)])
        assert abs(matrix.det()) == det and matrix*Matrix(v) == Matrix([d]*8)
        assert (51 % d > 102 % d) == (d == 6)

    w = list(map(int, "0123420134"))
    p = Rational(21,100)
    x = [Rational(n,1000) for n in [460,390,345,345,321]]
    assert all(x[c] >= p/(1-x[w[i-1]])**(1+(i==0)) for i,c in enumerate(w))
    assert max(p/(1-max(x))**2, p/(1-x[w[-1]])**3) <= Rational(74,100)
    L = 100000
    for word in ["0123420314","0123421034"]:
        w = list(map(int, word))
        x = [0]*5
        for _ in range(33):
            assert max(x) < L
            y = [0]*5
            for i,c in enumerate(w):
                h = 1 + (i==0)
                y[c] = max(y[c], 21*L**(h+1)//(100*(L-x[w[i-1]])**h))
            x = y
        assert x == [199638,290255,118090,290255,118090]
    print("Verified the tree listing, overlap bounds, binary blocks and pooled recursions")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to keep certificate assertions active")
    three_variable_checks()
    higher_dimensional_checks()
    paper_checks()
