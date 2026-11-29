r"""CAPRI's LULUCF coefficients (envind/calc_lulucf_carbon.gms, star 3.0): the per-hectare carbon parameters CAPMOD
derives from the LULUCF inputs before the simulation, which the supply model's LULUCF rows read (supply/
supply_model.gms l. 2647-3039; their fixed parts set by supply/set_miti_bounds.gms l. 755-784): the climate shares
p_sharClim and p_sharClimLuJRC, the land use shares p_landshare, the biomass stocks p_biomass, p_BioHisBur (the
biomass CO2 per hectare of the land use classes, forest management's, the forest correction factors, the burning and
the histosols' gases), the soil organic carbon p_soilCarbon and its stock change factors p_SOCfactor.

The inputs are the 8 symbols CAPMOD writes after the call (capmod.gms l. 592, 797: p_dataCrf, p_biomassJRC,
p_SOCfactorJRC, p_soilCarbonOrig, p_CN, p_shareOrganicSoil, p_emifacOrganicSoil, p_levlClimLuJRC; capri_data/
baselines/capri_greendeal_ref/1730/environment/lulucf_*_2030.csv, tools/build/build_lulucf_parameters.py), the land levels
DATA(rs, cols, "LEVL", t) and "BAS", the forest correction factors DATA(MSact, "CORF", CO2BIOfrom | CO2BIOto, t) and
CAPRI's sets (capri_data/codes/capri: luClass, luJRC, climzone, LUCpos, map_luClass_luJrc, map_ghgburn_crfCarbonBurn,
luClassMain, cropC_to_landAgg; tools/build/build_code_lists.py).

Calls: CAPMOD calls the file twice before the simulation, for the market model's regions (capmod.gms l. 588: MSact and
RS the market's regions, r_ragg the identity, DATA the calibration's levels) and for the supply model's regional units
(l. 794: MSact the member states, r_ragg the unit's member state); t has one element there, "Y" (calc_lulucf_carbon.gms
l. 258-259), so the functions here take the levels at t and drop t from the keys, and CAPRI's averages over the years
of t with a value (l. 207-209, 215-217, 564-567) are the value at t. p_calcLulucfForReport is 0 in both calls
(capmod.gms l. 397); the report call (reports/sol_simy.gms l. 1684-1696) and the totals p_emis(..., "total", ...) are
not here.

Labels: GAMS compares labels without case; the functions use the sets' spelling ("grslnd" is GRSLND, "anyclimzone" is
anyClimZone, "soc" is SOC, "DisaggJRC" is disaggJRC).

Assignment semantics: a GAMS assignment whose condition reads the assigned symbol is evaluated on the symbol's values
before the statement (checked: p_sharClimLuJRC's completion with any_lu, l. 51-52, reproduces the market regions'
values in sim_ini_21730 only so; capri_mod/tests/test_calc_lulucf_carbon.py).

Not ported, since the inputs hold their results: p_biomassJrc's completion from p_bioKindJRC (l. 113-152: the region
groups' FAO and IPCC default stocks, p_biomassOrig), p_SOCfactorJRC's from the management, catch crop and input factors
(l. 405-414), p_CN's from p_CN_orig (l. 538); CAPMOD writes the 8 symbols after the call, so they hold the completed
values. The CBM branches (l. 230, %CBM_no_litter%; l. 266-335, p_deltaFM, declared only in the agora and ecampa4 policy
files, not in the Green Deal step's).
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, Mapping, Tuple

from capri_mod.units import M_C, M_CO2, M_N2O, M_N2O_N

C_TO_CO2 = M_CO2 / M_C          # CAPRI's 44/12, C to CO2
N_TO_N2O = M_N2O / M_N2O_N      # CAPRI's 44/28, N2O-N to N2O


@dataclass(frozen=True)
class LulucfSets:
    """CAPRI's sets of the file (capri_data/codes/capri, tools/build/build_code_lists.py from sim_ini_21730)."""
    luClass: Tuple[str, ...]
    luJRC: Tuple[str, ...]
    CLIMZONE: Tuple[str, ...]
    LUCpos: Tuple[str, ...]
    luClassMain: Tuple[str, ...]
    crfCarbonBurn: Tuple[str, ...]
    map_luClass_luJrc: Tuple[Tuple[str, str, str], ...]
    map_ghgburn_crfCarbonBurn: Tuple[Tuple[str, str], ...]
    cropC_to_landAgg: Tuple[Tuple[str, str], ...]

    @classmethod
    def load(cls) -> "LulucfSets":
        from capri_mod.data.definitions import capri_pairs, capri_set
        return cls(capri_set("luClass"), capri_set("luJRC"), capri_set("climzone"), capri_set("LUCpos"),
                   capri_set("luClassMain"), capri_set("crfCarbonBurn"), capri_pairs("map_luClass_luJrc"),
                   capri_pairs("map_ghgburn_crfCarbonBurn"), capri_pairs("cropC_to_landAgg"))

    def disagg(self, luClass):
        """map_luClass_luJrc(luClass, luJRC, "disaggJRC"): the JRC classes of an IPCC class."""
        return tuple(j for c, j, lv in self.map_luClass_luJrc if c == luClass and lv == "disaggJRC")


def _g(d, k):
    return float(d.get(k, 0.0) or 0.0)


