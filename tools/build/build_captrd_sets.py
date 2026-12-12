"""CAPTRD's sets of estimated series and product groups, as mapping CSVs for CAPTRD-MOD.

CAPTRD defines its own sets in gams/captrd/sets_captrd.gms (CAPRI star 3.0) on top of CAPRI's global sets
(gams/sets.gms). The global ones are taken from CAPRI's own instantiation, exported from a CAPMOD file
(capri_sources/reference/sets/<tag>, tools/build/build_capri_sets_reference.py); the CAPTRD ones are transcribed below with their
line numbers.

Caveat: the global sets come from a CAPMOD run (sim_ini_21730.gdx). sets.gms is shared by CAPTRD and CAPMOD, but
a compile-time switch that differs between the two tasks could change a set; the coverage test against CAPTRD's own
results (capri_mod/pipeline/tests/test_captrd_sets.py) is the check.

Output: capri_data/pipeline/captrd/sets/<name>.csv (one column per dimension: d0, d1).

    python tools/build/build_captrd_sets.py [--ref capri_sources/reference/sets/simini_21730]
"""
from __future__ import annotations

import sys
import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)


def _REFERENCE():
    """capri_sources/reference or $CAPRI_REFERENCE (tools/lib/paths.py)."""
    import sys as _s
    _s.path.insert(0, str(ROOT / "tools" / "lib"))
    from paths import REFERENCE
    return REFERENCE
OUT = DATA_DIR / "pipeline" / "captrd" / "sets"

# --- sets_captrd.gms, transcribed -----------------------------------------------------------------------------------
GRPC = ["CERE", "OILS", "INDU", "VEGE", "FRUI", "FARA"]                                    # l. 208-214
CROPC_TO_G = {"CERE": ["SWHE", "DWHE", "RYEM", "BARL", "OATS", "MAIZ", "OCER"],             # l. 216-224
              "OILS": ["RAPE", "SUNF", "SOYA", "OOIL"], "INDU": ["TEXT", "TOBA", "OIND"],
              "VEGE": ["TOMA", "OVEG"], "FRUI": ["APPL", "OFRU"], "FARA": ["MAIF", "ROOF", "OFAR"]}
GRPR = ["CERE", "OILS", "INDU", "VEGE", "FRUI", "FORA", "MEAS"]                             # l. 232-240
ROWS_TO_G = {"CERE": ["SWHE", "DWHE", "RYEM", "BARL", "OATS", "MAIZ", "OCER"],              # l. 242-251
             "OILS": ["RAPE", "SUNF", "SOYA", "OOIL"], "INDU": ["TOBA", "TEXT", "OIND"],
             "VEGE": ["TOMA", "OVEG"], "FRUI": ["APPL", "CITR", "TAGR", "OFRU"],
             "FORA": ["MAIF", "ROOF", "OFAR", "GRAS"], "MEAS": ["BEEF", "PORK", "POUM", "SGMT"]}
REQST = ["ENNE", "CRPR", "FILG", "FICT", "FISM", "FISF"]                                     # l. 456
# S_ColsEst, l. 385-420: literal members, then the global sets MPACT, LandUseARTO, GRPC, MRKBALE; OSET removed
S_COLS_LITERAL = ["UAAR", "ARTO", "GROF", "QUTS", "MAPR", "UVAG", "UVAD", "EAAG", "PRCY", "FATS", "PROT", "CSSP",
                  "EXPE", "INHA", "DOMM", "NTRD", "LU", "LOSF", "NAGR", "SECG", "CTAX", "PRCI", "PRCB", "PRCBY",
                  "N_CAL", "N_PRO", "N_FAT", "foodSh"]
