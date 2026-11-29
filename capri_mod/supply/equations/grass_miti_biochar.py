r"""CAPRI's rotational grazing (envind/grassMiti.gms, %ghgTechGraz%) and biochar (envind/biochar.gms, %ghgTechBioChar%):
the options' maximum and initial shares, effects, cost and calibration per regional unit (ghgTechCali off).
tools/build/build_grazing_biochar_options.py calls the functions.

The calibration statements of both files are CAPRI's general recipe for an option's cost curve, the same text as
envind/bufferStrips.gms's but read on the option's own cost, revenue and initial share; they are computed with
capri_mod/supply/equations/buffer_strips.py's functions (MaxIncrease_buff, relSubs_buff, Subs_buff, pmpParsqr_buff,
pmpParlin_buff) through the wrappers below, each quoting its own file.
"""
from __future__ import annotations

from typing import Dict, Mapping

from capri_mod.units import M_C, M_CO2
from capri_mod.supply.equations import buffer_strips as _B

#: the cap on the manure N per ha of grassland, kg (grassMiti.gms l. 25-29: "more than two 2 lsu per ha are not
#: feasible for grazing")
MAN_RUM_CAP_KG_HA = 170.0
#: CAPRI's place-holder costs per ha, EUR ("cost should come from a specific study. For the moment we set a place
#: holder", grassMiti.gms l. 57, biochar.gms l. 60)
COST_PAR_LIN_ROTGRAZ = 100.0
COST_PAR_LIN_BIOCHAR = 100.0


def p_manRumTot(LEVL: Mapping[str, float], MANN: Mapping[str, float], area: float) -> float:
    r"""p_manRumTot(ru): the ruminants' manure N per ha of grassland and other arable fodder, capped at 170 kg. LEVL,
    MANN {MRUMI: value} (DATA at Y); area: the grassland activities' (GRSACT) and OFAR's levels.

    CAPRI's GAMS (envind/grassMiti.gms l. 35-36):

        p_manRumTot(ru) $ (sum(grsact,data(ru,grsact,"levl","y")) + data(ru,"ofar","levl","y"))
            =  min(170, sum(mrumi,data(ru,mrumi,"levl","y") * data(ru,mrumi,"mann","y")) / (sum(grsact,data(ru,grsact,"levl","y")) + data(ru,"ofar","levl","y")));

    Departures from CAPRI: none."""
    if not area:
        return 0.0
    return min(MAN_RUM_CAP_KG_HA, sum(float(LEVL.get(a, 0.0) or 0.0) * float(MANN.get(a, 0.0) or 0.0)
                                      for a in LEVL) / float(area))


def p_manRumGraz(LEVL: Mapping[str, float], MANN: Mapping[str, float], TypeShareGraz: Mapping[str, float],
                 area: float) -> float:
    r"""p_manRumGraz(ru): the grazing ruminants' manure N per ha of grassland and other arable fodder, capped at 170 kg;
    TypeShareGraz {MRUMI: p_Nemidat(ms, MRUMI, N, TypeShare, GRAZ)} of the member state.

    CAPRI's GAMS (envind/grassMiti.gms l. 37-39):

        p_manRumGraz(ru) $ (sum(grsact,data(ru,grsact,"levl","y")) + data(ru,"ofar","levl","y"))
            =  min(170, sum((mrumi,ms) $ map_rr(ms,ru),p_Nemidat(ms,mrumi,"N","TypeShare","GRAZ") * data(ru,mrumi,"levl","y") * data(ru,mrumi,"mann","y"))
            / (sum(grsact,data(ru,grsact,"levl","y")) + data(ru,"ofar","levl","y")));

    Departures from CAPRI: none."""
    if not area:
        return 0.0
    return min(MAN_RUM_CAP_KG_HA, sum(float(TypeShareGraz.get(a, 0.0) or 0.0) * float(LEVL.get(a, 0.0) or 0.0)
                                      * float(MANN.get(a, 0.0) or 0.0) for a in LEVL) / float(area))


