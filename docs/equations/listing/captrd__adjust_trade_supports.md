# captrd/adjust_trade_supports.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/adjust_trade_supports.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 11 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [29-45](#e1) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_trade_supports.P_Result_NTRD_Support` | ported |
| [134](#e2) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_trade_supports.P_Result_trade_series` | ported |
| [135](#e3) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_trade_supports.P_Result_trade_series` | ported |
| [136-139](#e4) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_trade_supports.P_Result_NTRD_series` | ported |
| [142-147](#e5) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_trade_supports.P_Result_IMPT_Support` | ported |
| [150-155](#e6) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_trade_supports.P_Result_EXPT_Support` | ported |
| [157-158](#e7) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_trade_supports.P_Result_trade_series_reset` | ported |
| [161-165](#e8) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_trade_supports.P_Result_IMPT_series` | ported |
| [168-172](#e9) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_trade_supports.P_Result_EXPT_series` | ported |
| [174](#e10) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_trade_supports.P_Result_trade_Support` | ported |
| [175](#e11) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_trade_supports.P_Result_trade_Support` | ported |

<a id="e1"></a>
## P_Result (l. 29-45)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_trade_supports.py`, `P_Result_NTRD_Support`: P_Result(MS, "NTRD", S_RowsEst, ExAnte, "Support"): production (GROF, else MAPR) less DOMM where DOMM has an expert but none of its positions has, else less the positions' supports.

```gams
    P_Result(MS,"NTRD",S_RowsEst,ExAnte,"Support")
*            -- Kicks out COMI, for example:
      $ (  (P_Result(MS,"IMPT",S_RowsEst,ExAnte,"Support") or P_Result(MS,"EXPT",S_RowsEst,ExAnte,"Support"))
         $ (P_Result(MS,"GROF",S_RowsEst,ExAnte,"Support") or P_Result(MS,"MAPR",S_RowsEst,ExAnte,"Support") or P_Result(MS,"IMPT",S_RowsEst,ExAnte,"Support")))
    =  P_Result(MS,"GROF",S_RowsEst,ExAnte,"Support")
     + P_Result(MS,"MAPR",S_RowsEst,ExAnte,"Support") $ (NOT P_Result(MS,"GROF",S_RowsEst,ExAnte,"Support"))
     - P_Result(MS,"DOMM",S_RowsEst,ExAnte,"Support")
*            -- If there are DGAgri supports for total demand but no DGAgri (or Expert) info
*               for DOMPOS define NTRD as Prd-DOMM. Otherwise the default trend supports
*               for DOMPOS may dominate the DGAgri info on DOMM indirectly via the support for NTRD
             $ (   (NOT SUM(DOMPOS,   P_Result(MS,DOMPOS,S_RowsEst,ExAnte,"Expert")))
                $  P_Result(MS,"DOMM",S_RowsEst,ExAnte,"Expert"))
     - SUM(DOMPOS, P_Result(MS,DOMPOS,S_RowsEst,ExAnte,"Support"))
*            -- If there are no DGAgri supports for total demand or if there is more precise info
*               use the DOMPOS assigned above or already assigned in define_stats_and_supports
             $ (    SUM(DOMPOS,   P_Result(MS,DOMPOS,S_RowsEst,ExAnte,"Expert"))
                or  (NOT  P_Result(MS,"DOMM",S_RowsEst,ExAnte,"Expert")));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.adjust_trade).

<a id="e2"></a>
## P_Result (l. 134)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_trade_supports.py`, `P_Result_trade_series`: P_Result(MS, "IMPT" / "EXPT", S_RowsEst, ExAnte, "series"): the supports before the correction.

```gams
P_Result(MS,"IMPT",S_RowsEst,ExAnte,"series") = P_Result(MS,"IMPT",S_RowsEst,ExAnte,"Support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.adjust_trade).

<a id="e3"></a>
## P_Result (l. 135)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_trade_supports.py`, `P_Result_trade_series`: P_Result(MS, "IMPT" / "EXPT", S_RowsEst, ExAnte, "series"): the supports before the correction.

```gams
P_Result(MS,"EXPT",S_RowsEst,ExAnte,"series") = P_Result(MS,"EXPT",S_RowsEst,ExAnte,"Support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.adjust_trade).

<a id="e4"></a>
## P_Result (l. 136-139)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_trade_supports.py`, `P_Result_NTRD_series`: P_Result(MS, "NTRD", S_RowsEst, ExAnte, "series"): the old implied NTRD, EXPT - IMPT.

```gams
P_Result(MS,"NTRD",S_RowsEst,ExAnte,"series")
$ (  P_Result(MS,"NTRD",S_RowsEst,ExAnte,"support")
  $ (P_Result(MS,"IMPT",S_RowsEst,ExAnte,"series") or P_Result(MS,"EXPT",S_RowsEst,ExAnte,"series")))
  = (P_Result(MS,"EXPT",S_RowsEst,ExAnte,"series")-P_Result(MS,"IMPT",S_RowsEst,ExAnte,"series") );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.adjust_trade).

<a id="e5"></a>
## P_Result (l. 142-147)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_trade_supports.py`, `P_Result_IMPT_Support`: P_Result(MS, "IMPT", S_RowsEst, ExAnte, "Support"): the NTRD change relative to gross trade subtracted from the old import support (potentially negative).

```gams
    P_Result(MS,"IMPT",S_RowsEst,ExAnte,"Support") $ ((   P_Result(MS,"EXPT",S_RowsEst,ExAnte,"series")
                                                        + P_Result(MS,"IMPT",S_RowsEst,ExAnte,"series")) GT 1.E-6)
     = P_Result(MS,"IMPT",S_RowsEst,ExAnte,"series")
*           -- Change relative to total gross trade is substracted from old import support
     * (1. -(P_Result(MS,"NTRD",S_RowsEst,ExAnte,"Support") - P_Result(MS,"NTRD",S_RowsEst,ExAnte,"series") )
           /(P_Result(MS,"EXPT",S_RowsEst,ExAnte,"series") + P_Result(MS,"IMPT",S_RowsEst,ExAnte,"series") ) );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.adjust_trade).

<a id="e6"></a>
## P_Result (l. 150-155)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_trade_supports.py`, `P_Result_EXPT_Support`: P_Result(MS, "EXPT", S_RowsEst, ExAnte, "Support"): the NTRD change relative to gross trade added to the old export support (potentially negative).

```gams
    P_Result(MS,"EXPT",S_RowsEst,ExAnte,"Support") $ ((   P_Result(MS,"EXPT",S_RowsEst,ExAnte,"series")
                                                        + P_Result(MS,"IMPT",S_RowsEst,ExAnte,"series")) GT 1.E-6)
     = P_Result(MS,"EXPT",S_RowsEst,ExAnte,"series")
*           -- Change relative to total gross trade is added to old export support
     * (1. +(P_Result(MS,"NTRD",S_RowsEst,ExAnte,"Support") - P_Result(MS,"NTRD",S_RowsEst,ExAnte,"series") )
           /(P_Result(MS,"EXPT",S_RowsEst,ExAnte,"series") + P_Result(MS,"IMPT",S_RowsEst,ExAnte,"series") ) );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.adjust_trade).

<a id="e7"></a>
## P_Result (l. 157-158)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_trade_supports.py`, `P_Result_trade_series_reset`: P_Result(MS, "IMPT" / "EXPT", S_RowsEst, ExAnte, "series"): emptied before the estimates.

```gams
P_Result(MS,"IMPT",S_RowsEst,ExAnte,"series") = 0;
P_Result(MS,"EXPT",S_RowsEst,ExAnte,"series") = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.adjust_trade).

<a id="e8"></a>
## P_Result (l. 161-165)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_trade_supports.py`, `P_Result_IMPT_series`: P_Result(MS, "IMPT", S_RowsEst, ExAnte, "series"): the import estimate, at least 1E-6 BASM, increased by any negative exports.

```gams
P_Result(MS,"IMPT",S_RowsEst,ExAnte,"series") $ (  P_Result(MS,"NTRD",S_RowsEst,ExAnte,"series")
                                                or P_Result(MS,"IMPT",S_RowsEst,ExAnte,"Support")
                                                or P_Result(MS,"EXPT",S_RowsEst,ExAnte,"Support") )
 = MAX(1.E-6*P_Result(MS,"IMPT",S_RowsEst,ExAnte,"BASM"),P_Result(MS,"IMPT",S_RowsEst,ExAnte,"Support"))
 + MAX(0.,-P_Result(MS,"EXPT",S_RowsEst,ExAnte,"Support"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.adjust_trade).

<a id="e9"></a>
## P_Result (l. 168-172)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_trade_supports.py`, `P_Result_EXPT_series`: P_Result(MS, "EXPT", S_RowsEst, ExAnte, "series"): the export estimate, at least 1E-6 BASM, increased by any negative imports.

```gams
P_Result(MS,"EXPT",S_RowsEst,ExAnte,"series") $ (  P_Result(MS,"NTRD",S_RowsEst,ExAnte,"series")
                                                or P_Result(MS,"IMPT",S_RowsEst,ExAnte,"Support")
                                                or P_Result(MS,"EXPT",S_RowsEst,ExAnte,"Support") )
 = MAX(1.E-6*P_Result(MS,"EXPT",S_RowsEst,ExAnte,"BASM"),P_Result(MS,"EXPT",S_RowsEst,ExAnte,"Support"))
 + MAX(0.,-P_Result(MS,"IMPT",S_RowsEst,ExAnte,"Support"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.adjust_trade).

<a id="e10"></a>
## P_Result (l. 174)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_trade_supports.py`, `P_Result_trade_Support`: P_Result(MS, "IMPT" / "EXPT", S_RowsEst, ExAnte, "Support"): the estimates.

```gams
P_Result(MS,"IMPT",S_RowsEst,ExAnte,"Support") =  P_Result(MS,"IMPT",S_RowsEst,ExAnte,"series");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.adjust_trade).

<a id="e11"></a>
## P_Result (l. 175)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_trade_supports.py`, `P_Result_trade_Support`: P_Result(MS, "IMPT" / "EXPT", S_RowsEst, ExAnte, "Support"): the estimates.

```gams
P_Result(MS,"EXPT",S_RowsEst,ExAnte,"Support") =  P_Result(MS,"EXPT",S_RowsEst,ExAnte,"series");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.adjust_trade).
