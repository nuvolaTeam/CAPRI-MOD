r"""CAPRI's production at the trend of its regions with supply models, DATA(RMSSUP, "Prod", XX, "TRD") at 2030: the
input of CAPRI's per-loop rules for the small supply cells in the market (arm/simu_calibration_to_supply.gms l. 356-357,
375-379, 403-410; KNOWN_ISSUES K230; capri_mod/market/equations/simu_calibration_to_supply.py).

Source: the raw set nuvolaTeam/capri-mod-raw, capri/results/arm/chk_market_data_greendeal_greendeal_scenarios (CAPRI's
market data of its 2030 Green Deal step, lnds8_org18_pest20_mine13crp_surp30 by the file's META, written by
arm/unload_market_data_for_debugging.gms from prep_market.gms l. 1211 before the step's loop): p_dataCopy, DATA of
the years cal, CUR, TRD, Y and the simulation year, and the set RMSSUP (the member states, Norway, the UK, Turkey and
the Western Balkans). With --download the rows kept are written to
capri_data/sources/raw/capri/results/arm/chk_market_data_greendeal/rmssup_prod_trd.parquet, so the builder reruns
without it. A record GAMS wrote as EPS is 0 here (GAMS compares EPS as 0: every rule below holds for it as for 0).

The check printed (not a condition): the step's DATA(RMSSUP, "Prod", XX, "TRD") against sim_ini_21730's PROD at CAL
(capri_data/sources/raw/capri/results/sim_ini_21730/data_prod_grof_rmssup.parquet) in their common cells.

Output: capri_data/baselines/capri_greendeal_ref/1730/market/rmssup_prod_trd_2030.csv
    rms (CAPRI's region), capri_x (CAPRI's product), x (the model's market product, codes/model_commodities.csv;
    empty for CAPRI's products the model's market has not: the young animals, raw milk's parts COMI and SGMI, FEDE, the
    crops PARI, SUGB and OLIV whose market products are RICE, SUGA and OLIO), prod_trd (1000 t)

At the base year (--year 2017; KNOWN_ISSUES K252, KB plans/year2040/K252C_BASE_YEAR_INPUTS_PLAN_2026-12-04.md): CAPRI's
ex-post mode (%SIM% == %BAS%) sets the trend to the base year, DATA(RS, ColsRead, RowsRead, "TRD") = DATA(..., "BAS")
(capmod/load_base_data_and_trends.gms l. 653-654), and applies the rules (they are outside the ex-post branch of
simu_calibration_to_supply.gms, l. 332-351), so prod_trd is DATA(RMSSUP, "PROD", XX, "BAS"): from the raw set's
capri/results/simini/sim_ini_21730 (DATA at "BAS", the base year's; RMSSUP), kept with --download as
capri_data/sources/raw/capri/results/sim_ini_21730/rmssup_prod_bas.parquet. The check printed: against the PROD at "BAS"
of data_prod_grof_rmssup.parquet (the market products' rows of the same DATA). Output:
capri_data/2017/market/rmssup_prod_trd_2017.csv, the same columns.

    python tools/build/build_rmssup_prod_trd_2030.py [--year 2030 | 2017] [--download]
"""
from __future__ import annotations

import argparse
import sys
import tempfile
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools" / "lib"))
from capri_mod.csvio import read_csv, to_csv  # noqa: E402
from _sources_io import read_source, write_source  # noqa: E402  (capri_data/sources: Parquet)

REPO = "nuvolaTeam/capri-mod-raw"
RAW = "capri/results/arm/chk_market_data_greendeal_greendeal_scenarios"
KEEP = DATA_DIR / "sources" / "raw" / "capri" / "results" / "arm" / "chk_market_data_greendeal" / "rmssup_prod_trd.parquet"
SIMINI = DATA_DIR / "sources" / "raw" / "capri" / "results" / "sim_ini_21730" / "data_prod_grof_rmssup.parquet"
#: the base year's (CAPRI's ex-post trend): DATA(RMSSUP, "PROD", XX, "BAS") of CAPRI's 2030 simulation start
RAW_BAS = "capri/results/simini/sim_ini_21730"
KEEP_BAS = DATA_DIR / "sources" / "raw" / "capri" / "results" / "sim_ini_21730" / "rmssup_prod_bas.parquet"
OUT = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "market" / "rmssup_prod_trd_2030.csv"


