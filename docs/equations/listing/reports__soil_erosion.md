# reports/soil_erosion.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/reports/soil_erosion.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 12 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [112-115](#e1) | `p_Cmtillresfactor` | `capri_mod.environmental.equations.soil_erosion.p_Cmtillresfactor` | ported |
| [117-118](#e2) | `p_sCATC` | `capri_mod.environmental.equations.soil_erosion.p_sCATC` | ported |
| [120-121](#e3) | `p_Cmcovfactor` | `capri_mod.environmental.equations.soil_erosion.p_Cmcovfactor` | ported |
| [125-143](#e4) | `p_Cmfactor` | `capri_mod.environmental.equations.soil_erosion.p_Cmfactor_arab` | ported |
| [152-154](#e5) | `p_Cmfactor` | `capri_mod.environmental.equations.soil_erosion.p_Cmfactor_fallow` | ported |
| [160-166](#e6) | `p_Cfactor` | `capri_mod.environmental.equations.soil_erosion.p_soilEros_SLOS` | ported |
| [172-175](#e7) | `p_soilEros` | `capri_mod.environmental.equations.soil_erosion.p_soilEros_UAAR_SLOS` | ported |
| [345-346](#e8) | `p_soilEros` | `capri_mod.environmental.equations.soil_erosion.p_soilEros_GROF_SLOS` | ported |
| [354](#e9) | `DATA` | `capri_mod.environmental.equations.soil_erosion.DATA_EROSOI_SLOS` | ported |
| [358-361](#e10) | `DATA` | `capri_mod.environmental.equations.soil_erosion.DATA_NUTS0_UAAR_SLOS` | ported |
| [362-363](#e11) | `DATA` | `capri_mod.environmental.equations.soil_erosion.DATA_NUTS0_GROF_SLOS` | ported |
| [376-379](#e12) | `p_carbErosion` | `capri_mod.environmental.equations.soil_erosion.p_carbErosion` | ported |

<a id="e1"></a>
## p_Cmtillresfactor (l. 112-115)

CAPRI-MOD: `capri_mod/environmental/equations/soil_erosion.py`, `p_Cmtillresfactor`: p_Cmtillresfactor(SRNUTS2): the tillage and residues management factor of the region's arable crops.

```gams
p_Cmtillresfactor(SRNUTS2)= 1 ;

p_Cmtillresfactor(SRNUTS2) $(p_CmFactorsData(SRNUTS2,"Ctillage")> 0)
               = p_CmFactorsData(SRNUTS2,"Ctillage") * p_CmFactorsData(SRNUTS2,"Cresidues");
```

Departures from CAPRI: none.

<a id="e2"></a>
## p_sCATC (l. 117-118)

CAPRI-MOD: `capri_mod/environmental/equations/soil_erosion.py`, `p_sCATC`: p_sCATC(%2): the catch crops' share of the arable crops' area (0 without arable crops).

```gams
p_sCATC(%2) $ SUM(CFACTOR_ARAB, DATA(%2,CFACTOR_ARAB,"LEVL","%1"))
                = DATA(%2,"CATC","LEVL","%1") / SUM(CFACTOR_ARAB,DATA(%2,CFACTOR_ARAB,"LEVL","%1"));
```

Departures from CAPRI: none.

<a id="e3"></a>
## p_Cmcovfactor (l. 120-121)

CAPRI-MOD: `capri_mod/environmental/equations/soil_erosion.py`, `p_Cmcovfactor`: p_Cmcovfactor(SRNUTS2, MCACT): the catch crops' cover factor, 0.8 on the share covered, of the arable crops.

```gams
p_Cmcovfactor(SRNUTS2,MCACT) = 1;
p_Cmcovfactor(SRNUTS2,CFACTOR_ARAB) = 1 * (1 - p_sCATC(SRNUTS2)) + 0.8 * p_sCATC(SRNUTS2);
```

Departures from CAPRI: none.

<a id="e4"></a>
## p_Cmfactor (l. 125-143)

CAPRI-MOD: `capri_mod/environmental/equations/soil_erosion.py`, `p_Cmfactor_arab`: p_Cmfactor(SRNUTS2, CFACTOR_ARAB): the arable crops' management factor, the exogenous tillage and residues factor, or at the solution with the tillage options 1 - sum over the options of their erosion effect x share; with the buffer strips times 1 - sum over the classes and targets of their erosion effect x share / 2 (one strip serves both targets); with the landscape features times 1 - sum over the features of their erosion effect x share.

```gams
p_Cmfactor(SRNUTS2,MCACT) = 1;
p_Cmfactor(SRNUTS2,CFACTOR_ARAB) = p_Cmtillresfactor(SRNUTS2);
$iftheni %carbStep% == 2
$iftheni %ghgTechTill% == 1
p_Cmfactor(SRNUTS2,CFACTOR_ARAB) = 1 - sum(mitiTechTill,p_ghgMiti(SRNUTS2,"cropMiti",mitiTechTill,"othImpact","CO2ERO")
                                  * v_Miti.l(SRNUTS2,"cropMiti",mitiTechTill,"CO2SEQ"));
$endif;
* impacts of buffer strips and landscape elements should be checked with Maria and Panos (not in the original RUSLE equation)
$iftheni %ghgTechBuff% == 1
p_Cmfactor(SRNUTS2,CFACTOR_ARAB) = p_Cmfactor(SRNUTS2,CFACTOR_ARAB)
                                   * (1 - sum((mitiTechBuff,targNitr),p_ghgMiti(SRNUTS2,"cropMiti",mitiTechBuff,"othImpact","CO2ERO")
                                      * v_Miti.l(SRNUTS2,"cropMiti",mitiTechBuff,targNitr) / 2));
$endif;
$iftheni %ghgTechBiod% == 1
p_Cmfactor(SRNUTS2,CFACTOR_ARAB) = p_Cmfactor(SRNUTS2,CFACTOR_ARAB)
                                   * (1 - sum(mitiTechBiod,p_ghgMiti(SRNUTS2,"cropMiti",mitiTechBiod,"othImpact","CO2ERO")
                                      * v_Miti.l(SRNUTS2,"cropMiti",mitiTechBiod,"BioDiv")));
$endif;
$endif;
```

Departures from CAPRI: none.

<a id="e5"></a>
## p_Cmfactor (l. 152-154)

CAPRI-MOD: `capri_mod/environmental/equations/soil_erosion.py`, `p_Cmfactor_fallow`: p_Cmfactor(SRNUTS2, FALL / ISET / VSET): fallow's and set-aside's management factor, the summer cover's on the tillage, residues and cover factors, at least 0.2.

```gams
p_Cmfactor(SRNUTS2,"FALL") = max(0.2, p_Cmtillrescov(SRNUTS2) * p_Cmsummercover(srnuts2));
p_Cmfactor(SRNUTS2,"ISET") = max(0.2, p_Cmtillrescov(SRNUTS2) * p_Cmsummercover(srnuts2));
p_Cmfactor(SRNUTS2,"VSET") = max(0.2, p_Cmtillrescov(SRNUTS2) * p_Cmsummercover(srnuts2));
```

Departures from CAPRI: none.

<a id="e6"></a>
## p_Cfactor (l. 160-166)

CAPRI-MOD: `capri_mod/environmental/equations/soil_erosion.py`, `p_soilEros_SLOS`: p_soilEros(%2, MCACT, "SLOS", %1): a crop's soil loss, kg per ha and year, C = Cc x Cm (p_Cfactor, l. 160) times the catch crops' cover and R K LS P (the caller keeps the crops with a level).

```gams
p_Cfactor(%2,MCACT) = p_Ccfactor(%2,MCACT) * p_Cmfactor(%2,MCACT);


*******************************************************************************************************************************************************************************************

* Calculating soil erosion per crop

p_soilEros(%2,MCACT,"SLOS","%1") $data(%2,MCACT,"levl","%1")=
       p_Cfactor(%2,MCACT)* p_Cmcovfactor(%2,MCACT) * p_klsrp(%2,MCACT,"KLSRP")*1000;
```

Departures from CAPRI: none.

<a id="e7"></a>
## p_soilEros (l. 172-175)

CAPRI-MOD: `capri_mod/environmental/equations/soil_erosion.py`, `p_soilEros_UAAR_SLOS`: p_soilEros(%2, "UAAR", "SLOS", %1): the region's soil loss per ha, the level-weighted mean over the crops with a soil loss (0 without one).

```gams
p_soilEros(%2,"UAAR","SLOS","%1") $ sum(mcact $p_soilEros(%2,MCACT,"SLOS","%1"),data(%2,mcact,"levl","%1"))=
       sum(mcact,p_soilEros(%2,MCACT,"SLOS","%1")*data(%2,mcact,"levl","%1"))
         /sum(mcact $p_soilEros(%2,MCACT,"SLOS","%1"),data(%2,mcact,"levl","%1"));
```

Departures from CAPRI: none.

<a id="e8"></a>
## p_soilEros (l. 345-346)

CAPRI-MOD: `capri_mod/environmental/equations/soil_erosion.py`, `p_soilEros_GROF_SLOS`: p_soilEros(%2, "GROF", "SLOS", %1): the region's soil loss, 1000 t: the mean per ha on every crop's area (the crops without factors at the region's mean).

```gams
p_soilEros(%2,"GROF","SLOS","%1") $ sum(mcact,data(%2,mcact,"levl","%1"))=
            p_soilEros(%2,"UAAR","SLOS","%1")*sum(mcact,data(%2,mcact,"levl","%1")) *0.001;
```

Departures from CAPRI: none.

<a id="e9"></a>
## DATA (l. 354)

CAPRI-MOD: `capri_mod/environmental/equations/soil_erosion.py`, `DATA_EROSOI_SLOS`: DATA(%2, "EROSOI", "SLOS", %1): the sum of the crops' soil losses, 1000 t (the crops with factors only).

```gams
DATA(%2,"EROSOI","SLOS","%1") = sum(MCACT,DATA(%2,MCACT,"SLOS","%1")*DATA(%2,MCACT,"LEVL","%1"))*0.001;
```

Departures from CAPRI: none.

<a id="e10"></a>
## DATA (l. 358-361)

CAPRI-MOD: `capri_mod/environmental/equations/soil_erosion.py`, `DATA_NUTS0_UAAR_SLOS`: DATA(NUTS0, "UAAR", "SLOS", %1): a member state's soil loss per ha, its regions' level-weighted mean over the regions with one.

```gams
DATA(NUTS0,COLS,"SLOS","%1") $sum(map_rr(nuts0,%2) $DATA(%2,COLS,"SLOS","%1"),DATA(%2,COLS,"LEVL","%1"))
       = sum(map_rr(nuts0,%2),DATA(%2,COLS,"SLOS","%1")*DATA(%2,COLS,"LEVL","%1"))
         / sum(map_rr(nuts0,%2) $DATA(%2,COLS,"SLOS","%1"),DATA(%2,COLS,"LEVL","%1"));
```

Departures from CAPRI: none.

<a id="e11"></a>
## DATA (l. 362-363)

CAPRI-MOD: `capri_mod/environmental/equations/soil_erosion.py`, `DATA_NUTS0_GROF_SLOS`: DATA(NUTS0, "GROF", "SLOS", %1): a member state's soil loss, 1000 t: its mean per ha on its regions' crop area.

```gams
DATA(NUTS0,"GROF","SLOS","%1") =
       DATA(NUTS0,"UAAR","SLOS","%1")*sum((map_rr(nuts0,%2),MCACT),DATA(%2,MCACT,"LEVL","%1"))*0.001;
```

Departures from CAPRI: none.

<a id="e12"></a>
## p_carbErosion (l. 376-379)

CAPRI-MOD: `capri_mod/environmental/equations/soil_erosion.py`, `p_carbErosion`: p_carbErosion(%2): the carbon lost with the eroded soil, 1000 t C: the soil loss (t per ha) x 2% carbon on the arable crops, 4% on grassland (GRAE, GRAI). DATA(%2, "EROSOI", "CARB", %1) of the carbon balance (reports/calc_cbalance.gms l. 502).

```gams
p_carbErosion(%2) = sum(mcact,p_Cfactor(%2,MCACT)* p_Cmcovfactor(%2,MCACT)
                                   * p_klsrp(%2,MCACT,"klsrp")*data(%2,mcact,"levl","%1")
                                   * [0.02 $ ((not sameas(mcact,"grai")) and (not sameas(mcact,"grae")))
                                     +  0.04 $ (sameas(mcact,"grai") or sameas(mcact,"grae"))]);
```

Departures from CAPRI: none.
