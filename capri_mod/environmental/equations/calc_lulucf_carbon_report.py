r"""CAPRI's LULUCF totals and their report (envind/calc_lulucf_carbon.gms, the statements of its report call): the
emissions of the land transitions in Gg by information source (p_emis(rs, gas, "total" | "perUnit", IPCC | CRF,
lucpos, t)) and the data cube CAPRI reports from (p_dataInfoSource "CAPRI": IPCC's, forest management's biomass and the
burning from the UNFCCC CRF, the forest correction factors on the transitions from and to forest; GLUC at the gases'
global warming potentials; the GROF totals and the per-ha values DATA(rs, lucpos, gas, t)).

CAPRI's reported LULUCF items (dataOut) come from this call: reports/sol_simy.gms l. 1684-1720 includes
calc_lulucf_carbon.gms at t = the simulation year with p_calcLulucfForReport = 1 and the simulation's DATA (the land
types, the classes, the transitions), after loading the same inputs (lulucf_parameter_sup.gdx, l. 1687). Its per-ha
parameters are those of capri_mod/environmental/equations/calc_lulucf_carbon.py at the simulation's levels; this module
holds the statements that only the report call executes or uses (their GAMS quoted per function). The remaining
classes CRPCRP and GRSGRS get their soil carbon from the carbon balance later (reports/calc_cbalance.gms l. 773-776:
CO2SEQ), which is not here.

Not ported, as the data cube does not choose them: the CRF alternatives of CO2SOI (l. 549-556) and CO2HIS (l.
646-652); the liming item (l. 689-714: the model's GWPCO2LIM_, supply_model/gwp.py); PROD (l. 780-782, a check).

Keys: one region's values; data_luc {lucpos: level at t, 1000 ha}; totals in Gg (kt), per unit in kg per ha.
"""
from __future__ import annotations

from typing import Dict, Mapping

from capri_mod.units import M_C, M_CO2, M_N2O_N

C_TO_CO2 = M_CO2 / M_C          # CAPRI's 44/12

TO_RESLND = ("FORRES", "CRPRES", "GRSRES")
TO_ARTIF = ("FORART", "CRPART", "GRSART")
FROM_RESLND = ("RESFOR", "RESCRP", "RESGRS")
FROM_ARTIF = ("ARTFOR", "ARTCRP", "ARTGRS")
SOC_CLASSES = ("FORE", "CROP", "GRSLND")


def _g(d, k):
    return float(d.get(k, 0.0) or 0.0)


def p_emis_CO2BIO_total_IPCC(p_emis_CO2BIO_perUnit, data_luc, LUC_fromLU_toLU1, LUC):
    r"""p_emis(rs, CO2BIOfrom | CO2BIOto | CO2BIO, "total", "IPCC", luc, t): the biomass CO2 of a transition between
    two classes, the initial class's CO2 per ha released and the final class's taken up, x the transition's area (l.
    187-199). p_emis_CO2BIO_perUnit {luClass: t CO2 per ha} of the region. Returns {(item, luc): Gg}.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 184-199):

        * CO2 emissions in Gg
        * ... CO2 release (positive value) in old land use class (BEFORE transition)

        p_emis(rs,"CO2BIOfrom","total","IPCC",luc,t)
                 =SUM( luc_fromLU_toLU1(luc,luClass,luClass1) ,
                  data(rs,luc,"Levl",t) * p_emis(rs,"CO2BIO","perUnit","IPCC",luclass,t)
                                                 );
        * ... CO2 sequestration (negative value therefor *(-1)) in new land use class (AFTER transition)
        p_emis(rs,"CO2BIOto","total","IPCC",luc,t)
                 =SUM( luc_fromLU_toLU1(luc,luClass,luClass1) ,
                  (-1)*   data(rs,luc,"Levl",t) * p_emis(rs,"CO2BIO","perUnit","IPCC",luclass1,t)
                         );

        p_emis(rs,"CO2BIO","total","IPCC",luc,t)
                 =p_emis(rs,"CO2BIOfrom","total","IPCC",luc,t)
                 +p_emis(rs,"CO2BIOto","total","IPCC",luc,t)

    Departures from CAPRI: none."""
    out = {}
    luc = set(LUC)
    for lp, c0, c1 in LUC_fromLU_toLU1:
        if lp not in luc:
            continue
        a = _g(data_luc, lp)
        fr, to = a * _g(p_emis_CO2BIO_perUnit, c0), -a * _g(p_emis_CO2BIO_perUnit, c1)
        out[("CO2BIOfrom", lp)], out[("CO2BIOto", lp)], out[("CO2BIO", lp)] = fr, to, fr + to
    return out


