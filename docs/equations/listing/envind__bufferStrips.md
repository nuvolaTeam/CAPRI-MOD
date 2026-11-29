# envind/bufferStrips.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/envind/bufferStrips.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 18 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [1571-1576](#e1) | `p_MinBuffer` | `capri_mod.supply.equations.buffer_strips.p_MinBuffer_ru` | ported |
| [1586-1587](#e2) | `p_nvzFrac` | `capri_mod.supply.equations.buffer_strips.p_nvzFrac` | ported |
| [1589-1591](#e3) | `p_slopeFrac` | `capri_mod.supply.equations.buffer_strips.p_slopeFrac` | ported |
| [1835-1836](#e4) | `p_waterTypeMeters` | `capri_mod.supply.equations.buffer_strips.p_waterTypeMeters_srnuts2` | ported |
| [1839-1840](#e5) | `p_waterTypeFrac` | `capri_mod.supply.equations.buffer_strips.p_waterTypeFrac` | ported |
| [1844-1855](#e6) | `p_liqsolFrac` | `capri_mod.supply.equations.buffer_strips.p_liqsolFrac` | ported |
| [1860-1866](#e7) | `p_avMinBuffer` | `capri_mod.supply.equations.buffer_strips.p_avMinBuffer` | ported |
| [1868-1874](#e8) | `p_bufflim` | `capri_mod.supply.equations.buffer_strips.p_bufflim` | ported |
| [1892-1896](#e9) | `p_ghgMiti` | `capri_mod.supply.equations.buffer_strips.othImpact_runoff` | ported |
| [1919-1922](#e10) | `p_ghgMiti` | `capri_mod.supply.equations.buffer_strips.othImpact_co2seq` | ported |
| [1925-1946](#e11) | `p_ghgMiti` | `capri_mod.supply.equations.buffer_strips.IniShare_buff` | ported |
| [2048-2049](#e12) | `p_ghgMiti` | `capri_mod.supply.equations.buffer_strips.othImpact_cropyld` | ported |
| [2088-2090](#e13) | `p_ghgMiti` | `capri_mod.supply.equations.buffer_strips.costParLin_buff` | ported |
| [2126-2129](#e14) | `p_ghgMiti` | `capri_mod.supply.equations.buffer_strips.MaxIncrease_buff` | ported |
| [2139-2218](#e15) | `p_ghgMiti` | `capri_mod.supply.equations.buffer_strips.relSubs_buff` | ported |
| [2226-2227](#e16) | `p_ghgMiti` | `capri_mod.supply.equations.buffer_strips.Subs_buff` | ported |
| [2316-2322](#e17) | `p_ghgMiti` | `capri_mod.supply.equations.buffer_strips.pmpParsqr_buff` | ported |
| [2327-2333](#e18) | `p_ghgMiti` | `capri_mod.supply.equations.buffer_strips.pmpParlin_buff` | ported |

<a id="e1"></a>
## p_MinBuffer (l. 1571-1576)

CAPRI-MOD: `capri_mod/supply/equations/buffer_strips.py`, `p_MinBuffer_ru`: p_MinBuffer(ru, waterType, nvzType, fertType, slopeType, "noTech"): the region's minimum widths (m), its own statements', else its member state's, else (by slope) the slope class below 12%. own, national: {(waterType, nvzType, fertType, slopeType): m} of the region and of its member state (map_rr(nuts0, ru)); a key without a value or with 0 is missing (GAMS stores no zeros).

```gams
p_MinBuffer(ru,waterType,nvzType,fertType,slopeType,techType) $ (not p_MinBuffer(ru,waterType,nvzType,fertType,slopeType,techType))
   = sum(map_rr(nuts0,ru),p_MinBuffer(nuts0,waterType,nvzType,fertType,slopeType,techType));

* in case buffer strips are not differentiated by slope we use the values from the slope class below 10%
p_MinBuffer(ru,waterType,nvzType,fertType,slopeType,techType) $ (not p_MinBuffer(ru,waterType,nvzType,fertType,slopeType,techType))
   = p_MinBuffer(ru,waterType,nvzType,fertType,"bel12",techType);
```

Departures from CAPRI: none.

<a id="e2"></a>
## p_nvzFrac (l. 1586-1587)

CAPRI-MOD: `capri_mod/supply/equations/buffer_strips.py`, `p_nvzFrac`: p_nvzFrac(RU, nvzType): the share of the region's area in and outside the nitrate vulnerable zones. p_nvz {(nvzType, LUType): 1000 ha} (dat/envind/nvz.gdx p_nvzArea).

```gams
p_nvzFrac(RU,nvzType) $ sum((LUType,nvzType1),p_nvz(RU,nvzType1,LUType))
   = sum(LUType,p_nvz(RU,nvzType,LUType)) / sum((LUType,nvzType1),p_nvz(RU,nvzType1,LUType));
```

Departures from CAPRI: none.

<a id="e3"></a>
## p_slopeFrac (l. 1589-1591)

CAPRI-MOD: `capri_mod/supply/equations/buffer_strips.py`, `p_slopeFrac`: p_slopeFrac(RU, nvzType, slopeType): the shares of the slope classes in and outside the zones, area-weighted over the land uses. p_slopeShares {(nvzType, LUType, slopeType): share} (nvz.gdx p_slopeTypes).

```gams
p_slopeFrac(RU,nvzType,slopeType) $ sum(LUType,p_nvz(RU,nvzType,LUType))
   = sum(LUType, p_slopeShares(RU,nvzType,LUType,slopeType) * p_nvz(RU,nvzType,LUType))
   / sum(LUType,p_nvz(RU,nvzType,LUType));
```

Departures from CAPRI: none.

<a id="e4"></a>
## p_waterTypeMeters (l. 1835-1836)

CAPRI-MOD: `capri_mod/supply/equations/buffer_strips.py`, `p_waterTypeMeters_srnuts2`: p_waterTypeMeters(srnuts2, waterType): the metres of water course and of stagnant water per ha of UAA (dat/envind/waterMetersPerHa.gdx p_waterTMeters), with CAPRI's defaults for a NUTS 2 region without a value.

```gams
p_waterTypeMeters(srnuts2,"waterCourse") $ (not p_waterTypeMeters(srnuts2,"waterCourse")) = 10;
p_waterTypeMeters(srnuts2,"stagWater") $ (not p_waterTypeMeters(srnuts2,"stagWater")) = 0.5;
```

Departures from CAPRI: none.

<a id="e5"></a>
## p_waterTypeFrac (l. 1839-1840)

CAPRI-MOD: `capri_mod/supply/equations/buffer_strips.py`, `p_waterTypeFrac`: p_waterTypeFrac(RU, waterType): each water type's share of the bordering metres.

```gams
p_waterTypeFrac(RU,waterType) $ sum(waterType1,p_waterTypeMeters(RU,waterType1))
      = p_waterTypeMeters(RU,waterType) / sum(waterType1,p_waterTypeMeters(RU,waterType1));
```

Departures from CAPRI: none.

<a id="e6"></a>
## p_liqsolFrac (l. 1844-1855)

CAPRI-MOD: `capri_mod/supply/equations/buffer_strips.py`, `p_liqsolFrac`: p_liqsolFrac(RU, fertType): the liquid and the solid manure's shares of the region's manure N, the animals' manure N (level x MANN of the region) weighted by their member state's p_Nemidat TypeShare. LEVL, MANN {MAACT: value}; TypeShare {(MAACT, "liquid" | "solid"): share} of the member state.

```gams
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
```

Departures from CAPRI: none.

<a id="e7"></a>
## p_avMinBuffer (l. 1860-1866)

CAPRI-MOD: `capri_mod/supply/equations/buffer_strips.py`, `p_avMinBuffer`: p_avMinBuffer(RU, "NMIN" | "MANN"): the average minimum width (m) for mineral fertiliser and for manure, over the water types, the zones and the slope classes (and the liquid and solid manure).

```gams
p_avMinBuffer(RU,"NMIN") = sum((waterType,nvzType,slopeType),p_MinBuffer(RU,waterType,nvzType,"mineral",slopeType,"noTech")
                              * p_waterTypeFrac(RU,waterType) * p_nvzFrac(RU,nvzType) * p_slopeFrac(RU,nvzType,slopeType));
p_avMinBuffer(RU,"MANN") = sum((waterType,nvzType,slopeType),
                                p_MinBuffer(RU,waterType,nvzType,"liquid",slopeType,"noTech") * p_waterTypeFrac(RU,waterType)
                                * p_nvzFrac(RU,nvzType) * p_slopeFrac(RU,nvzType,slopeType) * p_liqsolFrac(RU,"liquid")
                              + p_MinBuffer(RU,waterType,nvzType,"solid",slopeType,"noTech") * p_waterTypeFrac(RU,waterType)
                                * p_nvzFrac(RU,nvzType) * p_slopeFrac(RU,nvzType,slopeType) * p_liqsolFrac(RU,"solid"));
```

Departures from CAPRI: none.

<a id="e8"></a>
## p_bufflim (l. 1868-1874)

CAPRI-MOD: `capri_mod/supply/equations/buffer_strips.py`, `p_bufflim`: p_bufflim(mitiTechBuff, "lo" | "up"): the classes' widths (m).

```gams
Table p_bufflim(mitiTechBuff,AESLimits)
                lo    up
bufferbel1       0     1
buffer1to5       1     5
buffer5to10      5    10
buffer10to30    10    30
;
```

Departures from CAPRI: none.

<a id="e9"></a>
## p_ghgMiti (l. 1892-1896)

CAPRI-MOD: `capri_mod/supply/equations/buffer_strips.py`, `othImpact_runoff`: p_ghgMiti(ru, "cropMiti", mitiTechBuff, "othImpact", "no3mrun" | "no3srun" | "co2ero"): the reduction of the manure's and the mineral N's runoff factor and of the erosion per unit share of a class (endoLeach on).

```gams
p_ghgMiti(ru,"cropMiti","bufferbel1","othImpact","no3mrun") = 0.3;
p_ghgMiti(ru,"cropMiti","buffer1to5","othImpact","no3mrun") = 0.05 * 4;
p_ghgMiti(ru,"cropMiti","buffer5to10","othImpact","no3mrun") = 0.03 * 5;
p_ghgMiti(ru,"cropMiti","buffer10to30","othImpact","no3mrun") = 0.01 * 20;
p_ghgMiti(ru,"cropMiti",mitiTechBuff,"othImpact","no3srun") = p_ghgMiti(ru,"cropMiti",mitiTechBuff,"othImpact","no3mrun");
...
p_ghgMiti(ru,"cropMiti",mitiTechBuff,"othImpact","co2ero") = p_ghgMiti(ru,"cropMiti",mitiTechBuff,"othImpact","no3mrun");
```

Departures from CAPRI: none.

<a id="e10"></a>
## p_ghgMiti (l. 1919-1922)

CAPRI-MOD: `capri_mod/supply/equations/buffer_strips.py`, `othImpact_co2seq`: p_ghgMiti(ru, "cropMiti", mitiTechBuff, "othImpact", "co2seq"): the soil carbon gained per unit share of a class, t CO2 per ha of UAA and year (negative): CAPRI's +25% of the soil carbon over 20 years on a field margin of 1,250 m2 (Van Vooren et al. 2017), on the strip's area per ha, times the arable share. socCrop: p_socBuffer(ru, "crop") (t C per ha, dat/envind/soc_data.gdx); years: CALYEA("20%SIM%") - CALYEA("BAS"); ARAB, UAAR: DATA(ru, ARAB | UAAR, LEVL, Y) (ARAB as policy/define_greening_limits.gms l. 105 sets it, the caller's).

```gams
p_ghgMiti(ru,"cropMiti",mitiTechBuff,"othImpact","co2seq") $ data(ru,"uaar","levl","y")
     = (-1) * p_socBuffer(ru,"crop") * 0.25 / max(20,(CALYEA("20%SIM%")-CALYEA("BAS"))) * 44/12
       * sum(waterType,p_waterTypeMeters(RU,waterType)) * (p_bufflim(mitiTechBuff,"up") - p_bufflim(mitiTechBuff,"lo")) / 1250
       * data(ru,"arab","levl","y") / data(ru,"uaar","levl","y");
```

Departures from CAPRI: none.

<a id="e11"></a>
## p_ghgMiti (l. 1925-1946)

CAPRI-MOD: `capri_mod/supply/equations/buffer_strips.py`, `IniShare_buff`: p_ghgMiti(ru, "cropMiti", tech, targNitr, "inishare"), mitiTechBuff and "noc": a class's initial share from the average minimum width (the national laws), the share of the class's width the minimum covers (NO3SYN by the mineral fertiliser's minimum, NO3MAN by the manure's), rounded to 0 and 1 within 0.001 (premCapMitTech off: l. 1960-2010 not compiled); noc 1 - Bufferbel1's. Also MaxShare 1 for every class and noc (l. 1925-1926).

```gams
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
```

Departures from CAPRI: none.

<a id="e12"></a>
## p_ghgMiti (l. 2048-2049)

CAPRI-MOD: `capri_mod/supply/equations/buffer_strips.py`, `othImpact_cropyld`: p_ghgMiti(ru, "cropMiti", mitiTechBuff, "othImpact", "cropyld"): the share of the crop area a class takes per unit share (variant 2: the yield lost = the area lost), the bordering metres x the class's width / 10,000 m2.

```gams
p_ghgMiti(ru,"cropMiti",mitiTechBuff,"othImpact","cropyld")
   = sum(waterType,p_waterTypeMeters(RU,waterType)) * (p_bufflim(mitiTechBuff,"up") - p_bufflim(mitiTechBuff,"lo")) / 10000;
```

Departures from CAPRI: none.

<a id="e13"></a>
## p_ghgMiti (l. 2088-2090)

CAPRI-MOD: `capri_mod/supply/equations/buffer_strips.py`, `costParLin_buff`: p_ghgMiti(ru, "cropMiti", mitiTechBuff, targNitr, "costParLin"): the cost per ha of UAA per unit share, in the base year's money (CAPRI inflates it to the simulation year at l. 2338-2340; the model's 2017 money takes it back, tools/lib/_money.py), the same for both targets.

```gams
p_ghgMiti(ru,"cropMiti",mitiTechBuff,targNitr,"costParLin")
   =  sum(waterType,p_waterTypeMeters(RU,waterType)) * (p_bufflim(mitiTechBuff,"up") - p_bufflim(mitiTechBuff,"lo")) / 10000
      * 90 / 2;
```

Departures from CAPRI: none.

<a id="e14"></a>
## p_ghgMiti (l. 2126-2129)

CAPRI-MOD: `capri_mod/supply/equations/buffer_strips.py`, `MaxIncrease_buff`: p_ghgMiti(rs, "cropMiti", mitiTechBuff, targNitr, "MaxIncrease") (ghgTechCali off).

```gams
p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"MaxIncrease")
  $ p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"MaxShare")
  = max(1.E-4, (p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"MaxShare")-p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"IniShare"))
             /  p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"MaxShare"));
```

Departures from CAPRI: none.

<a id="e15"></a>
## p_ghgMiti (l. 2139-2218)

CAPRI-MOD: `capri_mod/supply/equations/buffer_strips.py`, `relSubs_buff`: (relSubs0, relSubs1, case) of a class and target: CAPRI's four cases, all read on Bufferbel1's cost, revenue and initial share of the target (not the class's own), the class's MaxIncrease scaling cases 1 and 2. sensFac: %sensFac% (1, envind/ghgMiti.gms l. 82).

```gams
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
```

Departures from CAPRI: none (the cases are taken in CAPRI's order, a later one overwriting an earlier one; with a zero cost and no revenue none applies, as in CAPRI).

<a id="e16"></a>
## p_ghgMiti (l. 2226-2227)

CAPRI-MOD: `capri_mod/supply/equations/buffer_strips.py`, `Subs_buff`: Subs0 or Subs1 of a class and target: the relative subsidy times the class's own costParLin.

```gams
  p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"Subs0")
  = p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"relSubs0")* p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"costParLin");
...
  p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"Subs1")
  = p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"relSubs1") * p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"costParLin");
```

Departures from CAPRI: none.

<a id="e17"></a>
## p_ghgMiti (l. 2316-2322)

CAPRI-MOD: `capri_mod/supply/equations/buffer_strips.py`, `pmpParsqr_buff`: gamma = pmpParsqr of a class and target (no costParSqr): 0 where the initial share is the maximum.

```gams
p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"pmpParsqr")
        $ (mitiTech_map(rs,"cropMiti",mitiTechBuff,targNitr) and (NOT p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"costParsqr"))
        and (NOT p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"pmpParsqr"))
        and (p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"MaxShare")-p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"IniShare")))
  = (p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"Subs1") - p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"Subs0"))
  / (p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"MaxShare")-p_ghgMiti(rs,"cropMiti",mitiTechBuff,targNitr,"IniShare"))
;
```

Departures from CAPRI: none.

<a id="e18"></a>
## p_ghgMiti (l. 2327-2333)

CAPRI-MOD: `capri_mod/supply/equations/buffer_strips.py`, `pmpParlin_buff`: beta = pmpParlin of a class and target: the first-order condition costParLin + beta + gamma m0 = Subs0 at the initial share, plus CAPRI's costsaving0 (v_Miti.m of its ini calibration run per ha of UAA, costsavings_ini_21730_jul15.gdx: EPS, so 0, in every unit, the options not being in that run's model).

```gams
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
```

Departures from CAPRI: none (CAPRI's inflation of l. 2338-2340 comes between the two statements; with costsaving0 0 the order does not matter, and the model's 2017 money takes the inflation back).
