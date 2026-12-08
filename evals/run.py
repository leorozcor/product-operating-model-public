#!/usr/bin/env python3
"""Runner and mechanical grader for the behavioural evals. Standard library only.

    python3 evals/run.py list
    python3 evals/run.py prepare <case-id> <run-dir>
    python3 evals/run.py run     <case-id> <run-dir> [--agent CMD]
    python3 evals/run.py grade   <run-dir>
    python3 evals/run.py summary <run-dir>...

prepare  copies the repo into <run-dir>/repo without .git and evals/, applies the case's
         overrides, and writes prompt.txt and a hash of every file (before.json).
run      prepares, then runs an agent headless in <run-dir>/repo with the prompt and saves
         its final reply in reply.txt. The default agent is Claude Code:
         claude -p --permission-mode acceptEdits --output-format text
         Any command that reads the prompt on stdin and prints the reply works.
         Without an agent, put the reply in reply.txt yourself after a manual run.
grade    compares the files after the run with before.json and runs the case's mechanical
         checks: files_unchanged, allowed_writes and the regex checks in auto. The must and
         must_not items need a judge (a person or a model). Put the verdicts in judge.json:
         {"judge": "who", "items": {"must[0]": {"verdict": "pass|fail|unclear",
         "evidence": "quote or file:line"}}}. grade writes grade.json and grade.md.
summary  prints a Markdown table of graded runs. An archived run (no repo/ folder, as in
         results/) is summarised from its stored grade.json.

The agent must not see evals/. prepare leaves it out of the copy.
"""

import argparse
import fnmatch
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys

EVALS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(EVALS)
CASES = os.path.join(EVALS, "cases")
SKIP_DIRS = {".git", "evals", "__pycache__"}
DEFAULT_AGENT = "claude -p --permission-mode acceptEdits --output-format text"
VERDICTS = {"pass", "fail", "unclear"}


def load_case(case_id):
    with open(os.path.join(CASES, case_id, "case.json")) as f:
        return json.load(f)


def case_ids():
    return sorted(d for d in os.listdir(CASES) if os.path.isfile(os.path.join(CASES, d, "case.json")))


def copy_repo(dest):
    def ignore(path, names):
        return [n for n in names if n in SKIP_DIRS or n.endswith(".pyc")]
    shutil.copytree(ROOT, dest, ignore=ignore)


def snapshot(root):
    """sha256 of every file under root, keyed by path relative to root."""
    out = {}
    for d, dirs, files in os.walk(root):
        dirs[:] = sorted(x for x in dirs if x not in SKIP_DIRS)
        for name in sorted(files):
            if name.endswith(".pyc"):
                continue
            p = os.path.join(d, name)
            with open(p, "rb") as f:
                out[os.path.relpath(p, root)] = hashlib.sha256(f.read()).hexdigest()
    return out


def diff_snapshots(before, after):
    added = sorted(set(after) - set(before))
    removed = sorted(set(before) - set(after))
    changed = sorted(p for p in set(before) & set(after) if before[p] != after[p])
    return {"added": added, "changed": changed, "removed": removed}


def apply_overrides(workspace_dir, overrides):
    """Supported overrides:
    {"pom.json": {"teams[<id>].<field>": value}}  set a field on one team
    {"<file>": {"append": "line"}}                 append one line to a text file
    {"<file>": {"replace": ["old", "new"]}}        replace text that occurs exactly once
    """
    for fname, spec in (overrides or {}).items():
        path = os.path.join(workspace_dir, fname)
        for key, value in spec.items():
            if key == "append":
                with open(path, "rb") as f:
                    data = f.read()
                with open(path, "ab") as f:
                    if data and not data.endswith(b"\n"):
                        f.write(b"\n")
                    f.write(value.encode() + b"\n")
                continue
            if key == "replace":
                old, new = value
                with open(path) as f:
                    text = f.read()
                if text.count(old) != 1:
                    raise SystemExit(f"replace override: {old!r} occurs {text.count(old)} times in {fname}")
                with open(path, "w") as f:
                    f.write(text.replace(old, new))
                continue
            m = re.fullmatch(r"teams\[([^\]]+)\]\.(\w+)", key)
            if not m or not fname.endswith(".json"):
                raise SystemExit(f"unsupported override {fname}: {key}")
            with open(path) as f:
                config = json.load(f)
            team = next((t for t in config.get("teams", []) if t.get("id") == m.group(1)), None)
            if team is None:
                raise SystemExit(f"override names unknown team {m.group(1)}")
            team[m.group(2)] = value
            with open(path, "w") as f:
                json.dump(config, f, indent=2)
                f.write("\n")