def shares_rotGraz(manRumTot: float, manRumGraz: float) -> Dict[str, float]:
    r"""rotGraz's MaxShare (the grazing manure's share), its initial share (a third of it, CAPRI's provisional
    assumption) and noc's.

    CAPRI's GAMS (envind/grassMiti.gms l. 41-50):

        p_ghgMiti(ru,"grasMiti","rotGraz","co2seq","MaxShare") $ p_manRumTot(ru)
            = p_manRumGraz(ru) / p_manRumTot(ru);

        * the speccification of the initial share of rotational grazing is difficult to assess withou data
        * provisionally, we assume that 1/3 of grazing is done by rotatinal grazing
        p_ghgMiti(ru,"grasMiti","rotGraz","co2seq","iniShare") = p_ghgMiti(ru,"grasMiti","rotGraz","co2seq","MaxShare") / 3;

        p_ghgMiti(ru,"grasMiti","noc","co2seq","MaxShare") = p_ghgMiti(ru,"grasMiti","rotGraz","co2seq","MaxShare");

        p_ghgMiti(ru,"grasMiti","noc","co2seq","iniShare") = 1 - p_ghgMiti(ru,"grasMiti","rotGraz","co2seq","iniShare");

    Departures from CAPRI: none."""
    mx = manRumGraz / manRumTot if manRumTot else 0.0
    m0 = mx / 3.0
    return {"MaxShare": mx, "iniShare": m0, "noc_MaxShare": mx, "noc_iniShare": 1.0 - m0}


def othImpact_co2seq_rotGraz(socGras: float, years: float) -> float:
    r"""rotGraz's soil carbon gained per ha of grassland, unit share and year, t CO2 (negative): +28% of the grassland's
    soil carbon (Byrnes et al. 2018) over at least 20 years.

    CAPRI's GAMS (envind/grassMiti.gms l. 54):

        p_ghgMiti(ru,"grasMiti","rotGraz","othImpact","co2seq") = (-1) * p_socGrassManag(ru,"gras") * 0.28 / max(20,(CALYEA("20%SIM%")-CALYEA("BAS"))) * 44/12;

    Departures from CAPRI: none."""
    return (-1.0) * float(socGras) * 0.28 / max(20.0, float(years)) * M_CO2 / M_C


def MaxIncrease_rotGraz(MaxShare: float, IniShare: float) -> float:
    r"""rotGraz's MaxIncrease.

    CAPRI's GAMS (envind/grassMiti.gms l. 86-89):

        p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","MaxIncrease")
          $ p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","MaxShare")
          = max(1.E-4, (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","MaxShare")-p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","IniShare"))
                     /  p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","MaxShare"));

    Departures from CAPRI: none."""
    return _B.MaxIncrease_buff(MaxShare, IniShare)


