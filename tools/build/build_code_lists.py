"""The model's code lists and their CAPRI codes, from CAPRI's own sets (data batch, docs/dev/DATA_SCHEMA_DUCKDB.md).

The model keeps its own codes (the project lead's decision of 29 October 2026: option 1, a mapping table; CAPRI's codes
throughout may follow later). This builder writes:

  capri_data/codes/capri/<SET>.csv     CAPRI's code lists as instantiated in a CAPMOD run: code, text
                                              (PACT all production activities, MPACT, MCACT, MAACT, XX the market
                                              products, XX1 the market model's products with the non-agricultural good, income,
                                              land and feed energy, RALL all regional units)
  capri_data/codes/capri/FEED_TO_O.csv  CAPRI's feed bulks and their products: feed, row
  capri_data/codes/capri/CFACTOR_ARAB.csv CAPRI's tillage crops (capdis/spat_soillos_sets.gms; envind/tillage.gms
                                       l. 324): code, text
  capri_data/codes/capri/MS_RU.csv     CAPRI's member states and their regional units (MAP_RR x MS x RU)
  capri_data/codes/capri/MAP_RR.csv, R_RAGG.csv, REGAGGP.csv, REGEU1015.csv, MSAGG.csv, NUTS1A.csv, SRNUTS1.csv
                                       the region hierarchy of policy/policy.gms (the premium module)
  capri_data/codes/capri/NUTS0.csv, SRNUTS2.csv, SRNUTS2_EXT.csv, PSDPAY_RD.csv, PSDPAY_AE.csv
                                       the regions and schemes of the rural development chain (the premium module)
  capri_data/codes/capri/PSDPAY_vcs.csv, PSDPAY_cscs.csv
                                       the voluntary coupled support's and cotton's schemes (taken out of the BPS
                                       ceiling, CAP_2014_2020.gms; K136)
  capri_data/codes/capri/RM.csv, RMTP.csv, RM_TO_RMTP.csv, RMEU_to_RM.csv
                                       CAPRI's market regions, trade-policy blocks, the block of each market region
                                              and the EU's two market blocks, in CAPRI's set order (the market's move
                                              onto CAPRI's regions, MARKET_REGIONS_INVENTORY.md)
  capri_data/codes/capri/RS.csv, RU.csv, MS.csv, ... RMS.csv, STOCK_TO_FUEL.csv, PACT_TO_Y.csv, ...
                                       the sets of the year's data (capmod/load_base_data_and_trends.gms, biofuel/
                                              resids.gms; capri_mod/projection/equations/load_base_data_and_trends.py)
  capri_data/codes/capri/luClass.csv, luJRC.csv, climzone.csv, LUCpos.csv, map_luClass_luJrc.csv, LUC_fromLU_toLU1.csv, ...
                                       the LULUCF block's sets (capri_mod/environmental/equations/calc_lulucf_carbon.py)
  capri_data/codes/model_commodities.csv the model's 58 market commodities (MARKET_COMMODITIES): code,
                                              capri_code, mapping_source

The trade regions' code list (codes/model_trade_regions.csv) and the activities' (codes/model_activities.csv: the
model's activities, their CAPRI activities and those of CAPRI's supply model, a source per row) are not written here
since 30 October 2026: they are declared tables, read by the model and the builders (tools/lib/_model_codes.py). The
activities' list is checked here: the model's crops and animals (definitions.CROPS, ANIMALS) in its order, every CAPRI
code in CAPRI's PACT.

The products' mapping is the one the builders already use, taken from one definition (build_feed_bulks.COMMODITY with
recalibrate_trade_2017.COMMODITY_MAP for the products that are not feed, which must agree, and CAPRI's code where the
model's is CAPRI's own). The builder stops if a model code has no mapping, a CAPRI code is not in CAPRI's set, or another
copy of a mapping in the code disagrees (build_dairy_world_markets.COMM and market/dairy.DAIRY_TRADED; build_dairy_trade_params.CODE
until that builder was removed with armington_params.csv, 29 October 2026), and checks that every regional unit is one of CAPRI's (RALL).

Source of CAPRI's sets: sim_ini_21730.gdx (a CAPMOD restart file of the project lead's installation; docs/
EXTERNAL_SOURCES.md) on the raw set (results/simini/sim_ini_21730, tools/lib/raw_set.reference_listing: the sets in the
layout of tools/build/build_capri_sets_reference.py's extract, which was read from capri_sources/reference/sets/
simini_21730 until 9 December 2026).

    python tools/build/build_code_lists.py [--raw DIR]      # DIR: a local copy of the raw set's capri/ folder
"""
from __future__ import annotations

import argparse
import ast
import csv
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools" / "lib"))
from _sources_io import read_source  # noqa: E402  (capri_data/sources: Parquet)
OUT = DATA_DIR / "codes"
CAPRI_SETS = ("PACT", "MPACT", "MCACT", "MAACT", "XX", "XX1", "RALL", "COLS", "ROWS")


