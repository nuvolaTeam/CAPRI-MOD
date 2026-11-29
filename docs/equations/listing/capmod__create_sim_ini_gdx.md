# capmod/create_sim_ini_gdx.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/capmod/create_sim_ini_gdx.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 15 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [146-149](#e1) | `p_technFact` | `capri_mod.projection.equations.create_sim_ini_gdx_data.p_technFact_without_data` | ported |
| [176-178](#e2) | `ScenYear` | `capri_mod.environmental.equations.ammo_ch4.ScenYear` | ported |
| [311-312](#e3) | `DATA` | `capri_mod.projection.equations.create_sim_ini_gdx_data.DATA_Y_feed_and_levels_from_TRD` | ported |
| [320-323](#e4) | `p_exoDemand_MAIF` | `capri_mod.projection.equations.create_sim_ini_gdx_data.p_exoDemand_MAIF` | ported |
| [325-329](#e5) | `DATA` | `capri_mod.projection.equations.create_sim_ini_gdx_data.DATA_delete_aggregates_and_fertiliser_balance` | ported |
| [331-333](#e6) | `DATA` | `capri_mod.projection.equations.create_sim_ini_gdx_data.DATA_delete_market_balance` | ported |
| [335-345](#e7) | `DATA` | `capri_mod.projection.equations.create_sim_ini_gdx_data.DATA_delete_prices_fertiliser_and_labour` | ported |
| [347-349](#e8) | `DATA` | `capri_mod.projection.equations.create_sim_ini_gdx_data.DATA_delete_inputs_and_data_activities` | ported |
| [351-355](#e9) | `DATA` | `capri_mod.projection.equations.create_sim_ini_gdx_data.DATA_delete_production_and_fertiliser_distribution` | ported |
| [358-369](#e10) | `RS` | `capri_mod.projection.equations.create_sim_ini_gdx_data.DATA_delete_regions_unit_values_and_contents` | ported |
| [436-439](#e11) | `p_minFeedShare` | `capri_mod.feed.equations.create_sim_ini_gdx.p_FeedShare_widened` | ported |
| [444-445](#e12) | `p_maxFeedShare` | `capri_mod.feed.equations.create_sim_ini_gdx.p_maxFeedShare_not_fed` | ported |
| [447](#e13) | `p_animReq` | `capri_mod.feed.equations.create_sim_ini_gdx.p_animReq_feed_rows_erased` | ported |
| [457-459](#e14) | `p_animProdDays` | `capri_mod.feed.equations.create_sim_ini_gdx.p_animProdDays_MS` | ported |
| [461](#e15) | `DATA` | `capri_mod.feed.equations.create_sim_ini_gdx.DATA_DAYS` | ported |

<a id="e1"></a>
## p_technFact (l. 146-149)

CAPRI-MOD: `capri_mod/projection/equations/create_sim_ini_gdx_data.py`, `p_technFact_without_data`: The technologies' factors of an activity without a level at "Y" or "BAS" deleted, and those of an input or output (but the feeds) the activity has no data of; NECR keeps its own. Changes p_technFact {(region, activity, item, A): factor} in place.

```gams
  p_technFact(RS,MPACT,ROWS,A)   $ ( (NOT (DATA(RS,MPACT,"LEVL","Y") or DATA(RS,MPACT,"LEVL","BAS"))) and (NOT SAMEAS(MPACT,"NECR"))) = 0;
*
  p_technFact(RS,MPACT,IO,A)     $ (       (NOT (DATA(RS,MPACT,IO,"Y") or DATA(RS,MPACT,IO,"BAS")))
                                 and (NOT SUM(FEED $ SAMEAS(IO,FEED),1)) and (NOT SAMEAS(MPACT,"NECR")))  = 0;
```

Departures from CAPRI: none.

<a id="e2"></a>
## ScenYear (l. 176-178)

CAPRI-MOD: `capri_mod/environmental/equations/ammo_ch4.py`, `ScenYear`: %ScenYear%, the MITERRA scenario year of a capmod run: 2000, 2020 for a simulation year after 2010 (create_sim_ini_gdx.gms l. 176-178; the five-year steps of %finEC4MACS%, l. 183-192, are off). CAPREG's is 2000 (envind/Miterra/scenario_settings.gms l. 90).

```gams
$SetGlobal ScenYear   2000
$eval after2010 %simy% > 2010
$if %after2010%==1 $setglobal scenYear 2020
```

Departures from CAPRI: none.

<a id="e3"></a>
## DATA (l. 311-312)

CAPRI-MOD: `capri_mod/projection/equations/create_sim_ini_gdx_data.py`, `DATA_Y_feed_and_levels_from_TRD`: The animals' feed and the activities' levels at "Y" are the trends' ("TRD").

```gams
DATA(RS,MAACT,FEED,"Y")     = DATA(RS,MAACT,FEED,"TRD");
DATA(RS,MPACT,"LEVL","Y")   = DATA(RS,MPACT,"LEVL","TRD");
```

Departures from CAPRI: none.

<a id="e4"></a>
## p_exoDemand_MAIF (l. 320-323)

CAPRI-MOD: `capri_mod/projection/equations/create_sim_ini_gdx_data.py`, `p_exoDemand_MAIF`: Energy maize's industrial use moves to the exogenous demand p_exoDemand(RS, "DEMD", "MAIF") (deducted to obtain the green maize fed) and is deleted from the regional units' DATA. Returns p_exoDemand {(region, "DEMD", "MAIF"): value}.

```gams
*        Case of energy maize: will be deducted to obtain the feed quantity of green maize
  option kill=p_exoDemand;
  p_exoDemand(RS,"DEMD","MAIF") = DATA(RS,"INDM","MAIF","Y");
  DATA(RU,"INDM","MAIF","Y")                                                        = 0;
```

Departures from CAPRI: none.

<a id="e5"></a>
## DATA (l. 325-329)

CAPRI-MOD: `capri_mod/projection/equations/create_sim_ini_gdx_data.py`, `DATA_delete_aggregates_and_fertiliser_balance`: The member states' aggregate columns (OAGGR) and export demand, the internal use of every input (INTF) and the net trade of the fertilisers: the member states' at "Y", the regions' but nitrogen's at "Y" and "BAS".

```gams
DATA(MS,COLS,ROWS,"Y")  $ SUM(SAMEAS(COLS,OAGGR),1)                               = 0;
DATA(RS,"INTF",IO,"Y")                                                            = 0;
DATA(MS,"NETF",IO,"Y")                                                            = 0;
DATA(RS,"NETF",IO,SCEN)  $ (NOT SUM(SAMEAS(MS,RS),1) and (not sameas(IO,"NITF"))) = 0;
DATA(MS,"EXPD",ROWS,"Y")                                                          = 0;
```

Departures from CAPRI: none.

<a id="e6"></a>
## DATA (l. 331-333)

CAPRI-MOD: `capri_mod/projection/equations/create_sim_ini_gdx_data.py`, `DATA_delete_market_balance`: The member states' market balance positions at "Y" (but the feed use FEDM, and the products without a market, NONEND).

```gams
DATA(MS,MRKBAL,ROWS,"Y") $ ( (NOT NONEND(ROWS))
                           $ (NOT SAMEAS(MRKBAL,"FEDM"))
                           $ (NOT (SAMEAS(MRKBAL,"FEDM") $ SAMEAS(ROWS,"MAIF")))) = 0;
```

Departures from CAPRI: none.

<a id="e7"></a>
## DATA (l. 335-345)

CAPRI-MOD: `capri_mod/projection/equations/create_sim_ini_gdx_data.py`, `DATA_delete_prices_fertiliser_and_labour`: The member states' price indices at "BAS", the activities' fertiliser distribution and labour at "BAS" and "TRD", the member states' unit values at "Y" (UVAD, UVAB, UVAP) and the market regions' export and import unit values (UVAE, UVAI).

```gams
  DATA(MS,"PRII",ROWS,"BAS")                                                        = 0;
  DATA(RS,PACT,FERT_DIST,"BAS")                                                     = 0;
  DATA(RS,PACT,FERT_DIST,"TRD")                                                     = 0;
  DATA(RS,PACT,ILAB,"BAS")                                                          = 0;
  DATA(RS,PACT,ILAB,"TRD")                                                          = 0;
  DATA(MS,"UVAD",ROWS,"Y")                                                          = 0;
*
  DATA(MS,"UVAB",ROWS,"Y")                                                          = 0;
  DATA(MS,"UVAP",ROWS,"Y")                                                          = 0;
  DATA(RMS,"UVAE",ROWS,"Y")                                                         = 0;
  DATA(RMS,"UVAI",ROWS,"Y")                                                         = 0;
```

Departures from CAPRI: none.

<a id="e8"></a>
## DATA (l. 347-349)

CAPRI-MOD: `capri_mod/projection/equations/create_sim_ini_gdx_data.py`, `DATA_delete_inputs_and_data_activities`: The member states' gross production of the inputs but the feeds, and the data activities' rows but their levels (and those of GRAS and SETA) at "Y".

```gams
DATA(MS,"GROF",I,"Y")     $ (NOT FEED(I))                                         = 0;
DATA(RS,DACT,ROWS,"Y")$ ( (NOT SAMEAS(DACT,"GRAS")) $ (NOT SAMEAS(DACT,"SETA"))
                        $ (NOT SAMEAS(ROWS,"LEVL")))                              = 0;
```

Departures from CAPRI: none.

<a id="e9"></a>
## DATA (l. 351-355)

CAPRI-MOD: `capri_mod/projection/equations/create_sim_ini_gdx_data.py`, `DATA_delete_production_and_fertiliser_distribution`: The production position PROD at "Y" and "TRD", the farmland's fertiliser distribution at "BAS" and "Y", and the outputs' mineral fertiliser columns at "BAS".

```gams
DATA(RS,"PROD",ROWS,"Y")                                                          = 0;
DATA(RS,"PROD",ROWS,"TRD")                                                        = 0;
DATA(RS,"UAAR",FERT_DIST,"BAS")                                                   = 0;
DATA(RS,"UAAR",FERT_DIST,"Y")                                                     = 0;
DATA(RS,FNUT_COLS,O,"BAS")                                                        = 0;
```

Departures from CAPRI: none.

<a id="e10"></a>
## RS (l. 358-369)

CAPRI-MOD: `capri_mod/projection/equations/create_sim_ini_gdx_data.py`, `DATA_delete_regions_unit_values_and_contents`: In the regions (not the member states): the unit values of the inputs and outputs but fodder at "Y", and the contents but crude protein at "Y" and "BAS"; in the member states the feeds' inequality contents at "BAS".

```gams
RS(MS) = NO;
option kill=MAPPR;

MAPPR(IO) = YES;
MAPPR(FODDO) = NO;
MAPPR(FODDI) = NO;
DATA(RS,MAPP,MAPPR,"Y") = 0;
DATA(RS,REQSC,ROWS,"Y")   $ (NOT SAMEAS(REQSC,"CRPR")) = 0;
DATA(RS,REQSC,ROWS,"BAS") $ (NOT SAMEAS(REQSC,"CRPR")) = 0;
RS(MS) = YES;

DATA(MS,REQMSN,FEED,"BAS")    = 0;
```

Departures from CAPRI: none.

<a id="e11"></a>
## p_minFeedShare (l. 436-439)

CAPRI-MOD: `capri_mod/feed/equations/create_sim_ini_gdx.py`, `p_FeedShare_widened`: The minimum feed shares times one minus, the maximum shares (but 1) times one plus the feeds' rows of p_animReq; a maximum share above 0.9999 becomes 1.

```gams
  p_minFeedShare(RU,MAACT,A,FEED) $ p_minFeedShare(RU,MAACT,A,FEED) = p_minFeedShare(RU,MAACT,A,FEED) * (1.-p_animReq(RU,MAACT,A,FEED));
*
  p_maxFeedShare(RU,MAACT,A,FEED) $ (p_maxFeedShare(RU,MAACT,A,FEED) NE 1)      = p_maxFeedShare(RU,MAACT,A,FEED) * (1+p_animReq(RU,MAACT,A,FEED));
  p_maxFeedShare(RU,MAACT,A,FEED) $ (p_maxFeedShare(RU,MAACT,A,FEED) GT 0.9999) = 1.0;
```

Departures from CAPRI: none.

<a id="e12"></a>
## p_maxFeedShare (l. 444-445)

CAPRI-MOD: `capri_mod/feed/equations/create_sim_ini_gdx.py`, `p_maxFeedShare_not_fed`: No maximum share of a feed its member state does not use (at "BAS" in the base year, else at "TRD").

```gams
p_maxFeedShare(RU,maact,A,FEED) $ (not sum(MAP_RR(MS,RU), DATA(MS,"GROF",FEED,"BAS") $ (calyea("Y") EQ calyea("BAS"))
                                                        + DATA(MS,"GROF",FEED,"TRD") $ (calyea("Y") NE calyea("BAS"))))= 0;
```

Departures from CAPRI: none.

<a id="e13"></a>
## p_animReq (l. 447)

CAPRI-MOD: `capri_mod/feed/equations/create_sim_ini_gdx.py`, `p_animReq_feed_rows_erased`: The feeds' rows of p_animReq erased (used up by the shares).

```gams
p_animReq(RS,MAACT,A,FEED) = 0;
```

Departures from CAPRI: none.

<a id="e14"></a>
## p_animProdDays (l. 457-459)

CAPRI-MOD: `capri_mod/feed/equations/create_sim_ini_gdx.py`, `p_animProdDays_MS`: The member states' production days: their regions' days weighted by the herds.

```gams
p_animProdDays(MS,MAACT,A) $ (SUM(MAP_RR(MS,RU),v_actLevl.L(RU,MAACT,A)) gt eps)
  = SUM(MAP_RR(MS,RU),p_animProdDays(RU,MAACT,A) * v_actLevl.L(RU,MAACT,A))
  / SUM(MAP_RR(MS,RU),                             v_actLevl.L(RU,MAACT,A)) ;
```

Departures from CAPRI: none.

<a id="e15"></a>
## DATA (l. 461)

CAPRI-MOD: `capri_mod/feed/equations/create_sim_ini_gdx.py`, `DATA_DAYS`: The production days in DATA: the technologies' days weighted by their shares.

```gams
DATA(RS,MAACT,"Days","Y") $ DATA(RS,MAACT,"LEVL","Y") = SUM(A, p_animProdDays(RS,MAACT,A) * p_technFact(RS,MAACT,"LEVL",A));
```

Departures from CAPRI: none.
