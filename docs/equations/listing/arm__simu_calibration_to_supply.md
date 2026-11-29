# arm/simu_calibration_to_supply.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/arm/simu_calibration_to_supply.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 2 quoted blocks, 0 of them equations; 2 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [221-226](#e1) | `p_itemsInIters` | `capri_mod.coupling.equations.simu_calibration_to_supply.p_itemsInIters_prod` | departure |
| [254-255](#e2) | `DATA` | `capri_mod.coupling.equations.simu_calibration_to_supply.DATA_Prod_OMYANI` | departure |

<a id="e1"></a>
## p_itemsInIters (l. 221-226)

CAPRI-MOD: `capri_mod/coupling/equations/simu_calibration_to_supply.py`, `p_itemsInIters_prod`: p_itemsInIters(RMSSUP, "prod", XX_SUPPLY, STEP): a product's marketed production, the supply models' gross production times CAPRI's marketed over gross production at the calibration point (prod_grof, market_prod_grof_2030.csv; 0 where CAPRI has no marketed production: not marketed); rice and olive oil from the paddy and olive harvest the same way (l. 230-236). DATA Prod CUR takes it (l. 245-255).

```gams
  p_itemsInIters(RMSSUP,"prod",XX_SUPPLY,STEP) $ ( (not xxOmYani(XX_SUPPLY))
                                                 $ p_itemsInIters(RMSSUP,"prod",XX_SUPPLY,"trd")
                                                 $ p_itemsInIters(RMSSUP,"grof",XX_SUPPLY,"trd"))
            = SUM(CAP_TO_TRD(ROWS,XX_SUPPLY), p_itemsInIters(RMSSUP,"grof",ROWS,STEP))
*        -- consider possible differences between PROD and GROF due to definitions and deviations from PROD targets in data_fit
            *  p_itemsInIters(RMSSUP,"prod",XX_SUPPLY,"trd")/p_itemsInIters(RMSSUP,"grof",XX_SUPPLY,"trd");
```

In CAPRI-MOD's notation: Prod = GROF x (Prod / GROF)_cal. Departures from CAPRI: the ratio per member state from CAPRI's calibration point (data read, tools/build/build_market_prod_grof_2030.py), raw milk with its own rule (the caller's); its product set the model's.

Departures from CAPRI: the ratio per member state from CAPRI's calibration point (data read, tools/build/build_market_prod_grof_2030.py), raw milk with its own rule (the caller's); its product set the model's.

<a id="e2"></a>
## DATA (l. 254-255)

CAPRI-MOD: `capri_mod/coupling/equations/simu_calibration_to_supply.py`, `DATA_Prod_OMYANI`: DATA(RMSSUP, "Prod", OMYANI, "CUR"): a young-animal good's net supply, the supply models' production less their use of young animals; the caller adds unit by unit (balance, the sum of the units before, CAPRI's sum over MAP_RR(RMSSUP, RU)).

The quote also cites [capmod/set_global_variables.gms](capmod__set_global_variables.md).

```gams
DATA(RMSSUP,"Prod",XX_SUPPLY,"CUR") $ (DATA(RMSSUP,"Prod",XX_SUPPLY,"CUR") or (DATA(RMSSUP,"Prod",XX_SUPPLY,"TRD") ))
   = p_itemsInIters(RMSSUP,"prod",XX_SUPPLY,STEP);
```

In CAPRI-MOD's notation: N = sum_r (P_r - U_r). Departures from CAPRI: per young-animal market (the EU or each of its trade blocks), the units' production and use summed in turn (the same value up to rounding); no EPS added (0 is a value here). The grofNEprod-off branch (l. 166-175) assigns the same value to DATA directly.

Departures from CAPRI: per young-animal market (the EU or each of its trade blocks), the units' production and use summed in turn (the same value up to rounding); no EPS added (0 is a value here). The grofNEprod-off branch (l. 166-175) assigns the same value to DATA directly.
