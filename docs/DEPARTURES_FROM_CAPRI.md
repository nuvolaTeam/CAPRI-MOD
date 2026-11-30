# Departures from CAPRI's settings

The project lead's rule (23 October 2026): **follow CAPRI, except where CAPRI's code is in error, and describe every
difference.** This file lists the settings whose default in `capri_mod/settings/defaults.toml` is not CAPRI star 3.0's.
It covers settings only. Method choices registered elsewhere (KNOWN_ISSUES, MITIGATION_IN_SUPPLY, NLP_PORT_DESIGN)
are not repeated here.
The complete list of departures and of CAPRI code errors, settings or not, is docs/CAPRI_DEPARTURES_REGISTER.md.

Two kinds of entry:

- **CAPRI-ERROR-FIX:** CAPRI's code is kept apart on purpose, because its effect contradicts CAPRI's own data or its other
  equations. The setting can reproduce CAPRI as coded.
- **DEPARTURE (to be removed):** the default differs from CAPRI's for a practical reason recorded at the time. The
  project lead decided on 23 October 2026 that each one goes to CAPRI's setting. They change one at a time, with a
  full Farm-to-Fork run after each.

## CAPRI-ERROR-FIX

### `environment.ad_dairy_ch4 = "fix"` (CAPRI as coded: `"capri"`)

**What CAPRI's code does.** Anaerobic digestion (AD_AnCh) on dairy cows' manure has no CH4 effect. The dairy macro
`MC_GHG_Miti_DCow` needs the factor `p_ghgMiti(MS,DCOL,"NOC","CH4MAN_3k","QEmitt")`. `ad_data_and_cali.gms` l. 588
sets every GainsTech's CH4MAN_3k entry to zero, NOC included.

**Evidence.**
- DE110000 DCOL CH4MAN per head: 54.709 at the ini run (share 0.054) and 53.922 at the max run (0.739). The
  non-dairy logic predicts ×0.575.
- CAPRI's own report (`reports/miti_report.gms` l. 1084-1100) still shows a dairy CH4 reduction, from a closed
  formula.

**What capri-mod does.** It applies CAPRI's CH4 factor to dairy cows as it does to the other animals. This was the
project lead's decision of 20 October 2026; details are in docs/dev/AD_SPEC.md.

### `environment.ammapp_sign = "consistent"` (CAPRI as coded: `"capri"`)

**What CAPRI's code does.** It adds the low-emission application options' leaching effect in LEACHN_
(`+ v_ammoAppLeaAgg`, supply_model.gms l. 3413). Yet it subtracts the same options' runoff effect in RUNSURFN_, and
the fertiliser options' leaching effects in LEACHN_.

**Why that looks wrong.** The literature table gives reductions, with positive meaning less loss
(`prep_data_LitRev.gms` p_reducGains; LNA_low liquid: NH3 0.51, RunSurf −0.24, Leach −0.24). These are copied
unchanged to `no3mlea` (ammo_tech.gms l. 2293). With the "+", low-emission application lowers the leaching share
where CAPRI's data say it raises it.

**What capri-mod does.** It subtracts the effect, consistently with RUNSURFN_. This was the project lead's decision
of 20 October 2026; details are in capri_mod/supply/equations/supply_model/n_flow.py (LEACHN_B1).

**Scope of the effect.** The base is calibrated to CAPRI's realised leaching share either way, so the sign acts only
through changes in the options' adoption.

### `captrd.short_series_grid_as_coded = false` (CAPRI as coded: `true`) — CAPTRD-MOD, Step 1

**What CAPRI's code does.** CAPTRD's trend fit `x = a + b·t^c` searches 30 values of c. For a series with 3 or 4
observations it fixes c = 1, and with 1 or 2 it sets b = 0. Only the first grid point is computed, and the code
states that "only C1 entry is relevant" (`captrd/estimate_trends.gms` l. 158). The other 29 points are set to zero
(l. 160), and the minimum of the weighted error sum of squares is then taken over all 30 points (l. 166). A GAMS
`SMIN` counts the zeroed entries, so the minimum is 0 and the second grid point is chosen, with a = b = c = 0. This
happens unless the first point fits exactly.

**Evidence.** CAPRI's own CAPTRD results, `results_1770.gdx` (base 2017, uploaded 23 October 2026), have 93 series
with 2–4 observations.
- 92 of them have Step1 = 0 in every year.
- With 3–4 observations, wR2 = 0, so the support is the base value and the trend is ignored.
- With 2 observations, wR2 = 1 (wVar is not defined), so the support is 0.001 × base. Examples:
  - CS FEDM OCER: support 0.077 against a base of 77.4, and a 2030 result of 4.4;
  - AL LOSF ROOF: support 0.0047 against a base of 4.72.
- The one exception (BA NTRD DDGS) was not traced.

The same port reproduces CAPRI's Step 1 for 99.78% of the 96,478 comparable series, so this is the code as it runs,
not a porting artefact (test `capri_mod/pipeline/tests/test_captrd_step1.py::test_parity_with_captrd_step1`).

**What capri-mod does.** It takes the minimum over the first grid point only, as CAPRI's comment intends:
- 1–2 observations: a is the weighted mean and b = 0;
- 3–4 observations: a linear weighted fit.

This is the default under the rule of 23 October 2026 for corrections of CAPRI code errors, confirmed by the project
lead on 30 October 2026. `true` reproduces CAPRI for the parity runs.

**Scope.** 93 of about 100,000 estimated series, mostly minor positions (DDGS, losses, a few NUTS2 crops). The fix
changes their supports directly; other series can change only through the consistency equations of CAPTRD's Step 2.

### `captrd.variance_floor_squared = true` (CAPRI as coded: `false`) — CAPTRD-MOD, supports

**What CAPRI's code does.** The stored error variance of each series gets a floor: wVarErr = max(0.05 × |wAve|,
wVarErr) (`captrd/define_stats_and_supports.gms` l. 327-329). The floor is a level, while wVarErr is a variance.

