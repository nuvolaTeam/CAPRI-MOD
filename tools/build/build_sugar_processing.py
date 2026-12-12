"""CAPRI's sugar processing per member state: white sugar from sugar beet (arm/data_cal.gms, set_prices.gms).

In CAPRI sugar beet is not a world market product; member states process it into white sugar SUGA with the
processing yield PRCY(SUGA) = MAPR(SUGA) / PRCM(SUGB) (arm/data_cal.gms 1336) and the beet price follows the
sugar price (arm/set_prices.gms: UVAG(SUGB) x v_prodPrice(SUGA) / PPRI(SUGA)). The rest of the beet harvest
(feed, losses, some trade: 4% of EU beet in the 2030 reference) is not processed.

The model converted every tonne of beet into 0.135 t of sugar and also sold the whole harvest on a world sugar
BEET market with an invented world total (1,900 Mt). CAPRI's 2030 reference has yields of 0.13 (HU) to 0.19 (DK),
EU 0.162, and 96% of the beet processed: EU sugar 16.6 Mt from 105.9 Mt of beet, 15.6% of the harvest by weight,
against the model's 13.5%.

From CAPRI's 2030 Green Deal reference (markmarket_greendeal_1730et_base_1717, year 2030), per member state:
GROF(SUGB) beet harvest, PRCM(SUGB) beet processed, MAPR(SUGA) sugar produced, PRCY(SUGA); the bridge uses
sugar_per_beet = MAPR(SUGA) / GROF(SUGB) = PRCY x processed share.

Output: the year's market folder, sugar_processing_<year>.csv  ms, beet_grof_kt, beet_prcm_kt, sugar_mapr_kt, prcy,
        sugar_per_beet

    python tools/build/build_sugar_processing.py [--year 2030 | 2017]

The year (--year, KNOWN_ISSUES K253): 2030 (the default) as above, written to the baseline's year folder
(capri_data/baselines/capri_greendeal_ref/1730/market/; capri_data/2017/market/ without the year in the name until
5 December 2026); 2017, the base year, from CAPRI's base-year data, sim_ini_21730's DATA at "BAS" (CAPRI's ex-post
mode sets "Y" and "TRD" to "BAS": capmod/load_base_data_and_trends.gms l. 653-656; CAPRI's ex-post market solution
market_base_1717 has the processing and the processed products, MAPR and PRCM, but not the raw crops' GROF), the rows
kept in capri_data/sources/raw/capri/results/sim_ini_21730/, written to capri_data/2017/market/.
"""
from __future__ import annotations
import re
from pathlib import Path

import pandas as pd

import functools as _ft
import sys  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from raw_set import ReferenceDir  # noqa: E402  (sim_ini_21730's listings from the raw set)
from raw_set import ExportListing  # noqa: E402  (CAPRI's exports as listings of the raw set's files)
from _sources_io import read_source, source_records, write_source  # noqa: E402  (capri_data/sources: Parquet)
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
from _calibration import MARKET_DUMP  # noqa: E402  (CAPRI's market solution of a year)
_RES = DATA_DIR / "sources" / "raw" / "capri" / "results"
KEYS = {("GROF", "SUGB"), ("PRCM", "SUGB"), ("MAPR", "SUGA"), ("PRCY", "SUGA")}


def _simini_bas(keep, items: str, products: str) -> None:
    """The member states' rows of sim_ini_21730's DATA at "BAS" (ms, item, product, value) of the items and products
    (regular expressions), written to the kept extract where the reference export is at hand."""
    sim = ReferenceDir() / "DATA.csv.gz"           # sim_ini_21730's DATA from the raw set (9 December 2026)
    if not sim.exists():
        return
    t = pd.read_csv(sim, keep_default_na=False, float_precision="round_trip",
                    dtype={"d0": str, "d1": str, "d2": str, "d3": str})
    t = t[t.d0.str.match(r"^[A-Z]{2}000000$") & t.d1.str.match(items) & t.d2.str.match(products) & (t.d3 == "BAS")]
    t = t[["d0", "d1", "d2", "value"]].rename(columns={"d0": "ms", "d1": "item", "d2": "product"})
    keep.parent.mkdir(parents=True, exist_ok=True)
    write_source(t.sort_values(["ms", "item", "product"], ignore_index=True), keep, index=False)


def main():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--year", type=int, default=2030, choices=sorted(MARKET_DUMP))
    year = ap.parse_args().year
    DUMP = ExportListing(f"{MARKET_DUMP[year]}.txt")
    SRC_KEEP = _RES / MARKET_DUMP[year] / f"sugar_processing_dataout_{year}.parquet"
    sys.path.insert(0, str(ROOT))
    from capri_mod.data.inputs import year_dir
    if year == 2017:                                    # the base year: sim_ini's BAS records
        SRC_KEEP = _RES / "sim_ini_21730" / "sugar_processing_bas.parquet"
        _simini_bas(SRC_KEEP, r"^(GROF|PRCM|MAPR|PRCY)$", r"^(SUGB|SUGA)$")
    elif DUMP.exists():
        SRC_KEEP.parent.mkdir(parents=True, exist_ok=True)
        pat = re.compile(r"^'([A-Z]{2}000000)'\.''\.'(GROF|PRCM|MAPR|PRCY)'\.'(SUGB|SUGA)'\.'" + str(year)
                         + r"'\s+([-\d.Ee+]+)")
        rows = [m.groups() for m in map(pat.match, open(DUMP, errors="ignore")) if m and (m.group(2), m.group(3)) in KEYS]
        write_source(pd.DataFrame(rows, columns=["ms", "item", "product", "value"]), SRC_KEEP, index=False)
    src = read_source(SRC_KEEP)
    v = {(r["ms"], r["item"], r["product"]): float(r["value"]) for _, r in src.iterrows()}
    out = []
    for ms in sorted({r for r, *_ in v}):
        g, p, s = v.get((ms, "GROF", "SUGB"), 0.0), v.get((ms, "PRCM", "SUGB"), 0.0), v.get((ms, "MAPR", "SUGA"), 0.0)
        if g > 0 and s > 0:
            out.append(dict(ms=ms, beet_grof_kt=g, beet_prcm_kt=p, sugar_mapr_kt=s,
                            prcy=v.get((ms, "PRCY", "SUGA"), s / p if p else 0.0), sugar_per_beet=s / g))
    df = pd.DataFrame(out)
    df.to_csv(year_dir(DATA_DIR, year) / "market" / f"sugar_processing_{year}.csv", index=False)
    print(df.to_string(index=False, float_format=lambda x: f"{x:.3f}"))
    print(f"total: beet {df.beet_grof_kt.sum():.0f} kt, sugar {df.sugar_mapr_kt.sum():.0f} kt, "
          f"sugar per beet {df.sugar_mapr_kt.sum() / df.beet_grof_kt.sum():.4f}")


if __name__ == "__main__":
    main()