def p_sharClim(p_levlClimLuJRC, data_MSact, RS, r_ragg, sets: LulucfSets):
    r"""p_sharClim(rs, CLIMZONE, luClass): the climate zones' shares of an IPCC land use class, from JRC's areas of its
    JRC classes; a class without areas takes the shares of all land (any_lu) where its member state has the class
    (l. 28-38). data_MSact {(MSact, luClass): level at t}; r_ragg {rs: (MSact, ...)}. Returns {(rs, climzone, luClass):
    share}.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 28-38):

        p_sharClim(rs,CLIMZONE,luClass)$ sum(MSact,r_ragg(rs,MSact))
              =Sum(map_luClass_luJrc(luClass,luJRC,"disaggJRC"),p_levlClimLuJRC(rs,CLIMZONE,luJRC));

        * Complete missing areas with the sum of all in some climZone
        p_sharClim(rs,CLIMZONE,luClass) $ ( (not sum(climzone1, p_sharClim(rs,CLIMZONE1,luClass)))
                                                  $ sum((r_ragg(rs,MSact),t),data(MSact,luClass,"Levl",t)))
               = p_levlClimLuJRC(rs,CLIMZONE,"any_lu");
        * Only now transform areas into shares:
        p_sharClim(rs,CLIMZONE,luClass) $ sum(climZone1,p_sharClim(rs,CLIMZONE1,luClass))
               = p_sharClim(rs,CLIMZONE,luClass)
               / sum(climZone1,p_sharClim(rs,CLIMZONE1,luClass))

    Departures from CAPRI: none."""
    out = {}
    for rs in RS:
        if not r_ragg.get(rs):
            continue
        for cz in sets.CLIMZONE:
            for lc in sets.luClass:
                v = sum(_g(p_levlClimLuJRC, (rs, cz, j)) for j in sets.disagg(lc))
                if v:
                    out[(rs, cz, lc)] = v
    old = dict(out)
    for rs in RS:
        for lc in sets.luClass:
            if sum(_g(old, (rs, c1, lc)) for c1 in sets.CLIMZONE) or \
                    not sum(_g(data_MSact, (ms, lc)) for ms in r_ragg.get(rs, ())):
                continue
            for cz in sets.CLIMZONE:
                v = _g(p_levlClimLuJRC, (rs, cz, "any_lu"))
                if v:
                    out[(rs, cz, lc)] = v
                else:
                    out.pop((rs, cz, lc), None)
    return _shares(out, RS, sets.luClass, sets.CLIMZONE)


def _shares(x, RS, classes, CLIMZONE):
    """x(rs, CLIMZONE, cls) $ sum(climZone1, x(rs, climZone1, cls)) = x / sum(climZone1, x)."""
    out = dict(x)
    for rs in RS:
        for c in classes:
            s = sum(_g(x, (rs, c1, c)) for c1 in CLIMZONE)
            if s:
                for cz in CLIMZONE:
                    if (rs, cz, c) in out:
                        out[(rs, cz, c)] = x[(rs, cz, c)] / s
    return out


def p_sharClimLuJRC(p_levlClimLuJRC, RS, sets: LulucfSets):
    r"""p_sharClimLuJRC(rs, CLIMZONE, luJRC): the climate zones' shares of a JRC land use class, cropland_tot's those
    of cropland, a class without areas those of all land (l. 47-57). Returns {(rs, climzone, luJRC): share}.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 43-59):

        $iftheni.shar4 not declared p_sharClimLuJRC

        parameter p_sharClimLuJRC(*,climzone,*) "shares of climate zones for JRC landuse classes" ;

        p_sharClimLuJRC(rs,CLIMZONE,luJRC)=p_levlClimLuJRC(rs,CLIMZONE,luJRC);
        * As cropland_tot is not explicitly given but cropland_per is missing entirely, we assume cropland_tot=cropland here:
        p_sharClimLuJRC(rs,CLIMZONE,"cropland_tot")=p_levlClimLuJRC(rs,CLIMZONE,"cropland");
        * Complete missing areas with the sum of all in some climZone
        p_sharClimLuJRC(rs,CLIMZONE,LuJRC) $ ( (not sum(climzone1, p_sharClimLuJRC(rs,CLIMZONE1,LuJRC))) )
               = p_levlClimLuJRC(rs,CLIMZONE,"any_lu");
        * Only now transform areas into shares:
        p_sharClimLuJRC(rs,CLIMZONE,luJRC) $ sum(climZone1,p_sharClimLuJRC(rs,CLIMZONE1,luJRC))
               = p_sharClimLuJRC(rs,CLIMZONE,luJRC)
               / sum(climZone1,p_sharClimLuJRC(rs,CLIMZONE1,luJRC))
              ;

        $endif.shar4

    The block is compiled where p_sharClimLuJRC is not declared before (l. 43). supply/def_supply_model_par.gms l. 334
    declares it where %ghgAbatement% is on; sim_ini_21730 (a run with the option on: it holds p_ghgMiti) has the
    market regions' p_sharClimLuJRC, equal to this block's result from lulucf_parameter_mrk's p_levlClimLuJRC in every
    record (capri_mod/tests/test_calc_lulucf_carbon.py), so the block was compiled there. Departures from CAPRI:
    none."""
    out = {}
    for rs in RS:
        for cz in sets.CLIMZONE:
            for j in sets.luJRC:
                v = _g(p_levlClimLuJRC, (rs, cz, j))
                if v:
                    out[(rs, cz, j)] = v
            v = _g(p_levlClimLuJRC, (rs, cz, "cropland"))
            if v:
                out[(rs, cz, "cropland_tot")] = v
            else:
                out.pop((rs, cz, "cropland_tot"), None)
    old = dict(out)
    for rs in RS:
        for j in sets.luJRC:
            if sum(_g(old, (rs, c1, j)) for c1 in sets.CLIMZONE):
                continue
            for cz in sets.CLIMZONE:
                v = _g(p_levlClimLuJRC, (rs, cz, "any_lu"))
                if v:
                    out[(rs, cz, j)] = v
    return _shares(out, RS, sets.luJRC, sets.CLIMZONE)


def data_landUseAgg(data_t, RS, sets: LulucfSets):
    r"""DATA(rs, ARAC | FRUN | GRAS, "LEVL", t) where missing: the sum of their crops (l. 65-68). data_t {(rs, cols):
    level at t}. Returns the levels with them.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 65-68):

        data(rs,LandUseAgg,"Levl",t) $ ((not data(rs,LandUseAgg,"Levl",t)) $ (   sameas(landUseAgg,"ARAC")
                                                                              or sameas(landUseAgg,"FRUN")
                                                                              or sameas(landUseAgg,"GRAS")))
          = sum(CropC_to_landAgg(COLS,landUseAgg),data(rs,cols,"Levl",t))  ;

    Departures from CAPRI: none."""
    out = dict(data_t)
    for rs in RS:
        for agg in ("ARAC", "FRUN", "GRAS"):
            if not _g(data_t, (rs, agg)):
                v = sum(_g(data_t, (rs, c)) for c, a in sets.cropC_to_landAgg if a == agg)
                if v:
                    out[(rs, agg)] = v
    return out


