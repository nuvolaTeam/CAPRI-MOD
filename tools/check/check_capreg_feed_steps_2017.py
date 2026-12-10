"""Check of the ports of CAPREG's steps before its base-year feed distribution against CAPREG's own 2017 results:
feed/fed_cont_reg.gms, feed/prep_req.gms and feed/est_feed_prices.gms (capri_mod/pipeline/capreg/equations/:
fed_cont_reg.py, prep_req.py, est_feed_prices.py).

For each member state with a res_17<CC> file on the raw set, each step runs on CAPREG's DATA2 at "Y" (the base-year
state, results/capreg/res_17<CC>; the technology factors from the time series task's restart point,
results/capreg/Capreg_tseries/<CC>_17) and its results are compared with the same file's:
- fed_cont_reg: the feed contents (REQSC) of the member state's regions, copied from the member state;
- prep_req: the NUTS 1 regions' and member state's levels, non-food shares and coefficients, the members' non-food
  area and every region's stocking density YCOW. res_17 holds CAPREG's state at the end of its base-year task, after
  CAPREG aggregates again (capreg/aggreg_data.gms, capreg.gms l. 2126) and after its feed, manure and fertiliser steps
  rewrite some items, so the comparison is reported by row: a row that differs is one a later step rewrites or a gap
  of the port, which the report does not tell apart;
- est_feed_prices: the traded bulks' unit values UVAG and UVAP of the member state and of its regional units, which
  CAPREG writes in this step only. The step's TOOU, TOIN and MGVA of the animals are not compared: CAPREG writes them
  again later (TOOU with the manure outputs at capreg.gms l. 2128, TOIN in capreg/def_eaa.gms, l. 2439).

The steps run each on CAPREG's final state, not in a chain. Tolerance: 1% (the project lead's).

    python tools/check/check_capreg_feed_steps_2017.py [--countries DK,AT] [--out-dir DIR] [--raw DIR]
"""
from __future__ import annotations

import argparse
import copy
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(ROOT / "tools" / "lib")]
from raw_set import country_sources, symbol  # noqa: E402  (CAPRI's data on the raw set)

from capri_mod.data.definitions import capri_pairs, capri_set  # noqa: E402
from capri_mod.feed.chain import req_or_man_params  # noqa: E402
from capri_mod.pipeline.capreg.equations import est_feed_prices, fed_cont_reg, prep_req  # noqa: E402
from capri_mod.projection.equations import load_base_data_and_trends as ly  # noqa: E402

TOLERANCE = 0.01
#: equal up to floating point
EXACT = 1e-9


def capreg_data(country_source: str, raw: Path | None) -> dict:
    """CAPREG's DATA2 at "Y" of one member state's res_17 file, {(region, column, row): value}."""
    table = symbol(country_source, "DATA2", raw, columns=["d1", "d2", "d3", "d4", "value"])
    table = table[(table.d4 == "Y") & table.value.notna()]
    return {(region, column, row): float(value) for region, column, row, value in zip(table.d1, table.d2, table.d3, table.value)}


def technology_factors(country_code: str, raw: Path | None) -> dict:
    """CAPREG's p_technFact of the member state from its time series restart point (Turkey's folder is TUR_17),
    {(region, activity, item, A): value}."""
    folder = "TUR" if country_code == "TU" else country_code
    table = symbol(f"results/capreg/Capreg_tseries/{folder}_17", "p_technFact", raw)
    return {(region, activity, item, technology): float(value) for region, activity, item, technology, value
            in zip(table.d1, table.d2, table.d3, table.d4, table.value)}


def member_state_regions(member_state: str, year_sets: ly.YearSets) -> tuple[frozenset, frozenset]:
    """The member state's NUTS 1 regions (CAPRI's SRNUTS1 in its MAP_RR, the member state itself where it is its own
    NUTS 1 region) and regional units (RU in its MAP_RR, or the member state itself)."""
    nuts1 = frozenset(region for region in capri_set("SRNUTS1")
                      if region == member_state or (member_state, region) in year_sets.MAP_RR)
    nuts2 = frozenset(region for region in year_sets.RU
                      if region == member_state or (member_state, region) in year_sets.MAP_RR)
    return nuts1, nuts2


def relative_gap(port: float, capreg: float) -> float:
    return (port - capreg) / max(abs(capreg), 1e-9) if (port or capreg) else 0.0


def check_fed_cont_reg(member_state: str, capreg: dict, nuts1: frozenset, nuts2: frozenset) -> list[dict]:
    regions = frozenset((nuts1 | nuts2) - {member_state})
    data = copy.deepcopy(capreg)
    fed_cont_reg.fed_cont_reg(data, member_state, regions, frozenset(capri_set("REQSC")), tuple(capri_set("FEED")),
                              frozenset(capri_pairs("FEED_TO_O")), frozenset(capri_set("FEED_TRD")),
                              frozenset(capri_set("RESIMP")))
    keys = {key for key in set(data) | set(capreg) if key[0] in regions and key[1] in capri_set("REQSC")}
    return [dict(step="fed_cont_reg", ms=member_state, region=region, column=column, row=row,
                 port=data.get((region, column, row), 0.0), capreg=capreg.get((region, column, row), 0.0))
            for region, column, row in sorted(keys)]