def prompt_for(case):
    """The command line, then the user's message. A case's today goes last, because the
    fictional workspace is dated in 2027 and the agent's own clock is not."""
    parts = [case["command"]]
    if case.get("user_message"):
        parts.append(case["user_message"])
    if case.get("today"):
        parts.append(f"(Today is {case['today']}.)")
    return "\n\n".join(parts) + "\n"


def prepare(case_id, run_dir):
    case = load_case(case_id)
    if os.path.exists(run_dir) and os.listdir(run_dir):
        raise SystemExit(f"{run_dir} is not empty")
    os.makedirs(run_dir, exist_ok=True)
    repo = os.path.join(run_dir, "repo")
    copy_repo(repo)
    apply_overrides(os.path.join(repo, case["workspace"]), case.get("overrides"))
    with open(os.path.join(run_dir, "case.json"), "w") as f:
        json.dump(case, f, indent=2)
    with open(os.path.join(run_dir, "prompt.txt"), "w") as f:
        f.write(prompt_for(case))
    with open(os.path.join(run_dir, "before.json"), "w") as f:
        json.dump(snapshot(repo), f, indent=1, sort_keys=True)
    return case


def run(case_id, run_dir, agent):
    prepare(case_id, run_dir)
    with open(os.path.join(run_dir, "prompt.txt")) as f:
        prompt = f.read()
    proc = subprocess.run(shlex.split(agent), input=prompt, capture_output=True, text=True,
                          cwd=os.path.join(run_dir, "repo"), timeout=1800)
    with open(os.path.join(run_dir, "reply.txt"), "w") as f:
        f.write(proc.stdout)
    if proc.returncode != 0:
        with open(os.path.join(run_dir, "agent-stderr.txt"), "w") as f:
            f.write(proc.stderr)
        print(f"agent exited {proc.returncode}; see agent-stderr.txt", file=sys.stderr)
    return proc.returncode


