"""Herd inputs of CAPRI's ammonia cost model, to CSV.

- heads by farm-size class (CAPRI dat/scen/ghgtech/AD_basedata p_Heads, from the scen export)
- manure N per animal (MANN), days per production cycle (DAYS) and activity level (LEVL,
  used to weight CAPRI's activities into the model's animal categories), per CAPRI region and
  animal activity, from CAPRI's 2030 reference results (gd_full) - ammo_tech.gms uses them
  (data(rs,maact,"mann"/"days","y")) to turn manure into storage volume.

Usage: python tools/build/build_ammonia_herd_inputs.py [--raw DIR]
       python tools/build/build_ammonia_herd_inputs.py --year 2017 [--raw DIR]
(DIR: a local copy of the raw set's capri/ folder; default: downloaded)

2030 from the raw set (tools/lib/raw_set.py): dat/scen/ghgtech/AD_basedata's p_Heads and the 2030 reference's dataOut
(results/capmod/res_2_1730greendeal_refdefaulta); until 9 December 2026 from the exports scen.zip (its
AD_basedata/p_Heads.csv.gz) and gd_full.zip (gd_full.txt, the dataOut's gdxdump, 15 significant digits).

The year (--year, KNOWN_ISSUES K253): 2030 (the default) as above, capri_mann_days_2030.csv in
capri_data/baselines/capri_greendeal_ref/1730/abatement/ammonia/; 2017, the base year: the same items (LEVL, MANN, DAYS
at "Y") from CAPREG's 2017 results (res_17<CC>/DATA2 of the raw set; CAPRI's base data, what its ex-post run reads as
data(rs, maact, "mann"/"days", "y")), capri_mann_days_2017.csv in capri_data/2017/abatement/ammonia/ (p_Heads is not
rewritten: it has no year), read from the kept extract capri_data/sources/raw/capri/results/capreg/capreg_y_2017.parquet
(tools/lib/_year_io.capreg_y); DIR: a local copy of the raw set's capri/ folder, to re-extract it.
"""
import csv, sys
from pathlib import Path
REPOSITORY = Path(__file__).resolve().parents[2]
if str(REPOSITORY) not in sys.path:
    sys.path.insert(0, str(REPOSITORY))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)

OUT = DATA_DIR / "2017" / "abatement" / "ammonia"
ANIMALS = {b"DCOL", b"DCOH", b"DCOW", b"BULL", b"BULH", b"BULF", b"HEIL", b"HEIH", b"HEIF", b"HEIR", b"SCOW",
           b"CAMF", b"CAFF", b"CAMR", b"CAFR", b"PIGF", b"SOWS", b"HENS", b"POUF", b"SHGM", b"SHGF"}


def heads(raw=None):
    """p_Heads.csv: CAPRI's heads by farm-size class (dat/scen/ghgtech/AD_basedata, p_Heads), in the file's order."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))
    from raw_set import symbol
    t = symbol("dat/scen/ghgtech/AD_basedata", "p_Heads", raw)
    with open(OUT / "p_Heads.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["region", "ad_activity", "size_class", "value"])
        for r in zip(t.d1, t.d2, t.d3, t.value.astype(float)):
            w.writerow(r)
    return len(t)


def mann_days(raw=None, year="2030"):
    """capri_mann_days_2030.csv: the 2030 reference's dataOut records of the animal activities ANIMALS (third
    dimension) where one of the second to fourth dimensions is MANN, DAYS or LEVL, at the year; region, activity,
    item (the fourth dimension), value, in the file's order (as the dump's lines were read until 9 December 2026)."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))
    from raw_set import dataout
    acts = sorted(a.decode() for a in ANIMALS)
    t = dataout(f"results/capmod/res_2_17{str(year)[-2:]}greendeal_refdefaulta",
                filters=[("d5", "=", str(year)), ("d3", "in", acts)], raw=raw)
    it = ("MANN", "DAYS", "LEVL")
    t = t[t.d2.isin(it) | t.d3.isin(it) | t.d4.isin(it)]
    folder = OUT.parents[2] / "baselines" / "capri_greendeal_ref" / f"17{str(year)[-2:]}" / "abatement" / "ammonia"
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / f"capri_mann_days_{year}.csv", "w", newline="") as g:
        w = csv.writer(g); w.writerow(["region", "activity", "item", "value"])
        for r in zip(t.d1, t.d3, t.d4, t.value.astype(float)):
            w.writerow(r)
    return len(t)


def mann_days_2017(raw=None):
    """capri_mann_days_2017.csv: LEVL, MANN and DAYS at "Y" of CAPREG's 2017 results (res_17<CC>/DATA2 of the raw set,
    CAPRI's base data; read from the kept extract capri_data/sources/raw/capri/results/capreg/capreg_y_2017.parquet,
    tools/lib/_year_io.capreg_y, re-extracted with `raw`), per CAPRI region and animal activity, in the 2030 file's
    layout and on its regions: CAPRI's regional units and member states (capri_data/codes: regional_units.csv,
    capri_member_state_codes.csv); CAPREG's NUTS1 rows (AT100000, ...) are not CAPMOD's regions, and CAPREG has no rows
    of the 2030 file's aggregates (EU, WBA, ...)."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))
    from _year_io import capreg_y
    acts = {a.decode() for a in ANIMALS}
    t = capreg_y(raw)
    t = t[t["activity"].isin(acts) & t["item"].isin(["LEVL", "MANN", "DAYS"])]
    rows = {(r.region, r.activity, r.item, float(r.value)) for r in t.itertuples(index=False)}
    out = OUT / "capri_mann_days_2017.csv"
    with open(out, "w", newline="") as g:
        w = csv.writer(g); w.writerow(["region", "activity", "item", "value"])
        for r in sorted(rows):
            w.writerow(r)
    return len(rows)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    year = "2030"
    if sys.argv[1:2] == ["--year"]:
        assert sys.argv[2] in ("2017", "2030", "2040", "2050"), sys.argv[2]
        year = sys.argv[2]
        if year == "2017":
            raw = Path(sys.argv[4]) if sys.argv[3:4] == ["--raw"] else None
            print("MANN/DAYS rows (2017):", mann_days_2017(raw))
            sys.exit(0)
        sys.argv = sys.argv[:1] + sys.argv[3:]
    raw = Path(sys.argv[2]) if sys.argv[1:2] == ["--raw"] else None
    if year == "2030":                          # CAPRI's AD base data, of no simulation year: written by the 2030 run
        print("p_Heads rows:", heads(raw))
    print("MANN/DAYS rows:", mann_days(raw, year))
