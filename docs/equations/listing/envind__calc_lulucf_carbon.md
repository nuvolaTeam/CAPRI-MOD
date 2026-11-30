# envind/calc_lulucf_carbon.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/envind/calc_lulucf_carbon.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 26 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [28-38](#e1) | `p_sharClim` | `capri_mod.environmental.equations.calc_lulucf_carbon.p_sharClim` | ported |
| [43-59](#e2) | `p_sharClimLuJRC` | `capri_mod.environmental.equations.calc_lulucf_carbon.p_sharClimLuJRC` | ported |
| [65-68](#e3) | `data` | `capri_mod.environmental.equations.calc_lulucf_carbon.data_landUseAgg` | ported |
| [70-105](#e4) | `p_landshare` | `capri_mod.environmental.equations.calc_lulucf_carbon.p_landshare` | ported |
| [151-152](#e5) | `p_biomassJrc` | `capri_mod.environmental.equations.calc_lulucf_carbon.p_biomass` | ported |
| [179-182](#e6) | `p_emis` | `capri_mod.environmental.equations.calc_lulucf_carbon.p_emis_CO2BIO_perUnit` | ported |
| [184-199](#e7) | `p_emis` | `capri_mod.environmental.equations.calc_lulucf_carbon_report.p_emis_CO2BIO_total_IPCC` | ported |
| [207-209](#e8) | `p_BioHisBur` | `capri_mod.environmental.equations.calc_lulucf_carbon.p_BioHisBur_CO2BIO` | ported |
| [211-222](#e9) | `data` | `capri_mod.environmental.equations.calc_lulucf_carbon.p_BioHisBur_corf` | ported |
| [232-253](#e10) | `p_emis` | `capri_mod.environmental.equations.calc_lulucf_carbon_report.p_emis_CO2BIO_total_CRF` | ported |
| [258-263](#e11) | `p_BioHisBur` | `capri_mod.environmental.equations.calc_lulucf_carbon.p_BioHisBur_FORFOR` | ported |
| [355-384](#e12) | `p_soilCarbon` | `capri_mod.environmental.equations.calc_lulucf_carbon.p_soilCarbon_luClass` | ported |
| [386-390](#e13) | `p_soilCarbon` | `capri_mod.environmental.equations.calc_lulucf_carbon.p_soilCarbon_GRSLND` | ported |
| [392-397](#e14) | `p_soilCarbon` | `capri_mod.environmental.equations.calc_lulucf_carbon.p_soilCarbon_climSh` | ported |
| [405-406](#e15) | `p_SOCfactorJRC` | `capri_mod.environmental.equations.calc_lulucf_carbon.p_SOCfactor` | ported |
| [461-526](#e16) | `p_emis` | `capri_mod.environmental.equations.calc_lulucf_carbon_report.p_emis_CO2SOI_total_IPCC` | ported |
| [540-542](#e17) | `p_emis` | `capri_mod.environmental.equations.calc_lulucf_carbon_report.p_emis_N2OSOI_total_IPCC` | ported |
| [562-567](#e18) | `p_burn` | `capri_mod.environmental.equations.calc_lulucf_carbon.p_burn` | ported |
| [569-574](#e19) | `p_BioHisBur` | `capri_mod.environmental.equations.calc_lulucf_carbon.p_BioHisBur_burning` | ported |
| [576-580](#e20) | `p_emis` | `capri_mod.environmental.equations.calc_lulucf_carbon_report.p_emis_burning_total_CRF` | ported |
| [584-615](#e21) | `p_BioHisBur` | `capri_mod.environmental.equations.calc_lulucf_carbon.p_BioHisBur_histosol` | ported |
| [618-630](#e22) | `p_emis` | `capri_mod.environmental.equations.calc_lulucf_carbon_report.p_emis_histosol_total_IPCC` | ported |
| [721-723](#e23) | `p_emis` | `capri_mod.environmental.equations.calc_lulucf_carbon_report.p_emis_perUnit` | ported |
| [740-764](#e24) | `p_dataInfoSource` | `capri_mod.environmental.equations.calc_lulucf_carbon_report.p_dataInfoSource_CAPRI` | ported |
| [770-772](#e25) | `p_dataInfoSource` | `capri_mod.environmental.equations.calc_lulucf_carbon_report.p_dataInfoSource_carbAgg` | ported |
| [776-777](#e26) | `p_dataInfoSource` | `capri_mod.environmental.equations.calc_lulucf_carbon_report.p_dataInfoSource_GROF` | ported |

<a id="e1"></a>
## p_sharClim (l. 28-38)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon.py`, `p_sharClim`: p_sharClim(rs, CLIMZONE, luClass): the climate zones' shares of an IPCC land use class, from JRC's areas of its JRC classes; a class without areas takes the shares of all land (any_lu) where its member state has the class (l. 28-38). data_MSact {(MSact, luClass): level at t}; r_ragg {rs: (MSact, ...)}. Returns {(rs, climzone, luClass): share}.

```gams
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
```

Departures from CAPRI: none.

<a id="e2"></a>
## p_sharClimLuJRC (l. 43-59)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon.py`, `p_sharClimLuJRC`: p_sharClimLuJRC(rs, CLIMZONE, luJRC): the climate zones' shares of a JRC land use class, cropland_tot's those of cropland, a class without areas those of all land (l. 47-57). Returns {(rs, climzone, luJRC): share}.

```gams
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
```

Departures from CAPRI: none.

<a id="e3"></a>
## data (l. 65-68)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon.py`, `data_landUseAgg`: DATA(rs, ARAC | FRUN | GRAS, "LEVL", t) where missing: the sum of their crops (l. 65-68). data_t {(rs, cols): level at t}. Returns the levels with them.

```gams
data(rs,LandUseAgg,"Levl",t) $ ((not data(rs,LandUseAgg,"Levl",t)) $ (   sameas(landUseAgg,"ARAC")
                                                                      or sameas(landUseAgg,"FRUN")
                                                                      or sameas(landUseAgg,"GRAS")))
  = sum(CropC_to_landAgg(COLS,landUseAgg),data(rs,cols,"Levl",t))  ;
```

Departures from CAPRI: none.

<a id="e4"></a>
## p_landshare (l. 70-105)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon.py`, `p_landshare`: p_landshare(rs, luJRC, climzone, t): grassland's and shrubland's shares of the grassland class (GRAS over GRSLND), annual and permanent crops' of cropland (ARAC and FRUN over their sum), the dense and the sparse forest's of the forest by climate zone (JRC's areas; l. 70-105). data_t, data_bas {(rs, cols): level at t, at BAS}. Returns {(rs, luJRC, climzone): share}.

```gams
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
```

Departures from CAPRI: none.

<a id="e5"></a>
## p_biomassJrc (l. 151-152)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon.py`, `p_biomass`: p_biomass(rs, luClass, climzone, t): the stock of biomass and litter in t C per ha of an IPCC class, that of its JRC classes, for grassland, cropland and forest weighted with the land use shares (l. 157-168). p_biomassJrc {(rs, luJRC, climzone): t C per ha}. Returns {(rs, luClass, climzone): t C per ha}.

```gams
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
```

Departures from CAPRI: none (l. 151-152: p_biomassJrc is the completed input).

<a id="e6"></a>
## p_emis (l. 179-182)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon.py`, `p_emis_CO2BIO_perUnit`: p_emis(rs, "CO2BIO", "perUnit", "IPCC", luClass, t): the biomass CO2 in t per ha of an IPCC class, its stock over the climate zones' shares x 44/12 (l. 179-182). Returns {(rs, luClass): t CO2 per ha}.

```gams
p_emis (rs,"CO2BIO","perUnit","IPCC",luclass,t)
         = sum(CLIMZONE,
         p_biomass(rs, luClass, climzone,t) *
         p_sharClim(rs,CLIMZONE,luclass)) *44/12 ;
```

Departures from CAPRI: none.

<a id="e7"></a>
## p_emis (l. 184-199)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon_report.py`, `p_emis_CO2BIO_total_IPCC`: p_emis(rs, CO2BIOfrom | CO2BIOto | CO2BIO, "total", "IPCC", luc, t): the biomass CO2 of a transition between two classes, the initial class's CO2 per ha released and the final class's taken up, x the transition's area (l. 187-199). p_emis_CO2BIO_perUnit {luClass: t CO2 per ha} of the region. Returns {(item, luc): Gg}.

```gams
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
```

Departures from CAPRI: none.

<a id="e8"></a>
## p_BioHisBur (l. 207-209)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon.py`, `p_BioHisBur_CO2BIO`: p_BioHisBur(rs, "CO2BIO", luClass): the biomass CO2 per ha, the start of v_BioHisBur (fixed by set_miti_bounds.gms l. 760 except cropland's and grassland's; l. 207-209). Returns {(rs, "CO2BIO", luClass): t CO2 per ha}.

```gams
p_BioHisBur(rs,"CO2BIO",luclass) $(sum(t $p_emis(rs,"CO2BIO","perUnit","IPCC",luclass,t),1))
          = sum(t, p_emis(rs,"CO2BIO","perUnit","IPCC",luclass,t))
          / sum(t $p_emis(rs,"CO2BIO","perUnit","IPCC",luclass,t),1);
```

Departures from CAPRI: none.

<a id="e9"></a>
## data (l. 211-222)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon.py`, `p_BioHisBur_corf`: p_BioHisBur(rs, "CO2BIOfrom" | "CO2BIOto", "corf"): the member state's correction factors of the biomass CO2 of the transitions from and to forest (COCO2's CORF, prep_lulucf_carbon.gms l. 63-66, 204-205; l. 214-222). data_CORF {(MSact, "CO2BIOfrom" | "CO2BIOto"): factor at t}. Returns {(rs, row, "corf"): factor}.

```gams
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
```

Departures from CAPRI: none.

<a id="e10"></a>
## p_emis (l. 232-253)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon_report.py`, `p_emis_CO2BIO_total_CRF`: p_emis(rs, CO2BIOfrom | CO2BIOto | CO2BIO, "total", "CRF", lucpos, t): the biomass CO2 from the member state's UNFCCC CRF factors x 44/12 x the area: a change's loss (from) and its gain and dead organic matter (to), a remaining class's net of the three (to) (l. 233-252). rs_ms: the region's member states (r_ragg). Returns {(item, lucpos): Gg}.

```gams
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
```

Departures from CAPRI: none.

<a id="e11"></a>
## p_BioHisBur (l. 258-263)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon.py`, `p_BioHisBur_FORFOR`: p_BioHisBur(rs, "CO2BIO", "FORFOR"): forest management's CO2 per ha of forest remaining forest, the member state's UNFCCC CRF factors (gain, loss, dead organic matter) x 44/12 (l. 260-263). p_dataCrf {(MSact, cols, item, year): value}. Returns {(rs, "CO2BIO", "FORFOR"): t CO2 per ha}.

```gams
* NOTE: the following p_BioHisBur(rs,"CO2BIO","FORFOR") is only used in capmod.gms. Set "t" has only one element in capmod,
*       and for market model only data for some regions exist, Consequently, an average as safeguard is not necessary.
p_BioHisBur(rs,"CO2BIO","FORFOR")
         = sum((r_ragg(rs,MSact),t) , (p_dataCrf(MSact,"FORFOR","ef_bioGain",t)
                                      +p_dataCrf(MSact,"FORFOR","ef_bioLoss",t)
                                      +p_dataCrf(MSact,"FORFOR","ef_domNet",t))* 44/12);
```

Departures from CAPRI: none (CAPRI assigns 0 where the member state has no factors; the result leaves the key out).

<a id="e12"></a>
## p_soilCarbon (l. 355-384)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon.py`, `p_soilCarbon_luClass`: p_soilCarbon(rs, climzone, cols, "area" | "SOC", t): the mineral soils' areas of the IPCC classes and of GRAS and SHRU (grassland, shrubland) and their soil organic carbon per ha, area-weighted over the JRC classes (l. 360-384). p_soilCarbonOrig {(rs, climzone, luJRC, "area" | "SOC"): value}. Returns {(rs, climzone, cols, item): value}.

```gams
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
```

Departures from CAPRI: none.

<a id="e13"></a>
## p_soilCarbon (l. 386-390)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon.py`, `p_soilCarbon_GRSLND`: p_soilCarbon(rs, climzone, "GRSLND", "SOC", t): grassland's soil organic carbon per ha, GRAS's and SHRU's weighted with the land use shares (l. 388-390). Returns p_soilCarbon with it.

```gams
* Redo the aggregation to for grslnd, as p_landshare may have changed in scenario

p_soilCarbon(rs,climzone,"GRSLND","soc",t)
=  p_soilCarbon(rs,climzone,"GRAS","soc",t) * p_landshare(rs,"grassland","anyClimzone",t)
 + p_soilCarbon(rs,climzone,"SHRU","soc",t) * p_landshare(rs,"shrubland","anyClimzone",t) ;
```

Departures from CAPRI: none.

<a id="e14"></a>
## p_soilCarbon (l. 392-397)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon.py`, `p_soilCarbon_climSh`: p_soilCarbon(rs, climzone, luClassMain, "climSh", t): the climate zones' shares of the mineral soil area of forest, cropland and grassland (l. 394-397). Returns p_soilCarbon with them.

```gams
*-----climate shares for SOC data

p_soilCarbon(rs,climzone,luClassMain,"climSh",t)
  $ sum(climzone1,p_soilCarbon(rs,climzone1,luClassMain,"area",t))
  = p_soilCarbon(rs,climzone,luClassMain,"area",t)
  / sum(climzone1,p_soilCarbon(rs,climzone1,luClassMain,"area",t));
```

Departures from CAPRI: none.

<a id="e15"></a>
## p_SOCfactorJRC (l. 405-406)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon.py`, `p_SOCfactor`: p_SOCfactor(rs, luClass, climzone, t): the relative stock change factor of soil organic carbon of forest, cropland and grassland, JRC's factors of their classes weighted with the land use shares, x 44/12 (l. 420-443). p_SOCfactorJRC {(rs, climzone, luJRC): factor}. Returns {(rs, luClass, climzone): value}.

```gams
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
```

Departures from CAPRI: none (l. 405-414: p_SOCfactorJRC is the completed input).

<a id="e16"></a>
## p_emis (l. 461-526)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon_report.py`, `p_emis_CO2SOI_total_IPCC`: p_emis(rs, "CO2SOI", "total", "IPCC", lucpos, t): the soil organic carbon CO2 of a transition (IPCC 2006 vol. 4 eq. 2.25): from forest, cropland or grassland its SOC x (its factor x 1 among them, x 1 to residual land, x 0.1 to artificial land, less the final class's factor among them) over its climate zones' area shares; from residual or artificial land to one of the three the final class's SOC x its factor (x 1, x 0.1) taken up; x the area (l. 461-526). p_soilCarbon {(climzone, cols, item)}, p_SOCfactor {(luClass, climzone)} of the region at t. Returns {lucpos: Gg}.

```gams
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
```

Departures from CAPRI: none.

<a id="e17"></a>
## p_emis (l. 540-542)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon_report.py`, `p_emis_N2OSOI_total_IPCC`: p_emis(rs, "N2OSOI", "total", "IPCC", lucpos, t): the N2O of the soil carbon lost, CO2SOI / the C:N ratio x 12/28 x 1% (l. 541-542), where the region has a C:N ratio. CO2SOI {lucpos: Gg}. Returns {lucpos: Gg}.

```gams
* N2O emissions in Gg
p_emis(rs,"N2OSOI","total","IPCC",lucpos,t) $ p_CN(rs)
  = p_emis(rs,"CO2SOI","total","IPCC",lucpos,t) / p_CN(rs) * 12/28 * 0.01;
```

Departures from CAPRI: none.

<a id="e18"></a>
## p_burn (l. 562-567)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon.py`, `p_burn`: p_burn(MSact, lucpos, "burnshare" | crfCarbonBurn): the burnt share of a transition and the burning's gases per ha burnt, the member state's UNFCCC CRF data at t (l. 564-567). Returns {(MSact, lucpos, item): value}.

```gams
parameter p_burn(rall,lucpos,*) "burnshare and burning coefficients without time dimension";
alias(t,t1);
p_burn(MSact,lucpos,"burnshare")  $sum(t1 $p_datacrf(MSact,Lucpos,"burnshare",t1),1)  =sum(t, p_datacrf(MSact,Lucpos,"burnshare",t))
                                                                                      /sum(t1 $p_datacrf(MSact,Lucpos,"burnshare",t1)  ,1);
p_burn(MSact,lucpos,crfCarbonBurn)$sum(t1 $p_datacrf(MSact,Lucpos,crfCarbonBurn,t1),1)=sum(t, p_datacrf(MSact,Lucpos,crfCarbonBurn,t))
                                                                                      /sum(t1 $p_datacrf(MSact,Lucpos,crfCarbonBurn,t1),1);
```

Departures from CAPRI: none.

<a id="e19"></a>
## p_BioHisBur (l. 569-574)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon.py`, `p_BioHisBur_burning`: p_BioHisBur(rs, ghgburn, lucpos): the burning's CO2, CH4 and N2O per ha of a transition, the burnt share x the gas per ha burnt (l. 571-574). Returns {(rs, ghgburn, lucpos): t per ha}.

```gams
* Mok: unclear if dollar statement is needed; has to be checked
*p_BioHisBur(rs,ghgburn,lucpos) $(not p_BioHisBur(rs,ghgburn,lucpos)) =
p_BioHisBur(rs,ghgburn,lucpos)=
               sum((map_ghgburn_crfCarbonBurn(ghgburn,crfCarbonBurn),r_ragg(rs,MSact)),
               p_burn(MSact,lucpos,"burnshare")
             * p_burn(MSact,lucpos,crfCarbonBurn));
```

Departures from CAPRI: none (CAPRI assigns 0 for the transitions without burning; the result leaves them out).

<a id="e20"></a>
## p_emis (l. 576-580)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon_report.py`, `p_emis_burning_total_CRF`: p_emis(rs, ghgburn, "total", "CRF", lucpos, t): the burning's CO2, CH4 and N2O, the transition's area x its gas per ha (l. 578-580). p_BioHisBur {(item, cols): t per ha} of the region. Returns {(gas, lucpos): Gg}.

```gams
*---------CO2BUR, CH4BUR, N2OBUR, total GHG emissions  in Gg=1000t

p_emis(rs,ghgburn,"total","CRF", lucpos,t)=
              data(rs,lucpos,"levl",t)
            * p_BioHisBur(rs,ghgburn,lucpos);
```

Departures from CAPRI: none.

<a id="e21"></a>
## p_BioHisBur (l. 584-615)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon.py`, `p_BioHisBur_histosol`: p_BioHisBur(rs, "N2OHIS", "INIWET") = 1, the drained share of grassland's organic soils, and p_BioHisBur(rs, CO2HIS | CH4HIS | N2OHIS, luClass): the drained organic soils' gases per ha of a class, its organic share x IPCC's factor per ha of organic soil (kg, x 0.001) over the climate zones' shares, x 44/12 for CO2HIS and CH4HIS, x 44/28 for N2OHIS (l. 589-615). p_shareOrganicSoil {(rs, luClass): share}; p_emifacOrganicSoil {(luClass, climzone, gas): kg per ha}. Returns {(rs, item, cols): t per ha}.

```gams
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
```

Departures from CAPRI: none.

<a id="e22"></a>
## p_emis (l. 618-630)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon_report.py`, `p_emis_histosol_total_IPCC`: p_emis(rs, CO2HIS | CH4HIS, "total", "IPCC", lucpos, t): the drained organic soils' CO2 and CH4 of the final class per ha (grassland's x GRAS's share of it) x the transition's area (l. 620-630), less the idled histosols' share (l. 664-677; %ghgAbatement% on). idle {CROP | GRSLND: v_Miti.l(iHisCr | IHISGR, fallow, N2OHIS) x (1 - QEmitt), where the option has a MaxShare}. Returns {(gas, lucpos): Gg}.

```gams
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
```

Departures from CAPRI: none.

<a id="e23"></a>
## p_emis (l. 721-723)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon_report.py`, `p_emis_perUnit`: p_emis(rs, gas, "perUnit", infoSrc, lucpos, t): a total over the transition's area, kg per ha (l. 721-723). total {(gas, lucpos): Gg}. Returns {(gas, lucpos): kg per ha} where the transition has an area.

```gams
p_emis(rs,ghgsOrAggs,"perUnit",infoSrc,lucpos,t) $ data(rs,lucpos,"levl",t)
  = p_emis(rs,ghgsOrAggs,"total",infoSrc,lucpos,t)
  / data(rs,lucpos,"levl",t)*1000;
```

Departures from CAPRI: none.

<a id="e24"></a>
## p_dataInfoSource (l. 740-764)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon_report.py`, `p_dataInfoSource_CAPRI`: p_dataInfoSource(rs, lucpos, gas, tot_unit, "CAPRI", t): the source CAPRI reports, IPCC's except forest management's biomass CO2 (CRF) and the burning (CRF), the transitions from forest's released biomass CO2 x the member state's correction factor corf and those to forest's taken up likewise (l. 740-764). ipcc, crf {(gas, lucpos): value} of one tot_unit; corf_from, corf_to: p_BioHisBur(rs, CO2BIOfrom | CO2BIOto, "corf"), 0 if none. Returns {(gas, lucpos): value}.

```gams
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
```

Departures from CAPRI: none.

<a id="e25"></a>
## p_dataInfoSource (l. 770-772)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon_report.py`, `p_dataInfoSource_carbAgg`: p_dataInfoSource(rs, LULUCpos, carbAgg, tot_unit, infoSrc, t): the carbon aggregates GLUC (the LULUCF gases) and GCO2 (their CO2) at the gases' global warming potentials (l. 770-772). Returns the cube with them.

```gams
p_dataInfoSource(rs,LULUCpos,carbAgg,tot_unit,infoSrc,t)
= SUM(carbAgg_TO_GHGS(carbAgg,ghgsLulucf), p_globWarmPot(ghgsLulucf)
 * p_dataInfoSource(rs,LULUCpos,ghgsLulucf,tot_unit,infoSrc,t) );
```

Departures from CAPRI: none.

<a id="e26"></a>
## p_dataInfoSource (l. 776-777)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon_report.py`, `p_dataInfoSource_GROF`: p_dataInfoSource(rs, "GROF", ghgsLulucfext, "total", infoSrc, t): the region's totals, the sums over the transitions (l. 776-777), Gg. Returns {gas: Gg}.

```gams
p_dataInfoSource(rs,"GROF",ghgsLulucfext,"total",infoSrc,t)
= SUM(LucPos, p_dataInfoSource(rs,LUCpos,ghgsLulucfext,"total",infoSrc,t));
```

Departures from CAPRI: none.