**Evidence that it is an error.** wVarErr is a variance everywhere else in CAPRI's code:
- its definition is a weighted sum of squared residuals (l. 118-123);
- its fall-back for 1-2 observations is SQR(wAve) × 0.25 (l. 130);
- it is later used as a variance: sqrt(wVarErr) serves as a standard deviation (`define_eu_supports.gms` l. 693, 705).
The floor binds in 19.5% of the comparable series of CAPRI's own output (results_1770.gdx). Its weight depends on the
series' unit: a level of 100 gives a floor of 5, a level of 0.01 a floor of 0.0005.

**What capri-mod does.** The floor is (0.05 × |wAve|)², a 5% coefficient of variation. The intended form is not stated
in CAPRI's code; this reading keeps CAPRI's 5% and makes it a variance. `false` reproduces CAPRI.

**Scope.** No effect on results yet: the stored variance weights the penalty terms of CAPTRD's Steps 2-3, which are
not ported. Decided on 24 October 2026 under the rule for CAPRI code errors ("fix the still open").

### `captrd.zeros_as_missing = false` (CAPRI: `true`) — CAPTRD-MOD, Step 1 and statistics (register FIX-8)

**What CAPRI does.** GAMS stores no zeros, so CAPTRD reads a zero as a missing observation: every count and sum of
Step 1 runs over the years with a nonzero value. The converse also holds where CAPTRD sums or takes a maximum over a
set of years, because there a missing year counts as a value of 0:
- the base value of an activity's inputs and outputs is weighted by the activity's levels, and the sum of the levels
  runs over every base year, including years in which the input or output has no observation
  (`captrd/prep_data_for_estimation.gms` l. 263-264);
- BSY, the average of the three highest distinct yields of the last eight years, takes them over every year, so a
  missing year's 0 can be one of the three (l. 309-325).

**What capri-mod does.** An absent value (NaN) is missing and a recorded zero is an observation of 0 (step1.observed).
The weighted base value sums the levels of the years in which the series is observed; a series with no observed base
year gets no base value, as CAPRI's plain base value has none. BSY takes the yields of the observed years only.
`true` reproduces CAPRI. The decision is the project lead's (CAPTRD_MOD.md §8.3; 30 October 2026).

**Scope.** On CAPREG's series as GAMS writes them the fix changes nothing measurable so far.
- **No true zeros in the input.** The series hold no recorded zeros. Their only EPS records (45,132 over the 35
  country files) are set-aside rates and sugar quotas, which CAPTRD sets from its policy data and does not fit trends
  to.
- **The two statistics where missing years enter.** They are the same under both settings for Denmark and Ireland
  (30 October 2026). Other countries are to be checked with the all-country statistics run.
- **When the fix acts.** Once the data layer passes true zeros: the raw sources mark a zero apart from a missing
  value (CAPTRD_MOD.md §6).

### `captrd.nuts2_column_filter_as_coded = false` (CAPRI as coded: `true`) — CAPTRD-MOD, data preparation (register FIX-9)

**What CAPRI's code does.** captrd.gms l. 872-876 is meant to delete, for the NUTS 2 regions that are not countries,
the years of every column other than the activities, land uses, GROF and ARTO. Its condition
NOT SUM(SAMEAS(MS,NT2),1) leaves NT2 uncontrolled: the sum runs over the countries and the NUTS 2 regions together and
counts the 14 countries that are their own NUTS 2 region. The condition is therefore false everywhere and the
statement deletes nothing. The two statements that follow it (l. 878-880) control the region correctly.

**What capri-mod does.** The condition is applied per region. The kept columns are those of CAPTRD's own NUTS 2
estimation (estimate_nuts2.gms l. 33-41): the activities, the groups GRPC, the land uses, GROF, LU, UAAR, ARTO and
LOSF. The statement's own list lacks GRPC, LU and LOSF. Deleting them would contradict the NUTS 2 estimation, which
bounds LOSF from GROF (l. 276-285, 398) and uses its observations in the balances (equations.gms l. 503, 619-630).
`true` reproduces CAPRI. The decision is the project lead's (30 October 2026), with LOSF kept.

**Scope.** On Ireland, the fix deletes the NUTS 2 years of UVAG, EAAG, SEDF, INHA and QUTS: 69 series that CAPTRD
otherwise prepares for estimation. The NUTS 2 estimation does not estimate these columns, so its results should not
change. This is to be confirmed when CAPTRD's Steps 2-3 are ported.

### `supply.greendeal_inputs_keep_tech_change = true` (CAPRI as coded: `false`) — Green Deal input changes

**What CAPRI's code does.** A scenario's regional input change DATA(RS, "GROF", I, "percentageChange") enters the
input coefficients as TF_I = 1 + change when the global scenAugmentsTechChange is off, and as (1 + change) x the
input-saving progress (1 - 0.005 per year from the base year, 0.935 in 2030) when it is on
(`capmod/define_inputs.gms` l. 66-73). `organic_io.gms` l. 94 and `conventional_io.gms` l. 171 set it on;
`conventional_io.gms` l. 361 sets it off in the file's other branch. $setglobal acts at compile time, whatever the run
time if() selects, and l. 361 comes last, so the Green Deal runs compile with it off.

**Evidence that it is an error.** CAPRI's comments state the intent and call the off setting a mistake:
- "Note3: The global was set ==off in the runs of July 2023, presumably by oversight after testing." (`organic_io.gms`
  l. 98, `conventional_io.gms` l. 176 and l. 367);
- "The gdversion global variable was used in Catalyse to activate scenAugmentsTechChange==on ... This has been
  rendered default now" (`greendeal_scenarios.gms` l. 137-138).
With it off, plant protection and other inputs lose the 2017-2030 progress in every EU region with a Green Deal input
change: in 2030 their coefficients are 1/0.935 = 7% higher than intended, on top of the scenario's change.