def p_landshare(data_t, data_bas, p_levlClimLuJRC, RS, sets: LulucfSets, p_calcLulucfForReport=0):
    r"""p_landshare(rs, luJRC, climzone, t): grassland's and shrubland's shares of the grassland class (GRAS over
    GRSLND), annual and permanent crops' of cropland (ARAC and FRUN over their sum), the dense and the sparse forest's of
    the forest by climate zone (JRC's areas; l. 70-105). data_t, data_bas {(rs, cols): level at t, at BAS}. Returns
    {(rs, luJRC, climzone): share}.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 70-105):

        p_landshare(rs,"grassland","anyClimzone",t)$(data(rs,"grslnd", "Levl",t))
               = (data(rs,"GRAS", "Levl",t)/data(rs,"grslnd", "Levl",t)) $ (data(rs,"GRAS", "Levl",t) LT data(rs,"grslnd", "Levl",t))
                 + 1  $ (data(rs,"GRAS", "Levl",t) GT data(rs,"grslnd", "Levl",t));

        *      -- In first call of calc_lulucf_carbon in capmod (where p_calcLulucfForReport=0),
        *         we have still GRSLND.Y=GRSLND.BAS (while GRAS.Y=GRAS.TRD) => take BAS for share
        if(not p_calcLulucfForReport,
        p_landshare(rs,"grassland","anyClimzone",t) $ (data(rs,"grslnd", "Levl","bas") )
              = (data(rs,"GRAS", "Levl",t)/data(rs,"grslnd", "Levl",t)) $ (data(rs,"GRAS", "Levl",t) LT data(rs,"grslnd", "Levl",t))
                 + 1  $ (data(rs,"GRAS", "Levl",t) GT data(rs,"grslnd", "Levl",t));
        );

        p_landshare(rs,"shrubland","anyClimzone",t)
               = 1-p_landshare(rs,"grassland","anyClimzone",t);

        p_landshare(rs,"cropland","anyClimzone",t)$(data(rs,"ARAC", "Levl",t)+data(rs,"FRUN", "Levl",t))
               = data(rs,"ARAC", "Levl",t)/(data(rs,"ARAC", "Levl",t)+data(rs,"FRUN","Levl",t));
        p_landshare(rs,"cropland_per","anyClimzone",t)$(data(rs,"ARAC", "Levl",t)+data(rs,"FRUN", "Levl",t))
               = data(rs,"FRUN", "Levl",t)/(data(rs,"ARAC", "Levl",t)+data(rs,"FRUN","Levl",t));

        *  Formally also assign the (time invariant) shares for the two forest types to "year t" in order to use the same param
        p_landshare(rs,"forest_ab30",Climzone,t)
               $ ( (not p_landshare(rs,"forest_ab30",Climzone,t))
                 $ (p_levlClimLuJRC(rs,climzone,"forest_ab30")
                   +p_levlClimLuJRC(rs,climzone,"forest_be30")))
               =  p_levlClimLuJRC(rs,climzone,"forest_ab30")
               / (p_levlClimLuJRC(rs,climzone,"forest_ab30")
                 +p_levlClimLuJRC(rs,climzone,"forest_be30"));

        p_landshare(rs,"forest_be30",Climzone,t)
               $ ( (not p_landshare(rs,"forest_be30",Climzone,t))
                 $ (p_levlClimLuJRC(rs,climzone,"forest_ab30")
                   +p_levlClimLuJRC(rs,climzone,"forest_be30")))
              =  p_levlClimLuJRC(rs,climzone,"forest_be30")
              / (p_levlClimLuJRC(rs,climzone,"forest_ab30")
                +p_levlClimLuJRC(rs,climzone,"forest_be30"));

    GRAS equal to GRSLND gives a share of 0 (neither LT nor GT), as in CAPRI. Departures from CAPRI: none."""
    out = {}

    def gras_share(rs):
        g, s = _g(data_t, (rs, "GRAS")), _g(data_t, (rs, "GRSLND"))
        return (g / s if g < s else 0.0) + (1.0 if g > s else 0.0)

    for rs in RS:
        if _g(data_t, (rs, "GRSLND")):
            out[(rs, "grassland", "anyClimZone")] = gras_share(rs)
        if not p_calcLulucfForReport and _g(data_bas, (rs, "GRSLND")):
            out[(rs, "grassland", "anyClimZone")] = gras_share(rs)
        out[(rs, "shrubland", "anyClimZone")] = 1.0 - _g(out, (rs, "grassland", "anyClimZone"))
        a, f = _g(data_t, (rs, "ARAC")), _g(data_t, (rs, "FRUN"))
        if a + f:
            out[(rs, "cropland", "anyClimZone")] = a / (a + f)
            out[(rs, "cropland_per", "anyClimZone")] = f / (a + f)
        for cz in sets.CLIMZONE:
            ab, be = _g(p_levlClimLuJRC, (rs, cz, "forest_ab30")), _g(p_levlClimLuJRC, (rs, cz, "forest_be30"))
            if ab + be:
                out[(rs, "forest_ab30", cz)] = ab / (ab + be)
                out[(rs, "forest_be30", cz)] = be / (ab + be)
    return out


