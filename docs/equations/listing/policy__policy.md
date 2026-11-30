# policy/policy.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/policy/policy.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 10 quoted blocks, 0 of them equations; 3 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [24-25](#e1) | `p_premData` | `capri_mod.policy.equations.policy.p_premData` | ported |
| [132-137](#e2) | `p_dataCopy` | `capri_mod.policy.equations.policy.p_dataCopy_LEVL` | departure |
| [156-173](#e3) | `p_premPaym` | `capri_mod.policy.equations.policy.p_premPaym_APPTYPE` | departure |
| [194-196](#e4) | `p_premPaym` | `capri_mod.policy.equations.policy.p_premPaym_PRMR` | ported |
| [203-205](#e5) | `p_premPaym` | `capri_mod.policy.equations.policy.p_premPaym_APPTYPE_inherit` | ported |
| [211-213](#e6) | `p_entlWght1` | `capri_mod.policy.equations.policy.p_entlWght1` | ported |
| [317-355](#e7) | `p_premPaym` | `capri_mod.policy.equations.policy.p_premPaym_ApFact` | departure |
| [362-364](#e8) | `p_premPaym` | `capri_mod.policy.equations.policy.p_premPaym_PRMD` | ported |
| [381-383](#e9) | `p_premPaym` | `capri_mod.policy.equations.policy.p_premPaym_PRMD_reaggregate` | ported |
| [406-412](#e10) | `p_entlWght` | `capri_mod.policy.equations.policy.p_entlWght` | ported |

<a id="e1"></a>
## p_premData (l. 24-25)

CAPRI-MOD: `capri_mod/policy/equations/policy.py`, `p_premData`: p_premData(RSEU, PSDPAY_T, PSPOS_GRP): the year's declaration of a scheme's item in a region, NA read as no record (None).

```gams
p_premData(RSEU,PSDPAY_T,PSPOS_GRP)
 = p_premDataE(RSEU,%1,PSDPAY_T,PSPOS_GRP) $ (p_premDataE(RSEU,%1,PSDPAY_T,PSPOS_GRP) ne NA);
```

Departures from CAPRI: none (the year's value, %1, is def_policy.gms's last value up to it, the caller's).

<a id="e2"></a>
## p_dataCopy (l. 132-137)

CAPRI-MOD: `capri_mod/policy/equations/policy.py`, `p_dataCopy_LEVL`: p_dataCopy(R, PPPACT, "LEVL", "Y") of a NUTS 1 region, member state or EU aggregate: the sum of the levels of the regions below it (the caller's order).

```gams
p_dataCopy(NUTS1A,PPPACT,"LEVL","Y") $ CARD(NUTS2)
     = SUM(NUTS2 $ (MAP_RR(NUTS1A,NUTS2) or sameas(NUTS1A,NUTS2)), p_dataCopy(NUTS2,PPPACT,"LEVL","Y"));

p_dataCopy(MSAGG,PPPACT,"LEVL","Y")       = SUM(Map_RR(MSAGG,NUTS2),    p_dataCopy(NUTS2,PPPACT,"LEVL","Y"));

p_dataCopy(REGAGGP,PPPACT,"LEVL","Y")     = SUM(MAP_RR(REGAGGP,MS), p_dataCopy(MS,PPPACT,"LEVL","Y"));
```

In CAPRI-MOD's notation: L_R = sum_{r below R} L_r. Departures from CAPRI: the units of the run only (the regions below outside it are not in the data).

Departures from CAPRI: the units of the run only (the regions below outside it are not in the data).

<a id="e3"></a>
## p_premPaym (l. 156-173)

CAPRI-MOD: `capri_mod/policy/equations/policy.py`, `p_premPaym_APPTYPE`: p_premPaym(RSEU, PPPACT, PSDPAY, "APPTYPE"): the number of a region's own application type (a name, any case, or already a number), so that the levels below can sum it.

```gams
    p_premPaym(RSEU,PPPACT,PSDPAY,"APPTYPE") $ ((   (p_premPaym(RSEU,PPPACT,PSDPAY,"PRMR") gt eps)
                                                  $  p_dataCopy(RSEU,PPPACT,"LEVL","Y")) $ PSDPAY_T_A(PPPACT,PSDPAY))
        = p_premData(RSEU,PSDPAY,"APPTYPE") $ (p_premData(RSEU,PSDPAY,"APPTYPE") ne eps);

*
*   --- convert acronyms temp. to numerical values so that the SUM() operator can be used
*       (the p_premPaym "APPTYPE" position is deleted later on, so we use in here the numerical values
*        The acronyms are not replaced all over the code as they ease editing the tables)
*
*
    p_premPaym(RSEU,PPPACT,PSDPAY,"APPTYPE") $ (  (p_premPaym(RSEU,PPPACT,PSDPAY,"PRMR") gt eps) $ PSDPAY_T_A(PPPACT,PSDPAY))
         =   1 $ (p_premPaym(RSEU,PPPACT,PSDPAY,"APPTYPE") eq perLevl)
           + 2 $ (p_premPaym(RSEU,PPPACT,PSDPAY,"APPTYPE") eq perSlgthd)
           + 3 $ (p_premPaym(RSEU,PPPACT,PSDPAY,"APPTYPE") eq perYield)
           + 4 $ (p_premPaym(RSEU,PPPACT,PSDPAY,"APPTYPE") eq perHistY)
           + 5 $ (p_premPaym(RSEU,PPPACT,PSDPAY,"APPTYPE") eq perLiveStockUnit)
           + 6 $ (p_premPaym(RSEU,PPPACT,PSDPAY,"APPTYPE") eq noDirPay)
           + 7 $ (p_premPaym(RSEU,PPPACT,PSDPAY,"APPTYPE") eq noPriceSup);
```

Departures from CAPRI: Norway's types (noDirPay 6, noPriceSup 7) not here (capri_mod/policy/norway.py gives Norway's payments); the conditions (a rate above EPS, a level) the caller's.

<a id="e4"></a>
## p_premPaym (l. 194-196)

CAPRI-MOD: `capri_mod/policy/equations/policy.py`, `p_premPaym_PRMR`: p_premPaym(R, PPPACT, PSDPAY, "PRMR") of a region without a rate of its own (EPS is one): the sum of the regions' above it (R_RAGG), GAMS's sum of values that may be EPS; None where it keeps its own or the sum gives no record. The member states take it from REGEU1015 then REGAGGP, NUTS 1 from the member states, NUTS 2 from NUTS 1.

```gams
p_premPaym(MS,PPPACT,PSDPAY,"PRMR") $ ((     (NOT p_premPaym(MS,PPPACT,PSDPAY,"PRMR"))
                                          $  p_dataCopy(MS,PPPACT,"LEVL","Y")) $ PSDPAY_T_A(PPPACT,PSDPAY))
    = SUM(R_RAGG(MS,REGEU1015), p_premPaym(REGEU1015,PPPACT,PSDPAY,"PRMR"));
```

Departures from CAPRI: none (the level's condition the caller's).

<a id="e5"></a>
## p_premPaym (l. 203-205)

CAPRI-MOD: `capri_mod/policy/equations/policy.py`, `p_premPaym_APPTYPE_inherit`: p_premPaym(R, PPPACT, PSDPAY, "APPTYPE") of a region with a rate above EPS and no application type of its own: the sum of the numbers of the regions above it; None where the condition is false or the sum is 0.

```gams
p_premPaym(MS,PPPACT,PSDPAY,"APPTYPE") $ (    ((p_premPaym(MS,PPPACT,PSDPAY,"PRMR") gt eps)
                                           $  (NOT p_premPaym(MS,PPPACT,PSDPAY,"APPTYPE"))) $ PSDPAY_T_A(PPPACT,PSDPAY))
  = SUM(R_RAGG(MS,REGEU1015), p_premPaym(REGEU1015,PPPACT,PSDPAY,"APPTYPE"));
```

Departures from CAPRI: none.

<a id="e6"></a>
## p_entlWght1 (l. 211-213)

CAPRI-MOD: `capri_mod/policy/equations/policy.py`, `p_entlWght1`: p_entlWght1(R, PPPACT, PSDPAY) of a region with a rate above EPS and no weight of its own (EPS is one): GAMS's sum of the regions' above it; None where the condition is false or the sum gives no record.

```gams
p_entlWght1(MS,PPPACT,PSDPAY) $ ((     (p_premPaym(MS,PPPACT,PSDPAY,"PRMR") gt eps)
                                    $  (NOT p_entlWght1(MS,PPPACT,PSDPAY))) $ PSDPAY_T_A(PPPACT,PSDPAY))
 = SUM(R_RAGG(MS,REGEU1015), p_entlWght1(REGEU1015,PPPACT,PSDPAY));
```

Departures from CAPRI: none.

<a id="e7"></a>
## p_premPaym (l. 317-355)

CAPRI-MOD: `capri_mod/policy/equations/policy.py`, `p_premPaym_ApFact`: p_premPaym(RSEU, PPPACT, PSDPAY, "Ap_premModifFactT"): the application factor of a rate above EPS: 1 per level or slaughtered head (types 1, 2); the main yield / 1000 per yield (3), the historical yield (the cereals' where the activity has none) per historical yield (4), the livestock units (5), plus for DPNONCAP the subsidies per unit of output (NONCAP, given only for that scheme); 0 for no type.

```gams
    p_premPaym(RSEU,PPPACT,PSDPAY,"Ap_premModifFactT") $ ( (p_premPaym(RSEU,PPPACT,PSDPAY,"PRMR") GT eps)
                                                             $ (   (p_premPaym(RSEU,PPPACT,PSDPAY,"APPTYPE") EQ 1)
                                                                OR (p_premPaym(RSEU,PPPACT,PSDPAY,"APPTYPE") EQ 2))
                                                              $ PSDPAY_T_A(PPPACT,PSDPAY))
        =
*     --- apptype perLevl: fixed premium per ha or head
*     --- apptype perSlgtHd: slaughterings
             1;

    p_premPaym(RSEU,PPPACT,PSDPAY,"Ap_premModifFactT") $ ( (p_premPaym(RSEU,PPPACT,PSDPAY,"PRMR") GT eps)
                                                           $ ( (p_premPaym(RSEU,PPPACT,PSDPAY,"APPTYPE") gt 2) $ PSDPAY_T_A(PPPACT,PSDPAY)))

        =
*     --- apptype perYield: main yield
           + (sum(PACT_TO_Y(PPPACT,O), p_dataCopy(RSEU,PPPACT,O,"Y")) * 0.001)
                                             $ (p_premPaym(RSEU,PPPACT,PSDPAY,"APPTYPE") eq 3)
*     --- apptype perHisty: historic yield
           + (p_dataCopy(RSEU,PPPACT,"HSTY","Y") + p_dataCopy(RSEU,"CERE","HSTY","Y") $ (NOT p_dataCopy(RSEU,PPPACT,"HSTY","Y")))
                                             $ (p_premPaym(RSEU,PPPACT,PSDPAY,"APPTYPE") eq 4)

*     --- apptype perLiveStockUnit: Live stock unit
           + p_LUUnits(pppact)                $ (p_premPaym(RSEU,PPPACT,PSDPAY,"APPTYPE") eq 5)
```

Departures from CAPRI: Norway's types not here (capri_mod/policy/norway.py); NONCAP the caller's factor (the sum of yield / 1000 x subsidy per unit), not computed here.

<a id="e8"></a>
## p_premPaym (l. 362-364)

CAPRI-MOD: `capri_mod/policy/equations/policy.py`, `p_premPaym_PRMD`: p_premPaym(RSEU, PPPACT, PSDPAY, "PRMD"): the declared premium per unit of the activity, its rate times the application factor, for a rate above EPS (a rate written EPS is set to 0 first, l. 312-313, and so gives none).

```gams
p_premPaym(RSEU,PPPACT,PSDPAY,"PRMD") $ PSDPAY_T_A(PPPACT,PSDPAY)
    =    p_premPaym(RSEU,PPPACT,PSDPAY,"PRMR")
       * p_premPaym(RSEU,PPPACT,PSDPAY,"Ap_premModifFactT") $ (p_premPaym(RSEU,PPPACT,PSDPAY,"PRMR") GT eps);
```

In CAPRI-MOD's notation: PRMD = PRMR x f. Departures from CAPRI: none (the caller keeps PRMD where f is nonzero, as GAMS stores no zero).

Departures from CAPRI: none (the caller keeps PRMD where f is nonzero, as GAMS stores no zero).

<a id="e9"></a>
## p_premPaym (l. 381-383)

CAPRI-MOD: `capri_mod/policy/equations/policy.py`, `p_premPaym_PRMD_reaggregate`: p_premPaym(R, PPPACT, PSDPAY, "PRMD") of a NUTS 1 region, a member state or an EU aggregate: the level-weighted average of the regions' below it that have a PRMD (sequences in the same order); None where the sum is 0. The caller applies the condition (a level above EPS, NTSLVL for NUTS 1 and the member states) and the 0 where the region has no level (l. 377, 385, 393, 402).

```gams
p_premPaym(NUTS1A,PPPACT,PSDPAY,"PRMD") $ (( (p_dataCopy(NUTS1A,PPPACT,"LEVL","Y") gt eps) and NTSLVL) $ PSDPAY_T_A(PPPACT,PSDPAY))
    = sum(MAP_RR(NUTS1A,NUTS2) $ p_premPaym(NUTS2,PPPACT,PSDPAY,"PRMD"),
             p_premPaym(NUTS2,PPPACT,PSDPAY,"PRMD")*p_dataCopy(NUTS2,PPPACT,"LEVL","Y"))/p_dataCopy(NUTS1A,PPPACT,"LEVL","Y");
```

In CAPRI-MOD's notation: PRMD_R = sum_{r below, PRMD_r} PRMD_r L_r / L_R. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e10"></a>
## p_entlWght (l. 406-412)

CAPRI-MOD: `capri_mod/policy/equations/policy.py`, `p_entlWght`: p_entlWght(RSEU, PPPACT, PSDPAY): the entitlement weight of a rate above EPS: the weight declared (1 where none, 0 where EPS), times the slaughtered share of the heads (the slaughter coefficient / 1000) for the schemes per slaughtered head (type 2).

```gams
p_entlWght(RSEU,PPPACT,PSDPAY) $ ( (p_premPaym(RSEU,PPPACT,PSDPAY,"PRMR") GT eps) $ PSDPAY_T_A(PPPACT,PSDPAY))

    =  ( 1 $ (NOT p_entlWght1(RSEU,PPPACT,PSDPAY))
                + p_entlWght1(RSEU,PPPACT,PSDPAY) $ (p_entlWght1(RSEU,PPPACT,PSDPAY) GT eps))

      * ( 1. $ (p_premPaym(RSEU,PPPACT,PSDPAY,"APPTYPE") ne 2)
          + (sum(PACT_TO_I(PPPACT,IYANI), p_dataCopy(RSEU,PPPACT,IYANI,"Y")) * 0.001) $ (p_premPaym(RSEU,PPPACT,PSDPAY,"APPTYPE") eq 2));
```

Departures from CAPRI: none (SLGT the caller's slaughter coefficient of the activity).
