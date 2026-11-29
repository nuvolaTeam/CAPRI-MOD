r"""CAPRI's buffer strips along water courses (envind/bufferStrips.gms, star 3.0; %ghgTechBuff%): the minimum widths,
the initial shares, the effects and the calibration of the four width classes, per regional unit and nitrogen target
(NO3SYN mineral, NO3MAN manure). tools/build/build_buffer_strip_options.py calls the functions for CAPRI's settings of
the CAP after 2023 reference (pol_input/cap_after_2023/refpol_endotech_all.gms: premCapMitTech off, envConst on with
NDtech off, endoLeach on, ghgTechCali off).

The four classes (Bufferbel1 below 1 m, Buffer1to5, Buffer5to10, Buffer10to30) are increments: v_Miti of a class is
the share of the land with a strip at least as wide as the class's upper limit, given the narrower classes
(bufferStrips.gms l. 17-32).
"""
from __future__ import annotations

from typing import Dict, Mapping, Tuple

from capri_mod.units import M_C, M_CO2

#: CAPRI's mitiTechBuff (sets.gms l. 9139-9145), in its order (buffer_'s ord)
MITI_TECH_BUFF = ("Bufferbel1", "Buffer1to5", "Buffer5to10", "Buffer10to30")
#: CAPRI's targNitr (sets.gms l. 9310-9314)
TARG_NITR = ("NO3MAN", "NO3SYN")
WATER_TYPES = ("waterCourse", "stagWater")
NVZ_TYPES = ("inNVZ", "outNVZ")
SLOPE_TYPES = ("bel12", "abv12")
LU_TYPES = ("ARAB", "GRAS", "PERM")


def p_MinBuffer_ru(own: Mapping[Tuple[str, str, str, str], float], national: Mapping[Tuple[str, str, str, str], float]
                   ) -> Dict[Tuple[str, str, str, str], float]:
    r"""p_MinBuffer(ru, waterType, nvzType, fertType, slopeType, "noTech"): the region's minimum widths (m), its own
    statements', else its member state's, else (by slope) the slope class below 12%. own, national: {(waterType,
    nvzType, fertType, slopeType): m} of the region and of its member state (map_rr(nuts0, ru)); a key without a
    value or with 0 is missing (GAMS stores no zeros).

    CAPRI's GAMS (envind/bufferStrips.gms l. 1571-1576):

        p_MinBuffer(ru,waterType,nvzType,fertType,slopeType,techType) $ (not p_MinBuffer(ru,waterType,nvzType,fertType,slopeType,techType))
           = sum(map_rr(nuts0,ru),p_MinBuffer(nuts0,waterType,nvzType,fertType,slopeType,techType));

        * in case buffer strips are not differentiated by slope we use the values from the slope class below 10%
        p_MinBuffer(ru,waterType,nvzType,fertType,slopeType,techType) $ (not p_MinBuffer(ru,waterType,nvzType,fertType,slopeType,techType))
           = p_MinBuffer(ru,waterType,nvzType,fertType,"bel12",techType);

    Departures from CAPRI: none."""
    out = {k: float(v) for k, v in own.items() if v}
    for k, v in national.items():
        if v and not out.get(k):
            out[k] = float(v)
    for wt in WATER_TYPES:
        for nz in NVZ_TYPES:
            for ft in ("liquid", "solid", "mineral"):
                b = out.get((wt, nz, ft, "bel12"))
                for sl in SLOPE_TYPES:
                    if not out.get((wt, nz, ft, sl)) and b:
                        out[(wt, nz, ft, sl)] = b
    return out


def p_nvzFrac(p_nvz: Mapping[Tuple[str, str], float]) -> Dict[str, float]:
    r"""p_nvzFrac(RU, nvzType): the share of the region's area in and outside the nitrate vulnerable zones. p_nvz
    {(nvzType, LUType): 1000 ha} (dat/envind/nvz.gdx p_nvzArea).

    CAPRI's GAMS (envind/bufferStrips.gms l. 1586-1587):

        p_nvzFrac(RU,nvzType) $ sum((LUType,nvzType1),p_nvz(RU,nvzType1,LUType))
           = sum(LUType,p_nvz(RU,nvzType,LUType)) / sum((LUType,nvzType1),p_nvz(RU,nvzType1,LUType));

    Departures from CAPRI: none."""
    tot = sum(float(v) for v in p_nvz.values())
    if not tot:
        return {}
    return {nz: sum(float(p_nvz.get((nz, lu), 0.0)) for lu in LU_TYPES) / tot for nz in NVZ_TYPES}