def p_biomass(p_biomassJrc, p_landshare, RS, sets: LulucfSets):
    r"""p_biomass(rs, luClass, climzone, t): the stock of biomass and litter in t C per ha of an IPCC class, that of its
    JRC classes, for grassland, cropland and forest weighted with the land use shares (l. 157-168). p_biomassJrc
    {(rs, luJRC, climzone): t C per ha}. Returns {(rs, luClass, climzone): t C per ha}.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 151-152, the completion the input holds, and l. 157-168):

        p_biomassJrc(rs,luJrc,climzone) $ (not p_biomassJrc(rs,luJrc,climzone))
        = p_bioKindJRC("biomass",RS,luJRC,CLIMZONE)+ p_bioKindJRC("litter",RS,luJRC,CLIMZONE);
        ...
        p_biomass(rs,luClass,climzone,t)=sum(map_luClass_luJrc(luClass,luJRC,"DisaggJRC"), p_biomassJrc(rs,luJrc,climzone));

        *weighing grslnd, crop and fore with some deeper disaggreated JRC land use classes to come to luclass
        p_biomass(rs,"grslnd",climzone,t)
          =        p_biomassJrc(rs,"grassland",climzone)   *p_landshare(RS,"grassland","anyclimzone",t)
                 + p_biomassJrc(rs,"shrubland",climzone)   *p_landshare(RS,"shrubland","anyclimzone",t) ;
        p_biomass(rs,"crop",climzone,t)
          =        p_biomassJrc(rs,"cropland",climzone)    *p_landshare(RS,"cropland","anyclimzone",t)
                 + p_biomassJrc(rs,"cropland_per",climzone)*p_landshare(RS,"cropland_per","anyclimzone",t) ;
        p_biomass(rs,"fore",climzone,t)
          =        p_biomassJrc(rs,"forest_ab30",climzone) *p_landshare(RS, "forest_ab30", climzone,t)
                 + p_biomassJrc(rs,"forest_be30",climzone) *p_landshare(RS, "forest_be30", climzone,t);

    Departures from CAPRI: none (l. 151-152: p_biomassJrc is the completed input)."""
    out = {}
    ls = lambda rs, j, cz="anyClimZone": _g(p_landshare, (rs, j, cz))
    bm = lambda rs, j, cz: _g(p_biomassJrc, (rs, j, cz))
    for rs in RS:
        for cz in sets.CLIMZONE:
            for lc in sets.luClass:
                v = sum(bm(rs, j, cz) for j in sets.disagg(lc))
                if v:
                    out[(rs, lc, cz)] = v
            out[(rs, "GRSLND", cz)] = bm(rs, "grassland", cz) * ls(rs, "grassland") + \
                bm(rs, "shrubland", cz) * ls(rs, "shrubland")
            out[(rs, "CROP", cz)] = bm(rs, "cropland", cz) * ls(rs, "cropland") + \
                bm(rs, "cropland_per", cz) * ls(rs, "cropland_per")
            out[(rs, "FORE", cz)] = bm(rs, "forest_ab30", cz) * ls(rs, "forest_ab30", cz) + \
                bm(rs, "forest_be30", cz) * ls(rs, "forest_be30", cz)
    return {k: v for k, v in out.items() if v}


def p_emis_CO2BIO_perUnit(p_biomass, p_sharClim, RS, sets: LulucfSets):
    r"""p_emis(rs, "CO2BIO", "perUnit", "IPCC", luClass, t): the biomass CO2 in t per ha of an IPCC class, its stock
    over the climate zones' shares x 44/12 (l. 179-182). Returns {(rs, luClass): t CO2 per ha}.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 179-182):

        p_emis (rs,"CO2BIO","perUnit","IPCC",luclass,t)
                 = sum(CLIMZONE,
                 p_biomass(rs, luClass, climzone,t) *
                 p_sharClim(rs,CLIMZONE,luclass)) *44/12 ;

    Departures from CAPRI: none."""
    out = {}
    for rs in RS:
        for lc in sets.luClass:
            v = sum(_g(p_biomass, (rs, lc, cz)) * _g(p_sharClim, (rs, cz, lc)) for cz in sets.CLIMZONE) * C_TO_CO2
            if v:
                out[(rs, lc)] = v
    return out


def p_BioHisBur_CO2BIO(p_emis_CO2BIO, RS, sets: LulucfSets):
    r"""p_BioHisBur(rs, "CO2BIO", luClass): the biomass CO2 per ha, the start of v_BioHisBur (fixed by
    set_miti_bounds.gms l. 760 except cropland's and grassland's; l. 207-209). Returns {(rs, "CO2BIO", luClass): t CO2
    per ha}.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 207-209):

        p_BioHisBur(rs,"CO2BIO",luclass) $(sum(t $p_emis(rs,"CO2BIO","perUnit","IPCC",luclass,t),1))
                  = sum(t, p_emis(rs,"CO2BIO","perUnit","IPCC",luclass,t))
                  / sum(t $p_emis(rs,"CO2BIO","perUnit","IPCC",luclass,t),1);

    With t one year the average is the value at t. Departures from CAPRI: none."""
    return {(rs, "CO2BIO", lc): p_emis_CO2BIO[(rs, lc)] for rs in RS for lc in sets.luClass if (rs, lc) in p_emis_CO2BIO}


def data_CORF_t(corf_coco2, MSact, crfLst):
    r"""DATA(MSact, "CORF", CO2BIOfrom | CO2BIOto, t) at the simulation year: COCO2's correction factors (DATA2,
    loaded at the CRF years, prep_lulucf_carbon.gms l. 58, 65-66) summed over crfLst and divided by card(crfLst), a year
    without a record counting 0 (l. 204-205). corf_coco2 {(MSact, row, year): factor} (capri_data/2017/
    environment/lulucf_corf_coco2.csv). Returns {(MSact, row): factor at t}.

    CAPRI's GAMS (envind/prep_lulucf_carbon.gms l. 58, l. 65-66 and l. 202-205):

        execute_load "%results_in%\coco\coco2_output.gdx" p_coco=DATA2;
        ...
        data(MSact,"CORF","CO2BIOto",crfYrs) $ (not data(MSact,"CORF","CO2BIOto",crfYrs) ) =p_coco(MSact,"coco2","CORF","CO2BIOto",crfYrs);
        data(MSact,"CORF","CO2BIOfrom",crfYrs) $ (not data(MSact,"CORF","CO2BIOfrom",crfYrs) ) =p_coco(MSact,"coco2","CORF","CO2BIOfrom",crfYrs);
        ...
        * Same problem for correction factor from coco2 => take data from crfLst:

         data(MSact,"CORF",rows,t) $ ((not data(MSact,"CORF",rows,t)) $ (sameas(rows,"Co2BioTo") or sameas(rows,"Co2BioFrom")))
           = sum(crfLst, data(MSact,"CORF",rows,crfLst) )/card(crfLst);

    COCO2 has no record at "Y", so the factor at t is always the average. The same statement for p_dataCrf (l.
    199-200) gives the "Y" values of lulucf_crf_data_2030.csv: of its 10,657 keys with values at "Y" and at CRF years,
    10,019 equal the sum over 2015-2019 divided by 5, the missing years as 0 (checked 28 November 2026); the other 638
    are all of BL, CY, Turkey and the Western Balkans, whose CRF data CAPRI composes or takes from other regions. COCO2's
    factors have the years 2015-2018 only, so the factor at t is 4/5 of the yearly value (a point for the project
    lead; CAPRI's rule kept). Departures from CAPRI: none."""
    out = {}
    for ms in MSact:
        for row in ("CO2BIOfrom", "CO2BIOto"):
            v = sum(_g(corf_coco2, (ms, row, y)) for y in crfLst) / len(crfLst)
            if v:
                out[(ms, row)] = v
    return out


