"""capri-mod's own PMP terms, computed with CAPRI's recipe (supply/define_pmp_terms.gms and supply/pmp_terms/*), for a
calibration year (K61; the project lead's request of 22 October 2026: "we need our own calibration").

CAPRI star 3.0 derives its PMP terms from its econometric estimates (dat/estnlp/results.gdx, estimated around 2004) and
the calibration point's data. Steps ported here, per CAPRI region, with p_infl = 1.019 (gams/captrd.gms):

 1. group terms (forecast_group_pmp_matrix_from_estimates.gms): VB(g, g1) x sqrt(L_BAS(g)/L_Y(g) x L_BAS(g1)/L_Y(g1))
    x p_infl^(CALYEA - 2004) (CAL_YEAR below); a missing diagonal = 1/10 x rent(ARAB) / L_Y(g) where other groups have one; symmetric;
    a pair with |VB(g,g1)| >= sqrt(VB(g,g) VB(g1,g1)) raises both diagonals by 1%; stored upper-triangular in CAPRI's
    group order (CERE, CER2, OILS, OARA, FARA);
 2. activity slopes (forecast_activity_slopes.gms): VD(act) x L_BAS/L_Y x p_infl^(Y - 2004) where estimated; else
    1 / elasticity x max(revenue, costs + rent, rent) / L_Y with elasticity = CAPRI's estimate PELA(act, act, 2004) or
    CAPRI's assumed elasticity (supply/pmp_elas.gms), above 4.5 dampened to min(8, sqrt(e) + 2.5);
 2b. land-nest adjustment (forecast_activity_slopes.gms l. 103-141, crops other than grass): with M = max(revenue,
    costs + rent, rent), the slope's myopic elasticity e_b = M / (slope x L_Y) and c = p_landNestElasContrib,
    slope := slope + (1/e_b - 1/(e_b + c)) x M / L_Y. c (supply/cal_land_nests.gms l. 729, trustee land market):
    L_Y(act) / sum of the levels of the agricultural land types the activity belongs to (landTypes_to_pact over
    landTypesAgr: ARAB, ANNC, ARAC for annual crops; ARAB, ARAC for OCRO; ARAB, FRUN for permanent crops) x the sum
    of those land types' posterior own-rent elasticities, which exist for the market land types only (ARAC, FRUN).
    The posterior elasticity is the land supply calibration's (declare_calibration_models_for_land_supply.gms):
    dlevl/drent = -[inverse of the bordered Hessian ((-Q x p_landMarketScale, -1), (-1, 0))], p_landMarketScale =
    1000; elasticity = dlevl_i/drent_i x d_area_i / levl_i. At 2030 from capri-mod's port of that estimation
    (tools/build/build_land_supply_recipe.py: its Hessian over all six market land types, as CAPRI's); at 2017 from
    CAPREG's stored p_pmpQuadLandTypes on the land types with land;
 3. technology matrix (compute_technology_pmp_matrix.gms) for the crops CAPRI splits into T1 / T2 (equal shares):
    the fit's solution, Q(T1,T1) = Q(T2,T2) = a, Q(T1,T2) = b, a + b = slope, a + own = 2 (b + own) (own = the crop
    group's diagonal term), i.e. b = (slope - own) / 3; one technology T: Q(T,T) = slope;
 4. upper bound on the elasticity (impose_upper_bound_on_elasticity.gms): where revenue / (L x tf x share term x
    (Q(A,A) + own)) > 4.5, Q(A,A) = revenue / (L x tf x share term x min(8, sqrt(e) + 4.5 - sqrt(4.5))).

Data of the calibration point: L_BAS = CAPRI's 2017 levels (res_17 LEVL); at 2030 CAPRI's own calibration point
(calibration_point; since 6 December 2026): its baseline calibration of the supply models
(res_2_1730cap_after_2014_cal<CC>defaulta, dataOut at "2030", on the raw set: levels, items, duals, the member states'
unit values), the cells it does not report (the land types' levels) from the 2030 Green Deal reference
(res_2_1730greendeal_refdefaulta), and the young animals' unit values CAPRI's calibration takes from the market
model's calibrated point (p_uvagStore of baseline/data_uvag1730defaulta: capmod/inflation_and_trend_interpolation.gms
l. 40-54 sets DATA(MS, "UVAG", IOE, "Y") from it; capreg/price_yani.gms derives them in the market's calibration,
arm/prep_market.gms l. 1254); the rents by build_land_rents.rents on that point (its D_AREA, CAPRI's calibration rent
where not positive). Until 6 December 2026 the 2030 point was the reference's results alone (their fodder and young
animals' prices are not the calibration's: 89.1% of the terms within 5% against 96.2% now; KB
plans/PMP_CHECK_2026-12-06.md). At 2017: CAPREG's results (res_17), rents from D_AREA of res_17.

REGISTERED differences from CAPRI's recipe, measured against CAPRI's exported 2030 terms by
tools/check/pmp_recipe_check.py: (a) the land-nest adjustment's land-type elasticities are recomputed from CAPRI's exported
land matrix (2030: pmp_quad_landtypes_2030.parquet; 2017: capri_data/sources/raw/capri/capreg/pmp_quad_landtypes_2017.parquet), levels
and rents, not read from CAPRI's estimation (v_posterior_elasticity is not exported; the estimation makes it an exact
function of the same matrix); (b) revenue per technology is the
activity's TOOU x (1 + CAPRI's technology factor, +-20%; intens/techf.gms) - CAPRI: outputs x (1 + factor) x unit
values (until 23 October 2026 the factor was left out, so CAPRI's elasticity cap bound on T1 where the recipe's did not:
the 0.84-0.88 ratios in the estimated crops); (c) costs + rent stand in
for CAPRI's |linear objective contribution|.

Output (CAPRI codes, the format of tools/build/build_pmp_2030.py): capri_data/sources/intermediate/baseline_pmp/recipe_<Y>_quad_techn.parquet,
recipe_<Y>_quad_pact.parquet

    python tools/build/build_pmp_recipe.py --year 2030|2040|2050|2017
"""
from __future__ import annotations
import argparse, glob, math, re
from collections import defaultdict
from pathlib import Path

