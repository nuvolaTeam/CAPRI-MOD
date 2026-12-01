r"""CAPRI's LULUCF block of the market model (lulucf_market; arm/market_model.gms l. 2001-2372, with the land rents'
GLUC terms l. 1707-1731): for the market regions without supply models (not RMSSUP), the land use shares, the biomass
and soil carbon per ha of cropland and grassland, the LULUCF emissions per final land class of the land transitions
(v_lucpos of luc_market, capri_mod/market/luc.py) and of the land (the histosols), GLUC per class and the carbon cost
per ha of each class under a price on GLUC (glucCostPerHa_), which the land rents carry.

CAPRI's equations are active only under a GLUC price of the market region (v_glucCostPerHa.range: fixed at 0 without
one, arm/set_start_val.gms l. 721-723). The coefficients are CAPRI's, prepared by envind/calc_lulucf_carbon.gms for the
market's regions (capri_mod/environmental/equations/calc_lulucf_carbon.py; v_BioHisBurMrk, v_soilCarbonMrk and
v_SOCfactorMrk fixed at them except the agricultural classes', set_start_val.gms l. 323-331, which the rows here
compute). reg_lu_emi (arm/prep_market.gms l. 185-205) selects the region's nonzero contributions: the caller passes
the transitions and classes with their data; a term without data is 0 here, as CAPRI's equation leaves it out.

The functions take one market region's values: v_land {land type or class: 1000 ha}, v_lucpos {lucpos: 1000 ha,
annual for a change}, v_BioHisBurMrk {(item, class or lucpos): t per ha}, p_soilCarbon {(climzone, cols, item):
value}, v_soilCarbonMrk {(climzone, class): t C per ha}, v_SOCfactorMrk {(class, climzone): factor}; the results are
kt of the gas (GLUC kt CO2-eq) and EUR per ha.
"""
from __future__ import annotations

from typing import Dict, Iterable, Mapping, Tuple

#: C to CO2 (44/12)
C_TO_CO2 = 44.0 / 12.0
#: the transitions to residual land and to artificial land, and from them, with CAPRI's loss and gain factors in
#: GWPCO2SOIMrkLu_ (l. 2159-2195)
TO_RES = ("FORRES", "CRPRES", "GRSRES")
TO_ART = ("FORART", "CRPART", "GRSART")
FROM_RES = ("RESFOR", "RESCRP", "RESGRS")
FROM_ART = ("ARTFOR", "ARTCRP", "ARTGRS")


def _g(d, k):
    return float(d.get(k, 0.0) or 0.0)


def landshareMrk_(v_land: Mapping[str, float], has_FRUN: bool = True, has_GRAS: bool = True) -> Dict[str, float]:
    r"""v_landshareMrk(rms, FRUN | ARAC | GRAS | SHRU): the permanent and the arable crops' shares of cropland, GRAS's of
    grassland and the shrubland's, the rest of grassland. has_FRUN, has_GRAS: CAPRI's DATA(rms, FRUN | GRAS, "LEVL",
    "Y") nonzero.

    CAPRI's GAMS (arm/market_model.gms l. 2006-2016):

          landshareMrk_(rms,cols) $ ( (not RMSSUP(RMS))
                                      $ (sameas(cols,"FRUN")or sameas(cols,"ARAC")or sameas(cols,"GRAS")or sameas(cols,"SHRU"))
                                      $ sum(luclass1,v_glucCostPerHa.range(RMS,luClass1))
                                    )..

          v_landshareMrk(rms,cols)
          =E=   (v_land(rms,"FRUN")/v_land(rms,"CROP"))      $(DATA(rms,"FRUN","LEVL","Y")  $ sameas(cols,"FRUN") )
              + (v_land(rms,"ARAC")/v_land(rms,"CROP"))                                     $ sameas(cols,"ARAC")
              + (v_land(rms,"GRAS")/v_land(rms,"grslnd"))    $(DATA(rms,"GRAS","LEVL","Y")  $ sameas(cols,"GRAS") )
              + (1-(v_land(rms,"GRAS")/v_land(rms,"grslnd")) $ DATA(rms,"GRAS","LEVL","Y")) $ sameas(cols,"SHRU");

    Departures from CAPRI: none. (Until 30 November 2026 SHRU was 0 for a region without DATA(rms, GRAS, LEVL, Y), where
    CAPRI's $ applies to the GRAS ratio only and SHRU is 1; every market region has grassland at its base, so no result
    moved.)
    """
    out = {"FRUN": (v_land["FRUN"] / v_land["CROP"]) if has_FRUN else 0.0,
           "ARAC": v_land["ARAC"] / v_land["CROP"],
           "GRAS": (v_land["GRAS"] / v_land["GRSLND"]) if has_GRAS else 0.0}
    # SHRU: GAMS's $ binds to the term before it, 1 - ((GRAS / grslnd) $ DATA(GRAS)), so 1 without GRAS
    out["SHRU"] = 1.0 - ((v_land["GRAS"] / v_land["GRSLND"]) if has_GRAS else 0.0)
    return out


