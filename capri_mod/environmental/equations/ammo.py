r"""The N losses of manure and mineral fertiliser as envind/ammo.gms computes them: MITERRA's loss factors of CAPRI's
activities (p_Nemidat, part B, l. 566-967), the losses relative to the N excreted or applied (p_emiLoss, part C,
l. 969-1140) and the fate of the soil surplus (p_nitrBalance), with the deletions of l. 1215-1220.

Settings (the switches of the file): %storgrazInv% off (the manure systems' and grazing shares from MITERRA's animal
numbers, not the GHG inventories), %ammoLitRev% on (the literature review's factors, so the IPCC rescaling of the N2O
factors of housing and application, l. 754-766 and 902-908, is skipped), %endoLeach% off in CAPREG and on in CAPMOD
(capreg/set_global_variables.gms l. 113, capmod/set_global_variables.gms l. 55), %leachIpcc% off, %FARM_B% and
%FARM_M% off, %NDmeasures_NVZ% yes (envind/Miterra/scenario_settings.gms l. 22). The MITERRA scenario: CAPREG's
BA0AM0LN0 at ScenYear 2000 (scenario_settings.gms l. 90-96: %ScenNVZ% cur, %IPPCscenario% off, %ScenType% NN), so the
control strategies are the files' and FracNVZNuts2 the current one.

Every parameter is a dict whose missing keys are 0, as GAMS stores it. The blocks follow GAMS's assignment rules: an
assignment over a domain writes every key of it (a 0 removes the key); an assignment with a $ on the left writes only
where the condition holds and leaves the other keys as they were. That matters because CAPRI does not reset p_Nemidat
and p_emiLoss between the calls of the file in one run (CAPREG calls it at capreg.gms l. 794, 1411, 2076 and in
capreg/load_restart_point.gms l. 93), so a call starts from what the previous one left (see ammo_call).

Labels: the matter (N, NH3, NOX, N2O, N2, CH4), the factor (TYPESHARE, LOSSHOUS, ...), the system (GRAZ, LIQUID,
SOLID, SURF, BIOFILT) and the emission type (GRAZ, HOUS, STOR, APPL, RUNHOUS, RUNSURF, RUNTOT, GASTOT, GASRUNTOT) are
upper-cased, as GAMS compares labels without case. Keys:

    p_Nemidat      {(region, activity, matter, factor, system): value}
    p_emiLoss      {(region, activity or "NETF", matter, emission type): share of the N}
    p_nitrBalance  {(region, factor): share}

MITERRA's inputs are capri_mod/pipeline/capreg/miterra_inputs.read_miterra_inputs()'s (labels upper-cased); CAPRI's sets
come from capri_data/codes/capri. The CH4 factors and the two shares the methane uses are ported in ammo_ch4.py and
called from here.
"""
from __future__ import annotations

from capri_mod.environmental.equations import ammo_ch4 as CH4


def _u(x) -> str:
    return str(x).upper()


def _set(par: dict, key, value) -> None:
    """GAMS's assignment of one key: a 0 is not stored."""
    if value:
        par[key] = value
    else:
        par.pop(key, None)


def _members(pairs) -> dict:
    """{first: [seconds]} of a two-dimensional set."""
    out = {}
    for a, b in pairs:
        out.setdefault(a, []).append(b)
    return out


# ----------------------------------------------------------------------------------------------------------------------
# A. MITERRA's parameters as the file prepares them (l. 300-560)
# ----------------------------------------------------------------------------------------------------------------------

def rLFrest_corrections(rLFrest: dict) -> dict:
    r"""rLFrest(reg, LFset) with CAPRI's fill of the regions MITERRA's file lacks: Luxembourg's values for BL400000,
    those of DEE3 for DEE30000 (mapped to DEE00000 by reg_to_RS), the mean of ES110000 and ES130000 for ES120000 where
    missing. The numbers are CAPRI's, written in its code (l. 310-316).

    CAPRI's GAMS (envind/ammo.gms l. 306-316):

        * mblz: Values were missing in rLFrest for some regions (BL40, DEE, ES12, ES70, PT20, PT30).
        * Ignoring the islands (ES70, PT20 and PT30), we can retrieve values for the other regions from data\miterra\miterra_inputs_orig.gdx:
        * for BL40 from LU00 (modified in sets_miterra.gms), for DEE0 from (DEE1,DEE2,DEE3) (but put under DEE3 and this is taken later from the miterra reg set to the SRNUTS2 set)
        *  and for ES12 as the average of the two similar neighbouring regions ES11 and ES13
        rLFrest("BL400000","LFsurface")= 6.850057;
        rLFrest("BL400000","LFsoil")=  0.292021;
        rLFrest("BL400000","LFNmin")=  8.237927;
        rLFrest("DEE30000","LFsurface")= 2.214541;
        rLFrest("DEE30000","LFsoil")=  0.135434;
        rLFrest("DEE30000","LFNmin")=  7.714014;
        rLFrest("ES120000",LFset) $ (not rLFrest("ES120000",LFset))= (rLFrest("ES110000",LFset)+rLFrest("ES130000",LFset))/2;

    rLFrest: {(reg, LFSET): value}. Departures from CAPRI: none."""
    out = dict(rLFrest)
    for (reg, item), v in (("BL400000", "LFSURFACE"), 6.850057), (("BL400000", "LFSOIL"), 0.292021), \
            (("BL400000", "LFNMIN"), 8.237927), (("DEE30000", "LFSURFACE"), 2.214541), \
            (("DEE30000", "LFSOIL"), 0.135434), (("DEE30000", "LFNMIN"), 7.714014):
        out[(reg, item)] = v
    items = {i for (_r, i) in rLFrest} | {"LFSURFACE", "LFSOIL", "LFNMIN"}
    for item in items:
        if not out.get(("ES120000", item)):
            _set(out, ("ES120000", item), (out.get(("ES110000", item), 0.0) + out.get(("ES130000", item), 0.0)) / 2)
    return out


def NVZpart(FracNVZNuts2: dict, NDmeasures_NVZ: bool = True) -> dict:
    r"""NVZpart(reg): the share of the region in nitrate vulnerable zones (1 without the measures' regional reach),
    shares above 0.99 rounded to 1.

    CAPRI's GAMS (envind/ammo.gms l. 473-477):

        $ifi "%NDmeasures_NVZ%" == "no"  NVZpart(reg) = 1;

        $ifi "%NDmeasures_NVZ%" == "yes" NVZpart(reg) = FracNVZNUts2(reg);
        *# Sometimes there are rounding errors creating NVZpart NE 1 in MS declaring their whole territory NVZ (NL, DE...)
           NVZpart(reg) $ (NVZpart(reg) GT 0.99) = 1.;

    FracNVZNuts2: {reg: share} (%ScenNVZ% cur: the file's, not FracNVZNuts2_full, l. 389). With %NDmeasures_NVZ% no,
    the caller's regions all get 1 (not needed in CAPRI's settings). Departures from CAPRI: none."""
    if not NDmeasures_NVZ:
        raise NotImplementedError("%NDmeasures_NVZ% no: NVZpart(reg) = 1 for every MITERRA region")
    return {reg: (1.0 if v > 0.99 else v) for reg, v in FracNVZNuts2.items() if v}


def rLFrest_LFsoilRed(rLFrest: dict, rCorrND: dict, NVZpart_: dict, AFMATLFrest: float) -> dict:
    r"""rLFrest(reg, "LFsoilRed"): the leaching fraction below the soil after the nitrates directive's appropriate
    fertiliser and manure application techniques (AFMAT), as far as they apply in the region's NVZ share.

    CAPRI's GAMS (envind/ammo.gms l. 448 and 487-488):

         AFMATLFrest = ScalarArray("AFMATLFrest_");
         ...
         rLFrest(reg,'LFsoilRed') = rLFrest(reg,'LFsoil') * (1-rCorrND(reg,'AFMAT')
                                       * NVZPart(reg) * AFMATLFrest);

    Returns {(reg, "LFSOILRED"): value} for the regions with an LFsoil. Departures from CAPRI: none."""
    out = {}
    for (reg, item), v in rLFrest.items():
        if item == "LFSOIL":
            _set(out, (reg, "LFSOILRED"),
                 v * (1 - rCorrND.get((reg, "AFMAT"), 0.0) * NVZpart_.get(reg, 0.0) * AFMATLFrest))
    return out


def rLFManure(rLFManureND: dict, rLFManureBasis: dict, rCorrND: dict, NVZpart_: dict) -> dict:
    r"""rLFManure(reg, atModel): the runoff fraction of the manure from housing and storage, the nitrates directive's
    optimal storage value in the region's NVZ share, the basic value elsewhere (%endoLeach% off).

    CAPRI's GAMS (envind/ammo.gms l. 492-497):

        $iftheni not %endoLeach% == on
        * OptStor is optimal storage with less leaching
        * it's regulated in LFFractions.xls and only here we
        * use a deviation (rCorrND) for use and not use
         rLFManure(reg,atModel) = rLFManureND(reg,atModel)* rCorrND(reg,'OptStor')*NVZpart(reg)+
                                        rLFManureBasis(reg,atModel)*(1-rCorrND(reg,'OptStor')*NVZPart(reg));
        $endif;

    Returns {(reg, ATMODEL): percent}. Departures from CAPRI: none."""
    out = {}
    for key in set(rLFManureND) | set(rLFManureBasis):
        reg = key[0]
        share = rCorrND.get((reg, "OPTSTOR"), 0.0) * NVZpart_.get(reg, 0.0)
        _set(out, key, rLFManureND.get(key, 0.0) * share + rLFManureBasis.get(key, 0.0) * (1 - share))
    return out


