"""IPOPT's linear solvers on the model's problems: the same runs with each solver, their time and their results
against MUMPS's (CasADi's IPOPT, the default). Not CAPRI's (CAPRI solves with CONOPT in GAMS); a benchmark for the
choice of supply.nlp_linear_solver and market.ipopt_linear_solver, written for the cloud (1 December 2026, the project
lead: "ok try when you have time ... then prepare some tests for the cloud").

The configurations (--configs, comma-separated; each run in its own process, the IPOPT library of a process being
fixed at its first solve, capri_mod/utils/ipopt_library.py):

  mumps          CasADi's IPOPT with MUMPS (the default)
  mumps-T        the same with T BLAS threads (OPENBLAS_NUM_THREADS = T; CasADi's MUMPS is sequential, its BLAS
                 OpenBLAS 0.3.24 with pthreads) and run.n_workers = 1, as spral-T and pardisomkl-T: compare
                 configurations of the same T (the same processes and threads). Worker processes and threads are not
                 used together (the project lead, 2 December 2026; ipopt_library.check_no_mixed): a T > 1
                 configuration runs without workers (until then run.n_workers = the cores over T)
  pardisomkl     IPOPT built with Intel MKL's PARDISO (--pardiso-lib: tools/solvers/build_ipopt_pardiso_mkl.py), one
                 MKL thread per worker
  pardisomkl-T   the same with T threads (supply.nlp_omp_threads and MKL_NUM_THREADS = T) and run.n_workers = 1
  ma27, ma57     CasADi's IPOPT with Coin-HSL's solver (--hsllib: the user's own HSL library; HSL may not be
                 redistributed)
  spral          IPOPT with SPRAL in OpenMP (--spral-lib: tools/solvers/build_ipopt_spral_omp.py), one thread per worker
  spral-T        the same with T OpenMP threads (supply.nlp_omp_threads = T) and run.n_workers = 1: the starting
                 process takes the T threads (no fork; CasADi's own SPRAL is built without OpenMP, so one thread
                 whatever the setting)

The workloads (--workloads):

  pair     CAPRI's Green Deal 2030 step on IR010000 and DK000000 (tools/run/run_f2f_2030.py --scenario greendeal2030
           --regions), the gates' pair
  eu       the same step on the full EU (the checkpoints' Green Deal run)
  ctax     the carbon tax scenario (capri_data/scenarios/carbontax, the checkpoints' CARBON_TAX_50) on the pair
  market   the market system's IPOPT solve (CAPRI's one-NLP form) on the solver battery's shocks from the solved base
           with the zero Hessian (tools/check/market_solver_battery.py --methods ipopt:<solver>, market.ipopt_hessian
           "zero"): on soft wheat +5% 136 IPOPT iterations with MUMPS, about 95% of the time in the factorisation of
           the 24,024-row KKT system (30 November 2026), so the linear solver's test; from the fixed point's
           equilibrium IPOPT stops after one iteration, and the L-BFGS Hessian gave no result in 21 minutes

Written to --out: one folder per configuration and workload (the run's pickle, settings and log), results.csv
(configuration, workload, exit status, wall seconds, the run's own seconds, outer iterations and convergence, the
regional solves not optimal, and the largest relative difference of the EU prices, activity totals and output totals
from the mumps run of the workload; for market the battery's lines) and summary.md.

    python tools/check/bench_ipopt_linear_solvers.py --out DIR [--configs mumps,pardisomkl,pardisomkl-4]
           [--workloads pair,market] [--pardiso-lib LIB] [--hsllib LIB] [--spral-lib LIB] [--set key=value ...]
"""
from __future__ import annotations

import argparse
import csv
import os
import pickle
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAIR = "IR010000,DK000000"
WORKLOADS = {
    "pair": ["--scenario", "greendeal2030", "--regions", PAIR],
    "eu": ["--scenario", "greendeal2030"],
    "ctax": ["--scenario", "carbontax", "--regions", PAIR],
}