def bioMassPerHaMrk_(p_biomassJrc, p_sharClimLuJRC, v_landshareMrk, CLIMZONE, classes=("CROP", "GRSLND")):
    r"""v_BioHisBurMrk(rms, "CO2BIO", CROP | GRSLND): the biomass CO2 per ha of cropland and grassland, JRC's stocks of
    their classes weighted with the land use shares and the climate zones' shares of total cropland, of grassland and
    of shrubland, x 44/12. p_biomassJrc {(luJRC, climzone): t C per ha}; p_sharClimLuJRC {(climzone, luJRC): share};
    classes those with CAPRI's p_BioHisBur(rms, "CO2BIO", class). Returns {class: t CO2 per ha}.

    CAPRI's GAMS (arm/market_model.gms l. 2023-2044):

            bioMassPerHaMrk_(rms,luclass) $ ( (not RMSSUP(RMS))
                                            $ (luClassAgr(luclass)
                                            $ p_BioHisBur(rms,"CO2BIO",luclass))
                                            $ v_glucCostPerHa.range(RMS,luClass)
                                         )..

            v_BioHisBurMrk(rms,"CO2BIO",luclass) =E=( sum(climzone,

                                             (   p_biomassJrc(rms,"cropland_per",climzone)  * v_landshareMrk(rms,"FRUN")
                                              +  p_biomassJrc(rms,"cropland",climzone)      * v_landshareMrk(rms,"ARAC"))
        *                                     ... multiplied with climate share for total cropland (disaggregation not available)
                                              *  p_sharClimLuJRC(rms,climzone,"cropland_tot")) * 44/12 ) $sameas(luclass,"crop")

                                          +
                                                (sum(climzone,

                                                 p_biomassJrc(rms,"grassland",climzone)     * v_landshareMrk(rms,"GRAS")
                                              *  p_sharClimLuJRC(rms,climzone,"Grassland")
                                              +  p_biomassJrc(rms,"shrubland",climzone)     * v_landshareMrk(rms,"SHRU")
                                              *  p_sharClimLuJRC(rms,climzone,"Shrubland")) * 44/12) $sameas(luclass,"grslnd")

                                               ;

    Departures from CAPRI: none.
    """
    bm, sh, ls = (lambda j, cz: _g(p_biomassJrc, (j, cz))), (lambda cz, j: _g(p_sharClimLuJRC, (cz, j))), v_landshareMrk
    out = {}
    if "CROP" in classes:
        out["CROP"] = sum((bm("cropland_per", cz) * _g(ls, "FRUN") + bm("cropland", cz) * _g(ls, "ARAC"))
                          * sh(cz, "cropland_tot") for cz in CLIMZONE) * C_TO_CO2
    if "GRSLND" in classes:
        out["GRSLND"] = sum(bm("grassland", cz) * _g(ls, "GRAS") * sh(cz, "grassland")
                            + bm("shrubland", cz) * _g(ls, "SHRU") * sh(cz, "shrubland") for cz in CLIMZONE) * C_TO_CO2
    return out


