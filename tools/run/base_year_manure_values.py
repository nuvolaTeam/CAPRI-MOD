"""The model's calibration value of manure at the base year: CAPRI's p_dualValueManureCal of its ex-post mode
(KNOWN_ISSUES K252, KB plans/year2040/K252C_BASE_YEAR_INPUTS_PLAN_2026-12-04.md).

CAPRI stores the dual of ManureNPK_ at the calibration point with its fertiliser parameters (supply/
define_manure_trade_costs.gms l. 142-143, FINALIZE, after the calibration with the manure trade fixed at its prior,
l. 92-96), and the pool market's terms follow from it (FINALIZE's trade cost constants; the excess supply's slope,
manuremarket/declare_manure_market.gms l. 496). CAPRI's files hold its baselines' (2030, 2040, 2050), not the base
year's, whose calibration is the ex-post mode's own. The model's value of manure at its calibration point is CAPRI's
(capri_mod/supply/regional_nlp/response.py manure_values; at the 2030 calibration point within 0.2% of CAPRI's dual,
capri_mod/tests/test_manure_value.py), so this tool takes it from the model's base-year calibration: the first pass of
a base-year run (projection.sim_year = the base year), where every region sits at its calibration point with its base
trade (the traders' constants calibrated to it, the others' opening costs FINALIZE's, which keep them at it).

The pass needs the pool's terms, which need the value: CAPRI's own order resolved as a fixed point.
    1. a start value (--start): CAPRI's 2030 calibration dual in the model's money (manure_pool_market_2030.csv
       dual_cal), written to manure_value_cal_2017.csv with source "start";
    2. tools/build/build_manure_pool_market.py --year 2017 builds the pool's terms from it;
    3. the base-year pass; each region's value of N, P2O5 and K2O at its solution is written (source "model");
    4. the builder again; with --check, a second pass reproduces the values (the regions' trade at its base in both).
The regions without a value (no regional model) keep the start value, marked "start"; CAPRI's eps rule (a zero dual
taken as 1000 EUR per t, l. 145-146) is the builder's.

Output: capri_data/2017/environment/manure_value_cal_2017.csv: region, fout, dual_cal (EUR 1000 of 2017 per t),
source (model | start).

    python tools/run/base_year_manure_values.py [--start] [--regions R1,R2] [--check]
"""
from __future__ import annotations

import argparse
import csv
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT))
OUT = DATA_DIR / "2017" / "environment" / "manure_value_cal_2017.csv"
START = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "manure_pool_market_2030.csv"
FOUT = {"N": "MANN", "P": "MANP", "K": "MANK"}


def _read(path: Path) -> dict:
    from capri_mod.csvio import read_csv
    t = read_csv(path, keep_default_na=False)
    return {(r, f): (float(v), s) for r, f, v, s in zip(t.region, t.fout, t.dual_cal, t.source)}


def _write(vals: dict) -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["region", "fout", "dual_cal", "source"])
        for (r, f), (v, s) in sorted(vals.items()):
            w.writerow([r, f, repr(float(v)), s])


def _build() -> None:
    subprocess.run([sys.executable, str(ROOT / "tools" / "build" / "build_manure_pool_market.py"), "--year", "2017"],
                   check=True, cwd=ROOT)


def base_pass(regions=None) -> dict:
    """{(region, FOUT): value, EUR 1000 of 2017 per t}: each region's value of manure at its solution of a base-year
    run's first pass (the calibration point)."""
    from capri_mod.model import CAPRIModel
    from capri_mod.settings import override
    out = {}
    # the values are the first supply pass's, at the base prices, before the market: the market's supply functions
    # (market.market_supply_nq, a measured Hessian of hours for the EU) do not enter them, so they are not built
    with override({"projection.sim_year": 2017, "market.market_supply_nq": False}):
        m = CAPRIModel(data_dir=str(DATA_DIR))
        m.run(scenario="BASELINE", regions=regions, max_outer_iter=1)
        for r, mo in getattr(m.supply_module, "_models", {}).items():
            mv = getattr(getattr(mo, "res", None), "manure_value", None) or {}
            for nut, fo in FOUT.items():
                if nut in mv and mv[nut] == mv[nut]:
                    out[(r, fo)] = float(mv[nut])
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", action="store_true", help="write the start values (CAPRI's 2030 dual) first")
    ap.add_argument("--regions", default=None, help="comma-separated region subset (a test; default all)")
    ap.add_argument("--check", action="store_true", help="a second pass must reproduce the values")
    a = ap.parse_args()
    regions = a.regions.split(",") if a.regions else None
    if a.start or not OUT.exists():
        from capri_mod.csvio import read_csv
        t = read_csv(START)
        _write({(r, f): (float(v), "start") for r, f, v in zip(t.region, t.fout, t.dual_cal)})
        print(f"start values -> {OUT.relative_to(ROOT)}")
    _build()
    vals = _read(OUT)
    got = base_pass(regions)
    for k, v in got.items():
        vals[k] = (v, "model")
    _write(vals)
    n_model = sum(s == "model" for _, s in vals.values())
    print(f"{OUT.relative_to(ROOT)}: {len(vals)} region x FOUT values, {n_model} from the base-year calibration")
    _build()
    if a.check:
        again = base_pass(regions)
        worst = max((abs(again[k] - got[k]) / max(1e-9, abs(got[k])) for k in got if k in again), default=0.0)
        print(f"second pass: {len(again)} values, largest relative change {worst:.2e}")


if __name__ == "__main__":
    main()
