# Baseline reproduction: the 2030 baseline against CAPRI star 3.0's own 2030 reference

Status: revised 20 October 2026 against the code. The current result is that of run r48 (README section 8 (Validation)); the
section "How the 2030 baseline is built" describes the code as it is; "Findings" are kept from the October 2026
checks and dated where they carry numbers. The development history is in CHANGELOG.md and docs/dev/COUPLING_SPRINTS.md.

## Why

The Farm-to-Fork comparison with JRC121368 measures two things at once: capri-mod's departures from CAPRI, and the
difference between the CAPRI that produced the report (2020 version, base 2012, baseline on the OECD-FAO Outlook
2017-2026) and the CAPRI star 3.0 code and data capri-mod is built from (base 2017, Green Deal reference 2030).
CAPRI's 2030 Green Deal reference of star 3.0 (`res_2_1730greendeal_ref`, `markmarket_greendeal_1730et_base_1717`)
has no version gap: with no policy shock the model should land on it, and what it misses there is the model's own
doing.

## What is compared

EU27, the 2030 baseline of a run saved by `tools/run/run_f2f.py` (projection with the `capri_ref_2030` trajectory),
against:

| Block | CAPRI source (`capri_data/validation/`) |
|---|---|
| activity levels (1000 ha, 1000 heads) | `capri_eu27_levels_2030_ref.csv`: EU27yr19 LEVL, 2030; fattened pigs and broilers compared as growth 2017-2030 (CAPRI counts animals produced a year, the model places) |
| market production (kt) | `capri_eu27_market_balance_2030_ref.json`: MAPR (GROF where no MAPR) |
| market domestic use (kt) | HCOM + FEDM + INDM + BIOF + LOSM + PRCM |
| producer prices | UVAP; the model's prices are CAPRI's 2030 prices in 2017 money, so the price block compares the relative price structure (each ratio against the median ratio) |

```shell
python tools/check/compare_baseline_capri.py RUN.pkl [--csv OUT.csv]
```

## Current result

Run r48 (20 October 2026, NLP form), median absolute deviation (share within 10%): activity levels 1.0% (95% of 39),
market production 1.1% (98% of 49), domestic use 1.7% (87% of 52); relative producer prices 26.7% (26% of 38 within
10%). The price structure of the 2030 baseline is not yet CAPRI's: oilseed cakes, eggs, sheep and goat meat and
tobacco are among the largest gaps (README 11.2).

The table stored in `capri_data/validation/baseline_reproduction_2030.csv` is older: it is the run of 13 October 2026
(Sprint 9p; activities 2.6%, production 1.4%, use 1.7%, relative prices 24.9% median), not r48. Regenerate it with
`--csv` from a current run before quoting rows from it.

## How the 2030 baseline is built

Each step is what CAPRI does; the code is in `capri_mod/projection/` and `capri_mod/supply/supply_module.py`.