def relSubs_rotGraz(costParLin: float, revenue: float, IniShare: float, MaxIncrease: float, sensFac: float = 1.0):
    r"""(relSubs0, relSubs1, case) of rotGraz: CAPRI's four cases on its own cost, revenue and initial share.

    CAPRI's GAMS (envind/grassMiti.gms l. 99-178):

          p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","relSubs1")
                  $ (  (    (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","costParLin") gt 0)
                        and (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","revenue") eq 0)   )
                     $ (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","IniShare") gt 0)
                     $ mitiTech_map(rs,"grasMiti","rotGraz","co2seq") )
                   = 0.8
         * %sensFac%
                   * p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","MaxIncrease")
                   ;


        *     -- case 2: unit cost is negative or we have revenues and observed share is positive, but < MaxShare
        *                => assume that this technology has some unobserved costs (as IniShare < MaxShare),
        *                   but for IniShare = MaxShare a small (20%) additional subsidy would be needed
        *                   (-0.2 as it will be multiplied with negative costParLin):
        *
          p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","relSubs1")
                  $ (  (    (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","costParLin") lt 0)
                         or (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","revenue") gt 0)     )
                     $ (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","IniShare") gt 0)
                     $ mitiTech_map(rs,"grasMiti","rotGraz","co2seq") )
                   = (-0.2 $ (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","costParLin") lt 0)
                      +0.2 $ ((p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","revenue")
                              *p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","costParLin")) gt 0) )
                   * %sensFac%
                   * p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","MaxIncrease")
                   ;

        *
        *     -- case 3: unit cost is positive and observed share is zero
        *                => apparently this GainsTech is less atractive than case 1 (as IniShare = 0)
        *                   hence for IniShare = MaxShare a higher (150%) subsidy would be needed to convince also late followers:
        *
          p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","relSubs1")
                  $ (  ((p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","costParLin")) gt 0)
                     $ (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","IniShare") eq 0)
                    $ mitiTech_map(rs,"grasMiti","rotGraz","co2seq") )        = 1.2 * %sensFac%
        *            For additional sensitivity analysis regarding relative subsidy for max implementation of PRECFARM
        *                                                                                   + 1.5*(10-%sensFac%) $ sameas(gainsTech,"PRECFARM")
                    ;

        *                Furthermore in addition some subsidy (50%) is needed to get a few early adopters to consider adoption,
        *                such that the nonnegativity constraint is not binding and the FOC is just zero at a zero share
        *
          p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","relSubs0")
                  $ (  ((p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","costParLin")) gt 0)
                     $ (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","IniShare") eq 0)
                     $ mitiTech_map(rs,"grasMiti","rotGraz","co2seq") )        = 0.2 * %sensFac%;


        *     -- case 4: unit cost is negative or we have revenues, but observed share is nonetheless zero
        *                apparently unobserved costs are higher than observed benefits (negative costParLin or revenues).
        *                => apparently this gainsTech is less attractive than case 2 (as IniShare = 0)
        *                   hence for IniShare = MaxShare a higher (50%) subsidy would be needed to convince also late followers:
        *
          p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","relSubs1")
                  $ (  (    (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","costParLin") lt 0)
                         or (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","revenue") gt 0)     )
                     $ (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","IniShare") eq 0)
                     $ mitiTech_map(rs,"grasMiti","rotGraz","co2seq") )
                   = (-0.5 $ (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","costParLin") lt 0)
                      +0.5 $ ((p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","revenue")
                              *p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","costParLin")) gt 0) )
                   * %sensFac%
                              ;

        *                Furthermore in addition some subsidy (10%) is needed to get a few early adopters to consider adoption,
        *                such that the nonnegativity constraint is not binding and the FOC is just zero at a zero share
        *                Given that there are observed benefits, assume a low (10%) relative subsidy

          p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","relSubs0")
                  $ (  (    (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","costParLin") lt 0)
                         or (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","revenue") gt 0)     )
                     $ (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","IniShare") eq 0)
                     $ mitiTech_map(rs,"grasMiti","rotGraz","co2seq") )
                   = (-0.1 $ (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","costParLin") lt 0)
                      +0.1 $ ((p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","revenue")
                              *p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","costParLin")) gt 0) )
                   * %sensFac%
                              ;

    Departures from CAPRI: none."""
    return _B.relSubs_buff(costParLin, revenue, IniShare, MaxIncrease, sensFac)


def Subs_rotGraz(relSubs: float, costParLin: float) -> float:
    r"""Subs0 or Subs1 of rotGraz.

    CAPRI's GAMS (envind/grassMiti.gms l. 186-190):

          p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","Subs0")
          = p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","relSubs0")* p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","costParLin");

          p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","Subs1")
          = p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","relSubs1") * p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","costParLin");

    Departures from CAPRI: none."""
    return _B.Subs_buff(relSubs, costParLin)


def pmpParsqr_rotGraz(Subs0: float, Subs1: float, MaxShare: float, IniShare: float) -> float:
    r"""gamma = pmpParsqr of rotGraz.

    CAPRI's GAMS (envind/grassMiti.gms l. 212-218):

          p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","pmpParsqr")
                  $ (mitiTech_map(rs,"grasMiti","rotGraz","co2seq") and (NOT p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","costParsqr"))
                  and (NOT p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","pmpParsqr"))
                  and (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","MaxShare")-p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","IniShare")))
            = (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","Subs1") - p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","Subs0"))
            / (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","MaxShare")-p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","IniShare"))
          ;

    Departures from CAPRI: none."""
    return _B.pmpParsqr_buff(Subs0, Subs1, MaxShare, IniShare)


