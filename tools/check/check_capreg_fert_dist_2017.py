"""R2c of the base-year port (plans/BASE_YEAR_CALIBRATIONS_PORT_2026-12-09.md, section 2): CAPREG's base-year
fertiliser distribution, m_fertDist (capri_mod/fert/equations/fert_mod.py), solved for a member state, its
posteriors against those CAPRI stored at "BAS" (results/fert/priFertDist_<CC>1730defaulta on the raw set:
p_priFertDist postMode, p_CropNutNeedMultFact and AddFact, p_priNutAvailFact postMode, ...).

The state: CAPREG's base-year data at "Y" (res_17<CC>'s DATA2) with the crops' retention recomputed
(capri_mod/pipeline/capreg/base_year_fert.DATA_FNUT_retention), the animals' N losses at the base year
(capri_mod/pipeline/capreg/base_year_ammo.py: envind/ammo.gms's two calls of the base-year task), the crop groups' levels that are no activities as CAPREG's
averaging leaves them (base_year_fert.DATA_LEVL_calc_aver), the data aggregates' levels as envind/ammo.gms leaves them
(base_year_fert.DATA_DACT_LEVL: grassland's 0) and the estimation's aggregation to the member state and
NUTS 1 (ferttrm_cor_tj.aggregate_to_ms_and_nuts1); the time series file's p_technFact, p_nitrFact, p_nitrBalance
(ammo.gms's factors equal the port's; its ATMDEP comes from another step) and the "RALL" manure shares (Capreg_tseries/<CC>_17); the base year's priors from the time series task's
estimates (R1, capri_mod/pipeline/capreg/equations/ferttrm_bas.py), copied to "y" (R2b); the estimation's parameters
(R2a), bounds and starts (R2b; fert/ferttrm_cor_tj.gms).

--start priors: CAPRI's start without restart files (l. 1166-1300). --start capri: CAPRI's stored posteriors as the
start (the project lead's diagnostic, 10 December 2026: if IPOPT stays there, the port holds CAPRI's optimum).

    python tools/check/check_capreg_fert_dist_2017.py --countries DK [--start priors|capri] [--out FILE.csv]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "tools" / "lib"), str(ROOT)]
from raw_set import symbol  # noqa: E402
from capri_mod.data.definitions import capri_pairs, capri_set  # noqa: E402
from capri_mod.fert.equations import fert_mod as FM  # noqa: E402
from capri_mod.fert.equations import ferttrm_cor_tj as T  # noqa: E402
from capri_mod.fert.equations import calc_dist_per_crop as CD  # noqa: E402
from capri_mod.fert.equations import calc_managed_need as MN  # noqa: E402
from capri_mod.fert.equations.set_manure_trade_priors import p_priorMTrade_y  # noqa: E402
from capri_mod.fert.equations.set_nutavailfact_priors import p_priNutAvailFact_y  # noqa: E402
from capri_mod.pipeline.capreg import base_year_fert as BF  # noqa: E402
from capri_mod.pipeline.capreg.equations import ferttrm_bas as FB  # noqa: E402
from capri_mod.projection.equations import load_base_data_and_trends as ly  # noqa: E402
from capri_mod.supply.equations.fertpar import p_minShareMinFert  # noqa: E402
from capri_mod.supply.equations.set_fert_priors import p_priFertDist_y  # noqa: E402

BAS = 2017


def _records(folder: str, name: str, upper=()) -> dict:
    try:
        t = symbol(folder, name)
    except (KeyError, FileNotFoundError):
        return {}
    dims = [c for c in t.columns if c.startswith("d")]
    return {tuple(str(x).upper() if i in upper else str(x) for i, x in enumerate(k)): float(v)
            for k, v in zip(t[dims].itertuples(index=False, name=None), t["value"])}


def base_year_p_emiLoss(ts: str, ms: str, ru, rs, DATA: dict) -> dict:
    """The base year's p_emiLoss of a member state (capri_mod/pipeline/capreg/base_year_ammo.py): envind/ammo.gms on
    the time series file's levels at "Y" (capreg/load_restart_point.gms l. 93), then on DATA's (capreg.gms l. 2076)."""
    from capri_mod.pipeline.capreg import base_year_ammo as BA
    tsd = symbol(ts, "DATA")
    tsd = tsd[(tsd.d4 == "Y") & (tsd.d3 == "LEVL") & tsd.d1.isin(rs) & tsd.value.notna()]
    restart = {(r, c, "LEVL"): float(v) for r, c, v in zip(tsd.d1, tsd.d2, tsd.value)}
    dact, dact_to_pact, mact = capri_set("DACT"), capri_pairs("DACT_TO_PACT"), capri_set("MACT")
    _p, p_emiLoss, _nb = BA.base_year_ammo(ms, ru, rs, BA.levels(restart, rs, dact, dact_to_pact, mact),
                                           BA.levels(DATA, rs, dact, dact_to_pact, mact))
    return p_emiLoss


def fert_state(cc: str, year_sets: ly.YearSets, start: str = "priors") -> tuple[FM.FertDistState, dict]:
    """The estimation's state for the member state cc and CAPRI's stored records at "BAS" (for the check)."""
    ms = next(m for m in year_sets.MS if m[:2] == cc[:2])
    nuts1 = sorted(r for r in capri_set("SRNUTS1") if r != ms and (ms, r) in year_sets.MAP_RR)
    ru = sorted(r for r in year_sets.RU if r == ms or (ms, r) in year_sets.MAP_RR)
    members = {n1: [u for u in ru if (n1, u) in year_sets.MAP_RR] for n1 in nuts1}
    runr_all = sorted({ms} | set(nuts1) | set(ru))
    res = symbol(f"results/capreg/res_17{cc}", "DATA2")
    res = res[(res.d4 == "Y") & res.d1.isin(runr_all) & res.value.notna()]
    DATA = {(r, c, w): float(v) for r, c, w, v in zip(res.d1, res.d2, res.d3, res.value)}
    ms_data = {k: v for k, v in DATA.items() if k[0] == ms}
    sets = {s: tuple(capri_set(s)) for s in ("MCACT", "MPACT", "MAACT", "FNUT", "FOUT", "NGRP", "A", "potPho",
                                             "noPermCact", "landTypesNoSlak", "DISTPOS", "PERM_NGRP", "VEGPERM",
                                             "GRSACT")}
    pact_to_y, cact_to_ngrp = {}, {}
    for crop, output in capri_pairs("PACT_TO_Y"):
        pact_to_y.setdefault(crop, []).append(output)
    for crop, group in capri_pairs("CACT_TO_NGRP"):
        cact_to_ngrp.setdefault(group, []).append(crop)
    fout_t_n = tuple(capri_pairs("FOUT_T_N"))
    BF.DATA_FNUT_retention(DATA, ru, ms, sets["MCACT"], sets["FNUT"], pact_to_y, BF.fertned_parts(), ms_data)
    ts = f"results/capreg/Capreg_tseries/{'TUR' if cc == 'TU' else cc}_17"
    p_technFact = _records(ts, "p_technFact")
    p_nitrFact = _records(ts, "p_nitrFact", upper=(2,))
    p_nitrBalance = _records(ts, "p_nitrBalance", upper=(1,))
    p_emiLoss = base_year_p_emiLoss(ts, ms, ru, runr_all, DATA)     # envind/ammo.gms at capreg.gms l. 2076
    rall = {k[1]: v for k, v in _records(ts, "p_expMeanMannShare").items() if k[0] == "RALL"}
    # the crop groups' levels that are no activities, as CAPREG's averaging leaves them (capreg/calc_aver.gms l. 81-83)
    groups = [g for g in sets["NGRP"] if g not in set(sets["MPACT"])]
    tsd = symbol(ts, "DATA")
    tsd = tsd[(tsd.d3 == "LEVL") & tsd.d2.isin(groups) & tsd.d4.isin(FB.AYEARS(BAS)) & tsd.value.notna()]
    BF.DATA_LEVL_calc_aver(DATA, {(r, c, w, y): float(v) for r, c, w, y, v in zip(tsd.d1, tsd.d2, tsd.d3, tsd.d4, tsd.value)},
                           runr_all, groups, FB.AYEARS(BAS))
    # envind/ammo.gms l. 645 (capreg.gms l. 2076): the data aggregates' levels before the estimation
    BF.DATA_DACT_LEVL(DATA, runr_all, capri_set("DACT"), capri_pairs("DACT_TO_PACT"), capri_set("MACT"))
    T.aggregate_to_ms_and_nuts1(DATA, p_nitrFact, p_emiLoss, ms, ru, members, sets["MPACT"], sets["MCACT"],
                                sets["MAACT"], sets["FNUT"], sets["FOUT"])
    # the base year's priors (R1) and their copy to "y" (R2b)
    folder = f"results/fert/priFertDist_{cc}1730defaulta"
    ay = FB.AYEARS(BAS)
    pri = FB.p_priFertDist_bas(_records(folder, "p_priFertDist"), ay, runr_all)
    nut = FB.p_priNutAvailFact_bas(_records(folder, "p_priNutAvailFact"), ay, runr_all)
    rate = FB.p_priMinRate_y(FB.p_priMinRate_bas(_records(folder, "p_priMinRate"), ay, runr_all))
    trade_bas = FB.p_priorMTrade_bas(_records(folder, "p_priorMTrade"), ay, runr_all)
    third = FB.p_manureExportsToThirdCountries_bas(_records(folder, "p_manureExportsToThirdCountries"), ay, runr_all)
    pri_y = p_priFertDist_y(pri, DATA, runr_all, "priMode", "BAS", cact_to_ngrp, sets["PERM_NGRP"])
    pri_y.update(T.p_priFertDist_bounds(pri_y, DATA, p_nitrBalance, p_nitrFact, runr_all, ms, ru, sets["MCACT"],
                                        cact_to_ngrp, fout_t_n))
    nut_y = {(k[0], k[1], k[2].lower(), k[3], k[4]): v
             for k, v in p_priNutAvailFact_y(nut, runr_all, "priMode", "BAS").items()}
    trade_y, _third_y = p_priorMTrade_y(trade_bas, third, runr_all, [ms], "priMode", "BAS")
    # R2a's parameters
    perha = T.PERHA(DATA, p_emiLoss, runr_all, sets["MCACT"], fout_t_n)
    npk = T.p_NPKmanurePerHa(DATA, p_emiLoss, runr_all, sets["MCACT"], sets["MAACT"], fout_t_n)
    sur_mean = T.p_nutSurSoiKtMean(DATA, p_emiLoss, p_nitrFact, ms, runr_all, ru, sets["MCACT"], sets["MAACT"],
                                   sets["FNUT"], fout_t_n, perha, npk)
    need_priors = T.crop_nut_need_factor_priors(runr_all, sets["FNUT"])
    exp_share = T.p_expMeanMannShare_regions(DATA, ms, runr_all, sets["NGRP"], rall, npk)
    st = FM.FertDistState(
        MS=ms, RUNR=tuple(ru), NGRP=sets["NGRP"], MCACT=sets["MCACT"], MAACT=sets["MAACT"], A=sets["A"],
        FNUT=sets["FNUT"], FOUT=sets["FOUT"], FOUT_T_N=fout_t_n, DISTPOS=sets["DISTPOS"], POTPHO=sets["potPho"],
        NOPERMCACT=sets["noPermCact"], PERM_NGRP=frozenset(sets["PERM_NGRP"]),
        LANDTYPES_NO_SLAK=sets["landTypesNoSlak"], LANDTYPES_TO_PACT=tuple(capri_pairs("landTypes_to_pact")),
        CACT_TO_NGRP=cact_to_ngrp, DATA=DATA, p_technFact=p_technFact, p_nitrFact=p_nitrFact,
        p_nitrBalance=p_nitrBalance, p_priFertDist=pri_y, p_priNutAvailFact=nut_y, p_priMinRate=rate,
        p_priorMTrade=trade_y,
        p_minShareMinFert=p_minShareMinFert([ms], sets["MCACT"], sets["A"], sets["FNUT"], sets["VEGPERM"],
                                            sets["GRSACT"]),
        p_expMeanMannShare=exp_share, p_expMeanMannShare_RALL=rall,
        p_expStdeMannShare=T.p_expStdeMannShare(sets["NGRP"], rall),
        p_nutRetShare=T.p_nutRetShare(DATA, ms, runr_all, sets["MCACT"], sets["NGRP"], cact_to_ngrp, sets["FNUT"]),
        p_cropNutNeedMultFactMean=need_priors["multMean"], p_cropNutNeedMultFactSTDE=need_priors["multSTDE"],
        p_cropNutNeedAddFactMean=need_priors["addMean"], p_cropNutNeedAddFactSTDE=need_priors["addSTDE"],
        p_nutSurSoiKtMean=sur_mean, p_nutSurSoiKtSTDE=T.p_nutSurSoiKtSTDE(DATA, sur_mean, runr_all, sets["FNUT"]),
        p_aggFertUseDevSTDE=T.p_aggFertUseDevSTDE(ms, sets["FNUT"], BAS))
    _bounds(st, DATA, p_technFact, p_emiLoss, p_nitrBalance, runr_all, sets)
    _starts(st, DATA, p_technFact, p_emiLoss, p_nitrBalance, p_nitrFact, rate, runr_all, ru, sets, fout_t_n,
            pri_y, nut_y, need_priors, exp_share, trade_y)
    capri = {name: _records(folder, name) for name in ("p_priFertDist", "p_CropNutNeedMultFact",
                                                       "p_CropNutNeedAddFact", "p_priNutAvailFact", "p_priManNShare",
                                                       "p_priorMTrade")}
    if start == "capri":
        _capri_start(st, capri, res, sets, fout_t_n)
    return st, capri


def _set_bounds(st: FM.FertDistState, name: str, bounds: dict) -> None:
    gv = st.var(name)
    for k, (lo, up) in bounds.items():
        gv.LO[k], gv.UP[k] = lo, up
        if lo == up:
            gv.L[k] = lo


def _bounds(st, DATA, p_technFact, p_emiLoss, p_nitrBalance, runr_all, sets) -> None:
    _set_bounds(st, "v_emiLoss", T.v_emiLoss_fx(p_emiLoss, runr_all))
    _set_bounds(st, "v_nitrBalance", T.v_nitrBalance_fx(p_nitrBalance, runr_all))
    _set_bounds(st, "v_netPutQuant", T.v_netPutQuant_bounds(DATA, st.MS, runr_all, sets["FNUT"]))
    _set_bounds(st, "v_actLevl", T.v_actLevl_fx(DATA, p_technFact, runr_all, sets["MPACT"], sets["A"]))
    for name, b in T.scalar_bounds(runr_all, st.MS, sets["NGRP"], sets["FNUT"], sets["FOUT"], ()).items():
        if name != "p_csViolManTradeWgt":
            _set_bounds(st, name, b)
    _set_bounds(st, "v_fertDist", T.v_fertDist_bounds(st.p_priFertDist, runr_all, sets["NGRP"], sets["FNUT"],
                                                      sets["DISTPOS"]))
    for name, b in T.v_nutAvailFact_bounds(st.p_priNutAvailFact, runr_all, sets["FOUT"]).items():
        _set_bounds(st, name, b)
    for name, b in T.v_cropNutNeed_bounds(runr_all, sets["FNUT"]).items():
        _set_bounds(st, name, b)
    for name, b in T.v_manureShare_bounds(st.p_expMeanMannShare, runr_all, sets["NGRP"], sets["A"],
                                          sets["potPho"]).items():
        _set_bounds(st, name, b)
    # v_normalizedFertDist's range and start (supply/set_fert_priors.gms l. 502-512)
    gv = st.var("v_normalizedFertDist")
    for (r, s, d, f, g, _y), v in st.p_priFertDist.items():
        if s == "priMode" and v:
            gv.LO[(r, g, f, d)], gv.UP[(r, g, f, d)], gv.L[(r, g, f, d)] = 0.001, 1000.0, 1.0


def _starts(st, DATA, p_technFact, p_emiLoss, p_nitrBalance, p_nitrFact, rate, runr_all, ru, sets, fout_t_n, pri_y,
            nut_y, need_priors, exp_share, trade_y) -> None:
    v = T.start_values_from_priors(DATA, p_technFact, p_emiLoss, pri_y, nut_y, need_priors["multMean"],
                                   need_priors["addMean"], exp_share, trade_y, st.MS, runr_all, sets["MPACT"],
                                   sets["MAACT"], tuple(capri_pairs("landTypes_to_pact")), sets["landTypesNoSlak"],
                                   sets["NGRP"], sets["FNUT"], sets["FOUT"], fout_t_n, sets["DISTPOS"], sets["A"],
                                   sets["potPho"], ())
    T.derived_start_values(v, DATA, p_technFact, p_emiLoss, p_nitrBalance, p_nitrFact, rate, st.MS, ru, runr_all,
                           sets["MCACT"], sets["MAACT"], sets["NGRP"], sets["FNUT"], sets["FOUT"], fout_t_n,
                           sets["A"], sets["landTypesNoSlak"])
    for name, levels in v.items():
        gv = st.var(name)
        for k, x in levels.items():
            if not gv.fixed(k):
                gv.L[k] = x


def _capri_start(st, capri, res, sets, fout_t_n) -> None:
    """CAPRI's stored posteriors at "BAS" as the start: the flows, the need and availability factors, the units'
    purchases (res_17's NETF of the units, written from the solution, ferttrm_cor_tj.gms l. 1525-1526)."""
    fd = st.var("v_fertDist")
    for (r, s, d, f, g, y), x in capri["p_priFertDist"].items():
        if y == "BAS" and s == "postMode" and r in st.RUNR + st.RUNAGG and not fd.fixed((r, g, f, d)):
            fd.L[(r, g, f, d)] = x
    for (r, f, t, y), x in capri["p_CropNutNeedMultFact"].items():
        if y == "BAS":
            st.var("v_cropNutNeedMultFact").L[(r, f, t)] = x
    for (r, f, y), x in capri["p_CropNutNeedAddFact"].items():
        if y == "BAS":
            st.var("v_cropNutNeedAddFact").L[(r, f)] = x
    for (r, s, d, o, y), x in capri["p_priNutAvailFact"].items():
        if y == "BAS" and s == "postMode":
            st.var("v_nutAvailFactExcr" if d.upper() == "EXCR" else "v_nutAvailFactCres").L[(r, o)] = x
    for (r, s, g, y), x in capri["p_priManNShare"].items():
        if y == "BAS" and s == "postMode":
            st.var("v_manureShare").L[(r, g, "T")] = x
    for r, c, w, x in zip(res.d1, res.d2, res.d3, res.value):
        if c == "NETF" and w in st.FNUT and r in st.RUNR:
            st.var("v_netPutQuant").L[(r, w)] = -float(x)


def compare(st: FM.FertDistState, capri: dict) -> pd.DataFrame:
    rows = []
    fd = st.var("v_fertDist")
    for (r, s, d, f, g, y), c in capri["p_priFertDist"].items():
        if y == "BAS" and s == "postMode" and r in st.RUNR:
            rows.append(("v_fertDist", f"{r}|{g}|{f}|{d}", fd.l((r, g, f, d)), c))
    for (r, f, t, y), c in capri["p_CropNutNeedMultFact"].items():
        if y == "BAS" and t == "T" and r in st.RUNR:
            rows.append(("v_cropNutNeedMultFact", f"{r}|{f}", st.var("v_cropNutNeedMultFact").l((r, f, "T")), c))
    for (r, f, y), c in capri["p_CropNutNeedAddFact"].items():
        if y == "BAS" and r in st.RUNR:
            rows.append(("v_cropNutNeedAddFact", f"{r}|{f}", st.var("v_cropNutNeedAddFact").l((r, f)), c))
    for (r, s, d, o, y), c in capri["p_priNutAvailFact"].items():
        if y == "BAS" and s == "postMode" and r in st.RUNR:
            name = "v_nutAvailFactExcr" if d.upper() == "EXCR" else "v_nutAvailFactCres"
            rows.append((name, f"{r}|{o}", st.var(name).l((r, o)), c))
    for (r, s, g, y), c in capri["p_priManNShare"].items():
        if y == "BAS" and s == "postMode" and r in st.RUNR:
            rows.append(("v_manureShare", f"{r}|{g}", st.var("v_manureShare").l((r, g, "T")), c))
    d = pd.DataFrame(rows, columns=["variable", "key", "port", "capri"])
    d["rel"] = (d.port - d.capri).abs() / d.capri.abs().clip(lower=1e-9)
    d["result"] = ["within 1%" if (rel <= 0.01 or abs(p - c) < 1e-6) else "outside 1%"
                   for rel, p, c in zip(d.rel, d.port, d.capri)]
    return d


def _levels(var) -> dict:
    """A variable's levels with the fixed ones at their bound (.L of a fixed variable is its .FX value)."""
    out = {k: var.lo(k) for k in var.LO if var.fixed(k)}
    out.update(var.L)
    return out


def compare_aggregates(st: FM.FertDistState, capri: dict, year_sets: ly.YearSets) -> pd.DataFrame:
    """The aggregation of the levels to the member state and its NUTS 1 regions (ferttrm_cor_tj.gms l. 1771-1926,
    T.aggregate_solution_to_RAGG) from the regional units' levels in st, against CAPRI's stored posteriors of the
    aggregates at "BAS". With --start capri and no solve, the units' levels are CAPRI's: the check is of the
    aggregation alone."""
    names = ("v_actLevl", "v_cropNutNeedMultFact", "v_cropNutNeedAddFact", "v_nutAvailFactExcr",
             "v_nutAvailFactCres", "v_netPutQuant", "v_fertDist", "v_emiLoss")
    L = {n: _levels(st.var(n)) for n in names}
    keep = set(st.RUNR)
    for n in names[1:7]:
        L[n] = {k: v for k, v in L[n].items() if k[0] in keep}
    # the units' flows are CAPRI's alone: a GDX holds no zeros, so a flow CAPRI did not store is 0 (the port's start
    # or bounds would otherwise stand in for it: Romania, where CAPRI's loop widened the bounds)
    L["v_fertDist"] = {}
    for (r, s, d, f, g, y), c in capri["p_priFertDist"].items():
        if y == "BAS" and s == "postMode" and r in keep:
            L["v_fertDist"][(r, g, f, d.upper())] = c
    nuts1 = sorted(r for r in capri_set("SRNUTS1") if r != st.MS and (st.MS, r) in year_sets.MAP_RR)
    ragg = T.aggregate_solution_to_RAGG(L, st.DATA, st.p_technFact, st.p_nitrFact, st.MS, st.RUNR, nuts1,
                                        year_sets.MAP_RR, st.MCACT, st.NGRP, st.CACT_TO_NGRP, st.FNUT, st.FOUT,
                                        st.FOUT_T_N, st.PERM_NGRP, st.A, st.DISTPOS)
    rows = []
    for (r, s, d, f, g, y), c in capri["p_priFertDist"].items():
        if y == "BAS" and s == "postMode" and r in ragg:
            rows.append(("v_fertDist", f"{r}|{g}|{f}|{d}", L["v_fertDist"].get((r, g, f, d.upper()), 0.0), c))
    for (r, f, t, y), c in capri["p_CropNutNeedMultFact"].items():
        if y == "BAS" and r in ragg:
            rows.append(("v_cropNutNeedMultFact", f"{r}|{f}|{t}", L["v_cropNutNeedMultFact"].get((r, f, t), 0.0), c))
    for (r, f, y), c in capri["p_CropNutNeedAddFact"].items():
        if y == "BAS" and r in ragg:
            rows.append(("v_cropNutNeedAddFact", f"{r}|{f}", L["v_cropNutNeedAddFact"].get((r, f), 0.0), c))
    for (r, s, d, o, y), c in capri["p_priNutAvailFact"].items():
        if y == "BAS" and s == "postMode" and r in ragg:
            name = "v_nutAvailFactExcr" if d.upper() == "EXCR" else "v_nutAvailFactCres"
            rows.append((name, f"{r}|{o}", L[name].get((r, o), 0.0), c))
    d = pd.DataFrame(rows, columns=["variable", "key", "port", "capri"])
    d["variable"] = d.variable + " (aggregates)"
    d["rel"] = (d.port - d.capri).abs() / d.capri.abs().clip(lower=1e-9)
    d["result"] = ["within 1%" if (rel <= 0.01 or abs(p - c) < 1e-6) else "outside 1%"
                   for rel, p, c in zip(d.rel, d.port, d.capri)]
    return d


#: the parameters fert/store_ferttrm_results.gms writes, as in CAPRI's file
STORED = ("p_priFertDist", "p_priNutAvailFact", "p_priCropNutNeedMultFact", "p_priCropNutNeedAddFact", "p_priManNShare",
          "p_priMinRate", "p_CropNutNeedMultFact", "p_CropNutNeedAddFact", "p_ManureNPKintraTrade", "p_priorMTrade",
          "p_manureExports", "p_manureImports")


#: the statistics the store writes of each parameter with one (store_ferttrm_results.gms l. 30-139)
_POST = {"POSTMODE", "POSTMIN", "POSTMAX"}
STORED_STATS = {"p_priFertDist": _POST | {"PRIMIN", "PRIMAX", "POSTMODEPERHA"}, "p_priNutAvailFact": _POST,
                "p_priCropNutNeedMultFact": _POST | {"SDEV", "PRIMODE", "ACCURACY"},
                "p_priCropNutNeedAddFact": _POST | {"SDEV", "PRIMODE", "ACCURACY"},
                "p_priManNShare": _POST | {"SDEV", "PRIMODE", "ACCURACY"}, "p_priMinRate": _POST,
                "p_priorMTrade": {"POSTMODE"}}


def compare_store(st: FM.FertDistState, capri: dict, year_sets: ly.YearSets) -> pd.DataFrame:
    """fert/store_ferttrm_results.gms "BAS" (capri_mod/fert/equations/store_ferttrm_results.py) on the units' levels
    in st (with --start capri: CAPRI's posteriors) aggregated to the member state and NUTS 1 as compare_aggregates
    does, the port's bounds and priors, against every "BAS" record of CAPRI's priFertDist file. The target year's
    prior modes of the flows are CAPRI's stored ones (R1's port reproduces them to 1e-9). The stored bounds are those
    after the solve loop's widenings, which a check without the loop does not make (AL, RO)."""
    from capri_mod.fert.equations import store_ferttrm_results as SR
    folder = f"results/fert/priFertDist_{st.MS[:2]}1730defaulta"
    names = ("v_actLevl", "v_cropNutNeedMultFact", "v_cropNutNeedAddFact", "v_nutAvailFactExcr",
             "v_nutAvailFactCres", "v_netPutQuant", "v_fertDist", "v_emiLoss", "v_manureShare",
             "v_ifaFertDataCorrFactReg", "v_ManureNPKintraTrade", "v_manureExports", "v_manureImports")
    L = {n: _levels(st.var(n)) for n in names}
    keep = set(st.RUNR)
    for n in names[1:7] + names[9:]:      # v_manureShare: the NUTS 1 regions keep their start (no statement after
        L[n] = {k: v for k, v in L[n].items() if k[0] in keep}      # the solve writes them; l. 1966-2001 the state's)
    L["v_fertDist"] = {}
    for (r, s_, d, f, g, y), c in capri["p_priFertDist"].items():
        if y == "BAS" and s_ == "postMode" and r in keep:
            L["v_fertDist"][(r, g, f, d.upper())] = c
    # the units' rate corrections as IFAReg_ ties them to the flows at a solution (fert/fert_mod.gms l. 269-279); the
    # aggregates' keep their start (ferttrm_cor_tj.gms l. 1222): no statement after the solve writes them. The manure
    # trade CAPRI's (its net exports, p_priorMTrade postMode: the store's own record)
    L["v_ifaFertDataCorrFactReg"] = {k: v for k, v in _levels(st.var("v_ifaFertDataCorrFactReg")).items()
                                     if k[0] not in keep}
    L["v_manureExports"], L["v_manureImports"] = {}, {}
    for (r, s_, o, y), c in capri["p_priorMTrade"].items():     # the units' and the member state's (its trade with
        if y == "BAS" and s_ == "postMode" and (r in keep or r == st.MS):     # other states, solved by the model)
            L["v_manureExports" if c > 0 else "v_manureImports"][(r, o)] = abs(c)
    for (r, g, f, d), x in L["v_fertDist"].items():
        area, rate = st.DATA.get((r, g, "LEVL"), 0.0), st.p_priMinRate.get((r, "priMode", g, f, "Y"), 0.0)
        if d == "MINE" and area and rate:
            L["v_ifaFertDataCorrFactReg"][(r, g, f)] = x / area / rate
    nuts1 = sorted(r for r in capri_set("SRNUTS1") if r != st.MS and (st.MS, r) in year_sets.MAP_RR)
    T.aggregate_solution_to_RAGG(L, st.DATA, st.p_technFact, st.p_nitrFact, st.MS, st.RUNR, nuts1, year_sets.MAP_RR,
                                 st.MCACT, st.NGRP, st.CACT_TO_NGRP, st.FNUT, st.FOUT, st.FOUT_T_N, st.PERM_NGRP, st.A,
                                 st.DISTPOS)
    # the member state's manure shares and rows after the estimation (ferttrm_cor_tj.gms l. 1966-2001)
    T.DATA_aggregate_MS_after_estimation(dict(st.DATA), L, st.p_technFact, st.p_nitrFact, st.MS, st.RUNR,
                                         year_sets.MAP_RR, st.MCACT, tuple(capri_set("FERT_DIST")), st.FNUT, st.FOUT,
                                         st.NGRP, st.CACT_TO_NGRP, st.A)
    runr = list(dict.fromkeys([st.MS] + nuts1 + list(st.RUNR)))
    from capri_mod.pipeline.capreg.equations import ferttrm_bas as FBAS
    FBAS.v_manureShare_fx(st.var("v_manureShare"), runr, st.NGRP, st.A, L.get("v_manureShare"))   # ferttrm_bas.gms l. 245
    primode = {(r, d.upper(), f, g): c for (r, s_, d, f, g, y), c in capri["p_priFertDist"].items()
               if y == "BAS" and s_ == "priMode"}
    stored = {n: _records(folder, n) for n in STORED}
    settings = _records(folder, "p_storedFertModuleSettings")
    inner = settings.get(("innerFertDistModel",), 0.0)
    port = SR.store_ferttrm_results(st, L, runr, "BAS", primode, inner)
    rows = []
    for n in STORED:
        mine = {tuple(str(x).upper() for x in k): v for k, v in port.get(n, {}).items()}
        for k, c in stored[n].items():
            if k[-1] != "BAS" or k[0] not in set(runr):
                continue
            kk = tuple(str(x).upper() for x in k)
            written = STORED_STATS.get(n)
            if written is not None and kk[1] not in written:
                continue            # the priors the store does not write (ferttrm_bas.gms's, checked by R1)
            stat = kk[1] if n.startswith("p_pri") and len(kk) > 2 else ""
            rows.append((f"{n} {stat}".strip(), "|".join(k), mine.get(kk, 0.0), c))
    d = pd.DataFrame(rows, columns=["variable", "key", "port", "capri"])
    d["rel"] = (d.port - d.capri).abs() / d.capri.abs().clip(lower=1e-9)
    d["result"] = ["within 1%" if (p == c or rel <= 0.01 or abs(p - c) < 1e-6) else "outside 1%"
                   for rel, p, c in zip(d.rel, d.port, d.capri)]
    return d


def compare_balance(st: FM.FertDistState, capri: dict, year_sets: ly.YearSets) -> pd.DataFrame:
    """The rows after the estimation (ferttrm_cor_tj.gms l. 1966-2152: the member state's means per crop, MINS, GROF,
    CORF, NETF, INTF, LOSF, UVAG of manure, GNH3) and the managed need on the unit CAPREG runs it on (capreg.gms
    l. 2431, base_year_fert.RUNR_at_calc_managed_need), from CAPRI's stored posteriors of the units, against CAPREG's
    stored base year (res_17). The units' GROF and crop needs only: the member state's and NUTS 1 regions' are
    aggregated again later (reports/aggreg_res_data.gms, capreg.gms l. 2457). The N balance report
    (reports/calc_nbalance.gms) is not run: its rows are not compared."""
    names = ("v_actLevl", "v_cropNutNeedMultFact", "v_cropNutNeedAddFact", "v_nutAvailFactExcr",
             "v_nutAvailFactCres", "v_netPutQuant", "v_fertDist", "v_emiLoss", "v_manureShare")
    L = {n: _levels(st.var(n)) for n in names}
    keep = set(st.RUNR)
    for n in names[1:7] + ("v_manureShare",):
        L[n] = {k: v for k, v in L[n].items() if k[0] in keep}
    L["v_fertDist"] = {}
    for (r, s, d, f, g, y), c in capri["p_priFertDist"].items():
        if y == "BAS" and s == "postMode" and r in keep:
            L["v_fertDist"][(r, g, f, d.upper())] = c
    L["v_manureShare"] = {}                      # a share CAPRI did not store is 0, as the flows
    for (r, s, g, y), c in capri["p_priManNShare"].items():
        if y == "BAS" and s == "postMode" and r in keep:
            L["v_manureShare"][(r, g, "T")] = c
    nuts1 = sorted(r for r in capri_set("SRNUTS1") if r != st.MS and (st.MS, r) in year_sets.MAP_RR)
    T.aggregate_solution_to_RAGG(L, st.DATA, st.p_technFact, st.p_nitrFact, st.MS, st.RUNR, nuts1,
                                 year_sets.MAP_RR, st.MCACT, st.NGRP, st.CACT_TO_NGRP, st.FNUT, st.FOUT,
                                 st.FOUT_T_N, st.PERM_NGRP, st.A, st.DISTPOS)
    DATA = dict(st.DATA)
    T.DATA_aggregate_MS_after_estimation(DATA, L, st.p_technFact, st.p_nitrFact, st.MS, st.RUNR, year_sets.MAP_RR,
                                         st.MCACT, tuple(capri_set("FERT_DIST")), st.FNUT, st.FOUT, st.NGRP,
                                         st.CACT_TO_NGRP, st.A)
    runr = list(dict.fromkeys([st.MS] + nuts1 + list(st.RUNR)))
    pact_to_y = {}
    for crop, output in capri_pairs("PACT_TO_Y"):
        pact_to_y.setdefault(crop, []).append(output)
    p_emiLoss = {(r, a, g, t): v for (r, a, g, t), v in L["v_emiLoss"].items()}
    T.DATA_fertiliser_balance_after_estimation(DATA, L, st.p_technFact, st.p_nitrFact, p_emiLoss, st.MS, runr,
                                               st.RUNR, year_sets.MAP_RR, st.MCACT, tuple(capri_set("MPACT")),
                                               st.MAACT, st.FNUT, st.FOUT, st.FOUT_T_N, st.CACT_TO_NGRP,
                                               pact_to_y, st.A)
    managed = dict(DATA)
    ru_order = [u for u in capri_set("RU") if u in set(st.RUNR)]
    managed_regions = BF.RUNR_at_calc_managed_need(ru_order, DATA)
    MN.DATA_managed_need(managed, L, st.p_technFact, st.p_nitrFact, managed_regions, st.MCACT, st.FNUT, st.A)
    cc = st.MS[:2]
    res = symbol(f"results/capreg/res_17{cc}", "DATA2")
    res = res[(res.d4 == "Y") & res.d1.isin(runr) & res.value.notna()]
    capreg = {(r, c, w): float(v) for r, c, w, v in zip(res.d1, res.d2, res.d3, res.value)}
    rows = []
    fnut, fout = set(st.FNUT), set(st.FOUT)
    for (r, c, w), x in capreg.items():
        if c == "GROF" and w in fnut and r in set(st.RUNR):
            rows.append(("DATA GROF (units)", f"{r}|{c}|{w}", managed.get((r, c, w), 0.0), x))
        elif c in set(st.MCACT) and w in fnut and r in set(st.RUNR):
            label = "managed need" if r in managed_regions else "retention"
            rows.append((f"DATA crop need (units, {label})", f"{r}|{c}|{w}", managed.get((r, c, w), 0.0), x))
        elif (c in ("GROF", "INTF", "NETF") and w in fnut | fout) or (c in ("CORF",) and w in fnut) \
                or (c in ("LOSF", "UVAG") and w in fout) or (w == "GNH3" and c in set(st.MAACT)):
            rows.append((f"DATA {c}", f"{r}|{c}|{w}", DATA.get((r, c, w), 0.0), x))
        elif r == st.MS and c in set(st.MCACT) and w == "MINS":
            rows.append(("DATA MINS (member state)", f"{r}|{c}|{w}", DATA.get((r, c, w), 0.0), x))
    rows += compare_nbalance(st, capri, DATA, capreg)
    d = pd.DataFrame(rows, columns=["variable", "key", "port", "capri"])
    d["rel"] = (d.port - d.capri).abs() / d.capri.abs().clip(lower=1e-9)
    d["result"] = ["within 1%" if (rel <= 0.01 or abs(p - c) < 1e-6) else "outside 1%"
                   for rel, p, c in zip(d.rel, d.port, d.capri)]
    return d


#: the balance rows of reports/calc_nbalance.gms CAPREG stores (res_17's DATA2 holds them per ha of UAAR at "Y")
NBALANCE_ROWS = ("EXPPRD", "EXCRET", "MTRADE", "MINFER", "BIOFIX", "ATMOSD", "CRESID", "GASRES", "IMPORT", "SURSOI",
                 "SURTOT", "GASANI", "GASMIN", "RUNANI", "RUNMIN", "GASTOT", "RUNTOT", "LEACHI", "DENITR", "ACCUMU",
                 "NH3ANI", "NH3MIN", "NH3TOT")


def compare_nbalance(st: FM.FertDistState, capri: dict, DATA: dict, capreg: dict) -> list:
    """reports/calc_nbalance.gms at capreg.gms l. 2313 (RUNR the regional units) on DATA after the estimation's rows,
    with the base year's losses (base_year_ammo), the time series file's p_nitrBalance and p_nitrFact, CAPRI's stored
    manure trade posterior (p_priorMTrade postMode = v_manureExports.L - v_manureImports.L, fert/store_ferttrm_results.gms
    l. 137, as the exports: only MTRADE is compared), against res_17's rows, which CAPREG stores per ha of UAAR (kt /
    UAAR x 1000). The crops' surplus (l. 357-364) is not compared here (it needs fert/calc_dist_per_crop.gms's rows)."""
    from capri_mod.environmental.equations import calc_nbalance as NB
    units = [u for u in st.RUNR if u != st.MS or len(st.RUNR) == 1]
    D = dict(DATA)
    trade = {(r, o): v for (r, s_, o, y), v in capri["p_priorMTrade"].items() if y == "BAS" and s_ == "postMode"}
    p_emiLoss = _levels(st.var("v_emiLoss"))         # fixed at the base year's p_emiLoss (no abatement)
    NB.calc_nbalance_report(D, units, st.MS, capri_pairs("MAP_RR"), st.MCACT, st.MAACT, st.FNUT, st.FOUT_T_N,
                            p_emiLoss, st.p_nitrBalance, st.p_nitrFact, trade, {}, crops_surplus=False)
    rows = []
    for r in units:
        uaar = D.get((r, "UAAR", "LEVL"), 0.0)
        if not uaar:
            continue
        for c in NBALANCE_ROWS:
            for w in st.FNUT:
                if (r, c, w) in capreg:
                    rows.append((f"DATA N balance {c} (units)", f"{r}|{c}|{w}", D.get((r, c, w), 0.0) / uaar * 1000,
                                 capreg[(r, c, w)]))
    return rows


def compare_per_crop(st: FM.FertDistState) -> pd.DataFrame:
    """The rates per crop (fert/calc_dist_per_crop.gms) from the port's levels against CAPREG's stored base year
    (res_17's DATA, already in st.DATA when the state is built)."""
    fert_dist = tuple(capri_set("FERT_DIST"))
    fnut_to_r = tuple(capri_pairs("FNUT_TO_R"))
    computed = {r for _f, r in fnut_to_r} | {"NMIR"}          # the rows calc_dist_per_crop.gms assigns (not MINR)
    mcact = set(st.MCACT)              # calc_dist_per_crop.gms's columns; the aggregates' rows come from the aggregation
    capri_rows = {k: v for k, v in st.DATA.items() if k[0] in st.RUNR and k[1] in mcact and k[2] in computed}
    DATA = {k: v for k, v in st.DATA.items() if k[2] not in computed}    # the port's rows from blank
    flows = dict(st.var("v_fertDist").L)
    lev = {k: (st.var("v_actLevl").L.get(k, st.var("v_actLevl").lo(k))) for k in st.var("v_actLevl").LO}
    lev.update(st.var("v_actLevl").L)
    CD.v_fertDist_perm_cres(flows, lev, DATA, st.p_technFact, st.RUNR, st.PERM_NGRP, st.CACT_TO_NGRP, st.FNUT,
                            st.FOUT_T_N, st.A)
    CD.DATA_fert_dist_rows(DATA, flows, st.p_nitrFact, st.RUNR, st.MCACT, st.CACT_TO_NGRP, fert_dist,
                           fnut_to_r, tuple(capri_pairs("DIST_TO_P")))
    rows = []
    for k, c in capri_rows.items():
        rows.append(("DATA", "|".join(k), DATA.get(k, 0.0), c))
    # the crops' N surplus to the soil and its mean over the farmland (reports/calc_nbalance.gms l. 357-364, run at
    # capreg.gms l. 2313 on the units), from these rows and the base year's losses
    from capri_mod.environmental.equations import calc_nbalance as NB
    sursoi_keys = [k for k in st.DATA if k[0] in st.RUNR and k[2] == "SURSOI" and (k[1] in mcact or k[1] == "UAAR")]
    capri_sursoi = {k: st.DATA[k] for k in sursoi_keys}
    NB.DATA_SURSOI_crops(DATA, st.RUNR, st.MCACT, _levels(st.var("v_emiLoss")), st.p_nitrFact)
    for k, c in capri_sursoi.items():
        rows.append(("DATA", "|".join(k), DATA.get(k, 0.0), c))
    d = pd.DataFrame(rows, columns=["variable", "key", "port", "capri"])
    d["variable"] = "DATA " + d.key.str.split("|").str[2]
    d["rel"] = (d.port - d.capri).abs() / d.capri.abs().clip(lower=1e-9)
    d["result"] = ["within 1%" if (rel <= 0.01 or abs(p - c) < 1e-6) else "outside 1%"
                   for rel, p, c in zip(d.rel, d.port, d.capri)]
    return d


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--countries", default="DK")
    ap.add_argument("--start", default="priors", choices=("priors", "capri"))
    ap.add_argument("--cs", default="hard", choices=("hard", "net"))
    ap.add_argument("--normalized", type=float, default=0.0, help="p_useNormalizedFertDistInFOC (CAPRI's code: 0)")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--loop", action="store_true", help="CAPRI's solve loop (retries, start reset, widening)")
    ap.add_argument("--per-crop", action="store_true", help="also the rates per crop (calc_dist_per_crop.gms)")
    ap.add_argument("--balance-only", action="store_true",
                    help="no solve: the rows after the estimation (l. 1966-2152) from CAPRI's posteriors of the units "
                         "against res_17 (needs --start capri)")
    ap.add_argument("--store-only", action="store_true",
                    help="no solve: fert/store_ferttrm_results.gms on the units' levels (with --start capri: CAPRI's "
                         "posteriors) against CAPRI's stored BAS records")
    ap.add_argument("--aggregates-only", action="store_true",
                    help="no solve: the aggregation to the member state and NUTS 1 (l. 1771-1926) of the units' "
                         "levels (with --start capri: CAPRI's posteriors) against CAPRI's stored aggregates")
    a = ap.parse_args()
    year_sets = ly.YearSets.from_codes()
    frames = []
    for cc in [c for c in a.countries.split(",") if c]:
        st, capri = fert_state(cc, year_sets, a.start)
        st.p_useNormalizedFertDistInFOC = a.normalized
        if a.normalized and a.start == "capri":       # the normalised flows' start at CAPRI's flows
            for (r, g, f, d), x in list(st.var("v_fertDist").L.items()):
                mode = st.p_priFertDist.get((r, "priMode", d, f, g, "Y"), 0.0)
                if mode and r in st.RUNR:
                    st.var("v_normalizedFertDist").L[(r, g, f, d)] = x / mode
        if a.aggregates_only or a.balance_only or a.store_only:
            d = (compare_aggregates(st, capri, year_sets) if a.aggregates_only else
                 compare_store(st, capri, year_sets) if a.store_only else compare_balance(st, capri, year_sets))
            d.insert(0, "ms", cc)
            frames.append(d)
            continue
        m, obj = FM.m_fertDist(st, cs_hard=(a.cs == "hard"))
        print(f"{cc}: {len(m.X)} variables, {len(m.G)} rows, constant rows violated: "
              f"{[r for r in m.const_rows if abs(r[2]) > 1e-6][:5]}")
        out = T.solve_loop_m_fertDist(st, cs_hard=(a.cs == "hard")) if a.loop else FM.solve_m_fertDist(m, obj)
        print(f"{cc}: {out['status']}, objective {out['objective']:.6f}, largest violation {out['max_violation']:.2e}"
              + (f", tries {out['Try']}, widenings {out['WidenBounds']}" if a.loop else ""))
        d = compare(st, capri)
        if a.per_crop:
            d = pd.concat([d, compare_per_crop(st)], ignore_index=True)
        d.insert(0, "ms", cc)
        frames.append(d)
    d = pd.concat(frames, ignore_index=True)
    if a.out:
        d.to_csv(a.out, index=False)
    print(d.groupby(["ms", "variable", "result"]).size().unstack(fill_value=0).to_string())
    bad = d[d.result != "within 1%"].sort_values("rel", ascending=False)
    if len(bad):
        print("\nlargest gaps:\n" + bad.head(25).to_string(index=False))


if __name__ == "__main__":
    main()