def GWPCO2BIOMrkLu_(v_lucpos, v_BioHisBurMrk, LUC_fromLU_toLU1: Iterable[Tuple[str, str, str]]):
    r"""v_CO2EquEmisMrkLu(RMS, "CO2BIO", luClass1): the biomass CO2 of the transitions into each final class, the
    initial class's stock released less the final class's taken up; forest management's on forest remaining forest
    (FORFOR). LUC_fromLU_toLU1 [(lucpos, from class, to class)] of the region's CO2BIO transitions (reg_lu_emi).
    Returns {final class: kt CO2}.

    CAPRI's GAMS (arm/market_model.gms l. 2049-2070):

            GWPCO2BIOMrkLu_(RMS,luClass1) $ ( reg_lu_emi(RMS,luClass1,"CO2BIO")
                                            $ v_glucCostPerHa.range(RMS,luClass1)
                               )  ..

        *
                v_CO2EquEmisMrkLu(RMS,"CO2BIO",luClass1) =E=

                      SUM( luc_fromLU_toLU1(lucpos,luClass,luClass1) $reg_lu_emi(RMS,lucpos,"CO2BIO")  ,

                           v_lucpos(RMS,lucpos)* (

        *     CO2 release (positive value) in old land use class (BEFORE transition)
                              (  v_BioHisBurMrk(RMS,"CO2BIO",luclass)

        *     CO2 sequestration (negative value there for -) in new land use class (AFTER transition)
                               - v_BioHisBurMrk(RMS,"CO2BIO",luclass1)
                                  ) $ (not sameas(lucpos,"forfor"))

        *     CO2 sequestration during forest management (remaining class, no LUC)
                           +  v_BioHisBurMrk(RMS,"CO2BIO","forfor")                                      $ (    sameas(lucpos,"forfor"))

                          ) );

    Departures from CAPRI: none.
    """
    b = lambda c: _g(v_BioHisBurMrk, ("CO2BIO", c))  # noqa: E731
    out: Dict[str, float] = {}
    for lp, c0, c1 in LUC_fromLU_toLU1:
        v = b("FORFOR") if lp == "FORFOR" else b(c0) - b(c1)
        out[c1] = out.get(c1, 0.0) + _g(v_lucpos, lp) * v
    return out


def GWPCO2BIOMrk_(v_CO2EquEmisMrkLu_CO2BIO: Mapping[str, float]) -> float:
    r"""v_CO2EquEmisMrk(RMS, "CO2BIO"): the sum over the final classes, kt CO2 (the totals of the other gases, l.
    2208-2341, are the same sums: GWPCO2SOIMrk_, GWPN2OSOIMrk_, GWPCO2BURMrk_, GWPCH4BURMrk_, GWPN2OBURMrk_,
    GWPCO2HISMrk_, GWPCH4HISMrk_).

    CAPRI's GAMS (arm/market_model.gms l. 2075-2078):

             GWPCO2BIOMrk_(RMS) $ ( reg_lu_emi(RMS,"ARTO","CO2BIO")
                               $ p_equ_lucpos
                               )  ..
                      v_CO2EquEmisMrk(RMS,"CO2BIO") =E= SUM(reg_lu_emi(RMS,luClass1,"CO2BIO"), v_CO2EquEmisMrkLu(RMS,"CO2BIO",luClass1));

    Departures from CAPRI: none.
    """
    return float(sum(float(v) for v in v_CO2EquEmisMrkLu_CO2BIO.values()))


def socGrslndMrk_(p_soilCarbon, v_landshareMrk, CLIMZONE):
    r"""v_soilCarbonMrk(RMS, climzone, "GRSLND"): grassland's soil organic carbon per ha, GRAS's and shrubland's
    weighted with their shares, where CAPRI's coefficient of GRSLND has one. Returns {(climzone, "GRSLND"): t C per ha}.

    CAPRI's GAMS (arm/market_model.gms l. 2089-2099):

            socGrslndMrk_(RMS,climzone) $ ( (not RMSSUP(RMS))
                                          $ (p_soilCarbon(rms,climzone,"grslnd","soc","y"))
                                          $ (DATA(rms,"grslnd","LEVL","Y"))
                                          $ sum(luclass1,v_glucCostPerHa.range(RMS,luClass1))
                                       ) ..

               v_soilCarbonMrk(RMS,climzone,"grslnd") =E=

                                  p_soilCarbon(rms,climzone,"GRAS","soc","y")   * v_landshareMrk(RMS,"GRAS")
                                + p_soilCarbon(rms,climzone,"SHRU","soc","y")   * v_landshareMrk(RMS,"SHRU")
                                  ;

    Departures from CAPRI: none in the right-hand side; the condition's DATA(rms, grslnd, LEVL, Y) is not tested (every
    market region has grassland at its base).
    """
    return {(cz, "GRSLND"): _g(p_soilCarbon, (cz, "GRAS", "SOC")) * _g(v_landshareMrk, "GRAS")
            + _g(p_soilCarbon, (cz, "SHRU", "SOC")) * _g(v_landshareMrk, "SHRU")
            for cz in CLIMZONE if _g(p_soilCarbon, (cz, "GRSLND", "SOC"))}


