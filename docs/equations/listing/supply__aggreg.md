# supply/aggreg.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/supply/aggreg.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 10 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [25-31](#e1) | `v_actLevl_aggregate` | `capri_mod.feed.equations.aggreg.v_actLevl_aggregate` | ported |
| [33-34](#e2) | `v_feedQuantReg_aggregate` | `capri_mod.feed.equations.aggreg.v_feedQuantReg_aggregate` | ported |
| [49-50](#e3) | `DATA` | `capri_mod.feed.equations.aggreg.DATA_io_aggregate` | ported |
| [59-60](#e4) | `p_technFact` | `capri_mod.feed.equations.aggreg.p_technFact_LEVL_aggregate` | ported |
| [86-88](#e5) | `v_feedInpCoeff_aggregate` | `capri_mod.feed.equations.aggreg.v_feedInpCoeff_aggregate` | ported |
| [98-99](#e6) | `DATA` | `capri_mod.feed.equations.aggreg.DATA_feed_aggregate` | ported |
| [103-104](#e7) | `p_animProdDays` | `capri_mod.feed.equations.aggreg.p_animProdDays_aggregate` | ported |
| [108-117](#e8) | `p_animReq` | `capri_mod.feed.equations.aggreg.p_animReq_aggregate` | ported |
| [119-120](#e9) | `DATA` | `capri_mod.feed.equations.aggreg.DATA_DRMA_aggregate` | ported |
| [122-135](#e10) | `if` | `capri_mod.feed.equations.aggreg.feed_shares_aggregate` | ported |

<a id="e1"></a>
## v_actLevl_aggregate (l. 25-31)

CAPRI-MOD: `capri_mod/feed/equations/aggreg.py`, `v_actLevl_aggregate`: The lower units' levels where the technology does not exist set to 0, the aggregate's levels their sum, and the activity levels of the aggregate and of the lower units the sums over the technologies.

```gams
  v_actLevl.L(%2,MPACT,A) $ (NOT p_technFact(%2,MPACT,"LEVL",A)) = 0;
  v_actLevl.L(%1,MPACT,A) = SUM(%3, v_actLevl.L(%2,MPACT,A));
*
  DATA(%1,MPACT,"LEVL","Y") =  SUM(A,v_actLevl.L(%1,MPACT,A));
  DATA(%2,MPACT,"LEVL","Y") =  SUM(A,v_actLevl.L(%2,MPACT,A));
*
  DATA(%1,MPACT,"LEVL","Y") $ (DATA(%1,MPACT,"LEVL","Y") le eps) = 0;
```

Departures from CAPRI: none.

<a id="e2"></a>
## v_feedQuantReg_aggregate (l. 33-34)

CAPRI-MOD: `capri_mod/feed/equations/aggreg.py`, `v_feedQuantReg_aggregate`: The aggregate's feed quantities and straw losses the sums of the lower units'.

```gams
v_feedQuantReg.L(%1,FEED)      = SUM(%3, v_feedQuantReg.L(%2,FEED));
v_lossQuant.L(%1,"STRA")    = SUM(%3, v_lossQuant.L(%2,"STRA"));
```

Departures from CAPRI: none.

<a id="e3"></a>
## DATA (l. 49-50)

CAPRI-MOD: `capri_mod/feed/equations/aggreg.py`, `DATA_io_aggregate`: The aggregate's input and output coefficients, the lower units' weighted by their levels.

```gams
DATA(%1,MPACT,IO,"Y") $ (PACT_TO_IO(MPACT,IO) and (DATA(%1,MPACT,"LEVL","Y") gt eps))
  =  SUM( %3 $ DATA(%2,MPACT,"LEVL","Y"), DATA(%2,MPACT,IO,"Y")*DATA(%2,MPACT,"LEVL","Y"))/DATA(%1,MPACT,"LEVL","Y");
```

Departures from CAPRI: none.

<a id="e4"></a>
## p_technFact (l. 59-60)

CAPRI-MOD: `capri_mod/feed/equations/aggreg.py`, `p_technFact_LEVL_aggregate`: The aggregate's technology shares of the levels.

```gams
p_technFact(%1,MPACT,"LEVL",A)
  =  (v_actLevl.L(%1,MPACT,A)/DATA(%1,MPACT,"LEVL","Y")) $ (DATA(%1,MPACT,"LEVL","Y") gt eps);
```

Departures from CAPRI: none.

<a id="e5"></a>
## v_feedInpCoeff_aggregate (l. 86-88)

CAPRI-MOD: `capri_mod/feed/equations/aggreg.py`, `v_feedInpCoeff_aggregate`: The aggregate's feed input coefficients, the lower units' weighted by their levels where the feed has a maximum share there.

```gams
v_feedInpCoeff.L(%1,MAACT,S_TACT,FEED) $ (v_actLevl.L(%1,MAACT,S_TACT) gt eps)
 = SUM(%3 $ p_maxFeedShare(%2,MAACT,S_TACT,FEED), v_feedInpCoeff.L(%2,MAACT,S_TACT,FEED) * v_actLevl.L(%2,MAACT,S_TACT))
                                         /v_actLevl.L(%1,MAACT,S_TACT);
```

Departures from CAPRI: none.

<a id="e6"></a>
## DATA (l. 98-99)

CAPRI-MOD: `capri_mod/feed/equations/aggreg.py`, `DATA_feed_aggregate`: The aggregate's feed coefficients of DATA from its feed input coefficients and technology shares.

```gams
DATA(%1,MAACT,FEED,"Y") = SUM(S_TACT $ p_technFact(%1,MAACT,"LEVL",S_TACT),
                          v_feedInpCoeff.L(%1,MAACT,S_TACT,FEED) * p_technFact(%1,MAACT,"LEVL",S_TACT));
```

Departures from CAPRI: none.

<a id="e7"></a>
## p_animProdDays (l. 103-104)

CAPRI-MOD: `capri_mod/feed/equations/aggreg.py`, `p_animProdDays_aggregate`: The aggregate's production days, the lower units' weighted by their levels.

```gams
p_animProdDays(%1,MAACT,S_TACT) $ (v_actLevl.L(%1,MAACT,S_TACT) gt eps)
  = SUM(%3,  p_animProdDays(%2,MAACT,S_TACT) * v_actLevl.L(%2,MAACT,S_TACT))/v_actLevl.L(%1,MAACT,S_TACT);
```

Departures from CAPRI: none.

<a id="e8"></a>
## p_animReq (l. 108-117)

CAPRI-MOD: `capri_mod/feed/equations/aggreg.py`, `p_animReq_aggregate`: The aggregate's requirements: none without a level and days; the dry matter intake and the requirements of REQSR_M the lower units' weighted by their levels and days.

```gams
  p_animReq(%1,MAACT,S_TACT,REQSR_M)    $ ((NOT (v_actLevl.L(%1,MAACT,S_TACT)*p_animProdDays(%1,MAACT,S_TACT))) $ MAACT_TO_REQM(MAACT,REQSR_M)) = 0.0;
  p_animReq(%1,MAACT,S_TACT,REQ_FEED) $ ((NOT (v_actLevl.L(%1,MAACT,S_TACT)*p_animProdDays(%1,MAACT,S_TACT)))) = 0.0;
*
  p_animReq(%1,MAACT,S_TACT,"DRMA") $ ( (v_actLevl.L(%1,MAACT,S_TACT)*p_animProdDays(%1,MAACT,S_TACT)) gt eps)
    = SUM( %3, p_animReq(%2,MAACT,S_TACT,"DRMA") * v_actLevl.L(%2,MAACT,S_TACT)*p_animProdDays(%2,MAACT,S_TACT))/
                                             (v_actLevl.L(%1,MAACT,S_TACT)*p_animProdDays(%1,MAACT,S_TACT));
*
  p_animReq(%1,MAACT,S_TACT,REQSR_M) $ ((v_actLevl.L(%1,MAACT,S_TACT)*p_animProdDays(%1,MAACT,S_TACT)) $ MAACT_TO_REQM(MAACT,REQSR_M) )
    = SUM( %3, p_animReq(%2,MAACT,S_TACT,REQSR_M) * v_actLevl.L(%2,MAACT,S_TACT)*p_animProdDays(%2,MAACT,S_TACT))/
                                                   (v_actLevl.L(%1,MAACT,S_TACT)*p_animProdDays(%1,MAACT,S_TACT));
```

Departures from CAPRI: none.

<a id="e9"></a>
## DATA (l. 119-120)

CAPRI-MOD: `capri_mod/feed/equations/aggreg.py`, `DATA_DRMA_aggregate`: The aggregate's dry matter content of a feed without one: the mean over the lower units that have it.

```gams
DATA(%1,"DRMA",FEED,"Y") $ (not DATA(%1,"DRMA",FEED,"Y"))
                         = (SUM(%3, DATA(%2,"DRMA",FEED,"Y")) / SUM(%3 $ DATA(%2,"DRMA",FEED,"Y"),1)) $ SUM(%3 $ DATA(%2,"DRMA",FEED,"Y"),1);
```

Departures from CAPRI: none.

<a id="e10"></a>
## if (l. 122-135)

CAPRI-MOD: `capri_mod/feed/equations/aggreg.py`, `feed_shares_aggregate`: With P_weightFeedMinMaxSharesWithCorrFactorsFlag 0: the aggregate's feeds' rows of p_animReq, and its minimum and maximum feed shares, the lower units' weighted by their dry matter intake (the shares also by 1 -/+ the feed's row).

```gams
  if ( p_weightFeedMinMaxSharesWithCorrFactorsFlag EQ 0,


    p_animReq(%1,MAACT,S_TACT,REQ_FEED)           $ (v_actLevl.L(%1,MAACT,S_TACT)*p_animProdDays(%1,MAACT,S_TACT)*p_animReq(%1,MAACT,S_TACT,"DRMA"))
      = SUM(%3, p_animReq(%2,MAACT,S_TACT,REQ_FEED)* v_actLevl.L(%2,MAACT,S_TACT)*p_animProdDays(%2,MAACT,S_TACT)*p_animReq(%2,MAACT,S_TACT,"DRMA")) /
                                            (v_actLevl.L(%1,MAACT,S_TACT)*p_animProdDays(%1,MAACT,S_TACT)*p_animReq(%1,MAACT,S_TACT,"DRMA"));
*
    p_minFeedShare(%1,MAACT,S_TACT,FEED)                $ (v_actLevl.L(%1,MAACT,S_TACT)*p_animProdDays(%1,MAACT,S_TACT)*p_animReq(%1,MAACT,S_TACT,"DRMA")*(1-p_animReq(%1,MAACT,S_TACT,FEED)))
      = SUM(%3, p_minFeedShare(%2,MAACT,S_TACT,FEED)     * v_actLevl.L(%2,MAACT,S_TACT)*p_animProdDays(%2,MAACT,S_TACT)*p_animReq(%2,MAACT,S_TACT,"DRMA")*(1-p_animReq(%2,MAACT,S_TACT,FEED)))/
                                            (v_actLevl.L(%1,MAACT,S_TACT)*p_animProdDays(%1,MAACT,S_TACT)*p_animReq(%1,MAACT,S_TACT,"DRMA")*(1-p_animReq(%1,MAACT,S_TACT,FEED)));
*
    p_maxFeedShare(%1,MAACT,S_TACT,FEED)                $ (v_actLevl.L(%1,MAACT,S_TACT)*p_animProdDays(%1,MAACT,S_TACT)*p_animReq(%1,MAACT,S_TACT,"DRMA")*(1+p_animReq(%1,MAACT,S_TACT,FEED)))
      = SUM(%3, p_maxFeedShare(%2,MAACT,S_TACT,FEED) * v_actLevl.L(%2,MAACT,S_TACT)*p_animProdDays(%2,MAACT,S_TACT)*p_animReq(%2,MAACT,S_TACT,"DRMA")*(1+p_animReq(%2,MAACT,S_TACT,FEED)))/
                                            (v_actLevl.L(%1,MAACT,S_TACT)*p_animProdDays(%1,MAACT,S_TACT)*p_animReq(%1,MAACT,S_TACT,"DRMA")*(1+p_animReq(%1,MAACT,S_TACT,FEED)));
```

Departures from CAPRI: none.
