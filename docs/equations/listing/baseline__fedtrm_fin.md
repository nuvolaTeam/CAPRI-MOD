# baseline/fedtrm_fin.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/baseline/fedtrm_fin.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 3 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [36-43](#e1) | `NUTS1_emptied` | `capri_mod.feed.equations.fedtrm_fin.NUTS1_emptied` | ported |
| [47-48](#e2) | `p_animReqCorrFac` | `capri_mod.feed.equations.fedtrm_fin.p_animReqCorrFac` | ported |
| [52](#e3) | `p_animExcrProtCorrFact` | `capri_mod.feed.equations.fedtrm_fin.p_animExcrProtCorrFact_calibrated` | ported |

<a id="e1"></a>
## NUTS1_emptied (l. 36-43)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_fin.py`, `NUTS1_emptied`: The NUTS 1 regions that are not regional units (but one region): their DATA at "Y", requirements and technologies' shares emptied. NUTS1: CAPRI's NUTS1 after l. 36-37 (the caller's).

```gams
  option kill=NUTS1;
  NUTS1(SRNUTS1) $ ((SUM(MAP_RR(SRNUTS1,RU), 1) GT 1) OR SUM(RU, SAMEAS(SRNUTS1,RU))) = NO;
*
  DATA(NUTS1,COLS,ROWS,"Y")    = 0;
  p_animReq(NUTS1,MAACT,A,REQM)    = 0;
  p_animReq(NUTS1,MAACT,A,"DRMA")  = 0;
  p_technFact(NUTS1,MPACT,"LEVL",A)  = 0;
  p_technFact(NUTS1,MPACT,IO,A)      = 0;
```

Departures from CAPRI: none.

<a id="e2"></a>
## p_animReqCorrFac (l. 47-48)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_fin.py`, `p_animReqCorrFac`: The corrections: the calibrated requirement over the level the calibration leaves (the requirement function's for energy and protein, the lower of it and the ration's for the inequalities); the feeds' rows 1.

```gams
p_animReqCorrFac(RS,MAACT,A,REQM)  $ sum(sameas(REQM,FEED),1) = 1;
p_animReqCorrFac(RS,MAACT,A,REQM)  = (p_animReq(RS,MAACT,A,REQM) / v_animReq.L(RS,MAACT,A,REQM) ) $ v_animReq.L(RS,MAACT,A,REQM);
```

Departures from CAPRI: none.

<a id="e3"></a>
## p_animExcrProtCorrFact (l. 52)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_fin.py`, `p_animExcrProtCorrFact_calibrated`: The manure's protein factor times the crude protein's correction.

```gams
p_animExcrProtCorrFact(RU,MAACT,A,"Y") $ p_technFact(RU,MAACT,"LEVL",A) = p_animExcrProtCorrFact(RU,MAACT,A,"Y") * p_animReqCorrFac(RU,MAACT,A,"CRPR");
```

Departures from CAPRI: none.
