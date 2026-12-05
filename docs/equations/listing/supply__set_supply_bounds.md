# supply/set_supply_bounds.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/supply/set_supply_bounds.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 5 quoted blocks, 0 of them equations; 2 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [160](#e1) | `v_actLevl_up_FALL` | `capri_mod.supply.equations.set_supply_bounds.v_actLevl_up_FALL` | departure |
| [180-189](#e2) | `v_pestiPerHa_bounds` | `capri_mod.supply.equations.supply_model.pesticides.v_pestiPerHa_bounds` | ported |
| [192-198](#e3) | `v_pestiQuantReg_bounds` | `capri_mod.supply.equations.supply_model.pesticides.v_pestiQuantReg_bounds` | ported |
| [200-207](#e4) | `v_yldPestFac_bounds` | `capri_mod.supply.equations.supply_model.pesticides.v_yldPestFac_bounds` | ported |
| [240-243](#e5) | `v_emiLoss_bounds` | `capri_mod.supply.equations.set_supply_bounds.v_emiLoss_bounds` | departure |

<a id="e1"></a>
## v_actLevl_up_FALL (l. 160)

CAPRI-MOD: `capri_mod/supply/equations/set_supply_bounds.py`, `v_actLevl_up_FALL`: v_actLevl.up(REGIONS, "FALL", A) under the landscape floor: half of the region's UAA (share: FALL_FLOOR_UP_SHARE), per technology (the model's activity the sum of its technologies, n_technologies).

```gams
v_actLevl.up(%REGIONS%,"FALL",A) $ (DATA(%REGIONS%,"FALL","FLOOR","Y") $ v_actLevl.L(%REGIONS%,"uaar","T")) = .5*v_actLevl.L(%REGIONS%,"uaar","T");
```

Departures from CAPRI: UAAR the baseline's, as the floor's (greendeal/landscape.py p_baselineDataout_UAAR; the caller's), where CAPRI takes the current level of the solve, v_actLevl.L(uaar); the region's land data (the four land types of land_availability.csv) until 5 December 2026 (KNOWN_ISSUES K258).

<a id="e2"></a>
## v_pestiPerHa_bounds (l. 180-189)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/pesticides.py`, `v_pestiPerHa_bounds`: The application's bounds: fixed at its level, free in [0, 10] x its level where the cell is endogenous and no scenario shifter (ScenShifterPos_COLS) acts on the aggregate's input.

```gams
$iftheni.Pes31 %PEST_DISAGG%==ON
        v_pestiPerHa.fx(%regions%,MCACT,pestoAgg,A) = v_pestiPerHa.l(%regions%,MCACT,pestoAgg,A) ;
        v_pestiPerHa.Lo(%REGIONS%,MCACT,pestoAgg,A) $ ( p_pestPar(%REGIONS%,MCACT,pestoAgg,A,"Endogenous")
                                                      $ (not sum(ScenShifterPos_COLS,DATA(%REGIONS%,MCACT,pestoAgg,ScenShifterPos_COLS)))
                                                      )
           =  v_pestiPerHa.l(%regions%,MCACT,pestoAgg,A) * .0;
        v_pestiPerHa.up(%REGIONS%,MCACT,pestoAgg,A) $ (p_pestPar(%REGIONS%,MCACT,pestoAgg,A,"Endogenous")
                                                      $ (not sum(ScenShifterPos_COLS,DATA(%REGIONS%,MCACT,pestoAgg,ScenShifterPos_COLS)))
                                                      )
           =  v_pestiPerHa.l(%regions%,MCACT,pestoAgg,A) * 10;
```

In CAPRI-MOD's notation: (lo, up) = (a0, a0), or (0, 10 a0) where endogenous and not shifted. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e3"></a>
## v_pestiQuantReg_bounds (l. 192-198)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/pesticides.py`, `v_pestiQuantReg_bounds`: The regional use's bounds: [0, 10] x its level for an aggregate; the total at most the sum of the aggregates' upper bounds, or the quota DATA(r, "QUTS", "pestotal", "y") where it is set.

```gams
*        Input coefficient in kg/ha times area in kha = quantity in tons (lower bound = zero in case of prohibitive policies)
        v_pestiQuantReg.lo(%regions%,pestoAgg) = 0*v_pestiQuantReg.l(%regions%,pestoAgg);
        v_pestiQuantReg.up(%regions%,pestoAgg) = 10*v_pestiQuantReg.l(%regions%,pestoAgg);

        v_pestiQuantReg.lo(%regions%,"pestotal") = 0;
        v_pestiQuantReg.up(%regions%,"pestotal") = sum(pestoagg,v_pestiQuantReg.up(%regions%,pestoAgg))  ;
        v_pestiQuantReg.up(%regions%,"pestotal") $ DATA(%regions%,"QUTS","pestotal","y") = DATA(%regions%,"QUTS","pestotal","y");
```

In CAPRI-MOD's notation: an aggregate (0, 10 q0); the total (0, QUTS or the sum of the aggregates' 10 q0): call with level the sum of the aggregates' levels. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e4"></a>
## v_yldPestFac_bounds (l. 200-207)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/pesticides.py`, `v_yldPestFac_bounds`: The yield factor's bounds: fixed at 1 (its level at the calibration point, prep_sim.gms l. 270-271), free in [0.1, 2] x 1 where an aggregate of the crop's technology has an application and a slope (SlopLin).

```gams
*        Yield factors may vary endogenously if this a slope parameter for at least one pesticide type:
        v_yldPestFac.lo(%REGIONS%,MCACT,A) $ SUM(pestoAgg $ ( v_pestiPerHa.l(%regions%,MCACT,pestoAgg,A)
                                                            $ p_pestPar(%regions%,MCACT,pestoAgg,A,"SlopLin")),1)

           = .1*v_yldPestFac.l(%REGIONS%,MCACT,A);
        v_yldPestFac.up(%REGIONS%,MCACT,A) $ SUM(pestoAgg $ ( v_pestiPerHa.l(%regions%,MCACT,pestoAgg,A)
                                                            $ p_pestPar(%regions%,MCACT,pestoAgg,A,"SlopLin")),1)
           = 2.*v_yldPestFac.l(%REGIONS%,MCACT,A);
```

In CAPRI-MOD's notation: (0.1, 2) where has_slope, else (1, 1). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e5"></a>
## v_emiLoss_bounds (l. 240-243)

CAPRI-MOD: `capri_mod/supply/equations/set_supply_bounds.py`, `v_emiLoss_bounds`: v_emiLoss.lo / .up (RU, AACT, allmat, EMTYPE): a loss share of the nitrogen cascade held within [0, 1].

```gams
$ifi %ghgAbatement%==on        v_emiLoss.lo(%REGIONS%,AACT,allmat,EMTYPE) = 0;
$ifi %ghgAbatement%==on        v_emiLoss.lo(%REGIONS%,"NETF",allmat,EMTYPE) = 0;
$ifi %ghgAbatement%==on        v_emiLoss.up(%REGIONS%,AACT,allmat,EMTYPE) = 1;
$ifi %ghgAbatement%==on        v_emiLoss.up(%REGIONS%,"NETF",allmat,EMTYPE) = 1;
```

In CAPRI-MOD's notation: s' = min(max(s, 0), 1). Departures from CAPRI: CAPRI bounds the variables of its NLP; the accounts clip the cascade's shares evaluated at the solution (the same values where the bounds bind).

Departures from CAPRI: CAPRI bounds the variables of its NLP; the accounts clip the cascade's shares evaluated at the solution (the same values where the bounds bind).
