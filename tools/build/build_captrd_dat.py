"""CAPRI's data include files that CAPTRD reads, as CSV for CAPTRD-MOD.

Sources (CAPRI star 3.0 dat folder, from the project lead's installation, converted to CSV by
tools/build/convert_sources.py, capri_data/sources/raw/capri/dat/):
  policy/livestock_units_p_LUUnits.parquet   p_LUUnits(act)              livestock units per head (prep_data_for_estimation
                                                                     .gms l. 160-162, the stocking density LU)
  biofuel/biofuel_technology_params_p_ExtrRates.parquet  p_ExtrRates(fuel, stock)  biofuel per ton of feedstock
                                         (load_coco1_data.gms l. 524-537, the default biostocks)
  biofuel/biofuel_technology_params_p_ByProduct.parquet  p_ByProduct(byprod, stock)  by-product per ton of feedstock
                                         (l. 545-548, DDGS)
  coco/milk_quota_dat_p_MQuotaDat.parquet    p_MQuotaDat(MS, info, year) milk quotas, deliveries and direct sales (DG AGRI)
  policy/smal_pshar_p_smallProdShare.parquet p_smallProdShare(year, MS)  small producers' share outside compulsory set-aside
and from CAPRI's code (capri_data/sources/raw/capri/gams, the same converter):
  pol_input/mquota_update_PMQuotaReg.parquet PMQuotaReg(MS, QUTtot, year) total milk quotas 2004-2014 (1000 t)
  baseline/labour_ageline_p_minLabourPerAct.parquet  p_minLabourPerAct(act)  minimum labour per activity unit (h, 2008)
and CAPRI's sugar quota GDX input_load_sugar_quotas.gdx (capri_data/sources/raw/capri/dat/sugar, README there):
  p_SQuotas, p_PPSQRenounce, p_PPSQCBuyBack (p_PPSQWithdraw: no records)
and CAPRI's farm holders' age lines dat/baseline/ageline.gdx AGELINE(region, age, year) from the raw set (d1 region, d2
age, d3 year; until 9 December 2026 the parquet mirror of CAPRI's dat folder; the year label "ageline" kept as it is,
CAPTRD reads only the years of its YEARS set), read by baseline/labour_ageline.gms (captrd.gms l. 902)
CAPTRD includes livestock_units from policy/rd_static.gms or the policy sets, the biofuel parameters at captrd.gms
l. 340-341 (%NewBiofuelModule% = ON), the quota and set-aside data in captrd/captrd_policy.gms.

GAMS labels are case-insensitive: they are written in upper case ("BioE" is BIOE).

Output: capri_data/pipeline/captrd/dat/{p_luunits, p_extrrates, p_byproduct, p_mquotadat, p_mquotareg,
p_smallprodshare, p_squotas, p_ppsqrenounce, p_ppsqcbuyback, p_minlabourperact, ageline}.csv

    python tools/build/build_captrd_dat.py [--raw DIR]     # DIR: a local copy of the raw set's capri/ folder
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
SRC = DATA_DIR / "sources" / "raw" / "capri" / "dat"
OUT = DATA_DIR / "pipeline" / "captrd" / "dat"
sys.path.insert(0, str(ROOT / "tools" / "lib"))
from _sources_io import read_source, source_records, write_source  # noqa: E402  (capri_data/sources: Parquet)
#: the raw set's folder of CAPRI's dat/baseline/ageline.gdx (tools/lib/raw_set.py; until 9 December 2026 its parquet
#: mirror capri_sources/dat/baseline/ageline/ageline.parquet, columns uni_0, uni_1, uni_2, value)
AGELINE = "dat/baseline/ageline"


def _records(rel: str, cols, upper: int):
    """The records of a converted source (capri_data/sources/<rel>, tools/build/convert_sources.py): the
    first `upper` columns upper-cased (GAMS labels are case-insensitive), the value as float."""
    t = read_source(DATA_DIR / "sources" / rel, dtype=str, keep_default_na=False)   # Parquet (_sources_io)
    rd = [list(t.columns)] + t.values.tolist()
    if rd[0] != cols:
        raise ValueError(f"{rel}: columns {rd[0]}, expected {cols}")
    return [(*(k.upper() for k in r[:upper]), *r[upper:-1], float(r[-1])) for r in rd[1:]]


def _write(name, header, rows):
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / f"{name}.csv", "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        for r in rows:
            w.writerow((*r[:-1], repr(r[-1])))
    print(f"{name}.csv: {len(rows)} records")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raw", type=Path, help="a local copy of the raw set's capri/ folder (default: downloaded)")
    a = ap.parse_args()
    _write("p_luunits", ["act", "value"],
           _records("raw/capri/dat/policy/livestock_units_p_LUUnits.parquet", ["act", "value"], 1))
    bio = "raw/capri/dat/biofuel/biofuel_technology_params_"
    _write("p_extrrates", ["fuel", "stock", "value"], _records(bio + "p_ExtrRates.parquet", ["fuel", "stock", "value"], 2))
    _write("p_byproduct", ["byproduct", "stock", "value"],
           _records(bio + "p_ByProduct.parquet", ["byproduct", "stock", "value"], 2))
    _write("p_mquotadat", ["region", "info", "year", "value"],
           _records("raw/capri/dat/coco/milk_quota_dat_p_MQuotaDat.parquet", ["region", "info", "year", "value"], 3))
    _write("p_mquotareg", ["region", "info", "year", "value"],
           _records("raw/capri/gams/pol_input/mquota_update_PMQuotaReg.parquet", ["region", "info", "year", "value"], 3))
    _write("p_smallprodshare", ["year", "region", "value"],
           _records("raw/capri/dat/policy/smal_pshar_p_smallProdShare.parquet", ["year", "region", "value"], 2))
    for f, hdr in (("p_SQuotas", ["region", "quota", "year", "value"]), ("p_PPSQRenounce", ["region", "year", "value"]),
                   ("p_PPSQCBuyBack", ["region", "year", "value"])):
        t = read_source(SRC / "sugar" / f"{f}.parquet", dtype=str, keep_default_na=False)
        rd = [list(t.columns)] + t.values.tolist()
        if rd[0] != hdr:
            raise ValueError(f"{f}.parquet: columns {rd[0]}, expected {hdr}")
        _write(f.lower(), hdr, [(*r[:-1], float(r[-1])) for r in rd[1:]])
    _write("p_minlabourperact", ["act", "value"],
           _records("raw/capri/gams/baseline/labour_ageline_p_minLabourPerAct.parquet", ["act", "value"], 1))
    from raw_set import symbol
    ag = symbol(AGELINE, "ageline", a.raw)
    if (ag["special"].fillna("").astype(str) != "").any():
        raise ValueError(f"ageline: special values {sorted(set(ag['special']))}")
    _write("ageline", ["region", "age", "year", "value"],
           [(str(r.d1).upper(), str(r.d2).upper(), str(r.d3).upper(), float(r.value))
            for r in ag.itertuples(index=False)])


if __name__ == "__main__":
    main()