**What capri-mod does.** (1 + change) x the progress. `false` reproduces CAPRI's code.

**Scope.** Farm-to-Fork runs with the organic or pesticide target. Decided on 24 October 2026 under the rule for CAPRI
code errors (findings S3 and S4 of the supply audit, ARCHITECTURE_REFACTOR.md section 5.2).

**Comparison runs.** The runs compared with CAPRI's own results take `false` (the project lead, 19 November 2026),
with FIX-6's setting: `--settings capri_mod/settings/capri_comparison.toml`. Measured on the full-EU 2030 Green Deal
run, both false against both true: EU producer prices' mean gap to CAPRI 1.6 -> 1.2 points, member states'
activities 5.2 -> 4.6 (Lithuania's and Finland's cereal areas close to CAPRI's).
The Farm-to-Fork runs compared with JRC121368 take the defaults (the project lead, 21 November 2026): JRC121368 was
produced with the CAPRI of 2020-21 and its own baseline, and whether that version had this error and FIX-6's cannot be
checked. The pair run after K192 still takes the comparison file for its Farm-to-Fork run, as the run at dev bb3b592
did, so that the change between the two is the code's only.

### `supply.organic_topup_at_fuel_cost = true` (CAPRI as coded: `false`) — organic other-input top-up

**What CAPRI's code does.** For each organic crop, `organic_io.gms` l. 111-115 adds EFUL x 2 x the crop's organic
target to the INPO coefficient (and SERI likewise, which has no activity rows in the 2017 data). An input coefficient is
valued at its own unit value (cost = coefficient x UVAG / 1000; the inputs of Belgian soft wheat sum to its TOIN, 1139
against 1140 EUR/ha), so the fuel quantity added to INPO is valued at INPO's unit value.

**Evidence that it is an error.** The comment above it (l. 107) gives the intent: "The top up assumes that costs for
EFUL+SERI would double, but the assignment occurs to INPO to have the effect on one position". The two unit values
differ by region: Belgium values EFUL at 472 and INPO at 1212 per 1000 units, France 1828 and 1208. Belgian soft
wheat's fuel costs 331 EUR/ha but its top-up as coded is 2 x 848 EUR/ha per unit of target (699.9 x 1212 / 1000).

**What capri-mod does.** The top-up is 2 x the target x the crop's fuel cost (EFUL x UVAG.EFUL / 1000), CAPRI's factor 2
kept. `false` reproduces CAPRI's code (plant_protection_cost.csv carries both values).

**Scope.** Farm-to-Fork runs with the organic target. Decided on 24 October 2026 under the rule for CAPRI code errors.

**Comparison runs.** `false`, with FIX-5's setting (the project lead, 19 November 2026;
`capri_mod/settings/capri_comparison.toml`, above).

## Switched to CAPRI's setting

### `supply.ghg_tax_form = "capri_rows"` (30 November 2026; register DEP-11)

With an emission tax the regional NLP prices CAPRI's GWP rows as expressions of its own variables, as CAPRI's supply
model prices v_CO2EquEmis (supply_model.gms l. 4717-4724; capri_mod/supply/regional_nlp/gwp_rows.py): GWPCH4ENT_, the
manure N rows on the loss cascade (GWPN2OMAN_, GWPN2OAPP_, GWPN2OGRA_, GWPN2OAMM_'s manure term) and GWPN2OLEA_. The
project lead's decision of 30 November 2026 ("do as capri"); until then each column's emission per unit at the
baseline solution (`"baseline_coefficients"`). The other items of GGWP keep that form until their rows are built
(register DEP-11). Without a tax nothing changes.

### `supply.fert_option_cal = "capri"` and `supply.fert_slope_with_saving = true` (30 November 2026; register DEP-2, DEP-30 for the fertiliser options, the legume share and the urea substitution)

The fertiliser options (precision farming, timing on mineral N and on applied manure, the inhibitors, variable-rate
application) take CAPRI's calibration: the linear term with the N saved at the member state's NITF price
(p_manureShadVal for manure; envind/ghgMiti.gms l. 1047-1086) and the curvature with the saving term (l. 1016-1050).
The project lead's decision of 30 November 2026, after the check against CAPRI's own 2030 reference
(res_greendeal_refpol_endotech_all_ini_21730.gdx): with CAPRI's form the 2030 baseline reproduces the reference's
shares in the probed regions (the inhibitor on mineral N in IT33, PT11, NL23, RO01, RO06; timing on applied manure in
NL41, RO02, RO06, ES13), where the former default (`"model_value"`, false) kept every share at 0 by construction. The
differences left are in KNOWN_ISSUES K233. As CAPRI's, the curvature is negative for some options (in CAPRI's
reference 144 of 1,741: variable-rate application 87, precision farming 57); with the former calibration that had
moved the baseline (K77, FR10 precision farming 0.44 in run r128), with CAPRI's linear term it did not in the probe
(FR10 at 0).

