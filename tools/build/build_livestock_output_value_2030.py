"""CAPRI's 2030 output value per unit of activity level of the model's animals (KNOWN_ISSUES K273): the income accounts'
total output TOOU of the 2030 market year as CAPRI reports it.

CAPRI's total output of an activity is its outputs at their unit values (reports/calc_inc_indic.gms l. 30-31):

    DATA(%regions%,MPACT,"TOOU","%SIMY%")  $ p_dataCopy(%regions%,MPACT,"LEVL","%SIMY%")
      = SUM( PACT_TO_O(MPACT,O), p_dataCopy(%regions%,MPACT,O,"%SIMY%") * p_dataCopy(%regions%,"UVAG",O,"%SIMY%"))   * 0.001;

the final products, the young animals produced, the manure's nutrients MANN, MANP, MANK and the milk for feeding at
the region's UVAG. The model's animals are CAPRI's activity levels, the sums of their CAPRI activities'
(codes/model_activities.csv): their TOOU per level is the activities' level-weighted mean,

    TOOU(r, animal) = sum_m LEVL(r, m) x TOOU(r, m) / sum_m LEVL(r, m)      (EUR per level, CAPRI's 2030 money)

The model's 2030 output value per level was the 2017 one projected: its market products' part CAPRI's 2030 quantities
at the year's prices (projection_module.SUPBAL_outputsPerHead_Y), the young animals' at the year's UVAG
(projection/prices.py), the rest (the manure's nutrients, the milk for feeding) the 2017 value x the yield factor, so
the 2030 base accounts' TOOU of the cattle was 0-2.6% above CAPRI's (K273). The projection takes this table at the
2030 market year (ProjectionModule.DATA_TOOU_Y), over the deflator to the model's money.

Source: the raw set nuvolaTeam/capri-mod-raw, capri/results/capmod/res_2_1730greendeal_refdefaulta/dataOut.parquet
(CAPRI's 2030 Green Deal reference, the model's 2030 base: tools/lib/paths.BASELINE_REF); with --download its rows
DATA(region, activity, LEVL | TOOU, 2030) of the model's regional units and CAPRI's animal activities are kept in
capri_data/sources/raw/capri/results/res_2_1730greendeal_refdefaulta/activity_toou_2030.parquet, so the builder reruns
without it. An activity with a level and no TOOU row has TOOU 0 (GAMS stores no zero; counted in the output).

Output: capri_data/baselines/capri_greendeal_ref/1730/supply/livestock_output_value_coef_2030.csv (model region x
animal, EUR per unit of level in CAPRI's 2030 money; empty where CAPRI has no level of the animal in the region)

    python tools/build/build_livestock_output_value_2030.py [--download]
"""
from __future__ import annotations

import argparse
import sys
import tempfile
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "tools" / "lib"), str(ROOT)]
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
from _model_regions import UNITS  # noqa: E402  (capri_data/codes/regional_units.csv)
from _sources_io import read_source, write_source  # noqa: E402  (capri_data/sources: Parquet)

REPO = "nuvolaTeam/capri-mod-raw"
RAW = "capri/results/capmod/res_2_1730greendeal_refdefaulta/dataOut.parquet"
KEEP = (DATA_DIR / "sources" / "raw" / "capri" / "results" / "res_2_1730greendeal_refdefaulta"
        / "activity_toou_2030.parquet")
OUT = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "supply" / "livestock_output_value_coef_2030.csv"


def model_animal_members() -> dict:
    """The model's animals and their CAPRI activities (codes/model_activities.csv; OANI, an index, has no TOOU)."""
    from capri_mod.csvio import read_csv
    m = read_csv(DATA_DIR / "codes" / "model_activities.csv", keep_default_na=False)
    return {c: tuple(str(x).split(";")) for c, k, x in zip(m.code, m.kind, m.capri_codes) if k == "animal" and c != "OANI"}


def _extract() -> pd.DataFrame:
    import pyarrow.dataset as ds
    from huggingface_hub import hf_hub_download
    acts = sorted({a for ms in model_animal_members().values() for a in ms})
    with tempfile.TemporaryDirectory() as td:
        p = Path(hf_hub_download(REPO, RAW, repo_type="dataset", local_dir=td))
        t = ds.dataset(p).to_table(filter=ds.field("d3").isin(acts) & ds.field("d4").isin(["LEVL", "TOOU"])
                                   & (ds.field("d2") == "") & (ds.field("d5") == "2030")).to_pandas()
    t = t[t.d1.isin(UNITS)]
    if t["special"].fillna("").ne("").any():
        raise SystemExit("dataOut: special values among the levels and TOOU")
    t = pd.DataFrame({"region": t.d1.values, "activity": t.d3.values, "item": t.d4.values,
                      "value": t.value.astype(float).values})
    return t.sort_values(["region", "activity", "item"], ignore_index=True)


def DATA_TOOU_animal(levl: dict, toou: dict, acts) -> float | None:
    """A model animal's TOOU per level: sum_m LEVL_m x TOOU_m / sum_m LEVL_m over its CAPRI activities (calc_inc_indic.gms
    l. 30-31 per activity, the module docstring); None without a level."""
    L = sum(float(levl.get(a, 0.0) or 0.0) for a in acts)
    if not L > 0:
        return None
    return sum(float(levl.get(a, 0.0) or 0.0) * float(toou.get(a, 0.0) or 0.0) for a in acts) / L


def build(t: pd.DataFrame) -> tuple:
    members = model_animal_members()
    lev, tou = {}, {}
    for r, a, i, v in zip(t.region, t.activity, t["item"], t.value):
        (lev if i == "LEVL" else tou).setdefault(r, {})[a] = float(v)
    out, zero = {}, 0
    for r in sorted(lev):
        for an, acts in members.items():
            zero += sum(1 for a in acts if lev[r].get(a, 0.0) > 0 and a not in tou.get(r, {}))
            v = DATA_TOOU_animal(lev[r], tou.get(r, {}), acts)
            if v is not None:
                out.setdefault(r, {})[an] = v
    o = pd.DataFrame.from_dict(out, orient="index").reindex(columns=sorted(members)).sort_index()
    o = o.dropna(axis=1, how="all")
    return o, zero


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--download", action="store_true", help="read the raw set (else the kept extract)")
    a = ap.parse_args()
    if a.download:
        KEEP.parent.mkdir(parents=True, exist_ok=True)
        write_source(_extract(), KEEP, index=False)
        print(f"kept {KEEP.relative_to(ROOT)}")
    o, zero = build(read_source(KEEP, keep_default_na=False))
    from capri_mod.csvio import to_csv
    to_csv(o, OUT)
    print(f"{OUT.relative_to(ROOT)}: {o.shape[0]} regions x {o.shape[1]} animals, {int(o.notna().sum().sum())} cells; "
          f"{zero} activities with a level and no TOOU row (TOOU 0)")


if __name__ == "__main__":
    main()
