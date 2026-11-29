r"""CAPRI's landscape features for biodiversity (envind/landscape.gms, star 3.0; %ghgTechBiod%): the six features
(hedge, othWood: woody; fieldMarg, othGras, flowStrip: grassy; smallWet: wet), their initial and maximum shares of the
UAA, their effects, cost and calibration per regional unit, and their interplay with the buffer strips (%ghgTechBuff%:
the features net of the strips' initial area, their effects scaled by the strips', the strips' maximum shares cut where
the options' cumulative reduction of leaching or runoff could pass 100%). tools/build/build_landscape_options.py calls
the functions for CAPRI's settings premCapMitTech off (l. 139-175 and 476-504 are commented out) and ghgTechCali off.

CAPRI sets hedges' othImpact cropyld (0.84, l. 209), but no row of the supply model and no report reads it (the yield
factor e_yldMit_ and the report's p_yldMit take the tillage options and the buffer strips only): not ported.
"""
from __future__ import annotations

from typing import Dict, Iterable, Mapping, Tuple

from capri_mod.units import M_C, M_CO2
from capri_mod.supply.equations import buffer_strips as _B

#: CAPRI's mitiTechBiod (sets.gms l. 9177-9189), mitiTechWood (l. 9194-9198) and mitiTechGrsy (l. 9200-9205)
MITI_TECH_BIOD = ("flowStrip", "hedge", "fieldMarg", "smallWet", "othWood", "othGras")
MITI_TECH_WOOD = ("hedge", "othWood")
MITI_TECH_GRSY = ("flowStrip", "fieldMarg", "othGras")
#: CAPRI's FeatChar (l. 21)
FEAT_CHAR = ("total", "woody", "grassy", "wet", "stony", "woodygrassy")
#: the maximum share of every feature (l. 180-183), and the area at which the literature's full effects on runoff,
#: leaching and erosion hold (l. 218-220, 232)
MAX_SHARE_FLOOR = 0.06
AREA_FULL_EFFECT = 0.13
AREA_FULL_EFFECT_WET = 0.1
#: CAPRI's place-holder cost per ha of UAA and unit share, EUR (l. 327-334: "cost should come from a specific study")
COST_PAR_LIN = {"hedge": 100.0, "flowStrip": 100.0, "fieldMarg": 100.0, "smallWet": 100.0}


def p_featCharShares_ru(table: Mapping[str, float], nuts2: Mapping[str, float], national: Mapping[str, float]
                        ) -> Dict[str, float]:
    r"""p_featCharShares(ru, FeatChar): the region's landscape features by type, % of the UAA: CAPRI's table (LUCAS,
    national values, l. 22-53) where the region is in it, else the NUTS 2 data (dat/envind/landscape_nuts2.gdx
    p_featCharShares0), the total as the sum of the types where missing, then any type still missing from the member
    state's row; woodygrassy the sum of woody and grassy. table, nuts2: {FeatChar: %} of the region's own row in the
    table and in the NUTS 2 data; national: its member state's row in the table (map_rr(nuts0, ru)). A missing value
    or 0 is missing (GAMS stores no zeros).

    CAPRI's GAMS (envind/landscape.gms l. 58-63):

        p_featCharShares(ru,FeatChar) $ (not p_featCharShares(ru,FeatChar)) = p_featCharShares0(ru,FeatChar);
        p_featCharShares(ru,"total") $ (not p_featCharShares(ru,"total")) = p_featCharShares(ru,"woody") + p_featCharShares(ru,"grassy") + p_featCharShares(ru,"wet") + p_featCharShares(ru,"stony");

        p_featCharShares(ru,FeatChar) $ ((not p_featCharShares(ru,FeatChar)) and sum(map_rr(nuts0,ru), p_featCharShares(nuts0,FeatChar))) = sum(map_rr(nuts0,ru),p_featCharShares(nuts0,FeatChar));

        p_featCharShares(ru,"woodygrassy") = p_featCharShares(ru,"woody") + p_featCharShares(ru,"grassy");

    Departures from CAPRI: none."""
    out = {k: float(v) for k, v in table.items() if v}
    for k, v in nuts2.items():
        if v and not out.get(k):
            out[k] = float(v)
    if not out.get("total"):
        t = sum(out.get(k, 0.0) for k in ("woody", "grassy", "wet", "stony"))
        if t:
            out["total"] = t
    for k, v in national.items():
        if v and not out.get(k):
            out[k] = float(v)
    out["woodygrassy"] = out.get("woody", 0.0) + out.get("grassy", 0.0)
    return out


def p_featCharShares_noBuff(shares: Mapping[str, float], buff_area_ini: float) -> Dict[str, float]:
    r"""With the buffer strips (%ghgTechBuff% 1): the woody and grassy features net of the strips' initial area (a
    legal requirement), split by the features' own woody and grassy shares. buff_area_ini: the sum over the classes
    and targets of iniShare x othImpact cropyld (the strips' share of the UAA, counted once per target).

    CAPRI's GAMS (envind/landscape.gms l. 118-127):

        $iftheni %ghgTechBuff% == 1
        p_woodGras(ru,"woody") $ p_featCharShares(ru,"woodygrassy") = p_featCharShares(ru,"woody") / p_featCharShares(ru,"woodygrassy");
        p_woodGras(ru,"grassy") $ p_featCharShares(ru,"woodygrassy") = p_featCharShares(ru,"grassy") / p_featCharShares(ru,"woodygrassy");

        p_featCharShares(ru,"woodygrassy") = Max(0, p_featCharShares(ru,"woodygrassy")
            - sum((mitiTechBuff,targNitr), p_ghgMiti(ru,"cropMiti",mitiTechBuff,targNitr,"iniShare") * p_ghgMiti(ru,"cropMiti",mitiTechBuff,targNitr,"cropyld")) * 100 / 2);

        p_featCharShares(ru,"woody") = p_featCharShares(ru,"woodygrassy") * p_woodGras(ru,"woody");
        p_featCharShares(ru,"grassy") = p_featCharShares(ru,"woodygrassy") * p_woodGras(ru,"grassy");
        $endif;

    Departures from CAPRI: none."""
    out = dict(shares)
    wg = float(out.get("woodygrassy", 0.0))
    wood = float(out.get("woody", 0.0)) / wg if wg else 0.0
    gras = float(out.get("grassy", 0.0)) / wg if wg else 0.0
    out["woodygrassy"] = max(0.0, wg - float(buff_area_ini) * 100.0 / 2.0)
    out["woody"] = out["woodygrassy"] * wood
    out["grassy"] = out["woodygrassy"] * gras
    return out


