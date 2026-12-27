"""Provenance, eligibility and locked selection for MathTasteBench v5.

The comparison set and the historical v4 numbering are immutable. All calls here
are offline. Retired review packets and superseded pilot labels never vote.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
import gzip
import json
import re

import fifth as f
from fifth import ROOT, D, V4, AXES, SOURCES, digest, read, obj, encode, require


@lru_cache(None)
def hle_sources():
    result = {}
    for source in ("revision", "prim"):
        path = ROOT / "data/raw/hle_pilot" / source / "text.jsonl.gz"
        with gzip.open(path) as stream:
            result[source] = [json.loads(line) for line in stream]
    return result


@lru_cache(None)
def matches():
    return obj(ROOT / "data/raw/hle_pilot/prim/revision_match.json")


def mother(q):
    """Merge the raw row aliases as well as PRIM copies of revision questions."""
    source, uid = f.origin(q)
    ref = q.get("source_record", {})
    if source == "HLE":
        i = int(q.get("source_row", ref.get("row_zero_based")))
        if q["source"] == "prim":
            uid = matches().get(str(i), f"prim:{i}")
        else:
            uid = hle_sources()["revision"][i]["id"]
    if source == "Papers":
        uid = ref["arxiv"].split("v")[0]
    return source, uid


def check_split(votes):
    old = f.baseline()[0]
    s = f.sampling()
    meta = f.design()
    new = read(D / "questions.jsonl")
    require(len(set(map(mother, old))) == 547, "Canonical v4 groups")
    require(mother(old[190]) == mother(old[279]), "Missing PRIM copy")
    h = hle_sources()
    require(h["prim"][158]["question"].strip() == h["revision"][863]["question"].strip(),
            "PRIM and revision no longer match")
    dev = {mother(old[i - 1]) for i in s["core"] + s["over_10000"]}
    hold = {mother(old[i - 1]) for i in s["validation"]}
    require(not dev & hold, "Overlap between v4 pilot and holdout")
    for q in new:
        split = meta[q["id"]]["split"]
        if split == "development":
            dev.add(mother(q))
        elif split == "heldout":
            hold.add(mother(q))
    require(dev & hold == {mother(old[188])} == {("HLE", "prim:67")}, "Check new split conflict")
    hold -= dev
    retained = [i for i in s["validation"] if mother(old[i-1]) in hold]
    require(len(retained) == 95 and 189 not in retained, "Alias correction")
    for role in ("blind", "audit"):
        triples = []
        for i in retained:
            v = votes["val", role, old[i - 1]["id"]]
            z = "".join(v[k].get("primary", "?") for k in "xyz")
            if "?" not in z:
                triples.append(z)
        stats = f.abilities.agreement(triples)
        print("Distinct holdout", role, len(triples), "unanimous", stats["unanimous"],
              "Fleiss kappa", round(stats["fleiss_kappa"], 5))
    return dev, hold


def _source_inputs(root, old):
    needed = {q.get("source_record_id") or q.get("source_record", {}).get("uuid")
              for q in old if f.origin(q)[0] == "AoPS"}
    aops = {}
    for path in sorted((ROOT / "data/raw/nemotron_proofs_v3").glob("*.jsonl.gz")):
        with gzip.open(path) as stream:
            for line in stream:
                rec = json.loads(line)["record"]
                if rec["uuid"] in needed:
                    m = rec["messages"][-1]
                    aops[rec["uuid"]] = {"messages[-1].content": m["content"],
                                        "reasoning_content": m.get("reasoning_content")}
    attempts = {}
    for code, name in zip("phmir", ("putnam", "fate_h", "fate_m", "minif2f", "proofnet")):
        for entry in read(root / (name + ".jsonl")):
            attempts[entry["selected_attempt"]] = root / (code + str(entry["dataset_index"]))
    papers = defaultdict(list)
    for path in root.rglob("*.pdf"):
        papers[path.stem.split("v")[0]].append(path)
    return aops, attempts, papers


def _locate(q, root, inputs):
    """Offsets refer to the *source* field. Only a verbatim span is the visible state."""
    from lean_detour_source import render
    aops, attempts, papers = inputs
    group, u = f.origin(q)[0], q["id"]
    ref = q.get("source_record", {})
    kind = "adapted"
    if group == "Lean":
        if q["source"] == "goedel":
            key = {"iter2": "g", "iter1": "t"}[ref["config"]] + str(ref["row"])
            row = json.loads(gzip.decompress((root / "gs" / (key + ".gz")).read_bytes()))
            require(row["key"] == q["problem_id"] and
                    all(ref[k] == row[k] for k in ("task_id", "run", "copy", "group_id")), u)
            messages = row["messages"]
        else:
            path = attempts.get(ref["path"], root / ref["path"])
            messages = read(path / "vibe_stream.jsonl")
        text = render(messages)
        a = q["anchor"]
        start, end = a["start"], a["end"]
        require(digest(text) == ref["trajectory_sha256"] and
                digest(text[:end]) == ref["prefix_sha256"] and text[start:end] == a["quote"], u)
        kind, name = "compressed", "rendered messages"
    elif group == "Papers":
        paths = [p for p in papers[ref["arxiv"].split("v")[0]]
                 if p.with_suffix(".txt").is_file() and digest(p) == ref["pdf_sha256"]]
        require(bool(paths), "Missing paper or extraction " + u)
        text = paths[0].with_suffix(".txt").read_text(encoding="utf8")
        return dict(field="paper text", length=len(text), locator=ref["locator"],
                    kind="reconstructed", sha256=digest(text))
    else:
        if group == "AoPS":
            fields = aops[q.get("source_record_id") or ref.get("uuid")]
        else:
            i = int(q.get("source_row", ref.get("row_zero_based")))
            fields = hle_sources()[q["source"]][i]
        anchors = ref.get("anchors", [])
        label = q.get("prefix_field") or ref.get("field") or (
            anchors[0]["field"] if anchors else "reasoning_content")
        name = label.replace("record.", "")
        text = fields[name]
        if "prefix_end_char" in q:
            start, end = q.get("prefix_start_char", 0), q["prefix_end_char"]
            if text[start:end] != q["prefix"]:
                start = text.find(q["prefix"])
                end = start + len(q["prefix"])
            require(start >= 0 and text[start:end] == q["prefix"], u)
            kind = "verbatim"
        elif anchors:
            a = anchors[0]
            start, end = a["start"], a["end"]
            require(text[start:end] == a["quote"], u)
        else:
            start, end = ref["span"]
            require(text[start:end] == ref["quote"], u)
    return dict(field=name, length=len(text), start=start, end=end, kind=kind, sha256=digest(text))


def trace_index(root):
    old = f.baseline()[0]
    inputs = _source_inputs(root, old)
    return {q["id"]: _locate(q, root, inputs) for q in old}


def provenance(votes, cache=None):
    dev, hold = check_split(votes)
    index = obj(D / "protocol.json")["traces_v4"]
    old = f.baseline()[0]
    require(set(index) == {q["id"] for q in old}, "Incomplete v4 history metadata")
    if cache:
        rebuilt = trace_index(cache)
        require(all(rebuilt[k] == {a: x for a, x in v.items() if a != "tokens"}
                    for k, v in index.items()), "Changed v4 source fields")
    for g in SOURCES:
        qs = [q for q in old if f.origin(q)[0] == g]
        refs = [index[q["id"]] for q in qs]
        print("v4", g, "source length", f.summary([r["length"] for r in refs]),
              "kinds", dict(Counter(r["kind"] for r in refs)))
        for q, r in zip(qs, refs):
            require(r["tokens"] > 0 and r["length"] > 0, "Source sizes")
            if r["kind"] != "reconstructed":
                require(0 <= r["start"] < r["end"] <= r["length"], q["id"])
            if r["kind"] == "verbatim":
                require(r["end"] - r["start"] == len(q["prefix"]), "Mislabelled verbatim card")
    return dev, hold


def recheck():
    """Independent finite checks for four specific evidence-review objections."""
    from itertools import combinations, permutations, product
    from functools import lru_cache
    # Recompute the three ant records over the actual orbit.
    keys = [dict() for _ in range(3)]
    collisions = []
    pos = (0, 0)
    heading = 0
    black = set()
    for t in range(624):
        hist = tuple(sum((x+s*y) % 5 == i for x, y in black)
                     for s, i in product([1, -1], range(5)))
        for j, (a, b) in enumerate(((1, -1), (-1, 1), (1, 1))):
            samples = tuple(((pos[0]+a*k) % 4, (pos[1]+b*k) % 5) in black for k in range(4))
            key = (pos, heading, hist, samples)
            if key in keys[j]:
                collisions.append((j, keys[j][key], t))
            keys[j][key] = t
        heading = (heading + (-1 if pos in black else 1)) % 4
        black ^= {pos}
        dx, dy = ((-1, 0), (0, 1), (1, 0), (0, -1))[heading]
        pos = ((pos[0]+dx) % 4, (pos[1]+dy) % 5)
    require([len(k) for k in keys] == [623, 623, 624] and
            collisions == [(1, 244, 412), (0, 245, 413)] and
            (pos, heading, black) == ((0, 0), 0, set()), "Ant orbit")
    # Enumerate all labellings, deduplicating by the entire Cayley table first.
    tables = {tuple(range(7))*7}
    for p in permutations(range(7)):
        tables.add(tuple(p.index((a+b) % 7) for a, b in product(p, repeat=2)))
    counts = []
    for a, b in [((2, 4), (3, 6)), ((2, 5), (3, 6)), ((3, 5), (4, 7))]:
        cells = [(i+1, (i+1) % 7+1) for i in range(7)] + [(1, 1), a, b]
        counts.append(len({tuple(t[7*(i-1)+j-1] for i, j in cells) for t in tables}))
    require(len(tables) == 841 and counts == [840, 841, 840], "Cayley records")
    # Leaf semantics by direct intersection of feasible cut-and-assignment indices.
    base = [[int(x) for x in row] for row in
            ("221310220122", "123201322212", "232011331210", "100222312103")]
    feasible = {}
    for state in product(range(2), repeat=6):
        orders = [i+(6 if i < 6 else -6)*state[i % 6] for i in range(12)]
        tables = [[row[i] for i in orders] for row in base]
        good = set()
        for cuts in combinations(range(1, 12), 3):
            marks = (0,) + cuts + (12,)
            values = [[sum(row[i:j]) for i, j in zip(marks, marks[1:])] for row in tables]
            permitted = [[i for i, x in enumerate(v) if x+1 >= max(v)] for v in values]
            for assignment in product(*permitted):
                if len(set(assignment)) == 4:
                    good.add((cuts, assignment))
        feasible[state] = good
    @lru_cache(None)
    def can(win, d):
        if set.intersection(*(feasible[t] for t in win)):
            return True
        return d > 0 and any(len({t[i] for t in win}) == 2 and
                             all(can(tuple(t for t in win if t[i] == b), d-1)
                                 for b in range(2)) for i in range(6))
    costs = [tuple(next(d for d in range(7) if can(tuple(t for t in feasible if t[i] == b), d))
                   for b in range(2)) for i in range(6)]
    leaves = [tuple(feasible)]
    for policy in [[6], [1, 4], [5, 3, 3, 1], [3, 4, 5, 5, 5, 5, 5, 3]]:
        leaves = [tuple(t for t in win if t[i-1] == b)
                  for win, i in zip(leaves, policy) for b in (0, 1)]
    require(costs == [(4, 3), (4, 4), (4, 4), (4, 4), (4, 3), (3, 3)]
            and len(leaves) == 16 and all(can(states, 0) for states in leaves),
            "Adaptive common division")
    # Independently iterate bounded depths on the two-sided descent game.
    def inv(word):
        return ''.join(str(word.index(k)+1) for k in '123456789')
    def branches(w):
        p = inv(w)
        for j in range(8):
            if w[j] > w[j+1] and p[j] > p[j+1]:
                def swap(v):
                    return v[:j]+v[j+1]+v[j]+v[j+2:]
                yield j+1, (swap(w), inv(swap(p)))
    @lru_cache(None)
    def win(w, depth):
        z = inv(w)
        if sum(i > j for i, j in zip(z, z[1:])) <= 4:
            return True
        return depth > 0 and any(all(win(x, depth-1) for x in pair) for _, pair in branches(w))
    heights = {i: [next((d for d in range(9) if win(x, d)), None) for x in pair]
               for i, pair in branches('387654921')}
    require(heights == {2: [1, 3], 4: [4, 4], 5: [4, 4], 7: [4, 1]}, "Two-sided descent")
    print("Checked ant collisions, 841 operation tables, 16 division leaves and child heights")


def challenge_objections():
    """Reproduce or falsify the decisive assertions in the second set of objections."""
    from fractions import Fraction as F
    from itertools import combinations, product


    # v4 65. Multiply every conjugate explicitly, rather than doubling norms.
    from math import prod
    primes = [2, 3, 5, 7, 11, 13, 17]
    radical = [10, 33, 40, 50, 67, 93, 100, 110, 113, 117]
    scalars = [prod(p for j, p in enumerate(primes) if i >> j & 1) for i in range(128)]
    lengths = {}
    for bits in range(1, 128):
        z = {0: 1}
        for g in range(128):
            if g & ~bits:
                continue
            nxt = Counter()
            for x in radical:
                sign = (-1)**bin(x & g).count("1")
                for y, coef in z.items():
                    nxt[x ^ y] += sign*coef*scalars[x & y]
            z = {k: v for k, v in nxt.items() if v}
        require(all(not k & bits for k in z), "Uneliminated radical")
        lengths[bits] = len(z)
    from itertools import permutations
    def cost(perm):
        mask = 0
        for j in perm:
            mask |= 1 << j
            yield lengths[mask]
    require([min(sum(cost((i,)+p)) for p in permutations(set(range(7))-{i}))
             for i in [4, 1, 2]] == [84, 85, 85], "Radical descent")
    # v4 468. Odd degree and connectivity in the two partial multigraphs.
    edges = set(combinations(range(8), 2))
    for verdict, text in [(True, "03 14 15 36 37"), (True, "03 04 05 36 37"),
                          (False, "03 13 14 35 67")]:
        missing = {tuple(map(int, ij)) for ij in text.split()}
        seen = list(edges - missing) + [(0, 2)]
        parity = Counter(i for edge in seen for i in edge)
        require(sorted(v for v, d in parity.items() if d % 2) == [0, 1] and
                min(parity.values()) >= 4, "Impossible prefix")
        def all_pairs(nodes):
            if not nodes:
                yield []
                return
            i = min(nodes)
            for j in sorted(nodes - {i}):
                for tail in all_pairs(nodes - {i, j}):
                    yield [(i, j)] + tail
        def joins(p):
            work = list(missing) + p
            vertices = {0}
            for _ in range(8):
                for edge in work:
                    if vertices.intersection(edge):
                        vertices.update(edge)
            return all(vertices.issuperset(e) for e in work)
        require(all(joins(p) for p in all_pairs(set(range(8))-{0, 2})) == verdict,
                "Completion witnesses")
    # v4 498. Sets of exponent sums with repetition, including the zero generator.
    import re
    card = f.baseline()[0][497]
    es = set(map(int, re.search(r"E=\{([0-9,]+)\}", card["prefix"])[1].split(","))) - {62}
    def coeffs(i):
        sums, h = {0}, [1]
        for _ in range(4):
            sums = {a+b for a in sums for b in es | {i}}
            h.append(len(sums))
        return [x-2*y+z for x, y, z in zip(h, h[1:], h[2:])]
    require([coeffs(x) for x in [39, 64, 51]] ==
            [[147, 146, 147], [148, 147, 147], [146, 146, 147]], "Strict dip")
    # v4 521. Check disjoint obstructions as well as positive cover.
    def words(listing):
        for w in product(*[("", x, "1"*x.count("2")) for x in listing.split()]):
            if any(a == b for a, b in zip(w, listing.split())):
                yield "".join(w)
    @lru_cache(None)
    def colour(s):
        a = b = t = 0
        for x in s:
            if x == "2":
                a += 1
                t += b
            else:
                b += a
        return t % 3
    tails = set(words("211 212 21"))
    def covers(w, x):
        return all(colour(a+w+x) == colour(a+"12") for a in ("", "2"))
    menu = set("2212112 1121 11111211 2211212 2112".split())
    require(len(tails) == 19 and menu <= set(words("221 2 112 212")) and
            all(any(covers(w, x) for w in menu) for x in tails), "Common shifts")
    for order, obstruction in [
        ("2 112 221 212", "11121 1121 121 121221 211212 21121221"),
        ("2 212 112 221", "11121 1121 121 121221 21121 211212")
    ]:
        xs = set(obstruction.split())
        require(xs <= tails and len(xs) == 6 and all(
            sum(covers(w, x) for x in xs) < 2 for w in words(order)), "Disjoint shift sets")

    # Projection schedule. Backwards values without grouping the 30 words.
    def factor(u, v):
        if u is None or u == v:
            return F(1)
        a, b = 7+u, 7+v
        c = 24-a-b
        return F(abs(a*a+b*b-c*c), 2*a*b)
    @lru_cache(None)
    def minimum(left, last, side, delay):
        if delay == 0:
            return max(factor(side, s)*minimum(left, last, s, -1) for s in (0, 1))
        if not any(left):
            return F(1)
        if left[last]*2 > sum(left):
            return float("inf")
        return min(factor(side, i)*minimum(tuple(k-(i == j) for j, k in enumerate(left)),
                    i, i, delay-1) for i in range(3) if left[i] and last != i)
    def triple(d):
        return [minimum(tuple(2-(i == j) for j in range(3)), i, i, d-1) for i in range(3)]
    require(triple(4) == [F(352, 27783), F(1936, 194481), F(352, 64827)] and
            triple(2) == [F(352, 27783), F(10648, 1361367), F(176, 21609)], "Calibration")

    # Verify the orbit strategy directly on all allowed pairs of itineraries.
    pieces = ("LRLRRL LRLRRR LRRLRR LRRRLR LRRRRL LRRRRR RLRRLR RLRRRL RLRRRR "
              "RRLRRL RRLRRR RRRLRR RRRRLR RRRRRL RRRRRR").split()
    count = 0
    for i, j in enumerate([3, 5, 6, 6, 7, 9, 10, 10], 2):
        for b in pieces[j:]:
            count += 1
            a = pieces[i]
            if a[4] != b[4]:
                continue
            I = (0, 1) if a[4] == "L" else (0, 2)
            if all(a[k] == b[k] for k in I):
                l = {"LR": 3, "RL": 5, "RR": 1}[a[0]+a[2]]
                require(a[4] == "R" and a[l] != b[l], "Report witness")
    require(count == 64, "Orbit scope")
    # The alleged matching for non-e tests overlooks earlier errors on af, bf, df.
    # Give an adversarial win after abc -> b, then abd, for every response, and
    # after abc -> c, then abf. Track only pairs that have incurred errors.
    @lru_cache(None)
    def refute(history, errors, current):
        for x in current:
            charged = list(errors)
            for y in current:
                if x != y:
                    charged.append("".join(sorted(x+y)))
            if max(Counter(charged).values()) > 2:
                continue
            if len(history) >= 5 or not any(
                refute(history+(current,), tuple(sorted(charged)), other)
                for other in triples if other not in history and
                len(set(other) & set(current)) == 2):
                return False
        return True
    triples = ["".join(z) for z in combinations("abcdf", 3) if "".join(z) != "adf"]
    for pairs, t in [(("ab", "bc"), "abd"), (("ac", "bc"), "abf")]:
        require(refute(("abc",), ("af", "bf", "df", "ef")+pairs, t), "Six-test obstruction")
    print("Checked v4 65, 468, 498, 521 and projection, orbit and six-test objections")
