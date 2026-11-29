# envind/tillage.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/envind/tillage.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 7 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [316-321](#e1) | `p_tillageCover` | `capri_mod.supply.equations.tillage.p_tillageCover_shares` | ported |
| [329](#e2) | `p_ghgMiti` | `capri_mod.supply.equations.tillage.IniShare_till` | ported |
| [640-644](#e3) | `p_ghgMiti` | `capri_mod.supply.equations.tillage.MaxIncrease_till` | ported |
| [671-750](#e4) | `p_ghgMiti` | `capri_mod.supply.equations.tillage.relSubs_till` | ported |
| [765-773](#e5) | `p_ghgMiti` | `capri_mod.supply.equations.tillage.Subs_till` | ported |
| [825-831](#e6) | `p_ghgMiti` | `capri_mod.supply.equations.tillage.pmpParsqr_till` | ported |
| [834-842](#e7) | `p_ghgMiti` | `capri_mod.supply.equations.tillage.pmpParlin_till` | ported |

<a id="e1"></a>
## p_tillageCover (l. 316-321)

CAPRI-MOD: `capri_mod/supply/equations/tillage.py`, `p_tillageCover_shares`: p_tillageCover(SRNUTS2, Till) as tillage.gms makes it a share of the three tillage practices (l. 316-321).

```gams
p_tillageCover(SRNUTS2,Till) = max(0,p_tillageCover(SRNUTS2,Till));

* make sure that the shares of tillage practices add up to 1
p_tillageCover(SRNUTS2,Till) $ sum(till1,p_tillageCover(SRNUTS2,Till1))
    = p_tillageCover(SRNUTS2,Till) / sum(till1,p_tillageCover(SRNUTS2,Till1));
```

Departures from CAPRI: none.

<a id="e2"></a>
## p_ghgMiti (l. 329)

CAPRI-MOD: `capri_mod/supply/equations/tillage.py`, `IniShare_till`: p_ghgMiti(ru, cropMiti, tech, co2seq, IniShare) of ConsTill, NoTill and noc (l. 329, 363-367; premCapMitTech off).

```gams
p_ghgMiti(ru,"cropMiti",MitiTechTill,"co2seq","IniShare") = sum(map_TillTech(TillCov,MitiTechTill),p_tillageCover(ru,TillCov));
...
p_ghgMiti(ru,"cropMiti","noc","co2seq","IniShare") = 1 - sum(mitiTechTill,p_ghgMiti(ru,"cropMiti",mitiTechTill,"co2seq","IniShare"));

p_ghgMiti(ru,"cropMiti","noc","co2seq","IniShare") $ ((not p_ghgMiti(ru,"cropMiti","noc","co2seq","IniShare"))
                                                  and (not sum(mitiTechTill,p_ghgMiti(ru,"cropMiti",mitiTechTill,"co2seq","IniShare"))))
                                                   = 1;
```

Departures from CAPRI: none.

<a id="e3"></a>
## p_ghgMiti (l. 640-644)

CAPRI-MOD: `capri_mod/supply/equations/tillage.py`, `MaxIncrease_till`: p_ghgMiti(rs, cropMiti, tech, co2seq, MaxIncrease) (l. 640-644).

```gams
p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","MaxIncrease")
  $ p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","MaxShare")
  = max(1.E-4, (p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","MaxShare")-p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","IniShare"))
             /  p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","MaxShare"));
```

Departures from CAPRI: none.

<a id="e4"></a>
## p_ghgMiti (l. 671-750)

CAPRI-MOD: `capri_mod/supply/equations/tillage.py`, `relSubs_till`: (relSubs0, relSubs1, case) of a tillage option (l. 664-750): the four cases by the sign of the full unit cost kappa = costParLin - costsaving0 and whether the initial share is positive.

```gams
*     -- case 1: unit cost and observed shares are positive
p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","relSubs1")
  $ (  (  ((p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costParLin")-p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costsaving0")) gt 0)
       or (p_ghgMiti(rs,"cropMiti",MitiTechTill,"othImpact","cropyld") ne 1))
     $ (p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","IniShare") gt 0)
     $ mitiTech_map(rs,"cropMiti",MitiTechTill,"co2seq") )
   = (0.8 $ ((p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costParLin")-p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costsaving0")) gt 0)
     -0.8 $ ((p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costParLin")-p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costsaving0")) lt 0))
   * %sensFac%
   * p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","MaxIncrease")
   ;

*     -- case 2: full unit cost is negative and observed share is positive, but < MaxShare
p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","relSubs1")
  $ (  ((p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costParLin")-p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costsaving0"))  lt 0)
    $ (p_ghgMiti(rs,"cropMiti",MitiTechTill,"othImpact","cropyld") eq 1)
    $ (p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","IniShare") gt 0)
    $ mitiTech_map(rs,"cropMiti",MitiTechTill,"co2seq") )
  = -0.2
  * %sensFac%
  * p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","MaxIncrease")
  ;

*     -- case 3: unit cost is positive and observed share is zero
p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","relSubs1")
  $ (  (  ((p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costParLin")-p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costsaving0")) gt 0)
       or (p_ghgMiti(rs,"cropMiti",MitiTechTill,"othImpact","cropyld") ne 1))
     $ (p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costParLin") lt 0)
     $ (p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","IniShare") eq 0)
    $ mitiTech_map(rs,"cropMiti",MitiTechTill,"co2seq") )
   = (1.2 $ ((p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costParLin")-p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costsaving0")) gt 0)
     -1.2 $ ((p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costParLin")-p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costsaving0")) lt 0))
    * %sensFac%
    ;
p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","relSubs0")
  $ (  (  ((p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costParLin")-p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costsaving0")) gt 0)
       or (p_ghgMiti(rs,"cropMiti",MitiTechTill,"othImpact","cropyld") ne 1))
     $ (p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","IniShare") eq 0)
     $ mitiTech_map(rs,"cropMiti",MitiTechTill,"co2seq") )
   = (0.2 $ ((p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costParLin")-p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costsaving0")) gt 0)
     -0.2 $ ((p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costParLin")-p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costsaving0")) lt 0))
     * %sensFac%;

*     -- case 4: unit cost is negative, but observed share is nonetheless zero
p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","relSubs1")
  $ (  ((p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costParLin")-p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costsaving0")) lt  0)
    $ (p_ghgMiti(rs,"cropMiti",MitiTechTill,"othImpact","cropyld") eq 1)
    $ (p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costParLin") lt 0)
    $ (p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","IniShare") eq 0)
    $ mitiTech_map(rs,"cropMiti",MitiTechTill,"co2seq") )
  = -0.5
  * %sensFac%
                      ;
p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","relSubs0")
  $ (  ((p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costParLin")-p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costsaving0")) lt  0)
    $ (p_ghgMiti(rs,"cropMiti",MitiTechTill,"othImpact","cropyld") eq 1)
    $ (p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costParLin") lt 0)
    $ (p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","IniShare") eq 0)
    $ mitiTech_map(rs,"cropMiti",MitiTechTill,"co2seq") )
   = -0.1
   * %sensFac%
                      ;
```

Departures from CAPRI: none.

<a id="e5"></a>
## p_ghgMiti (l. 765-773)

CAPRI-MOD: `capri_mod/supply/equations/tillage.py`, `Subs_till`: Subs0 or Subs1 of a tillage option (l. 757-773 and 810-818: the same statement for each): the relative subsidy times the full unit cost, or times the accounting cost where that is larger, or times costParLin where kappa < 0.

```gams
p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","Subs0")
= p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","relSubs0")
* (max( (p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costParLin")-p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costsaving0")),
      abs(p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costParLin")))
  $ ((p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costParLin")-p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costsaving0")) gt 0)
  + p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costParLin")
  $ ((p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costParLin")-p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costsaving0")) lt 0)
   );
```

Departures from CAPRI: none.

<a id="e6"></a>
## p_ghgMiti (l. 825-831)

CAPRI-MOD: `capri_mod/supply/equations/tillage.py`, `pmpParsqr_till`: gamma = pmpParsqr of a tillage option (l. 825-831).

```gams
p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","pmpParsqr")
        $ (mitiTech_map(rs,"cropMiti",MitiTechTill,"co2seq") and (NOT p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costParsqr"))
        and (NOT p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","pmpParsqr"))
        and (p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","MaxShare")-p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","IniShare")))
  = (p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","Subs1") - p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","Subs0"))
  / (p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","MaxShare")-p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","IniShare"))
;
```

Departures from CAPRI: none (costParsqr and a prior pmpParsqr are empty for the tillage options).

<a id="e7"></a>
## p_ghgMiti (l. 834-842)

CAPRI-MOD: `capri_mod/supply/equations/tillage.py`, `pmpParlin_till`: beta = pmpParlin of a tillage option (l. 836-842): the first-order condition costParLin - costsaving0 - Subs0 + beta + gamma m0 = 0 at the initial share.

```gams
*     beta  = subs0-costparlin+sav0-gamma*m0
*     NOTE: For beta we have to add the endogenous cost in the initial point "costsaving0", otherwise calibration is impossible
  p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","pmpParlin")
          $ (mitiTech_map(rs,"cropMiti",MitiTechTill,"co2seq") and (NOT p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","pmpParlin")))
    = p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","Subs0")
     - p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costParLin")
     + p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","costsaving0")
     - p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","pmpParSqr")
     * p_ghgMiti(rs,"cropMiti",MitiTechTill,"co2seq","iniShare")
  ;
```

Departures from CAPRI: none here. In the regional model the linear term is calibrated again at the base with the model's own marginal value of the share in place of costsaving0 (CapriRegionalNLP.calibrate, DEP-30's rule: the first-order condition at the initial share Subs0).
