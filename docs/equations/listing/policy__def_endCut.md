# policy/def_endCut.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/policy/def_endCut.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 2 quoted blocks, 0 of them equations; 2 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [78-79](#e1) | `p_entlLimit` | `capri_mod.policy.equations.def_endcut.p_entlLimit_Limit` | departure |
| [88-92](#e2) | `p_entlLimit` | `capri_mod.policy.equations.def_endcut.p_entlLimit_cut` | departure |

<a id="e1"></a>
## p_entlLimit (l. 78-79)

CAPRI-MOD: `capri_mod/policy/equations/def_endcut.py`, `p_entlLimit_Limit`: p_entlLimit(RU, dpEndCut, ddEndCut, "Limit"): a region's entitlement limit, the sum of its crops' (MCACT) trend levels (the caller's sequence).

```gams
p_entlLimit(RU,dpEndCut,ddEndCut,"Limit") $ [PSDPAY_cutEndog(dpEndCut) and dpEndCut_to_ddEndCut( dpEndCut,ddEndCut)]=
                    SUM(mcact$(DDREG_MPACT(ddEndCut,MCACT)), DATA(ru,mcact,"levl","trd"));
```

Departures from CAPRI: the trend levels CAPRI's (cap14_entitlement_levels.csv, data read).

<a id="e2"></a>
## p_entlLimit (l. 88-92)

CAPRI-MOD: `capri_mod/policy/equations/def_endcut.py`, `p_entlLimit_cut`: p_entlLimit(MS, dpEndCut, ddEndCut, "cut"): the member state's ceilings of the cut schemes x 1000 over the sum of its regions' limits (their trend crop areas), EUR per ha; a region takes its member state's (l. 92).

```gams
p_entlLimit(MS,dpEndCut,ddEndCut,"cut")  $ [PSDPAY_cutEndog(dpEndCut) and dpEndCut_to_ddEndCut( dpEndCut,ddEndCut)]=
                    p_premDataE(MS,"%SIMY%",dpEndCut,"CEILVAL") * 1000 /
                    sum(MAP_RR(MS,RU), p_entlLimit(RU,dpEndCut,ddEndCut,"Limit"));

p_entlLimit(RU,dpEndCut,ddEndCut,"cut") $  [PSDPAY_cutEndog(dpEndCut) and dpEndCut_to_ddEndCut( dpEndCut,ddEndCut)] = sum(MAP_RR(MS,RU),  p_entlLimit(MS,dpEndCut,ddEndCut,"cut"));
```

Departures from CAPRI: the schemes' ceilings summed first (CEILVAL their sum: the schemes share the limit, so the region's objective loses the sum of their cuts; the same value up to rounding).
