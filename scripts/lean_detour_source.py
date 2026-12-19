"""Replay published Lean transcripts and validate the saved decision points and evidence."""
from pathlib import Path
import argparse, gzip, hashlib, json

ROOT = Path(__file__).resolve().parents[1]


def js(x):
    return json.dumps(x, ensure_ascii=False, separators=(",", ":"))


def decode(s):
    if not isinstance(s, str):
        return js(s)
    try:
        x = json.loads(s)
        if isinstance(x, dict):
            return "\n".join(
                str(k) + " = " + (v if isinstance(v, str) else js(v))
                for k, v in x.items()
            )
    except ValueError:
        pass
    return s


def render(m):
    out = []
    for i, msg in enumerate(m):
        out.append(f"\n── message {i} · {msg.get('role')} ──\n")
        for k in ("reasoning_content", "think", "content", "tool_calls"):
            v = msg.get(k)
            if not v:
                continue
            if k == "tool_calls":
                for call in v:
                    f = call.get("function", call)
                    out.append(
                        f"[call {f.get('name','')} {call.get('id','')}]\n"
                        + decode(f.get("arguments", f))
                        + "\n"
                    )
            else:
                out.append(f"[{k}]\n" + (v if isinstance(v, str) else js(v)) + "\n")
        if msg.get("tool_call_id"):
            out.append("[in reply to " + str(msg["tool_call_id"]) + "]\n")
    return "".join(out)


def fmt(v):
    if isinstance(v, str):
        return v
    return js(v)


def parts(m):
    for k in ("reasoning", "reasoning_content", "content"):
        if m.get(k):
            yield "[" + k + "]\n" + fmt(m[k])
    if m.get("tool_calls"):
        for c in m["tool_calls"]:
            f = c["function"]
            a = f["arguments"]
            try:
                a = json.loads(a) if isinstance(a, str) else a
            except ValueError:
                pass
            yield "[call " + f["name"] + " " + str(c.get("id", "")) + "]\n" + "\n".join(
                str(k) + " = " + fmt(v) for k, v in a.items()
            ) if isinstance(a, dict) else "[call " + f["name"] + "]\n" + fmt(a)
    if m.get("tool_call_id"):
        yield "[tool_call_id " + str(m["tool_call_id"]) + "]"
    if m.get("reasoning_details") and not m.get("reasoning"):
        for d in m["reasoning_details"]:
            if d.get("text"):
                yield "[reasoning record]\n" + d["text"]


def blueprint(record):
    ep = record["episode"]
    lines = []
    seen = {}
    history = {}
    for no, x in enumerate(record["steps"], 1):
        req = x["request"]
        lines.append(f"\n── round {no}: environment and visible conversation ──\n")
        if req.get("tools") and js(req["tools"]) not in history:
            lines.append("[tool interface]\n" + js(req["tools"]) + "\n")
            history[js(req["tools"])] = no
        elif req.get("tools"):
            lines.append(
                "[same tool interface as round "
                + str(history[js(req["tools"])])
                + "]\n"
            )
        for mi, m in enumerate(req["messages"]):
            v = "\n".join(parts(m))
            key = (m.get("role"), v)
            if key in seen:
                lines.append(
                    "[same " + str(key[0]) + " message as " + seen[key] + "]\n"
                )
                continue
            if v:
                lines.append(f"[{m.get('role')}, request {no}.{mi}]\n" + v + "\n")
            seen[key] = f"request {no}.{mi}"
        m = x["response"]["choices"][0]["message"]
        v = "\n".join(parts(m))
        lines.append(f"[assistant reply {no}]\n" + v + "\n")
        seen[("assistant", v)] = f"reply {no}"
    # The endpoint is evidence only. Any visible prefix must end inside a real step.
    lines.append(
        "\n── terminal verifier result ──\n"
        + js(
            {
                "outcome": ep["outcome"],
                "solved_at_step": ep.get("solved_at_step"),
                "last_step": ep["steps"][-1] if ep["steps"] else None,
            }
        )
        + "\n"
    )
    return "".join(lines)


