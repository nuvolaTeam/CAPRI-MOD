"""CAPREG's base-year fertiliser distribution (capreg.gms l. 2086-2110, fert/ferttrm_bas.gms): the steps before the
estimation model that the port runs on CAPREG's base-year state (plans/BASE_YEAR_CALIBRATIONS_PORT_2026-12-09.md,
section 2, R2).

The crops' nutrient needs the estimation reads are fert/fertned.gms's retention, written at capreg.gms l. 2090 ("to
correct N,P,K from straw remaining on field"). CAPREG's stored base year (res_17<CC>'s DATA2 at "Y") holds instead the
managed need that fert/calc_managed_need.gms writes after the estimation (capreg.gms l. 2431: the retention times the
estimated need factors, the technologies' yield and need shifts), so the port recomputes the retention with the model's
port of fertned.gms (capri_mod/supply/equations/fertned.py; CAPREG's global CropResi_IDEAG_NG is off,
capreg/set_global_variables.gms l. 92, so fertned's "old code" holds, as in the simulation). The crops' deliveries
(MANN, MANP, MANK) are not changed after l. 2090 and are read as stored.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from capri_mod.csvio import read_csv

from capri_mod.supply.equations import fertned as FN

ROOT = Path(__file__).resolve().parents[3]
#: fertned.gms's arguments per CAPREG region, crop and nutrient at 2017, from res_17's DATA2 and CAPRI's constants
#: (tools/build/build_capri_crop_n_coefs.py --year 2017)
FERTNED_PARTS_2017 = ROOT / "capri_data" / "2017" / "environment" / "capri_crop_fertned_parts_2017.csv"


def fertned_parts(path: Path = FERTNED_PARTS_2017) -> dict:
    """{(region, crop, nutrient): {FERTNED_PARTS column: value}} of the builder's table."""
    t = read_csv(path)
    cols = list(FN.FERTNED_PARTS)
    return {(r, c, n): dict(zip(cols, vals)) for r, c, n, *vals
            in t[["capri_region", "crop", "nutrient", *cols]].itertuples(index=False, name=None)}


