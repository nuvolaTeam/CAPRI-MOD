# envind/biochar.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/envind/biochar.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 8 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [21-25](#e1) | `p_ghgMiti` | `capri_mod.supply.equations.grass_miti_biochar.shares_biochar` | ported |
| [32-47](#e2) | `p_ghgMiti` | `capri_mod.supply.equations.grass_miti_biochar.othImpact_biochar` | ported |
| [55](#e3) | `p_ghgMiti` | `capri_mod.supply.equations.grass_miti_biochar.othImpact_co2seq_biochar` | ported |
| [88-91](#e4) | `p_ghgMiti` | `capri_mod.supply.equations.grass_miti_biochar.MaxIncrease_biochar` | ported |
| [101-180](#e5) | `p_ghgMiti` | `capri_mod.supply.equations.grass_miti_biochar.relSubs_biochar` | ported |
| [188-192](#e6) | `p_ghgMiti` | `capri_mod.supply.equations.grass_miti_biochar.Subs_biochar` | ported |
| [214-220](#e7) | `p_ghgMiti` | `capri_mod.supply.equations.grass_miti_biochar.pmpParsqr_biochar` | ported |
| [225-231](#e8) | `p_ghgMiti` | `capri_mod.supply.equations.grass_miti_biochar.pmpParlin_biochar` | ported |

<a id="e1"></a>
## p_ghgMiti (l. 21-25)

CAPRI-MOD: `capri_mod/supply/equations/grass_miti_biochar.py`, `shares_biochar`: biochar's MaxShare 1 and initial share 0, noc's 1 and 1.

```gams
p_ghgMiti(ru,"uaarMiti","bioChar","co2seq","MaxShare") = 1;
p_ghgMiti(ru,"uaarMiti","bioChar","co2seq","iniShare") = 0;

p_ghgMiti(ru,"uaarMiti","noc","co2seq","MaxShare") = 1;
p_ghgMiti(ru,"uaarMiti","noc","co2seq","iniShare") = 1;
```

Departures from CAPRI: none.

<a id="e2"></a>
## p_ghgMiti (l. 32-47)

CAPRI-MOD: `capri_mod/supply/equations/grass_miti_biochar.py`, `othImpact_biochar`: biochar's effects per unit share: -19% of the soil N2O (n2osyn, n2ocro, n2oapp), +19% of the NH3 (nh3syn, nh3app), -13% of the leaching (no3lea), each times the arable share of the UAA (DATA(ru, ARAB, LEVL, Y), set by policy/define_greening_limits.gms l. 105 with the ecological set-aside). Of these CAPRI's supply model reads only no3lea (LEACHN_, supply_model.gms l. 3424).

```gams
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
```

Departures from CAPRI: none.

<a id="e3"></a>
## p_ghgMiti (l. 55)

CAPRI-MOD: `capri_mod/supply/equations/grass_miti_biochar.py`, `othImpact_co2seq_biochar`: biochar's soil carbon gained per ha, unit share and year, t CO2 (negative): +40% of the crop land's soil carbon (the mean of Albert et al. 2021 and Bai et al. 2019) over at least 20 years.

```gams
p_ghgMiti(ru,"uaarMiti","bioChar","othImpact","co2seq") = (-1) * p_socBiochar(ru,"crop") * 0.4 / max(20,(CALYEA("20%SIM%")-CALYEA("BAS"))) * 44/12;
```

Departures from CAPRI: none.

<a id="e4"></a>
## p_ghgMiti (l. 88-91)

CAPRI-MOD: `capri_mod/supply/equations/grass_miti_biochar.py`, `MaxIncrease_biochar`: biochar's MaxIncrease.

```gams
p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","MaxIncrease")
  $ p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","MaxShare")
  = max(1.E-4, (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","MaxShare")-p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","IniShare"))
             /  p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","MaxShare"));
```

Departures from CAPRI: none.

<a id="e5"></a>
## p_ghgMiti (l. 101-180)

CAPRI-MOD: `capri_mod/supply/equations/grass_miti_biochar.py`, `relSubs_biochar`: (relSubs0, relSubs1, case) of biochar: CAPRI's four cases on its own cost, revenue and initial share.

```gams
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
```

Departures from CAPRI: none.

<a id="e6"></a>
## p_ghgMiti (l. 188-192)

CAPRI-MOD: `capri_mod/supply/equations/grass_miti_biochar.py`, `Subs_biochar`: Subs0 or Subs1 of biochar.

```gams
p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","Subs0")
= p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","relSubs0")* p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","costParLin");

p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","Subs1")
= p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","relSubs1") * p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","costParLin");
```

Departures from CAPRI: none.

<a id="e7"></a>
## p_ghgMiti (l. 214-220)

CAPRI-MOD: `capri_mod/supply/equations/grass_miti_biochar.py`, `pmpParsqr_biochar`: gamma = pmpParsqr of biochar.

```gams
p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","pmpParsqr")
        $ (mitiTech_map(rs,"uaarMiti","bioChar","co2seq") and (NOT p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","costParsqr"))
        and (NOT p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","pmpParsqr"))
        and (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","MaxShare")-p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","IniShare")))
  = (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","Subs1") - p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","Subs0"))
  / (p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","MaxShare")-p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","IniShare"))
;
```

Departures from CAPRI: none.

<a id="e8"></a>
## p_ghgMiti (l. 225-231)

CAPRI-MOD: `capri_mod/supply/equations/grass_miti_biochar.py`, `pmpParlin_biochar`: beta = pmpParlin of biochar (no costsaving0: biochar.gms reads no calibration run).

```gams
p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","pmpParlin")
        $ (mitiTech_map(rs,"uaarMiti","bioChar","co2seq") and (NOT p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","pmpParlin")))
  = p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","Subs0")
   - p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","costParLin")
   - p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","pmpParSqr")
   * p_ghgMiti(rs,"uaarMiti","bioChar","co2seq","iniShare")
;
```

Departures from CAPRI: none.
