"""CAPRI's 2030 total feed use of each purchased feed bulk per member state, the denominator of the share of the bulk
that the market's ingredients cover in CAPRI's update of the bulk prices (arm/set_prices.gms l. 382-421, the Laspeyres
version; capri_mod/market/equations/set_prices.py; register DEP-14).

    DATA(MS, "GROF", FEED_TRD, "TRD") = SUM(FEED_TO_O(FEED, ROWS), DATA(MS, "FEDM", ROWS, "TRD"))
        (capmod/load_base_data_and_trends.gms l. 688): every row of the bulk, the market's products and the others
        (MOLA in FENE, OOIL in FOTH: "rows like OOIL are not in set MARR", set_prices.gms l. 374)

The value is CAPRI's simulation data at the trend point (sim_ini_21730's DATA, "TRD"), for the member states with a
row of the five bulks (sets.gms OM_OBJE l. 5135-5136) in feed_bulks_eu.csv or feed_bulks_noneu.csv (the EU's and
Norway's). The bulk's market products' feed (FOOD of set_prices.gms l. 375-376) is feed_bulks_*.csv's feed_kt summed.

Sources: capri_sources/reference/simini/simini_21730/DATA.csv.gz; capri_data/2017/market/feed_bulks_eu.csv,
feed_bulks_noneu.csv.

Output: feed_bulks_grof_<year>.csv in the year's market folder
    ms, bulk, grof_kt

    python tools/build/build_feed_bulk_grof.py [--year 2030 | 2017] [--check]

The year (--year, KNOWN_ISSUES K253): 2030 (the default) as above, to the baseline's year folder
(capri_data/baselines/capri_greendeal_ref/1730/market/feed_bulks_grof_2030.csv; capri_data/2017/market/feed_bulks_grof.csv
until 5 December 2026); 2017, the base year: CAPRI's ex-post mode takes the trend point at the base data
(capmod/load_base_data_and_trends.gms: DATA "TRD" = DATA "BAS" when %SIM% = %BAS%; KB
plans/year2040/K252C_BASE_YEAR_INPUTS_PLAN_2026-12-04.md section 1), so sim_ini_21730's DATA at "BAS", for the member
states' bulks of feed_bulks_eu_2017.csv and feed_bulks_noneu_2017.csv.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import io
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT / "tools" / "lib"))
from paths import REFERENCE, need  # noqa: E402  (CAPRI's material outside the repository)

SIMINI = REFERENCE / "simini" / "simini_21730" / "DATA.csv.gz"
BULKS = ("FCER", "FPRO", "FENE", "FMIL", "FOTH")
#: the column of sim_ini_21730's DATA that is the year's trend point (the base year's: its data, ex-post mode)
POINT = {2030: "TRD", 2017: "BAS"}


def main(check: bool = False, year: int = 2030):
    sys.path.insert(0, str(ROOT))
    from capri_mod.data.inputs import year_dir
    M = year_dir(DATA_DIR, year) / "market"
    OUT = M / f"feed_bulks_grof_{year}.csv"
    pairs = set()
    for f in (f"feed_bulks_eu_{year}.csv", f"feed_bulks_noneu_{year}.csv"):
        t = pd.read_csv(M / f, keep_default_na=False, float_precision="round_trip")
        pairs |= {(r.ms, r.bulk) for r in t.itertuples() if r.bulk in BULKS}
    grof = {}
    with gzip.open(need(SIMINI, "CAPRI's simulation data"), "rt", newline="") as fh:
        for r in csv.DictReader(fh):
            if r["d1"] == "GROF" and r["d3"] == POINT[year] and (r["d0"], r["d2"]) in pairs:
                grof[(r["d0"], r["d2"])] = float(r["value"])
    missing = sorted(pairs - set(grof))
    if missing:
        raise ValueError(f"no GROF at {POINT[year]} in sim_ini_21730 for {missing[:10]} ({len(missing)})")
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["ms", "bulk", "grof_kt"])
    for (ms, b) in sorted(grof):
        w.writerow([ms, b, repr(grof[(ms, b)])])
    text = buf.getvalue()
    print(f"feed_bulks_grof_{year}: {len(grof)} member-state bulks")
    if check:
        if OUT.read_text() != text:
            raise SystemExit(f"{OUT.relative_to(ROOT)} differs from sim_ini_21730")
        print("unchanged:", OUT.relative_to(ROOT))
        return
    OUT.write_text(text)
    print("wrote", OUT.relative_to(ROOT))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--year", type=int, default=2030, choices=sorted(POINT))
    a = ap.parse_args()
    main(a.check, a.year)
