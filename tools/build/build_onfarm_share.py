"""CAPRI's on-farm share of each output per member state (p_onFarmShare, supply/pmp.gms l. 41-49 and
supply/def_start_value_and_data.gms l. 27-35; KNOWN_ISSUES K213, K265): the share of an output's production its
farms keep as seed or lose, (SEDF + SEDM + LOSF) / GROF of the member state, for every output CAPRI's data give a
production (CAPRI's outputs O; straw has its region's own rule, tools/build/build_straw_balance_2030.py).

CAPRI's supply model sells the rest: SUPBAL_ takes the output x (1 - p_onFarmShare) into the net put
(supply/supply_model.gms l. 4606-4609), which LINEAR_ values at UVAG (l. 4642), and a fodder's output reaches the feed
balance on the same part; the report values a fodder crop's output at UVAG(FODDO) = PSHW x (1 - p_onFarmShare)
(reports/sol_simy.gms l. 753). The regional supply model takes the share on its crops' and animals' market output
(capri_mod/supply/regional_supply/net_revenues.py, KNOWN_ISSUES K265), the income on the fodder crops' output
(capri_mod/income/income_module.py crop_fodder_output, K213).

The items are at "CUR", the simulation's year:
  2030  CAPRI's baseline starts its "CUR" from the trend, DATA(MS, NET, OMS, "CUR") = "Y" after "Y" = "TRD" where the
        trend holds a value (capmod/inflation_and_trend_interpolation.gms l. 153-154, coupling/equations/
        inflation_and_trend_interpolation.py DATA_NET_OMS_CUR): sim_ini_21730's DATA at "TRD", else at "Y";
  2017  the base year's PMP calibration takes "BAS" (supply/pmp.gms l. 33): sim_ini_21730's DATA at "BAS".

Source: the raw set nuvolaTeam/capri-mod-raw, capri/results/simini/sim_ini_21730/DATA (CAPRI's 2030 simulation start;
the same table as the reference export simini_21730/DATA.csv.gz); with --download the rows of the model's member states
(capri_data/codes/regional_units.csv capri_ms), the items GROF, LOSF, SEDF, SEDM, CAPRI's outputs O and the years BAS,
TRD, Y are kept in capri_data/sources/raw/capri/results/sim_ini_21730/onfarm_items.parquet, so the builder reruns
without it. The statement is capri_mod/supply/equations/pmp.py p_onFarmShare.

Outputs (ms, product, onfarm_share; a row per member state and output with a production, the share 0 where CAPRI's
data hold no seed or losses, above 1 where they exceed the production: CAPRI's NEG_OUTPUT, whose crops' levels its
simulation fixes, supply/prep_sim.gms l. 338-349):
  capri_data/2017/supply/onfarm_share_2017.csv
  capri_data/baselines/capri_greendeal_ref/1730/supply/onfarm_share_2030.csv

    python tools/build/build_onfarm_share.py [--download]

(Until 8 December 2026 tools/build/build_fodder_onfarm_share.py wrote the fodders' rows alone, feed/
fodder_onfarm_share_<year>.csv, from sim_ini's "Y" and "BAS"; the fodders' shares are the same.)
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
sys.path.insert(0, str(ROOT / "tools" / "lib"))
sys.path.insert(0, str(ROOT))
from capri_mod.csvio import read_csv  # noqa: E402
from _sources_io import read_source, write_source  # noqa: E402  (capri_data/sources: Parquet)

REPO = "nuvolaTeam/capri-mod-raw"
RAW = "capri/results/simini/sim_ini_21730/DATA.parquet"
KEEP = DATA_DIR / "sources" / "raw" / "capri" / "results" / "sim_ini_21730" / "onfarm_items.parquet"
ITEMS = ("GROF", "LOSF", "SEDF", "SEDM")
YEARS = ("BAS", "TRD", "Y")
OUT = {2017: DATA_DIR / "2017" / "supply" / "onfarm_share_2017.csv",
       2030: DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "supply" / "onfarm_share_2030.csv"}


def _member_states() -> list:
    return sorted(set(read_csv(DATA_DIR / "codes" / "regional_units.csv", keep_default_na=False)["capri_ms"]))


def _outputs() -> list:
    """CAPRI's outputs O (capri_data/codes/capri/O.csv) but straw, whose share is its region's (0.9 LOSF / GROF)."""
    return [o for o in read_csv(DATA_DIR / "codes" / "capri" / "O.csv", keep_default_na=False)["code"]
            if o != "STRA"]


def _extract() -> pd.DataFrame:
    """sim_ini_21730's DATA rows of the member states' outputs' production, seed and losses (ms, item, product, year,
    value)."""
    import pyarrow.dataset as ds
    from huggingface_hub import hf_hub_download
    with tempfile.TemporaryDirectory() as td:
        p = Path(hf_hub_download(REPO, RAW, repo_type="dataset", local_dir=td))
        t = ds.dataset(p).to_table(filter=ds.field("d1").isin(_member_states()) & ds.field("d2").isin(list(ITEMS))
                                   & ds.field("d3").isin(_outputs()) & ds.field("d4").isin(list(YEARS))).to_pandas()
    if t["special"].fillna("").ne("").any():
        raise SystemExit("DATA: special values among the items")
    t = pd.DataFrame({"ms": t.d1.values, "item": t.d2.values, "product": t.d3.values, "year": t.d4.values,
                      "value": t.value.astype(float).values})
    return t.sort_values(["ms", "product", "year", "item"], ignore_index=True)


def shares(t: pd.DataFrame, year: int) -> pd.DataFrame:
    """p_onFarmShare of every member state and output with a production at the year's "CUR" (module docstring)."""
    from capri_mod.coupling.equations.inflation_and_trend_interpolation import DATA_NET_OMS_CUR
    from capri_mod.supply.equations.pmp import p_onFarmShare
    v = {(m_, i_, p_, y_): float(x_) for m_, i_, p_, y_, x_ in zip(t.ms, t["item"], t["product"], t.year, t.value)}

    def cur(m_, i_, p_):
        if year == 2017:
            return v.get((m_, i_, p_, "BAS"), 0.0)
        return DATA_NET_OMS_CUR(v.get((m_, i_, p_, "TRD")), v.get((m_, i_, p_, "Y")))
    rows = []
    for m_, p_ in sorted({(m_, p_) for m_, _i, p_, _y in v}):
        g = cur(m_, "GROF", p_)
        if g <= 0:
            continue
        s = p_onFarmShare(p_, cur(m_, "SEDF", p_), cur(m_, "SEDM", p_), cur(m_, "LOSF", p_), g)
        rows.append(dict(ms=m_, product=p_, onfarm_share=s))
    o = pd.DataFrame(rows, columns=["ms", "product", "onfarm_share"])
    if (o.onfarm_share < 0).any():
        raise ValueError(f"{year}: a negative on-farm share: {o[o.onfarm_share < 0].head().to_dict('records')}")
    return o


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--download", action="store_true", help="read the raw set (else the kept extract)")
    a = ap.parse_args()
    if a.download:
        write_source(_extract(), KEEP, index=False)
        print(f"kept {KEEP.relative_to(ROOT)}")
    t = read_source(KEEP, keep_default_na=False)
    for year, out in OUT.items():
        o = shares(t, year)
        out.parent.mkdir(parents=True, exist_ok=True)
        o.to_csv(out, index=False)
        pos = o[o.onfarm_share > 0]
        print(f"{out.relative_to(ROOT)}: {len(o)} member state x output rows ({len(pos)} with a share); median of "
              f"those by output {pos.groupby('product').onfarm_share.median().round(3).to_dict()}")
        neg = o[o.onfarm_share > 1]
        if len(neg):
            print(f"  seed and losses above the production (CAPRI's NEG_OUTPUT, its crops' levels fixed: "
                  f"supply/prep_sim.gms l. 338-349): {neg.to_dict('records')}")


if __name__ == "__main__":
    main()
