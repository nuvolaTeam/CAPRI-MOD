# feed/fedtrm_prior_pw.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/feed/fedtrm_prior_pw.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 18 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [61-62](#e1) | `p_FeedAggrPrior` | `capri_mod.feed.equations.fedtrm_prior_pw.p_FeedAggrPrior_rough_total` | ported |
| [67-82](#e2) | `p_feedBalance` | `capri_mod.feed.equations.fedtrm_prior_pw.p_feedBalance_AnimReq` | ported |
| [85-92](#e3) | `p_feedBalance` | `capri_mod.feed.equations.fedtrm_prior_pw.p_feedBalance_allAni_AnimReq` | ported |
| [95](#e4) | `p_feedBalance` | `capri_mod.feed.equations.fedtrm_prior_pw.p_feedBalance_FedmSup` | ported |
| [98-111](#e5) | `p_feedBalance` | `capri_mod.feed.equations.fedtrm_prior_pw.p_feedBalance_FedmSupOri` | ported |
| [114-119](#e6) | `p_feedBalance` | `capri_mod.feed.equations.fedtrm_prior_pw.p_feedBalance_FedmSup_reaggregated` | ported |
| [122-124](#e7) | `p_feedBalance` | `capri_mod.feed.equations.fedtrm_prior_pw.p_feedBalance_FSTR` | ported |
| [127-128](#e8) | `p_feedBalance` | `capri_mod.feed.equations.fedtrm_prior_pw.p_feedBalance_FedmSup_contents` | ported |
| [162-189](#e9) | `p_feedBalance` | `capri_mod.feed.equations.fedtrm_prior_pw.p_feedBalance_rounds` | ported |
| [192-197](#e10) | `p_feedBalance` | `capri_mod.feed.equations.fedtrm_prior_pw.p_feedInpCoeffDRMA_adjusted` | ported |
| [200-203](#e11) | `p_feedQuantDRMA` | `capri_mod.feed.equations.fedtrm_prior_pw.p_feedQuantDRMA_FEDM` | ported |
| [206-211](#e12) | `p_FeedShareInAggr` | `capri_mod.feed.equations.fedtrm_prior_pw.p_FeedShareInAggr_RegMean` | ported |
| [218-220](#e13) | `p_feedInpCoeffDRMA` | `capri_mod.feed.equations.fedtrm_prior_pw.p_feedInpCoeffDRMA_PRIOR` | ported |
| [223-232](#e14) | `p_feedQuantDRMA` | `capri_mod.feed.equations.fedtrm_prior_pw.p_feedInpCoeffDRMA_Mean` | ported |
| [238-242](#e15) | `p_feedInpCoeff` | `capri_mod.feed.equations.fedtrm_prior_pw.p_feedInpCoeff_Mean_STDE` | ported |
| [245-247](#e16) | `p_feedInpCoeff` | `capri_mod.feed.equations.fedtrm_prior_pw.p_feedInpCoeff_Mean_national` | ported |
| [252](#e17) | `p_maxFeedShare` | `capri_mod.feed.equations.fedtrm_prior_pw.p_maxFeedShare_prior_not_positive` | ported |
| [256-265](#e18) | `p_feedInpCoeff` | `capri_mod.feed.equations.fedtrm_prior_pw.p_feedInpCoeff_STDE_rest` | ported |

<a id="e1"></a>
## p_FeedAggrPrior (l. 61-62)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prior_pw.py`, `p_FeedAggrPrior_rough_total`: The roughage's expected share the rest of the concentrates' and the other feeds'; the total's share 1.

```gams
p_FeedAggrPrior(maact,"FeedRough","shInAact") = 1 - p_FeedAggrPrior(maact,"FeedCons","shInAact") - p_FeedAggrPrior(maact,"FeedOth","shInAact");
p_FeedAggrPrior(maact,"FeedTotal","shInAact") = 1;
```

Departures from CAPRI: none.

<a id="e2"></a>
## p_feedBalance (l. 67-82)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prior_pw.py`, `p_feedBalance_AnimReq`: The member state's yearly requirements per animal (ENNE, CRPR, DRMA); its dry matter intake bounded by the energy requirement at the total ration's maximum and minimum energy density.

```gams
p_feedBalance(MS,"FeedTotal",maact,ReqPrior,"AnimReq")   = p_animReq(MS,maact,"T",ReqPrior) * p_animProdDays(MS,maact,"T");


*  for some animal types the DRMA calculated in requirement functions are rather inconsistent with energy requirements
*  ---> adjust DRMA if it is not in line with a ENNE
*
p_feedBalance(MS,"FeedTotal",maact,"DRMA_AnimReq","AnimReq")
  = p_animReq(MS,maact,"T","DRMA") * p_animProdDays(MS,maact,"T");
p_feedBalance(MS,"FeedTotal",maact,"DRMA_UppLim","AnimReq")
  = p_animReq(MS,maact,"T","ENNE")/ p_nutContFeed(MS,MAACT,"T","ENNE","FeedTotal","Min") * p_animProdDays(MS,maact,"T");
p_feedBalance(MS,"FeedTotal",maact,"DRMA_LowLim","AnimReq")
  = p_animReq(MS,maact,"T","ENNE") / p_nutContFeed(MS,MAACT,"T","ENNE","FeedTotal","Max")  * p_animProdDays(MS,maact,"T");

p_feedBalance(MS,"FeedTotal",maact,"DRMA","AnimReq")
  = MAX(p_feedBalance(MS,"FeedTotal",maact,"DRMA_LowLim","AnimReq"),
        MIN(p_feedBalance(MS,"FeedTotal",maact,"DRMA_UppLim","AnimReq"), p_feedBalance(MS,"FeedTotal",maact,"DRMA_AnimReq","AnimReq")));
```

Departures from CAPRI: none.

<a id="e3"></a>
## p_feedBalance (l. 85-92)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prior_pw.py`, `p_feedBalance_allAni_AnimReq`: The member state's total requirements, and its dry matter intake by feed aggregate at the expected shares.

```gams
p_feedBalance(MS,"FeedTotal","allAni",ReqPrior,"AnimReq" )
  = sum((maact), p_feedBalance(MS,"FeedTotal",maact,ReqPrior,"AnimReq") * DATA(MS,maact,"LEVL","Y") / 1000);

* split total requirements to feed aggregates using prior expectations
* (i.e. How much DRMA is expected to be required by roughage, concentrate feed and other feed
p_feedBalance(MS,FeedAggr,"allAni","DRMA","AnimReq")
   = sum((maact), p_FeedAggrPrior(maact,FeedAggr,"shInAact")
   * p_feedBalance(MS,"FeedTotal",maact,"DRMA","AnimReq") * DATA(MS,maact,"LEVL","Y") / 1000);
```

Departures from CAPRI: none.

<a id="e4"></a>
## p_feedBalance (l. 95)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prior_pw.py`, `p_feedBalance_FedmSup`: The feeds' supply of every unit: DATA's feed use.

```gams
p_feedBalance(RallInMS,FEED,"allAni","FEDM","FedmSup") = DATA(RallInMS,"FEDM",FEED,"Y");
```

Departures from CAPRI: none.

<a id="e5"></a>
## p_feedBalance (l. 98-111)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prior_pw.py`, `p_feedBalance_FedmSupOri`: The fodder's supply of every unit (straw apart): the fodder outputs' production less the member state's loss rate, the silage maize less the share of energy maize.

```gams
p_feedBalance(RallInMS,FODDI,"allAni","FEDM","FedmSupOri")    $ (not sameas("FSTR",FODDI))
   = SUM( (MPACT,FODDO) $ (FEED_TO_O(FODDI,FODDO) and DATA(RallInMS,"GROF",FODDO,"Y")),
*          correct for losses and non feed use (exogenous demand)
*          In the database exogenous demand is stored as INDM, in simulation mode it is transfered to the parameter p_exoDemand
*          (allows exogenous shifts needed in some scenarios)
      (  DATA(RallInMS,MPACT,"LEVL","Y")*DATA(RallInMS,MPACT,FODDO,"Y")
*              correct for loss rate
         * (1.-SUM(R_RAGG(RallInMS,MS) $ DATA(MS,"GROF",FODDO,"Y"),
                   DATA(MS,"LOSF",FODDO,"Y")/DATA(MS,"GROF",FODDO,"Y")))
*              correct for energy maize that does not deliver fodder (in Germany 50% of MAIF)
         * (1-(  p_exoDemand(RallInMS,"DEMD",FODDO)
              / (p_exoDemand(RallInMS,"DEMD",FODDO)+DATA(RallInMS,"GROF",FODDI,"Y")))
              $ ((p_exoDemand(RallInMS,"DEMD",FODDO)+DATA(RallInMS,"GROF",FODDI,"Y")) $ SAMEAS(FODDO,"MAIF"))))
        ) * 0.001;
```

Departures from CAPRI: none.

<a id="e6"></a>
## p_feedBalance (l. 114-119)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prior_pw.py`, `p_feedBalance_FedmSup_reaggregated`: The fodder's supply re-aggregated: the NUTS 2 units' own, the NUTS 1 units' and the member state's the sums of their NUTS 2 units'.

```gams
p_feedBalance(SRNUTS2,FODDI,"allAni","FEDM","FedmSup")
  = p_feedBalance(SRNUTS2,FODDI,"allAni","FEDM","FedmSupOri");
p_feedBalance(SRNUTS1,FODDI,"allAni","FEDM","FedmSup")
  = Sum(MAP_RR(SRNUTS1,SRNUTS2), p_feedBalance(SRNUTS2,FODDI,"allAni","FEDM","FedmSupOri"));
p_feedBalance(MS,FODDI,"allAni","FEDM","FedmSup")
  = Sum(MAP_RR(MS,SRNUTS2), p_feedBalance(SRNUTS2,FODDI,"allAni","FEDM","FedmSupOri"));
```

Departures from CAPRI: none.

<a id="e7"></a>
## p_feedBalance (l. 122-124)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prior_pw.py`, `p_feedBalance_FSTR`: Straw's supply: none in the units, the member state's 5% of its straw production.

```gams
p_feedBalance(RallInMS,"FSTR","allAni","FEDM","FedmSup") = 0;
p_feedBalance(MS,"FSTR","allAni","FEDM","FedmSup")
     = SUM( PACT_TO_O(MPACT,"STRA"), DATA(MS,MPACT,"LEVL","Y")*DATA(MS,MPACT,"STRA","Y")*0.001) * 0.05;
```

Departures from CAPRI: none.

<a id="e8"></a>
## p_feedBalance (l. 127-128)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prior_pw.py`, `p_feedBalance_FedmSup_contents`: The member state's supply of energy, protein and dry matter by feed and by feed aggregate.

```gams
p_feedBalance(MS,FEED,"allAni",ReqPrior,"FedmSup")    =  DATA(MS,ReqPrior,FEED,"Y") *  p_feedBalance(MS,FEED,"allAni","FEDM","FedmSup");
p_feedBalance(MS,FeedAggr,"allAni",ReqPrior,"FedmSup")= sum(Feed_FeedAggr(Feed,FeedAggr), p_feedBalance(MS,FEED,"allAni",ReqPrior,"FedmSup"));
```

Departures from CAPRI: none.

<a id="e9"></a>
## p_feedBalance (l. 162-189)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prior_pw.py`, `p_feedBalance_rounds`: Ten rounds of corrections: each aggregate's share in every animal's intake times the member state's supply over its expected use of the aggregate, the factor bounded per animal by maxCorrDown and maxCorrUp.

```gams
p_feedBalance(MS,FeedAggr,maact,"shInAact","Iter") = p_FeedAggrPrior(maact,FeedAggr,"shInAact");
*   Total feed intake of aggregates in terms of DRMA based on "Animreq * prior_share" in country MS:
p_feedBalance(MS,FeedAggr,"allAni","DRMA","Iter") = p_feedBalance(MS,FeedAggr,"allAni","DRMA","AnimReq");

Loop(corrFeedAggrRound,

*   Country level correction factor for feed aggregate shares = availability(FeedAgr) / feeduse(FeedAgr) :
*   => Shares will be increased(decreased) if availability is larger(smaller) than feeduse...
    p_feedBalance(MS,FeedAggr,"allAni","CorrFac",corrFeedAggrRound) $ p_feedBalance(MS,FeedAggr,"allAni","DRMA","Iter")
      = p_feedBalance(MS,FeedAggr,"allAni","DRMA","FedmSup") / p_feedBalance(MS,FeedAggr,"allAni","DRMA","Iter");

*   ... but not more than bounds specific for activities permit:
    p_feedBalance(MS,FeedAggr,maact,"CorrFac",corrFeedAggrRound) $  p_feedBalance(MS,FeedAggr,"allAni","DRMA","Iter")
      = max(p_FeedAggrPrior(maact,FeedAggr,"maxCorrDown"),
            min(p_FeedAggrPrior(maact,FeedAggr,"maxCorrUp"), p_feedBalance(MS,FeedAggr,"allAni","CorrFac",corrFeedAggrRound)));

*   corrected shares for feed aggregates in total DRMA feed intake of activities (based on the previously defined correction factor):
   p_feedBalance(MS,FeedAggr,maact,"shInAact","Iter")
     = p_feedBalance(MS,FeedAggr,maact,"shInAact","Iter")* p_feedBalance(MS,FeedAggr,maact,"CorrFac",corrFeedAggrRound);

*   re-estimate feed use of aggregates based on corrected shares:
    p_feedBalance(MS,FeedAggr,"allAni","DRMA",corrFeedAggrRound)
     = sum((maact), p_feedBalance(MS,FeedAggr,maact,"shInAact","Iter")
                    * p_feedBalance(MS,"FeedTotal",maact,"DRMA","AnimReq") * DATA(MS,maact,"LEVL","Y") / 1000);

*   copy re-estimated feed use of aggregates to position entering the correction formula above:
    p_feedBalance(MS,FeedAggr,"allAni","DRMA","Iter") = p_feedBalance(MS,FeedAggr,"allAni","DRMA",corrFeedAggrRound);
);
```

Departures from CAPRI: none.

<a id="e10"></a>
## p_feedBalance (l. 192-197)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prior_pw.py`, `p_feedInpCoeffDRMA_adjusted`: The corrected shares' sum, and the adjusted dry matter intake per animal and aggregate.

```gams
p_feedBalance(MS,"FeedTotal",maact,"shInAact","Iter") = sum(FeedAggr, p_feedBalance(MS,FeedAggr,maact,"shInAact","Iter"));

*   store adjusted DRMA intake per animal and year after scaling to match DRMA supplied with feed
p_feedInpCoeffDRMA(MS,maact,"T","FeedTotal","AnimReq") = p_feedBalance(MS,"FeedTotal",maact,"DRMA","AnimReq");
p_feedInpCoeffDRMA(MS,maact,"T",FeedAggr,"Adjusted")   = p_feedBalance(MS,"FeedTotal",maact,"DRMA","AnimReq")
                                                       * p_feedBalance(MS,FeedAggr,maact,"shInAact","Iter");
```

Departures from CAPRI: none.

<a id="e11"></a>
## p_feedQuantDRMA (l. 200-203)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prior_pw.py`, `p_feedQuantDRMA_FEDM`: Every unit's feed supply in dry matter (the member state's dry matter contents), by feed and by aggregate.

```gams
p_feedQuantDRMA(RallInMS,FEED,"FEDM")
  =  p_feedBalance(RallInMS,FEED,"allAni","FEDM","FedmSup") * sum(MAP_RR(MS,RallInMS), DATA(MS,"DRMA",FEED,"Y"));
p_feedQuantDRMA(RallInMS,FeedAggr,"FEDM")
  = sum(Feed_FeedAggr(FEED,FeedAggr), p_feedQuantDRMA(RallInMS,FEED,"FEDM"));
```

Departures from CAPRI: none.

<a id="e12"></a>
## p_FeedShareInAggr (l. 206-211)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prior_pw.py`, `p_FeedShareInAggr_RegMean`: Each feed's share in its aggregate's supply in dry matter, the same for every animal; none for the total.

```gams
p_FeedShareInAggr(RallInMS,MAACT,"T",Feed,FeedAggr,"RegMean") $ ( Feed_FeedAggr(FEED,FeedAggr)
                                                                $ p_feedQuantDRMA(RallInMS,FeedAggr,"FEDM"))
  = p_feedQuantDRMA(RallInMS,FEED,"FEDM") / p_feedQuantDRMA(RallInMS,FeedAggr,"FEDM");

*  the formula above calculates also for FeedTotal which should be deleted
p_FeedShareInAggr(RallInMS,MAACT,"T",Feed,"FeedTotal","RegMean") = 0;
```

Departures from CAPRI: none.

<a id="e13"></a>
## p_feedInpCoeffDRMA (l. 218-220)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prior_pw.py`, `p_feedInpCoeffDRMA_PRIOR`: The prior coefficient in dry matter of a feed with a maximum share: the member state's adjusted intake of each aggregate holding the feed times the feed's share in the unit's supply of it.

```gams
p_feedInpCoeffDRMA(RallInMS,maact,"T",Feed,"PRIOR") $ p_maxFeedShare(RallInMS,MAACT,"T",FEED)
  = sum((MAP_RR(MS,RallInMS),Feed_FeedAggr(FEED,FeedAggr)), p_feedInpCoeffDRMA(MS,maact,"T",FeedAggr,"Adjusted")
                                                          * p_FeedShareInAggr(RallInMS,MAACT,"T",Feed,FeedAggr,"RegMean"));
```

Departures from CAPRI: none.

<a id="e14"></a>
## p_feedQuantDRMA (l. 223-232)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prior_pw.py`, `p_feedInpCoeffDRMA_Mean`: The expected use of each feed at the prior coefficients, its scaling to the unit's supply, and the scaled prior mean in dry matter.

```gams
p_feedQuantDRMA(RallInMS,FEED,"PRIOR")
  =  SUM((maact), p_feedInpCoeffDRMA(RallInMS,maact,"T",Feed,"PRIOR") * DATA(RallInMS,maact,"LEVL","Y") * 0.001);

*  calculate scaling factor and adjust if regional/national feed demand+supply is known
*  (i.e. for all feed at national level, for FODDI also at regional scale)
p_feedQuantDRMA(RallInMS,FEED,"SCALE") $ p_feedQuantDRMA(RallInMS,FEED,"PRIOR")
  =  p_feedQuantDRMA(RallInMS,FEED,"FEDM") / p_feedQuantDRMA(RallInMS,FEED,"PRIOR");

p_feedInpCoeffDRMA(RallInMS,maact,"T",Feed,"Mean")
  = p_feedInpCoeffDRMA(RallInMS,maact,"T",Feed,"PRIOR") * p_feedQuantDRMA(RallInMS,FEED,"SCALE");
```

Departures from CAPRI: none.

<a id="e15"></a>
## p_feedInpCoeff (l. 238-242)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prior_pw.py`, `p_feedInpCoeff_Mean_STDE`: The prior means in fresh matter (the member state's dry matter content), their standard errors 5% of them.

```gams
p_feedInpCoeff(RallInMS,maact,"T",Feed,"Mean") $ sum(MAP_RR(MS,RallInMS), DATA(MS,"DRMA",FEED,"Y"))
 = p_feedInpCoeffDRMA(RallInMS,maact,"T",Feed,"Mean") / sum(MAP_RR(MS,RallInMS), DATA(MS,"DRMA",FEED,"Y")) ;

* set standard deviation (value = x * mean found by try and error)
p_feedInpCoeff(RallInMS,maact,"T",Feed,"STDE")  = p_feedInpCoeff(RallInMS,maact,"T",Feed,"Mean") * 0.05 ;
```

Departures from CAPRI: none.

<a id="e16"></a>
## p_feedInpCoeff (l. 245-247)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prior_pw.py`, `p_feedInpCoeff_Mean_national`: A unit without a prior mean takes the member state's.

```gams
p_feedInpCoeff(RallInMS,maact,"T",Feed,"Mean")
  $ ((not p_feedInpCoeff(RallInMS,maact,"T",Feed,"Mean")) and sum(MAP_RR(MS,RallInMS), DATA(MS,"DRMA",FEED,"Y")))
  = SUM(MAP_RR(MS,RallInMS), p_feedInpCoeffDRMA(MS,maact,"T",Feed,"Mean") / DATA(MS,"DRMA",FEED,"Y") );
```

Departures from CAPRI: none.

<a id="e17"></a>
## p_maxFeedShare (l. 252)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prior_pw.py`, `p_maxFeedShare_prior_not_positive`: No feed share where the prior mean is not positive.

```gams
p_maxFeedShare(RallInMS,MAACT,"T",FEED) $ (p_feedInpCoeff(RallInMS,maact,"T",Feed,"Mean") le 0) = 0;
```

Departures from CAPRI: none.

<a id="e18"></a>
## p_feedInpCoeff (l. 256-265)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prior_pw.py`, `p_feedInpCoeff_STDE_rest`: The standard errors of the means taken from the member state 15% of them; those of milk, straw, energy-rich feed and root crops 2%.

```gams
p_feedInpCoeff(RallInMS,maact,"T",Feed,"STDE") $ (not p_feedInpCoeff(RallInMS,maact,"T",Feed,"STDE"))
  = p_feedInpCoeff(RallInMS,maact,"T",Feed,"Mean") * 0.15;
*  = p_feedInpCoeff(RallInMS,maact,"T",Feed,"Mean") * (0.15 $ MRUMI(MAACT) + .05 $ (not MRUMI(MAACT))) ;

*  special for FMIL, FSTR, FROO, FENE: low value to stabilise these minor items that otherwise are often shaky:
*  (specific numbers found by trial and error)
p_feedInpCoeff(RallInMS,maact,"T","FMIL","STDE") = p_feedInpCoeff(RallInMS,maact,"T","FMIL","Mean") * 0.02;
p_feedInpCoeff(RallInMS,maact,"T","FSTR","STDE") = p_feedInpCoeff(RallInMS,maact,"T","FSTR","Mean") * 0.02;
p_feedInpCoeff(RallInMS,maact,"T","FENE","STDE") = p_feedInpCoeff(RallInMS,maact,"T","FENE","Mean") * 0.02;
p_feedInpCoeff(RallInMS,maact,"T","FROO","STDE") = p_feedInpCoeff(RallInMS,maact,"T","FROO","Mean") * 0.02;
```

Departures from CAPRI: none.
