"""Replay exact polynomial certificates for the Lean extension and finite paper checks.

Use the same variables, term orders and denominators as each preference_evidence.
The computations use exact integers and rationals. Lean kernel checking is separate.
"""
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, prod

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


def triangle_checks():
    """Check the four r31 substitutions, including both orientations."""
    def residual(key, xyz, weights):
        x, y, z = xyz
        a, b, c = sides(x, y, z)
        s, q, r = a+b+c, a*b+b*c+c*a, a*b*c
        S = s*s-2*q
        U, N, D, M = [], [], [], []
        for i, j, k in cycle(a, b, c):
            if key == "g3210":
                basis = (i*i, j*j+k*k, i*(j+k), j*k)
            elif key == "g572":
                basis = (i*i, i*j, j*k, k*i)
            else:
                basis = (i, j, k)
            u = sum(v*w for v,w in zip(basis, weights))
            U.append(u*j*k if key == "g3031" else u)
            M.append(2*j*j+2*k*k-i*i)
            N.append(j*k*((j+k)**2-i*i))
            D.append((j+k)**2)
        if key == "g2230":
            H = x*y+y*z+x*z
            return (8*H**2*cross((a,b,c), xyz)*prod(U)
                    - 3*r*x*y*z*sum(U)*cross((a,b,c), U))
        if key == "g3031":
            return (3*(2*q-S)*prod(D)*prod(U)
                    - 2*sum(n*(v+w)*e*v*f*w for n,(_,e,f),(_,v,w)
                            in zip(N, cycle(*D), cycle(*U))))
        if key == "g572":
            m = sum(n*u for n,u in zip(N,U))
            w = sum(n*d*u*u for n,d,u in zip(N,D,U))
            return (a+b)*(b+c)*(c+a)*m*m-2*r*s*s*w
        assert key == "g3210"
        return 2*S*s*s*prod(U)-s*sum(i*(B*w*w+C*v*v)*u for i,(u,v,w),(_,B,C)
                                     in zip((a,b,c), cycle(*U), cycle(*M)))

    examples = {
        "g2230": ((0,3,1), (55,96), [
            ((1,0,4),(1,1,27),-12183575040), ((0,4,1),(1,1,18),-7543316160)]),
        "g3031": ((2,1,1), (162,48), [
            ((3,1,1),(1,1,3),-1358954496), ((2,1,2),(1,13,3),-3005763820506316800)]),
        "g572": ((1,0,1,0), (131,32), [
            ((0,1,0,1),(1,2,2),-49766400), ((1,1,1,0),(1,2,2),-383940000)]),
        "g3210": ((2,4,-1,2), (62,1000), [
            ((1,5,-2,-2),(2,2,3),-16128000), ((0,4,-1,-2),(1,1,2),-345600)]),
    }
    _, i, j, h = ring("i,j,h", ZZ)
    for key, (winner, target, failures) in examples.items():
        for xyz in ((i+j+h,j+h,h), (j+h,i+j+h,h)):
            assert stats(residual(key, xyz, winner)) == target, key
        for plan, xyz, expected in failures:
            assert residual(key, xyz, plan) == expected < 0, key
    print("Verified four additional triangle tests in r31")