def p_miterraFillScenYear(table: dict, ScenYear) -> dict:
    r"""A MITERRA table by year (NN_CorrFertFactDeviation, bNumAniRAINS) with its value at the scenario year filled from
    MITERRA's years 2000, 2010, 2020: after 2020 the 2020 value, between 2010 and 2020 the mean of both, between 2000
    and 2010 the 2000 value; at 2000, 2010 and 2020 the table's own. Returns the table with the year's values.

    CAPRI's GAMS (envind/ammo.gms l. 451-472):

         p_miterraFillScenYear(country,ft,Scenyear)      = NN_CorrFertFactDeviation(country,ft,ScenYear);
         p_miterraFillScenYear(country,atModel,Scenyear) = bNumAniRAINS(country,atModel,ScenYear);

         if((calyea('%ScenYear%') GT calyea('2020')),
            p_miterraFillScenYear(country,itemToBeFilled,'%ScenYear%')
              = p_miterraFillScenYear(country,itemToBeFilled,'2020');
         );
         if((calyea('%ScenYear%') GT calyea('2010')) and (calyea('%ScenYear%') LT calyea('2020')),
            p_miterraFillScenYear(country,itemToBeFilled,'%ScenYear%')
              = (p_miterraFillScenYear(country,itemToBeFilled,'2010')+p_miterraFillScenYear(country,itemToBeFilled,'2020'))/2;
         );
         if((calyea('%ScenYear%') GT calyea('2000')) and (calyea('%ScenYear%') LT calyea('2010')),
            p_miterraFillScenYear(country,itemToBeFilled,'%ScenYear%')
              = p_miterraFillScenYear(country,itemToBeFilled,'2000');
         );

         NN_CorrFertFactDeviation(country,ft,'%ScenYear%') = p_miterraFillScenYear(country,ft,'%ScenYear%')     ;
         bNumAniRAINS(country,atModel,'%ScenYear%')        = p_miterraFillScenYear(country,atModel,'%ScenYear%');

    table: {(country, item, year): value}, the year last. Departures from CAPRI: none."""
    y = int(ScenYear)
    if y in (2000, 2010, 2020):
        return dict(table)
    out = {k: v for k, v in table.items() if k[-1] != str(y)}
    pairs = {k[:-1] for k in table}
    for p in pairs:
        if y > 2020:
            v = table.get(p + ("2020",), 0.0)
        elif 2010 < y < 2020:
            v = (table.get(p + ("2010",), 0.0) + table.get(p + ("2020",), 0.0)) / 2
        else:
            v = table.get(p + ("2000",), 0.0)
        _set(out, p + (str(y),), v)
    return out


def FracUseFert(NN_CorrFertFactDeviation: dict, ScenYear) -> dict:
    r"""FracUseFert(country, ft): the shares of urea and the other mineral N fertilisers, MITERRA's scenario projection
    of the year for every scenario type (it replaces the loaded FracUseFert over its whole domain).

    CAPRI's GAMS (envind/ammo.gms l. 530-535):

        * Usable in CAPRI for all ScenType as there are not specific assumptions on the fertiliser distribution:
         TransCorrFertFactDeviation(country,ft,ScenYear,Scentype) = NN_CorrFertFactDeviation(country,ft,ScenYear);
        ...
         FracUseFert(country,ft) = TransCorrFertFactDeviation(country,ft,'%ScenYear%','%ScenType%');

    NN_CorrFertFactDeviation: {(country, FT, year): share} after p_miterraFillScenYear. Returns {(country, FT): share}.
    Departures from CAPRI: none."""
    y = str(ScenYear)
    return {(c, ft): v for (c, ft, yy), v in NN_CorrFertFactDeviation.items() if yy == y and v}


def FracToepBio(ControlStrategies: dict, ScenYear) -> dict:
    r"""FracToepBio(country, atModel, bioset): the shares in percent of the housing with and without biofiltration.

    CAPRI's GAMS (envind/ammo.gms l. 517-519):

        * Biofiltration
         FracToepBio(country,atModel,'nee')= 100-ControlStrategies(country,atModel,'BF','%ScenYear%');
         FracToepBio(country,atModel,'ja') = ControlStrategies(country,atModel,'BF','%ScenYear%');

    Returns {(country, ATMODEL, "NEE" | "JA"): percent}. Departures from CAPRI: none."""
    y = str(ScenYear)
    out = {}
    for c, a in {(c, a) for (c, a, _s, _y) in ControlStrategies}:
        bf = ControlStrategies.get((c, a, "BF", y), 0.0)
        _set(out, (c, a, "NEE"), 100 - bf)
        _set(out, (c, a, "JA"), bf)
    return out


def FracToepAppl(ControlStrategies: dict, ScenYear, ScenAppl) -> dict:
    r"""FracToepAppl(country, atModel, ta): the shares (fractions) of the manure applied with the high and the low
    reduction techniques, the surface application the rest.

    CAPRI's GAMS (envind/ammo.gms l. 550-554):

        * Additional 'Miterra-like' parameters for better readability (symmetric with storage, housing...)

          FracToepAppl(country,atModel,'HighEm') = ControlStrategies(country,atModel,'LNA_high','%ScenYear%')/100.;
          FracToepAppl(country,atModel,'LowEm') =  ControlStrategies(country,atModel,'LNA_low','%ScenYear%')/100.;
          FracToepAppl(country,atModel,'Surface') = 1.- Sum(ScenAppl, ControlStrategies(country,atModel,ScenAppl,'%ScenYear%')/100.);

    ScenAppl: LNA_high, LNA_low. Returns {(country, ATMODEL, TA): fraction}. Departures from CAPRI: none."""
    y = str(ScenYear)
    scen = [_u(s) for s in ScenAppl]
    out = {}
    for c, a in {(c, a) for (c, a, _s, _y) in ControlStrategies}:
        _set(out, (c, a, "HIGHEM"), ControlStrategies.get((c, a, "LNA_HIGH", y), 0.0) / 100.)
        _set(out, (c, a, "LOWEM"), ControlStrategies.get((c, a, "LNA_LOW", y), 0.0) / 100.)
        _set(out, (c, a, "SURFACE"), 1. - sum(ControlStrategies.get((c, a, s, y), 0.0) / 100. for s in scen))
    return out


def ReducEmAppl(ReducControlStrategies: dict, atModelMantype, atModels, emmat_N) -> dict:
    r"""ReducEmAppl(country, atModel, emmat_N, ta): the application techniques' reductions of the manure type of the
    MITERRA animal type.

    CAPRI's GAMS (envind/ammo.gms l. 556-558):

          ReducEmAppl(country,atModel,emmat_N,ta) =
        *                                 Note: each atModel is related to only one ManType, solid or liquid
                                          sum(ManTYpe $ atModelMantype(atModel,ManTYpe),ReducControlStrategies(country,Mantype,emmat_N,ta)) ;

    ReducControlStrategies: {(country, MANTYPE, matter, TA): fraction}; atModelMantype: (atModel, ManType) pairs;
    atModels: MITERRA's animal types. Returns {(country, ATMODEL, matter, TA): fraction}. Departures from CAPRI: none."""
    types = _members((_u(a), _u(m)) for a, m in atModelMantype)
    gases = {_u(g) for g in emmat_N}
    out = {}
    for (c, mt, g, ta), v in ReducControlStrategies.items():
        if g not in gases:
            continue
        for a in atModels:
            if mt in types.get(_u(a), ()):
                key = (c, _u(a), g, ta)
                _set(out, key, out.get(key, 0.0) + v)
    return out


def FracEmGrazing_IPCC(FracEmGrazing: dict, atGrazingExtra, emmatN2O) -> dict:
    r"""FracEmGrazing with the N2O factors at grazing rescaled to IPCC 2006 (20% default volatilisation).

    CAPRI's GAMS (envind/ammo.gms l. 615-616):

        *   Recalculate N2O loss factor for grazing in order to be in line with IPCC 2006 guidelines (20% default volatilisation)
            FracEmGrazing(country,atGRazingExtra,emmatN2O) = FracEmGrazing(country,atGRazingExtra,emmatN2O) / (1 - 0.2);

    FracEmGrazing: {(country, ATMODEL, matter): percent}. Departures from CAPRI: none."""
    graz, n2o = {_u(a) for a in atGrazingExtra}, {_u(g) for g in emmatN2O}
    return {(c, a, g): (v / (1 - 0.2) if (a in graz and g in n2o) else v) for (c, a, g), v in FracEmGrazing.items()}


# ----------------------------------------------------------------------------------------------------------------------
# B. p_Nemidat (l. 566-967)
# ----------------------------------------------------------------------------------------------------------------------

class Sets:
    """CAPRI's sets one call of the file reads, for one member state's run (CAPREG runs one member state).

    MS: the member state; RU: its regional units; RS: its regions (the state, its NUTS 1 aggregates, its units);
    SRNUTS2: CAPRI's NUTS 2 units (all member states); MPACT: CAPRI's activities;
    AACT, MDACT, MACT, DACT, MAACT, SplitActs, COLS: CAPRI's activity sets; POULTRY; ani_Liq, atGrazingExtra: MITERRA's
    animal types; ManuType; the matter sets; the pairs ms_to_country, pact_to_atModel, manuType_to_atModel,
    atModel_to_PACT, DACT_TO_PACT, MAP_RR, rs_to_reg, RU_MS."""

    def __init__(self, **kw):
        self.__dict__.update(kw)
        self.countries = _members(self.ms_to_country)
        self.atModels_of = {p: [_u(t) for t in ts] for p, ts in _members(self.pact_to_atModel).items()}
        self.of_manuType = {_u(m): {_u(t) for t in ts} for m, ts in _members(self.manuType_to_atModel).items()}
        self.regs_of = _members(self.rs_to_reg)
        self.members_of = _members(self.MAP_RR)
        self.ms_of_ru = _members(self.RU_MS)
        self.liquid = {_u(t) for t in self.ani_Liq}
        self.grazing_types = {_u(t) for t in self.atGrazingExtra}
        self.manu_types = [_u(m) for m in self.ManuType]

    def types(self, act, manu_type=None) -> list:
        """The MITERRA types of an activity (pact_to_atModel), of the manure type if given (manuType_to_atModel)."""
        ts = self.atModels_of.get(act, [])
        return ts if manu_type is None else [t for t in ts if t in self.of_manuType.get(manu_type, ())]

    def nuts2_of(self, ms) -> list:
        """map_rr(MS, SRNUTS2): the member state's NUTS 2 units."""
        nuts2 = set(self.SRNUTS2)
        return [r for r in self.members_of.get(ms, []) if r in nuts2]


