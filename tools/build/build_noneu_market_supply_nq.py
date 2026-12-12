"""CAPRI's market supply functions of the regions outside the EU (arm/market_model.gms ProdNQ_, l. 1529-1572): the
normalised-quadratic supply of every non-EU CAPRI market region, own and cross-price terms, from CAPRI's own terms
(market audit, programme step D: "non-EU supply in CAPRI's NQ form", KNOWN_ISSUES K54-3).

ProdNQ_: v_prodQuant(RMS, x) = p_cnstNQSupp + sum_y p_hessNQSupp(RMS, x, y) x v_prodPrice(RMS, y) / v_prodPrice(RMS,
"INPE") (+ the feed-bulk price terms, which CAPRI's 2030 Hessian does not carry for any region). The change from the
calibration point is sum_y h_xy x (the change of y's producer price) / INPE. The producer price is the market price
times CAPRI's relative margin plus the support per tonne (PPri_, l. 3046-3060: PSEi + PSEd + AREP x (1 - DECP), all
fixed in a simulation), so the change of y's producer price is (PPRI0_y - support_y) x (y's market price ratio - 1)
and each term is written as h_xy x (PPRI0_y - support_y) / INPE: kt per unit change of y's market price ratio, the
form of the EU's other oils and fish (build_eu_market_supply_nq.py) and of the market supply Hessian. CAPRI's 2030
market data carry support only for Switzerland (PSEd on 25 products at CAL); until 13 November 2026 the builder
took none (K146), so Switzerland's terms were too large by PPRI0 / (PPRI0 - PSEd), soya's 1.83 times. The rent
columns (TCRP, FODFAL, FRUN) are the land's change itself (rent = producer price + PSEd, rentFromProdpriceLand_),
raw milk's price is the dairy block's own (ProcMargM_: "for MILK there is no PPRI_ equ", l. 1094) and FEDE the feed
energy balance's: no support taken off there.
INPE is the price of the non-agricultural good in 2030 (1.2772 in every region, CAPRI's 2030 market dump, as
build_eu_market_supply_nq.py takes it); it does not move in a simulation.

Columns kept: the prices the model has for the region: its market products (the bilateral market's product map,
build_bilateral_market.MODEL), raw milk (the region's dairy block, capri_mod/market/dairy.py) and the rents of the land
inputs of CAPRI's market land use (TCRP land for temporary crops, FRUN for permanent crops, FODFAL fodder and fallow:
xx1Land, arm/arm_sets.gms l. 140-150), under their own codes, the land market's (build_land_market below; since
4 November 2026, before held at calibration). The young animals carry only a placeholder own term (1) in CAPRI's
export, no cross terms. Rows: every model market product, raw milk and the land types (their land demand, the rows'
sign turned as arm/market1.gms l. 593 does with supremaMrk on: the Hessian's rows were netputs); the FEDE row and the
young animals are left out. The feed energy price FEDE (CAPRI's
FeedBal_, market audit M3) is a column with model code FEDE and its CAPRI price at CAL from
tools/build/build_feed_energy.py (arm/market1.gms l. 406: not in Data_CAL's export); until 29 October 2026 held, written
with h_ratio 0.

The Hessian is completed as CAPRI's market model completes it on loading (tools/lib/_capri_nq.py, arm/market1.gms
l. 539-574): tiny cross terms deleted, products without ProdNQ_ deleted (for the regions with supply models in CAPRI,
here Norway, the UK, Turkey and the Western Balkans, also FPRI, FENI, FEDE), and made symmetric (the export stores
each cross term once, under one of the two products).

For the UK, Turkey and the Western Balkans CAPRI's supply is its supply models' (RMSSUP), the market's function being
recalibrated to them each iteration; the model has no supply models there (a registered difference), so their
function stays at CAPRI's calibration point, as for the regions without supply models.

Sources: CAPRI's NQ supply Hessian at the calibration point (elas_2_1730defaulta.csv: p_hessNQSupp at CAL), the
regions' producer prices and production there (data_market_1730defaulta.csv: Data_CAL PPRI, PROD at CAL), the 2030
price of the non-agricultural good (markmarket_greendeal_1730et_base_1717.txt: PPRI INPE 2030), CAPRI's market
regions (capri_data/codes/rms_to_rm.csv) and the model's trade regions (the market's grouping step,
tools/lib/_market_regions.py).

Output: capri_data/2017/market/noneu_market_supply_nq.csv
    trade_region, rms, x, y, capri_x, capri_y, h, ppri_y, inpe, h_ratio      (x, y model codes; y empty: held)
capri_data/2017/market/noneu_market_prod.csv, the production of each row's product at CAPRI's calibration point (Data_CAL
PROD at CAL), for CAPRI's fixings of the small production cells (arm/set_start_val.gms l. 140-141;
capri_mod/market/equations/set_start_val.py V_prodQuant_fixed), with rmssup 1 for CAPRI's regions with supply models
(whose supply-model products CAPRI re-bounds every loop, arm/simu_calibration_to_supply.gms l. 395-410); the land types
are not products (xx1Land), left out:
    trade_region, rms, capri_x, x, prod_kt, rmssup
and the land market (build_land_market): capri_data/2017/market/noneu_land_market.csv, noneu_land_mnl.csv

    python tools/build/build_noneu_market_supply_nq.py [--year 2030 | 2017 | 2040 | 2050]

The year (--year, KNOWN_ISSUES K253): 2030 (the default) as above, the four files written to the baseline's year
folder under the year's name (capri_data/baselines/capri_greendeal_ref/1730/market/noneu_market_supply_nq_2030.csv,
noneu_market_prod_2030.csv, noneu_land_market_2030.csv, noneu_land_mnl_2030.csv; capri_data/2017/market/ without the
year until 5 December 2026); 2017, the base year, as CAPRI's ex-post mode calibrates its market (its calibration point
at Data_CAL "BAS", arm/load_cal.gms l. 170-245), to capri_data/2017/market/*_2017.csv: the Hessian of CAPRI's 2030
calibration (the project lead's choice (b); tools/lib/_calibration.py), the producer prices, support and production at
Data_CAL "BAS", FEDE at "BAS" (build_feed_energy.py --year 2017), INPE of CAPRI's ex-post market solution
(market_base_1717: 1); the check against p_elasSupp is the 2030 calibration's at its own point, so for 2017 the
terms' elasticities at the base point are reported, not checked. The land market at 2017: build_land_market's docstring.
2040 and 2050 as 2030, each from its own calibration (elas_2_1740defaulta and data_market_1740defaulta at "CAL", INPE of
its market solution markmarket_greendeal_1740et_base_1717 at 2040; likewise 1750) into baselines/capri_greendeal_ref/
1740 and 1750; their land market's point: build_land_market's docstring.
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from raw_set import ExportListing  # noqa: E402  (CAPRI's exports as listings of the raw set's files)
from _sources_io import read_source, source_records, write_source  # noqa: E402  (capri_data/sources: Parquet)
from _calibration import DATA_COL, MARKET_DUMP, data_market_file, elas_file  # noqa: E402  (a year's calibration point and terms)

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT))
sys.path[:0] = [str(ROOT / "tools" / _d) for _d in ("lib", "build", "run", "check")]
from capri_mod.csvio import read_csv, to_csv  # noqa: E402

from _capri_nq import read_supply_hessian  # noqa: E402

RMS_TO_RM = DATA_DIR / "codes" / "rms_to_rm.csv"
UNITS = DATA_DIR / "sources" / "intermediate" / "capri_res" / "gd2030_endotech_ini_nbalance.parquet"


def outputs(year: int) -> dict:
    """The year's output files (the year's market folder, each name with _<year>; K253) and its FEDE input."""
    sys.path.insert(0, str(ROOT))
    from capri_mod.data.inputs import year_dir
    d = year_dir(DATA_DIR, year) / "market"
    return {k: d / f"{k}_{year}.csv" for k in ("noneu_market_supply_nq", "noneu_market_prod", "noneu_land_market",
                                               "noneu_land_mnl", "noneu_feed_energy")}
#: CAPRI's land types of the MNL land supply (luEla, arm/arm_sets.gms) and the market's agricultural ones (luAgrMrk)
LU_ELA = ("FORE", "ARTIF", "OLND", "TCRP", "FODFAL", "FRUN")
LU_AGR_MRK = ("TCRP", "FODFAL", "FRUN")
#: CAPRI's EU market regions (trade blocks): their member states' supply is the supply models'
EU_RM = ("A_EU_WEST", "A_EU_EAST", "EU27yr19")


def num(s: str) -> float:
    s = s.rstrip(",").strip()
    return 0.0 if s.lower() in ("eps", "na", "undf", "") else float(s)


def read_param(path: Path, name: str, pat: re.Pattern, keep) -> list:
    out, cur = [], None
    with open(path, encoding="latin-1") as fh:
        for line in fh:
            if line.startswith("Parameter"):
                cur = line.split("(")[0].split()[1]
                continue
            if cur != name or not line.startswith("'"):
                continue
            m = pat.match(line)
            if m and keep(m):
                out.append(m.groups())
    return out


def main():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--year", type=int, default=2030, choices=sorted(DATA_COL))
    year = ap.parse_args().year
    F = outputs(year)
    OUT, PROD_OUT, FEED_ENERGY = F["noneu_market_supply_nq"], F["noneu_market_prod"], F["noneu_feed_energy"]
    ELAS, DUMP, col = ExportListing(f"{elas_file(year)}.csv"), ExportListing(f"{MARKET_DUMP[year]}.txt"), DATA_COL[year]
    DATA = ExportListing(f"{data_market_file(year)}.csv")
    from _market_regions import model_region  # the market's grouping step (tools/lib/_market_regions.py)
    from build_bilateral_market import CAPRI as CAPRI_TO_MODEL       # CAPRI product -> model commodity
    to_model = dict(CAPRI_TO_MODEL)
    to_model["MILK"] = "MILK"                                        # raw milk: the region's dairy block
    # CAPRI's land types in ProdNQ_ (xx1Land: land demand as rows, rents as columns; the market's land block,
    # LndSupplyEqualsDemand_ and rentFromProdpriceLand_, the market land block): kept under their own codes
    LAND = ("TCRP", "FODFAL", "FRUN")
    to_model.update({x: x for x in LAND})
    rm_of = dict(read_csv(RMS_TO_RM)[["rms", "rm"]].itertuples(index=False))
    noneu = {r for r, m in rm_of.items() if m not in EU_RM}

    # CAPRI's regions with supply models (RMSSUP) outside the EU: the countries of its supply-model units in the Green
    # Deal 2030 run (Norway, the UK, Turkey, the Western Balkans; Turkey's units TR..., its market region TUR)
    ctry = {str(u)[:2] for u in read_source(UNITS)["region"].unique()}
    rmssup = {r for r in noneu if (r.endswith("000000") and r[:2] in ctry) or (r == "TUR" and "TR" in ctry)}
    hess = read_supply_hessian(ELAS, lambda r: r in noneu, rmssup)
    terms = sorted((r, x, y, h) for (r, x, y), h in hess.items() if x in to_model and y != "INPE")
    ep = re.compile(r"^'([^']*)'\.'([^']*)'\.'([^']*)'\.'CAL'\s+(\S+)")
    elas = {(r, x, y): num(v) for r, x, y, v in read_param(ELAS, "p_elasSupp", ep, lambda m: m.group(1) in noneu)}
    stored = {(r, x, y) for r, x, y, _ in read_param(ELAS, "p_hessNQSupp", ep, lambda m: m.group(1) in noneu)}
    dp = re.compile(r"^'([^']*)'\.'(PPRI|PROD|PSEI|PSED|AREP|DECP)'\.'([^']*)'\.'" + col + r"'\s+(\S+)", re.I)
    data = {(r, it.upper(), p): num(v) for r, it, p, v in read_param(DATA, "Data_CAL", dp, lambda m: m.group(1) in noneu)}

    def support(r, y):
        """CAPRI's support per tonne in the producer price (PPri_): PSEi + PSEd + AREP x (1 - DECP)."""
        return (data.get((r, "PSEI", y), 0.0) + data.get((r, "PSED", y), 0.0)
                + data.get((r, "AREP", y), 0.0) * (1.0 - data.get((r, "DECP", y), 0.0)))
    inpe = {}
    p3 = re.compile(r"^'([^']+)'\.''\.'PPRI'\.'INPE'\.'" + str(year) + r"'\s+(\S+)")
    with open(DUMP, encoding="latin-1") as fh:
        for line in fh:
            if "'PPRI'.'INPE'" in line:
                m = p3.match(line)
                if m:
                    inpe[m.group(1)] = num(m.group(2))

    # the feed energy price FEDE of the regions with CAPRI's feed energy balance (FeedBal_, audit M3;
    # tools/build/build_feed_energy.py: arm/market1.gms l. 406, not in Data_CAL's export)
    fede = {}
    if FEED_ENERGY.exists():
        fede = {t.rms: float(t.fede_price) for t in read_csv(FEED_ENERGY).itertuples(index=False)}
    rows, missing = [], set()
    held = defaultdict(float)
    for r, x, y, h in terms:
        if not inpe.get(r):
            missing.add((r, f"INPE {year}"))
            continue
        p = data.get((r, "PPRI", y), 0.0) if y != "FEDE" else fede.get(r, 0.0)
        if not p:
            # a price CAPRI's calibration data does not carry for the region (FEDE: the feed energy balance's
            # shadow price; young animals priced at RM level): such a column is held, its term not usable
            held[y] += 0.0
            rows.append((model_region(rm_of[r]), r, to_model[x], "", x, y, h, 0.0, 0.0, inpe[r], 0.0))
            continue
        ym = to_model.get(y, "") if y != "FEDE" else "FEDE"
        if x in LAND:
            # the land rows are input demands: CAPRI turns their sign on loading (arm/market1.gms l. 593, supremaMrk on;
            # the Hessian's rows were netputs in the elasticity calibration), after making the Hessian symmetric
            h = -h
        sp = support(r, y) if (y not in LAND and y not in ("FEDE", "MILK")) else 0.0
        rows.append((model_region(rm_of[r]), r, to_model[x], ym, x, y, h, p, sp, inpe[r], h * (p - sp) / inpe[r]))
        if not ym:
            held[y] += abs(h * (p - sp) / inpe[r])
    if missing:
        raise SystemExit(f"no CAPRI {year} INPE for {sorted(missing)[:10]}")
    out = pd.DataFrame(rows, columns=["trade_region", "rms", "x", "y", "capri_x", "capri_y", "h", "ppri_y", "support_y",
                                      "inpe", "h_ratio"]).sort_values(["trade_region", "rms", "x", "capri_y"])
    to_csv(out, OUT, index=False)
    # the production of each row's product at the calibration point: CAPRI's fixings of the small production cells
    # (arm/set_start_val.gms l. 140-141, V_prodQuant_fixed); the land types (xx1Land) are inputs, not in XX
    prod = out[~out.capri_x.isin(LAND)][["trade_region", "rms", "capri_x", "x"]].drop_duplicates()
    prod["prod_kt"] = [data.get((r, "PROD", x), 0.0) for r, x in zip(prod.rms, prod.capri_x)]
    prod["rmssup"] = prod.rms.isin(rmssup).astype(int)
    to_csv(prod.sort_values(["trade_region", "rms", "capri_x"]), PROD_OUT, index=False)

    # checks: the terms give CAPRI's p_elasSupp at the calibration point (h x PPRI_y / INPE / PROD_x, CAPRI's elasticity
    # definition); at the base year the terms' elasticities at the base point are reported (ratio to the 2030 ones)
    worst, n, ratio = 0.0, 0, []
    for t in out.itertuples(index=False):
        if (t.rms, t.capri_x, t.capri_y) not in stored:
            continue                                       # a term completed from its transpose (_capri_nq step 3)
        e = elas.get((t.rms, t.capri_x, t.capri_y))
        q = data.get((t.rms, "PROD", t.capri_x), 0.0)
        if e is None or not q > 0 or not t.ppri_y:
            continue
        n += 1
        worst = max(worst, abs(t.h * t.ppri_y / t.inpe / q - e) / max(abs(e), 1e-3))   # at the producer price
        if e:
            ratio.append(t.h * t.ppri_y / t.inpe / q / e)
    used = out[out.y != ""]
    print(f"wrote {OUT.relative_to(ROOT)}: {len(out)} terms, {out.rms.nunique()} CAPRI regions, "
          f"{out.trade_region.nunique()} trade regions; {len(used)} on model prices "
          f"({int((used.x == used.y).sum())} own-price, {int((used.x != used.y).sum())} cross)")
    if year != 2017:
        print(f"  the {year} calibration's p_elasSupp reproduced on {n} terms: worst relative deviation {worst:.2e}")
    else:
        ratio.sort()
        print(f"  the terms' elasticities at the base point over the 2030 calibration's p_elasSupp, {len(ratio)} terms: "
              f"median {ratio[len(ratio) // 2]:.3f}, 5-95% {ratio[len(ratio) // 20]:.3f} to {ratio[-1 - len(ratio) // 20]:.3f}")
    print(f"wrote {PROD_OUT.relative_to(ROOT)}: {len(prod)} production cells, {int((prod.prod_kt <= 0.1).sum())} at or "
          f"below 0.1 kt")
    tot = float(out.h_ratio.abs().sum())
    print("  held at calibration (no model price): " + ", ".join(
        f"{y} {v / tot:.2%}" for y, v in sorted(held.items(), key=lambda kv: -kv[1]) if v > 0)
          + f"; without a CAPRI price: {sorted(y for y, v in held.items() if v == 0.0)}")
    build_land_market(data, rm_of, noneu - rmssup, model_region, year, F["noneu_land_market"], F["noneu_land_mnl"], DUMP)