The same setting gives the legume share in temporary grassland and the urea substitution CAPRI's linear term (the
project lead's decision of 30 November 2026): the legume share's Subs0 plus p_fertCostGains (envind/leg_share.gms
l. 53-73, the N need it removes at the member state's mineral N price), the urea substitution's Subs0 with no term
added (ammo_tech.gms l. 3100-3107). The 2030 baseline in CAPRI's form (the Green Deal reference's technology settings, the 15 regions of the fertiliser options' second probe; scratchpad legurea/probe3.json): both options stay at 0 in every one of the 15, as under DEP-30's form. CAPRI's ini-run reference has the legume share at 1 in PT300000 (0 in the other 14), a difference; its urea substitution at MaxShare is not comparable, since CAPRI's ini calibration run sets the ammonia options' regional costParLin to 1e-10 (ammo_tech.gms l. 2825-2832; KNOWN_ISSUES K236).

### `supply.absent_activities_fixed = true` (23 October 2026)

An activity without a level at the calibration point has no variable in CAPRI. Since 23 October 2026 the bounds hold
it at zero, and the greening rules leave it out.

The departure had been kept because the NLP failed in Greek and Bulgarian regions. Once the literature elasticities
were removed it became urgent: zero-level activities entered freely, and the Farm-to-Fork run cycled (KNOWN_ISSUES
K69). Two inconsistencies caused the failures, and both are fixed:
- the crop-diversification index took the logarithm of fixed columns;
- the permanent-grassland rule applied to a grassland of 3.5e-11 kha.

Reference run r110 has CAPRI's setting as the default.

### `market.market_supply_nq = true` and the young-animal markets inside the market (24 October 2026; K75)

CAPRI's market supply functions (ProdNQ_, p_hessNQSupp measured by price shocks on the supply models,
supply/calibrate_supply.gms, recalibrated to the supply models every iteration, arm/simu_calibration_to_supply.gms)
and its young-animal markets inside the market model (yaniMarket_, arm/market_model.gms l. 1579-1603). Before, the
market anticipated the EU supply response with its own-price elasticities and the young-animal prices were updated
between market solves; the Farm-to-Fork runs then left a slow beef / calf price mode (calf price ratio still rising at
the 25th iteration, the stopping rule reached 1.5-2 points of beef price short of the fixed point). Remaining
differences: with CAPRI's EU trade blocks (`market.eu_blocks`, the default since 3 November 2026) the Hessian is
summed per block (`CAPRIModel._split_hessian`), and the young-animal markets clear inside the market per block (since
29 October 2026; until then they were updated between market solves with the blocks). Raw milk:
since 24 October 2026 (audit M5) each member state's raw milk follows its own milk
price inside the market, through the Hessian's member-state rows and columns.

### The supply audit's findings S5-S10 (24 October 2026; ARCHITECTURE_REFACTOR.md section 5.2)

All of the following are CAPRI's rules (their switches back to the previous model were removed on 27 October 2026,
with the other switches whose alternative was never run; docs/SETTINGS_INVENTORY.md):
- crop need follows yield as in fertned.gms, not the square root;
- input costs follow yields, as in define_inputs.gms;
- the grassland rule's calibration dual from prep_cal.gms;
- the options' cost charged on N purchases, as in GHG_Mit_Cost_;
- catch crops count on the ecoSetAside_ row.
- Idled histosols count on the landscape floor, and the diversification limit is lowered as in landscape.gms; these
  two have no switch.

### `outer_loop.max_outer_iter = 99` (25 November 2026; register DEP-1)

CAPRI's number of iterations of a scenario run, its GUI's %STEPS% 99 (gui/capri_gui_definition.xml l. 2891-2897).
From 28 October 2026 the cap was 60 (the project lead's choice then, to keep a run within its run time; CAPRI's stop
rule needed 30 iterations in the Green Deal 2030 scenario, r168, and 12 in Farm-to-Fork). Switched back by the project
lead's rule of 24 November 2026 (follow CAPRI). A run that stops by CAPRI's stop rule before iteration 60 is unchanged;
only a run that has not met it by then goes on, up to 99.

### `outer_loop.price_update = "capri"` (26 October 2026)

CAPRI's price forecast for every price passed to the supply models (EU signal, member-state milk, EU blocks, Norway,
young animals): the weighted average of the market's prices of the last steps, 0.55 / 0.30 / 0.15, from the 20th step
0.4 / 0.3 / 0.2 / 0.1 (capmod/define_stepWeights.gms, price_forecast.gms l. 376-397). Before: an adaptive step per
price, halved when its gap changed sign (K62: CAPRI's weights on the member-state milk prices cycled in a Green Deal
run, r73, 21 October 2026). With the K75 fix, CAPRI's forecast converges in Farm-to-Fork in 9 iterations (r140; the
adaptive step 12, r139) and in Green Deal 2030 in 13 (r142; adaptive 11, r141), to the same equilibrium (indicators
within 0.1 point, prices within 0.6). User's decision. `"adaptive"` stays as an option.

### `outer_loop.stop_rule = "capri"` (28 October 2026; K79)