def p_slopeFrac(p_nvz: Mapping[Tuple[str, str], float], p_slopeShares: Mapping[Tuple[str, str, str], float]
                ) -> Dict[Tuple[str, str], float]:
    r"""p_slopeFrac(RU, nvzType, slopeType): the shares of the slope classes in and outside the zones, area-weighted
    over the land uses. p_slopeShares {(nvzType, LUType, slopeType): share} (nvz.gdx p_slopeTypes).

    CAPRI's GAMS (envind/bufferStrips.gms l. 1589-1591):

        p_slopeFrac(RU,nvzType,slopeType) $ sum(LUType,p_nvz(RU,nvzType,LUType))
           = sum(LUType, p_slopeShares(RU,nvzType,LUType,slopeType) * p_nvz(RU,nvzType,LUType))
           / sum(LUType,p_nvz(RU,nvzType,LUType));

    Departures from CAPRI: none."""
    out = {}
    for nz in NVZ_TYPES:
        den = sum(float(p_nvz.get((nz, lu), 0.0)) for lu in LU_TYPES)
        if not den:
            continue
        for sl in SLOPE_TYPES:
            out[(nz, sl)] = sum(float(p_slopeShares.get((nz, lu, sl), 0.0)) * float(p_nvz.get((nz, lu), 0.0))
                                for lu in LU_TYPES) / den
    return out


def p_waterTypeMeters_srnuts2(meters: Mapping[str, float]) -> Dict[str, float]:
    r"""p_waterTypeMeters(srnuts2, waterType): the metres of water course and of stagnant water per ha of UAA
    (dat/envind/waterMetersPerHa.gdx p_waterTMeters), with CAPRI's defaults for a NUTS 2 region without a value.

    CAPRI's GAMS (envind/bufferStrips.gms l. 1835-1836):

        p_waterTypeMeters(srnuts2,"waterCourse") $ (not p_waterTypeMeters(srnuts2,"waterCourse")) = 10;
        p_waterTypeMeters(srnuts2,"stagWater") $ (not p_waterTypeMeters(srnuts2,"stagWater")) = 0.5;

    Departures from CAPRI: none."""
    out = {wt: float(meters.get(wt, 0.0) or 0.0) for wt in WATER_TYPES}
    if not out["waterCourse"]:
        out["waterCourse"] = 10.0
    if not out["stagWater"]:
        out["stagWater"] = 0.5
    return out


def p_waterTypeFrac(meters: Mapping[str, float]) -> Dict[str, float]:
    r"""p_waterTypeFrac(RU, waterType): each water type's share of the bordering metres.

    CAPRI's GAMS (envind/bufferStrips.gms l. 1839-1840):

        p_waterTypeFrac(RU,waterType) $ sum(waterType1,p_waterTypeMeters(RU,waterType1))
              = p_waterTypeMeters(RU,waterType) / sum(waterType1,p_waterTypeMeters(RU,waterType1));

    Departures from CAPRI: none."""
    tot = sum(float(meters.get(wt, 0.0) or 0.0) for wt in WATER_TYPES)
    return {wt: float(meters.get(wt, 0.0) or 0.0) / tot for wt in WATER_TYPES} if tot else {}