def p_Nemidat_LossHous_Graz(p: dict, S: Sets, FracEmGrazing: dict) -> None:
    r"""p_Nemidat(MS, AACT, matter, "LossHous", "Graz"): the NH3 and NOX losses at grazing (MITERRA's solid type's
    factor), and the N2O loss, applied to the N after them.

    CAPRI's GAMS (envind/ammo.gms l. 617-636):

        *   NH3 and NOX loss factors while grazing
            p_Nemidat(MS,AACT,emmatNH3NOX,"LossHous","Graz") = SUM((country,atGrazingExtra) $ (pact_to_atModel(AACT,atGrazingExtra) $
        *                                                                        only pick solid type (note: liquid = solid here)
                                                                                 (NOT ani_liq(atGrazingExtra)) $
                                                                                 ms_to_country(MS,country)),
                                                          FracEmGrazing(country,atGrazingExtra,emmatNH3NOX))/100.;
        *
        *   Loss factors for N2O apply after removal of NH3+NOX
            p_Nemidat(MS,AACT,emmatN2O,"LossHous","GRAZ") = SUM((country,atGrazingExtra) $ (pact_to_atModel(AACT,atGrazingExtra) $
        *                                                                                 only pick solid type
                                                                                          (NOT ani_liq(atGrazingExtra)) $
                                                                                           ms_to_country(ms,country)),
        *                                                   Loss factors from housing without abatement measures
                                                            FracEmGrazing(country,atGRazingExtra,emmatN2O)/100.)*
        *                                                   Miterra loss factors for N2O apply to the N after other gaseous losses
                                                            (1.-p_Nemidat(MS,AACT,"NH3","LossHous","Graz")
                                                               -p_Nemidat(MS,AACT,"NOX","LossHous","Graz")) ;

    FracEmGrazing after FracEmGrazing_IPCC. p (p_Nemidat) is changed in place over MS x AACT. Departures from CAPRI:
    none."""
    ms = S.MS
    for act in S.AACT:
        types = [t for t in S.types(act) if t in S.grazing_types and t not in S.liquid]
        frac = {g: sum(FracEmGrazing.get((c, t, g), 0.0) for c in S.countries.get(ms, []) for t in types)
                for g in ("NH3", "NOX", "N2O")}
        for g in ("NH3", "NOX"):
            _set(p, (ms, act, g, "LOSSHOUS", "GRAZ"), frac[g] / 100.)
        _set(p, (ms, act, "N2O", "LOSSHOUS", "GRAZ"),
             frac["N2O"] / 100. * (1. - p.get((ms, act, "NH3", "LOSSHOUS", "GRAZ"), 0.0)
                                   - p.get((ms, act, "NOX", "LOSSHOUS", "GRAZ"), 0.0)))


def _lf_of_units(units, S: Sets, rLFrest: dict, item: str):
    """sum and count (of the non-zero values) of rLFrest(reg, item) over rs_to_reg(unit, reg) of the units."""
    vals = [rLFrest.get((reg, item), 0.0) for u in units for reg in S.regs_of.get(u, [])]
    return sum(vals), sum(1 for v in vals if v)


def p_Nemidat_Runoff_Surf(p: dict, S: Sets, rLFrest: dict, LEVL: dict) -> None:
    r"""p_Nemidat(region, activity, "N", "Runoff", "Surf"): the runoff from the surface where manure or mineral N is
    applied, MITERRA's LFsurface of the unit's region(s) in percent; the member state's the mean of its units' non-zero
    values where the state is no unit itself.

    CAPRI's GAMS (envind/ammo.gms l. 645-663):

            %DATA%(RS,DACT,"LEVL",%lY%) = sum(DACT_TO_PACT(DACT,MACT), %DATA%(RS,MACT,"LEVL",%lY%));

            p_Nemidat(RU,MDACT,"N","Runoff","Surf") $ %DATA%(RU,MDACT,"LEVL",%lY%)
               =  SUM(rs_to_reg(RU,reg), rLFrest(reg,'LFsurface')/100);

            p_Nemidat(MS,MDACT,"N","Runoff","Surf") $ ( SUM((map_rr(MS,SRNUTS2),rs_to_reg(SRNUTS2,reg)) $ rLFrest(reg,'LFsurface'),1)
                                                      $ (not p_Nemidat(MS,MDACT,"N","Runoff","Surf"))
                                                      $ %DATA%(MS,MDACT,"LEVL",%lY%))
               = SUM((map_rr(MS,SRNUTS2),rs_to_reg(SRNUTS2,reg)),rLFrest(reg,'LFsurface'))/100
               / SUM((map_rr(MS,SRNUTS2),rs_to_reg(SRNUTS2,reg)) $ rLFrest(reg,'LFsurface'),1);
        *
        *   Loss factors for N through runoff from mineral fertiliser application on whole surface
            p_Nemidat(RU,"NETF","N","Runoff","Surf") = SUM(rs_to_reg(RU,reg),rLFrest(reg,'LFsurface')/100);
        *
            p_Nemidat(MS,"NETF","N","Runoff","Surf") $ ( SUM((map_rr(MS,SRNUTS2),rs_to_reg(SRNUTS2,reg)) $ rLFrest(reg,'LFsurface'),1)
                                                      $ (not p_Nemidat(MS,"NETF","N","Runoff","Surf")))
               = SUM((map_rr(MS,SRNUTS2),rs_to_reg(SRNUTS2,reg)),rLFrest(reg,'LFsurface'))/100
               / SUM((map_rr(MS,SRNUTS2),rs_to_reg(SRNUTS2,reg)) $ rLFrest(reg,'LFsurface'),1);

    The levels' line (DATA_DACT_LEVL, capri_mod/pipeline/capreg/base_year_fert.py) is the caller's. LEVL: {(region,
    activity): level} after it. p is changed in place. Departures from CAPRI: none."""
    ms = S.MS
    for act in S.MDACT:
        for ru in S.RU:
            if LEVL.get((ru, act), 0.0):
                _set(p, (ru, act, "N", "RUNOFF", "SURF"), _lf_of_units([ru], S, rLFrest, "LFSURFACE")[0] / 100)
    total, count = _lf_of_units(S.nuts2_of(ms), S, rLFrest, "LFSURFACE")
    for act in S.MDACT:
        if count and not p.get((ms, act, "N", "RUNOFF", "SURF")) and LEVL.get((ms, act), 0.0):
            _set(p, (ms, act, "N", "RUNOFF", "SURF"), total / 100 / count)
    for ru in S.RU:
        _set(p, (ru, "NETF", "N", "RUNOFF", "SURF"), _lf_of_units([ru], S, rLFrest, "LFSURFACE")[0] / 100)
    if count and not p.get((ms, "NETF", "N", "RUNOFF", "SURF")):
        _set(p, (ms, "NETF", "N", "RUNOFF", "SURF"), total / 100 / count)


def p_Nemidat_Leach(p: dict, S: Sets, rLFrest: dict, endoLeach: bool) -> None:
    r"""p_Nemidat(RU, "NITF", "N", "Leach", "Surf"): the leaching share of the N surplus to the soil (a fraction),
    MITERRA's LFsoil after the nitrates directive's measures (%endoLeach% off) or before them (on).

    CAPRI's GAMS (envind/ammo.gms l. 673-677):

        $iftheni %endoLeach% == on
            p_Nemidat(RU,"NITF","N","Leach","Surf")   = MAX(0.,SUM(rs_to_reg(ru,reg),rLFrest(reg,'LFsoil')));
        $else
            p_Nemidat(RU,"NITF","N","Leach","Surf")   = MAX(0.,SUM(rs_to_reg(ru,reg),rLFrest(reg,'LFsoilRed')));
        $endif;

    rLFrest with its LFSOILRED items (rLFrest_LFsoilRed). Departures from CAPRI: none."""
    item = "LFSOIL" if endoLeach else "LFSOILRED"
    for ru in S.RU:
        _set(p, (ru, "NITF", "N", "LEACH", "SURF"), max(0., _lf_of_units([ru], S, rLFrest, item)[0]))


def p_Nemidat_TypeShare(p: dict, S: Sets, RCEmissions: dict, bNumAniRAINS: dict, ScenYear) -> None:
    r"""p_Nemidat(MS, AACT, "N", "TypeShare", "GRAZ" | "Liquid" | "Solid"): the share of the manure dropped at grazing
    and the liquid and solid shares (%storgrazInv% off), CAPRI's code ported in ammo_ch4.p_Nemidat_GRAZ and
    ammo_ch4.p_Nemidat_Liquid_Solid (envind/ammo.gms l. 603-614 and 708-737, quoted there).

    Assignment rules: the grazing share is written over MS x AACT; the liquid share only for the activities of the
    MITERRA types DAICOW_L, OCOW_L, PIGS_L (atModel_to_PACT); the solid share over MDACT. p is changed in place.
    Departures from CAPRI: none."""
    ms = S.MS
    graz = CH4.p_Nemidat_GRAZ((ms,), S.AACT, S.ms_to_country, S.pact_to_atModel, S.atGrazingExtra, S.ani_Liq,
                              S.POULTRY, RCEmissions)
    for act in S.AACT:
        _set(p, (ms, act, "N", "TYPESHARE", "GRAZ"), graz.get((ms, act, "N", "TYPESHARE", "GRAZ"), 0.0))
    shares = CH4.p_Nemidat_Liquid_Solid((ms,), S.AACT, S.MDACT, S.ms_to_country, S.atModel_to_PACT, bNumAniRAINS,
                                        ScenYear)
    liquid_acts = {a for t, a in S.atModel_to_PACT if _u(t) in ("DAICOW_L", "OCOW_L", "PIGS_L") and a in S.AACT}
    for act in liquid_acts:
        _set(p, (ms, act, "N", "TYPESHARE", "LIQUID"), shares.get((ms, act, "N", "TYPESHARE", "LIQUID"), 0.0))
    if S.countries.get(ms):
        for act in S.MDACT:
            _set(p, (ms, act, "N", "TYPESHARE", "SOLID"), 1. - p.get((ms, act, "N", "TYPESHARE", "LIQUID"), 0.0))


