# policy/policy_sets.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/policy/policy_sets.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [1582-1593](#e1) | `p_budToPsdPay` | `capri_mod.coupling.equations.feoga.p_budToPsdPay` | departure |

<a id="e1"></a>
## p_budToPsdPay (l. 1582-1593)

CAPRI-MOD: `capri_mod/coupling/equations/feoga.py`, `p_budToPsdPay`: p_budToPsdPay(psBud, PSDPAY) of a payment by its scheme aggregate (p_aggToPsdPay: "DPPIL1", "DPPIL2" or "DPNAT"): the share of the payment each budget pays, {budPil1, budPil2, budNAT, budRestEU, budEU}.

```gams
PARAMETER P_budToPsdPay(psBud,psdPay) "Aggregation from single payments to aggregates of payments";

p_budToPsdPay("budPil1",PSDPAY) $ p_aggToPsdPay("DPPIL1",PSDPAY) = 1;
p_budToPsdPay("budPil2",PSDPAY) $ p_aggToPsdPay("DPPIL2",PSDPAY) = 0.5;
p_budToPsdPay("budNAT",PSDPAY)  $ p_aggToPsdPay("DPPIL2",PSDPAY) = 0.5;
p_budToPsdPay("budNAT",PSDPAY)  $ p_aggToPsdPay("DPNAT",PSDPAY)  = 1.0;

p_budToPsdPay("budRestEU",PSDPAY) = 1. - sum(psBud, p_budToPsdPay(psBud,PSDPAY));

p_budToPsdPay("budEU",PSDPAY) = p_budToPsdPay("budPil1",PSDPAY)
                              + p_budToPsdPay("budPil2",PSDPAY)
                              + p_budToPsdPay("budRestEU",PSDPAY);
```

In CAPRI-MOD's notation: Pillar I 1 to budPil1; Pillar II 0.5 to budPil2 and 0.5 to budNAT; the national payments 1 to budNAT; budRestEU the rest; budEU = budPil1 + budPil2 + budRestEU. Departures from CAPRI: the payments by their aggregate, not one by one (the model keeps each activity's premium per scheme aggregate, premium_scheme_shares_2030.csv: DPPIL1, the Pillar II schemes DPRD_LFA, DPRD_N2K and DPAE, DPNAT); budNatEU, which CAPRI's statements leave at zero, not returned.

Departures from CAPRI: the payments by their aggregate, not one by one (the model keeps each activity's premium per scheme aggregate, premium_scheme_shares_2030.csv: DPPIL1, the Pillar II schemes DPRD_LFA, DPRD_N2K and DPAE, DPNAT); budNatEU, which CAPRI's statements leave at zero, not returned.
