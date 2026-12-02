# reports/welfare.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/reports/welfare.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 24 quoted blocks, 0 of them equations; 11 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [100](#e1) | `p_pbGL` | `capri_mod.market.equations.welfare.p_pbGL` | ported |
| [107-116](#e2) | `PS_CAL` | `capri_mod.market.equations.welfare.PS_Y` | departure |
| [124-138](#e3) | `p_welfareRes` | `capri_mod.market.equations.welfare.p_welfareRes_CSSP` | departure |
| [183-187](#e4) | `p_welfareRes` | `capri_mod.market.equations.welfare.p_welfareRes_ProfitProc` | departure |
| [201-204](#e5) | `p_welfareRes` | `capri_mod.market.equations.welfare.p_welfareRes_ProfitProc_RESIMPX` | departure |
| [211-213](#e6) | `p_welfareRes` | `capri_mod.market.equations.welfare.p_welfareRes_ProfitProc_XXBIOF` | departure |
| [289-339](#e7) | `PS_CAL` | `capri_mod.market.equations.welfare.p_welfareRes_ProfitAgr_XX1` | ported |
| [296-328](#e8) | `p_hessNQSupp` | `capri_mod.market.equations.welfare.p_welfareRes_ProfitAgr_landRows` | ported |
| [349-352](#e9) | `p_hessLU` | `capri_mod.market.equations.welfare.p_hessLU` | ported |
| [354-360](#e10) | `p_cnstLU` | `capri_mod.market.equations.welfare.p_cnstLU` | ported |
| [363-398](#e11) | `p_rentCal` | `capri_mod.market.equations.welfare.p_welfareRes_ProfitLanduse` | ported |
| [448-449](#e12) | `p_welfareRes` | `capri_mod.market.equations.welfare.p_welfareRes_ProfitAgr` | departure |
| [451-456](#e13) | `p_welfareRes` | `capri_mod.market.equations.welfare.p_welfareRes_ProfitAgr_INPE` | departure |
| [459-460](#e14) | `p_welfareRes` | `capri_mod.market.equations.welfare.p_welfareRes_ProfitAgr_LAND` | ported |
| [507-514](#e15) | `p_welfareRes` | `capri_mod.market.equations.welfare.p_welfareRes_ProfitFeed` | departure |
| [714-740](#e16) | `p_welfareRes` | `capri_mod.market.equations.welfare.p_welfareRes_PSEs_XX1` | departure |
| [742-746](#e17) | `p_welfareRes` | `capri_mod.market.equations.welfare.p_welfareRes_PSEs_INPE` | ported |
| [748-749](#e18) | `p_welfareRes` | `capri_mod.market.equations.welfare.p_welfareRes_EAAG_PSEs` | ported |
| [841-846](#e19) | `p_welfareRes` | `capri_mod.market.equations.welfare.p_welfareRes_EAAG_ProfitAgr` | departure |
| [851-855](#e20) | `p_welfareRes` | `capri_mod.market.equations.welfare.p_welfareRes_EAAG_ProfitAgrNetTax` | ported |
| [861-868](#e21) | `p_welfareRes` | `capri_mod.market.equations.welfare.p_welfareRes_rmAgg` | ported |
| [872-885](#e22) | `p_welfareRes` | `capri_mod.market.equations.welfare.p_welfareRes_Welfare` | departure |
| [897](#e23) | `p_welfareRes` | `capri_mod.market.equations.welfare.p_welfareRes_OAGG` | ported |
| [901-902](#e24) | `p_welfareRes` | `capri_mod.market.equations.welfare.p_welfareRes_RW` | ported |

<a id="e1"></a>
## p_pbGL (l. 100)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_pbGL`: p_pbGL(RMS, XX1, YY1, "CUR"): the GL demand's B made symmetric, a missing b_ij taking b_ji (B a matrix; the caller's reading sets both halves of each record).

```gams
p_pbGL(RMS,XX1,YY1,"CUR")      $ (not p_pbGL(RMS,XX1,YY1,"CUR") )     = p_pbGL(RMS,YY1,XX1,"CUR");
```

Departures from CAPRI: none (where both are set they are equal in the data).

<a id="e2"></a>
## PS_CAL (l. 107-116)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `PS_Y`: PS_Y(RMS, XX1): the consumer prices the GL demand saw at the simulation: CPRI0 + (PR - 1) ARM1P0 for the goods with a market (has_market; PR the market's price ratios of those goods, in order), floored at 5% of CPRI0 (arrays over the region's GL goods).

```gams
   PS_CAL(RMS,XX1)  = DATA(RMS,"Cpri",XX1,"TRD");
   PS_Y(RMS,XX1)    = PS_CAL(RMS,XX1);

*
   LOOP ( XX1,
*
*      --- set price in current market to price in simulation
*          ( all markets "after" XX are still at reference prices)
*
       PS_Y(RMS,XX1)   = DATA(RMS,"Cpri",XX1,"%SIMY%");
```

Departures from CAPRI: the simulation's consumer price as the model's GL demand computes it (gl_food_ratio, with its 5% floor), not DATA Cpri of the simulation (the same price where the floor does not bind); the loop over the goods is the caller's (_gl_money_metric).

<a id="e3"></a>
## p_welfareRes (l. 124-138)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_welfareRes_CSSP`: p_welfareRes(RMS, "CSSP", XX1, SIMY): the equivalent variation of the step that moves good XX1 from the calibration price to the simulation one, EUR per head: G(PS_CAL) / G(PS_Y) (Y - d PS_Y) - (Y - d PS_CAL) with G(p) = sum_ij b_ij sqrt(p_i p_j) and d PS_CAL the demand's FS at the prices before the step (v_GLDemandFS, l. 120).

```gams
       p_welfareRes(RMS,"CSSP",XX1,"%SIMY%") $ p_pbGL(RMS,XX1,XX1,"CUR")
*
*        --- value of function G = SUMij Bij Pi-0.5 Pj-0.5
*
          =    SUM( (YY1,ZZ1) $ p_pbGL(RMS,YY1,ZZ1,"CUR"),
                     p_pbGL(RMS,YY1,ZZ1,"CUR")
                          * SQRT(PS_CAL(RMS,YY1) *  PS_CAL(RMS,ZZ1) * 1.E-6))
             / SUM( (YY1,ZZ1) $ p_pbGL(RMS,YY1,ZZ1,"CUR"),
                     p_pbGL(RMS,YY1,ZZ1,"CUR")
                          * SQRT(PS_Y(RMS,YY1) * PS_Y(RMS,ZZ1) * 1.E-6))
*
              *  (DATA(RMS,"Ince","LEVL","CUR")/DATA(RMS,"INHA","LEVL","CUR")
                    - SUM(ZZ1 $ p_pdGL(RMS,ZZ1,"CUR"), p_pdGL(RMS,ZZ1,"CUR") * PS_Y(RMS,ZZ1))/1000.)
*
               - (DATA(RMS,"Ince","LEVL","CUR")/DATA(RMS,"INHA","LEVL","CUR") -  v_GLDemandFS.l(RMS));
```

In CAPRI-MOD's notation: EV = G(P0) / G(P1) (Y - d P1) - (Y - d P0). Departures from CAPRI: G as sqrt(p) B sqrt(p) (CAPRI's x 1e-6 inside the roots cancels in the ratio); the model's units (Y per head, d in its prices); the caller skips a good without an own b term (the condition).

Departures from CAPRI: G as sqrt(p) B sqrt(p) (CAPRI's x 1e-6 inside the roots cancels in the ratio); the model's units (Y per head, d in its prices); the caller skips a good without an own b term (the condition).

<a id="e4"></a>
## p_welfareRes (l. 183-187)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_welfareRes_ProfitProc`: p_welfareRes(RMS, "ProfitProc", XX, SIMY) of the processing (ProcNQ_, the goods other than oilseeds and biofuels): one processed good's term on the straight path, (q0 + dq / 2) dp, q0 its base processing, dq the processing's change (the Hessian's response to the price changes) and dp the change of its Armington price; the caller subtracts it (the goods are inputs) and sums over the goods.

```gams
p_welfareRes(RMS,"ProfitProc",XX,"%SIMY%")
  =          SUM(  ZZ $ p_cnstNQProc(RMS,ZZ), p_cnstNQProc(RMS,ZZ)    * (PS_Y(RMS,ZZ) - PS_CAL(RMS,ZZ))) * 0.001
     + 0.5 * SUM( (ZZ,YY) $ p_hessNQProc(RMS,ZZ,YY,"CUR"),
                            p_hessNQProc(RMS,ZZ,YY,"CUR")
                              * ( PS_Y(RMS,ZZ)*PS_Y(RMS,YY) -PS_CAL(RMS,ZZ)*PS_CAL(RMS,YY))) * 0.001;
```

In CAPRI-MOD's notation: dPi = - sum_x (q0_x + dq_x / 2) dp_x. Departures from CAPRI: the straight-path integral of the linear processing, all prices at once (CAPRI's good by good, the same value for its symmetric Hessian); the normalisation by the input price (l. 193) and the margin at the calibration point (l. 195-196) not applied (the components are changes plus CAPRI's base values, capri_mod/market/welfare.py).

Departures from CAPRI: the straight-path integral of the linear processing, all prices at once (CAPRI's good by good, the same value for its symmetric Hessian); the normalisation by the input price (l. 193) and the margin at the calibration point (l. 195-196) not applied (the components are changes plus CAPRI's base values, capri_mod/market/welfare.py).

<a id="e5"></a>
## p_welfareRes (l. 201-204)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_welfareRes_ProfitProc_RESIMPX`: p_welfareRes(RMSSUP, "ProfitProc", RESIMPX, SIMY): the residual feeds' (FENI, FPRI) output value change of the regions with supply models, Prod x PPRI at the simulation less at the reference, million EUR (the simulation's PPRI the reference's times the market's price ratio).

```gams
p_welfareRes(RMSSUP,"ProfitProc",RESIMPX,"%SIMY%") $ DATA(RMSSUP,"Prod",RESIMPX,"TRD")
  =  p_welfareRes(RMSSUP,"ProfitProc",RESIMPX,"%SIMY%")
      + (  ( DATA(RMSSUP,"Prod",RESIMPX,"%SIMY%") * DATA(RMSSUP,"PPRI",RESIMPX,"%SIMY%"))
         - ( DATA(RMSSUP,"Prod",RESIMPX,"TRD")    * DATA(RMSSUP,"PPRI",RESIMPX,"TRD"))) * 0.001;
```

Departures from CAPRI: / 1000 (CAPRI's x 0.001: the same value up to rounding); per model region (the EU's).

<a id="e6"></a>
## p_welfareRes (l. 211-213)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_welfareRes_ProfitProc_XXBIOF`: p_welfareRes(RMS, "ProfitProc", XXBIOF, SIMY): the biofuel industry's profit change, its margin x its first generation output at the simulation less at the reference, million EUR.

```gams
p_welfareRes(RMS,"ProfitProc",XXBIOF,"%SIMY%") $ (DATA(RMS,"Prod",XXBIOF,"TRD") and data(RMS,"ProcMarg",XXBIOF,"%SIMY%"))
 = data(rms,"procMarg",XXBIOF,"%SIMY%") * DATA(RMS,"FSTG",XXBIOF,"%SIMY%") * 0.001
 - data(rms,"procMarg",XXBIOF,"TRD")    * DATA(RMS,"FSTG",XXBIOF,"TRD")    * 0.001;
```

Departures from CAPRI: the difference divided by 1000 (CAPRI's each term x 0.001: the same value up to rounding).

<a id="e7"></a>
## PS_CAL (l. 289-339)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_welfareRes_ProfitAgr_XX1`: p_welfareRes(RMS, "ProfitAgr", XX1, SIMY): the farms' profit of a market region without supply models per netput, EUR million in CAPRI's money: the change of the normalised quadratic profit function from shifting the netputs' prices one after the other, in CAPRI's label order, from the calibration point to the simulation, plus the netput's value at the trend point (+ for the products, - for the land types and FEDE, %supremaMrk% on).

```gams
   PS_CAL(RMS,XX1)   = (  DATA(RMS,"PPri",XX1,"TRD")
                       + (DATA(RMS,"PSEd",XX1,"CAL")
                       +  DATA(RMS,"PSEI",XX1,"CAL")
                       +  DATA(RMS,"AREP",XX1,"CAL")*(1-DATA(RMS,"DECP",XX1,"CAL"))) $ SAMEAS(XX1,"MILK")
                       -  DATA(RMS,"PSEd",XX1,"CAL")  $ SAMEAS(XX1,"LAND")
                       ) /DATA(RMS,"PPri","Inpe","TRD");
   PS_Y(RMS,XX1)     = PS_CAL(RMS,XX1);
*
*  --- turn sign of Hessian for land and feed energy - netputs
*
  p_hessNQSupp(RMS,"LAND",YY1,"CUR")      = -p_hessNQSupp(RMS,"LAND",YY1,"CUR");
  p_cnstNQSupp(RMS,"LAND")                = -p_cnstNQSupp(RMS,"LAND");
*
  p_hessNQSupp(RMS,"FEDE",YY1,"CUR")      = -p_hessNQSupp(RMS,"FEDE",YY1,"CUR");
  p_cnstNQSupp(RMS,"FEDE")                = -p_cnstNQSupp(RMS,"FEDE");


*
   LOOP ( XX1,
*
*      --- set price in current market to price in simulation
*          ( all markets "after" XX are still at reference prices)
*
       PS_Y(RMS,XX1)   = (   DATA(RMS,"PPRI",XX1,"%SIMY%")
                          + (DATA(RMS,"PSEd",XX1,"%SIMY%")
                          +  DATA(RMS,"PSEI",XX1,"%SIMY%")
                          +  DATA(RMS,"AREP",XX1,"%SIMY%")*(1-DATA(RMS,"DECP",XX1,"%SIMY%")))$ SAMEAS(XX1,"MILK")
                          -  DATA(RMS,"PSEd",XX1,"%SIMY%") $ SAMEAS(XX1,"LAND")
                         ) / DATA(RMS,"PPri","Inpe","TRD");
*
       p_welfareRes(RMS,"ProfitAgr",XX1,"%SIMY%")
           =        SUM(  ZZ1 $ p_cnstNQSupp(RMS,ZZ1),
                           p_cnstNQSupp(RMS,ZZ1) * (PS_Y(RMS,ZZ1)  - PS_CAL(RMS,ZZ1))) * 0.001

            + 0.5 * SUM( (ZZ1,YY1) $ p_hessNQSupp(RMS,ZZ1,YY1,"CUR"),
                              p_hessNQSupp(RMS,ZZ1,YY1,"CUR")
                            * ( PS_Y  (RMS,ZZ1)*PS_Y  (RMS,YY1)
                               -PS_CAL(RMS,ZZ1)*PS_CAL(RMS,YY1))) * 0.001;
       PS_CAL(RMS,XX1) = PS_Y(RMS,XX1);
   );
*
*  ---- undo normalisation and add baseline profit
*       (for XX1 to also cover the contribution from land to profit change)
*
   p_welfareRes(RMS,"ProfitAgr",XX1,"%SIMY%")
                                  = p_welfareRes(RMS,"ProfitAgr",XX1,"%SIMY%") * DATA(RMS,"PPri","Inpe","TRD")
                                  + DATA(RMS,"Prod",XX1,"TRD")*DATA(RMS,"PPri",XX1,"TRD") *
*                                    baseline profit = 50 % of baseline revenues usually
$ifi not %supremaMrk%==on            0.5 * 0.001 $ p_hessNQSupp(RMS,XX1,XX1,"CUR");
*                                    but under suprema use 100 % of baseline revenues as we are deducting land rents
$ifi     %supremaMrk%==on           (0.001 $ XX(XX1) - 0.001 $ (not XX(XX1))) $ p_hessNQSupp(RMS,XX1,XX1,"CUR") ;
```

Departures from CAPRI: none for the netputs attributed (checked on CAPRI's 2030 reference of the Green Deal group, capri_mod/tests/test_noneu_land_welfare.py).

<a id="e8"></a>
## p_hessNQSupp (l. 296-328)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_welfareRes_ProfitAgr_landRows`: The land rows of the farms' profit of a non-EU CAPRI region with a land market (%supremaMrk% on): the land types' netputs TCRP, FODFAL, FRUN of CAPRI's market supply function (ProdNQ_) in the profit's integral, with what their columns add to the products' rows, EUR million.

```gams
*
*  --- turn sign of Hessian for land and feed energy - netputs
*
  p_hessNQSupp(RMS,"LAND",YY1,"CUR")      = -p_hessNQSupp(RMS,"LAND",YY1,"CUR");
  p_cnstNQSupp(RMS,"LAND")                = -p_cnstNQSupp(RMS,"LAND");
*
  p_hessNQSupp(RMS,"FEDE",YY1,"CUR")      = -p_hessNQSupp(RMS,"FEDE",YY1,"CUR");
  p_cnstNQSupp(RMS,"FEDE")                = -p_cnstNQSupp(RMS,"FEDE");


*
   LOOP ( XX1,
*
*      --- set price in current market to price in simulation
*          ( all markets "after" XX are still at reference prices)
*
       PS_Y(RMS,XX1)   = (   DATA(RMS,"PPRI",XX1,"%SIMY%")
                          + (DATA(RMS,"PSEd",XX1,"%SIMY%")
                          +  DATA(RMS,"PSEI",XX1,"%SIMY%")
                          +  DATA(RMS,"AREP",XX1,"%SIMY%")*(1-DATA(RMS,"DECP",XX1,"%SIMY%")))$ SAMEAS(XX1,"MILK")
                          -  DATA(RMS,"PSEd",XX1,"%SIMY%") $ SAMEAS(XX1,"LAND")
                         ) / DATA(RMS,"PPri","Inpe","TRD");
*
       p_welfareRes(RMS,"ProfitAgr",XX1,"%SIMY%")
           =        SUM(  ZZ1 $ p_cnstNQSupp(RMS,ZZ1),
                           p_cnstNQSupp(RMS,ZZ1) * (PS_Y(RMS,ZZ1)  - PS_CAL(RMS,ZZ1))) * 0.001

            + 0.5 * SUM( (ZZ1,YY1) $ p_hessNQSupp(RMS,ZZ1,YY1,"CUR"),
                              p_hessNQSupp(RMS,ZZ1,YY1,"CUR")
                            * ( PS_Y  (RMS,ZZ1)*PS_Y  (RMS,YY1)
                               -PS_CAL(RMS,ZZ1)*PS_CAL(RMS,YY1))) * 0.001;
       PS_CAL(RMS,XX1) = PS_Y(RMS,XX1);
   );
```

In CAPRI-MOD's notation: the loop's sum over the products telescopes, so the region's total is F(p1) - F(p0), F(p) = sum_z c_z p_z + 1/2 sum_zy H_zy p_z p_y (the order matters only for the attribution to the products); per row z with P the prices in money (P = p x INPE), g = H / INPE and c from the base quantity q0, R_z = q0_z dP_z + 1/2 sum_y g_zy (P0_z dP_y - P0_y dP_z + dP_z dP_y). The model's products' part is the line integral of their rows, L_z = (q0_z + dq_z / 2) dP_z (capri_mod/market/ welfare.py _welfare_agr_feed, and the raw milk's in _welfare_dairy); R_z - L_z = 1/2 sum_y g_zy (P0_z dP_y - P0_y dP_z), which cancels over the products' symmetric block but not against the land rows, whose sign is turned. So this function returns, x 0.001, sign x sum_l R_l + 1/2 sum_z sum_l g_zl (P0_z dP_l - P0_l dP_z), l the free land types (L0 the base land, 1000 ha; rent0, d_rent EUR/ha), y over the land row's columns: the products, raw milk and FEDE through rows ({l: {y: h_ratio = g_ly P0_y}}, rho {y: the price ratio}) and the land types through H_land ({(l, k): g_lk}); z the products in prod_land ({z: {l: g_zl}}, P0 {z: base price}, rho_prod {z: ratio}). sign 1: CAPRI's code; -1: the land rows turned back (the farms pay the rents' change).

Departures from CAPRI: none in the total; the attribution to the products and land types is p_welfareRes_ProfitAgr_XX1's (CAPRI's loop on its own, since 2 December 2026; the model's ProfitAgr total is this sum and the products' integrals).

<a id="e9"></a>
## p_hessLU (l. 349-352)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_hessLU`: p_hessLU(RMS, luEla, luEla1, "CUR"): the Hessian of the normalised quadratic land owner revenue function that approximates CAPRI's MNL land supply at the calibration point, recovered from the land-use elasticities.

```gams
*       --- recover hessian from elasticities
*
           p_hessLU(RMS,luEla,luEla1,"Cur") $ (DATA(RMS,luEla,"LEVL","TRD") $ DATA(RMS,luEla1,"D_AREA","TRD"))
           = p_elasLU(RMS,luEla,luEla1,"Cal") * DATA(RMS,luEla,"LEVL","TRD") / (DATA(RMS,luEla1,"D_AREA","TRD") /  DATA(RMS,"PPri","Inpe","TRD"));
```

In CAPRI-MOD's notation: H_ab = e_ab L_a / (r_b / INPE), L the land at the trend point (1000 ha), r the rent (EUR per ha), e CAPRI's p_elasLU at "Cal", INPE the region's input price index; only where L_a, r_b and e_ab are not 0 (GAMS stores no zeros). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e10"></a>
## p_cnstLU (l. 354-360)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_cnstLU`: p_cnstLU(RMS, luEla): the constant of the land owners' normalised quadratic land supply, so that it gives the trend point's land at the trend point's rents.

```gams
*       --- recompute the constants
*
           p_cnstLU(RMS,luEla)
           = DATA(RMS,luEla,"LEVL","TRD")
              - SUM( luEla1 $ DATA(RMS,luEla1,"D_AREA","TRD"),
                                 p_hessLU(RMS,luEla,luEla1,"CUR")
                             *   DATA(RMS,luEla1,"D_AREA","TRD")) / DATA(RMS,"PPri","Inpe","TRD");
```

In CAPRI-MOD's notation: c_a = L_a - sum_b H_ab r_b / INPE (H_row: {b: H_ab}, D_AREA_TRD: {b: r_b}). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e11"></a>
## p_rentCal (l. 363-398)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_welfareRes_ProfitLanduse`: p_welfareRes(RMS, luEla, "ProfitLanduse", SIMY): the land owners' surplus per land type of a market region without supply models (%supremaMrk% on), EUR million in CAPRI's money: the change from shifting the rents one land type after the other, in CAPRI's order of luEla, from the trend point to the simulation, on the normalised quadratic revenue function, plus the type's rent income at the trend point.

```gams
*       --- the change in land owner surplus from shifting one rent after another from trend to simulation values.
*           Then add absolute revenue in the calibration point to the result, to obtain absolute revenue per land type in the sceanrio
*
*           -- Get normalized rent in calibration point
*
   p_rentCal(RMS,luEla) = (DATA(RMS,luEla,"D_AREA","TRD") / DATA(RMS,"PPri","Inpe","TRD")) ;
*
*  --- Set simulation point price to the same as the calibration point price
*
   p_rentCur(RMS,luEla) = p_rentCal(RMS,luEla) ;
*
*  --- Revenue change, one land use after the other:
*
   LOOP ( luEla,
*
*      --- set rent in land market to rent in simulation
*          ( all markets "after" luEla are still at reference prices)
*
       p_rentCur(RMS,luEla) = DATA(RMS,luEla,"D_AREA","%SIMY%")  /DATA(RMS,"PPri","Inpe","TRD");

*
*      --- Compute change in land owner surplus
*
       p_welfareRes(RMS,luEla,"ProfitLanduse","%SIMY%")
           =        SUM(  luEla1 $ p_cnstLU(RMS,luEla1), p_cnstLU(RMS,luEla1)    * (p_rentCur(RMS,luEla1) - p_rentCal(RMS,luEla1))) * 0.001
            + 0.5 * SUM( (luEla1,luEla2) $ p_hessLU(RMS,luEla1,luEla2,"CUR"),
                             p_hessLU(RMS,luEla1,luEla2,"CUR")
                             * ( p_rentCur  (RMS,luEla1)*p_rentCur  (RMS,luEla2) -p_rentCal(RMS,luEla1)*p_rentCal(RMS,luEla2))) * 0.001;

       p_rentCal(RMS,luEla) = p_rentCur(RMS,luEla);
   );
*
*  --- Undo normalization and add sum of rents in the calibration point
*
   p_welfareRes(RMS,luEla,"ProfitLanduse","%SIMY%")= p_welfareRes(RMS,luEla,"ProfitLanduse","%SIMY%")* DATA(RMS,"PPri","Inpe","TRD")
                                                   + (DATA(RMS,luEla,"LEVL","TRD") *  DATA(RMS,luEla,"D_AREA","TRD")* 0.001) $ p_hessLU(RMS,luEla,luEla,"CUR");
```

Departures from CAPRI: none (checked on CAPRI's Green Deal step: its ProfitLandUse in all 45 regions from its own data, capri_mod/tests/test_noneu_land_welfare.py).

<a id="e12"></a>
## p_welfareRes (l. 448-449)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_welfareRes_ProfitAgr`: p_welfareRes(RMSSUP, "ProfitAgr"): the agricultural profit, sum over the activities of their gross value added per unit (MGVA, the model's net revenue per ha or head) times their levels (sequences in the same order).

```gams
p_welfareRes(RMSSUP,"ProfitAgr",XX1,"%SIMY%")
   = SUM(PACT_TO_XX(MPACT,XX1), DATA(RMSSUP,MPACT,"MGVA","%SIMY%") * DATA(RMSSUP,MPACT,"LEVL","%SIMY%")*0.001);
```

In CAPRI-MOD's notation: ProfitAgr_XX1 = sum over the activities a with PACT_TO_XX(a, XX1) of MGVA_a L_a; the caller passes one product's activities (capri_mod/income/welfare_products.py: the model's activities by their CAPRI members' PACT_TO_XX, the technology mix's MGVA on the area moved with its crop). Departures from CAPRI: the units (EUR 1000 from EUR per ha or head and 1000 ha or heads; the caller's x 0.001 to million EUR); the outputs and inputs no activity holds: p_welfareRes_ProfitAgr_INPE.

Departures from CAPRI: the units (EUR 1000 from EUR per ha or head and 1000 ha or heads; the caller's x 0.001 to million EUR); the outputs and inputs no activity holds: p_welfareRes_ProfitAgr_INPE.

<a id="e13"></a>
## p_welfareRes (l. 451-456)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_welfareRes_ProfitAgr_INPE`: p_welfareRes(RMSSUP, "ProfitAgr", "INPE"): the profit of the outputs and inputs no activity produces or uses, added to the activities' assigned to INPE (EUR million).

```gams
*    --- add output/inputs not assigned to activities and deduct land rent from sol_simy.gms
*        (NECR ,    ARES ,    LRES ,    SERI ,    mitiI,    RQUO ,    SERO ,    NASA ,    mitiO)
*        of these probably only mitiI and mitiO have non-zero entries
   p_welfareRes(RMSSUP,"ProfitAgr","INPE","%SIMY%") = p_welfareRes(RMSSUP,"ProfitAgr","INPE","%SIMY%")
     + SUM( O $ (NOT SUM(PACT_TO_O(MPACT,O),1)), DATA(RMSSUP,"EAAG",O,"%SIMY%"))
     - SUM( I $ (NOT SUM(PACT_TO_I(MPACT,I),1)), DATA(RMSSUP,"EAAG",I,"%SIMY%"));
```

In CAPRI-MOD's notation: INPE += sum EAAG_O - sum EAAG_I over the items outside PACT_TO_O and PACT_TO_I. Departures from CAPRI: the model's are the mitigation options' revenue and cost (mitiO, mitiI), booked at the region (register DEP-54), where CAPRI's are the activities' (sol_simy.gms l. 1471-1473) and so in their product's ProfitAgr.

Departures from CAPRI: the model's are the mitigation options' revenue and cost (mitiO, mitiI), booked at the region (register DEP-54), where CAPRI's are the activities' (sol_simy.gms l. 1471-1473) and so in their product's ProfitAgr.

<a id="e14"></a>
## p_welfareRes (l. 459-460)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_welfareRes_ProfitAgr_LAND`: p_welfareRes(RMSSUP, "ProfitAgr", "LAND"): the land rents, with CAPRI's land market (supremaMrk, as in its 2030 reference run), a cost of the farms (EUR million).

```gams
$iftheni.spam36 %supremaMrk%==on
   p_welfareRes(RMSSUP,"ProfitAgr","LAND","%SIMY%") = - DATA(RMSSUP,"EAAG","RENT","%SIMY%");
```

Departures from CAPRI: none.

<a id="e15"></a>
## p_welfareRes (l. 507-514)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_welfareRes_ProfitFeed`: p_welfareRes(RMS, "ProfitFeed", XX1, SIMY) of the regions without supply models with CAPRI's feed functions (FeedNQ_): one feed's (or the feed energy's, FEDE) term on the straight path, p0 (r - 1) (q0 + dq / 2), the caller subtracting the feeds' and adding the energy's.

```gams
p_welfareRes(RMS,"ProfitFeed",XX1,"%SIMY%") $ p_cnstNQFeed(RMS,XX1)
  =          - SUM(  ZZ1 $ p_cnstNQFeed(RMS,ZZ1),
                     p_cnstNQFeed(RMS,ZZ1) * ( PS_Y(RMS,ZZ1) - PS_CAL(RMS,ZZ1))) * 0.001

       - 0.5 * SUM( (ZZ1,YY1) $ p_hessNQFeed(RMS,ZZ1,YY1,"CUR"),
                      p_hessNQFeed(RMS,ZZ1,YY1,"CUR")
                      * ( PS_Y(RMS,ZZ1) * PS_Y(RMS,YY1)
                        - PS_CAL(RMS,ZZ1) * PS_CAL(RMS,YY1) ))  * 0.001;
```

In CAPRI-MOD's notation: dPi = - sum_x p0_x (r_x - 1)(F0_x + dF_x / 2) + p_E (phi - 1)(E0 + dE / 2). Departures from CAPRI: the straight-path integral (all prices at once; CAPRI's good by good, the same value for its symmetric Hessian); the energy's term from the energy fed (REGISTERED: it stands for CAPRI's FEDE row).

Departures from CAPRI: the straight-path integral (all prices at once; CAPRI's good by good, the same value for its symmetric Hessian); the energy's term from the energy fed (REGISTERED: it stands for CAPRI's FEDE row).

<a id="e16"></a>
## p_welfareRes (l. 714-740)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_welfareRes_PSEs_XX1`: p_welfareRes(RMS, "PSEs", XX1): the domestic support of a market product, the budget's cost: the premiums paid to its outputs (FEOP over CAP_TO_TRD, a sequence), the market's support wedges times their quantities, the export subsidies and the intervention costs, with a minus sign (EUR million).

```gams
*    ---- domestic support (using XX1 to cover land subsidies)
*
   p_welfareRes(RMS,"PSEs",XX1,"%SIMY%") =
*
*    --- costs of EU premium schemes
*
     - SUM(CAP_TO_TRD(MARR,XX1), DATA(RMS,"FEOP",MARR,"%SIMY%"))
*
*    --- PSEs
*
*      do not count here emission taxes on MILK as they are re-booked in sol_market on emiTaxOth. These are considered below
*      as a separate welfare effect after coment "gross emission tax revenues:"
    - (DATA(RMS,"CSEi",XX1,"%SIMY%") $ (not DATA(RMS,"emiTaxOth",XX1,"%SIMY%") $ sameas(XX1,"MILK"))
      +DATA(RMS,"CSEd",XX1,"%SIMY%"))                                            * DATA(RMS,"Hcon",XX1,"%SIMY%") * 0.001
    - (DATA(RMS,"PSEd",XX1,"%SIMY%")+DATA(RMS,"AREP",XX1,"%SIMY%"))              * DATA(RMS,"Prod",XX1,"%SIMY%") * 0.001
*      do not count here emission taxes as they are re-booked in sol_market on emiTaxOth :
    - (DATA(RMS,"PSEi",XX1,"%SIMY%") $ (not DATA(RMS,"emiTaxOth",XX1,"%SIMY%"))) * DATA(RMS,"Prod",XX1,"%SIMY%") * 0.001
    - (DATA(RMS,"FSEi",XX1,"%SIMY%"))                                            * DATA(RMS,"Feed",XX1,"%SIMY%") * 0.001
    - (DATA(RMS,"PrcA",XX1,"%SIMY%"))                                            * DATA(RMS,"Proc",XX1,"%SIMY%") * 0.001
*
*    --- plus export subsidies
*
    -  SUM(CAP_TO_TRD(MARR,XX1), DATA(RMS,"FEOE",MARR,"%SIMY%"))
*
*    --- plus costs of market interventions
*
    -  SUM(CAP_TO_TRD(MARR,XX1), DATA(RMS,"FEOS",MARR,"%SIMY%"));
```

In CAPRI-MOD's notation: PSEs = - sum FEOP - (CSEi + CSEd) Hcon / 1000 - (PSEd + AREP + PSEi) Prod / 1000 - FSEi Feed / 1000 - PrcA Proc / 1000 - FEOE - FEOS (the emission tax on milk and the emission taxes, re-booked by CAPRI's market on emiTaxOth, are not in the wedges the caller passes). Departures from CAPRI: the model's member states pass FEOP alone (capri_mod/income/feoga.py): the market's support wedges, export subsidies and intervention are 0 for the EU member states at CAPRI's 2030 reference (Denmark's PSEs = - FEOP product by product, its total -882.3 = - FEOP TOOA, EUR million of 2030; ref2030_welfare.parquet, dataOut).

Departures from CAPRI: the model's member states pass FEOP alone (capri_mod/income/feoga.py): the market's support wedges, export subsidies and intervention are 0 for the EU member states at CAPRI's 2030 reference (Denmark's PSEs = - FEOP product by product, its total -882.3 = - FEOP TOOA, EUR million of 2030; ref2030_welfare.parquet, dataOut).

<a id="e17"></a>
## p_welfareRes (l. 742-746)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_welfareRes_PSEs_INPE`: p_welfareRes(RMSSUP, "PSEs", "INPE"): the support of the outputs outside the market's products (the fodder, the young animals, raw milk ...), their FEOGA outlays with a minus sign (a sequence; EUR million).

```gams
*    --- show CAP subsidies to products not covered by market part (fodder production, young animals etc.)
*        on INPE
*
   p_welfareRes(RMSSUP,"PSEs","INPE","%SIMY%") =
          - SUM(O $ (NOT SUM(CAP_TO_TRD(O,XX),1)), DATA(RMSSUP,"FEOG",O,"%SIMY%"));
```

In CAPRI-MOD's notation: INPE = - sum FEOG over the outputs outside CAP_TO_TRD; FEOG = FEOP + FEOS + FEOE + FEOC + FEOI + FEOF (reports/feoga.gms l. 326-332), in the model's member states FEOP (the others 0, as in the EU at CAPRI's 2030 reference). Departures from CAPRI: none in the statement.

Departures from CAPRI: none in the statement.

<a id="e18"></a>
## p_welfareRes (l. 748-749)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_welfareRes_EAAG_PSEs`: p_welfareRes(RMS, "EAAG", "PSEs") and p_welfareRes(RMS, "PSEs", "INCE"): the domestic support, the sum over the products (XX1, INPE included; EUR million).

```gams
p_welfareRes(RMS,"EAAG","PSEs","%SIMY%") = SUM(XX1, p_welfareRes(RMS,"PSEs",XX1,"%SIMY%"));
p_welfareRes(RMS,"PSEs","INCE","%SIMY%") = p_welfareRes(RMS,"EAAG","PSEs","%SIMY%");
```

Departures from CAPRI: none.

<a id="e19"></a>
## p_welfareRes (l. 841-846)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_welfareRes_EAAG_ProfitAgr`: p_welfareRes(RMSSUP, "EAAG", "ProfitAgr") and p_welfareRes(RMSSUP, "ProfitAgr", "INCE"): the farms' total profit, the region's income less the land rents (CAPRI's land market, supremaMrk, as in its 2030 reference run).

```gams
   p_welfareRes(RMSSUP,"EAAG","ProfitAgr","%SIMY%")   = DATA(RMSSUP,"EAAG","MGVA","%SIMY%")
$ifi %supremaMrk%==on                                 - DATA(RMSSUP,"EAAG","RENT","%SIMY%")
*                                                      - DATA(RMSSUP,"EAAG","EmiNetTaxAgr","%SIMY%")
                                                      ;

   p_welfareRes(RMSSUP,"ProfitAgr","INCE","%SIMY%")   = p_welfareRes(RMSSUP,"EAAG","ProfitAgr","%SIMY%")   ;
```

In CAPRI-MOD's notation: ProfitAgr = MGVA - RENT. Departures from CAPRI: the region's activity-based income (sol_simy.gms l. 2586, AGGT, coupling/equations/sol_simy.py DATA_AGGT_MGVA) in place of the product-based EAAG MGVA, which CAPRI compares with it (sol_simy.gms l. 2600-2615: a difference above EUR 1,000 is reported) and the model does not compute yet (income I2); the caller's units.

Departures from CAPRI: the region's activity-based income (sol_simy.gms l. 2586, AGGT, coupling/equations/sol_simy.py DATA_AGGT_MGVA) in place of the product-based EAAG MGVA, which CAPRI compares with it (sol_simy.gms l. 2600-2615: a difference above EUR 1,000 is reported) and the model does not compute yet (income I2); the caller's units.

<a id="e20"></a>
## p_welfareRes (l. 851-855)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_welfareRes_EAAG_ProfitAgrNetTax`: p_welfareRes(RMSSUP, "EAAG", "ProfitAgrNetTax") and p_welfareRes(RMSSUP, "ProfitAgrNetTax", "INCE"): the farms' profit net of the emission tax on GWPA (its net tax DATA(RMSSUP, "EmiNetTaxAgr", "GWPA"), capri_mod/income/ emission_tax.py; the GLUC tax is not in it), the caller's units.

```gams
p_welfareRes(RMSSUP,"EAAG","ProfitAgrNetTax","%SIMY%")   = p_welfareRes(RMSSUP,"EAAG","ProfitAgr","%SIMY%")
                                                           - DATA(RMSSUP,"EmiNetTaxAgr","GWPA","%SIMY%")
                                                   ;

p_welfareRes(RMSSUP,"ProfitAgrNetTax","INCE","%SIMY%")   = p_welfareRes(RMSSUP,"EAAG","ProfitAgrNetTax","%SIMY%")   ;
```

Departures from CAPRI: none.

<a id="e21"></a>
## p_welfareRes (l. 861-868)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_welfareRes_rmAgg`: p_welfareRes(rmAgg, WelfPos, ROWS1, SIMY): a market region's welfare position (ProfitAgr, PSEs) per row, the sum over its member states (RMS_TO_RM: A_EU_WEST, A_EU_EAST).

```gams
*  --- aggregation to regional aggregates
*      NOTE: OAGG and INCE will be aggegated from components below

   p_welfareRes(rmAgg,"EAAG",WelfPos_ROWS,"%SIMY%")
      = SUM(RMS_TO_RM(rmsAgg,rmAgg), p_welfareRes(rmsAgg,"EAAG",WelfPos_ROWS,"%SIMY%"));

   p_welfareRes(rmAgg,WelfPos,ROWS1,"%SIMY%")
     = SUM(RMS_TO_RM(rmsAgg,rmAgg), p_welfareRes(rmsAgg,WelfPos,ROWS1,"%SIMY%"));
```

Departures from CAPRI: none (computed where all the region's member states are in the run: capri_mod/income/eaa_aggregates.py).

<a id="e22"></a>
## p_welfareRes (l. 872-885)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_welfareRes_Welfare`: p_welfareRes(RMAll, "Welfare", ROWS1, SIMY): the total welfare, the sum of its components per region (a DataFrame of the components by region; pandas' sum over the columns).

```gams
   p_welfareRes(RMAll,"Welfare",ROWS1,"%SIMY%")
      =  p_welfareRes(RMAll,"CSSP",ROWS1,"%SIMY%")
       + p_welfareRes(RMAll,"ProfitProc",ROWS1,"%SIMY%")
       + p_welfareRes(RMAll,"ProfitDairy",ROWS1,"%SIMY%")
       + p_welfareRes(RMAll,"ProfitAgr",ROWS1,"%SIMY%")
       + p_welfareRes(RMAll,"ProfitFeed",ROWS1,"%SIMY%")
       + p_welfareRes(RMAll,"TariffRev",ROWS1,"%SIMY%")
       + p_welfareRes(RMAll,"ProfitLandUse",ROWS1,"%SIMY%")
       + p_welfareRes(RMAll,"TRQRents",ROWS1,"%SIMY%")
*        need to include emission tax levied on agriculture in RMSSUP if this emission tax is deducted from ag income
*       + p_welfareRes(RMAll,"EmiNetTaxAgr",ROWS1,"%SIMY%")
*        need to include emission tax levied on processing or input supply industry if these have decreased PRIC and increased CPRI
*       + p_welfareRes(RMAll,"EmiNetTaxOth",ROWS1,"%SIMY%")
       + p_welfareRes(RMAll,"PSES",ROWS1,"%SIMY%");
```

Departures from CAPRI: the market's agents' components (CSSP, ProfitProc, ProfitDairy, ProfitAgr, ProfitFeed, TariffRev, TRQRents); the supply models' ProfitLandUse and PSES are coupling/reporting.py's, added in its totals.

<a id="e23"></a>
## p_welfareRes (l. 897)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_welfareRes_OAGG`: p_welfareRes(RMAll, WelfPos, OAGG, SIMY): a product aggregate's welfare position, the sum over its market products (R_T_OAGG(OAGG, XX)).

```gams
p_welfareRes(RMAll,WelfPos,OAGG,"%SIMY%")        = SUM(R_T_OAGG(OAGG,XX),  p_welfareRes(RMAll,WelfPos,XX,"%SIMY%"));
```

Departures from CAPRI: none.

<a id="e24"></a>
## p_welfareRes (l. 901-902)

CAPRI-MOD: `capri_mod/market/equations/welfare.py`, `p_welfareRes_RW`: p_welfareRes(RW, WelfPos, Rows, SIMY): a world region's welfare position (EU, EU27yr19: A_EU_WEST and A_EU_EAST), the sum over its market regions (RW_TO_RM).

```gams
p_welfareRes(RW,WelfPos,Rows,"%SIMY%")           = SUM(RW_TO_RM(RW,RM), p_welfareRes(RM,WelfPos,Rows,"%SIMY%"));
p_welfareRes(RW,WelfPos,"INCE","%SIMY%")         = SUM(RW_TO_RM(RW,RM), p_welfareRes(RM,WelfPos,"INCE","%SIMY%"));
```

Departures from CAPRI: none (computed where all the region's market regions are).