def p_emis_CO2BIO_total_CRF(p_dataCrf, data_luc, rs_ms, LUC, noLUC, t):
    r"""p_emis(rs, CO2BIOfrom | CO2BIOto | CO2BIO, "total", "CRF", lucpos, t): the biomass CO2 from the member state's
    UNFCCC CRF factors x 44/12 x the area: a change's loss (from) and its gain and dead organic matter (to), a remaining
    class's net of the three (to) (l. 233-252). rs_ms: the region's member states (r_ragg). Returns {(item, lucpos):
    Gg}.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 232-253):

        * emissions of LUC
        p_emis(rs,"CO2BIOfrom","total","CRF",luc,t)
                 =SUM(r_ragg(rs,MSact), data(rs,luc,"Levl",t)
                 * p_dataCrf(MSact,luc,"ef_bioLoss",t)
                 * 44/12);


        * emissions of LUC
        p_emis(rs,"CO2BIOto","total","CRF",luc,t)
                 = SUM(r_ragg(rs,MSact),  data(rs,luc,"Levl",t)
                 * (p_dataCrf(MSact,luc,"ef_bioGain",t)+p_dataCrf(MSact,luc,"ef_domNet",t))
                 * 44/12);

        * emissions of remaining classes
        p_emis(rs,"CO2BIOto","total","CRF",noluc,t)
                 = SUM(r_ragg(rs,MSact),  data(rs,noluc,"Levl",t)
                 * (p_dataCrf(MSact,noluc,"ef_bioGain",t)+p_dataCrf(MSact,noluc,"ef_bioLoss",t)+p_dataCrf(MSact,noluc,"ef_domNet",t))
                 * 44/12);

        p_emis(rs,"CO2BIO","total","CRF",lucpos,t)
                 = p_emis(rs,"CO2BIOfrom","total","CRF",lucpos,t)
                 + p_emis(rs,"CO2BIOto","total","CRF",lucpos,t);

    Departures from CAPRI: none."""
    f = lambda lp, it: sum(_g(p_dataCrf, (ms, lp, it, t)) for ms in rs_ms)
    out = {}
    for lp in LUC:
        out[("CO2BIOfrom", lp)] = _g(data_luc, lp) * f(lp, "ef_bioLoss") * C_TO_CO2
        out[("CO2BIOto", lp)] = _g(data_luc, lp) * (f(lp, "ef_bioGain") + f(lp, "ef_domNet")) * C_TO_CO2
    for lp in noLUC:
        out[("CO2BIOto", lp)] = _g(data_luc, lp) * (f(lp, "ef_bioGain") + f(lp, "ef_bioLoss") + f(lp, "ef_domNet")) \
            * C_TO_CO2
    for lp in tuple(LUC) + tuple(noLUC):
        out[("CO2BIO", lp)] = out.get(("CO2BIOfrom", lp), 0.0) + out.get(("CO2BIOto", lp), 0.0)
    return out


