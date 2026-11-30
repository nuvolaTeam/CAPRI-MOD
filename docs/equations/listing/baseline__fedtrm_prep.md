# baseline/fedtrm_prep.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/baseline/fedtrm_prep.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 13 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [25](#e1) | `DATA` | `capri_mod.feed.equations.fedtrm_prep.DATA_feed_from_trends` | ported |
| [27](#e2) | `v_feedInpCoeff_start` | `capri_mod.feed.equations.fedtrm_prep.v_feedInpCoeff_start` | ported |
| [29-30](#e3) | `v_feedQuantReg_start` | `capri_mod.feed.equations.fedtrm_prep.v_feedQuantReg_start` | ported |
| [36-40](#e4) | `DATA` | `capri_mod.feed.equations.fedtrm_prep.DATA_FSTR_from_STRA` | ported |
| [63-76](#e5) | `RAGG` | `capri_mod.feed.equations.fedtrm_prep.NUTS1_aggregate` | ported |
| [80-82](#e6) | `RAGG` | `capri_mod.feed.equations.fedtrm_prep.MS_aggregate` | ported |
| [86-88](#e7) | `DATA` | `capri_mod.feed.equations.fedtrm_prep.DATA_MS_straw` | ported |
| [103](#e8) | `DATA` | `capri_mod.feed.equations.fedtrm_prep.DATA_GROF_RU` | ported |
| [115](#e9) | `DATA` | `capri_mod.feed.equations.fedtrm_prep.DATA_GROF_NUTS1` | ported |
| [137](#e10) | `v_animReq_start_prep` | `capri_mod.feed.equations.fedtrm_prep.v_animReq_start_prep` | ported |
| [170-178](#e11) | `p_feedQuant` | `capri_mod.feed.equations.fedtrm_prep.p_feedQuant_MS` | ported |
| [183-184](#e12) | `p_maxFeedShare_where_MS_has_none` | `capri_mod.feed.equations.fedtrm_prep.p_maxFeedShare_where_MS_has_none` | ported |
| [188-196](#e13) | `p_aprDistAnimReq` | `capri_mod.feed.equations.fedtrm_prep.p_aprDistAnimReq_ALL` | ported |

<a id="e1"></a>
## DATA (l. 25)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prep.py`, `DATA_feed_from_trends`: The animals' feed coefficients of the simulation year are CAPTRD's.

```gams
DATA(RU,MAACT,FEED,"Y") = DATA(RU,MAACT,FEED,"TRD");
```

Departures from CAPRI: none.

<a id="e2"></a>
## v_feedInpCoeff_start (l. 27)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prep.py`, `v_feedInpCoeff_start`: The feed input coefficients start at DATA's, for every technology.

```gams
v_feedInpCoeff.L(RU,MAACT,A,FEED) = DATA(RU,MAACT,FEED,"Y");
```

Departures from CAPRI: none.

<a id="e3"></a>
## v_feedQuantReg_start (l. 29-30)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prep.py`, `v_feedQuantReg_start`: The regional feed quantities at the start: the coefficients times the herds, straw with its losses.

```gams
v_feedQuantReg.L(RU,FEED)
           = SUM( (MAACT,A), v_feedInpCoeff.L(RU,MAACT,A,FEED)*v_actLevl.L(RU,MAACT,A)) / 1000. + v_lossQuant.L(RU,"STRA") $ SAMEAS(FEED,"FSTR");;
```

Departures from CAPRI: none.

<a id="e4"></a>
## DATA (l. 36-40)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prep.py`, `DATA_FSTR_from_STRA`: Straw as a feed: its production, losses and feed use from the straw output's where not given.

```gams
$iftheni.feedpw6 %feedversion%==_pw
  DATA(RS,"GROF","FSTR","Y") $ (not DATA(RS,"GROF","FSTR","Y"))= DATA(RS,"GROF","STRA","Y");
  DATA(RS,"LOSF","FSTR","Y") $ (not DATA(RS,"LOSF","FSTR","Y"))= DATA(RS,"LOSF","STRA","Y");
  DATA(RS,"FEDM","FSTR","Y") $ (not DATA(RS,"FEDM","FSTR","Y"))= DATA(RS,"GROF","STRA","Y") - DATA(RS,"LOSF","STRA","Y");
$endif.feedpw6
```

Departures from CAPRI: none.

<a id="e5"></a>
## RAGG (l. 63-76)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prep.py`, `NUTS1_aggregate`: The NUTS 1 units with NUTS 2 units below them and not themselves a regional unit: the member state's feed contents, their NUTS 2 units' straw, then supply/aggreg.gms over those NUTS 2 units.

```gams
$IF NOT %NTSLVL%==0  NUTS1(SRNUTS1) $ SUM(MAP_RR(MS,SRNUTS1),1) = YES;

  RAGG(NUTS1) $ (SUM(MAP_RR(NUTS1,NUTS2),1) and SUM(MAP_RR(MS,NUTS1),1)
                 and (not SUM(SAMEAS(NUTS1,NUTS2),1))) = YES;
  DATA(NUTS1,REQSC,FEED,"Y") = SUM(MAP_RR(MS,NUTS1), DATA(MS,REQSC,FEED,"Y"));
  DATA(NUTS1,"LOSF","STRA","Y") = SUM(MAP_RR(NUTS1,NUTS2), DATA(NUTS2,"LOSF","STRA","Y"));
  DATA(NUTS1,"GROF","STRA","Y") = SUM(MAP_RR(NUTS1,NUTS2), DATA(NUTS2,"GROF","STRA","Y"));
$iftheni.feedpw7 %feedversion%==_pw
  DATA(NUTS1,"LOSF","FSTR","Y") = SUM(MAP_RR(NUTS1,NUTS2), DATA(NUTS2,"LOSF","FSTR","Y"));
  DATA(NUTS1,"GROF","FSTR","Y") = SUM(MAP_RR(NUTS1,NUTS2), DATA(NUTS2,"GROF","FSTR","Y"));
  DATA(NUTS1,"FEDM","FSTR","Y") = SUM(MAP_RR(NUTS1,NUTS2), DATA(NUTS2,"FEDM","FSTR","Y"));
$endif.feedpw7

$batinclude 'supply\aggreg.gms' RAGG NUTS2 MAP_RR(RAGG,NUTS2)
```

Departures from CAPRI: none.

<a id="e6"></a>
## RAGG (l. 80-82)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prep.py`, `MS_aggregate`: The member state with more than one NUTS 1 unit: supply/aggreg.gms over them.

```gams
  RAGG(MS) $ (SUM(MAP_RR(MS,NUTS1),1) GT 1) = YES;

$batinclude 'supply\aggreg.gms' RAGG NUTS1 MAP_RR(RAGG,NUTS1)
```

Departures from CAPRI: none.

<a id="e7"></a>
## DATA (l. 86-88)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prep.py`, `DATA_MS_straw`: The member state's straw production from its levels and straw yields.

```gams
* --- ag: UK very strange
  DATA(MS,"GROF","STRA","Y") =  SUM( PACT_TO_O(MPACT,"STRA"), DATA(MS,MPACT,"LEVL","Y")* DATA(MS,MPACT,"STRA","Y")*0.001);
$ifi %feedversion%==_pw   DATA(MS,"GROF","FSTR","Y") =  SUM( PACT_TO_O(MPACT,"FSTR"), DATA(MS,MPACT,"LEVL","Y")* DATA(MS,MPACT,"FSTR","Y")*0.001);
```

Departures from CAPRI: none.

<a id="e8"></a>
## DATA (l. 103)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prep.py`, `DATA_GROF_RU`: The regional units' gross production of every input and output: their levels times the coefficients (for a feed, the animals' use).

```gams
DATA(RU,"GROF",IO,"Y")    = SUM(PACT_TO_IO(MPACT,IO), DATA(RU,MPACT,"LEVL","Y")*DATA(RU,MPACT,IO,"Y"))*0.001;
```

Departures from CAPRI: none.

<a id="e9"></a>
## DATA (l. 115)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prep.py`, `DATA_GROF_NUTS1`: The NUTS 1 units' gross production, the sums of their NUTS 2 units'.

```gams
DATA(NUTS1,"GROF",IO,"Y") = SUM(MAP_RR(NUTS1,NUTS2), DATA(NUTS2,"GROF",IO,"Y"));
```

Departures from CAPRI: none.

<a id="e10"></a>
## v_animReq_start_prep (l. 137)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prep.py`, `v_animReq_start_prep`: The requirements' levels start at the requirements.

```gams
v_animReq.L(RSEU,MAACT,A,REQM) = p_animReq(RSEU,MAACT,A,REQM);
```

Departures from CAPRI: none.

<a id="e11"></a>
## p_feedQuant (l. 170-178)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prep.py`, `p_feedQuant_MS`: The member state's feed quantities to hold: CAPTRD's gross production of the feeds it produces in the base year (the base year's when the simulation year is the base year).

```gams
  p_feedQuant(RSEU,FEED) = 0;
*
* req_or_man_fnc needs contents of FEED which were only assigned if already in load_feed.gms we had: p_feedQuant(MS,FEED) > 0
  p_feedQuant(MS,FEED) $ DATA(MS,"GROF",FEED,"BAS") = DATA(MS,"GROF",FEED,"TRD");




  if ( calyea("BAS") eq calyea("Y"), p_feedQuant(MS,FEED) = DATA(MS,"GROF",FEED,"BAS"));
```

Departures from CAPRI: none (the simulation year is never the base year here: SIMY 2030, BAS 2017).

<a id="e12"></a>
## p_maxFeedShare_where_MS_has_none (l. 183-184)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prep.py`, `p_maxFeedShare_where_MS_has_none`: No feed share and no regional quantity of a feed the member state has no quantity of.

```gams
v_feedQuantReg.fx(RS,FEED) $ (not sum(MAP_RR(MS,RS), p_feedQuant(MS,FEED))) = 0;
p_maxFeedShare(RS,maact,A,FEED) $ (not sum(MAP_RR(MS,RS), p_feedQuant(MS,FEED))) = 0;
```

Departures from CAPRI: none (the fixed zero of v_feedQuantReg is the calibration's: its rows hold it).

<a id="e13"></a>
## p_aprDistAnimReq (l. 188-196)

CAPRI-MOD: `capri_mod/feed/equations/fedtrm_prep.py`, `p_aprDistAnimReq_ALL`: The member state's deliveries over its requirements: 1 for every requirement, then for REQC the quantities times the feeds' contents over the regional units' requirements times days, herds and technology shares.

```gams
  p_aprDistAnimReq(MS,"ALL","T",REQM,"Mean") = 1;

  p_aprDistAnimReq(MS,"ALL","T",REQC,"Mean") = SUM( (RU,MAACT,A) $ (MAP_RR(MS,RU) and p_animReq(RU,MAACT,A,REQC)),
     p_animReq(RU,MAACT,A,REQC)*p_animProdDays(RU,MAACT,A)*DATA(RU,MAACT,"LEVL","Y")*p_technFact(RU,MAACT,"LEVL",A) * 0.001);
*
* --- Total deliveries from feed divided by total requirements
*
  p_aprDistAnimReq(MS,"ALL","T",REQC,"Mean") $ p_aprDistAnimReq(MS,"ALL","T",REQC,"Mean")
      = SUM( FEED, p_feedQuant(MS,FEED) * DATA(MS,REQC,FEED,"Y"))/p_aprDistAnimReq(MS,"ALL","T",REQC,"Mean");
```

Departures from CAPRI: none.
