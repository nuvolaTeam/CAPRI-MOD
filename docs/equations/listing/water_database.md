# water_database.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/water_database.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 10 quoted blocks, 0 of them equations; 10 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [254-265](#e1) | `p_irriData` | `capri_mod.water.equations.water_database.p_irriData_irriShare` | the module's |
| [288-302](#e2) | `p_irriData` | `capri_mod.water.equations.water_database.p_irriData_fss` | the module's |
| [348-429](#e3) | `loop` | `capri_mod.water.equations.water_database.trend_fill` | the module's |
| [433-438](#e4) | `p_irriData` | `capri_mod.water.equations.water_database.p_irriData_levi_after_trend` | the module's |
| [466-468](#e5) | `p_cropwatReq` | `capri_mod.water.equations.water_database.p_cropwatReq_tur` | the module's |
| [492-504](#e6) | `p_irriData` | `capri_mod.water.equations.water_database.p_irriData_yratio` | the module's |
| [532-630](#e7) | `m_hpdIrrArea` | `capri_mod.water.equations.water_database.m_hpdIrrArea` | the module's |
| [632-646](#e8) | `p_irriData_after_hpd` | `capri_mod.water.equations.water_database.p_irriData_after_hpd` | the module's |
| [655-675](#e9) | `p_irriData_fao` | `capri_mod.water.equations.water_database.p_irriData_fao` | the module's |
| [734-742](#e10) | `p_irriData` | `capri_mod.water.equations.water_database.p_irriData_bas` | the module's |

<a id="e1"></a>
## p_irriData (l. 254-265)

CAPRI-MOD: `capri_mod/water/equations/water_database.py`, `p_irriData_irriShare`: p_irriData of the irrigable (IRRI) and irrigated (IRR2) area from their shares of the UAA (l. 254-265). irsh: DataFrame indexed (r, c) for c in IRRI, IRR2, one column per year; uaar_levl: Series of the UAA per year (index years) per region, as a DataFrame indexed r. Returns (IRRI LEVL, IRR2 LEVi), DataFrames indexed r.

```gams
  p_irriData(nuts0_and_2,"IRRI","IRSH",wyears) = p_irriShare(nuts0_and_2,"IRRI","IRSH",wyears) ;
  p_irriData(nuts0_and_2,"IRR2","IRSH",wyears) = p_irriShare(nuts0_and_2,"IRR2","IRSH",wyears) ;

*     ... areas: irrigable and irrigated area in th.ha
*BEWARE: no not overwrite (best data available)
  p_irriData(nuts0_and_2,"IRRI","LEVL",wyears) = p_irriData(nuts0_and_2,"IRRI","IRSH",wyears)
    * p_irriData(nuts0_and_2,"UAAR","LEVL",wyears);

  p_irriData(nuts0_and_2,"IRR2","LEVi",wyears) = p_irriData(nuts0_and_2,"IRR2","IRSH",wyears)
    * p_irriData(nuts0_and_2,"UAAR","LEVL",wyears);

  p_irriData(nuts0_and_2,"UAAR","LEVi",wyears) = p_irriData(nuts0_and_2,"IRR2","LEVi",wyears) ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/water/equations/water_database.py](#m-capri-mod-water-equations-water-database-py)).

<a id="e2"></a>
## p_irriData (l. 288-302)

CAPRI-MOD: `capri_mod/water/equations/water_database.py`, `p_irriData_fss`: The FSS crop-specific irrigated shares of the NUTS2 regions (l. 288-302) and their irrigated areas (l. 321-322). fss_irsh: DataFrame indexed (r, FSS variable) with one column per year (p_wdata_fss IRSH); mapvar: list of (FSS variable, crop) pairs (mapvar_FSS); levl: DataFrame indexed (r, crop), one column per year. Returns (IRSH, LEVi, IRSH_obs) for the regions and WAggAct, DataFrames indexed (r, crop); IRSH_obs 1 where the share is observed.

```gams
  p_irriData(srnuts2,WAggAct,"IRSH",wyears) = min(1.,p_wdata_fss(SRNUTS2,WAggAct,"IRSH",wyears)) ;

*     ... assume that PARI is always irrigated

  p_irriData(srnuts2,"PARI","IRSH",wyears) $(p_irriData(srnuts2,"PARI","LEVL",wyears) gt 1.e-4) = 1 ;

*     ... known values for crop groups => assume same share over crops

  p_irriData(srnuts2,WAggAct,"IRSH",wyears) $(p_irriData(srnuts2,WAggAct,"IRSH",wyears) lt 1.e-4)
    = sum(mapvar_FSS(var_FSS,WAggAct), p_wdata_fss(SRNUTS2,var_FSS,"IRSH",wyears)) ;

*     ... identify known values for IRSH (write to p_wdata)

  p_wdata(srnuts2,WAggAct,"IRSH_obs",wyears) $(p_irriData(srnuts2,WAggAct,"IRSH",wyears) gt 1.e-4)
    = 1 ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/water/equations/water_database.py](#m-capri-mod-water-equations-water-database-py)).

<a id="e3"></a>
## loop (l. 348-429)

CAPRI-MOD: `capri_mod/water/equations/water_database.py`, `trend_fill`: The trend estimate of one series of irrigated or irrigable areas over the ex-post years (l. 348-429), its missing years filled: an OLS trend on the year's position (and its square where more than 65% of the years are observed), its adjusted R2 weighting the trend against the observations' average weighted by 1 / (distance + 0.5)^2, at least 0.001. y: array of the ex-post years' values (0 where missing). Returns the filled array.

```gams
loop(ircols,

  p_nObs(srnuts2)  = 0;
  p_sumY(srnuts2)  = 0;
  p_sumX(srnuts2)  = 0;
  p_sumZ(srnuts2)  = 0;
  p_sumXX(srnuts2)  = 0;
  p_sumYY(srnuts2)  = 0;
  p_sumXY(srnuts2)  = 0;
  p_sumZZ(srnuts2)  = 0;
  p_sumYZ(srnuts2)  = 0;
  p_sumXZ(srnuts2)  = 0;
  p_X1(srnuts2)     = 0;
  p_X2(srnuts2)     = 0;
  p_Z1(srnuts2)     = 0;
  p_Z2(srnuts2)     = 0;
  p_slope(srnuts2)  = 0;
  p_slopeZ(srnuts2) = 0;
  p_R2(srnuts2)     = 0;
  p_const(srnuts2)  = 0;

    loop(expost,
      p_nObs(srnuts2)   = p_nObs(srnuts2)   + 1. $(ABS(p_irriData(srnuts2,ircols,"LEVi",expost) ) gt eps);
      p_sumX(srnuts2)   = p_sumX(srnuts2)   + expost.pos $ (ABS(p_irriData(srnuts2,ircols,"LEVi",expost) ) gt eps);
      p_sumZ(srnuts2)   = p_sumZ(srnuts2)   + p_Z(expost) $ (ABS(p_irriData(srnuts2,ircols,"LEVi",expost) ) gt eps);
      p_sumY(srnuts2)   = p_sumY(srnuts2)   + p_irriData(srnuts2,ircols,"LEVi",expost) $ (ABS(p_irriData(srnuts2,ircols,"LEVi",expost) ) gt eps);
      p_sumXX(srnuts2)  = p_sumXX(srnuts2)  + expost.pos*expost.pos $ (ABS(p_irriData(srnuts2,ircols,"LEVi",expost) ) gt eps);
      p_sumYY(srnuts2)  = p_sumYY(srnuts2)  + p_irriData(srnuts2,ircols,"LEVi",expost)*p_irriData(srnuts2,ircols,"LEVi",expost)  $ (ABS(p_irriData(srnuts2,ircols,"LEVi",expost) ) gt eps);
      p_sumXY(srnuts2)  = p_sumXY(srnuts2)  + p_irriData(srnuts2,ircols,"LEVi",expost)*expost.pos  $ (ABS(p_irriData(srnuts2,ircols,"LEVi",expost) ) gt eps);
      p_sumZZ(srnuts2)  = p_sumZZ(srnuts2)  + p_Z(expost)*p_Z(expost) $ (ABS(p_irriData(srnuts2,ircols,"LEVi",expost) ) gt eps);
      p_sumYZ(srnuts2)  = p_sumYZ(srnuts2)  + p_irriData(srnuts2,ircols,"LEVi",expost)*p_Z(expost) $ (ABS(p_irriData(srnuts2,ircols,"LEVi",expost) ) gt eps);
      p_sumXZ(srnuts2)  = p_sumXZ(srnuts2)  + expost.pos*p_Z(expost)  $ (ABS(p_irriData(srnuts2,ircols,"LEVi",expost) ) gt eps);
    );

*      --- components for slopes
*          simple linear regression is always permitted whenever there are any observations
       p_X1(srnuts2) = (p_sumXY(srnuts2)  - p_sumX(srnuts2)*p_sumY(srnuts2)/p_nObs(srnuts2)) $ p_nObs(srnuts2);
       p_X2(srnuts2) = (p_sumXX(srnuts2)  - p_sumX(srnuts2)*p_sumX(srnuts2)/p_nObs(srnuts2)) $ p_nObs(srnuts2);

*          more cumbersome formulas in case of an additional quadratic trend
*          (see Mansfield, Basic statistics, 1986, p 509 (where Z=X2 and X=X1) or Pyndyck/Rubinfeld, Econometric models and economic forecasts, 2. ed, 1981, p 97)
       p_X1(srnuts2) $ (p_nObs(srnuts2) gt (p_minObsZ))
                   = (p_sumZZ(srnuts2)  - p_sumZ(srnuts2)*p_sumZ(srnuts2)/p_nObs(srnuts2))*(p_sumXY(srnuts2)  - p_sumX(srnuts2)*p_sumY(srnuts2)/p_nObs(srnuts2))
                   - (p_sumXZ(srnuts2)  - p_sumX(srnuts2)*p_sumZ(srnuts2)/p_nObs(srnuts2))*(p_sumYZ(srnuts2)  - p_sumY(srnuts2)*p_sumZ(srnuts2)/p_nObs(srnuts2));
       p_X2(srnuts2) $ (p_nObs(srnuts2) gt (p_minObsZ))
                   = (p_sumZZ(srnuts2)  - p_sumZ(srnuts2)*p_sumZ(srnuts2)/p_nObs(srnuts2))*(p_sumXX(srnuts2)  - p_sumX(srnuts2)*p_sumX(srnuts2)/p_nObs(srnuts2))
                   - SQR(p_sumXZ(srnuts2)  - p_sumX(srnuts2)*p_sumZ(srnuts2)/p_nObs(srnuts2));
       p_Z1(srnuts2) $ (p_nObs(srnuts2) gt (p_minObsZ))
                   = (p_sumXX(srnuts2)  - p_sumX(srnuts2)*p_sumX(srnuts2)/p_nObs(srnuts2))*(p_sumYZ(srnuts2)  - p_sumY(srnuts2)*p_sumZ(srnuts2)/p_nObs(srnuts2))
                   - (p_sumXZ(srnuts2)  - p_sumX(srnuts2)*p_sumZ(srnuts2)/p_nObs(srnuts2))*(p_sumXY(srnuts2)  - p_sumX(srnuts2)*p_sumY(srnuts2)/p_nObs(srnuts2));
       p_Z2(srnuts2) $ (p_nObs(srnuts2) gt (p_minObsZ))
                   = p_X2(srnuts2);

*      --- slopes
       p_slope(srnuts2) = (p_X1(srnuts2)/p_X2(srnuts2)) $ (p_X2(srnuts2) AND p_nObs(srnuts2));
       p_slopeZ(srnuts2) = (p_Z1(srnuts2)/p_Z2(srnuts2)) $ (p_Z2(srnuts2) AND p_nObs(srnuts2));
*
*      --- R squared
       p_R2(srnuts2) $ p_nObs(srnuts2)
                     = [ ( p_slope(srnuts2) *(p_sumXY(srnuts2)  - p_sumX(srnuts2)*p_sumY(srnuts2)/p_nObs(srnuts2))
                         + p_slopeZ(srnuts2)*(p_sumYZ(srnuts2)  - p_sumY(srnuts2)*p_sumZ(srnuts2)/p_nObs(srnuts2)))
                       / (p_sumYY(srnuts2)  - p_sumY(srnuts2)*p_sumY(srnuts2)/p_nObs(srnuts2))]
                     $ [ (p_sumYY(srnuts2)  - p_sumY(srnuts2)*p_sumY(srnuts2)/p_nObs(srnuts2)) gt eps];
*
*      --- adjusted R squared
       p_R2(srnuts2) = MAX(0,(1 - (1-SQR(p_R2(srnuts2))) * (p_nObs(srnuts2)-1)/(p_nObs(srnuts2)-1-1 $ p_slope(srnuts2) -1 $ p_slopeZ(srnuts2) )))
              $  ( (p_nObs(srnuts2)-1-1 $ p_slope(srnuts2) -1 $ p_slopeZ(srnuts2) ) > 0);
*
*      --- constant
       p_const(srnuts2) = [(p_sumY(srnuts2) - p_sumX(srnuts2)*p_slope(srnuts2) - p_sumZ(srnuts2)*p_slopeZ(srnuts2))/p_nObs(srnuts2)] $ p_nObs(srnuts2);
*
*      --- trend estimate for levels
*          as R2 weighted average between trend line and average of next given data
       p_irriData(srnuts2,ircols,"LEVi",expost) $ ((NOT p_irriData(srnuts2,ircols,"LEVi",expost)) and p_nObs(srnuts2))
         = MAX(0.001, (p_const(srnuts2) + p_slope(srnuts2)*expost.pos +  p_slopeZ(srnuts2)*p_Z(expost)) * p_R2(srnuts2)
*
                     + SUM(expost1 $ (ABS(p_irriData(srnuts2,ircols,"LEVi",expost1) ) gt eps),
                            p_irriData(srnuts2,ircols,"LEVi",expost1)  /SQR( ABS(expost.pos-expost1.pos)+0.5))
                      /SUM(expost1 $ (ABS(p_irriData(srnuts2,ircols,"LEVi",expost1) ) gt eps),
                          1/SQR( ABS(expost.pos-expost1.pos)+0.5))                        * (1. - p_R2(srnuts2)));
*end of loop
    );
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/water/equations/water_database.py](#m-capri-mod-water-equations-water-database-py)).

<a id="e4"></a>
## p_irriData (l. 433-438)

CAPRI-MOD: `capri_mod/water/equations/water_database.py`, `p_irriData_levi_after_trend`: After the trend estimates: rice's irrigated area its area, and areas below 1e-4 put to 0 (l. 433-438). levi, levl: DataFrames indexed (r, crop), one column per ex-post year. Returns LEVi.

```gams
  p_irriData(SRNUTS2,"PARI","LEVi",expost) $(p_irriData(SRNUTS2,"PARI","LEVL",expost) gt 1.e-4 )
  = p_irriData(SRNUTS2,"PARI","LEVL",expost) ;

*    ... avoid negative levels
  p_irriData(SRNUTS2,WAggAct,"LEVi",expost) $(p_irriData(SRNUTS2,WAggAct,"LEVi",expost) lt 1.e-4 )
  = 0 ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/water/equations/water_database.py](#m-capri-mod-water-equations-water-database-py)).

<a id="e5"></a>
## p_cropwatReq (l. 466-468)

CAPRI-MOD: `capri_mod/water/equations/water_database.py`, `p_cropwatReq_tur`: Turkey's units (NUTS1) take the simple average of CROPWAT's values of their NUTS2 regions that have one (l. 466-468). cw: DataFrame indexed (region, crop), one column per parameter (CPET, CNIR, YRATIO); map_tur_12 {unit: [NUTS2 regions]}. Returns cw with the units' rows set where any of their regions has a value (GAMS: a zero is no value).

```gams
p_cropwatReq(r_tur,cAct,irrpar) $(sum(map_tur_12(r_tur,R_TUR_NUTS2_ESTAT) $ p_cropwatReq(R_TUR_NUTS2_ESTAT,cAct,irrpar), 1) )
  = sum(map_tur_12(r_tur,R_TUR_NUTS2_ESTAT), p_cropwatReq(R_TUR_NUTS2_ESTAT,cAct,irrpar))
    /sum(map_tur_12(r_tur,R_TUR_NUTS2_ESTAT) $ p_cropwatReq(R_TUR_NUTS2_ESTAT,cAct,irrpar), 1) ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/water/equations/water_database.py](#m-capri-mod-water-equations-water-database-py)).

<a id="e6"></a>
## p_irriData (l. 492-504)

CAPRI-MOD: `capri_mod/water/equations/water_database.py`, `p_irriData_yratio`: CROPWAT's rainfed to irrigated yield ratio: rice, and any crop whose ratio is at or below 0.1, fully irrigated (l. 492-504). yratio: DataFrame indexed (r, crop), one column per year (CROPWAT's YRATIO, constant over the years); levi, levl, irsh likewise. Returns (Yratio, IRSH, LEVi).

```gams
  p_irriData(SRNUTS2,"PARI","Yratio",expostbas) $(p_irriData(SRNUTS2,"PARI","LEVi",expostbas)) = 0.1 ;

*     ... case of MAIZ in Southern EU => Yratio=0.1 as for PARI

  p_irriData(SRNUTS2,WAggAct,"Yratio",expostbas) $((p_irriData(SRNUTS2,WAggAct,"Yratio",expostbas) le 0.1)
    $ (p_irriData(SRNUTS2,WAggAct,"Yratio",expostbas) gt eps) )
    = 0.1 ;

  p_irriData(SRNUTS2,WAggAct,"IRSH",expostbas) $(p_irriData(SRNUTS2,WAggAct,"Yratio",expostbas) eq 0.1)
    = 1 ;

  p_irriData(SRNUTS2,WAggAct,"LEVi",expostbas) $(p_irriData(SRNUTS2,WAggAct,"Yratio",expostbas) eq 0.1)
    = p_irriData(SRNUTS2,WAggAct,"LEVL",expostbas) ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/water/equations/water_database.py](#m-capri-mod-water-equations-water-database-py)).

<a id="e7"></a>
## m_hpdIrrArea (l. 532-630)

CAPRI-MOD: `capri_mod/water/equations/water_database.py`, `m_hpdIrrArea`: m_hpdIrrArea for one ex-post year (l. 524-630): the irrigated area of each NUTS2 region's crops (WAggAct) and of the regions and member states (IRR2) that is closest to the observed areas, weighted (member states' IRR2 200, regions' IRR2 100, the crops' observed areas 50; without an observation the crop's share of the region's unallocated irrigated area, 10 for the crops with a higher probability of being irrigated, 0.1 for the others), such that the crops' irrigated areas add up to the region's and the regions' to the member state's; CAPRI's bounds (l. 599-623) and starts (l. 592-597). Arguments for the year: units (the NUTS2 regions), nuts0_of {region: member state}, levl and levi Series indexed (r, crop), irr2_levi Series indexed r (the regions' IRR2 LEVi), irr2_nuts0 Series indexed by member state, uaar and uaar_nuts0 the UAA, obs Series (r, crop) of IRSH_obs, yratio and cwrt Series (r, crop). Returns (crops' irrigated area Series (r, crop), regions' IRR2 Series, member states' IRR2 Series, the solver's status of CAPRI's problem; the second stage, the module docstring's departure, is in closed form).

```gams
variables
  v_whpd   "Highest posterior density"
;
positive variables
  v_wactLevi(rall,cols,*)    'estimated irrigated activity level'
;

equations
  whpd_         'definition of HPD'
  irArea_       'consistency equation: sum over levi=irr2'
  irAreaMS_     'consistency equation: sum over NUTS2=MS'
;
*  --- minimize squared deviations

  whpd_ ..  v_whpd  =E=

  200 * sum((nuts0,expost) $(p_irriData(nuts0,"IRR2","LEVi",expost) ge 1.e-3),
      (sqr(v_wactLevi(nuts0,"IRR2",expost)-p_irriData(nuts0,"IRR2","LEVi",expost)) )
      / max(0.001,p_irriData(nuts0,"IRR2","LEVi",expost)) )


  + 100 * sum((SRNUTS2,expost) $(p_irriData(srnuts2,"IRR2","LEVi",expost) ge 1.e-3),
      (sqr(v_wactLevi(SRNUTS2,"IRR2",expost)-p_irriData(SRNUTS2,"IRR2","LEVi",expost)) )
      / max(0.001,p_irriData(SRNUTS2,"IRR2","LEVi",expost)) )


  + 50 * sum((SRNUTS2,WAggAct,expost) $(p_irriData(SRNUTS2,WAggAct,"LEVL",expost)
       $(p_irriData(srnuts2,WAggAct,"LEVi",expost) ge 1.e-3) ),
      (sqr(v_wactLevi(SRNUTS2,WAggAct,expost)-p_irriData(SRNUTS2,WAggAct,"LEVi",expost)) )
      / max(0.001,p_irriData(SRNUTS2,WAggAct,"LEVL",expost)) )


  + 10 * sum((SRNUTS2,waggHig,expost) $(p_irriData(SRNUTS2,waggHig,"LEVL",expost)
       $(p_irriData(srnuts2,waggHig,"LEVi",expost) lt 1.e-3) ),
      (sqr(v_wactLevi(SRNUTS2,waggHig,expost)-p_wData(SRNUTS2,waggHig,"LEVspp",expost)) )
      / max(0.001,p_irriData(SRNUTS2,waggHig,"LEVL",expost)) )


  + 0.1 * sum((SRNUTS2,waggLow,expost) $(p_irriData(SRNUTS2,waggLow,"LEVL",expost)
       $(p_irriData(srnuts2,waggLow,"LEVi",expost) lt 1.e-3) ),
      (sqr(v_wactLevi(SRNUTS2,waggLow,expost)-p_wData(SRNUTS2,waggLow,"LEVspp",expost)) )
      / max(0.001,p_irriData(SRNUTS2,waggLow,"LEVL",expost)) )
     ;

*  --- irrigation area at NUTS2 level

  irArea_(srnuts2,expost)..
    sum(WAggAct $(p_irriData(srnuts2,WAggAct,"LEVL",expost)),
        v_wactLevi(srnuts2,WAggAct,expost))
    =E=
        v_wactLevi(SRNUTS2,"IRR2",expost);

*  --- irrigation area at MS level

  irAreaMS_(nuts0,expost)..
    sum(map_rr(nuts0,srnuts2),v_wactLevi(SRNUTS2,"IRR2",expost))
    =E=
        v_wactLevi(nuts0,"IRR2",expost);


* initial values
v_wactLevi.L(nuts0_and_2,"IRR2",expost)  = p_irriData(nuts0_and_2,"IRR2","LEVi",expost);
v_wactLevi.L(srnuts2,WAggAct,expost) $ (p_irriData(SRNUTS2,WAggAct,"LEVi",expost) ge 1.e-3)
  = p_irriData(srnuts2,WAggAct,"LEVi",expost) ;
v_wactLevi.L(srnuts2,WAggAct,expost) $ (p_irriData(SRNUTS2,WAggAct,"LEVi",expost) lt 1.e-3)
  = p_wData(SRNUTS2,WAggAct,"LEVspp",expost) ;

* irrigated area
v_wactLevi.UP(nuts0_and_2,"IRR2",expost)  = p_irriData(nuts0_and_2,"UAAR","LEVL",expost);

* assume at least tiny irrigated areas in all regions (if at least 5000 ha cultivated)
*        (levi>1 ha if at least 1000 ha cultivated)
v_wactLevi.LO(srnuts2,WAggAct,expost) $((p_irriData(srnuts2,WAggAct,"LEVL",expost) gt 1.)
  $(p_irriData(SRNUTS2,"IRR2","LEVi",expost) gt 0.01) )
    = 0.001  ;

* irrigated area always lower than total crop area
v_wactLevi.UP(srnuts2,WAggAct,expost) = p_irriData(SRNUTS2,WAggAct,"LEVL",expost) ;

* prevent infinitesimal values (no irrigation if total area < 100 ha)
v_wactLevi.UP(srnuts2,WAggAct,expost) $((p_irriData(srnuts2,WAggAct,"LEVL",expost) le 0.1)
  $(p_wData(srnuts2,WAggAct,"IRSH_obs",expost) lt 1) ) = 0.0 ;

* keep LEVi for crops fully irrigated
v_wactLevi.FX(srnuts2,WAggAct,expost) $(p_irriData(SRNUTS2,WAggAct,"Yratio",expost) eq 0.1)
  = p_irriData(SRNUTS2,WAggAct,"LEVL",expost);

*** FIX needed because incomplete biophysical data => delete when more data available
*** prevent calculating yldI if CWRT not existing => no LEVi in this case

v_wactLevi.FX(srnuts2,WAggAct,expost) $(p_irriData(SRNUTS2,WAggAct,"CWRT",expost) le eps)
  = 0 ;


model m_hpdIrrArea /all/;

  m_hpdIrrArea.HOLDFIXED  = 1;

solve m_hpdIrrArea using NLP minimizing v_whpd;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/water/equations/water_database.py](#m-capri-mod-water-equations-water-database-py)).

<a id="e8"></a>
## p_irriData_after_hpd (l. 632-646)

CAPRI-MOD: `capri_mod/water/equations/water_database.py`, `p_irriData_after_hpd`: The estimate's irrigated areas: below 1e-4 put to 0, at most the crop's area, and the shares (l. 632-646). crop_v and levl: Series indexed (r, crop). Returns (LEVi, IRSH) Series.

```gams
*    ... discard infinitesimal levels
  v_wactLevi.L(srnuts2,WAggAct,years) $(v_wactLevi.L(srnuts2,WAggAct,years) lt 1.e-4)
  = 0 ;

* --- adjust irrigated areas and recalculate rainfed areas and IRSH
*    ... irrigated area (cannot be > total area)
  p_irriData(srnuts2,WAggAct,"LEVi",expost)
    = min(v_wactLevi.L(srnuts2,WAggAct,expost), p_irriData(SRNUTS2,WAggAct,"LEVL",expost)) ;

*    ... rainfed area for all crops
  p_irriData(srnuts2,cAct,"LEVr",expost) = p_irriData(srnuts2,cAct,"LEVL",expost)
    - p_irriData(srnuts2,cAct,"LEVi",expost) ;

  p_irriData(srnuts2,cAct,"IRSH",expost) $ (p_irriData(srnuts2,cAct,"LEVL",expost))
    = p_irriData(srnuts2,cAct,"LEVi",expost) / p_irriData(srnuts2,cAct,"LEVL",expost) ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/water/equations/water_database.py](#m-capri-mod-water-equations-water-database-py)).

<a id="e9"></a>
## p_irriData_fao (l. 655-675)

CAPRI-MOD: `capri_mod/water/equations/water_database.py`, `p_irriData_fao`: The regions without EUROSTAT data (Turkey's units, Albania, Bosnia and Herzegovina, Serbia, Montenegro): the irrigated share of the UAA from FAOSTAT (Turkey's national for its units; at least 1%, CAPRI's comment: "for WBA irsh is around 1%"), every irrigable crop with an area above 1e-4 at that share (at least 0.001), rice fully irrigated, the others keeping the estimate's share (l. 655-675). irr2_irsh_ms: the IRR2 share of each region or of its member state (TUR); levl, irsh_before: Series indexed (r, crop). Returns (LEVi, IRSH) Series indexed (r, crop) and the regions' IRR2 share. (CAPRI's l. 663-664 takes IRR2's LEVL, which nothing sets: its IRR2 LEVi there is 0 and is recomputed from the crops at l. 680, as here.)

```gams
set rfaodat(rall) /set.R_TUR_NUTS2,AL000000,BA000000,CS000000,MO000000/  ;

* --- for TUR data only available at the national level => assume same irsh
  p_irridata(R_TUR,"IRR2","IRSH",expost) = p_irridata("TUR","IRR2","IRSH",expost) ;

*     according to FAO for WBA irsh is around 1%
  p_irridata(rfaodat,"IRR2","IRSH",expost) = max(0.01, p_irridata(rfaodat,"IRR2","IRSH",expost)) ;

  p_irridata(rfaodat,"IRR2","LEVi",expost)
    = p_irridata(rfaodat,"IRR2","LEVL",expost)*p_irridata(rfaodat,"IRR2","IRSH",expost) ;

*     ... crop irrigated area: assume same IRSH over crops
  p_irriData(rfaodat,WAggAct,"IRSH",expost) $(p_irriData(rfaodat,WAggAct,"LEVL",expost) gt 1.e-4)
    = max(0.001,p_irriData(rfaodat,"IRR2","IRSH",expost) );

*     ... assume that PARI is always irrigated
  p_irriData(rfaodat,"PARI","IRSH",expost) $(p_irriData(rfaodat,"PARI","LEVL",expost) gt 1.e-4) = 1 ;

*     ...  calculate crop specific irrigated area (average IRSH)
  p_irriData(rfaodat,WAggAct,"LEVi",expost)
    = p_irriData(rfaodat,WAggAct,"IRSH",expost) * p_irriData(rfaodat,WAggAct,"LEVL",expost) ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/water/equations/water_database.py](#m-capri-mod-water-equations-water-database-py)).

<a id="e10"></a>
## p_irriData (l. 734-742)

CAPRI-MOD: `capri_mod/water/equations/water_database.py`, `p_irriData_bas`: The base year's irrigated area: where the base year and the years before and after it have an irrigated area, their average over those years, else the base year's as before (the crop water rules', l. 503-504); at most the crop's base area; the share where the base area is above 1e-4 (l. 734-742, 764-765). levi_years: DataFrame indexed (r, crop) with one column per year; levi_bas, levl_bas: Series (r, crop); years: the three years. Returns (LEVi BAS, IRSH BAS) Series.

```gams
  p_irriData(SRNUTS2,cAct,"LEVi","BAS")
    $ sum(ayears $(p_irriData(SRNUTS2,cAct,"LEVi",ayears)), 1)
      = sum(ayears,p_irriData(SRNUTS2,cAct,"LEVi",ayears))
      /sum(ayears $(p_irriData(SRNUTS2,cAct,"LEVi",ayears)), 1);

*     ... ensure LEVi < LEVL

  p_irriData(SRNUTS2,cAct,"LEVi","BAS") = min(p_irriData(SRNUTS2,cAct,"LEVi","BAS"),
    p_irriData(SRNUTS2,cAct,"LEVL","BAS"));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/water/equations/water_database.py](#m-capri-mod-water-equations-water-database-py)).

## The modules' departures

The departures the modules' docstrings state for their blocks, for the entries above that state none of their own.

<a id="m-capri-mod-water-equations-water-database-py"></a>
### capri_mod/water/equations/water_database.py

Departures from CAPRI: - m_hpdIrrArea is a convex quadratic problem solved by Clarabel (CAPRI: CONOPT), year by year (its rows hold per year). Its objective has no term on a crop without an observed irrigated area outside CAPRI's waggHig and waggLow (ROOF, OFAR, PULS, TEXT), so their levels within the region's irrigated area are not unique (in a region without any irrigation data, Ireland, they are free up to the crop's area); CONOPT, a reduced-gradient method, keeps such a variable at its start where it can, an interior-point method moves it towards the middle of its bounds. The port solves CAPRI's problem (in shares of the crops' areas and the UAA, for the interior-point method's accuracy), holds every variable with a term at its optimum (unique: the objective is strictly convex in them) and then, among CAPRI's optima, takes the one closest to CAPRI's starts on the crops without a term, min sum (v - start)^2 / max(0.001, LEVL) given what the held regions' and member states' areas leave them (a second, lexicographic stage, in closed form; until 3 December 2026 a 1e-6 weight on that term in the one solve, below the solver's tolerance). CAPRI's own split depends on CONOPT's path and is not reproducible without CAPRI's result.
