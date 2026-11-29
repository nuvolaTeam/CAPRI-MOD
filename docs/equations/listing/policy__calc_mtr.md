# policy/calc_mtr.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/policy/calc_mtr.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 7 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [40-44](#e1) | `p_premPaym` | `capri_mod.policy.equations.calc_mtr.p_premPaym_TOTAL_DPMTR` | ported |
| [49-60](#e2) | `p_nationalCeilCut` | `capri_mod.policy.equations.calc_mtr.p_nationalCeilCut` | ported |
| [65-66](#e3) | `p_premDataE` | `capri_mod.policy.equations.calc_mtr.p_premDataE_MODU_cut` | ported |
| [78-82](#e4) | `p_nationalCeilCut` | `capri_mod.policy.equations.calc_mtr.p_nationalCeilCut_noModu` | ported |
| [259-280](#e5) | `p_DDPartialBudget` | `capri_mod.policy.equations.calc_mtr.p_DDPartialBudget` | departure |
| [298-305](#e6) | `p_premDataE` | `capri_mod.policy.equations.calc_mtr.p_premDataE_DPFRMS_PGFRM` | ported |
| [310-316](#e7) | `p_premDataE` | `capri_mod.policy.equations.calc_mtr.p_premDataE_DPFRMF_PGARAB` | ported |

<a id="e1"></a>
## p_premPaym (l. 40-44)

CAPRI-MOD: `capri_mod/policy/equations/calc_mtr.py`, `p_premPaym_TOTAL_DPMTR`: p_premPaym(MS, "TOTAL", "DPMTR", "PRME") and "MODU": the member state's payments of the schemes eligible for decoupling (PSDPAY_MTR_EL) and their modulation, the sums over the schemes (computed again after the modulation's scaling, l. 70-71).

```gams
p_premPaym(MS,"TOTAL","DPMTR","PRME")
   = SUM(PSDPAY_MTR_EL, p_premPaym(MS,"TOTAL",PSDPAY_MTR_EL,"PRME"));

p_premPaym(MS,"TOTAL","DPMTR","MODU")
   = SUM(PSDPAY_MTR_EL, p_premDataE(MS,SIMY,PSDPAY_MTR_EL,"MODU"));
```

Departures from CAPRI: none.

<a id="e2"></a>
## p_nationalCeilCut (l. 49-60)

CAPRI-MOD: `capri_mod/policy/equations/calc_mtr.py`, `p_nationalCeilCut`: p_nationalCeilCut(MS, SIMY) with modulation: the relative correction of the modulation that makes the payments net of it meet the national ceiling; 0 without a ceiling, payments or modulation.

```gams
    p_nationalCeilCut(MS,SIMY) = 0;

    p_nationalCeilCut(MS,SIMY) $ (    p_premDataE(MS,SIMY,"DPMTR","CEILVAL")
                                      $ p_premPaym(MS,"TOTAL","DPMTR","PRME")
                                      $ p_premPaym(MS,"TOTAL","DPMTR","MODU"))
*
*       -- relate the error (= difference between net ceiling from legislation and calculated totals
*          from past premium schemes minus total modulation)
*          to total modulation = gives the necessary relative correction for modulation rates
*
        = ((p_premPaym(MS,"TOTAL","DPMTR","PRME") - p_premPaym(MS,"TOTAL","DPMTR","MODU"))-p_premDataE(MS,SIMY,"DPMTR","CEILVAL"))
          /p_premPaym(MS,"TOTAL","DPMTR","MODU");
```

In CAPRI-MOD's notation: cut = ((P - M) - C) / M. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e3"></a>
## p_premDataE (l. 65-66)

CAPRI-MOD: `capri_mod/policy/equations/calc_mtr.py`, `p_premDataE_MODU_cut`: p_premDataE(MS, SIMY, PSDPAY_MTR_EL, "MODU") scaled by the correction (at least to 0).

```gams
p_premDataE(MS,SIMY,PSDPAY_MTR_EL,"MODU")
   = p_premDataE(MS,SIMY,PSDPAY_MTR_EL,"MODU") *  MAX(0,p_nationalCeilCut(MS,SIMY)+1);
```

Departures from CAPRI: none.

<a id="e4"></a>
## p_nationalCeilCut (l. 78-82)

CAPRI-MOD: `capri_mod/policy/equations/calc_mtr.py`, `p_nationalCeilCut_noModu`: p_nationalCeilCut(MS, SIMY) without modulation: the correction of the payment rates that meets the national ceiling directly; 0 otherwise.

```gams
p_nationalCeilCut(MS,SIMY) = 0;
p_nationalCeilCut(MS,SIMY) $ (    p_premDataE(MS,SIMY,"DPMTR","CEILVAL")
                                  $ p_premPaym(MS,"TOTAL","DPMTR","PRME")
                                  $ (NOT p_premPaym(MS,"TOTAL","DPMTR","MODU")) )
    = p_premDataE(MS,SIMY,"DPMTR","CEILVAL")/p_premPaym(MS,"TOTAL","DPMTR","PRME") - 1;
```

In CAPRI-MOD's notation: cut = C / P - 1. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e5"></a>
## p_DDPartialBudget (l. 259-280)

CAPRI-MOD: `capri_mod/policy/equations/calc_mtr.py`, `p_DDPartialBudget`: p_DDPartialBudget(RU, DDTARGET, SIMY): a unit's budget for a decoupling target, million EUR: over the schemes eligible for decoupling (sequences in the same order) its base payments x the member state's share left after the modulation x the decoupled share x (1 + the correction) x the scheme's share for the target; None where it is not above 0.

```gams
   p_DDPartialBudget(RU,DDTARGET,SIMY)

    = MAX(0,sum(PSDPAY_MTR_EL $ (p_premPaym(RU,"Total",PSDPAY_MTR_EL,"PRME") gt eps),

*
*                --- total payments in that scheme in the reference period
*
                        p_premPaym(RU,"Total",PSDPAY_MTR_EL,"PRME")
*
*                --- times modulated premiums in relation to not modulated ones
*
                         * SUM(R_RAGG(RU,MS), (p_premPaym(MS,"TOTAL",PSDPAY_MTR_EL,"PRME")-p_premDataE(MS,SIMY,PSDPAY_MTR_EL,"MODU"))
                                                                                          /p_premPaym(MS,"TOTAL",PSDPAY_MTR_EL,"PRME")

*
*                --- times the decoupling factor (1 minus the coupling factor)
*
                                *  (1 - p_couplPercent(PSDPAY_MTR_EL,SIMY,MS)/100 * (1.-p_dpGreeningShare(MS)) ) * (1+p_nationalCeilCut(MS,SIMY)))
*
*                --- times the distribution factors
*
                                             * p_premToDDTarget(RU,SIMY,PSDPay_MTR_EL,DDTARGET)/100));
```

In CAPRI-MOD's notation: B = sum_s P_rs (P_s - M_s) / P_s (1 - c_s / 100) (1 + cut) T_s / 100. Departures from CAPRI: the greening share 0 (policy_sets.gms kills p_dpGreeningShare in the chain), so its factor left out; the member state's schemes without payments skipped (CAPRI divides by them only where the unit has payments, which the member state then has too).

Departures from CAPRI: the greening share 0 (policy_sets.gms kills p_dpGreeningShare in the chain), so its factor left out; the member state's schemes without payments skipped (CAPRI divides by them only where the unit has payments, which the member state then has too).

<a id="e6"></a>
## p_premDataE (l. 298-305)

CAPRI-MOD: `capri_mod/policy/equations/calc_mtr.py`, `p_premDataE_DPFRMS_PGFRM`: p_premDataE(RU, SIMY, "DPFRMS", "PGFRM"): the farm-specific scheme's rate per ha, its budget (its ceiling, the target DDFRMS's budget, l. 298) x 1000 over the unit's base levels of the reference activities (PGREF; its ceiling level, l. 304-305, the caller's where the rate is set).

```gams
p_premDataE(RU,SIMY,"DPFRMS","CeilVal") = p_DDPartialBudget(RU,"DDFRMS",SIMY);

p_premDataE(RU,SIMY,"DPFRMS","PGFRM")  $ sum(MPACT $ PSG_TO_A("PGREF",MPACT), p_dataCopy(RU,MPACT,"LEVL","BAS"))
                              = p_premDataE(RU,SIMY,"DPFRMS","CeilVal")*1000
                              / sum(PSG_TO_A("PGREF",MPACT), p_dataCopy(RU,MPACT,"LEVL","BAS"));

p_premDataE(RU,SIMY,"DPFRMS","CeilLev") $ p_premDataE(RU,SIMY,"DPFRMS","PGFRM")
                              = sum(PSG_TO_A("PGREF",MPACT), p_dataCopy(RU,MPACT,"LEVL","BAS"));
```

Departures from CAPRI: none.

<a id="e7"></a>
## p_premDataE (l. 310-316)

CAPRI-MOD: `capri_mod/policy/equations/calc_mtr.py`, `p_premDataE_DPFRMF_PGARAB`: p_premDataE(RU, SIMY, "DPFRMF", "PGARAB") and "PGGRAS": the farm flat rate per ha of arable land and grass, its budget (the target DDFRMF's) x 1000 over the unit's base levels of CAPRI's crops in either group.

```gams
p_premDataE(RU,SIMY,"DPFRMF","CeilVal") = p_DDPartialBudget(RU,"DDFRMF",SIMY);

p_premDataE(RU,SIMY,"DPFRMF","PGARAB")  $ sum(MCACT $ (PSG_TO_A("PGARAB",MCACT) or PSG_TO_A("PGGRAS",MCACT)), p_dataCopy(RU,MCACT,"LEVL","BAS"))
                              = p_premDataE(RU,SIMY,"DPFRMF","CeilVal")*1000
                              / sum(MCACT $ (PSG_TO_A("PGARAB",MCACT) or PSG_TO_A("PGGRAS",MCACT)), p_dataCopy(RU,MCACT,"LEVL","BAS"));

p_premDataE(RU,SIMY,"DPFRMF","PGGRAS")  = p_premDataE(RU,SIMY,"DPFRMF","PGARAB");
```

Departures from CAPRI: none.
