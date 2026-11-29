r"""CAPRI's LULUCF rows of the regional supply model (supply/supply_model.gms l. 2647-3039, 4000-4009, with
%ghgAbatement% on): the land use shares (LANDSHARE_), the biomass CO2 per ha of cropland and grassland
(bioMassPerHa_), the biomass CO2 of the land transitions (GWPCO2BIOlucpos_, GWPCO2BIO_), grassland's soil organic carbon
and the soil carbon factors of cropland and grassland (socGrslnd_, SOCFactor_), the soil carbon CO2 of the transitions
(GWPCO2SOIlucpos_, GWPCO2SOI_) and its N2O (GWPN2OSOI_), the burning (GWPCO2BUR_, GWPCH4BUR_, GWPN2OBUR_), the drained
organic soils' CO2 and CH4 (GWPCO2HIS_, GWPCH4HIS_) and the LULUCF total GLUC (GWPLUC_).

CAPRI's forms: supply_model.gms sets %debugBIOSOIEqu% on (l. 66), so GWPCO2BIO_ and GWPCO2SOI_ are the sums over the
transitions of their per-transition rows (l. 2717-2744, 2854-2923; the forms of l. 2692-2711, 2785-2849 are not
compiled); %rewetting_optional% is not set, so the histosols' rows take the iHisCr / IHISGR form (l. 2989-2998).

The model evaluates the rows after the regional solve, for the accounts (capri_mod/environmental/lulucf.py): without a
price on LULUCF emissions in the Green Deal step they enter neither the objective nor another row, so the regional
solution does not depend on them (KNOWN_ISSUES K189). The variables of the rows are fixed at CAPRI's coefficients
(capri_mod/environmental/equations/calc_lulucf_carbon.py) except where supply/set_miti_bounds.gms l. 755-784 frees
them: the biomass CO2 of cropland and grassland, their soil carbon factors and grassland's soil carbon, which the rows
here compute at the solution.

Checked at CAPRI's own 2030 reference (capri_mod/tests/test_lulucf_rows.py: its transitions, land types and classes,
environment/luc_2030.csv, summed over the units of each member state): CO2HIS, CH4HIS, the burning, N2OSOI and CO2SOI
(with CAPRI's CO2SEQ, which its reported CO2SOI includes) equal CAPRI's reported GROF items in all 26 member states
within 1e-12. CAPRI reports these items from its report call of calc_lulucf_carbon.gms (reports/sol_simy.gms l.
1684-1720), not from these rows; for CO2BIO the two differ: bioMassPerHa_ weights cropland's and grassland's JRC
classes with their own climate shares (p_sharClimLuJRC of cropland_tot, grassland, shrubland), the report with the
class's (p_sharClim), so the row's CO2BIO is CAPRI's reported value in the 9 member states with one climate zone or
equal shares and within 0.94% (Portugal) elsewhere. A point for the project lead: CAPRI's model rows and its report
disagree there; the model's results take the report (CAPRI's dataOut).

Units: v_actLevl(lucpos) in 1000 ha (per year for a change, the remaining area in full, as the LUC estimation's
transitions, capri_mod/environmental/luc.py), the coefficients in t per ha, the rows' results in kt of the gas; GLUC in
kt CO2-eq.

The functions take one region's values: v_BioHisBur {(item, cols): t per ha}, v_soilCarbon {(climzone, luClass): t C
per ha}, v_SOCfactor {(luClass, climzone): factor}, p_soilCarbon {(climzone, cols, item): value}, the transitions
{lucpos: 1000 ha}.
"""
from __future__ import annotations

from typing import Dict, Mapping

from capri_mod.units import M_C, M_CO2, M_N2O_N

C_TO_CO2 = M_CO2 / M_C          # CAPRI's 44/12

#: CAPRI's sets of the special soil carbon factors (l. 2876-2880, 2908-2913)
TO_RESLND = ("FORRES", "CRPRES", "GRSRES")
TO_ARTIF = ("FORART", "CRPART", "GRSART")
FROM_RESLND = ("RESFOR", "RESCRP", "RESGRS")
FROM_ARTIF = ("ARTFOR", "ARTCRP", "ARTGRS")


def _g(d, k):
    """d[k] as a float (0 where missing), or the value itself where it is symbolic (a CasADi expression of the
    regional NLP under a GLUC price, capri_mod/supply/regional_nlp/luc.py)."""
    v = d.get(k, 0.0)
    if v is None:
        return 0.0
    if type(v).__module__.split(".")[0] == "casadi":
        return v                                  # (float() of a CasADi symbol is NaN, without an error)
    return float(v)