def p_Nemidat_Biofilt(p: dict, S: Sets, ReducBio: dict, FracToepBio_: dict, emmat) -> None:
    r"""p_Nemidat(MS, AACT, matter, "ReducFact", "BIOFILT"): biofiltration's reduction of the housing losses (MITERRA's
    solid type's), and p_Nemidat(MS, AACT, "N", "BiofiltSh", ManuType) the share of the housing with it.

    CAPRI's GAMS (envind/ammo.gms l. 740-752):

        *   percentage abatement with biofiltration
            p_Nemidat(MS,AACT,emmat,"ReducFact","BIOFILT") =  SUM((ms_to_country(ms,country),atModel) $ (pact_to_atModel(aact,atModel) $
        *                                                                               only pick solid type (note: liquid = solid here)
                                                                                        (NOT ani_liq(atModel))),
                                                                ReducBio(country,atModel,emmat))/100.;
        *
        *   Share of biofiltration
            p_Nemidat(MS,AACT,"N","BiofiltSh",Manutype) = SUM((ms_to_country(ms,country),atModel) $ (pact_to_atModel(aact,atModel) $
                                                                                 manuType_to_atModel(manuType,atModel)),
                                                                FracToepBio(country,atModel,'ja'))/100.;

    p is changed in place over MS x AACT. Departures from CAPRI: none."""
    ms, cs = S.MS, S.countries.get(S.MS, [])
    for act in S.AACT:
        solid = [t for t in S.types(act) if t not in S.liquid]
        for g in emmat:
            g = _u(g)
            _set(p, (ms, act, g, "REDUCFACT", "BIOFILT"), sum(ReducBio.get((c, t, g), 0.0) for c in cs for t in solid) / 100.)
        for mt in S.manu_types:
            _set(p, (ms, act, "N", "BIOFILTSH", mt),
                 sum(FracToepBio_.get((c, t, "JA"), 0.0) for c in cs for t in S.types(act, mt)) / 100.)


def p_Nemidat_LossHous(p: dict, S: Sets, FracEmHouse: dict, ReducEmHouse: dict, ReducEmStorage: dict,
                       FracToepHouse_: dict, FracToepStorage_: dict) -> None:
    r"""p_Nemidat(MS, AACT, matter, "LossHous", ManuType): the housing losses of NH3 and NOX after the housing measures
    and biofiltration, and of N2O after the housing and storage measures, applied to the N after NH3 and NOX; the CH4
    correction (ammo_ch4.p_Nemidat_CH4_LossHous).

    CAPRI's GAMS (envind/ammo.gms l. 768-814):

        *   Loss factors for NH3+NOX from housing with abatement measures

            p_Nemidat(MS,AACT,emmatNH3NOX,"LossHous",ManuType) = SUM((ms_to_country(ms,country),atModel) $ (pact_to_atModel(aact,atModel) $
                                                                                           manuType_to_atModel(manuType,atModel)),
        *                                                   Loss factors from housing without abatement measures
                                                            FracEmHouse(country,atModel,emmatNH3NOX)/100.*
        *                                                               percentage abatement with stable adaptation
                                                            (1.-SUM(ht,ReducEmHouse(country,atModel,emmatNH3NOX,ht)/100.*
        *                                                              Share of particular abatement measures in housing
                                                                       FracToepHouse(country,atModel,ht)/100.))*
        *                                                              percentage abatement with biofiltration
                                                            (1.-p_Nemidat(MS,AACT,emmatNH3NOX,"ReducFact","BIOFILT")*
        *                                                       Share of biofiltration
                                                                p_Nemidat(MS,AACT,"N","BiofiltSh",Manutype) ));


        *   Loss factors for N2O from housing with abatement measures apply after removal of NH3+NOX

            p_Nemidat(MS,AACT,emmatN2O,"LossHous",ManuType) = SUM((ms_to_country(ms,country),atModel) $ (pact_to_atModel(aact,atModel) $
                                                                                        manuType_to_atModel(manuType,atModel)),
        *                                                   Loss factors from housing without abatement measures
                                                            FracEmHouse(country,atModel,emmatN2O)/100.*
        *                                                               percentage abatement with stable adaptation
                                                            (1.-SUM(ht,ReducEmHouse(country,atModel,emmatN2O,ht)/100.*
        *                                                              Share of particular abatement measures in housing
                                                                       FracToepHouse(country,atModel,ht)/100.)
        *   N2O emissions from manure management are all calculated at the housing level. Therefore, we have to apply also reductions from storage measures at the housing level
                                                               -SUM(stt,ReducEmStorage(country,atModel,emmatN2O,stt)/100.*
        *                                                                 Shares of storage cover types
                                                                          FracToepStorage(country,atModel,stt)/100.)))*
        *                                                       percentage abatement with biofiltration
                                                            (1.-p_Nemidat(MS,AACT,emmatN2O,"ReducFact","BIOFILT")*
        *                                                       Share of biofiltration
                                                                p_Nemidat(MS,AACT,"N","TypeShare","BIOFILT"))*
        *                                                   Miterra loss factors for N2O are applied to the N after other gaseous losses
                                                            (1.-p_Nemidat(MS,AACT,"NH3","LossHous",ManuType)
                                                               -p_Nemidat(MS,AACT,"NOX","LossHous",ManuType)) ;

    The N2O's biofiltration term reads p_Nemidat(MS, AACT, "N", "TypeShare", "BIOFILT"), which CAPRI's code never
    sets (0): the factor is 1, as in CAPRI. FracToepHouse_, FracToepStorage_: ammo_ch4's (percent). p is changed in
    place over MS x AACT x ManuType. Departures from CAPRI: none."""
    ms, cs = S.MS, S.countries.get(S.MS, [])
    hts = {k[2] for k in FracToepHouse_}
    stts = {k[2] for k in FracToepStorage_}

    def house_cut(c, t, g):
        return sum(ReducEmHouse.get((c, t, g, h), 0.0) / 100. * FracToepHouse_.get((c, t, h), 0.0) / 100. for h in hts)

    def storage_cut(c, t, g):
        return sum(ReducEmStorage.get((c, t, g, s), 0.0) / 100. * FracToepStorage_.get((c, t, s), 0.0) / 100.
                   for s in stts)

    for act in S.AACT:
        for mt in S.manu_types:
            types = S.types(act, mt)
            for g in ("NH3", "NOX"):
                _set(p, (ms, act, g, "LOSSHOUS", mt),
                     sum(FracEmHouse.get((c, t, g), 0.0) / 100. * (1. - house_cut(c, t, g))
                         * (1. - p.get((ms, act, g, "REDUCFACT", "BIOFILT"), 0.0)
                            * p.get((ms, act, "N", "BIOFILTSH", mt), 0.0))
                         for c in cs for t in types))
            _set(p, (ms, act, "N2O", "LOSSHOUS", mt),
                 sum(FracEmHouse.get((c, t, "N2O"), 0.0) / 100.
                     * (1. - house_cut(c, t, "N2O") - storage_cut(c, t, "N2O")) for c in cs for t in types)
                 * (1. - p.get((ms, act, "N2O", "REDUCFACT", "BIOFILT"), 0.0)
                    * p.get((ms, act, "N", "TYPESHARE", "BIOFILT"), 0.0))
                 * (1. - p.get((ms, act, "NH3", "LOSSHOUS", mt), 0.0) - p.get((ms, act, "NOX", "LOSSHOUS", mt), 0.0)))
    ch4 = CH4.p_Nemidat_CH4_LossHous((ms,), S.AACT, S.ManuType, S.ms_to_country, S.pact_to_atModel,
                                     S.manuType_to_atModel, ReducEmHouse, FracToepHouse_)
    for act in S.AACT:
        for mt in S.manu_types:
            _set(p, (ms, act, "CH4", "LOSSHOUS", mt), ch4.get((ms, act, "CH4", "LOSSHOUS", mt), 0.0))