S_COLS_SETS = ["MPACT", "LandUseARTO"]
# CAPTRD's own MrkBalE (sets_captrd.gms l. 292-294), not the CAPMOD one of sets.gms l. 5271 (8 positions)
MRKBALE = ["GROF", "IMPT", "EXPT", "FEDM", "SEDF", "SEDM", "INDM", "PRCM", "BIOF", "HCOM", "LOSF", "LOSM", "MAPR", "INTP"]
# REQSC (the nutrient contents, sets.gms l. 2133) is not a member: captrd.gms l. 833-838 adds it only while deleting the
# annual data of the series not estimated (S_ColsEst(REQSC) = YES, the deletion, = NO), so their annual data are kept but
# they get no statistics (prep_data_for_estimation.gms l. 209); the port adds REQSC at that step (prepare.py)
# S_RowsEst, l. 422-460: the global sets O, SECO, SECO_BIOF, FUEL_ROWS, MLKSECO, IYANI, FEED, then literals and GRPR;
# minus FOUT (l. 454); plus REQST (l. 458); minus the outputs no activity produces (l. 459, PACT_TO_O)
S_ROWS_SETS = ["O", "SECO", "SECO_BIOF", "FUEL_ROWS", "MLKSECO", "IYANI", "FEED"]
S_ROWS_LITERAL = ["FENI", "FPRI", "HFCS", "LEVL", "TOOU", "YDAYS", "DAYS", "HERD", "DAILY", "SLGW",
                  "LABO", "LABN", "LABH", "LABT", "LABF", "LABP", "NONS", "INCE"]
NO_YIELD_DROP_LITERAL = ["PARI", "MAIF", "ROOF", "POTA", "SUGB", "PULS", "TOBA", "TAGR", "TEXT", "DCOL", "DCOH",
                         "SOWS", "HENS", "OOIL", "GRAE", "GRAI"]                              # l. 465-467 (+ CERE, OILS)
FIX_YIELD = ["OCRO", "OOIL", "OANI"]                                                         # l. 472
# clean_tiny.gms (capri_mod/pipeline/captrd/clean_tiny.py): the columns that are zero or at least p_tiny (ColsTiny,
# l. 474-476), the rows that are zero or at least p_tinyR (RowsTiny, l. 478-479), the columns with zero fodder entries
# where a fodder LEVL becomes zero (ColsTinyFodd, l. 481-484: these four and MAACT)
COLS_TINY = MRKBALE + ["DOMM"]
ROWS_TINY = ["LEVL"]
COLS_TINY_FODD_LITERAL = ["GROF", "FEDM", "DOMM", "EAAG"]

# --- the data preparation (capri_mod/pipeline/captrd/prepare.py) ----------------------------------------------------
# captrd.gms l. 418-478: the columns and rows loaded from CAPREG's time series, every DB_COLS / DB_ROWS member but these
COLS_LOAD_MINUS_SETS = ["NBIL", "MFIND_COLS", "ARMPRICE_SET", "MARKET_BALPOS", "FEO_ITEMS_COLS", "FEOGA_COLS",
                        "ADD_MARKET_COLS", "GHGS_ROWS", "FRM_COLS", "SET_ACT_AGG", "SLGT_COLS", "EMIS_COLS"]
COLS_LOAD_MINUS = ["EAAS", "EAAT", "CSSP", "TARS", "TARV", "UVAI", "UVAE", "MODU", "QUTI", "QUTE", "AVAILA", "Impact",
                   "ImpactGwp"]
COLS_LOAD_PLUS = ["HOLD"]                                                                    # l. 444, after the removals
ROWS_LOAD_MINUS_SETS = ["GHGS", "GHGS_DEL", "EAAGA_ROWS", "FEO_ITEMS_ROWS", "NBIL_COLS", "OAGG", "D_DUALS",
                        "ADD_LABOUR_ROWS", "Frm_ROWS", "REPORT_ROWS", "GAS_EMIS"]
ROWS_LOAD_MINUS = ["DIFR", "LLEV", "VCOF", "FLOOR", "PMPT", "FERT", "PRMC", "PRMT", "INTR", "ENTI", "CC_S", "FEEDS",
                   "RESTI", "Impact", "ImpactHa", "AVAILA", "NETMAN", "NETMAN2", "WHEA"]
