"""Exact checks for selected families of new strategy questions. Python 3.9+, no solver."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations
from math import lcm
import re

from audit_studies import require


def consistent(q, outcomes):
    """Each key is the actual displayed action, independent of its presentation order."""
    require(set(outcomes) == set(q["options"].values()), "Unmatched action " + q["id"])
    valid = [letter for letter, action in q["options"].items() if outcomes[action]]
    require(valid == [q["gold"]], f"{q['id']}: exact check gives {valid}")


def sparse_squares(q):
    """Check a conic combination or a separating linear functional for each reduction."""
    data = q["instance"]
    d, poly = data["degree"], data["coeff"]
    exps = [(i, j, d-i-j) for i in range(d+1) for j in range(d-i+1)]
    indices = {p: i for i, p in enumerate(exps)}
    stated = {}
    for a, b, c, v in re.findall(r"\((\d+),(\d+),(\d+)\)×(-?\d+)", q["prefix"]):
        e = tuple(map(int, (a, b, c)))
        for shift in range(3):
            stated[e[shift:] + e[:shift]] = int(v)
    require([stated.get(p, 0) for p in exps] == poly, q["id"] + " coefficient transcription")
    choices = defaultdict(dict)
    for r, s in combinations(range(len(poly)), 2):
        left, right = exps[r], exps[s]
        if sorted(x-y for x, y in zip(left, right)) != [-2, 0, 2]:
            continue
        k = next(x for x, y in zip(left, right) if x == y)
        i, j = sorted(min(x, y) for x, y in zip(left, right) if x != y)
        values = {"min(i,j)": i, "max(i,j)": j, "max(i,j,k)": max(j, k),
                  "min(i+1,j+1,k)": min(i+1, k), "k": k, "|i−j|": j-i,
                  "the median of i,j,k": sorted((i, j, k))[1],
                  "max(i,j,k)−min(i,j,k)": max(j, k)-min(i, k)}
        exclude = {"i=j": i == j, "i≠j and k=min(i,j)": i != j and k == i,
                   "i≠j and k=max(i,j)": i != j and k == j,
                   "k odd and i+j odd": k % 2 and (i+j) % 2,
                   "k strictly below both i and j": k < i, "k strictly between i and j": i < k < j}
        mid = indices[tuple((x+y)//2 for x, y in zip(left, right))]
        for action in q["options"].values():
            rule = action.removeprefix("Discard weights with ").removesuffix(".")
            if " equal to " in rule:
                name, value = rule.split(" equal to ")
                discard = values[name] == int(value)
            else:
                discard = exclude[rule]
            if not discard:
                choices[action][r, s] = mid
    verdicts = {}
    for label, action in q["options"].items():
        evidence = q["preference_evidence"][label]
        columns = choices[action]
        require(len(columns) == evidence["remaining"], q["id"] + " restriction")
        positive = set().union(*columns)
        negative = set(columns.values())
        require(all(x == 0 or pos in (positive if x > 0 else negative)
                    for pos, x in enumerate(poly)), q["id"] + " trivial support obstruction")
        if "combination" in evidence:
            result = [0]*len(poly)
            for r, s, weight in evidence["combination"]:
                w = Fraction(weight)
                require(w > 0, q["id"] + " coefficient sign")
                result[r] += w
                result[s] += w
                result[columns[r, s]] -= 2*w
            require(result == poly, q["id"] + " failed identity")
            verdicts[action] = True
        else:
            v = list(map(Fraction, evidence["separator"]))
            require(len(v) == len(poly) and sum(x*y for x, y in zip(poly, v)) == Fraction(evidence["dot"]) < 0
                    and all(v[r]+v[s] >= 2*v[m] for (r, s), m in columns.items()),
                    q["id"] + " invalid separator")
            verdicts[action] = False
    consistent(q, verdicts)


def backup_move(q):
    # In Z/3 either sign can create a nonzero entry. From a nonzero entry the two
    # signs give zero and nonzero. Choices are independent on the two endpoints.
    base = set(re.findall(r"\b[0-6]{2}\b", q["prefix"].split("menu is ")[1].split(".")[0]))
    outcomes = {}
    for action in q["options"].values():
        edges = base | {action.split()[-1][:-1]}
        ok = True
        for removed in edges:
            states = {0}
            for _ in range(4):
                reached = set(states)
                for pair in edges - {removed}:
                    u, v = [1 << int(i) for i in pair]
                    for mask in states:
                        for a in ([0, u] if mask & u else [u]):
                            for b in ([0, v] if mask & v else [v]):
                                reached.add((mask & ~(u | v)) | a | b)
                states = reached
            ok &= len(states) == 128
        outcomes[action] = ok
    consistent(q, outcomes)


def last_four(q):
    """Project the set of invertible diagonal perturbations onto the adversary's bits."""
    matrix = [0]*9
    for x, y in re.findall(r"\b([0-8])([0-8])\b", q["problem"]):
        matrix[int(x)] |= 1 << int(y)
        matrix[int(y)] |= 1 << int(x)

    def invertible(bits):
        pivots = {}
        for i, row in enumerate(matrix):
            row ^= bits & (1 << i)
            while row and row.bit_length() in pivots:
                row ^= pivots[row.bit_length()]
            if not row:
                return False
            pivots[row.bit_length()] = row
        return True

    valid = [mask for mask in range(512) if invertible(mask)]
    outcomes = {}
    for action in q["options"].values():
        reserve = [int(i) for i in action.split()[-1][:-1]]
        free = [sum(1 << j for j in reserve if j != i) for i in reserve]
        outcomes[action] = all(len({m & ~f for m in valid}) == 32 for f in free)
    consistent(q, outcomes)


