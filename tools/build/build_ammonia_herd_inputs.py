"""Herd inputs of CAPRI's ammonia cost model, to CSV.

- heads by farm-size class (CAPRI dat/scen/ghgtech/AD_basedata p_Heads, from the scen export)
- manure N per animal (MANN), days per production cycle (DAYS) and activity level (LEVL,
  used to weight CAPRI's activities into the model's animal categories), per CAPRI region and
  animal activity, from CAPRI's 2030 reference results (gd_full) - ammo_tech.gms uses them
  (data(rs,maact,"mann"/"days","y")) to turn manure into storage volume.

Usage: python tools/build/build_ammonia_herd_inputs.py <scen.zip> <gd_full.zip>
       python tools/build/build_ammonia_herd_inputs.py --year 2017 [--raw DIR]

The year (--year, KNOWN_ISSUES K253): 2030 (the default) as above, capri_mann_days_2030.csv in
capri_data/baselines/capri_greendeal_ref/1730/abatement/ammonia/; 2017, the base year: the same items (LEVL, MANN, DAYS
at "Y") from CAPREG's 2017 results (res_17<CC>/DATA2 of the raw set; CAPRI's base data, what its ex-post run reads as
data(rs, maact, "mann"/"days", "y")), capri_mann_days_2017.csv in capri_data/2017/abatement/ammonia/ (p_Heads is not
rewritten: it has no year), read from the kept extract capri_data/sources/raw/capri/results/capreg/capreg_y_2017.parquet
(tools/lib/_year_io.capreg_y); DIR: a local copy of the raw set's capri/ folder, to re-extract it.
"""
import csv, gzip, io, sys, zipfile
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "capri_data" / "2017" / "abatement" / "ammonia"
ANIMALS = {b"DCOL", b"DCOH", b"DCOW", b"BULL", b"BULH", b"BULF", b"HEIL", b"HEIH", b"HEIF", b"HEIR", b"SCOW",
           b"CAMF", b"CAFF", b"CAMR", b"CAFR", b"PIGF", b"SOWS", b"HENS", b"POUF", b"SHGM", b"SHGF"}


def heads(scen_zip):
    z = zipfile.ZipFile(scen_zip)
    raw = z.read("scen/ghgtech/AD_basedata/p_Heads.csv.gz")
    rows = list(csv.reader(io.StringIO(gzip.decompress(raw).decode("utf-8"))))
    with open(OUT / "p_Heads.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["region", "ad_activity", "size_class", "value"])
        for r in rows[1:]:
            w.writerow(r)
    return len(rows) - 1


def mann_days(gd_zip, year=b"2030"):
    z = zipfile.ZipFile(gd_zip); n = 0
    with z.open("gd_full.txt") as f, open(OUT.parents[2] / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "ammonia" / "capri_mann_days_2030.csv", "w", newline="") as g:
        w = csv.writer(g); w.writerow(["region", "activity", "item", "value"])
        for raw in f:
            if b"'MANN'" not in raw and b"'DAYS'" not in raw and b"'LEVL'" not in raw:
                continue
            p = raw.split(b"'.'")
            if len(p) < 5 or p[2] not in ANIMALS or not p[4].startswith(year):
                continue
            reg = p[0].lstrip(b"'").decode(); val = raw.rsplit(None, 1)[-1].rstrip(b",")
            w.writerow([reg, p[2].decode(), p[3].decode(), float(val)]); n += 1
    return n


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
    if sys.argv[1:2] == ["--year"]:
        assert sys.argv[2] in ("2017", "2030"), sys.argv[2]
        if sys.argv[2] == "2017":
            raw = Path(sys.argv[4]) if sys.argv[3:4] == ["--raw"] else None
            print("MANN/DAYS rows (2017):", mann_days_2017(raw))
            sys.exit(0)
        sys.argv = sys.argv[:1] + sys.argv[3:]
    (OUT.parents[2] / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "ammonia").mkdir(parents=True, exist_ok=True)
    print("p_Heads rows:", heads(sys.argv[1]))
    print("MANN/DAYS rows:", mann_days(sys.argv[2]))
