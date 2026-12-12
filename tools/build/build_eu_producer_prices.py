"""EU-wide crop producer prices (producer_prices.csv), the fallback where a region has no CAPRI price (October 2026).

Every region's crop price comes from CAPRI's regional or national MPRI (capreg_producer_prices.parquet, written by
tools/build/build_crop_economics_2017.py); the EU-wide file only fills a crop a member state does not grow. Its crop rows
were of unrecorded source and far from CAPRI's (other vegetables 30.8 EUR/t against a CAPRI median of about 500,
tomatoes 33.5, olives 49.5, tobacco 43.8, wine 95.5). They are rewritten as CAPRI's production-weighted EU price over
the model regions: sum(area x yield x price) / sum(area x yield), CAPRI's 2017 values. This builder is the table's one
writer (29 October 2026), built from scratch: the crop rows above; SHGM and SHGF, CAPREG's prices weighted by the herds
(tools/lib/_sheep_goat.py, as the retired build_shg_split.py); the rows no builder computes from
sources/raw/unsourced/producer_prices_no_builder.parquet (set-aside's 0). The ten livestock rows of unrecorded origin that file
held were removed on 29 October 2026 (KNOWN_ISSUES K72): no model code reads an animal's EU producer price (livestock
revenue is CAPRI's output value per head, livestock_output_value_coef.csv). Rows in the model's activity order. Grass keeps its own price basis (dry matter, build_crop_economics).
Other marketable and industrial crops, nurseries and flowers get no row (CAPRI carries them as values).

    python tools/build/build_eu_producer_prices.py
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
SUP = DATA_DIR / "2017" / "supply"
DEST = DATA_DIR / "2017" / "market" / "producer_prices.csv"
#: the rows no builder computes (set-aside's 0 by convention; the livestock rows of unrecorded origin, KNOWN_ISSUES K72)
NO_BUILDER = DATA_DIR / "sources" / "raw" / "unsourced" / "producer_prices_no_builder.parquet"
import sys as _sys  # noqa: E402
_sys.path[:0] = [str(ROOT / "tools" / "lib"), str(ROOT)]
import _sheep_goat as SG  # noqa: E402
from _model_regions import FALLBACK_UNITS  # noqa: E402
from _sources_io import read_source  # noqa: E402  (capri_data/sources: Parquet)
from capri_mod.data import definitions as D  # noqa: E402


def main() -> None:
    areas = _read_csv(SUP / "base_areas.csv", index_col=0)
    ylds = _read_csv(SUP / "yields.csv", index_col=0)
    herds = _read_csv(SUP / "animal_numbers.csv", index_col=0)
    prices = read_source(DATA_DIR / "sources" / "intermediate" / "capreg" / "capreg_producer_prices.parquet", index_col=0)
    # the EU-wide price over the units it was taken over before CAPRI's other 29 were listed (FALLBACK_UNITS, 4 November
    # 2026); over the EU's member states only, with a unit outside the EU at its own country's price, is the project
    # lead's decision of 31 October 2026 (docs/dev/SUPPLY_NONEU_DESIGN.md section 4), a separate change
    keep = [r for r in prices.index if r in FALLBACK_UNITS]
    prices, herds = prices.loc[keep], herds.loc[[r for r in herds.index if r in FALLBACK_UNITS]]
    rows = {}
    for c in areas.columns:
        # set-aside has no output; other marketable and industrial crops, nurseries and flowers are carried in CAPRI as
        # values, not tonnes (docs/dev/DATA_SCHEMA_DUCKDB.md, the units of OCRO, OIND, NURS, FLOW), so a per-tonne EU price is not defined for them
        if c in ("VSET", "FALL", "OCRO", "OIND", "NURS", "FLOW") or c not in ylds.columns or c not in prices.columns:
            continue
        q = (areas[c] * ylds[c]).reindex(prices.index).fillna(0.0)
        p = prices[c]
        ok = (q > 0) & p.notna() & (p > 0)
        if q[ok].sum() <= 0:
            continue
        rows[c] = float((q[ok] * p[ok]).sum() / q[ok].sum())
    n_crops = len(rows)
    # sheep and goats: CAPREG's regional prices weighted by the herds (tools/lib/_sheep_goat.py)
    rows.update(SG.eu_prices(herds, prices))
    # the rows no builder computes, declared with their note (set-aside's 0; the other livestock of K72)
    nb = read_source(NO_BUILDER, index_col=0)
    for a, v in nb["price"].items():
        if a in rows:
            raise ValueError(f"{NO_BUILDER.name}: {a} is computed here as well")
        rows[a] = float(v)
    order = [c for c in list(D.CROPS) + list(D.ANIMALS) if c in rows]
    order += [c for c in rows if c not in order]
    pd.DataFrame({"price": [rows[c] for c in order]}, index=order).to_csv(DEST)
    print(f"wrote {DEST.relative_to(ROOT)}: {n_crops} crop prices, SHGM and SHGF, {len(nb)} rows from "
          f"{NO_BUILDER.relative_to(ROOT)}")

if __name__ == "__main__":
    main()
