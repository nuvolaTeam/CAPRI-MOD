# arm/simu_calibration_to_supply.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/arm/simu_calibration_to_supply.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 5 quoted blocks, 0 of them equations; 2 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [116-130](#e1) | `v_feedQuant_fixed` | `capri_mod.market.equations.simu_calibration_to_supply.v_feedQuant_fixed` | ported |
| [221-226](#e2) | `p_itemsInIters` | `capri_mod.coupling.equations.simu_calibration_to_supply.p_itemsInIters_prod` | departure |
| [254-255](#e3) | `DATA` | `capri_mod.coupling.equations.simu_calibration_to_supply.DATA_Prod_OMYANI` | departure |
| [356-357](#e4) | `p_hessNQSupp` | `capri_mod.market.equations.simu_calibration_to_supply.p_hessNQSupp_trd_zero` | ported |
| [374-379](#e5) | `DATA` | `capri_mod.market.equations.simu_calibration_to_supply.V_prodQuant_fx` | ported |

<a id="e1"></a>
## v_feedQuant_fixed (l. 116-130)

CAPRI-MOD: `capri_mod/market/equations/simu_calibration_to_supply.py`, `v_feedQuant_fixed`: The products of one feed bulk of a supply region (RMSSUP, CAPRI's member states and the non-EU regions with supply models) whose feed use CAPRI fixes at its level for the market solve; arrays over the bulk's products.

```gams
   v_feedQuant.Fx(RMSSUP,XX) $ (  (DATA(RMSSUP,"Feed",XX,"CUR") le 0.10)
                                $ (DATA(RMSSUP,"Feed",XX,"TRD") le 0.50))
     =  DATA(RMSSUP,"Feed",XX,"CUR");

*
*  --- release fix quantity if only one feed is left in compound mix
*
   v_feedQuant.lo(RMSSUP,XX) $ ( (SUM(FEED_TO_XX(FEED_TRD,YY) $ (feed_to_xx(feed_trd,xx) $ DATA(RMSSUP,"FEED",YY,"CUR")
                                                                   $ (v_feedQuant.lo(RMSSUP,YY) ne v_feedQuant.up(RMSSUP,YY))),1) le 1)
                                 $ (DATA(RMSSUP,"Feed",XX,"CUR") gt 1.E-6))
    =  MAX(1.E-10,MIN(  v_feedQuant.LO(RMSSUP,XX),1.E-8,
                      abs(v_feedQuant.L(RMSSUP,XX)) * P_lowLimitFactQuant));

  v_feedQuant.UP(RMSSUP,XX) $ ( (v_feedQuant.lo(RMSSUP,XX) ne v_feedQuant.up(RMSSUP,XX)) $ DATA(RMSSUP,"Feed",XX,"CUR"))
      =  abs(MAX(1,v_feedQuant.L(RMSSUP,XX))) * p_uppLimitFactQuant;
```

In CAPRI-MOD's notation: feed_cur the products' feed use at the solve's start (DATA(RMSSUP, "Feed", XX, "CUR"), kt), feed_trd at the trend (CAPRI's "TRD": the bulk's 2030 quantities q0); fixed where feed_cur <= 0.10 and feed_trd <= 0.50, released (every product of the bulk with feed_cur > 1e-6) where at most one product of the bulk with feed use is left free. Returns the fixed products' mask. Departures from CAPRI: none in the rule; the start level is the market's own feed of the bulk at the start prices (CAPRI's DATA "CUR" of the supply models' results).

Departures from CAPRI: none in the rule; the start level is the market's own feed of the bulk at the start prices (CAPRI's DATA "CUR" of the supply models' results).

<a id="e2"></a>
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

<a id="e3"></a>
## DATA (l. 254-255)

CAPRI-MOD: `capri_mod/coupling/equations/simu_calibration_to_supply.py`, `DATA_Prod_OMYANI`: DATA(RMSSUP, "Prod", OMYANI, "CUR"): a young-animal good's net supply, the supply models' production less their use of young animals; the caller adds unit by unit (balance, the sum of the units before, CAPRI's sum over MAP_RR(RMSSUP, RU)).

The quote also cites [capmod/set_global_variables.gms](capmod__set_global_variables.md).

```gams
DATA(RMSSUP,"Prod",XX_SUPPLY,"CUR") $ (DATA(RMSSUP,"Prod",XX_SUPPLY,"CUR") or (DATA(RMSSUP,"Prod",XX_SUPPLY,"TRD") ))
   = p_itemsInIters(RMSSUP,"prod",XX_SUPPLY,STEP);
```

In CAPRI-MOD's notation: N = sum_r (P_r - U_r). Departures from CAPRI: per young-animal market (the EU or each of its trade blocks), the units' production and use summed in turn (the same value up to rounding); no EPS added (0 is a value here). The grofNEprod-off branch (l. 166-175) assigns the same value to DATA directly.

Departures from CAPRI: per young-animal market (the EU or each of its trade blocks), the units' production and use summed in turn (the same value up to rounding); no EPS added (0 is a value here). The grofNEprod-off branch (l. 166-175) assigns the same value to DATA directly.

<a id="e4"></a>
## p_hessNQSupp (l. 356-357)

CAPRI-MOD: `capri_mod/market/equations/simu_calibration_to_supply.py`, `p_hessNQSupp_trd_zero`: Whether CAPRI sets a supply region's market supply Hessian row of a product to 0 before the market solve: the row's terms in the market products' prices (YY over XX, the young animals' prices among them), of a product whose production at the trend is at most 0.10 kt, the young animals' rows aside. The terms in the prices of XX1 outside XX (feed energy FEDE, the land rents, INPE) and in the feed bulks' prices (FEED_TRD) stay.

```gams
p_hessNQSupp(RMSSUP,XX,YY,"CUR") $ ( (DATA(RMSSUP,"Prod",XX,"TRD") LE 0.10) and (not xxOmYani(XX))) = 0;
p_hessNQSupp(RMSSUP,YY,XX,"CUR") $ ( (DATA(RMSSUP,"Prod",YY,"TRD") LE 0.10) and (not xxOmYani(YY))) = 0;
```

In CAPRI-MOD's notation: prod_trd DATA(RMSSUP, "Prod", XX, "TRD") of the row's product and supply region (kt; 0 where CAPRI has no record, as GAMS reads a missing record), young whether the product is a young animal (CAPRI's xxOmYani). XX and YY are aliases (arm/arm_sets.gms l. 496), so both statements set rows: the second repeats the first. Departures from CAPRI: none in the rule; the model's Hessian is measured per country and summed per market region, so the rule is applied to each country's (CAPRI's supply region's) rows before the sum.

Departures from CAPRI: none in the rule; the model's Hessian is measured per country and summed per market region, so the rule is applied to each country's (CAPRI's supply region's) rows before the sum.

<a id="e5"></a>
## DATA (l. 374-379)

CAPRI-MOD: `capri_mod/market/equations/simu_calibration_to_supply.py`, `V_prodQuant_fx`: The level at which CAPRI fixes a supply region's supply-model product (XX_SUPPLY, the young animals aside) for the market solve, None where it stays free.

```gams
  DATA(RMSSUP,"Prod",XX,"CUR") $ (    (DATA(RMSSUP,"Prod",XX,"CUR") LE 0.25)
                                    $ (DATA(RMSSUP,"Prod",XX,"TRD") GT 0.25)
                                    $ (not xxOmYani(XX))
                                    ) = 0.26;

  V_prodQuant.L(RMSSUP,XX) = DATA(RMSSUP,"Prod",XX,"CUR");
...
  V_prodQuant.fx(RMSSUP,XX_SUPPLY)  $ (DATA(RMSSUP,"Prod",XX_SUPPLY,"CUR") LE 0.25)
     = DATA(RMSSUP,"Prod",XX_SUPPLY,"CUR");
...
  V_prodQuant.fx(RMSSUP,XX_SUPPLY)  $ (DATA(RMSSUP,"Prod",XX_SUPPLY,"TRD") LE 0.0)
     = DATA(RMSSUP,"Prod",XX_SUPPLY,"TRD");
```

In CAPRI-MOD's notation: prod_cur DATA(RMSSUP, "Prod", XX, "CUR"), the supply models' latest production of the product (kt), prod_trd its production at the trend; the start CUR' = 0.26 where CUR <= 0.25 and TRD > 0.25 (l. 374-379), else CUR; fixed at CUR' where CUR' <= 0.25 (l. 403-404: then CUR' = CUR), at TRD where TRD <= 0 (l. 409-410, after). CUR' is the solve's start only: ProdNQ_'s constant is set before it (l. 360-368), so a free product's function is unchanged by it. Departures from CAPRI: none in the rule.

Departures from CAPRI: none in the rule.