def p_Nemidat_LossStor(p: dict, S: Sets, FracEmStorage: dict, ReducEmStorage: dict, FracToepStorage_: dict,
                       ControlStrategies: dict, ScenYear) -> None:
    r"""p_Nemidat(MS, AACT, matter, "LossStor", ManuType): the storage losses of NH3 and NOX after the storage covers
    (NH3 also after the stable adaptation, at 80% of its share), of N2O after NH3 and NOX (MITERRA has no N2O factor of
    storage), of N2 after the three; the CH4 correction (ammo_ch4.p_Nemidat_CH4_LossStor).

    CAPRI's GAMS (envind/ammo.gms l. 820-874):

        *   Loss factors for NH3+NOX from storage after abatement measures

            p_Nemidat(MS,AACT,emmatNH3NOX,"LossStor",ManuType) = SUM((ms_to_country(ms,country),atModel) $ (pact_to_atModel(aact,atModel) $
                                                                                           manuType_to_atModel(manuType,atModel)),
        *                                                     Loss factors from storage without cover
                                                              FracEmStorage(country,atModel,emmatNH3NOX)*
        *                                                                 percentage abatement relative to no cover
                                                              (1.-SUM(stt,ReducEmStorage(country,atModel,emmatNH3NOX,stt)/100.*
        *                                                                 Shares of storage cover types
                                                                          FracToepStorage(country,atModel,stt)/100.))*
        *                                                                 stable adaptation (unrelated to covered storage)
                                                              (1.-ControlStrategies(country,atModel,'SA','%ScenYear%')/100.
        *                                                                 high percentage abatement but only for NH3:
                                                                          *0.8 $ SAMEAS(emmatNH3NOX,"NH3")));

        *   Loss factors for N2O from storage after abatement measures apply after removal of NH3+NOX (CURRENTLY ZERO)

            p_Nemidat(MS,AACT,emmatN2O,"LossStor",ManuType) = SUM((ms_to_country(ms,country),atModel) $ (pact_to_atModel(aact,atModel) $
                                                                                        manuType_to_atModel(manuType,atModel)),
        *                                                     Loss factors from storage without cover (CURRENTLY ZERO)
                                                              FracEmStorage(country,atModel,emmatN2O)*
        *                                                                 percentage abatement relative to no cover
                                                              (1.-SUM(stt,ReducEmStorage(country,atModel,emmatN2O,stt)/100.*
        *                                                                 Shares of storage cover types
                                                                          FracToepStorage(country,atModel,stt)/100.)))*
        *                                                     Miterra loss factors for N2O are applied to the N after other gaseous losses
                                                              (1.-p_Nemidat(MS,AACT,"NH3","LossStor",ManuType)
                                                                 -p_Nemidat(MS,AACT,"NOX","LossStor",ManuType)) ;

        *   Loss factors for N2 from storage after removal of NH3+NOX+N20

            p_Nemidat(MS,AACT,emmatN2,"LossStor",ManuType) = SUM((ms_to_country(ms,country),atModel) $ (pact_to_atModel(aact,atModel) $
                                                                                       manuType_to_atModel(manuType,atModel)),
        *                                                     Loss factors from storage without cover
                                                              FracEmStorage(country,atModel,emmatN2)*
        *                                                                 percentage abatement relative to no cover
                                                              (1.-SUM(stt,ReducEmStorage(country,atModel,emmatN2,stt)/100.*
        *                                                                 Shares of storage cover types
                                                                          FracToepStorage(country,atModel,stt)/100.)))*
        *                                                     Miterra loss factors for N2 are applied to the N after other gaseous losses
                                                              (1.-p_Nemidat(MS,AACT,"NH3","LossStor",ManuType)
                                                                 -p_Nemidat(MS,AACT,"NOX","LossStor",ManuType)
                                                                 -p_Nemidat(MS,AACT,"N2O","LossStor",ManuType)) ;

    FracEmStorage is a fraction (not percent). FracToepStorage_: ammo_ch4.FracToepStorage's, from the control
    strategies before l. 545 cuts CS_high by SA (that cut comes after it in the file). p is changed in place over MS x
    AACT x ManuType. Departures from CAPRI: none."""
    ms, cs, y = S.MS, S.countries.get(S.MS, []), str(ScenYear)
    stts = {k[2] for k in FracToepStorage_}

    def cover(c, t, g):
        return 1. - sum(ReducEmStorage.get((c, t, g, s), 0.0) / 100. * FracToepStorage_.get((c, t, s), 0.0) / 100.
                        for s in stts)

    for act in S.AACT:
        for mt in S.manu_types:
            types = S.types(act, mt)
            for g in ("NH3", "NOX"):
                _set(p, (ms, act, g, "LOSSSTOR", mt),
                     sum(FracEmStorage.get((c, t, g), 0.0) * cover(c, t, g)
                         * (1. - ControlStrategies.get((c, t, "SA", y), 0.0) / 100. * (0.8 if g == "NH3" else 0.0))
                         for c in cs for t in types))
            nh3_nox = p.get((ms, act, "NH3", "LOSSSTOR", mt), 0.0) + p.get((ms, act, "NOX", "LOSSSTOR", mt), 0.0)
            _set(p, (ms, act, "N2O", "LOSSSTOR", mt),
                 sum(FracEmStorage.get((c, t, "N2O"), 0.0) * cover(c, t, "N2O") for c in cs for t in types)
                 * (1. - nh3_nox))
            _set(p, (ms, act, "N2", "LOSSSTOR", mt),
                 sum(FracEmStorage.get((c, t, "N2"), 0.0) * cover(c, t, "N2") for c in cs for t in types)
                 * (1. - nh3_nox - p.get((ms, act, "N2O", "LOSSSTOR", mt), 0.0)))
    ch4 = CH4.p_Nemidat_CH4_LossStor((ms,), S.AACT, S.ManuType, S.ms_to_country, S.pact_to_atModel,
                                     S.manuType_to_atModel, ReducEmStorage, FracToepStorage_)
    for act in S.AACT:
        for mt in S.manu_types:
            _set(p, (ms, act, "CH4", "LOSSSTOR", mt), ch4.get((ms, act, "CH4", "LOSSSTOR", mt), 0.0))


def p_Nemidat_Runoff_ManuType(p: dict, S: Sets, LEVL: dict, endoLeach: bool, rLFManure_: dict | None = None,
                              factRunStor: dict | None = None, fracStorType: dict | None = None,
                              FracToepStorage_: dict | None = None) -> None:
    r"""p_Nemidat(region, AACT, "N", "Runoff", ManuType): the runoff of manure N from housing and storage. %endoLeach%
    off: MITERRA's rLFManure of the unit's region(s) in percent, the member state's the mean of its units' non-zero
    values; on: the storage types' runoff factors weighted by their shares and the covers' shares, the units the
    member state's.

    CAPRI's GAMS (envind/ammo.gms l. 876-910):

        $iftheni %endoLeach% == on

             p_Nemidat(MS,AACT,"N","Runoff",ManuType) $ %DATA%(MS,AACT,"LEVL",%lY%)
               = SUM((ms_to_country(ms,country),atModel,stt,StorType) $ (pact_to_atModel(aact,atModel) $ manuType_to_atModel(manuType,atModel)),
        *                                                   Runoff factors from housing and storage
             factRunStor(ManuType,stt,StorType) / 100 * fracStorType(ms,ManuType,StorType) * FracToepStorage(country,atModel,stt)/100.);

             p_Nemidat(RU,AACT,"N","Runoff",ManuType) $ %DATA%(RU,AACT,"LEVL",%lY%)
               = SUM(map_rr(ms,ru),p_Nemidat(MS,AACT,"N","Runoff",ManuType));

        $else

        *   Loss factors for NO3 through runoff from housing and storage
            p_Nemidat(RU,AACT,"N","Runoff",ManuType) $ %DATA%(RU,AACT,"LEVL",%lY%)
               = SUM((rs_to_reg(RU,reg),atModel) $ (pact_to_atModel(aact,atModel) $
                                                                                     manuType_to_atModel(manuType,atModel)),
        *                                                   Runoff factors from housing and storage
                                                            MAX(0.,rLFManure(reg,atModel))/100);

            p_Nemidat(MS,AACT,"N","Runoff",ManuType)
               $ (  SUM((map_rr(MS,SRNUTS2),rs_to_reg(SRNUTS2,reg),pact_to_atModel(aact,atModel),manuType_to_atModel(manuType,atModel))
                       $ MAX(0.,rLFManure(reg,atModel)),1)
                 $  %DATA%(MS,AACT,"LEVL",%lY%))
               = SUM((map_rr(MS,SRNUTS2),rs_to_reg(SRNUTS2,reg),pact_to_atModel(aact,atModel),manuType_to_atModel(manuType,atModel)),
                      MAX(0.,rLFManure(reg,atModel)))/100
               / SUM((map_rr(MS,SRNUTS2),rs_to_reg(SRNUTS2,reg),pact_to_atModel(aact,atModel),manuType_to_atModel(manuType,atModel))
                      $ MAX(0.,rLFManure(reg,atModel)),1);
        $endif;

    p is changed in place. Departures from CAPRI: none."""
    ms = S.MS
    if endoLeach:
        stts = {k[2] for k in FracToepStorage_}
        for act in S.AACT:
            for mt in S.manu_types:
                if not LEVL.get((ms, act), 0.0):
                    continue
                _set(p, (ms, act, "N", "RUNOFF", mt),
                     sum(f / 100 * fracStorType.get((ms, mt, st), 0.0) * FracToepStorage_.get((c, t, s), 0.0) / 100.
                         for c in S.countries.get(ms, []) for t in S.types(act, mt) for s in stts
                         for (m2, s2, st), f in factRunStor.items() if m2 == mt and s2 == _u(s)))
        for act in S.AACT:
            for mt in S.manu_types:
                for ru in S.RU:
                    if LEVL.get((ru, act), 0.0):
                        _set(p, (ru, act, "N", "RUNOFF", mt),
                             sum(p.get((m, act, "N", "RUNOFF", mt), 0.0) for m in [S.MS] if ru in S.members_of.get(m, [])))
        return
    for act in S.AACT:
        for mt in S.manu_types:
            types = S.types(act, mt)
            for ru in S.RU:
                if LEVL.get((ru, act), 0.0):
                    _set(p, (ru, act, "N", "RUNOFF", mt),
                         sum(max(0., rLFManure_.get((reg, t), 0.0)) / 100 for reg in S.regs_of.get(ru, []) for t in types))
            vals = [max(0., rLFManure_.get((reg, t), 0.0)) for u in S.nuts2_of(ms) for reg in S.regs_of.get(u, [])
                    for t in types]
            count = sum(1 for v in vals if v)
            if count and LEVL.get((ms, act), 0.0):
                _set(p, (ms, act, "N", "RUNOFF", mt), sum(vals) / 100 / count)