def LANDSHARE_(v_actLevl: Mapping[str, float], data_y: Mapping[str, float] = None) -> Dict[str, float]:
    r"""v_landshare(r, FRUN | ARAC | GRAS): permanent and annual crops' shares of cropland, GRAS's of the grassland class
    (l. 2656-2662). v_actLevl {FRUN, ARAC, GRAS, CROP, GRSLND: 1000 ha}; data_y the same at "Y" (the row's condition,
    CAPRI's DATA(r, landType, "LEVL", "Y")), by default v_actLevl itself. Returns {land type: share} for the land types
    with a level.

    CAPRI's GAMS (supply/supply_model.gms l. 2656-2662):

            LANDSHARE_(RUNR,landTypesNoSlak) $ DATA(RUNR,landTypesNoSlak,"LEVL","Y") ..

               v_landshare(RUNR,landTypesNoSlak) =E=
                                (v_actLevl(RUNR,"FRUN","T")/v_actLevl(RUNR,"CROP","T"))  $ sameas(landTypesNoSlak,"FRUN")
                              + (v_actLevl(RUNR,"ARAC","T")/v_actLevl(RUNR,"CROP","T"))  $ sameas(landTypesNoSlak,"ARAC")
                              + (v_actLevl(RUNR,"GRAS","T")/v_actLevl(RUNR,"grslnd","T"))$ sameas(landTypesNoSlak,"GRAS")
                             ;

    Departures from CAPRI: where data_y is not given (the accounts after the solve), the row's condition on the land
    type's level at the solution, not at "Y"."""
    cond = v_actLevl if data_y is None else data_y
    out = {}
    for lt, cls in (("FRUN", "CROP"), ("ARAC", "CROP"), ("GRAS", "GRSLND")):
        if _g(cond, lt) and _g(cond, cls):
            out[lt] = v_actLevl[lt] / v_actLevl[cls]
    return out


def bioMassPerHa_(p_biomassJrc, p_sharClimLuJRC, v_landshare, r, CLIMZONE, classes=("CROP", "GRSLND")):
    r"""v_BioHisBur(r, "CO2BIO", CROP | GRSLND): the biomass CO2 per ha of cropland and grassland, JRC's stocks of their
    classes weighted with the land use shares at the solution and the climate zones' shares of total cropland, of
    grassland and of shrubland, x 44/12 (l. 2670-2687). classes: those with a level (CAPRI: DATA(r, luClass, "LEVL",
    "Y")). Returns {(CO2BIO, class): t CO2 per ha}.

    CAPRI's GAMS (supply/supply_model.gms l. 2670-2687):

            bioMassPerHa_(RUNR,luclass) $ ( luClassAgr(luclass) $ DATA(RUNR,luClass,"LEVL","Y"))..

            v_BioHisBur(RUNR,"CO2BIO",luclass) =E=( sum(climzone,

                                             (   p_biomassJrc(RUNR,"cropland_per",climzone)  * v_landshare(RUNR,"FRUN")
                                              +  p_biomassJrc(RUNR,"cropland",climzone)      * v_landshare(RUNR,"ARAC"))
        *                                     ... multiplied with climate share for total cropland (disaggregation not available)
                                              *  p_sharClimLuJRC(RUNR,climzone,"cropland_tot")) * 44/12 ) $sameas(luclass,"crop")

                                          +
                                                (sum(climzone,

                                                 p_biomassJrc(RUNR,"grassland",climzone)     * v_landshare(RUNR,"GRAS")
                                              *  p_sharClimLuJRC(RUNR,climzone,"Grassland")
                                              +  p_biomassJrc(RUNR,"shrubland",climzone)     * (1- v_landshare(RUNR,"GRAS"))
                                              *  p_sharClimLuJRC(RUNR,climzone,"Shrubland")) * 44/12)$sameas(luclass,"grslnd")

                                               ;

    Departures from CAPRI: none."""
    bm = lambda j, cz: _g(p_biomassJrc, (r, j, cz))
    sh = lambda cz, j: _g(p_sharClimLuJRC, (r, cz, j))
    out = {}
    if "CROP" in classes:
        out[("CO2BIO", "CROP")] = sum((bm("cropland_per", cz) * _g(v_landshare, "FRUN") + bm("cropland", cz)
                                       * _g(v_landshare, "ARAC")) * sh(cz, "cropland_tot") for cz in CLIMZONE) * C_TO_CO2
    if "GRSLND" in classes:
        g = _g(v_landshare, "GRAS")
        out[("CO2BIO", "GRSLND")] = sum(bm("grassland", cz) * g * sh(cz, "grassland") + bm("shrubland", cz) * (1 - g)
                                        * sh(cz, "shrubland") for cz in CLIMZONE) * C_TO_CO2
    return out


