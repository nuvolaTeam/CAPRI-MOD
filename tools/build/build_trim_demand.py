"""capri-mod's own calibration of the GL demand system of human consumption at the 2030 calibration point: the port of
CAPRI's (capri_mod/pipeline/market_calibration/demand.py, the first block of the market calibration: arm/trimdem_decl.gms,
arm/trimdem_ini.gms, arm/trim_elas.gms l. 540-843, m_trimDem) run for every region of RMS.

Inputs (the raw set): CAPRI's market data at the calibration (results/baseline/data_market_1730defaulta Data_CAL: HCON,
CPRI, INCE, INHA at BAS and CAL), the literature's demand elasticities (results/global/FAO_agg_17_defaulta
p_demElaLit), the sets and p_infl (sim_ini_21730); the code lists (capri_data/codes/capri: XX, XXBiof, XXGRP_XX,
MAP_RR) and the calorie contents (capri_data/2017/market/feed_cal_content.csv). CAPRI's own calibration
(elas_2_1730defaulta) is not read: tools/check/check_trim_demand.py compares the two.

Output (capri_data/sources/intermediate/market_calibration/): trim_demand_2030.parquet with columns region,
parameter (p_pdGL, p_pbGL, p_elasDem), i, j (blank for p_pdGL; "INCE" for the income elasticities), value; the
solves' statistics in trim_demand_2030_solves.parquet (region, status, objective, max_violation, p_nTries,
p_nInfesTrimPar, F_moved: the commitments' total where the step after the solve moved it to its lower bound, else
empty; docs/KNOWN_ISSUES.md: the GL demand calibration's commitments).

    python tools/build/build_trim_demand.py [--regions BL000000,...]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path[:0] = [str(ROOT), str(ROOT / "tools" / "lib")]
from _sources_io import write_source  # noqa: E402
from _trim_demand_inputs import inputs  # noqa: E402  (shared with tools/check/check_trim_demand.py)
from capri_mod.pipeline.market_calibration import demand as DM  # noqa: E402

OUT = DATA_DIR / "sources" / "intermediate" / "market_calibration"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--regions", default="", help="regions of RMS (default all)")
    ap.add_argument("--out-dir", type=Path, default=OUT)
    a = ap.parse_args()
    inp = inputs()
    decl = DM.trimdem_decl_once(inp["DATA"], inp["p_demElaLit"], inp["sets"])
    regions = a.regions.split(",") if a.regions else inp["sets"]["RMS"]
    rows, solves = [], []
    for r in regions:
        res = DM.calibrate_region(r, inp["DATA"], decl, inp["sets"], inp["p_calContent"], inp["inflationFactor"])
        for (i,), v in sorted(res["p_pdGL"].items()):
            rows.append((r, "p_pdGL", i, "", v))
        for name in ("p_pbGL", "p_elasDem"):
            for (i, j), v in sorted(res[name].items()):
                rows.append((r, name, i, j, v))
        solves.append({"region": r, **res["solve"]})
        print(f"{r}: {res['solve']['status']}, objective {res['solve']['objective']:.8g}", flush=True)
    write_source(pd.DataFrame(rows, columns=["region", "parameter", "i", "j", "value"]),
                 a.out_dir / "trim_demand_2030.parquet", index=False)
    write_source(pd.DataFrame(solves), a.out_dir / "trim_demand_2030_solves.parquet", index=False)
    print(f"GL demand calibration 2030: {len(solves)} regions")


if __name__ == "__main__":
    main()
