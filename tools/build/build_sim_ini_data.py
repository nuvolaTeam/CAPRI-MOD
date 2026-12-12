"""capri-mod's own DATA of CAPRI's sim_ini at a simulation year: the year data CAPRI's baseline calibration writes to
sim_ini_2<BAS><SIM> (capmod/create_sim_ini_gdx.gms l. 34, which includes capmod/load_base_data_and_trends.gms, and
l. 146-149, 309-369), from CAPREG's base year and CAPTRD's trends of the year, every member state.

CAPRI writes sim_ini at the end of its baseline calibration; the raw set holds CAPRI's for 2030 only (sim_ini_21730).
The year data are the ports the feed chain runs (capri_mod/feed/chain.py year_data: capri_mod/projection/equations/
load_base_data_and_trends.py and create_sim_ini_gdx_data.py), per member state, on CAPREG's 2017 results and the raw
set's trends of the year (results/baseline/trends_17<YY>, tools/lib/feed_chain_inputs.py). Not yet in them: the
positions create_sim_ini_gdx.gms sets from the market model's calibration (arm/market1.gms: the "CUR" and "CAL"
columns, the market balance items at "BAS") and the aggregates it sets after l. 369 (UAAR and GRAS LEVL, l. 104-112);
tools/check/check_sim_ini_data.py lists what differs from CAPRI's sim_ini_21730 at 2030.

Output: capri_data/sources/intermediate/simini/sim_ini_2<BAS><SIM>/DATA.parquet in the raw set's layout of sim_ini's
DATA (d1 region, d2 column, d3 row, d4 position, value, special): the member states' regions (the member state and
its regional units), every position the ports write ("BAS", "TRD", "Y", "CAL").

With --chain the whole feed chain runs (capri_mod/feed/chain.py feed_chain: the requirements, the baseline feed
calibration, the simulation's start, create_sim_ini_gdx.gms l. 421-461): DATA takes the animals' days at "Y" of the
start (DATA_DAYS_Y), and the start's symbols are written beside it in the same layout: p_animReq (region, activity,
technology, item), p_animProdDays (region, activity, technology), p_minFeedShare and p_maxFeedShare (region,
activity, technology, feed), p_animExcrProtCorrFact (region, activity, technology, "Y") and v_feedInpCoeff (region,
activity, technology, feed: its level).

In both modes the fertiliser distribution's terms the simulation start loads from the year's baseline fertiliser
calibration (load_fert_baseline below): v_nutAvailFactExcr, v_cropNutNeedMultFact, v_cropNutNeedAddFact and
v_ManureNPKintraTrade (none at 2030). The variables are written with their level as the column "level" (VARIABLES),
the parameters with "value".

    python tools/build/build_sim_ini_data.py [--year 2030 | 2040 | 2050] [--ms DK,AT] [--chain]
"""
from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path[:0] = [str(ROOT / "tools" / folder) for folder in ("lib", "build")]
from _sources_io import read_source, write_source  # noqa: E402  (capri_data/sources: Parquet)
from paths import SOURCES, capri_year_code  # noqa: E402  (CAPRI's material, CAPRI's %BAS%%SIMY%)

#: the countries with CAPREG's base-year results (capri_sources/reference/capreg_base/17/<CC>.csv.gz), CAPRI's codes
CAPREG_BASE = SOURCES / "reference" / "capreg_base" / "17"


def sim_ini_folder(year: int) -> Path:
    """The folder of capri-mod's own sim_ini of a simulation year (sim_ini_2<BAS><SIM>, as CAPRI names its file)."""
    return DATA_DIR / "sources" / "intermediate" / "simini" / f"sim_ini_2{capri_year_code(year)}"


def member_state_year_data(country_code: str, year: int) -> list:
    """The year data of one member state's regions: [(region, column, row, position, value)] of every nonzero cell."""
    import feed_chain_inputs as fci
    from capri_mod.feed import chain
    inputs = fci.chain_inputs(country_code, year=year)
    D, _S, member_regions, _exo, _techn_fact = chain.year_data(inputs)
    return [(region, column, row, position, value)
            for (position, column, row), cells in D.c.items()
            for region, value in cells.items() if region in member_regions and value != 0]


