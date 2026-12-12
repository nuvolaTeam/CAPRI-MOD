"""CAPRI's processed market products of olives and paddy rice (2030 reference): olive oil per tonne of olives
and milled rice per tonne of paddy.

CAPRI's market model trades olive oil (OLIO), not olives, and milled rice (RICE), not paddy (bilateral ImportQ:
no OLIV or PARI flows). The olive price follows the olive oil price (arm/set_prices.gms). The model's OLIV and
PARI markets therefore carry olive oil and milled rice: the supply bridge converts the harvest with CAPRI's own
ratios of the 2030 reference.

  olive oil:  MAPR(OLIO) / GROF(OLIV) per member state (EU 0.20)
  rice:       MAPR(RICE) / GROF(PARI) of the EU (0.40) - CAPRI mills paddy in a few member states only
              (IT, PT, BG, ...) and the EU rice market is the EU total, so one EU ratio is used everywhere

Output: the year's market folder, processing_yields_<year>.csv  ms, raw, product, raw_kt, product_kt, yield
        (ms "_EU" = EU27 total)

    python tools/build/build_processing_yields.py [--year 2030 | 2017]

The year (--year, KNOWN_ISSUES K253): 2030 (the default) as above, written to the baseline's year folder
(capri_data/baselines/capri_greendeal_ref/1730/market/; capri_data/2017/market/ without the year in the name until
5 December 2026); 2017, the base year, from CAPRI's base-year data, sim_ini_21730's DATA at "BAS" (CAPRI's ex-post
mode sets "Y" and "TRD" to "BAS": capmod/load_base_data_and_trends.gms l. 653-656; CAPRI's ex-post market solution
market_base_1717 has the processing and the processed products, MAPR and PRCM, but not the raw crops' GROF), the rows
kept in capri_data/sources/raw/capri/results/sim_ini_21730/, written to capri_data/2017/market/.
"""
from __future__ import annotations

import sys
import re
from pathlib import Path

import pandas as pd

import functools as _ft
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from raw_set import ReferenceDir  # noqa: E402  (sim_ini_21730's listings from the raw set)
from raw_set import ExportListing  # noqa: E402  (CAPRI's exports as listings of the raw set's files)
from _sources_io import read_source, source_records, write_source  # noqa: E402  (capri_data/sources: Parquet)
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
_RES = DATA_DIR / "sources" / "raw" / "capri" / "results"
PAIRS = (("OLIV", "OLIO"), ("PARI", "RICE"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
from _model_regions import EU_MS2 as _EU_FROM_DATA  # noqa: E402  (capri_data/codes/eu_market_blocks.csv)
from _calibration import MARKET_DUMP  # noqa: E402  (CAPRI's market solution of a year)
EU27 = set(_EU_FROM_DATA)                                  # CAPRI's EU member states, from the data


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
    KEEP = _RES / MARKET_DUMP[year] / f"processing_yields_dataout_{year}.parquet"
    sys.path.insert(0, str(ROOT))
    from capri_mod.data.inputs import year_dir
    if year == 2017:                                    # the base year: sim_ini's BAS records
        KEEP = _RES / "sim_ini_21730" / "processing_yields_bas.parquet"
        _simini_bas(KEEP, r"^(GROF|MAPR)$", r"^(OLIV|OLIO|PARI|RICE)$")
    elif DUMP.exists():
        KEEP.parent.mkdir(parents=True, exist_ok=True)
        pat = re.compile(r"^'([A-Z]{2}000000)'\.''\.'(GROF|MAPR)'\.'(OLIV|OLIO|PARI|RICE)'\.'" + str(year)
                         + r"'\s+([-\d.Ee+]+)")
        rows = [m.groups() for m in map(pat.match, open(DUMP, errors="ignore")) if m]
        write_source(pd.DataFrame(rows, columns=["ms", "item", "product", "value"]), KEEP, index=False)
    src = read_source(KEEP)
    v = {(r["ms"], r["item"], r["product"]): float(r["value"]) for _, r in src.iterrows()}
    out = []
    for raw, prod in PAIRS:
        tr = tp = 0.0
        for ms in sorted({k[0] for k in v}):
            g, q = v.get((ms, "GROF", raw), 0.0), v.get((ms, "MAPR", prod), 0.0)
            if ms[:2] in EU27:
                tr += g; tp += q
            if raw == "OLIV" and g > 0 and q > 0:
                out.append(dict(ms=ms, raw=raw, product=prod, raw_kt=g, product_kt=q, **{"yield": q / g}))
        out.append(dict(ms="_EU", raw=raw, product=prod, raw_kt=tr, product_kt=tp, **{"yield": tp / tr if tr else 0.0}))
    df = pd.DataFrame(out)
    df.to_csv(year_dir(DATA_DIR, year) / "market" / f"processing_yields_{year}.csv", index=False)
    print(df.to_string(index=False, float_format=lambda x: f"{x:.3f}"))


if __name__ == "__main__":
    main()
