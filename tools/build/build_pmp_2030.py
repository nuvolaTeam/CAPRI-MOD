"""CAPRI star 3.0's PMP terms of its 2030 baseline calibration, as CSV (KNOWN_ISSUES K61, decision 5a.5).

CAPMOD simulates 2030 with the PMP terms its baseline calibration writes (baseline/fin_cal.gms l. 143:
pmppar_<NTSLVL><BAS><SIM><CC>...gdx, read by capmod/create_sim_ini_gdx.gms l. 491). They were exported from the
project lead's CAPRI installation with tools/gams/export_pmp_2030.gms (plain gdxdump of every
output/results/baseline/pmppar_21730<CC>defaulta.gdx, plus dat/estnlp/results.gdx VB, VD) on 21 October 2026.

Symbols (supply/supply_model.gms QUADRA_ l. 5284, GRPLEVL_ l. 4892, LandMarket_ l. 4831):
  p_pmpQuadTechn(r, act, a, a1)  quadratic terms per activity and technology (T; crops T1 / T2, CAPRI's high- and
                                 low-yield variants, capmod.gms l. 246)
  p_pmpQuadPact(r, grp, grp1)    quadratic terms on the crop groups' levels (CERE, CER2, OILS, OARA, FARA), stored
                                 for p_ordGrp(grp) <= p_ordGrp(grp1)
  p_pmpCnst(r, act, a)           linear terms
  p_pmpQuadLandTypes(r, lt, lt1), p_pmpCnstLandTypes(r, lt)   land supply / land market (Trustee_land)
  VB, VD (estnlp)                CAPRI's econometric estimates (2004) the terms are derived from
                                 (supply/define_pmp_terms.gms); kept for the record and for checks

Writes (CAPRI region codes, CAPRI activity codes; nothing mapped or changed here):
  capri_data/sources/intermediate/baseline_pmp/pmp_quad_techn_2030.parquet      region, activity, tech1, tech2, value
  capri_data/sources/intermediate/baseline_pmp/pmp_quad_pact_2030.parquet       region, group1, group2, value
  capri_data/sources/intermediate/baseline_pmp/pmp_quad_landtypes_2030.parquet  region, landtype1, landtype2, value
  capri_data/sources/intermediate/baseline_pmp/pmp_feed_inp_coeff_2030.parquet region, activity, tech, feed, coef (CNST / SLOP), value
  capri_data/sources/intermediate/baseline_pmp/estnlp_vb.parquet, estnlp_vd.parquet region, ..., level (VB.L, VD.L)
The linear terms p_pmpCnst and p_pmpCnstLandTypes were written to pmp_cnst_2030.csv and pmp_cnst_landtypes_2030.csv
until 30 October 2026; nothing read them (the model derives its linear terms from its own calibration, docs/
PMP_CAPRI_2030.md) and they were removed, the project lead's decision (KNOWN_ISSUES K103).

    python tools/build/build_pmp_2030.py [--raw DIR]      # DIR: a local copy of the raw set's capri/ folder

Read from the raw set (tools/lib/raw_set.py): results/baseline/pmppar_21730<CC>defaulta of every country and
dat/estnlp/results (VB, VD: their levels; a record whose level is GAMS's default 0 left out, as gdxdump leaves it
out). Until 9 December 2026 from the gdxdump listings of the same files (pmp2030/pmppar_21730<CC>defaulta.txt,
estnlp_results_VB.txt, estnlp_results_VD.txt), which round to the dump's 15 significant digits.
"""
from __future__ import annotations
import argparse
from pathlib import Path

import pandas as pd
import sys  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from _sources_io import read_source, source_records, write_source  # noqa: E402  (capri_data/sources: Parquet)

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
OUT = DATA_DIR / "sources" / "intermediate" / "baseline_pmp"
SYMBOLS = {"p_pmpQuadTechn": ("pmp_quad_techn_2030.parquet", ["region", "activity", "tech1", "tech2", "value"]),
           "p_pmpQuadPact": ("pmp_quad_pact_2030.parquet", ["region", "group1", "group2", "value"]),
           "p_pmpQuadLandTypes": ("pmp_quad_landtypes_2030.parquet", ["region", "landtype1", "landtype2", "value"]),
           "p_pmpFeedInpCoeff": ("pmp_feed_inp_coeff_2030.parquet", ["region", "activity", "tech", "feed", "coef", "value"])}
def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path, help="a local copy of the raw set's capri/ folder (default: downloaded)")
    a = ap.parse_args()
    from raw_set import country_sources, symbol
    OUT.mkdir(parents=True, exist_ok=True)
    files = country_sources("results/baseline/pmppar_21730<CC>defaulta")
    assert files, "no results/baseline/pmppar_21730<CC>defaulta in the raw set's manifest"
    for sym, (name, header) in SYMBOLS.items():
        parts = [symbol(f, sym, a.raw) for f in files]
        t = pd.concat(parts, ignore_index=True)
        t = t[[f"d{i}" for i in range(1, len(header))] + ["value"]]
        t.columns = header
        write_source(t, OUT / name, index=False)
        print(f"{name}: {len(t)} records from {len(files)} files")
    for sym, name, header in (("VB", "estnlp_vb.parquet", ["region", "group1", "group2", "level"]),
                              ("VD", "estnlp_vd.parquet", ["region", "activity", "level"])):
        t = symbol("dat/estnlp/results", sym, a.raw)
        t = t[(t.level != 0) | t.special.fillna("").str.contains("level:EPS")]
        t = t[[f"d{i}" for i in range(1, len(header))] + ["level"]]
        t.columns = header
        write_source(t, OUT / name, index=False)
        print(f"{name}: {len(t)} records")


if __name__ == "__main__":
    main()
