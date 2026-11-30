# policy/def_no_policy.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/policy/def_no_policy.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [20-21](#e1) | `p_norwPremPact` | `capri_mod.policy.equations.def_no_policy.p_norwPremPact` | departure |

<a id="e1"></a>
## p_norwPremPact (l. 20-21)

CAPRI-MOD: `capri_mod/policy/equations/def_no_policy.py`, `p_norwPremPact`: p_norwPremPact(RU, %1, PSDPAY_NO, PACT): a Norwegian unit's rate per activity unit, the national rate times its regional factor (l. 20-21), the national rate where it has none (l. 38-39); its variants take it (l. 56-60, the caller's DACT_TO_PACT).

```gams
p_norwPremPact(RU,%1,PSDPAY_NO,PACT) $ (MAP_RR("NO000000",RU) and (p_norwPremPact_E("NO000000",%1,PSDPAY_NO,PACT) gt eps))
    = p_norwPremPact_E(RU,%1,PSDPAY_NO,PACT)*p_norwPremPact_E("NO000000",%1,PSDPAY_NO,PACT);
```

In CAPRI-MOD's notation: rate_r = rate_NO x f_r, or rate_NO. Departures from CAPRI: the national rate times the factor in that order (CAPRI's factor x rate, the same product); the output payments (l. 28-33, 46-51) not computed (they pay nothing in CAPMOD, capri_mod/policy/norway.py, KNOWN_ISSUES K144).

Departures from CAPRI: the national rate times the factor in that order (CAPRI's factor x rate, the same product); the output payments (l. 28-33, 46-51) not computed (they pay nothing in CAPMOD, capri_mod/policy/norway.py, KNOWN_ISSUES K144).