def GWPCO2BIOlucpos_(v_BioHisBur, LUC_fromLU_toLU1, noLUCagr):
    r"""v_CO2EquEmisLucpos(r, "CO2BIO", lucpos): the biomass CO2 per ha of a transition, the initial class's stock
    released less the final class's taken up (the forest's with the correction factors corf), forest management's on
    forest remaining forest; cropland and grassland remaining themselves have none (their carbon is CO2SEQ's; l.
    2724-2744). Returns {lucpos: t CO2 per ha}.

    CAPRI's GAMS (supply/supply_model.gms l. 2724-2744):

            GWPCO2BIOlucpos_(RUNR,lucpos)  ..
        *
                v_CO2EquEmisLucpos(RUNR,"CO2BIO",lucpos) =E=
        *
        *                                                            no agric carbon effects: covered by CO2SEQ from calc_cBalance
                      SUM( luc_fromLU_toLU1(lucpos,luClass,luClass1)  $ (not noLucAgr(lucPos)),

                                                       (

        * ... CO2 release (positive value) in old land use class (BEFORE transition)
                              (  v_BioHisBur(RUNR,"CO2BIO",luclass)
                                 * (1 + (v_BioHisBur(runr,"CO2BIOfrom","corf") -1) $ sameas(luclass,"fore") )

        * ... CO2 sequestration (negative value there for -) in new land use class (AFTER transition)
                               - v_BioHisBur(RUNR,"CO2BIO",luclass1)
                                 * (1 + (v_BioHisBur(runr,"CO2BIOto","corf") -1) $ sameas(luclass1,"fore") )    ) $ (not sameas(lucpos,"forfor"))

        *     CO2 sequestration during forest management (remaining class, no LUC)
                           +  v_BioHisBur(RUNR,"CO2BIO","forfor")                                      $ (    sameas(lucpos,"forfor"))

                          ) );

    Departures from CAPRI: none."""
    b = lambda it, c: _g(v_BioHisBur, (it, c))
    out = {}
    for lp, c0, c1 in LUC_fromLU_toLU1:
        if lp in noLUCagr:
            continue
        if lp == "FORFOR":
            v = b("CO2BIO", "FORFOR")
        else:
            v = (b("CO2BIO", c0) * (1 + ((b("CO2BIOfrom", "corf") - 1) if c0 == "FORE" else 0.0))
                 - b("CO2BIO", c1) * (1 + ((b("CO2BIOto", "corf") - 1) if c1 == "FORE" else 0.0)))
        out[lp] = v
    return out


def GWPCO2BIO_(v_actLevl_luc, perha):
    r"""v_CO2EquEmis(r, "CO2BIO"): the transitions' areas x their biomass CO2 per ha (l. 2717-2721), kt CO2.

    CAPRI's GAMS (supply/supply_model.gms l. 2717-2721):

            GWPCO2BIO_(RUNR)  ..
        *
                v_CO2EquEmis(RUNR,"CO2BIO") =E=
        *
                      SUM( lucpos, v_actLevl(RUNR,lucpos,"T")* v_CO2EquEmisLucpos(RUNR,"CO2BIO",lucpos) );

    Departures from CAPRI: none."""
    return sum(_g(v_actLevl_luc, lp) * v for lp, v in perha.items())


def socGrslnd_(p_soilCarbon, v_landshare, CLIMZONE):
    r"""v_soilCarbon(r, climzone, "GRSLND"): grassland's soil organic carbon per ha, GRAS's and shrubland's weighted
    with GRAS's share at the solution (l. 2755-2761), where CAPRI's coefficient has one. p_soilCarbon {(climzone,
    cols, item): value} of the region. Returns {(climzone, "GRSLND"): t C per ha}.

    CAPRI's GAMS (supply/supply_model.gms l. 2755-2761):

            socGrslnd_(RUNR,climzone) $ p_soilCarbon(runr,climzone,"grslnd","soc","y") ..

               v_soilCarbon(RUNR,climzone,"grslnd") =E=

                                  p_soilCarbon(runr,climzone,"GRAS","soc","y")   * v_landshare(RUNR,"GRAS")
                                + p_soilCarbon(runr,climzone,"SHRU","soc","y")   * (1- v_landshare(RUNR,"GRAS"))
                                  ;

    Departures from CAPRI: none."""
    g = _g(v_landshare, "GRAS")
    return {(cz, "GRSLND"): _g(p_soilCarbon, (cz, "GRAS", "SOC")) * g + _g(p_soilCarbon, (cz, "SHRU", "SOC")) * (1 - g)
            for cz in CLIMZONE if _g(p_soilCarbon, (cz, "GRSLND", "SOC"))}


