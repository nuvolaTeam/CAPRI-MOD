"""CAPRI's prices of a simulation year relative to 2017, in 2017 money: the deflator and each product's real ratio.

CAPRI's reference run of a simulation year is in current prices. Every non-agricultural input (fuel, electricity,
fertilisers, seed, plant protection, repairs, services) moves by one index, the same in every member state (2030/2017
= 1.28 in CAPRI's 2030 reference); agricultural outputs move by their own projected prices. The model works in 2017
money with 2017 input costs, so a product's price of the year in 2017 money is its CAPRI unit value ratio over that
input index:

    real ratio(ms, product) = [UVAG year / UVAG 2017](ms, product) / deflator(ms)
    deflator(ms)            = median over the inputs of UVAG year / UVAG 2017

(the member states with at least 3 such inputs; Turkey's national row is CAPRI's "TUR").

Oilcakes: CAPRI's 2017 results carry no oilcake UVAG; the year's market calibration data gives the same producer-price
concept at both points: PPRI at the base point "BAS" (2017) and at the year's calibration point "CAL", Data_CAL of
data_market_17<YY>defaulta (tools/lib/_calibration.data_market_file).

Until 12 December 2026 these ratios were part of tools/build/build_price_trajectory_2030.py (2030 only), which read
CAPREG's 2017 results from local gdxdump listings (res_17<MS>.txt) and the oilcakes from an extract of the 2030 market
data (capri_market_prices_1730.parquet). The raw set's CAPREG results give the same UVAG to the last digit (62,880
records compared); the extract's oilcake prices were rounded (within 2.7e-6 of the raw set's).

Sources:
  CAPREG's 2017 results, national UVAG: the raw set's results/capreg/res_17<CC> (DATA2 at "Y"; raw_set.capreg_data2)
  CAPRI's unit values of the year's reference: capri_data/validation/greendeal_<year>/capri_unit_values_ref_<year>.csv
      (tools/build/extract_capri_marginal_terms.py --year)
  the year's market data: the raw set's results/baseline/data_market_17<YY>defaulta, Data_CAL

Written: capri_data/baselines/capri_ref/17<YY>/trajectories/capri_price_ratios_<year>.csv
         ms, product, uvag_2017, uvag_<year>, deflator, real_ratio

    python tools/build/build_price_ratios.py --year 2040
"""
from __future__ import annotations

import argparse
import statistics
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))
from _calibration import data_market_file  # noqa: E402  (the year's market calibration data)
from paths import baseline_data  # noqa: E402  (baselines/capri_ref/<BAS><SIMY>)
from raw_set import capreg_data2, symbol  # noqa: E402  (CAPRI's material on the raw set)

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)

#: the simulation years with CAPRI reference unit values to take the ratios from
SIMULATION_YEARS = (2030, 2040, 2050)
#: the oilcakes, priced from the market data (no UVAG in CAPRI's 2017 results)
CAKES = ("SOYC", "RAPC", "SUNC")
#: the non-agricultural inputs whose median ratio is the deflator
INPUTS = ("EFUL", "ELEC", "EGAS", "ELUB", "NITF", "PHOF", "POTF", "SEED", "PLAP", "REPM", "REPB", "INPO", "IPHA")
#: the fewest inputs a member state needs for a deflator
MIN_INPUTS = 3


def is_national(region: str) -> bool:
    """A member state's national row: '<MS>000000', and Turkey's 'TUR'."""
    return region.endswith("000000") or region == "TUR"


def unit_values_2017(products) -> dict:
    """CAPREG's 2017 national UVAG of the products: {(region, product): EUR per unit}."""
    capreg = capreg_data2(products)
    capreg = capreg[(capreg["activity"] == "UVAG") & capreg["region"].map(is_national)]
    return {(row.region, row.item): float(row.value) for row in capreg.itertuples()}


def price_ratios(year: int) -> pd.DataFrame:
    """The year's price ratios (module docstring)."""
    unit_values_year = pd.read_csv(DATA_DIR / "validation" / f"greendeal_{year}" /
                                   f"capri_unit_values_ref_{year}.csv", float_precision="round_trip")
    uvag_2017 = unit_values_2017(set(unit_values_year["product"]))
    rows, deflator = [], {}
    national = unit_values_year[unit_values_year["region"].map(is_national)]
    for region, products in national.groupby("region"):
        input_ratios = [float(p.uvag) / uvag_2017[(region, p.product)] for p in products.itertuples()
                        if p.product in INPUTS and uvag_2017.get((region, p.product), 0) > 0 and p.uvag > 0]
        if len(input_ratios) < MIN_INPUTS:
            continue
        deflator[region] = statistics.median(input_ratios)
        for p in products.itertuples():
            base = uvag_2017.get((region, p.product), 0.0)
            if base > 0 and p.uvag > 0:
                rows.append((region[:2], p.product, base, float(p.uvag), deflator[region],
                             float(p.uvag) / base / deflator[region]))
    market = symbol(f"results/baseline/{data_market_file(year)}", "Data_CAL")
    cakes = market[(market["d2"] == "PPRI") & market["d3"].isin(CAKES) & market["d4"].isin(["BAS", "CAL"])]
    cakes = cakes.pivot_table(index=["d1", "d3"], columns="d4", values="value")
    for (region, product), prices in cakes.iterrows():
        if region in deflator and prices.get("BAS", 0) > 0 and prices.get("CAL", 0) > 0:
            rows.append((region[:2], product, float(prices["BAS"]), float(prices["CAL"]), deflator[region],
                         float(prices["CAL"]) / float(prices["BAS"]) / deflator[region]))
    return pd.DataFrame(rows, columns=["ms", "product", "uvag_2017", f"uvag_{year}", "deflator", "real_ratio"])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--year", type=int, default=2030, choices=SIMULATION_YEARS)
    year = parser.parse_args().year
    out = baseline_data(year) / "trajectories"
    out.mkdir(parents=True, exist_ok=True)
    ratios = price_ratios(year)
    path = out / f"capri_price_ratios_{year}.csv"
    ratios.to_csv(path, index=False)
    print(f"wrote {path}: {len(ratios)} rows, {ratios['ms'].nunique()} member states, deflator median "
          f"{ratios.groupby('ms')['deflator'].first().median():.4f}")


if __name__ == "__main__":
    main()
