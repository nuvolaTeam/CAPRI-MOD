# supply/ghg_miti_macros.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/supply/ghg_miti_macros.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [27-35](#e1) | `MC_GHG_Miti_Factor` | `capri_mod.supply.equations.supply_model.methane.MC_GHG_Miti_Factor` | ported |

<a id="e1"></a>
## MC_GHG_Miti_Factor (l. 27-35)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/methane.py`, `MC_GHG_Miti_Factor`: MC_GHG_Miti_Factor(activity, emission): the emission relative to no option (NOC), the options' shares weighted by their emission quantity over NOC's; 1 where the activity has no NOC entry (QEmitt_NOC None or 0).

```gams
*Ingo: This Macro gives the relative emission amount compared to no mitigation option (NOC)
$Macro MC_GHG_Miti_Factor(Activity,EmissionSet)                                                      \
                      [       sum(mitiTech_map(MSACT,Activity,AllMitiTech,EmissionSet) \
                              $ (p_ghgMiti(MSACT,Activity,"NOC",EmissionSet,"QEmitt")),  \
                             v_Miti(RUNR,Activity,AllMitiTech,EmissionSet) \
                             * p_ghgMiti(MSACT,Activity,AllMitiTech,EmissionSet,"QEmitt") \
                             / p_ghgMiti(MSACT,Activity,"NOC",EmissionSet,"QEmitt")) \
                        +   1 $ (not sum(mitiTech_map(MSACT,Activity,"NOC",EmissionSet), \
                                         p_ghgMiti(MSACT,Activity,"NOC",EmissionSet,"QEmitt")))]
```

In CAPRI-MOD's notation: sum_t v_t QEmitt_t / QEmitt_NOC, v the shares {technology: share} including NOC's. Departures from CAPRI: none.

Departures from CAPRI: none.
