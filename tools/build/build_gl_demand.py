"""CAPRI's food demand system (Generalised Leontief) per behavioural region, for the market model (October 2026).

CAPRI (arm/market_model.gms:826-916), per region and head:
    x_i = [G_i / G (Y - F) + d_i] INHA / 1000,   F = sum_i d_i p_i,   G = sum_ij b_ij sqrt(p_i p_j),
    G_i = sum_j b_ij sqrt(p_j / p_i),   p = consumer price / 1000 (EUR/kg),   Y = INCE / INHA
with the non-agricultural good INPE at a fixed price closing the budget. d = p_pdGL, b = p_pbGL (upper triangle,
symmetrised), calibrated by arm/trim_elas.gms to CAPRI's elasticities at the calibration point.

This extracts, for every region with GL parameters in CAPRI's 2030 calibration (elas_2_1730defaulta, CAL), the
parameters and the calibration point (data_market_1730defaulta Data_CAL: CPRI, HCON, INCE, INHA, and the region's
other uses for the food share), and checks that the stored parameters reproduce CAPRI's human consumption at the
calibration point.

The year (--year, KNOWN_ISSUES K253): 2030 (the default) as above, written to the baseline's year folder
(capri_data/baselines/capri_greendeal_ref/1730/market/; capri_data/2017/market/ without the year in the names until
4 December 2026); 2017, the base year, as CAPRI's ex-post mode (%BAS% = %SIM%) calibrates its market: the GL b terms
and starting commitments of the elasticity file the base year takes (tools/lib/_calibration.py: CAPRI's 2030
calibration, elas_2_1730defaulta at CAL, the project lead's choice (b) of 4 December 2026, in place of the "1717" copy of
the installation's last calibration, 2050's) on the ex-post calibration point, Data_CAL at "BAS" (arm/load_cal.gms
l. 170-245: DATA(RMAll, COL_STORE, ROWS, "CAL") = DATA_CAL(..., "BAS") in the ex-post mode; read from
data_market_1730defaulta, whose 91,002 "BAS" records equal those of the 1717 copy), written to capri_data/2017/market/.
At that point the file's commitments do not reproduce CAPRI's human consumption (max_rel_err up to 71): CAPRI's
simulation re-fits them there at its start (arm/prep_market.gms l. 749, recalibrate_commitments.gms, m_trimGLCommits),
as the model does (capri_mod/market/demand.py _gl_refit); the b terms are held.

The terms (--terms): "capri" (the default) CAPRI's calibration as above; "recipe" (2030 only) capri-mod's own
calibration of the same system at the same point, the port of CAPRI's (the first block of the market calibration:
tools/build/build_trim_demand.py, capri_data/sources/intermediate/market_calibration/trim_demand_2030.parquet), written
with the suffix _recipe (gl_demand_goods_2030_recipe.csv, ...), read by the model with market.gl_terms = "recipe".

Outputs (the year's folder, each name with _<year>):
  gl_demand_goods.csv    rms, model_region, good, model_commodity, d, cpri, hcon, use, arm1p   (use: HCON + FEED +
                         PROC + BIOF + INDM + LOSM of the good, CAL; arm1p: the Armington price ARM1P of the good in
                         the region's market region RM (RMS_TO_RM), CAL: CAPRI's consumer price moves with it,
                         Cpri_ = Arm1P + margins, market_model.gms l. 3032-3039)
  gl_demand_b.csv        rms, i, j, b                                                    (i <= j as CAPRI stores)
  gl_demand_regions.csv  rms, model_region, Y, inha, max_rel_err                         (check at CAL; the
                         file's commitments at the point)

    python tools/build/build_gl_demand.py [--year 2030 | 2017] [--terms capri | recipe]
"""
from __future__ import annotations
import re, sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd

