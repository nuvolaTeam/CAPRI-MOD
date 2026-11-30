# baseline/labour_ageline.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/baseline/labour_ageline.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 12 quoted blocks, 0 of them equations; 2 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [33](#e1) | `AGELINE` | `capri_mod.pipeline.captrd.equations.labour_ageline.AGELINE_GROF_SRNUTS1` | departure |
| [35](#e2) | `AGELINE` | `capri_mod.pipeline.captrd.equations.labour_ageline.AGELINE_GROF_MS` | ported |
| [39-55](#e3) | `AGELINE` | `capri_mod.pipeline.captrd.equations.labour_ageline.AGELINE_ANUAL_CHANGE` | ported |
| [59-60](#e4) | `LOOP` | `capri_mod.pipeline.captrd.equations.labour_ageline.AGELINE_ANUAL_CHANGE_fill` | ported |
| [66](#e5) | `AGELINE` | `capri_mod.pipeline.captrd.equations.labour_ageline.AGELINE_EXPT_CHANGE` | ported |
| [74-76](#e6) | `AGELINE` | `capri_mod.pipeline.captrd.equations.labour_ageline.AGELINE_MIN_CHANGE` | ported |
| [80-87](#e7) | `AGELINE` | `capri_mod.pipeline.captrd.equations.labour_ageline.AGELINE_MAX_CHANGE` | ported |
| [175](#e8) | `p_labourPerAct` | `capri_mod.pipeline.captrd.equations.labour_ageline.p_labourPerAct_MinRequirement_BASM` | ported |
| [177](#e9) | `p_labourPerAct` | `capri_mod.pipeline.captrd.equations.labour_ageline.p_labourPerAct_MinRequirement` | departure |
| [183](#e10) | `p_labourPerAct` | `capri_mod.pipeline.captrd.equations.labour_ageline.p_labourPerAct_GROF_MinRequirement` | ported |
| [186-189](#e11) | `p_labourPerAct` | `capri_mod.pipeline.captrd.equations.labour_ageline.p_labourPerAct_fromAct` | ported |
| [198-199](#e12) | `p_labourPerAct` | `capri_mod.pipeline.captrd.equations.labour_ageline.p_labourPerAct_CHANGE` | ported |

<a id="e1"></a>
## AGELINE (l. 33)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/labour_ageline.py`, `AGELINE_GROF_SRNUTS1`: AGELINE(SRNUTS1, "GROF", YEARS): a NUTS 1 region's holders of working age (25-65) in a survey year.

```gams
AGELINE(SRNUTS1,"GROF",YEARS) = SUM(W_AGE, AGELINE(SRNUTS1,W_AGE,YEARS));
```

Departures from CAPRI: the sum is pandas' (its own summation of the ages, as the port had it); the selection of the NUTS 1 regions, the ages and the years in the caller (labour.ageline_bounds).

<a id="e2"></a>
## AGELINE (l. 35)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/labour_ageline.py`, `AGELINE_GROF_MS`: AGELINE(MS, "GROF", YEARS): a country's holders of working age, its NUTS 1 regions' summed.

```gams
AGELINE(MS,"GROF",YEARS)      = SUM(MAP_RR(MS,SRNUTS1), AGELINE(SRNUTS1,"GROF",YEARS));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (labour.ageline_bounds / labour_bounds).

<a id="e3"></a>
## AGELINE (l. 39-55)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/labour_ageline.py`, `AGELINE_ANUAL_CHANGE`: AGELINE(MS, "ANUAL_CHANGE", survey year): the annual change rate of the holders between a survey year and the next (1993-1995, 1995-1997, 1997-2000, 2000-2003, 2003-2012, 2012-2015).

```gams
AGELINE(MS,"ANUAL_CHANGE","1993") $ AGELINE(MS,"GROF","1993")
 =  (AGELINE(MS,"GROF","1995") / AGELINE(MS,"GROF","1993")) ** (1/2);

AGELINE(MS,"ANUAL_CHANGE","1995") $ AGELINE(MS,"GROF","1995")
 =  (AGELINE(MS,"GROF","1997") / AGELINE(MS,"GROF","1995")) ** (1/2);

AGELINE(MS,"ANUAL_CHANGE","1997") $ AGELINE(MS,"GROF","1997")
 =  (AGELINE(MS,"GROF","2000") / AGELINE(MS,"GROF","1997")) ** (1/3);

AGELINE(MS,"ANUAL_CHANGE","2000") $ AGELINE(MS,"GROF","2000")
 =  (AGELINE(MS,"GROF","2003") / AGELINE(MS,"GROF","2000")) ** (1/3);

AGELINE(MS,"ANUAL_CHANGE","2003") $ AGELINE(MS,"GROF","2003")
 =  (AGELINE(MS,"GROF","2012") / AGELINE(MS,"GROF","2003")) ** (1/9);

AGELINE(MS,"ANUAL_CHANGE","2012") $ AGELINE(MS,"GROF","2012")
 =  (AGELINE(MS,"GROF","2015") / AGELINE(MS,"GROF","2012")) ** (1/3);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (labour.ageline_bounds / labour_bounds).

<a id="e4"></a>
## LOOP (l. 59-60)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/labour_ageline.py`, `AGELINE_ANUAL_CHANGE_fill`: AGELINE(MS, "ANUAL_CHANGE", YEARS) where the year has none: the year before's (sequentially, a LOOP).

```gams
LOOP((MS,YEARS) $ (NOT AGELINE(MS,"ANUAL_CHANGE",YEARS)),
  AGELINE(MS,"ANUAL_CHANGE",YEARS) = AGELINE(MS,"ANUAL_CHANGE",YEARS-1));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (labour.ageline_bounds / labour_bounds).

<a id="e5"></a>
## AGELINE (l. 66)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/labour_ageline.py`, `AGELINE_EXPT_CHANGE`: AGELINE(MS, "EXPT_CHANGE", EXANTE): the expected change of labour, the product of the annual change rates from the base year to the year before the ex-ante year.

```gams
AGELINE(MS,"EXPT_CHANGE",EXANTE) = PROD(YEARS $ (ORDT(YEARS) GE ORDT("BAS") AND ORDT(YEARS) LT ORDT(EXANTE)), AGELINE(MS,"ANUAL_CHANGE",YEARS));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (labour.ageline_bounds / labour_bounds).

<a id="e6"></a>
## AGELINE (l. 74-76)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/labour_ageline.py`, `AGELINE_MIN_CHANGE`: AGELINE(MS, "MIN_CHANGE", EXANTE): at least the smallest expected change of any country with one - 0.05, the own - 0.1, and 0.

```gams
AGELINE(MS,"MIN_CHANGE",EXANTE) = MAX( SMIN(MS1 $ AGELINE(MS1,"EXPT_CHANGE",EXANTE), AGELINE(MS1,"EXPT_CHANGE",EXANTE)) - 0.05,
                                       AGELINE(MS,"EXPT_CHANGE",EXANTE) - 0.1,
                                       0 );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (labour.ageline_bounds / labour_bounds).

<a id="e7"></a>
## AGELINE (l. 80-87)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/labour_ageline.py`, `AGELINE_MAX_CHANGE`: AGELINE(MS, "MAX_CHANGE", EXANTE): at most the largest expected change of any country + 0.05, the own + 0.1 (where the country has one), and 1.

```gams
AGELINE(MS,"MAX_CHANGE",EXANTE) $ AGELINE(MS,"EXPT_CHANGE",EXANTE)
                                = MIN( SMAX(MS1, AGELINE(MS1,"EXPT_CHANGE",EXANTE)) + 0.05,
                                       AGELINE(MS,"EXPT_CHANGE",EXANTE) + 0.1,
                                       1 );

AGELINE(MS,"MAX_CHANGE",EXANTE) $ (NOT AGELINE(MS,"EXPT_CHANGE",EXANTE))
                                = MIN( SMAX(MS1, AGELINE(MS1,"EXPT_CHANGE",EXANTE)) + 0.05,
                                       1 );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (labour.ageline_bounds / labour_bounds).

<a id="e8"></a>
## p_labourPerAct (l. 175)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/labour_ageline.py`, `p_labourPerAct_MinRequirement_BASM`: p_labourPerAct(MS, MPACT, "LABT", "BASM", "MinRequirement"): an activity's minimum labour requirement, the smaller of the minimum (p_minLabourPerAct, h per unit, 2008) and 75% of it plus 25% of the country's own LABT.

```gams
p_labourPerAct(MS,MPACT,"LABT","BASM","MinRequirement") = MIN(p_labourPerAct("MinValue",MPACT,"LABT","BASM","DATA"), 0.75 * p_labourPerAct("MinValue",MPACT,"LABT","BASM","DATA") + 0.25 * p_labourPerAct(MS,MPACT,"LABT","BASM","DATA"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (labour.ageline_bounds / labour_bounds).

<a id="e9"></a>
## p_labourPerAct (l. 177)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/labour_ageline.py`, `p_labourPerAct_MinRequirement`: p_labourPerAct(MS, MPACT, "LABT", EXANTE, "MinRequirement"): the base year's minimum requirement, 0.5% less a year of technical progress.

```gams
p_labourPerAct(MS,MPACT,"LABT",EXANTE,"MinRequirement") = p_labourPerAct(MS,MPACT,"LABT","BASM","MinRequirement") * PROD(YEARS $ (ORDT(YEARS) GE ORDT("BAS") AND ORDT(YEARS) LT ORDT(EXANTE)), 0.995);
```

Departures from CAPRI: CAPRI's PROD of 0.995 over the years is the port's 0.995 ** n (it may differ in the last digit); the domain condition in the caller (labour.labour_bounds).

<a id="e10"></a>
## p_labourPerAct (l. 183)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/labour_ageline.py`, `p_labourPerAct_GROF_MinRequirement`: p_labourPerAct(MS, "GROF", "LABT", EXANTE, "MinRequirement"): the country's minimum labour at its base levels, in 1000 hours.

```gams
p_labourPerAct(MS,"GROF","LABT",EXANTE,"MinRequirement") = SUM(MPACT, p_labourPerAct(MS,MPACT,"LABT",EXANTE,"MinRequirement") * P_DATA(MS,MPACT,"LEVL","BASM") * 0.001);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (labour.ageline_bounds / labour_bounds).

<a id="e11"></a>
## p_labourPerAct (l. 186-189)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/labour_ageline.py`, `p_labourPerAct_fromAct`: p_labourPerAct(MS, "GROF", "LABT", EXANTE, "MIN_fromAct" / "MAX_fromAct"): the minimum labour over the base labour, x 0.9 and x 1.5 (EXPT_fromAct, x 1, the port does not keep). Returns (min, max), zeros where the base is zero.

```gams
p_labourPerAct(MS,"GROF","LABT",EXANTE,"EXPT_fromAct") $ p_labourPerAct(MS,"GROF","LABT","BASM","DATA") = p_labourPerAct(MS,"GROF","LABT",EXANTE,"MinRequirement") / p_labourPerAct(MS,"GROF","LABT","BASM","DATA");
* define min and max to account for uncertainty
p_labourPerAct(MS,"GROF","LABT",EXANTE,"MIN_fromAct") $ p_labourPerAct(MS,"GROF","LABT","BASM","DATA") = p_labourPerAct(MS,"GROF","LABT",EXANTE,"MinRequirement") / p_labourPerAct(MS,"GROF","LABT","BASM","DATA") * 0.9;
p_labourPerAct(MS,"GROF","LABT",EXANTE,"MAX_fromAct") $ p_labourPerAct(MS,"GROF","LABT","BASM","DATA") = p_labourPerAct(MS,"GROF","LABT",EXANTE,"MinRequirement") / p_labourPerAct(MS,"GROF","LABT","BASM","DATA") * 1.5;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (labour.ageline_bounds / labour_bounds).

<a id="e12"></a>
## p_labourPerAct (l. 198-199)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/labour_ageline.py`, `p_labourPerAct_CHANGE`: p_labourPerAct(MS, "GROF", "LABT", EXANTE, "MIN_CHANGE" / "MAX_CHANGE"): the larger of the age lines' and the activities' bound (P_DATA(MS, "MINS" / "MAXS", "LABO", EXANTE), l. 204-205).

```gams
p_labourPerAct(MS,"GROF","LABT",EXANTE,"MIN_CHANGE") = MAX(p_labourPerAct(MS,"GROF","LABT",EXANTE,"MIN_fromAgeline"),p_labourPerAct(MS,"GROF","LABT",EXANTE,"MIN_fromAct"));
p_labourPerAct(MS,"GROF","LABT",EXANTE,"MAX_CHANGE") = MAX(p_labourPerAct(MS,"GROF","LABT",EXANTE,"MAX_fromAgeline"),p_labourPerAct(MS,"GROF","LABT",EXANTE,"MAX_fromAct"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (labour.ageline_bounds / labour_bounds).