def reconstruct(question):
    source = question["source"]
    ref = question["source_record"]
    path = ROOT / "data" / "raw" / "lean_detour" / source / ref["raw_file"]
    with gzip.open(path, "rt") as fh:
        raw = json.load(fh)
    outcome = ""
    if source == "goedel":
        stream = render(raw["messages"])
    elif source == "davinci":
        if ref["config"] == "messages":
            run = raw
            metadata = json.loads(run["metadata"])
            if (
                metadata["status"] != "passed"
                or metadata["dvp_sft"]["verification_reason"] != "verified_exact_target"
                or run["problem_id"] != ref["source_id"]
                or run["id"] != ref["trajectory_id"]
            ):
                raise ValueError(question["id"] + " SFT source mismatch")
        else:
            run = raw["successful_trajectories"][0]
            if not json.loads(run["metadata"])["dvp_rl"]["verification"]["success"]:
                raise ValueError(question["id"] + " RL verification failed")
        stream = render(run["messages"])
        outcome = "\n".join(
            "FILE " + f["path"] + "\n" + f["content"] for f in run["source_files"]
        )
    elif source == "blueprint":
        stream = blueprint(raw)
    elif source == "leanstral":
        stream = render(raw["events"])
        outcome = raw["final_module"]
        if other := question.get("competitor_source"):
            with gzip.open(path.with_name(other["raw_file"]), "rt") as fh:
                attempt = json.load(fh)
            history = render(attempt["events"])
            event = other["event"]
            if (
                any(attempt[k] != raw[k] for k in ("target", "problem_id", "repository", "revision"))
                or any(attempt[k] != other[k] for k in ("path", "problem_id", "repository", "revision"))
                or attempt["path"] == raw["path"]
                or attempt["metadata"]["verdict"] != other["verdict"]
                or hashlib.sha256(history.encode()).hexdigest() != other["trajectory_sha256"]
                or history[event["start"] : event["end"]] != event["quote"]
            ):
                raise ValueError(question["id"] + " competitor source mismatch")
    else:
        raise ValueError("Unknown source " + source)
    if hashlib.sha256(stream.encode()).hexdigest() != ref["trajectory_sha256"]:
        raise ValueError(question["id"] + " transcript hash mismatch")
    cut = question["fork"]["start"]
    if (
        stream[:cut] != question["prefix"]
        or len(stream) != question["trajectory_chars"]
    ):
        raise ValueError(question["id"] + " prefix mismatch")
    previous = -1
    names = (
        ("chosen_strategy", "success")
        if question.get("method") == "reference_vs_constructed"
        else ("attempt", "obstacle", "repair", "success")
    )
    events = [question["fork"]] + [question["events"][k] for k in names]
    for event in events:
        external = event.get("artifact") == "outcome"
        artifact = outcome if external else stream
        if artifact[event["start"] : event["end"]] != event["quote"]:
            raise ValueError(question["id"] + " quote mismatch")
        if not external and event["start"] < previous:
            raise ValueError(question["id"] + " event order mismatch")
        previous = event["start"]
    return stream


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--id", help="Print the original trajectory for this question")
    parser.add_argument(
        "--prefix", action="store_true", help="Print only its pre-decision history"
    )
    args = parser.parse_args()
    checked = 0
    for file in sorted((ROOT / "outputs" / "extras" / "lean_detour").glob("*/questions.jsonl")):
        for line in file.read_text(encoding="utf8").splitlines():
            q = json.loads(line)
            if args.id and q["id"] != args.id:
                continue
            stream = reconstruct(q)
            checked += 1
            if args.id:
                print(q["prefix"] if args.prefix else stream, end="")
                return
    if args.id:
        parser.error("Unknown question ID")
    print(f"Verified {checked} question prefixes, source hashes and event sequences.")


if __name__ == "__main__":
    main()