def IniShare_biod(shares: Mapping[str, float]) -> Dict[str, float]:
    r"""The features' initial shares of the UAA from the region's features (%): half the woody features hedges and
    half other woody ones; the grassy ones 40% field margins, 40% other grassy, 20% flower strips; 10% of the wet ones
    small wetlands.

    CAPRI's GAMS (envind/landscape.gms l. 128-137):

        * for hedges, for simplicity we assume that woody features are equally split between single trees, groups of trees, trees in line and hedgerows
        * trees in line are supposed to have similar impacts as hedgerows. So, without other sources of information, 50% may be assumed to be under hedgerows
        p_ghgMiti(ru,"cropMiti","hedge","bioDiv","iniShare") = p_featCharShares(ru,"woody") / 100 * 0.5;
        p_ghgMiti(ru,"cropMiti","othWood","bioDiv","iniShare") = p_featCharShares(ru,"woody") / 100 * 0.5;
        * for grassy we assume that they are split between field margins, other grassy elements and flower strips by 40%, 40% and 20%
        p_ghgMiti(ru,"cropMiti","fieldMarg","bioDiv","iniShare") = p_featCharShares(ru,"grassy") / 100 * 0.4;
        p_ghgMiti(ru,"cropMiti","othGras","bioDiv","iniShare") = p_featCharShares(ru,"grassy") / 100 * 0.4;
        p_ghgMiti(ru,"cropMiti","flowStrip","bioDiv","iniShare") = p_featCharShares(ru,"grassy") / 100 * 0.2;
        * for small wetlands we assume that 10% of wet elements fall ins this category
        p_ghgMiti(ru,"cropMiti","smallWet","bioDiv","iniShare") = p_featCharShares(ru,"wet") / 100 * 0.1;

    Departures from CAPRI: none."""
    w, g, wet = (float(shares.get(k, 0.0)) / 100.0 for k in ("woody", "grassy", "wet"))
    return {"hedge": w * 0.5, "othWood": w * 0.5, "fieldMarg": g * 0.4, "othGras": g * 0.4, "flowStrip": g * 0.2,
            "smallWet": wet * 0.1}


def MaxShare_biod(ini: Mapping[str, float]) -> Dict[str, float]:
    r"""The features' maximum shares: 6% of the UAA, or the initial share where larger (small woody features beyond
    6% add no biodiversity, Valle et al. 2023; assumed for the others too).

    CAPRI's GAMS (envind/landscape.gms l. 177-183):

        * From literature we have evidence that small woody features beyond 6% of area do not have significant positive impacts on biodiversity any more.
        * See Valle, C. et al 2023, Farmland biodiversity benefits from small woody features
        * therefore, for the moment we set the maxshare to 6% although we do not have similar evidence from grassy landscape elements
        p_ghgMiti(ru,"cropMiti","hedge","bioDiv","MaxShare") = max(0.06,p_ghgMiti(ru,"cropMiti","hedge","bioDiv","iniShare"));
        p_ghgMiti(ru,"cropMiti","fieldMarg","bioDiv","MaxShare") = max(0.06,p_ghgMiti(ru,"cropMiti","fieldMarg","bioDiv","iniShare"));
        p_ghgMiti(ru,"cropMiti",mitiTechBiod,"bioDiv","MaxShare") $ (not p_ghgMiti(ru,"cropMiti",mitiTechBiod,"bioDiv","MaxShare"))
           = max(0.06,p_ghgMiti(ru,"cropMiti",mitiTechBiod,"bioDiv","iniShare"));

    Departures from CAPRI: none."""
    return {t: max(MAX_SHARE_FLOOR, float(ini.get(t, 0.0))) for t in MITI_TECH_BIOD}


def noc_iniShare_biod(ini: Mapping[str, float]) -> float:
    r"""noc's initial share: 1 - the features' initial shares (before l. 239-240 scales them).

    CAPRI's GAMS (envind/landscape.gms l. 185-187):

        p_ghgMiti(ru,"cropMiti","noc","bioDiv","MaxShare") = 1;
        * should be one minus the sum over all landscape features
        p_ghgMiti(ru,"cropMiti","noc","bioDiv","iniShare") = 1 - sum(mitiTechBiod,p_ghgMiti(ru,"cropMiti",mitiTechBiod,"bioDiv","iniShare"));

    Departures from CAPRI: none."""
    return 1.0 - sum(float(ini.get(t, 0.0)) for t in MITI_TECH_BIOD)