def p_emis_CO2SOI_total_IPCC(p_soilCarbon, p_SOCfactor, data_luc, LUC_fromLU_toLU1, mainluc, CLIMZONE):
    r"""p_emis(rs, "CO2SOI", "total", "IPCC", lucpos, t): the soil organic carbon CO2 of a transition (IPCC 2006 vol.
    4 eq. 2.25): from forest, cropland or grassland its SOC x (its factor x 1 among them, x 1 to residual land, x 0.1 to
    artificial land, less the final class's factor among them) over its climate zones' area shares; from residual or
    artificial land to one of the three the final class's SOC x its factor (x 1, x 0.1) taken up; x the area (l.
    461-526). p_soilCarbon {(climzone, cols, item)}, p_SOCfactor {(luClass, climzone)} of the region at t. Returns
    {lucpos: Gg}.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 461-526):

         p_emis(rs,"CO2SOI","total","IPCC",lucpos,t) =
        *
                            SUM( luc_fromLU_toLU1(lucpos,luClass,luClass1)  ,     data(rs,lucpos,"levl",t) *

                           ( sum (climzone $ sum(climzone1,p_soilCarbon(rs,climzone1,luClass,"area",t)) ,
        * --- soil carbon stock in the previous land use class
                            p_soilCarbon(rs,climzone,luClass,"soc",t)   *

                             (
        * -------------- factor in previous land use...
                              (
                              p_SOCfactor(rs,luclass,climzone,t) $(sameas(luclass,"crop")or sameas(luclass,"grslnd") or sameas(luclass,"fore"))


        * --------------- special loss/gain factor (to reslnd is 100% release from previous land use class, to artif is 10% release form previous land use class)
                                * (1 $ mainluc(lucpos)
                                +  1 $ (sameas(lucpos,"FORRES") or sameas(lucpos,"CRPRES") or sameas(lucpos,"GRSRES"))
                                + .1 $ (sameas(lucpos,"FORART") or sameas(lucpos,"CRPART") or sameas(lucpos,"GRSART"))
                                   )
                              )


        * --- minus factor after land use change
                          - (
                             p_SOCfactor(rs,luclass1,climzone,t)$(sameas(luclass1,"crop")or sameas(luclass1,"grslnd") or sameas(luclass1,"fore"))

        * ---------------- special loss/gain factor for the main land use classes
                                *  (1 $ mainluc(lucpos)
                                    )

                            )
                           )
        * -----------------weighted with climate shares

                          * (p_soilCarbon(rs,climzone,luClass,"area",t)
                                                              /sum(climzone1,p_soilCarbon(rs,climzone1,luClass,"area",t)))
                                )  $(sameas(luclass,"fore") or sameas(luclass,"crop") or sameas(luclass,"grslnd"))

                          +

                                (

        * --- land use change from resland and artif: sequestration (therefore *(-1)) based on new land use class

                           sum(climzone $ sum(climzone1,p_soilCarbon(rs,climzone1,luClass1,"area",t)) ,
                           p_soilCarbon(rs,climzone,luClass1,"soc",t)   *


                     (-1)* (
                             p_SOCfactor(rs,luclass1,climzone,t)$(sameas(luclass1,"crop")or sameas(luclass1,"grslnd") or sameas(luclass1,"fore"))

        * --------------- special loss/gain factor(from reslnd is 100% sequestration from new land use class, from artif is 10% sequestration form new land use class)

                                 *(  1 $ (sameas(lucpos,"RESFOR") or sameas(lucpos,"RESCRP") or sameas(lucpos,"RESGRS"))
                                 +  .1 $ (sameas(lucpos,"ARTFOR") or sameas(lucpos,"ARTCRP") or sameas(lucpos,"ARTGRS"))
                                   )
                             )

        * -----------------weighted with climate shares

                         * (p_soilCarbon(rs,climzone,luClass1,"area",t)
                                                              /sum(climzone1,p_soilCarbon(rs,climzone1,luClass1,"area",t)))
                               ))  $ (sameas(lucpos,"RESFOR") or sameas(lucpos,"RESCRP") or sameas(lucpos,"RESGRS")or
                                      sameas(lucpos,"ARTFOR") or sameas(lucpos,"ARTCRP") or sameas(lucpos,"ARTGRS"))

                          )  );

    Departures from CAPRI: none."""
    area = lambda c: sum(_g(p_soilCarbon, (cz, c, "area")) for cz in CLIMZONE)
    out = {}
    for lp, c0, c1 in LUC_fromLU_toLU1:
        a = _g(data_luc, lp)
        v = 0.0
        if c0 in SOC_CLASSES and area(c0):
            spec = (1.0 if lp in mainluc else 0.0) + (1.0 if lp in TO_RESLND else 0.0) + (0.1 if lp in TO_ARTIF else 0.0)
            for cz in CLIMZONE:
                f1 = _g(p_SOCfactor, (c1, cz)) * (1.0 if lp in mainluc else 0.0) if c1 in SOC_CLASSES else 0.0
                v += _g(p_soilCarbon, (cz, c0, "SOC")) * (_g(p_SOCfactor, (c0, cz)) * spec - f1) \
                    * _g(p_soilCarbon, (cz, c0, "area")) / area(c0)
        if (lp in FROM_RESLND or lp in FROM_ARTIF) and area(c1):
            spec = (1.0 if lp in FROM_RESLND else 0.0) + (0.1 if lp in FROM_ARTIF else 0.0)
            for cz in CLIMZONE:
                f1 = _g(p_SOCfactor, (c1, cz)) if c1 in SOC_CLASSES else 0.0
                v += _g(p_soilCarbon, (cz, c1, "SOC")) * (-1.0) * (f1 * spec) \
                    * _g(p_soilCarbon, (cz, c1, "area")) / area(c1)
        out[lp] = a * v
    return out