def SOCFactor_(p_SOCfactorJRC, v_landshare, r, free):
    r"""v_SOCfactor(r, CROP | GRSLND, climzone): the stock change factor of cropland and grassland, JRC's factors of
    their classes weighted with the land use shares at the solution, x 44/12 (l. 2764-2777), for the (class, climate
    zone) pairs whose variable has a range (free: set_miti_bounds.gms l. 765-767, CAPRI's factor and the climate share
    nonzero). Returns {(luClass, climzone): value}.

    CAPRI's GAMS (supply/supply_model.gms l. 2764-2777):

            SOCFactor_(RUNR,luclass,climzone) $ v_SOCfactor.range(RUNR,luClass,climzone) ..

               v_SOCfactor(RUNR,luClass,climzone) =E=
                               (
                                 (  p_SOCfactorJRC(RUNR,climzone,"cropland")     * v_landshare(RUNR,"ARAC")
                                  + p_SOCfactorJRC(RUNR,climzone,"cropland_per") * v_landshare(RUNR,"FRUN")
                                  ) * 44/12
                               )  $sameas(luClass,"CROP")
                            +
                              (
                                (  p_SOCfactorJRC(RUNR,climzone,"grassland")     * v_landshare(RUNR,"GRAS")
                                 + p_SOCfactorJRC(RUNR,climzone,"shrubland")     * (1- v_landshare(RUNR,"GRAS"))
                                )  * 44/12
                                ) $sameas(luClass,"grslnd");

    Departures from CAPRI: none."""
    f = lambda cz, j: _g(p_SOCfactorJRC, (r, cz, j))
    out = {}
    for lc, cz in free:
        if lc == "CROP":
            v = f(cz, "cropland") * _g(v_landshare, "ARAC") + f(cz, "cropland_per") * _g(v_landshare, "FRUN")
        elif lc == "GRSLND":
            v = f(cz, "grassland") * _g(v_landshare, "GRAS") + f(cz, "shrubland") * (1 - _g(v_landshare, "GRAS"))
        else:
            continue
        out[(lc, cz)] = v * C_TO_CO2
    return out


def GWPCO2SOIlucpos_(v_soilCarbon, v_SOCfactor, p_soilCarbon, LUC_fromLU_toLU1, noLUCagr, mainluc, luClassMain,
                     CLIMZONE):
    r"""v_CO2EquEmisLucpos(r, "CO2SOI", lucpos): the soil organic carbon CO2 per ha of a transition. From a class with
    soil carbon data (forest, cropland, grassland): its stock x (its factor x (1 for the transitions among them, 1 to
    residual land, 0.1 to artificial land) less the final class's factor), over the initial class's climate shares;
    from residual or artificial land to one of the three: the final class's stock x its factor (x 1, x 0.1) taken up
    (l. 2861-2923). Returns {lucpos: t CO2 per ha} (CAPRI's stock change factors carry the 44/12).

    CAPRI's GAMS (supply/supply_model.gms l. 2861-2923):

            GWPCO2SOIlucpos_(RUNR,lucpos)  ..
        *
               v_CO2EquEmisLucpos(RUNR,"CO2SOI",lucpos) =E=
        *
        *                                                             no agric carbon effects: covered by CO2SEQ from calc_cBalance
                       SUM( luc_fromLU_toLU1(lucpos,luClass,luClass1) $ (not noLucAgr(lucPos)) ,

                             (

        *     ... CASE 1: previous land use class is a main class (with SOC data)

                           sum (climzone  ,

        *          -- soil carbon stock in the previous land use class
                            v_soilCarbon(RUNR,climzone,luClass)

                         *(
        *             - factor in previous land use...
                            v_SOCfactor(RUNR,luclass,climzone)
        *                   ... modified by special loss/gain factor:
        *                            100% release when mainLuc (gains in new land use are considered below)
                                * (1 $ mainluc(lucpos)
        *                            100% release when to resLnd (and no gains at all)
                                +  1 $ (sameas(lucpos,"FORRES") or sameas(lucpos,"CRPRES") or sameas(lucpos,"GRSRES"))
        *                            10% release when to ARTIF (and no other gains at all)
                                   + .1 $ (sameas(lucpos,"FORART") or sameas(lucpos,"CRPART") or sameas(lucpos,"GRSART")))


        *              - minus factor after land use change (for gains to be considered, only for mainLUC)
                         -  v_SOCfactor(RUNR,luclass1,climzone) $ (luClassMain(luclass) )
                           )
        *          -- weighted with climate shares
                          * p_soilCarbon(RUNR,climzone,luClass,"climsh","Y")

                                  )  $ luClassMain(luclass)

        *     ... CASE 2: land use change from resland and artif (no SOC data): sequestration under new land use class (with SOC data)

                      +    sum(climzone  ,

        *          -- soil carbon stock in the new land use class (gains, hence minus)

                           -v_soilCarbon(RUNR,climzone,luClass1)

        *              - factor after land use change (hence minus, as these are gains)
                        * (v_SOCfactor(RUNR,luclass1,climzone)

        *                 ... modified by special loss/gain factor
        *                            100% gain when from resLnd

                                 *(  1 $ (sameas(lucpos,"RESFOR") or sameas(lucpos,"RESCRP") or sameas(lucpos,"RESGRS"))
        *                            10% gain when from artif
                                 +  .1 $ (sameas(lucpos,"ARTFOR") or sameas(lucpos,"ARTCRP") or sameas(lucpos,"ARTGRS"))
                                   )
                             )

        *          -- weighted with climate shares
                          * p_soilCarbon(RUNR,climzone,luClass1,"climsh","Y")

        *                   Following set is smaller than "not luClassMain" as transitions from/to wetlnd and RESART/ARTRES have missing SOC data
                                 )  $ (sameas(lucpos,"RESFOR") or sameas(lucpos,"RESCRP") or sameas(lucpos,"RESGRS")or
                                      sameas(lucpos,"ARTFOR") or sameas(lucpos,"ARTCRP") or sameas(lucpos,"ARTGRS"))
                          )  );

    The final class's factor is subtracted wherever the initial class is a main class (luClassMain(luclass)), as the
    compiled form writes it (the other form, l. 2785-2849, only for mainluc transitions); the factors of the other
    classes are 0, so the two agree. Departures from CAPRI: none."""
    out = {}
    for lp, c0, c1 in LUC_fromLU_toLU1:
        if lp in noLUCagr:
            continue
        v = 0.0
        if c0 in luClassMain:
            spec = (1.0 if lp in mainluc else 0.0) + (1.0 if lp in TO_RESLND else 0.0) + (0.1 if lp in TO_ARTIF else 0.0)
            v += sum(_g(v_soilCarbon, (cz, c0)) * (_g(v_SOCfactor, (c0, cz)) * spec - _g(v_SOCfactor, (c1, cz)))
                     * _g(p_soilCarbon, (cz, c0, "climSh")) for cz in CLIMZONE)
        if lp in FROM_RESLND or lp in FROM_ARTIF:
            spec = (1.0 if lp in FROM_RESLND else 0.0) + (0.1 if lp in FROM_ARTIF else 0.0)
            v += sum(-_g(v_soilCarbon, (cz, c1)) * (_g(v_SOCfactor, (c1, cz)) * spec)
                     * _g(p_soilCarbon, (cz, c1, "climSh")) for cz in CLIMZONE)
        out[lp] = v
    return out


