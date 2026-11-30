# policy/def_policy.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/policy/def_policy.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [57-62](#e1) | `LOOP` | `capri_mod.policy.equations.def_policy.p_premDataE_last` | departure |

<a id="e1"></a>
## LOOP (l. 57-62)

CAPRI-MOD: `capri_mod/policy/equations/def_policy.py`, `p_premDataE_last`: p_premDataE(editedRegions, year, PSDPAY_T, PSPOS_GRP): a record's value of the last year up to the year that has one ({year: value}); None where none has.

```gams
     LOOP ( (before(editedYears,editedYears1)),
$        batinclude 'util\title.gms' "'Set premium scheme details for '" editedYears.tl '" from "' editedYears1.tl
         p_premDataE(editedRegions,editedYears,PSDPAY_T,PSPOS_GRP) $ (p_premDataE(editedRegions,editedYears1,PSDPAY_T,PSPOS_GRP)
                                                                       $(not p_premDataE(editedRegions,editedYears,PSDPAY_T,PSPOS_GRP)))
                                                                            = p_premDataE(editedRegions,editedYears1,PSDPAY_T,PSPOS_GRP);
     );
```

Departures from CAPRI: the year's value directly (CAPRI's loop over the pairs of edited years, before: the same last value).