def pmpParlin_rotGraz(Subs0: float, costParLin: float, pmpParSqr: float, IniShare: float) -> float:
    r"""beta = pmpParlin of rotGraz (no costsaving0: grassMiti.gms reads no calibration run).

    CAPRI's GAMS (envind/grassMiti.gms l. 223-229):

          p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","pmpParlin")
                  $ (mitiTech_map(rs,"grasMiti","rotGraz","co2seq") and (NOT p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","pmpParlin")))
            = p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","Subs0")
             - p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","costParLin")
             - p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","pmpParSqr")
             * p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","iniShare")
          ;

    Departures from CAPRI: none."""
    return _B.pmpParlin_buff(Subs0, costParLin, pmpParSqr, IniShare)


def shares_biochar() -> Dict[str, float]:
    r"""biochar's MaxShare 1 and initial share 0, noc's 1 and 1.

    CAPRI's GAMS (envind/biochar.gms l. 21-25):

        p_ghgMiti(ru,"uaarMiti","bioChar","co2seq","MaxShare") = 1;
        p_ghgMiti(ru,"uaarMiti","bioChar","co2seq","iniShare") = 0;

        p_ghgMiti(ru,"uaarMiti","noc","co2seq","MaxShare") = 1;
        p_ghgMiti(ru,"uaarMiti","noc","co2seq","iniShare") = 1;

    Departures from CAPRI: none."""
    return {"MaxShare": 1.0, "iniShare": 0.0, "noc_MaxShare": 1.0, "noc_iniShare": 1.0}


def othImpact_biochar(ARAB: float, UAAR: float) -> Dict[str, float]:
    r"""biochar's effects per unit share: -19% of the soil N2O (n2osyn, n2ocro, n2oapp), +19% of the NH3 (nh3syn,
    nh3app), -13% of the leaching (no3lea), each times the arable share of the UAA (DATA(ru, ARAB, LEVL, Y), set by
    policy/define_greening_limits.gms l. 105 with the ecological set-aside). Of these CAPRI's supply model reads only
    no3lea (LEACHN_, supply_model.gms l. 3424).

    CAPRI's GAMS (envind/biochar.gms l. 32-47):

        p_ghgMiti(ru,"uaarMiti","bioChar","othImpact","n2osyn") $ data(ru,"uaar","levl","y") = 0.19 * data(ru,"arab","levl","y") / data(ru,"uaar","levl","y");
        p_ghgMiti(ru,"uaarMiti","bioChar","othImpact","n2ocro") $ data(ru,"uaar","levl","y") = 0.19 * data(ru,"arab","levl","y") / data(ru,"uaar","levl","y");
        p_ghgMiti(ru,"uaarMiti","bioChar","othImpact","n2oapp") $ data(ru,"uaar","levl","y") = 0.19 * data(ru,"arab","levl","y") / data(ru,"uaar","levl","y");
        *p_ghgMiti(ru,"uaarMiti","bioChar","othImpact","n2ogra") = 0.19;

        * apparently there is an increase in ammonia emissions of 19%
        * to be clarified whether this must be corrected by positive yiel impact (effect on emissions would even be higher)
        p_ghgMiti(ru,"uaarMiti","bioChar","othImpact","nh3syn") $ data(ru,"uaar","levl","y") = -0.19 * data(ru,"arab","levl","y") / data(ru,"uaar","levl","y");
        p_ghgMiti(ru,"uaarMiti","bioChar","othImpact","nh3app") $ data(ru,"uaar","levl","y") = -0.19 * data(ru,"arab","levl","y") / data(ru,"uaar","levl","y");
        *p_ghgMiti(ru,"uaarMiti","bioChar","othImpact","nh3gra") = -0.11;

        * leaching was reduced by 13% overall; there is also a specific factor for cropland (-36%), but the stratification of the literature review seems
        * to be quite uncertain (very large confidence interval). Moreover, according to the literature review the effect disaapears with higher fertilizer
        * application reates (apparently leaching even increases with application rates > 300 kg per ha). depends also a lot on soil type...
        * to be clarified whether this must be corrected by positive yiel impact (effect on emissions would even be higher)
        p_ghgMiti(ru,"uaarMiti","bioChar","othImpact","no3lea") $ data(ru,"uaar","levl","y") = 0.13 * data(ru,"arab","levl","y") / data(ru,"uaar","levl","y");

    Departures from CAPRI: none."""
    if not UAAR:
        return {}
    a = float(ARAB) / float(UAAR)
    return {"n2osyn": 0.19 * a, "n2ocro": 0.19 * a, "n2oapp": 0.19 * a, "nh3syn": -0.19 * a, "nh3app": -0.19 * a,
            "no3lea": 0.13 * a}