import pandas as pd

import functools as _ft
import sys  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from _sources_io import read_source, source_records, write_source  # noqa: E402  (capri_data/sources: Parquet)
import sys as _sys_nc  # noqa: E402
_sys_nc.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2] / "tools" / "lib"))
from _model_regions import national_code as _national_code  # noqa: E402  (TUR for Turkey's units, 4 November 2026)
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
SRC = DATA_DIR / "sources" / "intermediate" / "baseline_pmp"
#: CAPRI's PMP estimates (dat/estnlp/results.gdx: VB, VD, PELA) on the raw set
RAW_REPO, ESTNLP = "nuvolaTeam/capri-mod-raw", "capri/dat/estnlp/results"
P_INFL, EST_YEAR = 1.019, 2004
#: CAPRI's technology factors of the outputs (intens/techf.gms l. 84-85): T1 yields 20% above the mean, T2 20% below
TECH_YIELD_FACTOR = {"T1": 0.2, "T2": -0.2}
#: CALYEA of the calibration's simulation year in p_pmpInflationFactor = p_infl**(CALYEA(simulationYear) - 2004)
#: (define_pmp_terms.gms l. 38). 2030: 2030 (2040 and 2050 their own year, checked against CAPRI's terms of those
#: years by tools/check/pmp_recipe_check.py). Base year 2017: 2018, inferred from CAPRI's own CAPREG terms, not from
#: the code (simulationYear is set by the GUI): with 14 years of inflation the recipe's 2017 group terms match CAPRI's
#: within 1% in 100% of 1447 pairs, with 13 years in 3% (all off by 1/1.019); the estimated activity slopes the same.
CAL_YEAR = {2017: 2018, 2030: 2030, 2040: 2040, 2050: 2050}
GRP = {"SWHE": "CERE", "DWHE": "CERE", "RYEM": "CERE", "BARL": "CERE", "OATS": "CERE", "MAIZ": "CER2", "OCER": "CER2",
       "PARI": "CER2", "RAPE": "OILS", "SUNF": "OILS", "SOYA": "OILS", "PULS": "OARA", "POTA": "OARA", "SUGB": "OARA",
       "MAIF": "FARA", "ROOF": "FARA", "OFAR": "FARA"}
ORD = ["CERE", "CER2", "OILS", "OARA", "FARA"]
#: CAPRI's assumed own supply elasticities (supply/pmp_elas.gms; every other activity 1)
ASSUMED = {"MAIF": 4.0, "GRAE": 3.0, "GRAI": 3.0, "ISET": 20.0, "PARI": 0.2, "TEXT": 0.2, "TOBA": 0.2, "OLIV": 0.1,
           "FALL": 0.5, "VSET": 10.0, "TOMA": 0.3, "OVEG": 0.3, "APPL": 0.1, "CITR": 0.1, "OFRU": 0.1, "TAGR": 0.1,
           "TABO": 0.1, "TWIN": 0.1, "DCOH": 0.4, "DCOL": 0.4, "SHGM": 0.6, "SHGF": 0.7}
#: activities CAPRI splits into two technologies (TACT, as in its 2030 export)
TACT = {"APPL", "BARL", "CITR", "DWHE", "FALL", "MAIF", "MAIZ", "OATS", "OCER", "OFAR", "OFRU", "OLIV", "OVEG", "PARI",
        "POTA", "PULS", "RAPE", "ROOF", "RYEM", "SOYA", "SUGB", "SUNF", "SWHE", "TABO", "TAGR", "TEXT", "TOBA", "TOMA",
        "TWIN", "VSET"} - {"FALL"}
#: fallow where premiums pay it: CAPRI's premium-eligible variant T1 alone carries a term, T2 is fixed (policy/
#: calc_mtr.gms l. 765-793); elsewhere (no premium on fallow: Norway, Turkey, the Western Balkans in CAPRI's 2030 and
#: 2040 terms) fallow is split as the other activities of TACT (intens/techf.gms), region_terms decides by the data
ONE_T1 = {"FALL"}
#: activities whose product is a quota product (PACT_TO_Y with QP = COMI, SUGB)
QUOTA_ACTS = {"SUGB", "DCOL", "DCOH"}
ANIMALS = {"DCOL", "DCOH", "SCOW", "BULL", "BULH", "HEIL", "HEIH", "HEIR", "CAMF", "CAFF", "CAMR", "CAFR", "SOWS", "PIGF",
           "HENS", "POUF", "SHGM", "SHGF", "OANI"}
PERMANENT = {"APPL", "OFRU", "CITR", "TAGR", "TWIN", "OLIV", "TABO", "NURS"}
GRASS = {"GRAE", "GRAI"}
#: CAPRI's landTypes_to_pact over landTypesAgr (supply/def_supply_model_par.gms l. 106-111; sets.gms l. 2944-2990):
#: annual crops (sets.gms annualCrops) belong to ARAB, ANNC and ARAC; OCRO to ARAB and ARAC; the permanent crops
#: (cropC_to_landAgg ... FRUN) to ARAB and FRUN
ANNUAL = {"SWHE", "DWHE", "RYEM", "BARL", "OATS", "MAIZ", "OCER", "PARI", "RAPE", "SUNF", "SOYA", "PULS", "POTA",
          "SUGB", "TEXT", "TOBA", "TOMA", "OVEG", "FALL", "OOIL", "OIND", "FLOW", "ISET", "GSET", "TSET", "VSET", "MAIF",
          "ROOF", "OFAR"}