# sets_captrd.gms l. 184: CAPTRD adds the EU-13 aggregate to the market aggregates of the supply regions
RMAGGSUP_PLUS = ["EU013000"]
# sets_captrd.gms: the extended market balance positions (MrkBaleE, l. 297-305; GAMS reads MrkBalee as the same name),
# the domestic use positions (DOMPOS, l. 318-320), the female breeding animals (breedAct, l. 334), the meats (MEAT, l. 274)
MRKBALEE = MRKBALE + ["EAAG", "EXPD", "DOMM", "NTRD", "NAGR", "SECG"]
DOMPOS = ["FEDM", "SEDM", "SEDF", "INDM", "PRCM", "BIOF", "HCOM", "LOSM", "LOSF"]
BREEDACT = ["DCOL", "DCOH", "SCOW", "SHGM", "SOWS", "HENS"]
MEAT = ["BEEF", "POUM", "PORK", "SGMT"]
# the oilseeds as outputs (Oseeds, l. 262-266), the trade positions estimated (tradeEst, l. 314-316) and the sugar beet
# positions shifted with GROF (ShiftSugbPos, l. 323-325), for adjust_to_biof_supports.gms and adjust_trade_supports.gms
OSEEDS = ["RAPE", "SUNF", "SOYA"]
TRADEEST = ["IMPT", "EXPT", "NTRD"]
SHIFTSUGBPOS = ["FEDM", "SEDM", "INDM", "HCOM", "LOSM", "EAAG"]
# the estimation's equations (equations.gms): the labour rows (ROWS_LAB, l. 252-259), the milk components (MLKCNT,
# l. 330), the low- to high-yield activities (LO_TO_HI, SplitActsLo, l. 376-377); ex_endofodderUse (l. 382-383) is
# emptied, so not written
ROWS_LAB = ["LABO", "LABN", "LABH", "LABT", "LABF", "LABP"]
MLKCNT = ["FATS", "PROT"]
LO_TO_HI = [("GRAE", "GRAI"), ("BULL", "BULH"), ("HEIL", "HEIH"), ("DCOL", "DCOH")]
SPLITACTSLO = ["DCOL", "BULL", "HEIL", "GRAE"]
BULF = ["BULL", "BULH"]                                                                      # l. 341 (Dailyup_)
# the reporting (aggreg_and_report.gms; capri_mod/pipeline/captrd/aggreg_report.py): ActAggT, CAPTRD's activity
# aggregates (l. 353-362: these four, then reports/aggreg_sets.gms's ActAgg), and CAPTRD's links added to P_T_ActAgg
# (l. 367-374: the literal pairs, then the reverse pair of every (MPACT, ActAggT) link)
ACTAGGT_LITERAL = ["DCOW", "CATO", "PIGS", "SHGT"]
P_T_ACTAGG_CAPTRD = ([(a, "CATO") for a in ["SCOW", "BULH", "BULL", "HEIH", "HEIL", "HEIR", "CAMF", "CAFF", "CAMR",
                                             "CAFR"]]
                     + [("DCOH", "DCOW"), ("DCOL", "DCOW"), ("PIGL00", "PIGS"), ("PIGS", "PIGL00")])
# the bounds of the estimation (fix_est.gms; capri_mod/pipeline/captrd/estimate_bounds.py)
COWSACT = ["DCOL", "DCOH", "SCOW"]                                                            # l. 332
REQSTE = ["ENNE", "CRPR"]                                                                     # l. 451
CROPS_MAX_YIELDS_LITERAL = ["MAIF", "POTA", "SUGB", "ROOF", "GRAE", "GRAI", "OFAR", "TOBA", "CITR", "TAGR", "APPL",
                            "TWIN", "OLIV", "OVEG", "OFRU", "TEXT", "TABO"]                   # l. 461-463 (+ CERE)
