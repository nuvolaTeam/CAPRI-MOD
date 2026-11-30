# feed/fedtrm_mod_pw.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/feed/fedtrm_mod_pw.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 3 quoted blocks, 1 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [67-86](#e1) | `p_aprDistAnimReq` | `capri_mod.feed.equations.fedtrm_mod_pw.p_aprDistAnimReq_StdDev` | ported |
| [128-291](#e2) | `hpdFeed_` | `capri_mod.feed.equations.fedtrm_mod_pw.hpdFeed_` | ported |
| [294-319](#e3) | `m_hpdFeed` | `capri_mod.feed.equations.fedtrm_mod_pw.m_hpdFeed` | departure |

<a id="e1"></a>
## p_aprDistAnimReq (l. 67-86)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_mod_pw.py`, `p_aprDistAnimReq_StdDev`: The a priori standard deviations of the requirements: by animal (the higher, the larger the correction), and by requirement (the lower, the slower the correction).

```gams
    p_aprDistAnimReq("ALL",MAACT,"T","ALL","StdDev"  %addtimedim_ast%)             = 0.2;
    p_aprDistAnimReq("ALL","DCOL","T","ALL","StdDev" %addtimedim_ast%)            = 0.25;
*
    p_aprDistAnimReq("ALL",BULF,"T","ALL","StdDev" %addtimedim_ast%)              = 0.25;
    p_aprDistAnimReq("ALL",HEIF,"T","ALL","StdDev" %addtimedim_ast%)              = 0.25;
*
    p_aprDistAnimReq("ALL","CAMR","T","ALL","StdDev" %addtimedim_ast%)            = 0.3;
    p_aprDistAnimReq("ALL","CAFR","T","ALL","StdDev" %addtimedim_ast%)            = 0.3;
    p_aprDistAnimReq("ALL","HEIR","T","ALL","StdDev" %addtimedim_ast%)            = 0.3;
    p_aprDistAnimReq("ALL","SCOW","T","ALL","StdDev" %addtimedim_ast%)            = 0.3;
*
    p_aprDistAnimReq("ALL","SHGM","T","ALL","StdDev" %addtimedim_ast%)            = 0.3;
    p_aprDistAnimReq("ALL","SHGF","T","ALL","StdDev" %addtimedim_ast%)            = 0.3;
*
*   *** relative weight for deviation from requirements defined by requirement functions for different
*       requirements ( the lower the number, the slower the correction)
*
    p_aprDistAnimReq("ALL","ALL","T",REQM,  "StdDev" %addtimedim_ast%)  = 0.1;
    p_aprDistAnimReq("ALL","ALL","T","ENNE","StdDev" %addtimedim_ast%)  = 0.01;
    p_aprDistAnimReq("ALL","ALL","T","CRPR","StdDev" %addtimedim_ast%)  = 0.1;
```

Departures from CAPRI: none.

<a id="e2"></a>
## hpdFeed_ (l. 128-291)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_mod_pw.py`, `hpdFeed_`: hpdFeed_ (l. 132-291), the objective v_hpdFeed: minus the weighted squared deviations from the priors, over the sum of their weights (a constant: the herds are fixed). Returns (numerator, denominator); m_hpdFeed maximises numerator / denominator.

```gams
*       ---------------- objective function ------------------------------------------------------------------------------------
*
*                        Highest Posterior Density: find minimal deviations from expected mean weighted with a priori variance
*
    hpdFeed_..
*
       v_hpdFeed


                 =E=

*
*
*         ---- All relative deviations per animal are weighted with the "importance" of that animal type for the total sector.
*              Otherwise the solver may try to fix any balancing needs with modifications on 1-2 'large' activities
*              because this is 'cheaper' in terms of the penalties than fiddling around with all activities

*
*         ---- deviation of requirements from mean of a priori expectation
*
           (
            - 1E5 * SUM( (RUNR,MAACT,A,REQMSE %addtimedim%) $ p_AnimReq(RUNR,MAACT,A,REQMSE %addtimedim%),
                          SQR( (v_animReq(RUNR,MAACT,A,REQMSE %addtimedim%) - p_AnimReq(RUNR,MAACT,A,REQMSE %addtimedim%))
                             /  p_AnimReq(RUNR,MAACT,A,REQMSE %addtimedim%))
*              weighting:
                       * [(v_actLevl%over_time%(RUNR,MAACT,A %addtimedim%)+.01)*p_AnimReq(RUNR,MAACT,A,REQMSE %addtimedim%)*p_animProdDays(RUNR,MAACT,A %addtimedim%)]**.1)

*         ---- deviation of sub regional total feed intake from sub regional average (dry intake equal across regions)
*

            - 1E4 * SUM( (RUNAGG,RUNR,MAACT,A %addtimedim%) $ p_AnimReq(RUNR,MAACT,A,"ENNE" %addtimedim%),
                          SQR( (v_feedInpCoeff(RUNR,MAACT,A,"FeedTotal" %addtimedim%)-v_feedInpCoeff(RUNAGG,MAACT,A,"FeedTotalSubRegionAvg" %addtimedim%))
                             / (v_feedInpCoeff(RUNAGG,MAACT,A,"FeedTotalSubRegionAvg" %addtimedim%) + 1E-3)))

*         ---- deviation of regional feed intake from aggregate intake for non-ruminants
*              (non-ruminants do not depend on regional fodder production, should be similar across regions))
*
            - 1E4 * SUM( (RUNAGG,RUNR,MNRUMI,A,FEED %addtimedim%) $ p_maxFeedShare(RUNR,MNRUMI,A,Feed %addtimedim%),
                          SQR( (v_feedInpCoeff(RUNR,MNRUMI,A,FEED %addtimedim%) - v_feedInpCoeff(RUNAGG,MNRUMI,A,FEED %addtimedim%))
                             / (v_feedInpCoeff(RUNAGG,MNRUMI,A,FEED %addtimedim%) + 1E-4)))

*
*         ---- deviation of nutrition content from expected feeding practices (typical energy/protein density for aggregates)
*
             - 1E2 * SUM( (RUNR,MAACT,A,REQMSE,FeedAggr %addtimedim%) $ p_nutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr,"MEAN" %addtimedim%),
                           SQR( (p_nutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr,"MEAN" %addtimedim%)-v_nutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr %addtimedim%))
                              / (p_nutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr,"MEAN" %addtimedim%)))
*              weighting:
                         * [(v_actLevl%over_time%(RUNR,MAACT,A %addtimedim%)+.01)*p_AnimReq(RUNR,MAACT,A,REQMSE %addtimedim%)*p_animProdDays(RUNR,MAACT,A %addtimedim%)]**.1)


*         ---- nutrient content in feed: high penalty for the part of the estimates over or under the lower/upper limits
*
            - 1E3 * SUM( (RUNR,MAACT,A,REQMSE,FeedAggr %addtimedim%) $ ( p_nutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr,"MAX" %addtimedim%)
                                                          $ p_aprDistAnimReq(RUNR,MAACT,A,"ENNE","MEAN" %addtimedim%)),
                          SQR( (-ncpcm(-v_nutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr %addtimedim%),
                                       -p_nutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr,"MAX" %addtimedim%),
                                       max(.01,.05*p_nutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr,"MAX" %addtimedim%)))
                                -p_nutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr,"MAX" %addtimedim%))
                              / MAX(.1,ABS(p_nutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr,"MAX" %addtimedim%))))
*              weighting:
                        * [(v_actLevl%over_time%(RUNR,MAACT,A %addtimedim%)+.01)*p_AnimReq(RUNR,MAACT,A,REQMSE %addtimedim%)*p_animProdDays(RUNR,MAACT,A %addtimedim%)]**.1)
*
             - 1E3 * SUM( (RUNR,MAACT,A,REQMSE,FeedAggr %addtimedim%) $ ( p_nutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr,"MIN" %addtimedim%)
                                                           $ p_aprDistAnimReq(RUNR,MAACT,A,"ENNE","MEAN" %addtimedim%)),
                          SQR( ( ncpcm( v_nutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr %addtimedim%),
                                        p_nutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr,"MIN" %addtimedim%),
                                        max(.01,.05*p_nutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr,"MIN"%addtimedim%)))
                                -p_nutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr,"MIN"%addtimedim%))
                             / MAX(.1,ABS(p_nutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr,"MIN"%addtimedim%))))
*              weighting:
                        * [(v_actLevl%over_time%(RUNR,MAACT,A %addtimedim%)+.01)*p_AnimReq(RUNR,MAACT,A,REQMSE %addtimedim%)*p_animProdDays(RUNR,MAACT,A %addtimedim%)]**.1)
*
*
*         ---- shares of feed aggregates: high penalty for the part of the estimates over or under the lower/upper limits
*

            - 1E4 * SUM( (RUNR,MAACT,A,FeedAggr %addtimedim%) $ ( p_maxFeedShare(RUNR,MAACT,A,FeedAggr %addtimedim%)
                                                   $ p_aprDistAnimReq(RUNR,MAACT,A,"ENNE","MEAN" %addtimedim%)),
                          SQR( (-ncpcm(-v_FeedAggrShare(RUNR,MAACT,A,FeedAggr %addtimedim%),
                                       -p_maxFeedShare(RUNR,MAACT,A,FeedAggr %addtimedim%),
                                       max(.02,.05*p_maxFeedShare(RUNR,MAACT,A,FeedAggr %addtimedim%)))
                                -p_maxFeedShare(RUNR,MAACT,A,FeedAggr %addtimedim%))
                             / MAX(.1,ABS(p_maxFeedShare(RUNR,MAACT,A,FeedAggr %addtimedim%))))
*              weighting:
                        * [  max(SUM(R_RAGG(RUNR,MSACT),p_feedInpCoeffDRMA(MSACT,maact,A,FeedAggr,"Adjusted" %addtimedim%)),.1)
                           * (v_actLevl%over_time%(RUNR,MAACT,A %addtimedim%)+.01)*p_animProdDays(RUNR,MAACT,A %addtimedim%)]**.1)
*
            - 1E4 * SUM( (RUNR,MAACT,A,FeedAggr %addtimedim%) $ ( p_minFeedShare(RUNR,MAACT,A,FeedAggr%addtimedim%)
                                                   $ p_aprDistAnimReq(RUNR,MAACT,A,"ENNE","MEAN" %addtimedim%)),
                          SQR( ( ncpcm( v_FeedAggrShare(RUNR,MAACT,A,FeedAggr %addtimedim%),
                                        p_minFeedShare(RUNR,MAACT,A,FeedAggr%addtimedim%),
                                        max(.02,.05*p_minFeedShare(RUNR,MAACT,A,FeedAggr%addtimedim%)))
                                -p_minFeedShare(RUNR,MAACT,A,FeedAggr%addtimedim%))
                             / MAX(.1,ABS(p_minFeedShare(RUNR,MAACT,A,FeedAggr%addtimedim%))))
*              weighting:
                        * [  max(SUM(R_RAGG(RUNR,MSACT),p_feedInpCoeffDRMA(MSACT,maact,A,FeedAggr,"Adjusted" %addtimedim%)),.1)
                           * (v_actLevl%over_time%(RUNR,MAACT,A %addtimedim%)+.01) *  p_animProdDays(RUNR,MAACT,A %addtimedim%)]**.1)
*
*         ---- penalty for deviation from expected feed input
*
            - 1E2 * SUM( (RUNR,MAACT,A,FEED%addtimedim%) $ (p_feedInpCoeff(RUNR,MAACT,A,FEED,"STDE" %addtimedim%) $ p_maxFeedShare(RUNR,MAACT,A,Feed %addtimedim%)),
                         SQR( (v_feedInpCoeff(RUNR,MAACT,A,FEED%addtimedim%) - p_feedInpCoeff(RUNR,MAACT,A,FEED,"Mean"%addtimedim%))
                            /  p_feedInpCoeff(RUNR,MAACT,A,FEED,"STDE"%addtimedim%))
*              weighting:
                       * [(v_actLevl%over_time%(RUNR,MAACT,A %addtimedim%)+.01) *  p_animProdDays(RUNR,MAACT,A %addtimedim%)]**.1)


*         ---- high penalty for the part of the estimates over or under the lower/upper limits
*
            - 1E4 * SUM( (RUNR,MAACT,A,Feed%addtimedim%) $ (p_FeedInpCoeff(RUNR,MAACT,A,Feed,"UppLim"%addtimedim%)),
                          SQR((-ncpcm(-v_FeedInpCoeff(RUNR,MAACT,A,Feed %addtimedim%),
                               -p_FeedInpCoeff(RUNR,MAACT,A,Feed,"UppLim"%addtimedim%),
                                max(2,0.02*p_FeedInpCoeff(RUNR,MAACT,A,Feed,"UppLim"%addtimedim%)))
                               -p_FeedInpCoeff(RUNR,MAACT,A,Feed,"UppLim"%addtimedim%))
                            / MAX(.1,ABS(p_FeedInpCoeff(RUNR,MAACT,A,Feed,"UppLim"%addtimedim%))))
*              weighting:
                        * [(v_actLevl%over_time%(RUNR,MAACT,A %addtimedim%)+.01) * p_animProdDays(RUNR,MAACT,A %addtimedim%)]**.1)
*
             - 1E5  * SUM( (RUNR,MAACT,A,Feed%addtimedim%) $ ( p_FeedInpCoeff(RUNR,MAACT,A,Feed,"LowLim"%addtimedim%)
                                                 $ p_aprDistAnimReq(RUNR,MAACT,A,"ENNE","MEAN" %addtimedim%)),
                            SQR( ( ncpcm(v_FeedInpCoeff(RUNR,MAACT,A,Feed %addtimedim%),
                                   p_FeedInpCoeff(RUNR,MAACT,A,Feed,"LowLim"%addtimedim%),
                                   max(2,0.05*p_FeedInpCoeff(RUNR,MAACT,A,Feed,"LowLim"%addtimedim%)))
                                  -p_FeedInpCoeff(RUNR,MAACT,A,Feed,"LowLim"%addtimedim%))
                                / MAX(.1,ABS(p_FeedInpCoeff(RUNR,MAACT,A,Feed,"LowLim"%addtimedim%))))
*              weighting:
                          * [(v_actLevl%over_time%(RUNR,MAACT,A %addtimedim%)+.01) * p_animProdDays(RUNR,MAACT,A %addtimedim%)]**.1)
*
            )
*
*         ---- weighting of objective function
*
         /
           ( 1E5 * SUM( (RUNR,MAACT,A,REQMSE %addtimedim%) $ p_AnimReq(RUNR,MAACT,A,REQMSE %addtimedim%),
                        [(v_actLevl%over_time%(RUNR,MAACT,A %addtimedim%)+.01)*p_AnimReq(RUNR,MAACT,A,REQMSE %addtimedim%)*p_animProdDays(RUNR,MAACT,A %addtimedim%)]**.1)
            +1E4 * SUM( (RUNAGG,RUNR,MAACT,A %addtimedim%) $ p_AnimReq(RUNR,MAACT,A,"ENNE"%addtimedim%),1)
            +1E4 * SUM( (RUNAGG,RUNR,MNRUMI,A,FEED %addtimedim%) $ p_maxFeedShare(RUNR,MNRUMI,A,Feed %addtimedim%),1)
            +1E2 * SUM( (RUNR,MAACT,A,REQMSE,FeedAggr %addtimedim%) $ p_nutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr,"MEAN" %addtimedim%),
                         [(v_actLevl%over_time%(RUNR,MAACT,A %addtimedim%)+.01)*p_AnimReq(RUNR,MAACT,A,REQMSE %addtimedim%)*p_animProdDays(RUNR,MAACT,A %addtimedim%)]**.1)
            +1E3 * SUM( (RUNR,MAACT,A,REQMSE,FeedAggr %addtimedim%) $ ( p_nutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr,"MAX" %addtimedim%)
                                                         $ p_aprDistAnimReq(RUNR,MAACT,A,"ENNE","MEAN" %addtimedim%)),
                         [(v_actLevl%over_time%(RUNR,MAACT,A %addtimedim%)+.01)*p_AnimReq(RUNR,MAACT,A,REQMSE %addtimedim%)*p_animProdDays(RUNR,MAACT,A %addtimedim%)]**.1)
            +1E3 * SUM( (RUNR,MAACT,A,REQMSE,FeedAggr %addtimedim%) $ ( p_nutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr,"MIN" %addtimedim%)
                                                         $ p_aprDistAnimReq(RUNR,MAACT,A,"ENNE","MEAN" %addtimedim%)),
                         [(v_actLevl%over_time%(RUNR,MAACT,A %addtimedim%)+.01)*p_AnimReq(RUNR,MAACT,A,REQMSE %addtimedim%)*p_animProdDays(RUNR,MAACT,A %addtimedim%)]**.1)
            +1E4 * SUM( (RUNR,MAACT,A,FeedAggr%addtimedim%) $ ( p_maxFeedShare(RUNR,MAACT,A,FeedAggr %addtimedim%)
                                                  $ p_aprDistAnimReq(RUNR,MAACT,A,"ENNE","MEAN" %addtimedim%)),
                         [ max(SUM(R_RAGG(RUNR,MSACT),p_feedInpCoeffDRMA(MSACT,maact,A,FeedAggr,"Adjusted" %addtimedim%)),.1)
                         * (v_actLevl%over_time%(RUNR,MAACT,A %addtimedim%)+.01) *  p_animProdDays(RUNR,MAACT,A %addtimedim%)]**.1)
            +1E4 * SUM( (RUNR,MAACT,A,FeedAggr%addtimedim%) $ ( p_minFeedShare(RUNR,MAACT,A,FeedAggr%addtimedim%)
                                                  $ p_aprDistAnimReq(RUNR,MAACT,A,"ENNE","MEAN" %addtimedim%)),
                         [ max(SUM(R_RAGG(RUNR,MSACT),p_feedInpCoeffDRMA(MSACT,maact,A,FeedAggr,"Adjusted" %addtimedim%)),.1)
                         * (v_actLevl%over_time%(RUNR,MAACT,A %addtimedim%)+.01) *  p_animProdDays(RUNR,MAACT,A %addtimedim%)]**.1)
            +1E2 * SUM( (RUNR,MAACT,A,FEED%addtimedim%) $ ( p_feedInpCoeff(RUNR,MAACT,A,FEED,"STDE"%addtimedim%)
                                              $ p_maxFeedShare(RUNR,MAACT,A,Feed %addtimedim%)),
                         [(v_actLevl%over_time%(RUNR,MAACT,A %addtimedim%)+.01) *  p_animProdDays(RUNR,MAACT,A %addtimedim%)]**.1)
            +1E4 * SUM( (RUNR,MAACT,A,Feed%addtimedim%) $ (p_FeedInpCoeff(RUNR,MAACT,A,Feed,"UppLim"%addtimedim%)),
                         [(v_actLevl%over_time%(RUNR,MAACT,A %addtimedim%)+.01) * p_animProdDays(RUNR,MAACT,A %addtimedim%)]**.1)
            +1E5 * SUM( (RUNR,MAACT,A,Feed%addtimedim%) $ ( p_FeedInpCoeff(RUNR,MAACT,A,Feed,"LowLim"%addtimedim%)
                                              $ p_aprDistAnimReq(RUNR,MAACT,A,"ENNE","MEAN" %addtimedim%)),
                         [(v_actLevl%over_time%(RUNR,MAACT,A %addtimedim%)+.01) * p_animProdDays(RUNR,MAACT,A %addtimedim%)]**.1)
            )
         ;
```

Departures from CAPRI: none (the sums' domains as CAPRI's: a term whose condition holds but whose variables are all fixed is a constant, kept).

<a id="e3"></a>
## m_hpdFeed (l. 294-319)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_mod_pw.py`, `m_hpdFeed`: MODEL m_hpdFeed (l. 294-300) and its attributes for the units RUNR and their aggregate RUNAGG: the rows (feed_rows) and the objective (hpdFeed_), CST_ left out (the module docstring).

```gams
  MODEL  m_hpdFeed   /
                     CST_,
                     FEDUSE_,FEDUSEA_,FEDUSES_, FEDAGGR_,
                     REQSE_,
                     NutContFeed_,
                     FeedAggrShare_,
                     hpdFeed_/;




* use CONOPT3 options file to increase # of iterations etc.

  OPTION LIMROW=0;
  OPTION LIMCOL=0;
*
  m_hpdFeed.SYSOUT    = 0;
  m_hpdFeed.SOLPRINT  = 2;
  m_hpdFeed.OPTFILE   = 1;
*                                      *** not more then sixty minutes
  m_hpdFeed.RESLIM    = 30 * 60 * 100/%procSpeedRelative%;
  m_hpdFeed.ITERLIM   = 1000000.;
  m_hpdFeed.WORKSPACE = 60;
  m_hpdFeed.HOLDFIXED = 1.;
  m_hpdFeed.SCALEOPT  = 0.;
  m_hpdFeed.SOLVELINK = 2;
```

Departures from CAPRI: CST_ (the module docstring). The attributes are CONOPT's: HOLDFIXED = 1 is kept (a fixed variable enters as a constant, HpdFeedModel.var), the iteration limit is the driver's 10000 (fedtrm_cal_pw.gms l. 532, IPOPT_OPTIONS), and the rest (SYSOUT, SOLPRINT, OPTFILE, RESLIM, WORKSPACE, SCALEOPT, SOLVELINK) have no counterpart with IPOPT.