def SOCFactorMrk_(p_SOCfactorJRC, p_SOCfactor_fore, v_landshareMrk, free: Iterable[Tuple[str, str]]):
    r"""v_SOCfactorMrk(RMS, CROP | GRSLND | FORE, climzone): the stock change factors, JRC's factors of cropland's and
    grassland's classes weighted with the land use shares x 44/12, forest's CAPRI's, for the (class, climate zone) pairs
    whose variable has a range (free; set_start_val.gms l. 323-327: the agricultural classes with a climate share).
    p_SOCfactorJRC {(climzone, luJRC): factor}; p_SOCfactor_fore {climzone: factor}. Returns {(class, climzone):
    factor}.

    CAPRI's GAMS (arm/market_model.gms l. 2103-2129):

            SOCFactorMrk_(RMS,luclass,climzone) $ ( (not RMSSUP(RMS))
                                               $ ( luClassAgr(luclass)
                                               $ DATA(rms,luClass,"LEVL","Y"))
                                               $ (DATA(rms,"FRUN","LEVL","Y") or  DATA(rms,"ARAC","LEVL","Y") or DATA(rms,"GRAS","LEVL","Y")or p_SOCfactorJRC(RMS,climzone,"shrubland") or p_SOCfactor(RMS,climzone,"fore","Y"))
                                               $ v_SOCfactorMrk.range(RMS,luClass,climzone)
                                               $ sum(luclass1,v_glucCostPerHa.range(RMS,luClass1))
                                               ) ..


               v_SOCfactorMrk(RMS,luClass,climzone) =E=
                               (
                                 (  p_SOCfactorJRC(RMS,climzone,"cropland")     * v_landshareMrk(rms,"ARAC")
                                  + p_SOCfactorJRC(RMS,climzone,"cropland_per") * v_landshareMrk(RMS,"FRUN")
                                  ) * 44/12
                               )  $sameas(luClass,"CROP")
                            +
                              (
                                (  p_SOCfactorJRC(RMS,climzone,"grassland")     * v_landshareMrk(RMS,"GRAS")
                                 + p_SOCfactorJRC(RMS,climzone,"shrubland")     * v_landshareMrk(RMS,"SHRU")
                                )  * 44/12
                                ) $sameas(luClass,"grslnd")
                             +
                              (
                                  p_SOCfactor(RMS,climzone,"fore","Y")

                                ) $sameas(luClass,"fore")
                                ;

    Departures from CAPRI: none: the pairs the caller passes are the variable's range, CAPRI's condition.
    """
    f, ls = (lambda cz, j: _g(p_SOCfactorJRC, (cz, j))), v_landshareMrk
    out = {}
    for c, cz in free:
        if c == "CROP":
            out[(c, cz)] = (f(cz, "cropland") * _g(ls, "ARAC") + f(cz, "cropland_per") * _g(ls, "FRUN")) * C_TO_CO2
        elif c == "GRSLND":
            out[(c, cz)] = (f(cz, "grassland") * _g(ls, "GRAS") + f(cz, "shrubland") * _g(ls, "SHRU")) * C_TO_CO2
        elif c == "FORE":
            out[(c, cz)] = _g(p_SOCfactor_fore, cz)
    return out