def p_liqsolFrac(LEVL: Mapping[str, float], MANN: Mapping[str, float],
                 TypeShare: Mapping[Tuple[str, str], float]) -> Dict[str, float]:
    r"""p_liqsolFrac(RU, fertType): the liquid and the solid manure's shares of the region's manure N, the animals'
    manure N (level x MANN of the region) weighted by their member state's p_Nemidat TypeShare. LEVL, MANN {MAACT:
    value}; TypeShare {(MAACT, "liquid" | "solid"): share} of the member state.

    CAPRI's GAMS (envind/bufferStrips.gms l. 1844-1855):

        p_liqsolFrac(RU,"liquid") $ sum((maact,nuts0) $ map_rr(nuts0,ru), data(ru,maact,"levl","y") * data(ru,maact,"mann","y"))
                                  = sum((maact,nuts0) $ map_rr(nuts0,ru), data(ru,maact,"levl","y") * data(ru,maact,"mann","y")
                                   * p_Nemidat(nuts0,maact,"N","TypeShare","Liquid"))
                                  / sum((maact,nuts0) $ map_rr(nuts0,ru), data(ru,maact,"levl","y") * data(ru,maact,"mann","y"));

        p_liqsolFrac(RU,"solid") $ sum((maact,nuts0) $ map_rr(nuts0,ru), data(ru,maact,"levl","y") * data(ru,maact,"mann","y"))
                                  = sum((maact,nuts0) $ map_rr(nuts0,ru), data(ru,maact,"levl","y") * data(ru,maact,"mann","y")
                                   * p_Nemidat(nuts0,maact,"N","TypeShare","solid"))
                                  / sum((maact,nuts0) $ map_rr(nuts0,ru), data(ru,maact,"levl","y") * data(ru,maact,"mann","y"));

        p_liqsolFrac(RU,fertType) $ ((not (sum(fertType1,p_liqsolFrac(RU,fertType1)) = 1)) and sum(fertType1,p_liqsolFrac(RU,fertType1)))
                                  = p_liqsolFrac(RU,fertType) / sum(fertType1,p_liqsolFrac(RU,fertType1));

    Departures from CAPRI: none."""
    w = {a: float(LEVL.get(a, 0.0) or 0.0) * float(MANN.get(a, 0.0) or 0.0) for a in LEVL}
    den = sum(w.values())
    if not den:
        return {}
    out = {ft: sum(v * float(TypeShare.get((a, ft), 0.0) or 0.0) for a, v in w.items()) / den
           for ft in ("liquid", "solid")}
    s = sum(out.values())
    if s and s != 1:
        out = {ft: v / s for ft, v in out.items()}
    return out


def p_avMinBuffer(MinBuffer: Mapping[Tuple[str, str, str, str], float], waterTypeFrac: Mapping[str, float],
                  nvzFrac: Mapping[str, float], slopeFrac: Mapping[Tuple[str, str], float],
                  liqsolFrac: Mapping[str, float]) -> Dict[str, float]:
    r"""p_avMinBuffer(RU, "NMIN" | "MANN"): the average minimum width (m) for mineral fertiliser and for manure, over
    the water types, the zones and the slope classes (and the liquid and solid manure).

    CAPRI's GAMS (envind/bufferStrips.gms l. 1860-1866):

        p_avMinBuffer(RU,"NMIN") = sum((waterType,nvzType,slopeType),p_MinBuffer(RU,waterType,nvzType,"mineral",slopeType,"noTech")
                                      * p_waterTypeFrac(RU,waterType) * p_nvzFrac(RU,nvzType) * p_slopeFrac(RU,nvzType,slopeType));
        p_avMinBuffer(RU,"MANN") = sum((waterType,nvzType,slopeType),
                                        p_MinBuffer(RU,waterType,nvzType,"liquid",slopeType,"noTech") * p_waterTypeFrac(RU,waterType)
                                        * p_nvzFrac(RU,nvzType) * p_slopeFrac(RU,nvzType,slopeType) * p_liqsolFrac(RU,"liquid")
                                      + p_MinBuffer(RU,waterType,nvzType,"solid",slopeType,"noTech") * p_waterTypeFrac(RU,waterType)
                                        * p_nvzFrac(RU,nvzType) * p_slopeFrac(RU,nvzType,slopeType) * p_liqsolFrac(RU,"solid"));

    Departures from CAPRI: none."""
    def w(wt, nz, sl):
        return (float(waterTypeFrac.get(wt, 0.0)) * float(nvzFrac.get(nz, 0.0))
                * float(slopeFrac.get((nz, sl), 0.0)))
    keys = [(wt, nz, sl) for wt in WATER_TYPES for nz in NVZ_TYPES for sl in SLOPE_TYPES]
    nmin = sum(float(MinBuffer.get((wt, nz, "mineral", sl), 0.0)) * w(wt, nz, sl) for wt, nz, sl in keys)
    mann = sum(float(MinBuffer.get((wt, nz, "liquid", sl), 0.0)) * w(wt, nz, sl) * float(liqsolFrac.get("liquid", 0.0))
               + float(MinBuffer.get((wt, nz, "solid", sl), 0.0)) * w(wt, nz, sl) * float(liqsolFrac.get("solid", 0.0))
               for wt, nz, sl in keys)
    return {"NMIN": nmin, "MANN": mann}