def build_land_market(data: dict, rm_of: dict, regions: set, model_region, year: int, LAND_OUT: Path, MNL_OUT: Path,
                      DUMP: Path) -> None:
    """CAPRI's market land block per non-EU market region without supply models (arm/market_model.gms l. 1696-1790,
    supremaMrk on): the MNL land supply of the six land types out of ARTO - INLW (LandSupplyMNL_; in a simulation its
    asymmetric form NumeraireLand_ / LandSupplyRatio_, the same function when no LEVL_1 commitment area is given, as
    here: p_useSymmetricMNL has no records in sim_ini_21730), with the constants v_aLU fixed at p_aLU "CUR"
    (capmod/set_start_val.gms l. 236) and the rents of FORE, ARTIF, OLND fixed (v_rentPerHa bounds); the rents of the
    agricultural types TCRP, FODFAL, FRUN free, each equal to the land's producer price (rentFromProdpriceLand_; no
    PSEd on land in the data), with supply equal to the land demand of ProdNQ_ (LndSupplyEqualsDemand_).

    Sources: the year's market calibration (elas_2_17<YY>defaulta: p_aLU and p_bLu at "CAL", equal to sim_ini_21730's
    "CUR" for 2030), the point it is calibrated at (the year's sim_ini where on the raw set: v_land, v_rentPerHa, DATA
    ARTO and INLW LEVL CUR; else the market data's point at "CAL" with the fixed rents, the forest, artificial and other
    land and ARTO and INLW of CAPRI's market solution of the year: the comment in the code) and the market data
    (Data_CAL PROD and PPRI of the land types). Checks: the MNL reproduces v_land at v_rentPerHa, the agricultural
    land equals PROD at CAL and the rents PPRI at CAL plus PSEd (the land types' or LAND's, arm/prep_market.gms
    l. 134: Switzerland's 1116.43 EUR/ha). In the change form the model uses, PSEd drops out (a constant).

    Outputs: noneu_land_market_<year>.csv (trade_region, rms, lu, land_kha, rent, alu, endogenous, avail_kha) and
    noneu_land_mnl_<year>.csv (rms, lu, lu1, b: p_bLu "CUR", per EUR/ha).

    The base year (2017): the point is CAPRI's ex-post market solution (market_base_1717: each land type's LEVL and rent
    D_AREA at 2017, ARTO and INLW LEVL), checked as above against Data_CAL "BAS" (the agricultural land against PROD,
    the free rents against PPRI + PSEd); p_bLu the 2030 calibration's (choice (b)) and the same rents free. The
    constants are re-fitted at that point in CAPRI's own form, alu = log(land / avail) - sum_lu1 p_bLu x rent
    (arm/trim_elas.gms l. 432, the start of CAPRI's land calibration, which its fit keeps when the MNL reproduces the
    shares, FODFAL's constant fixed there, l. 435): CAPRI's ex-post constants (its sim_ini at the base year) are in no
    file in hand, and the 2030 constants would not reproduce the 2017 land at the 2017 rents. The model's choice
    (KNOWN_ISSUES K253)."""
    import numpy as np
    from raw_set import ReferenceDir, raw_sources, symbol
    from paths import capri_year_code
    # the MNL's terms of the year's market calibration (arm/trim_elas.gms: p_aLU and p_bLu at "CAL", the values
    # capmod/set_start_val.gms l. 236 fixes v_aLU at; sim_ini_21730's p_aLU and p_bLu "CUR" equal those of
    # elas_2_1730defaulta at "CAL" to the last digit, checked 12 December 2026); the base year takes the 2030 ones
    calibration = f"results/arm/{elas_file(year)}"
    alu, blu = symbol(calibration, "p_aLU"), symbol(calibration, "p_bLu")
    A = {(t.d1, t.d2): float(t.value) for t in alu[alu.d3 == "CAL"].itertuples(index=False)}
    B = {(t.d1, t.d2, t.d3): float(t.value) for t in blu[blu.d4 == "CAL"].itertuples(index=False)}
    rms_all = sorted({r for r, _ in A} & regions)
    # the support to land (PSEd), the land types' own or else LAND's (arm/prep_market.gms l. 134-135)
    pse = {(r, p): v for (r, it, p), v in data.items() if it == "PSED" and p in ("LAND",) + LU_ELA}
    # the point the MNL is calibrated at, in three cases. (1) Where the year's sim_ini is on the raw set (sim_ini_21730
    # for 2030): its v_land and v_rentPerHa (lower != upper a free rent) and DATA ARTO and INLW LEVL at "CUR". (2) The
    # base year: CAPRI's ex-post market solution (market_base_1717: LEVL and rent D_AREA at 2017, ARTO and INLW LEVL),
    # the base year's point by construction. (3) Otherwise (2040, 2050: sim_ini_21740 and _21750 are not on the raw
    # set): the calibration point of the market data, the agricultural types' land PROD and rent PPRI + PSEd at "CAL"
    # (their rents free, luAgrMrk, arm/set_start_val.gms l. 601-602), with the rents of FORE, ARTIF and OLND fixed at
    # D_AREA (foreOlndArtif, l. 603 and 607: no carbon tax on land use change in CAPRI's reference), their land and
    # ARTO and INLW from CAPRI's market solution of the year (its market dump). Built that way for 2030 the point
    # gives sim_ini's to 5e-10 and the 2040 and 2050 MNL reproduces it to 1e-8 (12 December 2026); the market
    # solution's own rents are 2e-5 off the calibration point at 2040 (the reference run's solution, not its start).
    # A LEVL_1 commitment area would make the asymmetric MNL differ from the symmetric one (no such record in any).
    simini = f"results/simini/sim_ini_2{capri_year_code(year)}"
    if year != 2017 and f"capri/{simini}" in raw_sources():
        sim = ReferenceDir(simini)
        vl = read_csv(sim / "v_land.csv.gz", keep_default_na=False)
        vr = read_csv(sim / "v_rentPerHa.csv.gz", keep_default_na=False)
        D = read_csv(sim / "DATA.csv.gz", keep_default_na=False, usecols=["d0", "d1", "d2", "d3", "value"])
        D = D[(D.d3 == "CUR") & D.d2.isin(("LEVL", "LEVL_1")) & D.d1.isin(LU_ELA + ("ARTO", "INLW"))]
        if any(t.d2 == "LEVL_1" and float(t.value) for t in D.itertuples(index=False)):
            raise SystemExit("LEVL_1 commitment areas in DATA: the asymmetric MNL differs from the symmetric one")
        lev = {(t.d0, t.d1): float(t.value) for t in D.itertuples(index=False) if t.d2 == "LEVL"}
        L = {(t.d0, t.d1): float(t.level) for t in vl.itertuples(index=False)}
        Rt = {(t.d0, t.d1): (float(t.level), float(t.lower) != float(t.upper)) for t in vr.itertuples(index=False)}
        point = f"v_rentPerHa and v_land of {sim.source.split('/')[-1]}"
    else:
        pat = re.compile(r"^'([^']+)'\.''\.'(" + "|".join(LU_ELA + ("ARTO", "INLW")) + r")'\.'(LEVL|LEVL_1|D_AREA)'\.'"
                         + str(year) + r"'\s+(\S+)")
        pt = {}
        with open(DUMP, encoding="latin-1") as fh:
            for line in fh:
                m = pat.match(line)
                if m and m.group(1) in regions:
                    pt[(m.group(1), m.group(2), m.group(3))] = num(m.group(4))
        if any(it == "LEVL_1" and v for (_, _, it), v in pt.items()):
            raise SystemExit("LEVL_1 commitment areas in the market solution: the asymmetric MNL differs from the "
                             "symmetric one")
        lev = {(r, u): v for (r, u, it), v in pt.items() if it == "LEVL"}
        L = {(r, u): v for (r, u), v in lev.items() if u in LU_ELA}
        Rt = {(r, u): (pt.get((r, u, "D_AREA"), 0.0), u in LU_AGR_MRK) for r in rms_all for u in LU_ELA}
        point = f"D_AREA and LEVL {year} of {DUMP.name}"
        if year != 2017:
            for r in rms_all:
                for u in LU_AGR_MRK:
                    if (r, u) in L:
                        L[(r, u)] = data.get((r, "PROD", u), 0.0)
                        Rt[(r, u)] = (data.get((r, "PPRI", u), 0.0) + pse.get((r, u), pse.get((r, "LAND"), 0.0)), True)
            point = (f"the agricultural types' PROD and PPRI + PSEd at {DATA_COL[year]}, the others' D_AREA and LEVL "
                     f"{year} of {DUMP.name}")
    if year == 2017:
        # the base year: the 2030 calibration's land types, each with land at the base year, the constants re-fitted
        A30, A = A, {}
        for (r, u) in sorted(A30):
            avail = lev.get((r, "ARTO"), 0.0) - lev.get((r, "INLW"), 0.0)
            if r not in rms_all or not L.get((r, u), 0.0) > 0 or not avail > 0:
                continue
            # arm/trim_elas.gms l. 432: v_aLU = log(p_luSh) - sum_lu1 v_bLu x p_price
            A[(r, u)] = float(np.log(L[(r, u)] / avail) - sum(B.get((r, u, u1), 0.0) * Rt[(r, u1)][0] for u1 in LU_ELA))
        lost = sorted(k for k in A30 if k[0] in rms_all and k not in A)
        new = sorted(k for k in L if k[0] in rms_all and L[k] > 0 and k not in A30)
        print(f"  the base year's land types: {len(A)} ({len(lost)} of the 2030 ones without land at {year}: {lost[:6]}; "
              f"{len(new)} with land at {year} outside the 2030 calibration: {new[:6]})")
    rows, mnl, worst_l, worst_d, worst_p = [], [], 0.0, 0.0, 0.0
    for r in rms_all:
        lus = [u for u in LU_ELA if (r, u) in A]
        avail = lev.get((r, "ARTO"), 0.0) - lev.get((r, "INLW"), 0.0)
        rent = np.array([Rt.get((r, u), (0.0, False))[0] for u in lus])
        b = np.array([[B.get((r, u, u1), 0.0) for u1 in lus] for u in lus])
        z = np.array([A[(r, u)] for u in lus]) + b @ rent
        sh = np.exp(z - z.max())
        land = avail * sh / sh.sum()
        for i, u in enumerate(lus):
            l0 = L.get((r, u), 0.0)
            worst_l = max(worst_l, abs(land[i] - l0) / max(l0, 1.0))
            free = Rt.get((r, u), (0.0, False))[1]
            if free:
                worst_d = max(worst_d, abs(data.get((r, "PROD", u), 0.0) - l0) / max(l0, 1.0))
                ps = pse.get((r, u), pse.get((r, "LAND"), 0.0))
                # rentFromProdpriceLand_: rent = producer price + PSEd
                worst_p = max(worst_p, abs(data.get((r, "PPRI", u), 0.0) + ps - rent[i]) / max(abs(rent[i]), 1.0))
            rows.append((model_region(rm_of[r]), r, u, l0, rent[i], A[(r, u)], int(free), avail))
            for j, u1 in enumerate(lus):
                if b[i, j]:
                    mnl.append((r, u, u1, b[i, j]))
    out = pd.DataFrame(rows, columns=["trade_region", "rms", "lu", "land_kha", "rent", "alu", "endogenous", "avail_kha"])
    to_csv(out.sort_values(["trade_region", "rms", "lu"]), LAND_OUT, index=False)
    to_csv(pd.DataFrame(mnl, columns=["rms", "lu", "lu1", "b"]).sort_values(["rms", "lu", "lu1"]), MNL_OUT, index=False)
    print(f"wrote {LAND_OUT.relative_to(ROOT)}: {len(rms_all)} CAPRI regions, {int(out.endogenous.sum())} free rents; "
          f"{MNL_OUT.relative_to(ROOT)}: {len(mnl)} terms")
    print(f"  MNL at {point}: worst relative deviation of the land {worst_l:.2e}; agricultural "
          f"land against PROD at {DATA_COL[year]} {worst_d:.2e}; rents against PPRI + PSEd at {DATA_COL[year]} {worst_p:.2e}")
    if max(worst_l, worst_d, worst_p) > 1e-6:
        raise SystemExit("the land market does not reproduce CAPRI's calibration point")


if __name__ == "__main__":
    main()
