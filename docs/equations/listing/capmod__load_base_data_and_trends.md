# capmod/load_base_data_and_trends.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/capmod/load_base_data_and_trends.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 36 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [44-56](#e1) | `DATA2` | `capri_mod.projection.equations.year_data.base_year.DATA2_base_deletions` | ported |
| [61](#e2) | `DATA` | `capri_mod.projection.equations.year_data.base_year.DATA_BAS_from_capreg` | ported |
| [125-131](#e3) | `DATA2` | `capri_mod.projection.equations.year_data.base_year.DATA2_base_labour_and_nutrients` | ported |
| [139-144](#e4) | `DATA` | `capri_mod.projection.equations.year_data.base_year.DATA_BAS_from_capreg` | ported |
| [192-195](#e5) | `check_uaar_base` | `capri_mod.projection.equations.year_data.base_year.check_uaar_base` | ported |
| [197-199](#e6) | `DATA` | `capri_mod.projection.equations.year_data.base_year.DATA_CERE_HSTY` | ported |
| [301](#e7) | `DATA2` | `capri_mod.projection.equations.year_data.trends.DATA2_GROF_FODDI` | ported |
| [309-323](#e8) | `DATA2` | `capri_mod.projection.equations.year_data.trends.DATA2_feeds_not_in_base` | ported |
| [325-326](#e9) | `DATA_TRD_from_trends` | `capri_mod.projection.equations.year_data.trends.DATA_TRD_from_trends` | ported |
| [329-335](#e10) | `DATA` | `capri_mod.projection.equations.year_data.trends.DATA_TRD_small_areas` | ported |
| [337-341](#e11) | `DATA` | `capri_mod.projection.equations.year_data.trends.DATA_TRD_GROF_OCRO` | ported |
| [343-383](#e12) | `loop` | `capri_mod.projection.equations.year_data.trends.DATA_TRD_FALL_invented` | ported |
| [398-400](#e13) | `DATA` | `capri_mod.projection.equations.year_data.trends.DATA_TRD_small_quantities` | ported |
| [513-516](#e14) | `check_uaar_trend` | `capri_mod.projection.equations.year_data.trends.check_uaar_trend` | ported |
| [528-532](#e15) | `DATA` | `capri_mod.projection.equations.year_data.trends.DATA_TRD_young_animals_fixed` | ported |
| [537-563](#e16) | `FROM_CAPTRD` | `capri_mod.projection.equations.year_data.trends.FROM_CAPTRD_` | ported |
| [565-566](#e17) | `DATA` | `capri_mod.projection.equations.year_data.trends.DATA_TRD_LOSF_STRA` | ported |
| [587-590](#e18) | `DATA` | `capri_mod.projection.equations.year_data.trends.DATA_TRD_LOSF_ratio` | ported |
| [592-595](#e19) | `DATA` | `capri_mod.projection.equations.year_data.trends.DATA_TRD_GROF_FODDI` | ported |
| [598-599](#e20) | `DATA` | `capri_mod.projection.equations.year_data.simulation_year.DATA_Y_` | ported |
| [632](#e21) | `DATA` | `capri_mod.projection.equations.year_data.simulation_year.DATA_Y_UAAR` | ported |
| [664-670](#e22) | `DATA` | `capri_mod.projection.equations.year_data.simulation_year.DATA_young_animal_coefficients` | ported |
| [672-676](#e23) | `DATA` | `capri_mod.projection.equations.year_data.simulation_year.DATA_delete_positions` | ported |
| [678-693](#e24) | `DATA` | `capri_mod.projection.equations.year_data.simulation_year.DATA_MS_feed_balances` | ported |
| [697-701](#e25) | `DATA` | `capri_mod.projection.equations.year_data.simulation_year.DATA_split_activities` | ported |
| [707-709](#e26) | `DATA` | `capri_mod.projection.equations.year_data.simulation_year.DATA_delete_after_year` | ported |
| [711-713](#e27) | `DATA` | `capri_mod.projection.equations.year_data.simulation_year.DATA_NO_QUTS_SGMI` | ported |
| [720-725](#e28) | `DATA` | `capri_mod.projection.equations.year_data.simulation_year.DATA_BIOF_PRCB_WHEA` | ported |
| [727-735](#e29) | `DATA` | `capri_mod.projection.equations.year_data.simulation_year.DATA_EXOG_tiny_feedstocks` | ported |
| [737-752](#e30) | `DATA` | `capri_mod.projection.equations.year_data.simulation_year.DATA_FSTG_PROD_biofuels` | ported |
| [753-763](#e31) | `DATA` | `capri_mod.projection.equations.year_data.simulation_year.DATA_DDGS` | ported |
| [765-770](#e32) | `Data` | `capri_mod.projection.equations.year_data.simulation_year.DATA_PRCY_CAK` | ported |
| [772-776](#e33) | `DATA` | `capri_mod.projection.equations.year_data.simulation_year.DATA_MAPR_MLK_small` | ported |
| [778-790](#e34) | `DATA` | `capri_mod.projection.equations.year_data.simulation_year.DATA_FATSPROT_MILK` | ported |
| [797-803](#e35) | `DATA_delete_contents` | `capri_mod.projection.equations.year_data.checks.DATA_delete_contents` | ported |
| [849-863](#e36) | `p_problemTol` | `capri_mod.projection.equations.year_data.checks.assert_year_data` | ported |

<a id="e1"></a>
## DATA2 (l. 44-56)

CAPRI-MOD: `capri_mod/projection/equations/year_data/base_year.py`, `DATA2_base_deletions`: The base year's data CAPRI does not use deleted: the animals' requirement rows, CATT, the activities' CARB, the EAA, the outputs' feed contents but CRPR and DRMA, and the regions' (not the member states') contents of the feeds but CRPR.

```gams
*   --- delete data which are not used in the following
*
   DATA2(RS,AACT,REQSR_M,"Y")   = 0;
    DATA2(RS,AACT,"CATT","Y")   = 0;
    DATA2(RS,PACT,"CARB","Y")   = 0;
*
    SET EAA(COLS) / EAAP,EAAB,EAAG /;
    DATA2(RS,EAA,ROWS,"Y")      = 0;
*
*  --- delete data never needed in the following (requirement content of outputs)
*      except those for CRPR and DRMA which are used in digestibility.gms
    DATA2(RS,REQSC,OSECO,"Y") $ (NOT (SAMEAS(REQSC,"CRPR") or SAMEAS(REQSC,"DRMA")))  = 0;
    DATA2(RU,REQSC,FEED,"Y")  $ ((NOT SUM(SAMEAS(RU,MS),1)) and (NOT SAMEAS(REQSC,"CRPR"))) = 0;
```

Departures from CAPRI: none.

<a id="e2"></a>
## DATA (l. 61)

CAPRI-MOD: `capri_mod/projection/equations/year_data/base_year.py`, `DATA_BAS_from_capreg`: The base year on "BAS" from CAPREG's results, over the columns and rows CAPRI reads (where CAPREG has a value); the activities' greenhouse gas aggregates, the animals' MINS and MAXS and the area's gas aggregates deleted; the water rows of "Y" deleted.

```gams
DATA(RS,CACT,"WATR","Y") = 0;
```

Departures from CAPRI: none.

<a id="e3"></a>
## DATA2 (l. 125-131)

CAPRI-MOD: `capri_mod/projection/equations/year_data/base_year.py`, `DATA2_base_labour_and_nutrients`: The labour rows of MINS and PRME deleted, and CAPREG's nutrient imports and exports per ha turned into totals.

```gams
    DATA2(RS,"MINS","LABT","Y") = 0;
    DATA2(RS,"MINS","LABF","Y") = 0;
    DATA2(RS,"PRME","LABF","Y") = 0;

*  --- Convert capreg data on IMPORT/EXPPRD from perha to total as in capmod output
    DATA2(RS,"EXPPRD",FNUT,"Y") = DATA2(RS,"EXPPRD",FNUT,"Y") * DATA2(RS,"UAAR","LEVL","Y") / 1000;
    DATA2(RS,"IMPORT",FNUT,"Y") = DATA2(RS,"IMPORT",FNUT,"Y") * DATA2(RS,"UAAR","LEVL","Y") / 1000;
```

Departures from CAPRI: none.

<a id="e4"></a>
## DATA (l. 139-144)

CAPRI-MOD: `capri_mod/projection/equations/year_data/base_year.py`, `DATA_BAS_from_capreg`: The base year on "BAS" from CAPREG's results, over the columns and rows CAPRI reads (where CAPREG has a value); the activities' greenhouse gas aggregates, the animals' MINS and MAXS and the area's gas aggregates deleted; the water rows of "Y" deleted.

```gams
DATA(RS,ColsRead,RowsRead,"BAS") $ DATA2(RS,ColsRead,RowsRead,"Y") = DATA2(RS,ColsRead,RowsRead,"Y");
DATA(RS,PACT,GASAGG,"BAS") = 0;
DATA(RS,MAACT,"MINS","BAS") = 0;
DATA(RS,MAACT,"MAXS","BAS") = 0;
DATA(RS,"UAAR",GASAGG,"BAS") = 0;
DATA(RS,PACT,"WATR","Y")   = 0;
```

Departures from CAPRI: none.

<a id="e5"></a>
## check_uaar_base (l. 192-195)

CAPRI-MOD: `capri_mod/projection/equations/year_data/base_year.py`, `check_uaar_base`: A region without the base year's agricultural area stops the run.

```gams
set empty; empty(rs) $ (NOT DATA(RS,"UAAR","LEVL","BAS")) = YES;
if ( card(empty) ne 0,
    abort "Missing base year data for agricultural area for some regions, %system.fn% %system.incline%",empty;
);
```

Departures from CAPRI: none.

<a id="e6"></a>
## DATA (l. 197-199)

CAPRI-MOD: `capri_mod/projection/equations/year_data/base_year.py`, `DATA_CERE_HSTY`: The cereals' HSTY row of CAPREG's base year at "BAS", "Y" and "TRD".

```gams
DATA(RS,"CERE","HSTY","BAS")     = DATA2(RS,"CERE","HSTY","Y");
DATA(RS,"CERE","HSTY","Y")       = DATA2(RS,"CERE","HSTY","Y");
DATA(RS,"CERE","HSTY","TRD")     = DATA2(RS,"CERE","HSTY","Y");
```

Departures from CAPRI: none.

<a id="e7"></a>
## DATA2 (l. 301)

CAPRI-MOD: `capri_mod/projection/equations/year_data/trends.py`, `DATA2_GROF_FODDI`: The fed fodder's gross production deleted where its fodder output has none.

```gams
DATA2(RS,"GROF",FODDI,"Y") $ (NOT SUM(FEED_TO_O(FODDI,FODDO), DATA2(RS,"GROF",FODDO,"Y"))) = 0;
```

Departures from CAPRI: none.

<a id="e8"></a>
## DATA2 (l. 309-323)

CAPRI-MOD: `capri_mod/projection/equations/year_data/trends.py`, `DATA2_feeds_not_in_base`: A feed without base-year gross production deleted from the trends (no requirements or contents for it), with its residues' feed use; and a feed use without the feed's gross production.

```gams
*       -- Not digestible entries for FEDM:
*
*          If there is no corresponding FEED use in BAS, there will be no requirements or contents
*          => this bulk feed would not be usable
*          => Delete all relevant entries of this FEED (observed for FENE in BA) and underlying RESIMP
    DATA2(RS,"GROF",FEED,"Y") $ (NOT DATA(RS,"GROF",FEED,"BAS")) = 0;
    DATA2(RS,"FEDM",FEED,"Y") $ (NOT DATA(RS,"GROF",FEED,"BAS")) = 0;
    DATA2(RS,"DOMM",FEED,"Y") $ (NOT DATA(RS,"GROF",FEED,"BAS")) = 0;
    DATA2(RS,"FEDM",RESIMP,"Y") $ (  (NOT SUM(FEED_TO_O(FEED_TRD,RESIMP), DATA(RS,"FEDM",FEED_TRD,"BAS")))
                                  $   DATA2(RS,"FEDM",RESIMP,"Y") ) = 0;
    DATA2(RS,"DOMM",RESIMP,"Y") $ (NOT DATA2(RS,"FEDM",RESIMP,"Y")) = 0;
    DATA2(RS,"MAPR",RESIMP,"Y") $ (NOT DATA2(RS,"FEDM",RESIMP,"Y")) = 0;

*          And conversely:
    DATA2(RS,"FEDM",ROWS,"Y") $ (NOT SUM(FEED_TO_O(FEED,ROWS), DATA2(RS,"GROF",FEED,"Y"))) = 0;
```

Departures from CAPRI: none.

<a id="e9"></a>
## DATA_TRD_from_trends (l. 325-326)

CAPRI-MOD: `capri_mod/projection/equations/year_data/trends.py`, `DATA_TRD_from_trends`: The trends on "TRD", over the columns and rows CAPRI reads.

```gams
option data2:2:3:1;
DATA(RS,ColsRead,RowsRead,"TRD") = DATA2(RS,ColsRead,RowsRead,"Y");
```

Departures from CAPRI: none.

<a id="e10"></a>
## DATA (l. 329-335)

CAPRI-MOD: `capri_mod/projection/equations/year_data/trends.py`, `DATA_TRD_small_areas`: Very small areas deleted: Greece's (EL250000) soya below 20 ha, other land below 1 m2.

```gams
* very small areas provoke infeasiblities in supply lp model

    DATA(RS,"SOYA","LEVL","TRD")$(SAMEAS(RS,"EL250000") and DATA(RS,"SOYA","LEVL","TRD") lt 0.02) = 0;

* Also often infeasiblities in supply models if some OLND area (containing RESLND) is smaller than 1 m2:

    DATA(RS,"OLND","LEVL","TRD") $ (DATA(RS,"OLND","LEVL","TRD") lt 1e-7) = 0;
```

Departures from CAPRI: none.

<a id="e11"></a>
## DATA (l. 337-341)

CAPRI-MOD: `capri_mod/projection/equations/year_data/trends.py`, `DATA_TRD_GROF_OCRO`: The other crops' gross production from the activities' levels and yields.

```gams
*TJ --- It seems as if NECR.OCRO yields and NECR.LEVL are invented in CAPTRD. If there is no OCRO.LEVL, then GROF is missing
*       This is inconsistent and needs to be fixed "somewhere", probably in CAPTRD.

    DATA(RS,"GROF","OCRO","TRD")
      = sum(MPACT $ pact_to_o(MPACT,"OCRO"), DATA(RS,MPACT,"OCRO","TRD")*DATA(RS,MPACT,"LEVL","TRD")) / 1000;
```

Departures from CAPRI: none (CAPRI's statement has no condition: every region of RS is set, to zero where no activity yields OCRO).

<a id="e12"></a>
## loop (l. 343-383)

CAPRI-MOD: `capri_mod/projection/equations/year_data/trends.py`, `DATA_TRD_FALL_invented`: A region without any set-aside or fallow (setfPact) gets 50 ha of fallow taken from its other fodder (keeping at least 20 ha of it), the fallow's labour from the smallest positive of the arable activities', and the member states' fallow, other fodder and its yield re-aggregated.

```gams
* --- If all setfPact are zero in a region, eq ecoSetAside_ is impossible or difficult (only via PULS or CATC) to comply with
*     => invent FALL = 50ha
loop(ru $ [not Sum(setfPact,DATA(RU,setfPact,"LEVL","TRD"))],

*     -- store the old OFAR level on "S99" as we will try to reallocate the 50ha from OFAR to FALL:
    DATA(RU,"OFAR","LEVL","S99") = DATA(RU,"OFAR","LEVL","TRD");
*    DATA(RU,"OFAR","LEVL","TRD")$ (not Sum(setfPact,DATA(RU,setfPact,"LEVL","TRD")))
    DATA(RU,"OFAR","LEVL","TRD")
*        ... but preserving at least 20ha of OFAR:
       = max(.02, DATA(RU,"OFAR","LEVL","TRD")-.05);

*     -- Apart from the areas only labour requirements are usually coming from the trends for FALL.
*        Take them from the minimum over all (positive) arbact
    DATA(RU,"FALL",ILAB,"TRD")
       = smin(arbact $ (DATA(RU,arbact,ILAB,"TRD") gt eps), DATA(RU,arbact,ILAB,"TRD"));

*     -- Here the "invented" area reallocation:
    DATA(RU,"FALL","LEVL","TRD") $ DATA(RU,"OFAR","LEVL","S99")
       = min(.05,DATA(RU,"OFAR","LEVL","S99")-DATA(RU,"OFAR","LEVL","TRD"));

*     -- Adjust gross production of OFAR to match the new levels
    DATA(RU,"GROF","OFAR","TRD") = DATA(RU,"OFAR","LEVL","TRD")*DATA(RU,"OFAR","OFAR","TRD")/1000;
);

*     -- Reaggregate areas, gross production and yields if regional areas have been changed
loop(ms $ sum(map_rr(ms,ru), DATA(RU,"OFAR","LEVL","S99")),
*    DATA(MS,"FALL","LEVL","TRD") $ Sum(MAP_RR(MS,RU) $ (DATA(RU,"FALL","LEVL","TRD") le 0.05),1)
    DATA(MS,"FALL","LEVL","TRD")
       = SUM(MAP_RR(MS,RU),DATA(RU,"FALL","LEVL","TRD"));

*    DATA(MS,"OFAR","LEVL","TRD") $ Sum(MAP_RR(MS,RU) $ (DATA(RU,"FALL","LEVL","TRD") le 0.05),1)
    DATA(MS,"OFAR","LEVL","TRD")
       = SUM(MAP_RR(MS,RU),DATA(RU,"OFAR","LEVL","TRD"));

    DATA(MS,"GROF","OFAR","TRD")
       = SUM(MAP_RR(MS,RU),DATA(RU,"GROF","OFAR","TRD"));

    DATA(MS,"OFAR","OFAR","TRD")
       = DATA(MS,"GROF","OFAR","TRD")*1000 / DATA(MS,"OFAR","LEVL","TRD");
);
    DATA(RU,"OFAR","LEVL","S99") = 0;
```

Departures from CAPRI: none.

<a id="e13"></a>
## DATA (l. 398-400)

CAPRI-MOD: `capri_mod/projection/equations/year_data/trends.py`, `DATA_TRD_small_quantities`: Tiny gross production (up to 1e-10) and feed coefficients (up to 1e-8) deleted, and the fodder outputs' producer prices.

```gams
DATA(RS,"GROF",RowsRead,"TRD") $ (DATA(RS,"GROF",RowsRead,"TRD") LE 1.E-10) = 0;
DATA(RS,MAACT,FEED,"TRD")      $ (DATA(RS,MAACT,FEED,"TRD")      LE 1.E-8)  = 0;
DATA(RS,"UVAP",FODDO,"TRD") = 0;
```

Departures from CAPRI: none. (l. 396-397, the biofuels' feedstocks, are not ported, module docstring.) A negative value is deleted too, as GAMS's "LE".

<a id="e14"></a>
## check_uaar_trend (l. 513-516)

CAPRI-MOD: `capri_mod/projection/equations/year_data/trends.py`, `check_uaar_trend`: A region without the trends' agricultural area stops the run.

```gams
set empty; empty(rs) $ (NOT DATA(RS,"UAAR","LEVL","TRD")) = YES;
if ( card(empty) ne 0, display empty;
  abort "Missing trend projection for agricultural area for some regions, %system.fn% %system.incline%",
    "in %results_in%\baseline\%trendFileName%");
```

Departures from CAPRI: none.

<a id="e15"></a>
## DATA (l. 528-532)

CAPRI-MOD: `capri_mod/projection/equations/year_data/trends.py`, `DATA_TRD_young_animals_fixed`: The fixed young-animal inputs and outputs per head (1000 per 1000 heads), and no production or yield of the activities on "TRD".

```gams
DATA(RS,FIX_YAI,IYANI,"TRD") $ (PACT_TO_I(FIX_YAI,IYANI) and DATA(RS,FIX_YAI,"LEVL","TRD")) = 1000;
DATA(RS,FIX_YAO,OYANI,"TRD") $ (PACT_TO_O(FIX_YAO,OYANI) and DATA(RS,FIX_YAO,"LEVL","TRD")) = 1000;

DATA(RS,PACT,"PROD","TRD") = 0;
DATA(RS,PACT,"YILD","TRD") = 0;
```

Departures from CAPRI: none.

<a id="e16"></a>
## FROM_CAPTRD (l. 537-563)

CAPRI-MOD: `capri_mod/projection/equations/year_data/trends.py`, `FROM_CAPTRD_`: The positions taken from the trends: those CAPTRD wrote for any member state or aggregate, the levels of the set-aside and of every activity, the market and feed balance positions, the emissions; not the animals' MINS and MAXS nor rape's NONS.

```gams
    FROM_CAPTRD(ColsRead,RowsRead) $ SUM(MSALL $ DATA2(MSALL,ColsRead,RowsRead,"Y"),1) = YES;
    option kill=DATA2;
$include 'util\kill_model1.gms';
*
*   --- Obligatory set-aside level is probably zero for the projection period, but needs to be taken over!
*       otherwise, base year hectarage will end up in the calibration point, and the model will become infeasible
*
    FROM_CAPTRD(RSET,"LEVL")        = YES;
    FROM_CAPTRD("LOSF",ROWS)      = YES;
    FROM_CAPTRD("SEDF",ROWS)      = YES;
    FROM_CAPTRD("SEDM",ROWS)      = YES;
    FROM_CAPTRD("STCM",ROWS)        = YES;
    FROM_CAPTRD("SADM",ROWS)        = YES;
    FROM_CAPTRD("FEDM",Rows)        = YES;
    FROM_CAPTRD(COLS,GASAGG)        = YES;
    FROM_CAPTRD(COLS,GAS_EMIS)      = YES;
    FROM_CAPTRD(COLS,GHGSDEL_ROWS)  = YES;
    FROM_CAPTRD(COLS,"GWPA")        = YES;
    FROM_CAPTRD(MAACT,"MINS")       = NO;
    FROM_CAPTRD(MAACT,"MAXS")       = NO;

* ag: Problem in farm types (should be loaded from res bas and never from trends)
    FROM_CAPTRD("RAPE","NONS")       = NO;
* ag: Use "lev" from trends (also zero values that no BAS values are used)
    FROM_CAPTRD(mpact,"levl")        = YES;
* ag: for AL grof in ft mode was missing
    FROM_CAPTRD("grof",feed)        = YES;
```

Departures from CAPRI: none.

<a id="e17"></a>
## DATA (l. 565-566)

CAPRI-MOD: `capri_mod/projection/equations/year_data/trends.py`, `DATA_TRD_LOSF_STRA`: The straw's losses at the base year's share of its gross production.

```gams
DATA(RS,"LOSF","STRA","TRD") $ DATA(RS,"GROF","STRA","BAS")
    = DATA(RS,"GROF","STRA","TRD") * DATA(RS,"LOSF","STRA","BAS")/DATA(RS,"GROF","STRA","BAS");
```

Departures from CAPRI: none.

<a id="e18"></a>
## DATA (l. 587-590)

CAPRI-MOD: `capri_mod/projection/equations/year_data/trends.py`, `DATA_TRD_LOSF_ratio`: The regions' losses at their member state's loss share of gross production.

```gams
*      => Need for a fix:
    DATA(RU,"LOSF",losfItem,"TRD") = DATA(RU,"GROF",losfItem,"TRD")
                                   * SUM(R_RAGG(RU,MS) $ DATA(MS,"GROF",losfItem,"TRD"),
                                     DATA(MS,"LOSF",losfItem,"TRD")/DATA(MS,"GROF",losfItem,"TRD"));
```

Departures from CAPRI: none (every region of RU is set: to zero where its member state has no gross production of the item).

<a id="e19"></a>
## DATA (l. 592-595)

CAPRI-MOD: `capri_mod/projection/equations/year_data/trends.py`, `DATA_TRD_GROF_FODDI`: The fed fodder's gross production: its fodder outputs' gross production less losses, and less the exogenous industrial demand of fodder maize (energy maize), at least 0.

```gams
    DATA(RU,"GROF",FODDI,"TRD") = MAX(0,SUM(FEED_TO_O(FODDI,losfItem), DATA(RU,"GROF",losfItem,"TRD")
                                                                      -DATA(RU,"LOSF",losfItem,"TRD")
*                                                                     consider the case of energy maize (in Germany)
                                                                      -DATA(RU,"INDM",losfItem,"TRD") $ SAMEAS(losfItem,"MAIF")));
```

Departures from CAPRI: none.

<a id="e20"></a>
## DATA (l. 598-599)

CAPRI-MOD: `capri_mod/projection/equations/year_data/simulation_year.py`, `DATA_Y_`: The year's data: the trends where CAPTRD projects the position, the base year elsewhere.

```gams
DATA(RS,ColsRead,RowsRead,"Y") = DATA(RS,ColsRead,RowsRead,"BAS") $ (NOT FROM_CAPTRD(ColsRead,RowsRead))
                               + DATA(RS,ColsRead,RowsRead,"TRD") $ FROM_CAPTRD(ColsRead,RowsRead);
```

Departures from CAPRI: none.

<a id="e21"></a>
## DATA (l. 632)

CAPRI-MOD: `capri_mod/projection/equations/year_data/simulation_year.py`, `DATA_Y_UAAR`: The year's agricultural area: the sum of the crop activities' levels.

```gams
DATA(RS,"uaar","levl","Y") = SUM(cact, DATA(RS,cact,"levl","Y"));
```

Departures from CAPRI: none.

<a id="e22"></a>
## DATA (l. 664-670)

CAPRI-MOD: `capri_mod/projection/equations/year_data/simulation_year.py`, `DATA_young_animal_coefficients`: The young animals' input and output coefficients of a region from its member state's base year where missing, and their gross production at "TRD" and "Y".

```gams
   DATA(RU,MAACT,OIYANI,"BAS") $ ((NOT DATA(RU,MAACT,OIYANI,"BAS")) and PACT_TO_IO(MAACT,OIYANI) and DATA(RU,MAACT,"LEVL","BAS"))
      = SUM(R_RAGG(RU,MS), DATA(MS,MAACT,OIYANI,"BAS"));
   DATA(RU,MAACT,OIYANI,"TRD") $ ((NOT DATA(RU,MAACT,OIYANI,"TRD")) and PACT_TO_IO(MAACT,OIYANI) and DATA(RU,MAACT,"LEVL","BAS"))
      = SUM(R_RAGG(RU,MS), DATA(MS,MAACT,OIYANI,"BAS"));
*
   DATA(RS,"GROF",OIYANI,"TRD") = SUM(PACT_TO_IO(MAACT,OIYANI), DATA(RS,MAACT,OIYANI,"TRD")*DATA(RS,MAACT,"LEVL","TRD")) * 0.001;
   DATA(RS,"GROF",OIYANI,"Y")   = SUM(PACT_TO_IO(MAACT,OIYANI), DATA(RS,MAACT,OIYANI,"Y")  *DATA(RS,MAACT,"LEVL","Y")) * 0.001;
```

Departures from CAPRI: none.

<a id="e23"></a>
## DATA (l. 672-676)

CAPRI-MOD: `capri_mod/projection/equations/year_data/simulation_year.py`, `DATA_delete_positions`: The unit values of the regions below the member states (but the fodder's), the agricultural area's rows, the member states' inhabitants' rows but LEVL, and the activities' requirement rows on "TRD" deleted.

```gams
   DATA(RS,MAPP,IO,SCEN) $ ((NOT SUM(SAMEAS(MS,RS),1)) and (NOT FODDIO(IO))) = 0;
   DATA(RS,"UAAR",IO,SCEN) = 0;
*
   DATA(MS,"INHA",ROWS,"TRD") $ (NOT SAMEAS(ROWS,"LEVL"))= 0;
   DATA(RS,PACT,REQSR_M,"TRD")  = 0;
```

Departures from CAPRI: none.

<a id="e24"></a>
## DATA (l. 678-693)

CAPRI-MOD: `capri_mod/projection/equations/year_data/simulation_year.py`, `DATA_MS_feed_balances`: The member states' young animals' gross production at "TRD" from "BAS" where missing; the feed use of the milk for feeding at its gross production; the feeds' gross production and feed use from their rows' feed use; the feeds' domestic use without feed use deleted; the feeds' unit values at "TRD" from "Y" where missing.

```gams
   DATA(MS,"GROF",OIYANI,"TRD") $ (NOT DATA(MS,"GROF",OIYANI,"TRD")) = DATA(MS,"GROF",OIYANI,"BAS");
*

   DATA(MS,"FEDM","COMF","Y")    = DATA(MS,"GROF","COMF","Y");
   DATA(MS,"FEDM","COMF","TRD")  = DATA(MS,"GROF","COMF","TRD");

   DATA(MS,"FEDM","SGMF","Y")    = DATA(MS,"GROF","SGMF","Y");
   DATA(MS,"FEDM","SGMF","TRD")  = DATA(MS,"GROF","SGMF","TRD");

*
   DATA(MS,"GROF",FEED,"Y")   = SUM(FEED_TO_O(FEED,ROWS), DATA(MS,"FEDM",ROWS,"Y"));
   DATA(MS,"GROF",FEED,"TRD") = SUM(FEED_TO_O(FEED,ROWS), DATA(MS,"FEDM",ROWS,"TRD"));
   DATA(MS,"FEDM",FEED,"Y")   = SUM(FEED_TO_O(FEED,ROWS), DATA(MS,"FEDM",ROWS,"Y"));
   DATA(MS,"DOMM",FEED,"Y") $ (NOT DATA(MS,"FEDM",FEED,"Y")) = 0;

   DATA(RS,"UVAG",FEED,"TRD")   $ (NOT DATA(RS,"UVAG",FEED,"TRD")) = DATA(RS,"UVAG",FEED,"Y");
```

Departures from CAPRI: none.

<a id="e25"></a>
## DATA (l. 697-701)

CAPRI-MOD: `capri_mod/projection/equations/year_data/simulation_year.py`, `DATA_split_activities`: The split activities' (DCOL/DCOH, BULL/BULH, HEIL/HEIH, GRAE/GRAI) coefficients at "TRD", where missing, as their base year's times the trend's change of the activity they split; "Y" = "TRD" for them.

```gams
   DATA(RS,SplitActs,IOP,"TRD") $ (PACT_TO_IO(SplitActs,IOP) and (NOT DATA(RS,SplitActs,IOP,"TRD"))
                          and SUM(DACT_TO_PACT(DACT,SplitActs), DATA(RS,DACT,IOP,"BAS")*DATA(RS,DACT,IOP,"TRD")))
    = DATA(RS,SplitActs,IOP,"BAS") * SUM(DACT_TO_PACT(DACT,SplitActs), DATA(RS,DACT,IOP,"TRD")/DATA(RS,DACT,IOP,"BAS"));
*
   DATA(RS,SplitActs,IOP,"Y")  = DATA(RS,SplitActs,IOP,"TRD");
```

Departures from CAPRI: none.

<a id="e26"></a>
## DATA (l. 707-709)

CAPRI-MOD: `capri_mod/projection/equations/year_data/simulation_year.py`, `DATA_delete_after_year`: The activities' non-feed coefficients on "TRD", the animals' requirement rows and the DACT activities' data deleted ("Y" holds what the simulation uses).

```gams
DATA(RS,PACT,IOP,"TRD")     $ (PACT_TO_IO(PACT,IOP) and (NOT SUM(SAMEAS(FEED,IOP),1))) = 0;
DATA(RS,AACT,REQSR_M,SCEN)   = 0;
DATA(RS,DACT,ROWS,SCEN)    = 0;
```

Departures from CAPRI: none.

<a id="e27"></a>
## DATA (l. 711-713)

CAPRI-MOD: `capri_mod/projection/equations/year_data/simulation_year.py`, `DATA_NO_QUTS_SGMI`: Norway's sheep and goat milk quota at its production.

```gams
*  ---- WB: intermediate solution for sheep & goat milk quota in NO
*
   DATA("NO000000","QUTS","SGMI","Y") = DATA("NO000000","GROF","SGMI","Y");
```

Departures from CAPRI: none.

<a id="e28"></a>
## DATA (l. 720-725)

CAPRI-MOD: `capri_mod/projection/equations/year_data/simulation_year.py`, `DATA_BIOF_PRCB_WHEA`: Wheat's biofuel feedstock use, the sum of soft and durum wheat's, and its processing coefficients, soft wheat's.

```gams
DATA(RMS,"BIOF","WHEA",SCEN) =  DATA(RMS,"BIOF","SWHE",SCEN) + DATA(RMS,"BIOF","DWHE",SCEN);
DATA(RMS,"BIOF","WHEA","TRD") = DATA(RMS,"BIOF","WHEA","Y");
DATA(RMS,"PRCB","WHEA",SCEN) =  DATA(RMS,"PRCB","SWHE",SCEN);
DATA(RMS,"PRCB","WHEA","TRD") = DATA(RMS,"PRCB","WHEA","Y");
DATA(RMS,"PRCBY","WHEA",SCEN) =  DATA(RMS,"PRCBY","SWHE",SCEN);
DATA(RMS,"PRCBY","WHEA","TRD") = DATA(RMS,"PRCBY","WHEA","Y");
```

Departures from CAPRI: none.

<a id="e29"></a>
## DATA (l. 727-735)

CAPRI-MOD: `capri_mod/projection/equations/year_data/simulation_year.py`, `DATA_EXOG_tiny_feedstocks`: The biofuels made from a feedstock used at 0.5 thousand t or less are put on the exogenous production (EXOG), and those feedstock uses deleted.

```gams
** Store biofuel quantities produced by tiny feedstocks on exog

   DATA(RMS,"Exog",Seco_BioF,SCEN) = DATA(RMS,"Exog",Seco_BioF,SCEN)
                                   + SUM(Stock_to_fuel(XX,seco_bioF) $ (DATA(RMS,"PRCB",XX,SCEN) and (DATA(RMS,"BioF",XX,SCEN) le 0.5)),
                                        DATA(RMS,"BIOF",XX,SCEN) * DATA(RMS,"PRCB",XX,SCEN));

** delete the respective feedstock quantities

   DATA(RMS,"BioF",XX,SCEN) $ (DATA(RMS,"BioF",XX,SCEN) le 0.5) = 0;
```

Departures from CAPRI: none.

<a id="e30"></a>
## DATA (l. 737-752)

CAPRI-MOD: `capri_mod/projection/equations/year_data/simulation_year.py`, `DATA_FSTG_PROD_biofuels`: The first-generation biofuels' production (FSTG) from the feedstocks used and their processing coefficients, plus the exogenous; the biofuels' production, PROD (with the second generation, SECG, and the non-agricultural sources, NAGR), and their gross production and market production.

```gams
*** production of biofuels first generation

   DATA(RMS,"FSTG",SECO_BioF,SCEN)  = SUM(Stock_to_fuel(XX,seco_bioF) $ (DATA(RMS,"PRCB",XX,SCEN) and DATA(RMS,"BioF",XX,SCEN)),
                                        DATA(RMS,"BIOF",XX,SCEN) * DATA(RMS,"PRCB",XX,SCEN))
                                    + DATA(RMS,"Exog",Seco_BioF,SCEN);

** add second generation, and non agricultural sources

   DATA(RMS,"PROD",SECO_BioF,SCEN)  = DATA(RMS,"FSTG",SECO_BioF,SCEN) +DATA(RMS,"NAGR",SECO_BioF,SCEN) +DATA(RMS,"SECG",SECO_BioF,SCEN) ;

   DATA(RMS,"PROD",SECO_BioF,"TRD") = DATA(RMS,"PROD",SECO_BioF,"Y");
   DATA(RMS,"MAPR",SECO_BioF,"TRD") = DATA(RMS,"PROD",SECO_BioF,"Y");

   DATA(RMS,"GROF",SECO_BioF,SCEN)  = DATA(RMS,"PROD",SECO_BioF,SCEN) ;
   DATA(RMS,"GROF",SECO_BioF,"TRD") = DATA(RMS,"PROD",SECO_BioF,"TRD");
```

Departures from CAPRI: none.

<a id="e31"></a>
## DATA (l. 753-763)

CAPRI-MOD: `capri_mod/projection/equations/year_data/simulation_year.py`, `DATA_DDGS`: The member states' DDGS: produced from the feedstocks used for biofuels at their by-product coefficients (PRCBY), all fed.

```gams
DATA(MS,"PROD","DDGS",SCEN) = SUM(Stock_to_by(XX,"DDGS") $ (DATA(MS,"BioF",XX,SCEN) and DATA(MS,"PRCBY",XX,SCEN)),
                                                            DATA(MS,"BioF",XX,SCEN) *DATA(MS,"PRCBY",XX,SCEN));
DATA(MS,"FEDM","DDGS",SCEN) = DATA(MS,"PROD","DDGS",SCEN);
DATA(MS,"GROF","DDGS",SCEN) = DATA(MS,"PROD","DDGS",SCEN);

DATA(MS,"PROD","DDGS","TRD") = DATA(MS,"PROD","DDGS","Y");
DATA(MS,"FEDM","DDGS","TRD") = DATA(MS,"PROD","DDGS","Y");
DATA(MS,"GROF","DDGS","TRD") = DATA(MS,"PROD","DDGS","Y");

DATA(MS,"FEED","DDGS",SCEN) = DATA(MS,"FEDM","DDGS",SCEN);
DATA(MS,"FEED","DDGS","TRD") = DATA(MS,"FEDM","DDGS","Y");
```

Departures from CAPRI: none.

<a id="e32"></a>
## Data (l. 765-770)

CAPRI-MOD: `capri_mod/projection/equations/year_data/simulation_year.py`, `DATA_PRCY_CAK`: The cakes' processing coefficients (PRCY) where the oilseeds' crushing (PRCM) is known: the cake's production over its oilseeds' crushing.

```gams
** if some processing coefficients are missing

   Data(RMS,"PRCY",CAK,SCEN) $  SUM(SED_TO_CAK(SED,CAK),Data(RMS,"PRCM",SED,SCEN))
                             = Data(RMS,"PROD",CAK,SCEN) / SUM(SED_TO_CAK(SED,CAK),Data(RMS,"PRCM",SED,SCEN));

   Data(RMS,"PRCY",CAK,"TRD") = Data(RMS,"PRCY",CAK,"Y");
```

Departures from CAPRI: none.

<a id="e33"></a>
## DATA (l. 772-776)

CAPRI-MOD: `capri_mod/projection/equations/year_data/simulation_year.py`, `DATA_MAPR_MLK_small`: The member states' dairy products whose base-year market production is 1e-3 thousand t or less: their market production deleted at every position (where the base has none, too).

```gams
* --- correct FATS/PROT content of raw milk to match

    DATA(MS,"MAPR",MLK,"BAS") $ (DATA(MS,"MAPR",MLK,"BAS") LE 1.E-3) = 0;
    DATA(MS,"MAPR",MLK,"Y")   $ (DATA(MS,"MAPR",MLK,"BAS") LE 1.E-3) = 0;
    DATA(MS,"MAPR",MLK,"TRD") $ (DATA(MS,"MAPR",MLK,"BAS") LE 1.E-3) = 0;
```

Departures from CAPRI: none.

<a id="e34"></a>
## DATA (l. 778-790)

CAPRI-MOD: `capri_mod/projection/equations/year_data/simulation_year.py`, `DATA_FATSPROT_MILK`: The raw milk's fat and protein contents that match the dairy products': the fat and protein in the products made (market production less the processing use, times the products' contents) over the raw milk processed (PRCM of MILK), for "Y" (and so "TRD") and "BAS". The total, kept on (FATS or PROT, LEVL), is deleted on "BAS".

```gams
DATA(MS,FATSPROT,"LEVL","Y") =
  sum(MLK $ (NOT SAMEAS(MLK,"MILK")), (data(ms,"MAPR",MLK,"Y")-DATA(MS,"PRCM",MLK,"Y"))*data(ms,FATSPROT,mlk,"Y"));

DATA(MS,FATSPROT,"MILK","Y") $ DATA(MS,FATSPROT,"LEVL","Y")
  = DATA(MS,FATSPROT,"LEVL","Y")/data(MS,"PRCM","MILK","Y");
DATA(MS,FATSPROT,"MILK","TRD") = DATA(MS,FATSPROT,"MILK","Y");

DATA(MS,FATSPROT,"LEVL","BAS") =
  sum(MLK $ (NOT SAMEAS(MLK,"MILK")), (data(ms,"MAPR",MLK,"BAS")-DATA(MS,"PRCM",MLK,"BAS"))*data(ms,FATSPROT,mlk,"BAS"));

DATA(MS,FATSPROT,"MILK","BAS") $ DATA(MS,FATSPROT,"LEVL","BAS")
  = DATA(MS,FATSPROT,"LEVL","BAS")/data(MS,"PRCM","MILK","BAS");
DATA(MS,FATSPROT,"LEVL","BAS") = 0;
```

Departures from CAPRI: none.

<a id="e35"></a>
## DATA_delete_contents (l. 797-803)

CAPRI-MOD: `capri_mod/projection/equations/year_data/checks.py`, `DATA_delete_contents`: The EAA's positions, the outputs' feed contents but CRPR and DRMA, and the regions' (not the member states') contents of the feeds deleted.

```gams
   SET EAA(COLS) / EAAP,EAAB,EAAG /;
   DATA(RS,EAA,IO,SCEN)      = 0;
*
*  --- delete data never needed in the following (feed related contents of outputs)
*      except those for CRPR and DRMA which are used in digestibility.gms
   DATA(RS,REQSC,OSECO,SCEN) $ (NOT (SAMEAS(REQSC,"CRPR") or SAMEAS(REQSC,"DRMA")))  = 0;
   DATA(RU,REQSC,FEED,SCEN) $ (NOT SUM(SAMEAS(RU,MS),1)) = 0;
```

Departures from CAPRI: none.

<a id="e36"></a>
## p_problemTol (l. 849-863)

CAPRI-MOD: `capri_mod/projection/equations/year_data/checks.py`, `assert_year_data`: The year's activity levels are at least 1e-4 where positive, and each output's gross production is its activities' levels times yields within 1e-4 (but ARES and the organic fertilisers): CAPRI stops otherwise.

```gams
p_problemTol = 1E-4;
p_problem2D(rs,mpact) $ [(data(rs,mpact,"levl","y") gt 0) and (data(rs,mpact,"levl","y") lt p_problemTol)]
                          = data(rs,mpact,"levl","y");

$batInclude 'util\assert_empty_set.gms' p_problem2D 'Trend activity level is smaller than tolerable minimum'


* --- Verify that the loaded data satisfies basic balancing conditions
p_problemTol = 0.0001;
*     GROF must be LEVL*yield
problemItem2D(rs,o) $ [(not sameas(o,"ares")) and (not fout(o)) and (abs(data(rs,"grof",o,"y")
                          - sum(mpact $ pact_to_o(mpact,o), data(rs,mpact,"levl","y")*data(rs,mpact,o,"y"))/1000)
                          gt p_problemTol)] = yes;

$batInclude 'util\assert_empty_set.gms' problemItem2D 'Grof does not match levl*yield'
```

Departures from CAPRI: none.
