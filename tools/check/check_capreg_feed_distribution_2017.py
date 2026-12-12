"""Check of the port of CAPREG's base-year feed distribution (capri_mod/pipeline/capreg/base_year_feed.py) against
CAPREG's own 2017 results.

For each member state with a res_17<CC> file on the raw set, the distribution runs on CAPREG's base-year state
(BaseYearFeedInputs: res_17's DATA2 at "Y"; the technology factors and housing days of the time series task,
results/capreg/Capreg_tseries/<CC>_17, and its means over the years around the base year of the straw's feed use
and fodder maize's industrial use) and its feed input
coefficients per head are compared with res_17's:
- the regional units' (the distribution's lowest level) directly;
- the NUTS 1 regions' and the member state's as the level-weighted mean of their regional units' results, since CAPREG
  aggregates them again after its manure and fertiliser steps (capreg/aggreg_data.gms, capreg.gms l. 2126; to be
  ported with those steps), and res_17 holds that aggregation.
The calibrated requirements per head (ENNE, CRPR, DRMX, DRMN, LISI, FICO) of the regional units are compared too.

Results: within 1% (the project lead's tolerance); "below 0.001 kg" where the gap is below 0.001 kg per head (CAPRI's
CONOPT leaves such coefficients at their bound 0, IPOPT's interior solution slightly above it); the rest outside.

    python tools/check/check_capreg_feed_distribution_2017.py [--countries DK,AT] [--out-dir DIR] [--raw DIR]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(ROOT / "tools" / "lib")]
from raw_set import country_sources, symbol  # noqa: E402  (CAPRI's data on the raw set)

from capri_mod.data.definitions import capri_set  # noqa: E402
from capri_mod.pipeline.capreg.base_year_feed import BaseYearFeedInputs, base_year_feed  # noqa: E402
from capri_mod.projection.equations import load_base_data_and_trends as ly  # noqa: E402

TOLERANCE = 0.01
#: kg per head: a gap below it counts as the solvers' difference at a bound (module docstring)
TINY = 1e-3
#: CAPREG's years around the base year (capreg.gms l. 197-200: AYEARS, BAS - 1 to BAS + 1)
BASE_YEARS = ("2016", "2017", "2018")
REQUIREMENT_ITEMS = ("ENNE", "CRPR", "DRMX", "DRMN", "LISI", "FICO")


def time_series_folder(country_code: str) -> str:
    """CAPREG's time series folder of the country on the raw set (Turkey's is TUR_17)."""
    return f"results/capreg/Capreg_tseries/{'TUR' if country_code == 'TU' else country_code}_17"


def keyed(table: pd.DataFrame) -> dict:
    """A symbol's table as {(d1, ..., dn): value}."""
    keys = [column for column in table.columns if column.startswith("d")]
    return {tuple(row[:-1]): float(row[-1]) for row in table[keys + ["value"]].itertuples(index=False, name=None)}


def capreg_inputs(country_code: str, year_sets: ly.YearSets, raw: Path | None) -> tuple[BaseYearFeedInputs, dict]:
    """The distribution's inputs of the country from CAPRI's files, and CAPREG's DATA at "Y" (res_17) for the check."""
    table = symbol(f"results/capreg/res_17{country_code}", "DATA2", raw, columns=["d1", "d2", "d3", "d4", "value"])
    table = table[(table.d4 == "Y") & table.value.notna()]
    capreg = {(region, column, row): float(value) for region, column, row, value
              in zip(table.d1, table.d2, table.d3, table.value)}
    member_state = next(ms for ms in year_sets.MS if ms[:2] == country_code[:2])
    nuts1 = frozenset(region for region in capri_set("SRNUTS1")
                      if region == member_state or (member_state, region) in year_sets.MAP_RR)
    nuts2 = frozenset(region for region in year_sets.RU
                      if region == member_state or (member_state, region) in year_sets.MAP_RR)
    regions = {member_state} | nuts1 | nuts2
    series = symbol(time_series_folder(country_code), "DATA", raw)
    wanted = series.d4.isin(BASE_YEARS) & (((series.d2 == "FEDM") & (series.d3 == "STRA"))
                                           | ((series.d2 == "INDM") & (series.d3 == "MAIF")))
    time_series_mean = {key: float(values.sum()) / len(BASE_YEARS)
                        for key, values in series[wanted].groupby(["d1", "d2", "d3"]).value}
    inputs = BaseYearFeedInputs(
        MS=member_state, NUTS1=nuts1, NUTS2=nuts2, MAP_RR=frozenset(year_sets.MAP_RR),
        DATA={key: value for key, value in capreg.items() if key[0] in regions},
        p_technFact=keyed(symbol(time_series_folder(country_code), "p_technFact", raw)),
        p_rcEmissions=keyed(symbol(time_series_folder(country_code), "p_rcEmissions", raw)),
        time_series_mean=time_series_mean)
    return inputs, capreg