def othImpact_co2seq_biod(socCrop: float, years: float) -> Dict[str, float]:
    r"""The features' soil carbon gained per ha of UAA, unit share and year, t CO2 (negative): hedges and other woody
    features +32% of the crop land's soil carbon (Drexler et al. 2021), field margins, other grassy features and flower
    strips +25% (Van Vooren et al. 2017), over at least 20 years; small wetlands none. socCrop: p_socData(ru, "crop"),
    t C per ha (dat/envind/soc_data.gdx); years: CALYEA(sim) - CALYEA(BAS).

    CAPRI's GAMS (envind/landscape.gms l. 195-205):

        p_ghgMiti(ru,"cropMiti","hedge","othImpact","co2seq") = (-1) * p_socLandscape(ru,"crop") * 0.32 / max(20,(CALYEA("20%SIM%")-CALYEA("BAS"))) * 44/12;

        * Van Vooren et al. 2017 report an increase of 25% of total soc and 37% of upper 30 cm soc layer; we divide by 20 years
        p_ghgMiti(ru,"cropMiti","fieldMarg","othImpact","co2seq") = (-1) * p_socLandscape(ru,"crop") * 0.25 / max(20,(CALYEA("20%SIM%")-CALYEA("BAS"))) * 44/12;

        * we assume the same values for flower strips and other grassy elements as for field margins
        p_ghgMiti(ru,"cropMiti","flowStrip","othImpact","co2seq") = p_ghgMiti(ru,"cropMiti","fieldMarg","othImpact","co2seq");
        p_ghgMiti(ru,"cropMiti","othGras","othImpact","co2seq") = p_ghgMiti(ru,"cropMiti","fieldMarg","othImpact","co2seq");

        * we assume the same values for other woody elements as for hedges
        p_ghgMiti(ru,"cropMiti","othWood","othImpact","co2seq") = p_ghgMiti(ru,"cropMiti","hedge","othImpact","co2seq");

    Departures from CAPRI: none."""
    T = max(20.0, float(years))
    h = (-1.0) * float(socCrop) * 0.32 / T * M_CO2 / M_C
    f = (-1.0) * float(socCrop) * 0.25 / T * M_CO2 / M_C
    return {"hedge": h, "othWood": h, "fieldMarg": f, "flowStrip": f, "othGras": f}


def othImpact_runoff_biod(MaxShare: Mapping[str, float], arb_levl: float, UAAR: float) -> Dict[str, Dict[str, float]]:
    r"""The features' reduction of leaching (no3lea) and runoff (no3run) per unit share of the UAA: the literature's
    full effect at 13% of the area (hedges -60% leaching, -76% runoff; field margins -60%, -80%; Van Vooren et al.
    2017), times the arable activities' share of the UAA; small wetlands -40% each at 10% of the area (Carstensen et al.
    2020). arb_levl: the sum over arbAct of DATA(ru, LEVL, Y); UAAR: DATA(ru, UAAR, LEVL, Y). Only the features with an
    effect are returned.

    CAPRI's GAMS (envind/landscape.gms l. 221-234):

        p_ghgMiti(ru,"cropMiti","hedge","othImpact","no3lea") $ (p_ghgMiti(ru,"cropMiti","hedge","BioDiv","maxShare") and data(ru,"uaar","levl","y"))
           = 0.6 / 0.13 * sum(arbact,data(ru,arbact,"levl","y")) / data(ru,"uaar","levl","y");
        p_ghgMiti(ru,"cropMiti","hedge","othImpact","no3run") $ (p_ghgMiti(ru,"cropMiti","hedge","BioDiv","maxShare") and data(ru,"uaar","levl","y"))
           = 0.76 / 0.13 * sum(arbact,data(ru,arbact,"levl","y")) / data(ru,"uaar","levl","y");
        p_ghgMiti(ru,"cropMiti","fieldMarg","othImpact","no3lea") $ (p_ghgMiti(ru,"cropMiti","fieldMarg","BioDiv","maxShare") and data(ru,"uaar","levl","y"))
           = 0.6 / 0.13 * sum(arbact,data(ru,arbact,"levl","y")) / data(ru,"uaar","levl","y");
        p_ghgMiti(ru,"cropMiti","fieldMarg","othImpact","no3run") $ (p_ghgMiti(ru,"cropMiti","fieldMarg","BioDiv","maxShare")  and data(ru,"uaar","levl","y"))
           = 0.8 / 0.13 * sum(arbact,data(ru,arbact,"levl","y")) / data(ru,"uaar","levl","y");
        * Carstensen et al., 2020 reports
        * -41% of nitrates leaching and runoff for small wetalnds
        * -33% of phosphorous leaching and runoff for small wetlands
        * We do not know the area share of small wetlands in Cartensem et al and for the moment assume 10% area share for the full mean effect reported by the literature reviews
        p_ghgMiti(ru,"cropMiti","smallWet","othImpact","no3lea") $ p_ghgMiti(ru,"cropMiti","smallWet","BioDiv","maxShare") = 0.4 / 0.1;
        p_ghgMiti(ru,"cropMiti","smallWet","othImpact","no3run") $ p_ghgMiti(ru,"cropMiti","smallWet","BioDiv","maxShare") = 0.4 / 0.1;

    Departures from CAPRI: none."""
    out = {}
    a = float(arb_levl) / float(UAAR) if UAAR else 0.0
    if MaxShare.get("hedge") and UAAR:
        out["hedge"] = {"no3lea": 0.6 / AREA_FULL_EFFECT * a, "no3run": 0.76 / AREA_FULL_EFFECT * a}
    if MaxShare.get("fieldMarg") and UAAR:
        out["fieldMarg"] = {"no3lea": 0.6 / AREA_FULL_EFFECT * a, "no3run": 0.8 / AREA_FULL_EFFECT * a}
    if MaxShare.get("smallWet"):
        out["smallWet"] = {"no3lea": 0.4 / AREA_FULL_EFFECT_WET, "no3run": 0.4 / AREA_FULL_EFFECT_WET}
    return out


