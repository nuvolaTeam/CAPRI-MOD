# supply/set_fert_priors.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/supply/set_fert_priors.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 7 quoted blocks, 0 of them equations; 3 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [230-237](#e1) | `p_priFertDist` | `capri_mod.supply.equations.supply_model.inner_fert.gamma_prior` | the module's |
| [242-244](#e2) | `p_priFertDist` | `capri_mod.supply.equations.set_fert_priors.p_priFertDist_var` | ported |
| [247-251](#e3) | `p_priFertDist` | `capri_mod.supply.equations.set_fert_priors.p_priFertDist_beta` | departure |
| [254-256](#e4) | `p_priFertDist` | `capri_mod.supply.equations.set_fert_priors.p_priFertDist_alpha` | ported |
| [328-332](#e5) | `p_priFertDistRegu` | `capri_mod.supply.equations.set_fert_priors.p_priFertDistRegu_beta1` | departure |
| [335-338](#e6) | `p_priFertDistRegu` | `capri_mod.supply.equations.set_fert_priors.p_priFertDistRegu_beta2` | ported |
| [773-782](#e7) | `v_fertDistPartialSlack_bound` | `capri_mod.supply.equations.set_fert_priors.v_fertDistPartialSlack_bound` | ported |

<a id="e1"></a>
## p_priFertDist (l. 230-237)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/inner_fert.py`, `gamma_prior`: CAPRI's normalized gamma prior of a fertiliser flow (set_fert_priors.gms l. 230-237): (normBeta, normAlpha - 1) from the flow's accuracy, the mode being 1.

```gams
p_priFertDist(%regions%,"normBeta",distpos,fnut,ngrp,"y") $ p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
    =   sqr(p_priFertDist(%regions%,"accuracy",distpos,fnut,ngrp,"y")) / 2
    * [ 1 + sqrt(1 + 4/sqr(p_priFertDist(%regions%,"accuracy",distpos,fnut,ngrp,"y")) )];

p_priFertDist(%regions%,"normAlpha",distpos,fnut,ngrp,"y") $ p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
    =   sqr(p_priFertDist(%regions%,"normBeta",distpos,fnut,ngrp,"y"))
      / sqr(p_priFertDist(%regions%,"accuracy",distpos,fnut,ngrp,"y"));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/inner_fert.py](#m-capri-mod-supply-equations-supply-model-inner-fert-py)).

<a id="e2"></a>
## p_priFertDist (l. 242-244)

CAPRI-MOD: `capri_mod/supply/equations/set_fert_priors.py`, `p_priFertDist_var`: p_priFertDist(regions, "var", distpos, fnut, ngrp, "y"): the gamma prior's variance, (mode / accuracy)^2.

```gams
p_priFertDist(%regions%,"var",distpos,fnut,ngrp,"y") $ p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
    =   sqr(p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
           /p_priFertDist(%regions%,"accuracy",distpos,fnut,ngrp,"y") );
```

Departures from CAPRI: none.

<a id="e3"></a>
## p_priFertDist (l. 247-251)

CAPRI-MOD: `capri_mod/supply/equations/set_fert_priors.py`, `p_priFertDist_beta`: p_priFertDist(regions, "beta", ...): the gamma prior's rate, (mode + sqrt(mode^2 + 4 var)) / (2 var).

```gams
p_priFertDist(%regions%,"beta",distpos,fnut,ngrp,"y") $ p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
    =   1/(2*p_priFertDist(%regions%,"var",distpos,fnut,ngrp,"y"))
    *[ p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
      + sqrt(   sqr(p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y"))
              + 4*p_priFertDist(%regions%,"var",distpos,fnut,ngrp,"y") ) ];
```

Departures from CAPRI: (m + sqrt) / (2 var) (CAPRI's 1 / (2 var) x (m + sqrt): the same value up to rounding).

<a id="e4"></a>
## p_priFertDist (l. 254-256)

CAPRI-MOD: `capri_mod/supply/equations/set_fert_priors.py`, `p_priFertDist_alpha`: p_priFertDist(regions, "alpha", ...): the gamma prior's shape, beta^2 var.

```gams
p_priFertDist(%regions%,"alpha",distpos,fnut,ngrp,"y") $ p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
    =   sqr(p_priFertDist(%regions%,"beta",distpos,fnut,ngrp,"y"))
      *     p_priFertDist(%regions%,"var",distpos,fnut,ngrp,"y");
```

Departures from CAPRI: none.

<a id="e5"></a>
## p_priFertDistRegu (l. 328-332)

CAPRI-MOD: `capri_mod/supply/equations/set_fert_priors.py`, `p_priFertDistRegu_beta1`: p_priFertDistRegu(fertDistRegulation, regions, "beta1", fnut, ngrp, "y"): the regulation density's first parameter, mode / max x accuracy + 1 (mode_over_max: the mode as a share of the maximum, per ha with %priModePerHa% on, on totals otherwise, l. 349-353).

```gams
p_priFertDistRegu(fertDistRegulation,%regions%,"beta1",fnut,ngrp,"y")
    $ p_priFertDistRegu(fertDistRegulation,%regions%,"priModePerHa",fnut,ngrp,"y")
    =   p_priFertDistRegu(fertDistRegulation,%regions%,"priModePerHa",fnut,ngrp,"y")
    /   p_priFertDistRegu(fertDistRegulation,%regions%,"priMaxPerHa",fnut,ngrp,"y")
    *   p_priFertDistRegu(fertDistRegulation,%regions%,"accuracy",fnut,ngrp,"y")+1;
```

Departures from CAPRI: the ratio mode / max given (its mode share; the same value).

<a id="e6"></a>
## p_priFertDistRegu (l. 335-338)

CAPRI-MOD: `capri_mod/supply/equations/set_fert_priors.py`, `p_priFertDistRegu_beta2`: p_priFertDistRegu(fertDistRegulation, regions, "beta2", fnut, ngrp, "y"): accuracy + 2 - beta1 (l. 356-359 the same without %priModePerHa%).

```gams
p_priFertDistRegu(fertDistRegulation,%regions%,"beta2",fnut,ngrp,"y")
    $ p_priFertDistRegu(fertDistRegulation,%regions%,"priModePerHa",fnut,ngrp,"y")
    =   (p_priFertDistRegu(fertDistRegulation,%regions%,"accuracy",fnut,ngrp,"y") + 2)
    -   p_priFertDistRegu(fertDistRegulation,%regions%,"beta1",fnut,ngrp,"y");
```

Departures from CAPRI: none.

<a id="e7"></a>
## v_fertDistPartialSlack_bound (l. 773-782)

CAPRI-MOD: `capri_mod/supply/equations/set_fert_priors.py`, `v_fertDistPartialSlack_bound`: The bound of v_fertDistPartialSlack(regions, fnut, ngrp, distpos) in a region of CAPRI's Green Deal group (curNuts2, the caller's condition): a flow with a prior mode below 5e-3 t (tiny, fertiliser.partial_slack_tiny_t) or of a listed (region, group) pair (listed, extraSlackRegion_to_ngrp) has its slack within +-(its prior mode + 0.1 t for the listed pairs: extra, fertiliser.partial_slack_listed_add_t); None for the others and for a flow without a prior mode (fixed at 0, l. 668: no slack).

```gams
v_fertDistPartialSlack.lo(%regions%,fnut,ngrp,distpos) $ [ p_priFertDist(%regions%,"priMode",distPos,fnut,ngrp,"Y")
                                                         $ curNuts2(%regions%)
                                                         $ (   (p_priFertDist(%regions%,"priMode",distPos,fnut,ngrp,"Y") lt 5e-3)
                                                            or extraSlackRegion_to_ngrp(%regions%,ngrp) ) ]
  = -1.*p_priFertDist(%regions%,"priMode",distPos,fnut,ngrp,"Y") -.1 $ extraSlackRegion_to_ngrp(%regions%,ngrp);
v_fertDistPartialSlack.up(%regions%,fnut,ngrp,distpos) $ [ p_priFertDist(%regions%,"priMode",distPos,fnut,ngrp,"Y")
                                                         $ curNuts2(%regions%)
                                                         $ (   (p_priFertDist(%regions%,"priMode",distPos,fnut,ngrp,"Y") lt 5e-3)
                                                            or extraSlackRegion_to_ngrp(%regions%,ngrp) ) ]
  = 1.*p_priFertDist(%regions%,"priMode",distPos,fnut,ngrp,"Y") + .1 $ extraSlackRegion_to_ngrp(%regions%,ngrp);
```

Departures from CAPRI: none (the one bound serves both sides, -bound and +bound, as CAPRI's lo and up).

## The modules' departures

The departures the modules' docstrings state for their blocks, for the entries above that state none of their own.

<a id="m-capri-mod-supply-equations-supply-model-inner-fert-py"></a>
### capri_mod/supply/equations/supply_model/inner_fert.py

Departures from CAPRI: - K159 (the project lead's decision of 15 November 2026; DEP-49): at a flow's lower bound 0.001 x mode the first-order condition has the bound's multiplier nu >= 0 as well, term + nu = 0 with nu (u - lb) = 0, written as the smoothed Fischer-Burmeister function of (u - lb, -term) (e_focFertDist_FB); by default only in the retry of a failed solve. - The regulations' slack v_fertDistReguSlack is the support's distance Y - x itself (no slack variable), and the support's bound is margin x Y (fertiliser.support_margin, CAPRI's 0.999 on the slack).