def p_emis_N2OSOI_total_IPCC(CO2SOI, p_CN):
    r"""p_emis(rs, "N2OSOI", "total", "IPCC", lucpos, t): the N2O of the soil carbon lost, CO2SOI / the C:N ratio x
    12/28 x 1% (l. 541-542), where the region has a C:N ratio. CO2SOI {lucpos: Gg}. Returns {lucpos: Gg}.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 540-542):

        * N2O emissions in Gg
        p_emis(rs,"N2OSOI","total","IPCC",lucpos,t) $ p_CN(rs)
          = p_emis(rs,"CO2SOI","total","IPCC",lucpos,t) / p_CN(rs) * 12/28 * 0.01;

    Departures from CAPRI: none."""
    if not p_CN:
        return {}
    return {lp: v / p_CN * M_C / M_N2O_N * 0.01 for lp, v in CO2SOI.items()}      # CAPRI's 12/28


def p_emis_burning_total_CRF(p_BioHisBur, data_luc, ghgburn):
    r"""p_emis(rs, ghgburn, "total", "CRF", lucpos, t): the burning's CO2, CH4 and N2O, the transition's area x its
    gas per ha (l. 578-580). p_BioHisBur {(item, cols): t per ha} of the region. Returns {(gas, lucpos): Gg}.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 576-580):

        *---------CO2BUR, CH4BUR, N2OBUR, total GHG emissions  in Gg=1000t

        p_emis(rs,ghgburn,"total","CRF", lucpos,t)=
                      data(rs,lucpos,"levl",t)
                    * p_BioHisBur(rs,ghgburn,lucpos);

    Departures from CAPRI: none."""
    return {(g, lp): _g(data_luc, lp) * v for (g, lp), v in p_BioHisBur.items() if g in ghgburn}


def p_emis_histosol_total_IPCC(p_BioHisBur, p_landshare_grassland, data_luc, LUC_fromLU_toLU1, idle):
    r"""p_emis(rs, CO2HIS | CH4HIS, "total", "IPCC", lucpos, t): the drained organic soils' CO2 and CH4 of the final
    class per ha (grassland's x GRAS's share of it) x the transition's area (l. 620-630), less the idled histosols'
    share (l. 664-677; %ghgAbatement% on). idle {CROP | GRSLND: v_Miti.l(iHisCr | IHISGR, fallow, N2OHIS) x (1 -
    QEmitt), where the option has a MaxShare}. Returns {(gas, lucpos): Gg}.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 618-630 and l. 664-679):

        *---------CO2HIS total GHG emissions from drained organic soil in Gg=1000t

        p_emis(rs,"CO2HIS","total","IPCC",lucpos,t)
              = sum(luc_fromLU_toLU1(lucpos,luClass,luClass1),p_BioHisBur(rs,"CO2HIS",luClass1) * data(rs,lucpos,"levl",t)
                                                       * (1+(p_landshare(rs,"grassland","anyClimzone",t)-1) $ sameas("grslnd",luClass1))
              );

        *---------CH4HIS total GHG emissions from drained organic soil in Gg=1000t

        p_emis(rs,"CH4HIS","total","IPCC",lucpos,t)
              = sum(luc_fromLU_toLU1(lucpos,luClass,luClass1),p_BioHisBur(rs,"CH4HIS",luClass1) * data(rs,lucpos,"levl",t)
                                                       * (1+(p_landshare(rs,"grassland","anyClimzone",t)-1) $ sameas("grslnd",luClass1))
              );
        ...
        $iftheni.mit1 %ghgAbatement%==on
        p_emis(rs,"CO2HIS","total",infoSrc,lucpos,t)
              = p_emis(rs,"CO2HIS","total",infoSrc,lucpos,t)
              * (1 - v_Miti.l(rs,"iHisCr","fallow","N2OHIS")*(1-p_ghgMiti(RS,"iHisCr","fallow","N2OHIS","QEmitt"))
                     $ (p_ghgMiti(rs,"iHisCr","fallow","N2OHIS","MaxShare") $ luc_to_luClass(lucpos,"CROP"))
                   - v_Miti.l(rs,"IHISGR","fallow","N2OHIS")*(1-p_ghgMiti(RS,"iHisGr","fallow","N2OHIS","QEmitt"))
                     $ (p_ghgMiti(rs,"IHISGR","fallow","N2OHIS","MaxShare")  $ luc_to_luClass(lucpos,"GRSLND")) );

        p_emis(rs,"CH4HIS","total",infoSrc,lucpos,t)
              = p_emis(rs,"CH4HIS","total",infoSrc,lucpos,t)
              * (1 - v_Miti.l(rs,"iHisCr","fallow","N2OHIS")*(1-p_ghgMiti(RS,"iHisCr","fallow","N2OHIS","QEmitt"))
                     $ (p_ghgMiti(rs,"iHisCr","fallow","N2OHIS","MaxShare") $ luc_to_luClass(lucpos,"CROP"))
                   - v_Miti.l(rs,"IHISGR","fallow","N2OHIS")*(1-p_ghgMiti(RS,"iHisGr","fallow","N2OHIS","QEmitt"))
                     $ (p_ghgMiti(rs,"IHISGR","fallow","N2OHIS","MaxShare")  $ luc_to_luClass(lucpos,"GRSLND")) );

        $endif.mit1

    The idling's factor applies to every information source in CAPRI; only IPCC's is ported (the data cube's choice).
    Departures from CAPRI: none."""
    out = {}
    for lp, c0, c1 in LUC_fromLU_toLU1:
        g = p_landshare_grassland if c1 == "GRSLND" else 1.0
        red = 1.0 - _g(idle, c1)
        for item in ("CO2HIS", "CH4HIS"):
            out[(item, lp)] = _g(p_BioHisBur, (item, c1)) * _g(data_luc, lp) * g * red
    return out


