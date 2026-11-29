# captrd/captrd_policy.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/captrd_policy.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 8 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [73](#e1) | `p_data` | `capri_mod.pipeline.captrd.equations.captrd_policy.p_data_quotas_SUGA_MSnoSugb` | ported |
| [78-82](#e2) | `p_data` | `capri_mod.pipeline.captrd.equations.captrd_policy.p_data_QUTS_SUGB` | ported |
| [97-105](#e3) | `p_dataCopy` | `capri_mod.pipeline.captrd.equations.captrd_policy.p_dataCopy_QUTS_SUGB_share` | ported |
| [109-115](#e4) | `p_dataCopy` | `capri_mod.pipeline.captrd.equations.captrd_policy.p_dataCopy_QUTS_SUGB_grof` | ported |
| [161-164](#e5) | `p_data` | `capri_mod.pipeline.captrd.equations.captrd_policy.p_data_SETR_EU15` | ported |
| [170](#e6) | `p_smallProdShare` | `capri_mod.pipeline.captrd.equations.captrd_policy.p_smallProdShare_fill` | ported |
| [175-181](#e7) | `p_data` | `capri_mod.pipeline.captrd.equations.captrd_policy.p_data_SETR` | ported |
| [186-193](#e8) | `p_data` | `capri_mod.pipeline.captrd.equations.captrd_policy.p_data_SETR_EU12_HR` | ported |

<a id="e1"></a>
## p_data (l. 73)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/captrd_policy.py`, `p_data_quotas_SUGA_MSnoSugb`: p_data(MSnoSugb, quotas, "SUGA", exanteT) without one: near zero (1e-6), the countries not to grow sugar beet in the projection.

```gams
p_data(MSnoSugb,quotas,"SUGA",exanteT) $ ((not p_data(MSnoSugb,quotas,"SUGA",exanteT)) $ msincl(MSnoSugb)) = 1.E-6;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.sugar_beet / set_aside).

<a id="e2"></a>
## p_data (l. 78-82)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/captrd_policy.py`, `p_data_QUTS_SUGB`: p_data(MS, "QUTS", "SUGB", YEARS): the beet quota from the sugar quota, at the base year's ratio, else over the sugar yield (Series over (region, year); the base values each region's).

```gams
p_data(MS,"QUTS","SUGB",YEARS) $ (p_data(MS,"QUTS","SUGA","BASM"))
      = p_data(MS,"QUTS","SUGA",YEARS) * p_data(MS,"QUTS","SUGB","BASM")/p_data(MS,"QUTS","SUGA","BASM");

p_data(MS,"QUTS","SUGB",YEARS) $ ( (not p_data(MS,"QUTS","SUGA","BASM")) $ p_data(MS,"PRCY","SUGA","BASM"))
      = p_data(MS,"QUTS","SUGA",YEARS) /p_data(MS,"PRCY","SUGA","BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.sugar_beet / set_aside).

<a id="e3"></a>
## p_dataCopy (l. 97-105)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/captrd_policy.py`, `p_dataCopy_QUTS_SUGB_share`: p_dataCopy(runr, "QUTS", "SUGB", YEARS): a NUTS 2 region's beet quota, its share of the regions' base quotas of the member state's.

```gams
    p_dataCopy(runr,"QUTS","SUGB",YEARS) $ ( p_dataCopy(MS,"QUTS","SUGB","BASM")
                                            $ p_dataCopy(runr,"QUTS","SUGB","BASM")
                                            $ p_dataCopy(MS,"QUTS","SUGB",YEARS))
     =
*
*      --- share of region on allocated quotas in base year
     p_dataCopy(runr,"QUTS","SUGB","BASM")  / SUM(runr1, p_dataCopy(runr1,"QUTS","SUGB","BASM"))
*      --- times MS quota in current year
              * p_dataCopy(MS,"QUTS","SUGB",YEARS);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.sugar_beet / set_aside).

<a id="e4"></a>
## p_dataCopy (l. 109-115)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/captrd_policy.py`, `p_dataCopy_QUTS_SUGB_grof`: p_dataCopy(runr, "QUTS", "SUGB", YEARS) of a region without a base quota: the member state's at the region's share of the base beet production.

```gams
    p_dataCopy(runr,"QUTS","SUGB",YEARS)  $ ( p_dataCopy(MS,"QUTS","SUGB",YEARS)
                                             $ (not p_dataCopy(runr,"QUTS","SUGB","BASM"))
                                             $ p_dataCopy(MS,"GROF","SUGB","BASM"))
*     --- MS quota in current year
      = p_dataCopy(MS,"QUTS","SUGB",YEARS)
*     --- regional share on production in base year
        * p_dataCopy(runr,"GROF","SUGB","BASM")/p_dataCopy(MS,"GROF","SUGB","BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.sugar_beet / set_aside).

<a id="e5"></a>
## p_data (l. 161-164)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/captrd_policy.py`, `p_data_SETR_EU15`: p_data(CurEUWestAgg, GRCU, "SETR", BASY / ExAnte): the EU-15's set-aside rate, 10% in the base year and the ex-ante years, none in the ex-ante years after 2007.

```gams
    p_data(CurEUWestAgg,GRCU,"SETR",BASY)     = 10;
    p_data(CurEUWestAgg,GRCU,"SETR",ExAnte)   = 10;
*pw But this deletion contradict the comment??
    p_data(CurEUWestAgg,GRCU,"SETR",YEARS) $ ((CALYEA(YEARS) GT CALYEA("2007")) AND ExAnte(YEARS)) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.sugar_beet / set_aside).

<a id="e6"></a>
## p_smallProdShare (l. 170)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/captrd_policy.py`, `p_smallProdShare_fill`: p_smallProdShare(exante, MS) without one: 2009's.

```gams
p_smallProdShare(exante,MS) $ (NOT p_smallProdShare(exante,MS)) = p_smallProdShare("2009",MS);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.sugar_beet / set_aside).

<a id="e7"></a>
## p_data (l. 175-181)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/captrd_policy.py`, `p_data_SETR`: p_data(Rest, GRCU, "SETR", exAnte): the regions' rate, the EU-15's of the year scaled by their member states' small producers' shares (exempt from set-aside) and base rates, at most the EU-15's.

```gams
p_data(Rest,GRCU,"SETR",exAnte) $ (p_data("EU015000",GRCU,"SETR",exAnte) $ p_data(Rest,GRCU,"SETR","BASM"))
   = MIN(p_data("EU015000",GRCU,"SETR",exAnte),

        p_data("EU015000",GRCU,"SETR",exAnte) * SUM( (MAP_RR(MS,Rest),BASY), (1. - MIN(p_smallProdShare(BASY, MS),p_smallProdShare(exAnte,MS))))

           * SUM( MAP_RR(MS,Rest), p_data(MS,GRCU,"SETR","BASM"))
             / SUM( BASY, p_data("EU015000",GRCU,"SETR",BASY) * SUM(MAP_RR(MS,Rest), (1. - p_smallProdShare(BASY,MS)))));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.sugar_beet / set_aside).

<a id="e8"></a>
## p_data (l. 186-193)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/captrd_policy.py`, `p_data_SETR_EU12_HR`: p_data(., GRCU, "SETR", exAnte) of the EU-12 (after 2007), Croatia (after 2012) and their members and regions: none (the EU-12's rate, zero).

```gams
    p_data("EU015000","CERE","SETR",YEARS) $ ((CALYEA(YEARS) GT CALYEA("2007")) $ ExAnte(YEARS)) = 0;
    p_data("EU012000","CERE","SETR",YEARS) $ ((CALYEA(YEARS) GT CALYEA("2007")) $ ExAnte(YEARS)) = 0;
*   set countries entering the EU after 2007 explicit to zero
    p_data("HR000000","CERE","SETR",YEARS) $ ((CALYEA(YEARS) GT CALYEA("2012")) $ ExAnte(YEARS)) = 0;
    p_data("HR000000",GRCU,"SETR",YEARS)   $ ((CALYEA(YEARS) GT CALYEA("2012")) $ ExAnte(YEARS)) = 0;

    p_data(MS,GRCU,"SETR",ExAnte) $ MAP_RR("EU012000",MS) = p_data("EU012000","CERE","SETR",exAnte);
    p_data(Rest,GRCU,"SETR",ExAnte) $ SUM(MAP_RR(MS,Rest) $ MAP_RR("EU012000",MS),1) = p_data("EU012000","CERE","SETR",exAnte);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.sugar_beet / set_aside).