def othImpact_co2seq_biochar(socCrop: float, years: float) -> float:
    r"""biochar's soil carbon gained per ha, unit share and year, t CO2 (negative): +40% of the crop land's soil carbon
    (the mean of Albert et al. 2021 and Bai et al. 2019) over at least 20 years.

    CAPRI's GAMS (envind/biochar.gms l. 55):

        p_ghgMiti(ru,"uaarMiti","bioChar","othImpact","co2seq") = (-1) * p_socBiochar(ru,"crop") * 0.4 / max(20,(CALYEA("20%SIM%")-CALYEA("BAS"))) * 44/12;

    Departures from CAPRI: none."""
    return (-1.0) * float(socCrop) * 0.4 / max(20.0, float(years)) * M_CO2 / M_C


def MaxIncrease_biochar(MaxShare: float, IniShare: float) -> float:
    r"""biochar's MaxIncrease.

    CAPRI's GAMS (envind/biochar.gms l. 88-91):

        p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","MaxIncrease")
          $ p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","MaxShare")
          = max(1.E-4, (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","MaxShare")-p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","IniShare"))
                     /  p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","MaxShare"));

    Departures from CAPRI: none."""
    return _B.MaxIncrease_buff(MaxShare, IniShare)


def relSubs_biochar(costParLin: float, revenue: float, IniShare: float, MaxIncrease: float, sensFac: float = 1.0):
    r"""(relSubs0, relSubs1, case) of biochar: CAPRI's four cases on its own cost, revenue and initial share.

    CAPRI's GAMS (envind/biochar.gms l. 101-180):

          p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","relSubs1")
                  $ (  (    (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","costParLin") gt 0)
                        and (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","revenue") eq 0)   )
                     $ (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","IniShare") gt 0)
                     $ mitiTech_map(rs,"uaarMiti","bioChar","co2seq") )
                   = 0.8
         * %sensFac%
                   * p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","MaxIncrease")
                   ;


        *     -- case 2: unit cost is negative or we have revenues and observed share is positive, but < MaxShare
        *                => assume that this technology has some unobserved costs (as IniShare < MaxShare),
        *                   but for IniShare = MaxShare a small (20%) additional subsidy would be needed
        *                   (-0.2 as it will be multiplied with negative costParLin):
        *
          p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","relSubs1")
                  $ (  (    (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","costParLin") lt 0)
                         or (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","revenue") gt 0)     )
                     $ (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","IniShare") gt 0)
                     $ mitiTech_map(rs,"uaarMiti","bioChar","co2seq") )
                   = (-0.2 $ (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","costParLin") lt 0)
                      +0.2 $ ((p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","revenue")
                              *p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","costParLin")) gt 0) )
                   * %sensFac%
                   * p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","MaxIncrease")
                   ;

        *
        *     -- case 3: unit cost is positive and observed share is zero
        *                => apparently this GainsTech is less atractive than case 1 (as IniShare = 0)
        *                   hence for IniShare = MaxShare a higher (150%) subsidy would be needed to convince also late followers:
        *
          p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","relSubs1")
                  $ (  ((p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","costParLin")) gt 0)
                     $ (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","IniShare") eq 0)
                    $ mitiTech_map(rs,"uaarMiti","bioChar","co2seq") )        = 1.2 * %sensFac%
        *            For additional sensitivity analysis regarding relative subsidy for max implementation of PRECFARM
        *                                                                                   + 1.5*(10-%sensFac%) $ sameas(gainsTech,"PRECFARM")
                    ;

        *                Furthermore in addition some subsidy (50%) is needed to get a few early adopters to consider adoption,
        *                such that the nonnegativity constraint is not binding and the FOC is just zero at a zero share
        *
          p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","relSubs0")
                  $ (  ((p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","costParLin")) gt 0)
                     $ (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","IniShare") eq 0)
                     $ mitiTech_map(rs,"uaarMiti","bioChar","co2seq") )        = 0.2 * %sensFac%;


        *     -- case 4: unit cost is negative or we have revenues, but observed share is nonetheless zero
        *                apparently unobserved costs are higher than observed benefits (negative costParLin or revenues).
        *                => apparently this gainsTech is less attractive than case 2 (as IniShare = 0)
        *                   hence for IniShare = MaxShare a higher (50%) subsidy would be needed to convince also late followers:
        *
          p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","relSubs1")
                  $ (  (    (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","costParLin") lt 0)
                         or (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","revenue") gt 0)     )
                     $ (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","IniShare") eq 0)
                     $ mitiTech_map(rs,"uaarMiti","bioChar","co2seq") )
                   = (-0.5 $ (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","costParLin") lt 0)
                      +0.5 $ ((p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","revenue")
                              *p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","costParLin")) gt 0) )
                   * %sensFac%
                              ;

        *                Furthermore in addition some subsidy (10%) is needed to get a few early adopters to consider adoption,
        *                such that the nonnegativity constraint is not binding and the FOC is just zero at a zero share
        *                Given that there are observed benefits, assume a low (10%) relative subsidy

          p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","relSubs0")
                  $ (  (    (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","costParLin") lt 0)
                         or (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","revenue") gt 0)     )
                     $ (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","IniShare") eq 0)
                     $ mitiTech_map(rs,"uaarMiti","bioChar","co2seq") )
                   = (-0.1 $ (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","costParLin") lt 0)
                      +0.1 $ ((p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","revenue")
                              *p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","costParLin")) gt 0) )
                   * %sensFac%
                              ;

    Departures from CAPRI: none."""
    return _B.relSubs_buff(costParLin, revenue, IniShare, MaxIncrease, sensFac)