def check_prep_req(member_state: str, capreg: dict, technology: dict, nuts1: frozenset, nuts2: frozenset,
                   year_sets: ly.YearSets, livestock_units: dict) -> list[dict]:
    state = prep_req.PrepReqState(
        MS=member_state, NUTS1=nuts1, NUTS2=nuts2, MAP_RR=frozenset(year_sets.MAP_RR), DATA=copy.deepcopy(capreg),
        p_technFact=technology, PACT=tuple(capri_set("PACT")), ARBACT=frozenset(capri_set("arbAct")),
        MCACT=tuple(capri_set("MCACT")), GRSACT=tuple(capri_set("GRSACT")), RUMI=tuple(capri_set("RUMI")),
        A=tuple(capri_set("A")), PACT_TO_IO=frozenset(capri_pairs("PACT_TO_IO")), p_LUUnits=livestock_units)
    prep_req.prep_req(state)
    aggregates = (nuts1 | {member_state}) - nuts2
    rows = []
    for key in set(state.DATA) | set(capreg):
        region, column, row = key
        if not (region in aggregates or (column, row) in (("AGGR", "YCOW"), ("NONF", "LEVL"))):
            continue
        rows.append(dict(step="prep_req", ms=member_state, region=region, column=column, row=row,
                         port=state.DATA.get(key, 0.0), capreg=capreg.get(key, 0.0)))
    return rows


def check_est_feed_prices(member_state: str, capreg: dict, year_sets: ly.YearSets, params: tuple) -> tuple[list, dict]:
    regional_units = frozenset(region for region in year_sets.RS
                               if region == member_state or (member_state, region) in year_sets.MAP_RR)
    ingredient_prices, nutrient_contents = params
    state = est_feed_prices.EstFeedPricesState(
        MS=member_state, RS=regional_units,
        MAP_RR=frozenset(pair for pair in year_sets.MAP_RR if pair[0] == member_state),
        DATA=copy.deepcopy(capreg), FEED=tuple(capri_set("FEED")), FODDI=frozenset(capri_set("FODDI")),
        FEED_TRD=frozenset(capri_set("FEED_TRD")), MAACT=tuple(capri_set("MAACT")), FOUT=frozenset(capri_set("FOUT")),
        FEED_TO_O=frozenset(capri_pairs("FEED_TO_O")), PACT_TO_O=frozenset(capri_pairs("PACT_TO_O")),
        PACT_TO_I=frozenset(capri_pairs("PACT_TO_I")), p_ingredientPrices=ingredient_prices,
        p_nutCont=nutrient_contents)
    est_feed_prices.est_feed_prices(state)
    traded_feeds = [feed for feed in state.FEED if feed not in state.FODDI]
    rows = [dict(step="est_feed_prices", ms=member_state, region=region, column=column, row=feed,
                 port=state.DATA.get((region, column, feed), 0.0), capreg=capreg.get((region, column, feed), 0.0))
            for region in sorted(state.RS) for column in ("UVAG", "UVAP") for feed in traded_feeds]
    info = dict(solves=state.p_nRepeatedSolves,
                accounts_raised=round(-state.p_checkEAA, 3) if state.p_checkEAA < 0 else 0.0,
                nutrient_prices=" ".join(f"{key} {value:.4f}" for key, value in state.v_nutrientPrices.items()))
    return rows, info


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--countries", default="", help="comma-separated two-letter codes (default: all)")
    parser.add_argument("--out-dir", type=Path, default=None, help="where to write the comparison, one CSV per step")
    parser.add_argument("--raw", type=Path, default=None)
    args = parser.parse_args()
    wanted = {code.strip() for code in args.countries.split(",") if code.strip()}
    year_sets = ly.YearSets.from_codes()
    params = est_feed_prices.read_params()
    livestock_units = req_or_man_params()["p_LUUnits"]
    rows, price_runs = [], []
    for source in country_sources("results/capreg/res_17<CC>"):
        country_code = source.rsplit("res_17", 1)[1]
        if wanted and country_code not in wanted:
            continue
        capreg = capreg_data(source, args.raw)
        member_state = next(ms for ms in year_sets.MS if ms[:2] == country_code[:2])
        nuts1, nuts2 = member_state_regions(member_state, year_sets)
        rows += check_fed_cont_reg(member_state, capreg, nuts1, nuts2)
        rows += check_prep_req(member_state, capreg, technology_factors(country_code, args.raw), nuts1, nuts2,
                               year_sets, livestock_units)
        price_rows, info = check_est_feed_prices(member_state, capreg, year_sets, params)
        rows += price_rows
        price_runs.append(dict(ms=member_state, **info))
    table = pd.DataFrame(rows)
    table["rel_gap"] = [relative_gap(port, capreg) for port, capreg in zip(table.port, table.capreg)]
    table["result"] = ["equal" if abs(port - capreg) <= EXACT * max(abs(capreg), 1.0)
                       else ("within 1%" if abs(gap) <= TOLERANCE else "outside 1%")
                       for port, capreg, gap in zip(table.port, table.capreg, table.rel_gap)]
    pd.set_option("display.width", 250)
    print(table.groupby(["step", "result"]).size().unstack(fill_value=0).to_string())
    aggregation = table[table.step == "prep_req"]
    by_row = aggregation.groupby(["row", "result"]).size().unstack(fill_value=0)
    if "outside 1%" in by_row:
        print("\nprep_req, the rows with values outside 1%:")
        print(by_row[by_row["outside 1%"] > 0].sort_values("outside 1%", ascending=False).to_string())
    print("\nest_feed_prices, the solves:")
    print(pd.DataFrame(price_runs).to_string(index=False))
    if args.out_dir:
        args.out_dir.mkdir(parents=True, exist_ok=True)
        for step, part in table.groupby("step"):
            part.to_csv(args.out_dir / f"{step}.csv", index=False)


if __name__ == "__main__":
    main()