FRUN_ACTS = {"TWIN", "CITR", "OFRU", "TAGR", "TABO", "OLIV", "APPL", "NURS", "NECR"}
LAND_MRK = ["GRAS", "ARAC", "FRUN", "FORE", "ARTIF", "OLND"]
LAND_SCALE = 1000.0          # p_landMarketScale (supply/def_supply_model_par.gms l. 61)
#: the greening dual of permanent grassland in grass's linear term (supply/prep_cal.gms l. 116-131)
GREENING_PERM_GRAS = True
#: (NURS added 28 October 2026: CAPRI's 2030 terms have it in 224 regions, one technology, CAPRI's assumed elasticity 1 as
#: every activity pmp_elas.gms does not list; it was missing here, so the recipe held nurseries at their level)
ACTS = sorted(set(GRP) | set(ASSUMED) | TACT | ANIMALS | {"OOIL", "OIND", "OCRO", "FLOW", "NECR", "TOMA", "NURS"})


def _damp(e: float) -> float:
    return min(8.0, math.sqrt(e) + 2.5) if e > 4.5 else e


#: CAPRI's outputs of each activity (sets.gms PACT_TO_O l. 5187-5262), for its revenue per technology (prep_cal.gms
#: p_revenues); the model's codes as CAPRI's
PACT_TO_O = {**{a: (a, "STRA", "MANN", "MANP", "MANK") for a in ("SWHE", "DWHE", "RYEM", "BARL", "OATS", "MAIZ", "OCER",
                                                                    "PARI")},
             **{a: (a, "MANN", "MANP", "MANK") for a in ("PULS", "POTA", "SUGB", "RAPE", "SUNF", "SOYA", "OLIV", "OOIL",
                                                          "TOBA", "OIND", "TOMA", "OVEG", "APPL", "OFRU", "CITR", "TAGR",
                                                          "TABO", "TWIN", "NURS", "FLOW", "OCRO", "MAIF", "ROOF", "OFAR")},
             "TEXT": ("TEXT", "OOIL", "MANN", "MANP", "MANK"), "NECR": ("OCRO", "MANN", "MANP", "MANK"),
             "DCOL": ("COMI", "COMF", "BEEF", "YCAM", "YCAF", "MANN", "MANP", "MANK"),
             "DCOH": ("COMI", "COMF", "BEEF", "YCAM", "YCAF", "MANN", "MANP", "MANK"),
             "SCOW": ("COMF", "BEEF", "YCAM", "YCAF", "MANN", "MANP", "MANK"),
             **{a: ("BEEF", "MANN", "MANP", "MANK") for a in ("BULL", "BULH", "CAMF", "CAFF", "HEIL", "HEIH")},
             "PIGF": ("PORK", "MANN", "MANP", "MANK"), "SHGM": ("SGMI", "SGMF", "SGMT", "YLAM", "MANN", "MANP", "MANK"),
             "SHGF": ("SGMT", "MANN", "MANP", "MANK"), "HENS": ("EGGS", "YCHI", "POUM", "MANN", "MANP", "MANK"),
             "POUF": ("POUM", "MANN", "MANP", "MANK"), "OANI": ("OANI",),
             **{a: ("GRAS", "MANN", "MANP", "MANK") for a in ("GRAE", "GRAI", "GSET")},
             "CAMR": ("YBUL", "MANN", "MANP", "MANK"), "CAFR": ("YHEI", "MANN", "MANP", "MANK"),
             "HEIR": ("YCOW", "MANN", "MANP", "MANK"), "SOWS": ("YPIG", "PORK", "MANN", "MANP", "MANK"),
             **{a: ("MANN", "MANP", "MANK") for a in ("FALL", "VSET", "OSET")}}
#: the yield-dependent inputs in CAPRI's linear objective (sets.gms IobjCont = IY: inputs not produced in the sector -
#: not fertiliser, feed or young animals - without water, ICHI and mitiI; CIREST and IGEN, IPHA)
#: Plant protection is not among them in CAPRI's runs (PEST_DISAGG on: sets.gms CIREST l. 3344-3346 leaves PLAP out; the
#: pesticide model prices it). Checked: |D_OBJC| in CAPRI's 2017 results = these inputs x UVAP without PLAP (DE12 barley
#: 381.3, soybeans 640.0, fodder roots 864.0)
IY = ("CAOF", "SEED", "REPM", "REPB", "ELEC", "EGAS", "EFUL", "ELUB", "IRRO", "WATR", "INPO", "SERI", "IPHA")
#: CAPRI's technology factors of the inputs (intens/techf.gms l. 92-99): +-25%, plant protection +-40%, water 0
TECH_INPUT_FACTOR = {"T1": 0.25, "T2": -0.25}
TECH_INPUT_SPECIAL = {"PLAP": {"T1": 0.40, "T2": -0.40}, "WATR": {"T1": 0.0, "T2": 0.0}}