def p_BioHisBur_corf(data_CORF, RS, r_ragg):
    r"""p_BioHisBur(rs, "CO2BIOfrom" | "CO2BIOto", "corf"): the member state's correction factors of the biomass CO2
    of the transitions from and to forest (COCO2's CORF, prep_lulucf_carbon.gms l. 63-66, 204-205; l. 214-222).
    data_CORF {(MSact, "CO2BIOfrom" | "CO2BIOto"): factor at t}. Returns {(rs, row, "corf"): factor}.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 211-222):

        * In capmod, prep_lulucf_carbon has assigned the CORF from coco to position "Y" (because at that point t("y")=yes)
        * => only the first call of calc_lulucf_carbon could grab CORF(Y) (because then as well: t("y")=yes)
        * => For the second call in sol_simy, when t("$simy%")=yes, the following fall-back is needed:
        data(MSact,"CORF","CO2BIOfrom",t) $ (not data(MSact,"CORF","CO2BIOfrom",t)) = data(MSact,"CORF","CO2BIOfrom","y");
        p_BioHisBur(rs,"CO2BIOfrom","corf") $ sum((r_ragg(rs,MSact),t) $ data(MSact,"CORF","CO2BIOfrom",t),1)
                  = sum((r_ragg(rs,MSact),t),data(MSact,"CORF","CO2BIOfrom",t))
                  / sum((r_ragg(rs,MSact),t) $ data(MSact,"CORF","CO2BIOfrom",t),1);

        data(MSact,"CORF","CO2BIOto",t) $ (not data(MSact,"CORF","CO2BIOto",t)) = data(MSact,"CORF","CO2BIOto","y");
        p_BioHisBur(rs,"CO2BIOto","corf")  $ sum((r_ragg(rs,MSact),t) $ data(MSact,"CORF","CO2BIOto",t),1)
                  = sum((r_ragg(rs,MSact),t),data(MSact,"CORF","CO2BIOto",t))
                  / sum((r_ragg(rs,MSact),t) $ data(MSact,"CORF","CO2BIOto",t),1);

    With t = "Y" (capmod) the fall-back to "y" is the value itself and the average the value at t. Departures from
    CAPRI: none."""
    out = {}
    for rs in RS:
        for row in ("CO2BIOfrom", "CO2BIOto"):
            vals = [_g(data_CORF, (ms, row)) for ms in r_ragg.get(rs, ())]
            n = sum(1 for v in vals if v)
            if n:
                out[(rs, row, "corf")] = sum(vals) / n
    return out


def p_BioHisBur_FORFOR(p_dataCrf, RS, r_ragg, t="Y"):
    r"""p_BioHisBur(rs, "CO2BIO", "FORFOR"): forest management's CO2 per ha of forest remaining forest, the member
    state's UNFCCC CRF factors (gain, loss, dead organic matter) x 44/12 (l. 260-263). p_dataCrf {(MSact, cols, item,
    year): value}. Returns {(rs, "CO2BIO", "FORFOR"): t CO2 per ha}.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 258-263):

        * NOTE: the following p_BioHisBur(rs,"CO2BIO","FORFOR") is only used in capmod.gms. Set "t" has only one element in capmod,
        *       and for market model only data for some regions exist, Consequently, an average as safeguard is not necessary.
        p_BioHisBur(rs,"CO2BIO","FORFOR")
                 = sum((r_ragg(rs,MSact),t) , (p_dataCrf(MSact,"FORFOR","ef_bioGain",t)
                                              +p_dataCrf(MSact,"FORFOR","ef_bioLoss",t)
                                              +p_dataCrf(MSact,"FORFOR","ef_domNet",t))* 44/12);

    Departures from CAPRI: none (CAPRI assigns 0 where the member state has no factors; the result leaves the key
    out)."""
    out = {}
    for rs in RS:
        v = sum((_g(p_dataCrf, (ms, "FORFOR", "ef_bioGain", t)) + _g(p_dataCrf, (ms, "FORFOR", "ef_bioLoss", t))
                 + _g(p_dataCrf, (ms, "FORFOR", "ef_domNet", t))) * C_TO_CO2 for ms in r_ragg.get(rs, ()))
        if v:
            out[(rs, "CO2BIO", "FORFOR")] = v
    return out