#: CAPRI's TABLE p_bufflim(mitiTechBuff, AESLimits): each class's lower and upper width (m)
P_BUFFLIM = {"Bufferbel1": (0.0, 1.0), "Buffer1to5": (1.0, 5.0), "Buffer5to10": (5.0, 10.0),
             "Buffer10to30": (10.0, 30.0)}


def p_bufflim() -> Dict[str, Tuple[float, float]]:
    r"""p_bufflim(mitiTechBuff, "lo" | "up"): the classes' widths (m).

    CAPRI's GAMS (envind/bufferStrips.gms l. 1868-1874):

        Table p_bufflim(mitiTechBuff,AESLimits)
                        lo    up
        bufferbel1       0     1
        buffer1to5       1     5
        buffer5to10      5    10
        buffer10to30    10    30
        ;

    Departures from CAPRI: none."""
    return dict(P_BUFFLIM)


#: the reduction of the runoff factor per class (bufferStrips.gms l. 1892-1895: 30% below 1 m, 5% per m to 5 m,
#: 3% per m to 10 m, 1% per m to 30 m; Zhang et al. 2010, Mayer et al. 2007)
NO3MRUN = {"Bufferbel1": 0.3, "Buffer1to5": 0.05 * 4, "Buffer5to10": 0.03 * 5, "Buffer10to30": 0.01 * 20}


def othImpact_runoff() -> Dict[str, Dict[str, float]]:
    r"""p_ghgMiti(ru, "cropMiti", mitiTechBuff, "othImpact", "no3mrun" | "no3srun" | "co2ero"): the reduction of the
    manure's and the mineral N's runoff factor and of the erosion per unit share of a class (endoLeach on).

    CAPRI's GAMS (envind/bufferStrips.gms l. 1892-1896):

        p_ghgMiti(ru,"cropMiti","bufferbel1","othImpact","no3mrun") = 0.3;
        p_ghgMiti(ru,"cropMiti","buffer1to5","othImpact","no3mrun") = 0.05 * 4;
        p_ghgMiti(ru,"cropMiti","buffer5to10","othImpact","no3mrun") = 0.03 * 5;
        p_ghgMiti(ru,"cropMiti","buffer10to30","othImpact","no3mrun") = 0.01 * 20;
        p_ghgMiti(ru,"cropMiti",mitiTechBuff,"othImpact","no3srun") = p_ghgMiti(ru,"cropMiti",mitiTechBuff,"othImpact","no3mrun");
        ...
        p_ghgMiti(ru,"cropMiti",mitiTechBuff,"othImpact","co2ero") = p_ghgMiti(ru,"cropMiti",mitiTechBuff,"othImpact","no3mrun");

    Departures from CAPRI: none."""
    return {t: {"no3mrun": v, "no3srun": v, "co2ero": v} for t, v in NO3MRUN.items()}


def othImpact_co2seq(socCrop: float, meters: Mapping[str, float], ARAB: float, UAAR: float, years: float
                     ) -> Dict[str, float]:
    r"""p_ghgMiti(ru, "cropMiti", mitiTechBuff, "othImpact", "co2seq"): the soil carbon gained per unit share of a
    class, t CO2 per ha of UAA and year (negative): CAPRI's +25% of the soil carbon over 20 years on a field margin of
    1,250 m2 (Van Vooren et al. 2017), on the strip's area per ha, times the arable share. socCrop: p_socBuffer(ru,
    "crop") (t C per ha, dat/envind/soc_data.gdx); years: CALYEA("20%SIM%") - CALYEA("BAS"); ARAB, UAAR:
    DATA(ru, ARAB | UAAR, LEVL, Y) (ARAB as policy/define_greening_limits.gms l. 105 sets it, the caller's).

    CAPRI's GAMS (envind/bufferStrips.gms l. 1919-1922):

        p_ghgMiti(ru,"cropMiti",mitiTechBuff,"othImpact","co2seq") $ data(ru,"uaar","levl","y")
             = (-1) * p_socBuffer(ru,"crop") * 0.25 / max(20,(CALYEA("20%SIM%")-CALYEA("BAS"))) * 44/12
               * sum(waterType,p_waterTypeMeters(RU,waterType)) * (p_bufflim(mitiTechBuff,"up") - p_bufflim(mitiTechBuff,"lo")) / 1250
               * data(ru,"arab","levl","y") / data(ru,"uaar","levl","y");

    Departures from CAPRI: none."""
    if not UAAR:
        return {}
    m = sum(float(meters.get(wt, 0.0) or 0.0) for wt in WATER_TYPES)
    return {t: (-1.0) * float(socCrop) * 0.25 / max(20.0, float(years)) * M_CO2 / M_C * m * (up - lo) / 1250.0
               * float(ARAB) / float(UAAR)
            for t, (lo, up) in P_BUFFLIM.items()}