def GWPCO2SOI_(v_actLevl_luc, perha):
    r"""v_CO2EquEmis(r, "CO2SOI"): the transitions' areas x their soil carbon CO2 per ha (l. 2854-2859), kt CO2.

    CAPRI's GAMS (supply/supply_model.gms l. 2854-2859):

            GWPCO2SOI_(RUNR)  ..
        *
               v_CO2EquEmis(RUNR,"CO2SOI") =E=
        *
                       SUM(lucpos, v_actLevl(RUNR,lucpos,"T")
                                 * v_CO2EquEmisLucpos(RUNR,"CO2SOI",lucpos) );

    Departures from CAPRI: none."""
    return sum(_g(v_actLevl_luc, lp) * v for lp, v in perha.items())


def GWPN2OSOI_(CO2SOI, p_CN):
    r"""v_CO2EquEmis(r, "N2OSOI"): the N2O of the soil carbon lost, CO2SOI / the C:N ratio x 12/28 x 1% (IPCC 2006
    vol. 4 eq. 11.8; l. 2927-2929), kt N2O; 0 without a C:N ratio (the row's condition).

    CAPRI's GAMS (supply/supply_model.gms l. 2927-2929):

         GWPN2OSOI_(RUNR) $ p_CN(RUNR) ..
        *
               v_CO2EquEmis(RUNR,"N2OSOI") =E=  v_CO2EquEmis(RUNR,"CO2SOI") / p_CN(RUNR) * 12/28 * 0.01;

    Departures from CAPRI: none."""
    return CO2SOI / p_CN * M_C / M_N2O_N * 0.01 if p_CN else 0.0          # CAPRI's 12/28: CO2 x 12/44 x 44/28


def _burning(v_actLevl_luc, v_BioHisBur, gas):
    return sum(_g(v_actLevl_luc, lp) * v for (it, lp), v in v_BioHisBur.items() if it == gas)


def GWPCO2BUR_(v_actLevl_luc, v_BioHisBur):
    r"""v_CO2EquEmis(r, "CO2BUR"): the transitions' areas x their burning CO2 per ha (l. 2934-2940), kt CO2.

    CAPRI's GAMS (supply/supply_model.gms l. 2934-2940):

            GWPCO2BUR_(RUNR)  ..
        *
               v_CO2EquEmis(RUNR,"CO2BUR") =E=
        *
                      SUM( lucpos  ,
                          v_actLevl(RUNR,lucpos,"T")* v_BioHisBur(RUNR,"CO2BUR",lucpos)
                          );

    Departures from CAPRI: none."""
    return _burning(v_actLevl_luc, v_BioHisBur, "CO2BUR")


def GWPCH4BUR_(v_actLevl_luc, v_BioHisBur):
    r"""v_CO2EquEmis(r, "CH4BUR"): the transitions' areas x their burning CH4 per ha (l. 2943-2949), kt CH4.

    CAPRI's GAMS (supply/supply_model.gms l. 2943-2949):

            GWPCH4BUR_(RUNR)  ..
        *
               v_CO2EquEmis(RUNR,"CH4BUR") =E=
        *
                      SUM( lucpos  ,
                          v_actLevl(RUNR,lucpos,"T")* v_BioHisBur(RUNR,"CH4BUR",lucpos)
                          );

    Departures from CAPRI: none."""
    return _burning(v_actLevl_luc, v_BioHisBur, "CH4BUR")


