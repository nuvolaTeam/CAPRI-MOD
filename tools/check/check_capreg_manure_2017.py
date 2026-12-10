"""Check of the port of CAPREG's base-year steps after the feed distribution (capri_mod/pipeline/capreg/
base_year_manure.py, base_year_aggregation.py) against CAPREG's own 2017 results.

For each member state with a res_17<CC> file on the raw set, the feed distribution runs first on CAPREG's base-year
state (tools/check/check_capreg_feed_distribution_2017.capreg_inputs), then the manure call, CAPREG's aggregation to
the NUTS 1 regions and the member state, and the requirement corrections. Compared with res_17's DATA2 at "Y", every
region of the member state (the aggregates now CAPREG's aggregation's, as res_17 holds them):
- the animals' N in products (CRPR_EXPT) and manure output per head (MANN, MANP, MANK);
- the animals' feed input coefficients per head (the bulks of FEED) and requirements per head (REQSR), and their
  levels;
- the requirement corrections (p_animReqCorrFac) with reqrel_17<CC>'s p_animReqCorrFac1;
- the regional units' manure N total GROF MANN, as information only: CAPRI's sum runs over every production activity,
  the crops' manure N included (capreg.gms l. 2097-2098), whose values at that point the port does not compute yet
  (they come from steps before the feed distribution); the check takes res_17's crops' values, written again by the
  fertiliser distribution after the step.

Results: within 1% (the project lead's tolerance); "below 0.001 kg" for a feed coefficient (or the requirement row of a
feed) whose gap is below 0.001 kg per head (as the feed distribution's check); "below 1e-6" where the gap is below 1e-6 in
the item's unit; the rest outside. The feed coefficients' check of the regional units is tools/check/check_capreg_feed_distribution_2017.py's
too (which compares the aggregates as their units' level-weighted means; here they are CAPREG's aggregation's).

    python tools/check/check_capreg_manure_2017.py [--countries DK,AT] [--out-dir DIR] [--raw DIR]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(ROOT / "tools" / "lib"), str(ROOT / "tools" / "check")]
from raw_set import country_sources, symbol  # noqa: E402  (CAPRI's data on the raw set)
from check_capreg_feed_distribution_2017 import capreg_inputs, regional_units_of  # noqa: E402

from capri_mod.data.definitions import capri_set  # noqa: E402
from capri_mod.pipeline.capreg.base_year_feed import base_year_feed  # noqa: E402
from capri_mod.pipeline.capreg.base_year_aggregation import base_year_aggregation  # noqa: E402
from capri_mod.pipeline.capreg.base_year_manure import base_year_manure  # noqa: E402
from capri_mod.projection.equations import load_base_data_and_trends as ly  # noqa: E402

TOLERANCE = 0.01
TINY = 1e-6
MANURE_ITEMS = ("CRPR_EXPT", "MANN", "MANP", "MANK")
#: the levels; not TOOU, which CAPREG writes again at the regions' unit values in capreg/def_eaa.gms (capreg.gms
#: l. 2439, not yet ported), so res_17 holds that value, not capreg.gms l. 2128's
OTHER_ITEMS = ("LEVL",)


#: kg per head: a feed coefficient's gap below it counts as the solvers' difference at a bound (CAPRI's CONOPT leaves such
#: coefficients at their bound 0, IPOPT's interior solution slightly above it; as check_capreg_feed_distribution_2017)
TINY_FEED = 1e-3


def result(gap: float, port: float, capreg: float, feed: bool = False) -> str:
    if abs(gap) <= TOLERANCE:
        return "within 1%"
    if feed and abs(port - capreg) < TINY_FEED:
        return "below 0.001 kg"
    return "below 1e-6" if abs(port - capreg) < TINY else "outside 1%"


def compare(inputs, state, corrections: dict, capreg: dict, reqrel: dict) -> pd.DataFrame:
    units = set(state.RU)
    animals, crops = tuple(capri_set("MAACT")), tuple(capri_set("MCACT"))
    feeds, requirements = tuple(capri_set("FEED")), tuple(capri_set("REQSR"))
    regions = sorted({inputs.MS} | {member for parent, member in inputs.MAP_RR if parent == inputs.MS})
    rows = []
    for region in regions:
        level_name = "regional unit" if region in units else "aggregate"
        for animal in animals:
            if not capreg.get((region, animal, "LEVL"), 0.0):
                continue
            for what, items in (("manure", MANURE_ITEMS), ("feed", feeds), ("requirement", requirements),
                                ("level", OTHER_ITEMS)):
                for item in items:
                    capreg_value = capreg.get((region, animal, item), 0.0)
                    port_value = state.DATA.get((region, animal, item), 0.0)
                    if capreg_value or port_value:
                        rows.append((what, region, level_name, animal, "", item, port_value, capreg_value))
        for key, capreg_value in reqrel.items():
            if key[0] == region:
                rows.append(("requirement correction", region, level_name, key[1], key[2], key[3],
                             corrections.get(key, 0.0), capreg_value))
        for key, port_value in corrections.items():
            if key[0] == region and key not in reqrel and abs(port_value) > TINY:
                rows.append(("requirement correction", region, level_name, key[1], key[2], key[3], port_value, 0.0))
        if region in units:
            crops_part = sum(capreg.get((region, crop, "MANN"), 0.0) * capreg.get((region, crop, "LEVL"), 0.0)
                             for crop in crops) * 0.001
            animals_part = sum(state.DATA.get((region, animal, "MANN"), 0.0) * capreg.get((region, animal, "LEVL"), 0.0)
                               for animal in animals) * 0.001
            rows.append(("GROF MANN (information)", region, "regional unit", "", "", "MANN",
                         animals_part + crops_part, capreg.get((region, "GROF", "MANN"), 0.0)))
    table = pd.DataFrame(rows, columns=["what", "region", "level", "activity", "A", "item", "port", "capreg"])
    # a correction is a ratio less one: its gap is taken on the ratio (correction + 1)
    ratio = table.what == "requirement correction"
    reference = table.capreg.where(~ratio, table.capreg + 1.0)
    table["rel_gap"] = (table.port - table.capreg) / reference.abs().clip(lower=1e-9)
    feeds = set(capri_set("FEED"))
    table["result"] = [result(gap, port, capreg, what in ("feed", "requirement") and item in feeds)
                       for gap, port, capreg, what, item in zip(table.rel_gap, table.port, table.capreg, table.what,
                                                                table.item)]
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
        reqrel_table = symbol(f"results/capreg/reqrel_17{country_code}", "p_animReqCorrFac1", args.raw)
        reqrel = {(r, a, t, i): float(v) for r, a, t, i, v in zip(reqrel_table.d1, reqrel_table.d2, reqrel_table.d3,
                                                                 reqrel_table.d4, reqrel_table.value)}
        state = base_year_feed(inputs, [])
        manure = base_year_manure(inputs, state)
        corrections = base_year_aggregation(inputs, state)
        table = compare(inputs, state, corrections, capreg, reqrel)
        table.insert(0, "country", country_code)
        tables.append(table)
        counts = table[~table.what.str.startswith("GROF")].groupby(["what", "result"]).size().to_dict()
        grof = table[table.what.str.startswith("GROF")].rel_gap.abs()
        print(f"{country_code}: " + "; ".join(f"{what} {res} {n}" for (what, res), n in sorted(counts.items()))
              + (f"; not computed {sorted(manure.not_computed)}" if manure.not_computed else "")
              + (f"; GROF MANN largest gap {grof.max():.2e}" if len(grof) else ""), flush=True)
        if args.out_dir:
            args.out_dir.mkdir(parents=True, exist_ok=True)
            table.to_csv(args.out_dir / f"manure_{country_code}.csv", index=False)
    everything = pd.concat(tables, ignore_index=True)
    pd.set_option("display.width", 250)
    print("\nall member states:")
    print(everything[~everything.what.str.startswith("GROF")].groupby(["what", "level", "result"]).size()
          .unstack(fill_value=0).to_string())
    outside = everything[(everything.result == "outside 1%") & ~everything.what.str.startswith("GROF")]
    if len(outside):
        print("\noutside 1%, by country and item:")
        print(outside.groupby(["country", "what", "item"]).size().to_string())


if __name__ == "__main__":
    main()
