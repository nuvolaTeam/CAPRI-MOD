# policy/implement_bps.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/policy/implement_bps.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 21 quoted blocks, 0 of them equations; 4 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [107-111](#e1) | `loop` | `capri_mod.policy.equations.implement_bps.p_premDataE_ceilval_fill` | ported |
| [113-115](#e2) | `ord_bpsYear` | `capri_mod.policy.equations.implement_bps.ord_bpsYear` | ported |
| [127-133](#e3) | `p_premData` | `capri_mod.policy.equations.implement_bps.p_premData_ceillev` | departure |
| [136-137](#e4) | `p_bps_entitlements` | `capri_mod.policy.equations.implement_bps.p_bps_entitlements` | ported |
| [147-150](#e5) | `p_premData_ceilacv` | `capri_mod.policy.equations.implement_bps.p_premData_ceilacv` | departure |
| [155-156](#e6) | `p_premData` | `capri_mod.policy.equations.implement_bps.p_premData_ceilacv_MS` | departure |
| [160-168](#e7) | `loop` | `capri_mod.policy.equations.implement_bps.p_premDataE_ceilval` | ported |
| [172-173](#e8) | `p_bps_envelope` | `capri_mod.policy.equations.implement_bps.p_bps_envelope` | ported |
| [176-178](#e9) | `p_bps_aiuv` | `capri_mod.policy.equations.implement_bps.p_bps_aiuv` | ported |
| [181-183](#e10) | `p_bps_noConvergence` | `capri_mod.policy.equations.implement_bps.p_bps_noConvergence` | ported |
| [201-203](#e11) | `ybpsFin` | `capri_mod.policy.equations.implement_bps.ybpsPre` | ported |
| [206-207](#e12) | `rcur` | `capri_mod.policy.equations.implement_bps.rcur` | departure |
| [211-212](#e13) | `p_bps_targetIUV` | `capri_mod.policy.equations.implement_bps.p_bps_targetIUV` | ported |
| [215-217](#e14) | `rbpsLo` | `capri_mod.policy.equations.implement_bps.rbpsLo` | ported |
| [220-222](#e15) | `rbpsUp` | `capri_mod.policy.equations.implement_bps.rbpsUp` | ported |
| [230-237](#e16) | `p_premDataE` | `capri_mod.policy.equations.implement_bps.p_premDataE_pgsaps_lo` | ported |
| [241-242](#e17) | `p_premDataE` | `capri_mod.policy.equations.implement_bps.p_premDataE_pgsaps_rest` | ported |
| [247-249](#e18) | `p_bps_envelopeOvershoot` | `capri_mod.policy.equations.implement_bps.p_bps_envelopeOvershoot` | ported |
| [253-260](#e19) | `p_premDataE` | `capri_mod.policy.equations.implement_bps.p_premDataE_pgsaps_linear` | ported |
| [299-300](#e20) | `p_premDataE` | `capri_mod.policy.equations.implement_bps.p_premDataE_pgsaps_rule30` | ported |
| [309-312](#e21) | `p_premDataE` | `capri_mod.policy.equations.implement_bps.p_premDataE_pgsaps_lo_overshoot` | ported |

<a id="e1"></a>
## loop (l. 107-111)

CAPRI-MOD: `capri_mod/policy/equations/implement_bps.py`, `p_premDataE_ceilval_fill`: p_premDataE(rall, simyy, "dp_bps", "ceilval") of a year without a ceiling: the year before's.

```gams
loop(simyy $ simyyy(simyy),
    p_premDataE(rall,simyy,"dp_bps","ceilval")
        $ [not p_premDataE(rall,simyy,"dp_bps","ceilval")]
        = p_premDataE(rall,simyy-1,"dp_bps","ceilval");
);
```

In CAPRI-MOD's notation: C_y = C_y if C_y else C_{y-1}, the years in order (the caller passes the year before's filled value). Departures from CAPRI: none (applied to the member state's ceiling, the only one the step uses).

Departures from CAPRI: none (applied to the member state's ceiling, the only one the step uses).

<a id="e2"></a>
## ord_bpsYear (l. 113-115)

CAPRI-MOD: `capri_mod/policy/equations/implement_bps.py`, `ord_bpsYear`: ord_bpsYear(simyyy): the year's ordinal from the reform's start, the year minus 2014.

```gams
parameter ord_bpsYear(simyy) "Ordinal number of bps year, used for tunnel";
*   Beware, the 2014 is hard coded first year of reform, a bit dangerous but readable.
ord_bpsYear(simyyy) = calyea(simyyy)-2014;
```

Departures from CAPRI: none.

<a id="e3"></a>
## p_premData (l. 127-133)

CAPRI-MOD: `capri_mod/policy/equations/implement_bps.py`, `p_premData_ceillev`: p_premData(ru, "dp_bps", "ceillev"): a unit's payment entitlements, the sum of its trend levels of CAPRI's crops (MCACT), the same in every year of the reform (l. 132-133).

```gams
p_premData(ru,"dp_bps","ceillev")
    = SUM(mcact, p_dataLocal(ru,mcact,"levl","y"));

*   Assume that the number of entitlements is identical in each year
p_premDataE(ru,simyyy,"dp_bps","ceillev")
    = p_premData(ru,"dp_bps","ceillev");
```

In CAPRI-MOD's notation: E_r = sum_{a in MCACT} L_ra (the levels in the caller's order). Departures from CAPRI: the levels the step's trend (the caller's), CAPRI's trends_%BAS%%SIM%.gdx. Summed term by term in order (Python's sum of floats is compensated since 3.12: a different last digit).

Departures from CAPRI: the levels the step's trend (the caller's), CAPRI's trends_%BAS%%SIM%.gdx. Summed term by term in order (Python's sum of floats is compensated since 3.12: a different last digit).

<a id="e4"></a>
## p_bps_entitlements (l. 136-137)

CAPRI-MOD: `capri_mod/policy/equations/implement_bps.py`, `p_bps_entitlements`: p_bps_entitlements(ms, rbps): the BPS region's entitlements, the sum of its units'.

```gams
p_bps_entitlements(ms,rbps)
    = SUM(bps_region_to_ru(ms,rbps,ru), p_premData(ru,"dp_bps","ceillev"));
```

Departures from CAPRI: none.

<a id="e5"></a>
## p_premData_ceilacv (l. 147-150)

CAPRI-MOD: `capri_mod/policy/equations/implement_bps.py`, `p_premData_ceilacv`: p_premData(ru, psdpay_mtr, "ceilacv"): a unit's payments under the 2004-2013 regime's decoupled schemes (the BPS's key), million EUR: the sum over its activities and schemes of PRME x the entitlements (the level x the weight) / 1000 (sequences in the same order; the caller's schemes DPFRMS, DPFRMF and DPREG).

```gams
execute_load "%scrdir%\policyIUV.gdx"   p_premPaym;
p_premData(ru,psdpay_mtr,"ceilacv") = sum(pppact, p_premPaym(ru,pppact,psdpay_mtr,"prme")
                                                 *p_premPaym(ru,pppact,psdpay_mtr,"entl")
                                                 /1000);
```

In CAPRI-MOD's notation: K_r = sum_{a,s} PRME_ras L_ra w_ras / 1000. Departures from CAPRI: summed over the schemes at once (CAPRI per scheme, then over them in l. 161-167); DPSAPS, the fourth scheme of PSDPAY_MTR, is the SAPS member states' (no BPS) and not computed; the entitlements as the level times the weight (CAPRI's Entl, the same product).

Departures from CAPRI: summed over the schemes at once (CAPRI per scheme, then over them in l. 161-167); DPSAPS, the fourth scheme of PSDPAY_MTR, is the SAPS member states' (no BPS) and not computed; the entitlements as the level times the weight (CAPRI's Entl, the same product).

<a id="e6"></a>
## p_premData (l. 155-156)

CAPRI-MOD: `capri_mod/policy/equations/implement_bps.py`, `p_premData_ceilacv_MS`: p_premData(ms, psdpay_mtr, "ceilacv"): the member state's MTR payments, the sum of its units'.

```gams
p_premData(ms,psdpay_mtr,"ceilacv")
    = sum(ru $ map_rr(ms,ru), p_premData(ru,psdpay_mtr,"ceilacv"));
```

In CAPRI-MOD's notation: K_ms = sum_r K_r. Departures from CAPRI: the keys already summed over the schemes (the sum over psdpay_mtr of l. 161-167 taken first, capri_mod/policy/mtr.py).

Departures from CAPRI: the keys already summed over the schemes (the sum over psdpay_mtr of l. 161-167 taken first, capri_mod/policy/mtr.py).

<a id="e7"></a>
## loop (l. 160-168)

CAPRI-MOD: `capri_mod/policy/equations/implement_bps.py`, `p_premDataE_ceilval`: p_premDataE(ru, simyyy, "dp_bps", "ceilval"): a unit's BPS ceiling, the member state's distributed by the units' MTR payments (the key; the caller keeps the units with a key).

```gams
loop(ms,
    p_premDataE(ru,simyyy,"dp_bps","ceilval") $ [SUM(psdpay_mtr, p_premData(ru,psdpay_mtr,"ceilacv"))
                                                and map_rr(ms,ru)]
*   - Historical single farm payment in this region
        = SUM(psdpay_mtr, p_premData(ru,psdpay_mtr,"ceilacv"))
*   - Scaled to fit new envelope
            *p_premDataE(ms,simyyy,"dp_bps","ceilval")
            /SUM(psdpay_mtr, p_premData(ms,psdpay_mtr,"ceilacv"));
);
```

In CAPRI-MOD's notation: C_ry = K_r C_ms,y / K_ms. Departures from CAPRI: none here (a member state none of whose units has a key takes their entitlements as the key in the caller, KNOWN_ISSUES K142).

Departures from CAPRI: none here (a member state none of whose units has a key takes their entitlements as the key in the caller, KNOWN_ISSUES K142).

<a id="e8"></a>
## p_bps_envelope (l. 172-173)

CAPRI-MOD: `capri_mod/policy/equations/implement_bps.py`, `p_bps_envelope`: p_bps_envelope(ms, rbps, simyyy): the BPS region's envelope, the sum of its units' ceilings.

```gams
p_bps_envelope(ms,rbps,simyyy) $ bps_region_used(ms,rbps)
    = SUM(bps_region_to_ru(ms,rbps,ru), p_premDataE(ru,simyyy,"dp_bps","ceilval"));
```

Departures from CAPRI: none.

<a id="e9"></a>
## p_bps_aiuv (l. 176-178)

CAPRI-MOD: `capri_mod/policy/equations/implement_bps.py`, `p_bps_aiuv`: p_bps_aiuv(ms, rbps, simyyy): the BPS region's average unit value, its envelope x 1000 / its entitlements (0 without entitlements).

```gams
p_bps_aiuv(ms,rbps,simyyy) $ p_bps_entitlements(ms,rbps)
    = p_bps_envelope(ms,rbps,simyyy)*1000
    / p_bps_entitlements(ms,rbps);
```

In CAPRI-MOD's notation: AIUV = ENV x 1000 / E. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e10"></a>
## p_bps_noConvergence (l. 181-183)

CAPRI-MOD: `capri_mod/policy/equations/implement_bps.py`, `p_bps_noConvergence`: p_bps_noConvergence(ru, simyyy): a unit's IUV before the convergence, its ceiling x 1000 / its entitlements.

```gams
p_bps_noConvergence(ru,simyyy) $ p_premData(ru,"dp_bps","ceillev")
    = p_premDataE(ru,simyyy,"dp_bps","ceilval")*1000
    / p_premData(ru,"dp_bps","ceillev");
```

In CAPRI-MOD's notation: IUV0_r = C_r x 1000 / E_r (the caller keeps the units with entitlements). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e11"></a>
## ybpsFin (l. 201-203)

CAPRI-MOD: `capri_mod/policy/equations/implement_bps.py`, `ybpsPre`: ybpsPre: the reform's years before the BPS region's final year (ybpsFin the final year, ybpsPost the years from it).

```gams
ybpsFin(simyyy) = yes $ [calyea(simyyy) eq p_bps_final_year(ms,rbps)];
ybpsPost(simyyy) = yes $ [calyea(simyyy) ge p_bps_final_year(ms,rbps)];
ybpsPre(simyyy) = yes - ybpsPost(simyyy);
```

Departures from CAPRI: none (ybpsFin is the final year itself; ybpsPost is used only through ybpsPre).

<a id="e12"></a>
## rcur (l. 206-207)

CAPRI-MOD: `capri_mod/policy/equations/implement_bps.py`, `rcur`: rcur: the BPS region's units, those with entitlements (the others have no IUV, l. 181).

```gams
option kill=rcur;
rcur(ru) = yes $ bps_region_to_ru(ms,rbps,ru);
```

Departures from CAPRI: the units without entitlements left out here (CAPRI keeps them in rcur, where their IUV is 0 and they add nothing to the sums).

<a id="e13"></a>
## p_bps_targetIUV (l. 211-212)

CAPRI-MOD: `capri_mod/policy/equations/implement_bps.py`, `p_bps_targetIUV`: p_bps_targetIUV(ru, simyyy): the IUV the units below converge to, a share of the region's average.

```gams
p_bps_targetIUV(ru,simyyy)
    = p_bps_aiuv(ms,rbps,simyyy) * p_bps_tunnel_target_share(ms,rbps);
```

Departures from CAPRI: none.

<a id="e14"></a>
## rbpsLo (l. 215-217)

CAPRI-MOD: `capri_mod/policy/equations/implement_bps.py`, `rbpsLo`: rbpsLo(rcur): whether a unit's IUV before the convergence is below the target in the final year.

```gams
rbpsLo(ru) = no;
rbpsLo(rcur)
    = yes $ sum(ybpsFin, p_bps_noConvergence(rcur,ybpsFin) LT p_bps_targetIUV(rcur,ybpsFin));
```

Departures from CAPRI: none.

<a id="e15"></a>
## rbpsUp (l. 220-222)

CAPRI-MOD: `capri_mod/policy/equations/implement_bps.py`, `rbpsUp`: rbpsUp(rcur): whether a unit's IUV before the convergence is above the region's average in the final year.

```gams
rbpsUp(ru) = no;
rbpsUp(rcur)
    = yes $ sum(ybpsFin,p_bps_noConvergence(rcur,ybpsFin) GT p_bps_aiuv(ms,rbps,ybpsFin));
```

Departures from CAPRI: none.

<a id="e16"></a>
## p_premDataE (l. 230-237)

CAPRI-MOD: `capri_mod/policy/equations/implement_bps.py`, `p_premDataE_pgsaps_lo`: p_premDataE(rbpsLo, simyyy, "dp_bps", "pgsaps") before the overshoot's allocation: a unit below the target closes the gap's share in equal steps up to the final year, fully from it.

```gams
    p_premDataE(rbpsLo,simyyy,"dp_bps","pgsaps")
*       ...pre-convergence value
        = p_bps_noConvergence(rbpsLo,simyyy)
*       ...plus share of difference to mean to cover
        + (p_bps_targetIUV(rbpsLo,simyyy)-p_bps_noConvergence(rbpsLo,simyyy))
        * p_bps_tunnel_gap_closure(ms,rbps)
*       ...divided in equal steps up to implementation year and then fully (1).
        * min(1, ord_bpsYear(simyyy)/(1+card(ybpsPre)));
```

In CAPRI-MOD's notation: IUV = IUV0 + (T - IUV0) g min(1, ord / (1 + |pre|)). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e17"></a>
## p_premDataE (l. 241-242)

CAPRI-MOD: `capri_mod/policy/equations/implement_bps.py`, `p_premDataE_pgsaps_rest`: p_premDataE(rcur, simyyy, "dp_bps", "pgsaps") of a unit not below the target: its IUV before the convergence.

```gams
p_premDataE(rcur,simyyy,"dp_bps","pgsaps") $ [not rbpsLo(rcur)]
    = p_bps_noConvergence(rcur,simyyy);
```

Departures from CAPRI: none.

<a id="e18"></a>
## p_bps_envelopeOvershoot (l. 247-249)

CAPRI-MOD: `capri_mod/policy/equations/implement_bps.py`, `p_bps_envelopeOvershoot`: p_bps_envelopeOvershoot(ms, rbps, simyyy): the BPS region's payments at the units' IUVs minus its envelope (sequences over rcur in the same order); computed again after the 30% rule (l. 304-306).

```gams
p_bps_envelopeOvershoot(ms,rbps,simyyy)
    = sum(rcur, p_premDataE(rcur,simyyy,"dp_bps","ceillev")*p_premDataE(rcur,simyyy,"dp_bps","pgsaps")/1000)
    - p_bps_envelope(ms,rbps,simyyy);
```

In CAPRI-MOD's notation: O = sum_r E_r IUV_r / 1000 - ENV. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e19"></a>
## p_premDataE (l. 253-260)

CAPRI-MOD: `capri_mod/policy/equations/implement_bps.py`, `p_premDataE_pgsaps_linear`: p_premDataE(rbpsUp, simyyy, "dp_bps", "pgsaps") of the linear model: a unit above the average gives up the same share of its distance to the average, the share that removes the overshoot (0 when the units above have no distance; ceillev_up and noConvergence_up are the units above's, in the same order).

```gams
p_premDataE(rbpsUp,simyyy,"dp_bps","pgsaps") $ bps_region_to_option(ms,rbps,"bps_linear")
    = p_bps_aiuv(ms,rbps,simyyy)
    + (p_bps_noConvergence(rbpsUp,simyyy) - p_bps_aiuv(ms,rbps,simyyy))
    * (1 - p_bps_envelopeOvershoot(ms,rbps,simyyy)
         / sum(rcur $ rbpsUp(rcur), p_premDataE(rcur,simyyy,"dp_bps","ceillev")
                                  *(p_bps_noConvergence(rcur,simyyy)-p_bps_aiuv(ms,rbps,simyyy))/1000))
         $ sum(rcur $ rbpsUp(rcur), p_bps_noConvergence(rcur,simyyy)-p_bps_aiuv(ms,rbps,simyyy))
                                  ;
```

In CAPRI-MOD's notation: IUV = AIUV + (IUV0 - AIUV) (1 - O / sum_up E (IUV0 - AIUV) / 1000), the factor 0 when sum_up (IUV0 - AIUV) = 0. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e20"></a>
## p_premDataE (l. 299-300)

CAPRI-MOD: `capri_mod/policy/equations/implement_bps.py`, `p_premDataE_pgsaps_rule30`: p_premDataE(rbpsUp, simyyy, "dp_bps", "pgsaps") under the 30% rule: a unit above the average keeps at least 70% of its IUV before the convergence.

```gams
p_premDataE(rbpsUp,simyyy,"dp_bps","pgsaps")   $ bps_region_to_option(ms,rbps,"bps_30_percent_rule")
    = max(p_premDataE(rbpsUp,simyyy,"dp_bps","pgsaps"), p_bps_noConvergence(rbpsUp,simyyy)*0.70);
```

Departures from CAPRI: none.

<a id="e21"></a>
## p_premDataE (l. 309-312)

CAPRI-MOD: `capri_mod/policy/equations/implement_bps.py`, `p_premDataE_pgsaps_lo_overshoot`: p_premDataE(rbpsLo, simyyy, "dp_bps", "pgsaps") after the 30% rule: the overshoot left taken from the units below the target, divided by their entitlements (ceillev_lo, theirs).

```gams
p_premDataE(rbpsLo,simyyy,"dp_bps","pgsaps")
    = p_premDataE(rbpsLo,simyyy,"dp_bps","pgsaps")
    - p_bps_envelopeOvershoot(ms,rbps,simyyy)
    / sum(rbpsLo1, p_premDataE(rbpsLo1,simyyy,"dp_bps","ceillev"));
```

In CAPRI-MOD's notation: IUV = IUV - O / sum_lo E. Departures from CAPRI: none; the units as CAPRI writes them (million EUR over thousand ha, without the x 1000 of l. 177: the envelope stays overshot where the 30% rule binds, a CAPRI bug kept, KNOWN_ISSUES K141).

Departures from CAPRI: none; the units as CAPRI writes them (million EUR over thousand ha, without the x 1000 of l. 177: the envelope stays overshot where the 30% rule binds, a CAPRI bug kept, KNOWN_ISSUES K141).
