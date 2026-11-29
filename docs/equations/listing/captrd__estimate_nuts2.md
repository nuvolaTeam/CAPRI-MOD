# captrd/estimate_nuts2.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/estimate_nuts2.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 28 quoted blocks, 0 of them equations; 6 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [95-99](#e1) | `V_EstV_up_LEVL` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_up_LEVL` | ported |
| [101-102](#e2) | `V_EstV_up_GRPC` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_up_GRPC` | ported |
| [105-109](#e3) | `V_EstV_up_LEVL_expert` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_up_LEVL_expert` | ported |
| [111-115](#e4) | `V_EstV_lo_LEVL` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_lo_LEVL` | ported |
| [118-122](#e5) | `V_EstV_lo_LEVL_expert` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_lo_LEVL_expert` | ported |
| [124-125](#e6) | `V_EstV_lo_GRPC` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_lo_GRPC` | ported |
| [131-143](#e7) | `V_EstV_up_IO` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_up_IO` | ported |
| [145-155](#e8) | `p_data` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_FSTR` | departure |
| [160-165](#e9) | `V_EstV_lo_IO` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_lo_IO` | ported |
| [169-177](#e10) | `V_EstV_NoYieldDrop` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_NoYieldDrop` | ported |
| [182-184](#e11) | `V_EstV_lo_floor` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_lo_floor` | ported |
| [186-187](#e12) | `V_EstV_lo_zero` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_lo_zero` | ported |
| [192-220](#e13) | `V_EstV_MEAT_EGGS` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_MEAT_EGGS` | ported |
| [222-225](#e14) | `V_EstV_lo_floor` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_lo_floor` | ported |
| [229-230](#e15) | `V_EstV_fx_no_ms_level` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_fx_no_ms_level` | ported |
| [234-253](#e16) | `V_EstV_GROF` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_GROF` | departure |
| [260-263](#e17) | `V_EstV_up_GROF_fodder` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_up_GROF_fodder` | ported |
| [265-268](#e18) | `V_EstV_lo_GROF_fodder` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_lo_GROF_fodder` | ported |
| [276-279](#e19) | `V_EstV_lo_LOSF` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_lo_LOSF` | ported |
| [281-285](#e20) | `V_EstV_up_LOSF` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_up_LOSF` | ported |
| [292](#e21) | `V_EstV_l_SUGB_SUGB` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_l_SUGB_SUGB` | ported |
| [294-311](#e22) | `V_EstV_GROF_SUGB` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_GROF_SUGB` | ported |
| [319-328](#e23) | `V_EstV_SUGB_LEVL` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_SUGB_LEVL` | departure |
| [354-355](#e24) | `V_EstV_lo_ARTIF` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_lo_ARTIF` | departure |
| [361-366](#e25) | `V_EstV_lo_ARTIF` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_lo_ARTIF` | departure |
| [368-369](#e26) | `V_EstV_fx_no_ms_level` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_fx_no_ms_level` | ported |
| [377-380](#e27) | `V_EstV_expert` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_expert` | ported |
| [398-400](#e28) | `p_data` | `capri_mod.pipeline.captrd.equations.estimate_nuts2.V_EstV_LOSF_STRA` | departure |

<a id="e1"></a>
## V_EstV_up_LEVL (l. 95-99)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_up_LEVL`: V_EstV.UP of a region's level: the national change applied to its base growing by 1.5% a year, at least the base + 0.01.

```gams
v_estV.UP(Rest,S_ColsEst,"LEVL",exAnte) $ (    p_data(Rest,S_ColsEst,"LEVL","BASM")
                                           and v_estV.range(Rest,S_ColsEst,"LEVL",exAnte))
    = MAX(p_result(MS,S_ColsEst,"LEVL",exAnte,"Step3")/p_data(MS,S_ColsEst,"LEVL","BASM") * p_data(Rest,S_ColsEst,"LEVL","BASM")
                     * (1.015**(OrdT(Exante)-OrdT("BAS"))),
          p_data(Rest,S_ColsEst,"LEVL","BASM")+0.01);
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2.bounds).

<a id="e2"></a>
## V_EstV_up_GRPC (l. 101-102)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_up_GRPC`: V_EstV.UP of a crop group's level: its crops' upper bounds (those with data) x 1.01.

```gams
v_estV.UP(Rest,Grpc,"LEVL",exAnte) $ p_data(Rest,Grpc,"LEVL","BASM")
           = SUM(CROPC_TO_G(MCACT,GRPC) $ p_data(Rest,MCACT,"LEVL","nObs"), v_estV.UP(Rest,MCACT,"LEVL",exAnte)) * 1.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2.bounds).

<a id="e3"></a>
## V_EstV_up_LEVL_expert (l. 105-109)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_up_LEVL_expert`: V_EstV.UP of a region's level with an expert level: at least the expert's + 0.01.

```gams
v_estV.UP(Rest,S_ColsEst,"LEVL",exAnte) $ (    p_data(Rest,S_ColsEst,"LEVL","BASM")
                                           and v_estV.range(Rest,S_ColsEst,"LEVL",exAnte)
                                           and p_result(Rest,S_ColsEst,"LEVL",exAnte,"Expert"))
    = MAX(v_estV.UP(Rest,S_ColsEst,"LEVL",exAnte),
          p_result(Rest,S_ColsEst,"LEVL",exAnte,"Expert")+0.01);
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2.bounds).

<a id="e4"></a>
## V_EstV_lo_LEVL (l. 111-115)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_lo_LEVL`: V_EstV.LO of a region's level: at most its base - 0.01 (at least 1e-10) and the national change applied to the base falling by 1.5% a year.

```gams
v_estV.LO(Rest,S_ColsEst,"LEVL",exAnte) $ (    p_data(Rest,S_ColsEst,"LEVL","BASM")
                                           and v_estV.range(Rest,S_ColsEst,"LEVL",exAnte))
    = MIN(MAX(1.E-10,p_data(Rest,S_ColsEst,"LEVL","BASM")-0.01),
          p_result(MS,S_ColsEst,"LEVL",exAnte,"Step3")/p_data(MS,S_ColsEst,"LEVL","BASM") * p_data(Rest,S_ColsEst,"LEVL","BASM")
          * (0.985**(OrdT(Exante)-OrdT("BAS"))));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2.bounds).

<a id="e5"></a>
## V_EstV_lo_LEVL_expert (l. 118-122)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_lo_LEVL_expert`: V_EstV.LO of a region's level with an expert level: at most the expert's - 0.01.

```gams
v_estV.LO(Rest,S_ColsEst,"LEVL",exAnte) $ (    p_data(Rest,S_ColsEst,"LEVL","BASM")
                                           and v_estV.range(Rest,S_ColsEst,"LEVL",exAnte)
                                           and p_result(Rest,S_ColsEst,"LEVL",exAnte,"Expert"))
    = MIN(v_estV.LO(Rest,S_ColsEst,"LEVL",exAnte),
          p_result(Rest,S_ColsEst,"LEVL",exAnte,"Expert")-0.01);
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2.bounds).

<a id="e6"></a>
## V_EstV_lo_GRPC (l. 124-125)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_lo_GRPC`: V_EstV.LO of a crop group's level: its crops' lower bounds (those with data) x 0.99.

```gams
v_estV.LO(Rest,Grpc,"LEVL",exAnte) $ p_data(Rest,Grpc,"LEVL","BASM")
           = SUM(CROPC_TO_G(MCACT,GRPC) $ p_data(Rest,MCACT,"LEVL","nObs"), v_estV.LO(Rest,MCACT,"LEVL",exAnte)) * 0.99;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2.bounds).

<a id="e7"></a>
## V_EstV_up_IO (l. 131-143)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_up_IO`: V_EstV.UP of a region's input or output coefficient (not a feed, not straw): the national change applied to the base growing by 2% a year, at least 1.001 x it and the bound before + 0.1, at least the lower bound + 0.1.

```gams
         v_estV.UP(Rest,MPACT,S_RowsEst,exAnte) $ (p_data(MS,MPACT,S_RowsEst,"BASM") and p_data(Rest,MPACT,S_RowsEst,"BASM")
                            and PACT_TO_IO(MPACT,S_RowsEst)  and (NOT SUM(SAMEAS(FEED,S_RowsEst),1)) and (NOT SAMEAS(S_RowsEst,"STRA")))
             = MAX(v_estV.LO(Rest,MPACT,S_RowsEst,exAnte)+0.1,
*
*               -- ensure that the change projected at Member State level can be applied at NUTS 2 level as well
*
                 MIN(MAX(v_estV.UP(Rest,MPACT,S_RowsEst,exAnte)+0.1,
                       p_result(MS,MPACT,S_RowsEst,exAnte,"Step3")/p_data(MS,MPACT,S_RowsEst,"BASM") * p_data(Rest,MPACT,S_RowsEst,"BASM")*1.001),
*
*                 -- relative change projected at Member State level, plus 2% corridor per year
*
                          p_result(MS,MPACT,S_RowsEst,exAnte,"Step3")/p_data(MS,MPACT,S_RowsEst,"BASM") * p_data(Rest,MPACT,S_RowsEst,"BASM")
                                                                                                           * (1.02**(OrdT(Exante)-OrdT("BAS")))));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2.bounds).

<a id="e8"></a>
## p_data (l. 145-155)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_FSTR`: V_EstV.LO and .UP of the straw feed of an animal activity where the member state feeds straw and the region produces it: from zero to the largest of the member state's base and result, the region's base and the bound before.

```gams
p_data(Rest,MAACT,"FSTR","nObs") $ ( (     p_data(MS,MAACT,"FSTR","BAS") or p_result(MS,MAACT,"FSTR",exAnte,"Step3"))
                                       and p_data(Rest,"GROF","STRA","BAS")) = 1;

v_estV.UP(Rest,MAACT,"FSTR",exAnte) $ (     (p_data(MS,MAACT,"FSTR","BAS") or p_result(MS,MAACT,"FSTR",exAnte,"Step3"))
                                         and p_data(Rest,"GROF","STRA","BAS"))
    = MAX(p_data(MS,MAACT,"FSTR","BAS"),p_result(MS,MAACT,"FSTR",exAnte,"Step3"),
          p_data(Rest,MAACT,"FSTR","BAS"),v_estV.UP(Rest,MAACT,"FSTR",exAnte) $ (v_estV.UP(Rest,MAACT,"FSTR",exAnte) ne inf));

v_estV.LO(Rest,MAACT,"FSTR",exAnte) $ (    (p_data(MS,MAACT,"FSTR","BAS") or p_result(MS,MAACT,"FSTR",exAnte,"Step3"))
                                        and p_data(Rest,"GROF","STRA","BAS"))
    = 0;
```

Departures from CAPRI: the observation flag (l. 145-146) the caller adds to the region's data (new_nobs); the domain condition in the caller (estimate_nuts2.bounds).

<a id="e9"></a>
## V_EstV_lo_IO (l. 160-165)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_lo_IO`: V_EstV.LO of a region's input or output coefficient (not a feed): at least 80% of the national change applied to the base, at most 0.999 x it and the bound before - 0.1, at most the upper bound - 0.1.

```gams
v_estV.LO(Rest,MPACT,S_RowsEst,exAnte) $ (p_data(MS,MPACT,S_RowsEst,"BASM") and p_data(Rest,MPACT,S_RowsEst,"BASM")
                   and PACT_TO_IO(MPACT,S_RowsEst)  and (NOT SUM(SAMEAS(FEED,S_RowsEst),1)))
    =  MIN(v_estV.UP(Rest,MPACT,S_RowsEst,exAnte)-0.1,
           MAX(MIN(v_estV.LO(Rest,MPACT,S_RowsEst,exAnte)-0.1,
                p_result(MS,MPACT,S_RowsEst,exAnte,"Step3")/p_data(MS,MPACT,S_RowsEst,"BASM") * p_data(Rest,MPACT,S_RowsEst,"BASM")*0.999),
              p_result(MS,MPACT,S_RowsEst,exAnte,"Step3")/p_data(MS,MPACT,S_RowsEst,"BASM") * p_data(Rest,MPACT,S_RowsEst,"BASM")*0.8));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2.bounds).

<a id="e10"></a>
## V_EstV_NoYieldDrop (l. 169-177)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_NoYieldDrop`: V_EstV.LO and .UP of a region's yield that may not fall: the national change applied to its base, x min(0.98, 0.995^n) and x max(1.02, 1.005^n).

```gams
v_estV.LO(Rest,MPACT,S_RowsEst,exAnte) $ (p_data(MS,MPACT,S_RowsEst,"BASM") and p_data(Rest,MPACT,S_RowsEst,"BASM")
                   and PACT_TO_Y(MPACT,S_RowsEst)  and noYieldDrop(MPACT))
    = (p_result(MS,MPACT,S_RowsEst,exAnte,"Step3")/p_data(MS,MPACT,S_RowsEst,"BASM") * p_data(Rest,MPACT,S_RowsEst,"BASM"))
                                                                                       * MIN(0.98,0.995**(OrdT(Exante)-OrdT("BAS")));

v_estV.UP(Rest,MPACT,S_RowsEst,exAnte) $ (p_data(MS,MPACT,S_RowsEst,"BASM") and p_data(Rest,MPACT,S_RowsEst,"BASM")
                   and PACT_TO_Y(MPACT,S_RowsEst)  and noYieldDrop(MPACT))
    = (p_result(MS,MPACT,S_RowsEst,exAnte,"Step3")/p_data(MS,MPACT,S_RowsEst,"BASM") * p_data(Rest,MPACT,S_RowsEst,"BASM"))
                                                                                           * MAX(1.02,1.005**(OrdT(Exante)-OrdT("BAS")));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2.bounds).

<a id="e11"></a>
## V_EstV_lo_floor (l. 182-184)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_lo_floor`: V_EstV.LO of a region's position the member state has positive: at least 1e-10 (set twice by CAPRI).

```gams
v_estV.LO(Rest,MPACT,S_RowsEst,exAnte) $ (   (p_data(MS,MPACT,S_RowsEst,"BASM") GT 0)
                                           $ p_data(Rest,MPACT,S_RowsEst,"nObs"))
   = MAX(1.E-10,v_estV.LO(Rest,MPACT,S_RowsEst,exAnte));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2.bounds).

<a id="e12"></a>
## V_EstV_lo_zero (l. 186-187)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_lo_zero`: V_EstV.LO of a feed the member state feeds and the region has no base for, and of a position the member state's result has zero: zero.

```gams
v_estV.LO(Rest,MPACT,FEED,exAnte) $ ( (p_data(MS,MPACT,FEED,"BAS") GT 0) and (not p_data(Rest,MPACT,FEED,"BAS"))) = 0;
v_estV.LO(Rest,MPACT,S_RowsEst,exAnte) $ (  p_result(MS,MPACT,S_RowsEst,exAnte,"Step3") eq 0)                               = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2.bounds).

<a id="e13"></a>
## V_EstV_MEAT_EGGS (l. 192-220)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_MEAT_EGGS`: V_EstV.LO and .UP of the regions' meat and egg outputs (PORK, BEEF, POUM, SGMT, EGGS): almost fixed at the national change applied to the base (x 0.999 - 0.1, x 1.001 + 0.1).

```gams
         v_estV.LO(Rest,MAACT,"PORK",exAnte) $ p_data(Rest,MAACT,"PORK","nObs")
           =  p_result(MS,MAACT,"PORK",exAnte,"Step3")/p_data(MS,MAACT,"PORK","BASM") * p_data(Rest,MAACT,"PORK","BASM")*0.999-0.1;
*
         v_estV.LO(Rest,MAACT,"BEEF",exAnte) $ p_data(Rest,MAACT,"BEEF","nObs")
           =  p_result(MS,MAACT,"BEEF",exAnte,"Step3")/p_data(MS,MAACT,"BEEF","BASM") * p_data(Rest,MAACT,"BEEF","BASM")*0.999-0.1;
*
         v_estV.LO(Rest,MAACT,"POUM",exAnte) $ p_data(Rest,MAACT,"POUM","nObs")
           =  p_result(MS,MAACT,"POUM",exAnte,"Step3")/p_data(MS,MAACT,"POUM","BASM") * p_data(Rest,MAACT,"POUM","BASM")*0.999-0.1;
*
         v_estV.LO(Rest,MAACT,"SGMT",exAnte) $ p_data(Rest,MAACT,"SGMT","nObs")
           =  p_result(MS,MAACT,"SGMT",exAnte,"Step3")/p_data(MS,MAACT,"SGMT","BASM") * p_data(Rest,MAACT,"SGMT","BASM")*0.999-0.1;
*
         v_estV.LO(Rest,MAACT,"EGGS",exAnte) $ p_data(Rest,MAACT,"EGGS","nObs")
           =  p_result(MS,MAACT,"EGGS",exAnte,"Step3")/p_data(MS,MAACT,"EGGS","BASM") * p_data(Rest,MAACT,"EGGS","BASM")*0.999-0.1;

         v_estV.UP(Rest,MAACT,"PORK",exAnte) $ p_data(Rest,MAACT,"PORK","nObs")
           =  p_result(MS,MAACT,"PORK",exAnte,"Step3")/p_data(MS,MAACT,"PORK","BASM") * p_data(Rest,MAACT,"PORK","BASM")*1.001+0.1;
*
         v_estV.UP(Rest,MAACT,"BEEF",exAnte) $ p_data(Rest,MAACT,"BEEF","nObs")
           =  p_result(MS,MAACT,"BEEF",exAnte,"Step3")/p_data(MS,MAACT,"BEEF","BASM") * p_data(Rest,MAACT,"BEEF","BASM")*1.001+0.1;
*
         v_estV.UP(Rest,MAACT,"POUM",exAnte) $ p_data(Rest,MAACT,"POUM","nObs")
           =  p_result(MS,MAACT,"POUM",exAnte,"Step3")/p_data(MS,MAACT,"POUM","BASM") * p_data(Rest,MAACT,"POUM","BASM")*1.001+0.1;
*
         v_estV.UP(Rest,MAACT,"SGMT",exAnte) $ p_data(Rest,MAACT,"SGMT","nObs")
           =  p_result(MS,MAACT,"SGMT",exAnte,"Step3")/p_data(MS,MAACT,"SGMT","BASM") * p_data(Rest,MAACT,"SGMT","BASM")*1.001+0.1;
*
         v_estV.UP(Rest,MAACT,"EGGS",exAnte) $ p_data(Rest,MAACT,"EGGS","nObs")
           =  p_result(MS,MAACT,"EGGS",exAnte,"Step3")/p_data(MS,MAACT,"EGGS","BASM") * p_data(Rest,MAACT,"EGGS","BASM")*1.001+0.1;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2.bounds).

<a id="e14"></a>
## V_EstV_lo_floor (l. 222-225)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_lo_floor`: V_EstV.LO of a region's position the member state has positive: at least 1e-10 (set twice by CAPRI).

```gams
v_estV.LO(Rest,MPACT,S_RowsEst,exAnte) $ ( ( p_data(MS,MPACT,S_RowsEst,"BASM") GT 0)
                                         $ p_result(MS,MPACT,S_RowsEst,exAnte,"Step3")
                                         $ p_data(Rest,MPACT,S_RowsEst,"nObs"))
   = MAX(1.E-10,v_estV.LO(Rest,MPACT,S_RowsEst,exAnte));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2.bounds).

<a id="e15"></a>
## V_EstV_fx_no_ms_level (l. 229-230)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_fx_no_ms_level`: V_EstV.FX of an activity's positions where the member state's result has no level: zero (set twice).

```gams
v_estV.FX(Rest,MPACT,S_RowsEst,exAnte) $ (p_data(Rest,MPACT,S_RowsEst,"nobs")
                     and (NOT SUM(RaggEst, p_result(RaggEst,MPACT,"LEVL",exAnte,"Step3")))) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2.bounds).

<a id="e16"></a>
## V_EstV_GROF (l. 234-253)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_GROF`: V_EstV.LO and .UP of a region's production from its activities' levels' and coefficients' bounds: the level bound the coefficient's sign picks times the coefficient's bound, x 0.99 or x 1.01, in t (+1 above).

```gams
         v_estV.LO(Rest,"GROF",S_RowsEst,exante)
               $ SUM(MPACT $ (PACT_TO_IO(MPACT,S_RowsEst) AND p_data(Rest,MPACT,S_RowsEst,"nObs") and p_data(Rest,MPACT,"LEVL","nObs")),1)
               = SUM(MPACT $ (PACT_TO_IO(MPACT,S_RowsEst) AND p_data(Rest,MPACT,S_RowsEst,"nObs") and p_data(Rest,MPACT,"LEVL","nObs")),
                                      (   MIN(v_estV.LO(Rest,MPACT,"LEVL",exAnte),v_estV.UP(Rest,MPACT,"LEVL",exAnte))
                                              $ (v_estV.LO(Rest,MPACT,S_RowsEst,exAnte) GT 0)
                                        + MAX(v_estV.LO(Rest,MPACT,"LEVL",exAnte),v_estV.UP(Rest,MPACT,"LEVL",exAnte))
                                              $ (v_estV.LO(Rest,MPACT,S_RowsEst,exAnte) LT 0))
                                          * v_estV.LO(Rest,MPACT,S_RowsEst,exAnte)
                                           * (   0.99 $ (v_estV.LO(Rest,MPACT,S_RowsEst,exAnte) GT 0)
                                               + 1.01 $ (v_estV.LO(Rest,MPACT,S_RowsEst,exAnte) LT 0)))/1000.;
*
         v_estV.UP(Rest,"GROF",S_RowsEst,exante)
               $ SUM(MPACT $ (PACT_TO_IO(MPACT,S_RowsEst) AND p_data(Rest,MPACT,S_RowsEst,"nObs") and p_data(Rest,MPACT,"LEVL","nObs")),1)
               = SUM(MPACT $ (PACT_TO_IO(MPACT,S_RowsEst) AND p_data(Rest,MPACT,S_RowsEst,"nObs") and p_data(Rest,MPACT,"LEVL","nObs")),
                                      (   MAX(v_estV.LO(Rest,MPACT,"LEVL",exAnte),v_estV.UP(Rest,MPACT,"LEVL",exAnte))
                                             $ (v_estV.LO(Rest,MPACT,S_RowsEst,exAnte) GT 0)
                                        + MIN(v_estV.LO(Rest,MPACT,"LEVL",exAnte),v_estV.UP(Rest,MPACT,"LEVL",exAnte))
                                             $ (v_estV.LO(Rest,MPACT,S_RowsEst,exAnte) LT 0))
                                          * v_estV.UP(Rest,MPACT,S_RowsEst,exAnte)  * (   0.99 $ (v_estV.LO(Rest,MPACT,S_RowsEst,exAnte) LT 0)
                                                                                    + 1.01 $ (v_estV.LO(Rest,MPACT,S_RowsEst,exAnte) GT 0)))/1000. + 1;
```

Departures from CAPRI: the products are GAMS's (zero where a factor is zero, also against an infinite bound: _gmul); the port's x 0.001 for CAPRI's / 1000 may differ in the last digit; the domain condition and the activities in the caller (estimate_nuts2.bounds).

<a id="e17"></a>
## V_EstV_up_GROF_fodder (l. 260-263)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_up_GROF_fodder`: V_EstV.UP of a fodder's production (FODDI or FODDO): at least the summed upper bounds of its linked fodder (FEED_TO_O).

```gams
v_estV.UP(Rest,"GROF",FODDI,exAnte)
   = MAX(v_estV.UP(Rest,"GROF",FODDI,exAnte),SUM(FEED_TO_O(FODDI,FODDO), v_estV.UP(Rest,"GROF",FODDO,exAnte)));
v_estV.UP(Rest,"GROF",FODDO,exAnte)
   = MAX(v_estV.UP(Rest,"GROF",FODDO,exAnte),SUM(FEED_TO_O(FODDI,FODDO), v_estV.UP(Rest,"GROF",FODDI,exAnte)));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2.bounds).

<a id="e18"></a>
## V_EstV_lo_GROF_fodder (l. 265-268)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_lo_GROF_fodder`: V_EstV.LO of a fodder's production: at most the summed lower bounds of its linked fodder.

```gams
v_estV.LO(Rest,"GROF",FODDI,exAnte)
   = MIN(v_estV.LO(Rest,"GROF",FODDI,exAnte),SUM(FEED_TO_O(FODDI,FODDO), v_estV.LO(Rest,"GROF",FODDO,exAnte)));
v_estV.LO(Rest,"GROF",FODDO,exAnte)
   = MIN(v_estV.LO(Rest,"GROF",FODDO,exAnte),SUM(FEED_TO_O(FODDI,FODDO), v_estV.LO(Rest,"GROF",FODDI,exAnte)));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2.bounds).

<a id="e19"></a>
## V_EstV_lo_LOSF (l. 276-279)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_lo_LOSF`: V_EstV.LO of a fodder's losses: 90% of its production's lower bound at the member state's loss rate.

```gams
v_estV.LO(Rest,"LOSF",losfFromCoco2,exAnte) $ ((v_estV.LO(Rest,"GROF",losfFromCoco2,exAnte) gt 0))
   = .9 * v_estV.LO(Rest,"GROF",losfFromCoco2,exAnte)
   * SUM(MSEst $ ESTP(MSEst,"GROF",losfFromCoco2,exAnte),
                  ESTP(MSEST,"LOSF",losfFromCoco2,exAnte)/ESTP(MSEst,"GROF",losfFromCoco2,exAnte));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2.bounds).

<a id="e20"></a>
## V_EstV_up_LOSF (l. 281-285)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_up_LOSF`: V_EstV.UP of a fodder's losses: 110% of its production's upper bound at the member state's loss rate.

```gams
v_estV.UP(Rest,"LOSF",losfFromCoco2,exAnte) $ (   (v_estV.UP(Rest,"GROF",losfFromCoco2,exAnte) gt 0)
                                        $ (v_estV.UP(Rest,"GROF",losfFromCoco2,exAnte) lt inf)  )
   = 1.1 * v_estV.UP(Rest,"GROF",losfFromCoco2,exAnte)
   * SUM(MSEst $ ESTP(MSEst,"GROF",losfFromCoco2,exAnte),
                  ESTP(MSEST,"LOSF",losfFromCoco2,exAnte)/ESTP(MSEst,"GROF",losfFromCoco2,exAnte));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2.bounds).

<a id="e21"></a>
## V_EstV_l_SUGB_SUGB (l. 292)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_l_SUGB_SUGB`: V_EstV.L of sugar beet's yield: the middle of its bounds.

```gams
v_estV.L(Rest,"SUGB","SUGB",exAnte) = 0.5*v_estV.Lo(Rest,"SUGB","SUGB",exAnte)+0.5*v_estV.UP(Rest,"SUGB","SUGB",exAnte) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2.bounds).

<a id="e22"></a>
## V_EstV_GROF_SUGB (l. 294-311)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_GROF_SUGB`: V_EstV.LO and .UP of a region's sugar beet production under the quota (from 2006): its quota's share of the member state's production x 0.95 and x 1.05, or the regional expert's x 0.9 / x 1.1 where trusted above 4.

```gams
         v_estV.UP(Rest,"GROF","SUGB",exAnte) $ (p_result(MS,"QUTS","SUGB",exAnte,"p_data") and p_data(Rest,"GROF","SUGB","nObs")
                                                 and (CALYEA(exAnte) Ge 2006))
            = max(
*                  --- quota share x over-quota production at MS level  +5%
                                        p_result(Rest,"QUTS","SUGB",exAnte,"p_data") * p_result(MS,"GROF","SUGB",exAnte,"Step3")
                                                 / p_result(MS,"QUTS","SUGB",exAnte,"p_data")            *1.05,
*                   --- OR the regional expert supports on GROF (if any) + 10%
                    (p_result(Rest,'GROF','SUGB',Exante,'Expert') * 1.1) $ (p_ExpertSupprt(Rest,'GROF','SUGB',Exante,'TrustLevl') gt 4));


         v_estV.LO(Rest,"GROF","SUGB",exAnte) $ (p_result(MS,"QUTS","SUGB",exAnte,"p_data") and p_data(Rest,"GROF","SUGB","nObs")
                                                 and (CALYEA(exAnte) Ge 2006) )
            = min(
*                  --- quota share x over-quota production at MS level        - 5%
                                        p_result(Rest,"QUTS","SUGB",exAnte,"p_data") * p_result(MS,"GROF","SUGB",exAnte,"Step3")
                                                 / p_result(MS,"QUTS","SUGB",exAnte,"p_data")            *0.95,
*                   --- OR the regional expert supports on GROF (if any) - 10%
                    (p_result(Rest,'GROF','SUGB',Exante,'Expert') * .9) $ (p_ExpertSupprt(Rest,'GROF','SUGB',Exante,'TrustLevl') gt 4));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2.bounds).

<a id="e23"></a>
## V_EstV_SUGB_LEVL (l. 319-328)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_SUGB_LEVL`: V_EstV.LO and .UP of a region's sugar beet area: its production's bounds over the yield (t per ha).

```gams
v_estV.UP(Rest,"SUGB","LEVL",exAnte) $ (p_result(MS,"QUTS","SUGB",exAnte,"p_data") and p_data(Rest,"SUGB","LEVL","nObs")
                                        and v_estV.L(Rest,"SUGB","SUGB",exAnte)
                                        and (CALYEA(exAnte) Ge 2006))
   =  v_estV.UP(Rest,"GROF","SUGB",exAnte) / (v_estV.l(Rest,"SUGB","SUGB",exAnte)/1000) ;


v_estV.LO(Rest,"SUGB","LEVL",exAnte) $ (p_result(MS,"QUTS","SUGB",exAnte,"p_data") and p_data(Rest,"SUGB","LEVL","nObs")
                                        and v_estV.L(Rest,"SUGB","SUGB",exAnte)
                                        and (CALYEA(exAnte) Ge 2006))
   =  v_estV.LO(Rest,"GROF","SUGB",exAnte) / (v_estV.L(Rest,"SUGB","SUGB",exAnte)/1000) ;
```

Departures from CAPRI: the levels CAPRI sets alongside (V_EstV.L of GROF and the area, l. 314-316, 331-334) are the start point's, not set here; the expert yield of l. 338-348 (p_ExpertSupprt "Absolute", not in the stored results) not ported (the caller stops where it would apply); the port's x 0.001 for CAPRI's / 1000.

<a id="e24"></a>
## V_EstV_lo_ARTIF (l. 354-355)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_lo_ARTIF`: V_EstV.LO of a region's artificial land: the national change applied to its base, then 99% of the smaller of it and the land left beside the total area's inland waters and UAAR's lower bound.

```gams
v_estV.LO(Rest,"ARTIF","LEVL",exAnte)$(P_DATA(MS,"ARTIF","LEVL","BASM") and MAP_RR(MS,REST)) =
P_DATA(Rest,"ARTIF","LEVL","BASM") * [p_result(MS,"ARTIF","LEVL",Exante,"step3")/P_DATA(MS,"ARTIF","LEVL","BASM")] ;
```

Departures from CAPRI: both statements only where the member state's base is nonzero (CAPRI's second has no condition and would divide by zero); the domain condition in the caller (estimate_nuts2.bounds).

<a id="e25"></a>
## V_EstV_lo_ARTIF (l. 361-366)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_lo_ARTIF`: V_EstV.LO of a region's artificial land: the national change applied to its base, then 99% of the smaller of it and the land left beside the total area's inland waters and UAAR's lower bound.

```gams
v_estV.LO(REST,"ARTIF","LEVL",exAnte) = .99 *min( P_DATA(REST,"ARTIF","LEVL","BASM")
                                                *P_Result(MS,"ARTIF","LEVL",ExAnte,"Step3")
                                                /P_DATA(MS,"ARTIF","LEVL","BASM"),
                                                 P_DATA(REST,"ARTO","LEVL","BASM")
                                                -P_DATA(Rest,"INLW","LEVL","BASM")
                                                -v_estV.lo(Rest,"UAAR","LEVL",exAnte))    ;
```

Departures from CAPRI: both statements only where the member state's base is nonzero (CAPRI's second has no condition and would divide by zero); the domain condition in the caller (estimate_nuts2.bounds).

<a id="e26"></a>
## V_EstV_fx_no_ms_level (l. 368-369)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_fx_no_ms_level`: V_EstV.FX of an activity's positions where the member state's result has no level: zero (set twice).

```gams
v_estV.FX(Rest,MPACT,S_RowsEst,exAnte) $ (p_data(Rest,MPACT,S_RowsEst,"nobs")
                                          and (NOT SUM(RaggEst, p_result(RaggEst,MPACT,"LEVL",exAnte,"Step3")))) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2.bounds).

<a id="e27"></a>
## V_EstV_expert (l. 377-380)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_expert`: V_EstV.LO or .UP of a region's position with an expert bound: the expert's, as a last resort.

```gams
v_estV.lo(rEst,S_ColsEst,S_RowsEst,Exante) $ p_result(rEst,S_ColsEst,S_RowsEst,exAnte,"expertlo")
   = p_result(rEst,S_ColsEst,S_RowsEst,exAnte,"expertlo") ;
v_estV.up(rEst,S_ColsEst,S_RowsEst,Exante) $ p_result(rEst,S_ColsEst,S_RowsEst,exAnte,"expertup")
   = p_result(rEst,S_ColsEst,S_RowsEst,exAnte,"expertup") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2.bounds).

<a id="e28"></a>
## p_data (l. 398-400)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_nuts2.py`, `V_EstV_LOSF_STRA`: V_EstV.LO and .UP of straw's losses: free above zero (with an observation flag). Returns (lo, up).

```gams
p_data(Rest,"LOSF","STRA","nObs") = 1;
v_estV.LO(Rest,"LOSF","STRA",exante) = 0;
v_estV.UP(Rest,"LOSF","STRA",exante) = inf;
```

Departures from CAPRI: the observation flag (l. 398) the caller adds to the region's data (new_nobs).
