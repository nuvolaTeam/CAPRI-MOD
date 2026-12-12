"""The inputs of the GL demand system's calibration (capri_mod/pipeline/market_calibration/demand.py), shared by
tools/build/build_trim_demand.py and tools/check/check_trim_demand.py.

From the raw set: CAPRI's market data at the calibration (results/baseline/data_market_1730defaulta Data_CAL: HCON,
CPRI, INCE, INHA at BAS and CAL), the literature's elasticities (results/global/FAO_agg_17_defaulta p_demElaLit), the
sets RMS, RMSSUP, XX1 (CAPRI's order), XCERE, XMEAT and p_infl (sim_ini_21730); from the repository: the code lists
(capri_data/codes/capri: XX, XXBiof, XXGRP_XX, MAP_RR) and the calorie contents (capri_data/2017/market/
feed_cal_content.csv). Labels upper case.
"""
from __future__ import annotations

import sys
import csv
from pathlib import Path

import pandas as pd

from raw_set import symbol

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
CODES = DATA_DIR / "codes" / "capri"
SIMINI = "results/simini/sim_ini_21730"
YEARS = (2017, 2030)


def _codes(name, col="code"):
    with open(CODES / f"{name}.csv", newline="", encoding="utf-8") as fh:
        return [r[col] for r in csv.DictReader(fh)]


def inputs() -> dict:
    """{"DATA", "p_demElaLit", "sets", "p_calContent", "inflationFactor"} (demand.py's arguments)."""
    d = symbol("results/baseline/data_market_1730defaulta", "Data_CAL")
    d = d[d.d2.str.upper().isin(["HCON", "CPRI", "INCE", "INHA"]) & d.d4.isin(["BAS", "CAL"])]
    DATA = {(r.upper(), c.upper(), w.upper(), t): float(v) for r, c, w, t, v in zip(d.d1, d.d2, d.d3, d.d4, d.value)}
    lit = symbol("results/global/FAO_agg_17_defaulta", "p_demElaLit")
    p_demElaLit = {(r.upper(), t.upper(), g.upper()): float(v) for r, t, g, v in zip(lit.d1, lit.d2, lit.d3, lit.value)}
    s = lambda n: [str(x).upper() for x in symbol(SIMINI, n).iloc[:, 0]]       # noqa: E731
    with open(CODES / "MAP_RR.csv", newline="", encoding="utf-8") as fh:
        map_rr = {(r["region"].upper(), r["member"].upper()) for r in csv.DictReader(fh)}
    with open(CODES / "XXGRP_XX.csv", newline="", encoding="utf-8") as fh:
        grp = [(r["grp"], r["xx"]) for r in csv.DictReader(fh)]
    sets = {"RMS": s("RMS"), "RMSSUP": s("RMSSUP"), "MAP_RR": map_rr, "XX": _codes("XX"), "XX1": s("XX1"),
            "XXBiof": _codes("XXBiof"), "XXGRP_XX": grp, "XCERE": s("XCERE"), "XMEAT": s("XMEAT")}
    cal = pd.read_csv(DATA_DIR / "2017" / "market" / "feed_cal_content.csv", float_precision="round_trip")
    p_calContent = {str(a).upper(): float(b) for a, b in zip(cal.iloc[:, 0], cal.iloc[:, 1])}
    p_infl = float(symbol(SIMINI, "p_infl")["value"].iloc[0])
    return {"DATA": DATA, "p_demElaLit": p_demElaLit, "sets": sets, "p_calContent": p_calContent,
            "inflationFactor": p_infl ** (YEARS[1] - YEARS[0])}
