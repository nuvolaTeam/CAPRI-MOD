"""CAPRI's calibrated own-price supply elasticities per member state, p_ElasSupp(MS, x, x, 'CAL') of CAPRI's 2020
supply-model calibration runs (KNOWN_ISSUES K101): the elasticity-calibrated PMP's CAPRI_COUNTRY source
(docs/dev/PMP_ELASTICITY_WIRING.md), not the default PMP (CAPRI's 2030 terms).

    capri_data/2017/supply/capri_own_price_elasticities.csv   capri_country, <product>...

From CAPRI's results/arm/supply_elas_2_1720<MS>defaulta.gdx of the EU's member states (CAPRI's EU codes,
tools/lib/_model_regions.EU_MS2) on the raw set (tools/lib/raw_set.py; until 9 December 2026 their gdxdumps
supply_elas_2_1720<MS>defaulta.txt, DE, ES, FR, IT, PL as files, the others in supply_elas_2_1720REMAINI_NGdefaulta.zip):
the own-price records of p_ElasSupp('<MS>000000', x, x, 'CAL'). Rows: CAPRI's two-letter country codes, sorted; columns: the products in the order they first
appear in the files (sorted by name); empty where a member state has no supply elasticity of the product. Until 29
October 2026 the file had no builder (the same values).

    python tools/build/build_capri_own_price_elasticities.py [--raw DIR]   # DIR: a local copy of the raw set's capri/
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
import sys  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
OUT = DATA_DIR / "2017" / "supply" / "capri_own_price_elasticities.csv"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raw", type=Path, help="a local copy of the raw set's capri/ folder (default: downloaded)")
    a = ap.parse_args()
    from raw_set import country_sources, symbol
    from _model_regions import EU_MS2
    files = [s_ for s_ in country_sources("results/arm/supply_elas_2_1720<CC>defaulta") if s_[-10:-8] in EU_MS2]
    rows: dict = {}
    cols: list = []
    for f in files:
        ms = f[-10:-8]
        t = symbol(f, "p_ElasSupp", a.raw)
        t = t[(t.d1 == f"{ms}000000") & (t.d4 == "CAL") & (t.d2 == t.d3) & t.d2.str.fullmatch(r"[A-Z0-9]+")
              & t.value.notna()]
        for x, v in zip(t.d2, t.value):
            rows.setdefault(ms, {})[x] = float(v)
            if x not in cols:
                cols.append(x)
    df = pd.DataFrame.from_dict(rows, orient="index").reindex(columns=cols).sort_index()
    df.index.name = "capri_country"
    df.to_csv(OUT)
    print(f"{OUT.name}: {df.shape[0]} member states x {df.shape[1]} products from {len(files)} files")


if __name__ == "__main__":
    main()
