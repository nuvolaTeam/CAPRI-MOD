"""Two runs' baselines compared (tools/run/run_f2f_2030.py pickles or stored runs): the regional activity levels, the
EU's activity, output and production totals and the baseline market's EU prices, each as the largest relative
difference. The use: a setting that should leave the baseline unchanged, here CAPRI's pesticide module with its
applications exogenous (supply.pest_disagg "agg5" against "none"; PESTICIDE_P4_PLAN.md P7 in the developer notes):
a carbon tax run (the module on, the default) against a Green Deal run (off, its scenario setting) on one reference.

    python tools/check/compare_run_baselines.py RUN_A.pkl RUN_B.pkl [--floor 1e-3] [--top 10]

Cells below the floor in run B (1000 ha, 1000 t, the price's own unit) are left out of the relative differences.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from capri_mod.io_results import load_run  # noqa: E402  (a run pickle or a stored run)


def rel_diffs(a: dict, b: dict, floor: float):
    """[(relative difference, key)] over the keys of b above the floor (a key missing in a counts as 0)."""
    out = []
    for k, vb in b.items():
        try:
            vb = float(vb)
            va = float(a.get(k, 0.0) or 0.0)
        except (TypeError, ValueError):
            continue
        if abs(vb) > floor:
            out.append((abs(va - vb) / abs(vb), k))
    return sorted(out, reverse=True)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_a")
    ap.add_argument("run_b")
    ap.add_argument("--floor", type=float, default=1e-3)
    ap.add_argument("--top", type=int, default=10)
    a = ap.parse_args()
    A, B = load_run(a.run_a), load_run(a.run_b)
    reg = []
    for r in sorted(B["act_regional"][0]):
        d = rel_diffs(A["act_regional"][0].get(r, {}), B["act_regional"][0][r], a.floor)
        if d:
            reg.append((d[0][0], r, d[0][1]))
    reg.sort(reverse=True)
    print(f"regional activity levels, {len(reg)} regions: the largest relative difference per region, top {a.top}")
    for v, r, k in reg[:a.top]:
        print(f"  {r} {k}: {v:.3e}")
    worst = {"regional levels": reg[0][0] if reg else 0.0}
    for name, key in (("EU activity totals", "act"), ("EU output totals", "out"), ("EU production", "prod")):
        d = rel_diffs(A[key][0], B[key][0], a.floor)
        worst[name] = d[0][0] if d else 0.0
        print(f"{name}: largest {worst[name]:.3e}" + (f" ({d[0][1]})" if d else ""))
    d = rel_diffs(A["base_market"]["price"], B["base_market"]["price"], a.floor)
    worst["baseline EU prices"] = d[0][0] if d else 0.0
    print(f"baseline EU prices: largest {worst['baseline EU prices']:.3e}" + (f" ({d[0][1]})" if d else ""))
    print("largest relative difference: " + "; ".join(f"{k} {v:.2e}" for k, v in worst.items()))


if __name__ == "__main__":
    main()