import functools as _ft
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from raw_set import ExportListing  # noqa: E402  (CAPRI's exports as listings of the raw set's files)
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
#: per year: CAPRI's GL parameters (their calibration at "CAL"), the market data file and the column of the calibration
#: point (the ex-post mode's is the base year's, Data_CAL "BAS")
from _calibration import elas_file  # noqa: E402  (the calibration whose terms a year takes)
ELAS = {y: ExportListing(f"{elas_file(y)}.csv") for y in (2030, 2017)}
DATA = ExportListing("data_market_1730defaulta.csv")
DATA_COL = {2030: "CAL", 2017: "BAS"}
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
from _model_regions import EU_MS2 as _EU_FROM_DATA  # noqa: E402  (capri_data/codes/eu_market_blocks.csv)
EU = set(_EU_FROM_DATA)                                  # CAPRI's EU member states, from the data
USES = ("HCON", "FEED", "PROC", "BIOF", "INDM", "LOSM")


def num(s: str) -> float:
    s = s.rstrip(",").strip()
    return 0.0 if s.lower() in ("eps", "na", "undf", "") else float(s)


def read_elas(year):
    d, b = defaultdict(dict), defaultdict(dict)
    cur = None
    pat = re.compile(r"^'([^']*)'\.'([^']*)'\.(?:'([^']*)'\.)?'CAL'\s+(\S+)")
    for line in open(ELAS[year], encoding="latin-1"):
        if line.startswith("Parameter"):
            cur = line.split("(")[0].split()[1]
            continue
        if cur not in ("p_pdGL", "p_pbGL") or not line.startswith("'"):
            continue
        m = pat.match(line)
        if not m:
            continue
        if cur == "p_pdGL" and m.group(3) is None:
            d[m.group(1)][m.group(2)] = num(m.group(4))
        elif cur == "p_pbGL" and m.group(3) is not None:
            b[m.group(1)][(m.group(2), m.group(3))] = num(m.group(4))
    return d, b


#: capri-mod's own GL terms (tools/build/build_trim_demand.py)
TRIM_DEMAND = DATA_DIR / "sources" / "intermediate" / "market_calibration" / "trim_demand_2030.parquet"


def read_trim_demand():
    """The GL terms of capri-mod's calibration (--terms recipe), as read_elas returns CAPRI's: (d, b)."""
    from _sources_io import read_source
    t = read_source(TRIM_DEMAND)
    d, b = defaultdict(dict), defaultdict(dict)
    for r, par, i, j, v in t[["region", "parameter", "i", "j", "value"]].itertuples(index=False):
        if par == "p_pdGL":
            d[r][i] = float(v)
        elif par == "p_pbGL":
            b[r][(i, j)] = float(v)
    return d, b


def read_data(regions, year):
    v = {}
    pat = re.compile(r"^'([^']*)'\.'([^']*)'\.'([^']*)'\.'" + DATA_COL[year] + r"'\s+(\S+)")
    for line in open(DATA, encoding="latin-1"):
        if not line.startswith("'"):
            continue
        m = pat.match(line)
        if m and (m.group(1) in regions and (m.group(2) in ("CPRI",) + USES or m.group(2) in ("INCE", "INHA"))
                  or m.group(2) == "ARM1P"):
            v[(m.group(1), m.group(2), m.group(3))] = num(m.group(4))
    return v


def model_maps():
    sys.path[:0] = [str(ROOT / "tools" / _d) for _d in ("lib", "build", "run", "check")]
    import build_bilateral_market as BM
    good_to_model = {}
    for mc, goods in BM.MODEL.items():
        for g in goods:
            good_to_model.setdefault(g, mc)
    return good_to_model


#: CAPRI's mapping of behavioural regions to market regions (set RMS_TO_RM of CAPRI's own instantiation), written by
#: tools/build/build_code_lists.py with CAPRI's other code lists (by this builder until 3 November 2026)
RMS_TO_RM = DATA_DIR / "codes" / "rms_to_rm.csv"


def rms_to_rm() -> dict:
    m = _read_csv(RMS_TO_RM)
    return dict(zip(m.rms, m.rm))