def lean_discrete_checks():
    # Q12 in the 40-item booklet. The 256 positive sets must be intersecting.
    def score(mask, k):
        x = [2*((mask >> j) & 1)-1 for j in range(9)]*2
        return sum(x[i]*(4+x[i+1]*(x[i+2]+x[i+k])) for i in range(9))

    for k in (3,4,5):
        chosen = [m for m in range(512) if score(m,k) > 0]
        assert len(chosen) == 256
        assert all(x & y for x in chosen for y in chosen) == (k == 3)

    # Q15. Direct digit transitions independently reproduce the recurrence.
    for assignment in [(1,3,5),(1,3,7),(1,5,7)]:
        required = [assignment[0],assignment[1],assignment[1],assignment[2]]
        state = [[0]*8 for _ in range(4)]
        state[0][0] = 1
        for _ in range(9):
            row = [[0]*8 for _ in range(4)]
            for j,k,w in product(range(4),range(8),range(1,10)):
                nxt = j+int(w == required[j])
                if nxt < 4:
                    row[nxt][(k+w)%8] += state[j][k]
            state = row
        if assignment == (1,3,7):
            assert all(c%8 == 0 for r in state for c in r)
        else:
            assert [sum(col)%8 for col in zip(*state)] == [0,0,0,4]*2

    # Q23. After stripping and the deletion argument, only 3431 words remain.
    def excess(word, costs):
        return sum(4-(costs[j-i-2] if 2 <= j-i <= 9 else 0)
                   for i,x in enumerate(word) if x == "0"
                   for j,y in enumerate(word) if j > i and y == "1")

    tested = 0
    for a,b in product(range(1,8), repeat=2):
        for zeros in combinations(range(1,a+b-1),a-1):
            word = "0"+"".join("01"[i not in zeros] for i in range(1,a+b-1))+"1"
            assert excess(word,(2,3,0,2,8,4,3,8)) >= 0
            tested += 1
    assert tested == 3431
    assert excess("0011100011",(2,8,3,2,3,0,8,4)) == -2
    assert excess("0000011111",(3,2,2,8,4,8,0,3)) == -3

    # Q25. Count the changes in a monotone majority substitution.
    def upward(x, offsets):
        return sum(1-x[i] for i in range(9)
                   if sum(x[(i+j)%9] for j in (1+i%3,3+offsets[i%3],7)) >= 2)

    counts = [upward(word,(2,3,1)) for word in product((0,1),repeat=9)]
    assert [counts.count(i) for i in range(5)] == [27,84,186,164,51]
    assert upward(list(map(int,"101100100")),(1,2,3)) == 5
    assert upward(list(map(int,"011011000")),(1,3,2)) == 5

    # Q32. Use integer lifts over all residues, including wraparound.
    p = 2203
    assert all(p % d for d in range(2,48))
    for t, left, right, num, den in [(713,(21,800,1035),(35,68,921),-437,832),
                                      (43,(368,671,876),(97,294,717),432,807)]:
        f = [96-192*((t*i)%p)//p for i in range(p)]
        twice = f+f
        defects = {twice[i+j]-x-y for i,x in enumerate(f) for j,y in enumerate(f)}
        assert defects == {-97,-96,95,96}
        assert sum(f[i] for i in left)-sum(f[i] for i in right) == num
        assert sum(left)-sum(right) == den < 2*abs(num)

    # Q37. Connected components after contracting the retained P-Q-R chains.
    H = {0,1,2,3,4,5,6,9}
    for shift, cut in [(3,set()), (7,{3,8,12,15}), (2,{0,3,5,8,10,12,15})]:
        edges = [{i,(i+5)%16} for i in H]+[{(i+shift)%16,(i+shift+7)%16} for i in H]
        component = {0}
        for _ in range(16):
            component.update(*[e for e in edges if e & component])
        assert (len(component) == 16) == (shift == 3)
        assert not any(e & cut and e-cut for e in edges)
    print("Verified 40-item booklet Q12, Q15, Q23, Q25, Q32 and Q37")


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


def paper_discrete_checks():
    # The two phases of the prescribed-start listing in paper04.
    sides = [set(), set()]
    for z, v, a, b in product("brv", "rz", "rv", "av"):
        parent = dict(z=z, v=v, a=a, b=b, r="r")
        if not all(parent[parent[parent[parent[t]]]] == "r" for t in "zvab"):
            continue
        t = "z"
        chain = set()
        while t != "r":
            chain.add(t)
            t = parent[t]
        sides[int(v == "r" and "v" in chain)].add(z+v+a+b)
    first, last = sides
    path = "rzva rzvv rzrv rrrv rrvv rrva rrra rzra bzra brra vrra vrva brva brvv brrv vrrv vrvv".split()

    def adjacent(x, y):
        return sum(i != j for i, j in zip(x, y)) == 1

    def endings(start, vertices):
        active = {(frozenset([start]), start)}
        for _ in range(len(vertices)-1):
            active = {(seen | {y}, y) for seen,x in active for y in vertices-seen if adjacent(x,y)}
        return {end for _,end in active}

    assert set(path[:10]) == first and set(path[10:]) == last and len(first | last) == 17
    assert all(adjacent(x, y) for x, y in zip(path,path[1:]))
    assert endings("rzva", first) == set("rzvv rrrv brra rzra rrva".split())
    assert not endings("vrrv", last)

    def fits(parts, capacities):
        if not parts:
            return True
        for i, size in enumerate(capacities):
            if size >= parts[0]:
                remaining = capacities[:i]+[size-parts[0]]+capacities[i+1:]
                if fits(parts[1:], remaining):
                    return True
        return False

    # A final equitable coloring must accommodate all remaining nonsingletons.
    assert fits([21,11,1], [28,28,27]) and fits([17,17,13,3], [17,17,16])
    for target in (13,17):
        augmented = [x-int(x == target) for x in (21,18,17,13,11,3)]+[1]
        for mask in range(1,128):
            if mask == 64:  # Only the disposable singleton remains.
                continue
            parts = [x for i,x in enumerate(augmented) if mask & (1 << i)]
            for k in range(3,len(parts)+1):
                q, r = divmod(sum(parts), k)
                assert not fits(parts, [q+1]*r+[q]*(k-r))

    z = symbols("z")
    a, g, t = z**4, z+z**2+z**3, Rational(128,253)
    E = (1+a)*(1+a*g)
    for k, lo, hi in [(4,87,88), (1,-575,-573), (2,-221,-219)]:
        P = ((1-sum(z**i for i in {1,2,4}-{k}))*(1-z**k)).expand()
        residual = (1-g-P*E).expand()
        running, lower, loss = 0, 1, 0
        for j in range(18):
            running += P.coeff(z,j)*t**j
            lower = min(lower, running)
            loss += min(0,residual.coeff(z,j))*t**j
        assert lo < 10000*(lower+loss) < hi

    # paper03, tournament sampling and the three-state splice recursion.
    K = Matrix([[0,3,1],[-5,0,1],[-5,-3,0]])/9
    mu = Matrix([5,3,1])/9
    d = K*Matrix.ones(3,1)
    p, q = K*d, K**2*d
    for density, value in [(K*q,0), (-d.multiply_elementwise(q),-2944), (p.multiply_elementwise(p),-640)]:
        moment = mu.dot(d.multiply_elementwise(density))
        assert moment == Rational(value,177147)
        if value:
            assert moment/2 < -Rational(3,9*301)

    def advance(row, sets):
        choices = [allowed & {x,(x-1)%5} for x,allowed in zip(row,sets)]
        return {j for triple in product(*choices) if len(set(triple)) == 3
                for j in range(5) if j not in triple}

    for row in ((3,2,0),(2,3,0),(0,3,2)):
        state = [set(range(5))]*3
        for height in range(1,7):
            previous = state
            state = [advance(r, previous) for r in (row,(4,0,3),(4,4,1))]
            if row == (3,2,0) and height >= 4:
                assert state == previous and state[0] == {2,3,4}
        assert bool(state[0]) == (row == (3,2,0))
    print("Verified three revised paper obstacles, tournament moments and splice recursion")


def paper_graph_checks():
    # Q12. Enumerate multisets of V-classes and every independent choice of Y-Q colors.
    X = set("123")
    splits = ["1YP", "1YZ", "12P"]
    failed = set()
    for n in range(6):
        pairs = list(combinations(range(n),2))
        triples = list(combinations(range(n),3))
        for V in combinations_with_replacement("123YPQZ", n):
            fixed, free = {}, []
            for i,j in pairs:
                s = {V[i],V[j]}
                if s == {"Q","Y"}:
                    free.append((i,j))
                else:
                    fixed[i,j] = (s <= X or s <= set("1Y") or s == {"Q"} or s == {"2","Z"}
                                  or s == {"P","Q"} or bool((s & set("PQ")) and (s & set("23Z"))))
            for colors in product((False,True), repeat=len(free)):
                red = dict(fixed)
                red.update(zip(free,colors))
                if any({V[i],V[j],V[k]} != X and red[i,j] == red[i,k] == red[j,k]
                       for i,j,k in triples):
                    continue
                assert n < 5
                for C in splits:
                    side = [x in C for x in V]
                    for b,d,e in product(range(3),repeat=3):
                        if b+d+e+n != 6 or (b == 2 and any(side)) or (d == 2 and e):
                            continue
                        if e == 2 and not all(side):
                            continue
                        # Within C a red pair uses B, within A a red pair uses D.
                        if not any(side[i] == side[j] and (b if red[i,j] == side[i] else d)
                                   for i,j in pairs):
                            failed.add(C)
    assert failed == {"1YZ","12P"}

    # Q13. The XOR difference is feasible exactly when two cycles realize it.
    def edges(word):
        return frozenset(tuple(sorted(p)) for p in zip(word, word[1:]+word[:1]))

    cycles = {edges("0"+"".join(p)) for p in permutations("12345678")}
    assert len(cycles) == 20160
    triples = "036 045 347 024 125 257 156".split()
    for fixed in ("024","045","257"):
        diff = frozenset()
        for triple in triples:
            if triple != fixed:
                diff ^= edges(triple)
        assert any((cycle ^ diff) in cycles for cycle in cycles) == (fixed != "024")
    print("Verified hypergraph redirections and all 20160 undirected 9-cycles")


def paper_cube_check():
    # Q08. Construct orthogonal image vectors of squared lengths 2 and 1.
    r = Rational(1,100000)
    alpha, beta = (1+2*r-r*r)/(1+r*r), (1-2*r-r*r)/(1+r*r)
    for a,b in ((62,22),(54,30),(69,17)):
        u,v = Rational(a,100), Rational(b,100)
        if (a,b) == (54,30):
            assert (1+u)*(1+v) > 2
            continue
        t = (v+(1-u)/(1+u))/2
        co, si = (1-t*t)/(1+t*t), 2*t/(1+t*t)
        base, direction = Matrix([alpha*si,alpha*co,beta]), Matrix([co,-si,0])
        assert (base.dot(base), direction.dot(direction), base.dot(direction)) == (2,1,0)
        corners = [Matrix.zeros(3,1), v*direction, base, base+u*direction]
        for row in zip(*corners):
            assert max(row)-min(row) < 1
    print("Verified rational cube placements for both feasible pairs")


def paper_analysis_checks():
    base = [(1,-1,2),(1,-1,-2),(1,2,0),(2,-1,0),(0,1,-2)]
    for v, det, idx, value in [((2,1,1),2280,0,Rational(1,19)),
                               ((1,-2,1),-1880,5,-Rational(3,47)),
                               ((1,0,-2),640,4,-Rational(3,16))]:
        M = Matrix([(a*a,a*b,a*c,b*b,b*c,c*c) for a,b,c in base+[v]]).T
        solution = M.inv()*Matrix([1,0,0,1,0,1])
        assert M.det() == det and solution[idx] == value
        assert (min(solution) > 0) == (idx == 0)

    # Extract the second-order loss on four points using exact arithmetic.
    t, x, u = symbols("t x u")
    a = Rational(1,2)
    pairs = [(a,0),(-a,0),(a+3*t*t,t)]
    signs = list(product((-1,1), repeat=2))
    B = [[1+s*X+v*Y for X,Y in signs] for s,v in pairs]
    k = [sum(1/b for b in row)/4 for row in B]
    K = k[0]
    harmonic = 2/(1/K+1/k[2])
    assert K == Rational(4,3) and k[2].diff(t,2).subs(t,0)/2 == Rational(256,27)
    for h,j,z,target in [
        (Rational(3,5),-Rational(1,3),-Rational(37,12),(-Rational(181,900),-Rational(17,300))),
        (Rational(2,3),-Rational(1,4),-Rational(13,4),(Rational(5,144),-Rational(17,48))),
        (Rational(3,5),Rational(1,4),-Rational(31,12),(-Rational(1439,3600),Rational(161,3600))),
    ]:
        g = [1-h*t*Y+j*t*X*Y+z*t*t*X for X,Y in signs]
        gaps = [(c*sum(v*v*b for v,b in zip(g,row))/4-harmonic)/K for c,row in zip(k,B)]
        assert all(f.subs(t,0) == f.diff(t).subs(t,0) == 0 for f in gaps)
        terms = [f.diff(t,2).subs(t,0)/2 for f in gaps]
        assert terms[0] < terms[1] and tuple(terms[1:]) == target

    def test(counts):
        return sum(comb(11,j)*x**j*(1-x)**(11-j) for j in counts)

    f = test([0,2,4,7,9,11])
    derivative = f.diff(x).subs(x,(1+2*u)/(2+2*u))
    assert (f-f.subs(x,1-x)).expand() == 0
    assert (derivative*128*(1+u)**10/11).cancel().expand() == (
        128*u**10+1008*u**5+1680*u**4+1080*u**3+315*u**2+35*u)
    for S,i,diff in [([0,2,3,8,9,11],1,495170830),([0,3,4,7,8,11],2,9773676000)]:
        f = test(S)
        assert (f.subs(x,Rational(i+1,10))-f.subs(x,Rational(i,10)))*10**11 == diff

    def gap(h,c,d,sign):
        return ((3+h*x+Rational(3*d,2)*x*x)*(1+2*x**6-3*sign*x**4)
                - 3*(1+c*x+d*x*x)*(1-sign*x**3)**2)

    same = gap(Rational(121,10),3,3,1)
    assert (same-x*(x-1)**2*(152*x**4+199*x**3+63*x**2+17*x+31)/10).expand() == 0
    other = gap(Rational(121,10),3,3,-1)
    low = (640*(1+u)**7*other.subs(x,u/(2+2*u))).cancel().expand()
    high = (640*other.subs(x,u+a)/(2*u+1)).cancel().expand()
    assert low == (u*(39*u**6+249*u**5+4086*u**4+10360*u**3+10800*u*u+5232*u+992)).expand()
    assert high == 4864*u**6+19872*u**5+37296*u**4+34192*u**3+13704*u*u-30*u+39
    assert 30**2 < 4*13704*39
    assert gap(Rational(104,25),1,1,-1).subs(x,Rational(7,15)) == -Rational(26923631,4271484375)
    assert gap(Rational(243,25),2,4,-1).subs(x,Rational(8,15)) == -Rational(6685576,1423828125)

    h = [1,7,10,11,11,10,4]
    for widths, moment in [([4,10,13,12,11,7,2],0), ([4,10,13,13,10,7,2],-128),
                           ([4,10,12,13,11,7,2],113)]:
        assert sum(widths) == 59 and min(widths) > 0
        assert all(2*b >= a+c for a,b,c in zip(widths,widths[1:],widths[2:]))
        total = 0
        for i,(v,w,y,z) in enumerate(zip(h,h[1:],widths,widths[1:]),-3):
            total += ((i+t)*(v+(w-v)*t)*(y+(z-y)*t)).integrate((t,0,1))
        assert 12*total == moment
    print("Verified five analytic and geometric decisions in paper05")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to keep certificate assertions active")
    three_variable_checks()
    higher_dimensional_checks()
    triangle_checks()
    lean_discrete_checks()
    paper_checks()
    paper_discrete_checks()
    paper_graph_checks()
    paper_cube_check()
    paper_analysis_checks()