def regional_units_of(aggregate: str, map_rr: frozenset, units: set) -> list[str]:
    """The regional units under an aggregate in CAPRI's region map, through its NUTS 1 regions."""
    found, pending = set(), [aggregate]
    while pending:
        region = pending.pop()
        for parent, member in map_rr:
            if parent == region and member != region:
                if member in units:
                    found.add(member)
                else:
                    pending.append(member)
    return sorted(found)


def compare(state, capreg: dict) -> pd.DataFrame:
    feeds, animals = set(capri_set("FEED")), tuple(capri_set("MAACT"))
    units = set(state.RU)
    regions = sorted({state.MS} | {member for parent, member in state.MAP_RR if parent == state.MS})
    rows = []
    for region in regions:
        is_unit = region in units
        members = [region] if is_unit else regional_units_of(region, state.MAP_RR, units)
        for animal in animals:
            if not capreg.get((region, animal, "LEVL"), 0.0):
                continue
            level = sum(capreg.get((member, animal, "LEVL"), 0.0) for member in members)
            for feed in feeds:
                capreg_value = capreg.get((region, animal, feed), 0.0)
                port_value = (sum(state.DATA.get((member, animal, feed), 0.0) * capreg.get((member, animal, "LEVL"), 0.0)
                                  for member in members) / level) if level else 0.0
                if capreg_value or port_value:
                    rows.append(("feed", region, "regional unit" if is_unit else "aggregate", animal, feed,
                                 port_value, capreg_value))
            if is_unit:
                for item in REQUIREMENT_ITEMS:
                    port_value = sum(state.p_animReq.get((region, animal, technology, item), 0.0)
                                     * state.v_actLevl_L.get((region, animal, technology), 0.0)
                                     for technology in state.A) / capreg[(region, animal, "LEVL")]
                    capreg_value = capreg.get((region, animal, item), 0.0)
                    if capreg_value or port_value:
                        rows.append(("requirement", region, "regional unit", animal, item, port_value, capreg_value))
    table = pd.DataFrame(rows, columns=["what", "region", "level", "animal", "item", "port", "capreg"])
    table["rel_gap"] = (table.port - table.capreg) / table.capreg.abs().clip(lower=1e-9)
    table["result"] = ["within 1%" if abs(gap) <= TOLERANCE
                       else ("below 0.001 kg" if what == "feed" and abs(port - capreg) < TINY else "outside 1%")
                       for what, gap, port, capreg in zip(table.what, table.rel_gap, table.port, table.capreg)]
    return table


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--countries", default="", help="comma-separated two-letter codes (default: all)")
    parser.add_argument("--out-dir", type=Path, default=None, help="where to write the comparison, one CSV per country")
    parser.add_argument("--raw", type=Path, default=None)
    args = parser.parse_args()
    wanted = {code.strip() for code in args.countries.split(",") if code.strip()}
    year_sets = ly.YearSets.from_codes()
    tables = []
    for source in country_sources("results/capreg/res_17<CC>"):
        country_code = source.rsplit("res_17", 1)[1]
        if wanted and country_code not in wanted:
            continue
        inputs, capreg = capreg_inputs(country_code, year_sets, args.raw)
        log = []
        state = base_year_feed(inputs, log)
        table = compare(state, capreg)
        table.insert(0, "country", country_code)
        tables.append(table)
        infeasible = sum(1 for _, result in log if not result.get("feasible", True))
        continued = [aggregate for aggregate, result in log if result.get("continued")]
        counts = table.groupby(["what", "result"]).size().to_dict()
        print(f"{country_code}: {len(log)} solves, {infeasible} infeasible, continued after the iteration limit "
              f"{continued}; "
              + "; ".join(f"{what} {result} {count}" for (what, result), count in sorted(counts.items())), flush=True)
        if args.out_dir:
            args.out_dir.mkdir(parents=True, exist_ok=True)
            table.to_csv(args.out_dir / f"feed_distribution_{country_code}.csv", index=False)
    everything = pd.concat(tables, ignore_index=True)
    pd.set_option("display.width", 250)
    print("\nall member states:")
    print(everything.groupby(["what", "level", "result"]).size().unstack(fill_value=0).to_string())
    outside = everything[everything.result == "outside 1%"]
    if len(outside):
        print("\noutside 1%, by country:")
        print(outside.groupby(["country", "what"]).size().unstack(fill_value=0).to_string())


if __name__ == "__main__":
    main()