def config(name: str, a) -> tuple:
    """(settings as --set pairs, environment) of a configuration."""
    env = {"OPENBLAS_NUM_THREADS": "1", "OMP_NUM_THREADS": "1", "MKL_NUM_THREADS": "1", "PYTHONHASHSEED": "0",
           # MKL's GNU OpenMP layer for every MKL user of the process (the IPOPT library's and pypardiso's mkl_rt)
           "MKL_THREADING_LAYER": "GNU"}
    if name == "mumps" or name.startswith("mumps-"):
        # CasADi's MUMPS is the sequential build; its dense kernels go to CasADi's OpenBLAS (0.3.24, pthreads,
        # MAX_THREADS=16), so "mumps-T" gives it T BLAS threads with the same processes as "spral-T" and
        # "pardisomkl-T" (run.n_workers = 1: no worker processes with threads): the same processes and threads
        t = int(name.split("-")[1]) if "-" in name else 1
        if t == 1:
            return [], env
        env["OPENBLAS_NUM_THREADS"] = str(t)
        return [f"supply.nlp_omp_threads={t}", "run.n_workers=1"], env
    if name.startswith("pardisomkl"):
        if not a.pardiso_lib:
            sys.exit(f"{name}: --pardiso-lib (tools/solvers/build_ipopt_pardiso_mkl.py)")
        t = int(name.split("-")[1]) if "-" in name else 1
        sets = [f"supply.nlp_ipopt_library={a.pardiso_lib}", "supply.nlp_linear_solver=pardisomkl",
                "market.ipopt_linear_solver=pardisomkl", f"supply.nlp_omp_threads={t}"]
        if t > 1:
            sets.append("run.n_workers=1")
            env["MKL_NUM_THREADS"] = str(t)
        return sets, env
    if name in ("ma27", "ma57", "ma86", "ma97"):
        if not a.hsllib:
            sys.exit(f"{name}: --hsllib (the user's Coin-HSL library)")
        return [f"supply.nlp_linear_solver={name}", f"supply.nlp_hsllib={a.hsllib}",
                f"market.ipopt_linear_solver={name}", f"market.hsl_library={a.hsllib}"], env
    if name == "spral" or name.startswith("spral-"):
        if not a.spral_lib:
            sys.exit(f"{name}: --spral-lib (tools/solvers/build_ipopt_spral_omp.py)")
        env.update({"OMP_CANCELLATION": "TRUE", "OMP_PROC_BIND": "TRUE"})
        t = int(name.split("-")[1]) if "-" in name else 1
        sets = [f"supply.nlp_ipopt_library={a.spral_lib}", "supply.nlp_linear_solver=spral",
                "market.ipopt_linear_solver=spral", f"supply.nlp_omp_threads={t}"]
        if t > 1:
            # the threads reach the starting process (the market's IPOPT) only without workers: a process that ran
            # OpenMP on several threads hangs the workers it forks (capri_mod/utils/ipopt_library.py)
            sets.append("run.n_workers=1")
        return sets, env
    sys.exit(f"unknown configuration {name!r}")


def run(cmd, env, log: Path) -> tuple:
    """(exit status, wall seconds) of a command, its output to log."""
    t0 = time.time()
    with open(log, "w", encoding="utf-8") as fh:
        r = subprocess.run(cmd, cwd=ROOT, stdout=fh, stderr=subprocess.STDOUT,
                           env={**os.environ, **env, "PYTHONPATH": str(ROOT)})
    return r.returncode, time.time() - t0


def _flat(x, pre="") -> dict:
    """{key: float} of a nested dict / Series / tuple of numbers (the run pickle's parts)."""
    out = {}
    if hasattr(x, "to_dict") and not isinstance(x, dict):
        x = x.to_dict()
    if isinstance(x, dict):
        for k, v in x.items():
            out.update(_flat(v, f"{pre}{k}|"))
    elif isinstance(x, (list, tuple)):
        for i, v in enumerate(x):
            out.update(_flat(v, f"{pre}{i}|"))
    else:
        try:
            v = float(x)
        except (TypeError, ValueError):
            return out
        if v == v:
            out[pre.rstrip("|")] = v
    return out


def max_rel(a: dict, b: dict) -> float:
    """The largest |a - b| / max(|b|, 1e-9 x the largest |b|) over the keys of b (nan where a key is missing)."""
    if not b:
        return float("nan")
    scale = max(abs(v) for v in b.values()) or 1.0
    d = 0.0
    for k, v in b.items():
        if k not in a:
            return float("nan")
        d = max(d, abs(a[k] - v) / max(abs(v), 1e-9 * scale))
    return d