def levels_2017() -> dict:
    """CAPRI's 2017 results per region (CAPREG's DATA2 of res_17<CC> at 'Y', from the raw set): every item of the
    activities and land rows, and the member states' unit values of outputs (UVAG) and inputs (UVAP), keyed (column,
    row); GAMS's Eps as 0, NA left out; the labels the dumps' reader took (upper-case codes). Until 9 December 2026 read
    from the gdxdump listings res_17*.txt under capri_sources/capreg: where they were missing the builder got nothing
    and fell back on its assumed elasticities without a word (the same records and values from the raw set, checked).
    The regions are CAPRI's eight-letter codes and Turkey's national row 'TUR' (sets.gms RMSSUP; its member state's
    unit values, region_terms' msdat through _model_regions.national_code): until 9 December 2026 the eight letters
    alone, so Turkey's crops had no unit values, took TOOU as revenue without costs and without the technologies'
    yield factors, and its capped terms came out about 12% below CAPREG's (MAIF 0.88, OFAR 0.85; KNOWN_ISSUES K274)."""
    from raw_set import country_sources, symbol
    out = defaultdict(dict)
    code, reg = re.compile(r"[A-Z0-9_]+"), re.compile(r"[A-Z]{2}[0-9A-Z]{6}|TUR")
    for src in country_sources("results/capreg/res_17<CC>"):
        t = symbol(src, "DATA2", columns=["d1", "d2", "d3", "d4", "value"])
        t = t[(t.d4 == "Y") & t.value.notna()]
        for r, c, i, v in zip(t.d1, t.d2, t.d3, t.value):
            if reg.fullmatch(r) and code.fullmatch(c) and code.fullmatch(i):
                out[r].setdefault((c, i), float(v))
    if not out:
        raise SystemExit("no CAPREG DATA2 record at 'Y' on the raw set (results/capreg/res_17<CC>)")
    return out


def calibration_point(year: int) -> tuple:
    """({CAPRI region: {(column, row): value}}, {CAPRI region: {land type: rent}}) of CAPRI's calibration point of the
    supply models at `year` (the module's docstring), from the raw set."""
    import sys as _sys
    from huggingface_hub import HfApi, hf_hub_download
    _sys.path.insert(0, str(ROOT / "tools" / "build"))
    import build_land_rents as LR
    sy = f"17{str(year)[2:]}"
    get = lambda path: pd.read_parquet(hf_hub_download(RAW_REPO, path, repo_type="dataset"))  # noqa: E731
    runs = sorted(f.path.split("/")[-1] for f in HfApi().list_repo_tree(RAW_REPO, repo_type="dataset",
                                                                       path_in_repo="capri/results/capmod")
                  if re.fullmatch(rf"res_2_{sy}cap_after_2014_cal[A-Z]+defaulta", f.path.split("/")[-1]))
    if not runs:
        raise SystemExit(f"no calibration run of {year} on the raw set (capri/results/capmod/res_2_{sy}cap_after_2014_cal*)")
    out = defaultdict(dict)
    for run in runs:
        d = get(f"capri/results/capmod/{run}/dataOut.parquet")
        for r in d[(d.d2 == "") & (d.d5 == str(year))].itertuples():
            out[r.d1][(r.d3, r.d4)] = float(r.value)
    d = get(f"capri/results/capmod/res_2_{sy}greendeal_refdefaulta/dataOut.parquet")
    for r in d[(d.d2 == "") & (d.d5 == str(year))].itertuples():
        out[r.d1].setdefault((r.d3, r.d4), float(r.value))
    young = set(pd.read_csv(DATA_DIR / "codes" / "capri" / "OYANI.csv", dtype=str).code)
    st = get(f"capri/results/baseline/data_uvag{sy}defaulta/p_uvagStore.parquet")
    for r in st[st.d2.isin(young) & (st.special.fillna("") == "")].itertuples():
        out[r.d1][("UVAG", r.d2)] = float(r.value)
    av = {c: {k: v for k, v in dd.items() if k[1] in ("D_AREA", "LEVL", "TOOU", "PRME")} for c, dd in out.items()}
    rent = {c: {t: v[0] for t, v in dd.items()} for c, dd in LR.rents(av).items()}
    print(f"calibration point {year}: {len(runs)} calibration runs, {len(out)} regions", flush=True)
    return out, rent


def pela_2004() -> dict:
    """CAPRI's estimated own-price elasticities at its estimates' year (PELA(r, a, a, 2004) of dat/estnlp/results.gdx,
    p_pelaEst in define_pmp_terms.gms): the fallback slope's elasticity where an activity has no estimated slope. From
    the raw set nuvolaTeam/capri-mod-raw (capri/dat/estnlp/results/PELA.parquet: d1 region, d2 and d3 the activities,
    d4 the year; the project lead's upload of 6 December 2026); records with a GAMS special value left out, as the
    gdxdump's reader before. Until 6 December 2026 a gdxdump under capri_sources, which was lost; the builder then
    read none without a word and the rebuild of 4 December took CAPRI's assumed elasticities (KNOWN_ISSUES K262)."""
    from huggingface_hub import hf_hub_download
    d = pd.read_parquet(hf_hub_download(RAW_REPO, f"{ESTNLP}/PELA.parquet", repo_type="dataset"))
    d = d[(d.d2 == d.d3) & (d.d4 == str(EST_YEAR)) & (d.special.fillna("") == "")]
    out = {(r.d1, r.d2): float(r.value) for r in d.itertuples()}
    if not out:
        raise SystemExit(f"no PELA(r, a, a, {EST_YEAR}) record in {RAW_REPO}/{ESTNLP}/PELA.parquet")
    return out


_RENTS = {}


def rents(year: int, dat: dict, region: str) -> dict:
    """Rent per land type (ARAC, FRUN, GRAS), EUR/ha, positive: CAPRI's calibration rents per CAPRI region
    (tools/build/build_land_rents.py --year: the reported D_AREA, CAPRI's rule of cal_land_nests.gms l. 204-226 where it is
    not positive; before 23 October 2026 non-positive cells were left out here, and 2017 grassland had none)."""
    if year not in _RENTS:                    # 2030: set by main from the calibration point
        f = DATA_DIR / "sources" / "intermediate" / "capri_land_rents" / f"land_rents_capri_{year}.parquet"
        tab = defaultdict(dict)
        for r in read_source(f).itertuples():
            tab[r.capri_region][r.land_type] = float(r.rent_eur_ha)
        _RENTS[year] = tab
    return dict(_RENTS[year].get(region, {}))