def IniShare_buff(avMinBuffer: Mapping[str, float]) -> Dict[Tuple[str, str], float]:
    r"""p_ghgMiti(ru, "cropMiti", tech, targNitr, "inishare"), mitiTechBuff and "noc": a class's initial share from the
    average minimum width (the national laws), the share of the class's width the minimum covers (NO3SYN by the
    mineral fertiliser's minimum, NO3MAN by the manure's), rounded to 0 and 1 within 0.001 (premCapMitTech off:
    l. 1960-2010 not compiled); noc 1 - Bufferbel1's. Also MaxShare 1 for every class and noc (l. 1925-1926).

    CAPRI's GAMS (envind/bufferStrips.gms l. 1925-1946):

        p_ghgMiti(ru,"cropMiti","noc",targNitr,"maxshare") = 1;
        p_ghgMiti(ru,"cropMiti",mitiTechBuff,targNitr,"maxshare") = 1;

        * the inishare is determined by the national legislation (minimum buffer width)
        * given the incremental approach we use, a 5m buffer strip means that both bufferbel1 and buffer1to5 need to be fully implemented
        * for a buffer strip of 6m this is also the case and in addition 20% of the buffer5to10
        p_ghgMiti(ru,"cropMiti",mitiTechBuff,"NO3SYN","inishare") $ (p_avMinBuffer(RU,"NMIN") >= p_bufflim(mitiTechBuff,"up")) = 1;
        p_ghgMiti(ru,"cropMiti",mitiTechBuff,"NO3SYN","inishare") $ (p_avMinBuffer(RU,"NMIN") <= p_bufflim(mitiTechBuff,"lo")) = 0;
        p_ghgMiti(ru,"cropMiti",mitiTechBuff,"NO3SYN","inishare") $ ((p_avMinBuffer(RU,"NMIN") < p_bufflim(mitiTechBuff,"up"))
            and (p_avMinBuffer(RU,"NMIN") > p_bufflim(mitiTechBuff,"lo")))
           = (p_avMinBuffer(RU,"NMIN") - p_bufflim(mitiTechBuff,"lo"))  / (p_bufflim(mitiTechBuff,"up") - p_bufflim(mitiTechBuff,"lo"));

        p_ghgMiti(ru,"cropMiti",mitiTechBuff,"NO3MAN","inishare") $ (p_avMinBuffer(RU,"MANN") >= p_bufflim(mitiTechBuff,"up")) = 1;
        p_ghgMiti(ru,"cropMiti",mitiTechBuff,"NO3MAN","inishare") $ (p_avMinBuffer(RU,"MANN") <= p_bufflim(mitiTechBuff,"lo")) = 0;
        p_ghgMiti(ru,"cropMiti",mitiTechBuff,"NO3MAN","inishare") $ ((p_avMinBuffer(RU,"MANN") < p_bufflim(mitiTechBuff,"up"))
            and (p_avMinBuffer(RU,"MANN") > p_bufflim(mitiTechBuff,"lo")))
           = (p_avMinBuffer(RU,"MANN") - p_bufflim(mitiTechBuff,"lo"))  / (p_bufflim(mitiTechBuff,"up") - p_bufflim(mitiTechBuff,"lo"));

        p_ghgMiti(ru,"cropMiti",mitiTechBuff,"NO3SYN","inishare") $ (p_ghgMiti(ru,"cropMiti",mitiTechBuff,"NO3SYN","inishare")>0.999) = 1;
        p_ghgMiti(ru,"cropMiti",mitiTechBuff,"NO3MAN","inishare") $ (p_ghgMiti(ru,"cropMiti",mitiTechBuff,"NO3MAN","inishare")>0.999) = 1;
        p_ghgMiti(ru,"cropMiti",mitiTechBuff,"NO3SYN","inishare") $ (p_ghgMiti(ru,"cropMiti",mitiTechBuff,"NO3SYN","inishare")<0.001) = 0;
        p_ghgMiti(ru,"cropMiti",mitiTechBuff,"NO3MAN","inishare") $ (p_ghgMiti(ru,"cropMiti",mitiTechBuff,"NO3MAN","inishare")<0.001) = 0;
        ...
        p_ghgMiti(ru,"cropMiti","noc",targNitr,"inishare") = 1 - p_ghgMiti(ru,"cropMiti","bufferbel1",targNitr,"inishare");

    Departures from CAPRI: none."""
    out = {}
    for targ, key in (("NO3SYN", "NMIN"), ("NO3MAN", "MANN")):
        a = float(avMinBuffer.get(key, 0.0))
        for t, (lo, up) in P_BUFFLIM.items():
            s = 1.0 if a >= up else 0.0 if a <= lo else (a - lo) / (up - lo)
            s = 1.0 if s > 0.999 else 0.0 if s < 0.001 else s
            out[(t, targ)] = s
        out[("noc", targ)] = 1.0 - out[("Bufferbel1", targ)]
    return out