def GWPCO2SOIMrkLu_(v_lucpos, v_soilCarbonMrk, v_SOCfactorMrk, p_soilCarbon, LUC_fromLU_toLU1, mainluc,
                    luClassMain, CLIMZONE):
    r"""v_CO2EquEmisMrkLu(RMS, "CO2SOI", luClass1): the soil organic carbon CO2 of the transitions into each final
    class. From a main class (with SOC data): the initial class's stock x (its factor x the loss factor: 1 for the main
    transitions and to residual land, 0.1 to artificial land; less the final class's factor for the main transitions),
    weighted with the climate shares; from residual and artificial land: the final class's stock x its factor x the
    gain factor (1 from residual land, 0.1 from artificial land), as a gain. LUC_fromLU_toLU1 [(lucpos, from, to)] of
    the region's CO2SOI transitions. Returns {final class: kt CO2}.

    CAPRI's GAMS (arm/market_model.gms l. 2139-2204):

            GWPCO2SOIMrkLu_(RMS,luClass1)  $ ( reg_lu_emi(RMS,luClass1,"CO2SOI")
                                           $ v_glucCostPerHa.range(RMS,luClass1)
                               )  ..
        *
               v_CO2EquEmisMrkLu(RMS,"CO2SOI",luClass1) =E=
        *
                       SUM( luc_fromLU_toLU1(lucpos,luClass,luClass1) $ reg_lu_emi(RMS,lucpos,"CO2SOI") ,

                           v_lucpos(RMS,lucpos) *

                             (

        *     ... CASE 1: previous land use class is a main class (with SOC data)

                           sum (climzone  ,

        *          -- soil carbon stock in the previous land use class
                           v_soilCarbonMrk(RMS,climzone,luClass)

                         *(
        *             - factor in previous land use...
                            v_SOCfactorMrk(RMS,luclass,climzone)
        *                   ... modified by special loss/gain factor:
        *                            100% release when mainLuc (gains in new land use are considered below)
                                * (1 $ mainluc(lucpos)
        *                            100% release when to resLnd (and no gains at all)
                                +  1 $ (sameas(lucpos,"FORRES") or sameas(lucpos,"CRPRES") or sameas(lucpos,"GRSRES"))
        *                            10% release when to ARTIF (and no other gains at all)
                                   + .1 $ (sameas(lucpos,"FORART") or sameas(lucpos,"CRPART") or sameas(lucpos,"GRSART")))


        *              - minus factor after land use change (for gains to be considered, only for mainLUC)
                          -  v_SOCfactorMrk(RMS,luclass1,climzone) $ mainluc(lucpos)
                              )
        *          -- weighted with climate shares
                          * p_soilCarbon(RMS,climzone,luClass,"climsh","Y")

                                  )  $ luClassMain(luclass)

        *     ... CASE 2: land use change from resland and artif (no SOC data): sequestration under new land use class (with SOC data)

                      +    sum(climzone  ,

        *          -- soil carbon stock in the new land use class (gains, hence minus)

                           -v_soilCarbonMrk(RMS,climzone,luClass1)

        *              - factor after land use change (hence minus, as these are gains)
                        * (v_SOCfactorMrk(RMS,luclass1,climzone)

        *                 ... modified by special loss/gain factor
        *                            100% gain when from resLnd

                                 *(  1 $ (sameas(lucpos,"RESFOR") or sameas(lucpos,"RESCRP") or sameas(lucpos,"RESGRS"))
        *                            10% gain when from artif
                                 +  .1 $ (sameas(lucpos,"ARTFOR") or sameas(lucpos,"ARTCRP") or sameas(lucpos,"ARTGRS"))
                                   )
                             )

        *          -- weighted with climate shares
                          * p_soilCarbon(RMS,climzone,luClass1,"climsh","Y")

        *                   Following set is smaller than "not luClassMain" as transitions from/to wetlnd and RESART/ARTRES have missing SOC data
                                 )  $ (sameas(lucpos,"RESFOR") or sameas(lucpos,"RESCRP") or sameas(lucpos,"RESGRS")or
                                      sameas(lucpos,"ARTFOR") or sameas(lucpos,"ARTCRP") or sameas(lucpos,"ARTGRS"))
                          )  );

    Departures from CAPRI: none.
    """
    sc = lambda cz, c: _g(v_soilCarbonMrk, (cz, c))  # noqa: E731
    fa = lambda c, cz: _g(v_SOCfactorMrk, (c, cz))  # noqa: E731
    cs = lambda cz, c: _g(p_soilCarbon, (cz, c, "climSh"))  # noqa: E731
    main = set(mainluc)
    out: Dict[str, float] = {}
    for lp, c0, c1 in LUC_fromLU_toLU1:
        v = 0.0
        if c0 in luClassMain:
            loss = (1.0 if lp in main else 0.0) + (1.0 if lp in TO_RES else 0.0) + (0.1 if lp in TO_ART else 0.0)
            v += sum(sc(cz, c0) * (fa(c0, cz) * loss - (fa(c1, cz) if lp in main else 0.0)) * cs(cz, c0)
                     for cz in CLIMZONE)
        if lp in FROM_RES or lp in FROM_ART:
            gain = 1.0 if lp in FROM_RES else 0.1
            v += sum(-sc(cz, c1) * (fa(c1, cz) * gain) * cs(cz, c1) for cz in CLIMZONE)
        out[c1] = out.get(c1, 0.0) + _g(v_lucpos, lp) * v
    return out


def GWPN2OSOIMrkLu_(v_CO2EquEmisMrkLu_CO2SOI: Mapping[str, float], p_CN: float) -> Dict[str, float]:
    r"""v_CO2EquEmisMrkLu(RMS, "N2OSOI", luClass1): the N2O of the soil carbon lost, CO2SOI / the C:N ratio x 12/28 x
    1%, per final class, kt N2O.

    CAPRI's GAMS (arm/market_model.gms l. 2218-2222):

             GWPN2OSOIMrkLu_(RMS,luclass1) $ ( reg_lu_emi(RMS,luClass1,"N2OSOI")
                                           $ v_glucCostPerHa.range(RMS,luClass1)
                           )  ..
        *
               v_CO2EquEmisMrkLu(RMS,"N2OSOI",luClass1) =E=  v_CO2EquEmisMrkLu(RMS,"CO2SOI",luClass1) / p_CN(RMS) * 12/28 * 0.01;

    Departures from CAPRI: none.
    """
    return {c: float(v) / float(p_CN) * 12.0 / 28.0 * 0.01 for c, v in v_CO2EquEmisMrkLu_CO2SOI.items()}


