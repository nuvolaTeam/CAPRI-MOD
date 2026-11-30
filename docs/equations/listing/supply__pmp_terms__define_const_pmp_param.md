# supply/pmp_terms/define_const_pmp_param.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/supply/pmp_terms/define_const_pmp_param.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [104-124](#e1) | `p_pmpFeedInpCoeff` | `capri_mod.supply.equations.define_const_pmp_param.p_pmpFeedInpCoeff_SLOP` | departure |

<a id="e1"></a>
## p_pmpFeedInpCoeff (l. 104-124)

CAPRI-MOD: `capri_mod/supply/equations/define_const_pmp_param.py`, `p_pmpFeedInpCoeff_SLOP`: p_pmpFeedInpCoeff(regions, MAACT, A, FEED, "SLOP"): a feed's PMP slope, its price per kg (at least 10% of the cereals', FCER) over its own-price elasticity times the feeding (arrays over the feeds).

```gams
     p_pmpFeedInpCoeff(%regions%,MAACT,A,FEED,"SLOP") = 0;

     p_pmpFeedInpCoeff(%regions%,MAACT,A,FEED,"SLOP")
       = ( 1./p_assumedOwnPriceFeedElas(%regions%,FEED)
*
*        -- price pro kg product weight, but at least 10% of cereal prices
*
          * SUM(R_RAGG(%regions%,MS),
                 ABS( MAX(0.1*DATA(MS,"UVAG","FCER","Y")/1000,DATA(MS,"UVAG",FEED,"Y")/1000.))
*
*        -- divided by the smaller of 10 % of dry matter, divided by the dry matter content of the feed
*                                     or the actual feeding in kg per year
*
              /MAX(p_animReq(%regions%,MAACT,A,"DRMA")*MIN(0.1,p_dryMatShareFeedSector(MS,FEED))
                                    * (    1 $ v_feedInpCoeff.L(%regions%,MAACT,A,FEED)
                                       + 0.1 $ (NOT v_feedInpCoeff.L(%regions%,MAACT,A,FEED)))
                             *p_animProdDays(%regions%,MAACT,A)/DATA(MS,"DRMA",FEED,"Y"),
                   v_feedInpCoeff.L(%regions%,MAACT,A,FEED)))

         ) $ (     DATA(%regions%,MAACT,"LEVL","Y")*p_technFact(%regions%,MAACT,"LEVL",A)
               AND p_maxFeedShare(%regions%,MAACT,A,FEED));
```

In CAPRI-MOD's notation: s = max(p, 0.1 p_FCER) / (e x). Departures from CAPRI: divided by the feeding itself (CAPRI's max of it and 10% of the dry matter requirement), in the model's units; used only where CAPRI's own calibrated slope is missing (the caller's).

Departures from CAPRI: divided by the feeding itself (CAPRI's max of it and 10% of the dry matter requirement), in the model's units; used only where CAPRI's own calibrated slope is missing (the caller's).