def othImpact_cropyld(meters: Mapping[str, float]) -> Dict[str, float]:
    r"""p_ghgMiti(ru, "cropMiti", mitiTechBuff, "othImpact", "cropyld"): the share of the crop area a class takes per
    unit share (variant 2: the yield lost = the area lost), the bordering metres x the class's width / 10,000 m2.

    CAPRI's GAMS (envind/bufferStrips.gms l. 2048-2049):

        p_ghgMiti(ru,"cropMiti",mitiTechBuff,"othImpact","cropyld")
           = sum(waterType,p_waterTypeMeters(RU,waterType)) * (p_bufflim(mitiTechBuff,"up") - p_bufflim(mitiTechBuff,"lo")) / 10000;

    Departures from CAPRI: none."""
    m = sum(float(meters.get(wt, 0.0) or 0.0) for wt in WATER_TYPES)
    return {t: m * (up - lo) / 10000.0 for t, (lo, up) in P_BUFFLIM.items()}


#: CAPRI's cost of a grass strip per ha of strip and year (bufferStrips.gms l. 2079-2086: 50 cutting, 14 weed control
#: and about 24 for the establishment, rounded to 90 EUR by CAPRI; halved since one strip serves both targets)
COST_EUR_PER_HA_STRIP = 90.0


def costParLin_buff(meters: Mapping[str, float]) -> Dict[str, float]:
    r"""p_ghgMiti(ru, "cropMiti", mitiTechBuff, targNitr, "costParLin"): the cost per ha of UAA per unit share, in the
    base year's money (CAPRI inflates it to the simulation year at l. 2338-2340; the model's 2017 money takes it back,
    tools/lib/_money.py), the same for both targets.

    CAPRI's GAMS (envind/bufferStrips.gms l. 2088-2090):

        p_ghgMiti(ru,"cropMiti",mitiTechBuff,targNitr,"costParLin")
           =  sum(waterType,p_waterTypeMeters(RU,waterType)) * (p_bufflim(mitiTechBuff,"up") - p_bufflim(mitiTechBuff,"lo")) / 10000
              * 90 / 2;

    Departures from CAPRI: none."""
    m = sum(float(meters.get(wt, 0.0) or 0.0) for wt in WATER_TYPES)
    return {t: m * (up - lo) / 10000.0 * COST_EUR_PER_HA_STRIP / 2.0 for t, (lo, up) in P_BUFFLIM.items()}


def MaxIncrease_buff(MaxShare: float, IniShare: float) -> float:
    r"""p_ghgMiti(rs, "cropMiti", mitiTechBuff, targNitr, "MaxIncrease") (ghgTechCali off).

    CAPRI's GAMS (envind/bufferStrips.gms l. 2126-2129):

        p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"MaxIncrease")
          $ p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"MaxShare")
          = max(1.E-4, (p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"MaxShare")-p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"IniShare"))
                     /  p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"MaxShare"));

    Departures from CAPRI: none."""
    return max(1.0e-4, (MaxShare - IniShare) / MaxShare) if MaxShare else 0.0


