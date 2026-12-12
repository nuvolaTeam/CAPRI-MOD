"""The inputs of the methane per head (capri_mod/environmental/methane_per_head.py) from CAPRI's files, for a year's
data and its requirement call:

- CAPRI's raw methane tables (capri_data/sources/intermediate/envind: tools/build/build_gascoeff_tables.py), its
  digestibility table with the DEF_PRD fill and its grass N fixation (tools/lib/_capri_digest.py);
- MITERRA's tables (capri_data/2017/abatement/ammonia: RCEmissions, bNumAniRAINS, ControlStrategies, reducEmHouse,
  reducEmStorage) for the shares and CH4 losses of a MITERRA scenario year (envind/ammo.gms with %storgrazInv% off:
  capmod/create_sim_ini_gdx.gms l. 176-186 gives 2020 for a simulation year after 2010, envind/Miterra/
  scenario_settings.gms l. 90 gives 2000 in CAPREG);
- CAPRI's sets (capri_data/codes/capri).

    from methane_inputs import methane_inputs
    m = methane_inputs(DATA, regions, ms, p_technFact, st, scen_year=2020)
"""
from __future__ import annotations

import sys
import csv
from pathlib import Path

from capri_mod.data.definitions import capri_pairs, capri_set
from capri_mod.environmental import methane_per_head as mph

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
ENV = DATA_DIR / "sources" / "intermediate" / "envind"
AMMO = DATA_DIR / "2017" / "abatement" / "ammonia"


def _src(name: str, keys: tuple) -> dict:
    from _sources_io import source_records
    return {tuple(r[k] for k in keys): float(r["value"]) for r in source_records(ENV / f"{name}.parquet")}


def raw_tables() -> dict:
    """CAPRI's raw methane tables as gascoeff.gms loads them."""
    return {"EMISCALC0": _src("capri_emiscalc0", ("region", "act", "tech", "item")),
            "p_tier1EmFactManMgt0": _src("capri_tier1_manure_ef", ("region", "act", "tech", "clim")),
            "p_shareClimZone0": _src("capri_share_clim_zone", ("region", "clim")),
            "p_manureMgtShare0": _src("capri_manure_mgt_share", ("region", "act", "tech", "par", "clim", "mansys"))}


def miterra_tables() -> dict:
    """MITERRA's tables (capri_data/2017/abatement/ammonia), keyed as CAPRI's parameters."""
    spec = {"RCEmissions": ("region", "animal_mitt", "item"), "bNumAniRAINS": ("region", "animal_mitt", "year"),
            "ControlStrategies": ("region", "animal_mitt", "strategy", "item"),
            "reducEmHouse": ("region", "animal_mitt", "gas", "tech_class"),
            "reducEmStorage": ("region", "animal_mitt", "gas", "tech_class")}
    out = {}
    for name, keys in spec.items():
        with open(AMMO / f"{name}.csv", newline="") as f:
            out[name] = {tuple(r[k] for k in keys): float(r["value"]) for r in csv.DictReader(f)}
    return out


def miterra_sets() -> dict:
    """CAPRI's sets of MITERRA's types (capri_data/codes/capri)."""
    one = ("atGrazingExtra", "ani_Liq", "POULTRY", "MDACT", "ManuType", "MACT")
    two = ("ms_to_country", "pact_to_atModel", "atModel_to_PACT", "manuType_to_atModel", "DACT_TO_PACT")
    return {**{s: tuple(capri_set(s)) for s in one}, **{s: tuple(capri_pairs(s)) for s in two}}


