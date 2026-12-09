"""The data pipeline's declaration from a builder trace: tools/pipeline/builders.json, read by dodo.py (doit).

tools/check/reproduce_builders.py --trace TRACE.json runs every builder of its list under strace and records the files
each opens. This script turns that record into one entry per builder invocation:

  task      unique task name (the builder, with its arguments where it is invoked more than once)
  builder   tools/build/<builder>.py
  args      its arguments, CAPRI's locations as $EXPORTS, $SOURCES and $REFERENCE (tools/lib/paths.py)
  inputs    the repository files it reads (data under capri_data, settings), its own outputs left out
  code      the Python files of the repository it runs
  external  CAPRI's files it reads (exports, dumps, source tree; docs/EXTERNAL_SOURCES.md), as such paths, and the
            raw set's sources it reads as $RAW/capri/<folder>/<file> (tools/check/reproduce_builders.raw_source)
  outputs   the repository files it writes

and stops where the declaration could not be a pipeline: a file with two writers, or a cycle (a builder depending,
through the files, on its own output). The order is not written: doit derives it from inputs and outputs.

    python tools/check/make_pipeline.py TRACE.json           # writes tools/pipeline/builders.json
    python tools/check/make_pipeline.py TRACE.json --check   # reports, writes nothing
    python tools/check/make_pipeline.py TRACE.json --merge   # a partial trace (reproduce_builders.py --only ...):
                                                             # its invocations replace or join the current file's

--merge (9 December 2026): the traced invocations' entries replace those of the same command in the current
builders.json and new ones are added; every other entry is kept as it is. The checks (two writers, cycles, task names)
run on the merged list. A task's name is the one the whole list gives it (the builder, with its arguments where the
merged list invokes it more than once).
"""
from __future__ import annotations

import argparse
import collections
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "tools" / "pipeline" / "builders.json"
sys.path.insert(0, str(ROOT / "tools" / "check"))
from reproduce_builders import placeholder  # noqa: E402  ($EXPORTS, $SOURCES, $REFERENCE)
#: the repository's git store: a builder reading the repository's history (convert_sources, git show) reads it;
#: those objects are the repository, not an external source
GIT_DIR = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=ROOT,
                         capture_output=True, text=True).stdout.strip()


def merged_trace(partial: dict) -> dict:
    """The current builders.json as a trace (its entries back to {command: reads, writes, code, external}), with the
    partial trace's commands replacing or joining them (--merge)."""
    cur = json.load(open(OUT))["tasks"]
    out = {}
    for t in cur:
        cmd = " ".join([t["builder"], *t["args"]])
        out[cmd] = {"reads": list(t["inputs"]), "writes": list(t["outputs"]), "rewrites": [], "code": list(t["code"]),
                    "external": list(t["external"]), "_placeheld": True, "_task": t["task"]}
    out.update(partial)
    # a kept entry keeps its name unless the merge changes how many times its builder is invoked
    n_cur = collections.Counter(t["builder"] for t in cur)
    n_new = collections.Counter(k.split()[0] for k in out)
    for d in out.values():
        if d.get("_task") and n_new[d["_task"].split(":")[0]] != n_cur[d["_task"].split(":")[0]]:
            d.pop("_task")
    return out


def build(trace: dict) -> tuple[list, list]:
    names = collections.Counter(k.split()[0] for k in trace)
    tasks, problems = [], []
    for key, d in trace.items():
        parts = key.split()
        builder, args = parts[0], parts[1:]
        # a builder invoked more than once: named by its arguments, a path by its file name (6 November 2026: the full
        # paths made names longer than the cut and two collided; file names also keep the names when a folder moves)
        name = d.get("_task") or (builder if names[builder] == 1 else builder + ":" + "_".join(
            a.rsplit("/", 1)[-1].lstrip("-") for a in args)[:80])
        if d.get("_placeheld"):
            # an entry kept from the current file (--merge): as it stands there
            tasks.append({"task": name, "builder": builder, "args": args, "inputs": d["reads"], "code": d["code"],
                          "external": d["external"], "outputs": d["writes"]})
            continue
        outs = sorted(set(d["writes"]) | set(d["rewrites"]))
        ins = sorted(set(d["reads"]) - set(outs))
        # a builder's own temporary files (tempfile) are not sources
        # nor is the repository's git store
        ext = [x for x in d["external"] if not x.startswith(tempfile.gettempdir().rstrip("/") + "/")
               and not (GIT_DIR and x.startswith(GIT_DIR.rstrip("/") + "/"))]
        tasks.append({"task": name, "builder": builder, "args": args, "inputs": ins,
                      "code": sorted(d["code"]), "external": sorted(placeholder(x) for x in ext),
                      "outputs": outs})
    writers = collections.defaultdict(list)
    for t in tasks:
        for f in t["outputs"]:
            writers[f].append(t["task"])
    for f, w in sorted(writers.items()):
        if len(w) > 1:
            problems.append(f"two writers of {f}: {w}")
    for n, k in sorted(collections.Counter(t["task"] for t in tasks).items()):
        if k > 1:
            problems.append(f"task name {n} given {k} times")
    # cycles: Tarjan over task -> task edges (writer of an input -> reader)
    by = {t["task"]: t for t in tasks}
    G = collections.defaultdict(set)
    for t in tasks:
        for f in t["inputs"]:
            for w in writers.get(f, ()):
                if w != t["task"]:
                    G[w].add(t["task"])
    idx, low, st, on, comps, c = {}, {}, [], set(), [], [0]
    sys.setrecursionlimit(10000)

    def visit(v):
        idx[v] = low[v] = c[0]; c[0] += 1; st.append(v); on.add(v)
        for w in G[v]:
            if w not in idx:
                visit(w); low[v] = min(low[v], low[w])
            elif w in on:
                low[v] = min(low[v], idx[w])
        if low[v] == idx[v]:
            comp = []
            while True:
                w = st.pop(); on.discard(w); comp.append(w)
                if w == v:
                    break
            comps.append(comp)
    for v in by:
        if v not in idx:
            visit(v)
    for comp in comps:
        if len(comp) > 1:
            via = sorted({f for a in comp for b in comp if a != b for f in by[b]["inputs"] if a in writers.get(f, ())})
            problems.append(f"cycle of {len(comp)} tasks {sorted(comp)} through {via}")
    return tasks, problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("trace")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--merge", action="store_true", help="a partial trace into the current builders.json")
    a = ap.parse_args()
    trace = json.load(open(a.trace))
    tasks, problems = build(merged_trace(trace) if a.merge else trace)
    if a.merge:
        # the current file's own problems (entries written by hand before) are reported, not held against the merge
        known = set(build(merged_trace({}))[1])
        for p_ in sorted(set(problems) & known):
            print("  (in the current file already) " + p_)
        problems = [p_ for p_ in problems if p_ not in known]
    n_in = sum(len(t["inputs"]) for t in tasks)
    print(f"{len(tasks)} tasks, {n_in} repository inputs, {sum(len(t['outputs']) for t in tasks)} outputs; "
          f"{len(problems)} problems")
    for p in problems:
        print("  " + p)
    if problems:
        sys.exit(1)
    if not a.check:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps({"_doc": "the data pipeline, one entry per builder invocation; generated by "
                                   "tools/check/make_pipeline.py from a builder trace; read by dodo.py",
                                   "tasks": tasks}, indent=1) + "\n")
        print(f"wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
