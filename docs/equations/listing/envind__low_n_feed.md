# envind/low_n_feed.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/envind/low_n_feed.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [275-281](#e1) | `p_ghgMiti` | `capri_mod.supply.equations.ghgmiti.pmpParlin_animal_capri` | ported |

<a id="e1"></a>
## p_ghgMiti (l. 275-281)

CAPRI-MOD: `capri_mod/supply/equations/ghgmiti.py`, `pmpParlin_animal_capri`: p_ghgMiti(RU, MAACT, tech, target, "pmpParlin"): an animal option's linear calibration term in CAPRI's form, from CAPRI's own marginal value of the share in its ini calibration run (costsaving0, v_Miti.m per head), for the feed supplements, the low-N feed and the breeding options (the same statement in the three files).

```gams
p_ghgMiti(RU,MAACT,"lowNFeed","N2Oexcr","pmpParlin")
       $ (p_ghgMiti(RU,MAACT,"lowNFeed","N2Oexcr","costParLin") $ p_ghgMiti(RU,MAACT,"lowNFeed","N2Oexcr","MaxShare"))

 =   p_ghgMiti(RU,MAACT,"lowNFeed","N2Oexcr","costsaving0")-p_ghgMiti(RU,MAACT,"lowNFeed","N2Oexcr","costParLin")
   - p_ghgMiti(RU,MAACT,"lowNFeed","N2Oexcr","pmpParsqr") * p_ghgMiti(RU,MAACT,"lowNFeed","N2Oexcr","IniShare")
   + p_ghgMiti(RU,MAACT,"lowNFeed","N2Oexcr","relSubs0")*p_ghgMiti(RU,MAACT,"lowNFeed","N2Oexcr","costParLin")
;
```

Departures from CAPRI: none (the default supply.animal_option_cal "capri", 2 December 2026; "model" is DEP-30's rule, pmpParlin_fertTech_DEP30 with the model's own marginal value in place of costsaving0).