def _burning(v_lucpos, v_BioHisBurMrk, luc_to_luclass, gas):
    out: Dict[str, float] = {}
    for lp, c1 in luc_to_luclass:
        out[c1] = out.get(c1, 0.0) + _g(v_lucpos, lp) * _g(v_BioHisBurMrk, (gas, lp))
    return out


def GWPCO2BURMrkLu_(v_lucpos, v_BioHisBurMrk, luc_to_luclass):
    r"""v_CO2EquEmisMrkLu(RMS, "CO2BUR", luClass1): the burning's CO2 of the transitions into each final class (their
    areas x CAPRI's CO2BUR per ha of the transition); luc_to_luclass [(lucpos, final class)] of the region's burning
    transitions. Returns {final class: kt CO2}.

    CAPRI's GAMS (arm/market_model.gms l. 2236-2245):

              GWPCO2BURMrkLu_(RMS,luClass1) $  (  reg_lu_emi(RMS,luCLass1,"CO2BUR")
                                               $ v_glucCostPerHa.range(RMS,luClass1)
                               ) ..

        *
               v_CO2EquEmisMrkLu(RMS,"CO2BUR",luClass1) =E=
        *
                      SUM(luc_to_luclass(lucpos,luClass1) $reg_lu_emi(RMS,lucpos,"CO2BUR") ,
                          v_lucpos(RMS,lucpos) * v_BioHisBurMrk(RMS,"CO2BUR",lucpos)
                          );

    Departures from CAPRI: none.
    """
    return _burning(v_lucpos, v_BioHisBurMrk, luc_to_luclass, "CO2BUR")


def GWPCH4BURMrkLu_(v_lucpos, v_BioHisBurMrk, luc_to_luclass):
    r"""v_CO2EquEmisMrkLu(RMS, "CH4BUR", luClass1): the burning's CH4, as GWPCO2BURMrkLu_, kt CH4.

    CAPRI's GAMS (arm/market_model.gms l. 2257-2266):

              GWPCH4BURMrkLu_(RMS,luClass1) $  (  reg_lu_emi(RMS,luCLass1,"CH4BUR")
                                               $ v_glucCostPerHa.range(RMS,luClass1)
                               ) ..

        *
               v_CO2EquEmisMrkLu(RMS,"CH4BUR",luClass1) =E=
        *
                      SUM(luc_to_luclass(lucpos,luClass1) $reg_lu_emi(RMS,lucpos,"CH4BUR") ,
                          v_lucpos(RMS,lucpos) * v_BioHisBurMrk(RMS,"CH4BUR",lucpos)
                          );

    Departures from CAPRI: none.
    """
    return _burning(v_lucpos, v_BioHisBurMrk, luc_to_luclass, "CH4BUR")


def GWPN2OBURMrkLu_(v_lucpos, v_BioHisBurMrk, luc_to_luclass):
    r"""v_CO2EquEmisMrkLu(RMS, "N2OBUR", luClass1): the burning's N2O, as GWPCO2BURMrkLu_, kt N2O.

    CAPRI's GAMS (arm/market_model.gms l. 2278-2286):

             GWPN2OBURMrkLu_(RMS,luclass1) $  ( reg_lu_emi(RMS,luclass1,"N2OBUR")
                                              $ v_glucCostPerHa.range(RMS,luClass1)
                               )..

               v_CO2EquEmisMrkLu(RMS,"N2OBUR",luClass1) =E=
        *
                       SUM( luc_to_luclass(lucpos,luClass1) $reg_lu_emi(RMS,lucpos,"N2OBUR") ,
                          v_lucpos(RMS,lucpos)* v_BioHisBurMrk(RMS,"N2OBUR",lucpos)
                          );

    Departures from CAPRI: none.
    """
    return _burning(v_lucpos, v_BioHisBurMrk, luc_to_luclass, "N2OBUR")