def agenda_hsty(data_rows: list) -> list:
    r"""The historical yields at the simulation year that CAPRI's policy files set at the simulation start (the Agenda
    2000 premium data, pol_input/agenda.gms l. 160-168), added to the DATA rows [(region, column, row, position,
    value)]: the oilseeds' and the cereal group's crops' HSTY at "Y" from soft wheat's or the cereals', Finland's and
    Sweden's other arable fodder from the cereals'. Returns the rows with them (a zero deletes, as in GAMS).

    CAPRI's GAMS (pol_input/agenda.gms l. 160-168):

        DATA(RS,"OILS","HSTY","Y") = DATA(RS,"SWHE","HSTY","Y");
        DATA(RS, OILS ,"HSTY","Y") = DATA(RS,"SWHE","HSTY","Y");

        DATA(RS,"OILS","HSTY","Y") $ (NOT DATA(RS,"SWHE","HSTY","Y")) = DATA(RS,"CERE","HSTY","Y");
        DATA(RS, OILS ,"HSTY","Y") $ (NOT DATA(RS,"SWHE","HSTY","Y")) = DATA(RS,"CERE","HSTY","Y");
        DATA(RS,PACT ,"HSTY","Y")  $ ((NOT DATA(RS,PACT,"HSTY","Y")) $ PSG_TO_A("PGGRCU",PACT)) = DATA(RS,"CERE","HSTY","Y");
    *
        DATA(RS, "OFAR","HSTY","Y") $ MAP_RR("FI000000",RS) = DATA(RS,"CERE","HSTY","Y");
        DATA(RS, "OFAR","HSTY","Y") $ MAP_RR("SE000000",RS) = DATA(RS,"CERE","HSTY","Y");

    The cereals' HSTY these rules take at "Y" is the region's CAPREG value, which capmod/load_base_data_and_trends.gms
    l. 197-199 writes to "BAS", "Y" and "TRD" alike; the member states with regional units hold it at "BAS" and "TRD"
    only by the time the year data are written (as CAPRI's sim_ini_21730), so the rules read it there. CAPRI's
    sim_ini_21730 holds no HSTY at "Y" of the aggregate activities CERE and OILS of the member states (NUTS0, also
    those of one regional unit, as Denmark): they are dropped after the rules (the step of CAPRI's simulation start that removes them is not traced yet). At 2030 the
    rows then hold every HSTY cell of CAPRI's sim_ini_21730 and no other (12 December 2026)."""
    from capri_mod.data.definitions import capri_pairs, capri_set
    oilseeds = list(capri_set("OILS"))
    cereal_group = [activity for group, activity in capri_pairs("PSG_TO_A") if group == "PGGRCU"]
    members_of = {aggregate: {member for agg, member in capri_pairs("MAP_RR") if agg == aggregate}
                  for aggregate in ("FI000000", "SE000000")}
    member_states = set(capri_set("NUTS0"))
    hsty, cereals_base = {}, {}
    other_rows = []
    for row in data_rows:
        region, column, item, position, value = row
        if item == "HSTY" and position == "Y":
            hsty[(region, column)] = value
        else:
            other_rows.append(row)
            if item == "HSTY" and column == "CERE" and position == "BAS":
                cereals_base[region] = value
    regions = sorted({region for region, _ in hsty} | {row[0] for row in data_rows})

    def get(region, column):
        if column == "CERE" and (region, column) not in hsty:
            return cereals_base.get(region, 0.0)
        return hsty.get((region, column), 0.0)

    def put(region, column, value):
        if value:
            hsty[(region, column)] = value
        else:
            hsty.pop((region, column), None)
    for region in regions:
        put(region, "OILS", get(region, "SWHE"))
        for crop in oilseeds:
            put(region, crop, get(region, "SWHE"))
        if not get(region, "SWHE"):
            put(region, "OILS", get(region, "CERE"))
            for crop in oilseeds:
                put(region, crop, get(region, "CERE"))
        for crop in cereal_group:
            if not get(region, crop):
                put(region, crop, get(region, "CERE"))
        if region in members_of["FI000000"] or region in members_of["SE000000"]:
            put(region, "OFAR", get(region, "CERE"))
        if region in member_states:
            for aggregate in ("CERE", "OILS"):
                hsty.pop((region, aggregate), None)
    return other_rows + [(region, column, "HSTY", "Y", value) for (region, column), value in sorted(hsty.items())]


