"""CAPRI's 2030 market of its Green Deal step and of its reference, for the market-only check
(tools/check/check_market_gd.py): the market regions' balances and prices, and the member states' production and feed
bulks the market takes from the supply models.

The same two capmod result files as tools/build/extract_capri_gd_pair.py (docs/EXTERNAL_SOURCES.md):
res_2_1730greendeal_refdefaulta.gdx (the reference) and
res_2_1730greendeal_lnds8_org18_pest20_mine13crp_surp30_diet00_oth00defaultA.gdx (the project lead's Green Deal run).

Kept, year 2030, dataOut(region, "", item, product), under the model's commodity codes (build_bilateral_market.MODEL:
SWHE <- WHEA, PARI <- RICE, OLIV <- OLIO, the rest by name (MAIZ, POUM, SUGA, BUTT, SMIP, WHEP, TWIN the model's CORN,
POUL, SUGR, BUTR, SKIM, WHEY, WINE until 4 December 2026); raw milk MILK):
  - the model's 45 market regions (bilateral_regions_2030.csv; CAPRI's A_EU_WEST and A_EU_EAST under the model's
    EU_WEST and EU_EAST): PROD, PMRK, HCON, FEDM, IMPT, EXPT, DOMM, PRCM, INDM, BIOF, LOSM, SEDM;
  - the member states and other countries with supply models (codes ending in 000000): PROD (raw milk delivered under
    MILK) and FEDM of the feed bulks FCER, FPRO, FENE, FOTH, FMIL;
  - raw milk's producer price PPRI (market regions and countries): CAPRI's PMRK of MILK is a constant of its market
    data (unchanged in the scenario; raw milk is not traded), its milk price is PPRI.

Output: capri_data/validation/greendeal_2030/capri_gd_market_2030.csv (region, item, commodity, ref, scen)

    python tools/build/extract_capri_gd_market.py [--raw DIR]   # DIR: a local copy of the raw set's capri/ folder (default: downloaded)
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT / "tools" / "lib"))
sys.path.insert(0, str(ROOT / "tools" / "build"))
from build_bilateral_market import MODEL  # noqa: E402

REF = "results/capmod/res_2_1730greendeal_refdefaulta"           # the raw set's folders (tools/lib/raw_set.py)
SCEN = "results/capmod/res_2_1730greendeal_lnds8_org18_pest20_mine13crp_surp30_diet00_oth00defaultA"
OUT = DATA_DIR / "validation" / "greendeal_2030" / "capri_gd_market_2030.csv"
REGIONS = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "market" / "bilateral_regions_2030.csv"
EU_BLOCKS = {"A_EU_WEST": "EU_WEST", "A_EU_EAST": "EU_EAST"}
MARKET_ITEMS = ("PROD", "PMRK", "HCON", "FEDM", "IMPT", "EXPT", "DOMM", "PRCM", "INDM", "BIOF", "LOSM", "SEDM")
BULKS = ("FCER", "FPRO", "FENE", "FOTH", "FMIL")


def read_raw(source, regions, to_model, raw=None):
    """dataOut's 2030 records of the CAPRI result file `source` on the raw set (tools/lib/raw_set.dataout; until 9
    December 2026 read from its GDX in capri_sources/exports) that the comparison uses."""
    from raw_set import dataout
    t = dataout(source, filters=[("d5", "=", "2030"), ("d2", "=", "")], raw=raw)
    out = {}
    for k0, k2, k3, val in zip(t.d1, t.d3, t.d4, t.value.astype(float)):
        ms = k0.endswith("000000") and len(k0) == 8
        if ms and k2 == "FEDM" and k3 in BULKS:
            out[(k0, "FEDM", k3)] = val
        if ms and k2 == "PROD" and k3 in to_model:
            out[(k0, "PROD", to_model[k3])] = val
        r = EU_BLOCKS.get(k0, k0)
        if k3 == "MILK" and k2 == "PPRI" and (k0 in EU_BLOCKS or r in regions or ms):
            out[(r, "PPRI", "MILK")] = val
        if (k0 in EU_BLOCKS or (r in regions and r not in EU_BLOCKS.values())) and k2 in MARKET_ITEMS \
                and k3 in to_model:
            out[(r, k2, to_model[k3])] = val
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path, help="a local copy of the raw set's capri/ folder (default: downloaded)")
    a = ap.parse_args()
    regions = set(pd.read_csv(REGIONS, float_precision="round_trip")["region"])
    to_model = {capri[0]: m for m, capri in MODEL.items() if len(capri) == 1}
    to_model["MILK"] = "MILK"
    ref = read_raw(REF, regions, to_model, a.raw)
    scen = read_raw(SCEN, regions, to_model, a.raw)
    keys = sorted(set(ref) | set(scen))
    df = pd.DataFrame([(r, it, c, ref.get((r, it, c)), scen.get((r, it, c))) for (r, it, c) in keys],
                      columns=["region", "item", "commodity", "ref", "scen"])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    print(f"wrote {OUT.relative_to(ROOT)}: {len(df)} rows; items {df['item'].value_counts().to_dict()}")


if __name__ == "__main__":
    main()