def run_record(pkl: Path) -> dict:
    """The parts of a run pickle the comparison reads (the run is this benchmark's own: not an uploaded file)."""
    with open(pkl, "rb") as fh:
        r = pickle.load(fh)
    m = r.get("meta", {})
    return {"prices": _flat(r.get("prices", {})), "act": _flat(r.get("act", ())), "out": _flat(r.get("out", ())),
            "seconds": m.get("seconds"), "it": m.get("it"), "conv": m.get("conv"),
            "nonopt": sum(len(v or []) for v in (m.get("nlp_nonoptimal") or {}).values())}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--configs", default="mumps,pardisomkl")
    ap.add_argument("--workloads", default="pair,market")
    ap.add_argument("--pardiso-lib", default="")
    ap.add_argument("--hsllib", default="")
    ap.add_argument("--spral-lib", default="")
    ap.add_argument("--shocks", default="wheat+5", help="the market battery's shocks (comma-separated)")
    ap.add_argument("--set", action="append", default=[], help="a setting for every run (section.key=value)")
    ap.add_argument("--ref", action="append", default=[],
                    help="WORKLOAD=RUN.pkl: an existing MUMPS run of the workload (run_f2f_2030.py with the same "
                         "options and settings) as the comparison's reference, in place of a mumps run here")
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    configs = [c for c in a.configs.split(",") if c]
    if "mumps" in configs:
        configs = ["mumps"] + [c for c in configs if c != "mumps"]     # the reference of the comparison first
    rows = []
    refs = dict(r.split("=", 1) for r in a.ref)
    for wl in [w for w in a.workloads.split(",") if w]:
        ref = run_record(Path(refs[wl])) if wl in refs else None
        for c in configs:
            if c == "mumps" and wl in refs:
                continue                        # the given reference is the mumps run of the workload
            sets, env = config(c, a)
            sets = sets + list(a.set)
            d = a.out / f"{wl}__{c}"
            d.mkdir(exist_ok=True)
            if wl == "market":
                ls = next((b for b in ("mumps", "spral", "pardisomkl") if c == b or c.startswith(b + "-")), c)
                cmd = [sys.executable, "tools/check/market_solver_battery.py", "--shocks", a.shocks,
                       "--methods", f"ipopt:{ls}"] + sum((["--set", s]
                                                          for s in ["market.ipopt_hessian=zero"] + sets), [])
                st, sec = run(cmd, env, d / "log.txt")
                lines = [l.strip() for l in open(d / "log.txt", encoding="utf-8", errors="replace")
                         if re.match(r"\s*(ipopt\S*|\S+: fixed point)", l)]
                rows.append({"config": c, "workload": wl, "status": st, "wall_s": round(sec, 1),
                             "battery": " | ".join(lines)})
                print(f"{wl} {c}: exit {st}, {sec:.0f} s", flush=True)
                continue
            if wl not in WORKLOADS:
                sys.exit(f"unknown workload {wl!r}")
            pkl = d / "run.pkl"
            cmd = [sys.executable, "tools/run/run_f2f_2030.py", str(pkl)] + WORKLOADS[wl] + \
                sum((["--set", s] for s in sets), [])
            st, sec = run(cmd, env, d / "log.txt")
            row = {"config": c, "workload": wl, "status": st, "wall_s": round(sec, 1)}
            if st == 0 and pkl.exists():
                rec = run_record(pkl)
                row.update({"run_s": rec["seconds"], "outer_it": rec["it"], "converged": rec["conv"],
                            "nlp_nonoptimal": rec["nonopt"]})
                if c == "mumps":
                    ref = rec
                elif ref is not None:
                    row.update({k + "_maxrel": max_rel(rec[k], ref[k]) for k in ("prices", "act", "out")})
            rows.append(row)
            print(f"{wl} {c}: exit {st}, {sec:.0f} s", flush=True)
    cols = ["config", "workload", "status", "wall_s", "run_s", "outer_it", "converged", "nlp_nonoptimal",
            "prices_maxrel", "act_maxrel", "out_maxrel", "battery"]
    with open(a.out / "results.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in cols})
    with open(a.out / "summary.md", "w", encoding="utf-8") as fh:
        fh.write(f"# IPOPT linear solvers: {time.strftime('%Y-%m-%d %H:%M')} on {os.cpu_count()} cores\n\n")
        fh.write("| " + " | ".join(cols[:-1]) + " |\n|" + "---|" * (len(cols) - 1) + "\n")
        for r in rows:
            if r["workload"] != "market":
                fh.write("| " + " | ".join(str(r.get(k, "")) for k in cols[:-1]) + " |\n")
        for r in rows:
            if r["workload"] == "market":
                fh.write(f"\n{r['config']} (market, exit {r['status']}, {r['wall_s']} s):\n\n")
                fh.write("\n".join(f"    {l}" for l in r["battery"].split(" | ")) + "\n")
    print(f"written {a.out / 'results.csv'} and {a.out / 'summary.md'}")


if __name__ == "__main__":
    main()