def load_fert_baseline(country_code: str, year: int) -> dict:
    r"""The fertiliser distribution's terms sim_ini holds at the simulation year, as CAPRI's simulation start loads them
    from the year's baseline fertiliser calibration of the member state (priFertDist_<CC>17<YY>defaulta on the raw
    set) for its regional units (CAPRI's RU): {symbol: [(region, ..., level)]} of the nonzero levels.

    CAPRI's GAMS (capmod/load_fert_baseline.gms l. 125, 133-137):

          fertDistPriorYear("%simy%") = yes;
       ...
       v_nutAvailFactCres.l(ru,FOUT)      = p_priNutAvailFact(ru,"postMode","CRES",FOUT,fertDistPriorYear)   ;
       v_nutAvailFactExcr.l(ru,FOUT)      = p_priNutAvailFact(ru,"postMode","EXCR",FOUT,fertDistPriorYear)   ;
       v_cropNutNeedMultFact.l(ru,FNUT,A) = p_cropNutNeedMultFact(ru,FNUT,A,fertDistPriorYear);
       v_cropNutNeedAddFact.l(ru,FNUT)    = p_cropNutNeedAddFact(ru,FNUT,fertDistPriorYear)   ;
       v_ManureNPKintraTrade.l(ru,ru1)    = p_ManureNPKintraTrade(ru,ru1,fertDistPriorYear)   ;

    sim_ini does not hold v_nutAvailFactCres (CAPRI's sim_ini_21730 has no such symbol), so it is not written. At 2030
    the other four equal CAPRI's sim_ini_21730 to the last digit (12 December 2026)."""
    from capri_mod.data.definitions import capri_set
    from raw_set import symbol
    source = f"results/fert/priFertDist_{country_code}{capri_year_code(year)}defaulta"
    regional_units = set(capri_set("RU"))
    simulation_year = str(year)
    availability = symbol(source, "p_priNutAvailFact")              # (ru, mode, EXCR or CRES, FOUT, year)
    availability = availability[(availability.d2 == "postMode") & (availability.d3 == "EXCR")
                                & (availability.d5 == simulation_year) & availability.d1.isin(regional_units)]
    mult = symbol(source, "p_CropNutNeedMultFact")                   # (ru, FNUT, A, year)
    mult = mult[(mult.d4 == simulation_year) & mult.d1.isin(regional_units)]
    add = symbol(source, "p_CropNutNeedAddFact")                     # (ru, FNUT, year)
    add = add[(add.d3 == simulation_year) & add.d1.isin(regional_units)]
    trade = symbol(source, "p_ManureNPKintraTrade")                  # (ru, ru1, year)
    trade = trade[(trade.d3 == simulation_year) & trade.d1.isin(regional_units)]
    return {
        "v_nutAvailFactExcr": [(r.d1, r.d4, float(r.value)) for r in availability.itertuples() if r.value != 0],
        "v_cropNutNeedMultFact": [(r.d1, r.d2, r.d3, float(r.value)) for r in mult.itertuples() if r.value != 0],
        "v_cropNutNeedAddFact": [(r.d1, r.d2, float(r.value)) for r in add.itertuples() if r.value != 0],
        "v_ManureNPKintraTrade": [(r.d1, r.d2, float(r.value)) for r in trade.itertuples() if r.value != 0]}


#: the symbols written as variables (their level as the column "level", as the raw set holds CAPRI's variables), the
#: others as parameters ("value")
VARIABLES = ("v_feedInpCoeff", "v_nutAvailFactExcr", "v_cropNutNeedMultFact",
             "v_cropNutNeedAddFact", "v_ManureNPKintraTrade")