CAPRI's stop rule (capmod/price_forecast.gms l. 96-371: the loop goes on while more than two items change by more than
0.05% between iterations), with the model's inner balances settled as well. Made the default on 27 October 2026 and set
back the same evening when the Green Deal 2030 run (r165) did not stop by iteration 20; it was stopped by hand there, before its two-hour
limit (r168 too had 14 rows above 0.05% at iteration 20). The same scenario stops by CAPRI's rule after 30 iterations
(r168, 1 h 36 min including the 38 min of its Hessian's measurement), Farm-to-Fork after 12 (r164); EU indicators within 0.4 points of the model's
rule (r166). The model's rule stays as `"capri-mod"`.

### `supply.fodder_at_shadow_price` removed (26 October 2026, with the conic form)

The setting priced home-grown fodder at its fodder-balance dual in the ration chosen OUTSIDE the supply models, the
path used before rations were chosen inside them (K42). Since then it acted on nothing. In the regional models in
CAPRI's form, home-grown fodder carries no purchase price and enters through its balance SUPBAL_, an equality with the
feed use (capri_regional_nlp.py QUADRF_ and the fodder rows), so its value is that equality's dual, as in CAPRI. The
setting, its ratio bounds and damping, and the outside ration solve were removed with the conic form.

### The non-EU market supply functions (29 October 2026; K54-3, step D; setting `market.noneu_supply_nq`, retired 23 November 2026)

The non-EU market regions' supply as CAPRI's market supply functions (arm/market_model.gms ProdNQ_: p_hessNQSupp at
the 2030 calibration point with its cross-price terms and raw milk's, tools/build/build_noneu_market_supply_nq.py);
before, one own-price constant elasticity per region and product (CAPRI's p_elasSupp of 2017).

### The feed bulks inside the market (29 October 2026; audit M4, batch 6; setting `market.feed_bulk_in_market`, retired 23 November 2026)

CAPRI's feed bulk demand inside the market (feedBlk_): the member states' bulks respond to the prices within a market
solve, from the supply models' bulks at the prices they saw, with the elasticities measured on the supply models (the
market supply Hessian's FEEDBLK rows); before, fixed within a solve. Same fixed point, another path.

### The non-EU feed demand (29 October 2026; audit M3, batch 6; setting `market.noneu_feed_nq`, retired 23 November 2026)

CAPRI's non-EU feed demand FeedNQ_ with the feed energy balance FeedBal_ (arm/market_model.gms l. 1018-1048), the
feed conversion factors of arm/feed_conv.gms and the calorie contents of nutrient_cont_usda; before, constant
elasticities p_ElasFeed per trade region (the former departure row "non-EU feed demand, M3").

### `market.eu_blocks = true` (3 November 2026; DEP-3 removed; the market's move onto CAPRI's regions)

The EU is CAPRI's two market regions, A_EU_WEST and A_EU_EAST (aggregation/defaultA.agg, RMEU_to_RM), with their own
prices, Armington nests and the trade between them; "EU27" stays in the reports as their sum. Built as an option on 18
October 2026 (Farm-to-Fork deviation 4.22 -> 4.65 when first tried); the market supply Hessian per block and the
young-animal markets inside the market per block since 29 October 2026. Mini-EU Farm-to-Fork, two blocks against one
EU on the same code: both converged in 6 iterations, EU indicators within 0.4 points.

### Norway's raw milk in the market (29 October 2026; step F, batch 8; setting `market.sup_milk_in_market`, retired 23 November 2026)

Norway's raw milk (RMSSUP) stays in the market as CAPRI's ProdNQ_ MILK, re-anchored to its supply models' milk
(arm/simu_calibration_to_supply.gms l. 198-201, 423-427: v_prodQuant MILK at the models' level with bounds 0.1 to
10 x): the milk delivered moves with Norway's dairy-block milk price and the other prices (the market supply
Hessian's MILK row), the products with the milk price (its MILK column). Before, fixed at the supply models' milk
within a market solve, on a reading of ProdNQ_'s NOTE2 that is about milk support, not quantity. The products take
the dairy block's milk price of the previous evaluation (the block solves after them): the same at a converged market
solve.

### Ported to CAPRI's form (14 November 2026; the Green Deal gap analysis, KNOWN_ISSUES K152-K154)

- The animals' ammonia options at their initial shares: CAPRI's ghgTechAmmEndog, 0 in its capmod runs, as the
  endogenous-technology setting `endotech.ghgTechAmmEndog` (0; 1 in the JRC121368 reference, whose report shows the
  options adopted). Until then the model had them as choices under any N incentive.
- The mineral N's losses in NUTNED_ as CAPRI's variables (GASTOTNETF_, RUNTOTNETF_, GASRUNTOTNETF_ with the fertiliser
  options and winter cover); the inner model's residue factor in its first-order conditions as CAPRI writes it.
  Until then the base efficiency was kept. No setting: CAPRI's form only.
- The 2030 base mineral N per crop from CAPRI's 2030 reference (the setting `environment.base_mineral_n`, whose
  "capri2017" kept CAPRI's 2017 NMIN on the 2030 levels, the former base, retired 23 November 2026).

### The purchased feed bulks' prices as CAPRI's, with our view that its 2030 level is an artefact (23 November 2026; DEP-14, KNOWN_ISSUES K197)

The project lead's decision: follow CAPRI, and record where we think CAPRI is wrong. No setting: CAPRI's form only.

- **What CAPRI does.** Its supply models price the five purchased bulks at the member state's unit value (supply_model.gms
  LINEAR_ l. 4641-4643). Its trend has no bulk prices, so the 2030 baseline keeps the base year's
  (capmod/load_base_data_and_trends.gms l. 693). In a simulation, arm/set_prices.gms (l. 376-412) moves that price by
  the Laspeyres index of the bulk's market ingredients' Armington prices, times the share of the bulk's feed they cover.
- **What the model does now.** The same: the 2030 baseline's bulk prices are CAPRI's 2030 unit values (in every EU
  member state its 2017 ones, 0.783 in the model's 2017 money), and a scenario moves them with that Laspeyres index
  (projection/prices.py ration_bulk_price_index; market/equations/set_prices.py; MarketModule.feed_bulk_uvag_ratio).
  Until then the baseline took a CES of the products' 2030 member-state unit values, and a scenario the market's
  feedBlkPrice_ CES.
- **Why we think CAPRI's 2030 level is wrong.** Between 2017 and 2030 the bulks' ingredients' prices rise with CAPRI's
  projections (cereals, oilcakes, dairy products: about 28% in nominal terms, near 0% in real terms), while the bulks'
  own prices stay at their nominal 2017 value. So in CAPRI's 2030 baseline a bulk of cereals costs 22% less in real
  terms than in 2017, while each cereal in it costs about the same. CAPRI's own comment at set_prices.gms l. 382-387
  treats the bulk price as following its ingredients. In our reading the frozen level comes from the trend step having
  no bulk prices, not from an intended projection.
- **What would change it.** A trend for the bulks' prices (CAPTRD), or the 2030 level from the ingredients as the model
  had it. That would be a CAPRI-ERROR-FIX setting; it is not built.
- **A report difference.** CAPRI's results report FENE's price as moving with FCER's (reports/sol_simy.gms l. 764-768,
  after the solve). The supply models solved with set_prices.gms's FENE, which the model ports.

### Settings of older forms retired (23 November 2026; the project lead's decision)

Nine settings whose other value only reproduced an earlier form of the model were removed with that form's code; the
model keeps CAPRI's form each chose: `market.noneu_supply_nq`, `market.noneu_land_market` (CAPRI's land block outside
the EU, since 4 November 2026), `market.feed_bulk_in_market`, `market.noneu_feed_nq`, `market.sup_milk_in_market`,
`market.trq_joint` (the tariff-rate quotas solved with the prices in the default solve, since 5 November 2026; the
Newton-Krylov solve keeps its own sequential form), `outer_loop.manure_pool_solver` (the pool market as CAPRI's NLP,
its convex QP form now the tests' cross-check), `supply.fert_option_cal_relsubs0` (DEP-30's calibration with CAPRI's
relSubs0 x costParLin, K196) and `environment.base_mineral_n`. A settings file that still names one stops the run
(unknown setting).

### `supply.use_cattle_member_splits = true` (17 November 2026; K65, register DEP-4)

CAPRI optimises the replacement heifers (HEIR) and the four calf activities (CAMF, CAFF, CAMR, CAFR) on their own and
clears young animals per sex (INPANI_). The model had them off since 22 October 2026 because the Farm-to-Fork run
did not converge with them. On 17 November 2026 the full-EU Farm-to-Fork run with them converged in 14 iterations,
every regional solve optimal; the mini-EU Farm-to-Fork at the same commit gives every compare_runs.py indicator within
0.1 point of the pooled form. `false` keeps the pooled young-animal markets, to compare.

## Switches of CAPRI's policy files (28 October 2026)

CAPRI's scenario files set a few market-loop switches of their own. Two were found in its Green Deal scenarios
(pol_input/greendeal/greendeal_scenarios.gms):

- **Slower price smoothing for problem products** (`p_stepWgtSpecial(ms, product, "srt")`, define_stepWeights.gms
  l. 41-50, price_forecast.gms l. 384-386): for the products listed, the price passed to the supply models averages
  the baseline price and every step's market price, step j of k weighted max(0, 1 - srt (k + 1 - j)), instead of the
  last three or four steps. The Green Deal file lists none (its one entry, Malta's milk at 0.15, is commented out).
  capri-mod: `outer_loop.capri_step_special` (entries [member state, product, srt]; empty by default, as CAPRI's Green
  Deal runs). As in CAPRI the smoothed price is the one passed to that member state's supply models: CAPRI's member-state
  producer price is its block's market price times a fixed margin (arm/market_model.gms PPri_, price transmission
  elasticity one), as here, and CAPRI smooths what it hands to the member state's models; here those models get the
  smoothed price as a departure from the price the rest of the market sees (raw milk: the member state's own price).
- **Negative raw milk producer prices** (`negProdPriceAllowed(rms, "MILK")` and `negProdPriceAllowedFromStart(rmssup,
  "MILK")` for every market region, greendeal_scenarios.gms l. 66-67; arm/set_start_val.gms l. 565, widen_bounds.gms
  l. 452-457): the Green Deal runs let the milk price go below zero (lower bound -max(100, price)). Without the switch
  CAPRI's lower bound on a producer price (0.1 x the price) is lowered tenfold each time it binds but stays positive.
  capri-mod as CAPRI since 28 October 2026: `PolicyScenario.negative_milk_price`, set by the Green Deal group
  (greendeal_scenario, so Farm-to-Fork and Green Deal 2030 too); without it a member state's raw milk price is held at
  1e-7 of its base (MarketModule.MILK_PRICE_FLOOR), its fat and protein prices still clearing, and the member state is
  recorded (metadata "milk_price_floor", a warning) as its milk market does not clear there. Before, the price had no
  lower bound in any scenario; never active (lowest member-state raw milk price at the end of r163 Farm-to-Fork 1.10 of
  base, r166 Green Deal 1.05).

## CAPTRD-MOD: the solver (IPOPT in place of CONOPT; 12-13 November 2026)

CAPTRD solves m_trendMS and m_trendNT2 with CONOPT, an active-set method. The port solves them with IPOPT, an
interior-point method. Where the optimum is unique, both reach it: Denmark 2030's Solve1 gives 0.51391 against CAPTRD's
0.51385, France 2030's regions 188.02 against 188.34. The departures below are where the two solvers' behaviour
differs, and each is meant to reproduce CONOPT's (CAPTRD_MOD.md §12.6, §12.9):

- **Binding bounds** (`captrd.nlp_at_bound_tol`, `captrd.nlp_marginal_tol`). A bound counts as reached within a
  tolerance, and its multiplier must exceed a threshold. CONOPT's active set is exact.
- **The infeasible point** (`captrd.nlp_infeasible_marginals = "slp"`, the project lead's decision). CAPTRD's retry
  rules read CONOPT's phase-1 marginals. The port repeats CONOPT's phase 1 as a sequential LP from the solve's start,
  with HiGHS's dual simplex, and reads the marginals at a simplex vertex. When that point is feasible but IPOPT cannot
  optimise from it, the try uses IPOPT's least-infeasibility point instead. On the 2030 member states, 94.6% of
  positions are within 2% of CAPTRD's step3, against 92.5% with the IPOPT phase 1.
- **The positions outside the objective** (`captrd.nlp_tie_break = true`, the project lead's decision, option C).
  After a feasible member-state solve, they are moved to the optimum nearest the start. CONOPT leaves them there, while
  IPOPT drives them to the middle of their bounds (Denmark 2030's olive oil trade: 5e8 before, 1.11 after, CAPTRD
  1.11). The objective is unchanged.
- **Positions in no equation and not in the objective** are held at their start. GAMS does not generate them.

## Separable NLPs: the form handed to the solver (27 November 2026)

**The view (adopted by the project lead, 27 November 2026).** Some of CAPRI's NLPs gather many independent blocks
into one solve. CAPRI's joint form is a way of handing the problem to the solver, not part of the model. Where the
blocks share no variable and no equation, and the objective is a sum over them, the joint problem and the set of the
blocks' problems are the same mathematical problem: they have the same solutions. CAPRI probably writes such problems
jointly because that is natural in GAMS with CONOPT; that is an interpretation, not documented by CAPRI.

**Why it matters here.** CONOPT, a feasible-path active-set method, copes with the joint form. The solvers this
project uses may not. IPOPT, an interior-point method, has one barrier parameter and one line search for the whole
problem, so one difficult block can stall all the others. That is a reading of the algorithms, but the measurements
below show it.

**Where it applies: the pesticide module's calibration and its test** (supply/cal_pesti.gms; register DEP-59,
DEP-60).
- **The calibration, m_pestiCaliPower.** Each cell (region, crop, aggregate, technology) has its own five variables
  and three equations. CAPRI solves a region's cells together at each pass of its loop, then all regions together.
- **The test, m_pestiTest.** As an NLP it separates by crop and technology (the yield factor is a variable with its
  own equation); once that equation is substituted (the yield factor is linear in the aggregates' damages, the
  objective linear in the yield factor and the pesticides' cost) it separates by cell, each cell a problem in one
  application. CAPRI solves all regions as one NLP.
- **Measured** on Denmark and Austria (the comparison of solvers, 27 November 2026; the private trace
  plans/SOLVER_BAKEOFF_PESTICIDES.md):

  | Form | Calibration at 2017: cells within 1e-4 of CAPREG's terms | Test: yield factors within 1e-4 of 1 |
  |---|---|---|
  | Cell by cell, IPOPT (MUMPS), in CAPRI's loop | 708 of 713 | |
  | One NLP per crop-technology, IPOPT (MUMPS) | | 334 of 397 |
  | Cell by cell from the first-order condition (no solver) | | 397 of 397 |
  | CAPRI's joint form, CONOPT 4.39.3 (demo licence: Austria's test by region, its last calibration solve in chunks) | 706 of 713 | 397 of 397 |
  | CAPRI's joint form, IPOPT (MUMPS) | 229 of 713 | 150 of 397 |
  | CAPRI's joint form, IPOPT (SPRAL) | not finished in 50 minutes | 397 of 397 with CasADi's defaults; 151 with another SPRAL scaling or build |
  | CAPRI's joint form, Uno 0.4.17 (filtersqp; ipopt preset) | 398 of 713; 0 | 397 of 397 (at its iteration limit); 345 |
  | CAPRI's joint form, other solvers (IPOPT with ma57 or ma97, blockSQP, CasADi's SQP method) | 0 to 142 | 106 to 387 |

  The test's reference is its true optimum, checked on a grid and with a second solver (SciPy's SLSQP).
  GALAHAD's EXPO (its Python interface's general NLP solver, beta) did not finish Denmark's test: it evaluates
  outside the bounds, where the power has no value.
