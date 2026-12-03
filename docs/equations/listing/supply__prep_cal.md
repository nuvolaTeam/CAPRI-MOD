# supply/prep_cal.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/supply/prep_cal.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 2 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [118-119](#e1) | `p_dualGreening` | `capri_mod.supply.equations.prep_cal.p_dualGreening` | departure |
| [195-243](#e2) | `p_ordFeed` | `capri_mod.supply.equations.prep_cal.p_ordFeed` | ported |

<a id="e1"></a>
## p_dualGreening (l. 118-119)

CAPRI-MOD: `capri_mod/supply/equations/prep_cal.py`, `p_dualGreening`: p_dualGreening(regions, GRAS): the permanent grassland rule's dual at the calibration point, minus the gap between the arable and the grassland rent (EUR/ha; the rule's multiplier its absolute value).

```gams
p_dualGreening(%regions%,GRAS)$[activeGreeningMeasures("permGras")]
  =- ABS((DATA(%regions%,"ARAB","D_AREA","Y") - DATA(%regions%,"GRAS","D_AREA","Y")));
```

Departures from CAPRI: the rents CAPRI's assumed land rents (cal_land_nests.gms; the caller's); the multiplier fixed in the calibration's fit (CAPRI's term in GRAE's linear terms, l. 127-132, the same first-order condition).

<a id="e2"></a>
## p_ordFeed (l. 195-243)

CAPRI-MOD: `capri_mod/supply/equations/prep_cal.py`, `p_ordFeed`: p_ordFeed(regions, MAACT, A, FEED): the feeds whose coefficients stay free in CAPRI's calibration step, all others fixed at the base ration: the activity's first two marketable feeds (CAPRI's FEED order), with fodder (FODDI, in order) up to two where it has fewer. feeds: the activity's feeds (p_maxFeedShare non-zero); returns them in that order.

```gams
*
* --- fix feed input coefficients during calibration step
*
  v_feedInpCoeff.FX(%regions%,MAACT,A,FEED) $ ( p_maxFeedShare(%regions%,MAACT,A,FEED) AND v_actLevl.L(%regions%,MAACT,A)  )
     = v_feedInpCoeff.L(%regions%,MAACT,A,FEED);
*
* --- exemption: first two marketable feed input coefficients,
*                these two are implictly determined by energy and crude protein
*                equality restrictions
*
   option kill=p_ordFeed;
*
*  --- first, only for marketable feed
*
   LOOP(FEED $ (NOT FODDI(FEED)),
      p_ordFeed(%regions%,MAACT,A,"LEVL") $ p_maxFeedShare(%regions%,MAACT,A,FEED)
        = p_ordFeed(%regions%,MAACT,A,"LEVL") + 1;

      p_ordFeed(%regions%,MAACT,A,FEED)
         $ (p_maxFeedShare(%regions%,MAACT,A,FEED) and (p_ordFeed(%regions%,MAACT,A,"LEVL") le 2))
        = 1;
   );
*
*  --- if an activity uses only fodder,
*      add those
*
   LOOP(FODDI,
      p_ordFeed(%regions%,MAACT,A,"LEVL") $ p_maxFeedShare(%regions%,MAACT,A,FODDI)
        = p_ordFeed(%regions%,MAACT,A,"LEVL") + 1;

      p_ordFeed(%regions%,MAACT,A,FODDI)
         $ (p_maxFeedShare(%regions%,MAACT,A,FODDI) and (p_ordFeed(%regions%,MAACT,A,"LEVL") le 2))
        = 1;
   );


*
*  --- remove bounds for the first two marketable feed input
*      coefficients
*

   v_feedInpCoeff.LO(%regions%,MAACT,A,FEED) $ p_ordFeed(%regions%,MAACT,A,FEED)
     = 0;

   v_feedInpCoeff.UP(%regions%,MAACT,A,FEED) $ p_ordFeed(%regions%,MAACT,A,FEED)
     = -p_animReq(%regions%,MAACT,A,"DRMX")*10.*p_animProdDays(%regions%,MAACT,A)
           /SUM(MS1 $ MAP_RR(MS1,%regions%), DATA(MS1,"DRMA",FEED,"Y"));

   option kill=p_ordFeed;
```

In CAPRI-MOD's notation: the activity's non-fodder feeds in FEED's order, the first two, then its fodders in FODDI's order up to two in all. Departures from CAPRI: none (the order is CAPRI's set order, sim_ini_21730's FEED and FODDI, capri_data/codes/capri; the loops run in it).

Departures from CAPRI: none (the order is CAPRI's set order, sim_ini_21730's FEED and FODDI, capri_data/codes/capri; the loops run in it).
