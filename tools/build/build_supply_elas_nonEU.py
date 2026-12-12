"""Build the non-EU market regions' own-price supply elasticities from CAPRI's calibrated market model.

CAPRI's market model gives every non-EU region its own supply function (arm/market_model.gms, normalised quadratic
with the Hessian p_hessNQSupp calibrated to p_elasSupp(region, product, product', "CAL")). capri-mod's market used one
own-price elasticity per product for every non-EU region (CAPRI's EU median, else the Armington eps). This builder
takes CAPRI's own-price p_elasSupp per CAPRI region (the year's elasticity file, below) and aggregates it to the
model's trade regions with CAPRI's production of the year (below) as weights, through the same region and product maps as the
bilateral market (the market's grouping step, tools/lib/_market_regions.py: codes/model_market_regions.csv;
tools/build/build_bilateral_market.py MODEL). Products CAPRI's market produces by processing (dairy products, oils and cakes,
biofuels, DDGS) have no p_elasSupp and keep the market's previous value.

Since 29 October 2026 the market takes CAPRI's own market supply functions outside the EU, with their cross-price terms
(build_noneu_market_supply_nq.py; the setting that chose this table for them, market.noneu_supply_nq, was retired on
23 November 2026). The table remains the own-price anticipation of the supply-model products of the regions with
supply models outside the EU (Norway), before their measured market supply Hessian (MarketModule.supply_response).
Own-price terms only.

By year (KNOWN_ISSUES K255; the 2030 runs read the 2017 table until 4 December 2026): the p_elasSupp of the
elasticity file the year takes (tools/lib/_calibration.py: CAPRI's 2030 calibration elas_2_1730defaulta for both, the
base year by the project lead's choice (b) of 4 December 2026 in place of the "1717" copy of the installation's last
calibration; the extract sources/raw/capri/results/elas_2_1730defaulta/supply_elas_2030.parquet of
tools/build/build_capri_supply_elas_market.py), weighted with the year's CAPRI production: --year 2017 (the default)
CAPRI's 2017 market solution's (sources/raw/capri/results/market_base_1717/bilateral_dataout_2017.parquet), --year 2030
CAPRI's 2030 reference's (sources/raw/capri/results/markmarket_greendeal_1730et_base_1717/bilateral_dataout_2030.parquet),
item PROD.

Output: the year's market folder, supply_elas_region_<year>.csv (capri_data/2017/market/ for 2017,
capri_data/baselines/capri_greendeal_ref/1730/market/ for 2030)
    region, commodity, elasticity, capri_regions, prod_kt
(only region-commodity pairs with a CAPRI value and CAPRI production; the market keeps its previous value elsewhere)

    python tools/build/build_supply_elas_nonEU.py [--year 2017|2030]
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

import functools as _ft
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT))
sys.path[:0] = [str(ROOT / "tools" / _d) for _d in ("lib", "build", "run", "check")]
from _sources_io import read_source, source_records, write_source  # noqa: E402  (capri_data/sources: Parquet)

RAW = DATA_DIR / "sources" / "raw" / "capri" / "results"
from _calibration import ELAS_CALIBRATION  # noqa: E402  (the calibration whose terms a year takes)
#: the extract of each calibration's p_elasSupp (tools/build/build_capri_supply_elas_market.py)
ELAS_OF = {y: RAW / f"elas_2_17{str(y)[-2:]}defaulta" / f"supply_elas_{y}.parquet" for y in (2030, 2040, 2050)}
ELAS = {y: ELAS_OF[ELAS_CALIBRATION[y]] for y in (2017, 2030, 2040, 2050)}
from _calibration import MARKET_DUMP  # noqa: E402  (each year's market solution: the folder of its bilateral extract)
PROD = {y: RAW / name / f"bilateral_dataout_{y}.parquet" for y, name in MARKET_DUMP.items()}


def main():
    import argparse
    from capri_mod.data.inputs import year_dir
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, default=2017, choices=(2017, 2030, 2040, 2050))
    year = ap.parse_args().year
    OUT = year_dir(DATA_DIR, year) / "market" / f"supply_elas_region_{year}.csv"
    from recalibrate_trade_2017 import AGGREGATES
    from _market_regions import model_region  # the market's grouping step (tools/lib/_market_regions.py)
    from build_bilateral_market import MODEL as CAPRI_CODES          # model commodity -> CAPRI product(s)
    from build_feed_bulks import EU_MS
    from capri_mod.data.definitions import MARKET_COMMODITIES

    el = read_source(ELAS[year])
    own = el[el["prod"] == el["wrt"]][["region", "prod", "value"]]
    src = read_source(PROD[year], keep_default_na=False)
    prod = src[(src["item"] == "PROD") & (src["r2"] == "")][["r1", "product", "value"]]
    prod = prod.assign(value=pd.to_numeric(prod["value"], errors="coerce").fillna(0.0))
    pw = {(r, p): v for r, p, v in prod.itertuples(index=False)}

    eu = set(EU_MS) | {"EU27yr19"}
    def trade_region(r):
        if r in eu or r in AGGREGATES:
            return None
        return model_region(r)

    rows = []
    for c in MARKET_COMMODITIES:
        codes = CAPRI_CODES.get(c, (c,))
        if len(codes) != 1:
            continue
        k = codes[0]
        g = own[own["prod"] == k]
        acc = {}
        for r, _, e in g.itertuples(index=False):
            tr = trade_region(r)
            w = float(pw.get((r, k), 0.0))
            if tr is None or tr == "EU27" or w <= 0:
                continue
            a = acc.setdefault(tr, [0.0, 0.0, []])
            a[0] += w * float(e); a[1] += w; a[2].append(r)
        for tr, (num, den, regs) in sorted(acc.items()):
            rows.append({"region": tr, "commodity": c, "elasticity": num / den,
                         "capri_regions": " ".join(sorted(regs)), "prod_kt": den})
    out = pd.DataFrame(rows)
    out.to_csv(OUT, index=False)
    print(f"{OUT.relative_to(ROOT)}: {len(out)} region-commodity pairs, {out.region.nunique()} regions, "
          f"{out.commodity.nunique()} commodities; elasticity median {out.elasticity.median():.3f}, "
          f"range {out.elasticity.min():.3f} to {out.elasticity.max():.3f}")


if __name__ == "__main__":
    main()