def main() -> None:
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--year", type=int, default=2030, choices=sorted(ELAS))
    ap.add_argument("--terms", default="capri", choices=("capri", "recipe"))
    args = ap.parse_args()
    year, terms = args.year, args.terms
    if terms == "recipe" and year != 2030:
        ap.error("--terms recipe: the calibration is at the 2030 point")
    sfx = "_recipe" if terms == "recipe" else ""
    sys.path.insert(0, str(ROOT))
    from capri_mod.data.inputs import year_dir
    out = year_dir(DATA_DIR, year) / "market"
    out.mkdir(parents=True, exist_ok=True)
    d, b = read_trim_demand() if terms == "recipe" else read_elas(year)
    r2m = rms_to_rm()
    regions = sorted(d)
    v = read_data(set(regions), year)
    g2m = model_maps()
    from _market_regions import model_region  # the market's grouping step (tools/lib/_market_regions.py)
    rows_g, rows_b, rows_r = [], [], []
    for r in regions:
        goods = list(d[r])
        if not goods:
            continue
        # the model's market region (the grouping step: a behavioural region by its market region, RMS_TO_RM, as
        # the Western Balkan countries of WBA; an EU member state's is one of CAPRI's EU blocks, the model's EU27)
        mr = model_region(r)
        inha = v.get((r, "INHA", "LEVL"), 0.0)
        Y = v.get((r, "INCE", "LEVL"), 0.0) / inha if inha > 0 else 0.0
        idx = {g: i for i, g in enumerate(goods)}
        n = len(goods)
        B = np.zeros((n, n))
        for (i, j), x in b[r].items():
            if i in idx and j in idx:
                B[idx[i], idx[j]] = x
                B[idx[j], idx[i]] = x
                rows_b.append((r, i, j, x))
        p = np.array([v.get((r, "CPRI", g), 0.0) / 1000.0 for g in goods])
        dv = np.array([d[r][g] for g in goods])
        q = np.array([v.get((r, "HCON", g), 0.0) for g in goods])
        err = float("nan")
        if inha > 0 and np.all(p > 0):
            G = float((B * np.sqrt(np.outer(p, p))).sum())
            Gi = (B * np.sqrt(p[None, :] / p[:, None])).sum(axis=1)
            F = float(dv @ p)
            x = (Gi / G * (Y - F) + dv) * inha / 1000.0
            ok = [i for i, g in enumerate(goods) if g != "INPE" and q[i] > 1e-3]
            err = float(max(abs(x[i] - q[i]) / q[i] for i in ok)) if ok else float("nan")
        for i, g in enumerate(goods):
            use = sum(v.get((r, u, g), 0.0) for u in USES)
            rm = r2m.get(r, r)                      # a region that is its own market region (RM_AND_RMS)
            rows_g.append((r, mr, g, g2m.get(g, ""), dv[i], p[i] * 1000.0, q[i], use, v.get((rm, "ARM1P", g), float("nan"))))
        rows_r.append((r, mr, Y, inha, err))
    pd.DataFrame(rows_g, columns=["rms", "model_region", "good", "model_commodity", "d", "cpri", "hcon", "use", "arm1p"]) \
        .to_csv(out / f"gl_demand_goods_{year}{sfx}.csv", index=False)
    pd.DataFrame(rows_b, columns=["rms", "i", "j", "b"]).to_csv(out / f"gl_demand_b_{year}{sfx}.csv", index=False)
    reg = pd.DataFrame(rows_r, columns=["rms", "model_region", "Y", "inha", "max_rel_err"])
    reg.to_csv(out / f"gl_demand_regions_{year}{sfx}.csv", index=False)
    print(f"{year}: {len(reg)} regions, {len(rows_g)} region-goods, {len(rows_b)} b terms; worst reproduction of "
          f"CAPRI's food demand at the point with the file's commitments: {reg.max_rel_err.max():.2e}")
    print(reg.groupby("model_region").rms.count().to_dict())


if __name__ == "__main__":
    main()