def mitiTechBiodRun(effects: Iterable[Mapping[str, Mapping[str, float]]]) -> Tuple[str, ...]:
    r"""mitiTechBiodRun: the features with a runoff or leaching effect in some region. effects: each region's
    othImpact_runoff_biod.

    CAPRI's GAMS (envind/landscape.gms l. 236-238):

        * in order to avoid troubles with the calculation of leaching and runoff effects we need to avoid initial adoption shares which lead to effects above 100%
        mitiTechBiodRun(mitiTechBiod) $ (sum(ru,p_ghgMiti(ru,"cropMiti",mitiTechBiod,"othImpact","no3run")) or sum(ru,p_ghgMiti(ru,"cropMiti",mitiTechBiod,"othImpact","no3lea"))) = yes;
        alias(mitiTechBiodRun,mitiTechBiodRun1);

    Departures from CAPRI: none."""
    on = set()
    for e in effects:
        on |= {t for t, v in e.items() if v.get("no3run") or v.get("no3lea")}
    return tuple(t for t in MITI_TECH_BIOD if t in on)


def IniShare_biod_runCap(ini: Mapping[str, float], run_techs: Iterable[str]) -> Dict[str, float]:
    r"""The initial shares of the features with a runoff or leaching effect scaled down to 13% of the UAA in sum where
    they exceed it, so the effects stay below 100%. run_techs: mitiTechBiodRun.

    CAPRI's GAMS (envind/landscape.gms l. 239-240):

        p_ghgMiti(ru,"cropMiti",mitiTechBiodRun,"BioDiv","iniShare") $ (sum(mitiTechBiodRun1,p_ghgMiti(ru,"cropMiti",mitiTechBiodRun1,"BioDiv","iniShare")) > 0.13)
           = p_ghgMiti(ru,"cropMiti",mitiTechBiodRun,"BioDiv","iniShare") * 0.13 / sum(mitiTechBiodRun1,p_ghgMiti(ru,"cropMiti",mitiTechBiodRun1,"BioDiv","iniShare"));

    Departures from CAPRI: none."""
    run = [t for t in MITI_TECH_BIOD if t in set(run_techs)]
    s = sum(float(ini.get(t, 0.0)) for t in run)
    out = {t: float(ini.get(t, 0.0)) for t in MITI_TECH_BIOD}
    if s > AREA_FULL_EFFECT:
        for t in run:
            out[t] = float(ini.get(t, 0.0)) * AREA_FULL_EFFECT / s
    return out


def _buff_red(buff: Mapping[Tuple[str, str], Mapping[str, float]], item_syn: str, item_man: str, share: str,
              NMIN: float, NMAN: float) -> float:
    """sum over the strip classes of the NO3SYN class's share x its item_syn, weighted by the mineral N, plus the
    NO3MAN class's share x its item_man, weighted by the manure N (0 without N)."""
    tot = float(NMIN) + float(NMAN)
    if not tot:
        return 0.0
    out = 0.0
    for t in _B.MITI_TECH_BUFF:
        s_, m_ = buff.get((t, "NO3SYN"), {}), buff.get((t, "NO3MAN"), {})
        out += (float(s_.get(share, 0.0)) * float(s_.get(item_syn, 0.0)) * float(NMIN) / tot
                + float(m_.get(share, 0.0)) * float(m_.get(item_man, 0.0)) * float(NMAN) / tot)
    return out


def othImpact_runoff_biod_buff(effects: Mapping[str, Mapping[str, float]], buff: Mapping[Tuple[str, str], Mapping],
                               NMIN: float, NMAN: float) -> Dict[str, Dict[str, float]]:
    r"""With the buffer strips: the features' effects times 1 - the strips' effect at their initial shares, so that
    the sum of the two reductions equals their product. buff: {(class, target): {"ini_share", "no3slea", "no3mlea",
    "no3srun", "no3mrun"}} (envind/bufferStrips.gms; no3slea and no3mlea are not set there: 0); NMIN, NMAN:
    DATA(ru, GROF, NMIN | NMAN, Y).

    CAPRI's GAMS (envind/landscape.gms l. 242-261):

        $iftheni %ghgTechBuff% == 1
        * impacts on leaching and runoff are calculated as additive effect to the impact of buffer strips, while a multiplicative calculation would be correct
        * this is done in order to avoid highly non-linear impacts in the supply model and complicate also the isolation of single effects in miti_report.gms
        * one of the problems is that we can end up with reduction rates above 100% which must be avoided, because the maxshare of buffer strips requires usually far below 10% of the area,
        * which is the upper limit of landscape elements. however, given the obligation for buffer strips reflected in the inishare we can reduce the error
        * example: 30 meters buffer strip reduces leaching by 85%, the obligatory buffer strip is 1 meter, which reduces leaching by 30%; 10% area of field margins reduces leaching by 40%
        * we assume the farmer applies the obligatory buffer strip and 5% of area as field margins
        * then the correct leaching would be: (1 - 0.3) * (1 - 0.2) = 0.56; however, without correction we would calculate (1 - 0.3 - 0.2) = 0.5
        * if we correct the leaching reduction factor of field margins to: 0.2 * (1 - 0.3) = 0.14 then the calculation is correct (1 - 0.3 - 0.14) = 0.56
        p_ghgMiti(ru,"cropMiti",mitiTechBiod,"othImpact","no3lea") =  p_ghgMiti(ru,"cropMiti",mitiTechBiod,"othImpact","no3lea")
             * (1 - sum(mitiTechBuff,(p_ghgMiti(ru,"cropMiti",mitiTechBuff,"no3syn","iniShare") * p_ghgMiti(ru,"cropMiti",mitiTechBuff,"othImpact","no3slea")
                                     * data(ru,"grof","nmin","y") / (data(ru,"grof","nmin","y") + data(ru,"grof","nman","y"))) $ (data(ru,"grof","nmin","y") + data(ru,"grof","nman","y"))
                                     + (p_ghgMiti(ru,"cropMiti",mitiTechBuff,"no3man","iniShare") * p_ghgMiti(ru,"cropMiti",mitiTechBuff,"othImpact","no3mlea")
                                     * data(ru,"grof","nman","y") / (data(ru,"grof","nmin","y") + data(ru,"grof","nman","y"))) $ (data(ru,"grof","nmin","y") + data(ru,"grof","nman","y"))));

        p_ghgMiti(ru,"cropMiti",mitiTechBiod,"othImpact","no3run") =  p_ghgMiti(ru,"cropMiti",mitiTechBiod,"othImpact","no3run")
             * (1 - sum(mitiTechBuff,(p_ghgMiti(ru,"cropMiti",mitiTechBuff,"no3syn","iniShare") * p_ghgMiti(ru,"cropMiti",mitiTechBuff,"othImpact","no3srun")
                                     * data(ru,"grof","nmin","y") / (data(ru,"grof","nmin","y") + data(ru,"grof","nman","y"))) $ (data(ru,"grof","nmin","y") + data(ru,"grof","nman","y"))
                                     + (p_ghgMiti(ru,"cropMiti",mitiTechBuff,"no3man","iniShare") * p_ghgMiti(ru,"cropMiti",mitiTechBuff,"othImpact","no3mrun")
                                     * data(ru,"grof","nman","y") / (data(ru,"grof","nmin","y") + data(ru,"grof","nman","y"))) $ (data(ru,"grof","nmin","y") + data(ru,"grof","nman","y"))));

    Departures from CAPRI: none."""
    fl = _buff_red(buff, "no3slea", "no3mlea", "ini_share", NMIN, NMAN)
    fr = _buff_red(buff, "no3srun", "no3mrun", "ini_share", NMIN, NMAN)
    return {t: {"no3lea": float(e.get("no3lea", 0.0)) * (1.0 - fl), "no3run": float(e.get("no3run", 0.0)) * (1.0 - fr)}
            for t, e in effects.items()}