def member_state_chain(country_code: str, year: int) -> dict:
    """The whole feed chain of one member state: {symbol: [(d1, ..., value)]} of DATA (the year data with the start's
    days at "Y") and the start's symbols (module docstring), the member state's regions only."""
    import feed_chain_inputs as fci
    from capri_mod.data.definitions import capri_set
    from capri_mod.feed import chain
    feeds = frozenset(capri_set("FEED"))                 # CAPRI's feeds (capri_data/codes/capri)
    result = chain.feed_chain(fci.chain_inputs(country_code, year=year))
    regions = set(result.regions)
    D = result.D
    for (region, activity), days in result.si.DATA_DAYS_Y.items():
        D.set(region, activity, "DAYS", "Y", days)
    out = {"DATA": [(region, column, row, position, value)
                    for (position, column, row), cells in D.c.items()
                    for region, value in cells.items() if region in regions and value != 0]}
    symbols = {"p_animReq": result.st.p_animReq, "p_animProdDays": result.st.p_animProdDays,
               "p_minFeedShare": result.st.p_minFeedShare, "p_maxFeedShare": result.st.p_maxFeedShare,
               "p_animExcrProtCorrFact": {(*key, "Y"): value for key, value in result.a.p_animExcrProtCorrFact_Y.items()},
               # CAPRI's v_feedInpCoeff(RU, MAACT, A, FEED) is declared on the feeds; the chain's start also holds the
               # feed groups' rows (FeedCons, FeedTotal, ...) it works with, which sim_ini does not store
               "v_feedInpCoeff": {key: value for key, value in result.a.v_feedInpCoeff_L.items()
                                  if key[3] in feeds}}
    for name, cells in symbols.items():
        out[name] = [(*key, value) for key, value in cells.items() if key[0] in regions and value != 0]
    # the baseline feed calibration's solves that did not end optimal (reported, not hidden)
    not_optimal = [(aggregate, solve["status"]) for aggregate, solve in result.log
                   if solve.get("status") != "Solve_Succeeded"]
    continued = [aggregate for aggregate, solve in result.log if solve.get("continued")]
    print(f"{country_code}: feed calibration {len(result.log)} solves, not optimal {not_optimal}, continued after "
          f"the iteration limit {continued}", flush=True)
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--year", type=int, default=2030, choices=(2030, 2040, 2050))
    ap.add_argument("--ms", default="", help="countries (CAPRI's two-letter file codes, e.g. DK,TU); default all. "
                    "Their rows replace theirs in the existing files, the other countries' are kept")
    ap.add_argument("--chain", action="store_true", help="run the whole feed chain (module docstring)")
    a = ap.parse_args()
    countries = [c for c in a.ms.split(",") if c] or sorted(p.name.split(".")[0] for p in CAPREG_BASE.glob("*.csv.gz"))
    rows_of, started = {}, time.time()
    for country_code in countries:
        symbols = (member_state_chain(country_code, a.year) if a.chain
                   else {"DATA": member_state_year_data(country_code, a.year)})
        symbols["DATA"] = agenda_hsty(symbols["DATA"])
        symbols.update(load_fert_baseline(country_code, a.year))
        for name, rows in symbols.items():
            rows_of.setdefault(name, []).extend(rows)
        print(f"{country_code}: " + ", ".join(f"{name} {len(rows)}" for name, rows in symbols.items())
              + f" ({time.time() - started:.0f} s)", flush=True)
    folder = sim_ini_folder(a.year)
    folder.mkdir(parents=True, exist_ok=True)
    # a build of some countries (--ms) replaces the rows of their regions (those of their DATA) in the existing files
    rebuilt_regions = {row[0] for row in rows_of.get("DATA", [])}
    for name, rows in rows_of.items():
        if not rows:
            continue
        width = len(rows[0]) - 1
        keys = [f"d{i}" for i in range(1, width + 1)]
        table = pd.DataFrame(rows, columns=keys + ["level" if name in VARIABLES else "value"])
        table["special"] = ""
        existing = folder / f"{name}.parquet"
        if a.ms and existing.exists():
            kept = read_source(existing)
            table = pd.concat([kept[~kept["d1"].isin(rebuilt_regions)], table], ignore_index=True)
        table = table.sort_values(keys)
        write_source(table, existing, index=False)
        print(f"wrote {folder / name}.parquet: {len(table)} cells, {table.d1.nunique()} regions")


if __name__ == "__main__":
    main()