def p_Nemidat_LossAppl(p: dict, S: Sets, FracEmAppl: dict, ReducEmAppl_: dict, FracToepAppl_: dict,
                       FracUseFert_: dict, EmFracFert: dict) -> None:
    r"""p_Nemidat(MS, AACT, matter, "LossAppl", ManuType): the losses at the manure's application of NH3 and NOX after
    the low emission techniques, of N2O after NH3 and NOX; p_Nemidat(MS, "NETF", matter, "LossAppl", "SURF") those of
    the mineral N, by the fertiliser types' shares.

    CAPRI's GAMS (envind/ammo.gms l. 912-958; the IPCC rescaling of l. 902-908 is off with %ammoLitRev% on):

        *   Loss factors for NH3+NOX from application after abatement measures
            p_Nemidat(MS,AACT,emmatNH3NOX,"LossAppl",ManuType) = SUM((ms_to_country(ms,country),atModel) $ (pact_to_atModel(aact,atModel) $
                                                                                           manuType_to_atModel(manuType,atModel)),
        *                                                     Loss factors from application to surface (normal case)
                                                              FracEmAppl(country,atModel,emmatNH3NOX)*
        *                                                                 percentage abatement relative to surface
                                                              (1.-SUM(ta,ReducEmAppl(country,atModel,emmatNH3NOX,ta)*
        *                                                                 Shares of Application types
                                                                          FracToepAppl(country,atModel,ta))));
        *
        *   Loss factors for N2O from application after abatement measures apply after removal of NH3+NOX
            p_Nemidat(MS,AACT,emmatN2O,"LossAppl",ManuType) = SUM((ms_to_country(ms,country),atModel) $ (pact_to_atModel(aact,atModel) $
                                                                                        manuType_to_atModel(manuType,atModel)),
        *                                                     Loss factors from application to surface
                                                              FracEmAppl(country,atModel,emmatN2O)*
        *                                                                 percentage abatement relative to normal
                                                              (1.-SUM(ta,ReducEmAppl(country,atModel,emmatN2O,ta)*
        *                                                                 Shares of Appl types
                                                                          FracToepAppl(country,atModel,ta))))*
        *                                                     Miterra loss factors for N2O are applied to the N after other gaseous losses
                                                              (1.-p_Nemidat(MS,AACT,"NH3","LossAppl",ManuType)
                                                                 -p_Nemidat(MS,AACT,"NOX","LossAppl",ManuType)) ;
        *
        *   Loss factors for application of anorganic fertiliser
            p_Nemidat(MS,"NETF",emmatNH3NOX,"LossAppl","SURF") = SUM(ms_to_country(ms,country),
        *                                                                 percentage use of fertiliser types (urea, other)
                                                                  sum(ft, FracUseFert(country,ft)
        *                                                                 Loss factors
                                                                         *EmfracFert(country,emmatNH3NOx,ft)));

        *   Loss factors for N2O from application of anorganic fertiliser apply after losses of NH3+NOX
        *   (NOTE: this differs from former treatment in gases.gms!)
            p_Nemidat(MS,"NETF",emmatN2O,"LossAppl","SURF") = SUM(ms_to_country(ms,country),
        *                                                                 percentage use of fertiliser types (urea, other)
                                                                  sum(ft, FracUseFert(country,ft)
        *                                                                 Loss factors
                                                                         *EmfracFert(country,emmatN2O,ft)))*
        *                                                      Miterra loss factors for N2O are applied to the N after other gaseous losses
                                                               (1.-p_Nemidat(MS,"NETF","NH3","LossAppl","SURF")
                                                                  -p_Nemidat(MS,"NETF","NOX","LossAppl","SURF")) ;

    FracEmAppl and EmFracFert are fractions. p is changed in place. Departures from CAPRI: none."""
    ms, cs = S.MS, S.countries.get(S.MS, [])
    tas = {k[2] for k in FracToepAppl_}

    def techniques(c, t, g):
        return 1. - sum(ReducEmAppl_.get((c, t, g, ta), 0.0) * FracToepAppl_.get((c, t, ta), 0.0) for ta in tas)

    for act in S.AACT:
        for mt in S.manu_types:
            types = S.types(act, mt)
            for g in ("NH3", "NOX"):
                _set(p, (ms, act, g, "LOSSAPPL", mt),
                     sum(FracEmAppl.get((c, t, g), 0.0) * techniques(c, t, g) for c in cs for t in types))
            _set(p, (ms, act, "N2O", "LOSSAPPL", mt),
                 sum(FracEmAppl.get((c, t, "N2O"), 0.0) * techniques(c, t, "N2O") for c in cs for t in types)
                 * (1. - p.get((ms, act, "NH3", "LOSSAPPL", mt), 0.0) - p.get((ms, act, "NOX", "LOSSAPPL", mt), 0.0)))
    fts = {ft for (_c, ft) in FracUseFert_} | {ft for (_c, _g, ft) in EmFracFert}

    def mineral(g):
        return sum(FracUseFert_.get((c, ft), 0.0) * EmFracFert.get((c, g, ft), 0.0) for c in cs for ft in fts)

    for g in ("NH3", "NOX"):
        _set(p, (ms, "NETF", g, "LOSSAPPL", "SURF"), mineral(g))
    _set(p, (ms, "NETF", "N2O", "LOSSAPPL", "SURF"),
         mineral("N2O") * (1. - p.get((ms, "NETF", "NH3", "LOSSAPPL", "SURF"), 0.0)
                           - p.get((ms, "NETF", "NOX", "LOSSAPPL", "SURF"), 0.0)))


def p_Nemidat_TypeShare_MPACT(p: dict, S: Sets) -> None:
    r"""p_Nemidat(MS, MPACT, "N", "TypeShare", ManuType) of the activities without one: their data activity's (DCOL and
    DCOH get DCOW's, ...), for envind/ammo_scen_par.gms.

    CAPRI's GAMS (envind/ammo.gms l. 961-966):

        *   Typeshares are used in envind\ammo_scen_par.gms to reallocate the costs of ammonia measures
            p_NemiDat(MS,MPACT,"N","TypeShare",Manutype) $ ( SUM( DACT_TO_PACT(DACT,MPACT), p_NemiDat(MS,DACT,"N","TypeShare",Manutype))
                                                              $ (NOT p_NemiDat(MS,MPACT,"N","TypeShare",Manutype)))

                        = SUM( DACT_TO_PACT(DACT,MPACT), p_NemiDat(MS,DACT,"N","TypeShare",Manutype));

    p is changed in place. Departures from CAPRI: none."""
    ms = S.MS
    parents = _members((a, d) for d, a in S.DACT_TO_PACT)
    for act in S.MPACT:
        for mt in S.manu_types:
            v = sum(p.get((ms, d, "N", "TYPESHARE", mt), 0.0) for d in parents.get(act, []))
            if v and not p.get((ms, act, "N", "TYPESHARE", mt)):
                _set(p, (ms, act, "N", "TYPESHARE", mt), v)


def p_Nemidat_MACT(p: dict, S: Sets) -> None:
    r"""p_Nemidat(MS, MACT, ...) of the high and low yield activities: their data activity's, after p_emiLoss (so a
    later call of the file starts with them).

    CAPRI's GAMS (envind/ammo.gms l. 1143-1145):

        ****Mapping****
        * transfers numbers for DCOW, BULF, HEIF to the respective high and low yield activities (needed in gascoeff.gms and gases.gms)
          p_Nemidat(MS,MACT,allmat,NemiFact,ALLTYPE) = sum(DACT_TO_PACT(DACT,MACT),p_Nemidat(MS,DACT,allmat,NemiFact,ALLTYPE));

    The assignment covers the whole domain of MS x MACT: every factor of a split activity is its parent's. p is changed
    in place. Departures from CAPRI: none."""
    ms = S.MS
    parents = _members((a, d) for d, a in S.DACT_TO_PACT)
    for act in S.MACT:
        for k in [k for k in p if k[0] == ms and k[1] == act]:
            del p[k]
        for (r, a, g, f, s), v in list(p.items()):
            if r == ms and a in parents.get(act, []):
                key = (ms, act, g, f, s)
                _set(p, key, p.get(key, 0.0) + v)


# ----------------------------------------------------------------------------------------------------------------------
# C. p_emiLoss and p_nitrBalance (l. 969-1140) and the deletions (l. 1215-1220)
# ----------------------------------------------------------------------------------------------------------------------

def p_emiLoss_manure(e: dict, p: dict, S: Sets, LEVL: dict) -> None:
    r"""p_emiLoss of the manure, relative to the N excreted: at grazing, in housing, in storage (member state), the
    runoff from housing and storage, from the surface, the losses at application (units with the activity).

    CAPRI's GAMS (envind/ammo.gms l. 974-1065):

           p_emiLoss(MS,AACT,emmat_N,"Graz") =
                                                      p_Nemidat(MS,AACT,"N","TypeShare","Graz")
        *                                      --- Loss factor for grazing
                                                    * p_Nemidat(MS,AACT,emmat_N,"LossHous","Graz");
        *
           p_emiLoss(MS,AACT,emmat_N,"Hous") =  (1. - p_Nemidat(MS,AACT,"N","TypeShare","Graz")) *
                                      SUM(ManuType ,
                                                      p_Nemidat(MS,AACT,"N","TypeShare",ManuType)
                                                    * p_Nemidat(MS,AACT,emmat_N,"LossHous",ManuType));
        *
           p_emiLoss(MS,AACT,emmatNALL,"STOR") =    (1. - p_Nemidat(MS,AACT,"N","TypeShare","Graz")
                                                    - SUM(emmat_N, p_emiLoss(MS,AACT,emmat_N,"Hous")))
                                    * SUM(ManuType,   p_Nemidat(MS,AACT,"N","TypeShare",ManuType)
                                                    * p_Nemidat(MS,AACT,emmatNALL,"LossStor",ManuType));
        *
           p_emiLoss(RU,AACT,"N","RunHous") $ %DATA%(RU,AACT,"LEVL",%lY%)
                                         =   SUM(RU_MS(RU,MS),
                                                     (1. - p_Nemidat(MS,AACT,"N","TypeShare","Graz")
                                                    - SUM(emmat_N1, p_emiLoss(MS,AACT,emmat_N1,"Hous"))
                                                    - SUM(emmatNALL, p_emiLoss(MS,AACT,emmatNALL,"Stor")))
                                    * SUM(ManuType,   p_Nemidat(MS,AACT,"N","TypeShare",ManuType)
                                                    * p_Nemidat(RU,AACT,"N","Runoff",ManuType)));
        *
           p_emiLoss(RU,AACT,"N","RunSurf") $ %DATA%(RU,AACT,"LEVL",%lY%)
                                      =  SUM(RU_MS(RU,MS),
                                                     ( p_Nemidat(MS,AACT,"N","TypeShare","Graz")
                                                    *(1.- SUM(emmat_N1, p_emiLoss(MS,AACT,emmat_N1,"Graz")))
                                                    +(1. - p_Nemidat(MS,AACT,"N","TypeShare","Graz")
                                                    - SUM(emmatNall, p_emiLoss(MS,AACT,emmatNall,"Hous")
                                                                    +p_emiLoss(MS,AACT,emmatNall,"Stor") )
                                                    - p_emiLoss(RU,AACT,"N","RunHous"))))
                                                    * p_Nemidat(RU,AACT,"N","Runoff","Surf");
        *
           p_emiLoss(RU,AACT,emmat_N,"APPL") $ %DATA%(RU,AACT,"LEVL",%lY%)
              =     SUM(RU_MS(RU,MS),
                                                      (1. - p_Nemidat(MS,AACT,"N","TypeShare","Graz")
                                                    - SUM(emmatNall, p_emiLoss(MS,AACT,emmatNall,"Hous")
                                                                    +p_emiLoss(MS,AACT,emmatNall,"Stor") )
                                                    - p_emiLoss(RU,AACT,"N","RunHous")  )
                                                * (1. - p_Nemidat(RU,AACT,"N","Runoff","Surf"))
                                    * SUM(ManuType,   p_Nemidat(MS,AACT,"N","TypeShare",ManuType)
                                                    * p_Nemidat(MS,AACT,emmat_N,"LossAppl",ManuType)));

    (comments of the GAMS shortened). e (p_emiLoss) is changed in place; the grazing, housing and storage losses over
    MS x AACT, the others only for the units with the activity. Departures from CAPRI: none."""
    ms, mts = S.MS, S.manu_types
    emmat_N, emmatNall = ("N2O", "NOX", "NH3"), ("N2O", "NOX", "NH3", "N2")

    def P(*k):
        return p.get(k, 0.0)

    def E(*k):
        return e.get(k, 0.0)

    for act in S.AACT:
        tsg = P(ms, act, "N", "TYPESHARE", "GRAZ")
        for g in emmat_N:
            _set(e, (ms, act, g, "GRAZ"), tsg * P(ms, act, g, "LOSSHOUS", "GRAZ"))
        for g in emmat_N:
            _set(e, (ms, act, g, "HOUS"),
                 (1. - tsg) * sum(P(ms, act, "N", "TYPESHARE", mt) * P(ms, act, g, "LOSSHOUS", mt) for mt in mts))
        housed = 1. - tsg - sum(E(ms, act, g, "HOUS") for g in emmat_N)
        for g in emmatNall:
            _set(e, (ms, act, g, "STOR"),
                 housed * sum(P(ms, act, "N", "TYPESHARE", mt) * P(ms, act, g, "LOSSSTOR", mt) for mt in mts))
    for act in S.AACT:
        for ru in S.RU:
            if not LEVL.get((ru, act), 0.0):
                continue
            run_hous = sum((1. - P(m, act, "N", "TYPESHARE", "GRAZ") - sum(E(m, act, g, "HOUS") for g in emmat_N)
                            - sum(E(m, act, g, "STOR") for g in emmatNall))
                           * sum(P(m, act, "N", "TYPESHARE", mt) * P(ru, act, "N", "RUNOFF", mt) for mt in mts)
                           for m in S.ms_of_ru.get(ru, []))
            _set(e, (ru, act, "N", "RUNHOUS"), run_hous)
            _set(e, (ru, act, "N", "RUNSURF"),
                 sum(P(m, act, "N", "TYPESHARE", "GRAZ") * (1. - sum(E(m, act, g, "GRAZ") for g in emmat_N))
                     + (1. - P(m, act, "N", "TYPESHARE", "GRAZ")
                        - sum(E(m, act, g, "HOUS") + E(m, act, g, "STOR") for g in emmatNall)
                        - E(ru, act, "N", "RUNHOUS"))
                     for m in S.ms_of_ru.get(ru, []))
                 * P(ru, act, "N", "RUNOFF", "SURF"))
            for g in emmat_N:
                _set(e, (ru, act, g, "APPL"),
                     sum((1. - P(m, act, "N", "TYPESHARE", "GRAZ")
                          - sum(E(m, act, h, "HOUS") + E(m, act, h, "STOR") for h in emmatNall)
                          - E(ru, act, "N", "RUNHOUS"))
                         * (1. - P(ru, act, "N", "RUNOFF", "SURF"))
                         * sum(P(m, act, "N", "TYPESHARE", mt) * P(m, act, g, "LOSSAPPL", mt) for mt in mts)
                         for m in S.ms_of_ru.get(ru, [])))