def DATA_FNUT_retention(DATA: dict, units, MS: str, MCACT, FNUT, PACT_TO_Y: dict, parts: dict,
                        DATA_MS: dict | None = None) -> None:
    r"""The crops' nutrient retention per ha, DATA(RS, crop, FNUT, "Y"), of the member state's regional units, as
    fert/fertned.gms sets it (DATA is changed in place).

    CAPRI's GAMS (fert/fertned.gms l. 82-99, 169-178 (CropResi_IDEAG_NG off), 233):

       p_dataCopy(RS,%pacts%,"O_HP",%Y%) $ (not p_dataCopy(RS,%pacts%,"LEVL",%Y%)) = 0;
       p_dataCopy(RS,%pacts%,"O_HP",%Y%)
          $ ( (NOT SUM( PACT_TO_Y(%pacts%,curRows), p_dataCopy(RS,%pacts%,curRows,%Y%))) $ p_dataCopy(RS,%pacts%,"LEVL",%Y%)) = 0;
       p_dataCopy(MS,%pacts%,"O_HP",%Y%) $ (NOT p_dataCopy(MS,%pacts%,"O_HP",%Y%))
            = SUM( PACT_TO_Y(%pacts%,curRows), p_dataCopy(MS,%pacts%,curRows,%Y%));
       p_dataCopy(RS,%pacts%,"O_HP",%Y%) $ ( (NOT p_dataCopy(RS,%pacts%,"O_HP",%Y%)) $ p_dataCopy(RS,%pacts%,"LEVL",%Y%))
              = SUM(PACT_TO_Y(%pacts%,curRows), p_dataCopy(RS,%pacts%,curRows,%Y%)
                      * SUM(Map_RR(MS,RS), p_dataCopy(MS,%pacts%,"O_HP",%Y%)/p_dataCopy(MS,%pacts%,curRows,%Y%)))
                                  $ SUM(Map_RR(MS,RS), p_dataCopy(MS,%pacts%,"O_HP",%Y%));
       DATA(RS,%pacts%,FNUT,%Y%) $  p_dataCopy(RS,%pacts%,"LEVL",%Y%) = 0;
       DATA(RS,%pacts%,FNUT,%Y%) $  (not p_dataCopy(RS,%pacts%,"O_HP",%Y%)) = 0;
       ...
       DATA(RS,%pacts%,FNUT,%Y%) $ (p_dataCopy(RS,%pacts%,"LEVL",%Y%) $ p_dataCopy(RS,%pacts%,"O_HP",%Y%))
            = MIN(MAXF(FNUT)*(1 + 1 $ doubleMaxf(%pacts%))
                ,SUM( PACT_TO_Y(%pacts%,curRows),
                    MAX(15.0,  p_dataCopy(RS,%pacts%,"O_HP",%Y%)*0.001 * p_cropNeed(RS,curRows,FNUT,%Y%)
                             + p_dataCopy(RS,%pacts%,"STRA",%Y%)*0.001 * p_cropNeed(RS,"STRA",FNUT,%Y%))));
       ...
       DATA(RS,"FALL",FNUT,%Y%) = 0.0;

    At CAPREG's base year DATA holds the smoothed yields O_HP (the regional ones from the member state's ratio where
    missing, FN.O_HP). The need per t of the main output and of the straw (p_cropNeed), the caps and the straw yield
    come from fertned's arguments per region and crop (parts, fertned_parts). A crop with a level but no main-output
    yield gets no need; so does fallow land. PACT_TO_Y {crop: its main outputs}. DATA_MS: where the member state's
    records are read (default DATA)."""
    units = tuple(units)
    D_MS = DATA if DATA_MS is None else DATA_MS
    for crop in MCACT:
        outputs = PACT_TO_Y.get(crop, ())
        y_ms = sum(D_MS.get((MS, crop, o), 0.0) for o in outputs)
        o_hp_ms = D_MS.get((MS, crop, "O_HP"), 0.0) or y_ms
        for r in units:
            lev = DATA.get((r, crop, "LEVL"), 0.0)
            y = sum(DATA.get((r, crop, o), 0.0) for o in outputs)
            o_hp = DATA.get((r, crop, "O_HP"), 0.0) if (lev and y) else 0.0
            if lev and y and not o_hp and o_hp_ms:
                o_hp = FN.O_HP(y, lev, o_hp_ms, y_ms)
            for f in FNUT:
                key = (r, crop, f)
                p = parts.get(key)
                if crop == "FALL" or not (lev and o_hp) or p is None:
                    if lev or key in DATA:
                        DATA[key] = 0.0
                    continue
                DATA[key] = FN.DATA_FNUT_yield(o_hp, p["stra"], [p["need_main"]], p["need_stra"], p["maxf"],
                                               bool(p["double_maxf"]))


def p_emiLoss_GasRunTot_animals(DATA: dict, units, MAACT) -> dict:
    r"""The animals' N losses at the tail (gaseous and runoff) as a share of their N excretion at the base year,
    {(unit, animal, "N", "GASRUNTOT"): share}, from CAPREG's base year: (GASANI + RUNANI) / MANN of res_17's DATA.

    CAPREG recomputes p_emiLoss after the feed distribution (capreg.gms l. 2076: envind/ammo.gms with the base year's
    excretion), so the time series file's p_emiLoss (its task's) is not the estimation's: Denmark's sows 0.3467 there,
    0.3514 at the base year. envind/ammo.gms at the base year is not ported yet; its result is read back from the items
    CAPREG reports with the same p_emiLoss (reports/calc_nbalance.gms: GASANI = MANN x GasTot, RUNANI = MANN x
    RunTot per head). Checked on Denmark: the manure N at the farm, 292.932 kt, then equals the sum of CAPRI's
    estimated manure flows to the crop groups (the time series file's shares give 293.618). A unit or animal without
    MANN keeps the time series file's share."""
    out = {}
    for r in units:
        for a in MAACT:
            mann = DATA.get((r, a, "MANN"), 0.0)
            if mann:
                out[(r, a, "N", "GASRUNTOT")] = (DATA.get((r, a, "GASANI"), 0.0) + DATA.get((r, a, "RUNANI"), 0.0)) / mann
    return out