def relSubs_buff(costParLin_bel1: float, revenue_bel1: float, IniShare_bel1: float, MaxIncrease: float,
                 sensFac: float = 1.0) -> Tuple[float, float, int]:
    r"""(relSubs0, relSubs1, case) of a class and target: CAPRI's four cases, all read on Bufferbel1's cost, revenue
    and initial share of the target (not the class's own), the class's MaxIncrease scaling cases 1 and 2. sensFac:
    %sensFac% (1, envind/ghgMiti.gms l. 82).

    CAPRI's GAMS (envind/bufferStrips.gms l. 2139-2218):

          p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"relSubs1")
                  $ (  (    (p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"costParLin") gt 0)
                        and (p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"revenue") eq 0)   )
                     $ (p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"IniShare") gt 0)
                     $ mitiTech_map(rs,"cropMiti",mitiTechBuff,targNitr) )
                   = 0.8
         * %sensFac%
                   * p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"MaxIncrease")
                   ;


        *     -- case 2: unit cost is negative or we have revenues and observed share is positive, but < MaxShare
        *                => assume that this technology has some unobserved costs (as IniShare < MaxShare),
        *                   but for IniShare = MaxShare a small (20%) additional subsidy would be needed
        *                   (-0.2 as it will be multiplied with negative costParLin):
        *
          p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"relSubs1")
                  $ (  (    (p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"costParLin") lt 0)
                         or (p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"revenue") gt 0)     )
                     $ (p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"IniShare") gt 0)
                     $ mitiTech_map(rs,"cropMiti",mitiTechBuff,targNitr) )
                   = (-0.2 $ (p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"costParLin") lt 0)
                      +0.2 $ ((p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"revenue")
                              *p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"costParLin")) gt 0) )
                   * %sensFac%
                   * p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"MaxIncrease")
                   ;

        *
        *     -- case 3: unit cost is positive and observed share is zero
        *                => apparently this GainsTech is less atractive than case 1 (as IniShare = 0)
        *                   hence for IniShare = MaxShare a higher (150%) subsidy would be needed to convince also late followers:
        *
          p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"relSubs1")
                  $ (  ((p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"costParLin")) gt 0)
                     $ (p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"IniShare") eq 0)
                    $ mitiTech_map(rs,"cropMiti",mitiTechBuff,targNitr) )        = 1.2 * %sensFac%
        *            For additional sensitivity analysis regarding relative subsidy for max implementation of PRECFARM
        *                                                                                   + 1.5*(10-%sensFac%) $ sameas(gainsTech,"PRECFARM")
                    ;

        *                Furthermore in addition some subsidy (50%) is needed to get a few early adopters to consider adoption,
        *                such that the nonnegativity constraint is not binding and the FOC is just zero at a zero share
        *
          p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"relSubs0")
                  $ (  ((p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"costParLin")) gt 0)
                     $ (p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"IniShare") eq 0)
                     $ mitiTech_map(rs,"cropMiti",mitiTechBuff,targNitr) )        = 0.2 * %sensFac%;


        *     -- case 4: unit cost is negative or we have revenues, but observed share is nonetheless zero
        *                apparently unobserved costs are higher than observed benefits (negative costParLin or revenues).
        *                => apparently this gainsTech is less attractive than case 2 (as IniShare = 0)
        *                   hence for IniShare = MaxShare a higher (50%) subsidy would be needed to convince also late followers:
        *
          p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"relSubs1")
                  $ (  (    (p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"costParLin") lt 0)
                         or (p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"revenue") gt 0)     )
                     $ (p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"IniShare") eq 0)
                     $ mitiTech_map(rs,"cropMiti",mitiTechBuff,targNitr) )
                   = (-0.5 $ (p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"costParLin") lt 0)
                      +0.5 $ ((p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"revenue")
                              *p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"costParLin")) gt 0) )
                   * %sensFac%
                              ;

        *                Furthermore in addition some subsidy (10%) is needed to get a few early adopters to consider adoption,
        *                such that the nonnegativity constraint is not binding and the FOC is just zero at a zero share
        *                Given that there are observed benefits, assume a low (10%) relative subsidy

          p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"relSubs0")
                  $ (  (    (p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"costParLin") lt 0)
                         or (p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"revenue") gt 0)     )
                     $ (p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"IniShare") eq 0)
                     $ mitiTech_map(rs,"cropMiti",mitiTechBuff,targNitr) )
                   = (-0.1 $ (p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"costParLin") lt 0)
                      +0.1 $ ((p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"revenue")
                              *p_ghgMiti(rs,"cropMiti","bufferbel1",targNitr,"costParLin")) gt 0) )
                   * %sensFac%
                              ;

    Departures from CAPRI: none (the cases are taken in CAPRI's order, a later one overwriting an earlier one; with a
    zero cost and no revenue none applies, as in CAPRI)."""
    k, rev, m0 = float(costParLin_bel1), float(revenue_bel1), float(IniShare_bel1)
    r0, r1, case = 0.0, 0.0, 0
    if k > 0 and rev == 0 and m0 > 0:
        r1, case = 0.8 * sensFac * MaxIncrease, 1
    if (k < 0 or rev > 0) and m0 > 0:
        r1 = ((-0.2 if k < 0 else 0.0) + (0.2 if rev * k > 0 else 0.0)) * sensFac * MaxIncrease; case = 2
    if k > 0 and m0 == 0:
        r1, r0, case = 1.2 * sensFac, 0.2 * sensFac, 3
    if (k < 0 or rev > 0) and m0 == 0:
        r1 = ((-0.5 if k < 0 else 0.0) + (0.5 if rev * k > 0 else 0.0)) * sensFac
        r0 = ((-0.1 if k < 0 else 0.0) + (0.1 if rev * k > 0 else 0.0)) * sensFac
        case = 4
    return r0, r1, case


