# capmod/def_requirements.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/capmod/def_requirements.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 9 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [22](#e1) | `v_actLevl` | `capri_mod.feed.equations.def_requirements.v_actLevl` | ported |
| [24-26](#e2) | `p_yieldGrowth` | `capri_mod.feed.equations.def_requirements.p_yieldGrowth` | ported |
| [31-32](#e3) | `DATA` | `capri_mod.feed.equations.def_requirements.DATA_FODDO_unused` | ported |
| [36](#e4) | `p_animReqLit` | `capri_mod.feed.equations.def_requirements.p_animReqLit` | ported |
| [39-41](#e5) | `p_animReq` | `capri_mod.feed.equations.def_requirements.erase_without_herd` | ported |
| [46-52](#e6) | `p_animReqCorrFac_inequalities` | `capri_mod.feed.equations.def_requirements.p_animReqCorrFac_inequalities` | ported |
| [53-55](#e7) | `p_animReq` | `capri_mod.feed.equations.def_requirements.p_animReq_CAPREG` | ported |
| [58-76](#e8) | `if` | `capri_mod.feed.equations.def_requirements.technical_progress` | ported |
| [80-87](#e9) | `p_shiftMainOutput` | `capri_mod.feed.equations.def_requirements.feed_shares_with_yield_growth` | ported |

<a id="e1"></a>
## v_actLevl (l. 22)

CAPRI-MOD: `capri_mod/feed/equations/def_requirements.py`, `v_actLevl`: The activity levels per technology: the level times the technology's share.

```gams
v_actLevl.L(RU,MPACT,A) = DATA(RU,MPACT,"LEVL","Y") * p_technFact(RU,MPACT,"LEVL",A);
```

Departures from CAPRI: none.

<a id="e2"></a>
## p_yieldGrowth (l. 24-26)

CAPRI-MOD: `capri_mod/feed/equations/def_requirements.py`, `p_yieldGrowth`: The growth of each animal's main output since the base year (the sum over its main outputs of the year's yield over the base year's).

```gams
p_yieldGrowth(RS,MAACT) $ data(RS,MAACT,"LEVL","BAS")
  = SUM(PACT_TO_Y(MAACT,animO) $ data(RS,MAACT,animO,"BAS"),
      data(RS,MAACT,animO,"Y")/data(RS,MAACT,animO,"BAS") );
```

Departures from CAPRI: none.

<a id="e3"></a>
## DATA (l. 31-32)

CAPRI-MOD: `capri_mod/feed/equations/def_requirements.py`, `DATA_FODDO_unused`: The fodder outputs (but straw) of a crop set to zero, at "TRD" and "Y", where no animal of the region can feed them.

```gams
DATA(RU,MPACT,FODDO,"TRD") $ ((not sameas(FODDO,"STRA")) $ (NOT sum( (MAACT,A,FEED_TO_O(FODDI,FODDO)), p_maxFeedShare(RU,MAACT,A,FODDI))) $ pact_to_o(MPACT,FODDO)) = 0;
DATA(RU,MPACT,FODDO,"Y")   $ ((not sameas(FODDO,"STRA")) $ (NOT sum( (MAACT,A,FEED_TO_O(FODDI,FODDO)), p_maxFeedShare(RU,MAACT,A,FODDI))) $ pact_to_o(MPACT,FODDO)) = 0;
```

Departures from CAPRI: none.

<a id="e4"></a>
## p_animReqLit (l. 36)

CAPRI-MOD: `capri_mod/feed/equations/def_requirements.py`, `p_animReqLit`: The literature requirements, kept before CAPRI's corrections.

```gams
p_animReqLit(RU,MAACT,A,REQSC) = p_animReq(RU,MAACT,A,REQSC);
```

Departures from CAPRI: none.

<a id="e5"></a>
## p_animReq (l. 39-41)

CAPRI-MOD: `capri_mod/feed/equations/def_requirements.py`, `erase_without_herd`: The requirements and feed shares erased where the technology has no herd.

```gams
p_animReq(RU,MAACT,A,REQM)      $ (v_actLevl.L(RU,MAACT,A) LE 1.E-10) = 0;
p_maxFeedShare(RU,MAACT,A,FEED) $ (v_actLevl.L(RU,MAACT,A) LE 1.E-10) = 0;
p_minFeedShare(RU,MAACT,A,FEED) $ (v_actLevl.L(RU,MAACT,A) LE 1.E-10) = 0;
```

Departures from CAPRI: none.

<a id="e6"></a>
## p_animReqCorrFac_inequalities (l. 46-52)

CAPRI-MOD: `capri_mod/feed/equations/def_requirements.py`, `p_animReqCorrFac_inequalities`: CAPREG's corrections of the inequality requirements (dry matter, fibre, intake) erased but lysine's: the baseline's inequality rows stay at the literature (except in CAPRI's ex-post run).

```gams
*  --- fix requirements to "technology frontier" from the requirement functions
*      multiplied with the correction from CAPREG in the base year
*      but excluding inequality constraints like dry matter intake.
*      The latter should push the baseline result towards engineerng information

*      [except for expost run where we do not have a baseline feed calibration to reflect inefficiencies]
$ifi not %BAS% == %SIM%   p_animReqCorrFac(RU,MAACT,A,REQMSN) $ (NOT SAMEAS(REQMSN,"LISI")) = 0;
```

Departures from CAPRI: none.

<a id="e7"></a>
## p_animReq (l. 53-55)

CAPRI-MOD: `capri_mod/feed/equations/def_requirements.py`, `p_animReq_CAPREG`: The requirements and the feeds' entries times CAPREG's corrections (+ 1), and the protein factor of the manure from CAPREG's protein correction.

```gams
       p_animReq(RU,MAACT,A,REQM) $ (p_animReq(RU,MAACT,A,REQM) or sum(sameas(REQM,FEED),1)) = p_animReq(RU,MAACT,A,REQM)  * (p_animReqCorrFac(RU,MAACT,A,REQM)+1.);
*
       p_animExcrProtCorrFact(RU,MAACT,A,"Y") $ p_technFact(RU,MAACT,"LEVL",A) = p_animReqCorrFac(RU,MAACT,A,"CRPR")+1.;
```

Departures from CAPRI: none.

<a id="e8"></a>
## if (l. 58-76)

CAPRI-MOD: `capri_mod/feed/equations/def_requirements.py`, `technical_progress`: The technical progress in feeding, a yearly rate since the base year: energy, protein, the manure's protein factor, fibre and intake capacities less 0.2% a year, lysine 0.3%, the feeds' entries plus 0.5%, the minimum dry matter less 0.5%, the maximum plus 0.2%.

```gams
       if ( CALYEA("%SIMY%") - CALYEA("BAS"),
*
*  ---  reduce requirements by 0.2 % per year to account for input saving technical
*       progress in feeding
*
$batinclude 'util\title.gms' "'Techn. progress in feeding for year '"
*
*         --- take into account the ammount of "luxury" feeding in the base period, and shrink with 2%
*
          p_animReq(RU,MAACT,A,"ENNE") $ p_animReq(RU,MAACT,A,"ENNE") = p_animReq(RU,MAACT,A,"ENNE") * 0.998 **(CALYEA("%SIMY%")-CALYEA("BAS"));
          p_animReq(RU,MAACT,A,"CRPR") $ p_animReq(RU,MAACT,A,"CRPR") = p_animReq(RU,MAACT,A,"CRPR") * 0.998 **(CALYEA("%SIMY%")-CALYEA("BAS"));
          p_animExcrProtCorrFact(RU,MAACT,A,"Y") $ p_technFact(RU,MAACT,"LEVL",A) = p_animExcrProtCorrFact(RU,MAACT,A,"Y") * 0.998 **(CALYEA("%SIMY%")-CALYEA("BAS"));
          p_animReq(RU,MAACT,A,"LISI") $ p_animReq(RU,MAACT,A,"LISI") = p_animReq(RU,MAACT,A,"LISI") * 0.997 **(CALYEA("%SIMY%")-CALYEA("BAS"));
          p_animReq(RU,MAACT,A,REQDRM) $ p_animReq(RU,MAACT,A,REQDRM) = p_animReq(RU,MAACT,A,REQDRM) * 0.998 **(CALYEA("%SIMY%")-CALYEA("BAS"));
          p_animReq(RU,MAACT,A,"FIDI") $ p_animReq(RU,MAACT,A,"FIDI") = p_animReq(RU,MAACT,A,"FIDI") * 0.998 **(CALYEA("%SIMY%")-CALYEA("BAS"));
*
          p_animReq(RU,MAACT,A,FEED) $ p_animReq(RU,MAACT,A,FEED)     = p_animReq(RU,MAACT,A,FEED)   * 1.005 **(CALYEA("%SIMY%")-CALYEA("BAS"));
          p_animReq(RU,MAACT,A,"DRMN") $ p_animReq(RU,MAACT,A,"DRMN") = p_animReq(RU,MAACT,A,"DRMN") * 0.995 **(CALYEA("%SIMY%")-CALYEA("BAS"));
          p_animReq(RU,MAACT,A,"DRMX") $ p_animReq(RU,MAACT,A,"DRMX") = p_animReq(RU,MAACT,A,"DRMX") * 1.002 **(CALYEA("%SIMY%")-CALYEA("BAS"));
```

Departures from CAPRI: none.

<a id="e9"></a>
## p_shiftMainOutput (l. 80-87)

CAPRI-MOD: `capri_mod/feed/equations/def_requirements.py`, `feed_shares_with_yield_growth`: The feed shares shifted with the main output's growth: where it grew, the minimum shares divided and the maximum shares multiplied by its square.

```gams
*
          p_shiftMainOutput(RU,MAACT,A) $ p_technFact(RU,MAACT,"LEVL",A) = p_yieldGrowth(RU,MAACT);
*
          p_minFeedShare(RU,MAACT,A,FEED) $ ((p_shiftMainOutput(RU,MAACT,A) GT 1) $ p_minFeedShare(RU,MAACT,A,FEED))
             = p_minFeedShare(RU,MAACT,A,FEED) / SQR(p_shiftMainOutput(RU,MAACT,A));

          p_maxFeedShare(RU,MAACT,A,FEED) $ ((p_shiftMainOutput(RU,MAACT,A) GT 1) $ p_maxFeedShare(RU,MAACT,A,FEED))
              = p_maxFeedShare(RU,MAACT,A,FEED) * SQR(p_shiftMainOutput(RU,MAACT,A));
```

Departures from CAPRI: none.
