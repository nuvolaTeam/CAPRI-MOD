"""Livestock output by final product, and product values by market (sheep and goat milk included).

Writes, from CAPRI's 2017 regional results (res_17<MS>.txt):
  capri_data/2017/supply/livestock_output_by_product_coef.csv    ACT.PRODUCT, kt per 1000 head
      (the split of livestock_output_coef.csv: sheep and goats into meat SGMT and milk SGMI, dairy cows
      into milk COMI and cull-cow beef ...); the market bridge sends SGMI to raw milk, SGMT to meat
  capri_data/2017/supply/livestock_product_value_by_market_coef.csv   now with SHGP.MILK (sheep and goat
      milk value moves with the raw milk price)

    python tools/build/build_livestock_products.py [--dump-dir capri_sources/capreg]
"""
import argparse, sys
from pathlib import Path

import pandas as pd

import functools as _ft
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from paths import SOURCES  # noqa: E402  (CAPRI's material outside the repository)
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dump-dir", default=str(SOURCES / "capreg"))
    a = ap.parse_args()
    sys.path.insert(0, str(ROOT)); sys.path[:0] = [str(ROOT / "tools" / _d) for _d in ("lib", "build", "run", "check")]
    import build_livestock_output_coef as B
    D = DATA_DIR / "2017" / "supply"
    q = B.build_product_quantities(Path(a.dump_dir))
    tot = _read_csv(D / "livestock_output_coef.csv", index_col=0)
    for act in tot.columns:
        parts = [c for c in q.columns if c.startswith(act + ".")]
        if parts:
            d = (q[parts].sum(axis=1) - tot[act]).abs().max()
            print(f"  {act}: products {', '.join(p.split('.')[1] for p in parts)}; max |sum - total| {d:.2e}")
    q.to_csv(D / "livestock_output_by_product_coef.csv")
    new = B.build_product_values_by_market(Path(a.dump_dir))   # (from scratch; no comparison with the committed file)
    new.to_csv(D / "livestock_product_value_by_market_coef.csv")
    print("wrote livestock_output_by_product_coef.csv, livestock_product_value_by_market_coef.csv")