def land_quad(year: int) -> dict:
    """CAPRI's p_pmpQuadLandTypes per CAPRI region at the calibration point."""
    f = (DATA_DIR / "sources" / "raw" / "capri" / "capreg" / "pmp_quad_landtypes_2017.parquet" if year == 2017
         else SRC / f"pmp_quad_landtypes_{year}.parquet")
    out = defaultdict(dict)
    for r in read_source(f).itertuples():
        out[r.region][(r.landtype1, r.landtype2)] = float(r.value)
    return out


def land_elasticities(Q: dict, ydat: dict) -> dict:
    """Own-rent elasticities of CAPRI's market land types (v_posterior_elasticity(lt, lt)), from the bordered Hessian
    of the land owner's problem (declare_calibration_models_for_land_supply.gms: e_Hes, e_iHes, e_dlevl_dr,
    e_posterior_elasticity), on the land types with land and a matrix row."""
    import numpy as np
    lts = [t for t in LAND_MRK if float(ydat.get((t, "LEVL"), 0.0) or 0.0) > 0 and Q.get((t, t), 0.0) > 0]
    n = len(lts)
    if n == 0:
        return {}
    H = np.zeros((n + 1, n + 1))
    for i, a in enumerate(lts):
        for j, b in enumerate(lts):
            H[i, j] = -Q.get((a, b), Q.get((b, a), 0.0)) * LAND_SCALE
        H[i, n] = H[n, i] = -1.0
    try:
        iH = np.linalg.inv(H)
    except np.linalg.LinAlgError:
        return {}
    out = {}
    for i, a in enumerate(lts):
        rent = abs(float(ydat.get((a, "D_AREA"), 0.0) or 0.0))
        out[a] = -iH[i, i] * rent / float(ydat[(a, "LEVL")])
    return out


def land_nest_contrib(a: str, ydat: dict, ela: dict) -> float:
    """p_landNestElasContrib(act) (supply/cal_land_nests.gms l. 729, trustee land market)."""
    L = lambda x: float(ydat.get((x, "LEVL"), 0.0) or 0.0)
    if a in GRASS or a in ANIMALS:
        return 0.0
    annc = L("ANNC") or sum(L(x) for x in ANNUAL)
    lv = {"ARAB": L("ARAB"), "ANNC": annc, "ARAC": L("ARAC"), "FRUN": L("FRUN")}
    types = ["ARAB"] + (["FRUN"] if a in FRUN_ACTS else (["ANNC", "ARAC"] if a in ANNUAL else ["ARAC"]))
    den = sum(lv[t] for t in types)
    if den <= 0:
        return 0.0
    return L(a) / den * sum(ela.get(t, 0.0) for t in types)


def _tech(a: str, tact=TACT, one=ONE_T1):
    """[(technology, area share)] of an activity (intens/techf.gms: TACT 50/50; fallow's T1 alone carries a term where
    premiums pay it, region_terms' tact and one)."""
    if a in tact:
        return [("T1", 0.5), ("T2", 0.5)]
    return [("T1", 1.0)] if a in one else [("T", 1.0)]


def revenue_cost(a: str, ydat: dict, msdat: dict, tact=TACT, one=ONE_T1) -> dict:
    """{technology: (revenue, cost)} per unit of the activity, EUR: CAPRI's p_revenues (prep_cal.gms l. 166-170: each
    output x (1 + p_technFact(O, A)) x the member state's UVAG x 0.001) and its linear objective's costs
    (capmod/define_objc.gms l. 42-44: each yield-dependent input x (1 + p_technFact(I, A)) x the member state's UVAP x
    0.001; UVAG where the data has no UVAP). Missing outputs or inputs count zero."""
    out = {}
    for A, _ in _tech(a, tact, one):
        fo = TECH_YIELD_FACTOR.get(A, 0.0) if a in tact else 0.0
        rev = sum(float(ydat.get((a, o), 0.0) or 0.0) * (1.0 + fo) * float(msdat.get(("UVAG", o), 0.0) or 0.0)
                  for o in PACT_TO_O.get(a, (a,))) * 0.001
        cost = 0.0
        for i in IY:
            q_ = float(ydat.get((a, i), 0.0) or 0.0)
            if not q_:
                continue
            fi = (TECH_INPUT_SPECIAL.get(i, TECH_INPUT_FACTOR).get(A, 0.0)) if a in tact else 0.0
            pr = msdat.get(("UVAP", i))
            pr = float(pr if pr is not None else msdat.get(("UVAG", i), 0.0) or 0.0)
            cost += q_ * (1.0 + fi) * pr * 0.001
        out[A] = (rev, cost)
    return out


_RENT_COEF = {}


def rent_coefficients() -> tuple:
    """CAPRI's land rent function's coefficients (p_landRentIntercept, p_landRentCoefToou, p_landRentCoefPrme: the
    regression of FADN land rents on revenue and premiums, supply/cal_land_nests.gms l. 166-175), from sim_ini_21730 on
    the raw set (the same values pol_input/ghg/carbcali_*.gms states: 0, 0.084295555, 0.700023526)."""
    if not _RENT_COEF:
        from raw_set import records
        for k in ("p_landRentIntercept", "p_landRentCoefToou", "p_landRentCoefPrme"):
            _RENT_COEF[k] = float(records("results/simini/sim_ini_21730", k)[0][-1])
    return _RENT_COEF["p_landRentIntercept"], _RENT_COEF["p_landRentCoefToou"], _RENT_COEF["p_landRentCoefPrme"]