def p_emiLoss_mineral(e: dict, p: dict, S: Sets) -> None:
    r"""p_emiLoss of the mineral N relative to the N applied: its gaseous losses (member state) and its runoff after
    them (units).

    CAPRI's GAMS (envind/ammo.gms l. 1067-1077):

           p_emiLoss(MS,"NETF",emmat_N,"GasTot") = p_Nemidat(MS,"NETF",emmat_N,"LossAppl","SURF");
        *
        *                       ----- runoff from application of mineral fertiliser are is immediately the total
        *                             (after gaseous losses to avoid double counting of losses)
        *
           p_emiLoss(RU,"NETF","N","RunTot") = (1. - SUM(RU_MS(RU,MS),
                                                                    SUM(emmat_N, p_emiLoss(MS,"NETF",emmat_N,"GasTot"))))
                                                   *  p_Nemidat(RU,"NETF","N","Runoff","Surf");

    e is changed in place. Departures from CAPRI: none."""
    ms = S.MS
    for g in ("N2O", "NOX", "NH3"):
        _set(e, (ms, "NETF", g, "GASTOT"), p.get((ms, "NETF", g, "LOSSAPPL", "SURF"), 0.0))
    for ru in S.RU:
        _set(e, (ru, "NETF", "N", "RUNTOT"),
             (1. - sum(e.get((m, "NETF", g, "GASTOT"), 0.0) for m in S.ms_of_ru.get(ru, []) for g in ("N2O", "NOX", "NH3")))
             * p.get((ru, "NETF", "N", "RUNOFF", "SURF"), 0.0))


def p_emiLoss_totals(e: dict, S: Sets, LEVL: dict, allmat, EMTYPE, EMIMAN) -> None:
    r"""p_emiLoss's completions and totals: the split activities' losses from their data activity where they have none,
    the units' gaseous losses from the member state's where they have none, the animals' total runoff and gaseous
    losses by matter, the N totals.

    CAPRI's GAMS (envind/ammo.gms l. 1080-1098):

           p_emiLoss(RS,SplitActs,allmat,EMTYPE) $ ( (NOT p_emiLoss(RS,SplitActs,allmat,EMTYPE)) $ %DATA%(RS,SplitActs,"LEVL",%lY%))
                        = SUM( DACT_TO_PACT(DACT,SplitActs), p_emiLoss(RS,DACT,allmat,EMTYPE));

           p_emiLoss(RU,COLS,emmatNall,EMTYPE) $ ( (NOT p_emiLoss(RU,COLS,emmatNall,EMTYPE)) $ (%DATA%(RU,COLS,"LEVL",%lY%) or sameas(COLS,"NETF")))
                        = SUM( RU_MS(RU,MS), p_emiLoss(MS,COLS,emmatNall,EMTYPE));
        *
        *                       ----- total runoff allocated to animals
        *
           p_emiLoss(RU,AACT,"N","RunTot") $ %DATA%(RU,AACT,"LEVL",%lY%)
             = p_emiLoss(RU,AACT,"N","RunHous") + p_emiLoss(RU,AACT,"N","RunSurf") ;
        *
           p_emiLoss(RU,AACT,emmatNall,"GasTot") $ %DATA%(RU,AACT,"LEVL",%lY%)
            = SUM(EMIMAN, p_emiLoss(RU,AACT,emmatNall,EMIMAN));
        *
        *                       ----- moving to the overall loss factor for use in supply_model:
        *
           p_emiLoss(RU,COLS,"N","GasTot")    $ ( %DATA%(RU,COLS,"LEVL",%lY%) OR SAMEAS(COLS,"NETF"))
                             = SUM(emmatNall, p_emiLoss(RU,COLS,emmatNall,"GasTot"));
        *
           p_emiLoss(RU,COLS,"N","GasRunTot") $ ( %DATA%(RU,COLS,"LEVL",%lY%) OR SAMEAS(COLS,"NETF"))
              = p_emiLoss(RU,COLS,"N","GasTot") + p_emiLoss(RU,COLS,"N","RunTot")  ;

    The completions run over the keys present (a 0 parent gives nothing); the COLS loops over the activities with a
    level and NETF (only those can hold a value). e is changed in place. Departures from CAPRI: none."""
    emmatNall = ("N2O", "NOX", "NH3", "N2")
    mats, types = [_u(m) for m in allmat], [_u(t) for t in EMTYPE]
    parents = _members((a, d) for d, a in S.DACT_TO_PACT)
    for r in S.RS:
        for act in S.SplitActs:
            if not LEVL.get((r, act), 0.0):
                continue
            for m in mats:
                for t in types:
                    if not e.get((r, act, m, t)):
                        _set(e, (r, act, m, t), sum(e.get((r, d, m, t), 0.0) for d in parents.get(act, [])))
    cols = sorted({a for (r, a) in LEVL if r in S.RU and LEVL[(r, a)]} | {"NETF"})
    for ru in S.RU:
        for col in cols:
            if not (LEVL.get((ru, col), 0.0) or col == "NETF"):
                continue
            for m in emmatNall:
                for t in types:
                    if not e.get((ru, col, m, t)):
                        _set(e, (ru, col, m, t), sum(e.get((ms, col, m, t), 0.0) for ms in S.ms_of_ru.get(ru, [])))
    for ru in S.RU:
        for act in S.AACT:
            if not LEVL.get((ru, act), 0.0):
                continue
            _set(e, (ru, act, "N", "RUNTOT"), e.get((ru, act, "N", "RUNHOUS"), 0.0) + e.get((ru, act, "N", "RUNSURF"), 0.0))
            for m in emmatNall:
                _set(e, (ru, act, m, "GASTOT"), sum(e.get((ru, act, m, _u(t)), 0.0) for t in EMIMAN))
    for ru in S.RU:
        for col in cols:
            if not (LEVL.get((ru, col), 0.0) or col == "NETF"):
                continue
            _set(e, (ru, col, "N", "GASTOT"), sum(e.get((ru, col, m, "GASTOT"), 0.0) for m in emmatNall))
            _set(e, (ru, col, "N", "GASRUNTOT"), e.get((ru, col, "N", "GASTOT"), 0.0) + e.get((ru, col, "N", "RUNTOT"), 0.0))


def p_nitrBalance(nb: dict, p: dict, S: Sets) -> None:
    r"""p_nitrBalance(RU, NemiFact): the fate of the N surplus to the soil, the shares leached, accumulated and
    denitrified, and the mineralisation (MITERRA's accumulation and mineralisation are no longer set, l. 664-669, so
    the leaching share is the leaching factor up to 1 and the rest is denitrified).

    CAPRI's GAMS (envind/ammo.gms l. 1100-1121):

           p_nitrBalance(RU,"Mineralis") = p_Nemidat(RU,"NITF","N","Mineralis","Surf") ;
        *
           p_nitrBalance(RU,"Leach") $ (p_Nemidat(RU,"NITF","N","Leach","Surf")+p_Nemidat(RU,"NITF","N","Accumul","Surf"))
                                          = MIN(p_Nemidat(RU,"NITF","N","Leach","Surf"),
                                                p_Nemidat(RU,"NITF","N","Leach","Surf")
                                              /(p_Nemidat(RU,"NITF","N","Leach","Surf")+p_Nemidat(RU,"NITF","N","Accumul","Surf"))) ;
        *
           p_nitrBalance(RU,"Accumul") $ (p_Nemidat(RU,"NITF","N","Leach","Surf")+p_Nemidat(RU,"NITF","N","Accumul","Surf"))
                                          = MIN(p_Nemidat(RU,"NITF","N","Accumul","Surf"),
                                                p_Nemidat(RU,"NITF","N","Accumul","Surf")
                                              /(p_Nemidat(RU,"NITF","N","Leach","Surf")+p_Nemidat(RU,"NITF","N","Accumul","Surf"))) ;
        *
           p_nitrBalance(RU,"Denitri") = 1. - p_nitrBalance(RU,"Leach") - p_nitrBalance(RU,"Accumul") ;

    nb {(RU, NEMIFACT): share} is changed in place. Departures from CAPRI: none."""
    out = nb
    for ru in S.RU:
        leach = p.get((ru, "NITF", "N", "LEACH", "SURF"), 0.0)
        acc = p.get((ru, "NITF", "N", "ACCUMUL", "SURF"), 0.0)
        _set(out, (ru, "MINERALIS"), p.get((ru, "NITF", "N", "MINERALIS", "SURF"), 0.0))
        if leach + acc:
            _set(out, (ru, "LEACH"), min(leach, leach / (leach + acc)))
            _set(out, (ru, "ACCUMUL"), min(acc, acc / (leach + acc)))
        _set(out, (ru, "DENITRI"), 1. - out.get((ru, "LEACH"), 0.0) - out.get((ru, "ACCUMUL"), 0.0))