def methane_inputs(DATA: dict, regions: set, ms: str, p_technFact: dict, st, scen_year: int,
                   p_Nemidat: dict | None = None, ghgAbatement: bool = False) -> mph.MethaneInputs:
    """MethaneInputs of a member state's regional units: DATA {(region, col, row): value} at "Y"; p_technFact
    {(region, activity, item, A): share} (the LEVL ones are taken); st the requirement call's state (its p_animReq,
    p_animReqSubEne, p_animProdDays); MITERRA's shares and CH4 losses of scen_year, or p_Nemidat as given."""
    import _capri_digest as cd
    RU = tuple(sorted(r for r in regions if r in set(capri_set("RU"))))
    mr = set(capri_pairs("MAP_RR"))
    MS_of = {r: ms for r in RU if r == ms or (ms, r) in mr}
    if p_Nemidat is None:
        p_Nemidat = mph.miterra_nemidat(scen_year, (ms,), tuple(capri_set("AACT")), miterra_tables(), miterra_sets())
    rates, biofix = cd.nfix_rates()
    return mph.MethaneInputs(
        RU=RU, MS_of=MS_of, MAACT=tuple(capri_set("MAACT")), CATACT=tuple(capri_set("CATACT")),
        A=tuple(capri_set("A")), DATA=DATA,
        p_technFact={(r, a, t): v for (r, a, i, t), v in p_technFact.items() if i == "LEVL"},
        p_animReq=dict(st.p_animReq), p_animReqSubEne=dict(st.p_animReqSubEne), p_animProdDays=dict(st.p_animProdDays),
        p_Nemidat=p_Nemidat, p_nfixRate_gras=rates, nfix_default=biofix, digestpar=cd.table(),
        FEED_TO_O=tuple(capri_pairs("FEED_TO_O")), RS=tuple(capri_set("RS")), CLIMALL=tuple(capri_set("CLIMALL")),
        CLIM=tuple(capri_set("CLIM")), CLIMCELS=tuple(capri_set("CLIMCELS")), CLIMCOOL=tuple(capri_set("CLIMCOOL")),
        CLIMTEMP=tuple(capri_set("CLIMTEMP")), CLIMWARM=tuple(capri_set("CLIMWARM")), EUGR=tuple(capri_set("EUGR")),
        ManSys=tuple(capri_set("ManSys")), EUGR_TO_MS=tuple(capri_pairs("EUGR_TO_MS")),
        SUBENE=tuple(capri_set("SUBENE")), ghgAbatement=ghgAbatement, **raw_tables())


def data_at(D, regions: set, t: str = "Y") -> dict:
    """{(region, col, row): value} of a year's data (load_base_data_and_trends.Data) at t for the regions."""
    out = {}
    for (tt, c, w), dd in D.c.items():
        if tt == t:
            for r, v in dd.items():
                if r in regions:
                    out[(r, c, w)] = v
    return out


def with_report_rations(DATA: dict, v_feedInpCoeff: dict, p_maxFeedShare: dict, p_technFact: dict,
                        fleg_at_simy: bool = False) -> dict:
    """DATA {(region, col, row): value} with the rations DATA(RU, MAACT, FEED) of the report at the solution
    (reports/sol_simy.gms l. 254-257: capri_mod/coupling/equations/sol_simy.DATA_FEED_SIMY), from the feed input
    coefficients v_feedInpCoeff {(RU, MAACT, A, FEED)} and the levels v_actLevl = LEVL x p_technFact(RU, MAACT, "LEVL",
    A) (capmod/create_sim_ini_gdx.gms l. 201), for every activity with a level and coefficients. At the start of a
    calibrated baseline these are the start's coefficients, which the solution reproduces (CAPRI's 2030 reference:
    tools/build/build_ration_trajectory_2030.py). The year's data at "Y" carry the trend rations ("TRD",
    create_sim_ini_gdx.gms l. 311), which CAPRI's supply model's methane rests on with %ghgAbatement% on (envind/
    gases.gms l. 400-403, its NOTE1 and NOTE2); the reports' methane takes the solution's.

    And without FLEG (KNOWN_ISSUES K246): the report calls digestibility.gms at '%SIMY%' (reports/gases_thread.gms
    l. 129-130), whose OFAR composition reads DATA(RU, "FLEG", "LEVL", %1) (l. 56-58), and CAPRI's data carry FLEG at
    "Y" and "BAS" only (sim_ini_21730; no report writes it at the simulation year, reports/margcr.gms l. 397 reads it at
    "Y"): the statement does not apply and OFAR keeps def_digestibility.gms's table row (EU.DCOL.OFAR, l. 117). The
    ini run's p_emisFeed GE of FOFA is that row's 4.1154 in every French cell; with FLEG the port's was 0.7-1.3% above.
    fleg_at_simy=True keeps FLEG (the mix of grass and legumes, as CAPRI's own call at "Y" in capmod.gms l. 1106 has it:
    not CAPRI's reported methane)."""
    from capri_mod.coupling.equations.sol_simy import DATA_FEED_SIMY
    feeds = tuple(capri_set("FEED"))
    acts = {(r, a) for (r, a, _t, _f) in v_feedInpCoeff}
    out = dict(DATA)
    for r, a in acts:
        lv = DATA.get((r, a, "LEVL"), 0.0)
        if not lv:
            continue
        act = {t: lv * s for (rr, aa, i, t), s in p_technFact.items() if rr == r and aa == a and i == "LEVL" and s}
        for f in feeds:
            act_f = {t: x for t, x in act.items() if p_maxFeedShare.get((r, a, t, f))}
            fic = {t: v_feedInpCoeff.get((r, a, t, f), 0.0) for t in act_f}
            out[(r, a, f)] = DATA_FEED_SIMY(fic, act_f, lv)
    if not fleg_at_simy:
        for k in [k for k in out if k[1] == "FLEG"]:
            del out[k]
    return out