def pmp_step_rents(ydat: dict) -> dict:
    """The land rents CAPRI's PMP step sees in CAPMOD's calibration of the supply models (supply/cal_land_nests.gms l.
    176-232, before prep_cal.gms's PMP terms), per land type, EUR/ha:

        data(r, lt, "toou", "y") = SUM(landTypes_to_pact(lt, mcact), SUM(o, data(r, mcact, o, "y") x UVAG(o) x
                                   data(r, mcact, "levl", "y") x 0.001)) / data(r, lt, "levl", "y")       (l. 184-187)
        data(r, lt, "prme", "y") = SUM(landTypes_to_pact(lt, mcact), PRME x LEVL) / data(r, lt, "levl", "y")  (l. 189-191)
        data(r, landTypesTot, "d_area", "y") $ (NOT d_area AND levl)
          = MAX(p_landRentIntercept + p_landRentCoefToou x toou + p_landRentCoefPrme x prme, prme x 1.25)   (l. 205-209)
        GRAS = [UAAR's rent x L(UAAR) - SUM(the other agricultural market types' rent x level)] / L(GRAS)    (l. 215-221)
        GRAS $ (GRAS le 0) = MIN(1, toou(GRAS) x 0.2)                                                        (l. 224-228)

    with each activity's TOOU of the calibration point as its revenue (the same sum of its outputs at the unit values),
    ARAC the arable activities but the permanent crops (cropC_to_landAgg, sets.gms l. 2951-2958), FRUN the permanent
    crops, GRAS the grassland, UAAR all. CAPRI computes them only where no rent is set yet: the calibration point's data
    carry none (the trend projection's DATA has no land rents), so in every region. Until 9 December 2026 the recipe
    took the rents CAPRI's calibration run reports (its D_AREA, the duals at its solution): they differ from these where
    the land supply's calibration is not exact (NL41's arable rent 32% below what CAPRI's PMP terms carry); CAPRI's
    filled group diagonals give the rent of this function back in 63 of 64 regions within 1% (38 within 0.1%)."""
    i0, ct, cp = rent_coefficients()
    L = lambda a: float(ydat.get((a, "LEVL"), 0.0) or 0.0)
    crops = [a for a in ACTS if a not in ANIMALS and L(a) > 0]
    groups = {"ARAC": [a for a in crops if a not in GRASS and a not in FRUN_ACTS],
              "FRUN": [a for a in crops if a in FRUN_ACTS], "GRAS": [a for a in crops if a in GRASS], "UAAR": crops}

    def mean(acts, item):
        lv = sum(L(a) for a in acts)
        return (sum(float(ydat.get((a, item), 0.0) or 0.0) * L(a) for a in acts) / lv) if lv > 0 else 0.0

    out, lev = {}, {}
    for lt, acts in groups.items():
        lev[lt] = sum(L(a) for a in acts)
        if lev[lt] > 0:
            t_, p_ = mean(acts, "TOOU"), mean(acts, "PRME")
            out[lt] = max(i0 + ct * t_ + cp * p_, 1.25 * p_)
    if lev["GRAS"] > 0 and out.get("UAAR"):
        g = (out["UAAR"] * lev["UAAR"] - sum(out.get(t, 0.0) * lev[t] for t in ("ARAC", "FRUN"))) / lev["GRAS"]
        out["GRAS"] = g if g > 0 else min(1.0, 0.2 * mean(groups["GRAS"], "TOOU"))
    return out


#: {CAPRI region: {land type: posterior own elasticity}} of the land supply estimation's port (main, at 2030)
POSTERIOR_ELA: dict = {}