def Subs_buff(relSubs: float, costParLin: float) -> float:
    r"""Subs0 or Subs1 of a class and target: the relative subsidy times the class's own costParLin.

    CAPRI's GAMS (envind/bufferStrips.gms l. 2226-2227, 2293-2294):

          p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"Subs0")
          = p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"relSubs0")* p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"costParLin");
        ...
          p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"Subs1")
          = p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"relSubs1") * p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"costParLin");

    Departures from CAPRI: none."""
    return float(relSubs) * float(costParLin)


def pmpParsqr_buff(Subs0: float, Subs1: float, MaxShare: float, IniShare: float) -> float:
    r"""gamma = pmpParsqr of a class and target (no costParSqr): 0 where the initial share is the maximum.

    CAPRI's GAMS (envind/bufferStrips.gms l. 2316-2322):

          p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"pmpParsqr")
                  $ (mitiTech_map(rs,"cropMiti",mitiTechBuff,targNitr) and (NOT p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"costParsqr"))
                  and (NOT p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"pmpParsqr"))
                  and (p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"MaxShare")-p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"IniShare")))
            = (p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"Subs1") - p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"Subs0"))
            / (p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"MaxShare")-p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"IniShare"))
          ;

    Departures from CAPRI: none."""
    d = float(MaxShare) - float(IniShare)
    return (float(Subs1) - float(Subs0)) / d if d else 0.0


def pmpParlin_buff(Subs0: float, costParLin: float, pmpParSqr: float, IniShare: float, costsaving0: float = 0.0
                   ) -> float:
    r"""beta = pmpParlin of a class and target: the first-order condition costParLin + beta + gamma m0 = Subs0 at the
    initial share, plus CAPRI's costsaving0 (v_Miti.m of its ini calibration run per ha of UAA,
    costsavings_ini_21730_jul15.gdx: EPS, so 0, in every unit, the options not being in that run's model).

    CAPRI's GAMS (envind/bufferStrips.gms l. 2327-2333):

          p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"pmpParlin")
                  $ (mitiTech_map(rs,"cropMiti",mitiTechBuff,targNitr) and (NOT p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"pmpParlin")))
            = p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"Subs0")
             - p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"costParLin")
             - p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"pmpParSqr")
             * p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"iniShare")
          ;
        ...
          p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"costsaving0") $ data(rs,"uaar","levl","y")
          = v_Miti_copy.m(rs,"cropMiti",mitiTechBuff,targNitr) / data(rs,"uaar","levl","y")
        ;

          p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"pmpParLin")
           $ ( mitiTech_map(rs,"cropMiti",mitiTechBuff,targNitr) and p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"costsaving0"))
           = p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"pmpParLin") + p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"costsaving0")
        ;

    Departures from CAPRI: none (CAPRI's inflation of l. 2338-2340 comes between the two statements; with
    costsaving0 0 the order does not matter, and the model's 2017 money takes the inflation back)."""
    return float(Subs0) - float(costParLin) - float(pmpParSqr) * float(IniShare) + float(costsaving0)
