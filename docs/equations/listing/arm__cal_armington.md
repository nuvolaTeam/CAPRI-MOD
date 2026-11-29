# arm/cal_armington.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/arm/cal_armington.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 4 quoted blocks, 0 of them equations; 4 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [39-42](#e1) | `v_arm2Price` | `capri_mod.market.equations.cal_armington.v_arm2Price` | the module's |
| [46-50](#e2) | `p_dpCESTrade` | `capri_mod.market.equations.cal_armington.p_dpCESTrade_bilateral` | the module's |
| [53-57](#e3) | `p_dpCESTrade` | `capri_mod.market.equations.cal_armington.p_dpCESTrade_domestic` | the module's |
| [60-64](#e4) | `p_dpCESTrade` | `capri_mod.market.equations.cal_armington.p_dpCESTrade_RW` | the module's |

<a id="e1"></a>
## v_arm2Price (l. 39-42)

CAPRI-MOD: `capri_mod/market/equations/cal_armington.py`, `v_arm2Price`: The import aggregate's price at the calibration point (arm/cal_armington.gms l. 39-42), the imports' value over their quantity, val / M. Elementwise.

```gams
v_arm2Quant.l(RM,XXX) = sum(RM1 $ (p_tradeFlows(RM,RM1,XXX,"Cur") and (not sameas(RM,RM1))),  v_tradeFlows.l(RM,RM1,XXX));
v_arm2Val.l(RM,XXX)   = sum(RM1 $ (p_tradeFlows(RM,RM1,XXX,"Cur") and (not sameas(RM,RM1))),  v_tradeFlows.l(RM,RM1,XXX)*v_impPrice.l(RM,RM1,XXX));
v_arm2Price.l(RM,XXX) $ v_arm2Quant.l(RM,XXX) = v_arm2Val.l(RM,XXX)/v_arm2Quant.l(RM,XXX);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/cal_armington.py](#m-capri-mod-market-equations-cal-armington-py)).

<a id="e2"></a>
## p_dpCESTrade (l. 46-50)

CAPRI-MOD: `capri_mod/market/equations/cal_armington.py`, `p_dpCESTrade_bilateral`: p_dpCESTrade(RM, RM1, XXX) of a bilateral flow (arm/cal_armington.gms l. 46-50): (X / M) (P / PM)^s2. Elementwise.

```gams
p_dpCESTrade(RM,RM1,XXX) $ (p_tradeFlows(RM,RM1,XXX,"Cur") and (not sameas(RM,RM1)))
     = v_tradeFlows.l(RM,RM1,XXX)/(  v_arm2Quant.l(RM,XXX)
             * [ v_arm2Price.l(RM,XXX) / v_impPrice.l(RM,RM1,XXX) ] ** p_rhoArm2(RM,XXX));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/cal_armington.py](#m-capri-mod-market-equations-cal-armington-py)).

<a id="e3"></a>
## p_dpCESTrade (l. 53-57)

CAPRI-MOD: `capri_mod/market/equations/cal_armington.py`, `p_dpCESTrade_domestic`: p_dpCESTrade(RM, RM, XXX), the domestic sales' share (arm/cal_armington.gms l. 53-57): DS / D (Pd / PA)^s1. Elementwise.

```gams
p_dpCESTrade(RM,RM,XXX) $ (p_tradeFlows(RM,RM,XXX,"Cur") )
     = v_domSales.l(RM,XXX)/(  v_arm1Quant.l(RM,XXX)
             * [ v_arm1Price.l(RM,XXX) / v_marketPrice.l(RM,XXX) ] ** p_rhoArm1(RM,XXX));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/cal_armington.py](#m-capri-mod-market-equations-cal-armington-py)).

<a id="e4"></a>
## p_dpCESTrade (l. 60-64)

CAPRI-MOD: `capri_mod/market/equations/cal_armington.py`, `p_dpCESTrade_RW`: p_dpCESTrade(RM, "RW", XXX), the import aggregate's share (arm/cal_armington.gms l. 60-64): M / D (PM / PA)^s1. Elementwise.

```gams
p_dpCESTrade(RM,"RW",XXX) $ (v_arm2Quant.l(RM,XXX) )
     = v_arm2Quant.l(RM,XXX)/(  v_arm1Quant.l(RM,XXX)
             * [ v_arm1Price.l(RM,XXX) / v_arm2Price.l(RM,XXX) ] ** p_rhoArm1(RM,XXX));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/cal_armington.py](#m-capri-mod-market-equations-cal-armington-py)).

## The modules' departures

The departures the modules' docstrings state for their blocks, for the entries above that state none of their own.

<a id="m-capri-mod-market-equations-cal-armington-py"></a>
### capri_mod/market/equations/cal_armington.py

Departures from CAPRI: the calibration point the model's (its base supply closes the flows: domestic sales absorb the difference between the model's production and CAPRI's, bilateral.py calibrate); the Armington price at it by value, CAPRI's arm1Price_ (market_model.gms l. 2921-2931, the calibration's form), where CAPRI's sim_ini carries its DATA arm1P; the modified Armington system's calibration (pv_theta, v_gammaCES, l. 82-89 on) off.