def region_terms(c: str, Y: int, bas: dict, ydat: dict, vb: dict, vd: dict, pela: dict, lq: dict | None = None,
                 land_nest: bool = True, msdat: dict | None = None):
    """(techn rows, pact rows) of one CAPRI region."""
    msdat = msdat or {}
    L = lambda a: float(ydat.get((a, "LEVL"), 0.0) or 0.0)
    Lb = lambda a: float(bas.get((a, "LEVL"), 0.0) or 0.0)
    infl = P_INFL ** (CAL_YEAR[Y] - EST_YEAR)
    rent = rents(Y, ydat, c)
    # DATA(ARAB, "d_area", "Y") as CAPRI's PMP terms see it: the arable and permanent land types' rents weighted by
    # their levels (cal_land_nests.gms l. 238-243, Trustee land on, as in CAPRI's calibration runs: their META). The
    # land supply calibration's 1% experiment on it (l. 977) is in the $else branch of %Trustee_land% (l. 757-1028), so
    # it does not run there: until 9 December 2026 the recipe multiplied by 0.99 (read on 6 December without that
    # $else); CAPRI's own filled group diagonals (0.1 x the rent / L(group)) give the unscaled rent in 64 regions
    # (median ratio 1.0000), and the group diagonals within 1% rose from 93.0% to 98.0%. Where ARAC and FRUN have no
    # level, the reported arable D_AREA, else ARAC's rent
    # (CAPMOD's calibration of the supply models; at the base year the recipe meets CAPREG's terms with the reported
    # arable D_AREA and without the greening term below: 99.7% within 5%, 97.6% with them)
    capmod_cal = Y != 2017
    if capmod_cal:                      # the rents of CAPRI's PMP step (pmp_step_rents), not its reported duals
        rent = {**rent, **{k: v for k, v in pmp_step_rents(ydat).items() if k in ("ARAC", "FRUN", "GRAS")}}
    _wl = L("ARAC") + L("FRUN")
    if capmod_cal and _wl > 0 and (rent.get("ARAC") or rent.get("FRUN")):
        arab_rent = (rent.get("ARAC", 0.0) * L("ARAC") + rent.get("FRUN", 0.0) * L("FRUN")) / _wl
    else:
        _da = ydat.get(("ARAB", "D_AREA"))
        arab_rent = abs(float(_da)) if _da is not None and abs(float(_da)) > 0 else rent.get("ARAC", 0.0)
    # 1. group terms
    LY = {g: sum(L(a) for a in GRP if GRP[a] == g) for g in ORD}
    LB = {g: sum(Lb(a) for a in GRP if GRP[a] == g) for g in ORD}
    P = {}
    for (g, g1), v in vb.get(c, {}).items():
        if LY.get(g, 0) > 0 and LY.get(g1, 0) > 0 and LB.get(g, 0) > 0 and LB.get(g1, 0) > 0:
            P[(g, g1)] = v * math.sqrt(LB[g] / LY[g] * LB[g1] / LY[g1]) * infl
    if any(P.get((g, g), 0) for g in ORD):
        for g in ORD:
            if not P.get((g, g)) and LY.get(g, 0) > 0:
                P[(g, g)] = 0.1 * arab_rent / LY[g]
    for (g, g1) in list(P):
        if g != g1 and (g1, g) not in P:
            P[(g1, g)] = P[(g, g1)]
    P = {(g, g1): v for (g, g1), v in P.items() if ORD.index(g) <= ORD.index(g1)}
    bad = [(g, g1) for (g, g1), v in P.items() if g != g1 and abs(v) >= math.sqrt(max(P.get((g, g), 0), 0) * max(P.get((g1, g1), 0), 0))]
    for g, g1 in bad:
        P[(g, g)] = P.get((g, g), 0) * 1.01
        P[(g1, g1)] = P.get((g1, g1), 0) * 1.01
    # 2.-4. activities
    # the share term's denominators: CAPRI's DATA(ARAB, "LEVL") and DATA(GRAS, "LEVL") of the calibration point
    # (impose_upper_bound_on_elasticity.gms); the sums of the activities where the data has no row
    arab_lev = L("ARAB") or (sum(L(a) for a in GRP) + sum(L(a) for a in ("TEXT", "TOBA", "OIND", "OCRO", "FLOW", "NURS",
                                                                           "TOMA", "OVEG", "OOIL", "VSET", "FALL", "NECR")))
    gras_lev = L("GRAS") or (L("GRAE") + L("GRAI"))
    # the land types' posterior own elasticities: at 2030 those of the port of CAPRI's land supply estimation
    # (build_land_supply_recipe.py; 11 December 2026), at 2017 the ones CAPREG's stored terms give
    ela = (POSTERIOR_ELA.get(c) or land_elasticities(lq or {}, ydat)) if land_nest else {}
    # fallow's technologies: T1 alone where premiums pay fallow at the calibration point (its PRME; CAPRI's condition is
    # a premium group of FALL in p_premDataE, policy/calc_mtr.gms l. 765-771), else TACT's two
    fall_paid = float(ydat.get(("FALL", "PRME"), 0.0) or 0.0) > 0
    tact, one = (TACT, ONE_T1) if fall_paid else (TACT | ONE_T1, set())
    rows = []
    for a in ACTS:
        La = L(a)
        if La <= 0:
            continue
        # the market land type whose rent prep_cal.gms subtracts (landTypes_to_pact; cropC_to_landAgg: the permanent
        # crops and the new energy crops NECR on FRUN, sets.gms l. 2951-2958)
        lt = "GRAS" if a in GRASS else ("FRUN" if a in FRUN_ACTS else (None if a in ANIMALS else "ARAC"))
        # the land rent CAPRI subtracts in the linear objective (prep_cal.gms l. 127-142: the market land type's
        # d_area at that step); at the base year the activity's own D_AREA in CAPREG's results is minus that rent
        # (checked on 2017's grassland); in CAPMOD's calibration the land type's rent of CAPRI's rent function
        # (pmp_step_rents; until 9 December 2026 the activity's reported dual there too: GRAE within 1% 92.2% -> 96.7%)
        _dact = ydat.get((a, "D_AREA"))
        if lt and _dact is not None and float(_dact) < 0 and not capmod_cal:
            r_ = -float(_dact)
        else:
            r_ = rent.get(lt, 0.0) if lt else 0.0
        # the rent term of the fallback slope (forecast_activity_slopes.gms l. 88-97): DATA(ARAB, "d_area") for the
        # crops but grass, DATA(GRAS, "d_area") for grass, none for the animals
        r_slope = (rent.get("GRAS", 0.0) if a in GRASS else (0.0 if a in ANIMALS else arab_rent))
        rc = revenue_cost(a, ydat, msdat, tact, one)
        if not any(v[0] or v[1] for v in rc.values()):
            rv = float(ydat.get((a, "TOOU"), 0.0) or 0.0)       # no outputs or inputs in the data: CAPRI's TOOU
            rc = {A: (rv, 0.0) for A in rc}
        rev = sum(rc[A][0] * sh for A, sh in _tech(a, tact, one))          # the activity's mean revenue
        # MR = sum over technologies of the share x max(0, |p_linObjeCont|, rent, p_revenues) (l. 88-97), with
        # p_linObjeCont = - costs - the land rent, for grass + |DATA(ARAB, d_area) - DATA(GRAS, d_area)|, the greening
        # dual of permanent grassland (prep_cal.gms l. 116-131, where permanent grassland is a greening measure)
        green = abs(arab_rent - rent.get("GRAS", 0.0)) if (a in GRASS and GREENING_PERM_GRAS and capmod_cal) else 0.0
        p = sum(sh * max(0.0, abs(-(rc[A][1] + r_) + green), r_slope, rc[A][0]) for A, sh in _tech(a, tact, one))
        # activities producing a quota product (QP = COMI, SUGB; sets.gms l. 5614) lose their estimates
        # (forecast_activity_slopes.gms l. 1-2: pact_to_y(qact, QP)) and take the assumed elasticity
        quota = a in QUOTA_ACTS
        if (c, a) in vd and Lb(a) > 0 and not quota:
            slope = vd[(c, a)] * Lb(a) / La * infl
        else:
            e = _damp(ASSUMED.get(a, 1.0) if quota else pela.get((c, a), ASSUMED.get(a, 1.0)))
            if p <= 0 or e <= 0:
                continue
            slope = p / (e * La)
        # 2b. land-nest adjustment (forecast_activity_slopes.gms l. 103-141; not grass)
        cn = land_nest_contrib(a, ydat, ela) if ela else 0.0
        if cn > 0 and p > 0 and slope > 0:
            eb = p / (slope * La)
            slope += (1.0 / eb - 1.0 / (eb + cn)) * p / La
        g = GRP.get(a)
        own = P.get((g, g), 0.0) if g else 0.0
        if a in GRASS:
            st = 1.0 - 0.2 * math.sqrt(La / gras_lev) if gras_lev > 0 else 1.0
        elif a not in ANIMALS and arab_lev > 0 and a not in PERMANENT:
            st = 1.0 - 0.2 * math.sqrt(min(La / arab_lev, 1.0))
        else:
            st = 1.0
        if a in tact:
            b = (slope - own) / 3.0
            q = {("T1", "T1"): slope - b, ("T2", "T2"): slope - b, ("T1", "T2"): b, ("T2", "T1"): b}
            tf = 0.5
            for A in ("T1", "T2"):
                # each technology's own revenue (prep_cal.gms p_revenues: outputs x (1 + p_technFact(O, A)) x unit
                # values; intens/techf.gms: T1 +20%, T2 -20%, area shares 0.5 / 0.5)
                rev_a = rc[A][0]
                denom = La * tf * st * (q[(A, A)] + own)
                te = rev_a / denom if denom > 0 and rev_a > 0 else 0.0
                if te > 4.5:
                    q[(A, A)] = rev_a / (La * tf * st * min(8.0, math.sqrt(te) + 4.5 - math.sqrt(4.5)))
        else:
            tk = "T1" if a in one else "T"
            q = {(tk, tk): slope}
            rev_t = rc[tk][0] if tk in rc else rev
            denom = La * st * (slope + own)
            te = rev_t / denom if denom > 0 and rev_t > 0 else 0.0
            if te > 4.5:
                q[(tk, tk)] = rev_t / (La * st * min(8.0, math.sqrt(te) + 4.5 - math.sqrt(4.5)))
        rows += [(c, a, t1, t2, v) for (t1, t2), v in q.items()]
    return rows, [(c, g, g1, v) for (g, g1), v in P.items()]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, choices=(2017, 2030, 2040, 2050), default=2030)
    ap.add_argument("--no-land-nest", action="store_true", help="leave out the land-nest adjustment (step 2b)")
    a = ap.parse_args()
    Y = a.year
    vb = defaultdict(dict)
    for r in read_source(SRC / "estnlp_vb.parquet").itertuples():
        vb[r.region][(r.group1, r.group2)] = float(r.level)
    vd = {(r.region, r.activity): float(r.level) for r in read_source(SRC / "estnlp_vd.parquet").itertuples()}
    pela = pela_2004()
    bas = levels_2017()
    if Y == 2017:
        ydat = bas
    else:
        ydat, _RENTS[Y] = calibration_point(Y)
    regions = sorted(c for c in set(ydat) if c[4:] == "0000" or c.endswith("000000"))
    lq = land_quad(Y)
    if Y != 2017:
        # the posterior own elasticities of capri-mod's land supply estimation (tools/build/build_land_supply_recipe.py,
        # the port of CAPRI's, cal_land_nests.gms l. 286-757); CAPRI's p_landNestElasContrib takes its own estimation's
        # v_posterior_elasticity (l. 729), which its stored terms do not give back where a market land type has no
        # land (MT, EL23, EL24, IT92: their Hessian keeps that land type's estimated terms, deleted before storing).
        # At 2017 CAPREG's stored terms (land_quad) as before
        for r in read_source(SRC / f"recipe_{Y}_land_posterior_ela.parquet").itertuples():
            if r.landtype1 == r.landtype2:
                POSTERIOR_ELA.setdefault(r.region, {})[r.landtype1] = float(r.value)
    tech, pact = [], []
    for c in regions:
        t_, p_ = region_terms(c, Y, bas.get(c, {}), ydat.get(c, {}), vb, vd, pela, lq.get(c, {}), not a.no_land_nest,
                              ydat.get(_national_code(c), {}))
        tech += t_
        pact += p_
    write_source(pd.DataFrame(tech, columns=["region", "activity", "tech1", "tech2", "value"]),
                 SRC / f"recipe_{Y}_quad_techn.parquet", index=False)
    write_source(pd.DataFrame(pact, columns=["region", "group1", "group2", "value"]),
                 SRC / f"recipe_{Y}_quad_pact.parquet", index=False)
    print(f"recipe {Y}: {len(tech)} technology terms, {len(pact)} group terms, {len({r[0] for r in tech})} CAPRI regions")


if __name__ == "__main__":
    main()
