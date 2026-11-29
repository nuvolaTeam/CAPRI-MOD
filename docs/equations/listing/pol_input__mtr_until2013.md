# pol_input/mtr_until2013.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/pol_input/mtr_until2013.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 21 quoted blocks, 0 of them equations; 2 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [214-217](#e1) | `p_premDataE` | `capri_mod.policy.equations.mtr_until2013.p_premDataE_DPMTR_CEILVAL` | ported |
| [222-223](#e2) | `p_premDataE` | `capri_mod.policy.equations.mtr_until2013.p_premDataE_DPMTR_CEILVAL_net` | ported |
| [237](#e3) | `p_premDataE` | `capri_mod.policy.equations.mtr_until2013.p_premDataE_dpSaps_ceilVal` | ported |
| [238-239](#e4) | `p_premDataE` | `capri_mod.policy.equations.mtr_until2013.p_premDataE_dpSaps_ceilVal_net` | ported |
| [264-269](#e5) | `LOOP` | `capri_mod.policy.equations.mtr_until2013.p_premDataE_CEILVAL_fill` | ported |
| [275](#e6) | `p_premDataE` | `capri_mod.policy.equations.mtr_until2013.p_premDataE_dpSaps_ceilLev` | ported |
| [277](#e7) | `p_premDataE` | `capri_mod.policy.equations.mtr_until2013.p_premDataE_dpSaps_ceilLev_UAAR` | ported |
| [279-280](#e8) | `p_premDataE` | `capri_mod.policy.equations.mtr_until2013.p_premDataE_dpSaps_pgSaps` | ported |
| [282](#e9) | `p_premDataE` | `capri_mod.policy.equations.mtr_until2013.p_premDataE_where` | ported |
| [544](#e10) | `p_premDataE` | `capri_mod.policy.equations.mtr_until2013.p_premDataE_DPPULS_PGPROT` | ported |
| [599-601](#e11) | `p_premDataE` | `capri_mod.policy.equations.mtr_until2013.p_premDataE_DPDWHETR_PGDWHE` | ported |
| [697](#e12) | `p_premDataE` | `capri_mod.policy.equations.mtr_until2013.p_premDataE_DPDCOW_PGDCOW` | departure |
| [704-705](#e13) | `p_premDataE` | `capri_mod.policy.equations.mtr_until2013.p_premDataE_DPDCOW_CEILVAL` | departure |
| [710-712](#e14) | `p_premDataE` | `capri_mod.policy.equations.mtr_until2013.p_premDataE_DPNE_DCOW_CEILVAL` | ported |
| [717-718](#e15) | `p_premDataE` | `capri_mod.policy.equations.mtr_until2013.p_premDataE_AT_DPSCOW_CEILLEV` | ported |
| [832-833](#e16) | `p_percAffByModulation` | `capri_mod.policy.equations.mtr_until2013.p_percAffByModulation_Tot` | ported |
| [980-981](#e17) | `LOOP` | `capri_mod.policy.equations.mtr_until2013.p_couplPercent_fill` | ported |
| [990-991](#e18) | `p_couplPercent` | `capri_mod.policy.equations.mtr_until2013.p_couplPercent` | ported |
| [1555-1558](#e19) | `LOOP` | `capri_mod.policy.equations.mtr_until2013.p_premToDDTarget_E_fill` | ported |
| [1561-1562](#e20) | `p_premToDDTarget` | `capri_mod.policy.equations.mtr_until2013.p_premToDDTarget` | ported |
| [1566-1581](#e21) | `p_premToDDTarget` | `capri_mod.policy.equations.mtr_until2013.p_premToDDTarget_rule` | ported |

<a id="e1"></a>
## p_premDataE (l. 214-217)

CAPRI-MOD: `capri_mod/policy/equations/mtr_until2013.py`, `p_premDataE_DPMTR_CEILVAL`: p_premDataE(MS, SIMY, "DPMTR", "CEILVAL"): the national ceiling of the single payment, the year's value of Annex VIII (EU_WEST's members, UK000000) or VIIIa (SI000000, MT000000) of Regulation 1782/2003 (0 deletes).

```gams
p_premDataE(MS,SIMYY,"DPMTR","CEILVAL") $  MAP_RR("EU_WEST",MS) = P_1782_2003_ANNEX_VIII(MS,SIMYY);
p_premDataE("UK000000",SIMYY,"DPMTR","CEILVAL") = P_1782_2003_ANNEX_VIII("UK000000",SIMYY);
p_premDataE("SI000000",SIMYY,"DPMTR","CEILVAL") = P_1782_2003_ANNEX_VIIIa(SIMYY,"SI000000");
p_premDataE("MT000000",SIMYY,"DPMTR","CEILVAL") = P_1782_2003_ANNEX_VIIIa(SIMYY,"MT000000");
```

Departures from CAPRI: none (the annexes' values, mtr_ceiling_tables.csv, are data read).

<a id="e2"></a>
## p_premDataE (l. 222-223)

CAPRI-MOD: `capri_mod/policy/equations/mtr_until2013.py`, `p_premDataE_DPMTR_CEILVAL_net`: p_premDataE(MS, SIMY, "DPMTR", "CEILVAL") of a member state with a ceiling in some year: the net ceiling of Annex IV of Regulation 73/2009 where it has one for the year; None otherwise.

```gams
p_premDataE(MS,SIMYY,"DPMTR","CEILVAL") $ (sum(simyy1, p_premDataE(MS,SIMYY1,"DPMTR","CEILVAL")) $ p_73_2009_ANNEX_IV(MS,SIMYY))
   = p_73_2009_ANNEX_IV(MS,SIMYY);
```

Departures from CAPRI: none (Belgium's net ceiling its two parts', l. 167, by the caller).

<a id="e3"></a>
## p_premDataE (l. 237)

CAPRI-MOD: `capri_mod/policy/equations/mtr_until2013.py`, `p_premDataE_dpSaps_ceilVal`: p_premDataE(RUNR, SIMY, "dpSaps", "ceilVal") of a SAPS member state (RUNR: those with an Annex VIIIa ceiling, Slovenia and Malta out): the Annex VIIIa ceiling where there is one; None otherwise.

```gams
p_premDataE(RUNR,SIMYY,"dpSaps","ceilVal") $ P_1782_2003_ANNEX_VIIIa(SIMYY,RUNR) = P_1782_2003_ANNEX_VIIIa(SIMYY,RUNR);
```

Departures from CAPRI: none.

<a id="e4"></a>
## p_premDataE (l. 238-239)

CAPRI-MOD: `capri_mod/policy/equations/mtr_until2013.py`, `p_premDataE_dpSaps_ceilVal_net`: p_premDataE(RUNR, SIMY, "dpSaps", "ceilVal") with a ceiling: the net ceiling of Annex IV where there is one; None otherwise.

```gams
p_premDataE(RUNR,SIMYY,"dpSaps","ceilVal") $ (p_premDataE(RUNR,SIMYY,"dpSaps","ceilVal") $ p_73_2009_ANNEX_IV(RUNR,SIMYY))
    = p_73_2009_ANNEX_IV(RUNR,SIMYY);
```

Departures from CAPRI: none.

<a id="e5"></a>
## LOOP (l. 264-269)

CAPRI-MOD: `capri_mod/policy/equations/mtr_until2013.py`, `p_premDataE_CEILVAL_fill`: p_premDataE(MS, SIMY, "dpSaps" or "dpmtr", "CEILVAL") of a year without a ceiling, from the base year to %endofMTR%: the year before's (None, no record, where the year has one: as GAMS's assignment of no record, which leaves none).

```gams
LOOP( SIMYY $ ((CALYEA(SIMYY) GE CALYEA("BAS")) $ (CALYEA(SIMYY) LE %endofMTR%)),
    p_premDataE(MS,SIMYY,"dpSaps","CEILVAL")  $ (NOT p_premDataE(MS,SIMYY,"dpSaps","CEILVAL"))
      = p_premDataE(MS,SIMYY-1,"dpSaps","CEILVAL");
    p_premDataE(MS,SIMYY,"dpmtr","CEILVAL")  $ (NOT p_premDataE(MS,SIMYY,"dpmtr","CEILVAL"))
      = p_premDataE(MS,SIMYY-1,"dpmtr","CEILVAL");
    );
```

Departures from CAPRI: none.

<a id="e6"></a>
## p_premDataE (l. 275)

CAPRI-MOD: `capri_mod/policy/equations/mtr_until2013.py`, `p_premDataE_dpSaps_ceilLev`: p_premDataE(RUNR, SIMY, "dpSaps", "ceilLev") with a ceiling: the SAPS area (P_SAPS_AREAS; 0 deletes); None without a ceiling.

```gams
p_premDataE(RUNR,SIMYY,"dpSaps","ceilLev") $ p_premDataE(RUNR,SIMYY,"dpSaps","ceilVal") = P_SAPS_AREAS(RUNR);
```

Departures from CAPRI: none.

<a id="e7"></a>
## p_premDataE (l. 277)

CAPRI-MOD: `capri_mod/policy/equations/mtr_until2013.py`, `p_premDataE_dpSaps_ceilLev_UAAR`: p_premDataE(RUNR, SIMY, "dpSaps", "ceilLev") with a ceiling and no area: the base year's UAAR; None otherwise.

```gams
p_premDataE(RUNR,SIMYY,"dpSaps","ceilLev") $ (p_premDataE(RUNR,SIMYY,"dpSaps","ceilVal") $  (not p_premDataE(RUNR,SIMYY,"dpSaps","ceilLev"))) = DATA(RUNR,"UAAR","LEVL","BAS");
```

Departures from CAPRI: none.

<a id="e8"></a>
## p_premDataE (l. 279-280)

CAPRI-MOD: `capri_mod/policy/equations/mtr_until2013.py`, `p_premDataE_dpSaps_pgSaps`: p_premDataE(RUNR, SIMY, "dpSaps", "pgSaps") with an area: the SAPS rate per ha, the ceiling over the area times the factor (1000, mtr_rules.csv); None without an area (ceilLev_condition, the record the condition reads: the area, as mtr_rules.csv names it).

```gams
p_premDataE(RUNR,SIMYY,"dpSaps","pgSaps")  $ p_premDataE(RUNR,SIMYY,"dpSaps","ceilLev")
    = p_premDataE(RUNR,SIMYY,"dpSaps","ceilVal")/p_premDataE(RUNR,SIMYY,"dpSaps","ceilLev")*1000;
```

In CAPRI-MOD's notation: rate = C / A x 1000. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e9"></a>
## p_premDataE (l. 282)

CAPRI-MOD: `capri_mod/policy/equations/mtr_until2013.py`, `p_premDataE_where`: p_premDataE(R, SIMY, scheme, item) = value where a record of the region is set (a ceiling value, CAPRI's $ condition), None otherwise: the SAPS member states' application type (l. 282), Slovenia's bull and sheep premiums (l. 309-310, 325-326: perLevl and the rates of mtr_rules.csv), the dairy cow and sheep ceilings EPS where SAPS is paid (l. 721-722).

```gams
p_premDataE(RUNR,SIMYY,"dpSaps","appType") $ p_premDataE(RUNR,SIMYY,"dpSaps","ceilVal") = perLevl;
```

Departures from CAPRI: none.

<a id="e10"></a>
## p_premDataE (l. 544)

CAPRI-MOD: `capri_mod/policy/equations/mtr_until2013.py`, `p_premDataE_DPPULS_PGPROT`: p_premDataE(MS, "2004", "DPPULS", "PGPROT") of an EU-27 member state without a protein crop area: EPS; None otherwise.

```gams
p_premDataE(MS,"2004","DPPULS","PGPROT") $ (MAP_RR("EU027000",MS) $ (NOT p_premDataE(MS,"2004","DPPULS","CEILLEV")))  = eps;
```

Departures from CAPRI: none.

<a id="e11"></a>
## p_premDataE (l. 599-601)

CAPRI-MOD: `capri_mod/policy/equations/mtr_until2013.py`, `p_premDataE_DPDWHETR_PGDWHE`: p_premDataE(TRDWHE_REG, year, "DPDWHETR", "PGDWHE"): the durum wheat premium of the traditional regions, the sum of the statement's numbers (285 + 40, mtr_rules.csv).

```gams
p_premDataE(TRDWHE_REG,"2004","DPDWHETR","PGDWHE")  = 285. + 40;
p_premDataE("EU025000","2004","DPDWHETR","APPTYPE") = perLevl;
p_premDataE(TRDWHE_REG,"2007","DPDWHETR","PGDWHE") = 285. + 40;
```

Departures from CAPRI: none (the application type of l. 600 is a literal value, data read).

<a id="e12"></a>
## p_premDataE (l. 697)

CAPRI-MOD: `capri_mod/policy/equations/mtr_until2013.py`, `p_premDataE_DPDCOW_PGDCOW`: p_premDataE("EU025000" or "BUR", SIMY, "DPDCOW", "PGDCOW") after the year given (2006, 2007) up to the simulation year: the dairy premium per t of quota (24.49, mtr_rules.csv); None before.

```gams
p_premDataE("EU025000",SIMY,"DPDCOW","PGDCOW") $ ((CALYEA(SIMY) GT CALYEA("2006")) $ (CALYEA(SIMY) LE CALYEA("Y"))) =  24.49;
```

Departures from CAPRI: written at the simulation year only (the only year the chain reads).

<a id="e13"></a>
## p_premDataE (l. 704-705)

CAPRI-MOD: `capri_mod/policy/equations/mtr_until2013.py`, `p_premDataE_DPDCOW_CEILVAL`: p_premDataE(RS, SIMY, "DPDCOW", "CEILVAL") of the regions of EU025000's (BUR's) member states: the aggregate's dairy premium per t times the region's milk quota.

```gams
p_premDataE(RS,SIMY,"DPDCOW","CEILVAL") $ SUM(MAP_RR(MS,RS) $ MAP_RR("EU025000",MS),1) = p_premDataE("EU025000",SIMY,"DPDCOW","PGDCOW") * DATA(RS,"QUTS","COMI",SIMY);
p_premDataE(RS,SIMY,"DPDCOW","CEILVAL") $ SUM(MAP_RR(MS,RS) $ MAP_RR("BUR",MS),1)      = p_premDataE("BUR",SIMY,"DPDCOW","PGDCOW")      * DATA(RS,"QUTS","COMI",SIMY);
```

Departures from CAPRI: at the simulation year with the base data's milk quota (mtr_base_data.csv).

<a id="e14"></a>
## p_premDataE (l. 710-712)

CAPRI-MOD: `capri_mod/policy/equations/mtr_until2013.py`, `p_premDataE_DPNE_DCOW_CEILVAL`: p_premDataE(RS, year, "DPNE_DCOW", "CEILVAL") of 2005-2007: the dairy envelope scaled by the factor (1.42, mtr_rules.csv); None where it is EPS or NA (kept as GAMS's comment wants).

```gams
p_premDataE(RS,"2005","DPNE_DCOW","CEILVAL") =  p_premDataE(RS,"2005","DPNE_DCOW","CEILVAL") * 1.42;
p_premDataE(RS,"2006","DPNE_DCOW","CEILVAL") =  p_premDataE(RS,"2006","DPNE_DCOW","CEILVAL") * 1.42;
p_premDataE(RS,"2007","DPNE_DCOW","CEILVAL") =  p_premDataE(RS,"2007","DPNE_DCOW","CEILVAL") * 1.42;
```

Departures from CAPRI: none.

<a id="e15"></a>
## p_premDataE (l. 717-718)

CAPRI-MOD: `capri_mod/policy/equations/mtr_until2013.py`, `p_premDataE_AT_DPSCOW_CEILLEV`: p_premDataE("AT000000", "2004", "DPSCOW", "CEILLEV"): Austria's suckler cow ceiling, its own plus 50 (l. 717), then the bull ceiling's minus 50 (l. 718; the numbers of mtr_rules.csv); add says which.

```gams
p_premDataE("AT000000","2004","DPSCOW","CEILLEV")         =  p_premDataE("AT000000","2004","DPSCOW","CEILLEV") + 50.;
p_premDataE("AT000000","2004","DPSCOW","CEILLEV")         =  p_premDataE("AT000000","2004","DPBULF","CEILLEV") - 50.;
```

Departures from CAPRI: none.

<a id="e16"></a>
## p_percAffByModulation (l. 832-833)

CAPRI-MOD: `capri_mod/policy/equations/mtr_until2013.py`, `p_percAffByModulation_Tot`: p_percAffByModulation(PSGG, "Tot", MS): the share of a producer group's payments subject to modulation, the sum over the payment classes of their share x the class's modulation rate (sequences in the same order).

```gams
p_percAffByModulation(PSGG,"Tot","BL400000") = SUM( ModClass, p_percAffByModulation(PSGG,ModClass,"BL400000") * Prem_Mod(ModClass));
p_percAffByModulation(PSGG,"Tot",MS)         = SUM( ModClass, p_percAffByModulation(PSGG,ModClass,MS)         * Prem_Mod(ModClass));
```

Departures from CAPRI: none (the classes' shares and rates, mtr_modulation*.csv, data read).

<a id="e17"></a>
## LOOP (l. 980-981)

CAPRI-MOD: `capri_mod/policy/equations/mtr_until2013.py`, `p_couplPercent_fill`: p_couplPercent(PSDPAY, SIMYY, MS) of a year from 2006 to %endofMTR% without a coupling degree: the year before's; None where it has one or the year before has none.

```gams
LOOP( SIMYY $ ((CALYEA(SIMYY) GE CALYEA("2006")) $ (CALYEA(SIMYY) LE %endofMTR%)),
    p_couplPercent(PSDPAY,SIMYY,MS) $ (NOT p_couplPercent(PSDPAY,SIMYY,MS)) = p_couplPercent(PSDPAY,SIMYY-1,MS);
```

Departures from CAPRI: none.

<a id="e18"></a>
## p_couplPercent (l. 990-991)

CAPRI-MOD: `capri_mod/policy/equations/mtr_until2013.py`, `p_couplPercent`: p_couplPercent(PSDPAY, SIMY, MS) of the simulation year (the other years killed): EPS read as 0.

```gams
p_couplPercent(PSDPAY,SIMYY,MS) $ (NOT SUM(SAMEAS(SIMYY,SIMY),1))  = 0;
p_couplPercent(PSDPAY,SIMY,MS)  $ (p_couplPercent(PSDPAY,SIMY,MS) eq eps)   = 0;
```

Departures from CAPRI: none (100 up to 2005 and for the EU-11's and BUR's SAPS, l. 977, 985-987, and the 2006 cells outside the member states dropped, l. 978, by the caller).

<a id="e19"></a>
## LOOP (l. 1555-1558)

CAPRI-MOD: `capri_mod/policy/equations/mtr_until2013.py`, `p_premToDDTarget_E_fill`: p_premToDDTarget_E(MS, SIMYY, PSDPAY_MTR_EL, DDTarget) of a year from 2006 to max(%endofMTR%, the simulation year) without a share: the year before's; None where it has one or the year before has none.

```gams
LOOP( SIMYY $ ((CALYEA(SIMYY) GE CALYEA("2006")) $ (CALYEA(SIMYY) LE max{%endofMTR%,%SIMY%})),
       p_premToDDTarget_E(MS,SIMYY,PSDPAY_MTR_EL,DDTarget) $ (   (not p_premToDDTarget_E(MS,SIMYY,PSDPAY_MTR_EL,DDTarget))
                                                                  and p_premToDDTarget_E(MS,SIMYY-1,PSDPAY_MTR_EL,DDTarget))
           = p_premToDDTarget_E(MS,SIMYY-1,PSDPAY_MTR_EL,DDTarget);
```

Departures from CAPRI: none.

<a id="e20"></a>
## p_premToDDTarget (l. 1561-1562)

CAPRI-MOD: `capri_mod/policy/equations/mtr_until2013.py`, `p_premToDDTarget`: p_premToDDTarget(MS, SIMY, PSDPAY_MTR_EL, DDTarget): the simulation year's share above EPS; None otherwise.

```gams
p_premToDDTarget(MS,SIMY,PSDPAY_MTR_EL,DDTarget) $ (p_premToDDTarget_E(MS,SIMY,PSDPAY_MTR_EL,DDTarget) gt eps)
 = p_premToDDTarget_E(MS,SIMY,PSDPAY_MTR_EL,DDTarget);
```

Departures from CAPRI: none.

<a id="e21"></a>
## p_premToDDTarget (l. 1566-1581)

CAPRI-MOD: `capri_mod/policy/equations/mtr_until2013.py`, `p_premToDDTarget_rule`: p_premToDDTarget(R, SIMY, scheme, target) of the statements from 2006 (BUR's, EU011000's and EU010000's dairy and sheep payments to DDRARE; EU_WEST, Malta and Slovenia: all targets 0, then DDFRMS 100 or Slovenia's 67 and 33): the statement's value (mtr_dd_target_rules.csv, data read; 0 deletes) from the year given; None before.

```gams
p_premToDDTarget("BUR",SIMY,"DPDCOW","DDRARE") $ (CALYEA(SIMY) GE CALYEA("2006")) = 100;
p_premToDDTarget("BUR",SIMY,"DPSHGM","DDRARE") $ (CALYEA(SIMY) GE CALYEA("2006")) = 100;
p_premToDDTarget("EU011000",SIMY,"DPDCOW","DDRARE") $ (CALYEA(SIMY) GE CALYEA("2006")) = 100;
p_premToDDTarget("EU011000",SIMY,"DPSHGM","DDRARE") $ (CALYEA(SIMY) GE CALYEA("2006")) = 100;
p_premToDDTarget("EU010000",SIMY,"DPDCOW","DDRARE") $ (CALYEA(SIMY) GE CALYEA("2006")) = 100;
p_premToDDTarget("EU010000",SIMY,"DPSHGM","DDRARE") $ (CALYEA(SIMY) GE CALYEA("2006")) = 100;

p_premToDDTarget("EU_WEST",SIMY,PSDPAY_MTR_EL,DDTarget) $ (CALYEA(SIMY) GE CALYEA("2006")) = 0;
p_premToDDTarget("EU_WEST",SIMY,PSDPAY_MTR_EL,"DDFRMS") $ (CALYEA(SIMY) GE CALYEA("2006")) = 100;

p_premToDDTarget("MT000000",SIMY,PSDPAY_MTR_EL,DDTarget) $ (CALYEA(SIMY) GE CALYEA("2006")) = 0;
p_premToDDTarget("MT000000",SIMY,PSDPAY_MTR_EL,"DDFRMS") $ (CALYEA(SIMY) GE CALYEA("2006")) = 100;

p_premToDDTarget("SI000000",SIMY,PSDPAY_MTR_EL,DDTarget) $ (CALYEA(SIMY) GE CALYEA("2006")) = 0;
p_premToDDTarget("SI000000",SIMY,PSDPAY_MTR_EL,"DDRARA") $ (CALYEA(SIMY) GE CALYEA("2006")) = 67;
p_premToDDTarget("SI000000",SIMY,PSDPAY_MTR_EL,"DDRGRA") $ (CALYEA(SIMY) GE CALYEA("2006")) = 33;
```

Departures from CAPRI: none.
