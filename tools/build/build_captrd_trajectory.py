"""CAPRI's trend projection as the model's alternative trajectory: the scenario folder capri_data/scenarios/captrd_<year>
(settings.toml, growth.csv, regional.csv; capri_mod/projection/scenario_io.py; capri_data/baselines/capri_greendeal_ref/1730/captrd_2030.json
until 31 October 2026) (`--trajectory captrd`; the default is CAPRI's 2030 reference, capri_data/scenarios/capri_ref_2030).
The folder's one writer, from blank.

Source: CAPTRD's results of the base-2017 run (results_1770.gdx, p_result(rall, cols, rows, t, "series"): the final
reconciled trend in projection years; captrd.gms l. 1325-1383), in the raw set nuvolaTeam/capri-mod-raw
(capri/results/baseline/results_1770/p_result.parquet). With --download its LEVL and YILD of CAPRI's regions (eight
characters) of the model's countries, for the activities the trajectories carry (captrd_import.trajectory_activities)
and the crops of CAPRI's land aggregates (codes/capri/cropC_to_landAgg.csv), are kept in
capri_data/sources/raw/capri/results/baseline/results_1770/captrd_series_levl_yild.parquet, so the builder reruns
without it: the series of 2030, 2040 and 2050 and, as the base year's (2017), the base mean BASM (the same in every
simulation year).

The base is BASM, not the series' 2017 (single-year data, P_Data): BASM is CAPRI's 2017 results, the model's 2017 data
(res_17<MS>: equal to 1e-6 in 94.5% of 14,529 levels and 90.5% of 14,038 yields; the rest CAPRI's aggregates CAPMOD
defines otherwise, BULF, HEIF, CACR, and DCOW's and GRAS's yields), and the series at 2030 is CAPRI's 2030 reference's
level where CAPMOD takes it from the trend (Austria's AT12 soft wheat 161.700 in both). So factor x the model's 2017 =
the trend's level, CAPRI's simulation-year rule (capmod/load_base_data_and_trends.gms l. 598-599: DATA(Y) = DATA(TRD) $
FROM_CAPTRD). (8 December 2026, the project lead: "they have to agree"; the first rebuild of that day took the series'
2017, of which 57% of the levels were within 5% of CAPRI's 2017 results.)

The factors are those of CAPRI's 2030 reference (tools/build/build_trajectory_capri_ref.py), one function for both
(capri_mod/projection/captrd_import.trajectory_factors): per CAPRI region and activity the series' target over base
where the base value is > 0, as it is; the model's composites (the dairy cows' milk, the heifers HEIF + HEIR, the
calves, sheep and goats); a target level the series does not list is 0; the land types from CAPRI's land aggregates,
ARAC and FRUN the sums of their crops (CAPRI's rule, envind/calc_lulucf_carbon.gms l. 65-68; captrd_import.
DATA_landUseAgg_LEVL); with --herd-days the model's animals (CAPRI's stall places, K180) by their herd, sum LEVL x
DAYS of their CAPRI activities, with CAPRI's days at the base and at the year's simulation start (build_animal_days.py;
K271; not yet the default, as build_trajectory_capri_ref.py). The model's activity and region keys are added by
build_trajectory_model_keys.add_model_keys.

Until 8 December 2026 the regional factors were kept only where the base value was at least 1 and the ratio within
projection.captrd_factor_bounds [0.2, 5], without the composites and the land types, the per-activity median of the
EU's regions elsewhere (KNOWN_ISSUES K270: 4,003 cells with a level at 2030 on that median, the land at 2017); and the
source was capri_sources/reference/captrd_results/1770/series.csv.gz (tools/build/build_captrd_results_reference.py, the
same p_result).

    python tools/build/build_captrd_trajectory.py [--download] [--year 2030] [--herd-days]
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
sys.path[:0] = [str(ROOT / "tools" / _d) for _d in ("lib", "build")]
from _sources_io import read_source, write_source  # noqa: E402  (capri_data/sources: Parquet)
from _model_regions import FALLBACK_UNITS, UNITS  # noqa: E402  (capri_data/codes/regional_units.csv)

REPO = "nuvolaTeam/capri-mod-raw"
RAW = "capri/results/baseline/results_1770/p_result.parquet"
KEEP = DATA_DIR / "sources" / "raw" / "capri" / "results" / "baseline" / "results_1770" / \
    "captrd_series_levl_yild.parquet"
#: the base year (CAPTRD's base mean BASM) and the simulation years (its series)
YEARS = ("2017", "2030", "2040", "2050")
#: the first two letters of the model's regional units (CAPRI's codes), as build_trajectory_capri_ref.py
SUPPLY_PREFIXES = frozenset(u[:2] for u in UNITS)


def _extract() -> pd.DataFrame:
    """p_result's series of LEVL and YILD (module docstring): capri_region, activity, item, year, value."""
    import pyarrow.dataset as ds
    from huggingface_hub import hf_hub_download
    from capri_mod.csvio import read_csv
    from capri_mod.projection.captrd_import import trajectory_activities
    land = set(read_csv(DATA_DIR / "codes" / "capri" / "cropC_to_landAgg.csv", keep_default_na=False).cols)
    acts = sorted(set(trajectory_activities()) | land)
    with tempfile.TemporaryDirectory() as td:
        p = Path(hf_hub_download(REPO, RAW, repo_type="dataset", local_dir=td))
        sel = ds.field("d3").isin(["LEVL", "YILD"]) & ds.field("d2").isin(acts)
        t = ds.dataset(p).to_table(filter=sel & (((ds.field("d5") == "series") & ds.field("d4").isin(list(YEARS[1:])))
                                                 | ((ds.field("d5") == "BASM") & (ds.field("d4") == YEARS[1])))
                                   ).to_pandas()
    t = t[(t.d1.str.len() == 8) & t.d1.str[:2].isin(SUPPLY_PREFIXES)]
    if t["special"].fillna("").ne("").any():
        raise SystemExit("p_result: special values among the levels and yields")
    # BASM, the same in every simulation year, kept once as the base year's
    base = t.d5 == "BASM"
    t = pd.DataFrame({"capri_region": t.d1.values, "activity": t.d2.values, "item": t.d3.values,
                      "position": t.d5.values, "year": t.d4.where(~base, YEARS[0]).astype(int).values,
                      "value": t.value.astype(float).values})
    return t.sort_values(["capri_region", "activity", "item", "year"], ignore_index=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--download", action="store_true", help="extract the series from the raw set (needs its token)")
    ap.add_argument("--year", type=int, default=2030)
    ap.add_argument("--herd-days", action="store_true",
                    help="the model's animals by their herd, CAPRI's LEVL x DAYS (KNOWN_ISSUES K271), as "
                         "build_trajectory_capri_ref.py --herd-days")
    a = ap.parse_args()
    if a.download:
        KEEP.parent.mkdir(parents=True, exist_ok=True)
        write_source(_extract(), KEEP, index=False)
        print(f"extracted -> {KEEP.relative_to(ROOT)}")
    if str(a.year) not in YEARS:
        raise SystemExit(f"--year {a.year}: the kept series hold {YEARS}")
    t = read_source(KEEP, keep_default_na=False)
    from capri_mod.projection.captrd_import import extract_trajectory_rows
    import build_trajectory_model_keys as K
    # CAPRI's animal days at the base year and at the year's simulation start (build_animal_days.py): the model's animals'
    # herd factors (KNOWN_ISSUES K271); a year without CAPRI's simulation start has none until the port of
    # create_sim_ini_gdx.gms gives them (INDEPENDENCE_PLAN step 1.4b)
    from build_animal_days import keep_path as days_path
    days = None
    if a.herd_days:
        if not days_path(a.year).exists():
            raise SystemExit(f"no animal days for {a.year} ({days_path(a.year).relative_to(ROOT)}): CAPRI's simulation start "
                             "of the year, or the port of create_sim_ini_gdx.gms")
        dt = read_source(days_path(a.year), keep_default_na=False)
        days = {(r_, a_, YEARS[0] if y_ == "BAS" else str(y_)): float(x_)
                for r_, a_, y_, x_ in zip(dt.region, dt.activity, dt.year, dt.value)}
    traj = extract_trajectory_rows(
        zip(t.capri_region, t.activity, t["item"], t.year.astype(str), t.value), int(YEARS[0]), a.year,
        vintage="CAPTRD results_1770 (base 2017), the project lead's CAPRI installation",
        region_filter=SUPPLY_PREFIXES, fallback_units=FALLBACK_UNITS, days=days)
    traj["_provenance"]["extracted_from"] = (f"{KEEP.relative_to(ROOT)} (results_1770.gdx p_result, series; the raw "
                                             f"set {RAW}; tools/build/build_captrd_trajectory.py)")
    added = K.add_model_keys(traj)
    from capri_mod.projection import scenario_io
    out = DATA_DIR / "scenarios" / f"captrd_{a.year}"
    scenario_io.write(out, traj)
    print(f"{out.relative_to(ROOT)}: {sum(len(r) for r in traj['regional']['herds'].values())} level, "
          f"{sum(len(r) for r in traj['regional']['yields'].values())} yield and "
          f"{sum(len(r) for r in traj['regional']['land'].values())} land factors (CAPRI's keys); {added}")


if __name__ == "__main__":
    main()
