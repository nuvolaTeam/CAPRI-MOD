"""CAPRI's 2030 market balance per EU member state (Data_CAL of data_market_1730defaulta), for the market with the EU
as CAPRI's two trade blocks (docs/dev/archive/MARKET_STRUCTURE_PLAN.md step 3).

CAPRI clears the EU market per trade block, A_EU_WEST and A_EU_EAST (gams/aggregation/defaultA.agg), with the member
states as behavioural regions inside. The market's EU-level data that have no member-state detail of their own (feed
share of use, biofuel share of use, residual feed output and its parents' use, crushing share of seed use, dairy
food and feed use) are split between the blocks with this table: per member state and CAPRI product, production
PROD, human consumption HCON, feed FEED, processing PROC, biofuel processing BIOF at CAPRI's 2030 calibration point.
Data with member-state detail (feed bulks, dairy blocks, biofuel feedstocks, GL demand, supply models) need no split.

At the base year (--year 2017; KNOWN_ISSUES K252, KB plans/year2040/K252C_BASE_YEAR_INPUTS_PLAN_2026-12-04.md) the same
items at "BAS": CAPRI's ex-post mode (%SIM% == %BAS%) takes the market's calibration point from DATA_CAL at "BAS"
(arm/load_cal.gms l. 170-245: DATA(RMAll, COL_STORE, ROWS, "CAL") = DATA_CAL(RMAll, COL_STORE, ROWS, "BAS"), COL_STORE
with Prod, Hcon, Feed, Proc, BioF: arm/define_col_store_set.gms l. 20), and its market file data_market_%BAS%%BAS% has
the content of data_market_%BAS%%SIM% (arm/calibrate_market_data.gms l. 1864-1872), so the base year's balance is the
"BAS" column of the same file.

Output: capri_data/baselines/capri_greendeal_ref/1730/market/eu_ms_balance_2030.csv  ms, block, product, commodity, prod_kt, hcon_kt, feed_kt,
        proc_kt, biof_kt   (commodity: the model's market commodity, empty where it has none)
        at the base year: capri_data/2017/market/eu_ms_balance_2017.csv (the base year's folder), the same columns

    python tools/build/build_eu_ms_balance.py [--year 2030 | 2017]
"""
from __future__ import annotations
import argparse, re, sys
from collections import defaultdict
from pathlib import Path

import pandas as pd

import functools as _ft
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from raw_set import ExportListing  # noqa: E402  (CAPRI's exports as listings of the raw set's files)
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
DATA = ExportListing("data_market_1730defaulta.csv")
OUT = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "market" / "eu_ms_balance_2030.csv"
#: the column of DATA_CAL per year: the calibration point "CAL" at the simulation year 2030 (the file's), the base
#: year's "BAS" (CAPRI's ex-post mode, arm/load_cal.gms l. 181)
COLUMN = {2030: "CAL", 2017: "BAS"}
ITEMS = ("PROD", "HCON", "FEED", "PROC", "BIOF")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, default=2030, help="2030 (CAPRI's calibration point) or 2017 (the base year)")
    a = ap.parse_args()
    if a.year not in COLUMN:
        raise SystemExit(f"--year {a.year}: this builder reads data_market_1730defaulta, which holds 2030 (CAL) and the "
                         f"base year 2017 (BAS); another simulation year needs its own market file (KB plans/year2040, Y2)")
    col = COLUMN[a.year]
    out = OUT if a.year == 2030 else DATA_DIR / str(a.year) / "market" / f"eu_ms_balance_{a.year}.csv"
    sys.path[:0] = [str(ROOT / "tools" / _d) for _d in ("lib", "build", "run", "check")]
    import build_bilateral_market as BM
    g2m = {g: m for m, gs in BM.MODEL.items() for g in gs}
    bm = _read_csv(DATA_DIR / "codes" / "eu_market_blocks.csv")
    blocks = bm.set_index("ms")["block"].to_dict()                      # CAPRI's member states of the two blocks
    pat = re.compile(r"^'([A-Z]{2}000000)'\.'(" + "|".join(ITEMS) + r")'\.'([A-Za-z]+)'\.'" + col + r"'\s+([-\d.Ee+]+)")
    v = defaultdict(lambda: defaultdict(float))
    for line in open(DATA, encoding="latin-1"):
        m = pat.match(line)
        if m and m.group(1) in blocks:
            v[(m.group(1), m.group(3))][m.group(2)] = float(m.group(4))
    rows = [dict(ms=ms, block=blocks[ms], product=p, commodity=g2m.get(p, ""),
                 **{f"{i.lower()}_kt": d.get(i, 0.0) for i in ITEMS}) for (ms, p), d in sorted(v.items())]
    df = pd.DataFrame(rows)
    out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out, index=False)
    t = df.groupby("block")[["prod_kt", "hcon_kt", "feed_kt", "proc_kt", "biof_kt"]].sum()
    print(f"wrote {out.relative_to(ROOT)} ({col}): {len(df)} rows, {df.ms.nunique()} member states")
    print(df[df["product"].isin(["WHEA", "MILK", "PORK"])].groupby(["product", "block"])[["prod_kt", "hcon_kt", "feed_kt"]].sum().round(0))


if __name__ == "__main__":
    main()