def GWPN2OBUR_(v_actLevl_luc, v_BioHisBur):
    r"""v_CO2EquEmis(r, "N2OBUR"): the transitions' areas x their burning N2O per ha (l. 2952-2958), kt N2O.

    CAPRI's GAMS (supply/supply_model.gms l. 2952-2958):

            GWPN2OBUR_(RUNR)  ..
        *
               v_CO2EquEmis(RUNR,"N2OBUR") =E=
        *
                      SUM( lucpos  ,
                          v_actLevl(RUNR,lucpos,"T")* v_BioHisBur(RUNR,"N2OBUR",lucpos)
                          );

    Departures from CAPRI: none."""
    return _burning(v_actLevl_luc, v_BioHisBur, "N2OBUR")


def _histosol(v_actLevl_luc, v_landshare, v_BioHisBur, luc_to_luClass, item, idle):
    g = _g(v_landshare, "GRAS")
    out = 0.0
    for lp, c1 in luc_to_luClass:
        red = _g(idle, c1)
        out += _g(v_actLevl_luc, lp) * (g if c1 == "GRSLND" else 1.0) * _g(v_BioHisBur, (item, c1)) * (1 - red)
    return out


def GWPCO2HIS_(v_actLevl_luc, v_landshare, v_BioHisBur, luc_to_luClass, idle):
    r"""v_CO2EquEmis(r, "CO2HIS"): the drained organic soils' CO2, the transitions' areas into each final class x
    (grassland: GRAS's share) x the class's CO2HIS per ha, less the idled histosols' share (l. 2965-3000), kt CO2.
    idle {CROP | GRSLND: v_Miti(iHisCr | IHISGR, fallow, N2OHIS) x (1 - QEmitt), where the option has a MaxShare}.

    CAPRI's GAMS (supply/supply_model.gms l. 2965-2976 and the form compiled without %rewetting_optional%, l.
    2989-3000):

             GWPCO2HIS_(RUNR)  ..
        *
                v_CO2EquEmis(RUNR,"CO2HIS") =E=
        *
                      SUM( luc_to_luClass(lucpos,luClass1),
                            v_actLevl(RUNR,lucpos,"T")
        *                  GRSLND other than GRAS is not used by definition:
                          *(1 + (v_landshare(RUNR,"GRAS")-1) $ sameas(luCLass1, "grslnd"))
                          * v_BioHisBur(RUNR,"CO2HIS",luclass1)
        *                                           -- possible set aside of histosols
        *                                              NOTE: for historical reasons the target emission
        *                                                    is set to "N2OHIS" (not CO2HIS or CH4HIS)
        ...
        $else.wet1
        *                       Current specification without distinction may be run in in two variants (but without endogenous choice):
        *                       (1) iHisCr = combinaiton of compulsory rewetting + idling (default specification)
        *                       (2) iHisCr = no rewetting, only idling (specification upto r9954, now only sensitivity run))
        *                       NOTE: The "QEmitt" entry may be set in a policy file >0 (e.g. = 0.5)
                          *(1 - v_Miti(RUNR,"iHisCr","fallow","N2OHIS")*(1-p_ghgMiti(RUNR,"iHisCr","fallow","N2OHIS","QEmitt"))
                                $ (p_ghgMiti(RUNR,"iHisCr","fallow","N2OHIS","MaxShare") $ sameas("CROP",luClass1))
                              - v_Miti(RUNR,"IHISGR","fallow","N2OHIS")*(1-p_ghgMiti(RUNR,"iHisGr","fallow","N2OHIS","QEmitt"))
                                $ (p_ghgMiti(RUNR,"IHISGR","fallow","N2OHIS","MaxShare") $ sameas("GRSLND",luClass1))
                              )
        $endif.wet1
                          );

    Departures from CAPRI: none."""
    return _histosol(v_actLevl_luc, v_landshare, v_BioHisBur, luc_to_luClass, "CO2HIS", idle)


