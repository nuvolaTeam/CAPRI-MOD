"""CAPRI's animal activities' production days at the base year and at the simulation year: the model's input for the
results' herd in stall places, CAPRI's HERD beside the activity levels (supply/animal_days_<year>.csv; the switch to
CAPRI's activity levels, step S3, KNOWN_ISSUES K271).

The model's animals are CAPRI's stall places, its herd HERD (K180; tools/build/build_capri_base.py), which CAPRI
defines from the activity level and the days an animal stands per activity (capreg.gms, after the requirements):

    DATA(RS,MAACT,"HERD","Y") = DATA(RS,MAACT,"LEVL","Y") * DATA(RS,MAACT,"DAYS","Y") / 365;

(CAPREG's 2017 results hold it to 1e-8 for every animal and region). So a model animal's herd moves with
sum over its CAPRI activities of LEVL x DAYS, not with LEVL alone where the days change (the bulls, heifers, calves,
fattening pigs, broilers and fattening sheep). CAPRI fixes the days at the simulation start (capmod/
create_sim_ini_gdx.gms, p_animProdDays): sim_ini_<BAS><SIM>'s DATA(RS, MAACT, "DAYS", "BAS") is CAPREG's (equal to
res_17<CC> in all 4,818 cells) and DATA(RS, MAACT, "DAYS", "Y") the simulation year's, the days of CAPRI's 2030
reference solution too (equal to 2.3e-7 in all 4,810 cells).

Source: the raw set nuvolaTeam/capri-mod-raw, capri/results/simini/sim_ini_21730/DATA.parquet; with --download its rows
DATA(region, MAACT, "DAYS", BAS | Y) of CAPRI's regions (eight characters) of the model's countries are kept in
capri_data/sources/raw/capri/results/simini/sim_ini_21730/animal_days.parquet (region, activity, year, value; year "BAS"
or the simulation year). Without --download the kept extract gives the model's input of a year (--year): the base
year's days (BAS, CAPREG's) in capri_data/2017/supply/animal_days_2017.csv, the simulation year's (Y) in the baseline's
folder, supply/animal_days_2030.csv (region, activity, days; CAPRI's regions and MAACT codes). The run reports
HERD = LEVL x DAYS / 365 from it (capri_mod/supply/herd.py), with the days fixed at the year's as CAPMOD's report
holds them (reports/sol_simy.gms l. 162-163: DATA(RU,MAACT,"DAYS",SIMY) = sum over A of p_animProdDays x
p_technFact, both set at the simulation start). A year without CAPRI's simulation start (2040, 2050) has its days from
the port of create_sim_ini_gdx.gms (INDEPENDENCE_PLAN step 1.4b), not here.

    python tools/build/build_animal_days.py --download [--sim 2030]
    python tools/build/build_animal_days.py --year 2030|2017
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
sys.path[:0] = [str(ROOT), str(ROOT / "tools" / "lib")]
from _sources_io import write_source  # noqa: E402  (capri_data/sources: Parquet)
from _model_regions import UNITS  # noqa: E402  (capri_data/codes/regional_units.csv)

REPO = "nuvolaTeam/capri-mod-raw"
SUPPLY_PREFIXES = frozenset(u[:2] for u in UNITS)


def keep_path(sim: int) -> Path:
    return (DATA_DIR / "sources" / "raw" / "capri" / "results" / "simini" / f"sim_ini_217{str(sim)[2:]}"
            / "animal_days.parquet")


def model_animal_members() -> dict:
    """The model's animals and their CAPRI activities (codes/model_activities.csv; OANI, an index, has no days)."""
    from capri_mod.csvio import read_csv
    m = read_csv(DATA_DIR / "codes" / "model_activities.csv", keep_default_na=False)
    m = m[m.iloc[:, 1] == "animal"]
    return {r[0]: tuple(str(r[2]).split(";")) for r in m.itertuples(index=False) if r[0] != "OANI"}


def _extract(sim: int) -> pd.DataFrame:
    import pyarrow.dataset as ds
    from huggingface_hub import hf_hub_download
    acts = sorted({a for ms in model_animal_members().values() for a in ms})
    raw = f"capri/results/simini/sim_ini_217{str(sim)[2:]}/DATA.parquet"
    with tempfile.TemporaryDirectory() as td:
        p = Path(hf_hub_download(REPO, raw, repo_type="dataset", local_dir=td))
        t = ds.dataset(p).to_table(filter=ds.field("d2").isin(acts) & (ds.field("d3") == "DAYS")
                                   & ds.field("d4").isin(["BAS", "Y"])).to_pandas()
    t = t[(t.d1.str.len() == 8) & t.d1.str[:2].isin(SUPPLY_PREFIXES)]
    if t["special"].fillna("").ne("").any():
        raise SystemExit("sim_ini DATA: special values among the days")
    t = pd.DataFrame({"region": t.d1.values, "activity": t.d2.values,
                      "year": t.d4.where(t.d4 == "BAS", str(sim)).values, "value": t.value.astype(float).values})
    return t.sort_values(["region", "activity", "year"], ignore_index=True)


def days_input(year: int, sim: int = 2030) -> pd.DataFrame:
    """The model's input of `year` (region, activity, days): the kept extract's base-year days (BAS) at the base year,
    the simulation year's (Y) at `sim`; the model's regional units only (capri_data/codes/regional_units.csv)."""
    from capri_mod.data.inputs import default_base_year
    by = int(default_base_year())
    if int(year) not in (by, int(sim)):
        raise SystemExit(f"--year {year}: CAPRI's days are kept for {by} (BAS) and {sim} (Y) only")
    k = pd.read_parquet(keep_path(sim))
    k = k[(k.year == ("BAS" if int(year) == by else str(sim))) & k.region.isin(UNITS)]
    if k.duplicated(["region", "activity"]).any():
        raise SystemExit("the kept days: a region and activity twice")
    return (pd.DataFrame({"region": k.region.values, "activity": k.activity.values, "days": k.value.astype(float).values})
            .sort_values(["region", "activity"], ignore_index=True))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--download", action="store_true", help="extract from the raw set (needs its token)")
    ap.add_argument("--sim", type=int, default=2030)
    ap.add_argument("--year", type=int, default=None, help="write the model's input of the year from the kept extract")
    a = ap.parse_args()
    if a.download:
        t = _extract(a.sim)
        out = keep_path(a.sim)
        out.parent.mkdir(parents=True, exist_ok=True)
        write_source(t, out, index=False)
        print(f"{len(t)} rows -> {out.relative_to(ROOT)}")
        return
    if a.year is None:
        raise SystemExit("--download (the extract from the raw set) or --year (the model's input of a year)")
    from _year_io import ypath
    from capri_mod.csvio import to_csv
    t = days_input(a.year, a.sim)
    out = ypath("supply/animal_days_{SIMY}.csv", a.year)
    out.parent.mkdir(parents=True, exist_ok=True)
    to_csv(t, out, index=False)
    print(f"{len(t)} rows -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