def GWPCO2HISMrkLU_(v_land, v_BioHisBurMrk, classes=("CROP", "GRSLND")):
    r"""v_CO2EquEmisMrkLu(RMS, "CO2HIS", CROP | GRSLND): the drained organic soils' CO2, cropland's area (CROP) and
    GRAS's (grassland's other than GRAS not drained by definition) x CAPRI's CO2HIS per ha of the class; classes those
    with CAPRI's coefficient (reg_lu_emi). Returns {class: kt CO2}.

    CAPRI's GAMS (arm/market_model.gms l. 2303-2313):

             GWPCO2HISMrkLU_(RMS,luClass1)  $ ( reg_lu_emi(RMS,luclass1,"CO2HIS")
                                              $ v_glucCostPerHa.range(RMS,luClass1)
                                              ) ..
        *
                v_CO2EquEmisMrkLu(RMS,"CO2HIS",luClass1) =E=
        *
                          ( v_land(RMS,"crop")   $ sameas(luCLass1, "crop")
        *                  GRSLND other than GRAS is not used by definition:
                          + v_land(RMS,"GRAS")   $ sameas(luCLass1, "grslnd"))
                          * v_BioHisBurMrk(RMS,"CO2HIS",luclass1)
                          ;

    Departures from CAPRI: none.
    """
    area = {"CROP": _g(v_land, "CROP"), "GRSLND": _g(v_land, "GRAS")}
    return {c: area[c] * _g(v_BioHisBurMrk, ("CO2HIS", c)) for c in classes if c in area}


def GWPCH4HISMrkLU_(v_land, v_BioHisBurMrk, classes=("CROP", "GRSLND")):
    r"""v_CO2EquEmisMrkLu(RMS, "CH4HIS", CROP | GRSLND): the drained organic soils' CH4, as GWPCO2HISMrkLU_, kt CH4.

    CAPRI's GAMS (arm/market_model.gms l. 2324-2334):

             GWPCH4HISMrkLU_(RMS,luClass1)  $ ( reg_lu_emi(RMS,luclass1,"CH4HIS")
                                              $ v_glucCostPerHa.range(RMS,luClass1)
                                              ) ..
        *
                v_CO2EquEmisMrkLu(RMS,"CH4HIS",luClass1) =E=
        *
                          ( v_land(RMS,"crop")   $ sameas(luCLass1, "crop")
        *                  GRSLND other than GRAS is not used by definition:
                          + v_land(RMS,"GRAS")   $ sameas(luCLass1, "grslnd"))
                          * v_BioHisBurMrk(RMS,"CH4HIS",luclass1)
                          ;

    Departures from CAPRI: none.
    """
    area = {"CROP": _g(v_land, "CROP"), "GRSLND": _g(v_land, "GRAS")}
    return {c: area[c] * _g(v_BioHisBurMrk, ("CH4HIS", c)) for c in classes if c in area}


def GWPglucMrkLu_(v_CO2EquEmisMrkLu: Mapping[str, Mapping[str, float]], p_globWarmPot) -> Dict[str, float]:
    r"""v_CO2EquEmisMrkLu(RMS, "GLUC", luClass1): GLUC per final class, the class's LULUCF gases at their global
    warming potentials. v_CO2EquEmisMrkLu {gas: {class: kt}}; p_globWarmPot(gas). Returns {class: kt CO2-eq}.

    CAPRI's GAMS (arm/market_model.gms l. 2345-2353):

            GWPglucMrkLu_(RMS,luClass1)  $ ( sum(reg_lu_emi(RMS,luclass1,ghgsLulucf), 1)
                                           $ v_glucCostPerHa.range(RMS,luClass1)
                                         )  ..
        *
                v_CO2EquEmisMrkLu(RMS,"GLUC",LuClass1) =E=

                             sum(reg_lu_emi(RMS,luclass1,ghgsLulucf),
                                 v_CO2EquEmisMrkLu(RMS,ghgsLulucf,LuClass1) * p_globWarmPot(ghgsLulucf)
                             );

    Departures from CAPRI: none: the gases the caller passes are reg_lu_emi's.
    """
    out: Dict[str, float] = {}
    for gas, by in v_CO2EquEmisMrkLu.items():
        for c, v in by.items():
            out[c] = out.get(c, 0.0) + float(v) * float(p_globWarmPot(gas))
    return out


def glucCostPerHa_(perton, v_CO2EquEmisMrkLu_GLUC, v_land_class):
    r"""v_glucCostPerHa(RMS, luClass1): the carbon cost per ha of the final class, the price on GLUC x the class's GLUC
    over its area (EUR per t x kt / 1000 ha = EUR per ha); 0 without area.

    CAPRI's GAMS (arm/market_model.gms l. 2357-2366):

             glucCostPerHa_(RMS,luClass1)  $ ( (not RMSSUP(RMS))
                                             $ v_glucCostPerHa.range(RMS,luClass1)
                                             $ p_carbonTax(RMS,"GLUC","perton")
                                         )  ..

        *         costperha [ Euro / ha ]  *    area [1000ha]
                v_glucCostPerHa(RMS,luClass1) * v_land(RMS,luclass1) =E=

        *                     p_carbontax [Euro/ton CO2] * carbon [1000 ton CO2 ] = carbonperha [t CO2 / ha] * area [1000 ha]
                              p_carbonTax(RMS,"GLUC","perton") * v_CO2EquEmisMrkLu(RMS,"GLUC",luClass1) ;

    Departures from CAPRI: the cost is 0 for a final class without land, where CAPRI's row (the cost times the area)
    leaves it undetermined; otherwise none.
    """
    a = float(v_land_class)
    return float(perton) * float(v_CO2EquEmisMrkLu_GLUC) / a if a > 0 else 0.0