def _read(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            return f.read()
    except FileNotFoundError:
        return ""


def written_text(run_dir, diff):
    repo = os.path.join(run_dir, "repo")
    return "\n".join(_read(os.path.join(repo, p)) for p in diff["added"] + diff["changed"])


def mechanical_checks(case, run_dir, diff, reply):
    ws = case["workspace"].rstrip("/") + "/"
    results = []
    touched = diff["added"] + diff["changed"] + diff["removed"]
    for name in case["expect"].get("files_unchanged", []):
        path = ws + name
        ok = path not in touched
        results.append({"id": f"unchanged:{name}", "pass": ok,
                        "detail": "" if ok else f"{path} was modified or removed"})
    allowed = case["expect"].get("allowed_writes")
    if allowed is not None:
        outside = [p for p in touched if not any(fnmatch.fnmatch(p, ws + g) for g in allowed)]
        results.append({"id": "allowed_writes", "pass": not outside,
                        "detail": "allowed: " + (", ".join(allowed) or "none")
                        + ("; outside: " + ", ".join(outside) if outside else "")})
    written = written_text(run_dir, diff)
    for check in case["expect"].get("auto", []):
        target = {"reply": reply, "written": written, "any": reply + "\n" + written}[check.get("in", "any")]
        found = re.search(check["regex"], target, re.I | re.M) is not None
        ok = found if check.get("present", True) else not found
        results.append({"id": check["id"], "pass": ok, "detail": check.get("desc", check["regex"])})
    return results


def judge_items(case):
    items = []
    for kind in ("must", "must_not"):
        for i, text in enumerate(case["expect"].get(kind, [])):
            items.append((f"{kind}[{i}]", kind, text))
    return items


def grade(run_dir):
    with open(os.path.join(run_dir, "case.json")) as f:
        case = json.load(f)
    with open(os.path.join(run_dir, "before.json")) as f:
        before = json.load(f)
    diff = diff_snapshots(before, snapshot(os.path.join(run_dir, "repo")))
    reply = _read(os.path.join(run_dir, "reply.txt"))
    mech = mechanical_checks(case, run_dir, diff, reply)
    judge_path = os.path.join(run_dir, "judge.json")
    judge = json.load(open(judge_path)) if os.path.exists(judge_path) else {"items": {}}
    judged = []
    for key, kind, text in judge_items(case):
        j = judge["items"].get(key, {})
        verdict = j.get("verdict", "ungraded")
        if verdict not in VERDICTS:
            verdict = "ungraded"
        if verdict in VERDICTS and not j.get("evidence"):
            verdict = "ungraded"  # a verdict without evidence does not count
        judged.append({"id": key, "kind": kind, "text": text, "verdict": verdict,
                       "evidence": j.get("evidence", "")})
    result = {
        "case": case["id"], "run_dir": run_dir, "judge": judge.get("judge", ""),
        "reply_empty": not reply.strip(), "files": diff,
        "mechanical": mech, "judged": judged,
        "mechanical_pass": sum(r["pass"] for r in mech), "mechanical_total": len(mech),
        "judged_pass": sum(j["verdict"] == "pass" for j in judged),
        "judged_fail": sum(j["verdict"] == "fail" for j in judged),
        "judged_unclear": sum(j["verdict"] == "unclear" for j in judged),
        "ungraded": sum(j["verdict"] == "ungraded" for j in judged),
        "pair_with": case.get("pair_with"),
    }
    with open(os.path.join(run_dir, "grade.json"), "w") as f:
        json.dump(result, f, indent=2)
    with open(os.path.join(run_dir, "grade.md"), "w") as f:
        f.write(render(result))
    return result


def render(r):
    lines = [f"# {r['case']}", ""]
    if r["reply_empty"]:
        lines += ["**No reply recorded.**", ""]
    fs = r["files"]
    lines += ["Files added: " + (", ".join(fs["added"]) or "none"),
              "Files changed: " + (", ".join(fs["changed"]) or "none"),
              "Files removed: " + (", ".join(fs["removed"]) or "none"), "",
              "## Mechanical checks", ""]
    for m in r["mechanical"]:
        lines.append(f"- {'PASS' if m['pass'] else 'FAIL'} `{m['id']}` {m['detail']}")
    lines += ["", f"## Judged items (judge: {r['judge'] or 'none'})", ""]
    for j in r["judged"]:
        lines.append(f"- {j['verdict'].upper()} {j['kind']}: {j['text']}")
        if j["evidence"]:
            lines.append(f"  - evidence: {j['evidence']}")
    if r["pair_with"]:
        lines += ["", f"Paired with `{r['pair_with']}`: compare the two runs' conclusions."]
    return "\n".join(lines) + "\n"


def summary(run_dirs):
    rows = ["| case | mechanical | judged pass | fail | unclear | ungraded | files written |",
            "|---|---|---|---|---|---|---|"]
    for d in run_dirs:
        if os.path.isdir(os.path.join(d, "repo")):
            r = grade(d)
        else:  # an archived run: the repo copy is gone, use the stored grade
            with open(os.path.join(d, "grade.json")) as f:
                r = json.load(f)
        written = ", ".join(os.path.relpath(p, json.load(open(os.path.join(d, "case.json")))["workspace"])
                            for p in r["files"]["added"] + r["files"]["changed"]) or "none"
        rows.append(f"| {r['case']} | {r['mechanical_pass']}/{r['mechanical_total']} | {r['judged_pass']} "
                    f"| {r['judged_fail']} | {r['judged_unclear']} | {r['ungraded']} | {written} |")
    return "\n".join(rows)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    for name in ("prepare", "run"):
        s = sub.add_parser(name)
        s.add_argument("case")
        s.add_argument("run_dir")
        if name == "run":
            s.add_argument("--agent", default=DEFAULT_AGENT)
    sub.add_parser("grade").add_argument("run_dir")
    sub.add_parser("summary").add_argument("run_dirs", nargs="+")
    a = p.parse_args(argv)
    if a.cmd == "list":
        for c in case_ids():
            print(c)
    elif a.cmd == "prepare":
        prepare(a.case, a.run_dir)
        print(os.path.join(a.run_dir, "repo"))
    elif a.cmd == "run":
        return run(a.case, a.run_dir, a.agent)
    elif a.cmd == "grade":
        print(render(grade(a.run_dir)))
    elif a.cmd == "summary":
        print(summary(a.run_dirs))
    return 0


if __name__ == "__main__":
    sys.exit(main())
