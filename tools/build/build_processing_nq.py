"""CAPRI's processing demand functions (arm/market_model.gms ProcNQ_) per behavioural region, for the market.

CAPRI (ProcNQ_, ProcMargO_):
    PROC_x = cnst_x + sum_y H_xy z_y / P_INPE,   z_y = processing margin of oilseed y (ProcMargO_: oil and cake value
                                                   per tonne minus the seed price), or PRCA_y - Arm1 price of y
                                                   for the other processed products
with H = p_hessNQProc (normalised-quadratic profit function: cross terms among the crushed oilseeds and among the
vegetable oils, own terms for the other processed products). CAPRI re-calibrates the constant to the current point
and keeps H; so does the market (MarketModule._proc_nq_params): the processing of each product moves from the
model's base by H x the change of the margins (oilseeds) or of the prices (other products).

This extracts, from CAPRI's 2030 calibration (elas_2_1730defaulta CAL; data_market_1730defaulta Data_CAL), per
behavioural region: H (upper triangle as stored, symmetrised by the reader), processing PROC and total use
(HCON + FEED + PROC + BIOF) per product; and P_INPE, the price of the non-agricultural good, from CAPRI's 2030 market
dump (PPRI INPE 2030 = 1.019^13 = 1.2772 in every region). The calibration file stores PPri INPE = 1, but CAPRI's
market model overwrites it with the inflation factor before the simulation (arm/market1.gms: PPri INPE CUR =
p_inflationFactor = p_infl^(Y - BAS)), and ProcNQ_ divides by that CUR value - as the dairy and biofuel blocks do.

Outputs (the year's market folder, each name with _<year>):
  processing_nq_hessian_<year>.csv  rms, model_region, x, y, h, arm1p_x, arm1p_y   (CAPRI products mapped to model
                             commodities; arm1p: the products' Armington price ARM1P in the region's market region
                             RM, at the calibration point - ProcNQ_ moves with the change of v_arm1Price, not of a ratio)
  processing_nq_base_<year>.csv     rms, model_region, commodity, proc_kt, use_kt, inpe

    python tools/build/build_processing_nq.py [--year 2030 | 2017]

The year (--year, KNOWN_ISSUES K253): 2030 (the default) as above, written to the baseline's year folder
(capri_data/baselines/capri_greendeal_ref/1730/market/; capri_data/2017/market/ without the year in the names until
5 December 2026); 2017, the base year, as CAPRI's ex-post mode (%BAS% = %SIM%) calibrates its market: the Hessian of
the elasticity file the base year takes (tools/lib/_calibration.py: CAPRI's 2030 calibration, the project lead's
choice (b) of 4 December 2026) on the ex-post calibration point, Data_CAL at "BAS" (arm/load_cal.gms l. 170-245), and
P_INPE at the base year: DATA(RMS, "PPri", "INPE", "Y") = DATA(..., "BAS") x p_inflationFactor (arm/market1.gms
l. 254), p_inflationFactor = p_infl**(CALYEA("Y") - CALYEA("BAS")) (capmod.gms l. 680), so the "BAS" value (1 in the
file) at the base year; written to capri_data/2017/market/.
"""
from __future__ import annotations
import re, sys
from collections import defaultdict
from pathlib import Path

import pandas as pd

import functools as _ft
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from raw_set import ExportListing  # noqa: E402  (CAPRI's exports as listings of the raw set's files)
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
DATA = ExportListing("data_market_1730defaulta.csv")
DUMP = ExportListing("markmarket_greendeal_1730et_base_1717.txt")
#: per year: the column of the calibration point (the ex-post mode's is the base year's, Data_CAL "BAS")
DATA_COL = {2030: "CAL", 2017: "BAS"}
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
from _model_regions import EU_MS2 as _EU_FROM_DATA  # noqa: E402  (capri_data/codes/eu_market_blocks.csv)
EU = set(_EU_FROM_DATA)                                  # CAPRI's EU member states, from the data
USES = ("HCON", "FEED", "PROC", "BIOF")


def num(s: str) -> float:
    s = s.rstrip(",").strip()
    return 0.0 if s.lower() in ("eps", "na", "undf", "") else float(s)