def p_soilCarbon_luClass(p_soilCarbonOrig, RS, sets: LulucfSets):
    r"""p_soilCarbon(rs, climzone, cols, "area" | "SOC", t): the mineral soils' areas of the IPCC classes and of GRAS
    and SHRU (grassland, shrubland) and their soil organic carbon per ha, area-weighted over the JRC classes (l.
    360-384). p_soilCarbonOrig {(rs, climzone, luJRC, "area" | "SOC"): value}. Returns {(rs, climzone, cols, item):
    value}.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 355-384):

        p_soilCarbon(rs,climzone,crfCols,soil_item,t) $ ( (not p_soilCarbon(rs,climzone,crfCols,soil_item,t))
                                                        $ p_soilCarbon(rs,climzone,crfCols,soil_item,"Y"))
        =p_soilCarbon(rs,climzone,crfCols,soil_item,"Y");

        * This will assign the area  of "cropland" to "CROP", as "cropland_per" is empty on p_soilCarbonOrig
        p_soilCarbon(rs,climzone,luClass,"area",t) $ (not p_soilCarbon(rs,climzone,luClass,"area",t))
        =Sum(map_luClass_luJrc(luClass,luJrc,"disaggJRC"),p_soilCarbonOrig(rs,climzone,luJRC,"area"));

        * Useful to explicitly assign GRAS and SHRU for later reaggregation
        p_soilCarbon(rs,climzone,"GRAS","area",t) $ (not p_soilCarbon(rs,climzone,"GRAS","area",t))
        =p_soilCarbonOrig(rs,climzone,"grassland","area");
        p_soilCarbon(rs,climzone,"SHRU","area",t) $ (not p_soilCarbon(rs,climzone,"SHRU","area",t))
        =p_soilCarbonOrig(rs,climzone,"shrubland","area");

        * This should do an aggregation to luClass from disaggregate information
        p_soilCarbon(rs,climzone,luClass,"soc",t)
         $ ((not p_soilCarbon(rs,climzone,luClass,"soc",t)) $ p_soilCarbon(rs,climzone,luClass,"area",t))
         = Sum(map_luClass_luJrc(luClass,luJrc,"disaggJRC"),
                p_soilCarbonOrig(rs,climzone,luJRC,"soc")*p_soilCarbonOrig(rs,climzone,luJRC,"area"))
         / p_soilCarbon(rs,climzone,luClass,"area",t);

        * Useful to explicitly assign GRAS and SHRU for later reaggregation (below and in supply_model)
        p_soilCarbon(rs,climzone,"GRAS","soc",t)
         $ ((not p_soilCarbon(rs,climzone,"GRAS","soc",t)) $ p_soilCarbon(rs,climzone,"GRAS","area",t))
         = p_soilCarbonOrig(rs,climzone,"grassland","soc")*p_soilCarbonOrig(rs,climzone,"grassland","area")
         / p_soilCarbon(rs,climzone,"GRAS","area",t);
        p_soilCarbon(rs,climzone,"SHRU","soc",t)
         $ ((not p_soilCarbon(rs,climzone,"SHRU","soc",t)) $ p_soilCarbon(rs,climzone,"SHRU","area",t))
         = p_soilCarbonOrig(rs,climzone,"shrubland","soc")*p_soilCarbonOrig(rs,climzone,"shrubland","area")
         / p_soilCarbon(rs,climzone,"SHRU","area",t);

    p_soilCarbon is empty before the statements (l. 353) and t is "Y", so l. 355-357 assign nothing. Departures from
    CAPRI: none."""
    orig = lambda rs, cz, j, it: _g(p_soilCarbonOrig, (rs, cz, j, it))
    out = {}
    for rs in RS:
        for cz in sets.CLIMZONE:
            for lc in sets.luClass:
                a = sum(orig(rs, cz, j, "area") for j in sets.disagg(lc))
                if a:
                    out[(rs, cz, lc, "area")] = a
            for cls, j in (("GRAS", "grassland"), ("SHRU", "shrubland")):
                a = orig(rs, cz, j, "area")
                if a:
                    out[(rs, cz, cls, "area")] = a
            for lc in sets.luClass:
                a = _g(out, (rs, cz, lc, "area"))
                if a:
                    v = sum(orig(rs, cz, j, "SOC") * orig(rs, cz, j, "area") for j in sets.disagg(lc)) / a
                    if v:
                        out[(rs, cz, lc, "SOC")] = v
            for cls, j in (("GRAS", "grassland"), ("SHRU", "shrubland")):
                a = _g(out, (rs, cz, cls, "area"))
                if a:
                    v = orig(rs, cz, j, "SOC") * orig(rs, cz, j, "area") / a
                    if v:
                        out[(rs, cz, cls, "SOC")] = v
    return out


def p_soilCarbon_GRSLND(p_soilCarbon, p_landshare, RS, sets: LulucfSets):
    r"""p_soilCarbon(rs, climzone, "GRSLND", "SOC", t): grassland's soil organic carbon per ha, GRAS's and SHRU's
    weighted with the land use shares (l. 388-390). Returns p_soilCarbon with it.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 386-390):

        * Redo the aggregation to for grslnd, as p_landshare may have changed in scenario

        p_soilCarbon(rs,climzone,"GRSLND","soc",t)
        =  p_soilCarbon(rs,climzone,"GRAS","soc",t) * p_landshare(rs,"grassland","anyClimzone",t)
         + p_soilCarbon(rs,climzone,"SHRU","soc",t) * p_landshare(rs,"shrubland","anyClimzone",t) ;

    Departures from CAPRI: none."""
    out = dict(p_soilCarbon)
    for rs in RS:
        g, s = _g(p_landshare, (rs, "grassland", "anyClimZone")), _g(p_landshare, (rs, "shrubland", "anyClimZone"))
        for cz in sets.CLIMZONE:
            v = _g(p_soilCarbon, (rs, cz, "GRAS", "SOC")) * g + _g(p_soilCarbon, (rs, cz, "SHRU", "SOC")) * s
            if v:
                out[(rs, cz, "GRSLND", "SOC")] = v
            else:
                out.pop((rs, cz, "GRSLND", "SOC"), None)
    return out


def p_soilCarbon_climSh(p_soilCarbon, RS, sets: LulucfSets):
    r"""p_soilCarbon(rs, climzone, luClassMain, "climSh", t): the climate zones' shares of the mineral soil area of
    forest, cropland and grassland (l. 394-397). Returns p_soilCarbon with them.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 392-397):

        *-----climate shares for SOC data

        p_soilCarbon(rs,climzone,luClassMain,"climSh",t)
          $ sum(climzone1,p_soilCarbon(rs,climzone1,luClassMain,"area",t))
          = p_soilCarbon(rs,climzone,luClassMain,"area",t)
          / sum(climzone1,p_soilCarbon(rs,climzone1,luClassMain,"area",t));

    Departures from CAPRI: none."""
    out = dict(p_soilCarbon)
    for rs in RS:
        for lc in sets.luClassMain:
            s = sum(_g(p_soilCarbon, (rs, c1, lc, "area")) for c1 in sets.CLIMZONE)
            if s:
                for cz in sets.CLIMZONE:
                    v = _g(p_soilCarbon, (rs, cz, lc, "area")) / s
                    if v:
                        out[(rs, cz, lc, "climSh")] = v
    return out