def literal(path, name):
    """A module-level dict or tuple of a builder, read without running the builder."""
    tree = ast.parse((ROOT / path).read_text())
    for node in ast.walk(tree):
        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            tgt = node.targets[0] if isinstance(node, ast.Assign) else node.target
            if getattr(tgt, "id", getattr(tgt, "attr", None)) == name:
                return ast.literal_eval(node.value)
    raise KeyError(f"{path}: no {name}")


def read_set(raw, name):
    """{element: text} of CAPRI's set `name` (sim_ini_21730 on the raw set; `raw`: a local copy of its capri/ folder)."""
    from raw_set import reference_listing
    return {r["d0"]: (r.get("text") or "") for r in csv.DictReader(reference_listing(name, raw))}


def write(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raw", type=Path, help="a local copy of the raw set's capri/ folder (default: downloaded)")
    a = ap.parse_args()
    # the model's activity and commodity lists read from definitions.py's source, not by importing it: importing
    # capri_mod.data reads the code lists this builder writes (codes/model_commodities.csv, codes/capri/CACT_TO_NGRP.csv,
    # PERM_NGRP.csv, FEED_TRD.csv; since 2 November 2026), so the import made the builder depend on its own outputs and
    # the data could not be rebuilt from blank (tools/check/rebuild_from_blank.py, 3 November 2026)
    class D:
        CROPS, ANIMALS, MARKET_COMMODITIES = (literal("capri_mod/data/definitions.py", n)
                                              for n in ("CROPS", "ANIMALS", "MARKET_COMMODITIES"))

    capri = {s: read_set(a.raw, s) for s in CAPRI_SETS}
    # CAPRI's COLS holds a blank element (' '), DATAOUT's empty dim5 (capmod/set_and_store_dataout.gms l. 53:
    # DATAOUT(RSS,"",ColsOut,RowsOut)): not an item, and the long table's empty dim5 stands for it
    for s in ("COLS", "ROWS"):
        capri[s].pop("", None)
    problems = []

    def pairs(name):
        from raw_set import reference_listing
        return [(r["d0"], r["d1"]) for r in csv.DictReader(reference_listing(name, a.raw))]

    # activities: the declared code list (codes/model_activities.csv, since 30 October 2026 the master, read by the
    # builders through tools/lib/_model_codes.py) checked against the model's activities and CAPRI's PACT
    with open(OUT / "model_activities.csv", newline="", encoding="utf-8") as fh:
        acts = list(csv.DictReader(fh))
    by_kind = {k: [r["code"] for r in acts if r["kind"] == k] for k in ("crop", "animal")}
    for kind, codes in (("crop", D.CROPS), ("animal", D.ANIMALS)):
        if list(codes) != by_kind[kind]:
            problems.append(f"model_activities.csv: its {kind}s {by_kind[kind]} are not definitions' {list(codes)}")
    for r in acts:
        for col in ("capri_codes", "capmod_codes"):
            for cc in r[col].split(";"):
                if cc not in capri["PACT"]:
                    problems.append(f"model_activities.csv {r['code']}: {col} {cc} is not in CAPRI's PACT")

    # market commodities: build_feed_bulks.COMMODITY is CAPRI -> model
    prod_src = "tools/build/build_feed_bulks.py COMMODITY"
    to_model = literal("tools/build/build_feed_bulks.py", "COMMODITY")
    to_capri, src_of = {}, {}
    for cc, m in to_model.items():
        if m in to_capri and to_capri[m] != cc:
            problems.append(f"{prod_src}: {m} from both {to_capri[m]} and {cc}")
        to_capri[m], src_of[m] = cc, prod_src
    # the trade builder's map (model -> CAPRI) has the products that are not feed (poultry meat): the union of the
    # two, which must agree where both have a product
    trade_src = "tools/build/recalibrate_trade_2017.py COMMODITY_MAP"
    for m, cc in literal("tools/build/recalibrate_trade_2017.py", "COMMODITY_MAP").items():
        if m in to_capri and to_capri[m] != cc:
            problems.append(f"{trade_src}: {m} -> {cc}, {prod_src} -> {to_capri[m]}")
        elif m not in to_capri:
            to_capri[m], src_of[m] = cc, trade_src
    checks = [("tools/build/build_dairy_world_markets.py", "COMM", True),            # CAPRI -> model
              ("capri_mod/market/dairy.py", "DAIRY_TRADED", True)]
    for path, name, capri_first in checks:
        for k, v in literal(path, name).items():
            if not isinstance(v, str):
                continue
            m, cc = (v, k) if capri_first else (k, v)
            want = to_capri.get(m, m if m in capri["XX"] else None)
            if want != cc:
                problems.append(f"{path} {name}: {m} -> {cc}, {prod_src} -> {want}")
    comms = []
    for c in D.MARKET_COMMODITIES:
        if c in to_capri:
            cc, src = to_capri[c], src_of[c]
        elif c in capri["XX"]:
            cc, src = c, "CAPRI's own code (XX)"
        else:
            problems.append(f"commodity {c}: no CAPRI market product")
            continue
        if cc not in capri["XX"]:
            problems.append(f"commodity {c}: {cc} is not in CAPRI's XX")
        comms.append((c, cc, src))

    # regional units
    with open(DATA_DIR / "codes" / "regional_units.csv", newline="") as fh:
        units = [r["region"] for r in csv.DictReader(fh)]
    miss = [u for u in units if u not in capri["RALL"]]
    if miss:
        problems.append(f"regional units not in CAPRI's RALL: {miss}")

    # the model's activity classes (codes/model_activity_classes.csv, declared) against CAPRI's sets, through the
    # activities' CAPRI codes: a row that differs must say so (its source names the departure, DEP-...)
    lt_of = {}
    for lt, pa in pairs("landTypes_to_pact"):
        lt_of.setdefault(pa, set()).add(lt)
    grp_of = {}
    for g, ca in pairs("cropDivGrps_mCact"):
        grp_of.setdefault(ca, set()).add(g)
    fodcrp = set(read_set(a.raw, "FODCRP"))
    # an activity is a fodder crop where CAPRI's FEDACT_TO_FODDI gives it a fodder item (MAIF, ROOF, OFAR, GRAE, GRAI);
    # FODCRP names the grass product GRAS, not GRAE and GRAI (the model's own activities since 7 November 2026)
    fedact = {pa for pa, _f in pairs("FEDACT_TO_FODDI")}
    fod_of = lambda c: ({c} & fodcrp) | ({c} & fedact)
    capri_of = {r["code"]: r["capri_codes"].split(";") for r in acts}
    with open(OUT / "model_activity_classes.csv", newline="", encoding="utf-8") as fh:
        classes = list(csv.DictReader(fh))
    for r in classes:
        cc = capri_of.get(r["code"], [])
        declared = "DEP-" in r["source"]
        lts = set().union(*(lt_of.get(c, set()) for c in cc)) if cc else set()
        if r["land_type"] and lts and r["land_type"] not in lts and not declared:
            problems.append(f"model_activity_classes.csv {r['code']}: land type {r['land_type']}, CAPRI {sorted(lts)}")
        grps = set().union(*(grp_of.get(c, set()) for c in cc)) if cc else set()
        if (r["cropdiv_group"] or grps) and {r["cropdiv_group"]} != grps and not declared:
            problems.append(f"model_activity_classes.csv {r['code']}: crop-diversification group {r['cropdiv_group']!r}, "
                            f"CAPRI {sorted(grps)}")
        fc = set().union(*(fod_of(c) for c in cc)) if cc else set()
        if bool(int(r["fodder"])) != bool(fc) and not declared:
            problems.append(f"model_activity_classes.csv {r['code']}: fodder {r['fodder']}, CAPRI FODCRP {sorted(fc)}")
    # the further classes: a value that differs from CAPRI's set must say "<column>...: the model's"
    # in its source (or name its departure)
    mcact, oyani = set(read_set(a.raw, "MCACT")), set(read_set(a.raw, "OYANI"))
    eprd = {c for c, _ in pairs("EPRD_TO_GRP")}
    xx_of = {}
    for c, x in pairs("AACT_TO_XX"):
        xx_of.setdefault(c, set()).add(x)
    # the commodities' CAPRI codes as derived above (written below to codes/model_commodities.csv; until 3 November
    # 2026 read back from that file, this builder's own output)
    comm_capri = {c: cc for c, cc, _ in comms}
    for r in classes:
        cc, src = capri_of.get(r["code"], []), r["source"]
        own = lambda col: f"{col} {r[col]}: the model's" in src or f"{col}: the model's" in src or "DEP-" in src
        if r["code"] in D.CROPS:
            if bool(int(r["pesticide"])) != bool(set(cc) & mcact) and not own("pesticide"):
                problems.append(f"model_activity_classes.csv {r['code']}: pesticide {r['pesticide']}, CAPRI MCACT "
                                f"{sorted(set(cc) & mcact)}")
            if bool(int(r["share_term_arable"])) != bool(set(cc) & eprd) and not own("share_term_arable"):
                problems.append(f"model_activity_classes.csv {r['code']}: share_term_arable {r['share_term_arable']}, "
                                f"CAPRI EPRD_TO_GRP {sorted(set(cc) & eprd)}")
        if r["price_source"]:
            px = comm_capri.get(r["price_source"])
            capri_x = set().union(*(xx_of.get(c, set()) for c in cc)) if cc else set()
            if px is None:
                problems.append(f"model_activity_classes.csv {r['code']}: price_source {r['price_source']} is not a commodity")
            elif px not in capri_x and not own("price_source"):
                problems.append(f"model_activity_classes.csv {r['code']}: price_source {r['price_source']} ({px}), CAPRI "
                                f"AACT_TO_XX {sorted(capri_x)}")
        problems += [f"model_activity_classes.csv {r['code']}: young output {y} is not in CAPRI's OYANI"
                     for y in filter(None, r["young_outputs"].split(";")) if y not in oyani]
    # the activities' technologies (the activity bounds sum CAPRI's per-technology bounds, set_supply_bounds.gms l. 26-27,
    # 42-43, 159-160): CAPRI's LEVL technologies at the 2030 simulation start, the same in every region, equal shares
    fact = read_source(DATA_DIR / "sources" / "intermediate" / "technology" / "techn_fact_2030.parquet")
    lv = fact[fact.row == "LEVL"]
    t_of = lv.groupby(["region", "activity"]).tech.agg(lambda s: tuple(sorted(s))).groupby(level="activity").agg(set)
    sh = lv.groupby(["activity", "tech"]).value.agg(lambda s: (s.min(), s.max()))
    for r in classes:
        ts = [t_of.get(c) for c in capri_of.get(r["code"], []) if c in t_of.index]
        if any(len(t) != 1 for t in ts):
            problems.append(f"model_activity_classes.csv {r['code']}: CAPRI's technologies differ by region {ts}")
            continue
        n = {len(next(iter(t))) for t in ts} or {1}
        if n != {int(r["technologies"])}:
            problems.append(f"model_activity_classes.csv {r['code']}: technologies {r['technologies']}, CAPRI {sorted(n)}")
        for c in capri_of.get(r["code"], []):
            k = len(next(iter(t_of[c]))) if c in t_of.index else 1
            if c in t_of.index and any(not np.isclose(v, 1.0 / k, rtol=0, atol=1e-12) for t in next(iter(t_of[c]))
                                       for v in sh[(c, t)]):
                problems.append(f"model_activity_classes.csv {r['code']}: CAPRI's {c} technologies without equal shares")
    # the ammonia technologies the N cascade's equations name (HOUSN_, STORN_, RUNHOUSN_, APPLN_: CAPRI writes the
    # lists in the equations, supply_model.gms l. 3200 ff., and so does the model): each one of CAPRI's MitiTechAmm
    amm = set(read_set(a.raw, "MitiTechAmm"))
    n_flow = "capri_mod/supply/equations/supply_model/n_flow.py"
    for path, name in ((n_flow, "HOUS_TECHS"), (n_flow, "STOR_TECHS"), (n_flow, "RUNH_TECHS"), (n_flow, "APPL_TECHS"),
                       ("capri_mod/supply/n_leaching.py", "APPL")):
        problems += [f"{path} {name}: {t} is not in CAPRI's MitiTechAmm" for t in literal(path, name) if t not in amm]
    # the prices that follow a market's (codes/model_price_follows.csv, declared)
    with open(OUT / "model_price_follows.csv", newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["activity"] not in capri_of:
                problems.append(f"model_price_follows.csv: {r['activity']} is not a model activity")
            if r["commodity"] not in comm_capri:
                problems.append(f"model_price_follows.csv: {r['commodity']} is not a model commodity")
    split_acts = set(read_set(a.raw, "SplitActs"))
    with open(OUT / "model_cattle_splits.csv", newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            for col in ("gains", "gives"):
                if r[col] not in capri["MAACT"]:
                    problems.append(f"model_cattle_splits.csv {r['split']}: {r[col]} is not in CAPRI's MAACT")
            if not {r["gains"], r["gives"]} <= split_acts and "the model's" not in r["source"]:
                problems.append(f"model_cattle_splits.csv {r['split']}: not in CAPRI's SplitActs and not declared the model's")
    lt_mrk = set(read_set(a.raw, "landTypesMrk"))
    with open(OUT / "model_land_types.csv", newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["code"] not in lt_mrk:
                problems.append(f"model_land_types.csv: {r['code']} is not in CAPRI's landTypesMrk")

    # CAPRI's market regions (the market's move onto CAPRI's regions: MARKET_REGIONS_INVENTORY.md section 5):
    # RM (45 market regions), RMTP (42 trade-policy blocks), RM_TO_RMTP, RMEU_to_RM (the EU's two market blocks), in
    # CAPRI's set order; checked against RALL and against the behavioural regions' map codes/rms_to_rm.csv
    rm, rmtp = read_set(a.raw, "RM"), read_set(a.raw, "RMTP")
    rm_to_rmtp, rmeu_to_rm = pairs("RM_TO_RMTP"), pairs("RMEU_to_RM")
    for name, codes in (("RM", rm), ("RMTP", rmtp)):
        problems += [f"CAPRI's {name}: {c} is not in RALL" for c in codes if c not in capri["RALL"]]
    blocks_of = {}
    for r, t in rm_to_rmtp:
        blocks_of.setdefault(r, []).append(t)
        if t not in rmtp:
            problems.append(f"CAPRI's RM_TO_RMTP: {t} is not in RMTP")
    problems += [f"CAPRI's RM_TO_RMTP: {r} has {len(blocks_of.get(r, []))} trade-policy blocks, not one"
                 for r in rm if len(blocks_of.get(r, [])) != 1]
    problems += [f"CAPRI's RMEU_to_RM: {r} is not in RM" for _, r in rmeu_to_rm if r not in rm]
    # CAPRI's behavioural regions RMS and their market region RMS_TO_RM, every RMS in one RM: written below to
    # codes/rms.csv and codes/rms_to_rm.csv (until 3 November 2026 written by build_gl_demand.py, which reads them,
    # and checked here; the market's grouping step, tools/lib/_market_regions.py, reads them)
    rms, rms_to_rm = read_set(a.raw, "RMS"), pairs("RMS_TO_RM")
    rm_of_rms = {}
    for r, m in rms_to_rm:
        rm_of_rms.setdefault(r, []).append(m)
        if m not in rm:
            problems.append(f"CAPRI's RMS_TO_RM: {m} is not in RM")
    problems += [f"CAPRI's RMS_TO_RM: {r} has {len(rm_of_rms.get(r, []))} market regions, not one"
                 for r in rms if len(rm_of_rms.get(r, [])) != 1]
    if problems:
        raise SystemExit("code lists not written:\n  " + "\n  ".join(problems))
    for s, d in capri.items():
        write(OUT / "capri" / f"{s}.csv", ("code", "text"), sorted(d.items()))
    # two-dimensional sets: FEED_TO_O (feed bulks and their products) and MAP_RR restricted to each member state's
    # regional units (MS x RU), as envind/digestibility.gms and line_nitr.gms use them (3-NOP, K93)
    ms_, ru_ = set(read_set(a.raw, "MS")), set(read_set(a.raw, "RU"))
    write(OUT / "capri" / "FEED_TO_O.csv", ("feed", "row"), sorted(pairs("FEED_TO_O")))
    # the sets the model's activity classes are checked against: land types of the land market
    # and of each activity, crop-diversification groups, fodder crops
    write(OUT / "capri" / "landTypesMrk.csv", ("code", "text"), sorted(read_set(a.raw, "landTypesMrk").items()))
    write(OUT / "capri" / "FODCRP.csv", ("code", "text"), sorted(read_set(a.raw, "FODCRP").items()))
    # CAPRI's tillage crops, the arable crops of the C factor (capdis/spat_soillos_sets.gms CFACTOR_ARAB): the tillage
    # options' area, DATA(ru, crop, TILLSET, Y) = 1 (envind/tillage.gms l. 324)
    write(OUT / "capri" / "CFACTOR_ARAB.csv", ("code", "text"), sorted(read_set(a.raw, "CFACTOR_ARAB").items()))
    # CAPRI's permanent crop groups and the crop -> nutrient group map (fertiliser distribution)
    write(OUT / "capri" / "PERM_NGRP.csv", ("code", "text"), list(read_set(a.raw, "PERM_NGRP").items()))
    write(OUT / "capri" / "CACT_TO_NGRP.csv", ("cact", "ngrp"), pairs("CACT_TO_NGRP"))
    # CAPRI's traded feed bulks (global/fromimpact/sets.gms FEED_TRD), in CAPRI's set order
    write(OUT / "capri" / "FEED_TRD.csv", ("code", "text"), list(read_set(a.raw, "FEED_TRD").items()))
    write(OUT / "capri" / "landTypes_to_pact.csv", ("land_type", "pact"), sorted(pairs("landTypes_to_pact")))
    write(OUT / "capri" / "cropDivGrps_mCact.csv", ("group", "mcact"), sorted(pairs("cropDivGrps_mCact")))
    # CAPRI's premium groups and their activities (policy/policy.gms psg_to_a: a scheme's rate per group reaches the
    # group's activities; the premium module)
    write(OUT / "capri" / "PSG_TO_A.csv", ("psgroup", "pact"), sorted((g.upper(), a) for g, a in pairs("PSG_TO_A")))
    write(OUT / "capri" / "MS_RU.csv", ("ms", "ru"), sorted((m, r) for m, r in pairs("Map_RR") if m in ms_ and r in ru_))
    # the data base activities and their high / low variants (sets.gms DACT_TO_PACT: DCOW = DCOL + DCOH, BULF, HEIF,
    # GRAS, the set-aside codes): Norway's rates per data activity reach the variants (policy/def_no_policy.gms l. 56-60)
    write(OUT / "capri" / "DACT_TO_PACT.csv", ("dact", "pact"), sorted(pairs("DACT_TO_PACT")))
    # the fertiliser rates per crop (fert/calc_dist_per_crop.gms): the nutrients' report rows and the rows' positions
    write(OUT / "capri" / "FNUT_TO_R.csv", ("fnut", "row"), pairs("FNUT_TO_R"))
    write(OUT / "capri" / "DIST_TO_P.csv", ("fert_dist", "distpos"), pairs("DIST_TO_P"))
    # the region hierarchy policy/policy.gms breaks the premium declarations down and re-aggregates the declared
    # premiums along (the premium module): MAP_RR (a region and its members), R_RAGG (a region and the regions it
    # belongs to, itself included), the EU aggregates with premium declarations (REGAGGP, REGEU1015), the member states
    # (MSAGG), the NUTS 1 regions (NUTS1A, SRNUTS1)
    write(OUT / "capri" / "MAP_RR.csv", ("region", "member"), sorted(pairs("Map_RR")))
    write(OUT / "capri" / "R_RAGG.csv", ("region", "aggregate"), sorted(pairs("R_RAGG")))
    # and the regions and schemes of the rural development chain (extend_rd_baseline.gms, rd_logic.gms: NUTS0, the NUTS 2
    # regions with RD money, SRNUTS2_EXT, the RD and agri-environment schemes)
    for s in ("REGAGGP", "REGEU1015", "MSAGG", "NUTS1A", "SRNUTS1", "NUTS0", "SRNUTS2", "SRNUTS2_EXT", "PSDPAY_RD",
              "PSDPAY_AE", "PSDPAY_vcs", "PSDPAY_cscs"):
        write(OUT / "capri" / f"{s}.csv", ("code", "text"), list(read_set(a.raw, s).items()))
    # the feed sets of the requirement functions and the baseline feed calibration (sets.gms; feed/req_or_man_fnc.gms,
    # baseline/fedtrm_prep.gms, feed/fedtrm_*_pw.gms, supply/aggreg.gms), in CAPRI's order; since 24 November 2026
    # (until then tuples in capri_mod/feed/equations); with the calibration's driver's (feed/fedtrm_cal_pw.gms: the
    # crop and animal activities CACT and AACT, the regions RSEU, the regional levels R_LEVL)
    for s in ("FEED", "FODDI", "FODDIS", "FeedAggr", "MNRUMI", "REQC", "REQSC", "REQMSE", "REQMSN", "REQSR", "REQSR_M",
              "REQ_FEED", "S_TACT", "A", "ACATTLE", "BULF", "CALF", "CALR", "DCOW", "HEIF", "NRUMI", "SUBENE", "REQSE",
              "fibreRichFeed", "FOUT", "IO", "FODDO", "CACT", "AACT", "RSEU", "R_LEVL"):
        write(OUT / "capri" / f"{s}.csv", ("code", "text"), list(read_set(a.raw, s).items()))
    # the sets of the year's data (capmod/load_base_data_and_trends.gms; capri_mod/projection/equations/
    # load_base_data_and_trends.py), in CAPRI's order; since 24 November 2026
    for s in ("RS", "RU", "MS", "MSALL", "DACT", "SplitActs", "FODDIO", "RESIMP", "FIX_YAI", "FIX_YAO", "IYANI", "OYANI",
              "OIYANI", "IOP", "O", "ColsRead", "RowsRead", "losfItem", "OSECO", "RSET", "GASAGG", "GAS_EMIS",
              "GHGSDEL_ROWS", "MAPP", "SCEN", "ILAB", "setfPact", "arbAct", "FNUT"):
        items = read_set(a.raw, s)
        # ColsRead = DB_COLS less some (load_base_data_and_trends.gms l. 65-80) keeps COLS's blank element: dropped
        # as from COLS above (not an item)
        items.pop("", None)
        write(OUT / "capri" / f"{s}.csv", ("code", "text"), list(items.items()))
    write(OUT / "capri" / "PACT_TO_I.csv", ("pact", "i"), pairs("PACT_TO_I"))
    # the year's biofuel, cake and milk statements and biofuel/resids.gms (load_base_data_and_trends.gms l. 713-795)
    for s in ("RMS", "SECO_BIOF", "XXBiof", "CAK", "SED", "MLK", "FATSPROT"):
        write(OUT / "capri" / f"{s}.csv", ("code", "text"), list(read_set(a.raw, s).items()))
    # the deletions before CAPRI writes sim_ini (create_sim_ini_gdx.gms l. 311-369)
    for s in ("OAGGR", "MRKBAL", "NONEND", "FERT_DIST", "FNUT_COLS", "I"):
        write(OUT / "capri" / f"{s}.csv", ("code", "text"), list(read_set(a.raw, s).items()))
    # a member state's farm balance and unit values in the accounts at producer and basic prices (income I2c;
    # reports/sol_simy.gms l. 791-799, 1891-1898, 1966-1970; capmod/inflation_and_trend_interpolation.gms l. 67-72;
    # reports/sol_market.gms l. 1325-1337): the final products, the market part's items, the market's rows
    for s in ("END", "IOE", "MARR"):
        write(OUT / "capri" / f"{s}.csv", ("code", "text"), list(read_set(a.raw, s).items()))
    write(OUT / "capri" / "O_TO_YANI.csv", ("oyani", "iyani"), pairs("O_TO_YANI"))
    # the reports' aggregates (reports/aggreg_res_data.gms l. 49-91, sol_simy.gms l. 2321-2403, welfare.gms l. 864-903;
    # capri_mod/income/eaa_aggregates.py): the product aggregates and their rows, the economic accounts' aggregates, the
    # regional aggregates, the market's member states to its regions and those to the world's regions
    for s in ("OAGG", "EAAGA", "REGAGG"):
        write(OUT / "capri" / f"{s}.csv", ("code", "text"), list(read_set(a.raw, s).items()))
    for s, cols in (("R_T_OAGG", ("oagg", "rows")), ("RMS_TO_RM", ("rms", "rm")), ("RW_TO_RM", ("rw", "rm"))):
        write(OUT / "capri" / f"{s}.csv", cols, pairs(s))
    # the requirement call's grassland and ruminant activities (feed/req_or_man_fnc.gms; capri_mod/feed/chain.py)
    for s in ("GRSACT", "RUMI"):
        write(OUT / "capri" / f"{s}.csv", ("code", "text"), list(read_set(a.raw, s).items()))
    # the methane per head's sets (envind/def_gascoeff.gms l. 115-203, sets.gms l. 3103; capri_mod/environmental/
    # equations/gascoeff.py, gases.py, capri_mod/supply/equations/digestibility.py): the climate zones and temperature
    # cells, the EU groups of the tier 1 factors, the manure management systems, the cattle activities
    for s in ("CLIMALL", "CLIM", "CLIMCELS", "CLIMCOOL", "CLIMTEMP", "CLIMWARM", "EUGR", "ManSys", "CATACT"):
        write(OUT / "capri" / f"{s}.csv", ("code", "text"), list(read_set(a.raw, s).items()))
    write(OUT / "capri" / "EUGR_TO_MS.csv", ("eugr", "region"), pairs("EUGR_TO_MS"))
    # CAPREG's aggregation after its feed and fertiliser steps (capreg/aggreg_data.gms, supply/aggreg.gms; capri_mod/
    # pipeline/capreg/equations/aggreg_data.py): the activities with several technologies, those technologies and
    # their rows, the farm balance's positions; the ruminants of fert/calc_nexport.gms
    for s in ("TACT", "T_TACT", "IOT", "FRMBAL", "MRUMI"):
        write(OUT / "capri" / f"{s}.csv", ("code", "text"), list(read_set(a.raw, s).items()))
    # the base-year fertiliser distribution's sets (fert/fert_mod.gms, fert/ferttrm_cor_tj.gms, supply/supply_model.gms
    # NUTNED_ ... fertDistCres_; capri_mod/fert/equations/ferttrm_cor_tj.py): the crop groups, the crops whose residues
    # go to the arable pool, the nutrients P and K, and the manure output of each nutrient
    # with the land types without a slack and the positions of the flows (the estimation's start values, l. 1166-1300)
    for s in ("NGRP", "noPermCact", "potPho", "landTypesNoSlak", "DISTPOS", "VEGPERM"):
        write(OUT / "capri" / f"{s}.csv", ("code", "text"), list(read_set(a.raw, s).items()))
    write(OUT / "capri" / "FOUT_T_N.csv", ("fout", "fnut"), pairs("FOUT_T_N"))
    # MITERRA's types of CAPRI's animal activities and their manure systems, for its shares and CH4 losses
    # (envind/ammo.gms with %storgrazInv% off; capri_mod/environmental/equations/ammo_ch4.py)
    for s in ("MDACT", "MACT", "ManuType", "POULTRY", "ani_Liq", "atGrazingExtra"):
        write(OUT / "capri" / f"{s}.csv", ("code", "text"), list(read_set(a.raw, s).items()))
    # the pesticide module's aggregates (sets.gms l. 4646-4655: under the 5_aggregates stage the damage function's
    # aggregates pestoAgg and the items bought pesModDis are both pesTSAgg; capri_mod/supply/equations/cal_pesti.py)
    write(OUT / "capri" / "pesTSAgg.csv", ("code", "text"), list(read_set(a.raw, "pesTSAgg").items()))
    for s, cols in (("pact_to_atModel", ("pact", "atmodel")), ("atModel_to_PACT", ("atmodel", "pact")),
                    ("manuType_to_atModel", ("manutype", "atmodel")), ("ms_to_country", ("ms", "country"))):
        write(OUT / "capri" / f"{s}.csv", cols, pairs(s))
    # the N losses of envind/ammo.gms (envind/sets_ammo.gms, envind/Miterra/sets_miterra.gms; capri_mod/environmental/
    # equations/ammo.py): MITERRA's regions and their map to CAPRI's (rs_to_reg, ammo.gms l. 1269), the regional units'
    # member states, the matter and loss sets, the leaching items, the fertiliser types, the application measures, the
    # housing, storage and application types, MITERRA's manure types of its animal types
    for s in ("reg", "allmat", "emmat", "emmat_N", "emmatNall", "emmatNH3NOx", "emmatN2O", "emmatN2", "EMTYPE", "EMIMAN",
              "NemiFact", "LFset", "ft", "ScenAppl", "ht", "stt", "ta", "ManType"):
        write(OUT / "capri" / f"{s}.csv", ("code", "text"), list(read_set(a.raw, s).items()))
    for s, cols in (("rs_to_reg", ("rs", "reg")), ("RU_MS", ("ru", "ms")), ("atModelMantype", ("atmodel", "mantype"))):
        write(OUT / "capri" / f"{s}.csv", cols, pairs(s))
    # the LULUCF block's sets (envind/lulucf_carbon_decl.gms, sets.gms; capri_mod/environmental/equations/
    # calc_lulucf_carbon.py): the IPCC land use classes, JRC's land use classes and climate zones, the land transitions
    # and their classes, the burning gases and their CRF coefficients, the soil items, the crops of the land aggregates
    for s in ("luClass", "luJRC", "climzone", "LUCpos", "LUC", "noLUC", "noLUCagr", "mainluc", "luClassMain", "luClassAgr",
              "ghgburn", "crfCarbonBurn", "soil_item", "ghgBioHisBur", "ghgsLulucf", "ghgsLulucfext"):
        write(OUT / "capri" / f"{s}.csv", ("code", "text"), list(read_set(a.raw, s).items()))
    write(OUT / "capri" / "crfLst.csv", ("code", "text"), list(read_set(a.raw, "crflst").items()))
    for s, cols in (("map_ghgburn_crfCarbonBurn", ("ghgburn", "crfcarbonburn")), ("luc_to_luClass", ("lucpos", "luclass")),
                    ("luc_from_luClass", ("lucpos", "luclass")), ("cropC_to_landAgg", ("cols", "landuseagg")),
                    ("GASrep_TO_GHGS", ("gasrep", "ghgs")), ("carbAgg_TO_GHGS", ("carbagg", "ghgs"))):
        write(OUT / "capri" / f"{s}.csv", cols, pairs(s))
    for s, cols in (("map_luClass_luJrc", ("luclass", "lujrc", "level")),
                    ("LUC_fromLU_toLU1", ("lucpos", "luclass", "luclass1"))):
        from raw_set import reference_listing
        write(OUT / "capri" / f"{s}.csv", cols,
              [(r["d0"], r["d1"], r["d2"]) for r in csv.DictReader(reference_listing(s, a.raw))])
    for s, cols in (("STOCK_TO_FUEL", ("xx", "seco_biof")), ("STOCK_TO_BY", ("xx", "byprod")),
                    ("SED_TO_CAK", ("sed", "cak")), ("PACT_TO_Y", ("pact", "o")),
                    # the welfare by product: CAPRI's activities to the market's products (reports/rep_sets.gms l.
                    # 105-122) and its outputs to them (arm/arm_sets.gms l. 683ff), as CAPRI's run built them
                    ("PACT_TO_XX", ("pact", "xx")), ("CAP_TO_TRD", ("rows", "xx"))):
        write(OUT / "capri" / f"{s}.csv", cols, pairs(s))
    # the carbon balance's sets (reports/def_cbalance.gms l. 23-130; capri_mod/environmental/equations/
    # calc_cbalance.py) and the crop residues' (envind/cropresidues.gms l. 64-96: OILS, permanentCrops; cropresidues.py):
    # the products' composition items, the amino and fatty acids, the meat and other animal products, the young
    # animals and their meat, the products standing in for others, the balance's positions, the tillage options
    for s in ("CPFA1", "CPFA2", "CPFAdigset", "AmmAcids", "FatAcids", "MEATPR", "OANIPR", "IOYANI", "cbil",
              "MitiTechTill", "OILS", "permanentCrops"):
        write(OUT / "capri" / f"{s}.csv", ("code", "text"), list(read_set(a.raw, s).items()))
    write(OUT / "capri" / "Map_prd.csv", ("default_row", "row"), pairs("Map_prd"))
    # the market's pre-solve groups (arm/arm_sets.gms l. 515-563, 679-680: every single product, a seed with its oil and
    # cake, the intermediate and top groups, land and feed energy) and the oils (OIL = OIL_DEF, l. 488), for CAPRI's
    # pre-steps (arm/simu_prestep.gms; capri_mod/market/market_prestep.py; since 5 December 2026)
    for s in ("XXGRP", "OIL", "xxOmYani"):
        write(OUT / "capri" / f"{s}.csv", ("code", "text"), list(read_set(a.raw, s).items()))
    write(OUT / "capri" / "XXGRP_XX.csv", ("grp", "xx"), pairs("XXGRP_XX"))
    write(OUT / "capri" / "IYAniToProd.csv", ("ioyani", "row"), pairs("IYAniToProd"))
    write(OUT / "capri" / "Feed_FeedAggr.csv", ("feed", "feedaggr"), pairs("Feed_FeedAggr"))
    write(OUT / "capri" / "MAACT_TO_REQM.csv", ("maact", "reqm"), pairs("MAACT_TO_REQM"))
    write(OUT / "capri" / "PACT_TO_IO.csv", ("pact", "io"), pairs("PACT_TO_IO"))
    write(OUT / "capri" / "PACT_TO_O.csv", ("pact", "o"), pairs("PACT_TO_O"))
    write(OUT / "capri" / "RM.csv", ("code", "text"), list(rm.items()))
    write(OUT / "capri" / "RMTP.csv", ("code", "text"), list(rmtp.items()))
    write(OUT / "capri" / "RM_TO_RMTP.csv", ("rm", "rmtp"), rm_to_rmtp)
    write(OUT / "capri" / "RMEU_to_RM.csv", ("rmeu", "rm"), rmeu_to_rm)
    write(DATA_DIR / "codes" / "rms.csv", ("rms",), [(r,) for r in rms])
    write(DATA_DIR / "codes" / "rms_to_rm.csv", ("rms", "rm"), rms_to_rm)
    write(OUT / "model_commodities.csv", ("code", "capri_code", "mapping_source"), comms)
    differ = [(c, cc) for c, cc, _ in comms if c != cc]
    print(f"wrote {OUT.relative_to(ROOT)}: CAPRI's sets {', '.join(f'{s} {len(d)}' for s, d in capri.items())}; "
          f"{len(acts)} model activities checked (codes/model_activities.csv, declared), "
          f"{sum(r['capri_codes'] != r['code'] for r in acts)} not CAPRI's own code; "
          f"{len(comms)} commodities, {len(differ)} not CAPRI's own code ({', '.join(f'{c}={cc}' for c, cc in differ)}); "
          f"{len(units)} regional units, all in RALL")


if __name__ == "__main__":
    main()
