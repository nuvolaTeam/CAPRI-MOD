# capmod/report_supply_model.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/capmod/report_supply_model.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 3 quoted blocks, 0 of them equations; 3 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [207-208](#e1) | `DATA` | `capri_mod.coupling.equations.report_supply_model.DATA_EAAG_PMPLevl` | departure |
| [209](#e2) | `DATA` | `capri_mod.coupling.equations.report_supply_model.DATA_EAAG_PMPFeed` | departure |
| [210-220](#e3) | `DATA` | `capri_mod.coupling.equations.report_supply_model.DATA_EAAG_PMPLandTrans` | departure |

<a id="e1"></a>
## DATA (l. 207-208)

CAPRI-MOD: `capri_mod/coupling/equations/report_supply_model.py`, `DATA_EAAG_PMPLevl`: DATA(RU, "EAAG", "PMPLevl", "Y"): the PMP terms of the activity levels at the solution, with the sign of a gain (EUR 1000).

```gams
* --- Store items useful for income and welfare accounting
    DATA(RU,"EAAG","PMPLevl","Y") = -v_sumOfPmpTermsLevls.l(RU)*v_labCap.scale(RU) / 1000;
```

In CAPRI-MOD's notation: PMPLevl = - QUADRA_ = - (sum_j p_j y_j + 0.5 y'Qy) over the activity, technology-mix and split columns (supply_model/objective.py QUADRA_). Departures from CAPRI: the units (EUR 1000); the linear terms p_j are the model's re-expressed on the income's cost basis (income_module.producer_surplus, register DEP-55).

Departures from CAPRI: the units (EUR 1000); the linear terms p_j are the model's re-expressed on the income's cost basis (income_module.producer_surplus, register DEP-55).

<a id="e2"></a>
## DATA (l. 209)

CAPRI-MOD: `capri_mod/coupling/equations/report_supply_model.py`, `DATA_EAAG_PMPFeed`: DATA(RU, "EAAG", "PMPFeed", "Y"): the feeds' PMP terms at the solution (EUR 1000), CAPRI's sign.

```gams
DATA(RU,"EAAG","PMPFeed","Y") = v_sumOfPmpTermsFeed.l(RU)*v_labCap.scale(RU) / 1000;
```

In CAPRI-MOD's notation: PMPFeed = v_sumOfPmpTermsFeed = sum_a h_a sum_f u_f (CNST_f + 0.5 SLOP_f u_f) (supply_model/objective.py QUADRF_), CAPRI maximising; the model minimises, so its term enters with the opposite sign (the caller passes minus the model's feed PMP terms). Departures from CAPRI: the units (EUR 1000).

Departures from CAPRI: the units (EUR 1000).

<a id="e3"></a>
## DATA (l. 210-220)

CAPRI-MOD: `capri_mod/coupling/equations/report_supply_model.py`, `DATA_EAAG_PMPLandTrans`: DATA(RU, "EAAG", "PMPLandTrans", "Y"): minus the land market's PMP cost at the solution (EUR 1000), the branch without CAPRI's trustee land option (Trustee_land off).

```gams
    DATA(RU,"EAAG","PMPLandTrans","Y") = (

$iftheni.tru8 %Trustee_land%==ON
           - v_pmpCostLandMarket.l(RU)*p_landMarketScale $ ((p_landIsFixed eq 0) $ (p_PMPStep1 ne 1) $ v_labCap.range(RU))
*            activate for testing if calibration works with exogenously given land rents:
*          - v_pmpCostLandMarket(RUNR)*p_landMarketScale $ ((p_PMPStep1 ne 1) $ v_labCap.range(RUNR) $ (not sameas(runr,"ukn00000")))
$else.tru8
           - v_pmpCostLandMarket.l(RU)*v_labCap.scale(runr) $ ((p_landIsFixed eq 0) $ (p_PMPStep1 ne 1) $ v_labCap.range(RU))
           - v_landSupCost.l(RU)       $ ((p_landIsFixed eq 0) $ (p_PMPStep1 ne 1))
$endif.tru8
    )/1000;
```

In CAPRI-MOD's notation: PMPLandTrans = - (v_pmpCostLandMarket + v_landSupCost), v_pmpCostLandMarket = sum_t (cnst_t + rent_t) L_t + 0.5 L'Q_L L over the land columns (supply_model/land.py LandMarket_cnst, LandMarket_quad; supply/land.py _land_augment). Departures from CAPRI: the units (EUR 1000); the model has no land supply cost (e_landSupCost): v_landSupCost 0; the conditions on p_landIsFixed and p_PMPStep1 hold in a simulation with the land market (the model's land market is its augmented problem; without it there are no land columns and the term is 0).

Departures from CAPRI: the units (EUR 1000); the model has no land supply cost (e_landSupCost): v_landSupCost 0; the conditions on p_landIsFixed and p_PMPStep1 hold in a simulation with the land market (the model's land market is its augmented problem; without it there are no land columns and the term is 0).
