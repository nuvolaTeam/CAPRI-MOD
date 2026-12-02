r"""The data of CAPRI's land owners' welfare in the non-EU market regions (reports/welfare.gms l. 345-400, %supremaMrk%
on): the land-use elasticities p_elasLU at the calibration point and each region's input price index, and CAPRI's
own Green Deal step's rents and land owners' surplus per land type as the check.

Inputs, from the raw set nuvolaTeam/capri-mod-raw (a local copy of its capri/ folder with --raw, else the files
downloaded; huggingface_hub, its own token file, never printed):
- results/simini/sim_ini_21730/p_elasLU.parquet: p_elasLU(RMS, luEla, luEla1, "CAL");
- results/simini/sim_ini_21730/DATA.parquet: DATA(RMS, "PPri", "Inpe", "CAL") (welfare.gms divides the rents by it);
- results/capmod/res_2_1730greendeal_lnds8_org18_pest20_mine13crp_surp30_diet00_oth00defaultA/dataOut.parquet: the
  step's D_AREA and ProfitLandUse per land type (the check, not a model input).
The land types' levels and rents at the calibration point are the land market's (noneu_land_market.csv land_kha,
rent: sim_ini's LEVL and D_AREA at CAL, the same numbers).

Outputs: capri_data/2017/market/noneu_land_elas.csv (rms, lu, lu1, elas, inpe) and
capri_data/validation/greendeal_2030/noneu_landuse_welfare.csv (rms, lu, d_area, profit_landuse: CAPRI's Green Deal
step, CAPRI's 2030 money, EUR per ha and EUR million).
Checked (capri_mod/tests/test_noneu_land_welfare.py): CAPRI's formula on these data and the step's rents gives the
step's ProfitLandUse in all 45 regions and six land types (1 December 2026: the largest relative difference 0).

    python tools/build/build_noneu_land_welfare.py [--raw RAW_DIR]
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from capri_mod.csvio import read_csv  # noqa: E402  (exact float reads)

MKT = ROOT / "capri_data" / "2017" / "market"
OUT = MKT / "noneu_land_elas.csv"
OUT_CHECK = ROOT / "capri_data" / "validation" / "greendeal_2030" / "noneu_landuse_welfare.csv"
RAW_REPO = "nuvolaTeam/capri-mod-raw"
RAW_ELAS = "results/simini/sim_ini_21730/p_elasLU.parquet"
RAW_DATA = "results/simini/sim_ini_21730/DATA.parquet"
RAW_GD = ("results/capmod/res_2_1730greendeal_lnds8_org18_pest20_mine13crp_surp30_diet00_oth00defaultA/"
          "dataOut.parquet")
#: CAPRI's luEla (arm/arm_sets.gms l. 378-385): the land types kept (the order of the welfare's loop is
#: capri_mod/market/welfare.py LU_ELA's)
LU_ELA = ("FORE", "ARTIF", "OLND", "TCRP", "FODFAL", "FRUN")


def raw_file(raw, rel: str) -> Path:
    if raw is not None:
        return Path(raw) / rel
    from huggingface_hub import hf_hub_download
    return Path(hf_hub_download(RAW_REPO, f"capri/{rel}", repo_type="dataset"))


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path)
    a = ap.parse_args()
    lm = read_csv(MKT / "noneu_land_market.csv", keep_default_na=False)
    rms_list = sorted(set(lm.rms))
    e = pd.read_parquet(raw_file(a.raw, RAW_ELAS))
    if e["special"].fillna("").ne("").any():
        raise ValueError("p_elasLU: special values")
    e = e[(e.d4 == "CAL") & e.d1.isin(rms_list) & e.d2.isin(LU_ELA) & e.d3.isin(LU_ELA)]
    d = pd.read_parquet(raw_file(a.raw, RAW_DATA), columns=["d1", "d2", "d3", "d4", "value", "special"])
    d = d[d.d1.isin(rms_list) & (d.d2 == "PPRI") & (d.d3 == "INPE") & (d.d4 == "CAL")]
    inpe = {r_.d1: float(r_.value) for r_ in d.itertuples(index=False)}
    missing = sorted(set(rms_list) - set(inpe))
    if missing:
        raise ValueError(f"sim_ini DATA: no PPri Inpe CAL for {missing}")
    rows = [(r_.d1, r_.d2, r_.d3, repr(float(r_.value)), repr(inpe[r_.d1])) for r_ in e.itertuples(index=False)]
    out = pd.DataFrame(rows, columns=["rms", "lu", "lu1", "elas", "inpe"]).sort_values(["rms", "lu", "lu1"])
    out.to_csv(OUT, index=False, lineterminator="\n")
    g = pd.read_parquet(raw_file(a.raw, RAW_GD))
    g = g[g.d1.isin(rms_list) & (g.d2 == "") & g.d3.isin(LU_ELA) & g.d4.isin(["D_AREA", "ProfitLandUse"])
          & (g.d5 == "2030")]
    p = g.pivot_table(index=["d1", "d3"], columns="d4", values="value", aggfunc="first").reset_index()
    chk = pd.DataFrame({"rms": p.d1, "lu": p.d3, "d_area": [repr(float(v)) for v in p["D_AREA"]],
                        "profit_landuse": [repr(float(v)) for v in p["ProfitLandUse"]]}).sort_values(["rms", "lu"])
    OUT_CHECK.parent.mkdir(parents=True, exist_ok=True)
    chk.to_csv(OUT_CHECK, index=False, lineterminator="\n")
    print(f"{OUT.relative_to(ROOT)}: {out.rms.nunique()} regions, {len(out)} rows; "
          f"{OUT_CHECK.relative_to(ROOT)}: {len(chk)} rows")


if __name__ == "__main__":
    main()