AACT365 = ["DCOW", "DCOL", "DCOH", "SCOW", "SOWS", "SHGM", "HENS"]                            # l. 466
# CAPRI's global sets the preparation reads, as instantiated (copied from the reference export): MS is sets.rmssup
# (sets_captrd.gms l. 54-56), NT2 the alias of SRNUTS2 (l. 69)
GLOBAL_1D = {"ms": "RMSSUP", "srnuts1": "SRNUTS1", "srnuts2": "SRNUTS2", "urbannuts": "urbanNUTS", "secom": "SECOM",
             "landusearto": "LandUseARTO", "quotas": "QUOTAS", "bio_cols": "Bio_Cols", "biorepcols": "bioRepCols",
             "seco_biof": "SECO_BIOF", "mpact": "MPACT", "maact": "MAACT", "iyani": "IYANI", "fix_yai": "FIX_YAI",
             "reqsc": "REQSC", "ncnc": "NCNC", "fout": "FOUT", "oyani_rows": "OYANI_ROWS", "mcact": "MCACT",
             "cact": "CACT", "seco": "SECO", "o": "O", "feed": "FEED", "aact": "AACT", "oyani": "OYANI",
             # load_coco1_data.gms
             "corfeedlosf": "corFeedLosf", "cropo": "CROPO", "domm_set": "DOMM", "splitacts": "SplitActs",
             "dact": "DACT", "dmpact": "DMPACT", "msnoeu28": "MSnoEU28", "fuel_rows": "FUEL_ROWS",
             "biofuels": "BIOFUELS", "fosfuels": "FOSFUELS", "fuels": "FUELS", "biostock": "bioStock",
             # captrd_policy.gms
             "grcu": "GRCU", "rset": "RSET", "msall": "MSALL", "nosugquotaaglinkversion": "noSugQuotaAglinkVersion",
             # biofuel/biofuel_trends.gms
             "cere": "CERE", "biostockoilp": "bioStockOilP", "bio_by": "BIO_BY", "oseco": "OSECO", "balpos": "BALPOS",
             # equations.gms (capri_mod/pipeline/captrd/estimate_ms.py)
             "arbact": "arbAct", "secod": "SECOD", "resimp": "RESIMP", "mlkseco": "MLKSECO", "mlko": "MLKO",
             # fix_est.gms (capri_mod/pipeline/captrd/estimate_bounds.py)
             "fix_yao": "FIX_YAO", "grsact": "GRSACT", "foddi": "FODDI",
             # clean_tiny.gms
             "fodf": "FODF",
             # aggreg_and_report.gms (reports/aggreg_sets.gms's OAGG and ActAgg; the EU aggregates of l. 49-56)
             "oagg": "OAGG", "actagg": "ActAgg", "pact": "PACT", "rmeu": "RMEU", "euallagg": "EUAllAgg",
             "nuts0": "NUTS0"}
GLOBAL_2D = {"map_rr": "Map_RR", "pact_to_io": "PACT_TO_IO", "pact_to_i": "PACT_TO_I", "rms_to_rm": "RMS_TO_RM",
             "pact_to_o": "PACT_TO_O", "pact_to_y": "PACT_TO_Y",
             # load_coco1_data.gms
             "prcd": "PRCD", "feed_to_o": "FEED_TO_O", "dact_to_pact": "DACT_TO_PACT", "p_t_actagg": "P_T_ActAgg",
             "stock_to_fuel": "STOCK_TO_FUEL", "stock_to_by": "STOCK_TO_BY",
             # adjust_to_biof_supports.gms
             "sed_to_oil": "SED_TO_OIL", "bio_prcd": "BIO_PRCD", "oil_to_cak": "OIL_TO_CAK",
             # equations.gms
             "resimp_t_o": "RESIMP_T_O", "o_to_yani": "O_TO_YANI",
             # clean_tiny.gms
             "fedact_to_foddi": "FEDACT_TO_FODDI",
             # aggreg_and_report.gms
             "r_t_oagg": "R_T_OAGG"}
GLOBAL_3D = {"map_rrt": "MAP_RRT",                     # captrd_policy.gms (sugar quotas of the EU members by year)
             "rmeu_to_euagg_years": "RMEU_TO_EUAGG_YEARS"}                # aggreg_and_report.gms l. 50


def _members(ref: Path, name: str, dim: int = 1):
    f = ref / f"{name}.csv"
    if not f.exists():
        idx = {r["set"].lower(): r["file"] for r in csv.DictReader(open(ref / "_index.csv"))}
        if name.lower() not in idx:
            raise KeyError(f"CAPRI set {name} not in {ref}")
        f = ref / f"{idx[name.lower()]}.csv"
    rows = list(csv.reader(open(f, encoding="utf-8")))[1:]
    return [tuple(r[:dim]) if dim > 1 else r[0] for r in rows]