def main() -> None:
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--year", type=int, default=2030, choices=sorted(DATA_COL))
    year = ap.parse_args().year
    sys.path.insert(0, str(ROOT))
    from capri_mod.data.inputs import year_dir
    OUT = year_dir(DATA_DIR, year) / "market"
    from _calibration import elas_file  # the calibration whose terms a year takes (tools/lib/_calibration.py)
    ELAS = ExportListing(f"{elas_file(year)}.csv")
    sys.path[:0] = [str(ROOT / "tools" / _d) for _d in ("lib", "build", "run", "check")]
    import build_bilateral_market as BM
    from _market_regions import model_region  # the market's grouping step (tools/lib/_market_regions.py)
    g2m = {g: m for m, gs in BM.MODEL.items() for g in gs}
    h = []
    cur = None
    pat = re.compile(r"^'([^']*)'\.'([^']*)'\.'([^']*)'\.'CAL'\s+(\S+)")
    for line in open(ELAS, encoding="latin-1"):
        if line.startswith("Parameter"):
            cur = line.split("(")[0].split()[1]
            continue
        if cur != "p_hessNQProc" or not line.startswith("'"):
            continue
        m = pat.match(line)
        if m:
            h.append((m.group(1), m.group(2), m.group(3), num(m.group(4))))
    regs = {r for r, _, _, _ in h}
    v = defaultdict(float)
    r2m = _read_csv(DATA_DIR / "codes" / "rms_to_rm.csv")   # CAPRI's RMS_TO_RM (build_gl_demand.py)
    r2m = dict(zip(r2m.rms, r2m.rm))
    pat2 = re.compile(r"^'([^']*)'\.'(PROC|HCON|FEED|BIOF|PPRI|ARM1P)'\.'([A-Za-z]+)'\.'" + DATA_COL[year]
                      + r"'\s+(\S+)")
    for line in open(DATA, encoding="latin-1"):
        if not line.startswith("'"):
            continue
        m = pat2.match(line)
        if m and (m.group(1) in regs or m.group(2) == "ARM1P"):
            v[(m.group(1), m.group(2), m.group(3))] = num(m.group(4))
    inpe = {}
    if year == 2030:                     # CAPRI's 2030 market dump: PPRI INPE at 2030 (the inflation factor applied)
        pat3 = re.compile(r"^'([^']+)'\.''\.'PPRI'\.'INPE'\.'2030'\s+(\S+)")
        with open(DUMP, encoding="latin-1") as fh:
            for line in fh:
                if "'PPRI'.'INPE'" in line:
                    m = pat3.match(line)
                    if m:
                        inpe[m.group(1)] = num(m.group(2))
    else:                                # the base year: Data_CAL "BAS" x p_infl**0 (market1.gms l. 254, capmod.gms l. 680)
        inpe = {r: v[(r, "PPRI", "INPE")] for r in regs if (r, "PPRI", "INPE") in v}
    missing = sorted(r for r in regs if r not in inpe)
    if missing:
        raise SystemExit(f"no {year} PPRI INPE for {missing}")
    mreg = model_region
    a1 = lambda r, g: v.get((r2m.get(r, r), "ARM1P", g), float("nan"))
    rows_h = [(r, mreg(r), g2m[x], g2m[y], val, a1(r, x), a1(r, y)) for r, x, y, val in h
              if x in g2m and y in g2m and val != 0.0]
    rows_b = []
    for r in sorted(regs):
        prods = {x for rr, x, _, _ in h if rr == r} | {y for rr, _, y, _ in h if rr == r}
        for p in sorted(prods):
            if p not in g2m:
                continue
            pr = v.get((r, "PROC", p), 0.0)
            use = sum(v.get((r, u, p), 0.0) for u in USES)
            rows_b.append((r, mreg(r), g2m[p], pr, use, inpe[r]))
    hh = pd.DataFrame(rows_h, columns=["rms", "model_region", "x", "y", "h", "arm1p_x", "arm1p_y"])
    bb = pd.DataFrame(rows_b, columns=["rms", "model_region", "commodity", "proc_kt", "use_kt", "inpe"])
    hh.to_csv(OUT / f"processing_nq_hessian_{year}.csv", index=False)
    bb.to_csv(OUT / f"processing_nq_base_{year}.csv", index=False)
    print(f"{year}: {len(hh)} Hessian terms in {hh.rms.nunique()} regions; {len(bb)} region-products")
    print(hh[hh.x != hh.y].groupby("x").y.apply(lambda s: sorted(set(s))).to_dict())


if __name__ == "__main__":
    main()