- **Decided (the project lead, 27 November 2026): block by block**, without CONOPT, which solves CAPRI's joint form
  but needs a licence. The calibration: CAPRI's loop with each cell its own NLP, solved by IPOPT (DEP-59). The test:
  each cell's optimum from its first-order condition, exact and without a solver (DEP-60); IPOPT on the test's
  blocks fails at the linear fall-back's kink (the 63 crop-technologies of the table, all at its iteration limit).
  Where a non-convex cell of the calibration has several local optima the solver's path decides which it reaches:
  of Denmark's 68 cells, CONOPT's joint solve reaches CAPREG's terms in two that IPOPT's cell solves miss, and the
  reverse in one.

## Beyond CAPRI: reports only (results unchanged)

### The run manifest (29 October 2026; the project lead's decision)

CAPRI records a run's settings (the GUI's batch file and the scenario's include files), not the state of the data it
read. A capri-mod run writes beside its result the git commit, branch and files changed from it, the software
versions, and every input file its own process read with its SHA-256 (`capri_mod/run_manifest.py`,
`OUT.manifest.json`), so two results can be traced to their exact inputs. Not recorded: files only a worker process
opens. Results unchanged.

### `outer_loop.drift_report_steps = 3` (28 October 2026; the project lead's decision)

CAPRI's stop rule (price_forecast.gms l. 345-371) counts rows (products, each at its largest change over the trade
blocks) and stops when two or fewer change by more than 0.05%. It can therefore stop while one or two products still
move one way, iteration after iteration: Farm-to-Fork r170 stopped with the tomato price rising 0.36% per iteration
(a market supply Hessian far more price-responsive than the supply models, CHANGELOG 28 October 2026), its supply
models' tomato output 6% below the market's. capri-mod keeps CAPRI's rule and reports, when the loop ends, the items of
the rule (trade-block prices, member-state production and feed, after the rule's filters) whose last n changes had one
sign, the last above 0.05%: their changes, the rate they shrink at and a rough estimate of the movement still to come
(metadata capri_stop drift; a warning when the loop stopped). It decides nothing; 0 turns it off.

## Beyond CAPRI: options (default CAPRI's)

### `market.solver = "newton_krylov"`, `"chain"`, `"ipopt"` (default `"fixed_point"`)

CAPRI solves its market model as one simultaneous system (CONOPT on arm/market_model.gms, exact derivatives). The
model's default market solve is a successive linearisation: each commodity's trade system solved exactly, the links
across commodities and blocks (processing, dairy blocks, feed, biofuels, young animals, the market supply functions)
taken up between steps. "newton_krylov" (capri_mod/market/market_nk.py) solves the same equations at once: Newton on
every price, the linear systems by GMRES with directional finite differences of the full model response, preconditioned
by the fixed point's own Jacobian (each commodity's trade system, exact from CasADi). The agreed design of step G (26
October 2026) wrote every block in CasADi for one exact sparse Jacobian; the project lead chose this lighter form on
29 October 2026: no block is rewritten, the derivatives across blocks are finite differences. Same equations and
stopping rule, so the same equilibrium; the path differs. The reason is robustness (K83: a fixed point diverges where
a simultaneous solve would not), not time: the market takes 6-29 s of a model iteration. Test: after a supply shock of
the full market both solves stop at the same prices (relative 1e-6). Default to change only after a full-run
comparison.

