# policy/nordicaid.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/policy/nordicaid.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 2 quoted blocks, 0 of them equations; 2 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [127-131](#e1) | `p_premDataE` | `capri_mod.policy.equations.nordicaid.p_premDataE_psGroup` | departure |
| [133-144](#e2) | `p_premDataE` | `capri_mod.policy.equations.nordicaid.p_premDataE_appType` | departure |

<a id="e1"></a>
## p_premDataE (l. 127-131)

CAPRI-MOD: `capri_mod/policy/equations/nordicaid.py`, `p_premDataE_psGroup`: p_premDataE(rs, "1995", psdpay_noa, psGroup): a region's rate, the sum over the Nordic aid regions it has a share in of the share times the region's amount per livestock unit or hectare (sequences in the same order).

```gams
p_premDataE(rs,"1995",psdpay_noa,psGroup)
    = SUM(rNoa $ p_nordicAidRegionShare(rs,rNoa),
        p_nordicAidRegionShare(rs,rNoa)
      *(p_nordicAid_2_5_perLU(psdpay_noa,psGroup,rNoa)
       +p_nordicAid_2_9_perHa(psdpay_noa,psGroup,rNoa)));
```

In CAPRI-MOD's notation: rate_r = sum_n s_rn a_n. Departures from CAPRI: the amounts per LU and per ha summed by the caller (one of them is 0 for each scheme).

Departures from CAPRI: the amounts per LU and per ha summed by the caller (one of them is 0 for each scheme).

<a id="e2"></a>
## p_premDataE (l. 133-144)

CAPRI-MOD: `capri_mod/policy/equations/nordicaid.py`, `p_premDataE_appType`: p_premDataE(rs, "1995", scheme, "appType"): the scheme's type (per level for the crops', per livestock unit for the animals', per yield for milk: nordic_aid_schemes.csv) where the region has a ceiling or a rate of it; None otherwise.

```gams
p_premDataE(rs,"1995",psdpay_noaCrop,"appType")
    $ [p_premDataE(rs,"1995",psdpay_noaCrop,"ceilval") or sum(psGroup, p_premDataE(rs,"1995",psdpay_noaCrop,psGroup))]
    = perLevl;

p_premDataE(rs,"1995",psdpay_noaAnim,"appType")
    $ [p_premDataE(rs,"1995",psdpay_noaAnim,"ceilval") or sum(psGroup, p_premDataE(rs,"1995",psdpay_noaAnim,psGroup))]
    = perLivestockUnit;

*   For dairy cows, the subsidy is per kg of milk
p_premDataE(rs,"1995","dpNoaMilk","appType")
    $ [p_premDataE(rs,"1995","dpNoaMilk","ceilval") or sum(psGroup, p_premDataE(rs,"1995","dpNoaMilk",psGroup))]
    = perYield;
```

Departures from CAPRI: a ceiling's presence, not its value, as the condition (no ceiling is 0 in the data); any rate nonzero (CAPRI's sum of the rates).