1. **CAPRI's 2030 Green Deal baseline as the trajectory** (`capri_data/scenarios/capri_ref_2030`,
   `tools/build/build_trajectory_capri_ref.py`). CAPRI simulates from CAPMOD's calibrated reference, not from its trend
   projection (CAPTRD), which is that calibration's input. Since 9 November 2026 (the project lead's decision) the
   point is CAPRI's Green Deal baseline `res_2_1730greendeal_refdefaulta` (`tools/lib/paths.BASELINE_REF`): CAPMOD's
   reference run, which lands on CAPMOD's calibration point (`sim_ini_21730`, DATA "Y" and "TRD": equal to the
   reference run's levels in all 74 member-state positions checked on 11 November 2026, while the ini run differs), and
   the run CAPRI's Green Deal scenarios are compared with; CAPRI's PMP terms (`pmppar_21730`) belong to the same
   calibration. Until then the levels and yields were those of `res_2_1730greendeal_refpol_endotech_all_ini`, a
   scenario run from that point (the reference policy with the endogenous mitigation technologies at their initial
   shares), taken until then for the calibration run, which it is not (corrected 11 November 2026); the two runs' prices agree within 0.01%, but levels moved in places
   (Ireland's other fodder +38 thousand ha in the baseline, Romania's RO02 fallow 3.4 against 13.6, France's voluntary
   set-aside +25 in FR61), and the fertiliser priors were already the baseline's. Every builder of the base point reads
   the same run: levels and yields, land types, rations and fodder, dairy and cattle intensity splits, land rents,
   labour, premiums by scheme, manure trade and the levels that scale CAPRI's PMP terms (so that the Hessian at the
   model's base is CAPRI's own; the linear terms are the model's, calibrated in step 7). The trajectory carries the reference's levels and yields
   over CAPRI's 2017 results, per region and activity (sheep and goats, calves as CAPRI's totals), and the land types
   (ARAC, FRUN, GRAS, FALL; CAPRI's 2030 UAA is 2.1% below 2017). The trend projection stays available
   (`scenarios/captrd_2030`, `run_f2f.py --trajectory captrd`; since 8 December 2026 CAPTRD's 2030 series over its base
   mean, which is CAPRI's 2017 results, per region, built with the same factor function,
   `captrd_import.trajectory_factors`: KNOWN_ISSUES K270); it is keyed by CAPRI codes and regions, and
   `tools/build/build_trajectory_model_keys.py` adds model-keyed entries. A region without its own factor stops the
   projection with either trajectory (K269, K270).
2. **Livestock output per head follows the projected yield** (`ProjectionModule._project_livestock`), and so do the
   requirements (dairy cows: energy, protein and dry matter from `breeding.gms`'s functions, manure N per kg milk;
   `RationModel(scale=...)`).
3. **Crop areas follow their trajectory factor.** With a trend projection (CAPTRD) the reconciliation then restores
   each region's 2017 cropped-area-to-land ratio; with CAPRI's own results (`capri_ref_*`) it does not (9 November
   2026): they are one consistent solution, and CAPRI simulates from them as they are (until then the rescaling put
   Denmark's crops 4.1% and Croatia's 2.3% above CAPRI's levels; KNOWN_ISSUES K120). Since 8 December 2026 the trend
   trajectory carries its land types too (CAPRI's land aggregates of the same crops), so its levels are taken as they
   are, as CAPRI's simulation year takes the trend's (DATA(Y) = DATA(TRD)); the rescaling applies only to a trajectory
   without land types per region (K270).
4. **CAPRI's 2030 market**: bilateral market with CAPRI's 2030 flows and the non-EU world of CAPRI's 2030 reference
   (docs/ARMINGTON_MARKET.md); CAPRI's 2030 prices and premiums in 2017 money (`capri_mod/projection/prices.py`).
5. **Purchased feed at CAPRI's 2030 bulk prices** (`projection/prices.py`): the rations' five bulks take CAPRI's 2030
   unit value of the bulk over its 2017 one over the deflator; CAPRI's 2030 reference holds them at their 2017 values
   in every EU member state (no bulk price in its trend), so 0.783 in the model's money (KNOWN_ISSUES K197; until 23
   November 2026 a CES of the products' 2030 prices, FENE and FMIL at 1).
6. **CAPRI's 2030 rations and fodder** (`tools/build/build_ration_trajectory_2030.py`): rations and requirements per
   region group and model animal by a factor per model head (`capri_ref_ration_2030.csv`, `chain_ration_2030.csv`:
   the growth of CAPRI's total of the item, LEVL-weighted over CAPRI's activities, over the model's herd growth on
   the trajectory capri_ref_2030, so the model's 2030 totals are CAPRI's whatever a head counts; KNOWN_ISSUES K244,
   per animal produced until 2 December 2026; member state where there are no regional rows; the ration is lifted
   uniformly only where it would fall short of the energy or protein requirement), and the fodder balances' usable
   fodder per ha by CAPRI's FEDM / LEVL of grass, silage maize and other fodder, 2030 over 2017
   (`capri_ref_fodder_2030.csv`). The cattle's enteric CH4 per t of feed takes CAPRI's own 2030 gross energy per
   region, activity and feed (`environment/enteric_feed_factors_2030.csv`, CAPRI's p_emisFeed of its 2030
   calibration run; KNOWN_ISSUES K245).
7. **Baseline calibration** (`SupplyModule.calibrate_to_base`; always on in a projected year's baseline): CAPMOD
   calibrates its supply models so that the simulation year's baseline reproduces the projected levels. In the
   baseline of a projected year the regional models' linear cost terms move by Q (x − x_target) round by round until
   the largest drift stops falling; fodder crops are excepted (held by the fodder balances). The outer loop counts
   the baseline as converged when the largest remaining drift is within 0.2% (`CAPRIModel.BASE_CAL_TOL`). The
   scenario starts from that calibrated baseline.

## Findings (October 2026)

- **Fattening cattle are a unit difference, not an error.** The model's bulls (BULL, BULF since 27 November 2026) counted CAPRI's low-intensity
  bull herd (CAPREG) and its HFRS the fattening heifers' herd until KNOWN_ISSUES K180 (18 November 2026), while CAPRI's 2030 levels are activity levels of all fattening
  bulls (BULF) and heifers (HEIF + HEIR). The per-head coefficients are CAPRI's totals over the model's heads, so
  totals and relative changes are consistent. The check therefore compares growth 2017-2030; in the 13 October table
  bulls grow 13.8 points and heifers 8.7 points more than in CAPRI, fattened pigs and broilers within 5.
- **Prices.** The model's market prices enter the supply side and the market's behaviour only as ratios to their
  base; farm revenues use CAPRI's 2030 unit values (`capri_mod/projection/prices.py`). The price row compares market
  prices with CAPRI's producer unit values (UVAP), which differ by definition (cakes: world price 213 against a unit
  value of 483 EUR/t), so part of the deviation is a reporting difference. Whether all of the 26.7% is of that kind
  is not established (README 11.2 calls the price structure "not yet CAPRI's").
- **Biofuels** (run s59, Sprint 9d, October 2026; not re-checked since): biofuel output and use within 0.1% of CAPRI's, DDGS
  within 2.3%.
- **Remaining gaps by product**: see the latest `compare_baseline_capri.py` output; the 13 October table's largest
  were sheep and goats (−16% activity level, base-data difference), calves (−13%), pulses' use (+22%), rapeseed cake
  (production −11%, use −17%) and raw milk production (−10%).