def p_emis_perUnit(total, data_luc):
    r"""p_emis(rs, gas, "perUnit", infoSrc, lucpos, t): a total over the transition's area, kg per ha (l. 721-723).
    total {(gas, lucpos): Gg}. Returns {(gas, lucpos): kg per ha} where the transition has an area.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 721-723):

        p_emis(rs,ghgsOrAggs,"perUnit",infoSrc,lucpos,t) $ data(rs,lucpos,"levl",t)
          = p_emis(rs,ghgsOrAggs,"total",infoSrc,lucpos,t)
          / data(rs,lucpos,"levl",t)*1000;

    Departures from CAPRI: none."""
    return {(g, lp): v / data_luc[lp] * 1000 for (g, lp), v in total.items() if _g(data_luc, lp)}


def p_dataInfoSource_CAPRI(ipcc, crf, corf_from, corf_to, LUC, luc_from_fore, luc_to_fore, ghgburn):
    r"""p_dataInfoSource(rs, lucpos, gas, tot_unit, "CAPRI", t): the source CAPRI reports, IPCC's except forest
    management's biomass CO2 (CRF) and the burning (CRF), the transitions from forest's released biomass CO2 x the
    member state's correction factor corf and those to forest's taken up likewise (l. 740-764). ipcc, crf {(gas,
    lucpos): value} of one tot_unit; corf_from, corf_to: p_BioHisBur(rs, CO2BIOfrom | CO2BIOto, "corf"), 0 if none.
    Returns {(gas, lucpos): value}.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 740-764):

        p_dataInfoSource(rs,LUCpos,ghgsOrAggs,tot_unit,"CAPRI",t)     = p_emis(rs,ghgsOrAggs,tot_unit,"IPCC",lucpos,t);

        p_dataInfoSource(rs,"FORFOR","CO2BIO",tot_unit,"CAPRI",t)     = p_emis(rs,"CO2BIO",tot_unit,"CRF","FORFOR",t) ;
        p_dataInfoSource(rs,"FORFOR","CO2BIOto",tot_unit,"CAPRI",t)   = p_emis(rs,"CO2BIOto",tot_unit,"CRF","FORFOR",t) ;
        p_dataInfoSource(rs,"FORFOR","CO2BIOfrom",tot_unit,"CAPRI",t) = p_emis(rs,"CO2BIOfrom",tot_unit,"CRF","FORFOR",t) ;
        * consider that CO2 emissions of burning activities are integrated in CO2BIO in UNFCCC CRF for some countries e.g. DE
        * for CAPRI, missing CO2 emission coefficients of burning in countries with burnshares are filled up by averages in prep_burning.gms
        * a double counting is avoided as CO2BIO is not taken over from UNFCCC CRF
        p_dataInfoSource(rs,LUCpos,ghgburn,tot_unit,"CAPRI",t)        = p_dataInfoSource(rs,LUCpos,ghgburn,tot_unit,"CRF",t);

        *----In capreg and capmod, use scaling factors from crfLst to broadly allign CAPRI with UNFCCC where forest is involved:

        $iftheni.task2 not "%task%"=="Prepare national database"
        * correction of FORE if correction factor "corf" is available

        p_dataInfoSource(rs,LUC,"CO2BIOfrom",tot_unit,"CAPRI",t) $ luc_from_luClass(luc,"fore")
          = p_dataInfoSource(rs,LUC,"CO2BIOfrom",tot_unit,"CAPRI",t)
            * ( p_BioHisBur(rs,"CO2BIOfrom","corf") + 1 $ (not p_BioHisBur(rs,"CO2BIOfrom","corf"))) ;
        p_dataInfoSource(rs,LUC,"CO2BIOto",tot_unit,"CAPRI",t)   $ luc_to_luClass(luc,"fore")
          = p_dataInfoSource(rs,LUC,"CO2BIOto",tot_unit,"CAPRI",t)
            * (p_BioHisBur(rs,"CO2BIOto","corf") + 1 $ (not p_BioHisBur(rs,"CO2BIOto","corf")))  ;

        p_dataInfoSource(rs,LUC,"CO2BIO",tot_unit,"CAPRI",t) $ (luc_from_luClass(luc,"fore") or luc_to_luClass(luc,"fore"))
          = p_dataInfoSource(rs,LUC,"CO2BIOfrom",tot_unit,"CAPRI",t)
          + p_dataInfoSource(rs,LUC,"CO2BIOto",tot_unit,"CAPRI",t) ;

    Departures from CAPRI: none."""
    out = dict(ipcc)
    for it in ("CO2BIO", "CO2BIOto", "CO2BIOfrom"):
        if (it, "FORFOR") in crf:
            out[(it, "FORFOR")] = crf[(it, "FORFOR")]
        else:
            out.pop((it, "FORFOR"), None)
    for k in [k for k in out if k[0] in ghgburn]:
        del out[k]
    out.update({k: v for k, v in crf.items() if k[0] in ghgburn})
    for lp in LUC:
        if lp in luc_from_fore:
            out[("CO2BIOfrom", lp)] = _g(out, ("CO2BIOfrom", lp)) * (corf_from if corf_from else 1.0)
        if lp in luc_to_fore:
            out[("CO2BIOto", lp)] = _g(out, ("CO2BIOto", lp)) * (corf_to if corf_to else 1.0)
        if lp in luc_from_fore or lp in luc_to_fore:
            out[("CO2BIO", lp)] = _g(out, ("CO2BIOfrom", lp)) + _g(out, ("CO2BIOto", lp))
    return out