def GWPCH4HIS_(v_actLevl_luc, v_landshare, v_BioHisBur, luc_to_luClass, idle):
    r"""v_CO2EquEmis(r, "CH4HIS"): the drained organic soils' CH4, as GWPCO2HIS_ with the class's CH4HIS per ha (l.
    3004-3039), kt CH4.

    CAPRI's GAMS (supply/supply_model.gms l. 3004-3015 and l. 3028-3039):

              GWPCH4HIS_(RUNR)  ..
        *
                v_CO2EquEmis(RUNR,"CH4HIS") =E=
        *
                      SUM( luc_to_luClass(lucpos,luClass1),
                            v_actLevl(RUNR,lucpos,"T")
        *                  GRSLND other than GRAS is not used by definition:
                          *(1 + (v_landshare(RUNR,"GRAS")-1) $ sameas(luCLass1, "grslnd"))
                          * v_BioHisBur(RUNR,"CH4HIS",luclass1)
        *                                           -- possible set aside of histosols
        *                                              NOTE: for historical reasons the target emission
        *                                                    is set to "N2OHIS" (not CH4HIS or CH4HIS)
        ...
        $else.wet1
        *                       Current specification without distinction may be run in in two variants (but without endogenous choice):
        *                       (1) iHisCr = combinaiton of compulsory rewetting + idling (default specification)
        *                       (2) iHisCr = no rewetting, only idling (specification upto r9954, now only sensitivity run))
        *                       NOTE: The "QEmitt" entry may be set in a policy file >0 (e.g. = 0.5)
                          *(1 - v_Miti(RUNR,"iHisCr","fallow","N2OHIS")*(1-p_ghgMiti(RUNR,"iHisCr","fallow","N2OHIS","QEmitt"))
                                $ (p_ghgMiti(RUNR,"iHisCr","fallow","N2OHIS","MaxShare") $ sameas("CROP",luClass1))
                              - v_Miti(RUNR,"IHISGR","fallow","N2OHIS")*(1-p_ghgMiti(RUNR,"iHisGr","fallow","N2OHIS","QEmitt"))
                                $ (p_ghgMiti(RUNR,"IHISGR","fallow","N2OHIS","MaxShare") $ sameas("GRSLND",luClass1))
                              )
        $endif.wet1
                          );

    Departures from CAPRI: none."""
    return _histosol(v_actLevl_luc, v_landshare, v_BioHisBur, luc_to_luClass, "CH4HIS", idle)


def GWPLUC_(v_CO2EquEmis, p_globWarmPot, GASrep_TO_GHGS_GLUC, CO2SEQ=0.0):
    r"""v_CO2EquEmis(r, "GLUC"): the LULUCF total, its gases at their global warming potentials plus CO2SEQ
    (l. 4000-4009), kt CO2-eq. v_CO2EquEmis {gas: kt}; GASrep_TO_GHGS_GLUC: GLUC's gases.

    CAPRI's GAMS (supply/supply_model.gms l. 4000-4009):

            GWPLUC_(RUNR) ..
        *
                v_CO2EquEmis(RUNR,"GLUC") =E=

                   sum(GASrep_TO_GHGS("GLUC",GHGS),v_CO2EquEmis(RUNR,GHGs)*p_globWarmPot(GHGs))

                +  v_CO2EquEmis(RUNR,"CO2SEQ")


                   ;

    Departures from CAPRI: none; CO2SEQ is GWPCO2SEQ_'s (the mitigation options' extra sequestration, l. 4029-4082),
    the caller's."""
    return sum(_g(v_CO2EquEmis, g) * float(p_globWarmPot[g]) for g in GASrep_TO_GHGS_GLUC) + CO2SEQ


