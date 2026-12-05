"""
Extract the nine remaining model inputs from the capreg DATA2 dumps.

Everything here is already in dumps held locally; no new GAMS run is required.

    LEVL                    activity levels -> base_areas, land_availability,
                            animal_numbers (capreg_activity_levels.parquet); land categories and herd sizes (counted
                            only: capreg_land.csv, capreg_herds.csv until 30 October 2026, read by nothing)
    PRME                    CAP premium per activity -> cap_payments (capreg_cap_premium.parquet)
    NITF PHOF POTF          fertiliser application (counted only)
    FEED FCER FGRA FMAI     feed use by item (counted only: capreg_feed_use.csv until 30 October 2026, read by
    FROO FOFA FPRO FCOM     nothing)
    FMIL FSGM FSTR FOTH

On cap payments
---------------
The live cap_payments.csv is region x instrument (BPS, ANC, AES, ORGANIC), so a
region's payment is applied uniformly across its activities. CAPRI's PRME is per
activity: at DE11 it is 360.79 EUR/ha for soft wheat, 108.24 for dairy cows and
8.20 for bulls. Since the premium enters net revenue directly, a uniform
application distorts the relative profitability of every activity within a
region -- which is exactly what the PMP calibration is trying to capture.

Usage
-----
    python tools/build/extract_remaining_nine.py --export-dir /path/to/capri_export
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import pandas as pd

RECORD = re.compile(
    r"^'([A-Z]{2}[A-Z0-9]{6})'\.'([A-Z0-9_]+)'\.'([A-Za-z0-9_]+)'\.'Y'\s+([-\d.Ee+]+)")

LEVEL = "LEVL"
PREMIUM = "PRME"
HERD = "HERD"
NUTRIENTS = {"NITF": "N", "PHOF": "P2O5", "POTF": "K2O"}
FEED_ITEMS = ["FEED", "FCER", "FGRA", "FMAI", "FROO", "FOFA",
              "FPRO", "FCOM", "FMIL", "FSGM", "FSTR", "FOTH"]

# Aggregate land categories, carried in DATA2 as pseudo-activities.
LAND_CATEGORIES = ["UAAR", "ARAB", "GRAE", "GRAI", "SETA", "FALL", "OLND"]

WANTED = ({LEVEL, PREMIUM, HERD} | set(NUTRIENTS) | set(FEED_ITEMS))


def parse(path: Path) -> pd.DataFrame:
    rows = []
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            m = RECORD.match(line)
            if m and m.group(3) in WANTED:
                rows.append((m.group(1), m.group(2), m.group(3), float(m.group(4))))
    return pd.DataFrame(rows, columns=["region", "activity", "item", "value"])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--export-dir", required=True, type=Path)
    ap.add_argument("--data-dir", type=Path, default=Path("capri_data"))
    args = ap.parse_args()

    files = sorted(args.export_dir.glob("DATA2_*.txt"))
    print(f"parsing {len(files)} files for {len(WANTED)} items...")
    df = pd.concat([parse(f) for f in files], ignore_index=True)
    df = df.drop_duplicates(["region", "activity", "item"], keep="last")

    # the model's regions are CAPRI's regional units (codes/regional_units.csv): each CAPRI code is its own region
    # (until 27 October 2026 mapped through shared/nuts_crosswalk.json, which left 21 regions unmatched)
    import sys as _sys
    _sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'lib'))
    from _model_regions import UNITS
    rev = {u: u for u in UNITS}
    df["model_region"] = df.region.map(rev)
    df = df.dropna(subset=["model_region"])
    # (grain maize keeps CAPRI's MAIZ, the model's code too since 4 December 2026; replaced by CORN before)

    out = args.data_dir / "sources" / "intermediate" / "capreg"
    out.mkdir(parents=True, exist_ok=True)
    summary = {}

    def wide(item, exclude_land=True):
        sub = df[df.item == item]
        if exclude_land:
            sub = sub[~sub.activity.isin(LAND_CATEGORIES)]
        return sub.pivot_table(index="model_region", columns="activity",
                               values="value", aggfunc="last")

    # 1. activity levels -> base areas and animal numbers
    levl = wide(LEVEL)
    import sys as _sys_sio
    _sys_sio.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
    from _sources_io import write_source
    write_source(levl, out / "capreg_activity_levels.parquet")
    summary["activity_levels"] = list(levl.shape)
    print(f"activity levels : {levl.shape[0]} regions x {levl.shape[1]} activities")

    # 2. land categories: counted for the summary only (written to capreg_land.csv until 30 October 2026; nothing read
    # it and the file was removed, the project lead's decision: KNOWN_ISSUES K103)
    land = df[(df.item == LEVEL) & (df.activity.isin(LAND_CATEGORIES))].pivot_table(
        index="model_region", columns="activity", values="value", aggfunc="last")
    summary["land"] = list(land.shape)
    print(f"land categories : {land.shape[0]} regions x {list(land.columns)}")

    # 3. CAP premiums per activity
    prme = wide(PREMIUM)
    write_source(prme, out / "capreg_cap_premium.parquet")
    summary["cap_premium"] = list(prme.shape)
    print(f"CAP premiums    : {prme.shape[0]} regions x {prme.shape[1]} activities")

    # 4. herd sizes: counted for the summary only (capreg_herds.csv until 30 October 2026, read by nothing, removed:
    # KNOWN_ISSUES K103)
    herd = wide(HERD)
    summary["herds"] = list(herd.shape)
    print(f"herd sizes      : {herd.shape[0]} regions x {herd.shape[1]} animals")

    # 5. fertiliser application: counted for the summary only (CAPRI's NITF/PHOF/POTF extract, capreg_nutrient_coefs.csv,
    # was removed 29 October 2026, unread: KNOWN_ISSUES K103)
    nu = df[df.item.isin(NUTRIENTS)].copy()
    summary["nutrients"] = int(len(nu))
    print(f"fertiliser      : {len(nu):,} records")

    # 6. manure nutrients: written to capreg_manure_nutrients.csv until 29 October 2026; nothing read them (the model's
    # manure N comes from the environmental module's CAPRI coefficients) and the file was removed (KNOWN_ISSUES K103)

    # 7. feed use: counted for the summary only (capreg_feed_use.csv until 30 October 2026, read by nothing, removed:
    # KNOWN_ISSUES K103)
    fe = df[df.item.isin(FEED_ITEMS)]
    summary["feed"] = int(len(fe))
    print(f"feed use        : {len(fe):,} records")

    (args.data_dir / "validation" / "remaining_nine_extraction.json").write_text(
        json.dumps(summary, indent=1))
    print(f"\nwritten to {out}")


if __name__ == "__main__":
    main()