"chain" and "ipopt" (14 November 2026) solve the whole market as one system in CAPRI's form (capri_mod/market/
market_chain.py, docs/dev/MARKET_SYSTEM.md), with its exact sparse Jacobian from CasADi: "chain" is Newton's method
(MKL PARDISO), then a continuation on the quotas' sigmoid slope as CAPRI's trim_trqs.gms, then IPOPT with MUMPS;
"ipopt" is IPOPT alone. On seven supply shocks from the solved base the chain reached the fixed point's prices within
2.5e-8. The chain becomes the default with D2 (CAPRI's full list of non-EU supply countries; the project lead's
decision of 14 November 2026). D2 is the default since 24 November 2026; the switch of the solve waits for a full D2
Green Deal run with the chain against the fixed point's (the project lead, 24 November 2026), so the fixed point stays
the default until then.

### `market.hessian_method = "kkt"` (29 October 2026; the project lead's decision; default `"capri"`)

CAPRI measures the market supply functions' Hessian by re-solving every supply model at a 1% shock of each price
(supply/calibrate_supply.gms), 41 minutes of a Green Deal run here. With "kkt" each shocked regional solve is the
first-order step of the KKT conditions from the base solution (CapriRegionalNLP.kkt_step: the implicit function
theorem with the base's active set, solved in the active rows' null space); IPOPT only where a shock changes the
problem's structure. It is the exact derivative where CAPRI's is a 1% difference quotient: they differ where the
active set changes within the shock (a crop leaving its bound) and in second order. Test: activity levels within 2% of
the largest move of IPOPT's re-solves at 0.1% shocks (DE110000). Compared on the full Hessian on 24 November 2026
(the full EU, the 2030 Green Deal baseline): 2,748 s against CAPRI's method's 2,811 s; the entries above 1e-3 a median
4.4% apart, some cross-price entries of the cereals of opposite sign; the EU's own-price responses within 1-3% but
oats (-19%), pulses and rye (-13%). No gain in time, so the default stays "capri" (the project lead, 24 November 2026).

