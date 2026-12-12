"""CAPRI's literal data of CAPREG's bulk feed price estimation (feed/est_feed_prices.gms, the first step of
feed/fedtrm.gms in the base-year task): capri_data/2017/feed/est_feed_prices_params.csv, the data of
capri_mod/pipeline/capreg/equations/est_feed_prices.py.

Read from:
- CAPRI star 3.0's feed/est_feed_prices.gms (capri_sources/gams), l. 63-70: the sets selectedIngredients (the feeds
  whose prices are known, "Some feedingstuff which ex-post prices are known") and REQP (the requirements entering the
  estimation, ENNE and CRPR), and p_ingredientPrices(selectedIngredients), the known prices in DM per 100 kg (the
  module converts them to EUR per tonne, l. 82, as CAPRI does);
- CAPRI's dat/feed/fedcof.gms p_nutCont (the feeds' contents; capreg.gms l. 409 includes it), on the raw set
  (dat/feed/fedcof), for the selected ingredients and REQP: the contents m_estProtEnergyPriceInFeed reads (l. 96-97).

Output, long: symbol, key1, key2, value (key2 empty for p_ingredientPrices).

    python tools/build/build_est_feed_prices_params.py [--raw DIR] [--gams capri_sources/gams]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT / "tools" / "lib"))
from gams_text import parameter_records, read_text  # noqa: E402  (GAMS's parameter layout)
from paths import SOURCES  # noqa: E402  (CAPRI's code outside the repository)
from raw_set import symbol  # noqa: E402  (CAPRI's data on the raw set)

OUT = DATA_DIR / "2017" / "feed" / "est_feed_prices_params.csv"
CODE_FILE = Path("feed") / "est_feed_prices.gms"


def set_elements(text: str, name: str) -> list[str]:
    """The elements of a one-dimensional set written as `SET name(...) "text" / a, b, c /;`."""
    match = re.search(rf"\bSET\s+{name}\b[^/]*/([^/]*)/", text, flags=re.IGNORECASE)
    if match is None:
        raise SystemExit(f"set {name} not found in {CODE_FILE}")
    return [element.strip() for element in match.group(1).split(",") if element.strip()]


def build(gams_dir: Path, raw: Path | None) -> pd.DataFrame:
    text = read_text(gams_dir / CODE_FILE)
    ingredients = set_elements(text, "selectedIngredients")
    requirements = set_elements(text, "REQP")
    prices = {key: float(value) for key, value in parameter_records(text, "p_ingredientPrices", 1, where=str(CODE_FILE))}
    if sorted(prices) != sorted(ingredients):
        raise SystemExit(f"p_ingredientPrices {sorted(prices)} does not cover selectedIngredients {ingredients}")
    contents = symbol("dat/feed/fedcof", "p_nutCont", raw=raw)
    rows = [("p_ingredientPrices", ingredient, "", prices[ingredient]) for ingredient in ingredients]
    for ingredient in ingredients:
        for requirement in requirements:
            found = contents[(contents.d1 == ingredient) & (contents.d2 == requirement)]
            if len(found) != 1:
                raise SystemExit(f"p_nutCont({ingredient}, {requirement}): {len(found)} records on the raw set")
            rows.append(("p_nutCont", ingredient, requirement, float(found.value.iloc[0])))
    return pd.DataFrame(rows, columns=["symbol", "key1", "key2", "value"])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--gams", type=Path, default=SOURCES / "gams", help="CAPRI's gams/ folder")
    parser.add_argument("--raw", type=Path, default=None, help="a local copy of the raw set's capri/ folder")
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    table = build(args.gams, args.raw)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    table.to_csv(args.out, index=False, lineterminator="\n")
    print(f"{len(table)} rows -> {args.out.relative_to(ROOT) if args.out.is_relative_to(ROOT) else args.out}")


if __name__ == "__main__":
    main()