def _area0(ini_biod: Mapping[str, float], buff: Mapping[Tuple[str, str], Mapping]) -> float:
    """max(0.1, the features' initial shares + the strips' initial area / 2): LscpFeatAll_'s limit."""
    return max(0.1, sum(float(ini_biod.get(t, 0.0)) for t in MITI_TECH_BIOD)
               + sum(float(b.get("ini_share", 0.0)) * float(b.get("cropyld", 0.0)) for b in buff.values()) / 2.0)


def p_leachRedMax(ini_biod: Mapping[str, float], effects: Mapping[str, Mapping[str, float]],
                  buff: Mapping[Tuple[str, str], Mapping], till: Mapping[str, Mapping[str, float]],
                  biochar: Mapping[str, float], NMIN: float, NMAN: float) -> float:
    r"""The cumulative reduction of leaching at the options' maximum shares: the features at the larger of 10% of the
    UAA and the features' and strips' initial area, with hedges' effect; the strips', the tillage options' and
    biochar's effects at their maximum shares. buff as othImpact_runoff_biod_buff's, with "max_share" and "cropyld";
    till {option: {"max_share", "no3slea", "no3mlea"}} (tillage_options.csv); biochar {"max_share", "no3lea"}
    (biochar_option.csv; {} without biochar, %ghgTechBioChar% 0).

    CAPRI's GAMS (envind/landscape.gms l. 263-273):

        * if still the cumulative effect of buffer strips, tillage practices, biochar and landscape features on runoff and leaching exceeds 100% we need to reduce the maxsahre of buffer strips
        p_leachRedMax(ru) = max(0.1,sum(mitiTechBiod,p_ghgMiti(ru,"cropMiti",mitiTechBiod,"Biodiv","iniShare"))
                                + sum((mitiTechBuff,targNitr),p_ghgMiti(ru,"cropMiti",mitiTechBuff,targNitr,"iniShare") * p_ghgMiti(ru,"cropMiti",mitiTechBuff,"othImpact","cropyld")) /2)
                            * p_ghgMiti(ru,"cropMiti","hedge","othImpact","no3lea")
                          + ((sum(mitiTechBuff,p_ghgMiti(ru,"cropMiti",mitiTechBuff,"no3syn","maxShare") * p_ghgMiti(ru,"cropMiti",mitiTechBuff,"othImpact","no3slea"))
                           + sum(mitiTechTill,p_ghgMiti(ru,"cropMiti",mitiTechTill,"co2seq","maxShare") * p_ghgMiti(ru,"cropMiti",mitiTechTill,"othImpact","no3slea")))
                          * data(ru,"grof","nmin","y") / (data(ru,"grof","nmin","y") + data(ru,"grof","nman","y"))) $ (data(ru,"grof","nmin","y") + data(ru,"grof","nman","y"))
                          + ((sum(mitiTechBuff,p_ghgMiti(ru,"cropMiti",mitiTechBuff,"no3man","maxShare") * p_ghgMiti(ru,"cropMiti",mitiTechBuff,"othImpact","no3mlea"))
                           + sum(mitiTechTill,p_ghgMiti(ru,"cropMiti",mitiTechTill,"co2seq","maxShare") * p_ghgMiti(ru,"cropMiti",mitiTechTill,"othImpact","no3mlea")))
                          * data(ru,"grof","nman","y") / (data(ru,"grof","nmin","y") + data(ru,"grof","nman","y"))) $ (data(ru,"grof","nmin","y") + data(ru,"grof","nman","y"))
                          + p_ghgMiti(ru,"uaarMiti","biochar","co2seq","maxShare") * p_ghgMiti(ru,"uaarMiti","biochar","othImpact","no3lea");

    Departures from CAPRI: none."""
    tot = float(NMIN) + float(NMAN)
    lea = _area0(ini_biod, buff) * float(effects.get("hedge", {}).get("no3lea", 0.0))
    if tot:
        lea += _buff_red(buff, "no3slea", "no3mlea", "max_share", NMIN, NMAN)
        lea += (sum(float(o.get("max_share", 0.0)) * float(o.get("no3slea", 0.0)) for o in till.values()) * NMIN / tot
                + sum(float(o.get("max_share", 0.0)) * float(o.get("no3mlea", 0.0)) for o in till.values()) * NMAN / tot)
    return lea + float(biochar.get("max_share", 0.0)) * float(biochar.get("no3lea", 0.0))