def aggregates(e: dict, nb: dict, S: Sets, LEVL: dict) -> None:
    r"""p_emiLoss and p_nitrBalance of the regional aggregates (the member state where it is no unit, its NUTS 1
    regions): the simple mean of their units' non-zero losses where they have none, the mean of all their units'
    factors of the soil surplus.

    CAPRI's GAMS (envind/ammo.gms l. 1123-1139):

           option kill=RUNR;
           RUNR(RS) = YES;
           RUNR(RU) = NO;

           p_emiLoss(RUNR,COLS,allmat,EMTYPE) $ ( SUM(MAP_RR(RUNR,RU) $ p_emiLoss(RU,COLS,allmat,EMTYPE),1.)
                                                          $ (NOT p_emiLoss(RUNR,COLS,allmat,EMTYPE))
                                                          $ (%DATA%(RUNR,COLS,"LEVL",%lY%) or sameas(COLS,"NETF")))
                                          =   SUM(MAP_RR(RUNR,RU),  p_emiLoss(RU,COLS,allmat,EMTYPE))
                                          /   SUM(MAP_RR(RUNR,RU) $ p_emiLoss(RU,COLS,allmat,EMTYPE),1.);
        *
        *                       ----- PRELIMINARY: area weighted average to ensure coefficients for regional aggregates
        *
           p_nitrBalance(RUNR,NEMIFACT) $  (SUM(MAP_RR(RUNR,RU),1.) $ (NOT p_nitrBalance(RUNR,NEMIFACT) ))
                                =   SUM(MAP_RR(RUNR,RU),  p_nitrBalance(RU,NEMIFACT))/SUM(MAP_RR(RUNR,RU),1.);

    e and nb are changed in place. Departures from CAPRI: none."""
    ru_set = set(S.RU)
    runr = [r for r in S.RS if r not in ru_set]
    for agg in runr:
        units = [u for u in S.members_of.get(agg, []) if u in ru_set]
        if not units:
            continue
        keys = {(a, m, t) for (r, a, m, t) in e if r in units}
        for a, m, t in keys:
            if e.get((agg, a, m, t)) or not (LEVL.get((agg, a), 0.0) or a == "NETF"):
                continue
            vals = [e.get((u, a, m, t), 0.0) for u in units]
            n = sum(1 for v in vals if v)
            if n:
                _set(e, (agg, a, m, t), sum(vals) / n)
        for f in {f for (r, f) in nb if r in units}:
            if not nb.get((agg, f)):
                _set(nb, (agg, f), sum(nb.get((u, f), 0.0) for u in units) / len(units))


def deletions(e: dict, S: Sets, LEVL: dict) -> None:
    r"""The losses CAPRI deletes at the end: the units' animal losses without the animal, the data activities' and the
    other animals' everywhere.

    CAPRI's GAMS (envind/ammo.gms l. 1215-1220):

           p_emiLoss(RU,MAACT,allmat,EMTYPE) $ (NOT %DATA%(RU,MAACT,"LEVL",%lY%)) = 0;
           p_emiLoss(RS,AACT,allmat,EMTYPE)  $ DACT(AACT) = 0;
           p_emiLoss(RS,"OANI",allmat,EMTYPE)  = 0;

    e is changed in place. Departures from CAPRI: none."""
    ru_set, rs_set, maact, dact = set(S.RU), set(S.RS), set(S.MAACT), set(S.DACT)
    for k in list(e):
        r, a = k[0], k[1]
        if (r in ru_set and a in maact and not LEVL.get((r, a), 0.0)) or (r in rs_set and (a in dact or a == "OANI")):
            del e[k]


# ----------------------------------------------------------------------------------------------------------------------
# One call of the file
# ----------------------------------------------------------------------------------------------------------------------

def miterra_parameters(M: dict, S: Sets, ScenYear, endoLeach: bool) -> dict:
    r"""MITERRA's parameters as part A leaves them for parts B and C: rLFrest with CAPRI's fills and LFsoilRed, NVZpart,
    rLFManure, the scenario year's fertiliser shares and animal numbers, the measures' shares (housing, storage,
    biofiltration, application), the application techniques' reductions, the grazing factors at IPCC 2006.

    M: read_miterra_inputs(). Returns {name: table}. Departures from CAPRI: none."""
    rlf = rLFrest_corrections(M["rLFrest"])
    nvz = NVZpart(M["FracNVZNuts2"])
    rlf.update(rLFrest_LFsoilRed(rlf, M["rCorrND"], nvz, M["ScalarArray"].get("AFMATLFREST_", 0.0)))
    out = {"rLFrest": rlf, "NVZpart": nvz,
           "rLFManure": None if endoLeach else rLFManure(M["rLFManureND"], M["rLFManureBasis"], M["rCorrND"], nvz)}
    nn = p_miterraFillScenYear(M["NN_CorrFertFactDeviation"], ScenYear)
    out["bNumAniRAINS"] = p_miterraFillScenYear(M["bNumAniRAINS"], ScenYear)
    out["FracUseFert"] = FracUseFert(nn, ScenYear)
    cs = M["ControlStrategies"]
    out["FracToepHouse"] = CH4.FracToepHouse(cs, ScenYear)
    out["FracToepStorage"] = CH4.FracToepStorage(cs, ScenYear)
    out["FracToepBio"] = FracToepBio(cs, ScenYear)
    out["FracToepAppl"] = FracToepAppl(cs, ScenYear, S.ScenAppl)
    atmodels = {k[1] for k in M["FracEmAppl"]} | {k[1] for k in cs}
    out["ReducEmAppl"] = ReducEmAppl(M["ReducControlStrategies"], S.atModelMantype, atmodels, S.emmat_N)
    out["FracEmGrazing"] = FracEmGrazing_IPCC(M["FracEmGrazing"], S.atGrazingExtra, S.emmatN2O)
    return out


def ammo_call(M: dict, S: Sets, LEVL: dict, ScenYear, endoLeach: bool = False, p_Nemidat: dict | None = None,
              p_emiLoss: dict | None = None, p_nitrBalance_: dict | None = None) -> tuple:
    r"""One call of envind/ammo.gms (parts B and C and the deletions) for a member state's run, starting from the
    p_Nemidat, p_emiLoss and p_nitrBalance a previous call left (empty for a first call): returns (p_Nemidat,
    p_emiLoss, p_nitrBalance).

    LEVL: {(region, activity): level} of the run's DATA at "Y" after l. 645 (base_year_fert.DATA_DACT_LEVL). The order
    of the blocks is the file's. The fields of a previous call that this one does not write again stay, as in CAPRI:
    the split activities' factors that l. 1145 copied (p_Nemidat_MACT) and a member state's mean losses (aggregates).
    Departures from CAPRI: none in the blocks; the caller decides what the previous call was (base_year_ammo)."""
    A = miterra_parameters(M, S, ScenYear, endoLeach)
    p = dict(p_Nemidat or {})
    e = dict(p_emiLoss or {})
    nb = dict(p_nitrBalance_ or {})
    # l. 603-614 grazing share, l. 617-636 grazing losses
    p_Nemidat_TypeShare(p, S, M["RCEmissions"], A["bNumAniRAINS"], ScenYear)
    p_Nemidat_LossHous_Graz(p, S, A["FracEmGrazing"])
    # l. 647-663 runoff from the surface, l. 673-677 leaching
    p_Nemidat_Runoff_Surf(p, S, A["rLFrest"], LEVL)
    p_Nemidat_Leach(p, S, A["rLFrest"], endoLeach)
    # l. 740-752 biofiltration, l. 768-814 housing, l. 820-874 storage, l. 876-899 runoff, l. 912-958 application
    p_Nemidat_Biofilt(p, S, M["ReducBio"], A["FracToepBio"], S.emmat)
    p_Nemidat_LossHous(p, S, M["FracEmHouse"], M["ReducEmHouse"], M["ReducEmStorage"], A["FracToepHouse"],
                       A["FracToepStorage"])
    p_Nemidat_LossStor(p, S, M["FracEmStorage"], M["ReducEmStorage"], A["FracToepStorage"], M["ControlStrategies"],
                       ScenYear)
    p_Nemidat_Runoff_ManuType(p, S, LEVL, endoLeach, rLFManure_=A["rLFManure"], factRunStor=M.get("factRunStor"),
                              fracStorType=M.get("fracStorType"), FracToepStorage_=A["FracToepStorage"])
    p_Nemidat_LossAppl(p, S, M["FracEmAppl"], A["ReducEmAppl"], A["FracToepAppl"], A["FracUseFert"], M["EmFracFert"])
    p_Nemidat_TypeShare_MPACT(p, S)
    # part C
    p_emiLoss_manure(e, p, S, LEVL)
    p_emiLoss_mineral(e, p, S)
    p_emiLoss_totals(e, S, LEVL, S.allmat, S.EMTYPE, S.EMIMAN)
    p_nitrBalance(nb, p, S)
    aggregates(e, nb, S, LEVL)
    p_Nemidat_MACT(p, S)
    deletions(e, S, LEVL)
    return p, e, nb
