"""Check the paper switch families against their frozen, shuffled decisions.

All tests here use only the Python standard library. See the preference_evidence
fields for the reductions that justify each finite calculation.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, permutations
from math import isqrt
import re

from evaluate import ROOT, read

BASE = ROOT / "outputs" / "paper_strategy"


def check(ok, message):
    if not ok:
        raise ValueError(message)


def nums(text):
    return tuple(map(int, re.findall(r"[0-9]+", text)))


def longest(triples):
    """A legal next step depends on the preceding set, regardless of its order."""
    sets = [set(t) for t in triples] + [set("1345")]
    reachable = {0}
    for mask in range(1 << len(triples)):
        if mask not in reachable:
            continue
        earlier = [sets[-1]] + [sets[j] for j in range(len(triples)) if mask >> j & 1]
        for j, t in enumerate(sets[:-1]):
            if mask >> j & 1:
                continue
            gaps = [t - f for f in earlier]
            singles = set().union(*(g for g in gaps if len(g) == 1))
            if all(g & singles for g in gaps):
                reachable.add(mask | 1 << j)
    return max(bin(mask).count("1") for mask in reachable)


def quotients(condition, action):
    triples = "136 167 127 129 128 189 689 239 369 238 237 378 678".split()
    triples[triples.index(condition)] = str(nums(action)[0])
    n = longest(triples)
    check(n >= 7, "short prefix")
    return n == 13, n


def join(condition, action):
    rows = (3, 1, 14, 4, 10, 13, 12, 7, 6)
    cols = nums(condition)
    pi = tuple(map(int, re.search("[0-8]{9}", action)[0]))
    check(sum(rows) == sum(cols) == 70 and sorted(pi) == list(range(9)), "marginals")
    edges = [{i, (i+1) % 9, pi[i]} for i in range(9)]
    reverse = [{i for i in range(9) if j in edges[i]} for j in range(9)]

    def deficit(left, right, graph, size):
        for group in combinations(range(9), size):
            neighbors = set().union(*(graph[i] for i in group))
            yield sum(left[i] for i in group) - sum(right[j] for j in neighbors)

    for k in (1, 2):
        check(max(*deficit(rows, cols, edges, k), *deficit(cols, rows, reverse, k)) <= 0, "small cut")
    gap = max(x for k in range(10) for x in deficit(rows, cols, edges, k))
    return gap == 0, gap


# Bound D*cos(j*pi/16) by integers. Half-angle on [0,pi/2] uses a nonnegative root.
D = 10**12


@lru_cache(None)
def cosine(j):
    j = min(j % 32, -j % 32)
    if j > 8:
        lo, hi = cosine(16-j)
        return -hi, -lo
    if j == 0 or j == 8:
        return (D, D) if j == 0 else (0, 0)
    lo, hi = cosine(2*j)
    return isqrt((D+lo)*D//2), isqrt((D+hi)*D//2)+1


def winding(condition, action):
    q = int(condition)
    spectrum, upper = [], []
    for k in range(1, 17):
        low = high = 0
        for d in (4, 6, 7, 10, 11) + nums(action):
            values = [a*(D-b) for a in cosine(q*d) for b in cosine(k*d)]
            low += min(values)
            high += max(values)
        upper.append(high)
        spectrum.append(low)
    check(min(spectrum[:2]) > 0, "low frequency failure")
    check(min(spectrum) > 0 or min(upper) < 0, "unresolved minimum sign")
    return min(spectrum) > 0, round(min(spectrum)/(D*D), 6)


def inversions(condition, action):
    forbidden = ("345", "354", condition, str(nums(action)[0]))
    words = ["".join(p) for p in permutations("12345")
             if all(sorted(t, key=p.index) != list(t) for t in forbidden)]
    code = {p: {(i, j) for i, j in combinations("12345", 2) if p.index(i) > p.index(j)}
            for p in words}
    worst = 0
    for p in words:
        queue, depth = [p], {p: 0}
        for w in queue:
            worst = max(worst, depth[w] - len(code[w] ^ code[p]))
            for i in range(4):
                u = w[:i]+w[i+1]+w[i]+w[i+2:]
                if u in code and u not in depth:
                    depth[u] = depth[w]+1
                    queue.append(u)
        check(len(depth) == len(words), "disconnected")
    return worst == 0, (len(words), worst)


def eigenlines(condition, action):
    q, r = int(condition), nums(action)[0]
    lines = {2: 30, 3: 20, 5: 12}[r]
    vectors = lines*(q-1) if (q-1) % (2*r) == 0 else q*q-1
    check(vectors % 120 == 0, "orbit size")
    return vectors // 120 * 4 <= q-1, vectors // 120


def le(a, b):
    return a == b or (not a % 2 and (b-a) % 8 in (1, 7))


@lru_cache(None)
def columns(x, y):
    paths = [(x,)]
    for t in range(6):
        paths = [p+(z,) for p in paths for z in range(8)
                 if (le(z, p[-1]) if t % 2 else le(p[-1], z))]
    return [p for p in paths if p[-1] == y]


def fence(condition, action):
    a, b = (list(map(int, s)) for s in (condition, re.search("[0-7]{16}", action)[0]))
    for w in (a, b):
        check(all(le(w[j], w[i]) for j in range(0, 16, 2) for i in (j-1, j+1) if i >= 0), "endpoint")
    choices = [columns(x, y) for x, y in zip(a, b)]
    check(all(choices), "impossible column")
    prev = choices[0]
    for j, candidates in enumerate(choices[1:], 1):
        prev = [v for v in candidates if any(all(le(x, y) if j % 2 else le(y, x)
                                                for x, y in zip(u, v)) for u in prev)]
        if not prev:
            return False, j
    return True, "ok"

def verify(family, tests):
    qs = tests[family.__name__]
    check(len(qs) == 3 and {q["gold"] for q in qs} == set("ABC"), family.__name__)
    for q in qs:
        results = {letter: family(q["condition"], action) for letter, action in q["options"].items()}
        check([k for k in results if results[k][0]] == [q["gold"]], q["id"])
        print(q["id"], q["condition"], "A/B/C", [v for _, v in results.values()], q["gold"])


if __name__ == "__main__":
    tests = defaultdict(list)
    for folder in sorted(BASE.glob("paper[0-9][0-9][abc]")):
        for q in read(folder / "questions.jsonl"):
            tests[q["family"]].append(q)
    check(longest("136 167 127 129 128 189 689 239 369 238 237 378 678".split()) == 6, "unrepaired")
    for family in (quotients, join, winding, inversions, eigenlines, fence):
        verify(family, tests)
