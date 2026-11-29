# arm/set_prices.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/arm/set_prices.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 7 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [44-47](#e1) | `DATA` | `capri_mod.market.equations.set_prices.DATA_UVAG_MARR_Y` | ported |
| [44-47](#e2) | `DATA` | `capri_mod.market.equations.set_prices.DATA_UVAG_Y` | departure |
| [59-61](#e3) | `DATA` | `capri_mod.market.equations.set_prices.DATA_UVAG_DWHE` | ported |
| [59-61](#e4) | `DATA` | `capri_mod.market.equations.set_prices.DATA_UVAG_DWHE_Y` | ported |
| [81-84](#e5) | `DATA` | `capri_mod.market.equations.set_prices.DATA_UVAG_PARI_Y` | ported |
| [88-89](#e6) | `DATA` | `capri_mod.market.equations.set_prices.DATA_UVAG_OLIV_Y` | ported |
| [376-377](#e7) | `DATA` | `capri_mod.market.equations.set_prices.DATA_UVAG_FEED_TRD_Y` | not stated |

<a id="e1"></a>
## DATA (l. 44-47)

CAPRI-MOD: `capri_mod/market/equations/set_prices.py`, `DATA_UVAG_MARR_Y`: DATA(RMSSUP, "UVAG", MARR, "Y") as a level: an output's unit value of the reference point (%1) moved by its market's producer price change, absolute. Called with %1 = "BAS" in a baseline (arm/prep_market.gms l. 1248-1250), which gives the unit values the baseline's supply calibration works with (supply/cal_pesti.gms among it).

```gams
DATA(RMSSUP,"UVAG",MARR,"Y") $ SUM(CAP_TO_TRD(MARR,XX), DATA(RMSSUP,"Ppri",XX,%1))
  = DATA(RMSSUP,"UVAG",MARR,%1) +
        SUM(CAP_TO_TRD(MARR,XX),
                v_prodPrice.L(RMSSUP,XX)-DATA(RMSSUP,"PPri",XX,%1) $ DATA(RMSSUP,"UVAG",MARR,%1));
```

In CAPRI-MOD's notation: UVAG = UVAG(%1) + P - P(%1), for an output whose market has a price at %1 (None otherwise: the caller keeps its value); without a unit value at %1 the market's price itself (CAPRI's $ binds to the price at %1 only). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e2"></a>
## DATA (l. 44-47)

CAPRI-MOD: `capri_mod/market/equations/set_prices.py`, `DATA_UVAG_Y`: DATA(RMSSUP, "UVAG", MARR, "Y") as a relative change: an output's unit value moves by its market price's absolute change (UVAG + v_prodPrice - PPri), i.e. by the market's relative price change times PPri / UVAG at the trend point (factor; price_transmission_2030.csv, tools/build/build_price_transmission_2030.py); the paddy's and olives' the same through their factors (l. 81-89), the milks' with the PSEI (l. 66-74).

```gams
DATA(RMSSUP,"UVAG",MARR,"Y") $ SUM(CAP_TO_TRD(MARR,XX), DATA(RMSSUP,"Ppri",XX,%1))
  = DATA(RMSSUP,"UVAG",MARR,%1) +
        SUM(CAP_TO_TRD(MARR,XX),
                v_prodPrice.L(RMSSUP,XX)-DATA(RMSSUP,"PPri",XX,%1) $ DATA(RMSSUP,"UVAG",MARR,%1));
```

In CAPRI-MOD's notation: dUVAG / UVAG0 = (dP / P0) (P0 / UVAG0). Departures from CAPRI: in relative changes with the factor at the trend point (the same change); the chickens' and the young animals' inputs (l. 101-109) not covered (the young animals have their own markets).

Departures from CAPRI: in relative changes with the factor at the trend point (the same change); the chickens' and the young animals' inputs (l. 101-109) not covered (the young animals have their own markets).

<a id="e3"></a>
## DATA (l. 59-61)

CAPRI-MOD: `capri_mod/market/equations/set_prices.py`, `DATA_UVAG_DWHE`: DATA(RMSSUP, "UVAG", "DWHE", "Y") as a relative change: durum wheat's unit value moves by half of the wheat aggregate's relative price change (share 0.5); sugar beet's by sugar's (share 1, l. 93-96).

```gams
DATA(RMSSUP,"UVAG","DWHE","Y") $ SUM(CAP_TO_TRD("DWHE",XX), DATA(RMSSUP,"Ppri",XX,%1))
  = DATA(RMSSUP,"UVAG","DWHE",%1) * (1. + 0.5 *
       SUM(CAP_TO_TRD("DWHE",XX), (v_prodPrice.L(RMSSUP,XX)/DATA(RMSSUP,"PPri",XX,%1) -1.) ));
```

In CAPRI-MOD's notation: dUVAG / UVAG0 = s (P / P0 - 1). Departures from CAPRI: none (the shares, model_price_follows.csv, data read: capri_mod/data/definitions.py PRICE_FOLLOWS_SHARE).

Departures from CAPRI: none (the shares, model_price_follows.csv, data read: capri_mod/data/definitions.py PRICE_FOLLOWS_SHARE).

<a id="e4"></a>
## DATA (l. 59-61)

CAPRI-MOD: `capri_mod/market/equations/set_prices.py`, `DATA_UVAG_DWHE_Y`: DATA(RMSSUP, "UVAG", "DWHE", "Y") as a level: durum wheat takes half of the wheat aggregate's relative price change.

```gams
DATA(RMSSUP,"UVAG","DWHE","Y") $ SUM(CAP_TO_TRD("DWHE",XX), DATA(RMSSUP,"Ppri",XX,%1))
  = DATA(RMSSUP,"UVAG","DWHE",%1) * (1. + 0.5 *
       SUM(CAP_TO_TRD("DWHE",XX), (v_prodPrice.L(RMSSUP,XX)/DATA(RMSSUP,"PPri",XX,%1) -1.) ));
```

In CAPRI-MOD's notation: UVAG = UVAG(%1) (1 + 0.5 (P / P(%1) - 1)); None without the market's price at %1. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e5"></a>
## DATA (l. 81-84)

CAPRI-MOD: `capri_mod/market/equations/set_prices.py`, `DATA_UVAG_PARI_Y`: DATA(RMSSUP, "UVAG", "PARI", "Y") as a level: paddy rice follows milled rice, by the milled rice per paddy.

```gams
DATA(RMSSUP,"UVAG","PARI","Y") $ (DATA(RMSSUP,"PPRI","RICE",%1) $ DATA(RMSSUP,"GROF","PARI",%1))
   =  DATA(RMSSUP,"UVAG","PARI",%1)
          + (v_prodPrice.L(RMSSUP,"RICE")-DATA(RMSSUP,"PPri","RICE",%1))
                 * DATA(RMSSUP,"MAPR","RICE",%1)/DATA(RMSSUP,"GROF","PARI",%1);
```

In CAPRI-MOD's notation: UVAG = UVAG(%1) + (P(RICE) - P(RICE, %1)) MAPR(RICE, %1) / GROF(PARI, %1); None without the rice price or the paddy production at %1. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e6"></a>
## DATA (l. 88-89)

CAPRI-MOD: `capri_mod/market/equations/set_prices.py`, `DATA_UVAG_OLIV_Y`: DATA(RMSSUP, "UVAG", "OLIV", "Y") as a level: olives follow olive oil, absolute.

```gams
DATA(RMSSUP,"UVAG","OLIV","Y") $ DATA(RMSSUP,"PPRI","OLIO",%1)
   =  DATA(RMSSUP,"UVAG","OLIV",%1) + (v_prodPrice.L(RMSSUP,"OLIO")-DATA(RMSSUP,"PPri","OLIO",%1));
```

In CAPRI-MOD's notation: UVAG = UVAG(%1) + P(OLIO) - P(OLIO, %1); None without the oil's price at %1. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e7"></a>
## DATA (l. 376-377)

CAPRI-MOD: `capri_mod/market/equations/set_prices.py`, `DATA_UVAG_FEED_TRD_Y`: DATA(RMSSUP, "UVAG", FEED_TRD, "Y"): the bulk's unit value in the simulation, from the trend point's (l. 394-412; %1 = "TRD", the Laspeyres version, laspeyres_uvag on, l. 388).

```gams
  DATA(RMSSUP,"FOOD",FEED_TRD,yTrdBas)
     = SUM(FEED_TO_O(FEED_TRD,MARR), DATA(RMSSUP,"FEDM",MARR,yTrdBas));
  ...
  DATA(RMSSUP,"UVAG",FEED_TRD,"Y") $ ( (DATA(RMSSUP,"FOOD",FEED_TRD,"TRD") GE 0.1)
                                     $ (DATA(RMSSUP,"FOOD",FEED_TRD,"Y") GE 0.1)
  $iftheni.las1 %laspeyres_uvag%==on
                                     $ SUM(FEED_TO_O(FEED_TRD,MARR), DATA(RMSSUP,"ARM1P",MARR,%1)*DATA(RMSSUP,"FEDM",MARR,%1))
  $endif.las1
                                     $ DATA(RMSSUP,"GROF",FEED_TRD,"TRD"))
*
       =   DATA(RMSSUP,"UVAG",FEED_TRD,%1)
*
  $iftheni.las2 %laspeyres_uvag%==on
*
*        --- times Laspeyres index of price changes of ingredients in simulation against %1, using reference situation weights
*
       * [ 1 +   (  SUM(FEED_TO_O(FEED_TRD,MARR), DATA(RMSSUP,"ARM1P",MARR,"Y") * DATA(RMSSUP,"FEDM",MARR,%1))
                 /  SUM(FEED_TO_O(FEED_TRD,MARR), DATA(RMSSUP,"ARM1P",MARR,%1)  * DATA(RMSSUP,"FEDM",MARR,%1)) -1 )
*
*             -- weighted with share of covered ingredients on total in calibration point

               * MIN(1,DATA(RMSSUP,"FOOD",FEED_TRD,"TRD")/DATA(RMSSUP,"GROF",FEED_TRD,"TRD")) ]
```

Departures from CAPRI: not stated in the docstring.
