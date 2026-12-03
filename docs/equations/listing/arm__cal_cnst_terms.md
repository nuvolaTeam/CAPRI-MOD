# arm/cal_cnst_terms.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/arm/cal_cnst_terms.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [30-44](#e1) | `p_cnstNQSupp` | `capri_mod.market.equations.welfare.p_cnstNQSupp` | departure |

<a id="e1"></a>
## p_cnstNQSupp (l. 30-44)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_cnstNQSupp`: p_cnstNQSupp(RMS, XX1): the constant of a market region's normalised quadratic supply function (ProdNQ_), so that the function gives the calibration point's quantity at its prices.

```gams
p_cnstNQSupp(RMS,XX1) = 0;
p_cnstNQSupp(RMS,XX1) $ ( SUM(YY1, ABS(p_hessNQSupp(RMS,XX1,YY1,"CUR"))) $ DATA(RMS,"Prod",XX1,"CUR"))
   = DATA(RMS,"Prod",XX1,"CUR")
          - SUM( YY1 $ (DATA(RMS,"PPri",YY1,"CUR") and (not sameas(YY1,"Inpe")) $ data(RMS,"PROD",YY1,"CUR")),
                       p_hessNQSupp(RMS,XX1,YY1,"CUR")
                        * (DATA(RMS,"PPri",YY1,"CUR")
                           + (DATA(RMS,"PSEd",YY1,"CUR")
                           +  DATA(RMS,"PSEi",YY1,"CUR")
                           +  DATA(RMS,"AREP",YY1,"CUR")*(1-DATA(RMS,"DECP",YY1,"CUR"))) $ SAMEAS(YY1,"MILK")
                           -  DATA(RMS,"PSEd",YY1,"CUR")                                 $ SAMEAS(YY1,"LAND")))
                  /DATA(RMS,"PPri","Inpe","CUR")

          -  SUM( feed_trd $ p_hessNQSupp(RMS,XX1,feed_trd,"Cur"),
                          p_hessNQSupp(RMS,XX1,feed_trd,"CUR")
                        * v_feedBlkPrice.l(RMS,feed_trd)/DATA(RMS,"PPri","Inpe","CUR"));
```

In CAPRI-MOD's notation: c_x = q_x - sum_y H_xy P_y, with q_x DATA(RMS, "Prod", x, "CUR") (1000 t; the land types' land, 1000 ha), H_row {y: p_hessNQSupp(RMS, x, y)} and PS_CUR {y: P_y} the normalised producer prices ((PPri + the raw milk's support - the land's PSEd) / INPE) of the netputs y with a price and a quantity, the only ones the sum runs over (the caller passes no others). Departures from CAPRI: the feed bulks' term is left out: CAPRI's 2030 Hessian carries no feed_trd column for any market region (tools/build/ build_noneu_market_supply_nq.py), so the term is 0.

Departures from CAPRI: the feed bulks' term is left out: CAPRI's 2030 Hessian carries no feed_trd column for any market region (tools/build/ build_noneu_market_supply_nq.py), so the term is 0.