def GWPCO2SEQ_(winterCov=None, till=None, legSh=None, biod=None, buff=None, rotGraz=None, bioChar=None):
    r"""v_CO2EquEmis(r, "CO2SEQ"): the mitigation options' extra soil carbon sequestration against their initial
    shares (l. 4029-4082), kt CO2 (negative where carbon is stored), with %premCapMitTech% off (the IniShare
    branches). Each argument is one option's term, None where the option is off; the values may be numbers or
    CasADi expressions (the regional NLP's columns):
        winterCov (othImpact, CATC, uaaEqu, IniShare)               term (1): othImpact x (CATC - uaaEqu x IniShare)
        till      ([(share, IniShare, othImpact)], TILLSET area)    term (2)
        legSh     (othImpact, OFAR, share)                          term (3): - othImpact x OFAR x share
        biod      ([(share, IniShare, othImpact)], non-grass area)  term (4)
        buff      ([(share, IniShare, othImpact)], non-grass area)  term (5), halved
        rotGraz   (share, IniShare, othImpact, grassland area)      term (6)
        bioChar   (share, IniShare, othImpact, non-grass area)      term (7)
    The areas are the levels (1000 ha) of the crops the terms name: the tillage set's (DATA TILLSET), the crops
    other than GRAE and GRAI, the grassland activities (GRSACT). othImpact in t CO2 per ha (per unit share).

    CAPRI's GAMS (supply/supply_model.gms l. 4029-4082):

           GWPCO2SEQ_(RUNR)..

                v_CO2EquEmis(RUNR,"CO2SEQ") =E=

        *          (1) Winter cover effects on sequestration from additional C input (in CO2)
                  [p_ghgMiti(RUNR,"CATC","WinterCov","othImpact","CO2SEQ")
        *             winter cover in scenario:
                  * ( v_actLevl(RUNR,"CATC","T") - v_actLevl(RUNR,"uaaEqu","T") *
        *             minus winter cover at initial share = UAAR in scenario * initial share
        $ifi not %premCapMitTech% == on   p_ghgMiti(RUNR,"CATC","WinterCov","CO2SEQ","IniShare")
        $ifi %premCapMitTech% == on       p_ghgMiti(RUNR,"CATC","WinterCov","CO2SEQ","IniShareNoAECM")
                    )]
        *         $ (  p_entlLimit(runr,"DPGREEN","DDGreen","Limit") $ p_DPGreeningLimits(runr,"ecoSetAside") )

        *          (2) effect from tillage measures
                +  sum(mitiTechTill,(v_Miti(RUNR,"cropMiti",mitiTechTill,"co2seq")
        $ifi not %premCapMitTech% == on  - p_ghgMiti(RUNR,"cropMiti",mitiTechTill,"CO2SEQ","IniShare")
        $ifi     %premCapMitTech% == on  - p_ghgMiti(RUNR,"cropMiti",mitiTechTill,"CO2SEQ","IniShareNoAECM")
                                     )* p_ghgMiti(RUNR,"cropMiti",mitiTechTill,"othImpact","CO2SEQ"))
                 * sum((mcact,A) $ (p_technFact(RUNR,MCACT,"LEVL",A) $ %data%(RUNR,MCACT,"TILLSET","Y")),v_actLevl(RUNR,mcact,A))

        *          (3) Effect from higher legume share in temporary grassland
                - [p_ghgMiti(RUNR,"OFAR","LegSh","othImpact","CO2SEQ")
                  *  sum(A $ p_technFact(RUNR,"OFAR","LEVL",A),v_actLevl(RUNR,"OFAR",A))
                  * v_Miti(RUNR,"OFAR","Legsh","BioFix")]

        *          (4) Effect from landscape features (not on grassland)
                 + sum(mitiTechBiod,(v_Miti(RUNR,"cropMiti",mitiTechBiod,"bioDiv")
        $ifi not %premCapMitTech% == on   - p_ghgMiti(RUNR,"cropMiti",mitiTechBiod,"bioDiv","IniShare")
        $ifi     %premCapMitTech% == on   - p_ghgMiti(RUNR,"cropMiti",mitiTechBiod,"bioDiv","IniShareNoAECM")
                                     )* p_ghgMiti(RUNR,"cropMiti",mitiTechBiod,"othImpact","CO2SEQ"))
                  * sum((mcact,A) $ (p_technFact(RUNR,MCACT,"LEVL",A) $ ((not sameas(mcact,"grae")) and (not sameas(mcact,"grai")))),
                    v_actLevl(RUNR,mcact,A))

        *          (5) Effect from buffer strips (not on grassland)
                 + sum((mitiTechBuff,targNitr),(v_miti.l(RUNR,"cropMiti",mitiTechBuff,targNitr)
        $ifi not %premCapMitTech% == on    - p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,targNitr,"IniShare")
        $ifi     %premCapMitTech% == on    - p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,targNitr,"IniShareNoAECM")
                        ) * p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","CO2SEQ"))
        * since buffer strips are defined independently for mineral fertilizers and manure we need to divide by two
                  * sum((mcact,A) $ (p_technFact(RUNR,MCACT,"LEVL",A) $ ((not sameas(mcact,"grae")) and (not sameas(mcact,"grai")))),
                    v_actLevl(RUNR,mcact,A)) / 2

        *          (6) Effect from grazing management
                 + [(v_miti.l(RUNR,"grasMiti","rotGraz","co2seq") - p_ghgMiti(RUNR,"grasMiti","rotGraz","co2seq","IniShare"))
                    * p_ghgMiti(RUNR,"grasMiti","rotGraz","othImpact","CO2SEQ")
                    * sum((grsact,A) $ p_technFact(RUNR,grsact,"LEVL",A) , v_actLevl(RUNR,grsact,A))]

        *          (7) Effect from biochar
                 + [(v_miti.l(RUNR,"uaarMiti","bioChar","co2seq") - p_ghgMiti(RUNR,"uaarMiti","bioChar","CO2SEQ","IniShare"))
                    * p_ghgMiti(RUNR,"uaarMiti","bioChar","othImpact","CO2SEQ")
                    * sum((mcact,A) $ (p_technFact(RUNR,MCACT,"LEVL",A) $ ((not sameas(mcact,"grae")) and (not sameas(mcact,"grai")))),
                      v_actLevl(RUNR,mcact,A))]
        ;

    In CAPRI terms (5)-(7) take the last solve's shares (v_miti.l), so a soil carbon price does not reach those three
    shares within a solve; the caller passes them as numbers to keep CAPRI's form, or as columns with the setting
    beyond CAPRI (endotech.co2seq_shares_in_solve).

    Departures from CAPRI: none."""
    out = 0.0
    if winterCov is not None:
        oi, catc, uaa, s0 = winterCov
        out = out + oi * (catc - uaa * s0)
    if till is not None:
        items, area = till
        out = out + sum((s - s0) * oi for s, s0, oi in items) * area
    if legSh is not None:
        oi, ofar, s = legSh
        out = out - oi * ofar * s
    if biod is not None:
        items, area = biod
        out = out + sum((s - s0) * oi for s, s0, oi in items) * area
    if buff is not None:
        items, area = buff
        out = out + sum((s - s0) * oi for s, s0, oi in items) * area / 2.0
    if rotGraz is not None:
        s, s0, oi, area = rotGraz
        out = out + (s - s0) * oi * area
    if bioChar is not None:
        s, s0, oi, area = bioChar
        out = out + (s - s0) * oi * area
    return out