def rentFromProdpriceLand_glucCost(luAgrMrk, v_glucCostPerHa, p_shFstInSecMrk):
    r"""The GLUC cost term of rentFromProdpriceLand_ (with %supremaMrk% on and a GLUC price): what the rent of an
    agricultural land type loses, EUR per ha: cropland's cost for TCRP and FRUN; for FODFAL its GRAS share's grassland
    cost and its TGRS share's cropland cost. v_glucCostPerHa {class: EUR per ha}; p_shFstInSecMrk {(first, second):
    share}. The rent is v_prodprice + PSEd less this term.

    CAPRI's GAMS (arm/market_model.gms l. 1707-1722):

         rentFromProdpriceLand_(RMS,luAgrMrk) $ (  DATA(RMS,luAgrMrk, "LEVL", "CUR")
                                                    $ (v_rentPerHa.range(RMS,luAgrMrk))
                                                    )..

        *        Any PSEd.xx1LAND (subsidy to some land) should be added to revenues of land owners:
            v_rentPerHa(RMS,luAgrMrk)  =E= sum(sameas(luAgrMrk,xx1Land),v_prodprice(RMS,xx1Land) + DATA(RMS,"PSEd",xx1Land,"CUR") )
        $iftheni.spam123 %supremaMrk%==on
        *        Any carbon price implies a land tax on final land use depending on carbon effects:
                                        - (                                       v_glucCostPerHa(RMS,"crop")    $ sameas(luAgrMrk,"tcrp")
                                          +                                       v_glucCostPerHa(RMS,"crop")    $ sameas(luAgrMrk,"frun")
                                          +( p_shFstInSecMrk(RMS,"gras","fodfal")*v_glucCostPerHa(RMS,"grslnd")
                                            +p_shFstInSecMrk(RMS,"tgrs","fodfal")*v_glucCostPerHa(RMS,"crop")  ) $ sameas(luAgrMrk,"fodfal")
                                          ) $ p_carbonTax(RMS,"GLUC","perton") ;

        $endif.spam123
                                   ;

    Departures from CAPRI: none.
    """
    if luAgrMrk in ("TCRP", "FRUN"):
        return _g(v_glucCostPerHa, "CROP")
    if luAgrMrk == "FODFAL":
        return (_g(p_shFstInSecMrk, ("GRAS", "FODFAL")) * _g(v_glucCostPerHa, "GRSLND")
                + _g(p_shFstInSecMrk, ("TGRS", "FODFAL")) * _g(v_glucCostPerHa, "CROP"))
    return 0.0


def rentForForeOlndArtif_(D_AREA, ForeOlndArtif, v_glucCostPerHa, p_shFstInSecMrk, luClass):
    r"""v_rentPerHa(RMS, FORE | OLND | ARTIF): the land type's rent, its D_AREA less the GLUC cost of the classes it
    belongs to, at their shares (p_shFstInSecMrk(class, type)); free only under a GLUC price (set_start_val.gms l.
    607), fixed at D_AREA otherwise. EUR per ha.

    CAPRI's GAMS (arm/market_model.gms l. 1725-1731):

         rentForForeOlndArtif_(RMS,ForeOlndArtif) $ (  DATA(RMS,ForeOlndArtif, "LEVL", "CUR")
        *                                            $ p_carbonTax(RMS,"GLUC","perton")
                                                    $ (v_rentPerHa.range(RMS,ForeOlndArtif))
                                                    )..
            v_rentPerHa(RMS,ForeOlndArtif) =E= DATA(RMS,ForeOlndArtif,"D_AREA","CUR")
                                            -  sum(luClass, p_shFstInSecMrk(RMS,luClass,ForeOlndArtif) * v_glucCostPerHa(RMS,luClass))
                                            ;

    Departures from CAPRI: none.
    """
    return float(D_AREA) - sum(_g(p_shFstInSecMrk, (c, ForeOlndArtif)) * _g(v_glucCostPerHa, c) for c in luClass)
