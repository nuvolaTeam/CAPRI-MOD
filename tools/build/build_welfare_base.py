"""CAPRI's welfare report levels at the calibration point (reports/welfare.gms): the base terms CAPRI adds to each
component's change, per behavioural region (RMS), from CAPRI's own 2030 market data.

CAPRI reports welfare as levels: each component is its change from the calibration point (the integral of the agent's
behavioural function) plus a base value set by a convention (welfare.gms):
  CSSP         + sum_x HCON_x CPRI_x                                         (l. 148-149)
  ProfitProc   + sum_x PROC_x (PROCMARG_x for oilseeds, PPRI_x otherwise), x with an own term in p_hessNQProc
                                                                              (l. 193-196)
  ProfitDairy  + sum_x PROD_x PROCMARG_x, x a dairy product with an own term in p_hessNQDairy   (l. 272-274)
  ProfitAgr    + sum_x PROD_x PPRI_x, x with an own term in p_hessNQSupp, regions without supply models; with the
               SUPREMA land accounts (supremaMrk on, as CAPRI's 2030 reference: EU27 ProfitAgr = MGVA - rents) 100% of
               the revenue for products (XX) and minus 100% for the netputs that are not market products (XX1 not XX:
               the land types, feed energy, other inputs; here the items without an Armington price) (l. 333-340)
  ProfitFeed   - 0.2 sum_x FEED_x ARM1P_x (ARM1P of the region's market region), regions without supply models
               (l. 539-543)
x: CAPRI's products; values in EUR million (x 0.001). The regions with supply models (CAPRI RMSSUP: their ProfitAgr
is the supply models' MGVA less rents, their ProfitFeed none) are the model's: the EU member states and Norway.

Sources: CAPRI's 2030 market calibration (data_market_1730defaulta.csv: Data_CAL PROD, PPRI, PROC, FEED, ARM1P, HCON,
CPRI at CAL), its NQ Hessians (elas_2_1730defaulta.csv: p_hessNQProc, p_hessNQDairy, p_hessNQSupp at CAL) and the
2030 processing margins of its market solution (markmarket_greendeal_1730et_base_1717.txt: PROCMARG at 2030).

Output: capri_data/baselines/capri_greendeal_ref/1730/market/welfare_base_2030.csv  rms, model_region, component, value

At the base year (--year 2017; KNOWN_ISSUES K252, KB plans/year2040/K252C_BASE_YEAR_INPUTS_PLAN_2026-12-04.md), CAPRI's
ex-post mode (%SIM% == %BAS%): the calibration point is DATA_CAL at "BAS" (arm/load_cal.gms l. 170-245, COL_STORE),
the NQ Hessians are those of the elasticity file the base year takes (tools/lib/_calibration.py: CAPRI's 2030
calibration, elas_2_1730defaulta.csv at CAL, the project lead's choice (b) of 4 December 2026; the "1717" copy, the
installation's last calibration, until then) and the processing
margins those of CAPRI's 2017 market solution (market_base_1717.txt: PROCMARG at 2017); CSSP's goods are the GL demand
system's (gl_demand_goods_<year>.csv), each at HCON x CPRI of the year's column. Output:
capri_data/2017/market/welfare_base_2017.csv.

    python tools/build/build_welfare_base.py [--year 2030 | 2017]
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from raw_set import ExportListing  # noqa: E402  (CAPRI's exports as listings of the raw set's files)
from _calibration import elas_file  # noqa: E402  (the calibration whose terms a year takes)

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT))
from capri_mod.csvio import read_csv, to_csv  # noqa: E402

ELAS = ExportListing("elas_2_1730defaulta.csv")         # CAPRI's exports as listings of the raw set's files
DATA = ExportListing("data_market_1730defaulta.csv")
DUMP = ExportListing("markmarket_greendeal_1730et_base_1717.txt")
OUT = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "market" / "welfare_base_2030.csv"
#: per year: the Hessians' file, DATA_CAL's column, the market solution's dump and its year (2017: CAPRI's ex-post mode)
SOURCES = {2030: (ELAS, "CAL", DUMP, "2030"),
           2017: (ExportListing(f"{elas_file(2017)}.csv"), "BAS", ExportListing("market_base_1717.txt"), "2017")}
#: CAPRI's oilseeds (SED: their processing is priced at the crushing margin)
SED = {"RAPE", "SUNF", "SOYA", "OLIV"}
ITEMS = ("PROD", "PPRI", "PROC", "FEED", "ARM1P", "HCON", "CPRI")


def num(s: str) -> float:
    s = s.rstrip(",").strip()
    return 0.0 if s.lower() in ("eps", "na", "undf", "") else float(s)


def own_terms(path: Path) -> dict:
    """{parameter: {(rms, x)}}: the own (diagonal) terms of CAPRI's NQ Hessians at CAL."""
    pat = re.compile(r"^'([^']*)'\.'([^']*)'\.'([^']*)'\.'CAL'\s+(\S+)")
    want = {"p_hessNQProc", "p_hessNQDairy", "p_hessNQSupp"}
    out, cur = defaultdict(set), None
    with open(path, encoding="latin-1") as fh:
        for line in fh:
            if line.startswith("Parameter"):
                cur = line.split("(")[0].split()[1]
                continue
            if cur not in want or not line.startswith("'"):
                continue
            m = pat.match(line)
            if m and m.group(2) == m.group(3) and num(m.group(4)) != 0.0:
                out[cur].add((m.group(1), m.group(2)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, default=2030, help="2030 (CAPRI's calibration point) or 2017 (the base year)")
    a = ap.parse_args()
    if a.year not in SOURCES:
        raise SystemExit(f"--year {a.year}: the sources hold 2030 and the base year 2017; another simulation year needs "
                         f"CAPRI's market files of that year (KB plans/year2040, Y2)")
    elas, col, dump, dyear = SOURCES[a.year]
    out_path = OUT if a.year == 2030 else DATA_DIR / str(a.year) / "market" / f"welfare_base_{a.year}.csv"
    own = own_terms(elas)
    pat = re.compile(r"^'([^']*)'\.'(" + "|".join(ITEMS) + r")'\.'([A-Za-z0-9_]+)'\.'" + col + r"'\s+(\S+)")
    d = {}
    with open(DATA, encoding="latin-1") as fh:
        cur = None
        for line in fh:
            if line.startswith("Parameter"):
                cur = line.split("(")[0].split()[1]
                continue
            if cur != "Data_CAL" or not line.startswith("'"):
                continue
            m = pat.match(line)
            if m:
                d[(m.group(1), m.group(2), m.group(3))] = num(m.group(4))
    pm = re.compile(r"^'([^']*)'\.''\.'PROCMARG'\.'([A-Za-z0-9_]+)'\.'" + dyear + r"'\s+(\S+)")
    marg = {}
    with open(dump, encoding="latin-1") as fh:
        for line in fh:
            if "'PROCMARG'" in line:
                m = pm.match(line)
                if m:
                    marg[(m.group(1), m.group(2))] = num(m.group(3))
    # the GL demand system of the year (tools/build/build_gl_demand.py --year; KNOWN_ISSUES K253: the 2030 one in the
    # base folder without the year until 4 December 2026; the two years' files list the same regions and goods)
    from capri_mod.data.inputs import year_dir
    gl_path = year_dir(DATA_DIR, a.year) / "market" / f"gl_demand_goods_{a.year}.csv"
    g = read_csv(gl_path)
    mreg = dict(zip(g.rms, g.model_region))
    r2m = read_csv(DATA_DIR / "codes" / "rms_to_rm.csv")
    r2m = dict(zip(r2m.rms, r2m.rm))
    # the regions with supply models by default: the EU's member states and the default countries outside it (Norway),
    # the member states of FALLBACK_UNITS (tools/lib/_model_regions.py). Until 4 November 2026 every member state of
    # regional_units.csv, which took in the UK, Turkey and the Western Balkans once their units were listed: their rows
    # (CAPRI's market supply and feed functions) are kept; a run that selects their supply models takes those instead
    # (SUPPLY_NONEU_DESIGN step 8)
    sys.path.insert(0, str(ROOT / "tools" / "lib"))
    from _model_regions import FALLBACK_UNITS, national_code
    rmssup = {national_code(u) for u in FALLBACK_UNITS}
    xx = {x for (_, it, x) in d if it == "ARM1P"}                 # CAPRI's market products (XX)
    gl = read_csv(gl_path)
    val = defaultdict(float)
    # CSSP: the goods of the GL demand system (gl_demand_goods_<year>.csv: HCON x CPRI at CAL, built from the same data; at
    # the base year the goods' HCON x CPRI at BAS)
    if a.year == 2030:
        for r, h, c in gl[["rms", "hcon", "cpri"]].itertuples(index=False):
            val[(r, "CSSP")] += float(h) * float(c) * 0.001
    else:
        for r, x in gl[["rms", "good"]].itertuples(index=False):
            val[(r, "CSSP")] += d.get((r, "HCON", x), 0.0) * d.get((r, "CPRI", x), 0.0) * 0.001
    for (r, it, x), v in d.items():
        if r not in mreg:
            continue
        if it == "PROC" and v and (r, x) in own["p_hessNQProc"]:
            p = marg.get((r, x), 0.0) if x in SED else d.get((r, "PPRI", x), 0.0)
            val[(r, "ProfitProc")] += v * p * 0.001
        if it == "PROD" and v and (r, x) in own["p_hessNQDairy"] and (r, x) in marg:
            val[(r, "ProfitDairy")] += v * marg[(r, x)] * 0.001
        if r in rmssup:
            continue
        if it == "PROD" and v and (r, x) in own["p_hessNQSupp"]:
            sgn = 1.0 if x in xx else -1.0
            val[(r, "ProfitAgr")] += sgn * v * d.get((r, "PPRI", x), 0.0) * 0.001
        if it == "FEED" and v:
            a1 = d.get((r2m.get(r, r), "ARM1P", x), d.get((r, "ARM1P", x), 0.0))
            val[(r, "ProfitFeed")] -= 0.2 * v * a1 * 0.001
    rows = [(r, mreg[r], c, v) for (r, c), v in sorted(val.items())]
    out = pd.DataFrame(rows, columns=["rms", "model_region", "component", "value"])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    to_csv(out, out_path, index=False)
    tot = out.groupby("component").value.sum()
    print(f"wrote {out_path.relative_to(ROOT)} ({col}; PROCMARG of {len(marg)} cells): {len(out)} rows, {out.rms.nunique()} regions; totals (EUR million): "
          + ", ".join(f"{k} {v:,.0f}" for k, v in tot.items()))


if __name__ == "__main__":
    main()
