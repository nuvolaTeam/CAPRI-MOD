# scen/Premiums/Coupling/CAP_2013_2020_vcs.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/scen/Premiums/Coupling/CAP_2013_2020_vcs.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 2 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [40-43](#e1) | `LOOP` | `capri_mod.policy.equations.cap_2013_2020_vcs.p_premDataE_CEILVAL` | ported |
| [49-51](#e2) | `p_premDataE` | `capri_mod.policy.equations.cap_2013_2020_vcs.p_premDataE_apptype` | ported |

<a id="e1"></a>
## LOOP (l. 40-43)

CAPRI-MOD: `capri_mod/policy/equations/cap_2013_2020_vcs.py`, `p_premDataE_CEILVAL`: p_premDataE(RS, SIMYY, psdpay_vcs, "CEILVAL") of a year from the base year to the simulation year without a ceiling: the year before's (None where neither has one; the cotton payment's, CAP_2013_2020_cscs.gms, the same).

```gams
LOOP( SIMYY $ ((CALYEA(SIMYY) GE CALYEA("BAS")) $ (CALYEA(SIMYY) LE CALYEA("Y"))),
    p_premDataE(RS,SIMYY,psdpay_vcs,"CEILVAL")  $ (NOT p_premDataE(RS,SIMYY,psdpay_vcs,"CEILVAL"))
      = p_premDataE(RS,SIMYY-1,psdpay_vcs,"CEILVAL");
    );
```

Departures from CAPRI: none.

<a id="e2"></a>
## p_premDataE (l. 49-51)

CAPRI-MOD: `capri_mod/policy/equations/cap_2013_2020_vcs.py`, `p_premDataE_apptype`: p_premDataE(rs, SIMYY, psdpay_vcs, "apptype"): per level where the region has a ceiling of the scheme (the complementary national payments the same, CAP_2013_2020_CNDP.gms l. 86-94); None otherwise.

```gams
p_premDataE(rs,SIMYY,psdpay_vcs,"apptype") $ [(not p_premDataE(rs,SIMYY,psdpay_vcs,"apptype"))
                                                 and p_premDataE(rs,SIMYY,psdpay_vcs,"ceilval")]
                                       = perLevl;
```

Departures from CAPRI: none (no coupled scheme's data gives a type of its own).