## DEPARTURE (to be removed)

| Setting | CAPRI star 3.0 | Default now | Why it differs (recorded at the time) | What switching needs |
|---|---|---|---|---|
| (no setting) the market's demand at the baseline | the market model and the supply models calibrated to the same baseline before the run (the market model in the baseline calibration, arm/market1.gms; the supply models to the same CAPTRD baseline); during a run only the market supply functions are recalibrated to the supply models (simu_calibration_to_supply.gms), the demand functions are not | in the baseline run, every iteration recalibrates the market's demand at the supply models' supply, prices at the reference (market/bilateral_solve.py _bilateral_calibrate: the EU's use rescaled to the supply models' herds and crush, the non-EU use of pooled products scaled within [0.2, 5]); scenarios inherit the calibration frozen at the converged baseline | the model's supply models do not reproduce CAPRI's market baseline exactly (their data and calibration differ from CAPRI's CAPTRD baseline), so without it the reference prices would not clear the baseline market; recorded 29 October 2026 (step F; the code comment had called it CAPRI's) | supply models that reproduce CAPRI's 2030 market baseline quantities at its prices, then the recalibration can be dropped and the baseline run checked against CAPRI's prices. **Done**: the recalibration removed 8 November 2026 (KNOWN_ISSUES K120), the raw milk pool's non-EU use factor 17 November 2026 (K165) |
| (no setting) irrigated shares of the water indicator (capri_mod/water, tools/build/build_irrigation_2017.py) | crop-specific irrigated areas per EU region from a highest-posterior-density fit to the FSS crop data (p_wdata_fss) and the regional irrigated area IRR2, survey gaps filled by trend estimates (water_database.gms l. 325-640) | the region's IRR2 irrigated area (latest survey up to 2017, the member state's where no regional value) on its irrigable crops: rice entirely, one share for the others; Ireland none (no share in CAPRI's data) | the FSS crop-specific irrigated areas and the CAPREG time series for the trends are not among our sources; 27 October 2026. The adding-up to IRR2 is kept from CAPRI's fit; CAPRI's own rule where crop data are missing (Turkey, Western Balkans) puts the IRR2 share on every crop without it, which leaves about a third of the FSS irrigated area out (7.0 against 11.2 Mha) | the FSS irrigated areas by crop (Eurostat ef_poirrig / ef_mp_irri, as CSV) and CAPRI's HPD fit; CAPRI's water module in supply (irrigated and rainfed activities) is a further step |
| (no setting) the UK, Turkey and the Western Balkans in the non-EU market supply functions | ProdNQ_'s land columns (the rents of TCRP, FRUN, FODFAL, CAPRI's market land use: p_aLU, p_bLu); for the UK, Turkey and the Western Balkans supply models (RMSSUP) to which the function is recalibrated every iteration | the function at CAPRI's 2030 calibration point (`market.noneu_supply_nq`, 29 October 2026) with no recalibration (no supply models there); the land rents clear CAPRI's market land block since 4 November 2026 (`market.noneu_land_market`: LandSupplyMNL_ with p_aLU, p_bLu against ProdNQ_'s land rows; MARKET_TRQ_PORT.md, the market land block), before held; the FEDE column moves with CAPRI's FeedBal_ since 29 October 2026 (`market.noneu_feed_nq`, audit M3) | the supply models of the 29 non-EU units are not built (scoping note of 27 October 2026) | the 29 units' supply models |
| (no setting) mitigation options not built (KNOWN_ISSUES K93) | buffer strips, biodiversity options and biochar as options of the supply model (tillage, the urea substitution, the legume share and the ration-fat constraint SupplementPerc_ built 21 November 2026; the latter's departures: register DEP-53) (envind/, ghgMiti.gms) | not built: their leaching and runoff terms are held at CAPRI's reference; linseed and nitrate are in | not built yet (registered 29 October 2026 in the registry migration; before, recorded only in K50 and K51) | each option's data (CAPRI's miti_data and envind files) and its columns in the regional model, one gate |
