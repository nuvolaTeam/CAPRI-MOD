"""CAPRI's residual feed products FENI and FPRI as markets (arm/market_model.gms MaprFeed_; the completion of CAPRI's feed bulks).

CAPRI trades two residual feeds (set RESIMP) bilaterally like any market product: FENI, energy-rich feed
(sugar-beet processing by-products, manioc, cassava, roots and tubers), in the energy bulk FENE, and FPRI, the
by-products of milling, in the protein bulk FPRO. Their only use is feed (DOMM = FEED). In the regions with supply
models their output is a fixed share of the processing of the parent products (MaprFeed_):

  v_prodQuant(r, RESIMP) = p_feedByProdShare(r, RESIMP) x sum_{XX in RESIMP_T_O} [HCon + Proc (+ BiofProc for SUGA)]
  RESIMP_T_O: FPRI <- WHEA, SWHE, DWHE, RYEM, BARL, OATS, MAIZ, OCER, PARI;  FENI <- SUGA

elsewhere a supply function (prodNQ_) with CAPRI's own-price supply elasticities.

The model's EU is one market region, so the share is the EU's: EU production of the 2030 reference over the
2030 human consumption (HCOM) and processing (PRCM) of the parents, with sugar's biofuel processing (BIOF) for FENI
(CAPRI's EU27 balance, capri_eu27_market_balance_2030_ref.json); each parent model commodity's weight is its part
of that sum, and the market moves the output with the parents' food and processing use (MarketModule).

Output (the year's market folder):
  feed_byproducts_<year>.csv   product, commodity, use (food|biofuel), base_kt, weight, prod0_kt

The year (--year, KNOWN_ISSUES K253): 2030 (the default) as above, to
capri_data/baselines/capri_greendeal_ref/1730/market/feed_byproducts_2030.csv (capri_data/2017/market/feed_byproducts.csv
until 5 December 2026); 2017, the base year: the EU's production of CAPRI's 2017 bilateral market
(bilateral_regions_2017.csv) over the parents' use in CAPRI's base data (sim_ini_21730's DATA at "BAS", the member
states' sum: build_feed_bulks.py --year 2017 keeps it, feed_use_bas.parquet), to capri_data/2017/market/.

The world prices of FENI, FPRI and nine other products, which this builder wrote into world_prices.csv in place until
29 October 2026, are written with every other row by tools/build/build_world_prices.py (the table's one writer).

    python tools/build/build_feed_byproducts.py [--year 2030 | 2017]
"""
from __future__ import annotations
import argparse
import json
import math
import sys
from pathlib import Path

import pandas as pd

import functools as _ft
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
#: CAPRI RESIMP_T_O (global/fromimpact/sets.gms) mapped to model commodities, with the balance items CAPRI sums
PARENTS = {"FPRI": {"SWHE": ("WHEA", "SWHE", "DWHE"), "BARL": ("BARL",), "MAIZ": ("MAIZ",),
                    "OCER": ("OCER",), "RYEM": ("RYEM",), "OATS": ("OATS",), "PARI": ("PARI",)},
           "FENI": {"SUGA": ("SUGA",)}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, default=2030, choices=(2017, 2030, 2040, 2050))
    year = ap.parse_args().year
    sys.path[:0] = [str(ROOT), str(ROOT / "tools" / "lib"), str(ROOT / "tools" / "build")]
    from capri_mod.data.inputs import year_dir
    out_dir = year_dir(DATA_DIR, year) / "market"
    if year == 2030:
        bal = json.load(open(DATA_DIR / "validation" / "capri_eu27_market_balance_2030_ref.json"))["products"]
    else:
        # the base year: the member states' sum in CAPRI's ex-post market solution; 2040 and 2050: the EU27yr19 rows of
        # the year's reference (build_feed_bulks.py eu_balance, its extract)
        from build_feed_bulks import eu_balance, read_values
        from _calibration import MARKET_DUMP
        from raw_set import ExportListing
        bal = eu_balance(year, read_values(year), ExportListing(f"{MARKET_DUMP[year]}.txt"))
    # the EU's production: the model's two EU market regions, EU_WEST and EU_EAST (tools/build/build_bilateral_market.py)
    breg = _read_csv(year_dir(DATA_DIR, year) / "market" / f"bilateral_regions_{year}.csv")
    rows = []
    for rp, par in PARENTS.items():
        p0 = math.fsum(breg.loc[(breg.commodity == rp) & (breg.region.isin(["EU_WEST", "EU_EAST"])), "prod_kt"])
        parts = []
        for c, caps in par.items():
            food = sum(float(bal.get(x, {}).get(k, 0.0)) for x in caps for k in ("HCOM", "PRCM"))
            parts.append((c, "food", food))
            if rp == "FENI":
                parts.append((c, "biofuel", sum(float(bal.get(x, {}).get("BIOF", 0.0)) for x in caps)))
        tot = sum(q for _, _, q in parts)
        for c, use, q in parts:
            if q > 0:
                rows.append(dict(product=rp, commodity=c, use=use, base_kt=q, weight=q / tot,
                                 prod0_kt=p0))
        print(f"{rp}: EU production {p0:.0f} kt = {p0 / tot:.4f} x {tot:.0f} kt of parent use")
    pd.DataFrame(rows).to_csv(out_dir / f"feed_byproducts_{year}.csv", index=False)


if __name__ == "__main__":
    main()
