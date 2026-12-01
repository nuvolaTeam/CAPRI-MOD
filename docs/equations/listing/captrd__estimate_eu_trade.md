# captrd/estimate_eu_trade.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/estimate_eu_trade.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 9 quoted blocks, 2 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [63-66](#e1) | `e_nettrade_` | `capri_mod.pipeline.captrd.equations.estimate_eu_trade.e_nettrade_` | ported |
| [68-76](#e2) | `e_objeTrade_` | `capri_mod.pipeline.captrd.equations.estimate_eu_trade.e_objeTrade_` | ported |
| [86-88](#e3) | `p_ReportTrade` | `capri_mod.pipeline.captrd.equations.estimate_eu_trade.p_ReportTrade_Aglink` | ported |
| [94](#e4) | `p_ReportTrade` | `capri_mod.pipeline.captrd.equations.estimate_eu_trade.p_ReportTrade_Captrd` | ported |
| [96](#e5) | `p_ReportTrade` | `capri_mod.pipeline.captrd.equations.estimate_eu_trade.p_ReportTrade_NTRD_CapTrd` | ported |
| [111-113](#e6) | `V_EstTrade_LO` | `capri_mod.pipeline.captrd.equations.estimate_eu_trade.V_EstTrade_LO` | ported |
| [114-115](#e7) | `V_EstTrade_UP` | `capri_mod.pipeline.captrd.equations.estimate_eu_trade.V_EstTrade_UP` | ported |
| [116-117](#e8) | `V_EstTrade_FX` | `capri_mod.pipeline.captrd.equations.estimate_eu_trade.V_EstTrade_FX` | ported |
| [147-151](#e9) | `p_aglinkTrade` | `capri_mod.pipeline.captrd.equations.estimate_eu_trade.p_aglinkTrade_RMEU` | ported |

<a id="e1"></a>
## e_nettrade_ (l. 63-66)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_eu_trade.py`, `e_nettrade_`: The net trade equation of a row and ex-ante year as its residual (zero when it holds): CAPTRD's net trade of the EU = the estimated exports - imports.

```gams
e_nettrade_(S_RowsEst,ExAnte) ..

        p_ReportTrade("EU","NTRD",s_rowsEst,exAnte,"CapTrd")
          =E=  V_EstTrade("EU","EXPT",S_RowsEst,ExAnte)  - V_EstTrade("EU","IMPT",S_RowsEst,ExAnte);
```

Departures from CAPRI: none in the equation; the solve is the caller's (eu_trade.solve_block), the problem separating by row and year.

<a id="e2"></a>
## e_objeTrade_ (l. 68-76)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_eu_trade.py`, `e_objeTrade_`: The objective V_objeTrade: the squared relative deviations of the estimated trade from Aglink's, (V - A) / (C + A + 0.001) x 2, weighted by Aglink's trade A and divided by the sum of A. terms: (V, A, C) per column (IMPT, EXPT), row and year, C CAPTRD's trade; the terms with A = 0 drop out of both sums.

```gams
e_objeTrade_ ..


       V_objeTrade * SUM((S_ColsEst,S_RowsEst,ExAnte) , p_ReportTrade("EU",S_ColsEst,S_RowsEst,ExAnte,"Aglink"))

                =E=  SUM((S_ColsEst,S_RowsEst,ExAnte) $ p_ReportTrade("EU",S_ColsEst,S_RowsEst,ExAnte,"Aglink") ,
                     SQR( (V_EstTrade("EU",S_ColsEst,S_RowsEst,ExAnte)- p_ReportTrade("EU",S_ColsEst,S_RowsEst,ExAnte,"Aglink"))
                         /(p_ReportTrade("EU",S_ColsEst,S_RowsEst,ExAnte,"capTrd")+p_ReportTrade("EU",S_ColsEst,S_RowsEst,ExAnte,"Aglink")+1E-3)*2)
                    *p_ReportTrade("EU",S_ColsEst,S_RowsEst,ExAnte,"Aglink") );
```

Departures from CAPRI: none in the arithmetic: the objective's equation multiplies V_objeTrade by the sum of A, so V_objeTrade is the weighted sum over that sum; the caller minimises it block by block (eu_trade.solve_block).

<a id="e3"></a>
## p_ReportTrade (l. 86-88)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_eu_trade.py`, `p_ReportTrade_Aglink`: Aglink's EU trade of a column (IMPT, EXPT; l. 86-88) or net trade (NTRD, l. 90-92) in an ex-ante year: the year's own, or that of %lst_dgagri% where the year has none (GAMS's $ binds to the SUM before it).

```gams
p_ReportTrade("EU",s_colsEst,rows,exAnte,"Aglink") = p_aglinkTrd("%EU%",s_colsEst,rows,exAnte)
                                                   + sum(Lst_DGAgri, p_aglinkTrd("%EU%",s_colsEst,rows,Lst_DGAgri))
                                                   $ (not  p_aglinkTrd("%EU%",s_colsEst,rows,exAnte));
```

Departures from CAPRI: none in the arithmetic (the same rule for NTRD, l. 90-92); the loops in the caller (eu_trade.estimate_eu_trade).

<a id="e4"></a>
## p_ReportTrade (l. 94)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_eu_trade.py`, `p_ReportTrade_Captrd`: CAPTRD's EU trade of a column: the sum of the member states' Step3 (MAP_RR of the EU, EU27yr19).

```gams
p_ReportTrade("EU",s_colsEst,rows,exAnte,"Captrd") = SUM(MAP_RR("%EU%",Nuts0), p_result(Nuts0,s_colsEst,rows,exAnte,"step3"));
```

Departures from CAPRI: none in the arithmetic; the loops over the rows and years in the caller (eu_trade.estimate_eu_trade).

<a id="e5"></a>
## p_ReportTrade (l. 96)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_eu_trade.py`, `p_ReportTrade_NTRD_CapTrd`: CAPTRD's EU net trade: EXPT - IMPT.

```gams
p_ReportTrade("EU","NTRD",rows,exAnte,"CapTrd") = p_ReportTrade("EU","EXPT",rows,exAnte,"CapTrd") - p_ReportTrade("EU","IMPT",rows,exAnte,"CapTrd");
```

Departures from CAPRI: none in the arithmetic; the loops over the rows and years in the caller (eu_trade.estimate_eu_trade).

<a id="e6"></a>
## V_EstTrade_LO (l. 111-113)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_eu_trade.py`, `V_EstTrade_LO`: The lower bound of an estimated trade flow: the smaller of 10% of CAPTRD's and half of Aglink's.

```gams
V_EstTrade.LO("EU",S_ColsEst,S_RowsEst,ExAnte)
   = MIN(0.1 * p_ReportTrade("EU",S_ColsEst,S_RowsEst,ExAnte,"capTrd"),
         0.5 * p_ReportTrade("EU",S_ColsEst,S_RowsEst,ExAnte,"Aglink"));
```

Departures from CAPRI: none in the arithmetic; the loops over the rows and years in the caller (eu_trade.estimate_eu_trade).

<a id="e7"></a>
## V_EstTrade_UP (l. 114-115)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_eu_trade.py`, `V_EstTrade_UP`: The upper bound of an estimated trade flow: CAPTRD's, x (1 + 1e-6).

```gams
V_EstTrade.UP("EU",S_ColsEst,S_RowsEst,ExAnte)
   = p_ReportTrade("EU",S_ColsEst,S_RowsEst,ExAnte,"capTrd")*(1+1.E-6);
```

Departures from CAPRI: none in the arithmetic; the loops over the rows and years in the caller (eu_trade.estimate_eu_trade).

<a id="e8"></a>
## V_EstTrade_FX (l. 116-117)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_eu_trade.py`, `V_EstTrade_FX`: Whether a row's trade flows of a year are fixed at zero: Aglink has neither imports nor exports for it (True: fixed).

```gams
V_EstTrade.FX("EU",S_ColsEst,S_RowsEst,ExAnte) $ (NOT (p_ReportTrade("EU","IMPT",S_RowsEst,ExAnte,"Aglink")
                                                      +p_ReportTrade("EU","EXPT",S_RowsEst,ExAnte,"Aglink"))) = 0;
```

Departures from CAPRI: none in the arithmetic; the loops over the rows and years in the caller (eu_trade.estimate_eu_trade).

<a id="e9"></a>
## p_aglinkTrade (l. 147-151)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_eu_trade.py`, `p_aglinkTrade_RMEU`: The estimated EU trade of a column split to an EU aggregate (RMEU: EU, EU_WEST, EU_EAST) by its members' share of CAPTRD's gross trade of the year (MAP_RRT); where CAPTRD's EU trade is zero the record is not assigned (the caller).

```gams
p_aglinkTrade(RMEU,s_colsEst,s_rowsEst,ExAnte) $ p_ReportTrade("EU",s_colsEst,s_rowsEst,exAnte,"Captrd")
*   ... noting that EU=EU27yr19
  = p_aglinkTrade("EU",s_colsEst,s_rowsEst,ExAnte)
  * SUM(MAP_RRT(RMEU,Nuts0,exAnte), p_result(Nuts0,s_colsEst,s_rowsEst,exAnte,"step3"))
  / p_ReportTrade("EU",s_colsEst,s_rowsEst,exAnte,"Captrd");
```

Departures from CAPRI: none in the arithmetic; the loops over the rows and years in the caller (eu_trade.estimate_eu_trade).
