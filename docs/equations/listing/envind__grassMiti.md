# envind/grassMiti.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/envind/grassMiti.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 9 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [35-36](#e1) | `p_manRumTot` | `capri_mod.supply.equations.grass_miti_biochar.p_manRumTot` | ported |
| [37-39](#e2) | `p_manRumGraz` | `capri_mod.supply.equations.grass_miti_biochar.p_manRumGraz` | ported |
| [41-50](#e3) | `p_ghgMiti` | `capri_mod.supply.equations.grass_miti_biochar.shares_rotGraz` | ported |
| [54](#e4) | `p_ghgMiti` | `capri_mod.supply.equations.grass_miti_biochar.othImpact_co2seq_rotGraz` | ported |
| [86-89](#e5) | `p_ghgMiti` | `capri_mod.supply.equations.grass_miti_biochar.MaxIncrease_rotGraz` | ported |
| [99-178](#e6) | `p_ghgMiti` | `capri_mod.supply.equations.grass_miti_biochar.relSubs_rotGraz` | ported |
| [186-190](#e7) | `p_ghgMiti` | `capri_mod.supply.equations.grass_miti_biochar.Subs_rotGraz` | ported |
| [212-218](#e8) | `p_ghgMiti` | `capri_mod.supply.equations.grass_miti_biochar.pmpParsqr_rotGraz` | ported |
| [223-229](#e9) | `p_ghgMiti` | `capri_mod.supply.equations.grass_miti_biochar.pmpParlin_rotGraz` | ported |

<a id="e1"></a>
## p_manRumTot (l. 35-36)

CAPRI-MOD: `capri_mod/supply/equations/grass_miti_biochar.py`, `p_manRumTot`: p_manRumTot(ru): the ruminants' manure N per ha of grassland and other arable fodder, capped at 170 kg. LEVL, MANN {MRUMI: value} (DATA at Y); area: the grassland activities' (GRSACT) and OFAR's levels.

```gams
p_manRumTot(ru) $ (sum(grsact,data(ru,grsact,"levl","y")) + data(ru,"ofar","levl","y"))
    =  min(170, sum(mrumi,data(ru,mrumi,"levl","y") * data(ru,mrumi,"mann","y")) / (sum(grsact,data(ru,grsact,"levl","y")) + data(ru,"ofar","levl","y")));
```

Departures from CAPRI: none.

<a id="e2"></a>
## p_manRumGraz (l. 37-39)

CAPRI-MOD: `capri_mod/supply/equations/grass_miti_biochar.py`, `p_manRumGraz`: p_manRumGraz(ru): the grazing ruminants' manure N per ha of grassland and other arable fodder, capped at 170 kg; TypeShareGraz {MRUMI: p_Nemidat(ms, MRUMI, N, TypeShare, GRAZ)} of the member state.

```gams
p_manRumGraz(ru) $ (sum(grsact,data(ru,grsact,"levl","y")) + data(ru,"ofar","levl","y"))
    =  min(170, sum((mrumi,ms) $ map_rr(ms,ru),p_Nemidat(ms,mrumi,"N","TypeShare","GRAZ") * data(ru,mrumi,"levl","y") * data(ru,mrumi,"mann","y"))
    / (sum(grsact,data(ru,grsact,"levl","y")) + data(ru,"ofar","levl","y")));
```

Departures from CAPRI: none.

<a id="e3"></a>
## p_ghgMiti (l. 41-50)

CAPRI-MOD: `capri_mod/supply/equations/grass_miti_biochar.py`, `shares_rotGraz`: rotGraz's MaxShare (the grazing manure's share), its initial share (a third of it, CAPRI's provisional assumption) and noc's.

```gams
p_ghgMiti(ru,"grasMiti","rotGraz","co2seq","MaxShare") $ p_manRumTot(ru)
    = p_manRumGraz(ru) / p_manRumTot(ru);

* the speccification of the initial share of rotational grazing is difficult to assess withou data
* provisionally, we assume that 1/3 of grazing is done by rotatinal grazing
p_ghgMiti(ru,"grasMiti","rotGraz","co2seq","iniShare") = p_ghgMiti(ru,"grasMiti","rotGraz","co2seq","MaxShare") / 3;

p_ghgMiti(ru,"grasMiti","noc","co2seq","MaxShare") = p_ghgMiti(ru,"grasMiti","rotGraz","co2seq","MaxShare");

p_ghgMiti(ru,"grasMiti","noc","co2seq","iniShare") = 1 - p_ghgMiti(ru,"grasMiti","rotGraz","co2seq","iniShare");
```

Departures from CAPRI: none.

<a id="e4"></a>
## p_ghgMiti (l. 54)

CAPRI-MOD: `capri_mod/supply/equations/grass_miti_biochar.py`, `othImpact_co2seq_rotGraz`: rotGraz's soil carbon gained per ha of grassland, unit share and year, t CO2 (negative): +28% of the grassland's soil carbon (Byrnes et al. 2018) over at least 20 years.

```gams
p_ghgMiti(ru,"grasMiti","rotGraz","othImpact","co2seq") = (-1) * p_socGrassManag(ru,"gras") * 0.28 / max(20,(CALYEA("20%SIM%")-CALYEA("BAS"))) * 44/12;
```

Departures from CAPRI: none.

<a id="e5"></a>
## p_ghgMiti (l. 86-89)

CAPRI-MOD: `capri_mod/supply/equations/grass_miti_biochar.py`, `MaxIncrease_rotGraz`: rotGraz's MaxIncrease.

```gams
p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","MaxIncrease")
  $ p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","MaxShare")
  = max(1.E-4, (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","MaxShare")-p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","IniShare"))
             /  p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","MaxShare"));
```

Departures from CAPRI: none.

<a id="e6"></a>
## p_ghgMiti (l. 99-178)

CAPRI-MOD: `capri_mod/supply/equations/grass_miti_biochar.py`, `relSubs_rotGraz`: (relSubs0, relSubs1, case) of rotGraz: CAPRI's four cases on its own cost, revenue and initial share.

```gams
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
```

Departures from CAPRI: none.

<a id="e7"></a>
## p_ghgMiti (l. 186-190)

CAPRI-MOD: `capri_mod/supply/equations/grass_miti_biochar.py`, `Subs_rotGraz`: Subs0 or Subs1 of rotGraz.

```gams
p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","Subs0")
= p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","relSubs0")* p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","costParLin");

p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","Subs1")
= p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","relSubs1") * p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","costParLin");
```

Departures from CAPRI: none.

<a id="e8"></a>
## p_ghgMiti (l. 212-218)

CAPRI-MOD: `capri_mod/supply/equations/grass_miti_biochar.py`, `pmpParsqr_rotGraz`: gamma = pmpParsqr of rotGraz.

```gams
p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","pmpParsqr")
        $ (mitiTech_map(rs,"grasMiti","rotGraz","co2seq") and (NOT p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","costParsqr"))
        and (NOT p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","pmpParsqr"))
        and (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","MaxShare")-p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","IniShare")))
  = (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","Subs1") - p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","Subs0"))
  / (p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","MaxShare")-p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","IniShare"))
;
```

Departures from CAPRI: none.

<a id="e9"></a>
## p_ghgMiti (l. 223-229)

CAPRI-MOD: `capri_mod/supply/equations/grass_miti_biochar.py`, `pmpParlin_rotGraz`: beta = pmpParlin of rotGraz (no costsaving0: grassMiti.gms reads no calibration run).

```gams
p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","pmpParlin")
        $ (mitiTech_map(rs,"grasMiti","rotGraz","co2seq") and (NOT p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","pmpParlin")))
  = p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","Subs0")
   - p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","costParLin")
   - p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","pmpParSqr")
   * p_ghgMiti(rs,"grasMiti","rotGraz","co2seq","iniShare")
;
```

Departures from CAPRI: none.
