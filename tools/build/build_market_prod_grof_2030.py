"""CAPRI's marketed over gross production at the 2030 calibration point, per country with supply models and market
product (CAPRI's market calibration, docs/dev/MARKET_DEMAND_CALIBRATION.md; 6 November 2026).

CAPRI's default $setglobal grofNEprod on (capmod/set_global_variables.gms l. 144-148: "PROD does not include seed use
and losses") hands the market each supply product as the supply models' gross production times CAPRI's ratio at the
calibration point (arm/simu_calibration_to_supply.gms l. 219-247):

  prod(XX, step) = sum over rows mapped to XX (CAP_TO_TRD) of GROF(row, step)  x  prod(XX, "trd") / grof(XX, "trd")

with prod(XX, "trd") = DATA(RMSSUP, "Prod", XX, "CAL") and grof(XX, "trd") = sum over CAP_TO_TRD of
DATA(RMSSUP, "GROF", row, "TRD") (arm/prep_market.gms l. 1290-1300); rice from paddy (PARI), olive oil from olives
(OLIV) and raw milk (MILK) from cow and sheep and goat milk (COMI + SGMI) the same way (l. 230-243). Both items are in
CAPRI's market restart file of the 2030 Green Deal reference, sim_ini_21730.gdx (DATA), read from the raw set
(results/simini/sim_ini_21730, tools/lib/raw_set.reference_listing; from $REFERENCE/simini/simini_21730 until 9
December 2026).

The records used are kept in capri_data/sources/raw/capri/results/sim_ini_21730/ (rows filtered, values unchanged), so
the table rebuilds without CAPRI's file.

Output: capri_data/baselines/capri_greendeal_ref/1730/market/market_prod_grof_2030.csv
  capri_ms   CAPRI's country with supply models (RMSSUP)
  product    CAPRI's market product (XX)
  prod_kt    DATA(capri_ms, "Prod", product, "CAL")
  grof_kt    the sum of DATA(capri_ms, "GROF", row, "TRD") over the rows CAPRI maps to the product
  ratio      prod_kt / grof_kt
  (a pair is written where both are positive)

At the base year (--year 2017; KNOWN_ISSUES K252, KB plans/year2040/K252C_BASE_YEAR_INPUTS_PLAN_2026-12-04.md) the ratio
of CAPRI's ex-post mode (%SIM% == %BAS%): its market's calibration point is DATA_CAL at "BAS" (arm/load_cal.gms l. 181,
COL_STORE with Prod) and its trend is the base year (capmod/load_base_data_and_trends.gms l. 653-654: DATA(RS, ColsRead,
RowsRead, "TRD") = DATA(..., "BAS")), so prod_kt = DATA(capri_ms, "Prod", product, "BAS") and grof_kt the sum of
DATA(capri_ms, "GROF", row, "BAS"), from the same file's "BAS" column (sim_ini_21730's DATA at "BAS" is the base year's:
its PROD at "BAS" is data_market_1730defaulta's DATA_CAL at "BAS"). Output: capri_data/2017/market/market_prod_grof_2017.csv.

    python tools/build/build_market_prod_grof_2030.py [--year 2030 | 2017]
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
sys.path.insert(0, str(ROOT / "tools" / "lib"))
from raw_set import reference_listing  # noqa: E402  (sim_ini_21730 on the raw set)
from _sources_io import read_source, source_records, write_source  # noqa: E402  (capri_data/sources: Parquet)

KEEP_DIR = DATA_DIR / "sources" / "raw" / "capri" / "results" / "sim_ini_21730"
KEEP = KEEP_DIR / "data_prod_grof_rmssup.parquet"
OUT = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "market" / "market_prod_grof_2030.csv"
#: the columns of DATA per year: (PROD's, GROF's); 2030 the calibration point and the trend, the base year 2017 "BAS" for
#: both (CAPRI's ex-post mode)
COLUMNS = {2030: ("CAL", "TRD"), 2017: ("BAS", "BAS")}
#: the market products whose gross rows are not their own (arm/simu_calibration_to_supply.gms l. 230-243)
SPECIAL = {"RICE": ("PARI",), "OLIO": ("OLIV",), "MILK": ("COMI", "SGMI")}


def _set(name: str) -> list:
    return pd.read_csv(reference_listing(name), dtype=str)["d0"].tolist()


def _pairs(name: str) -> list:
    t = pd.read_csv(reference_listing(name), dtype=str)
    return list(zip(t["d0"], t["d1"]))


def extract() -> pd.DataFrame:
    """The records of DATA used: PROD at CAL and GROF at TRD of the countries with supply models, and both at BAS."""
    rmssup = set(_set("RMSSUP"))
    keep = []
    for ch in pd.read_csv(reference_listing("DATA"), dtype=str, chunksize=500_000):
        c = ch[ch["d0"].isin(rmssup)
               & (((ch["d1"] == "PROD") & ch["d3"].isin(["CAL", "BAS"])) | ((ch["d1"] == "GROF") & ch["d3"].isin(["TRD", "BAS"])))]
        keep.append(c[["d0", "d1", "d2", "d3", "value"]])
    out = pd.concat(keep).rename(columns={"d0": "capri_ms", "d1": "item", "d2": "row", "d3": "col"})
    used = set()
    for xx, grof_rows in _products().items():
        used |= {("PROD", xx)} | {("GROF", r) for r in grof_rows}
    out = out[[(i, r) in used for i, r in zip(out["item"], out["row"])]]
    return out.sort_values(["capri_ms", "item", "row", "col"]).reset_index(drop=True)


def _products() -> dict:
    """CAPRI's market products of the supply models and the gross rows each is made of: XX_SUPPLY less the young
    animals (xxOmYani, which CAPRI hands over as production less their use, l. 207-213), through CAP_TO_TRD, and the
    special cases (rice, olive oil, raw milk)."""
    yani = set(_set("xxOmYani"))
    to_trd = {}
    for row, xx in _pairs("CAP_TO_TRD"):
        to_trd.setdefault(xx, []).append(row)
    products = {xx: tuple(to_trd.get(xx, (xx,))) for xx in _set("XX_SUPPLY") if xx not in yani}
    products.update(SPECIAL)
    return products


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, default=2030, help="2030 (CAPRI's calibration point) or 2017 (the base year)")
    a = ap.parse_args()
    if a.year not in COLUMNS:
        raise SystemExit(f"--year {a.year}: sim_ini_21730 holds 2030 (CAL, TRD) and the base year 2017 (BAS); another "
                         f"simulation year needs its own simulation start (KB plans/year2040, Y3)")
    pcol, gcol = COLUMNS[a.year]
    out_ = OUT if a.year == 2030 else DATA_DIR / str(a.year) / "market" / f"market_prod_grof_{a.year}.csv"
    if a.year == 2030:          # the 2030 invocation keeps the extract (both years' records)
        KEEP_DIR.mkdir(parents=True, exist_ok=True)
        write_source(extract(), KEEP, index=False)
    src = read_source(KEEP, dtype={"capri_ms": str, "item": str, "row": str, "col": str})
    src = src[((src["item"] == "PROD") & (src["col"] == pcol)) | ((src["item"] == "GROF") & (src["col"] == gcol))]
    v = {(r.capri_ms, r.item, r.row): float(r.value) for r in src.itertuples()}
    products = _products()
    rows = []
    for ms in sorted({k[0] for k in v}):
        for xx, grof_rows in sorted(products.items()):
            p = v.get((ms, "PROD", xx), 0.0)
            g = sum(v.get((ms, "GROF", r), 0.0) for r in grof_rows)
            if p > 0 and g > 0:
                rows.append(dict(capri_ms=ms, product=xx, prod_kt=p, grof_kt=g, ratio=p / g))
    df = pd.DataFrame(rows)
    out_.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_, index=False)
    print(f"{len(df)} rows -> {out_.relative_to(ROOT)} (PROD at {pcol}, GROF at {gcol})")
    print(df.groupby("product")["ratio"].describe()[["count", "min", "50%", "max"]].to_string(float_format=lambda x: f"{x:.4f}"))


if __name__ == "__main__":
    main()
