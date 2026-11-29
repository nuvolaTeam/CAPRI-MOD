# feed/fedtrm_cal_pw.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/feed/fedtrm_cal_pw.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 26 quoted blocks, 0 of them equations; 8 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [104-135](#e1) | `RAGG_of_level` | `capri_mod.feed.equations.fedtrm_cal_pw.RAGG_of_level` | ported |
| [148-153](#e2) | `IF` | `capri_mod.feed.equations.fedtrm_cal_pw.RUNAGG_RUNR` | ported |
| [169-194](#e3) | `p_aprDistAnimReq` | `capri_mod.feed.equations.fedtrm_cal_pw.p_aprDistAnimReq_TOP` | ported |
| [203-210](#e4) | `RUNAGG` | `capri_mod.feed.equations.fedtrm_cal_pw.RUNAGG_RUNR` | ported |
| [224-256](#e5) | `p_aprDistAnimReq` | `capri_mod.feed.equations.fedtrm_cal_pw.p_aprDistAnimReq_regional` | ported |
| [260-269](#e6) | `v_actLevl_fix` | `capri_mod.feed.equations.fedtrm_cal_pw.v_actLevl_fix` | ported |
| [275](#e7) | `v_animReq_start` | `capri_mod.feed.equations.fedtrm_cal_pw.v_animReq_start` | ported |
| [275-285](#e8) | `v_animReq_start_bounds` | `capri_mod.feed.equations.fedtrm_cal_pw.v_animReq_start_bounds` | ported |
| [311-327](#e9) | `p_feedQuant` | `capri_mod.feed.equations.fedtrm_cal_pw.p_feedQuant_units` | ported |
| [329-354](#e10) | `v_lossQuant_bounds` | `capri_mod.feed.equations.fedtrm_cal_pw.v_lossQuant_bounds` | ported |
| [386](#e11) | `v_lossQuant_start` | `capri_mod.feed.equations.fedtrm_cal_pw.v_lossQuant_start` | ported |
| [398-420](#e12) | `p_second` | `capri_mod.feed.equations.fedtrm_cal_pw.start_values` | departure |
| [422-435](#e13) | `v_feedInpCoeff_aggregates_start` | `capri_mod.feed.equations.fedtrm_cal_pw.v_feedInpCoeff_aggregates_start` | departure |
| [439-452](#e14) | `v_feedQuantReg_bounds` | `capri_mod.feed.equations.fedtrm_cal_pw.v_feedQuantReg_bounds` | ported |
| [482-525](#e15) | `v_feedInpCoeff_soft_bounds` | `capri_mod.feed.equations.fedtrm_cal_pw.v_feedInpCoeff_soft_bounds` | ported |
| [585-587](#e16) | `if` | `capri_mod.feed.equations.fedtrm_cal_pw.calibrate_RAGG` | departure |
| [656-680](#e17) | `relax_infeasible` | `capri_mod.feed.equations.fedtrm_cal_pw.relax_infeasible` | departure |
| [714-716](#e18) | `elseif` | `capri_mod.feed.equations.fedtrm_cal_pw.calibrate_RAGG` | departure |
| [714-724](#e19) | `elseif` | `capri_mod.feed.equations.fedtrm_cal_pw.fix_tiny_coefficients` | ported |
| [735](#e20) | `elseif` | `capri_mod.feed.equations.fedtrm_cal_pw.calibrate_RAGG` | departure |
| [753-755](#e21) | `calibrate_RAGG` | `capri_mod.feed.equations.fedtrm_cal_pw.calibrate_RAGG` | departure |
| [762-763](#e22) | `v_animReq_DRMX` | `capri_mod.feed.equations.fedtrm_cal_pw.v_animReq_DRMX` | ported |
| [767-785](#e23) | `DATA` | `capri_mod.feed.equations.fedtrm_cal_pw.DATA_straw` | ported |
| [789-802](#e24) | `v_animReq_from_ration` | `capri_mod.feed.equations.fedtrm_cal_pw.v_animReq_from_ration` | ported |
| [807-812](#e25) | `p_animReq` | `capri_mod.feed.equations.fedtrm_cal_pw.p_animReq_calibrated` | ported |
| [816-846](#e26) | `DATA` | `capri_mod.feed.equations.fedtrm_cal_pw.DATA_feeding` | departure |

<a id="e1"></a>
## RAGG_of_level (l. 104-135)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `RAGG_of_level`: The aggregates solved at a regional level (CAPRI's RAGG): at "TOP" the member state alone (RAGG "TOP"); at "MS" the member state if it has NUTS 1 or NUTS 2 units below it; at "NUTS1" its NUTS 1 units that have NUTS 2 units below them; at "Nuts2" the farm types' regions (none: CAPRI's baseline runs without farm types); then every aggregate but "TOP" with at most one region of RSEU mapped to it dropped. NUTS1 is the member state's SRNUTS1 and NUTS2 its regional units RU (baseline/fedtrm_prep.gms, fedtrm_prep.py).

```gams
          option kill=RAGG;
          IF ( SAMEAS(R_LEVL,"TOP"),
*
*             --- the "TOP" level only solve the equation for the member State,
*                without NUTS I or NUTS II regions
*
             RAGG("TOP") = YES;
          elseif ( SAMEAS(R_LEVL,"MS") ),
*
*             --- Member state level: included if there are NUTS I regions or if there are NUTS 2 regions in the Member State
*
              RAGG(MS)    $ (SUM(MAP_RR(MS,NUTS1) $ (NOT SAMEAS(MS,NUTS1)),1) or SUM(MAP_RR(MS,NUTS2) $ (NOT SAMEAS(MS,NUTS2)),1)) = YES;

          elseif ( SAMEAS(R_LEVL,"NUTS1") ),
*
*             --- NUTS 1 level: included if the NUTS I regions comprise NUTS II regions, and if NUTS1 is not equal MS
*
             RAGG(NUTS1) $ (MAP_RR(MS,NUTS1) and (NOT SAMEAS(MS,NUTS1)) and SUM(MAP_RR(NUTS1,NUTS2) $ (NOT SAMEAS(NUTS1,NUTS2)),1)) = YES;

          else
*
*            --- NUTS 2 level: included if farm types are present for the NUTS II region
*
             RAGG(NUTS2)  $ (SUM(Types_to_r(NUTS2,Types),1) and MAP_RR(MS,NUTS2) and CARD(Types)) = YES;
$ifi %FARM_B%==on        MAP_RR(RAGG,Types) $ (Types_to_r(RAGG,TYPES)) = YES;

          );


          RAGG(RAGG) $ (( NOT (SUM(RSEU $ MAP_RR(RAGG,RSEU), 1.)>1.)) and (NOT SAMEAS(RAGG,"TOP"))
$ifi %FARM_B%==on   and not (SUM(Types_to_r(RAGG,Types),1))
          ) = NO;
```

Departures from CAPRI: none.

<a id="e2"></a>
## IF (l. 148-153)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `RUNAGG_RUNR`: The aggregate (CAPRI's RUNAGG) and the units solved below it (RUNR): at "TOP" both the member state; below, the aggregate RAGG and its NUTS 1 units (the member state with NUTS 1 units) or its NUTS 2 units, RAGG itself left out.

```gams
          IF ( SAMEAS(R_LEVL,"TOP"),
*
*             --- First step: adjust requirements for average of member state
*
             RUNAGG(MS)     = YES;
             RUNR  (MS)     = YES;
```

Departures from CAPRI: none (no farm types).

<a id="e3"></a>
## p_aprDistAnimReq (l. 169-194)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `p_aprDistAnimReq_TOP`: The "TOP" level: the requirements' prior mean, the requirement functions' energy and protein raised by a mark-up growing with the member state's surplus of deliveries over requirements and with the animal's assumed inefficiency; the requirements' levels start at the functions'; their standard deviations; the feeds without a maximum share fixed at 0.

```gams
             p_aprDistAnimReq(RUNR,maact,A,REQMSE,"MEAN")   $ p_animReq(RUNR,maact,A,REQMSE) = p_animReq(RUNR,maact,A,REQMSE);

             p_aprDistAnimReq(RUNR,maact,A,REQMSE,"MEAN")   $ (p_animReq(RUNR,maact,A,REQMSE) and (sameas(REQMSE,"ENNE") or sameas(REQMSE,"CRPR")))
                = p_animReq(RUNR,maact,A,REQMSE)

                  * (1.06 + 0.35*(MAX(0.01,p_aprDistAnimReq(MS,"ALL","T",REQMSE,"Mean")-0.06)**4.)
                  *p_aprDistAnimReq("ALL",maact,"T","ALL","StdDev"));

*
*
*            --- starting point for the requirements is "science" = result of requirement function (req_or_man_fnc.gms)

             v_animReq.L(MS,maact,A,REQM) = p_animReq(MS,maact,A,REQM);
*
*            --- standard deviation: assumed general coefficient of variance for requirements
*                                    times original requirements
*                                    times "assumed inefficiency" of maact

             p_aprDistAnimReq(RUNR,maact,A,REQMSE,"StdDev") $ p_animReq(RUNR,maact,A,REQMSE)
                 = p_aprDistAnimReq("ALL","ALL","T",REQMSE,"StdDev") * p_animReq(RUNR,maact,A,REQMSE)
                 * p_aprDistAnimReq("ALL",maact,"T","ALL","StdDev");
*
*            --- fix to zero if no maxshare is defined (e.g. FEED is not allowed for the animal type or not available in the region)
*
             v_feedInpCoeff.FX(RUNR,maact,A,FEED)  $  (NOT p_maxFeedShare(RUNR,maact,A,FEED)) = 0;
             v_feedInpCoeff.L (RUNR,maact,A,FEED)  $  (NOT p_maxFeedShare(RUNR,maact,A,FEED)) = 0;
```

Departures from CAPRI: none (the standard deviations are not read by hpdFeed_, which weighs the requirements by p_animReq, in CAPRI too).

<a id="e4"></a>
## RUNAGG (l. 203-210)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `RUNAGG_RUNR`: The aggregate (CAPRI's RUNAGG) and the units solved below it (RUNR): at "TOP" both the member state; below, the aggregate RAGG and its NUTS 1 units (the member state with NUTS 1 units) or its NUTS 2 units, RAGG itself left out.

```gams
             RUNAGG(RAGG)           = YES;
*
             if ( (SAMEAS(RAGG,MS) and (SUM( MAP_RR(MS,NUTS1) $ (NOT SAMEAS(MS,NUTS1)),1))),
                RUNR(NUTS1) $ MAP_RR(MS,NUTS1) = YES;
             else
                RUNR(NUTS2)    $ (MAP_RR(RAGG,NUTS2)and (SUM( MAP_RR(MS,NUTS2),1)))   = YES;
$ifi %FARM_B%==on   if ((CARD(Types) and SUM(NUTS2 $ SAMEAS(RAGG,NUTS2),1)), RUNR(Types) $ Types_to_r(RAGG,TYPES)    = YES);
                RUNR(RAGG) = NO;
```

Departures from CAPRI: none (no farm types).

<a id="e5"></a>
## p_aprDistAnimReq (l. 224-256)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `p_aprDistAnimReq_regional`: Below "TOP": the units' prior mean of the requirements, the requirement functions' times the aggregate's calibrated over its uncorrected requirement; their standard deviations; the units' feed use started at the aggregate's where it has none; the aggregate's feed use fixed; the units' feeds the aggregate does not feed (its own fodder excepted) and the feeds without a maximum share fixed at 0; the feed aggregates fixed at 0 where none of their feeds may enter, otherwise at least 1e-6, starting at 1.

```gams
             p_aprDistAnimReq(RUNR,maact,A,REQMSE,"MEAN")  $ v_animReq.L(RAGG,maact,A,REQMSE) =

                  p_animReq(RUNR,maact,A,REQMSE)
                    *  p_animReq(RAGG,maact,A,REQMSE)/v_animReq.L(RAGG,maact,A,REQMSE);
*
*            --- standard deviation: expected mean times assumed coefficient of variance for requirements
*                                    times assumed coefficient of variance for animal type
*
             p_aprDistAnimReq(RUNR,maact,A,REQMSE,"StdDev") $ p_animReq(RUNR,maact,A,REQMSE)
                 = p_aprDistAnimReq(RUNR,maact,A,REQMSE,"MEAN")
                    *p_aprDistAnimReq("ALL","ALL","T",REQMSE,"StdDev")*p_aprDistAnimReq("ALL",maact,"T","ALL","StdDev");
*
*            --- feed use per animal initialised from regional aggregate
*
             v_feedInpCoeff.L(RUNR,maact,A,FEED) $ ((SUM(FEED1, v_feedInpCoeff.L(RUNR,maact,A,FEED1)) EQ 0.) and p_technFact(RUNR,maact,"LEVL",A))
               = v_feedInpCoeff.L(RAGG,maact,A,FEED);
*
*            --- fix feed use for regional aggregate
*
             v_feedInpCoeff.FX(RAGG,maact,A,FEED) = v_feedInpCoeff.L(RAGG,maact,A,FEED);
*
*            --- don t allow feed input coefficient in regions if not found in higher aggregate
*                (erases FEDUSEA_ equation), exemption: own produced fodder
*
             v_feedInpCoeff.FX(RUNR,maact,A,FEED) $ ( (NOT FODDIS(FEED)) and (NOT v_feedInpCoeff.L(RAGG,maact,A,FEED))) = 0;
*
*            --- fix to zero if no maxshare (feed not allowed for animal type or not availabe in region)
*
             v_feedInpCoeff.FX(RUNR,maact,A,FEED) $ ( NOT p_maxFeedShare(RUNR,maact,A,FEED)) = 0;
             v_feedInpCoeff.L (RUNR,maact,A,FEED) $ ( NOT p_maxFeedShare(RUNR,maact,A,FEED)) = 0;
             v_feedInpCoeff.FX(RUNR,maact,A,FeedAggr)  $ (NOT SUM(Feed_FeedAggr(Feed,FeedAggr), v_feedInpCoeff.up(RUNR,MAACT,A,FEED))) = 0.;
             v_feedInpCoeff.LO(RUNR,maact,A,FeedAggr)  $ (SUM(Feed_FeedAggr(Feed,FeedAggr), p_maxFeedShare(RUNR,maact,A,FEED))) = 1E-6;
             v_feedInpCoeff.L(RUNR,maact,A,FeedAggr)  $ (SUM(Feed_FeedAggr(Feed,FeedAggr), p_maxFeedShare(RUNR,maact,A,FEED))) = 1;
```

Departures from CAPRI: none (the standard deviations: p_aprDistAnimReq_TOP).

<a id="e6"></a>
## v_actLevl_fix (l. 260-269)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `v_actLevl_fix`: The herds fixed at the data's; the requirements and the feed shares of animals without a herd deleted.

```gams
         v_actLevl.FX(RUNR,maact,A)   = DATA(RUNR,maact,"LEVL","Y") * p_technFact(RUNR,maact,"LEVL",A);
*
*        --- rest of statements is valid for all regional levels
*
*
*        --- delete requirements, minimum and maximum shares if no activity level
*
         p_animReq(RUNR,maact,A,REQM)       $ (NOT v_actLevl.L(RUNR,maact,A))      = 0;
         p_maxFeedShare(RUNR,maact,A,FEED)  $ (NOT v_actLevl.L(RUNR,maact,A))      = 0;
         p_minFeedShare(RUNR,maact,A,FEED)  $ (NOT v_actLevl.L(RUNR,maact,A))      = 0;
```

Departures from CAPRI: none (v_actLevl is fixed: its level is the model's constant).

<a id="e7"></a>
## v_animReq_start (l. 275)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `v_animReq_start`: The requirements' levels start at the requirements (the inequality rows keep them: m_hpdFeed has no inequality requirement rows; the equality rows' levels are the solve's and are recomputed after it, v_animReq_from_ration).

```gams
v_animReq.L(RUNR,maact,A,REQM)     = p_animReq(RUNR,maact,A,REQM);
```

Departures from CAPRI: none.

<a id="e8"></a>
## v_animReq_start_bounds (l. 275-285)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `v_animReq_start_bounds`: The requirements' levels start at the requirement functions', the energy and protein at their prior mean; their bounds 50% to 150% of the prior mean (reversed for a negative requirement).

```gams
        v_animReq.L(RUNR,maact,A,REQM)     = p_animReq(RUNR,maact,A,REQM);
*                ... except for ENNE+CRPR that have been scaled above to reflect the sectoral imbalance
        v_animReq.L(RUNR,maact,A,REQMSE) = p_aprDistAnimReq(RUNR,maact,A,REQMSE,"Mean");
*
*       --- general upper and lower bounds at +50%/50% precent around expected mean
*
        v_animReq.LO(RUNR,maact,A,REQMSE) =  0.5 * p_aprDistAnimReq(RUNR,maact,A,REQMSE,"MEAN") $ p_animReq(RUNR,maact,A,REQMSE);
        v_animReq.UP(RUNR,maact,A,REQMSE) =  1.5 * p_aprDistAnimReq(RUNR,maact,A,REQMSE,"MEAN") $ p_animReq(RUNR,maact,A,REQMSE);
*
        v_animReq.UP(RUNR,maact,A,REQMSE) $ (p_animReq(RUNR,maact,A,REQMSE) LT 0) = 0.5 * p_aprDistAnimReq(RUNR,maact,A,REQMSE,"MEAN");
        v_animReq.lo(RUNR,maact,A,REQMSE) $ (p_animReq(RUNR,maact,A,REQMSE) LT 0) = 1.5 * p_aprDistAnimReq(RUNR,maact,A,REQMSE,"MEAN");
```

Departures from CAPRI: none.

<a id="e9"></a>
## p_feedQuant (l. 311-327)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `p_feedQuant_units`: The units' fodder available: the priors' feed balance (re-aggregated there), the fodder's maximum shares 0 where none is available, the straw the crops' straw output; the fodder no animal may eat at GAMS's EPS (numerically 0 here: nothing later reads it as nonzero, FEDUSES_ needs more than 1e-6).

```gams
         p_feedQuant(RUNR,FODDI)   $ (not sameas("FSTR",FODDI))
*           Note: the following has been reaggregated across regions in fedtrm_prior
            = p_feedBalance(RUNR,FODDI,"allAni","FEDM","FedmSup");

         p_maxFeedShare(RUNR,AACT,A,FODDI) $ ((NOT p_feedQuant(RUNR,FODDI)) and (not sameas("FSTR",FODDI)))  = 0;

*
*        --- during the feed calibration, available straw = GROF.STRA = p_feedQuant.
*            The endogneous v_lossQuant in FEDUSE_ permits losses of straw
*
         p_feedQuant(RUNR,"FSTR")
           = SUM( PACT_TO_O(MPACT,"STRA"), DATA(RUNR,MPACT,"LEVL","Y")*DATA(RUNR,MPACT,"STRA","Y")*0.001);

*       --- attention: the eps is introduced to ensure that the feeding coefficients become zero
*                      when no fodder is produced!
*
         p_feedQuant(RUNR,FODDI) $ (not sum( (maact,a), p_maxFeedShare(RUNR,MAACT,A,FODDI))) = eps;
```

Departures from CAPRI: none.

<a id="e10"></a>
## v_lossQuant_bounds (l. 329-354)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `v_lossQuant_bounds`: The straw's losses: at least 90% of its production at "TOP", 80% below (so at most 10% or 20% may be fed), at most all of it; the member state's at the data's (production less feed use); none where no crop yields straw; no losses of COMF.

```gams
         v_lossQuant.FX(RUNR,"STRA") = 0;
         v_lossQuant.FX(RUNR,"COMF") = 0;
*
*                                     at most 10% on the MS level and 20% on regional level may be fed to animals
         v_lossQuant.LO(RUNR,"STRA") =  DATA(RUNR,"GROF","STRA","Y") * ( 0.90 $ (    SAMEAS(RAGG,"TOP"))
                                                                       + 0.80 $ (NOT SAMEAS(RAGG,"TOP")));
         v_lossQuant.UP(RUNR,"STRA") =  DATA(RUNR,"GROF","STRA","Y");

         v_lossQuant.FX(MS,"STRA") $ (not capreg) = DATA(MS,"GROF","STRA","Y") - DATA(MS,"FEDM","STRA","Y");


*        --- feeding use for straw equals production on farm

         if(SUM((RUNR,TYPES)$SAMEAS(RUNR,TYPES),1),

              DATA(RUNR,"GROF","STRA","Y")$(DATA(RUNR,"GROF","STRA","Y") le 1E-6) = 0;
              p_feedQuant(RUNR,"FSTR") $(DATA(RUNR,"GROF","STRA","Y")    le 1E-6) = 0;

              p_maxFeedShare(RUNR,AACT,A,"FSTR") $ ((DATA(RUNR,"GROF","STRA","Y") le 1E-6) $ p_technFact(RUNR,AACT,"LEVL",A) ) = 0.0;

              v_lossQuant.UP(RUNR,"STRA") $ CAPREG   =  DATA(RUNR,"GROF","STRA","Y");
              v_lossQuant.LO(RUNR,"STRA") $ CAPREG   =  0;
             );

         v_lossQuant.FX(RUNR,"STRA") $ (not sum( (CACT,A), DATA(RUNR,CACT,"LEVL","Y") * p_technFact(RUNR,CACT,"LEVL",A)
                                                                                  * DATA(RUNR,CACT,"STRA","Y"))) = 0;
```

Departures from CAPRI: none (no farm types: the statements of l. 342-351 do not apply; CAPRI's baseline is not capreg).

<a id="e11"></a>
## v_lossQuant_start (l. 386)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `v_lossQuant_start`: The straw's losses start at 95% of its production.

```gams
v_lossQuant.L(RUNR,"STRA") = 0.95 * DATA(RUNR,"GROF","STRA","Y");
```

Departures from CAPRI: none.

<a id="e12"></a>
## p_second (l. 398-420)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `start_values`: The start: the requirements at the requirement functions', the feed input coefficients at their prior mean (CAPRI's uniform(1, 1) draws are 1: randomStartVal is off); no restart point (CAPRI's mefed file of an earlier baseline is not in the material, p_fedtrmHasIniPoint 0, l. 36-37).

```gams
         p_second =Gsecond(jnow);
*         display p_second;
         p_count = 0;
         loop(lines $ (p_count lt p_second),
*            only REQSE_ is part of model (former REQSN_ is discarded)         default is: uniLow=uniUpp=1
         v_animReq.L(RUNR,maact,A,REQMSE)  = p_animReq(RUNR,maact,A,REQMSE)  * uniform(%UniLow%,%UniUpp%);
         v_feedInpCoeff.L(RUNR,maact,A,FEED) = p_feedInpCoeff(RUNR,maact,A,Feed,"Mean")  * uniform(%UniLow%,%UniUpp%);
*            Increasing by (eg) 10 implies that we pick one of 60/10=6 possible sets of random numbers
*            (=> repeated runs use different sets of random numbers depending on system second)
*            Increasing by 60 implies that we pick one of 60/60=1 possible sets of random numbers
*            (=> repeated runs use different always the same set of random numbers)
         p_count = p_count +60;
         );

*        Use start values from previous solve if available

         v_animReq.L(RUNR,maact,A,REQMSE)    $ p_fedtrmHasIniPoint(MS) = p_animReqCopy(RUNR,maact,A,REQMSE);
         v_animReq.L(RAGG,"ALL","T",REQMSE)  $ p_fedtrmHasIniPoint(MS) = p_animReqCopy(RAGG,"ALL","T",REQMSE);
*       ... and if old start value was > 0 because that might be a very bad starting point:
         v_feedInpCoeff.L(RUNR,maact,A,FEED) $ (p_fedtrmHasIniPoint(MS) $ p_feedInpCoeffLoad(RUNR,maact,A,FEED))
                                             = p_feedInpCoeffLoad(RUNR,maact,A,FEED) $ p_maxFeedShare(RUNR,maact,A,FEED);
         v_feedCost.L(RUNR,maact,A)          $ p_fedtrmHasIniPoint(MS) = p_feedCostLoad(RUNR,maact,A);
         v_lossQuant.L(RUNR,"STRA")          $ p_fedtrmHasIniPoint(MS) = p_lossQuantLoad(RUNR,"STRA");
```

Departures from CAPRI: the loop over lines runs once; in CAPRI it runs once unless the system clock's second is 0 (p_second = 0: then not at all, and the start stays at the earlier statements').

<a id="e13"></a>
## v_feedInpCoeff_aggregates_start (l. 422-435)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `v_feedInpCoeff_aggregates_start`: The feed aggregates start at the sum of their feeds; the feeds without a maximum share fixed at 0; the aggregates' bounds (_feed_aggregates_bounds).

```gams
         v_feedInpCoeff.L(RUNR,maact,A,FEEDAggr) = sum(FEED_FEEDAggr(FEED,FEEDAggr), v_feedInpCoeff.L(RUNR,maact,A,FEED));
*
*
         v_animReq.l(RUNAGG,"ALL","T",REQMSE)
          $  (SUM( (RUNR,maact,A) $ p_aprDistAnimReq(RUNR,maact,A,REQMSE,"Mean"), v_actLevl.L(RUNR,maact,A) * p_aprDistAnimReq(RUNR,maact,A,REQMSE,"MEAN")))
          =   SUM( (RUNR,maact,A) $ p_aprDistAnimReq(RUNR,maact,A,REQMSE,"Mean"), v_actLevl.L(RUNR,maact,A) * v_animReq.L(RUNR,maact,A,REQMSE))
            / SUM( (RUNR,maact,A) $ p_aprDistAnimReq(RUNR,maact,A,REQMSE,"Mean"), v_actLevl.L(RUNR,maact,A) * p_aprDistAnimReq(RUNR,maact,A,REQMSE,"MEAN"));
*
*
         v_feedInpCoeff.FX(RUNR,maact,A,FEED)  $ (NOT p_maxFeedShare(RUNR,maact,A,FEED)) = 0.;
         v_feedInpCoeff.L(RUNR,maact,A,FEED)   $ (NOT p_maxFeedShare(RUNR,maact,A,FEED)) = 0.;
         v_feedInpCoeff.FX(RALL,maact,A,FeedAggr)  $ (NOT SUM(Feed_FeedAggr(Feed,FeedAggr), v_feedInpCoeff.up(RALL,MAACT,A,FEED))) = 0.;
         v_feedInpCoeff.LO(RUNR,maact,A,FeedAggr)  $ (SUM(Feed_FeedAggr(Feed,FeedAggr), p_maxFeedShare(RUNR,maact,A,FEED))) = 1E-6;
         v_feedInpCoeff.L(RUNR,maact,A,FeedAggr)  $ (SUM(Feed_FeedAggr(Feed,FeedAggr), p_maxFeedShare(RUNR,maact,A,FEED))) = 1;
```

Departures from CAPRI: the level of v_animReq(RUNAGG, "ALL", "T", REQMSE) (l. 425-428) is not set: it is MEANDEV_'s variable, a row not in m_hpdFeed, and only CAPRI's restart copy reads it.

<a id="e14"></a>
## v_feedQuantReg_bounds (l. 439-452)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `v_feedQuantReg_bounds`: The fodder's use starts at the coefficients' and is held within 0.1% of the available (straw free; FEDUSES_ fixes what is given); the fodder's minimum shares dropped where hardly any is available; the feeds' use starts at the coefficients' (straw with its losses).

```gams
         v_feedQuantReg.L(RUNR,FODDI)
             = SUM( (maact,A) $ p_maxFeedShare(RUNR,maact,A,FODDI), v_feedInpCoeff.L(RUNR,maact,A,FODDI)*v_actLevl.L(RUNR,maact,A)) / 1000.;

         v_feedQuantReg.LO(RUNR,FODDI) $ (NOT SAMEAS(FODDI,"FSTR")) = p_feedQuant(RUNR,FODDI) * 0.999;
         v_feedQuantReg.UP(RUNR,FODDI) $ (NOT SAMEAS(FODDI,"FSTR")) = MAX(p_feedQuant(RUNR,FODDI) * 1.001,p_feedQuant(RUNR,FODDI) + 1.E-6);
*        MaK probably outdated - p_minfeedshare is not used any more in allocation under this specification
         p_minFeedShare(RUNR,MAACT,A,FODDI) $ (p_feedQuant(RUNR,FODDI) le 1.E-3) = 0;

*
         OPTION p_aprDistAnimReq:3:4:1;
*
         v_feedQuantReg.L(RUNR,FEED)
           = SUM( (maact,A) $ p_maxFeedShare(RUNR,maact,A,FEED),
                v_feedInpCoeff.L(RUNR,maact,A,FEED)*v_actLevl.L(RUNR,maact,A)) / 1000. + v_lossQuant.L(RUNR,"STRA") $ SAMEAS(FEED,"FSTR");
```

Departures from CAPRI: none.

<a id="e15"></a>
## v_feedInpCoeff_soft_bounds (l. 482-525)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `v_feedInpCoeff_soft_bounds`: The feed input coefficients' bounds, turned into soft bounds: a lower bound of 10% of the prior mean (below the top, at most 75% of the aggregate's), an upper one of four times the prior mean (at least 35 t, 45 t for hens); an animal fed in one unit only takes the aggregate's coefficient (within 1%); the feeds without a maximum share fixed at 0; the limits kept as the objective's UppLim and LowLim, the upper bound then lifted and the lower one kept at 10% of it at "TOP", 0.1% at "MS" and 0 below (straw: 0); the start kept ("ini") for later solves.

```gams
         v_feedInpCoeff.LO(RUNR,maact,A,FEED)
                                              = MIN(0.1 * p_feedInpCoeff(RUNR,maact,A,FEED,"MEAN"),
                                                    0.75 * SUM(RUNAGG, v_feedInpCoeff.LO(RUNAGG,maact,A,FEED)))
                                              $      SUM(RUNAGG $ (v_feedInpCoeff.LO(RUNAGG,maact,A,FEED) gt 0),1)
                                              +  (0.1 * p_feedInpCoeff(RUNR,maact,A,FEED,"MEAN"))
                                              $ (NOT SUM(RUNAGG $ (v_feedInpCoeff.LO(RUNAGG,maact,A,FEED) gt 0),1));

         v_feedInpCoeff.UP(RUNR,maact,A,FEED) = MAX(4 * p_feedInpCoeff(RUNR,maact,A,FEED,"MEAN"), 35000 + 10000 $ sameas(maact,"HENS"));

*             In case that some mAACT is only produced in one RUNR of the current RAGG (has been solved previously)
*             the lower level feed input coeffs in RUNR have to be identical to those in the RAGG region due to FEDUSEA_

         v_feedInpCoeff.LO(RUNR,maact,A,FEED) $ ((sum(runr1 $ p_maxFeedShare(RUNR1,maact,A,FEED),1) eq 1) $ (card(runr) gt 1))
                                              = 0.99 * v_feedInpCoeff.L(RAGG,maact,A,FEED) ;
         v_feedInpCoeff.UP(RUNR,maact,A,FEED) $ ((sum(runr1 $ p_maxFeedShare(RUNR1,maact,A,FEED),1) eq 1) $ (card(runr) gt 1))
                                              = 1.01 * v_feedInpCoeff.L(RAGG,maact,A,FEED) ;
         v_feedInpCoeff.l(RUNR,maact,A,FEED) $ ((sum(runr1 $ p_maxFeedShare(RUNR1,maact,A,FEED),1) eq 1) $ (card(runr) gt 1))
                                              = v_feedInpCoeff.L(RAGG,maact,A,FEED) ;

         v_feedInpCoeff.FX(RALL,maact,A,FEED)  $ (NOT p_maxFeedShare(RALL,maact,A,FEED)) = 0.;
         v_feedInpCoeff.L(RALL,maact,A,FEED)   $ (NOT p_maxFeedShare(RALL,maact,A,FEED)) = 0.;
         v_feedInpCoeff.FX(RALL,maact,A,FeedAggr)  $ (NOT SUM(Feed_FeedAggr(Feed,FeedAggr), v_feedInpCoeff.up(RALL,MAACT,A,FEED))) = 0.;
         v_feedInpCoeff.LO(RUNR,maact,A,FeedAggr)  $ (SUM(Feed_FeedAggr(Feed,FeedAggr), p_maxFeedShare(RUNR,maact,A,FEED))) = 1E-6;
         v_feedInpCoeff.L(RUNR,maact,A,FeedAggr)  $ (SUM(Feed_FeedAggr(Feed,FeedAggr), p_maxFeedShare(RUNR,maact,A,FEED))) = 1;

         p_feedInpCoeff(RUNR,MAACT,A,FEED,"uppLim") $ (  v_feedInpCoeff.range(RUNR,maact,A,FEED)
                                                       $ (v_feedInpCoeff.UP(RUNR,maact,A,FEED) lt inf)
                                                       $ (v_feedInpCoeff.UP(RUNR,maact,A,FEED) gt 0))
             = v_feedInpCoeff.UP(RUNR,maact,A,FEED);

         p_feedInpCoeff(RUNR,MAACT,A,FEED,"lowLim") $ (  v_feedInpCoeff.range(RUNR,maact,A,FEED)
                                                       $ (v_feedInpCoeff.lo(RUNR,maact,A,FEED) gt 0))
             = v_feedInpCoeff.lo(RUNR,maact,A,FEED);

         v_feedInpCoeff.UP(RUNR,maact,A,FEED) $ p_feedInpCoeff(RUNR,MAACT,A,FEED,"uppLim") = inf;
*             Lower bounds close to zero are maintained as this turned out to help the solver
         v_feedInpCoeff.lo(RUNR,maact,A,FEED) $ p_feedInpCoeff(RUNR,MAACT,A,FEED,"lowLim")
             = p_feedInpCoeff(RUNR,MAACT,A,FEED,"lowLim")
             * ( 1.E-1 $ ( (not sameas(feed,"fstr")) $ SAMEAS(R_LEVL,"TOP"))
               + 1.E-3 $ ( (not sameas(feed,"fstr")) $ SAMEAS(R_LEVL,"MS")));
*         v_feedInpCoeff.lo(RUNR,maact,A,FEED) $ p_feedInpCoeff(RUNR,MAACT,A,FEED,"lowLim") = 0;

*             Initial values are stored for checking and for additioanl soluiton attempts in case of infeasibilities
         p_feedInpCoeff(RUNR,MAACT,A,FEED,"ini") $ v_feedInpCoeff.l(RUNR,maact,A,FEED) = v_feedInpCoeff.l(RUNR,maact,A,FEED);
```

Departures from CAPRI: none.

<a id="e16"></a>
## if (l. 585-587)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `calibrate_RAGG`: One aggregate: its set-up, the first solve, then CAPRI's REPEAT until its solution is kept: after an infeasible solve the bounds relaxed and solved again (at most p_nSolveMax times, then CAPRI aborts); after one with tiny coefficients these fixed at 0 and solved again; otherwise the results stored.

```gams
if ( p_nSolved(ragg) gt (p_nSolveMax+1), abort "Internal error, probably no model solution returned in %system.fn%, line %system.incline%");

if ( ((m_hpdFeed.numinfes > 0) OR (m_hpdFeed.modelstat eq 4)) and (p_nSolved(RAGG) <= p_nSolveMax),
```

Departures from CAPRI: the aggregates of a level are solved one after the other, where CAPRI's grid mode solves them in parallel (their units are disjoint: the same result); an aggregate still infeasible after p_nSolveMax solves raises an error, CAPRI's abort.

<a id="e17"></a>
## relax_infeasible (l. 656-680)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `relax_infeasible`: After an infeasible solve (p_BoundOpening is 0: no opening by marginals): the start restored; after 5 solves the lower soft bounds' remaining floor cut tenfold, after 10 removed; the feeds without a maximum share fixed at 0 and the aggregates' bounds again; after 15 solves the requirements within 30% to 170% of their prior mean.

```gams
*
*            --- restore initial values for several solution attempts
*
             v_feedInpCoeff.l(RUNR,maact,A,FEED) = p_feedInpCoeff(RUNR,MAACT,A,FEED,"ini");

*                Should not contrain feasibility (or confuse the solver):
             v_feedCost.LO(RUNR,maact,A) = 0;

*                After x trials we further relax the lower bounds here, but independent from marginals and for all coefficients
             v_feedInpCoeff.lo(RUNR,maact,A,FEED)  $ (p_feedInpCoeff(RUNR,MAACT,A,FEED,"lowLim") $ (p_nSolved(RAGG) gt 5))
               = v_feedInpCoeff.lo(RUNR,maact,A,FEED)  / 10;
             v_feedInpCoeff.lo(RUNR,maact,A,FEED)  $ (p_feedInpCoeff(RUNR,MAACT,A,FEED,"lowLim") $ (p_nSolved(RAGG) gt 10))
               = 0;
             v_feedInpCoeff.FX(RALL,maact,A,FEED)  $ (NOT p_maxFeedShare(RALL,maact,A,FEED)) = 0.;
             v_feedInpCoeff.L(RALL,maact,A,FEED)   $ (NOT p_maxFeedShare(RALL,maact,A,FEED)) = 0.;
             v_feedInpCoeff.FX(RALL,maact,A,FeedAggr)  $ (NOT SUM(Feed_FeedAggr(Feed,FeedAggr), v_feedInpCoeff.up(RALL,MAACT,A,FEED))) = 0.;
             v_feedInpCoeff.LO(RUNR,maact,A,FeedAggr)  $ (SUM(Feed_FeedAggr(Feed,FeedAggr), p_maxFeedShare(RUNR,maact,A,FEED))) = 1E-6;
             v_feedInpCoeff.L(RUNR,maact,A,FeedAggr)  $ (SUM(Feed_FeedAggr(Feed,FeedAggr), p_maxFeedShare(RUNR,maact,A,FEED))) = 1;
*
*                After y trials also relax the bounds on requirements, again independent from marginals and for all animals
             v_animReq.LO(RUNR,maact,A,REQMSE) $ (p_nSolved(RAGG) gt 15)  =  0.3 * p_aprDistAnimReq(RUNR,maact,A,REQMSE,"MEAN") $ p_animReq(RUNR,maact,A,REQMSE);
             v_animReq.UP(RUNR,maact,A,REQMSE) $ (p_nSolved(RAGG) gt 15)  =  1.7 * p_aprDistAnimReq(RUNR,maact,A,REQMSE,"MEAN") $ p_animReq(RUNR,maact,A,REQMSE);
*
             v_animReq.UP(RUNR,maact,A,REQMSE) $ ((p_animReq(RUNR,maact,A,REQMSE) LT 0) $ (p_nSolved(RAGG) gt 15) )= 0.3 * p_aprDistAnimReq(RUNR,maact,A,REQMSE,"MEAN");
             v_animReq.lo(RUNR,maact,A,REQMSE) $ ((p_animReq(RUNR,maact,A,REQMSE) LT 0) $ (p_nSolved(RAGG) gt 15) )= 1.7 * p_aprDistAnimReq(RUNR,maact,A,REQMSE,"MEAN");
```

Departures from CAPRI: v_feedCost's lower bound (l. 662) is not set: CST_ is left out.

<a id="e18"></a>
## elseif (l. 714-716)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `calibrate_RAGG`: One aggregate: its set-up, the first solve, then CAPRI's REPEAT until its solution is kept: after an infeasible solve the bounds relaxed and solved again (at most p_nSolveMax times, then CAPRI aborts); after one with tiny coefficients these fixed at 0 and solved again; otherwise the results stored.

```gams
elseif (    sum((RUNR,maact,A,FEED) $ ( (v_feedInpCoeff.L(RUNR,maact,A,FEED) LE 1.E-6)
                                      $ (v_feedInpCoeff.L(RUNR,maact,A,FEED) NE 0)),  1)
       and (p_nSolved(RAGG) <= p_nSolveMax)),
```

Departures from CAPRI: the aggregates of a level are solved one after the other, where CAPRI's grid mode solves them in parallel (their units are disjoint: the same result); an aggregate still infeasible after p_nSolveMax solves raises an error, CAPRI's abort.

<a id="e19"></a>
## elseif (l. 714-724)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `fix_tiny_coefficients`: Where the solution has feed input coefficients of at most 1e-6 but not 0, all coefficients of at most 1e-6 are fixed at 0 for one more solve (CAPRI: tiny values trouble the later PMP calibration). Returns whether any was.

```gams
         elseif (    sum((RUNR,maact,A,FEED) $ ( (v_feedInpCoeff.L(RUNR,maact,A,FEED) LE 1.E-6)
                                               $ (v_feedInpCoeff.L(RUNR,maact,A,FEED) NE 0)),  1)
                and (p_nSolved(RAGG) <= p_nSolveMax)),
*                and (p_nSolved(RAGG) <= 50)),
*
*           --- if the solution produces very small feed input coefficients, set to zero and resolve
*               MaK: It might happen that some tiny values are sometimes a bit above or below the 1E-6 depending on the gams version, start value or .....
*                    This leads to INF percenatge changes in the sensitivity tests, but avoids problems in pmp calibration (small values can create trouble there)
*
            v_feedInpCoeff.L (RUNR,maact,A,FEED) $ (v_feedInpCoeff.L(RUNR,maact,A,FEED) LE 1.E-6) = 0;
            v_feedInpCoeff.FX(RUNR,maact,A,FEED) $ (v_feedInpCoeff.L(RUNR,maact,A,FEED) LE 1.E-6) = 0;
```

Departures from CAPRI: none. With IPOPT's interior solution a coefficient CONOPT would leave at its bound 0 ends slightly above it, so this re-solve is the rule here, not the exception.

<a id="e20"></a>
## elseif (l. 735)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `calibrate_RAGG`: One aggregate: its set-up, the first solve, then CAPRI's REPEAT until its solution is kept: after an infeasible solve the bounds relaxed and solved again (at most p_nSolveMax times, then CAPRI aborts); after one with tiny coefficients these fixed at 0 and solved again; otherwise the results stored.

```gams
elseif ( ( m_hpdFeed.numinfes > 0) OR (m_hpdFeed.modelstat eq 4) ),
```

Departures from CAPRI: the aggregates of a level are solved one after the other, where CAPRI's grid mode solves them in parallel (their units are disjoint: the same result); an aggregate still infeasible after p_nSolveMax solves raises an error, CAPRI's abort.

<a id="e21"></a>
## calibrate_RAGG (l. 753-755)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `calibrate_RAGG`: One aggregate: its set-up, the first solve, then CAPRI's REPEAT until its solution is kept: after an infeasible solve the bounds relaxed and solved again (at most p_nSolveMax times, then CAPRI aborts); after one with tiny coefficients these fixed at 0 and solved again; otherwise the results stored.

```gams
    abort "infeasibilities in feed calibration in %system.fn%, line %system.incline%";

else
```

Departures from CAPRI: the aggregates of a level are solved one after the other, where CAPRI's grid mode solves them in parallel (their units are disjoint: the same result); an aggregate still infeasible after p_nSolveMax solves raises an error, CAPRI's abort.

<a id="e22"></a>
## v_animReq_DRMX (l. 762-763)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `v_animReq_DRMX`: The maximum dry matter intake at least 1.2 times the minimum (it is negative: at most -1.2 x DRMN).

```gams
v_animReq.L(RUNR,maact,A,"DRMX")  $ v_animReq.L(RUNR,maact,A,"DRMX") =
     MIN(v_animReq.L(RUNR,maact,A,"DRMX"),-(v_animReq.L(RUNR,maact,A,"DRMN") * 1.2));
```

Departures from CAPRI: none.

<a id="e23"></a>
## DATA (l. 767-785)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `DATA_straw`: The straw's balance in the data after the solve: the straw fed (FSTR's production) the use less the losses, the losses, and the balance's positions and unit values that follow.

```gams
            DATA(RUNR,"GROF","FSTR","Y") = v_feedQuantReg.L(RUNR,"FSTR") - v_lossQuant.L(RUNR,"STRA");
            DATA(RUNR,"LOSF","STRA","Y") $ DATA(RUNR,"GROF","STRA","Y")
                                         = v_lossQuant.L(RUNR,"STRA");

            DATA(RUNR,"LOSF","STRA","CUR") = DATA(RUNR,"LOSF","STRA","Y");
            DATA(RUNR,"GROF","STRA","CUR") = DATA(RUNR,"GROF","STRA","Y");
            DATA(RUNR,"STCM","STRA","Y") = 0;
            DATA(RUNR,"NETF","FSTR","Y") = DATA(RUNR,"GROF","FSTR","Y");
            DATA(RUNR,"NETF","STRA","Y") = DATA(RUNR,"GROF","FSTR","Y");
            DATA(RUNR,"FEDM","FSTR","Y") = DATA(RUNR,"GROF","FSTR","Y");
            DATA(RUNR,"FEDM","STRA","Y") = DATA(RUNR,"GROF","FSTR","Y");
            DATA(RUNR,"DOMM","STRA","Y") = DATA(RUNR,"GROF","FSTR","Y");
            DATA(RUNR,"MAPR","STRA","Y") = DATA(RUNR,"NETF","STRA","Y");
*
            DATA(RUNR,"UVAG","STRA","Y") $ DATA(RUNR,"GROF","STRA","Y")
                                         = DATA(RUNR,"UVAP","STRA","Y") * DATA(RUNR,"NETF","STRA","Y")/DATA(RUNR,"GROF","STRA","Y");
            DATA(RUNR,"UVAP","FSTR","Y") = DATA(RUNR,"UVAP","STRA","Y");
            DATA(RUNR,"UVAB","FSTR","Y") = DATA(RUNR,"UVAP","STRA","Y");
            DATA(RUNR,"UVAG","FSTR","Y") = DATA(RUNR,"UVAP","STRA","Y");
```

Departures from CAPRI: none; the "CUR" positions (l. 771-772) are not kept: the port's DATA is the year's ("Y").

<a id="e24"></a>
## v_animReq_from_ration (l. 789-802)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `v_animReq_from_ration`: The uncorrected requirements kept (CAPRI keeps them in v_animReq.Scale); the energy and protein requirements recomputed from the solution's ration per day; the inequality requirements at the ration's where it is lower.

```gams
            v_animReq.Scale(RUNR,maact,A,REQMSE) = p_animReq(RUNR,maact,A,REQMSE);
*
*           --- recalculate requirements for equality restriction from feeding coefficients to
*               avoid tiny infeasibilities in calibration step
*
            v_animReq.l(RUNR,maact,A,REQMSE) $ p_animProdDays(RUNR,maact,A)
                          = SUM(FEED $ p_maxFeedShare(RUNR,maact,A,FEED), v_feedInpCoeff.L(RUNR,maact,A,FEED)
                              * SUM(R_RAGG(RUNR,MSACT),DATA(MSACT,REQMSE,FEED,"Y")))/p_animProdDays(RUNR,maact,A);

*
            v_animReq.l(RUNR,maact,A,REQMSN) $ (p_animProdDays(RUNR,maact,A) and v_animReq.l(RUNR,maact,A,REQMSN))
                          =  MIN(v_animReq.l(RUNR,maact,A,REQMSN),
                              SUM(FEED $ p_maxFeedShare(RUNR,maact,A,FEED), v_feedInpCoeff.L(RUNR,maact,A,FEED)
                                 * SUM(R_RAGG(RUNR,MSACT),DATA(MSACT,REQMSN,FEED,"Y")))/p_animProdDays(RUNR,maact,A));
```

Departures from CAPRI: none.

<a id="e25"></a>
## p_animReq (l. 807-812)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `p_animReq_calibrated`: The calibrated energy and protein requirements stored on p_animReq, the uncorrected ones on the levels.

```gams
            p_animReq(RUNR,maact,A,REQMSE) $ DATA(RUNR,maact,"LEVL","Y") = v_animReq.L(RUNR,maact,A,REQMSE);
*
*            --- assign the UNCORRECTED requirements to v_animReq.L
*
            v_animReq.L(RUNR,maact,A,REQMSE)     = v_animReq.Scale(RUNR,maact,A,REQMSE);
            v_animReq.Scale(RUNR,maact,A,REQMSE) = 0.;
```

Departures from CAPRI: none.

<a id="e26"></a>
## DATA (l. 816-846)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_cal_pw.py`, `DATA_feeding`: The calibration's result stored in the data: the requirements and the feed per head, the days, the feed produced and its net supply; the units' priors deleted.

```gams
            DATA(RUNR,maact,REQSR,"Y") = SUM(A, p_animReq(RUNR,maact,A,REQSR) * p_technFact(RUNR,maact,"LEVL",A ));
*
*           --- store feeding per head in data matrix
*
            DATA(RUNR,maact,FEED,"Y") = SUM(A, v_feedInpCoeff.L(RUNR,maact,A,FEED) * p_technFact(RUNR,maact,"LEVL",A ));
*
*           --- store feeding cost per head in data matrix
*
            DATA(RUNR,maact,"FEED","Y") = SUM(A, v_feedCost.L(RUNR,maact,A) * p_technFact(RUNR,maact,"LEVL",A));

            DATA(RUNR,DACT,"FEED","Y") $ (DATA(RUNR,DACT,"LEVL","Y") gt eps)
               = SUM( DACT_TO_PACT(DACT,MACT), DATA(RUNR,MACT,"FEED","Y")*DATA(RUNR,MACT,"LEVL","Y"))/DATA(RUNR,DACT,"LEVL","Y");
*
            p_technFact(RUNR,maact,"FEED",A) $ DATA(RUNR,maact,"FEED","Y")
                = v_feedCost.L(RUNR,maact,A) / DATA(RUNR,maact,"FEED","Y") - 1.;
*
*           --- store days
*
            DATA(RUNR,maact,"CATT","Y") = SUM(A, p_animProdDays(RUNR,maact,A) * p_technFact(RUNR,maact,"LEVL",A));
            DATA(RUNR,maact,"DAYS","Y") = DATA(RUNR,maact,"CATT","Y");
*
*           --- store total production, including v_lossQuant
*
            DATA(RUNR,"GROF",FEED,"Y")      = SUM( maact, DATA(RUNR,maact,FEED,"Y") * DATA(RUNR,maact,"LEVL","Y")) * 0.001;
*
            DATA(RUNR,"NETF",FEED_TRD,"Y")  = DATA(RUNR,"GROF",FEED_TRD,"Y");
*
            p_aprDistAnimReq(RUNR,maact,A,REQMSE,"Mean")    = 0.;
            p_aprDistAnimReq(RUNR,maact,A,REQMSE,"StdDev")  = 0.;
            p_aprDistFeedCost(RUNR,maact,A,"Mean")         = 0.;
            p_aprDistFeedCost(RUNR,maact,A,"StdDev")       = 0.;
```

Departures from CAPRI: the feed cost per head (DATA "FEED", p_technFact "FEED", l. 824-830), its prior p_aprDistFeedCost (l. 845-846) and the "Penalty" row (l. 847-853) are not written: CST_ and v_feedCost are left out (capri_mod/feed/equations/fedtrm_mod_pw.py).
