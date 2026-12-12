"""The check of the port of CAPRI's calibration of the GL demand system (capri_mod/pipeline/market_calibration/demand.py)
against CAPRI's own (results/arm/elas_2_1730defaulta: p_ElasDem, p_pdGL, p_pbGL at "CAL"), per region.

Inputs from the raw set: CAPRI's market data at the calibration (results/baseline/data_market_1730defaulta Data_CAL),
the literature's elasticities (results/global/FAO_agg_17_defaulta p_demElaLit), the sets and p_infl (sim_ini_21730);
from the repository: the code lists (capri_data/codes/capri: XX, XXBiof, XXGRP_XX, MAP_RR) and the calorie contents
(capri_data/2017/market/feed_cal_content.csv).

    python tools/check/check_trim_demand.py [--regions BL000000,USA] [--out FILE.csv]
"""
from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(ROOT / "tools" / "lib")]
import pandas as pd  # noqa: E402

from capri_mod.pipeline.market_calibration import demand as DM  # noqa: E402

from _trim_demand_inputs import inputs, symbol  # noqa: E402,F401  (the calibration's inputs)

ELAS = "results/arm/elas_2_1730defaulta"


def capri_results() -> dict:
    out = {}
    for name, dims in (("p_ElasDem", 2), ("p_pbGL", 2), ("p_pdGL", 1)):
        t = symbol(ELAS, name)
        t = t[t[f"d{dims + 2}"] == "CAL"]
        cols = [f"d{k}" for k in range(2, dims + 2)]
        out[name] = {(r,) + tuple(x[k] for k in range(len(cols))): float(v)
                     for r, *x, v in zip(t.d1, *[t[c] for c in cols], t.value)}
    return out


def compare(region: str, res: dict, capri: dict) -> list:
    rows = []
    for port_name, capri_name in (("p_elasDem", "p_ElasDem"), ("p_pbGL", "p_pbGL"), ("p_pdGL", "p_pdGL")):
        c = {k[1:]: v for k, v in capri[capri_name].items() if k[0] == region}
        p = res[port_name]
        for k in sorted(set(c) | set(p)):
            pv, cv = p.get(k, 0.0), c.get(k, 0.0)
            rel = abs(pv - cv) / abs(cv) if cv else (0.0 if not pv else float("inf"))
            rows.append({"region": region, "parameter": port_name, "key": ".".join(k), "port": pv, "capri": cv,
                         "rel": rel, "within_1pct": rel <= 0.01})
    return rows


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--regions", default="")
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    inp = inputs()
    capri = capri_results()
    decl = DM.trimdem_decl_once(inp["DATA"], inp["p_demElaLit"], inp["sets"])
    regions = a.regions.split(",") if a.regions else inp["sets"]["RMS"]
    rows = []
    for r in regions:
        t = time.time()
        res = DM.calibrate_region(r, inp["DATA"], decl, inp["sets"], inp["p_calContent"], inp["inflationFactor"])
        rr = compare(r, res, capri)
        rows += rr
        d = pd.DataFrame(rr)
        e = d[d.parameter == "p_elasDem"]
        own = e[[k.split(".")[0] == k.split(".")[1] for k in e.key]]
        inc = e[e.key.str.endswith(".INCE")]
        print(f"{r}: {res['solve']['status']} tries {res['solve']['p_nTries']} F moved {res['solve'].get('F_moved')} obj {res['solve']['objective']:.6g} | "
              f"elasticities within 1% {int(e.within_1pct.sum())}/{len(e)} (own {int(own.within_1pct.sum())}/{len(own)}, "
              f"income {int(inc.within_1pct.sum())}/{len(inc)}) | b {int(d[d.parameter == 'p_pbGL'].within_1pct.sum())}/"
              f"{int((d.parameter == 'p_pbGL').sum())} d {int(d[d.parameter == 'p_pdGL'].within_1pct.sum())}/"
              f"{int((d.parameter == 'p_pdGL').sum())} | {time.time() - t:.0f}s", flush=True)
    d = pd.DataFrame(rows)
    if a.out:
        d.to_csv(a.out, index=False)
    for p in ("p_elasDem", "p_pbGL", "p_pdGL"):
        x = d[d.parameter == p]
        print(f"all regions {p}: {int(x.within_1pct.sum())} of {len(x)} within 1%")


if __name__ == "__main__":
    main()
