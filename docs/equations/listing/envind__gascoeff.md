# envind/gascoeff.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/envind/gascoeff.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 11 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [526-533](#e1) | `p_shareClimZone0` | `capri_mod.environmental.equations.gascoeff.p_shareClimZone0_others` | ported |
| [535](#e2) | `EMISCALC` | `capri_mod.environmental.equations.gascoeff.EMISCALC_raw` | ported |
| [536](#e3) | `p_tier1EmFactManMgt` | `capri_mod.environmental.equations.gascoeff.p_tier1EmFactManMgt_EUGR_warm` | ported |
| [537](#e4) | `p_shareClimZone` | `capri_mod.environmental.equations.gascoeff.p_shareClimZone` | ported |
| [538](#e5) | `p_manureMgtShare` | `capri_mod.environmental.equations.gascoeff.p_manureMgtShare_EU_CH4CONV` | ported |
| [553-555](#e6) | `p_tier1EmFactManMgt` | `capri_mod.environmental.equations.gascoeff.p_tier1EmFactManMgt_MS` | ported |
| [595-600](#e7) | `p_manureMgtShare` | `capri_mod.environmental.equations.gascoeff.p_manureMgtShare_MS_MANAG` | ported |
| [601-614](#e8) | `p_manureMgtShare` | `capri_mod.environmental.equations.gascoeff.p_manureMgtShare_MS_CH4CONV` | ported |
| [616-618](#e9) | `p_manureMgtShare` | `capri_mod.environmental.equations.gascoeff.p_manureMgtShare_EUGR_MANAG` | ported |
| [622-627](#e10) | `p_manureMgtShare` | `capri_mod.environmental.equations.gascoeff.p_manureMgtShare_A` | ported |
| [630-640](#e11) | `EMISCALC` | `capri_mod.environmental.equations.gascoeff.EMISCALC_MCFMS` | ported |

<a id="e1"></a>
## p_shareClimZone0 (l. 526-533)

CAPRI-MOD: `capri_mod/environmental/equations/gascoeff.py`, `p_shareClimZone0_others`: p_shareClimZone0 of Turkey and the Western Balkans: Cyprus's, Italy's or Bulgaria's shares (l. 526-533). Returns the table with them.

```gams
p_shareClimZone0("TUR",climall)     =p_shareClimZone0("CY000000",climall);
p_shareClimZone0("AL000000",climall)=p_shareClimZone0("IT000000",climall);
p_shareClimZone0("MO000000",climall)=p_shareClimZone0("IT000000",climall);
p_shareClimZone0("BA000000",climall)=p_shareClimZone0("BG000000",climall);
p_shareClimZone0("MK000000",climall)=p_shareClimZone0("BG000000",climall);
p_shareClimZone0("HR000000",climall)=p_shareClimZone0("BG000000",climall);
p_shareClimZone0("CS000000",climall)=p_shareClimZone0("BG000000",climall);
p_shareClimZone0("KO000000",climall)=p_shareClimZone0("BG000000",climall);
```

Departures from CAPRI: none.

<a id="e2"></a>
## EMISCALC (l. 535)

CAPRI-MOD: `capri_mod/environmental/equations/gascoeff.py`, `EMISCALC_raw`: EMISCALC(Rall, COLS, A, emisParGdx, "Y"): the raw coefficients CH4AN, CH4EN, YM, DE, ASH, B0 and NRET, the EU's rows of IPCC 2006 (l. 535). Returns {(region, activity, A, item): value}.

```gams
EMISCALC(Rall,COLS,A,emisParGdx,%1)                          = EMISCALC0(Rall,COLS,A,emisParGdx)                             ;
```

Departures from CAPRI: none.

<a id="e3"></a>
## p_tier1EmFactManMgt (l. 536)

CAPRI-MOD: `capri_mod/environmental/equations/gascoeff.py`, `p_tier1EmFactManMgt_EUGR_warm`: p_tier1EmFactManMgt(Rall | EUGR, COLS, A, CLIMALL): the raw factors (l. 536), the warmest cells of an EU group at its "Warm" value (l. 549).

```gams
   p_tier1EmFactManMgt(emisRegGdx,COLS,A,CLIMALL)               = p_tier1EmFactManMgt0(emisRegGdx,COLS,A,CLIMALL)               ;
...
   p_tier1EmFactManMgt(EUGR,MAACT,"T",CLIMWARM) = p_tier1EmFactManMgt(EUGR,MAACT,"T","Warm");
```

Departures from CAPRI: none.

<a id="e4"></a>
## p_shareClimZone (l. 537)

CAPRI-MOD: `capri_mod/environmental/equations/gascoeff.py`, `p_shareClimZone`: p_shareClimZone(Rall, CLIMALL): the raw shares (l. 537), a region without a climate zone all "cool", without a temperature cell all in cell 10 (l. 543-544).

```gams
   p_shareClimZone(Rall,CLIMALL)                                = p_shareClimZone0(Rall,CLIMALL)                                ;
...
   p_shareClimZone(RS,"cool") $ (NOT sum(CLIM,p_shareClimZone(RS,CLIM))) =  100;
   p_shareClimZone(RS,"10") $ (NOT sum(CLIMCELS,p_shareClimZone(RS,CLIMCELS))) =  100;
```

Departures from CAPRI: none.

<a id="e5"></a>
## p_manureMgtShare (l. 538)

CAPRI-MOD: `capri_mod/environmental/equations/gascoeff.py`, `p_manureMgtShare_EU_CH4CONV`: p_manureMgtShare(Rall | EUGR, COLS, A, EMISPAR, CLIMALL, ManSys): the raw shares and factors (l. 538); the EU's CH4 conversion factors of the warmest cells at its "Warm" value, of the cool and temperate cells at its "Cool" and "Temperate" values where the cell has none (l. 568-572).

```gams
   p_manureMgtShare(emisRegGdx,COLS,A,EMISPAR,CLIMALL,ManSys)   = p_manureMgtShare0(emisRegGdx,COLS,A,EMISPAR,CLIMALL,ManSys)   ;
...
   p_manureMgtShare("EU000000",MAACT,"T","CH4CONV",CLIMWARM,ManSys) = p_manureMgtShare("EU000000",MAACT,"T","CH4CONV","Warm",ManSys);
   p_manureMgtShare("EU000000",MAACT,"T","CH4CONV",CLIMCOOL,ManSys) $ (NOT p_manureMgtShare("EU000000",MAACT,"T","CH4CONV",CLIMCOOL,ManSys)) =
                                                            p_manureMgtShare("EU000000",MAACT,"T","CH4CONV","Cool",ManSys);
   p_manureMgtShare("EU000000",MAACT,"T","CH4CONV",CLIMTEMP,ManSys) $ (NOT p_manureMgtShare("EU000000",MAACT,"T","CH4CONV",CLIMTEMP,ManSys)) =
                                                            p_manureMgtShare("EU000000",MAACT,"T","CH4CONV","Temperate",ManSys);
```

Departures from CAPRI: none.

<a id="e6"></a>
## p_tier1EmFactManMgt (l. 553-555)

CAPRI-MOD: `capri_mod/environmental/equations/gascoeff.py`, `p_tier1EmFactManMgt_MS`: p_tier1EmFactManMgt(MS, MAACT, "T", CLIMALL) of the hens, poultry fattening and sheep and goats: the member state's factor (its EU group's where it has none) less MITERRA's CH4 losses of the solid system in housing and storage (l. 553-555), the ammonia abatement techniques' effect. Returns the table with them.

```gams
p_tier1EmFactManMgt(MS,MAACT,"T",CLIMALL) $ (SAMEAS(MAACT,"HENS") or SAMEAS(MAACT,"POUF") or SAMEAS(MAACT,"SHGM") or SAMEAS(MAACT,"SHGF"))
                              = (p_tier1EmFactManMgt(MS,MAACT,"T",CLIMALL) + sum(EUGR_TO_MS(EUGR,MS),p_tier1EmFactManMgt(EUGR,MAACT,"T",CLIMALL)) $ (NOT p_tier1EmFactManMgt(MS,MAACT,"T",CLIMALL)))
                               * (1-p_Nemidat(MS,MAACT,"CH4","LossHous","Solid") - p_Nemidat(MS,MAACT,"CH4","LossStor","Solid"));
```

Departures from CAPRI: none.

<a id="e7"></a>
## p_manureMgtShare (l. 595-600)

CAPRI-MOD: `capri_mod/environmental/equations/gascoeff.py`, `p_manureMgtShare_MS_MANAG`: p_manureMgtShare(MS, MAACT, "T", "MANAG", CLIMALL, Pasture | Solid | Liquid): MITERRA's grazing share, and its solid and liquid shares of the rest (l. 596-599: %storgrazInv% off, the branch of capmod and of CAPREG's base year).

```gams
$else
   $$setlocal MgtShareTime OFF
   p_manureMgtShare(MS,MAACT,"T","MANAG",CLIMALL,"Pasture") = p_Nemidat(MS,MAACT,"N","TypeShare","GRAZ");
   p_manureMgtShare(MS,MAACT,"T","MANAG",CLIMALL,"Solid")   = (1. - p_Nemidat(MS,MAACT,"N","TypeShare","GRAZ")) * p_Nemidat(MS,MAACT,"N","TypeShare","Solid");
   p_manureMgtShare(MS,MAACT,"T","MANAG",CLIMALL,"Liquid")  = (1. - p_Nemidat(MS,MAACT,"N","TypeShare","GRAZ")) * p_Nemidat(MS,MAACT,"N","TypeShare","Liquid");
$endif
```

Departures from CAPRI: none.

<a id="e8"></a>
## p_manureMgtShare (l. 601-614)

CAPRI-MOD: `capri_mod/environmental/equations/gascoeff.py`, `p_manureMgtShare_MS_CH4CONV`: p_manureMgtShare(MS, MAACT, "T", "CH4CONV", CLIMALL, Pasture | Solid | Liquid): the EU's factor for pasture, the member state's for the solid and liquid systems where it has one, else the EU's (l. 604-614); the ammonia abatement techniques' effect is applied in gases.gms (or the supply model) instead.

```gams
*  Effects of NH3 abatement technics from Miterra on CH4 emissions
*  fw: due to the endogenous technologies we have to remove the impact of ammonia abatement techs here and apply it in supply_model.gms and gases.gms
*  otherwise we get a double counting
   p_manureMgtShare(MS,MAACT,"T","CH4CONV",CLIMALL,"Pasture") = p_manureMgtShare("EU000000",MAACT,"T","CH4CONV",CLIMALL,"Pasture");
   p_manureMgtShare(MS,MAACT,"T","CH4CONV",CLIMALL,"Solid") = (p_manureMgtShare(MS,MAACT,"T","CH4CONV",CLIMALL,"Solid")
                                                    + p_manureMgtShare("EU000000",MAACT,"T","CH4CONV",CLIMALL,"Solid") $ (NOT p_manureMgtShare(MS,MAACT,"T","CH4CONV",CLIMALL,"Solid")))
*                                                      * (1. - p_Nemidat(MS,MAACT,"CH4","LossHous","Solid") - p_Nemidat(MS,MAACT,"CH4","LossStor","Solid"))
;

   p_manureMgtShare(MS,MAACT,"T","CH4CONV",CLIMALL,"Liquid")
                                                    = (p_manureMgtShare(MS,MAACT,"T","CH4CONV",CLIMALL,"Liquid")
                                                    + p_manureMgtShare("EU000000",MAACT,"T","CH4CONV",CLIMALL,"Liquid") $ (NOT p_manureMgtShare(MS,MAACT,"T","CH4CONV",CLIMALL,"Liquid")))
*                                                      * (1. - p_Nemidat(MS,MAACT,"CH4","LossHous","Liquid") - p_Nemidat(MS,MAACT,"CH4","LossStor","Liquid"))
;
```

Departures from CAPRI: none.

<a id="e9"></a>
## p_manureMgtShare (l. 616-618)

CAPRI-MOD: `capri_mod/environmental/equations/gascoeff.py`, `p_manureMgtShare_EUGR_MANAG`: p_manureMgtShare(EUGR, MAACT, "T", "MANAG", CLIMALL, ManSys): an EU group's shares in every climate at its "Temperate" values (l. 618).

```gams
*  The management option and the N2O coefficient factor do not vary with the weather acording to IPCC data (Western Europe data)

   p_manureMgtShare(EUGR,MAACT,"T","MANAG",CLIMALL,MANSYS)    = p_manureMgtShare(EUGR,MAACT,"T","MANAG","Temperate",MANSYS) ;
```

Departures from CAPRI: none.

<a id="e10"></a>
## p_manureMgtShare (l. 622-627)

CAPRI-MOD: `capri_mod/environmental/equations/gascoeff.py`, `p_manureMgtShare_A`: p_manureMgtShare(Rall, MAACT, A, EMISPAR, CLIMALL, ManSys) of every technology: the EU's and the EU groups' the "T" values, a member state's where its technology has a share (l. 624-627).

```gams
*   --- copy IPCC calculation factor from standard to all technologies

   p_manureMgtShare("EU000000",MAACT,A,EMISPAR,CLIMALL,MANSYS)     = p_manureMgtShare("EU000000",MAACT,"T",EMISPAR,CLIMALL,MANSYS);
*
   p_manureMgtShare(EUGR,MAACT,A,EMISPAR,CLIMALL,MANSYS)      = p_manureMgtShare(EUGR,MAACT,"T",EMISPAR,CLIMALL,MANSYS);
   p_manureMgtShare(MS,MAACT,A,EMISPAR,CLIMALL,MANSYS)         $ p_technFact(MS,MAACT,"LEVL",A)    = p_manureMgtShare(MS,MAACT,"T",EMISPAR,CLIMALL,MANSYS);
```

Departures from CAPRI: none.

<a id="e11"></a>
## EMISCALC (l. 630-640)

CAPRI-MOD: `capri_mod/environmental/equations/gascoeff.py`, `EMISCALC_MCFMS`: EMISCALC(RU, MAACT, A, "MCFMS", "Y"): the methane conversion factor of the activity's manure, kg CH4 emitted per kg the manure can produce at most: over the temperature cells of the region (the member state's where the region has none) and the management systems, the system's share (the member state's, its EU group's where the member state has none in the cell) times its CH4 conversion factor (the member state's, else the EU's "T") (l. 632-640; %MgtShareTime% off). Returns {(RU, MAACT, A): MCFMS} where the technology has a share.

```gams
*    --- MCFMS: kg CH4 emitted in relation to kh CH4 maximally produced from manure

   EMISCALC(RU,MAACT,A,"MCFMS",%1) $ p_technFact(RU,MAACT,"LEVL",A)
               = SUM((CLIMCELS,MANSYS,MAP_RR(MS,RU)), (p_shareClimZone(RU,CLIMCELS) + p_shareClimZone(MS,CLIMCELS) $ (NOT sum(CLIMCELS1,p_shareClimZone(RU,CLIMCELS1)))) * 0.01 *
$ifi NOT %MgtShareTime%==ON   (p_manureMgtShare(MS,MAACT,A,"MANAG",CLIMCELS,MANSYS) +
$ifi     %MgtShareTime%==ON   (p_manureMgtShareTime(MS,MAACT,A,MANSYS, %1) +
                                     sum(EUGR_TO_MS(EUGR,MS),p_manureMgtShare(EUGR,MAACT,"T","MANAG",CLIMCELS,MANSYS)) $ (NOT
$ifi NOT %MgtShareTime%==ON                                                         sum(MANSYS1,p_manureMgtShare(MS,MAACT,A,"MANAG",CLIMCELS,MANSYS1)))) *
$ifi     %MgtShareTime%==ON                                                         sum(MANSYS1,p_manureMgtShareTime(MS,MAACT,A,MANSYS1,%1)))) *
                                    (p_manureMgtShare(MS,MAACT,A,"CH4CONV",CLIMCELS,MANSYS) + p_manureMgtShare("EU000000",MAACT,"T","CH4CONV",CLIMCELS,MANSYS)
                                                                                  $ (NOT p_manureMgtShare(MS,MAACT,A,"CH4CONV",CLIMCELS,MANSYS))));
```

Departures from CAPRI: none.
