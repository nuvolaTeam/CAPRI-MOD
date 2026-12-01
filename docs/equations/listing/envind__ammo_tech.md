# envind/ammo_tech.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/envind/ammo_tech.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 7 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [2353-2354](#e1) | `p_ghgMiti` | `capri_mod.supply.equations.ammo_tech.MaxShare_UreaSubst` | ported |
| [2358-2361](#e2) | `p_ghgMiti` | `capri_mod.supply.equations.ammo_tech.othImpact_NH3SYN_UreaSubst` | ported |
| [2372-2375](#e3) | `p_ghgMiti` | `capri_mod.supply.equations.ammo_tech.costParLin_UreaSubst` | ported |
| [2863-2945](#e4) | `p_ghgMiti` | `capri_mod.supply.equations.ammo_tech.relSubs_ammTech` | ported |
| [2949-2950](#e5) | `p_ghgMiti` | `capri_mod.supply.equations.ammo_tech.Subs_ammTech` | ported |
| [3041-3047](#e6) | `p_ghgMiti` | `capri_mod.supply.equations.ammo_tech.pmpParsqr_UreaSubst` | ported |
| [3100-3107](#e7) | `p_ghgMiti` | `capri_mod.supply.equations.ammo_tech.pmpParlin_UreaSubst` | ported |

<a id="e1"></a>
## p_ghgMiti (l. 2353-2354)

CAPRI-MOD: `capri_mod/supply/equations/ammo_tech.py`, `MaxShare_UreaSubst`: p_ghgMiti(rs, cropMiti, UreaSubst, nh3syn, MaxShare): the member state's share of urea in its mineral N.

```gams
p_ghgMiti(rs,"cropMiti","UreaSubst","nh3syn","IniShare") = 0;
p_ghgMiti(rs,"cropMiti","UreaSubst","nh3syn","MaxShare") = sum(map_rr(nuts0,rs), p_fracUseFert(nuts0,"Ureum"));
```

Departures from CAPRI: none (IniShare 0).

<a id="e2"></a>
## p_ghgMiti (l. 2358-2361)

CAPRI-MOD: `capri_mod/supply/equations/ammo_tech.py`, `othImpact_NH3SYN_UreaSubst`: p_ghgMiti(rs, cropMiti, UreaSubst, othImpact, nh3syn): the NH3 emission factor of urea less that of the other mineral fertilisers, the option's term in GASTOTNETF_ (supply/supply_model.gms l. 3368-3377).

```gams
p_ghgMiti(rs,"cropMiti","UreaSubst","nh3syn","qemitt")
   = sum(map_rr(nuts0,rs) $ p_emFracFert(nuts0,"NH3","Ureum"),p_emFracFert(nuts0,"NH3","Other") / p_emFracFert(nuts0,"NH3","Ureum"));
p_ghgMiti(rs,"cropMiti","UreaSubst","othImpact","nh3syn")
   = sum(map_rr(nuts0,rs),p_emFracFert(nuts0,"NH3","Ureum") - p_emFracFert(nuts0,"NH3","Other"));
```

Departures from CAPRI: none.

<a id="e3"></a>
## p_ghgMiti (l. 2372-2375)

CAPRI-MOD: `capri_mod/supply/equations/ammo_tech.py`, `costParLin_UreaSubst`: p_ghgMiti(rs, cropMiti, UreaSubst, nh3syn, costParLin): EUR per t of N switched, the price of the other mineral fertilisers less urea's (Reis et al. 2015: urea 289 EUR per t of urea in 2007, x 60/28 per t of N, inflated to the base year).

```gams
p_ghgMiti(rs,"cropMiti","UreaSubst","nh3syn","costParLin")
   = sum(map_rr(nuts0,rs) $ p_fracUseFert(nuts0,"Other"),[data(NUTS0,"UVAG","NITF","BAS")
     - 289 * 60 / 28 * p_infl**(CALYEA("BAS")-CALYEA("2007")) * (p_fracUseFert(nuts0,"Ureum") + p_fracUseFert(nuts0,"Other"))]
     / p_fracUseFert(nuts0,"Other"));
```

Departures from CAPRI: none here. (CAPRI does not inflate this cost to the simulation year: ammo_tech.gms l. 3355-3358 inflates the animals' options only, and ghgMiti.gms's inflation, l. 155-158, runs before ammo_tech.gms. The model keeps the base-year figure as the real cost of every year, register FIX-17; CAPRI's form with supply.urea_cost_as_coded, the figure over the year's deflator, supply/abatement.py urea_cost_money.)

<a id="e4"></a>
## p_ghgMiti (l. 2863-2945)

CAPRI-MOD: `capri_mod/supply/equations/ammo_tech.py`, `relSubs_ammTech`: (relSubs0, relSubs1, case) of an ammonia option (envind/ammo_tech.gms l. 2863-2945; mitiTechAmm, UreaSubst among them).

```gams
*     -- case 1: unit cost and observed shares are positive (without revenues)
  p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"relSubs1")
          $ (  (    (p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"costParLin") gt 0)
                and (p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"revenue") eq 0)   )
             $ (p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"IniShare") gt 0)
             $ mitiTech_map(rs,pact,mitiTechAmm,targAmm) )
           = 0.8
 * %sensFac%
           * p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"MaxIncrease")
           ;
*     -- case 2: unit cost is negative or we have revenues and observed share is positive, but < MaxShare
  p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"relSubs1")
          $ (  (    (p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"costParLin") lt 0)
                 or (p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"revenue") gt 0)     )
             $ (p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"IniShare") gt 0)
             $ mitiTech_map(rs,pact,mitiTechAmm,targAmm) )
           = (-0.2 $ (p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"costParLin") lt 0)
              +0.2 $ ((p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"revenue")
                      *p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"costParLin")) gt 0) )
           * %sensFac%
           * p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"MaxIncrease")
           ;
*     -- case 3: unit cost is positive and observed share is zero
  p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"relSubs1")
          $ (  ((p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"costParLin")) gt 0)
             $ (p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"IniShare") eq 0)
            $ mitiTech_map(rs,pact,mitiTechAmm,targAmm) )        = 1.2 * %sensFac%
            ;
  p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"relSubs0")
          $ (  ((p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"costParLin")) gt 0)
             $ (p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"IniShare") eq 0)
             $ mitiTech_map(rs,pact,mitiTechAmm,targAmm) )        = 0.2 * %sensFac%;
*     -- case 4: unit cost is negative or we have revenues, but observed share is nonetheless zero
  p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"relSubs1")
          $ (  (    (p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"costParLin") lt 0)
                 or (p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"revenue") gt 0)     )
             $ (p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"IniShare") eq 0)
             $ mitiTech_map(rs,pact,mitiTechAmm,targAmm) )
           = (-0.5 $ (p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"costParLin") lt 0)
              +0.5 $ ((p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"revenue")
                      *p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"costParLin")) gt 0) )
           * %sensFac%
                      ;
  p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"relSubs0")
          $ (  (    (p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"costParLin") lt 0)
                 or (p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"revenue") gt 0)     )
             $ (p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"IniShare") eq 0)
             $ mitiTech_map(rs,pact,mitiTechAmm,targAmm) )
           = (-0.1 $ (p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"costParLin") lt 0)
              +0.1 $ ((p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"revenue")
                      *p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"costParLin")) gt 0) )
           * %sensFac%
                      ;
```

Departures from CAPRI: none.

<a id="e5"></a>
## p_ghgMiti (l. 2949-2950)

CAPRI-MOD: `capri_mod/supply/equations/ammo_tech.py`, `Subs_ammTech`: Subs0 or Subs1 of an ammonia option: the relative subsidy times costParLin.

```gams
p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"Subs0")
= p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"relSubs0")* p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"costParLin");
...
p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"Subs1")
= p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"relSubs1") * p_ghgMiti(rs,pact,mitiTechAmm,targAmm,"costParLin");
```

Departures from CAPRI: none (premCapMitTech off: the RDP premiums of l. 2954-2971 do not apply).

<a id="e6"></a>
## p_ghgMiti (l. 3041-3047)

CAPRI-MOD: `capri_mod/supply/equations/ammo_tech.py`, `pmpParsqr_UreaSubst`: gamma = pmpParsqr of the urea substitution (l. 3041-3047).

```gams
p_ghgMiti(rs,"cropMiti","UreaSubst",targAmm,"pmpParsqr")
        $ (mitiTech_map(rs,"cropMiti","UreaSubst",targAmm) and (NOT p_ghgMiti(rs,"cropMiti","UreaSubst",targAmm,"costParsqr"))
        and (NOT p_ghgMiti(rs,"cropMiti","UreaSubst",targAmm,"pmpParsqr"))
        and (p_ghgMiti(rs,"cropMiti","UreaSubst",targAmm,"MaxShare")-p_ghgMiti(rs,"cropMiti","UreaSubst",targAmm,"IniShare")))
  = (p_ghgMiti(rs,"cropMiti","UreaSubst",targAmm,"Subs1") - p_ghgMiti(rs,"cropMiti","UreaSubst",targAmm,"Subs0"))
  / (p_ghgMiti(rs,"cropMiti","UreaSubst",targAmm,"MaxShare")-p_ghgMiti(rs,"cropMiti","UreaSubst",targAmm,"IniShare"))
  -  p_ghgMiti(rs,"cropMiti","UreaSubst",targAmm,"costParsqr")
;
```

Departures from CAPRI: none.

<a id="e7"></a>
## p_ghgMiti (l. 3100-3107)

CAPRI-MOD: `capri_mod/supply/equations/ammo_tech.py`, `pmpParlin_UreaSubst`: beta = pmpParlin of the urea substitution (l. 3100-3107): the first-order condition at the initial share with the subsidy Subs0.

```gams
p_ghgMiti(rs,"cropMiti","UreaSubst",targAmm,"pmpParlin")
        $ (mitiTech_map(rs,"cropMiti","UreaSubst",targAmm) and (NOT p_ghgMiti(rs,"cropMiti","UreaSubst",targAmm,"pmpParlin")))
  =  p_ghgMiti(rs,"cropMiti","UreaSubst",targAmm,"revenue")
   - p_ghgMiti(rs,"cropMiti","UreaSubst",targAmm,"costParLin")
   + p_ghgMiti(rs,"cropMiti","UreaSubst",targAmm,"Subs0")
   - ( p_ghgMiti(rs,"cropMiti","UreaSubst",targAmm,"costParSqr")
     + p_ghgMiti(rs,"cropMiti","UreaSubst",targAmm,"pmpParSqr"))
   * p_ghgMiti(rs,"cropMiti","UreaSubst",targAmm,"iniShare")
;
```

Departures from CAPRI: none here. In the regional model the linear term is calibrated again at the base with the model's own marginal value of the share (CapriRegionalNLP.calibrate, DEP-30's rule: the first-order condition at the initial share Subs0), as CAPRI's ammonia options are with costsavings0 (l. 3366-3379; not applied to UreaSubst there, whose saving of N CAPRI's notional calibration leaves out).