def p_SOCfactor(p_SOCfactorJRC, p_landshare, RS, sets: LulucfSets):
    r"""p_SOCfactor(rs, luClass, climzone, t): the relative stock change factor of soil organic carbon of forest,
    cropland and grassland, JRC's factors of their classes weighted with the land use shares, x 44/12 (l. 420-443).
    p_SOCfactorJRC {(rs, climzone, luJRC): factor}. Returns {(rs, luClass, climzone): value}.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 405-406, the completion the input holds, and l. 420-443):

          p_SOCfactorJRC(rs,climzone,luJRC) $ (not p_SOCfactorJRC(rs,climzone,luJRC))
          = sum( r_ragg(rs,MSact),
        ...
         p_SOCfactor(rs,luclass,climzone,t) =
                              (   (
                                  p_SOCfactorJRC(rs,climzone,"forest_ab30")* p_landshare(rs,"forest_ab30",Climzone,t)
                                  +
                                  p_SOCfactorJRC(rs,climzone,"forest_be30")* p_landshare(rs,"forest_be30",Climzone,t)
                                 )  *44/12
                               )  $(sameas(luClass,"FORE"))
                          +

                              (  (
                                  p_SOCfactorJRC(rs,climzone,"cropland")    * p_landshare(rs,"cropland","anyClimzone",t)
                                  +
                                  p_SOCfactorJRC(rs,climzone,"cropland_per")* p_landshare(rs,"cropland_per","anyClimzone",t)
                                 )  *44/12
                                )  $(sameas(luClass,"CROP"))

                          +

                               ( (
                                   p_SOCfactorJRC(rs,climzone,"grassland")*  p_landshare(rs,"grassland","anyClimzone",t)
                                  +
                                   p_SOCfactorJRC(rs,climzone,"shrubland") * p_landshare(rs,"shrubland","anyClimzone",t)
                                )   *44/12
                                )  $(sameas(luClass,"GRSLND")) ;

    Departures from CAPRI: none (l. 405-414: p_SOCfactorJRC is the completed input)."""
    f = lambda rs, cz, j: _g(p_SOCfactorJRC, (rs, cz, j))
    ls = lambda rs, j, cz="anyClimZone": _g(p_landshare, (rs, j, cz))
    out = {}
    for rs in RS:
        for cz in sets.CLIMZONE:
            vals = {"FORE": f(rs, cz, "forest_ab30") * ls(rs, "forest_ab30", cz)
                    + f(rs, cz, "forest_be30") * ls(rs, "forest_be30", cz),
                    "CROP": f(rs, cz, "cropland") * ls(rs, "cropland") + f(rs, cz, "cropland_per") * ls(rs, "cropland_per"),
                    "GRSLND": f(rs, cz, "grassland") * ls(rs, "grassland") + f(rs, cz, "shrubland") * ls(rs, "shrubland")}
            for lc, v in vals.items():
                if v:
                    out[(rs, lc, cz)] = v * C_TO_CO2
    return out


def p_burn(p_dataCrf, MSact, sets: LulucfSets, t="Y"):
    r"""p_burn(MSact, lucpos, "burnshare" | crfCarbonBurn): the burnt share of a transition and the burning's gases
    per ha burnt, the member state's UNFCCC CRF data at t (l. 564-567). Returns {(MSact, lucpos, item): value}.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 562-567):

        parameter p_burn(rall,lucpos,*) "burnshare and burning coefficients without time dimension";
        alias(t,t1);
        p_burn(MSact,lucpos,"burnshare")  $sum(t1 $p_datacrf(MSact,Lucpos,"burnshare",t1),1)  =sum(t, p_datacrf(MSact,Lucpos,"burnshare",t))
                                                                                              /sum(t1 $p_datacrf(MSact,Lucpos,"burnshare",t1)  ,1);
        p_burn(MSact,lucpos,crfCarbonBurn)$sum(t1 $p_datacrf(MSact,Lucpos,crfCarbonBurn,t1),1)=sum(t, p_datacrf(MSact,Lucpos,crfCarbonBurn,t))
                                                                                              /sum(t1 $p_datacrf(MSact,Lucpos,crfCarbonBurn,t1),1);

    With t one year the average is the value at t. Departures from CAPRI: none."""
    out = {}
    for ms in MSact:
        for lp in sets.LUCpos:
            for it in ("burnshare",) + sets.crfCarbonBurn:
                v = _g(p_dataCrf, (ms, lp, it, t))
                if v:
                    out[(ms, lp, it)] = v
    return out


def p_BioHisBur_burning(p_burn, RS, r_ragg, sets: LulucfSets):
    r"""p_BioHisBur(rs, ghgburn, lucpos): the burning's CO2, CH4 and N2O per ha of a transition, the burnt share x the
    gas per ha burnt (l. 571-574). Returns {(rs, ghgburn, lucpos): t per ha}.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 569-574):

        * Mok: unclear if dollar statement is needed; has to be checked
        *p_BioHisBur(rs,ghgburn,lucpos) $(not p_BioHisBur(rs,ghgburn,lucpos)) =
        p_BioHisBur(rs,ghgburn,lucpos)=
                       sum((map_ghgburn_crfCarbonBurn(ghgburn,crfCarbonBurn),r_ragg(rs,MSact)),
                       p_burn(MSact,lucpos,"burnshare")
                     * p_burn(MSact,lucpos,crfCarbonBurn));

    Departures from CAPRI: none (CAPRI assigns 0 for the transitions without burning; the result leaves them out)."""
    out = {}
    for rs in RS:
        for g, cb in sets.map_ghgburn_crfCarbonBurn:
            for lp in sets.LUCpos:
                v = sum(_g(p_burn, (ms, lp, "burnshare")) * _g(p_burn, (ms, lp, cb)) for ms in r_ragg.get(rs, ()))
                if v:
                    out[(rs, g, lp)] = v
    return out


