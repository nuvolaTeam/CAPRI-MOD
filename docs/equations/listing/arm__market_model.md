# arm/market_model.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/arm/market_model.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 79 quoted blocks, 47 of them equations; 63 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [826-839](#e1) | `GLDemandFS_` | `capri_mod.market.equations.market_model.demand.GLDemandFS_` | the module's |
| [845-854](#e2) | `GLDemandGS_` | `capri_mod.market.equations.market_model.demand.GLDemandGS_` | the module's |
| [860-886](#e3) | `GLDemandGiS_` | `capri_mod.market.equations.market_model.demand.GLDemandGis_` | the module's |
| [891-903](#e4) | `XiS_` | `capri_mod.market.equations.market_model.demand.XiS_` | the module's |
| [951-965](#e5) | `feedBlkPrice_` | `capri_mod.market.equations.market_model.feed.feedBlkPrice_` | the module's |
| [972-993](#e6) | `feedBlk_` | `capri_mod.market.equations.market_model.feed.feedBlk_` | the module's |
| [999-1012](#e7) | `feedShareEqu_` | `capri_mod.market.equations.market_model.feed.FeedShareEqu_` | the module's |
| [1018-1028](#e8) | `FeedBal_` | `capri_mod.market.equations.market_model.feed.FeedBal_` | the module's |
| [1033-1048](#e9) | `FeedNQ_` | `capri_mod.market.equations.market_model.feed.FeedNQ_` | the module's |
| [1053-1063](#e10) | `FeedFudge_` | `capri_mod.market.equations.market_model.fudging.ProdFudge_` | the module's |
| [1069-1084](#e11) | `DairyNQ_` | `capri_mod.market.equations.market_model.dairy.DairyNQ_G` | the module's |
| [1089-1099](#e12) | `ProcMargM_` | `capri_mod.market.equations.market_model.dairy.ProcMargM_` | the module's |
| [1103-1112](#e13) | `FatsProtBal_` | `capri_mod.market.equations.market_model.dairy.FatsProtBal_row` | the module's |
| [1118-1136](#e14) | `ProcMargO_` | `capri_mod.market.equations.market_model.processing.ProcMargO_` | the module's |
| [1140-1152](#e15) | `ProcNQ_` | `capri_mod.market.equations.market_model.processing.ProcNQ_margin` | the module's |
| [1158-1163](#e16) | `ProcFudge_` | `capri_mod.market.equations.market_model.processing.ProcFudge_` | the module's |
| [1168-1177](#e17) | `ProcO_` | `capri_mod.market.equations.market_model.processing.ProcO_` | the module's |
| [1186-1205](#e18) | `SupplyBiof_` | `capri_mod.market.equations.market_model.biofuels.SupplyBiof_` | the module's |
| [1233-1246](#e19) | `prodBiof_` | `capri_mod.market.equations.market_model.biofuels.ProdBiof_` | the module's |
| [1283-1307](#e20) | `biofFeedCost_` | `capri_mod.market.equations.market_model.biofuels.BiofFeedCost_` | the module's |
| [1313-1334](#e21) | `biofFeedCostAgg_` | `capri_mod.market.equations.market_model.biofuels.BiofFeedCostAgg_` | the module's |
| [1341-1382](#e22) | `Biof_` | `capri_mod.market.equations.market_model.biofuels.Biof_` | the module's |
| [1384-1388](#e23) | `biofPriceRel_` | `capri_mod.market.equations.market_model.biofuels.BiofPriceRel_` | the module's |
| [1393-1415](#e24) | `biofDemShare_` | `capri_mod.market.equations.market_model.biofuels.biofDemshare_` | the module's |
| [1421-1438](#e25) | `biofDem_` | `capri_mod.market.equations.market_model.biofuels.biofDem_` | the module's |
| [1442-1452](#e26) | `MaprFeed_` | `capri_mod.market.equations.market_model.processing.MaprFeed_` | the module's |
| [1480-1521](#e27) | `procYield_` | `capri_mod.market.equations.market_model.processing.procYield_` | the module's |
| [1529-1572](#e28) | `ProdNQ_` | `capri_mod.market.equations.market_model.supply.ProdNQ_` | the module's |
| [1579-1602](#e29) | `yaniMarket_` | `capri_mod.market.equations.market_model.supply.yaniMarket_` | the module's |
| [1698-1701](#e30) | `LndSupplyEqualsDemand_` | `capri_mod.market.equations.market_model.land.LndSupplyEqualsDemand_` | the module's |
| [1707-1722](#e31) | `rentFromProdpriceLand_` | `capri_mod.market.equations.market_model.land.rentFromProdpriceLand_` | the module's |
| [1707-1722](#e32) | `rentFromProdpriceLand_` | `capri_mod.market.equations.market_model.lulucf.rentFromProdpriceLand_glucCost` | ported |
| [1725-1731](#e33) | `rentForForeOlndArtif_` | `capri_mod.market.equations.market_model.lulucf.rentForForeOlndArtif_` | ported |
| [1737-1746](#e34) | `LandSupplyMNL_` | `capri_mod.market.equations.market_model.land.LandSupplyMNL_` | the module's |
| [1758-1776](#e35) | `NumeraireLand_` | `capri_mod.market.equations.market_model.land.LandSupplyMNL_` | the module's |
| [1779-1790](#e36) | `LandSupplyRatio_` | `capri_mod.market.equations.market_model.land.LandSupplyMNL_` | the module's |
| [1923-1930](#e37) | `LinkLuWithShares_` | `capri_mod.market.equations.market_model.land.LinkLuWithShares_` | the module's |
| [1938-1945](#e38) | `luClassFinal_` | `capri_mod.market.equations.market_model.land.luClassFinal_Initial` | the module's |
| [1950-1955](#e39) | `luClassInitial_` | `capri_mod.market.equations.market_model.land.luClassFinal_Initial` | the module's |
| [1960-1968](#e40) | `FocLUC_` | `capri_mod.market.equations.market_model.land.FocLUC_` | the module's |
| [1980-1985](#e41) | `derivativeOfGammaLUC_` | `capri_mod.market.equations.market_model.land.FocLUC_` | the module's |
| [2006-2016](#e42) | `landshareMrk_` | `capri_mod.market.equations.market_model.lulucf.landshareMrk_` | ported |
| [2023-2044](#e43) | `bioMassPerHaMrk_` | `capri_mod.market.equations.market_model.lulucf.bioMassPerHaMrk_` | ported |
| [2049-2070](#e44) | `GWPCO2BIOMrkLu_` | `capri_mod.market.equations.market_model.lulucf.GWPCO2BIOMrkLu_` | ported |
| [2075-2078](#e45) | `GWPCO2BIOMrk_` | `capri_mod.market.equations.market_model.lulucf.GWPCO2BIOMrk_` | ported |
| [2089-2099](#e46) | `socGrslndMrk_` | `capri_mod.market.equations.market_model.lulucf.socGrslndMrk_` | ported |
| [2103-2129](#e47) | `SOCFactorMrk_` | `capri_mod.market.equations.market_model.lulucf.SOCFactorMrk_` | ported |
| [2139-2204](#e48) | `GWPCO2SOIMrkLu_` | `capri_mod.market.equations.market_model.lulucf.GWPCO2SOIMrkLu_` | ported |
| [2218-2222](#e49) | `GWPN2OSOIMrkLu_` | `capri_mod.market.equations.market_model.lulucf.GWPN2OSOIMrkLu_` | ported |
| [2236-2245](#e50) | `GWPCO2BURMrkLu_` | `capri_mod.market.equations.market_model.lulucf.GWPCO2BURMrkLu_` | ported |
| [2257-2266](#e51) | `GWPCH4BURMrkLu_` | `capri_mod.market.equations.market_model.lulucf.GWPCH4BURMrkLu_` | ported |
| [2278-2286](#e52) | `GWPN2OBURMrkLu_` | `capri_mod.market.equations.market_model.lulucf.GWPN2OBURMrkLu_` | ported |
| [2303-2313](#e53) | `GWPCO2HISMrkLU_` | `capri_mod.market.equations.market_model.lulucf.GWPCO2HISMrkLU_` | ported |
| [2324-2334](#e54) | `GWPCH4HISMrkLU_` | `capri_mod.market.equations.market_model.lulucf.GWPCH4HISMrkLU_` | ported |
| [2345-2353](#e55) | `GWPglucMrkLu_` | `capri_mod.market.equations.market_model.lulucf.GWPglucMrkLu_` | ported |
| [2357-2366](#e56) | `glucCostPerHa_` | `capri_mod.market.equations.market_model.lulucf.glucCostPerHa_` | departure |
| [2420-2432](#e57) | `ProdFudge_` | `capri_mod.market.equations.market_model.dairy.ProdFudge_` | the module's |
| [2420-2432](#e58) | `ProdFudge_` | `capri_mod.market.equations.market_model.fudging.ProdFudge_` | the module's |
| [2632-2650](#e59) | `SupBalM_` | `capri_mod.market.equations.market_model.armington.SupBalM_` | the module's |
| [2706-2715](#e60) | `arm2QuantShares_` | `capri_mod.market.equations.market_model.armington.arm2QuantShares_` | the module's |
| [2721-2730](#e61) | `domSalesShares_` | `capri_mod.market.equations.market_model.armington.domSalesShares_` | the module's |
| [2749-2781](#e62) | `importShares_` | `capri_mod.market.equations.market_model.armington.importShares_` | the module's |
| [2849-2910](#e63) | `impPrice_` | `capri_mod.market.equations.market_model.prices.impPrice_` | the module's |
| [2921-2931](#e64) | `arm1Price_` | `capri_mod.market.equations.cal_armington.arm1Price_` | the module's |
| [2950-2956](#e65) | `arm1PriceAgg_` | `capri_mod.market.equations.market_model.prices.arm1PriceAgg_` | the module's |
| [3004-3028](#e66) | `arm2PriceAgg_` | `capri_mod.market.equations.market_model.prices.arm2PriceAgg_` | the module's |
| [3032-3038](#e67) | `Cpri_` | `capri_mod.market.equations.market_model.prices.CPri_` | the module's |
| [3074-3080](#e68) | `PMrk_` | `capri_mod.market.equations.market_model.prices.PMrk_` | the module's |
| [3088-3100](#e69) | `MarketPriceAgg_` | `capri_mod.market.equations.market_model.prices.MarketPriceAgg_weights` | the module's |
| [3176-3189](#e70) | `EntryPriceDriver_` | `capri_mod.market.equations.market_model.border.EntryPriceDriver_` | the module's |
| [3204-3216](#e71) | `tarSpecIfEntryPrice_` | `capri_mod.market.equations.market_model.border.tarSpecIfEntryPrice_` | the module's |
| [3236-3252](#e72) | `FlexLevyNotCut_` | `capri_mod.market.equations.market_model.border.FlexLevyNotCut_` | the module's |
| [3258-3268](#e73) | `FlexLevy_` | `capri_mod.market.equations.market_model.border.FlexLevy_` | the module's |
| [3275-3284](#e74) | `trqSigmoidFunc_` | `capri_mod.market.equations.market_model.border.trqSigmoidFunc_` | the module's |
| [3292-3363](#e75) | `tarSpec_` | `capri_mod.market.equations.market_model.border.tarSpec_` | the module's |
| [3369-3394](#e76) | `prefTriggerPrice_` | `capri_mod.market.equations.market_model.border.prefTriggerPrice_` | the module's |
| [3399-3412](#e77) | `tarSpecW_` | `capri_mod.market.equations.market_model.border.tarSpecW_` | the module's |
| [3417-3470](#e78) | `tarAdval_` | `capri_mod.market.equations.market_model.border.tarAdVal_` | the module's |
| [3475-3487](#e79) | `tarAdValW_` | `capri_mod.market.equations.market_model.border.tarAdValW_` | the module's |

<a id="e1"></a>
## GLDemandFS_ (l. 826-839)

CAPRI-MOD: `capri_mod/market/equations/market_model/demand.py`, `GLDemandFS_`: GLDemandFS_(RMS) (l. 826-839): F, the commitments' value at the consumer prices, d' p (EUR per head; CAPRI's p_pdGL x v_consPrice x 1e-3 with prices in EUR/t, the model's in EUR/kg).

```gams
GLDemandFS_(RMS) $ sum(xxx $ v_consQuant.range(RMS,XXX),1) ..
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/demand.py](#m-capri-mod-market-equations-market-model-demand-py)).

<a id="e2"></a>
## GLDemandGS_ (l. 845-854)

CAPRI-MOD: `capri_mod/market/equations/market_model/demand.py`, `GLDemandGS_`: GLDemandGS_(RMS) (l. 845-854): G = sqrt(p)' B sqrt(p), written as the dot product of sq = sqrt(p) with Bs = B sqrt(p) (the builder's product, which GLDemandGis_ shares; CAPRI's sum over the pairs of p_pbGL x sqrt(p_x p_y x 1e-6)).

```gams
GLDemandGS_(RMS) $ sum(xxx $ v_consQuant.range(RMS,XXX),1) ..
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/demand.py](#m-capri-mod-market-equations-market-model-demand-py)).

<a id="e3"></a>
## GLDemandGiS_ (l. 860-886)

CAPRI-MOD: `capri_mod/market/equations/market_model/demand.py`, `GLDemandGis_`: GLDemandGis_(RMS, XXX) (l. 860-886; CAPRI's definition spells it GLDemandGiS_): G_i = (B sqrt(p))_i / sqrt(p_i), the derivatives of G, as Bs / sq. CAPRI multiplies and divides by the calibration price "only to stabilize the numerical solution" (its comment); the model does not.

```gams
GLDemandGiS_(RMS,XXX) $ (  (v_consQuant.LO(RMS,XXX) ne v_consQuant.UP(RMS,XXX))
                         $ DATA(RMS,"HCon",XXX,"CUR"))  ..
    v_GLDemandGis(RMS,XXX)
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/demand.py](#m-capri-mod-market-equations-market-model-demand-py)).

<a id="e4"></a>
## XiS_ (l. 891-903)

CAPRI-MOD: `capri_mod/market/equations/market_model/demand.py`, `XiS_`: XiS_(RMS, XXX) (l. 891-903): the human consumption, x_i = [G_i / G (Y ir - F) + d_i] INHA / 1000 (1000 t; CAPRI's DATA(Ince) / DATA(INHA) is Y, the model moves it by the income ratio ir).

```gams
XiS_(RMS,XXX)  $ (  (v_consQuant.LO(RMS,XXX) ne v_consQuant.UP(RMS,XXX))
                  $ DATA(RMS,"HCon",XXX,"CUR")) ..
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/demand.py](#m-capri-mod-market-equations-market-model-demand-py)).

<a id="e5"></a>
## feedBlkPrice_ (l. 951-965)

CAPRI-MOD: `capri_mod/market/equations/market_model/feed.py`, `feedBlkPrice_`: feedBlkPrice_(RMSSUP, FEED_TRD) (l. 951-965): the bulk's CES price index, (sum_i s_i rr_i^(1 - rho))^(1 / (1 - rho)), s CAPRI's value shares (p_dpCESFeed), rr the products' price ratios (floored), rho p_rhoFeed. CasADi.

```gams
feedBlkPrice_(RMSSUP,FEED_TRD) $ SUM(FEED_TO_XX(FEED_TRD,XXX) $ DATA(RMSSUP,"FEED",XXX,"CUR"), 1) ..
 v_feedBlkPrice(RMSSUP,feed_trd)
         / SUM(FEED_TO_XX(FEED_TRD,XX) $ DATA(RMSSUP,"FEED",XX,"CUR"), sum(RMS_TO_RM(RMSSUP,RM), DATA(RM,"Arm1P",XX,"CUR")+1))
         * SUM(FEED_TO_XX(FEED_TRD,XX) $ DATA(RMSSUP,"FEED",XX,"CUR"), 1)
  =E= SUM(FEED_TO_XX(FEED_TRD,XX) $ DATA(RMSSUP,"FEED",XX,"CUR"),
                                          p_dpCESFeed(RMSSUP,XX)
        * (  sum(RMS_TO_RM(RMSSUP,RM),v_arm1Price(RM,XX))
              / SUM(YY $ (FEED_TO_XX(FEED_TRD,YY) $ DATA(RMSSUP,"FEED",YY,"CUR")), sum(RMS_TO_RM(RMSSUP,RM), DATA(RM,"Arm1P",YY,"CUR")+1))
               * SUM(YY $ (FEED_TO_XX(FEED_TRD,YY) $ DATA(RMSSUP,"FEED",YY,"CUR")), 1)
           )
                                          **(1-p_rhoFeed(RMSSUP,FEED_TRD)))
                                               ** (1/(1-p_rhoFeed(RMSSUP,FEED_TRD)));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/feed.py](#m-capri-mod-market-equations-market-model-feed-py)).

<a id="e6"></a>
## feedBlk_ (l. 972-993)

CAPRI-MOD: `capri_mod/market/equations/market_model/feed.py`, `feedBlk_`: feedBlk_(RMSSUP, FEED_TRD) (l. 972-993), the bulk's response within the market solve: exp(sum_y w_y e_y log(r_y / sv_y)), e the bulk's elasticities to the products' prices (p_feedBlkElas), r the region's price ratios, sv those its supply models saw, w 1 where both are given (the ratios floored at 1e-300). CasADi.

```gams
feedBlk_(RMSSUP,FEED_TRD) $ ( SUM(FEED_TO_XX(FEED_TRD,XXX) $ DATA(RMSSUP,"FEED",XXX,"CUR"), 1) $ v_feedBlk.range(RMSSUP,FEED_TRD)) ..
    log(v_feedBlk(RMSSUP,FEED_TRD))
             / log((SUM(FEED_TO_XX(FEED_TRD,XX), DATA(RMSSUP,"FEED",XX,"CUR")) + 0.1))
         =E= (
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/feed.py](#m-capri-mod-market-equations-market-model-feed-py)).

<a id="e7"></a>
## feedShareEqu_ (l. 999-1012)

CAPRI-MOD: `capri_mod/market/equations/market_model/feed.py`, `FeedShareEqu_`: FeedShareEqu_(RMSSUP, XXX) (l. 999-1012; CAPRI's definition spells it feedShareEqu_): each product's feed in the bulk, q0 k (pb / rr)^rho (kt).

```gams
feedShareEqu_(RMSSUP,XXX) $ ( (v_feedQuant.LO(RMSSUP,XXX) ne v_feedQuant.UP(RMSSUP,XXX))
                                   $ DATA(RMSSUP,"Feed",XXX,"CUR") ) ..
    v_feedQuant(RMSSUP,XXX)/(abs(DATA(RMSSUP,"Feed",XXX,"CUR"))+0.1)
             =E= sum(FEED_TO_XX(FEED_TRD,XXX),
                 v_feedBlk(RMSSUP,FEED_TRD)/(abs(DATA(RMSSUP,"Feed",XXX,"CUR"))+0.1)
                * p_dpCESFeed(RMSSUP,XXX)
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/feed.py](#m-capri-mod-market-equations-market-model-feed-py)).

<a id="e8"></a>
## FeedBal_ (l. 1018-1028)

CAPRI-MOD: `capri_mod/market/equations/market_model/feed.py`, `FeedBal_`: FeedBal_(RMS) (l. 1018-1028), its residual: the energy fed less the energy the animals need (Mcal x 1000), (e0 + aF (FEDE - 1)) - (n0 + aN (FEDE - 1)); e0 and n0 the two sides at FEDE = 1 (FeedNQ_'s and ProdNQ_'s terms with their calories and conversion factors), aF and aN their slopes in FEDE.

```gams
FeedBal_(RMS) $ ( XXX1("FEDE") $ (not RMSSUP(RMS)) ) ..
      SUM(XX $ DATA(RMS,"Feed",XX,"CUR"),
          v_feedQuant(RMS,XX) * p_calContent(XX))
      /  (SUM(XX $ DATA(RMS,"Feed",XX,"CUR"),
              DATA(RMS,"feed",XX,"CUR") * p_calContent(XX))+0.1)
        =E= SUM( XX_ANIM_FEED $ DATA(RMS,"PROD",XX_ANIM_FEED,"CUR"),
               v_prodQuant(RMS,XX_ANIM_FEED) * pv_feedConv(RMS,XX_ANIM_FEED,"CUR"))
         /  (SUM(XX $ DATA(RMS,"Feed",XX,"CUR"),
               DATA(RMS,"feed",XX,"CUR") * p_calContent(XX))+0.1);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/feed.py](#m-capri-mod-market-equations-market-model-feed-py)).

<a id="e9"></a>
## FeedNQ_ (l. 1033-1048)

CAPRI-MOD: `capri_mod/market/equations/market_model/feed.py`, `FeedNQ_`: FeedNQ_(RMS, XX) (l. 1033-1048), the feeds' change from their base (kt) in a non-EU behavioural region: H (ra - 1) + hF (FEDE - 1), H CAPRI's Hessian terms on the Armington price ratios, hF on the feed energy's. CasADi.

```gams
FeedNQ_(RMS,XX) $ (   (v_feedQuant.LO(RMS,XX) ne v_feedQuant.UP(RMS,XX))
                    $ (XXX(XX) or XXX1("FEDE"))
                    $ (NOT RMSSUP(RMS))
                    $ DATA(RMS,"Feed",XX,"CUR") ) ..
    ( v_feedQuantNeg(RMS,XX) $ ( v_feedQuant.LO(RMS,XX) LE 0)
+     v_feedQuant(RMS,XX)    $ ( v_feedQuant.LO(RMS,XX) GT 0)) / (abs(DATA(RMS,"Feed",XX,"CUR"))+0.1)
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/feed.py](#m-capri-mod-market-equations-market-model-feed-py)).

<a id="e10"></a>
## FeedFudge_ (l. 1053-1063)

CAPRI-MOD: `capri_mod/market/equations/market_model/fudging.py`, `ProdFudge_`: ProdFudge_(RMS, XX1) (l. 2420-2432): CAPRI's smooth max of a cell's ProdNQ_ row qr, max(qr, 0) + z log1p(exp(-|qr| / z)) + 1e-11, z ProdFudge_Z of the cell's base production. CasADi. FeedFudge_ (l. 1053-1063) is the same function of a feed row, z from the feed at the calibration point.

```gams
FeedFudge_(RMS,XX) $ (      (v_feedQuant.lo(RMS,XX) LE 0)
                          $ (XXX(XX) or XXX1("FEDE"))
                          $ (v_feedQuant.LO(RMS,XX) ne v_feedQuant.UP(RMS,XX))
                          $ DATA(RMS,"Feed",XX,"CUR")) ..
    v_feedQuant(RMS,XX)/(abs(DATA(RMS,"Feed",XX,"CUR"))+0.1)
       =E=  (-ncpcm(-v_feedQuantNeg(RMS,XX), 0,1.E-2*min(1000,max(1.E-11,data(RMS,"Feed",XX,"CUR"))))  + 1.E-11)
                       /(abs(DATA(RMS,"Feed",XX,"CUR"))+0.1);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/fudging.py](#m-capri-mod-market-equations-market-model-fudging-py)).

<a id="e11"></a>
## DairyNQ_ (l. 1069-1084)

CAPRI-MOD: `capri_mod/market/equations/market_model/dairy.py`, `DairyNQ_G`: DairyNQ_(RMS, XXX) (l. 1069-1084), a region's netput change per unit of z: H Mm / INPE (NumPy), H the region's Hessian (the MILK row reversed), Mm its ProcMargM_ matrix.

```gams
DairyNQ_(RMS,MLK) $ ( (xxx(MLK) or (sameas(MLK,"MILK") $ sum(YYY(MLK1),1)) )
                         $ (v_prodQuant.lo(RMS,MLK) ne v_prodQuant.up(RMS,MLK))
                                     $ DATA(RMS,"Prod",MLK,"CUR"))..
    ( v_prodQuantNeg(RMS,MLK) $ ( v_prodQuant.LO(RMS,MLK) LE 0)
+     v_prodQuant(RMS,MLK)    $ ( V_prodQuant.LO(RMS,MLK) GT 0) )
                                                             / (DATA(RMS,"Prod",MLK,"CUR")+0.1)
       =E= (p_cnstNQDairy(RMS,MLK)
          + SUM( YY $ (   DATA(RMS,"PPri",YY,"CUR")     $ (NOT MLK(YY))
                        + DATA(RMS,"ProcMarg",YY,"CUR") $ MLK(YY)),
                            p_hessNQDairy(RMS,MLK,YY,"CUR")
             * (   v_prodPrice(RMS,YY)  $ (NOT MLK(YY))
                 + v_procMarg(RMS,YY)   $  MLK(YY)      ) /v_prodPrice(RMS,"Inpe")))
                                                            / (DATA(RMS,"Prod",MLK,"CUR")+0.1);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/dairy.py](#m-capri-mod-market-equations-market-model-dairy-py)).

<a id="e12"></a>
## ProcMargM_ (l. 1089-1099)

CAPRI-MOD: `capri_mod/market/equations/market_model/dairy.py`, `ProcMargM_`: ProcMargM_(RMS, XXX) (l. 1089-1099), a dairy product's margin change per unit of the price ratios: its coefficients on z_k, z_F and z_P, (p, -f pF, -r pP): the product's price less its fat and protein contents at their prices. Returns the three coefficients.

```gams
ProcMargM_(RMS,MLK) $ (SUM(YY, ABS(p_hessNQDairy(RMS,MLK,YY,"CUR")))
                          $ (XXX(MLK) or (sameas(MLK,"MILK") $ sum(YYY(MLK1),1)) )) ..
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/dairy.py](#m-capri-mod-market-equations-market-model-dairy-py)).

<a id="e13"></a>
## FatsProtBal_ (l. 1103-1112)

CAPRI-MOD: `capri_mod/market/equations/market_model/dairy.py`, `FatsProtBal_row`: FatsProtBal_(RMS, XXX) (l. 1103-1112), a region's term of the fat (or protein) row: (sgn f) Gs, sgn +1 for raw milk and -1 for the products, f the contents (NumPy).

```gams
FatsProtBal_(RMS,FatsProt) $ ( (v_priceFatProt.lo(RMS,FatsProt) ne v_priceFatProt.up(RMS,FatsProt))
                               $ (sum(XXX(MLK),1) ge 1))..
    (v_prodQuant(RMS,"MILK") * DATA(RMS,FatsProt,"MILK","CUR"))
        / (DATA(RMS,"PROD","MILK","CUR")* DATA(RMS,FatsProt,"MILK","CUR")+1)
          =E= SUM(MLK $ (NOT SAMEAS(MLK,"MILK")),
                    (  v_prodQuant(RMS,MLK) $ DATA(RMS,"Prod",MLK,"CUR")
                     - v_procQuant(RMS,MLK) $ DATA(RMS,"Proc",MLK,"CUR"))
                                                              * DATA(RMS,FatsProt,MLK,"CUR"))
        / (DATA(RMS,"PROD","MILK","CUR")* DATA(RMS,FatsProt,"MILK","CUR")+1);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/dairy.py](#m-capri-mod-market-equations-market-model-dairy-py)).

<a id="e14"></a>
## ProcMargO_ (l. 1118-1136)

CAPRI-MOD: `capri_mod/market/equations/market_model/processing.py`, `ProcMargO_`: ProcMargO_(RMS, SED) (l. 1118-1136): the crushing margin of an oilseed, the oil's and cake's value per t of seed less the seed's price, -a1 r_s + ppo r_o y_o + ppc r_c y_c (EUR/t; prices as CAPRI's calibration prices x the ratios).

```gams
ProcMargO_(RMS,SED) $ (
                            (v_procMarg.LO(RMS,SED) NE v_procMarg.UP(RMS,SED))
                         $  (    SUM( SED_TO_CAK(SED,CAK), DATA(RMS,"Prod",CAK,"CUR"))
                              or SUM( SED_TO_OIL(SED,OIL), DATA(RMS,"Prod",OIL,"CUR")))
                         $ DATA(RMS,"Proc",SED,"CUR")
                         $ XXX(SED)) ..
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/processing.py](#m-capri-mod-market-equations-market-model-processing-py)).

<a id="e15"></a>
## ProcNQ_ (l. 1140-1152)

CAPRI-MOD: `capri_mod/market/equations/market_model/processing.py`, `ProcNQ_margin`: ProcNQ_(RMS, SED) (l. 1140-1152), one term of an oilseed's crush: q + h (m - m0), h CAPRI's Hessian term on the margin of seed y (p_hessNQProc / PPri(INPE)), m its margin now and m0 at the calibration point (ProcMargO_).

```gams
ProcNQ_(RMS,XXX) $ ( (v_procQuant.lo(RMS,XXX) ne v_procQuant.UP(RMS,XXX)) $ DATA(RMS,"Proc",XXX,"CUR") ) ..
     (v_procQuantNeg(RMS,XXX) $ ( v_procQuant.LO(RMS,XXX) LE 0)
+     v_procQuant(RMS,XXX)    $ ( v_procQuant.LO(RMS,XXX) GT 0)) / (DATA(RMS,"Proc",XXX,"CUR")+0.1)
     =E= (p_cnstNQProc(RMS,XXX)
         + SUM( YY $ p_hessNQProc(RMS,XXX,YY,"CUR"),
                 p_hessNQProc(RMS,XXX,YY,"CUR")
                    * (  v_procMarg(RMS,YY)  $ SED(YY)
                       - SUM(RMS_TO_RM(RMS,RM),  v_arm1Price(RM,YY) $ (NOT SED(YY))
                                               - DATA(RMS,"PRCA",YY,"CUR"))))/DATA(RMS,"PPri","Inpe","CUR"))
                                                               / (DATA(RMS,"Proc",XXX,"CUR")+0.1);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/processing.py](#m-capri-mod-market-equations-market-model-processing-py)).

<a id="e16"></a>
## ProcFudge_ (l. 1158-1163)

CAPRI-MOD: `capri_mod/market/equations/market_model/processing.py`, `ProcFudge_`: ProcFudge_(RMS, XXX) (l. 1158-1163): CAPRI's smooth max(q, 0), q + z (max(0, u) + log1p(exp(-|u|))) + 1e-11, u = -q / z, z = 0.01 min(1000, max(1e-11, q0)) (q0 the processing at the calibration point: a number or a CasADi expression). CasADi.

```gams
ProcFudge_(RMS,XXX) $ (      (v_procQuant.lo(RMS,XXX) LE 0)
                         $ (v_procQuant.lo(RMS,XXX) ne v_procQuant.UP(RMS,XXX)) $ DATA(RMS,"Proc",XXX,"CUR")) ..
    v_procQuant(RMS,XXX)/(abs(DATA(RMS,"Proc",XXX,"CUR"))+0.1)
       =E=  (-ncpcm(-v_procQuantNeg(RMS,XXX),0,1.E-2*min(1000,max(1.E-11,data(RMS,"Proc",XXX,"CUR")))) + 1.E-11)
            /(abs(DATA(RMS,"Proc",XXX,"CUR"))+0.1);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/processing.py](#m-capri-mod-market-equations-market-model-processing-py)).

<a id="e17"></a>
## ProcO_ (l. 1168-1177)

CAPRI-MOD: `capri_mod/market/equations/market_model/processing.py`, `ProcO_`: ProcO_(RMS, XXX) (l. 1168-1177): an oil's or cake's output from the crush q, q x its yield y (procYield_).

```gams
ProcO_(RMS,XXX) $ (   SUM(SED $ ( SED_TO_CAK(SED,XXX) OR SED_TO_OIL(SED,XXX)),
                             DATA(RMS,"Proc",SED,"CUR")*DATA(RMS,"PrcY",XXX,"CUR"))
                           $   (v_prodQuant.lo(RMS,XXX) ne v_prodQuant.up(RMS,XXX))
                           $ (CAK(XXX) or OIL(XXX))
                           $   DATA(RMS,"Prod",XXX,"CUR")) ..
    v_prodQuant(RMS,XXX) / (DATA(RMS,"Prod",XXX,"CUR")+0.1)
       =E= SUM(SED $ ( SED_TO_CAK(SED,XXX) OR SED_TO_OIL(SED,XXX)),
                                                              v_procQuant(RMS,SED) * v_procYield(RMS,XXX))
                         / (DATA(RMS,"Prod",XXX,"CUR")+0.1);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/processing.py](#m-capri-mod-market-equations-market-model-processing-py)).

<a id="e18"></a>
## SupplyBiof_ (l. 1186-1205)

CAPRI-MOD: `capri_mod/market/equations/market_model/biofuels.py`, `SupplyBiof_`: SupplyBiof_(RMS, XXBIOF) (l. 1186-1205): the first-generation output, max(0, scale PR + exp(alfa + beta log(PR + 0.01)) SIGMOID(slope (PR - turn))). CasADi.

```gams
SupplyBiof_(RMS,XXBIOF) $     ( DATA(RMS,"BiofPriceRel",XXBIOF,"CUR")
                             $ (SUM(Stock_to_Fuel(XBioStock,XXBioF),
                                   DATA(RMS,"BIOF",XBioStock,"CUR")*DATA(RMS,"PRCB",XBioStock,"CUR")))
                             $ ((v_prodBiof.lo(RMS,XXBioF) ne v_prodBiof.up(RMS,XXBioF)) or p_trim)
                             $ (v_prodQuant.lo(RMS,XXBioF) ne v_prodQuant.up(RMS,XXBioF))
                             $ DATA(RMS,"PROD",XXBIOF,"CUR")
                             $ XXX1(XXBIOF)
                             $ p_endoBioMarket
                              ) ..
    v_prodBiof(RMS,XXBioF)/(DATA(RMS,"Prod",XXBioF,"CUR")+0.1)
     =E=
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/biofuels.py](#m-capri-mod-market-equations-market-model-biofuels-py)).

<a id="e19"></a>
## prodBiof_ (l. 1233-1246)

CAPRI-MOD: `capri_mod/market/equations/market_model/biofuels.py`, `ProdBiof_`: ProdBiof_(RMS, XXBIOF) (l. 1233-1246), solved for the numeraire feedstock: max(0, (X - rest) / prcb), rest the other feedstocks' output (sum_(f != num) q_f PRCB_f), prcb the numeraire's processing yield. CasADi.

```gams
prodBiof_(RMS,XXBioF) $ (
                  (SUM(Stock_to_fuel(YbioStock,XXBioF), DATA(RMS,"BioF",YbioStock,"CUR")) GT 1)
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/biofuels.py](#m-capri-mod-market-equations-market-model-biofuels-py)).

<a id="e20"></a>
## biofFeedCost_ (l. 1283-1307)

CAPRI-MOD: `capri_mod/market/equations/market_model/biofuels.py`, `BiofFeedCost_`: BiofFeedCost_(RMS, XXBIOF, XX) (l. 1283-1307): the feedstocks' cost per unit of input less their by-products' value, max(p0 r - by, 1e-6) (by = PRCBY x the by-product's price ratio). CasADi.

```gams
biofFeedCost_(RMS,XBioStock) $ (   DATA(RMS,"Biof",XBioStock,"CUR")
                                $ DATA(RMS,"PRCB",XBioStock,"CUR")
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/biofuels.py](#m-capri-mod-market-equations-market-model-biofuels-py)).

<a id="e21"></a>
## biofFeedCostAgg_ (l. 1313-1334)

CAPRI-MOD: `capri_mod/market/equations/market_model/biofuels.py`, `BiofFeedCostAgg_`: BiofFeedCostAgg_(RMS, XXBIOF) (l. 1313-1334; CAPRI's definition spells it biofFeedCostAgg_): the feedstocks' CES cost, (sum_f dp_f mu_f^(1 - rho))^(1 / (1 - rho)). CasADi.

```gams
biofFeedCostAgg_(RMS,XXBIOF) $ (
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/biofuels.py](#m-capri-mod-market-equations-market-model-biofuels-py)).

<a id="e22"></a>
## Biof_ (l. 1341-1382)

CAPRI-MOD: `capri_mod/market/equations/market_model/biofuels.py`, `Biof_`: Biof_(RMS, XX) (l. 1341-1382): the feedstocks' demand from the CES, dp X (mu_b / mu_f)^rho (kt; the numeraire's replaced by ProdBiof_).

```gams
Biof_(RMS,XX) $ (
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/biofuels.py](#m-capri-mod-market-equations-market-model-biofuels-py)).

<a id="e23"></a>
## biofPriceRel_ (l. 1384-1388)

CAPRI-MOD: `capri_mod/market/equations/market_model/biofuels.py`, `BiofPriceRel_`: BiofPriceRel_(RMS, XXBIOF) (l. 1384-1388; CAPRI's definition spells it biofPriceRel_): the biofuel's producer price relative to its feedstock cost, PPRI0 rb / mu_b.

```gams
biofPriceRel_(RMS,XXBIOF) $ (DATA(RMS,"PROD",XXBIOF,"CUR") $ DATA(RMS,"biofPriceRel",XXBIOF,"CUR") $ XXX1(XXBIOF)) ..
  v_biofPriceRel(RMS,XXBIOF)/(DATA(RMS,"biofPriceRel",XXBIOF,"CUR")+1)
      =E= [v_prodPrice(RMS,XXBiof) / v_biofFeedCost(RMS,XXBIOF)]
          /(DATA(RMS,"biofPriceRel",XXBIOF,"CUR")+1);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/biofuels.py](#m-capri-mod-market-equations-market-model-biofuels-py)).

<a id="e24"></a>
## biofDemShare_ (l. 1393-1415)

CAPRI-MOD: `capri_mod/market/equations/market_model/biofuels.py`, `biofDemshare_`: biofDemshare_(RMS, XXBIOF) (l. 1393-1415): the biofuel's share in the fuel use, QUTS + MAX SIGMOID(Slope (cp / fossil CPRI - Turn)) (QUTS with the mandate applied). CasADi.

```gams
biofDemShare_(RMS,XXBIOF) $ (
                                    SUM(fuelMatch(XXBioF,Fuel_Rows), Data(RMS,"CPRI",fuel_rows,"CUR"))
                                  $ p_bioDemPar(RMS,XXBioF,"Slope")
                                  $ sum(sameas(xxx,xxBiof),1)
                                  $ (v_biofProcQuant.range(RMS,XXBIOF) ne 0)
                                  $ ((v_consShareBioF.range(RMS,XXBIOF) NE 0) or p_trim)
                                  $ xxx1(XXBIOF)
                                  $ DATA(RMS,"BIOF",XXBIOF,"CUR")
                                  $ p_endoBioMarket)..
    v_consShareBioF(RMS,XXBioF)  =E=
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/biofuels.py](#m-capri-mod-market-equations-market-model-biofuels-py)).

<a id="e25"></a>
## biofDem_ (l. 1421-1438)

CAPRI-MOD: `capri_mod/market/equations/market_model/biofuels.py`, `biofDem_`: biofDem_(RMS, XXBIOF) (l. 1421-1438): the biofuel use, share x HCON x oilEqu_fossil / oilEqu_b (kt; the total fuel use HCON fixed).

```gams
biofDem_(RMS,XXBioF) $ (DATA(RMS,"BIOF",XXBIOF,"CUR")
                       $ XXX1(xxBiof)
                       $ (v_biofProcQuant.range(RMS,XXBIOF) ne 0)
                       $ p_endoBioMarket )..
   v_biofProcQuant(RMS,XXBIOF)/(DATA(RMS,"BIOF",XXBIOF,"CUR")+0.1)
      =E=
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/biofuels.py](#m-capri-mod-market-equations-market-model-biofuels-py)).

<a id="e26"></a>
## MaprFeed_ (l. 1442-1452)

CAPRI-MOD: `capri_mod/market/equations/market_model/processing.py`, `MaprFeed_`: MaprFeed_(RMSSUP, RESIMPX) (l. 1442-1452): a residual feed's output (FENI, FPRI), its output at the calibration point x x, the parents' weighted use ratio (sum_c w_c u_c / u0_c: food and processing, or biofuel processing).

```gams
MaprFeed_(RMSSUP,RESIMPX) $ ( SUM(SAMEAS(XX,RESIMPX),1)
                              $ (v_prodQuant.lo(RMSSUP,RESIMPX) ne v_prodQuant.up(RMSSUP,RESIMPX))
                              $ DATA(RMSSUP,"Prod",RESIMPX,"CUR")) ..
   v_prodQuant(RMSSUP,RESIMPX) / (DATA(RMSSUP,"Prod",RESIMPX,"CUR")+0.1)
        =E= (SUM(RESIMP_T_O(RESIMPX,XX),
                    v_consQuant(RMSSUP,XX) $ DATA(RMSSUP,"HCon",XX,"CUR")
                  + v_procQuant(RMSSUP,XX) $ DATA(RMSSUP,"Proc",XX,"CUR")
                  + v_biofProcQuant(RMSSUP,XX) $ (DATA(RMSSUP,"Biof",XX,"CUR") $ SAMEAS(XX,"SUGA")))
                          * p_feedByProdShare(RMSSUP,RESIMPX)
                                         ) / (DATA(RMSSUP,"Prod",RESIMPX,"CUR")+0.1);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/processing.py](#m-capri-mod-market-equations-market-model-processing-py)).

<a id="e27"></a>
## procYield_ (l. 1480-1521)

CAPRI-MOD: `capri_mod/market/equations/market_model/processing.py`, `procYield_`: procYield_(RMS, XXX) (l. 1480-1521) in simulation, the oil's and cake's yields of one behavioural region at the oil's and cake's price ratios ro, rc: CAPRI's CET yields with the mass correction solved (the module's docstring); e the region's ppo, ppc (prices), yo0, yc0 (yields at the calibration point) and rho. CasADi. Returns (y_o, y_c).

```gams
procYield_(RMS,XXX) $ (
                        SUM(SED $ ( SED_TO_CAK(SED,XXX) OR SED_TO_OIL(SED,XXX)),
                                         DATA(RMS,"Proc",SED,"CUR")*DATA(RMS,"Prod",XXX,"CUR"))
                        $ ((v_procYield.LO(RMS,XXX) ne v_procYield.UP(RMS,XXX)) or p_trim)
                        $ DATA(RMS,"Prod",XXX,"CUR")
                        $ (CAK(XXX) or OIL(XXX))) ..
    v_procYield(RMS,XXX)
         =E=
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/processing.py](#m-capri-mod-market-equations-market-model-processing-py)).

<a id="e28"></a>
## ProdNQ_ (l. 1529-1572)

CAPRI-MOD: `capri_mod/market/equations/market_model/supply.py`, `ProdNQ_`: ProdNQ_(RMS, XX1) (l. 1529-1572) in the ratio form, the change of the rows' supply from their calibration point, H (r - 1) + hm (m - 1) + HF (FEDE - 1) + lsh: H (n_x x n_cols) the terms in the market products' price ratios r, hm (n_x) those in the raw milk price ratio m, HF (n_x x n_s) those in the feed energy price ratios of the region's CAPRI regions (none: n_s = 0), lsh the change from the land rents (an input). CasADi; H, hm, HF numbers. The rows' supply is max(0, q0 + the change) (the caller's floor).

```gams
 ProdNQ_(RMS,XX1) $ (  (    (NOT xx_no_prodNQ_equation(XX1,RMS))
                          $ (not sameas(XX1,"FEDE")))
                          $  (XXX1(XX1) or XXX1("Fede") or xx1Land(XX1)
$ifi %crpInputInMrk%==on                or xx1CrpInput(xx1)
                             )
                      $ (v_prodQuant.lo(RMS,XX1) ne v_prodQuant.up(RMS,XX1))
                      $ DATA(RMS,"Prod",XX1,"CUR"))  ..
      (v_prodQuantNeg(RMS,XX1) $ ( v_prodQuant.LO(RMS,XX1) LE 0)
 +     v_prodQuant(RMS,XX1)    $ ( V_prodQuant.LO(RMS,XX1) GT 0)) / (DATA(RMS,"Prod",XX1,"CUR")+0.1)
       =E= (p_cnstNQSupp(RMS,XX1)
            + SUM( YY1 $ (DATA(RMS,"PPri",YY1,"CUR") $ (NOT SAMEAS(YY1,"INPE")) $ DATA(RMS,"PROD",YY1,"CUR")),
                           p_hessNQSupp(RMS,XX1,YY1,"CUR")
                         * (v_prodPrice(RMS,YY1)
                             - DATA(RMS,"PPri",YY1,"CUR") * p_oilCostShare(RMS,YY1) * DATA(RMS,"UVAG","CRDO","PercentageChange")/100
                             + (DATA(RMS,"PSEd",YY1,"CUR")
                             +  DATA(RMS,"PSEI",YY1,"CUR")
                             + DATA(RMS,"AREP",YY1,"CUR")*(1-DATA(RMS,"DECP",YY1,"CUR"))) $ SAMEAS(YY1,"MILK")
$iftheni.spam15 not %supremaMrk%==on
                             - DATA(RMS,"PSEd",YY1,"CUR") $  xx1Land(YY1)
$endif.spam15
                           )/v_prodPrice(RMS,"Inpe")
                  )
            + SUM( feed_trd $ p_hessNQSupp(RMS,XX1,feed_trd,"Cur"),
                           p_hessNQSupp(RMS,XX1,feed_trd,"CUR")
                         * v_feedBlkPrice(RMS,feed_trd)/v_prodPrice(RMS,"Inpe"))
                         )
                         /(DATA(RMS,"Prod",XX1,"CUR")+0.1);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/supply.py](#m-capri-mod-market-equations-market-model-supply-py)).

<a id="e29"></a>
## yaniMarket_ (l. 1579-1602)

CAPRI-MOD: `capri_mod/market/equations/market_model/supply.py`, `yaniMarket_`: yaniMarket_(RM, xxOmYani) (l. 1579-1602), the residual of a market region's young-animal markets, net + H_YP dP + H_YY dr (+ extra) - ref: net the young animals' net supply at the supply models' latest solution, H_YP (n_y x n_cols) and H_YY (n_y x n_y) the Hessian's young-animal rows in the products' price change dP and in the young-animal prices' change dr, extra the change from the member states' milk prices (none: left out), ref the reference net supply. CasADi; H_YP, H_YY numbers.

```gams
yaniMarket_(RM,xxOmYani) $ ( sum(RM_TO_RMS(RM,RMSSUP),v_prodPrice.range(RMSSUP,xxOmYAni)) $ XXX(xxOmYani) ) ..
      sum(RM_TO_RMS(RM,RMSSUP),
           p_cnstNQSupp(RMSSUP,xxOmYani)
             + sum(YY1 $ (DATA(RMSSUP,"PPri",YY1,"CUR") $ (NOT SAMEAS(YY1,"INPE")) $ DATA(RMSSUP,"PROD",YY1,"CUR")),
                          p_hessNQSupp(RMSSUP,xxOmYani,YY1,"CUR")
                            * v_prodPrice(RMSSUP,YY1)/v_prodPrice(RMSSUP,"Inpe"))
           + SUM( feed_trd $ p_hessNQSupp(RMSSUP,xxOmYani,feed_trd,"Cur"),
                          p_hessNQSupp(RMSSUP,xxOmYani,feed_trd,"CUR")
                            * v_feedBlkPrice(RMSSUP,feed_trd)/v_prodPrice(RMSSUP,"Inpe"))
       )
            / (sum(RM_TO_RMS(RM,RMSSUP),
                DATA(RMSSUP,"GROF",xxOmYani,"CUR")
                 +SUM(O_TO_YANI(xxOmYani,IYANI), DATA(RMSSUP,"GROF",IYANI,"CUR")))*0.5 + 1)
         =E=  sum(RM_TO_RMS(RM,RMSSUP),
               DATA(RMSSUP,"GROF",xxOmYani,"CUR")
                -SUM(O_TO_YANI(xxOmYani,IYANI), DATA(RMSSUP,"GROF",IYANI,"CUR")))
            / (sum(RM_TO_RMS(RM,RMSSUP),
                DATA(RMSSUP,"GROF",xxOmYani,"CUR")
                 +SUM(O_TO_YANI(xxOmYani,IYANI), DATA(RMSSUP,"GROF",IYANI,"CUR")))*0.5 + 1);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/supply.py](#m-capri-mod-market-equations-market-model-supply-py)).

<a id="e30"></a>
## LndSupplyEqualsDemand_ (l. 1698-1701)

CAPRI-MOD: `capri_mod/market/equations/market_model/land.py`, `LndSupplyEqualsDemand_`: LndSupplyEqualsDemand_(RMS, luAgrMrk) (l. 1698-1701): the free types' land demand less their supply, base + H dr - S[free]: base ProdNQ_'s land rows at the prices (L0 + the price terms, an input), H their terms in the rents' change dr (numbers), S LandSupplyMNL_'s land. CasADi.

```gams
LndSupplyEqualsDemand_(RMS,luAgrMrk) $ ( DATA(RMS,luAgrMrk, "LEVL", "CUR")
                                       $ sum(sameas(luAgrMrk,xx1Land),v_prodQuant.range(RMS,xx1Land)))..
   v_land(RMS,luAgrMrk)  =E= sum(sameas(luAgrMrk,xx1Land),v_prodQuant(RMS,xx1Land) );
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/land.py](#m-capri-mod-market-equations-market-model-land-py)).

<a id="e31"></a>
## rentFromProdpriceLand_ (l. 1707-1722)

CAPRI-MOD: `capri_mod/market/equations/market_model/land.py`, `rentFromProdpriceLand_`: rentFromProdpriceLand_(RMS, luAgrMrk) (l. 1707-1722) with rentForForeOlndArtif_ (l. 1725-1731): the MNL's rents, rent0 with the free types' change dr added (the rent's change the land's producer price change; FORE, ARTIF, OLND at rent0), less glucCost, each land type's GLUC cost per ha under a price on the region's GLUC (the terms of capri_mod/market/equations/market_model/lulucf.py rentFromProdpriceLand_glucCost and rentForForeOlndArtif_; numbers or a CasADi vector; None: none). CasADi (an SX vector); rent0 numbers, free the free types' indexes.

```gams
 rentFromProdpriceLand_(RMS,luAgrMrk) $ (  DATA(RMS,luAgrMrk, "LEVL", "CUR")
                                            $ (v_rentPerHa.range(RMS,luAgrMrk))
                                            )..
    v_rentPerHa(RMS,luAgrMrk)  =E= sum(sameas(luAgrMrk,xx1Land),v_prodprice(RMS,xx1Land) + DATA(RMS,"PSEd",xx1Land,"CUR") )
$iftheni.spam123 %supremaMrk%==on
                                - (                                       v_glucCostPerHa(RMS,"crop")    $ sameas(luAgrMrk,"tcrp")
                                  +                                       v_glucCostPerHa(RMS,"crop")    $ sameas(luAgrMrk,"frun")
                                  +( p_shFstInSecMrk(RMS,"gras","fodfal")*v_glucCostPerHa(RMS,"grslnd")
                                    +p_shFstInSecMrk(RMS,"tgrs","fodfal")*v_glucCostPerHa(RMS,"crop")  ) $ sameas(luAgrMrk,"fodfal")
                                  ) $ p_carbonTax(RMS,"GLUC","perton") ;
$endif.spam123
                           ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/land.py](#m-capri-mod-market-equations-market-model-land-py)).

<a id="e32"></a>
## rentFromProdpriceLand_ (l. 1707-1722)

CAPRI-MOD: `capri_mod/market/equations/market_model/lulucf.py`, `rentFromProdpriceLand_glucCost`: The GLUC cost term of rentFromProdpriceLand_ (with %supremaMrk% on and a GLUC price): what the rent of an agricultural land type loses, EUR per ha: cropland's cost for TCRP and FRUN; for FODFAL its GRAS share's grassland cost and its TGRS share's cropland cost. v_glucCostPerHa {class: EUR per ha}; p_shFstInSecMrk {(first, second): share}. The rent is v_prodprice + PSEd less this term.

```gams
 rentFromProdpriceLand_(RMS,luAgrMrk) $ (  DATA(RMS,luAgrMrk, "LEVL", "CUR")
                                            $ (v_rentPerHa.range(RMS,luAgrMrk))
                                            )..

*        Any PSEd.xx1LAND (subsidy to some land) should be added to revenues of land owners:
    v_rentPerHa(RMS,luAgrMrk)  =E= sum(sameas(luAgrMrk,xx1Land),v_prodprice(RMS,xx1Land) + DATA(RMS,"PSEd",xx1Land,"CUR") )
$iftheni.spam123 %supremaMrk%==on
*        Any carbon price implies a land tax on final land use depending on carbon effects:
                                - (                                       v_glucCostPerHa(RMS,"crop")    $ sameas(luAgrMrk,"tcrp")
                                  +                                       v_glucCostPerHa(RMS,"crop")    $ sameas(luAgrMrk,"frun")
                                  +( p_shFstInSecMrk(RMS,"gras","fodfal")*v_glucCostPerHa(RMS,"grslnd")
                                    +p_shFstInSecMrk(RMS,"tgrs","fodfal")*v_glucCostPerHa(RMS,"crop")  ) $ sameas(luAgrMrk,"fodfal")
                                  ) $ p_carbonTax(RMS,"GLUC","perton") ;

$endif.spam123
                           ;
```

Departures from CAPRI: none.

<a id="e33"></a>
## rentForForeOlndArtif_ (l. 1725-1731)

CAPRI-MOD: `capri_mod/market/equations/market_model/lulucf.py`, `rentForForeOlndArtif_`: v_rentPerHa(RMS, FORE | OLND | ARTIF): the land type's rent, its D_AREA less the GLUC cost of the classes it belongs to, at their shares (p_shFstInSecMrk(class, type)); free only under a GLUC price (set_start_val.gms l. 607), fixed at D_AREA otherwise. EUR per ha.

```gams
 rentForForeOlndArtif_(RMS,ForeOlndArtif) $ (  DATA(RMS,ForeOlndArtif, "LEVL", "CUR")
*                                            $ p_carbonTax(RMS,"GLUC","perton")
                                            $ (v_rentPerHa.range(RMS,ForeOlndArtif))
                                            )..
    v_rentPerHa(RMS,ForeOlndArtif) =E= DATA(RMS,ForeOlndArtif,"D_AREA","CUR")
                                    -  sum(luClass, p_shFstInSecMrk(RMS,luClass,ForeOlndArtif) * v_glucCostPerHa(RMS,luClass))
                                    ;
```

Departures from CAPRI: none.

<a id="e34"></a>
## LandSupplyMNL_ (l. 1737-1746)

CAPRI-MOD: `capri_mod/market/equations/market_model/land.py`, `LandSupplyMNL_`: LandSupplyMNL_(RMS, luEla) (l. 1737-1746): the land of each MNL type, avail softmax(aLU + bLu rent), the exponents shifted by their largest; avail ARTO - INLW (1000 ha), alu, B CAPRI's v_aLU and p_bLu (numbers), rent rentFromProdpriceLand_'s. CasADi. CAPRI's step takes NumeraireLand_ and LandSupplyRatio_ (the module's docstring).

```gams
LandSupplyMNL_(RMS,luEla) $ (  DATA(RMS, "ARTO", "LEVL", "CUR")
                            $  (v_land.range(RMS,luela) or v_aLU.range(RMS,luEla))
                            $  p_useSymmetricMNL(RMS)
                                )..
   v_land(RMS,luela)  =E= (DATA(RMS, "ARTO", "LEVL", "CUR") - DATA(RMS, "INLW", "LEVL", "CUR"))
                          *  exp(v_aLU(RMS,luEla)  + sum(luELa1,p_bLu(RMS,luEla,luEla1,"CUR") *v_rentPerHa(RMS,luEla1)) )
                          /sum(luEla2,
                             exp(v_aLU(RMS,luEla2) + sum(luELa1,p_bLu(RMS,luEla2,luEla1,"CUR")*v_rentPerHa(RMS,luEla1)) )
                              ) ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/land.py](#m-capri-mod-market-equations-market-model-land-py)).

<a id="e35"></a>
## NumeraireLand_ (l. 1758-1776)

CAPRI-MOD: `capri_mod/market/equations/market_model/land.py`, `LandSupplyMNL_`: LandSupplyMNL_(RMS, luEla) (l. 1737-1746): the land of each MNL type, avail softmax(aLU + bLu rent), the exponents shifted by their largest; avail ARTO - INLW (1000 ha), alu, B CAPRI's v_aLU and p_bLu (numbers), rent rentFromProdpriceLand_'s. CasADi. CAPRI's step takes NumeraireLand_ and LandSupplyRatio_ (the module's docstring).

```gams
NumeraireLand_(RMS,luEla) $ (  DATA(RMS, "ARTO", "LEVL", "CUR")
                            $  rms_luNum(rms,luEla)
                            $  (v_land.range(RMS,luEla) or v_aLU.range(RMS,luEla))
                            $  (not p_useSymmetricMNL(RMS))
                            )..
   v_land(RMS,luELa)
 =E= (DATA(RMS, "ARTO", "LEVL", "CUR") - DATA(RMS, "INLW", "LEVL", "CUR") - sum(luELa1,DATA(RMS,luEla1, "LEVL_1", "CUR")))
   / (1+sum(rms_notluNum(rms,luEla2),
            exp( v_aLU(RMS,luELa2)-v_aLU(RMS,luEla)
               + sum(luELa1,(p_bLu(RMS,luELa2,luEla1,"CUR")-p_bLu(RMS,luEla,luEla1,"CUR"))*v_rentPerHa(RMS,luEla1)))))
  +  sum(rms_luNum(rms,luEla),DATA(RMS,luEla, "LEVL_1", "CUR"))
               ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/land.py](#m-capri-mod-market-equations-market-model-land-py)).

<a id="e36"></a>
## LandSupplyRatio_ (l. 1779-1790)

CAPRI-MOD: `capri_mod/market/equations/market_model/land.py`, `LandSupplyMNL_`: LandSupplyMNL_(RMS, luEla) (l. 1737-1746): the land of each MNL type, avail softmax(aLU + bLu rent), the exponents shifted by their largest; avail ARTO - INLW (1000 ha), alu, B CAPRI's v_aLU and p_bLu (numbers), rent rentFromProdpriceLand_'s. CasADi. CAPRI's step takes NumeraireLand_ and LandSupplyRatio_ (the module's docstring).

```gams
LandSupplyRatio_(RMS,luEla2) $ (  DATA(RMS, "ARTO", "LEVL", "CUR")
                            $  (v_land.range(RMS,luEla2) or v_aLU.range(RMS,luEla2))
                            $  rms_notluNum(rms,luEla2)
                            $  (sum(rms_luNum(rms,luEla),v_land.lo(RMS,luEla)) gt 0)
                            $  (not p_useSymmetricMNL(RMS))
                            )..
     log( (v_land(RMS,luEla2)- DATA(RMS,luEla2, "LEVL_1", "CUR"))
        / sum(rms_luNum(rms,luEla),v_land(RMS,luEla)-DATA(RMS,luEla, "LEVL_1", "CUR")) )
=E=   v_aLU(RMS,luEla2)-sum(rms_luNum(rms,luEla),v_aLU(RMS,luELa))
    + sum(luELa1,(p_bLu(RMS,luEla2,luEla1,"CUR")-sum(rms_luNum(rms,luEla),p_bLu(RMS,luEla,luEla1,"CUR")))*v_rentPerHa(RMS,luEla1))
     ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/land.py](#m-capri-mod-market-equations-market-model-land-py)).

<a id="e37"></a>
## LinkLuWithShares_ (l. 1923-1930)

CAPRI-MOD: `capri_mod/market/equations/market_model/land.py`, `LinkLuWithShares_`: LinkLuWithShares_(RMS, luMrkMod) (l. 1923-1930): the land of target, sum_k share_k land_k over its sources (sh {target: {source: share}}, lv {land type: 1000 ha}). Floats.

```gams
  LinkLuWithShares_(RMS,luMrkMod)                   $( (not RMSSUP(RMS))
                                           $ (sum(xx1Land,v_prodQuant.range(RMS,xx1Land)) or p_trimlnd)
                                           $ sum(luMrkMod1, p_shFstInSecMrk(RMS,luMrkMod,luMrkMod1))
                                        )..
(v_land(RMS,luMrkMod)+ 1.E-6)
    /(data(RMS,luMrkMod,"levl","CUR")+ 1.E-6)
 =E= (sum(luMrkMod1, p_shFstInSecMrk(RMS,luMrkMod,luMrkMod1)* v_land(RMS,luMrkMod1))+ 1.E-6)/
     (data(RMS,luMrkMod,"levl","CUR")+ 1.E-6);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/land.py](#m-capri-mod-market-equations-market-model-land-py)).

<a id="e38"></a>
## luClassFinal_ (l. 1938-1945)

CAPRI-MOD: `capri_mod/market/equations/market_model/land.py`, `luClassFinal_Initial`: luClassFinal_(rms, LUclass1) (l. 1938-1945) and luClassInitial_(rms, LUclass) (l. 1950-1955), stacked: A (fac x) - b, A the final classes' incidence over the initial ones', fac the annual factors, b the final land per class over the initial land. NumPy.

```gams
  luClassFinal_(rms,LUclass1)$ ( (not RMSSUP(RMS))
                               $ (sum(xx1Land,v_prodQuant.range(RMS,xx1Land)) or p_trimlnd)
                            ) ..
( v_land(RMS,LUClass1) + 1.E-6)
    /(data(RMS,luclass1,"levl","CUR")+ 1.E-6)
  =E= (sum(luc_to_luClass(lucPos,LUclass1),v_lucpos(RMS,LUCpos)*p_lucAnnualFac(lucPos)) + 1.E-6)
    /(data(RMS,luclass1,"levl","CUR")+ 1.E-6)   ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/land.py](#m-capri-mod-market-equations-market-model-land-py)).

<a id="e39"></a>
## luClassInitial_ (l. 1950-1955)

CAPRI-MOD: `capri_mod/market/equations/market_model/land.py`, `luClassFinal_Initial`: luClassFinal_(rms, LUclass1) (l. 1938-1945) and luClassInitial_(rms, LUclass) (l. 1950-1955), stacked: A (fac x) - b, A the final classes' incidence over the initial ones', fac the annual factors, b the final land per class over the initial land. NumPy.

```gams
  luClassInitial_(rms,LUclass) $ ((not RMSSUP(RMS))
                                   $ (sum(xx1Land,v_prodQuant.range(RMS,xx1Land)) or p_trimlnd)
                                   )..
(  sum(luc_from_luClass(lucPos,LUclass), v_lucpos(RMS,LUCpos)*p_lucAnnualFac(lucPos)) + 1.E-6)
 / (p_lucPriorMrk("initialLandUse",RMS,LUclass,"T") + 1.E-6) =E= 1;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/land.py](#m-capri-mod-market-equations-market-model-land-py)).

<a id="e40"></a>
## FocLUC_ (l. 1960-1968)

CAPRI-MOD: `capri_mod/market/equations/market_model/land.py`, `FocLUC_`: FocLUC_(rms, LUCpos) (l. 1960-1968) with derivativeOfGammaLUC_ (l. 1980-1985), solved for the transitions: x = (alpha - 1) / (beta - A' z), z the duals (mu of the final classes, lambda of the initial ones), A the classes' incidence of the transitions (To over From). NumPy. Returns (x, beta - A' z).

```gams
   FocLUC_(rms,LUCpos) $ ((not RMSSUP(RMS))
                                   $ (sum(xx1Land,v_prodQuant.range(RMS,xx1Land)) or p_trimlnd)
                         )..
v_derivativeOfLogDensityMrkt(rms,LUCpos)
  + v_derivativeOfLogDensSlakMrkt(rms,LUCpos)
  + SUM(LUC_TO_LUclass(LUCpos,LUclass1),v_dualOfLUCtoCurClassMrkt(rms,LUclass1))
  + SUM(LUC_FROM_LUclass(LUCpos,LUclass),v_dualOfLUCfromIniClassMrkt(rms,LUclass))
=E= 0;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/land.py](#m-capri-mod-market-equations-market-model-land-py)).

<a id="e41"></a>
## derivativeOfGammaLUC_ (l. 1980-1985)

CAPRI-MOD: `capri_mod/market/equations/market_model/land.py`, `FocLUC_`: FocLUC_(rms, LUCpos) (l. 1960-1968) with derivativeOfGammaLUC_ (l. 1980-1985), solved for the transitions: x = (alpha - 1) / (beta - A' z), z the duals (mu of the final classes, lambda of the initial ones), A the classes' incidence of the transitions (To over From). NumPy. Returns (x, beta - A' z).

```gams
derivativeOfGammaLUC_(rms,LUCpos)$( (not RMSSUP(RMS))
                                   $ (sum(xx1Land,v_prodQuant.range(RMS,xx1Land)) or p_trimlnd)
                                    $ [p_lucpriorMrk("distributionFamily",rms,LUCpos,"T") eq gammaDensity]
                                   )..
v_derivativeOfLogDensityMrkt(rms,LUCpos)
=E= -p_lucpriorMrk("beta",rms,LUCpos,"T") + (p_lucpriorMrk("alpha",rms,LUCpos,"T")-1) * 1/v_lucpos(rms,LUCpos);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/land.py](#m-capri-mod-market-equations-market-model-land-py)).

<a id="e42"></a>
## landshareMrk_ (l. 2006-2016)

CAPRI-MOD: `capri_mod/market/equations/market_model/lulucf.py`, `landshareMrk_`: v_landshareMrk(rms, FRUN | ARAC | GRAS | SHRU): the permanent and the arable crops' shares of cropland, GRAS's of grassland and the shrubland's, the rest of grassland. has_FRUN, has_GRAS: CAPRI's DATA(rms, FRUN | GRAS, "LEVL", "Y") nonzero.

```gams
landshareMrk_(rms,cols) $ ( (not RMSSUP(RMS))
                            $ (sameas(cols,"FRUN")or sameas(cols,"ARAC")or sameas(cols,"GRAS")or sameas(cols,"SHRU"))
                            $ sum(luclass1,v_glucCostPerHa.range(RMS,luClass1))
                          )..

v_landshareMrk(rms,cols)
=E=   (v_land(rms,"FRUN")/v_land(rms,"CROP"))      $(DATA(rms,"FRUN","LEVL","Y")  $ sameas(cols,"FRUN") )
    + (v_land(rms,"ARAC")/v_land(rms,"CROP"))                                     $ sameas(cols,"ARAC")
    + (v_land(rms,"GRAS")/v_land(rms,"grslnd"))    $(DATA(rms,"GRAS","LEVL","Y")  $ sameas(cols,"GRAS") )
    + (1-(v_land(rms,"GRAS")/v_land(rms,"grslnd")) $ DATA(rms,"GRAS","LEVL","Y")) $ sameas(cols,"SHRU");
```

Departures from CAPRI: none. (Until 30 November 2026 SHRU was 0 for a region without DATA(rms, GRAS, LEVL, Y), where CAPRI's $ applies to the GRAS ratio only and SHRU is 1; every market region has grassland at its base, so no result moved.)

<a id="e43"></a>
## bioMassPerHaMrk_ (l. 2023-2044)

CAPRI-MOD: `capri_mod/market/equations/market_model/lulucf.py`, `bioMassPerHaMrk_`: v_BioHisBurMrk(rms, "CO2BIO", CROP | GRSLND): the biomass CO2 per ha of cropland and grassland, JRC's stocks of their classes weighted with the land use shares and the climate zones' shares of total cropland, of grassland and of shrubland, x 44/12. p_biomassJrc {(luJRC, climzone): t C per ha}; p_sharClimLuJRC {(climzone, luJRC): share}; classes those with CAPRI's p_BioHisBur(rms, "CO2BIO", class). Returns {class: t CO2 per ha}.

```gams
    bioMassPerHaMrk_(rms,luclass) $ ( (not RMSSUP(RMS))
                                    $ (luClassAgr(luclass)
                                    $ p_BioHisBur(rms,"CO2BIO",luclass))
                                    $ v_glucCostPerHa.range(RMS,luClass)
                                 )..

    v_BioHisBurMrk(rms,"CO2BIO",luclass) =E=( sum(climzone,

                                     (   p_biomassJrc(rms,"cropland_per",climzone)  * v_landshareMrk(rms,"FRUN")
                                      +  p_biomassJrc(rms,"cropland",climzone)      * v_landshareMrk(rms,"ARAC"))
*                                     ... multiplied with climate share for total cropland (disaggregation not available)
                                      *  p_sharClimLuJRC(rms,climzone,"cropland_tot")) * 44/12 ) $sameas(luclass,"crop")

                                  +
                                        (sum(climzone,

                                         p_biomassJrc(rms,"grassland",climzone)     * v_landshareMrk(rms,"GRAS")
                                      *  p_sharClimLuJRC(rms,climzone,"Grassland")
                                      +  p_biomassJrc(rms,"shrubland",climzone)     * v_landshareMrk(rms,"SHRU")
                                      *  p_sharClimLuJRC(rms,climzone,"Shrubland")) * 44/12) $sameas(luclass,"grslnd")

                                       ;
```

Departures from CAPRI: none.

<a id="e44"></a>
## GWPCO2BIOMrkLu_ (l. 2049-2070)

CAPRI-MOD: `capri_mod/market/equations/market_model/lulucf.py`, `GWPCO2BIOMrkLu_`: v_CO2EquEmisMrkLu(RMS, "CO2BIO", luClass1): the biomass CO2 of the transitions into each final class, the initial class's stock released less the final class's taken up; forest management's on forest remaining forest (FORFOR). LUC_fromLU_toLU1 [(lucpos, from class, to class)] of the region's CO2BIO transitions (reg_lu_emi). Returns {final class: kt CO2}.

```gams
    GWPCO2BIOMrkLu_(RMS,luClass1) $ ( reg_lu_emi(RMS,luClass1,"CO2BIO")
                                    $ v_glucCostPerHa.range(RMS,luClass1)
                       )  ..

*
        v_CO2EquEmisMrkLu(RMS,"CO2BIO",luClass1) =E=

              SUM( luc_fromLU_toLU1(lucpos,luClass,luClass1) $reg_lu_emi(RMS,lucpos,"CO2BIO")  ,

                   v_lucpos(RMS,lucpos)* (

*     CO2 release (positive value) in old land use class (BEFORE transition)
                      (  v_BioHisBurMrk(RMS,"CO2BIO",luclass)

*     CO2 sequestration (negative value there for -) in new land use class (AFTER transition)
                       - v_BioHisBurMrk(RMS,"CO2BIO",luclass1)
                          ) $ (not sameas(lucpos,"forfor"))

*     CO2 sequestration during forest management (remaining class, no LUC)
                   +  v_BioHisBurMrk(RMS,"CO2BIO","forfor")                                      $ (    sameas(lucpos,"forfor"))

                  ) );
```

Departures from CAPRI: none.

<a id="e45"></a>
## GWPCO2BIOMrk_ (l. 2075-2078)

CAPRI-MOD: `capri_mod/market/equations/market_model/lulucf.py`, `GWPCO2BIOMrk_`: v_CO2EquEmisMrk(RMS, "CO2BIO"): the sum over the final classes, kt CO2 (the totals of the other gases, l. 2208-2341, are the same sums: GWPCO2SOIMrk_, GWPN2OSOIMrk_, GWPCO2BURMrk_, GWPCH4BURMrk_, GWPN2OBURMrk_, GWPCO2HISMrk_, GWPCH4HISMrk_).

```gams
GWPCO2BIOMrk_(RMS) $ ( reg_lu_emi(RMS,"ARTO","CO2BIO")
                  $ p_equ_lucpos
                  )  ..
         v_CO2EquEmisMrk(RMS,"CO2BIO") =E= SUM(reg_lu_emi(RMS,luClass1,"CO2BIO"), v_CO2EquEmisMrkLu(RMS,"CO2BIO",luClass1));
```

Departures from CAPRI: none.

<a id="e46"></a>
## socGrslndMrk_ (l. 2089-2099)

CAPRI-MOD: `capri_mod/market/equations/market_model/lulucf.py`, `socGrslndMrk_`: v_soilCarbonMrk(RMS, climzone, "GRSLND"): grassland's soil organic carbon per ha, GRAS's and shrubland's weighted with their shares, where CAPRI's coefficient of GRSLND has one. Returns {(climzone, "GRSLND"): t C per ha}.

```gams
socGrslndMrk_(RMS,climzone) $ ( (not RMSSUP(RMS))
                              $ (p_soilCarbon(rms,climzone,"grslnd","soc","y"))
                              $ (DATA(rms,"grslnd","LEVL","Y"))
                              $ sum(luclass1,v_glucCostPerHa.range(RMS,luClass1))
                           ) ..

   v_soilCarbonMrk(RMS,climzone,"grslnd") =E=

                      p_soilCarbon(rms,climzone,"GRAS","soc","y")   * v_landshareMrk(RMS,"GRAS")
                    + p_soilCarbon(rms,climzone,"SHRU","soc","y")   * v_landshareMrk(RMS,"SHRU")
                      ;
```

Departures from CAPRI: none in the right-hand side; the condition's DATA(rms, grslnd, LEVL, Y) is not tested (every market region has grassland at its base).

<a id="e47"></a>
## SOCFactorMrk_ (l. 2103-2129)

CAPRI-MOD: `capri_mod/market/equations/market_model/lulucf.py`, `SOCFactorMrk_`: v_SOCfactorMrk(RMS, CROP | GRSLND | FORE, climzone): the stock change factors, JRC's factors of cropland's and grassland's classes weighted with the land use shares x 44/12, forest's CAPRI's, for the (class, climate zone) pairs whose variable has a range (free; set_start_val.gms l. 323-327: the agricultural classes with a climate share). p_SOCfactorJRC {(climzone, luJRC): factor}; p_SOCfactor_fore {climzone: factor}. Returns {(class, climzone): factor}.

```gams
SOCFactorMrk_(RMS,luclass,climzone) $ ( (not RMSSUP(RMS))
                                   $ ( luClassAgr(luclass)
                                   $ DATA(rms,luClass,"LEVL","Y"))
                                   $ (DATA(rms,"FRUN","LEVL","Y") or  DATA(rms,"ARAC","LEVL","Y") or DATA(rms,"GRAS","LEVL","Y")or p_SOCfactorJRC(RMS,climzone,"shrubland") or p_SOCfactor(RMS,climzone,"fore","Y"))
                                   $ v_SOCfactorMrk.range(RMS,luClass,climzone)
                                   $ sum(luclass1,v_glucCostPerHa.range(RMS,luClass1))
                                   ) ..


   v_SOCfactorMrk(RMS,luClass,climzone) =E=
                   (
                     (  p_SOCfactorJRC(RMS,climzone,"cropland")     * v_landshareMrk(rms,"ARAC")
                      + p_SOCfactorJRC(RMS,climzone,"cropland_per") * v_landshareMrk(RMS,"FRUN")
                      ) * 44/12
                   )  $sameas(luClass,"CROP")
                +
                  (
                    (  p_SOCfactorJRC(RMS,climzone,"grassland")     * v_landshareMrk(RMS,"GRAS")
                     + p_SOCfactorJRC(RMS,climzone,"shrubland")     * v_landshareMrk(RMS,"SHRU")
                    )  * 44/12
                    ) $sameas(luClass,"grslnd")
                 +
                  (
                      p_SOCfactor(RMS,climzone,"fore","Y")

                    ) $sameas(luClass,"fore")
                    ;
```

Departures from CAPRI: none: the pairs the caller passes are the variable's range, CAPRI's condition.

<a id="e48"></a>
## GWPCO2SOIMrkLu_ (l. 2139-2204)

CAPRI-MOD: `capri_mod/market/equations/market_model/lulucf.py`, `GWPCO2SOIMrkLu_`: v_CO2EquEmisMrkLu(RMS, "CO2SOI", luClass1): the soil organic carbon CO2 of the transitions into each final class. From a main class (with SOC data): the initial class's stock x (its factor x the loss factor: 1 for the main transitions and to residual land, 0.1 to artificial land; less the final class's factor for the main transitions), weighted with the climate shares; from residual and artificial land: the final class's stock x its factor x the gain factor (1 from residual land, 0.1 from artificial land), as a gain. LUC_fromLU_toLU1 [(lucpos, from, to)] of the region's CO2SOI transitions. Returns {final class: kt CO2}.

```gams
    GWPCO2SOIMrkLu_(RMS,luClass1)  $ ( reg_lu_emi(RMS,luClass1,"CO2SOI")
                                   $ v_glucCostPerHa.range(RMS,luClass1)
                       )  ..
*
       v_CO2EquEmisMrkLu(RMS,"CO2SOI",luClass1) =E=
*
               SUM( luc_fromLU_toLU1(lucpos,luClass,luClass1) $ reg_lu_emi(RMS,lucpos,"CO2SOI") ,

                   v_lucpos(RMS,lucpos) *

                     (

*     ... CASE 1: previous land use class is a main class (with SOC data)

                   sum (climzone  ,

*          -- soil carbon stock in the previous land use class
                   v_soilCarbonMrk(RMS,climzone,luClass)

                 *(
*             - factor in previous land use...
                    v_SOCfactorMrk(RMS,luclass,climzone)
*                   ... modified by special loss/gain factor:
*                            100% release when mainLuc (gains in new land use are considered below)
                        * (1 $ mainluc(lucpos)
*                            100% release when to resLnd (and no gains at all)
                        +  1 $ (sameas(lucpos,"FORRES") or sameas(lucpos,"CRPRES") or sameas(lucpos,"GRSRES"))
*                            10% release when to ARTIF (and no other gains at all)
                           + .1 $ (sameas(lucpos,"FORART") or sameas(lucpos,"CRPART") or sameas(lucpos,"GRSART")))


*              - minus factor after land use change (for gains to be considered, only for mainLUC)
                  -  v_SOCfactorMrk(RMS,luclass1,climzone) $ mainluc(lucpos)
                      )
*          -- weighted with climate shares
                  * p_soilCarbon(RMS,climzone,luClass,"climsh","Y")

                          )  $ luClassMain(luclass)

*     ... CASE 2: land use change from resland and artif (no SOC data): sequestration under new land use class (with SOC data)

              +    sum(climzone  ,

*          -- soil carbon stock in the new land use class (gains, hence minus)

                   -v_soilCarbonMrk(RMS,climzone,luClass1)

*              - factor after land use change (hence minus, as these are gains)
                * (v_SOCfactorMrk(RMS,luclass1,climzone)

*                 ... modified by special loss/gain factor
*                            100% gain when from resLnd

                         *(  1 $ (sameas(lucpos,"RESFOR") or sameas(lucpos,"RESCRP") or sameas(lucpos,"RESGRS"))
*                            10% gain when from artif
                         +  .1 $ (sameas(lucpos,"ARTFOR") or sameas(lucpos,"ARTCRP") or sameas(lucpos,"ARTGRS"))
                           )
                     )

*          -- weighted with climate shares
                  * p_soilCarbon(RMS,climzone,luClass1,"climsh","Y")

*                   Following set is smaller than "not luClassMain" as transitions from/to wetlnd and RESART/ARTRES have missing SOC data
                         )  $ (sameas(lucpos,"RESFOR") or sameas(lucpos,"RESCRP") or sameas(lucpos,"RESGRS")or
                              sameas(lucpos,"ARTFOR") or sameas(lucpos,"ARTCRP") or sameas(lucpos,"ARTGRS"))
                  )  );
```

Departures from CAPRI: none.

<a id="e49"></a>
## GWPN2OSOIMrkLu_ (l. 2218-2222)

CAPRI-MOD: `capri_mod/market/equations/market_model/lulucf.py`, `GWPN2OSOIMrkLu_`: v_CO2EquEmisMrkLu(RMS, "N2OSOI", luClass1): the N2O of the soil carbon lost, CO2SOI / the C:N ratio x 12/28 x 1%, per final class, kt N2O.

```gams
     GWPN2OSOIMrkLu_(RMS,luclass1) $ ( reg_lu_emi(RMS,luClass1,"N2OSOI")
                                   $ v_glucCostPerHa.range(RMS,luClass1)
                   )  ..
*
       v_CO2EquEmisMrkLu(RMS,"N2OSOI",luClass1) =E=  v_CO2EquEmisMrkLu(RMS,"CO2SOI",luClass1) / p_CN(RMS) * 12/28 * 0.01;
```

Departures from CAPRI: none.

<a id="e50"></a>
## GWPCO2BURMrkLu_ (l. 2236-2245)

CAPRI-MOD: `capri_mod/market/equations/market_model/lulucf.py`, `GWPCO2BURMrkLu_`: v_CO2EquEmisMrkLu(RMS, "CO2BUR", luClass1): the burning's CO2 of the transitions into each final class (their areas x CAPRI's CO2BUR per ha of the transition); luc_to_luclass [(lucpos, final class)] of the region's burning transitions. Returns {final class: kt CO2}.

```gams
      GWPCO2BURMrkLu_(RMS,luClass1) $  (  reg_lu_emi(RMS,luCLass1,"CO2BUR")
                                       $ v_glucCostPerHa.range(RMS,luClass1)
                       ) ..

*
       v_CO2EquEmisMrkLu(RMS,"CO2BUR",luClass1) =E=
*
              SUM(luc_to_luclass(lucpos,luClass1) $reg_lu_emi(RMS,lucpos,"CO2BUR") ,
                  v_lucpos(RMS,lucpos) * v_BioHisBurMrk(RMS,"CO2BUR",lucpos)
                  );
```

Departures from CAPRI: none.

<a id="e51"></a>
## GWPCH4BURMrkLu_ (l. 2257-2266)

CAPRI-MOD: `capri_mod/market/equations/market_model/lulucf.py`, `GWPCH4BURMrkLu_`: v_CO2EquEmisMrkLu(RMS, "CH4BUR", luClass1): the burning's CH4, as GWPCO2BURMrkLu_, kt CH4.

```gams
      GWPCH4BURMrkLu_(RMS,luClass1) $  (  reg_lu_emi(RMS,luCLass1,"CH4BUR")
                                       $ v_glucCostPerHa.range(RMS,luClass1)
                       ) ..

*
       v_CO2EquEmisMrkLu(RMS,"CH4BUR",luClass1) =E=
*
              SUM(luc_to_luclass(lucpos,luClass1) $reg_lu_emi(RMS,lucpos,"CH4BUR") ,
                  v_lucpos(RMS,lucpos) * v_BioHisBurMrk(RMS,"CH4BUR",lucpos)
                  );
```

Departures from CAPRI: none.

<a id="e52"></a>
## GWPN2OBURMrkLu_ (l. 2278-2286)

CAPRI-MOD: `capri_mod/market/equations/market_model/lulucf.py`, `GWPN2OBURMrkLu_`: v_CO2EquEmisMrkLu(RMS, "N2OBUR", luClass1): the burning's N2O, as GWPCO2BURMrkLu_, kt N2O.

```gams
     GWPN2OBURMrkLu_(RMS,luclass1) $  ( reg_lu_emi(RMS,luclass1,"N2OBUR")
                                      $ v_glucCostPerHa.range(RMS,luClass1)
                       )..

       v_CO2EquEmisMrkLu(RMS,"N2OBUR",luClass1) =E=
*
               SUM( luc_to_luclass(lucpos,luClass1) $reg_lu_emi(RMS,lucpos,"N2OBUR") ,
                  v_lucpos(RMS,lucpos)* v_BioHisBurMrk(RMS,"N2OBUR",lucpos)
                  );
```

Departures from CAPRI: none.

<a id="e53"></a>
## GWPCO2HISMrkLU_ (l. 2303-2313)

CAPRI-MOD: `capri_mod/market/equations/market_model/lulucf.py`, `GWPCO2HISMrkLU_`: v_CO2EquEmisMrkLu(RMS, "CO2HIS", CROP | GRSLND): the drained organic soils' CO2, cropland's area (CROP) and GRAS's (grassland's other than GRAS not drained by definition) x CAPRI's CO2HIS per ha of the class; classes those with CAPRI's coefficient (reg_lu_emi). Returns {class: kt CO2}.

```gams
     GWPCO2HISMrkLU_(RMS,luClass1)  $ ( reg_lu_emi(RMS,luclass1,"CO2HIS")
                                      $ v_glucCostPerHa.range(RMS,luClass1)
                                      ) ..
*
        v_CO2EquEmisMrkLu(RMS,"CO2HIS",luClass1) =E=
*
                  ( v_land(RMS,"crop")   $ sameas(luCLass1, "crop")
*                  GRSLND other than GRAS is not used by definition:
                  + v_land(RMS,"GRAS")   $ sameas(luCLass1, "grslnd"))
                  * v_BioHisBurMrk(RMS,"CO2HIS",luclass1)
                  ;
```

Departures from CAPRI: none.

<a id="e54"></a>
## GWPCH4HISMrkLU_ (l. 2324-2334)

CAPRI-MOD: `capri_mod/market/equations/market_model/lulucf.py`, `GWPCH4HISMrkLU_`: v_CO2EquEmisMrkLu(RMS, "CH4HIS", CROP | GRSLND): the drained organic soils' CH4, as GWPCO2HISMrkLU_, kt CH4.

```gams
     GWPCH4HISMrkLU_(RMS,luClass1)  $ ( reg_lu_emi(RMS,luclass1,"CH4HIS")
                                      $ v_glucCostPerHa.range(RMS,luClass1)
                                      ) ..
*
        v_CO2EquEmisMrkLu(RMS,"CH4HIS",luClass1) =E=
*
                  ( v_land(RMS,"crop")   $ sameas(luCLass1, "crop")
*                  GRSLND other than GRAS is not used by definition:
                  + v_land(RMS,"GRAS")   $ sameas(luCLass1, "grslnd"))
                  * v_BioHisBurMrk(RMS,"CH4HIS",luclass1)
                  ;
```

Departures from CAPRI: none.

<a id="e55"></a>
## GWPglucMrkLu_ (l. 2345-2353)

CAPRI-MOD: `capri_mod/market/equations/market_model/lulucf.py`, `GWPglucMrkLu_`: v_CO2EquEmisMrkLu(RMS, "GLUC", luClass1): GLUC per final class, the class's LULUCF gases at their global warming potentials. v_CO2EquEmisMrkLu {gas: {class: kt}}; p_globWarmPot(gas). Returns {class: kt CO2-eq}.

```gams
    GWPglucMrkLu_(RMS,luClass1)  $ ( sum(reg_lu_emi(RMS,luclass1,ghgsLulucf), 1)
                                   $ v_glucCostPerHa.range(RMS,luClass1)
                                 )  ..
*
        v_CO2EquEmisMrkLu(RMS,"GLUC",LuClass1) =E=

                     sum(reg_lu_emi(RMS,luclass1,ghgsLulucf),
                         v_CO2EquEmisMrkLu(RMS,ghgsLulucf,LuClass1) * p_globWarmPot(ghgsLulucf)
                     );
```

Departures from CAPRI: none: the gases the caller passes are reg_lu_emi's.

<a id="e56"></a>
## glucCostPerHa_ (l. 2357-2366)

CAPRI-MOD: `capri_mod/market/equations/market_model/lulucf.py`, `glucCostPerHa_`: v_glucCostPerHa(RMS, luClass1): the carbon cost per ha of the final class, the price on GLUC x the class's GLUC over its area (EUR per t x kt / 1000 ha = EUR per ha); 0 without area.

```gams
     glucCostPerHa_(RMS,luClass1)  $ ( (not RMSSUP(RMS))
                                     $ v_glucCostPerHa.range(RMS,luClass1)
                                     $ p_carbonTax(RMS,"GLUC","perton")
                                 )  ..

*         costperha [ Euro / ha ]  *    area [1000ha]
        v_glucCostPerHa(RMS,luClass1) * v_land(RMS,luclass1) =E=

*                     p_carbontax [Euro/ton CO2] * carbon [1000 ton CO2 ] = carbonperha [t CO2 / ha] * area [1000 ha]
                      p_carbonTax(RMS,"GLUC","perton") * v_CO2EquEmisMrkLu(RMS,"GLUC",luClass1) ;
```

Departures from CAPRI: the cost is 0 for a final class without land, where CAPRI's row (the cost times the area) leaves it undetermined; otherwise none.

<a id="e57"></a>
## ProdFudge_ (l. 2420-2432)

CAPRI-MOD: `capri_mod/market/equations/market_model/dairy.py`, `ProdFudge_`: ProdFudge_(RMS, XX1) (l. 2420-2432) for a dairy product of a region: its output, CAPRI's smooth max(q, 0) of the NQ output q (v_prodQuantNeg; DairyNQ_ writes it there where the lower bound is at most 0), with q0 the output at the calibration point; the mapping is ProcFudge_'s (processing.py), q + z (max(0, u) + log1p(exp(-|u|))) + 1e-11, u = -q / z, z = 0.01 min(1000, max(1e-11, q0)). CasADi.

```gams
ProdFudge_(RMS,XX1) $ (
                             ((v_prodQuant.lo(RMS,XX1) ne v_prodQuant.up(RMS,XX1)))
                           $ (XXX1(XX1) or XXX1("Fede"))
                           $ (not XXBIOF(XX1))
                           $ (not sum(sameas(xxOmYani,XX1),1))
                           $ (v_prodQuant.lo(RMS,XX1) LE 0)
                           $ DATA(RMS,"Prod",XX1,"CUR")
                           $ (NOT SAMEAS(XX1,"DDGS")) ) ..

      v_prodQuant(RMS,XX1)
          /(abs(DATA(RMS,"Prod",XX1,"CUR"))+0.1)
       =E=  (-ncpcm(-v_prodQuantNeg(RMS,XX1),0,1.E-2*min(1000,Max(1.E-11,data(RMS,"Prod",XX1,"CUR")))) + 1.E-11)
          /(abs(DATA(RMS,"Prod",XX1,"CUR"))+0.1);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/dairy.py](#m-capri-mod-market-equations-market-model-dairy-py)).

<a id="e58"></a>
## ProdFudge_ (l. 2420-2432)

CAPRI-MOD: `capri_mod/market/equations/market_model/fudging.py`, `ProdFudge_`: ProdFudge_(RMS, XX1) (l. 2420-2432): CAPRI's smooth max of a cell's ProdNQ_ row qr, max(qr, 0) + z log1p(exp(-|qr| / z)) + 1e-11, z ProdFudge_Z of the cell's base production. CasADi. FeedFudge_ (l. 1053-1063) is the same function of a feed row, z from the feed at the calibration point.

```gams
ProdFudge_(RMS,XX1) $ (
                             ((v_prodQuant.lo(RMS,XX1) ne v_prodQuant.up(RMS,XX1)))
                           $ (XXX1(XX1) or XXX1("Fede"))
                           $ (not XXBIOF(XX1))
                           $ (not sum(sameas(xxOmYani,XX1),1))
                           $ (v_prodQuant.lo(RMS,XX1) LE 0)
                           $ DATA(RMS,"Prod",XX1,"CUR")
                           $ (NOT SAMEAS(XX1,"DDGS")) ) ..
      v_prodQuant(RMS,XX1)
          /(abs(DATA(RMS,"Prod",XX1,"CUR"))+0.1)
       =E=  (-ncpcm(-v_prodQuantNeg(RMS,XX1),0,1.E-2*min(1000,Max(1.E-11,data(RMS,"Prod",XX1,"CUR")))) + 1.E-11)
          /(abs(DATA(RMS,"Prod",XX1,"CUR"))+0.1);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/fudging.py](#m-capri-mod-market-equations-market-model-fudging-py)).

<a id="e59"></a>
## SupBalM_ (l. 2632-2650)

CAPRI-MOD: `capri_mod/market/equations/market_model/armington.py`, `SupBalM_`: SupBalM_(RM, XXX) (l. 2632-2650): the supply balance's residual, S - sold, sold the domestic sales plus the exports (1000 t). Elementwise.

```gams
 SupBalM_(RM,XXX) $ (not xxOMYani(XXX)) ..
     v_domSales(RM,XXX)
        /( (DATA(RM,"DSales",XXX,"CUR")+DATA(RM,"Prod",XXX,"CUR"))*0.5 $ (not p_trim)  + 1 $ p_trim + 0.1)
         =E=
        (   v_prodQuant(RM,XXX) $ DATA(RM,"Prod",XXX,"CUR")
         - v_expQuant(RM,XXX)   $ (DATA(RM,"Exports",XXX,"CUR") or p_trim)
         - V_intervStockChange(RM,XXX) $ sum(rm_to_rmtp(rm,rmtp) $ ( (DATA(RMTP,"PADM",XXX,"CUR") gt eps)
                                                                   $ (DATA(RMTP,"STKS",XXX,"CUR") gt eps)),1)
         - SUM(RMS_TO_RM(RMS,RM) $ ( DATA(RMS,"Prod",XXX,"CUR") $ sameas(XXX,"SUGA")
                                   $ DATA(RMS,"Biof","SUGA","CUR") $ (data(RMS,"QUTS","SUGA","CUR") gt eps)),
           v_biofProcQuant(RMS,"SUGA")
           )
$ifi %capri_sr%==on     - (V_privStockFin(RM,XXX)-DATA(RM,"STKINI",XXX,"CUR")) $ ( p_stockDemElas(RM,XXX) $ (DATA(RM,"STKINI",XXX,"CUR") gt eps) )
        )
        /( (DATA(RM,"DSales",XXX,"CUR")+DATA(RM,"Prod",XXX,"CUR"))*0.5 $ (not p_trim)  + 1 $ p_trim + 0.1);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/armington.py](#m-capri-mod-market-equations-market-model-armington-py)).

<a id="e60"></a>
## arm2QuantShares_ (l. 2706-2715)

CAPRI-MOD: `capri_mod/market/equations/market_model/armington.py`, `arm2QuantShares_`: arm2QuantShares_(RM, XXX) (l. 2706-2715): the import aggregate, D dm (PA / PM)^s1. Elementwise.

```gams
arm2QuantShares_(RM,XXX) $ ( v_arm2Quant.up(RM,XXX) $ (v_arm2Quant.LO(RM,XXX) ne v_arm2Quant.UP(RM,XXX))) ..
    v_arm2Quant(RM,XXX)/(DATA(RM,"ARM2",XXX,"CUR")+1.)
             =E=  v_arm1Quant(RM,XXX)/(DATA(RM,"ARM2",XXX,"CUR")+1.)
                * p_dpCESTrade(RM,"RW",XXX)
                * [ v_arm1Price(RM,XXX) / v_arm2Price(RM,XXX) ] ** p_rhoArm1(RM,XXX) ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/armington.py](#m-capri-mod-market-equations-market-model-armington-py)).

<a id="e61"></a>
## domSalesShares_ (l. 2721-2730)

CAPRI-MOD: `capri_mod/market/equations/market_model/armington.py`, `domSalesShares_`: domSalesShares_(RM, XXX) (l. 2721-2730): the domestic sales, D dd (PA / Pd)^s1. Elementwise (NumPy or CasADi).

```gams
domSalesShares_(RM,XXX) $ ( v_domSales.up(RM,XXX) $ (v_domSales.LO(RM,XXX) ne v_domSales.UP(RM,XXX))) ..
    v_domSales(RM,XXX)/(p_tradeFlows(RM,RM,XXX,"CUR")+1.)
             =E=  v_arm1Quant(RM,XXX)/(p_tradeFlows(RM,RM,XXX,"CUR")+1.)
                * p_dpCESTrade(RM,RM,XXX)
                * [ v_arm1Price(RM,XXX) / v_marketPrice(RM,XXX) ] ** p_rhoArm1(RM,XXX);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/armington.py](#m-capri-mod-market-equations-market-model-armington-py)).

<a id="e62"></a>
## importShares_ (l. 2749-2781)

CAPRI-MOD: `capri_mod/market/equations/market_model/armington.py`, `importShares_`: importShares_(RM, RM1, XXX) (l. 2749-2781): a bilateral import flow, M beta (PM / p)^s2 (the standard CES share: v_gammaCES and pv_theta at 1, no commitment term in the step). Elementwise.

```gams
importShares_(RM,RM1,XXX) $ ( (p_tradeFlows(RM,RM1,XXX,"Cur") or p_arm2Commit(rm,rm1,xxx)) $ (not SAMEAS(RM,RM1))
                              $  (v_tradeFlows.range(RM,RM1,XXX) or NonZeroFixedImportFlow(RM,RM1,XXX) or pv_theta.range(rm,rm1,xxx))) ..
    ( v_tradeFlows(RM,RM1,XXX)   $ (v_tradeFlows.lo(RM,RM1,XXX) gt 0)
    + v_tradeFlowNeg(RM,RM1,XXX) $ (v_tradeFlows.lo(RM,RM1,XXX) le 0))
                 /(p_tradeFlows(RM,RM1,XXX,"Cur")+1.)
             =E= [v_arm2Quant(RM,XXX)
                *  v_gammaCES(rm, xxx) ** (p_rhoArm2(rm, xxx) - 1)
                * p_dpCESTrade(RM,RM1,XXX)
                *  pv_theta(rm,rm1,xxx) ** (p_realRhoArm2(rm,xxx) * p_rhoArm2(rm,xxx))
                * (  v_arm2Price(RM,XXX)
                  / (   v_impPrice(RM,RM1,XXX)       $ (NOT NonZeroFixedImportFlow(RM,RM1,XXX))
                    +   v_impShadowPrice(RM,RM1,XXX) $ (    NonZeroFixedImportFlow(RM,RM1,XXX)) )) ** p_rhoArm2(RM,XXX)
                + p_arm2Commit(RM,RM1,XXX)]
                 /(p_tradeFlows(RM,RM1,XXX,"Cur")+1.)
   ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/armington.py](#m-capri-mod-market-equations-market-model-armington-py)).

<a id="e63"></a>
## impPrice_ (l. 2849-2910)

CAPRI-MOD: `capri_mod/market/equations/market_model/prices.py`, `impPrice_`: impPrice_(RM, RM1, XXX) (l. 2849-2910), the import price's part in the exporter's market price: a r + b, a the part proportional to the exporter's market price ratio r (the market price with the ad valorem tariff and the exchange rate), b the fixed part (transport cost, specific tariffs, the quotas' base terms). Elementwise. The quotas' and border measures' terms are added by the callers (M5).

```gams
impPrice_(RM,RM1,XXX) $ ((p_tradeFlows(RM,RM1,XXX,"CUR") or p_arm2Commit(rm,rm1,xxx)) $ (not SAMEAS(RM,RM1))) ..
    v_impPrice(RM,RM1,XXX)/(p_impPrice(RM,RM1,XXX,"CUR")+1)   =E=
{
      [v_marketPrice(RM1,XXX)
      + v_transpCost(RM,RM1,XXX)
      - sum(RM_TO_RMTP(rm1,rmtp1), v_perUnitExportSub(RMtp1,XXX)  $ ( (DATA(RMtp1,"PADM",XXX,"CUR") gt eps) $ (DATA(RMtp1,"FEOE_max",XXX,"CUR") GT eps)
                              $ (NOT sum(RM1_TO_RMTP(rm,rmtp)  , p_doubleZero(RMtp,RMtp1,XXX,"CUR") )))
						   + p_trqGlobl(RMTP1,XXX,"CarbBordEx","Cur")
						   )
           ] * p_exchgRateChangeFactor(RM,RM1)
         *  [ 1. + 0.01 * sum( (rmtp,rmtp1) $ (RM_TO_RMTP(rm,rmtp) $ RM_TO_RMTP(rm1,rmtp1)), v_tarAdVal(RMTP,RMTP1,XXX)
                                                      $ ( (NOT  p_doubleZero(RMTP,RMTP1,XXX,"CUR")) $ (NOT SAMEAS(RMTP,RMTP1))))]
         +  [
             sum((RM_TO_RMTP(rm,rmtp),RM1_TO_RMTP(rm1,rmtp1)), v_tarSpec(RMTP,RMTP1,XXX)
                                                       $ (   (DATA(RMTP,"MinBordP",XXX,"CUR") LE eps)
                                                          or (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") eq prohibitive) ))
             +  sum((RM_TO_RMTP(rm,rmtp),RM1_TO_RMTP(rm1,rmtp1)), v_flexLevy(RMTP,RMTP1,XXX)
                                                       $ (   (DATA(RMtp,"MinBordP",XXX,"CUR") GT eps)
                                                           $ (p_trqBilat(RMtp,RMtp1,XXX,"TrqNT","CUR") ne prohibitive) ))
             ] $ [ (NOT sum((RM_TO_RMTP(rm,rmtp),RM1_TO_RMTP(rm1,rmtp1)),p_doubleZero(RMTP,RMTP1,XXX,"CUR")))
                                            $ (not same_pblock(rm,rm1))]
         +    sum((RM_TO_RMTP(rm,rmtp),RM1_TO_RMTP(rm1,rmtp1)), p_trqBilat(RMTP,RMTP1,XXX,"CarbBordAd","CUR"))
}
                 /(p_impPrice(RM,RM1,XXX,"CUR")+1) ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/prices.py](#m-capri-mod-market-equations-market-model-prices-py)).

<a id="e64"></a>
## arm1Price_ (l. 2921-2931)

CAPRI-MOD: `capri_mod/market/equations/cal_armington.py`, `arm1Price_`: arm1Price_(RM, XXX) (arm/market_model.gms l. 2921-2931), the Armington price at the calibration point by value, (DS Pd + M PM) / D. Elementwise.

```gams
arm1Price_(RM,XXX) $ ( (v_domSales.up(RM,XXX) ne 0) or (v_Arm2Quant.up(RM,XXX) ne 0) ) ..
     v_arm1Price(RM,XXX) * v_Arm1Quant(RM,XXX)/1000.
          / (DATA(RM,"arm1P",XXX,"CUR")+1)
      =E=  (
                    v_marketPrice(RM,XXX) * v_domSales(RM,XXX) /1000
                  + v_arm2Price(RM,XXX)   * v_arm2Quant(RM,XXX)/1000
           )
           /(DATA(RM,"arm1P",XXX,"CUR")+1) ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/cal_armington.py](#m-capri-mod-market-equations-cal-armington-py)).

<a id="e65"></a>
## arm1PriceAgg_ (l. 2950-2956)

CAPRI-MOD: `capri_mod/market/equations/market_model/prices.py`, `arm1PriceAgg_`: arm1PriceAgg_(RM, XXX) (l. 2950-2956): the Armington price from the sum of its terms pa (arm1PriceAgg_term), pa^(1 / (1 - s1)). Elementwise.

```gams
arm1PriceAgg_(RM,XXX) $ ( (v_domSales.up(RM,XXX) ne 0) or (v_Arm2Quant.up(RM,XXX) ne 0) )..
    v_arm1Price(RM,XXX) / (data(RM,"Arm1P",XXX,"CUR")+1) =E=
      (  (p_dpCesTrade(RM,RM,XXX)   * (v_marketPrice(RM,XXX)/ (data(RM,"Arm1P",XXX,"CUR")+1)) ** (1-p_rhoArm1(RM,XXX))) $ p_dpCesTrade(RM,RM,XXX)
       + (p_dpCesTrade(RM,"RW",XXX) * (v_arm2Price(RM,XXX)  / (data(RM,"Arm1P",XXX,"CUR")+1)) ** (1-p_rhoArm1(RM,XXX))) $ p_dpCesTrade(RM,"RW",XXX)
       ) ** (1/(1-p_rhoArm1(RM,XXX)));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/prices.py](#m-capri-mod-market-equations-market-model-prices-py)).

<a id="e66"></a>
## arm2PriceAgg_ (l. 3004-3028)

CAPRI-MOD: `capri_mod/market/equations/market_model/prices.py`, `arm2PriceAgg_`: arm2PriceAgg_(RM, XXX) (l. 3004-3028): the import aggregate's price from the sum of its terms pm (arm2PriceAgg_term), pm^(1 / (1 - s2)) (v_gammaCES and pv_theta at 1). Elementwise.

```gams
arm2PriceAgg_(RM,XXX) $ ( (v_Arm2Val.lo(RM,XXX) ne v_Arm2Val.up(RM,XXX))
                        $ (sum(RM1 $ ( (p_tradeFlows(RM,RM1,XXX,"Cur") or p_arm2Commit(rm,rm1,xxx))
                                     $ (not SAMEAS(RM,RM1)) $ p_dpCesTrade(RM,RM1,XXX) ),
                               p_dpCesTrade(RM,RM1,XXX) * (( v_impPrice.l(RM,RM1,XXX)       $ (NOT NonZeroFixedImportFlow(RM,RM1,XXX))
                                                           + v_impShadowPrice.l(RM,RM1,XXX) $ (    NonZeroFixedImportFlow(RM,RM1,XXX)) )
                                                            /(data(RM,"Arm2P",XXX,"CUR")+1)) ** (1-p_rhoArm2(RM,XXX)) ))
                        )..
    v_arm2Price(RM,XXX) / (data(RM,"Arm2P",XXX,"CUR")+1) =E=
    (1 / v_gammaCES(rm, xxx)) *
    sum(RM1 $ ((p_tradeFlows(RM,RM1,XXX,"Cur") or p_arm2Commit(rm,rm1,xxx)) $ (not SAMEAS(RM,RM1)) $  p_dpCesTrade(RM,RM1,XXX)),
            (pv_theta(rm, rm1, xxx)**(p_rhoArm2(rm, xxx) - 1)) *
            p_dpCesTrade(RM,RM1,XXX) * ((   v_impPrice(RM,RM1,XXX)       $ (NOT NonZeroFixedImportFlow(RM,RM1,XXX))
                                    +   v_impShadowPrice(RM,RM1,XXX) $ (    NonZeroFixedImportFlow(RM,RM1,XXX)) )
                                   /(data(RM,"Arm2P",XXX,"CUR")+1)   ) ** (1-p_rhoArm2(RM,XXX))
       ) ** (1/(1-p_rhoArm2(RM,XXX)));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/prices.py](#m-capri-mod-market-equations-market-model-prices-py)).

<a id="e67"></a>
## Cpri_ (l. 3032-3038)

CAPRI-MOD: `capri_mod/market/equations/market_model/prices.py`, `CPri_`: CPri_(RMS, XXX) (l. 3032-3038): the consumer price, cpri0 + (ra - 1) x arm1p0 (EUR/kg): CAPRI's consumer price at the calibration point moved by the change of the Armington price (ra its ratio, arm1p0 CAPRI's Armington price at the calibration point), the margins held.

```gams
Cpri_(RMS,XXX) $ ( (DATA(RMS,"HCon",XXX,"CUR") or DATA(RMS,"BIOF",XXX,"CUR") $XXBIOF(XXX)) ) ..
     v_consPrice(RMS,XXX)/(DATA(RMS,"CPRI",XXX,"CUR")+1)
                          =E= SUM(RMS_TO_RM(RMS,RM), v_arm1Price(RM,XXX)
                            + DATA(RMS,"CTAX",XXX,"CUR") $ XXBIOF(XXX)
                            + DATA(RMS,"CMrg",XXX,"CUR")
                            - DATA(RMS,"CSEd",XXX,"CUR")
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/prices.py](#m-capri-mod-market-equations-market-model-prices-py)).

<a id="e68"></a>
## PMrk_ (l. 3074-3080)

CAPRI-MOD: `capri_mod/market/equations/market_model/prices.py`, `PMrk_`: PMrk_(RM, XXX) (l. 3074-3080): the market price ratio of a region without production, (PA + Pd0 - PA0) / Pd0: its Armington price PA (EUR/t) plus the margin calibrated at the calibration point (CAPRI's DATA PMrkMrg = PMrk - arm1P, arm/data_fit.gms l. 955). Elementwise.

```gams
PMrk_(RM,XXX)  $ (  (NOT v_prodQuant.UP(RM,XXX))
                 or (not (v_domSales.range(RM,XXX) or v_prodQuant.range(RM,XXX) or DATA(RM,"Exports",XXX,"CUR")))) ..
    v_marketPrice(RM,XXX)/(DATA(RM,"PMrk",XXX,"CUR")+1)
         =E= ( v_arm1Price(RM,XXX) + DATA(RM,"PMrkMrg",XXX,"CUR") $ (NOT v_prodQuant.UP(RM,XXX)))
             /(DATA(RM,"PMrk",XXX,"CUR")+1);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/prices.py](#m-capri-mod-market-equations-market-model-prices-py)).

<a id="e69"></a>
## MarketPriceAgg_ (l. 3088-3100)

CAPRI-MOD: `capri_mod/market/equations/market_model/prices.py`, `MarketPriceAgg_weights`: MarketPriceAgg_(RMTP, XXX) (l. 3088-3100), the weights of an aggregate block's average market price: 1 + D_i (+ S_i where nod_i, the region without use at the calibration point), per region; S, D NumPy arrays or CasADi expressions. A list.

```gams
MarketPriceAgg_(RMTP,XXX) $ { (not xxOmYani(XXX))
                            $ SUM(RM $  RMTP_TO_RM(RMTP,RM),  v_marketPrice.range(RM,XXX) )
                            $ [ SUM(RM $  RMTP_TO_RM(RMTP,RM),  (v_Arm1Quant.UP(RM,XXX) gt eps) )
                              + SUM(RM $  RMTP_TO_RM(RMTP,RM),  (v_prodQuant.UP(RM,XXX) gt eps) ) ]
                            $ RMTPagg(RMTP)
                            }..
      v_marketPrice(RMTP,XXX)  =E=
        {  SUM[RMTP_TO_RM(RMTP,RM),
              v_marketPrice(RM,XXX) * (1 + v_Arm1Quant(RM,XXX) + v_prodQuant(rm,xxx) $ (not DATA(RM,"ARM1",XXX,"CUR")))]
        /  SUM[RMTP_TO_RM(RMTP,RM),    1 + v_Arm1Quant(RM,XXX) + v_prodQuant(rm,xxx) $ (not DATA(RM,"ARM1",XXX,"CUR"))] } ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/prices.py](#m-capri-mod-market-equations-market-model-prices-py)).

<a id="e70"></a>
## EntryPriceDriver_ (l. 3176-3189)

CAPRI-MOD: `capri_mod/market/equations/market_model/border.py`, `EntryPriceDriver_`: EntryPriceDriver_(RMTP, RMTP1, XXX) (l. 3176-3189): the entry price's driver, (E 0.95 - cif) / trig x fac (0.95 CAPRI's (0.98 + 0.92) / 2; trig the trigger price, 1 where it is not positive). Elementwise.

```gams
EntryPriceDriver_(RMTP,RMTP1,XXX) $ (  (DATA(RMTP,"TriggerP",XXX,"CUR") gt eps)
                                  $ ((v_entryPriceDriver.LO(RMTP,RMTP1,XXX) NE v_entryPriceDriver.up(RMTP,RMTP1,XXX)) or p_Trim)
                                  $ (p_tradeFlows(RMTP,RMTP1,XXX,"CUR") or p_arm2Commit(RMTP,RMTP1,xxx))
                                  $ (NOT p_doubleZero(RMTP,RMTP1,XXX,"CUR"))
                                  $ (NOT SAMEAS(RMTP,RMTP1))) ..
 v_entryPriceDriver(RMTP,RMTP1,XXX) =E=
            (v_entryPrice(RMTP,RMTP1,XXX) *(0.98+0.92)/2
                - (v_marketPrice(RMTP1,XXX)+v_transpCost(RMTP,RMTP1,XXX))*p_exchgRateChangeFactor(RMTP,RMTP1))
                       / DATA(RMTP,"TriggerP",XXX,"CUR") * p_entryPriceFac(RMTP,RMTP1,XXX,"CUR");
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/border.py](#m-capri-mod-market-equations-market-model-border-py)).

<a id="e71"></a>
## tarSpecIfEntryPrice_ (l. 3204-3216)

CAPRI-MOD: `capri_mod/market/equations/market_model/border.py`, `tarSpecIfEntryPrice_`: tarSpecIfEntryPrice_(RMTP, RMTP1, XXX) (l. 3204-3216): the specific tariff of a flow under the entry price, exp(min(0, d)) / (1 + 20 exp(-|d|)) x tars, d EntryPriceDriver_'s. CasADi.

```gams
tarSpecIfEntryPrice_(RMTP,RMTP1,XXX) $ (    (DATA(RMTP,"TriggerP",XXX,"CUR") gt eps)
                           $ ((v_tarSpec.LO(RMTP,RMTP1,XXX) NE v_tarSpec.up(RMTP,RMTP1,XXX)) or p_Trim)
                           $ (p_tradeFlows(RMTP,RMTP1,XXX,"CUR") or p_arm2Commit(RMTP,RMTP1,xxx))
                           $ (NOT p_doubleZero(RMTP,RMTP1,XXX,"CUR")) $ (NOT SAMEAS(RMTP,RMTP1))) ..
  v_tarSpec(RMTP,RMTP1,XXX)/DATA(RMTP,"TARS",XXX,"CUR") =E=
      (EXP( MIN(0,v_entryPriceDriver(RMTP,RMTP1,XXX)))/(1+20*EXP(-ABS(v_entryPriceDriver(RMTP,RMTP1,XXX)))))
                       /DATA(RMTP,"TARS",XXX,"CUR")
            * (  DATA(RMTP,"TARS",XXX,"CUR")              $   (  P_trqBilat(RMTP,RMTP1,XXX,"TsPref","CUR") le eps)
               + p_trqBilat(RMTP,RMTP1,XXX,"TsPref","CUR")  $   (  p_trqBilat(RMTP,RMTP1,XXX,"TsPref","CUR") gt eps));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/border.py](#m-capri-mod-market-equations-market-model-border-py)).

<a id="e72"></a>
## FlexLevyNotCut_ (l. 3236-3252)

CAPRI-MOD: `capri_mod/market/equations/market_model/border.py`, `FlexLevyNotCut_`: FlexLevyNotCut_(RMTP, RMTP1, XXX) (l. 3236-3252): the levy before its cut, -ncpcm(-(minbord - cif), 0, z), CAPRI's smoothed max(0, minimum border price - cif); ncpcm the caller's form. Elementwise.

```gams
FlexLevyNotCut_(RMTP,RMTP1,XXX) $ ((DATA(RMTP,"MinBordP",XXX,"CUR") gt eps)
                                   $ ( v_flexLevy.lo(RMTP,RMTP1,XXX) ne v_flexLevy.up(RMTP,RMTP1,XXX))
                                   $ (p_tradeFlows(RMTP,RMTP1,XXX,"CUR") or p_arm2Commit(RMTP,RMTP1,xxx))
                                   $ (NOT p_doubleZero(RMTP,RMTP1,XXX,"CUR")) $ (NOT SAMEAS(RMTP,RMTP1))
                                   ) ..
  v_flexLevyNotCut(RMTP,RMTP1,XXX)/DATA(RMTP,"MinBordP",XXX,"CUR") =E=
         -ncpcm( -(  DATA(RMTP,"MinBordP",XXX,"CUR")
                   -(v_marketPrice(RMTP1,XXX)+v_transpCost(RMTP,RMTP1,XXX))*p_exchgRateChangeFactor(RMTP,RMTP1)),
                        0,1.E-3*DATA(RMTP,"MinBordP",XXX,"CUR"))
                              /DATA(RMTP,"MinBordP",XXX,"CUR");
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/border.py](#m-capri-mod-market-equations-market-model-border-py)).

<a id="e73"></a>
## FlexLevy_ (l. 3258-3268)

CAPRI-MOD: `capri_mod/market/equations/market_model/border.py`, `FlexLevy_`: FlexLevy_(RMTP, RMTP1, XXX) (l. 3258-3268): the levy cut at the flow's specific tariff, ncpcm(notcut, tars, z). Elementwise.

```gams
FlexLevy_(RMTP,RMTP1,XXX) $ ( (DATA(RMTP,"MinBordP",XXX,"CUR") gt eps)
                                   $ ( v_flexLevy.lo(RMTP,RMTP1,XXX) ne v_flexLevy.up(RMTP,RMTP1,XXX))
                                   $ (p_tradeFlows(RMTP,RMTP1,XXX,"CUR") or p_arm2Commit(RMTP,RMTP1,xxx))
                                   $ (NOT p_doubleZero(RMTP,RMTP1,XXX,"CUR")) $ (NOT SAMEAS(RMTP,RMTP1))
                                   ) ..
       v_flexLevy(RMTP,RMTP1,XXX)/DATA(RMTP,"MinBordP",XXX,"CUR")
          =E= ncpcm(v_flexLevyNotCut(RMTP,RMTP1,XXX),v_tarSpec(RMTP,RMTP1,XXX),1.E-3*DATA(RMTP,"MinBordP",XXX,"CUR"))
                             /DATA(RMTP,"MinBordP",XXX,"CUR");
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/border.py](#m-capri-mod-market-equations-market-model-border-py)).

<a id="e74"></a>
## trqSigmoidFunc_ (l. 3275-3284)

CAPRI-MOD: `capri_mod/market/equations/market_model/border.py`, `trqSigmoidFunc_`: trqSigmoidFunc_(RMTP, RMTP1, XXX) (l. 3275-3284): a quota's sigma at its fill f over the volume, 1 / (1 + exp(-a)), a = slope (f - mid) clipped to [-clip, clip]. CasADi (the global quotas' sigmoid of tarSpecW_ and tarAdValW_ too, f their TRQImports_ over the volume).

```gams
trqSigmoidFunc_(RMTP,RMTP1,XXX) $
            {
              [ (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") GT eps) $ (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") NE 1.E+10)
                $ (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") NE prohibitive) $ (p_tradeFlows(RMTP,RMTP1,XXX,"CUR") or p_arm2Commit(RMTP,RMTP1,xxx))]
            } ..
        v_trqSigmoidFunc(RMTP,RMTP1,XXX) =E= Sigmoid(p_trqSigmoidSlope(RMTP,XXX)/p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR")
                                                  * (v_tradeFlows(RMTP,RMTP1,XXX)-p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR")*0.97));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/border.py](#m-capri-mod-market-equations-market-model-border-py)).

<a id="e75"></a>
## tarSpec_ (l. 3292-3363)

CAPRI-MOD: `capri_mod/market/equations/market_model/border.py`, `tarSpec_`: tarSpec_(RMTP, RMTP1, XXX) (l. 3292-3363), a bilateral quota's specific rate (EUR/t): ts_pref + dts s. Elementwise.

```gams
tarSpec_(RMTP,RMTP1,XXX) $ ( ((v_tarSpec.LO(RMTP,RMTP1,XXX) NE v_tarSpec.up(RMTP,RMTP1,XXX)) or p_trim) $
       ((       ( (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") GT eps) $ (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") NE 1.E+10))
             $ (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") NE prohibitive)
            $   (       ( (p_trqBilat(RMTP,RMTP1,XXX,"TsMFN","CUR") gt EPS) OR (p_trqBilat(RMTP,RMTP1,XXX,"TsPref","CUR") gt eps))
                       $ (p_trqBilat(RMTP,RMTP1,XXX,"TsMFN","CUR") ne p_trqBilat(RMTP,RMTP1,XXX,"TsPref","CUR"))
                       $ (DATA(RMTP,"TriggerP",XXX,"CUR") le eps) ) )
          or ( (p_trqGlobl(RMTP,XXX,"TrqNT","CUR") gt eps) $ (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") NE 1.E+10)
              $ (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") NE prohibitive)
              $ (NOT p_doubleZero(RMTP,RMTP1,XXX,"CUR")) $ (DATA(RMTP,"TriggerP",XXX,"CUR") le eps)
              $ ( (p_trqGlobl(RMTP,XXX,"TsMFN","CUR") gt eps)  OR (p_trqGlobl(RMTP,XXX,"TsPref","CUR") gt eps )))
        )
               $ (not Sameas(RMTP,RMTP1)) $ (p_tradeFlows(RMTP,RMTP1,XXX,"CUR") or p_arm2Commit(RMTP,RMTP1,xxx))) ..
           v_tarSpec(RMTP,RMTP1,XXX)
        /(   MAX(p_trqBilat(RMTP,RMTP1,XXX,"TsMFN","CUR"),p_trqBilat(RMTP,RMTP1,XXX,"TsPref","CUR"))
           + MAX(p_trqGlobl(RMTP,XXX,"TsMFN","CUR"),p_trqGlobl(RMTP,XXX,"TsPref","CUR")))
        =E=
       (
      + (    ncpcm(   v_tarSpec(RMTP,"RW",XXX),
                      p_trqBilat(RMTP,RMTP1,XXX,"TsPref","CUR")
                    + (  p_trqBilat(RMTP,RMTP1,XXX,"TsMFN","CUR") - p_trqBilat(RMTP,RMTP1,XXX,"TsPref","CUR"))
                       * v_trqSigmoidFunc(RMTP,RMTP1,XXX),max(1.E-5,1.E-7*ABS( p_trqBilat(RMTP,RMTP1,XXX,"TsMFN","CUR")
                                                                             - p_trqBilat(RMTP,RMTP1,XXX,"TsPref","CUR")))))
                                       $ (     (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") gt eps)
                                             $ (p_trqBilat(RMTP,RMTP1,XXX,"PrefTrigPrice","CUR") le EPS)
                                             $ (p_trqGlobl(RMTP,XXX,"TrqNt","CUR") gt eps)
                                             $ ( (p_trqGlobl(RMTP,XXX,"TsPref","CUR") gt eps) or  (p_trqGlobl(RMTP,XXX,"TsMFN","CUR") gt eps)))
      + (  p_trqBilat(RMTP,RMTP1,XXX,"TsPref","CUR")
            + (  p_trqBilat(RMTP,RMTP1,XXX,"TsMFN","CUR") - p_trqBilat(RMTP,RMTP1,XXX,"TsPref","CUR"))
                   * v_trqSigmoidFunc(RMTP,RMTP1,XXX))
                                       $ (     (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") gt eps)
                                             $ (p_trqBilat(RMTP,RMTP1,XXX,"PrefTrigPrice","CUR") le EPS)
                                             $ (       (p_trqGlobl(RMTP,XXX,"TrqNt","CUR") le eps)
                                                   or  ( (p_trqGlobl(RMTP,XXX,"TsPref","CUR") le eps)
                                                       $ (p_trqGlobl(RMTP,XXX,"TsMFN","CUR") le eps))))
      + v_tarSpec(RMTP,"RW",XXX) $ ( (p_trqGlobl(RMTP,XXX,"TrqNt","CUR") gt eps)
                                   $ (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") le eps))
        )
        /(   MAX(p_trqBilat(RMTP,RMTP1,XXX,"TsMFN","CUR"),p_trqBilat(RMTP,RMTP1,XXX,"TsPref","CUR"))
           + MAX(p_trqGlobl(RMTP,XXX,"TsMFN","CUR"),p_trqGlobl(RMTP,XXX,"TsPref","CUR")))
      ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/border.py](#m-capri-mod-market-equations-market-model-border-py)).

<a id="e76"></a>
## prefTriggerPrice_ (l. 3369-3394)

CAPRI-MOD: `capri_mod/market/equations/market_model/border.py`, `prefTriggerPrice_`: prefTriggerPrice_(RMTP, RMTP1, XXX) (l. 3369-3394): the entry price under a quota with a preferential trigger price, pref + (trig - pref) s. Elementwise.

```gams
prefTriggerPrice_(RMTP,RMTP1,XXX) $ ( ((v_tarSpec.LO(RMTP,RMTP1,XXX) NE v_tarSpec.up(RMTP,RMTP1,XXX)) or p_trim) $
       (       ( (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") GT eps) $ (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") NE 1.E+10))
              $  (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") NE prohibitive)
              $  (p_trqBilat(RMTP,RMTP1,XXX,"PrefTrigPrice","CUR") gt EPS))
               $ (not Sameas(RMTP,RMTP1)) $ (p_tradeFlows(RMTP,RMTP1,XXX,"CUR") or p_arm2Commit(RMTP,RMTP1,xxx))) ..
           v_entryPrice(RMTP,RMTP1,XXX)
        /  p_trqBilat(RMTP,RMTP1,XXX,"PrefTrigPrice","CUR")
        =E=
        [  p_trqBilat(RMTP,RMTP1,XXX,"PrefTrigPrice","CUR")
          + (DATA(RMTP,"TriggerP",XXX,"CUR")  - p_trqBilat(RMTP,RMTP1,XXX,"PrefTrigPrice","CUR"))
             * v_trqSigmoidFunc(RMTP,RMTP1,XXX) ]
        /  p_trqBilat(RMTP,RMTP1,XXX,"PrefTrigPrice","CUR")
      ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/border.py](#m-capri-mod-market-equations-market-model-border-py)).

<a id="e77"></a>
## tarSpecW_ (l. 3399-3412)

CAPRI-MOD: `capri_mod/market/equations/market_model/border.py`, `tarSpecW_`: tarSpecW_(RMTP, "Rw", XXX) (l. 3399-3412), a global quota's specific rate: ts_pref + dts s. Elementwise.

```gams
tarSpecW_(RMTP,"Rw",XXX) $ (  (p_trqGlobl(RMTP,XXX,"TrqNt","CUR")   gt eps)
                          $   (p_trqGlobl(RMTP,XXX,"TsPref","CUR")  lt p_trqGlobl(RMTP,XXX,"TsMFN","CUR"))
                          $   (   (p_trqGlobl(RMTP,XXX,"TsPref","CUR")  gt eps)
                               or (p_trqGlobl(RMTP,XXX,"TsMFN","CUR")   gt eps)) ) ..
       v_tarSpec(RMTP,"RW",XXX)/(p_trqGlobl(RMTP,XXX,"TsMFN","CUR")+p_trqGlobl(RMTP,XXX,"TsPref","CUR")) =E=
         ( p_trqGlobl(RMTP,XXX,"TsPref","CUR")
           + (   p_trqGlobl(RMTP,XXX,"TsMFN","CUR")
                -p_trqGlobl(RMTP,XXX,"TsPref","CUR"))
              * sigmoid( p_trqSigmoidSlope(RMTP,XXX)/p_trqGlobl(RMTP,XXX,"TrqNT","CUR")
                       * (v_TRQImports(RMTP,XXX)- p_trqGlobl(RMTP,XXX,"TrqNT","CUR")*0.97)))
                       /(p_trqGlobl(RMTP,XXX,"TsMFN","CUR")+p_trqGlobl(RMTP,XXX,"TsPref","CUR"));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/border.py](#m-capri-mod-market-equations-market-model-border-py)).

<a id="e78"></a>
## tarAdval_ (l. 3417-3470)

CAPRI-MOD: `capri_mod/market/equations/market_model/border.py`, `tarAdVal_`: tarAdVal_(RMTP, RMTP1, XXX) (l. 3417-3470), a bilateral quota's ad valorem rate (points): ta_pref + dta s, dta the out-of-quota rate less the preferential one. Elementwise.

```gams
tarAdval_(RMTP,RMTP1,XXX) $ (  ((v_tarAdval.LO(RMTP,RMTP1,XXX) NE v_tarAdval.up(RMTP,RMTP1,XXX)) or p_trim)
                           $   (( ( (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") GT eps) $ (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") NE 1.E+10))
                                $ (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") NE prohibitive)
                                $ ( ((p_trqBilat(RMTP,RMTP1,XXX,"TaMFN","CUR") gt eps) OR (p_trqBilat(RMTP,RMTP1,XXX,"TaPref","CUR") gt eps))
                                   $ (p_trqBilat(RMTP,RMTP1,XXX,"TaMFN","CUR") ne p_trqBilat(RMTP,RMTP1,XXX,"TaPref","CUR")) )
                                $ ( not (p_trqBilat(RMTP,RMTP1,XXX,"PrefTrigPrice","CUR") gt EPS)) )
                             or ( (p_trqGlobl(RMTP,XXX,"TrqNT","CUR") gt eps) $ (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") NE 1.E+10)
                                 $ (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") NE prohibitive)
                                 $ (NOT p_doubleZero(RMTP,RMTP1,XXX,"CUR"))
                                 $ ( (p_trqGlobl(RMTP,XXX,"TaMFN","CUR") gt eps)    OR (p_trqGlobl(RMTP,XXX,"TaPref","CUR") gt eps))    ))
                           $   (not Sameas(RMTP,RMTP1)) $ (p_tradeFlows(RMTP,RMTP1,XXX,"CUR") or p_arm2Commit(RMTP,RMTP1,xxx))) ..
        v_tarAdval(RMTP,RMTP1,XXX)/100 =E=
        ((    ncpcm( v_tarAdVal(RMTP,"RW",XXX),
             p_trqBilat(RMTP,RMTP1,XXX,"TaPref","CUR")
          + (p_trqBilat(RMTP,RMTP1,XXX,"TaMFN","CUR")-p_trqBilat(RMTP,RMTP1,XXX,"TaPref","CUR"))
              * v_trqSigmoidFunc(RMTP,RMTP1,XXX),max(1.E-2,1.E-3*abs(p_trqBilat(RMTP,RMTP1,XXX,"TaMFN","CUR")
                                                                    -p_trqBilat(RMTP,RMTP1,XXX,"TaPref","CUR")))))
                       $ (   (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") gt eps)
                           $ (p_trqGlobl(RMTP,XXX,"TrqNt","CUR") gt eps)
                           $ ( (p_trqGlobl(RMTP,XXX,"TaPref","CUR") gt eps) or  (p_trqGlobl(RMTP,XXX,"TaMFN","CUR") gt eps)))
      + (
             p_trqBilat(RMTP,RMTP1,XXX,"TaPref","CUR")
          + (p_trqBilat(RMTP,RMTP1,XXX,"TaMFN","CUR")-p_trqBilat(RMTP,RMTP1,XXX,"TaPref","CUR"))
              * v_trqSigmoidFunc(RMTP,RMTP1,XXX))
                     $  (    (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") gt eps)
                          $  (    (p_trqGlobl(RMTP,XXX,"TrqNt","CUR") le eps)
                              or  ( (p_trqGlobl(RMTP,XXX,"TaPref","CUR") le eps) $ (p_trqGlobl(RMTP,XXX,"TaMFN","CUR") le eps))))
      + v_tarAdval(RMTP,"RW",XXX) $ ( (p_trqGlobl(RMTP,XXX,"TrqNt","CUR") gt eps) $ (p_trqBilat(RMTP,RMTP1,XXX,"TrqNT","CUR") le eps)))/100
       ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/border.py](#m-capri-mod-market-equations-market-model-border-py)).

<a id="e79"></a>
## tarAdValW_ (l. 3475-3487)

CAPRI-MOD: `capri_mod/market/equations/market_model/border.py`, `tarAdValW_`: tarAdValW_(RMTP, "Rw", XXX) (l. 3475-3487), a global quota's ad valorem rate: ta_pref + dta s. Elementwise.

```gams
tarAdValW_(RMTP,"Rw",XXX) $ (  (p_trqGlobl(RMTP,XXX,"TrqNt","CUR") gt eps)
                             $ (p_trqGlobl(RMTP,XXX,"TaPref","CUR")  lt p_trqGlobl(RMTP,XXX,"TaMFN","CUR"))
                             $ ((p_trqGlobl(RMTP,XXX,"TaPref","CUR") gt eps) or (p_trqGlobl(RMTP,XXX,"TaMFN","CUR") gt eps)) ) ..
       v_tarAdval(RMTP,"RW",XXX)/(p_trqGlobl(RMTP,XXX,"TaMFN","CUR")+p_trqGlobl(RMTP,XXX,"TaPref","CUR"))
           =E=
        (p_trqGlobl(RMTP,XXX,"TaPref","CUR")
          + (p_trqGlobl(RMTP,XXX,"TaMFN","CUR")-p_trqGlobl(RMTP,XXX,"TaPref","CUR"))
               * sigmoid(  p_trqSigmoidSlope(RMTP,XXX)*(v_TRQImports(RMTP,XXX)
                         - p_trqGlobl(RMTP,XXX,"TrqNT","CUR")*0.97)/p_trqGlobl(RMTP,XXX,"TrqNT","CUR")))
                           /(p_trqGlobl(RMTP,XXX,"TaMFN","CUR")+p_trqGlobl(RMTP,XXX,"TaPref","CUR"));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/border.py](#m-capri-mod-market-equations-market-model-border-py)).

## The modules' departures

The departures the modules' docstrings state for their blocks, for the entries above that state none of their own.

<a id="m-capri-mod-market-equations-cal-armington-py"></a>
### capri_mod/market/equations/cal_armington.py

Departures from CAPRI: the calibration point the model's (its base supply closes the flows: domestic sales absorb the difference between the model's production and CAPRI's, bilateral.py calibrate); the Armington price at it by value, CAPRI's arm1Price_ (market_model.gms l. 2921-2931, the calibration's form), where CAPRI's sim_ini carries its DATA arm1P; the modified Armington system's calibration (pv_theta, v_gammaCES, l. 82-89 on) off.

<a id="m-capri-mod-market-equations-market-model-armington-py"></a>
### capri_mod/market/equations/market_model/armington.py

Departures from CAPRI: the rows unscaled; the modified Armington terms (v_gammaCES, pv_theta, p_arm2Commit) are 1 and 0 in the step (modArmington off: arm/cal_armington.gms l. 82-90 fixes them and exits, p_arm2Commit = 0 at market_model.gms l. 225), so importShares_ is the standard CES share and HicksNeutral_ and tradeFlowFudge_ are empty; the import prices floored at 1e-9 (the callers'); SupBalM_ without the intervention stock change and the C-sugar term (M5; CSugarPrice_ empty in the step). ArmBal1_ (the use as the sum of human consumption, feed, processing and biofuel processing) is the use side's sum (capri_mod/market/demand.py, use_ad.py).

<a id="m-capri-mod-market-equations-market-model-biofuels-py"></a>
### capri_mod/market/equations/market_model/biofuels.py

Departures from CAPRI: the rows unscaled; SIGMOID's argument clipped to [-500, 500] (exp's overflow); the floors max(0, .) and max(1e-6, .) the model's; the consumer price written apart from prices.py's CPri_ (cpri + arm1p (ra - 1), the factors in the other order: the same value; biofuel_ad.py demand_function, floored at 1e-6); the biofuels' non-fuel processing a third form of ProcNQ_'s own term (biofuel_ad.py proc_function); total fuel use and the fossil prices fixed.

<a id="m-capri-mod-market-equations-market-model-border-py"></a>
### capri_mod/market/equations/market_model/border.py

Departures from CAPRI: the rows unscaled; the sigmoid's argument slope (f - 0.97) with f = fill / Q (CAPRI's slope / Q (fill - 0.97 Q), equal in exact arithmetic) clipped at +-60 against exp's overflow; the rates in shift form (the change from their base value added to the import price at the base flows); the ad valorem rate's base the exporter's market price plus the transport cost (impPrice_); the quotas solved by bisection on sigma in the default solve (bilateral.py trq_solve; CAPRI's simultaneous solve; the assembled system has them as equations); the levy replaces the specific tariff of its flow (border_spec); the trigger price the entry price's divisor where it is positive (1 otherwise). TRQImports_ is written as the sums of its callers (bilateral.py trq_global_imports, NumPy; trade_system_ad.py, CasADi). The quotas' diagnostics (bilateral.py trq_arguments, trq_equation_gap) write the sigmoid once more.

<a id="m-capri-mod-market-equations-market-model-dairy-py"></a>
### capri_mod/market/equations/market_model/dairy.py

Departures from CAPRI: the netput linear in z (CAPRI's NQ netput is linear in its normalised prices; the margins' change is linear in the price ratios) and solved with the raw milk, fat and protein prices as the unknowns (Newton steps, one where no output is near 0); the rows unscaled; the processing change of the products (ProcNQ_, audit M9) enters the fat and protein rows. ProdFudge_ applies to every product's output whose change is not exactly 0, where CAPRI applies it once arm/widen_bounds.gms has lowered the output's lower bound to 0 or below (after a solve in which the bound was binding). The block writes ProdFudge_ less its value at the calibration point plus Q0 (ProdFudge_smooth), so the output is Q0 + G z exactly (in double precision) above about 34 z, z = 0.01 min(1000, Q0), within a relative 1e-10 above 20 z and 5e-6 above 10 z, and floored near 0 where CAPRI's bound would bind (at 0 where CAPRI's is at 1e-11 kt); whether CAPRI's bound binds first at a positive level (its start bounds) is not modelled.

<a id="m-capri-mod-market-equations-market-model-demand-py"></a>
### capri_mod/market/equations/market_model/demand.py

Departures from CAPRI: CAPRI divides each row by its value at the calibration point (the equations' own comments: "only for scaling purposes", "to bring the equation around unity"), and GLDemandGS_ by 10,000; the model writes the rows unscaled, the same solution. The parameters are CAPRI's 2030 calibration with the commitments re-fitted to the model's base use (DemandMixin._gl_refit, CAPRI's arm/recalibrate_commitments.gms: the calibration block, C). The functions take CasADi expressions (the block's SX graph).

<a id="m-capri-mod-market-equations-market-model-feed-py"></a>
### capri_mod/market/equations/market_model/feed.py

Departures from CAPRI: the rows unscaled; the bulk's price and shares in ratios to CAPRI's calibration point (CAPRI normalises by the products' average Armington price + 1); feedBlk_'s level is the supply models' bulk (its constant p_feedBlkCnst at their view, the market solve's response on top, audit M4), the product prices' cross terms left out where a price is missing (w = 0); FeedNQ_'s Hessian on the price ratios (CAPRI's on the prices normalised by INPE's, less the feed subsidy FSEi); FeedBal_'s production side ProdNQ_'s terms (M3) in the same linear form.

<a id="m-capri-mod-market-equations-market-model-fudging-py"></a>
### capri_mod/market/equations/market_model/fudging.py

Departures from CAPRI: the row unscaled (CAPRI divides both sides by |DATA Prod| + 0.1); CAPRI generates the row where the cell's lower bound is at or below 0 (after a widening of the bounds), the model by the cell's mode (capri_mod/market/market_chain.py _fudge_modes). The processing's ProcFudge_ of the market's CasADi blocks (processing.py ProcFudge_) writes the same smooth max in another arrangement, which rounds differently: the two forms are kept, each where it is.

<a id="m-capri-mod-market-equations-market-model-land-py"></a>
### capri_mod/market/equations/market_model/land.py

Departures from CAPRI: the rows unscaled; the land supply in LandSupplyMNL_'s symmetric form, with the exponents shifted by their largest (CasADi's mmax, NumPy's max): CAPRI's scenario step takes the asymmetric form instead (p_useSymmetricMNL = 0 outside the baseline, l. 216-218; NumeraireLand_ and LandSupplyRatio_, l. 1758-1790, the numeraire the land type with the largest exponent at the start values, arm/set_start_val.gms l. 617-621), equal in exact arithmetic where the commitment term DATA LEVL_1 is 0 (to confirm on the step's data); the rents' change is the land's producer price change (rentFromProdpriceLand_'s PSEd a constant) less the GLUC cost per ha under a price on the market regions' GLUC (lulucf_market; capri_mod/market/lulucf.py, 0 without one, as in CAPRI's step); the land-use change a report, the duals' common shift fixed by the first initial class's lambda at 0 (luc.py), v_derivativeOfLogDensSlakMrkt at 0. Not in the model: Yield_, LandAgrFromYld_ and ScaleLandAgr_ (l. 1795-1861, the yields and land use per product, with ProdPriceFudge_), a recursive block: v_yield, v_landAgrTmp and v_landAgr enter no other row of the step (market_model.gms l. 1685-1687, 1869-1872 are in LandAgrFromXX_ and LandAgr_, which supremaMrk switches off); derivativeOfNormalLUC_ and derivativeOfSpikeLUC_ are empty (every transition has a gamma prior, luc.py).

<a id="m-capri-mod-market-equations-market-model-prices-py"></a>
### capri_mod/market/equations/market_model/prices.py

Departures from CAPRI: the rows unscaled; the margins held at CAPRI's calibration point (CPRI0 - ARM1P0); the model floors the consumer price at 5% of CPRI0 (demand_ad.py; not in CAPRI); the modified Armington terms (v_gammaCES, pv_theta) at 1 in the step (armington.py's docstring); impPrice_'s exchange rate factor at 1 (as CAPRI's step, arm/cal_models.gms l. 357-358) and CAPRI's ad valorem tariff on the market price plus the transport cost in a_ij and b_ij (a = fob (1 + ta / 100), b = tc (1 + ta / 100) + ts, tools/build/build_bilateral_market.py l. 161, the flows' averages within a model region); PMrk_'s ratio floored at 1e-3 (the default solve's, bilateral.py; CAPRI's lower bound on the market price); MarketPriceAgg_'s average written in two forms (NumPy in bilateral.py border_spec, CasADi in import_prices_ad.py), which round differently. The biofuels' consumer price (capri_mod/market/biofuel_ad.py) is written apart (the biofuel block, M2).

<a id="m-capri-mod-market-equations-market-model-processing-py"></a>
### capri_mod/market/equations/market_model/processing.py

Departures from CAPRI: the rows unscaled (CAPRI divides by their calibration values + 0.1 or + 1); ProcNQ_'s Hessian terms on the price ratios (CAPRI's on the prices normalised by the INPE price, which the model holds); procYield_'s implicit mass correction solved in closed form (the same solution); ProcFudge_ written as CAPRI's ncpcm (the smooth max) evaluated with NumPy's logaddexp (max(0, u) + log1p(exp(-|u|)), u = -q / z); MaprFeed_ with CAPRI's constant by-product share written as the parents' use ratio (prod / prod0 = sum_c w_c u_c / u0_c, w the parents' base shares).

<a id="m-capri-mod-market-equations-market-model-supply-py"></a>
### capri_mod/market/equations/market_model/supply.py

Departures from CAPRI: the rows unscaled (CAPRI divides by DATA Prod + 0.1, and yaniMarket_ by half the gross flows + 1); ProdNQ_'s Hessian on the price ratios (tools/build/build_noneu_market_supply_nq.py: CAPRI's p_hessNQSupp x (PPRI0 - support) / INPE, INPE's price held), the raw milk's support terms (PSEd, PSEI, AREP) in the milk price ratio; the crude oil cost term (p_oilCostShare x DATA UVAG CRDO PercentageChange) left out: the step sets no oil price change (set only in pol_input/liaise/liaise_scen.gms l. 464-465 and scen/macro_environment/oil_price_50.gms l. 21); the EU's supply-model products by one measured Hessian per EU market region (the sum of its member states'; CAPRI's ProdNQ_ per member state, ProdA_ summing them), the constant re-anchored to the models' latest output at the prices they saw (arm/simu_calibration_to_supply.gms l. 360-368); the floor at 0 the model's (DEP-39; ProdFudge_ in the assembled system). rmsYaniMarket_ (l. 1613-1634) is empty in the step: its set xx_no_ppri_but_rmsYaniMarket_equ is killed at l. 552 and filled only in pol_input/outlook2022/max_factor_levl_.gms l. 46, which the step does not include. The young animals' and raw milk's terms of the products' supply (H_PY dr, the milk prices') and ProdNQ_'s numeric forms in supply.py (_milk_terms, _excluded_milk_resp, _noneu_milk_shift; the K83 units' rows in supply_system_ad.py) stay terms of their callers.