def Subs_biochar(relSubs: float, costParLin: float) -> float:
    r"""Subs0 or Subs1 of biochar.

    CAPRI's GAMS (envind/biochar.gms l. 188-192):

          p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","Subs0")
          = p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","relSubs0")* p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","costParLin");

          p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","Subs1")
          = p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","relSubs1") * p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","costParLin");

    Departures from CAPRI: none."""
    return _B.Subs_buff(relSubs, costParLin)


def pmpParsqr_biochar(Subs0: float, Subs1: float, MaxShare: float, IniShare: float) -> float:
    r"""gamma = pmpParsqr of biochar.

    CAPRI's GAMS (envind/biochar.gms l. 214-220):

          p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","pmpParsqr")
                  $ (mitiTech_map(rs,"uaarMiti","bioChar","co2seq") and (NOT p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","costParsqr"))
                  and (NOT p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","pmpParsqr"))
                  and (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","MaxShare")-p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","IniShare")))
            = (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","Subs1") - p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","Subs0"))
            / (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","MaxShare")-p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","IniShare"))
          ;

    Departures from CAPRI: none."""
    return _B.pmpParsqr_buff(Subs0, Subs1, MaxShare, IniShare)


def pmpParlin_biochar(Subs0: float, costParLin: float, pmpParSqr: float, IniShare: float) -> float:
    r"""beta = pmpParlin of biochar (no costsaving0: biochar.gms reads no calibration run).

    CAPRI's GAMS (envind/biochar.gms l. 225-231):

          p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","pmpParlin")
                  $ (mitiTech_map(rs,"uaarMiti","bioChar","co2seq") and (NOT p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","pmpParlin")))
            = p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","Subs0")
             - p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","costParLin")
             - p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","pmpParSqr")
             * p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","iniShare")
          ;

    Departures from CAPRI: none."""
    return _B.pmpParlin_buff(Subs0, costParLin, pmpParSqr, IniShare)