def p_runRedMax(ini_biod: Mapping[str, float], effects: Mapping[str, Mapping[str, float]],
                buff: Mapping[Tuple[str, str], Mapping]) -> float:
    r"""The cumulative reduction of runoff at the options' maximum shares: the features as in p_leachRedMax, with
    hedges' effect, plus the larger of the strips' effects on mineral N and on manure at their maximum shares.

    CAPRI's GAMS (envind/landscape.gms l. 275-279):

        p_runRedMax(ru) = max(0.1,sum(mitiTechBiod,p_ghgMiti(ru,"cropMiti",mitiTechBiod,"Biodiv","iniShare"))
                                + sum((mitiTechBuff,targNitr),p_ghgMiti(ru,"cropMiti",mitiTechBuff,targNitr,"iniShare") * p_ghgMiti(ru,"cropMiti",mitiTechBuff,"othImpact","cropyld")) /2)
                            * p_ghgMiti(ru,"cropMiti","hedge","othImpact","no3run")
                        + max(sum(mitiTechBuff,p_ghgMiti(ru,"cropMiti",mitiTechBuff,"no3syn","maxShare") * p_ghgMiti(ru,"cropMiti",mitiTechBuff,"othImpact","no3srun")),
                                sum(mitiTechBuff,p_ghgMiti(ru,"cropMiti",mitiTechBuff,"no3man","maxShare") * p_ghgMiti(ru,"cropMiti",mitiTechBuff,"othImpact","no3mrun")));

    Departures from CAPRI: none."""
    s = sum(float(buff.get((t, "NO3SYN"), {}).get("max_share", 0.0))
            * float(buff.get((t, "NO3SYN"), {}).get("no3srun", 0.0)) for t in _B.MITI_TECH_BUFF)
    m = sum(float(buff.get((t, "NO3MAN"), {}).get("max_share", 0.0))
            * float(buff.get((t, "NO3MAN"), {}).get("no3mrun", 0.0)) for t in _B.MITI_TECH_BUFF)
    return _area0(ini_biod, buff) * float(effects.get("hedge", {}).get("no3run", 0.0)) + max(s, m)


#: the strip classes cut where the cumulative reduction passes 100%: (lower, upper threshold, width), l. 281-301
BUFF_CUT = {"Buffer10to30": (1.0, 1.2, 0.2), "Buffer5to10": (1.2, 1.35, 0.15), "Buffer1to5": (1.35, 1.55, 0.2)}


def MaxShare_buff_biod(MaxShare: float, IniShare: float, tech: str, red: float) -> float:
    r"""A strip class's maximum share with the landscape features where the cumulative reduction red = max(
    p_leachRedMax, p_runRedMax) exceeds 1: Buffer10to30's between 1 and 1.2, Buffer5to10's between 1.2 and 1.35,
    Buffer1to5's between 1.35 and 1.55, each at the initial share above its upper threshold, never below it; Bufferbel1
    is not cut. Between the thresholds CAPRI's statements give MaxShare x (red - lower) / width, which grows with red
    (near the initial share just above the lower threshold, the full MaxShare at the upper one, then the initial
    share), while CAPRI's comment says the MaxShare is reduced; kept as CAPRI writes it (the project lead's decision,
    28 November 2026; register DEP-8).

    CAPRI's GAMS (envind/landscape.gms l. 281-301):

        p_ghgMiti(ru,"cropMiti","buffer10to30",targNitr,"maxShare") $ (max(p_leachRedMax(ru),p_runRedMax(ru)) > 1)
                        = max(p_ghgMiti(ru,"cropMiti","buffer10to30",targNitr,"iniShare"),
                              0 $ (max(p_leachRedMax(ru),p_runRedMax(ru)) > 1.2),
                              (p_ghgMiti(ru,"cropMiti","buffer10to30",targNitr,"maxShare") * (max(p_leachRedMax(ru),p_runRedMax(ru)) - 1) / 0.2)
                                $ (max(p_leachRedMax(ru),p_runRedMax(ru)) <= 1.2));

        p_ghgMiti(ru,"cropMiti","buffer5to10",targNitr,"maxShare") $ (max(p_leachRedMax(ru),p_runRedMax(ru)) > 1)
                        = max(p_ghgMiti(ru,"cropMiti","buffer5to10",targNitr,"iniShare"),
                              0 $ (max(p_leachRedMax(ru),p_runRedMax(ru)) > 1.35),
                              (p_ghgMiti(ru,"cropMiti","buffer5to10",targNitr,"maxShare") * (max(p_leachRedMax(ru),p_runRedMax(ru)) - 1.2) / 0.15)
                                $ ((max(p_leachRedMax(ru),p_runRedMax(ru)) <= 1.35) and (max(p_leachRedMax(ru),p_runRedMax(ru)) > 1.2)),
                               p_ghgMiti(ru,"cropMiti","buffer5to10",targNitr,"maxShare")
                               $ (max(p_leachRedMax(ru),p_runRedMax(ru)) <= 1.2));

        p_ghgMiti(ru,"cropMiti","buffer1to5",targNitr,"maxShare") $ (max(p_leachRedMax(ru),p_runRedMax(ru)) > 1)
                        = max(p_ghgMiti(ru,"cropMiti","buffer1to5",targNitr,"iniShare"),
                              0 $ (max(p_leachRedMax(ru),p_runRedMax(ru)) > 1.55),
                              (p_ghgMiti(ru,"cropMiti","buffer1to5",targNitr,"maxShare") * (max(p_leachRedMax(ru),p_runRedMax(ru)) - 1.35) / 0.2)
                                $ ((max(p_leachRedMax(ru),p_runRedMax(ru)) <= 1.55) and (max(p_leachRedMax(ru),p_runRedMax(ru)) > 1.35)),
                               p_ghgMiti(ru,"cropMiti","buffer1to5",targNitr,"maxShare")
                               $ (max(p_leachRedMax(ru),p_runRedMax(ru)) <= 1.35));

    Departures from CAPRI: none."""
    if not red > 1.0 or tech not in BUFF_CUT:
        return float(MaxShare)
    lo, hi, w = BUFF_CUT[tech]
    if red > hi:
        v = 0.0
    elif red > lo:
        v = float(MaxShare) * (red - lo) / w
    else:
        v = float(MaxShare)
    return max(float(IniShare), v)