def p_dataInfoSource_carbAgg(cube, carbAgg_TO_GHGS, p_globWarmPot, positions):
    r"""p_dataInfoSource(rs, LULUCpos, carbAgg, tot_unit, infoSrc, t): the carbon aggregates GLUC (the LULUCF gases)
    and GCO2 (their CO2) at the gases' global warming potentials (l. 770-772). Returns the cube with them.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 770-772):

        p_dataInfoSource(rs,LULUCpos,carbAgg,tot_unit,infoSrc,t)
        = SUM(carbAgg_TO_GHGS(carbAgg,ghgsLulucf), p_globWarmPot(ghgsLulucf)
         * p_dataInfoSource(rs,LULUCpos,ghgsLulucf,tot_unit,infoSrc,t) );

    Departures from CAPRI: none."""
    out = dict(cube)
    aggs = {}
    for a, g in carbAgg_TO_GHGS:
        aggs.setdefault(a, []).append(g)
    for a, gases in aggs.items():
        for lp in positions:
            out[(a, lp)] = sum(p_globWarmPot.get(g, 0.0) * _g(cube, (g, lp)) for g in gases)
    return out


def p_dataInfoSource_GROF(cube_total, LUCpos, ghgsLulucfext):
    r"""p_dataInfoSource(rs, "GROF", ghgsLulucfext, "total", infoSrc, t): the region's totals, the sums over the
    transitions (l. 776-777), Gg. Returns {gas: Gg}.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 776-777):

        p_dataInfoSource(rs,"GROF",ghgsLulucfext,"total",infoSrc,t)
        = SUM(LucPos, p_dataInfoSource(rs,LUCpos,ghgsLulucfext,"total",infoSrc,t));

    Departures from CAPRI: none."""
    return {g: sum(_g(cube_total, (g, lp)) for lp in LUCpos) for g in ghgsLulucfext}
