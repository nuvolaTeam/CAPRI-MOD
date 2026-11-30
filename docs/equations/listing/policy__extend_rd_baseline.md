# policy/extend_rd_baseline.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/policy/extend_rd_baseline.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 11 quoted blocks, 0 of them equations; 3 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [61-65](#e1) | `LOOP` | `capri_mod.policy.equations.extend_rd_baseline.p_rdBudget_plan` | departure |
| [68-70](#e2) | `p_rdSpendingPeriod` | `capri_mod.policy.equations.extend_rd_baseline.p_rdSpendingPeriod_abs` | ported |
| [73-74](#e3) | `p_rdSpendingPeriod` | `capri_mod.policy.equations.extend_rd_baseline.p_rdSpendingPeriod_nobs` | ported |
| [87-90](#e4) | `p_rdSpendingPeriod` | `capri_mod.policy.equations.extend_rd_baseline.p_rdSpendingPeriod_weight` | ported |
| [112-131](#e5) | `LOOP` | `capri_mod.policy.equations.extend_rd_baseline.p_rdSpendingPeriod_weight_shock` | departure |
| [134-136](#e6) | `LOOP` | `capri_mod.policy.equations.extend_rd_baseline.p_rdSpendingPeriod_weight_sum` | ported |
| [138-142](#e7) | `p_rdSpendingPeriod` | `capri_mod.policy.equations.extend_rd_baseline.p_rdSpendingPeriod_weight_scaled` | ported |
| [155-157](#e8) | `p_rdSpendingPeriod` | `capri_mod.policy.equations.extend_rd_baseline.p_rdSpendingPeriod_rest` | ported |
| [162-169](#e9) | `p_rdBudget` | `capri_mod.policy.equations.extend_rd_baseline.p_rdBudget_spend` | ported |
| [199-214](#e10) | `p_rdBudget` | `capri_mod.policy.equations.extend_rd_baseline.p_rdBudget_spend_from_above` | departure |
| [275-282](#e11) | `p_rdSpendingPeriod` | `capri_mod.policy.equations.extend_rd_baseline.p_rdSpendingPeriod_ave` | ported |

<a id="e1"></a>
## LOOP (l. 61-65)

CAPRI-MOD: `capri_mod/policy/equations/extend_rd_baseline.py`, `p_rdBudget_plan`: p_rdBudget(runr, SIMYY, rdMeasure, rdSpender, "plan") of a year after 2005 up to the year after the target year without a plan: the year before's; None where it has one or the year before has none.

```gams
LOOP(SIMYY $ [(calyea(SIMYY) GT 2005) AND (calyea(SIMYY) LE (%targetYear% + 1))],
    p_rdBudget(runr,SIMYY,rdMeasure,rdSpender,"plan")
    $ (NOT p_rdBudget(runr,SIMYY,rdMeasure,rdSpender,"plan"))
    = p_rdBudget(runr,SIMYY-1,rdMeasure,rdSpender,"plan");
);
```

Departures from CAPRI: from the data's second year if it starts after 2005 (the caller's range).

<a id="e2"></a>
## p_rdSpendingPeriod (l. 68-70)

CAPRI-MOD: `capri_mod/policy/equations/extend_rd_baseline.py`, `p_rdSpendingPeriod_abs`: p_rdSpendingPeriod(r, rdp, rdMeasure, rdSpender, rdPlanSpend, "abs"): the sum of a programme's planned or spent money over its years (GAMS's sum with EPS terms; None for no record); the member states' spend the sum of their NUTS 2 regions' (l. 84-85), and a NUTS 1 region's or member state's without its own the same (l. 179-181, 229-231).

```gams
p_rdSpendingPeriod(runr,rdp,rdMeasure,rdSpender,rdPlanSpend,"abs")
    = SUM(rdp_simyy(rdp,simyy) $ [p_rdBudget(runr,SIMYY,rdMeasure,rdSpender,rdPlanSpend) NE NA],
        p_rdBudget(runr,simyy,rdMeasure,rdSpender,rdPlanSpend));
```

Departures from CAPRI: none (no NA in the data).

<a id="e3"></a>
## p_rdSpendingPeriod (l. 73-74)

CAPRI-MOD: `capri_mod/policy/equations/extend_rd_baseline.py`, `p_rdSpendingPeriod_nobs`: p_rdSpendingPeriod(runr, rdp, rdMeasure, rdSpender, "spend", "nobs"): the number of the programme's years with a spend above 0.

```gams
p_rdSpendingPeriod(runr,rdp,rdMeasure,rdSpender,"spend","nobs")
    = SUM(rdp_simyy(rdp,simyy) $ [p_rdBudget(runr,SIMYY,rdMeasure,rdSpender,"spend") GT 0], 1);
```

Departures from CAPRI: none.

<a id="e4"></a>
## p_rdSpendingPeriod (l. 87-90)

CAPRI-MOD: `capri_mod/policy/equations/extend_rd_baseline.py`, `p_rdSpendingPeriod_weight`: p_rdSpendingPeriod(srnuts2_ext, "RDP 2007-2013", rdMeasure, "rdSpendPublic", "spend", "weight") by rule 1: the NUTS 2 region's share of its member state's spend (the caller keeps a member state's spend above 0); None where the region has no spend.

```gams
p_rdSpendingPeriod(srnuts2_ext,"RDP 2007-2013",rdMeasure,"rdSpendPublic","spend","weight")
    $ [SUM(nuts0 $ map_rr(nuts0,srnuts2_ext), p_rdSpendingPeriod(nuts0,"RDP 2007-2013",rdMeasure,"rdSpendPublic","spend","abs")) gt 0]
    = p_rdSpendingPeriod(srnuts2_ext,"RDP 2007-2013",rdMeasure,"rdSpendPublic","spend","abs")
    / SUM(nuts0 $ map_rr(nuts0,srnuts2_ext), p_rdSpendingPeriod(nuts0,"RDP 2007-2013",rdMeasure,"rdSpendPublic","spend","abs"));
```

Departures from CAPRI: none.

<a id="e5"></a>
## LOOP (l. 112-131)

CAPRI-MOD: `capri_mod/policy/equations/extend_rd_baseline.py`, `p_rdSpendingPeriod_weight_shock`: p_rdSpendingPeriod(srnuts2_ext, "RDP 2007-2013", rdMeasure, "rdSpendPublic", "spend", "weight") of a region without one, by rule 3 (the region's share of its member state's 2000-2006 spend on the measure's policy shock, spend_old and spend_old_MS GAMS's sums over the shock's old measures) where the member state has such spend, else by rule 4 (CAPRI's key for new measures, p_rdNewMeasuresRegDist); None where neither gives one.

```gams
LOOP((nuts0,rdShocks),

*   3)  In proportion to observed spending on the rdShock to which the measure belongs, in old RDP
    p_rdSpendingPeriod(srnuts2_ext,"RDP 2007-2013",rdMeasure,"rdSpendPublic","spend","weight")
    $ [(NOT p_rdSpendingPeriod(srnuts2_ext,"RDP 2007-2013",rdMeasure,"rdSpendPublic","spend","weight"))
        AND SUM(rdShocks_RDP_rdMeasure(rdShocks,"RDP 2000-2006",rdMeasure1), p_rdSpendingPeriod(nuts0,"RDP 2000-2006",rdMeasure1,"rdSpendPublic","spend","abs"))
        AND map_rr(nuts0,srnuts2_ext)
        AND rdShocks_RDP_rdMeasure(rdShocks,"RDP 2000-2006",rdMeasure)]
    = SUM(rdShocks_RDP_rdMeasure(rdShocks,"RDP 2000-2006",rdMeasure1), p_rdSpendingPeriod(srnuts2_ext,"RDP 2000-2006",rdMeasure1,"rdSpendPublic","spend","abs"))
    / SUM(rdShocks_RDP_rdMeasure(rdShocks,"RDP 2000-2006",rdMeasure1), p_rdSpendingPeriod(nuts0,"RDP 2000-2006",rdMeasure1,"rdSpendPublic","spend","abs"));


*   4)  In proportion to the relative size of the key receipient industry in the SAM baseline.
*       That info is stored in GDX, but there should be a better way to get it from the SAM.
    p_rdSpendingPeriod(srnuts2_ext,"RDP 2007-2013",rdMeasure,"rdSpendPublic","spend","weight")
    $ [(NOT p_rdSpendingPeriod(srnuts2_ext,"RDP 2007-2013",rdMeasure,"rdSpendPublic","spend","weight"))
        AND map_rr(nuts0,srnuts2_ext)
        AND rdShocks_RDP_rdMeasure(rdShocks,"RDP 2000-2006",rdMeasure)]
    = p_rdNewMeasuresRegDist(srnuts2_ext,rdShocks);
);
```

Departures from CAPRI: a member state's 2000-2006 spend written EPS with a region's above it stops (CAPRI's EPS / EPS; not in the data). The caller skips the regions with a weight (EPS is one).

<a id="e6"></a>
## LOOP (l. 134-136)

CAPRI-MOD: `capri_mod/policy/equations/extend_rd_baseline.py`, `p_rdSpendingPeriod_weight_sum`: p_rdSpendingPeriod(r, "RDP 2007-2013", rdMeasure, "rdSpendPublic", "spend", "weight") of a member state (or a NUTS 1 region without its own, l. 189-191 and 237-239): the sum of its NUTS 2 regions' weights (GAMS's sum with EPS terms; None for no record).

```gams
LOOP(nuts0,
    p_rdSpendingPeriod(nuts0,"RDP 2007-2013",rdMeasure,"rdSpendPublic","spend","weight")
        = SUM(srnuts2_ext $ map_rr(nuts0,srnuts2_ext), p_rdSpendingPeriod(srnuts2_ext,"RDP 2007-2013",rdMeasure,"rdSpendPublic","spend","weight"));
```

Departures from CAPRI: none.

<a id="e7"></a>
## p_rdSpendingPeriod (l. 138-142)

CAPRI-MOD: `capri_mod/policy/equations/extend_rd_baseline.py`, `p_rdSpendingPeriod_weight_scaled`: p_rdSpendingPeriod(srnuts2_ext, "RDP 2007-2013", rdMeasure, "rdSpendPublic", "spend", "weight") rescaled by its member state's sum to sum to one (the caller skips a sum written EPS).

```gams
p_rdSpendingPeriod(srnuts2_ext,"RDP 2007-2013",rdMeasure,"rdSpendPublic","spend","weight")
    $ [map_rr(nuts0,srnuts2_ext)
       AND p_rdSpendingPeriod(nuts0,"RDP 2007-2013",rdMeasure,"rdSpendPublic","spend","weight")]
    =  p_rdSpendingPeriod(srnuts2_ext,"RDP 2007-2013",rdMeasure,"rdSpendPublic","spend","weight")
    /  p_rdSpendingPeriod(nuts0,"RDP 2007-2013",rdMeasure,"rdSpendPublic","spend","weight");
```

Departures from CAPRI: none.

<a id="e8"></a>
## p_rdSpendingPeriod (l. 155-157)

CAPRI-MOD: `capri_mod/policy/equations/extend_rd_baseline.py`, `p_rdSpendingPeriod_rest`: p_rdSpendingPeriod(r, "RDP 2007-2013", rdMeasure, rdSpender, "spend", "rest"): the planned money not spent in 2007-2013 (at least 0), of a NUTS 2 region, a NUTS 1 region (l. 184-186) or a member state (l. 233-235).

```gams
p_rdSpendingPeriod(srnuts2_ext,"RDP 2007-2013",rdMeasure,rdSpender,"spend","rest")
    = MAX[0, p_rdSpendingPeriod(srnuts2_ext,"RDP 2007-2013",rdMeasure,rdSpender,"plan","abs")
            -p_rdSpendingPeriod(srnuts2_ext,"RDP 2007-2013",rdMeasure,rdSpender,"spend","abs")];
```

Departures from CAPRI: none.

<a id="e9"></a>
## p_rdBudget (l. 162-169)

CAPRI-MOD: `capri_mod/policy/equations/extend_rd_baseline.py`, `p_rdBudget_spend`: p_rdBudget(srnuts2_ext, SIMYYY, rdMeasure, rdSpender, "spend") of a 2007-2013 year without spend in a NUTS 2 region with a weight, a rest and fewer years with spend than the programme's: its rest over its years without spend (the caller's conditions; n_years the programme's, CAPRI's 7).

```gams
p_rdBudget(srnuts2_ext,SIMYYY,rdMeasure,rdSpender,"spend")
    $ [     (p_rdBudget(srnuts2_ext,SIMYYY,rdMeasure,rdSpender,"spend") EQ 0)
        AND (p_rdSpendingPeriod(srnuts2_ext,"RDP 2007-2013",rdMeasure,"rdSpendPublic","spend","weight"))
        AND (p_rdSpendingPeriod(srnuts2_ext,"RDP 2007-2013",rdMeasure,rdSpender,"spend","rest"))
        AND (p_rdSpendingPeriod(srnuts2_ext,"RDP 2007-2013",rdMeasure,"rdSpendPublic","spend","nobs") LT 7)]

    = p_rdSpendingPeriod(srnuts2_ext,"RDP 2007-2013",rdMeasure,rdSpender,"spend","rest")
    / (7-p_rdSpendingPeriod(srnuts2_ext,"RDP 2007-2013",rdMeasure,"rdSpendPublic","spend","nobs"));
```

Departures from CAPRI: none (the programme's number of years from the data, 7).

<a id="e10"></a>
## p_rdBudget (l. 199-214)

CAPRI-MOD: `capri_mod/policy/equations/extend_rd_baseline.py`, `p_rdBudget_spend_from_above`: p_rdBudget(srnuts2_ext, SIMYYY, rdMeasure, rdSpender, "spend") of a 2007-2013 year without spend, from its NUTS 1 region's rest (or its member state's, l. 247-257): the rest x the region's weight / the weight above / its years without spend (the caller's conditions: the region's weight above EPS, a rest, the region's, or for a member state the member state's, years with spend fewer than the programme's).

```gams
    p_rdBudget(srnuts2_ext,SIMYYY,rdMeasure,rdSpender,"spend")
        $ [(p_rdBudget(srnuts2_ext,SIMYYY,rdMeasure,rdSpender,"spend") EQ 0)
            AND map_rr(runr,srnuts2_ext)
            AND (p_rdSpendingPeriod(srnuts2_ext,"RDP 2007-2013",rdMeasure,"rdSpendPublic","spend","weight") gt eps)
            AND  p_rdSpendingPeriod(runr,"RDP 2007-2013",rdMeasure,rdSpender,"spend","rest")
            AND (7 GT p_rdSpendingPeriod(srnuts2_ext,"RDP 2007-2013",rdMeasure,"rdSpendPublic","spend","nobs"))]
        =
*         ... budget left to spend
          p_rdSpendingPeriod(runr,"RDP 2007-2013",rdMeasure,rdSpender,"spend","rest")

*         ... times region's share in current nuts 1
        * p_rdSpendingPeriod(srnuts2_ext,"RDP 2007-2013",rdMeasure,"rdSpendPublic","spend","weight")
        / p_rdSpendingPeriod(runr,"RDP 2007-2013",rdMeasure,"rdSpendPublic","spend","weight")

*         ... divided by number of years without spend in region in period
        / (7-p_rdSpendingPeriod(srnuts2_ext,"RDP 2007-2013",rdMeasure,"rdSpendPublic","spend","nobs"));
```

In CAPRI-MOD's notation: S = R w / W / (7 - n). Departures from CAPRI: the member state's form (l. 254-257, R / (7 - n) x w / W) computed in the NUTS 1 order (the same value up to rounding).

Departures from CAPRI: the member state's form (l. 254-257, R / (7 - n) x w / W) computed in the NUTS 1 order (the same value up to rounding).

<a id="e11"></a>
## p_rdSpendingPeriod (l. 275-282)

CAPRI-MOD: `capri_mod/policy/equations/extend_rd_baseline.py`, `p_rdSpendingPeriod_ave`: p_rdSpendingPeriod(runr, rdp, rdMeasure, rdSpender, "spend", "ave"): a NUTS 2 region's average spend of 2007-2013 (spend_total GAMS's sum of its years' spend), which every year after 2013 up to the year after the target year takes (l. 281-282); EPS where the sum is EPS, None where there is none.

```gams
p_rdSpendingPeriod(runr,rdp,rdMeasure,rdSpender,"spend","ave")
    = SUM(simyy $ rdp_simyy(rdp,simyy), p_rdBudget(runr,simyy,rdMeasure,rdSpender,"spend"))
    / SUM(simyy $ rdp_simyy(rdp,simyy), 1);


*   KEY STATEMENT! Assume average spending in 2007-2013 period applies in next period as well.
simyyy(simyy) = YES $ [(calyea(simyy) GT 2013) AND (calyea(simyy) LE (%targetYear%+1))];
p_rdBudget(runr,simyyy,rdMeasure,rdSpender,"spend") = p_rdSpendingPeriod(runr,"RDP 2007-2013",rdMeasure,rdSpender,"spend","ave");
```

Departures from CAPRI: none (2007-2013's average only, the one the step uses).