def othImpact_co2ero_biod(MaxShare: Mapping[str, float]) -> Dict[str, float]:
    r"""The features' reduction of erosion per unit share of the UAA: hedges 90%, field margins 89% (Xiong et al.
    2018, Van Vooren et al. 2017), at 13% of the area.

    CAPRI's GAMS (envind/landscape.gms l. 321-322):

        p_ghgMiti(ru,"cropMiti","hedge","othImpact","co2ero") $ p_ghgMiti(ru,"cropMiti","hedge","BioDiv","maxShare") = 0.90 / 0.13;
        p_ghgMiti(ru,"cropMiti","fieldMarg","othImpact","co2ero") $ p_ghgMiti(ru,"cropMiti","fieldMarg","BioDiv","maxShare") = 0.89 / 0.13;

    Departures from CAPRI: none."""
    out = {}
    if MaxShare.get("hedge"):
        out["hedge"] = 0.90 / AREA_FULL_EFFECT
    if MaxShare.get("fieldMarg"):
        out["fieldMarg"] = 0.89 / AREA_FULL_EFFECT
    return out


def costParLin_biod() -> Dict[str, float]:
    r"""The features' cost per ha of UAA and unit share, EUR (CAPRI's place holders; other grassy features as field
    margins, other woody ones as hedges).

    CAPRI's GAMS (envind/landscape.gms l. 327-334):

        * cost should come from a specific study. For the moment we set a place holder
        p_ghgMiti(ru,"cropMiti","hedge","bioDiv","costParLin") = 100;
        p_ghgMiti(ru,"cropMiti","flowStrip","bioDiv","costParLin") = 100;
        p_ghgMiti(ru,"cropMiti","fieldMarg","bioDiv","costParLin") = 100;
        p_ghgMiti(ru,"cropMiti","othGras","bioDiv","costParLin") = p_ghgMiti(ru,"cropMiti","fieldMarg","bioDiv","costParLin");
        p_ghgMiti(ru,"cropMiti","othWood","bioDiv","costParLin") = p_ghgMiti(ru,"cropMiti","hedge","bioDiv","costParLin");
        *p_ghgMiti(ru,"cropMiti","terrace","bioDiv","costParLin") = 100;
        p_ghgMiti(ru,"cropMiti","smallWet","bioDiv","costParLin") = 100;

    Departures from CAPRI: none."""
    out = dict(COST_PAR_LIN)
    out["othGras"] = out["fieldMarg"]
    out["othWood"] = out["hedge"]
    return out


def MaxIncrease_biod(MaxShare: float, IniShare: float) -> float:
    r"""A feature's MaxIncrease.

    CAPRI's GAMS (envind/landscape.gms l. 373-376):

        p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","MaxIncrease")
          $ p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","MaxShare")
          = max(1.E-4, (p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","MaxShare")-p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","IniShare"))
                     /  p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","MaxShare"));

    Departures from CAPRI: none."""
    return _B.MaxIncrease_buff(MaxShare, IniShare)


