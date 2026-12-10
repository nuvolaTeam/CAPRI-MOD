"""
Comprehensive extraction of every model input available from capreg DATA2.

Motivation
----------
Most files in capri_data were labelled REAL_CAPRI with a vague source string
("CAPRI", "CAPRI SUA"), which meant they came through the Excel export path
rather than from a GDX read. That path is what produced the Cyrillic homoglyph
corruption, the ragged vintages and the dropped regional detail. This tool
re-derives those inputs from the DATA2 dumps instead, so their provenance is a
GDX read with an explicit year.

What DATA2 contains that the model needs
----------------------------------------
    MPRI              producer price, EUR/t, REGIONAL
    NITF PHOF POTF    N / P2O5 / K2O application, kg/ha, REGIONAL
    FERT SEED REPM    cost components, EUR/ha
    REPB ELEC EGAS
    EFUL ELUB INPO
    TOIN              total intermediate input, EUR/ha
    YILD LEVL COMI    yields and activity levels
    ENNE CRPR DRMN    feed requirements
    DRMX DAYS
    MANN MANP MANK    manure nutrients

Deliberate caution on costs
---------------------------
TOIN is the sum over ALL intermediate inputs, which is not the same concept as
the model's variable_costs. For DE11 soft wheat, TOIN is 743.3 EUR/ha against
the model's 374.5. Some of that gap is definitional rather than error, so this
tool extracts the components separately and reports them; it does not assume the
two concepts are interchangeable.

PLAP is also unsafe: in these dumps it carries the same value as PESTOTAL
(4706.3 for DE11 SWHE), which is a pesticide quantity index rather than EUR/ha.
It is excluded.

Until 29 October 2026 it also printed a comparison with the model's producer_prices.csv and nutrient_coefs.csv; that
made the extract read tables built from it (a cycle in the data pipeline, docs/dev/DATA_PIPELINE_DOIT.md) and was
removed: the extract reads CAPRI's dumps and the regional units only.

Usage
-----
    python tools/build/extract_all_from_data2.py [--raw DIR]      # DIR: a local copy of the raw set's capri/ folder

CAPREG's DATA2 at "Y" is read from the raw set (tools/lib/raw_set.capreg_data2: res_17<CC>/DATA2 of every
country); until 9 December 2026 from its gdxdump listings capri_export/DATA2_<CC>.txt, which round to the dump's 15
significant digits.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

import functools as _ft
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
PRICE_ITEM = "MPRI"
# EUR/ha cost components. PLAP is excluded: it duplicates PESTOTAL, a quantity
# index, not a cost.
COST_ITEMS = ["FERT", "SEED", "REPM", "REPB", "ELEC", "EGAS",
              "EFUL", "ELUB", "INPO", "IRRO", "CAOF"]
TOTAL_INPUT = "TOIN"

WANTED = ({PRICE_ITEM, TOTAL_INPUT} | set(COST_ITEMS))




def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path, help="a local copy of the raw set's capri/ folder (default: downloaded)")
    ap.add_argument("--data-dir", type=Path, default=Path("capri_data"))
    args = ap.parse_args()

    import sys as _sys0
    _sys0.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
    from raw_set import capreg_data2
    print(f"reading CAPREG's DATA2 of the raw set for {len(WANTED)} items...")
    df = capreg_data2(WANTED, args.raw)
    # the listings' records: CAPRI's region codes of 8 characters, its column and row codes
    df = df[df.region.str.fullmatch(r"[A-Z]{2}[A-Z0-9]{6}") & df.activity.str.fullmatch(r"[A-Z0-9_]+")
            & df.item.str.fullmatch(r"[A-Za-z0-9_]+")]
    df = df.drop_duplicates(["region", "activity", "item"], keep="last")

    # the model's regions are CAPRI's regional units (codes/regional_units.csv): each CAPRI row is its own region's
    # (until 27 October 2026 mapped to NUTS-2016 regions through shared/nuts_crosswalk.json, 21 regions unmatched)
    import sys as _sys
    _sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
    from _model_regions import is_unit
    df["model_region"] = df.region.where(df.region.map(is_unit))
    df = df.dropna(subset=["model_region"])
    # (grain maize keeps CAPRI's MAIZ, the model's code too since 4 December 2026; replaced by CORN before)

    out = args.data_dir / "sources" / "intermediate" / "capreg"
    out.mkdir(parents=True, exist_ok=True)
    summary = {}

    # ---- producer prices, EUR/t, regional --------------------------------
    pr = df[df.item == PRICE_ITEM].pivot_table(
        index="model_region", columns="activity", values="value", aggfunc="last")
    pr = pr.where(pr > 0)
    # CAPRI's regional producer prices as extracted (CAPRI's codes); the model's table capreg_producer_prices.parquet is
    # assembled from it by tools/build/build_crop_economics_2017.py (one writer per file, 29 October 2026)
    import sys as _sys_sio
    _sys_sio.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
    from _sources_io import write_source
    write_source(pr, out / "capreg_producer_prices_extract.parquet")
    summary["producer_prices"] = {
        "regions": int(pr.shape[0]), "activities": int(pr.shape[1]),
        "values": int(pr.notna().sum().sum())}
    print(f"\nproducer prices : {pr.shape[0]} regions x {pr.shape[1]} activities")

    # (CAPRI's NITF/PHOF/POTF per region were written to capreg_nutrient_coefs.csv until 29 October 2026; nothing read
    # them - build_nutrient_coefs_regional reads CAPRI's dumps directly - and the file was removed: KNOWN_ISSUES K103)

    # ---- cost components, EUR/ha: compared with TOIN for the summary only (written to capreg_cost_components.csv.xz
    # until 30 October 2026; nothing read it and the file was removed, the project lead's decision: KNOWN_ISSUES K103)
    co = df[df.item.isin(COST_ITEMS + [TOTAL_INPUT])]
    comp = co[co.item != TOTAL_INPUT].groupby(
        ["model_region", "activity"]).value.sum().rename("components")
    tot = co[co.item == TOTAL_INPUT].set_index(
        ["model_region", "activity"]).value.rename("toin")
    cmp_ = pd.concat([comp, tot], axis=1).dropna()
    ratio = (cmp_.components / cmp_.toin).median()
    summary["cost_components"] = {
        "records": int(len(co)),
        "components_over_toin_median": float(ratio)}
    print(f"cost components : {len(co):,} records; "
          f"sum of components is {ratio:.0%} of TOIN")

    (args.data_dir / "validation").mkdir(exist_ok=True)
    (args.data_dir / "validation" / "data2_extraction_summary.json").write_text(
        json.dumps(summary, indent=1))
    print(f"\nwritten to {out}")


if __name__ == "__main__":
    main()