def _write(name: str, rows, dim: int = 1):
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / f"{name}.csv", "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow([f"d{k}" for k in range(dim)])
        for r in rows:
            w.writerow(r if dim > 1 else [r])


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ref", default=str(_REFERENCE() / "sets" / "simini_21730"))
    args = ap.parse_args()
    ref = Path(args.ref)

    cols = list(S_COLS_LITERAL)
    for s in S_COLS_SETS:
        cols += _members(ref, s)
    cols += GRPC + MRKBALE
    cols = sorted(set(cols) - {"OSET"}, key=str.upper)

    rows = []
    for s in S_ROWS_SETS:
        rows += _members(ref, s)
    rows += S_ROWS_LITERAL + GRPR + REQST
    rows = set(rows) - set(_members(ref, "FOUT"))
    produced = {o for _a, o in _members(ref, "PACT_TO_O", 2)}
    outputs = set(_members(ref, "O"))
    rows = sorted(r for r in rows if not (r in outputs and r not in produced))

    _write("s_colsest", cols)
    _write("s_rowsest", rows)
    _write("grpc", GRPC)
    _write("cropc_to_g", [(c, g) for g, cs in CROPC_TO_G.items() for c in cs], 2)
    _write("grpr", GRPR)
    _write("rows_to_g", [(r, g) for g, rs in ROWS_TO_G.items() for r in rs], 2)
    _write("reqst", REQST)
    _write("mrkbale", MRKBALE)
    _write("noyielddrop", sorted(set(NO_YIELD_DROP_LITERAL) | set(_members(ref, "CERE")) | set(_members(ref, "OILS"))))
    _write("fixyield", FIX_YIELD)

    cl = set(_members(ref, "DB_COLS"))
    for s in COLS_LOAD_MINUS_SETS:
        cl -= set(_members(ref, s))
    cl = (cl - set(COLS_LOAD_MINUS)) | set(COLS_LOAD_PLUS)
    rl = set(_members(ref, "DB_ROWS"))
    for s in ROWS_LOAD_MINUS_SETS:
        rl -= set(_members(ref, s))
    rl -= set(ROWS_LOAD_MINUS)
    _write("cols_load", sorted(cl, key=str.upper))
    _write("rows_load", sorted(rl, key=str.upper))
    _write("rmaggsup", sorted(set(_members(ref, "RmAggSup")) | set(RMAGGSUP_PLUS)))
    _write("mrkbalee", MRKBALEE)
    _write("dompos", DOMPOS)
    _write("breedact", BREEDACT)
    _write("meat", MEAT)
    _write("oseeds", OSEEDS)
    _write("tradeest", TRADEEST)
    _write("shiftsugbpos", SHIFTSUGBPOS)
    _write("rows_lab", ROWS_LAB)
    _write("mlkcnt", MLKCNT)
    _write("lo_to_hi", LO_TO_HI, 2)
    _write("splitactslo", SPLITACTSLO)
    _write("bulf", BULF)
    _write("cowsact", COWSACT)
    _write("reqste", REQSTE)
    _write("cropswithmaximumyields", sorted(set(CROPS_MAX_YIELDS_LITERAL) | set(_members(ref, "CERE"))))
    _write("aactwith365days", AACT365)
    _write("colstiny", COLS_TINY)
    _write("rowstiny", ROWS_TINY)
    _write("colstinyfodd", COLS_TINY_FODD_LITERAL + [a for a in _members(ref, "MAACT") if a not in COLS_TINY_FODD_LITERAL])
    for out, s in GLOBAL_1D.items():
        _write(out, _members(ref, s))
    for out, s in GLOBAL_2D.items():
        _write(out, _members(ref, s, 2), 2)
    for out, s in GLOBAL_3D.items():
        _write(out, _members(ref, s, 3), 3)
    # sets_captrd.gms l. 353-374 (on the global ActAgg, MPACT and P_T_ActAgg)
    actagg, mpact = _members(ref, "ActAgg"), set(_members(ref, "MPACT"))
    actaggt = ACTAGGT_LITERAL + [a for a in actagg if a not in ACTAGGT_LITERAL]
    links = list(dict.fromkeys(_members(ref, "P_T_ActAgg", 2) + P_T_ACTAGG_CAPTRD))
    links += [(g, a) for a, g in links if a in mpact and g in actaggt and (g, a) not in set(links)]
    _write("actaggt", actaggt)
    _write("p_t_actagg_captrd", list(dict.fromkeys(links)), 2)
    print(f"S_ColsEst {len(cols)}, S_RowsEst {len(rows)}, COLS_LOAD {len(cl)}, ROWS_LOAD {len(rl)} -> {OUT}")


if __name__ == "__main__":
    main()