def p_BioHisBur_histosol(p_shareOrganicSoil, p_emifacOrganicSoil, p_sharClim, RS, sets: LulucfSets):
    r"""p_BioHisBur(rs, "N2OHIS", "INIWET") = 1, the drained share of grassland's organic soils, and p_BioHisBur(rs,
    CO2HIS | CH4HIS | N2OHIS, luClass): the drained organic soils' gases per ha of a class, its organic share x IPCC's
    factor per ha of organic soil (kg, x 0.001) over the climate zones' shares, x 44/12 for CO2HIS and CH4HIS, x 44/28
    for N2OHIS (l. 589-615). p_shareOrganicSoil {(rs, luClass): share}; p_emifacOrganicSoil {(luClass, climzone, gas):
    kg per ha}. Returns {(rs, item, cols): t per ha}.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 584-615):

        *_________ORGANIC SOIL (HISTOSOL)______________________________________________________________

        * Assumed drained share of grassland (implicitly assumed = 1 for cropland)
        *mok this factor should be taken from UNFCCC CRF Table 4(II) in future; in most countries which I checked the coefficient
        *of drained share on organic soil is 1; therefore we preliminary assume 1 here, too
        p_BioHisBur(rs,"n2ohis","iniwet") = 1;

        *------emissions from drained organic soil in t per ha (CO2HIS, CH4HIS, and N2OHIS) ----------------

        * CO2 t/ha => Part of LULUCF and Sector 4 in UNFCCC accounting, see e.g.EU UNFCCC report 2017, p 572
         p_BioHisBur(rs,"CO2HIS",luClass)
           = sum(climzone,
                   (1 + (p_BioHisBur(rs,"n2ohis","iniwet") -1 ) $ sameas(luClass,"grslnd"))
                 * p_shareOrganicSoil(RS,luClass)
                 * p_emifacOrganicSoil(luClass, CLIMZONE,"CO2") *0.001
                 * p_sharClim(rs,CLIMZONE,luClass))  * 44/12;

         p_BioHisBur(rs,"CH4HIS",luClass)
           = sum(climzone,
                   (1 + (p_BioHisBur(rs,"n2ohis","iniwet") -1 ) $ sameas(luClass,"grslnd"))
                 * p_shareOrganicSoil(RS,luClass)
                 * p_emifacOrganicSoil(luClass, CLIMZONE,"CH4") *0.001
                 * p_sharClim(rs,CLIMZONE,luClass))  * 44/12;

        * N2O t/ha => Part of agriculture and Sector 3 in UNFCCC accounting, see e.g.EU UNFCCC report 2017, p 734
        * NOTE: This coefficient will be passed on to gases.gms
         p_BioHisBur(rs,"N2OHIS",luClass)
           = sum(climzone,
                   (1 + (p_BioHisBur(rs,"n2ohis","iniwet") -1 ) $ sameas(luClass,"grslnd"))
                 * p_shareOrganicSoil(RS,luClass)
                 * p_emifacOrganicSoil(luClass, CLIMZONE,"N2O") *0.001
                 * p_sharClim(rs,CLIMZONE,luClass))  * 44/28;

    CH4HIS takes 44/12, CO2's ratio to C, as CAPRI writes it. A point for the project lead, not changed here: the
    factors are declared "in kg per ha" (envind/lulucf_carbon_decl.gms l. 473, from IPCC's 2013 Wetlands Supplement,
    chapter 2); if the CH4 factors are kg CH4 per ha, as that chapter's CH4 table gives them, 44/12 would not be their
    conversion. Departures from CAPRI: none."""
    iniwet = 1.0
    out = {(rs, "N2OHIS", "INIWET"): iniwet for rs in RS}
    for rs in RS:
        for lc in sets.luClass:
            fac = 1.0 + ((iniwet - 1.0) if lc == "GRSLND" else 0.0)
            sh = _g(p_shareOrganicSoil, (rs, lc))
            for item, gas, conv in (("CO2HIS", "CO2", C_TO_CO2), ("CH4HIS", "CH4", C_TO_CO2), ("N2OHIS", "N2O", N_TO_N2O)):
                v = sum(fac * sh * _g(p_emifacOrganicSoil, (lc, cz, gas)) * 0.001 * _g(p_sharClim, (rs, cz, lc))
                        for cz in sets.CLIMZONE) * conv
                if v:
                    out[(rs, item, lc)] = v
    return out


def calc_lulucf_carbon(inp: Mapping, RS: Iterable[str], MSact: Iterable[str], r_ragg: Mapping, sets: LulucfSets = None,
                       t: str = "Y", p_calcLulucfForReport: int = 0) -> Dict[str, dict]:
    """The file's statements in CAPRI's order for the regions RS (one call of capmod.gms l. 588 or 794). inp holds
    the 8 inputs (keys as in the functions above), data_t and data_bas {(region, cols): level} of the regions RS (in
    the report call, p_calcLulucfForReport = 1, data_t is the simulation's: reports/sol_simy.gms l. 1684-1700),
    data_MSact {(MSact, luClass): level} of the member states (in the market call the regions themselves: data_t) and
    data_CORF. Returns the derived parameters by CAPRI's name."""
    sets = sets or LulucfSets.load()
    RS, MSact = tuple(RS), tuple(MSact)
    d_t = data_landUseAgg(inp["data_t"], RS, sets)
    d_ms = data_landUseAgg(inp["data_MSact"], MSact, sets) if "data_MSact" in inp else d_t
    sh = p_sharClim(inp["p_levlClimLuJRC"], d_ms, RS, r_ragg, sets)
    shj = p_sharClimLuJRC(inp["p_levlClimLuJRC"], RS, sets)
    ls = p_landshare(d_t, inp["data_bas"], inp["p_levlClimLuJRC"], RS, sets, p_calcLulucfForReport)
    bm = p_biomass(inp["p_biomassJrc"], ls, RS, sets)
    e = p_emis_CO2BIO_perUnit(bm, sh, RS, sets)
    bhb = {}
    bhb.update(p_BioHisBur_CO2BIO(e, RS, sets))
    bhb.update(p_BioHisBur_corf(inp.get("data_CORF", {}), RS, r_ragg))
    bhb.update(p_BioHisBur_FORFOR(inp["p_dataCrf"], RS, r_ragg, t))
    sc = p_soilCarbon_climSh(p_soilCarbon_GRSLND(p_soilCarbon_luClass(inp["p_soilCarbonOrig"], RS, sets), ls, RS, sets),
                             RS, sets)
    socf = p_SOCfactor(inp["p_SOCfactorJRC"], ls, RS, sets)
    bhb.update(p_BioHisBur_burning(p_burn(inp["p_dataCrf"], MSact, sets, t), RS, r_ragg, sets))
    bhb.update(p_BioHisBur_histosol(inp["p_shareOrganicSoil"], inp["p_emifacOrganicSoil"], sh, RS, sets))
    return {"p_sharClim": sh, "p_sharClimLuJRC": shj, "p_landshare": ls, "p_biomass": bm, "p_emis_CO2BIO_perUnit": e,
            "p_BioHisBur": bhb, "p_soilCarbon": sc, "p_SOCfactor": socf}