def refinement(q, records):
    groups = defaultdict(dict)
    good = {action: True for action in q["options"].values()}
    for common, additions, value in records:
        require(good.keys() == additions.keys(), "Unexpected refinement " + q["id"])
        for action, data in additions.items():
            previous = groups[action].setdefault((common, data), value)
            good[action] &= previous == value
    consistent(q, good)


def reciprocal_records(q):
    for b, a in combinations(range(1, 241), 2):
        c, remainder = divmod(a*b, 2*a-b)
        if remainder:
            continue
        m = lcm(a, b, c)
        d = m//b - m//a
        count = sum(m % i == 0 for i in range(m//c + d, m+1, d))
        value = count == 1 if "exactly one" in q["local_goal"] else (m-m//c) % d == 0
        yield ((d, a % 2 + b % 2 + c % 2),
               {"Keep M.": m, "Keep x₁−x₃.": a-c, "Keep x₃.": c}, value)


def reflection_records(q):
    for axes in combinations(range(15), 6):
        gaps = [b-a for a, b in zip(axes, axes[1:] + (axes[0]+15,))]
        sums, distances = [0]*15, [0]*8
        for i, j in combinations(axes, 2):
            sums[(i+j) % 15] += 1
            distances[min(j-i, 15+i-j)] += 1
        common = (sum(g % 2 for g in gaps), sum(i*n for i, n in enumerate(distances)))
        extra = {"Keep the multiset of the six cyclic gaps.": tuple(sorted(gaps)),
                 "For each residue j let sⱼ count pairs with sum j. Keep the multiset of all fifteen sⱼ.":
                     tuple(sorted(sums)),
                 "For 1≤j≤7 let cⱼ count pairs at distance j. Keep ∑ⱼ cⱼ².": sum(x*x for x in distances)}
        labels = {(a-b+c) % 15 for a, b, c in permutations(axes, 3)}
        value = labels.issuperset(axes) if "selected reflection" in q["local_goal"] else len(labels) == 15
        yield common, extra, value


def verify(questions):
    counts = Counter()
    for q in questions:
        family = q["family"]
        if q["method"] == "restricted_squares":
            sparse_squares(q)
        elif family == "knight-menu":
            backup_move(q)
        elif family == "uniform-last-four":
            last_four(q)
        elif family == "reciprocal-hits":
            refinement(q, reciprocal_records(q))
        elif family == "dihedral-reflections":
            refinement(q, reflection_records(q))
        else:
            continue
        counts[q["source"]] += 1
    require(bool(counts), "No matching proof certificates")
    print("Exact mathematical checks:", sum(counts.values()), dict(counts))