def relSubs_biod(costParLin: float, revenue: float, IniShare: float, MaxIncrease: float, sensFac: float = 1.0):
    r"""(relSubs0, relSubs1, case) of a feature: CAPRI's four cases on the feature's own cost, revenue and initial
    share (the buffer strips' statements read Bufferbel1's; buffer_strips.relSubs_buff takes them as arguments).

    CAPRI's GAMS (envind/landscape.gms l. 386-465):

          p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","relSubs1")
                  $ (  (    (p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","costParLin") gt 0)
                        and (p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","revenue") eq 0)   )
                     $ (p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","IniShare") gt 0)
                     $ mitiTech_map(rs,"cropMiti",mitiTechBiod,"bioDiv") )
                   = 0.8
         * %sensFac%
                   * p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","MaxIncrease")
                   ;


        *     -- case 2: unit cost is negative or we have revenues and observed share is positive, but < MaxShare
        *                => assume that this technology has some unobserved costs (as IniShare < MaxShare),
        *                   but for IniShare = MaxShare a small (20%) additional subsidy would be needed
        *                   (-0.2 as it will be multiplied with negative costParLin):
        *
          p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","relSubs1")
                  $ (  (    (p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","costParLin") lt 0)
                         or (p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","revenue") gt 0)     )
                     $ (p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","IniShare") gt 0)
                     $ mitiTech_map(rs,"cropMiti",mitiTechBiod,"bioDiv") )
                   = (-0.2 $ (p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","costParLin") lt 0)
                      +0.2 $ ((p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","revenue")
                              *p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","costParLin")) gt 0) )
                   * %sensFac%
                   * p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","MaxIncrease")
                   ;

        *
        *     -- case 3: unit cost is positive and observed share is zero
        *                => apparently this GainsTech is less atractive than case 1 (as IniShare = 0)
        *                   hence for IniShare = MaxShare a higher (150%) subsidy would be needed to convince also late followers:
        *
          p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","relSubs1")
                  $ (  ((p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","costParLin")) gt 0)
                     $ (p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","IniShare") eq 0)
                    $ mitiTech_map(rs,"cropMiti",mitiTechBiod,"bioDiv") )        = 1.2 * %sensFac%
        *            For additional sensitivity analysis regarding relative subsidy for max implementation of PRECFARM
        *                                                                                   + 1.5*(10-%sensFac%) $ sameas(gainsTech,"PRECFARM")
                    ;

        *                Furthermore in addition some subsidy (50%) is needed to get a few early adopters to consider adoption,
        *                such that the nonnegativity constraint is not binding and the FOC is just zero at a zero share
        *
          p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","relSubs0")
                  $ (  ((p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","costParLin")) gt 0)
                     $ (p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","IniShare") eq 0)
                     $ mitiTech_map(rs,"cropMiti",mitiTechBiod,"bioDiv") )        = 0.2 * %sensFac%;


        *     -- case 4: unit cost is negative or we have revenues, but observed share is nonetheless zero
        *                apparently unobserved costs are higher than observed benefits (negative costParLin or revenues).
        *                => apparently this gainsTech is less attractive than case 2 (as IniShare = 0)
        *                   hence for IniShare = MaxShare a higher (50%) subsidy would be needed to convince also late followers:
        *
          p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","relSubs1")
                  $ (  (    (p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","costParLin") lt 0)
                         or (p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","revenue") gt 0)     )
                     $ (p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","IniShare") eq 0)
                     $ mitiTech_map(rs,"cropMiti",mitiTechBiod,"bioDiv") )
                   = (-0.5 $ (p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","costParLin") lt 0)
                      +0.5 $ ((p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","revenue")
                              *p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","costParLin")) gt 0) )
                   * %sensFac%
                              ;

        *                Furthermore in addition some subsidy (10%) is needed to get a few early adopters to consider adoption,
        *                such that the nonnegativity constraint is not binding and the FOC is just zero at a zero share
        *                Given that there are observed benefits, assume a low (10%) relative subsidy

          p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","relSubs0")
                  $ (  (    (p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","costParLin") lt 0)
                         or (p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","revenue") gt 0)     )
                     $ (p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","IniShare") eq 0)
                     $ mitiTech_map(rs,"cropMiti",mitiTechBiod,"bioDiv") )
                   = (-0.1 $ (p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","costParLin") lt 0)
                      +0.1 $ ((p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","revenue")
                              *p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","costParLin")) gt 0) )
                   * %sensFac%
                              ;

    Departures from CAPRI: none."""
    return _B.relSubs_buff(costParLin, revenue, IniShare, MaxIncrease, sensFac)


def Subs_biod(relSubs: float, costParLin: float) -> float:
    r"""Subs0 or Subs1 of a feature.

    CAPRI's GAMS (envind/landscape.gms l. 473-474, 506-507):

          p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","Subs0")
          = p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","relSubs0")* p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","costParLin");
        ...
          p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","Subs1")
          = p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","relSubs1") * p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","costParLin");

    Departures from CAPRI: none."""
    return _B.Subs_buff(relSubs, costParLin)


def pmpParsqr_biod(Subs0: float, Subs1: float, MaxShare: float, IniShare: float) -> float:
    r"""gamma = pmpParsqr of a feature (0 where the initial share is the maximum).

    CAPRI's GAMS (envind/landscape.gms l. 529-535):

          p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","pmpParsqr")
                  $ (mitiTech_map(rs,"cropMiti",mitiTechBiod,"bioDiv") and (NOT p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","costParsqr"))
                  and (NOT p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","pmpParsqr"))
                  and (p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","MaxShare")-p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","IniShare")))
            = (p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","Subs1") - p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","Subs0"))
            / (p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","MaxShare")-p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","IniShare"))
          ;

    Departures from CAPRI: none."""
    return _B.pmpParsqr_buff(Subs0, Subs1, MaxShare, IniShare)


def pmpParlin_biod(Subs0: float, costParLin: float, pmpParSqr: float, IniShare: float, costsaving0: float = 0.0
                   ) -> float:
    r"""beta = pmpParlin of a feature, plus CAPRI's costsaving0 (v_Miti.m of its ini calibration run per ha of UAA,
    costsavings_ini_21730_jul15.gdx: 0 in every unit, the features fixed at 0 there).

    CAPRI's GAMS (envind/landscape.gms l. 540-546, 560-567):

          p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","pmpParlin")
                  $ (mitiTech_map(rs,"cropMiti",mitiTechBiod,"bioDiv") and (NOT p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","pmpParlin")))
            = p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","Subs0")
             - p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","costParLin")
             - p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","pmpParSqr")
             * p_ghgMiti(rs,"cropMiti",mitiTechBiod,"bioDiv","iniShare")
          ;
        ...
          p_ghgMiti(rs,"cropMiti",mitiTechBiod,"BioDiv","costsaving0") $ data(rs,"uaar","levl","y")
          = v_Miti_copy.m(rs,"cropMiti",mitiTechBiod,"BioDiv") / data(rs,"uaar","levl","y")
        ;

          p_ghgMiti(rs,"cropMiti",mitiTechBiod,"BioDiv","pmpParLin")
           $ ( mitiTech_map(rs,"cropMiti",mitiTechBiod,"BioDiv") and p_ghgMiti(rs,"cropMiti",mitiTechBiod,"BioDiv","costsaving0"))
           = p_ghgMiti(rs,"cropMiti",mitiTechBiod,"BioDiv","pmpParLin") + p_ghgMiti(rs,"cropMiti",mitiTechBiod,"BioDiv","costsaving0")
        ;

    Departures from CAPRI: none (CAPRI's inflation, l. 550-552, comes between the two statements; the model's tables
    hold the base year's money, tools/build/build_landscape_options.py)."""
    return _B.pmpParlin_buff(Subs0, costParLin, pmpParSqr, IniShare, costsaving0)
