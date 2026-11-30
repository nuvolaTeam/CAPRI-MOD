# captrd/estimate_trends.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/estimate_trends.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 7 quoted blocks, 0 of them equations; 2 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [80-85](#e1) | `p_trendRes` | `capri_mod.pipeline.captrd.equations.estimate_trends.p_trendRes_cPar` | ported |
| [94-123](#e2) | `p_trendRes` | `capri_mod.pipeline.captrd.equations.estimate_trends.p_trendRes_sums` | departure |
| [128-142](#e3) | `p_trendRes` | `capri_mod.pipeline.captrd.equations.estimate_trends.p_trendRes_slope_const` | ported |
| [146-155](#e4) | `p_trendRes` | `capri_mod.pipeline.captrd.equations.estimate_trends.p_trendRes_wESS` | ported |
| [160](#e5) | `p_trendRes` | `capri_mod.pipeline.captrd.equations.estimate_trends.p_trendRes_short_zero` | ported |
| [166-171](#e6) | `p_trendRes` | `capri_mod.pipeline.captrd.equations.estimate_trends.p_trendRes_cOpt_wESS_ordOpt` | departure |
| [173-183](#e7) | `p_trendRes` | `capri_mod.pipeline.captrd.equations.estimate_trends.p_trendRes_cOpt` | ported |

<a id="e1"></a>
## p_trendRes (l. 80-85)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_trends.py`, `p_trendRes_cPar`: p_trendRes(., cValues, "cPar"): the grid of c for the series with more than four observations; c = 1 at the first grid point for three or four; unassigned (0) otherwise.

```gams
  p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"cPar") $ (p_data(Rest,s_colsEst,s_rowsEst,"nObs") GT 4)
*   reducing the number of grid points increases speed but decreases accuracy (last Ci should be equal here and in declarations):
     = p_cMin + (p_ordCPar(CValues)-p_ordCPar("C1"))*(p_cMax - p_cMin) / (p_ordCPar("C30")-p_ordCPar("C1"));
  p_trendRes(Rest,s_colsEst,s_rowsEst,"c1","cPar") $ (  (p_data(Rest,s_colsEst,s_rowsEst,"nObs") GT 2)
                                                      $ (p_data(Rest,s_colsEst,s_rowsEst,"nObs") LE 4))
     = 1.0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (step1._fit_block).

<a id="e2"></a>
## p_trendRes (l. 94-123)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_trends.py`, `p_trendRes_sums`: p_trendRes(., cValues, "trddep" / "onedep" / "onetrd" / "oneone" / "trdtrd"): the regression's sums of cross products over the ex-post years (onedep and oneone where nObs >= 1, the others where nObs > 2; the observations' years only where CAPRI conditions on p_data).

```gams
  p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"trddep") $ (p_data(Rest,s_colsEst,s_rowsEst,"nObs") GT 2)
*    = Sum(ExPostT,   p_trend(ExPostT)**p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"cPar")*SQRT(p_trend(ExPostT))
*                   * p_data(Rest,s_colsEst,s_rowsEst,ExPostT)*SQRT(p_trend(ExPostT)));
     = Sum(ExPostT,   p_trend(ExPostT)**(p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"cPar")+1)
                    * p_data(Rest,s_colsEst,s_rowsEst,ExPostT));
*
  p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"onedep") $ (p_data(Rest,s_colsEst,s_rowsEst,"nObs") GE 1)
*    = Sum(ExPostT,   1.*SQRT(p_trend(ExPostT))
*                   * p_data(Rest,s_colsEst,s_rowsEst,ExPostT)*SQRT(p_trend(ExPostT)));
     = Sum(ExPostT,   p_trend(ExPostT)
                    * p_data(Rest,s_colsEst,s_rowsEst,ExPostT));
*
  p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"onetrd") $ (p_data(Rest,s_colsEst,s_rowsEst,"nObs") GT 2)
*    = Sum(ExPostT $ p_data(Rest,s_colsEst,s_rowsEst,ExPostT),
*                     1.*SQRT(p_trend(ExPostT))
*                   * p_trend(ExPostT)**p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"cPar")*SQRT(p_trend(ExPostT)));
     = Sum(ExPostT $ p_data(Rest,s_colsEst,s_rowsEst,ExPostT),
                     p_trend(ExPostT)**(p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"cPar")+1));
*
  p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"oneone") $ (p_data(Rest,s_colsEst,s_rowsEst,"nObs") GE 1)
*    = Sum(ExPostT $ p_data(Rest,s_colsEst,s_rowsEst,ExPostT),
*                    SQR(1.*SQRT(p_trend(ExPostT))));
     = Sum(ExPostT $ p_data(Rest,s_colsEst,s_rowsEst,ExPostT),
                     p_trend(ExPostT));
*
  p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"trdtrd") $ (p_data(Rest,s_colsEst,s_rowsEst,"nObs") GE 1)
*    = Sum(ExPostT $ p_data(Rest,s_colsEst,s_rowsEst,ExPostT),
*                    SQR(p_trend(ExPostT)**p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"cPar")*SQRT(p_trend(ExPostT))));
     = Sum(ExPostT $ p_data(Rest,s_colsEst,s_rowsEst,ExPostT),
                     p_trend(ExPostT)**(2.*p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"cPar")+1));
```

Departures from CAPRI: the port's t^(c+1) is t^c x t (CAPRI's power, may differ in the last digit); the conditions in the arrays' masks, as the port had them (step1._fit_block).

<a id="e3"></a>
## p_trendRes (l. 128-142)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_trends.py`, `p_trendRes_slope_const`: p_trendRes(., cValues, "slope" / "const"): the least squares' coefficients, where oneone x trdtrd > onetrd^2 (0 elsewhere). Returns (slope, const).

```gams
  p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"slope")
     $ (   (p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"oneone")*p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"trdtrd"))
        GT  SQR(p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"onetrd")))
     = (  p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"trddep")*p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"oneone")
        - p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"onedep")*p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"onetrd") )
     / (  p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"oneone")*p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"trdtrd")
        - SQR(p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"onetrd")));
*
  p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"const")
     $ (   (p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"oneone")*p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"trdtrd"))
        GT  SQR(p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"onetrd")))
     = (  p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"onedep")*p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"trdtrd")
        - p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"trddep")*p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"onetrd") )
     / (  p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"oneone")*p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"trdtrd")
        - SQR(p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"onetrd")));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (step1._fit_block).

<a id="e4"></a>
## p_trendRes (l. 146-155)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_trends.py`, `p_trendRes_wESS`: p_trendRes(., cValues, "wESS"): the weighted error sum of squares over the observations, where nObs > 0.

```gams
  p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"wESS") $ p_data(Rest,s_colsEst,s_rowsEst,"nObs")
*    = Sum(ExPostT, SQR(  p_data(Rest,s_colsEst,s_rowsEst,ExPostT)*SQRT(p_trend(ExPostT))
*                       - p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"const")*SQRT(p_trend(ExPostT))
*                       - p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"slope")*p_trend(ExPostT)**p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"cPar")
*                                                                             *SQRT(p_trend(ExPostT))));
     = Sum(ExPostT $ p_data(Rest,s_colsEst,s_rowsEst,ExPostT),
                  SQR( p_data(Rest,s_colsEst,s_rowsEst,ExPostT)
                      - p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"const")
                      - p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"slope")*p_trend(ExPostT)**p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"cPar"))
                * p_trend(ExPostT) );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (step1._fit_block).

<a id="e5"></a>
## p_trendRes (l. 160)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_trends.py`, `p_trendRes_short_zero`: p_trendRes(., cValues, res) of the grid points 2..30 of the series with at most four observations: zero (the arrays, cPar, slope, const and wESS, set in place).

```gams
p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,res) $ ((NOT SAMEAS(CValues,"c1")) $ (p_data(Rest,s_colsEst,s_rowsEst,"nObs") LE 4)) = 0.;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (step1._fit_block).

<a id="e6"></a>
## p_trendRes (l. 166-171)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_trends.py`, `p_trendRes_cOpt_wESS_ordOpt`: p_trendRes(., "cOpt", "wESS" / "ordOpt"): the least wESS and the first grid point with it.

```gams
  p_trendRes(Rest,s_colsEst,s_rowsEst,"cOpt","wESS") $ p_data(Rest,s_colsEst,s_rowsEst,"nObs")
     = SMIN(cValues, p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"wESS"));
*
*     If there are several cValues with exactly equal and optimal wESS, pick (only) the first one:
  p_trendRes(Rest,s_colsEst,s_rowsEst,"cOpt","ordOpt") $ p_data(Rest,s_colsEst,s_rowsEst,"nObs")
     = SMIN(CValues $ (p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"wESS") eq p_trendRes(Rest,s_colsEst,s_rowsEst,"cOpt","wESS")),p_ordCPar(CValues));
```

Departures from CAPRI: for nObs <= 4 the minimum over the first grid point only by default (the intent stated at l. 158; CAPRI-ERROR-FIX, setting captrd.short_series_grid_as_coded); the domain in the caller (step1._fit_block).

<a id="e7"></a>
## p_trendRes (l. 173-183)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_trends.py`, `p_trendRes_cOpt`: p_trendRes(., "cOpt", "Slope" / "Const" / "Cpar"): the coefficients of the optimal grid point (a where nObs > 0, b and c where nObs > 2). Returns (a, b, c).

```gams
  p_trendRes(Rest,s_colsEst,s_rowsEst,"cOpt","Slope") $ (p_data(Rest,s_colsEst,s_rowsEst,"nObs") GT 2)
     = SUM(cValues $ (p_ordCPar(cValues) eq p_trendRes(Rest,s_colsEst,s_rowsEst,"cOpt","ordOpt")),
       p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"Slope"));
*
  p_trendRes(Rest,s_colsEst,s_rowsEst,"cOpt","Const") $ p_data(Rest,s_colsEst,s_rowsEst,"nObs")
     = SUM(cValues $ (p_ordCPar(cValues) eq p_trendRes(Rest,s_colsEst,s_rowsEst,"cOpt","ordOpt")),
       p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"Const"));
*
  p_trendRes(Rest,s_colsEst,s_rowsEst,"cOpt","Cpar") $ (p_data(Rest,s_colsEst,s_rowsEst,"nObs") GT 2)
     = SUM(cValues $ (p_ordCPar(cValues) eq p_trendRes(Rest,s_colsEst,s_rowsEst,"cOpt","ordOpt")),
       p_trendRes(Rest,s_colsEst,s_rowsEst,cValues,"Cpar"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (step1._fit_block).
