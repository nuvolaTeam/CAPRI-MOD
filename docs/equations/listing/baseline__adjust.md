# baseline/adjust.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/baseline/adjust.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 4 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [26-27](#e1) | `p_animReq` | `capri_mod.feed.equations.adjust.p_animReq_corrected` | ported |
| [31-32](#e2) | `p_animExcrProtCorrFact` | `capri_mod.feed.equations.adjust.p_animExcrProtCorrFact_corrected` | ported |
| [51-57](#e3) | `v_feedInpCoeff_start` | `capri_mod.feed.equations.adjust.v_feedInpCoeff_start` | ported |
| [73-77](#e4) | `DATA` | `capri_mod.feed.equations.adjust.DATA_GROF_TRD` | ported |

<a id="e1"></a>
## p_animReq (l. 26-27)

CAPRI-MOD: `capri_mod/feed/equations/adjust.py`, `p_animReq_corrected`: The requirements and the feeds' rows times the baseline calibration's corrections. A requirement without a correction becomes 0, as in CAPRI (the product with an absent entry).

```gams
p_animReq(RU,MAACT,A,REQM)  $ (p_animReq(RU,MAACT,A,REQM) or sum(sameas(REQM,FEED),1))
   = p_animReq(RU,MAACT,A,REQM) * p_animReqCorrFac1(RU,MAACT,A,REQM);
```

Departures from CAPRI: none.

<a id="e2"></a>
## p_animExcrProtCorrFact (l. 31-32)

CAPRI-MOD: `capri_mod/feed/equations/adjust.py`, `p_animExcrProtCorrFact_corrected`: The manure's protein factor times the calibration's correction of the crude protein.

```gams
p_animExcrProtCorrFact(RU,MAACT,A,"Y") $ p_technFact(RU,MAACT,"LEVL",A)
   = p_animExcrProtCorrFact(RU,MAACT,A,"Y") * p_animReqCorrFac1(RU,MAACT,A,"CRPR");
```

Departures from CAPRI: none.

<a id="e3"></a>
## v_feedInpCoeff_start (l. 51-57)

CAPRI-MOD: `capri_mod/feed/equations/adjust.py`, `v_feedInpCoeff_start`: The feed input coefficients start at the baseline's (CAPRI's feed version "_pw"), and a feed the baseline did not feed gets no maximum share (it is not introduced).

```gams
$ifi "%feedversion%"=="_pw" v_feedInpCoeff.l(RU,MAACT,A,FEED) = p_feedInpCoeffLoad(RU,MAACT,A,FEED);
     v_feedInpCoeff.m(RALL,MAACT,A,FEED)  = 0;
     v_feedInpCoeff.up(RALL,MAACT,A,FEED) = inf;

*  --- Do not introduce FEED that was not present in baseline calibration:

$ifi "%feedversion%"=="_pw" p_maxFeedShare(RU,MAACT,A,FEED) $ (not v_feedInpCoeff.l(RU,MAACT,A,FEED)) = 0;
```

Departures from CAPRI: none.

<a id="e4"></a>
## DATA (l. 73-77)

CAPRI-MOD: `capri_mod/feed/equations/adjust.py`, `DATA_GROF_TRD`: The trend's feed use recomputed from the feed input coefficients, and no minimum share of a fodder the region hardly feeds (1 t or less).

```gams
DATA(RU,"GROF",FEED,"TRD")
   = SUM( (MAACT,A) $ p_technFact(RU,MAACT,"LEVL",A), DATA(RU,MAACT,"LEVL","TRD")*v_feedInpCoeff.L(RU,MAACT,A,FEED)*p_technFact(RU,MAACT,"LEVL",A)) * 0.001;


p_minFeedShare(RU,maact,A,FODDI) $ (DATA(RU,"GROF",FODDI,"TRD") le 1.E-3) = 0;
```

Departures from CAPRI: none.