def DATA_DACT_LEVL(DATA: dict, regions, DACT, DACT_TO_PACT, MACT) -> None:
    r"""The data aggregates' levels as envind/ammo.gms leaves them before the estimation (DATA changed in place): the
    sum of their animal members of MACT, so 0 for the aggregates without one (GRAS, NONF, OSET, SETA).

    CAPRI's GAMS (envind/ammo.gms l. 645; capreg.gms l. 2076 runs it at "Y" after the feed distribution):

        %DATA%(RS,DACT,"LEVL",%lY%) = sum(DACT_TO_PACT(DACT,MACT), %DATA%(RS,MACT,"LEVL",%lY%));

    MACT holds DCOL, DCOH, BULL, BULH, HEIL, HEIH (sets.gms l. 2308). CAPREG sets grassland's level again only after
    the estimation (capreg.gms l. 2134), so at the estimation DATA(region, "GRAS", "LEVL") is 0 and the regional rate
    prior IFAReg_ is not generated for grassland (fert/fert_mod.gms l. 289); res_17 holds the level written after.
    DACT_TO_PACT: (aggregate, activity) pairs."""
    mact = set(MACT)
    for r in regions:
        for d in DACT:
            v = sum(DATA.get((r, a, "LEVL"), 0.0) for agg, a in DACT_TO_PACT if agg == d and a in mact)
            if v or (r, d, "LEVL") in DATA:
                DATA[(r, d, "LEVL")] = v


def DATA_LEVL_calc_aver(DATA: dict, DATA_years: dict, regions, cols, AYEARS) -> None:
    r"""The levels of columns that no step between CAPREG's averaging and the estimation writes again, as the averaging
    leaves them (DATA changed in place): the mean over the base period's years of the time series task's levels, over
    all the years, where one year has one; no level otherwise.

    CAPRI's GAMS (capreg/calc_aver.gms l. 81-83; capreg.gms l. 1711 calls it at "Y"):

        DATA(RS,COLS,ROWS,"%1") = 0;
        DATA(RS,COLS,ROWS,"%1") $ sum(AYEARS $ (abs(DATA(RS,COLS,ROWS,AYEARS)) gt eps),1)
        = SUM(AYEARS, DATA(RS,COLS,ROWS,AYEARS))/CARD(AYEARS);

    Used for the crop groups the estimation's regional rate prior reads (IFAReg_, fert/fert_mod.gms l. 289,
    DATA(region, group, "LEVL")) that are no production activities (CERE, PERM, VEGE ...): res_17 holds the levels the
    aggregation writes after the estimation (capreg.gms l. 2126). The time series file has VEGE's level only at the
    member state, for instance, and CAPRI's estimation used the vegetables' rate prior exactly there.
    DATA_years {(region, column, "LEVL", year): value}; AYEARS the base period's years (fert/ferttrm_bas.py AYEARS)."""
    for r in regions:
        for c in cols:
            vals = [DATA_years.get((r, c, "LEVL", y), 0.0) for y in AYEARS]
            if any(abs(v) > 0.0 for v in vals):
                DATA[(r, c, "LEVL")] = sum(vals) / len(AYEARS)
            else:
                DATA.pop((r, c, "LEVL"), None)


def RUNR_at_calc_managed_need(RU_of_ms, DATA: dict) -> list:
    r"""The regions fert/calc_managed_need.gms runs on in CAPREG's base-year task (capreg.gms l. 2431): RUNR as the
    supply models' calibration loop leaves it (supply/pmp.gms l. 231-236, included at capreg.gms l. 2383), the last
    regional unit of the member state, in CAPRI's order, with utilised agricultural area:

      LOOP(RU_MS(RU,MS) $ DATA(RU,"UAAR","LEVL","Y"),
          option kill=RUNR;
          RUNR(RU) = YES;
          ...
      );

    Nothing between l. 2383 and l. 2431 assigns RUNR, so only that unit's crops get the managed need (and its GROF the
    managed total); the other units keep the retention and the estimation's GROF x CORF (ferttrm_cor_tj.gms l. 2113),
    as CAPREG's stored base year (res_17) shows. RU_of_ms: the member state's regional units in CAPRI's RU order."""
    last = [u for u in RU_of_ms if DATA.get((u, "UAAR", "LEVL"), 0.0)]
    return last[-1:]