def _extract() -> pd.DataFrame:
    """DATA(RMSSUP, "Prod", XX, "TRD") of the step's market data: rms, capri_x, prod_trd (EPS as 0)."""
    import pyarrow.parquet as pq
    from huggingface_hub import hf_hub_download
    with tempfile.TemporaryDirectory() as td:
        rp = Path(hf_hub_download(REPO, f"{RAW}/RMSSUP.parquet", repo_type="dataset", local_dir=td))
        rms = set(pq.read_table(rp).column("d1").to_pylist())
        dp = Path(hf_hub_download(REPO, f"{RAW}/p_dataCopy.parquet", repo_type="dataset", local_dir=td))
        t = pq.read_table(dp, columns=["d1", "d2", "d3", "d4", "value", "special"],
                          filters=[("d4", "=", "TRD")]).to_pandas()
    t = t[t.d1.isin(rms) & (t.d2.str.upper() == "PROD")]
    sp = t.special.fillna("")
    bad = sorted(set(sp) - {"", "value:EPS"})
    if bad:
        raise SystemExit(f"p_dataCopy: special values {bad} among DATA(RMSSUP, 'Prod', XX, 'TRD')")
    val = t.value.astype(float).where(sp == "", 0.0)
    return pd.DataFrame({"rms": t.d1.values, "capri_x": t.d3.values, "prod_trd": val.values})


def _extract_bas() -> pd.DataFrame:
    """DATA(RMSSUP, "PROD", XX, "BAS") of CAPRI's 2030 simulation start (the base year's): rms, capri_x, prod_trd."""
    import pyarrow.parquet as pq
    from huggingface_hub import hf_hub_download
    with tempfile.TemporaryDirectory() as td:
        rp = Path(hf_hub_download(REPO, f"{RAW_BAS}/RMSSUP.parquet", repo_type="dataset", local_dir=td))
        rms = set(pq.read_table(rp).column("d1").to_pylist())
        dp = Path(hf_hub_download(REPO, f"{RAW_BAS}/DATA.parquet", repo_type="dataset", local_dir=td))
        t = pq.read_table(dp, columns=["d1", "d2", "d3", "d4", "value", "special"],
                          filters=[("d4", "=", "BAS")]).to_pandas()
    t = t[t.d1.isin(rms) & (t.d2.str.upper() == "PROD")]
    sp = t.special.fillna("")
    bad = sorted(set(sp) - {"", "value:EPS"})
    if bad:
        raise SystemExit(f"sim_ini_21730 DATA: special values {bad} among DATA(RMSSUP, 'PROD', XX, 'BAS')")
    val = t.value.astype(float).where(sp == "", 0.0)
    return pd.DataFrame({"rms": t.d1.values, "capri_x": t.d3.values, "prod_trd": val.values})


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, default=2030, help="2030 (CAPRI's Green Deal step's trend) or 2017 (the base year)")
    ap.add_argument("--download", action="store_true", help="read the raw set (else the kept extract)")
    a = ap.parse_args()
    if a.year not in (2030, 2017):
        raise SystemExit(f"--year {a.year}: the sources hold 2030 and the base year 2017; another simulation year "
                         f"needs CAPRI's market data of that year (KB plans/year2040, Y2)")
    base = a.year == 2017
    keep = KEEP_BAS if base else KEEP
    out_path = DATA_DIR / "2017" / "market" / "rmssup_prod_trd_2017.csv" if base else OUT
    if a.download:
        write_source(_extract_bas() if base else _extract(), keep, index=False)
        print(f"kept {keep.relative_to(ROOT)}")
    ex = read_source(keep)
    com = read_csv(DATA_DIR / "codes" / "model_commodities.csv", keep_default_na=False)
    to_model = dict(zip(com.capri_code, com.code))
    out = pd.DataFrame({"rms": ex.rms, "capri_x": ex.capri_x, "x": ex.capri_x.map(to_model).fillna(""),
                        "prod_trd": ex.prod_trd.astype(float)}).sort_values(["rms", "capri_x"])
    if out.duplicated(["rms", "capri_x"]).any():
        raise SystemExit("duplicate (rms, capri_x) rows")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    to_csv(out, out_path, index=False)
    # the check: the step's trend against sim_ini_21730's PROD at CAL (at the base year: at BAS)
    ccol = "BAS" if base else "CAL"
    si = read_source(SIMINI)
    cal = si[(si["item"] == "PROD") & (si["col"] == ccol)].rename(columns={"capri_ms": "rms", "row": "capri_x",
                                                                         "value": "cal"})
    j = out.merge(cal[["rms", "capri_x", "cal"]], on=["rms", "capri_x"], how="inner")
    j["cal"] = j["cal"].astype(float)
    rel = ((j.prod_trd - j.cal).abs() / j.cal.abs().clip(lower=1e-6))
    print(f"wrote {out_path.relative_to(ROOT)}: {len(out)} rows, {out.rms.nunique()} regions, "
          f"{int((out.x == '').sum())} rows without a model product; against sim_ini_21730's PROD at {ccol}: "
          f"{len(j)} common cells, {int((rel < 1e-9).sum())} equal within 1e-9")


if __name__ == "__main__":
    main()
