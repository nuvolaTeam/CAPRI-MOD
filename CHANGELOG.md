# Changelog

**Codes used in this document.** The plan's internal codes are kept here as written; what they stand for:

- **G1-G3.4**, the market programme (MARKET_IPOPT_DESIGN.md section 6, MARKET_SYSTEM.md): G1 the trade systems' exact Jacobian in CasADi; G2 the Newton-Krylov solve of the same equations, with G2a-G2g the market's blocks written in CasADi (a the quotas' sigmoid in the trade system, b market supply ProdNQ_ and the pooled commodities, c human consumption GL, d feed FeedNQ_ and FeedBal_, e processing and crushing, f the dairy blocks, g biofuels, young animals and raw milk); G3 the whole market as one system of equations in CAPRI's form (capri_mod/market/market_system_ad.py, market_chain.py); G3.0 the refresh of MARKET_EQUATIONS_INVENTORY.md (13 November 2026); G3.1 the capture and replay of market solves; G3.2a-e the system's blocks (import prices, the trade system, the supply side, the use side, the assembled system); G3.3 the choice of solver (the trials and the solver battery); G3.4 CAPRI's bounds, their widening and the fudge equations (MARKET_BOUNDS_PLAN.md); G3-R the regression check (the system reproduces the default solve's equilibrium); G3-C each change to CAPRI's form checked against CAPRI.
- **S1-S13**, the structural gaps (STRUCTURAL_GAPS_PLAN.md): S1 CAPRI's two crop technologies T1/T2; S2 CAPRI's split activities (GRAE/GRAI, OFAR/ROOF, VSET/FALL); S3 the fertilisation block's scaling; S4 manure P and K trade; S5 the ammonia options without an N incentive; S6 the other regional NLP departures; S7 CAPRI's market calibration; S8 one EU trade block; S9 the cattle member splits; S10 the mitigation options not built; S11 the quantities rebuilt from CAPRI's reported results; S12 the solver; S13 LULUCF carbon and the carbon price on land-use change.
- **S1-S13 of the supply audit** (24 October 2026; ARCHITECTURE_REFACTOR.md section 5.2, docs/dev/audit/supply_claims.csv): the audit's findings by number.
- **S0a-S11 and N1-N6**, the refactor of the supply's parameters and state (REFACTOR_SUPPLY_PARAMETERS_PLAN.md section 4): S0a the tests before the moves, S0b the Hessian's restore by declared lists, S0c the state module, S1 the write-only names removed, S2-S3 the NLP block, S4 livestock and feed, S5 fertilisation, S6 land, S7 abatement, S8 policy and core, S9 the regional models' inputs, S10a/b the supply module, S11 the documentation; N1 the parameters through the data adapter, N2 CAPRI's constants, N3 the literature and scenario rules, N4 the physical constants, N5 the numerical numbers as settings, N6 the code tables as data.
- **Refactor stages 1-5** (ARCHITECTURE_REFACTOR.md section 3): 1 the market split by block; 2a the market's data adapter; 2b the market's parameters and state; 3 the supply (3a its methods into block mixins, 3b its data adapter, the second half its parameters and state); 4 the environment and the coupling (4a and 4c their methods into block mixins, 4b the run's data adapter, the second half their state); 5 the scenario and reporting layers.
- **Market move stages 0-7** (MARKET_REGIONS_INVENTORY.md section 5): 0 the decisions; 1 CAPRI's region lists as data; 2 the EU as CAPRI's two market blocks; 3 the rest of the world split into CAPRI's 17 regions; 4 the bilateral tariff-rate quotas; 5 the global quotas; 6 the flexible levies and entry prices; 7 the market land block outside the EU.
- **P1, P2** (MODEL_CONTENT_PLAN.md section 12a): P1 the obligatory set-aside; P2 the port of CAPRI's premium module (P2a the premium cut, prmcut.gms; P2b the declared premiums, policy.gms; P2c the basic payment scheme, the rural development payments, the Nordic aid and the 2004-2013 regime; P2 step 2 the 2030 baseline premiums from the ports).
- **CAPTRD-MOD stages 2a-2f, 3, 4** (CAPTRD_MOD.md section 12.5): 2a the Aglink-COSIMO and macro data; 2b population and nutrient contents; 2c the DG AGRI baseline scaled to the base year; 2d the expert supports; 2e the member states' estimation (estimate_ms.gms); 2f the EU supports after the first solve (define_EU_supports.gms); 3 the NUTS 2 estimation; 4 the aggregation and reporting.
- **Sprints** (docs/dev/COUPLING_SPRINTS.md): each sprint's heading there says what it did; the dairy and crushing stages are the steps that brought CAPRI's dairy block and its oilseed crushing and biofuel blocks into the market (COUPLING_SPRINTS.md, DAIRY_PROCESSING.md).

Recorded because the project's documentation had drifted in **both** directions:
claims of validation outlived their truth (the CAP policy layer was inert while
documented as validated), and claims of failure outlived their fix (the pulse
elasticity sign error and the DE60 non-convergence had both been resolved long
before anyone retired the note). Limitations should be re-measured, not
inherited.

The provenance of every data file is in `capri_data/schema` (`01_provenance.sql`, generated from the pipeline's
trace; `02_provenance_notes.sql`, checked notes); the record of the fixes is in `docs/dev/KNOWN_ISSUES_REGISTRY_LOG.md`
and `docs/KNOWN_ISSUES.md`.

---

## 2026-12-13: the premium chain's data of each simulation year

The premium chain (capri_mod/policy: the declared premiums, the BPS key, the endogenous entitlement limit) read the
columns of the simulation year, CAPRI's DATA at "TRD" and "Y", from 2030 files whatever the run's year:
`mtr_base_data.csv` held sim_ini_21730's TRD and Y columns next to the base year's, and
`cap14_entitlement_levels.csv` (the 2030 trend levels) duplicated its TRD levels. Now:

- `tools/build/build_mtr_inputs.py --year YEAR` writes `mtr_year_data_<year>.csv` into the year's folder: the same
  rows (the levels at TRD, the main yields and young animals' inputs at Y, the historical yields and the milk quota at
  TRD and Y) from the year's sim_ini (CAPRI's for 2030, capri-mod's own for 2040 and 2050:
  `tools/lib/raw_set.sim_ini_source`). For the base year (`--year 2017`) CAPRI's ex-post mode: TRD and Y are BAS
  (capmod/load_base_data_and_trends.gms l. 653-657), then the Agenda 2000 file's historical yields at Y.
  `mtr_base_data.csv` keeps the base year's columns (BAS, the historical years).
- `capri_mod/policy/mtr.py` reads a year's columns from that file (`_base(d, year)`, `trend_levels(year)`); the
  premium module's `year_data`, `trend_levels`, the BPS key's `base_payments` and the entitlement limit
  (`capri_mod/supply/entitlements.py crop_trend_levels`) take the year. `cap14_entitlement_levels.csv` and the
  `trend_year` setting are removed; the limit applies at every simulation year other than the base year (as before:
  only 2030 had one).
- `tools/build/build_cap_ceilings_2030.py --year 2040|2050` reads CAPRI's reference of that year;
  `tools/build/build_price_trajectory_2030.py --year 2040|2050` writes that year's premiums (the ported premiums at the
  year's trend levels, the year's reference for the regions the ports do not cover, the year's sim_ini for the herds:
  for 2030 now the raw set's sim_ini_21730 instead of its local listing, the same records).
- `tools/build/build_entitlement_dual.py` lists the regions of the year's trend levels.

Checked: `mtr_base_data.csv` and `mtr_year_data_2030.csv` together hold exactly the old file's 67,933 rows; the 2030
outputs of the premium builders (the entitlement duals, the premium trajectory) and the 2017 ones (the ceilings and
scheme shares of the base year, which now take the base year's own TRD and Y) are unchanged to the last digit; the
modification factors (`mtr_modif.csv`) are pol_input/agenda.gms's from the base year's levels at every year from 1992
on, so they serve every year.

## 2026-12-12: the historical yields of the Agenda 2000 file in our own sim_ini

`build_sim_ini_data.py` ports pol_input/agenda.gms l. 160-168 (`agenda_hsty`): the oilseeds' and the cereal group's
crops' HSTY at "Y" from soft wheat's or the cereals', Finland's and Sweden's other arable fodder from the cereals'; the
member states' (NUTS0) CERE and OILS at "Y" dropped as CAPRI's sim_ini holds none (the step that removes them is not
traced yet). With it our own 2030 sim_ini holds every HSTY cell of CAPRI's sim_ini_21730 and no other: 6,030, equal to
the last digit (4,945 before). The premium module reads these historical yields (the Agenda 2000 payments' key).

## 2026-12-12: our own calibration for 2040 and 2050, and the year's fertiliser terms in our own sim_ini

- `build_sim_ini_data.py` writes the fertiliser distribution's terms the simulation start loads from the year's baseline
  fertiliser calibration (`capmod/load_fert_baseline.gms` l. 133-137, ported as `load_fert_baseline`):
  v_nutAvailFactExcr, v_cropNutNeedMultFact, v_cropNutNeedAddFact, v_ManureNPKintraTrade, from CAPRI's
  priFertDist_<CC>17<YY>defaulta of the year (the raw set) for the regional units. At 2030 they equal CAPRI's
  sim_ini_21730 to the last digit (2,250 + 750 + 750 values). Variables are written with their level as "level";
  `raw_set.reference_listing` reads a variable with its level alone.
- The year's builders now run for 2040 and 2050 on these: `build_capri_crop_n_coefs.py --year` (sim_ini read from the
  raw set for 2030 too: the same outputs), `build_npk_balance_2030.py --year`, `build_pmp_capri_2030.py --year`,
  `build_animal_pmp_capri_2030.py --year`, `build_land_market.py --year`, `build_land_supply_recipe.py --year`,
  `build_pmp_recipe.py --year`. Every 2017 and 2030 pipeline invocation's output is unchanged.
- capri-mod's own 2040 PMP terms against CAPRI's 2040 terms (pmppar_21740; `tools/check/pmp_recipe_check.py --year
  2040`, which compared every year with 2030's terms until now): 99.7% of 11,878 activity terms within 1%, 100% within
  5%; the group diagonals 99.4% of 1,043 within 1%. Outside 1%: 31 terms, grassland (GRAE, GRAI) and Poland's fodder
  roots (ratio 0.985). CALYEA of the year confirmed as the year itself. 2050's measured likewise.
- The 2040 and 2050 files are built into a working folder outside git; they go into git with their declarations at Y4.

## 2026-12-12: the feed calibration goes on after IPOPT's iteration limit

`capri_mod/feed/equations/fedtrm_mod_pw.solve_m_hpdFeed`: where IPOPT stops at its iteration limit on a feasible
point, the solve goes on once from that point and its multipliers with a small barrier (`CONTINUE_OPTIONS`), and keeps
the continuation where it ends feasible. CAPRI's ITERLIM (10,000) counts CONOPT's iterations, and CONOPT goes on to its
optimum within the SOLVE. Turkey's 2040 aggregate TUR (4,194 variables) stopped at 10,000 IPOPT iterations, 0.06% short
of the optimum's objective, with two aggregate coefficients (FeedTotalSubRegionAvg of SHGF and PIGF, 19,067 and 17,005)
drifting along a nearly flat direction; the continuation reached the optimum (128 and 144) in 67 iterations. In the
2030 baseline and in CAPREG's base-year distribution no solve is continued (all 35 countries of each rerun; the base-year
check's results identical to the last; TUR's 2030 solve converges in 7,173 iterations). Test:
`test_fedtrm_cal_pw.py::test_a_solve_stopped_at_the_iteration_limit_goes_on_from_its_point`.

`tools/build/build_sim_ini_data.py --ms`: a build of some countries replaces their regions' rows in the existing files
and keeps the others' (until now it wrote the files with those countries only); it reports the continued solves.

## 2026-12-12: the price ratios and the deflator by simulation year

`tools/build/build_price_ratios.py --year {2030,2040,2050}` writes `capri_price_ratios_<year>.csv` (each product's
real price ratio to 2017 and the deflator, the median ratio of the non-agricultural inputs' unit values), until now part
of `build_price_trajectory_2030.py` and 2030 only. 26 builders read the deflator, so their 2040 and 2050 runs no longer
wait for the premiums. `build_price_trajectory_2030.py` keeps the 2030 premiums and reads the deflator from the ratio
file.

Both builders read CAPREG's 2017 results from the raw set (`raw_set.capreg_data2`) instead of local gdxdump listings:
the same UVAG, PRME and LEVL to the last digit (62,880 records compared). The oilcakes' producer prices come from the
year's market data on the raw set (Data_CAL of data_market_17<YY>defaulta) instead of an extract of the 2030 file
(`capri_market_prices_1730.parquet`, removed with its declarations: nothing else read it). Effect on 2030: the 102
oilcake rows move by at most 3.7e-6 relative (the extract was rounded), and Turkey's three oilcakes get their ratio
(CAPRI's market data has Turkey's "TUR" prices; the extract predated Turkey's national row). The deflator and the
premium files are unchanged. Deflators: 2030 1.2772, 2040 1.5417, 2050 1.8610.

`test_trajectory_own_factor.py`: Albania's and its neighbours' heifer factor is 1 to 1e-12 (1000/1000 through the
builder's arithmetic gives 1.0000000000000002 since the stale files' rebuild).

## 2026-12-12: the run list says what each run starts from

The results store's run list (RUNS.csv, `capri_mod/io_results.catalogue`) has four new columns, read from each run's
settings in its meta.json (`io_results.calibration_of`; a reference takes its scenario's):

- `data`: whose database the baseline is built from ("CAPRI" for `capri_data/baselines/capri_*`);
- `pmp_terms`: the supply models' PMP terms, "CAPRI" or "own" (capri-mod's recipe), or "CAPRI except <parts> (own)";
  the supply elasticities follow from them;
- `land_terms`: the land market's land-type terms, "CAPRI" or "own";
- `demand_terms`: the market's GL demand terms (demand elasticities and commitments), "CAPRI" or "own".

A setting a run's settings lack did not exist yet when it ran, and the code then took CAPRI's terms: "CAPRI". CAPRI's
own runs are "CAPRI" throughout. Test: `test_results_long.py::test_the_catalogue_says_what_each_run_starts_from`.

## 2026-12-12: the market supply Hessian's cache ignores comments and docstrings

The supply code's hash in the cached Hessian's key (capri_mod/coupling/hessian.py supply_code_fingerprint) is taken on
each file's syntax tree without its docstrings (the tree has no comments), not on the file's text (the project lead, 12
December 2026): an edit of comments or docstrings no longer means a new measurement (about 40 minutes); a change of the
code still does. The settings enter the key as values, as before (a comment in defaults.toml never changed it).
test_hessian_code_fingerprint.py. The change itself changes the hash once.

## 2026-12-12: capri-mod's own sim_ini of a simulation year, first steps (2040 and 2050)

`tools/build/build_sim_ini_data.py --year` builds the year data CAPRI's baseline calibration writes to its sim_ini
(capmod/create_sim_ini_gdx.gms with load_base_data_and_trends.gms), every member state, from CAPREG's base year and the
raw set's CAPTRD trends of the year (`results/baseline/trends_17<YY>`; tools/lib/feed_chain_inputs.py reads them from
the raw set for any year, the 2030 records equal to the local trends_1730.csv), through the ports the feed chain runs;
with `--chain` the whole feed chain and the simulation start's symbols (p_animReq, p_animProdDays, p_minFeedShare,
p_maxFeedShare, p_animExcrProtCorrFact, v_feedInpCoeff). Written to
`capri_data/sources/intermediate/simini/sim_ini_2<BAS><SIM>/` in the raw set's layout (not yet in the pipeline).
`tools/check/check_sim_ini_data.py` compares it with CAPRI's sim_ini of the year: at 2030 against sim_ini_21730 the
cells both hold are within 1% in BAS 100.00%, TRD 98.92%, Y 99.95%, and in all of p_animReq (31,662), p_animProdDays,
p_minFeedShare, p_maxFeedShare, p_animExcrProtCorrFact and v_feedInpCoeff (34,602; 64 only in CAPRI's); missing: the
market model's columns (CAL, CUR) and the positions CAPRI sets after the year data.

## 2026-12-12: capri-mod's own calibration the default for 2030

`supply.pmp_source`, `supply.land_terms` and `market.gl_terms` are `"recipe"` by default (the project lead, 12 December
2026: "we already tested our calibration and the results are good, switch to our calibration for 2030"). A 2030 run
now reads capri-mod's own terms, built by the ports of CAPRI's calibrations from CAPRI's data and priors:
`supply/pmp_recipe_2030*.csv` instead of `supply/pmp_capri_2030*.csv` (CAPRI's `pmppar_21730<CC>`),
`supply/land_market_2030_recipe*.csv` instead of `supply/land_market_2030*.csv`, and `market/gl_demand_*_2030_recipe.csv`
instead of `market/gl_demand_*_2030.csv` (CAPRI's `elas_2_1730`). Against CAPRI's terms: the PMP terms 99.84% within 1%
(19 outside), the land terms about 54% (CAPRI's solver stops before the optimum of its own estimation; ours fits CAPRI's
priors at least as well in all 245 units), the GL demand elasticities 99.84%, the supply elasticities 99.6% of the
own-price pairs (outside: Germany's maize, other cereals and rapeseed, as with CAPRI's terms, and France's oats); the
Green Deal 2030 run on them (job y's ckpt25own_gd) within 8.2e-5 of the baseline on CAPRI's terms and within 0.1
points of its Green Deal results. CAPRI's terms stay in the repository and `"capri"` selects them. The rest of the 2030
calibration is still read from CAPRI (the feed calibration, the fertiliser priors, the market's other terms). A 2040 or
2050 run stops on the missing `pmp_recipe_<year>` until those years' recipe is built. test_capri.py's check of the
intensity splits with CAPRI's terms sets `"capri"` itself.

## 2026-12-12: the baseline folder renamed capri_ref (was capri_greendeal_ref)

`capri_data/baselines/capri_greendeal_ref` is now `capri_data/baselines/capri_ref`, and the run setting
`baseline = "capri_ref"` (the project lead, 12 December 2026). The folder holds CAPRI's reference baseline, which every
scenario of a year starts from and is compared with (the carbon tax as much as the Green Deal): CAPRI's calibration of
the year and its reference run `res_2_17<YY>greendeal_refdefaulta`, the reference of CAPRI's Green Deal scenario set
(the post-2014 CAP with endogenous mitigation technologies, none of the Green Deal targets). The old name suggested a
Green Deal scenario. The 184 files moved unchanged (git: all renames at 100% similarity); the paths in the code, the
tests, the pipeline's declarations, the schema and the documentation changed with them; the entries of this changelog
before this one keep the name they were written with. Runs saved earlier name the old folder in their settings and
manifests: `capri_mod.data.inputs.FORMER_BASELINE_NAMES` maps it, for the run settings and for
`capri_mod.run_manifest.compare` (so a new run compares with an old one by its inputs' hashes).

## 2026-12-12: the builders by simulation year, first part (2040 and 2050)

- tools/lib/paths.py: SIMULATION_YEARS (2030, 2040, 2050), capri_year_code (CAPRI's %BAS%%SIMY%: 1740 for 2040),
  baseline_data and data_year for any simulation year, reference_dataout (the year's Green Deal reference as the
  dataOut listing the builders read). tools/lib/_calibration.py: the 2040 and 2050 calibrations (ELAS_CALIBRATION,
  DATA_COL, MARKET_DUMP) and data_market_file. tools/lib/raw_set.py: the 2040 and 2050 exports on the raw set, and
  dataout_listing, which lists a reference's dataOut as the 2030 export was delivered (its 2030 output is
  byte-identical to res_2_1730greendeal_refdefaulta.zip's listing).
- Thirteen builders take --year 2040 and 2050: build_pmp_2030, build_crushing_parameters, build_eu_market_supply_nq,
  build_processing_seeds, build_use_components, build_processing_yields, build_sugar_processing, build_feed_energy,
  build_capri_supply_elas_market, build_eu_ms_balance, build_dairy_processing, build_processing_nq,
  build_biofuel_market. Each rebuilds its 2030 and 2017 files unchanged. The 2040 and 2050 files are not committed yet
  (where they are kept is the project lead's decision).

## 2026-12-12: three guards of the last cloud job fixed

- The empty-file guard (test_schema_coverage_has_not_regressed) skips border_levy_pairs_<year>.csv: every pair in it is
  duty-free in CAPRI's own data (v_tarSpec fixed at 0), so its numbers are zero by CAPRI, not by a lost read.
- Two CSV reads made exact: build_bilateral_market.py's border measures and tools/lib/_trim_demand_inputs.py's feed
  contents.
- MITERRA's table reader moved from capri_mod/environmental/ to capri_mod/pipeline/capreg/miterra_inputs.py: only CAPREG's
  base-year chain uses it, and the model's packages read files only through their data adapter (test_layers).

## 2026-12-12: the data folder defined in one place

- **capri_mod/paths.py** (new): the data root `DATA_DIR` (the repository's `capri_data`, or the folder the environment
  variable `CAPRI_DATA_DIR` names), `CODES_DIR`, `CAPRI_CODES_DIR`, `data_file(...)` and `data_dir_of(repository)` (a
  copy's own `capri_data`: the tests' copies, the builders' clean checkouts). CAPRI sets its data and results folders
  once in its settings; capri-mod now does the same.
- **Replaced**: every path to `capri_data` built by hand from a file's own location (`Path(__file__).resolve().parents[N]
  / "capri_data"`, `ROOT / "capri_data"`): 48 lines in the package, 238 in its tests, 628 in the tools, the web app's
  2 and `dodo.py`'s 1. They depended on the file's depth in the tree (parents[1] to parents[4]) and ignored a run pointed at
  another data folder. `tools/lib/paths.py`'s `DATA` is now the package's `DATA_DIR`. The validator
  (`capri_mod/data/validate_data.py`) names the files as before ("capri_data/...") from the data folder it checks.
- **Test** `capri_mod/tests/test_paths.py`: no module, test or tool joins the path to `capri_data` by hand. No result
  changes with the default data folder (the declarations regenerate without a data change; the validator 0 violations).

---

## 2026-12-12: the EU's sugar levy cut at the pair's own tariff (K282); capri-mod's own GL demand terms built (M1, K280)

- **K282, the flexible levy** (capri_mod/market/bilateral_solve.py; tools/build/build_bilateral_market.py
  build_border_levy_pairs; capri_data/baselines/capri_greendeal_ref/1730/market/border_levy_pairs_2030.csv): CAPRI
  cuts the flexible levy at the pair's own specific tariff (FlexLevy_, arm/market_model.gms l. 3258-3268); the model
  cut it at the bound rate DATA TARS for every pair outside a quota. The EU's sugar from the LDCs (AFR_LDC, ASOCE_LDC,
  BGD, ETH, NGA) enters at 0 (v_tarSpec fixed at 0, data_market_1730defaulta; p_doubleZero has no entry for sugar), so
  it pays no levy in CAPRI; in the model the levy (up to 661 EUR/t) absorbed the LDCs' price changes and held their
  import price at the minimum border price. Market alone on CAPRI's Green Deal supply change (test B,
  tools/check/check_capri_gd_market.py): EU-West's sugar price +13.30% (CAPRI +13.51%, before +12.46%), the LDCs'
  +9.22% (CAPRI +9.39%, before +22.61%); bilateral imports' median gap to CAPRI 0.02 points (before 0.22), exports'
  0.04 (0.16). Only sugar and the products linked to it (bioethanol, DDGS, feed energy) moved by more than 0.05 points.
  The check's import and export sums also counted the reporting row EU27 (an exporter's flows to the EU twice): left
  out. Test test_the_flexible_levy_is_cut_at_the_pairs_own_specific_tariff.
- **M1 built** (tools/build/build_trim_demand.py; capri_data/sources/intermediate/market_calibration/
  trim_demand_2030.parquet and its solves; build_gl_demand.py --terms recipe: gl_demand_*_2030_recipe.csv): all 80
  regions solved (78 at IPOPT's acceptable level, 2 optimal; largest row violation 5.2e-7); against CAPRI's
  elas_2_1730defaulta the elasticities 173,929 of 174,200 within 1% (own-price and income all), the commitments 3,042
  of 3,685 (every one in 66 of 80 regions), the B terms 59,784 of 86,583. The commitments' total moved to its lower
  bound after the solve in 16 regions (K280, kept by the lead's decision; DEP-67). The model reads CAPRI's terms by
  default (market.gl_terms "capri"); test test_the_gl_terms_of_capri_mod_s_own_calibration.
- **The year's input list**: K279's land market recipe files, the GL recipe files and the levy pairs (182 inputs).

---

## 2026-12-11 (night): GAMS's parallel assignments in two ports (K281)

- **The fertiliser estimation's expected soil surplus** (capri_mod/fert/equations/ferttrm_cor_tj.py,
  p_nutSurSoiKtMean): every region now reads the member state's value from before the statement, as GAMS's parallel
  assignment does (it had read the member state's new value). Austria's estimation: CAPREG's stored solution with a
  median relative gap of 8.7e-8 (2.4e-5 before), all 1,345 within 1% as before.
- **The land supply recipe's similar-region priors** (tools/build/build_land_supply_recipe.py): a region imputed in the
  statement no longer counts as similar for the later ones. Rebuilt the recipe's 2030 land terms and posteriors, its
  activity terms and the files built from them (pmp_recipe_2030, its mix, land_market_2030_recipe and its regions).
  Land terms within 1% of CAPRI's 53.7% (53.6%); the recipe's activity terms: the same 19 outside 1%.

## 2026-12-11 (night): the fertiliser estimation's phase-1 marginals (an option, off by default)

- **What it is** (capri_mod/fert/equations/fert_mod.py, solve_m_fertDist_phase1 and _bound_marginals; the option
  phase1_marginals of ferttrm_cor_tj.solve_loop_m_fertDist): after an infeasible try, CAPRI's loop widens the bounds of
  the variables whose marginals are non-zero (ferttrm_cor_tj.gms l. 1592-1634). CAPRI takes those marginals from
  CONOPT's phase 1. The option writes that phase out (minimise the rows' total violation within the bounds) and takes
  the marginals at its end point, instead of those where IPOPT's restoration phase stopped. Beyond the port (K278).
- **Measured** (base year, CAPRI's start, the Uno-then-IPOPT rule): Romania 579 of 1,376 values within 1% of CAPREG's,
  against 527 without the option (10 tries, 3 widenings in both); Albania unchanged (137 of 164, the same optimum
  after 9 tries). A variant that also restarted from the phase-1 point was worse in Romania (57 of 1,376) and was
  dropped.
- **Test:** test_the_phase1_marginals_steer_albanias_widening_as_without_them.

## 2026-12-11 (night): the base year's N balance (reports/calc_nbalance.gms, the rest of R3)

- **The report ported** (capri_mod/environmental/equations/calc_nbalance.py, calc_nbalance_report and its blocks,
  CAPRI's GAMS above each): the export with the crops (EXPPRD), the animals' losses per head and in total (GASANI,
  RUNANI, the ammonia stages), the mineral fertiliser and its losses (MINFER, GASMIN, RUNMIN, NH3MIN, NH3TOT), the
  excretion (EXCRET), the manure trade (MTRADE, %ManureTradeNEW% on), deposition, mineralisation, residues and their
  N2O, biological fixation, the sums (IMPORT, SURSOI, SURTOT, GASTOT, RUNTOT), the surplus's fate (LEACHI, DENITR,
  ACCUMU) and each crop's surplus per ha. The accounts' phosphate forms in the same module are unchanged.
- **Checked on all 35 member states** at capreg.gms l. 2313 (the units, CAPRI's stored posteriors as the levels, the
  base year's losses): 10,058 of 10,058 balance rows within 1% of res_17 (stored per ha of UAAR); every crop's surplus
  per ha equal to res_17's from its own rows per crop (DK, AT, DE, FR, PL, IT: GRAS aside, a later aggregation's).
  Tests: the Austria balance test now covers the N balance rows; test_the_crops_n_surplus_is_capregs_from_its_own_rows
  (DK, AT).
- **The store of the base-year estimation** (fert/store_ferttrm_results.gms "BAS": capri_mod/fert/equations/
  store_ferttrm_results.py) and the manure shares fixed before it (ferttrm_bas.gms l. 245, capri_mod/pipeline/capreg/
  equations/ferttrm_bas.v_manureShare_fx). Check (check_capreg_fert_dist_2017.py --start capri --store-only, CAPRI's
  posteriors of the units as levels, no solve), all 35 member states: 348,180 of 350,580 records of CAPRI's
  priFertDist files at "BAS" within 1%; the other 2,400 are Albania's and Romania's, whose stored bounds and manure
  shares are those after CAPRI's solve loop widened the bounds and reset the start (the check runs no loop). Found on
  the way: the NUTS 1 regions' rate corrections and manure shares are stored at their start values (no statement after
  the solve writes them). Test: test_austrias_stored_base_year_posteriors_are_capregs.

## 2026-12-11 (night): the base year's N losses (envind/ammo.gms, R4 of the base-year port)

- **envind/ammo.gms's N part ported** (capri_mod/environmental/equations/ammo.py): MITERRA's loss factors of CAPRI's
  activities (p_Nemidat: grazing, housing, storage, application, runoff, leaching, biofiltration, the mineral N), the
  losses relative to the N excreted or applied (p_emiLoss), the fate of the soil surplus (p_nitrBalance), the
  aggregates and the deletions, with CAPRI's GAMS above each function. The blocks follow GAMS's assignment rules
  (a $ on the left writes only where it holds), because CAPRI does not reset p_Nemidat and p_emiLoss between the calls
  of the file. MITERRA's tables are read by capri_mod/environmental/miterra_inputs.py; 21 more of CAPRI's sets
  (reg, rs_to_reg, RU_MS, the matter and loss sets) in capri_data/codes/capri. ammo_ch4.py's lookups are now
  case-insensitive, as GAMS compares labels (results unchanged).
- **CAPREG's base-year task runs the file twice** (capri_mod/pipeline/capreg/base_year_ammo.py): on the time series
  task's levels (capreg/load_restart_point.gms l. 93), then on the base year's (capreg.gms l. 2076), the second
  starting from the first's factors. In a member state that is one regional unit, the split activities keep the
  first call's runoff factors (Denmark's dairy cows: 0.0404 of the N excreted; 0.0363 with the second call alone).
- **Checked on all 35 member states:** p_Nemidat equal to the time series file's in its 26,011 records outside the
  manure systems' shares (that task takes them from the GHG inventories); every animal's GASANI / MANN and RUNANI /
  MANN in res_17 (8,920) to 4e-16; GASMIN, RUNMIN and NH3MIN over MINFER (945) within 1%; the soil surplus' factors
  equal to the time series file's. With these losses CAPREG's rows after the fertiliser estimation are all within 1%
  of res_17 (35,586 rows), GNH3 included (5,628, was 1,467): the stand-in read from res_17
  (base_year_fert.p_emiLoss_GasRunTot_animals) is removed. Tests: test_the_base_year_emission_losses_are_capregs (DK,
  AT), test_the_second_call_keeps_the_split_activities_factors_of_the_first.

## 2026-12-11 (evening): the fertiliser estimation's solver; the land terms switch

- **K278 narrowed.** CAPREG's base-year fertiliser estimation solved by Uno's filter SQP (unopy) where the model has at
  most 13,000 variables, IPOPT for the larger and as fallback (capri_mod/fert/equations/fert_mod.py
  solve_m_fertDist_uno, ferttrm_cor_tj.solve_loop_m_fertDist solver "uno+ipopt"); 90% of the posteriors within 1% of
  CAPRI's against 75% with IPOPT alone. unopy joins the pipeline's dependencies.
- **supply.land_terms** ("capri" by default, "recipe"): the land market at the simulation year with capri-mod's own
  land-type terms (tools/build/build_land_market.py --terms recipe -> land_market_2030_recipe.csv, from the port of
  CAPRI's land supply estimation solved to its optimum, which CAPRI's CONOPT stops short of). For the comparison run
  the project lead asked for, after the remaining bugs.

## Validation status

| Component | Reference | Result |
|---|---|---|
| Market prices | CAPRI's market data (bilateral, FAO_agg world prices) | the base reproduces it; the 12/12 test is solver consistency (KNOWN_ISSUES K95) |
| 2030 projection | CAPRI 2030 reference run | correlation **+0.997**, total area within 2% |
| Emission tax | CAPRI's ghgTax inside the supply models (Sprint 9i) | no CAPRI tax result in hand; the earlier post-solve MACC check against EcAMPA 2 was retired with the module |
| Fertiliser | CAPRI `p_FertPerHa` | ~10% |
| Feed | CAPRI's base rations and requirement rows (REQSE_) | rations chosen inside the regional models; no independent check (the monogastric calibration this row reported was removed with the feeding inside the models) |
| CAP budget | Real EU CAP | €49.1bn (CAPRI's 2017 premiums per ha of UAAR x UAAR; fallow counted since K104, before €46.9bn) vs ~€55–58bn |
| Nitrogen balance | CAPRI 2030 reference, item by item | EU items within 1–7 kg N/ha; regional correlation 0.92 |
| Phosphate balance (P2O5) | CAPRI 2030 reference, item by item | with CAPRI's own levels the formulas give its items (within 1e-6; removal 0.02%); at the model's base data (not a solved 2030 run) EU items within 0.5 kg P2O5/ha (surplus 14.4 vs 13.9), regional surplus correlation 0.99 |
| Water demand | Known EU irrigation geography | restored 27 October 2026 on CAPRI's units: 11.2 Mha irrigated (FSS), 32 km3 net requirement, 83% of it in ES, IT, EL, PT |
| Biofuel | CAPRI 2030 reference (BiofFeedCost, biofuel output and use per CAPRI market region) | exact; feedstock use and biofuel markets inside the market |
| **Total cereal output** | **EU Agricultural Outlook 2017-2030 (DG AGRI/JRC)** | **297.2 Mt vs ~300 Mt — ratio 0.99** |
| **Farm-to-Fork scenarios** | Published CAPRI (JRC121368) | reported as a range; CAPRI's figure falls inside it for oilseeds |

---

## Current state (15 November 2026)

The model's state and its latest checks, moved here from the README's "Where things stand" (the project lead's
review, 14 November 2026); the dated entries below are the history.

**Current state.** The model's regions are CAPRI's 221 regional units (EU27 215, Norway 6) under CAPRI's codes; results
can be reported on the NUTS-2024 regions (`capri_mod/nuts_reporting`). The 2030 baseline is CAPRI's Green Deal baseline
(res_2_1730greendeal_refdefaulta): the regional models carry CAPRI's 2030 PMP terms and are calibrated to its levels,
and the baseline's crop levels are within a median 0.22% of CAPRI's (95% within 1.5%). The market is CAPRI's market
model as ported (README §5): CAPRI's 45 market regions with the EU as its two trade blocks, calibrated once per run at CAPRI's
2030 market data (CAPRI's market calibration). The supply models carry CAPRI's split activities (grassland intensities GRAE/GRAI, other fodder
OFAR/ROOF, set-aside VSET/FALL), CAPRI's activity bounds, its manure pool market and its endogenous entitlement limit;
the 2030 premiums come from the ports of CAPRI's premium modules. The supply-market loop ends on CAPRI's stop
rule.

**Latest full-EU runs (14 November 2026, dev ffb8a0b).** Farm-to-Fork 2030 converged in 14 iterations (4,222 s on 2
cores), mean absolute deviation from CAPRI's published results (JRC121368) 4.74 points over 20 indicators (README §8); Green
Deal 2030 in 20 iterations (3,222 s), against the project lead's CAPRI run of the same scenario: activity changes within
a mean 3.7 points of CAPRI's (the same sign for 83%), EU producer prices at a median 0.75 of CAPRI's changes. No
regional solve non-optimal at the end in either run. The Green Deal pair with K152-K155 (15 November 2026): 17
iterations (4,900 s), activity changes within a mean 3.5 points of CAPRI's (89% the same sign); with K156-K157 as
well: 18 iterations (4,710 s), a mean 3.3 points (91% the same sign), EU producer prices at a median 0.82 of CAPRI's
changes.

**The market against CAPRI's own market (14 November 2026).** At CAPRI's calibration point (Test A, against CAPRI's
dump of its market model) prices of 2,160 cells are within 1.5e-4, 16,728 trade flows within 1e-3. Given CAPRI's own
Green Deal supply and feed demand, the market's changes of the EU's prices are within a median 0.08 points of CAPRI's
(95% within 0.64), of all market prices 0.04 (0.53): the market's equations and data reproduce CAPRI's response,
which points the full run's Green Deal price gap above to what the supply side passes to the market (production and
feed demand), not to the market itself. Found there: KNOWN_ISSUES K150 (the non-EU regions' raw milk base;
fixed 14 November 2026).

**The Green Deal gap analysis (14-15 November 2026).** Against the project lead's CAPRI Green Deal run, four
departures in the supply models were found and fixed (KNOWN_ISSUES K152-K155): the animals' ammonia options held at
their initial shares as in CAPRI's capmod runs (ghgTechAmmEndog 0); the mineral N's loss share as CAPRI's variable in
NUTNED_; CAPRI's 2030 base mineral N per crop; and the crops' technology mix columns and the dairy and cattle splits
able to move in both directions (since 8 November no scenario could move land to CAPRI's low-yield technology). The
full Green Deal pair with them (15 November): activity changes within a mean 3.5 points of CAPRI's (89% the same
sign; member states 9.3 points, from 12.2), EU crop production close to CAPRI's; herds and animal prices move less than
CAPRI's (beef price +13.9% against +20.1%), the next gap to trace. Two more found there (K156-K157, below): with them the beef price +15.1%. Then K158 (the idled histosol area on the current land, below): Ireland's IR02 follows CAPRI's turn of arable land into grassland, the EU grassland land type +1.1% (CAPRI +1.2%). The Farm-to-Fork figures above predate K152-K158.

**In progress.** The market as one system in CAPRI's form (docs/dev/MARKET_SYSTEM.md): built, checked against the
default solve, and solving seven supply shocks within 2.5e-8 of it; an option (`market.solver = "chain"`); the
fixed point stays the default until D2 (CAPRI's full list of non-EU supply countries), when the chain becomes it. CAPTRD-MOD, CAPRI's trend projection
(docs/dev/CAPTRD_MOD.md): the member states' estimation (estimate_ms.gms) ported and checked on five member states, the
NUTS 2 stage begun.

**Future (not scheduled).** Base-year update (Phase 2; needs a newer CAPRI release). CAPRI's mitigation options not built
yet: legume share, tillage, buffer strips, urea substitution, biodiversity options, biochar (KNOWN_ISSUES K93;
linseed, nitrate and 3-NOP are in). The Nitrates Directive minimum shares
are built and not applied, as in CAPRI's Green Deal runs (NDtech off in their settings; KNOWN_ISSUES K51). Anaerobic
digestion, leaching and winter cover are in (docs/AD_SPEC.md, docs/N_CASCADE_SPEC.md); in the NLP form the winter
cover share is chosen by the regional model with CAPRI's cost curve, the Farm-to-Fork requirement as its floor
(docs/WINTER_COVER.md).

**Open.** The open issues are listed, with their status, in docs/KNOWN_ISSUES.md; among them K13 (the Farm-to-Fork
milk price, +22% against CAPRI's +1%: our dairy block and market are CAPRI's own parameters; CAPRI's Farm-to-Fork
dairy market results are needed), K65 (the cattle member splits and per-sex young-animal markets), K129 (Romania's
RO05 under the Green Deal, above). The equations of CAPRI's market model still to port (docs/dev/MARKET_EQUATIONS_INVENTORY.md):
the rest of CAPRI's bounds and fudge equations (the start bounds, the widening and ProdFudge_ are written,
`market.bounds = "capri"`, not yet tested in a solve; FeedFudge_, ProcFudge_ as CAPRI's, ProdPriceFudge_ and
tradeFlowFudge_ to write; docs/dev/MARKET_BOUNDS_PLAN.md), the Armington extensions, the intervention stocks and
subsidised exports, LULUCF in the market, the market regions' crop areas and yields.

## 16 November 2026 — the grassland split of the need (K160); the market under CAPRI's bounds (DEP-50)

- **K130 closed:** the catch crops' cost per ha is computed by CAPRI's own rule for every region (policy/define_greening_limits.gms: 25% of the cheapest cereal's and OFAR's average base coefficient, 50% for seed, x TF_I, at the member state's 2030 unit values), not read from CAPRI's reported TOIN; the rule reproduces CAPRI's 2030 TOIN of CATC in every unit it reports, and the 250 regions' costs are unchanged (to 1e-14).
- **K167:** the base manure trade is a level of the region, as CAPRI's ManureNPK_ and N surplus
  (`supply.manure_base_trade = "capri"`; "shares" the former form): an animal's manure applied and its N-surplus term
  are its full manure, a hectare of crops brings no manure of its own, the base trade is a constant of the region's
  balance (accounts, N-surplus row, ManureNPK_, export cap). Identical at the base point. At CAPRI's Green Deal prices
  (33 Spanish and Polish units) the trade's mean gap to CAPRI halves (2.04 -> 1.06 kt N, correlation 0.93 -> 0.99),
  Cataluña's net exports turn as CAPRI's (+12.0 -> -2.3 kt, CAPRI -8.9) and its herds fall (pigs -4.2 -> -7.1%, CAPRI
  -11.3); herds' mean gap 3.81 -> 3.50 points.
- **K168:** durum wheat takes half of the wheat market's relative price change, as CAPRI's arm/set_prices.gms
  (model_price_follows.csv share 0.5); it took all of it.
- **K169:** an output's unit value moves by the absolute change of its market's producer price, as CAPRI's
  arm/set_prices.gms (`supply.price_transmission = "capri"`): the factor PPRI0 / UVAG0 per member state on the market's
  relative change (price_transmission_2030.csv; soft wheat in Italy and Greece 1.2, Greek raw milk 1.6, sheep and goat
  milk 0.15 to 0.91, olives, paddy rice). The model moved every output by the market's relative change.
- **K170:** the Green Deal's catch-crop requirement on CAPRI's area (UAAR less the crops under winter cover by the
  shares as given, in practice the whole UAAR; `supply.cover_crop_requirement_area`), and in the Green Deal group's
  scenarios the winter cover option's share fixed as CAPRI's FixMiti (`supply.greendeal_winter_cover`). At CAPRI's
  Green Deal prices (33 Spanish and Polish units): catch crops 1.86 -> 4.15 million ha (CAPRI 4.19), fixation as
  CAPRI's, herds' mean gap 3.50 -> 3.11 points, ES41 durum -8.3 -> +26.3% (CAPRI +42.2).
- **K171:** the results pages' baseline check compares like with like: market prices with CAPRI's member states'
  market prices (median 0.6% off, was a "relative price" gap of 12% against another CAPRI price), animals in CAPRI's
  units (was a 2017-2030 growth over all 250 units); the Green Deal check's prices likewise (CAPRI's member states'
  market prices, not its EU27yr19 unit value).
- **K172:** the 2030 base heifers grow as CAPRI's fattening and replacement heifers (HEIF + HEIR), not the fattening
  heifers alone (they were +4.8% in CAPRI's units, EU). The 2017 bulls' gap (-10.4% in CAPRI's units) open.
- **K173:** the bulls' and heifers' herd PMP terms convert to model heads with the CAPRI level the head ratio is taken on
  (BULF; HEIF + HEIR), not the members' (BULL + BULH; HEIL + HEIH + HEIR): their curvature was 0.61 and 0.87 of
  CAPRI's.
- **K174:** the entitlement cut (K136) in the model's money: CAPRI's cut of 2030 over the deflator 1.2772, as the
  premiums it takes away (Spain 118.06 -> 92.4 EUR/ha). A hectare beyond the trend area lost 1.28 times its area payment.
- **K175:** the fertiliser options' cost in the NLP form on CAPRI's base, the N purchases x (1 + sum (NMIN + EmiCalMin)
  x share) (GHG_Mit_Cost_), not the purchases alone: 10-17% too cheap at the Green Deal's shares; the base unchanged
  (every initial share 0).
- **K176:** the land's credit under the per-ha N-surplus target is the target per ha (CAPRI's MAXS); since K167 it was
  the N row's right-hand side per ha, which holds the region's base manure trade (ES42 20.2 against 29.5 kg N/ha,
  Cataluña 155 against 93). At CAPRI's Green Deal prices (33 units, with K174 and K175): UAAR's mean gap to CAPRI 0.46
  -> 0.28 points, correlation 0.84 -> 0.90.
- **K177:** the entitlement overshoot keeps its cost, the cut, in the NLP calibration: where the QP's start held the
  base's rounding above the trend area, the calibration put minus the cut into the column's linear term and the
  overshoot was free (about 199,000 thousand ha in BG01, HU32, LV, PL11, PL31, PL41 and RO05). Full-EU Green Deal run
  with K174-K177: EU UAAR +1,294 -> +1,476 thousand ha (CAPRI +2,046), mean gap 0.76 -> 0.63 points; activities' mean
  gap 1.9 -> 2.0, prices' 1.5 (unchanged).
- **K178:** the 2030 runs take CAPRI's 2030 young-animal coefficients (INPANI_ takes DATA(.., "Y")), not the 2017
  ones: tools/build/build_young_animals_2030.py, young_animals_(by_sex_)2030.csv in the baseline's folder, read at the
  2030 market year. Spain's suckler cows 0.83 -> 0.90 calves per head; the EU's 2030 base balances close as CAPRI's
  (piglets were 6.6% short). Full-EU Green Deal run: Spain's suckler cows closer to CAPRI's (ES41 -37.0 -> -35.0%,
  CAPRI -22.4), the EU's -25.5 -> -24.8 (-28.8); activities' mean gap 2.0, prices' 1.5 -> 1.6. Corrected before its
  commit: the heifers' 2030 coefficients are per the model's projected HFRS heads (the builder had projected CAPRI's
  HEIF column; the EU's cows balance at the 2030 base 108 thousand head above CAPRI's flows); the run above was
  before the correction.
- **K179:** the 2030 runs take CAPRI's 2030 manure N, P2O5 and K2O per head (CAPRI computes them from the 2030 rations
  before it solves, capmod.gms l. 1090), not the 2017 ones with the dairy cows' N raised by the milk yield:
  tools/build/build_livestock_manure_2030.py, livestock_manure_{n,p,k}_coef_2030.csv in the baseline's folder, read
  at the 2030 market year (capri_mod/fert/npk.manure_coef_table); the parameter REQ_N_KG_MILK removed. The EU's N
  excretion at the 2030 base 9,471 -> 8,984 kt (CAPRI's EXCRET 8,986; dairy cows -12%). Full-EU Green Deal run with
  K178's correction: the EU's base N surplus +2.5% -> -1.6% of CAPRI's; suckler cows -24.8 -> -23.9% (CAPRI -28.8),
  heifers -12.1 -> -10.2 (-10.3); activities' mean gap 2.0 -> 2.1, prices' 1.6; CAPRI's implied N-surplus duals now
  consistent across animals, 1.25-1.56 times the model's.
- **K181:** the crops' residue pool (CAPRI's fertDistCres_) and the permanent crops' own residues in NUTNED_ follow
  the technology mix as CAPRI's (DATA(MANN) x (1 + p_technFact(MANN, A)), MANP and MANK for P2O5 and K2O): a mix
  column z brings 0.4 x the crop's residues per ha; techn_mix_2030.csv gains mann_diff, manp_diff, mank_diff. Under
  the Green Deal the shift to T2 now takes residues out of the pool as in CAPRI. At CAPRI's prices (six units) the
  N-surplus dual rises toward CAPRI's implied one (FR52 4.52 -> 5.82 against 6.1-6.3; DE21 4.39 -> 5.06 against
  5.9-6.2; ES42 4.69 -> 5.32 against 6.2); the suckler cows' mean gap 5.0 -> 1.9 points, the grassland split's
  8.7 -> 3.1.
- **K182:** the fert_dist report's mineral caps (mine_cap_kg_ha) are the ones the NLP solved with (its "f2f"
  regulations), not the cap spec's, which came from another allocation (FR52 other cereals 72.3 reported against 80.5).
  Reporting only. The support_margin setting's comment now says 0.999 is CAPRI's bound on the slack.
- **K183:** the inhibitor on manure is charged as CAPRI's GHG_Mit_Cost_ charges its manure options, on ManureNPK x
  (1 + incEmiAppl) x (1 + NMAN x share), the manure N at the tail (the fertilisation block's manure pool), not on the
  excreted N (13-38% more in FR52). The first equation written in the equation style (capri_mod/supply/equations/).
  At CAPRI's Green Deal prices (six units) the share rises where it was below its bound (ES51 0.05 -> 0.80, FR52
  0.72 -> 0.86; CAPRI's 0), the N-surplus dual moves by at most 0.04 EUR/kg.
- **K184:** the idled histosols keep the region's deposition, as CAPRI's iHisCr and iHisGr (MANN = AtmDep): in the
  NLP's N residue pool (fertDistCres_) and on the N-surplus row (e_ATMOSD, e_CRESID), and in the accounts.
  At CAPRI's Green Deal prices DE21's deposition is CAPRI's (9.74 against 9.72 kt; before 9.20), its mineral
  N cut moves toward CAPRI's (-14.8 against -15.6 kt; before -14.2), the N-surplus dual 5.06 -> 5.09 EUR/kg.
- **K48 traced (19 November 2026):** the whole EU's supply models at CAPRI's Green Deal product prices clear their
  young-animal markets close to CAPRI's prices (EU_WEST male calves x2.02 against x2.07; full run x1.86): most of the
  Green Deal run's gap in the calves' prices comes with its product prices; the female calves' chain keeps a part of
  its own (EU_WEST x2.19 against x2.33, EU_EAST x1.31 against x1.50). Documentation only.
- **DEP-51 measured (19 November 2026):** the six units at CAPRI's Green Deal prices with CAPRI's Green Deal step
  representation of plant protection (comparison only, not in the model): the technology shift's yield effect DE21
  wheat -2.5 -> -7.8% (CAPRI -8.4), barley -3.3 -> -6.3 (-11.9), FR52 barley -6.6 -> -9.2 (-10.1), Spain little (ES41
  barley -5.5 -> -6.5, -10.7); the areas' gap unchanged; the N-surplus dual lower (DE21 5.09 -> 4.80 EUR/kg). The
  register's DE21 wheat cost corrected to capri-mod's money (about 143 EUR/ha). Documentation only.
- **DEP-51's crop-level part as a comparison switch (the project lead's decision, 19 November 2026):**
  `supply.greendeal_plap_crop_level_capri_step`, off by default, on in capri_mod/settings/capri_comparison.toml: the
  Green Deal step changes each crop's mean plant-protection cost by CAPRI's step less its reference, (PLAP x UVAG(PLAP)
  x (1 + change)[TF_I]/TF_I - Plantp_cost) over the 2030 deflator, instead of the model's own change (supply/policy.py
  `_plap_crop_level_capri_step`); CAPRI's two values from its 2030 reference
  (capri_data/baselines/capri_greendeal_ref/1730/supply/plant_protection_capri_step_2030.csv, 6,684 unit x crop rows,
  tools/build/build_plant_protection_capri_step_2030.py). Test:
  test_greendeal_plap_crop_level_capri_step_moves_the_mean_cost_to_capris_step.
- **K187 (closed, not a gap):** CAPRI's supply model lists ecoSetAside_ and cropDivGreening_ only with %envConst% on,
  and its Green Deal policy file as distributed stops at `$exit` before switching it on; CAPRI's 2030 reference and
  Green Deal step solve with both rows all the same (their marginals in the results: D_cropDivGreening non-zero in
  5,114 entries of the Green Deal step). The rows become the setting `supply.env_const`, true as CAPRI's runs (the
  model unchanged); without them the five units at CAPRI's prices specialise (absolute area gap to CAPRI 786 -> 1,133
  thousand ha). Test: test_greening_rows_follow_capris_envconst.
- **K186 registered (open):** CAPRI's catcMiti_ and the winter cover option's cost scale with the current land, the
  model's with the base crop area; no effect in the Green Deal step (its winter cover share fixed, CATC free).
- **K188:** the catch crops take CAPRI's reference form at the calibration point and in every run without an
  emission tax (`supply.reference_winter_cover = "capri"`): the CATC activity at its input cost, without its BioFix N
  in the residue pool, as CAPRI's 2030 reference has no mitigation options (%ghgAbatement% off; in its 82 EU units
  with catch crops their input cost is 0.3 x the ecological set-aside rule's dual). Where they fill the rule, its
  multiplier at the base is now CAPRI's, so fallow and set-aside carry its support and lose it when the Green Deal's
  catch crops make the rule slack. At CAPRI's Green Deal prices (five units): Alentejo's fallow 18.2 -> 3.1 thousand
  ha (CAPRI 3.3), set-aside 20.6 -> 11.7 (11.6); IT32 set-aside 62.9 -> 36.8 (34.5); PL61 fallow 60.1 -> 40.8
  (40.1); the five units' absolute area gap 528 -> 399 thousand ha. The full-EU Green Deal run with the Bonn settings
  (runs/full_gd_k188_cmp.pkl, 27 iterations): in the 65 units where CAPRI's rule binds FALL + VSET +2,493 -> +2,356
  thousand ha (CAPRI +2,365); EU fallow +93.1 -> +91.3% (+90.9), pulses +0.8 -> -0.9% (-0.8); activities' mean gap
  1.1 -> 1.0 points, member states' median gaps 1.47 -> 1.33 on average; producer prices' mean gap 1.2 -> 1.3 (the
  cereals' price changes 0.1-0.3 points lower). Test: test_catch_crops_take_capris_reference_form.
- **The equation refactor merged (branch refactor/supply-equations, blocks N1-N15):** each CAPRI equation the model
  ports is a named function with CAPRI's name, file and lines, its GAMS statement in the docstring, the project's
  notation and the departures (capri_mod/supply/equations/supply_model/, one module per block of supply_model.gms);
  the builders call them. Results unchanged: each block's gate identical, and on the merged code the five-unit probe at
  CAPRI's Green Deal prices is identical to K188's (tools/check/compare_pickles_exact.py: only the run's metadata
  differ). docs/dev/supply_equations_inventory.csv gives each equation of CAPRI's simulation model its status; the
  refactor's findings for the main line are K189 (open).
- **CAPRI star 3.0, not the July 2026 release, for the citations:** the refactor quoted and cited CAPRI from
  course_capri_git/gams, which is CAPRI's July 2026 release (Docker image caprithuenen/capri:latest; supply_model.gms
  5,631 lines), not star 3.0, the code of the project lead's runs (5,557 lines); so did the inventory of 19 November and
  some main-line entries since 16 November (K184-K186). Corrected: the inventory rebuilt from star 3.0 (228 equations,
  162 in the Green Deal step), the line citations moved to star 3.0's lines, and the three quoted GAMS blocks whose
  text differs re-quoted from star 3.0 (GHG_Mit_Cost_'s UAA base, the loss cascade's winter cover terms, the catch
  crops' bound in place of the release's Tot_soilCov_). The code is the star 3.0 port, so no result changes.
- **K187 corrected:** star 3.0 lists ecoSetAside_ and cropDivGreening_ without a condition (supply_model_e_list_linear.gms
  l. 231-232), so they are in its 2030 reference and Green Deal step, as the results' marginals show; only the July
  release ties them to %envConst%, which the Green Deal step does not set (its eight envConst rows are empty).
  supply.env_const stays true.
- **The refactor's checks against star 3.0 as tools:** tools/refactor/check_gams_quotes.py (every quoted CAPRI GAMS
  block in the refactor's modules is star 3.0's text, at its cited line within 3) and check_gams_citations.py (every
  line citation next to an equation's name holds that equation in star 3.0), run by
  capri_mod/tests/test_refactor_checks.py where capri_sources/gams is star 3.0 (skipped otherwise). The plan of the
  refactor's second phase, CAPRI's market equations: docs/dev/MARKET_EQUATION_REFACTOR_PLAN.md.
- **The CAPTRD builders and build_rd_inputs on star 3.0:** build_captrd_globiom_sets, build_captrd_aglink_sets,
  build_captrd_agriprod, build_captrd_national and build_captrd_biofuel read capri_sources/gams (star 3.0) instead of
  the course copy (course_capri_git, CAPRI's July 2026 release, deleted 20 November 2026); build_rd_inputs and
  build_captrd_biofuel read their data files from capri_sources/dat_local (the project lead's star 3.0 installation;
  docs/EXTERNAL_SOURCES.md). The GAMS set reader (tools/lib/gams_sets.py) follows an $include written with Windows
  separators, as star 3.0's baseline/aglink2023dgAgri_sets.gms l. 32 writes it. Rerun, every output is as committed
  except one statement's text in the Aglink sets' _unparsed.csv (fao_codes_new.gms l. 24, a path with backslashes in
  star 3.0); the data are unchanged. The four rural-development GDX files build_rd_inputs reads are in the raw set
  nuvolaTeam/capri-mod-raw as Parquet (capri/dat/policy/, capri/dat/baseline/; 174 CAPRI files,
  tools/pipeline/capri_raw_manifest.json).
- **K189 sorted; ARTIF in the land market:** the refactor's porting differences sorted from the code and the data
  (docs/KNOWN_ISSUES.md K189): most are in the reported accounts only or have no effect in the Green Deal step (the
  2030 base land equals CAPRI's in all 250 regions; CAPRI's step has no genet_rep option; the rations hold CAPRI's 12
  feeds, all flexible; CAPRI's straw losses are positive in every region). The one with a measured effect, artificial
  land held at its base, is ported: ARTIF is a column of the land market with CAPRI's bounds and its 0.997 floor under
  the landscape floor (supply/prep_sim_luc.gms l. 586-612), in the total-land row and in the LUC accounts. Five-unit
  Green Deal probe: the 2030 base unchanged; ARTIF +2.90 thousand ha in ES11 (CAPRI +2.69), +1.96 in ES24 (+2.11),
  +2.13 in ES41 (+1.73), +2.48 in FR61 (+2.41); the land types' absolute gap to CAPRI over the five units 148 -> 99
  thousand ha. Test: test_forest_and_other_land_keep_capris_bounds.
- **K190, the grassland need took CAPRI's split twice:** the data's need per ha (CAPRI's reported 2030 need per crop)
  already carries NUTNED_'s SQRT(1 +/- 0.2) for intensive and extensive grassland; K160 applied it a second time. The
  model takes the data's need as it is (fertilisation.py, phosphorus.py; the factor and GRASS_NEED_YIELD_SHIFT
  removed). ES41's base manure K on grassland was 53.6 against CAPRI's 42.0 kt. Five-unit Green Deal probe: the base
  unchanged; intensive grassland falls less (DE21 79.7 -> 110.3 thousand ha, CAPRI 71.6; ES41 193.6 -> 331.3, CAPRI
  203.3), so further from CAPRI's: the double count stood in for another cause, now open in K190. Test:
  test_the_grassland_need_carries_capris_split.
- **K190 followed up:** the grassland's technologies are ruled out as the cause of CAPRI's stronger intensive-grassland
  response (CAPRI's grassland has the standard technology only, in its calibration and its Green Deal step); next lead
  the N-surplus dual gap.
- **K191, the crops' N removal and fixation from CAPRI's simulation data:** the gross N balance's removal (e_EXPPRD)
  and fixation (e_BIOFIX), which the Green Deal's N-surplus row takes, were CAPRI's reported NITF plus its reported
  fixation; CAPRI's simulation rebuilds them in fert/fertned.gms (the year's yield x the output's N content and its
  residues') with fert/fertpar.gms's fixation rates (the member states' grassland rates, other arable fodder's legume
  mix). For grassland the reported values were not those: the reported NITF carries NUTNED_'s SQRT(1 +/- 0.2) split and
  the report gives extensive grassland intensive grassland's fixation, so intensive grassland's relative credit in the
  row was almost twice CAPRI's (DE21 -79.8 against -45.6 kg N/ha). Ported as named functions
  (capri_mod/supply/equations/fertned.py, fertpar.py, def_gascoeff.py) and computed by
  tools/build/build_capri_crop_n_coefs.py on sim_ini_21730's DATA (new columns data_nitf, biofix_rate, data_mann); every
  unit's removal is CAPRI's EXPPRD within 0.1%. With it the set-aside aggregate SETA no longer counts twice in the
  removal's and residues' scaling (ES41 6.6%). Six units at CAPRI's Green Deal prices: the 2030 base unchanged; the
  N-surplus dual DE21 7.98 -> 5.49, ES41 6.37 -> 5.77, ES42 6.32 -> 6.13 EUR/kg (CAPRI's 5.75, 5.53, 5.70); the
  grassland split at CAPRI's in ES41, ES42 and FR52, DE21 intensive -48.5% (CAPRI -54.8); mean gap to CAPRI's changes
  crops 17.7 -> 12.1 points, herds 2.40 -> 1.33. Test: test_the_crops_removal_and_fixation_are_capris_simulation_data.
- **CAPRI's manure pool market solved as CAPRI solves it (DEP-17):** m_mPoolMarket "using nlp maximizing
  v_mPoolBenefits" (simu_manure_market.gms l. 160): CAPRI's variables and its four rows e_mPoolExcessSupply,
  e_mPoolSurplus, e_mPoolClear, e_mPoolBenefits as named functions (market/equations/manuremarket/
  declare_manure_market.py), IPOPT for CAPRI's CONOPT, started from the clearing before, the price the dual of
  e_mPoolExcessSupply (coupling/manure.py _pool_market_nlp; outer_loop.manure_pool_solver "nlp", the default; "qp" the
  convex QP with Clarabel of before, which needed the problem convex). On convex problems the same clearing (prices
  within 1e-9, shipments 1e-7: test_manure_pool_nlp.py). The trade cost constants, which the model recomputes at each
  clearing and CAPRI calibrates once, measured: they hold in the baseline and move in the Green Deal by about the
  region's N-surplus dual (DE21 5.1 EUR per kg N, PL51 2.0), P and K's not; registered in DEP-17.
- **CAPRI's fixed trade cost constants as a switch (DEP-17):** outer_loop.manure_pool_trade_consts "capri" holds the
  constants of the first clearing (the calibration point), with CAPRI's stop test on the changes between clearings and
  its losf (the regions' trade less the market's plan) reported. Five units: it does not converge and the regions' net
  N exports grow to 85 kt (CAPRI's own changes a few kt), so something of CAPRI's form is still missing; the default
  stays "solution" until it is traced (the project lead's decision: CAPRI's form to become the default). Traced 21
  November 2026 without finding it (units, the rows the trade enters, the trade bounds and the slope's documented units
  checked; CAPRI's form as written implies the same gap): parked, documented in DEP-17.
- **K189, the crops' N and P terms move with the yields as CAPRI's data do:** CAPRI reruns fert/fertned.gms after the
  scenario's yield shifts and each price-driven yield update (supply/endog_yields.gms l. 139, 148), so the need, the
  removal (e_EXPPRD) and the fixation (e_BIOFIX) follow DATA(crop, FNUT) = min(MAXF, max(15, O_HP x need per t + straw
  x its content)) and the residues (e_CRESID, the residue pool, the permanent crops' own residues) fertned's MANN;
  only its in-solve yield factors and technology variants multiply the rows. The model moved removal, residues and
  fixation by y / y0, left the fertilisation block's residue pool and own residues fixed, and took the need's factor
  from linear shares of the reported need (pulses and most sugar beet at a bound, fruit, olives and textile crops at
  the floor as moving). Ported: fertned's arguments per region, crop and nutrient from sim_ini_21730
  (capri_crop_fertned_parts_2030.csv, build_capri_crop_n_coefs.py), fertned_at_yields, O_HP_yieldGrowth and
  p_technFact_MANN (capri_mod/supply/equations/fertned.py), need_yield_factor and fout_yield_change (fert/npk.py), used
  by the N and P accounts, the N-surplus row, the fertilisation block and the mix columns (CAPRI's variant factors on
  top of the current yields: removal, residues, fixation x (1 +- 0.2), the need x SQRT(1 + y)(1 + y) over its mean);
  techn_mix_2030.csv's mann_diff as fertned sets it, 0.4 x (MANN - deposition) / MANN (it was sim_ini's 0.4). Removed:
  npk_crop_coefs_2030.csv's main_share and straw_share and the three converted statements only they used. Six units
  at CAPRI's Green Deal prices: the base unchanged; the N-surplus dual DE21 5.49 -> 5.32, ES41 5.77 -> 5.69, ES42 6.13
  -> 6.08, FR52 5.81 -> 5.41 EUR/kg (CAPRI's 5.75, 5.53, 5.70, 5.12); crops' mean gap 12.06 -> 11.79 points, the
  technology shift at 0.79 of CAPRI's (0.72), herds 1.38 -> 1.44 (FR52). Tests: test_need_yield.py,
  test_the_crops_n_terms_move_with_the_yields_as_capris_data, test_techn_mix.py.
- **K189, the animals' per-head terms measured:** in CAPRI's Green Deal step the members of an animal (DCOL/DCOH,
  BULL/BULH, the heifers, the calves) change their premiums per head alike; their other inputs and other costs differ
  by -6.3 to +2.7 EUR per head, 1% of their output value difference at the median (12% at most). Not ported (to decide).
- **K191 corrected:** the rebuilt MANN's rows outside 0.5% are fallow (reported MANN 1.2 x deposition) and cereals
  (1-5%, the straw), not rice and tobacco; PRET checked as fertned's DATA(PHOF).
- **The milk for feeding as CAPRI's balance (K189):** CAPRI's COMF and SGMF are non-tradable outputs of the cows and the
  milk sheep and goats, fed as FCOM and FSGM, in SUPBAL_ with CAPRI's losses (use <= output), valued at the balance's
  dual. In 2030 runs the model writes them as fodder balances (milk_for_feeding_2030.csv from CAPRI's 2030 reference,
  tools/build/build_milk_for_feeding_2030.py; projection/prices.py; livestock.py; the NLP's inequality); before, the
  rations priced the milk at 0 and nothing tied it to the cows. ES41's 2030 base: use = output = 271.56 thousand t,
  dual 120.4 against CAPRI's 119.8 EUR/t. Five-unit Green Deal probe: herds and young-animal prices unchanged within
  0.4 thousand and the third digit, so not K48's cause. Test: test_milk_for_feeding_is_capris_balance.
- **The full-EU pair at dev bb3b592 (21 November 2026, capri_comparison.toml):** the Green Deal converged in 30
  iterations (6,845 s); against CAPRI's Green Deal step, beside full_gd_k188_cmp: the crops' mean gap 1.08 -> 0.85
  points, the herds' 1.0 -> 0.7, the EU producer prices' 1.3 -> 0.8, the model / CAPRI median 0.87 -> 0.93. The
  Farm-to-Fork converged in 16 iterations (4,759 s); its mean deviation from JRC121368 over the 20 indicators 7.06
  points (the 14 November run at the default settings, before K152, 4.77): prices higher (cereals +17.8%, beef +44.5,
  milk +29.9; JRC121368 +8.2, +24.1, +1.1), ammonia -19.5% (-33.0). The runs differ in their settings and in 59 inputs; found there: K192, the run held every
  ammonia option at its initial share (how much of the gap it explains is to be measured in the next run).
- **K192, the scenario's endogenous-technology switches reach every regional model:** the run set them
  (set_mitigation_scope) on the models that existed, and a run's first call comes before its models are built, so the
  models took the global [endotech] values; the Farm-to-Fork run's ghgTechAmmEndog 1 (JRC121368's, K152) was not
  applied and its 19,303 ammonia option cells stayed at their initial shares. The switches are now kept and set on
  each model built (supply_module.py _set_mitigation_scope_of). The Green Deal runs are not affected (ghgTechAmmEndog
  0, the global value). Three-unit Farm-to-Fork probe (4 iterations, not converged): the options move (DE21 pig
  fattening's high-efficiency spreading 0.15 -> 0.80), the N-surplus dual DE21 7.95 -> 3.84 EUR per kg N, FR52 21.95
  -> 14.49, NL22 16.97 -> 9.86. Test: test_the_runs_endotech_switches_reach_the_models_built_later.
- **K186, the catch crops on the current land:** with the winter cover option a choice (the emission tax runs) the
  catch crops are catcMiti_'s share times the current land and GHG_Mit_Cost_ charges the option on that land, as
  CAPRI; the land is the fertilisation block's land columns, written U + (L - L0) so that the base stays the
  calibration's (U and L0 within 7.4e-5 of U in DE21, 2e-15 in FR52 and PT18); winterCover_, ecoSetAside_ and the
  BioFix N in fertDistCres_ take that area. The Green Deal group and the reference form (CATC CAPRI's free activity)
  are unchanged. Three units at the carbon tax of 50 EUR per t CO2-eq: the base identical, the catch crops 57.910 ->
  57.888 thousand ha, activities within 0.006 thousand. Test: the carbon tax run of
  test_manure_market_and_ammonia_options_in_every_eu_solve.
- **K193, the emission tax runs' results table:** the run's abatement block (the tax) declared in results_items.csv;
  the carbon tax runs stopped after their pickle, at the table. Test: test_an_emission_tax_runs_table_is_written.
- **K48 probed at CAPRI's young-animal prices (21 November 2026):** the whole EU's supply models at CAPRI's Green
  Deal product and young-animal prices (a diagnostic run, nothing changed): the young animals' values per head and
  the calves' base balances are CAPRI's; at CAPRI's prices EU_WEST has 129.6 thousand female calves (1.4%) and 183.1
  thousand male calves (2.0%) more than its reference balance, with its suckler cows -23.7% against CAPRI's -28.0%
  (416 thousand head, France 236, Spain 113). The female calves' gap of its own is thus the suckler cows' Green Deal
  response in France and Spain, to trace with CAPRI's margin breakdown.
- **K194, the low-N feeding option on CAPRI's 2030 requirements:** CAPRI's 2030 simulation takes p_animReq (after
  the 2030 baseline's feed calibration, the fedtrm files), p_animReqLit and p_animExcrProtCorrFact from sim_ini_21730
  (capmod.gms leaves its own requirement block off in a simulation); build_lownfeed_effects.py took CAPREG's 2017
  correction factors and res_17's MANN, CRPR_EXPT and levels. Now sim_ini's (low_n_feed.gms's statements as named
  functions). DE21's dairy cows -0.93% manure N per adopting head (was -3.26%; CAPRI's Green Deal: DCOL -1.91%, DCOH
  none), FR52's -4.00% (-8.10%). The project lead's fedtrm files (34 countries, outside git) turned out to be already
  in sim_ini. Removed: anim_req_corr_2017.parquet. Test: test_lownfeed_2030.py. Effect on the dual not yet measured.
- **K189's per-head terms ported (the project lead's decision):** under the Green Deal's input change every CAPRI
  activity's INPO coefficient moves by the region's percentage, so the members a cattle or dairy split moves heads
  between change by their own INPO (CAPRI's RESTI change per head is mitiCost plus exactly that INPO change); the
  intensity tables carry dinpo_rel (dinpo_rel_2030) and the split columns the animal's INPO change per head times it
  (livestock.py _split_inpo_change). Test: test_split_inpo.py. Effect not yet measured.
- **DEP-51's T1 - T2 part as a comparison switch (the project lead's decision):** CAPRI's 2030 reference and its
  calibration (5_aggregates) had no T1 - T2 plant-protection cost, its Green Deal step (stage "none", p_technFact PLAP
  +-0.4) has one. supply.greendeal_plap_mix_capri_step (off by default, on in capri_comparison.toml) adds plap_diff x
  (CAPRI's step's cost of the crop less the model's change of it) to each mix column's linear term in the Green Deal
  group's solves (policy.py _plap_mix_capri_step), the form the two calibrations give. Test:
  test_greendeal_plap_mix_capri_step_adds_capris_t1_t2_cost. Effect not measured (no runs).
- **K195, CAPRI's step's plant protection at the member state's UVAP:** p_linObjeCont values PLAP at the member state's
  UVAP of the simulation year (define_objc.gms l. 40-44; UVAP(BAS) x p_infl^13), and
  plant_protection_capri_step_2030.csv took dataOut's regional UVAG (0.72-1.37 of it over the rows, 4.7% on average
  by area). Rebuilt from sim_ini_21730 (p_infl added to the export); column plap_uvap_eur_ha; Turkey's regions,
  without a UVAP of PLAP in sim_ini, dropped. Changes the crop-level switch's values; effect not measured.
- **K48 concluded, K196 registered (21 November 2026; documentation):** the whole EU at CAPRI's Green Deal product
  and young-animal prices at 8859b15 (capri_comparison.toml, 12 iterations), the suckler cows' first-order conditions
  set against CAPRI's breakdown (dataOut D_*) in nine units. Per head the market and premium terms are within 6-20 EUR
  of CAPRI's, the manure's nutrient value 4-35 lower, and the N-surplus row 26-108 EUR less costly: its coefficient is
  CAPRI's (MANN), its dual lower. CAPRI's dual, recovered from its results (an animal's D_PROV change over its MANN, the
  same for its twelve animal activities within 1.7% at the median), is 1.11-1.32 times the model's in these units; over
  the EU the suckler cows' gap follows the ratio (correlation -0.72 at CAPRI's prices, -0.66 in the converged full run
  at bb3b592, where the median ratio is 0.89). K48 closed (the young-animal block is CAPRI's); K196, the N-surplus dual
  below CAPRI's, open. Found with it: the 12-iteration probes at CAPRI's prices end with the manure pools out of
  balance (export changes above import changes by 192-204 kt N; the converged full run 29 kt), which lowers their
  duals.
- **The Spanish technology shift concluded (21 November 2026):** in the same run (both DEP-51 comparison switches,
  K191, K189's yield factors, K195) the shift's yield effect is 0.975 of CAPRI's over nine units, area-weighted (ES41
  0.94, ES42 0.94, PT18 0.91, DE21 1.13; mean gap 1.2 points; 2.47 over six units on 19 November); ES41's potassium need dual stays at
  the purchase price (0.568 EUR/kg, base and Green Deal; 0.142 in the Green Deal before), PT18's other arable fodder
  -7.7% (CAPRI -5.7; -19.0 in the Bonn-settings run of 20 November). Left: ES42's rye area +17.6% against CAPRI's +0.7% (its shift -8.5 against
  -11.4%), with the N-surplus dual (K196).
- **The Green Deal standing check at b30fa20 (21 November 2026):** the full-EU Green Deal with capri_comparison.toml
  (runs/full_gd_b30fa20.pkl, converged in 29 iterations, 5,156 s; the baseline's market supply Hessian read from the
  cache of the identical baseline), against the run at bb3b592 with the same file (the changes between them that act
  in the Green Deal: K194, K189's per-head terms, DEP-51's T1 - T2 switch, K195; K192 and K186 do not act there; their
  shares not separated). Against CAPRI's step:
  EU producer prices' mean gap 0.8 -> 0.5 points, model / CAPRI median 0.93 -> 0.97 (the cereals within 0.4 points:
  barley +11.1%, CAPRI +10.8; rye +14.6, +14.7; beef +18.4, +20.0; milk +10.6, +11.2); EU activities' mean gap 0.7 ->
  1.0 points (closer: soft wheat -2.1%, CAPRI -1.9; barley -3.8, -3.8; rye -11.0, -11.9; sugar beet -0.3, +0.1;
  further: intensive grassland -49.7, -54.8 (-51.9 before), extensive +46.6, +51.8 (+48.8), set-aside +75.4, +79.5
  (+76.9), pulses -3.3, -0.8 (-1.7), oats -2.9, -0.9 (-1.3)); herds within 0.3 points of before (suckler cows -28.1,
  CAPRI -28.8); member states' median gaps 1.10 -> 1.08 points on average. The N-surplus dual 0.889 -> 0.849 of
  CAPRI's at the median (K196; the changes not separated, the T1 - T2 switch the likeliest part: it lowered the dual
  in the probe of 19 November); the grassland split's larger gap goes with it.
- **K192 measured in the full Farm-to-Fork run (21 November 2026):** the full-EU Farm-to-Fork with capri_comparison.toml
  at 6eff275 (runs/full_f2f_6eff275.pkl, converged in 16 iterations, 4,569 s; 6eff275 is bb3b592 with the K192 fix
  alone, so the difference is K192's), against the run at bb3b592 and JRC121368. The ammonia options are choices now (JRC121368's ghgTechAmmEndog 1): covered manure
  storage 8.6 -> 30.0% (Table 17: 34), air purification 0 -> 10.0 (10), low-emission housing 16.4 -> 18.8 (12),
  low-emission spreading 42.2 -> 89.3. EU ammonia -19.5 -> -42.6% (JRC121368 -33.0: now 9.6 points beyond it), manure
  N2O -28.6 -> -22.3 (-3.2). The options' N kept lowers the N-surplus dual (median over the 214 units with a binding
  target 6.63 -> 5.48 EUR per kg N), and the livestock side moves towards JRC121368: beef price +44.5 -> +38.5 (+24.1),
  pork +35.7 -> +30.3 (+43.0), poultry +33.6 -> +28.3 (+18.0), milk +29.9 -> +26.6 (+1.1); beef animals -23.4 -> -21.1
  (-17.7), pigs -18.0 -> -16.9 (-14.3), dairy cows -4.3 -> -3.9 (-10.1); N surplus -34.6 -> -34.9 (-33.5). Mean
  absolute deviation from JRC121368, 20 indicators, 7.06 -> 6.45 (with ammonia 7.36 -> 6.60).
- **K196, the N-surplus dual's port check (21 November 2026):** the options acting on the N-surplus row checked
  against CAPRI's code; two parts were not CAPRI's form. (1) The fertiliser options' calibration (DEP-30, K77): the
  first-order condition at the initial share of 0 now leaves CAPRI's relSubs0 x costParLin (the early adopters'
  subsidy, envind/ghgMiti.gms l. 731, 900-906) with the model's own value of N; the form of 31 October set it to zero
  (`supply.fert_option_cal_relsubs0`, default true; false the former form; equations/ghgmiti.py). (2) The inhibitor
  on manure's over-fertilisation restriction (restMitFert, l. 531-543) and the value of the manure N it saves
  (p_manureShadVal, l. 870-877) on CAPRI's availability of excreted manure N; the restriction binds in no region. In
  two six-unit Green Deal probes at CAPRI's prices (12 iterations) the dual does not move (median 0.966 of CAPRI's with
  and without (1)); the inhibitor on mineral N moves towards CAPRI's in four units (ES51 0.257 -> 0.141, CAPRI 0.039;
  NL22 0.536 -> 0.459, 0.292), away in FR52 (0.575 -> 0.482, 0.575); the inhibitor on manure stays where CAPRI has none
  (FR52 0.862, IT20 0.965). The dual's gap stays open (K196).
- **CAPRI's manure output functions ported (24 November 2026; K179):** feed/req_or_man_fnc.gms in its manure mode
  (%1 = man, PART I and PART III), as capri_mod/feed/equations/req_or_man_fnc.py: one function per CAPRI statement
  block with its GAMS quote (the stocking rate; per animal activity the mean live weight, the days, the daily gain,
  MANP and MANK from CAPRI's fixed manure contents, the literature crude-protein requirement p_crprReq; MANN =
  max(0, p_crprReq x p_animExcrProtCorrFact / 6 - CRPR_EXPT) by technology). Its literal tables (feed/feed_decl.gms:
  p_NutContManureKgM3, p_addExcrPerkgMilk, p_carcassShare, p_startWgt, p_reqfcnlim; CAPRI's p_LUUnits) in
  capri_data/2017/feed/req_or_man_params.csv (tools/build/build_req_or_man_params.py). Checked on the 2030
  Green Deal reference run's start (sim_ini_21730 at "Y"; tools/check/check_manure_output_2030.py): CAPRI's 2030
  MANN, MANP and MANK in every unit (but the member states' sum rows) and all 18 animal activities, relative
  differences below 3e-14; on CAPREG's 2017 data the 2017 MANP and MANK of the NUTS 2 units to 3e-7. The fattened pigs'
  requirement tables p_pigsReqHighWgt and p_pigsReqLowWgt from CAPRI's dat/feed/porkreq.gms (the project lead's file
  of 24 November 2026, capri_sources/dat/feed; in the raw set as capri/dat/feed/porkreq/). For a baseline other than
  CAPRI's; not yet called by the projection (its year's correction factor is open: K179). The text of K179 and
  three comments said CAPRI computes the manure "from the rations" or MANP and MANK "from the feed's P and K":
  corrected (MANN from the requirement, MANP and MANK from the yields, days and weights).
- **CAPRI's requirement functions and a simulation's start requirements ported (24 November 2026; K179; the feed
  calibration plan's S1 and S2, claude/feed_calibration_port_plan_2026-11-24.md):** feed/req_or_man_fnc.gms in its
  requirement mode (%1 = req) as capri_mod/feed/equations/req_or_man_fnc_req.py (per animal activity the days, weights,
  gains and yields, the energy, protein, dry matter, fibre and lysine requirements, the energy components, the feed
  shares and the rations' nutrient densities); capmod/def_requirements.gms (CAPREG's 2017 corrections, the yearly
  technical progress in feeding, the shares shifted with the yield growth), baseline/adjust.gms (the baseline feed
  calibration's corrections, the baseline's feed coefficients as the start) and the requirement blocks of
  capmod/create_sim_ini_gdx.gms (l. 421-461: the shares widened by the feeds' rows, the member states' days) as
  def_requirements.py, adjust.py and create_sim_ini_gdx.py; one function per CAPRI statement block with its GAMS quote.
  The literal tables in capri_data/2017/feed/req_or_man_params.csv (renamed from manure_output_params.csv, the builder
  to build_req_or_man_params.py; added p_NutContFeedRef, p_convFactEnergyUnitsToEnne, p_coeffEnergyForGrowth and the
  columns key4, key5). Checked on sim_ini_21730: the requirement call's literature requirements, days, energy
  components, crude protein and nutrient densities in every regional unit (tools/check/check_requirements_2030.py) and,
  with CAPREG's corrections (reqrel_17<CC>) and the baseline calibration's (fedtrm_21730<CC>defaulta), the start's
  p_animReq, the manure's protein factor, the minimum and maximum feed shares, the production days and DATA's days in
  249 of the 250 units (AL has no calibration file; tools/check/check_sim_ini_requirements_2030.py), relative
  differences below 4e-15. Found on the way: the member states' days at the requirement call are CAPTRD's (DATA
  "TRD"; sim_ini's "Y" days are their regions' aggregates); sim_ini's requirements are def_requirements' times the
  baseline calibration's corrections (DE21's dairy cows: FILG x 2.961, FICO x 0.726, DRMX x 0.991); the feeds' rows of
  p_animReq, 1 from the requirement function times 1.005 a year (about 1.067 at 2030), turn CAPRI's minimum feed
  shares slightly negative and double its maximum shares at the start (sim_ini_21730: DE21's dairy cows' cereals
  minimum -0.0106), ported as CAPRI has it (kept: the project lead, 24 November 2026). The raw set: CAPREG's reqrel_17<CC> of all 35 countries (27 added) and the
  baseline calibration's fedtrm_21730<CC>defaulta of 34 countries (added; CAPRI results, for the checks). Not yet the
  calibration itself (baseline/fedtrm_*, S3) nor the projection's use (S4).
- **K204, the catch crops' BioFix N on their whole area (24 November 2026; from the project lead's comparison of the
  N fixation with CAPRI):** in the runs where the catch crops' BioFix is on (the Green Deal group, an emission tax) the
  regional model counted it on the area above the base share; CAPRI's e_BIOFIX (supply_model.gms l. 1442) and
  fertDistCres_ (l. 1073-1079) count the whole CATC area, and its 2030 reference has none of it (K188), so the base's
  2.0 Mha (about 61 kt N in the EU) were missing from the Green Deal's N inputs, residue pool and N2OCRO. Now CAPRI's
  term (`supply.catch_crop_biofix_area = "capri"`; "increment" the former form). The reported fixation takes the N the
  regional model counts and splits it (n_fixation_catch_crops); the runs' results hold the regional catch crops
  (cover_crops_regional). On the comparison itself: CAPRI's per-crop dataOut BIOFIX leaves the catch crops out (EU
  -28.5% in the Green Deal); with them, as e_BIOFIX has them, CAPRI's fixation moves -0.1%, as the model's did. The
  regional spread of the catch crops is open. A five-region Green Deal probe (PL41, RO04, BG03, ES41, IR02): the
  baseline unchanged; IR02, at its requirement, +2,079 t BioFix N and -1,968 t mineral N; PL41's catch crops 642 ->
  494 thousand ha (CAPRI 318); the requirement is CAPRI's in all five, and the model takes catch crops above it in
  PL41, RO04 and BG03 where CAPRI does in BG03 and IR02 (K204, item 2: the value of the residue N per region). The
  results' item list declares n_fixation_catch_crops (capri_data/codes/results_items.csv).
- **The projection test's EU units (24 November 2026):** test_projection_starts_from_capri_reference_and_calibrates
  summed the EU's 2030 areas over every unit but Norway's; since CAPRI's non-EU supply countries became the default
  the same day (e95681c: the UK, Turkey, the Western Balkans), its soft wheat was 30,462 thousand ha against CAPRI's
  EU27 21,476. The EU's units now by capri_mod.data.definitions.is_eu; the test passes. The model was not affected.
- **The baseline feed calibration's corrections from its solution ported (24 November 2026; the feed calibration
  plan's S3a):** the statements after CAPRI's m_hpdFeed solve (feed/fedtrm_cal_pw.gms l. 762-812: the energy and
  protein requirements recomputed from the solution's ration, the inequality requirements at the lower of the
  requirement and the ration, DRMX at most -1.2 x DRMN) and baseline/fedtrm_fin.gms l. 47-52 (the corrections
  p_animReqCorrFac, the protein factor) as capri_mod/feed/equations/fedtrm_cal_pw.py (after_solve) and fedtrm_fin.py.
  Checked with CAPRI's calibrated feed input coefficients (sim_ini_21730's v_feedInpCoeff) and the port's
  requirements before the calibration (tools/check/check_fedtrm_after_solve_2030.py): every correction of
  fedtrm_21730<CC>defaulta in 249 of 250 units (all requirements and the feeds' rows), the calibrated energy and
  protein requirements and the protein factor of sim_ini_21730, relative differences below 4e-15. What the
  calibration still has to produce is its solution, the feed input coefficients (m_hpdFeed and its priors: S3b).
- **The KKT market supply Hessian measured (24 November 2026):** `market.hessian_method = "kkt"` against CAPRI's
  re-solves on the full EU (the 2030 Green Deal baseline's Hessian): 2,748 s against 2,811 s; the entries above 1e-3 a
  median 4.4% apart (the 90th percentile 94%; some cross-price entries of the cereals of opposite sign); the EU's
  own-price responses within 1-3% but oats (-19%), pulses and rye (-13%). Both are far from symmetric (median
  |H - H'| / |H| 0.96 and 0.92). The default stays CAPRI's method (the project lead, 24 November 2026;
  docs/dev/DEPARTURES_FROM_CAPRI.md).
- **D2 the default (24 November 2026, the project lead's decision; register DEP-7 in its history):**
  `run.supply_countries_outside_eu` defaults to CAPRI's list of its 2030 Green Deal runs, Norway, the UK, Turkey and
  the Western Balkans (250 units; until now Norway alone, 221). Measured like for like before the switch (full Green
  Deal runs capped at 24 iterations): the non-EU countries' activities move to within a mean 0.47 (Turkey), 1.04 (the
  UK) and 0.67 (the Western Balkans) points of CAPRI's changes, from 1.36, 3.64 and 1.63; the EU27 results within 0.13
  points (activities) and 0.17 (prices); the run about 5% longer. The market solve stays the fixed point until the
  chain's full-run comparison with D2 (docs/dev/DEPARTURES_FROM_CAPRI.md). Found by the fast suite with the new default:
  MarketModule.sup_region_of_country did not take a non-EU market region's own code (UK000000, TUR, WBA), so the
  market's own base supply rows (capri_base_supply_rows) stopped the solve; it does now. Tests updated for the default:
  the setting's and the units' tests (test_norway_market.py, test_capri.py: 250 units), and the tests that meant the
  EU's totals now take the EU's units by membership (is_eu; they took every unit but Norway's): dairy output, manure
  CH4, olives, textile crops, the elasticities' provenance; the NUTS 2024 reporting's test on the units its mapping
  covers (the EU's and Norway's); the water accounts' coverage (no irrigation share for Bosnia's and Serbia's units).
  Also: two CSV float reads made exact (build_livestock_n_export_2030.py, of K202; build_feed_bulk_grof.py). README
  §10.4.
- **Income I3, CAPRI's producer surplus at the regional solution (26 November 2026;
  claude/income_i2_i4_plan_2026-11-26.md section 2, register DEP-55, KNOWN_ISSUES K207):** each regional solve records
  the NLP's objective at the solution by part (supply/capri_regional_nlp.py CapriRegionalNLP.objective_parts: per
  column the linear term q0 x y and the quadratic 0.5 y (Q y), QUADRF_ split into the feeds' price, their emission tax
  and their PMP terms CNST + 0.5 SLOP u, and the blocks' (the options, the ration fat limit, the fertilisation) as
  CasADi expressions; the parts add up to IPOPT's objective, a residual of 3e-7 EUR 1000 at most in the mini-EU pair),
  with the NLP form's linear adjustments per column (the fertiliser cost taken out, the emission tax added:
  supply/nlp.py) and the split columns' explicit terms (supply/livestock.py). The income module labels them by CAPRI's
  categories (IncomeDistributionModule.producer_surplus; capmod/report_supply_model.gms l. 207-220 and
  reports/sol_simy.gms l. 2578-2595 ported in the equation style, coupling/equations/report_supply_model.py
  DATA_EAAG_PMPLevl, DATA_EAAG_PMPFeed, DATA_EAAG_PMPLandTrans, sol_simy.py DATA_EAAG_OBJE, DATA_EAAG_agProdSurplus):
  OBJE, PMPLevl (minus QUADRA_ with each column's linear PMP term re-expressed on the income's cost basis, DEP-55),
  PMPFeed, PMPLandTrans and agProdSurplus = MGVA + the three, in SupplyResult.income and the welfare table. Measured
  on the mini-EU Green Deal pair (20 units, EUR million): the solution and the income identical to the previous run's;
  the baseline's PMPLevl 54,491 against CAPRI's 2030 reference's 55,153 (2017 money, a check only; DE11 951 against
  933, ES61 19,632 against 19,625), PMPFeed -1,294 against -726, PMPLandTrans 658,532 against 779,269 (the land
  market's constants are the model's own: levels do not compare). The Green Deal's change against CAPRI's own Green
  Deal run (res_2_1730greendeal_lnds8_..._oth00, the same 20 units, a check only): PMPLevl -41,157 against -43,586,
  PMPFeed +309 against +189, agProdSurplus -42,710 against -44,074. Tirol (AT33) carries most of it in both, -40,790
  against -44,117: the Green Deal's landscape target raises its fallow from 0.012 to 17.6 thousand ha in both runs
  (CAPRI 17.626, the model 17.618) against PMP terms calibrated at 12 ha. The income's change does not compare on the
  mini-EU: CAPRI's Green Deal raises the 20 units' MGVA by 1,491, the mini-EU lowers it by 1,578; the mini-EU is its
  own small market (K83), so the full-EU pair is the check. The income without the emission tax a scenario puts on the
  net revenues (CAPRI's MGVA holds no tax; IncomeDistributionModule.untaxed_net_revenues; no effect without an
  emission tax). Found while tracing the income's level per activity (K207): CAPRI's other animals (OANI, 1,305 of the
  20 units' 1,704 EUR million below CAPRI's 2030 income) have no level in the model; the straw is valued at zero on
  both sides of its internal flow (DEP-54). Tests: capri_mod/tests/test_producer_surplus.py (4, by hand),
  test_water_income.py (1, slow: the parts and each activity's PMP term against the supply model's constants on three
  units).
- **The income at the solve's own net revenues (26 November 2026; KNOWN_ISSUES K208, K209):** the regional model's
  solve restores net_revenues to their state before it, and the region's income (income I1) and its producer surplus
  (income I3) took them after the solve: a scenario's income lacked the solve's prices and its changes of the margins
  (the Green Deal's input changes, the organic and pesticide yields, the young animals' prices). Found by income I2's
  account by item (its outputs are the solve's). The solve keeps its own net revenues (res.nr_solve) and the income
  takes them (IncomeDistributionModule.untaxed_net_revenues). Measured on the mini-EU Green Deal pair (20 units, EUR million, the solution identical to the previous run's): the baseline's income unchanged (36,654), the Green Deal's change -1,520 (it was -1,578), PMPLevl's change -41,215 (-41,157); agProdSurplus's change unchanged (-42,710), the re-expression's terms cancelling in it. Found with it, open: the organic yield
  gap and the pesticide loss enter the margins at the data's producer price, the rest of the revenue at the solve's
  (K209). Tests: test_producer_surplus.py (the untaxed margins at the solve's), test_water_income.py (1, slow: a shocked
  solve's income and account).
- **Income I2a, CAPRI's gross account by item at the regional solution (26 November 2026;
  claude/income_i2_i4_plan_2026-11-26.md section 1b, register DEP-56):** each regional solve values its outputs and
  inputs item by item (capri_mod/income/eaa.py eaag_items; reports/sol_simy.gms l. 685-687, 2549-2566 ported in the
  equation style, coupling/equations/sol_simy.py DATA_GROF_IO, DATA_EAAG_IO, DATA_GEAAC_TOOU, DATA_GEAAC_TOIN,
  DATA_EAAG_MGVA): the crops' products in quantity at the solve's price and the herds' solved rations by feed in
  quantity at their report prices (GROF in 1000 t, UVAG in EUR per t, as CAPRI's), the animals' market products and the
  rest of their output value, the crops' inputs (at the 2030 market year CAPRI's directly yield-dependent inputs item by
  item and the NPK need per nutrient; at the base year the margin's cost in one item), the input cost table's items per
  head, the Green Deal's input changes on PLAP and INPO, the technology mix's T1 - T2 terms on the area moved and the
  mitigation options' items; TOOU, TOIN, MGVA = TOOU - TOIN + PRME and its difference to the activity-based income
  (CAPRI's check, l. 2600-2615). The supply model records the revenue by output item (SupplyModule._output_items), the
  mix's terms by item (techn_mix._mix_linear, ev.mix_parts) and the solve's later changes of the margins by item
  (SupplyModule._nr_item, ev.nr_items: the yields' price response, the organic yield gap and the pesticide loss on the
  crop's product, the Green Deal's input changes and the yield-dependent inputs' update on PLAP, INPO and OTHER_I, the
  organic land's fertiliser saving, the young animals' price changes, the options' costs on the margins outside the
  regional NLP); the crops' input builder writes the items it summed
  (crop_inputs_2030.csv, tools/build/build_input_coefs_2030.py; input_coefs_2030.csv unchanged, byte for byte; the
  items' sum asserted equal to iy_uvag_eur_ha, largest difference 8.4e-6 EUR/ha). In SupplyResult.eaa, results["eaa"]
  (block "eaa" of the long table: GROF, UVAG, EAAG by item) and the welfare table (TOOU, TOIN, EAAG_MGVA, EAAG_DIFF).
  Measured on the mini-EU Green Deal pair (20 units, EUR million): the baseline's TOOU 69,252, TOIN 38,608, PRME 6,009, MGVA 36,654, 0.03 above the activity-based (the input cost table's items at the member state's UVAP; at most 3e-4 of a unit's income, Norway's broilers), the scenario's 0.02. Against CAPRI's 2030 reference's EAAG on the same units (2017 money, a check only): the crops' products and the animals' market products equal (soft wheat 2,831.4, pork 6,913.7, beef 3,391.7), the inputs within 0.5% (fuel 2,069 against 2,072, cereal feed 2,939 against 2,938, NITF 3,307 against 3,314) but plant protection (1,510 against 1,624, DEP-51); the fodder crops' output at the model's fodder value (fodder maize 753 against 560, other fodder 1,145 against 486); TOOU 69,252 against 70,599 and TOIN 38,608 against 38,306 (the internal flows CAPRI books both ways: manure, straw, young animals by item). Not in the items: the straw (DEP-54, KNOWN_ISSUES K207). Tests: capri_mod/tests/test_eaa.py (3, by
  hand), test_input_coefs_2030.py (1: the items add up), test_water_income.py (1, slow: on three units' solves the
  revenue by item adds up to each activity's revenue, the account to MGVA within 1e-5), test_results_long.py (1).
- **Income I4, CAPRI's premium outlays per product and their budgets (26 November 2026;
  claude/income_i2_i4_plan_2026-11-26.md section 3, register DEP-57):** reports/feoga.gms l. 62-162 and
  policy/policy_sets.gms l. 1582-1593 ported in the equation style (coupling/equations/feoga.py p_budToPsdPay,
  DATA_MPACT_psBudRows, DATA_FEOP_O, DATA_psBudCols_O, DATA_FEOP_UAAR, DATA_FEOP_O_idle) and applied per member state to
  the regional solutions (capri_mod/income/feoga.py feop_by_product): each activity's premium x level to its CAPRI
  members' main outputs (PACT_TO_Y), the fallow land's and the voluntary set-aside's premiums spread over the crops with
  a premium by area, and the same by budget (budEU, budPil1, budPil2, budNAT, budRestEU). The split of each model
  activity's premium by main output and scheme is CAPRI's 2030 reference's (premium_output_shares_2030.csv, a new
  output of tools/build/build_cap_ceilings_2030.py, PACT_TO_Y read from sets.gms; over the outputs it gives back
  premium_scheme_shares_2030.csv, asserted). In results["feoga"] (block "feoga" of the long table; the long table's
  CAPRI rows code "=" for rows that are CAPRI's codes already). Measured on the mini-EU pair: the outlays add up to the premiums (6,009 in the baseline). Against CAPRI's 2030 reference for the member states that are one unit (2017 money, a check only): Denmark 667.5 against 690.8, the animals' products and the national budget's crop rows equal (cow milk 27.57, soft wheat's budNAT 2.93), the crops 0.3% above, and other crops 7.1 against 32.0, CAPRI's new energy crops (NECR, in PACT_TO_Y with OCRO) not being a model activity (K138); Croatia's crops within 0.05% but other crops, its animals without premiums in the model (KNOWN_ISSUES K210: CAPRI's 23.3 of its 249.1). Tests: capri_mod/tests/test_feoga.py
  (2, by hand), test_results_long.py (in the test above).
- **CAPRI's other animals in the model, as CAPRI (26 November 2026; KNOWN_ISSUES K207, register DEP-55):** OANI
  at CAPRI's level, held fixed as CAPRI's FACT (sets.gms l. 2317-2320, supply/prep_sim.gms l. 250-251): its level in the
  herd table (animal_numbers.csv, CAPRI's 2017 LEVL from CAPREG's dumps, tools/build/build_capri_base.py; at 2030 the
  trajectory's herds factor, Denmark 0.883), its revenue per unit YILD x UVAG (SupplyModule.OTHER_ANIMALS: one output,
  no TOOU table), its input cost and premium per unit from the crop-style tables, no feed, manure or emissions; its
  inputs in the account by item (TOIN_lin). The producer surplus keeps the fixed activities' columns (OANI, OCRO, OIND,
  NURS, FLOW, OOIL) out of PMPLevl, in obj_fixed: CAPRI has no PMP terms for FACT. Measured on the mini-EU Green Deal
  pair (20 units, EUR million, 2017 money): OANI's income 1,304.4 at the baseline (Denmark 555.1), the baseline's MGVA
  37,958 (36,654 before; CAPRI's 38,358); the baseline's PMPLevl +1,291 by the other fixed activities' terms moved to
  obj_fixed; the Green Deal's changes of MGVA -1,524.4 (-1,519.7), PMPLevl -41,207, agProdSurplus -42,707. Tests:
  test_producer_surplus.py (the fixed column, by hand).
- **The Green Deal's yield changes at the solve's price (26 November 2026; KNOWN_ISSUES K209):** the organic yield gap
  and the pesticide yield loss change a crop's margin at the solve's price (SupplyModule._solve_prices), the price its
  revenue takes, as CAPRI's LINEAR_. Measured on the same pair: the baseline unchanged; in the scenario 601 activity
  cells moved, the largest by -1.2% (IR01's potatoes), the others within 0.34%; the Green Deal's MGVA change -4.1 EUR
  million. Tests: test_capri.py test_the_green_deal_yield_changes_at_the_solves_price.
- **The animals' 2030 premiums where CAPRI's 2017 data pay none (26 November 2026; KNOWN_ISSUES K210):** the trajectory
  builder writes CAPRI's 2030 premium per model head (capri_livestock_premium_2030.csv: the members' LEVL 2017 x PRME
  2030 over the model's 2017 heads, 2017 money; tools/build/build_price_trajectory_2030.py, its other outputs
  byte-identical), and the projection takes it where the 2017 coefficient is empty or zero (projection/prices.py):
  Croatia's animals, Sweden's cattle and Greece's sheep and goats for fattening, 48 cells of the 250 regions; elsewhere
  the 2017 coefficient x CAPRI's 2030/2017 ratio, which equals it within 0.31%. Measured on the mini-EU pair: Croatia's
  premium outlays 244.4 EUR million against CAPRI's 249.1 (221.2 before; its animals' as CAPRI's, the rest K138), the
  baseline's levels unchanged. Tests: test_premium_baseline_2030.py (1).
- **The crops' residue nutrients in their income; the straw at zero, as CAPRI's 2030 (26 November 2026; KNOWN_ISSUES
  K211, K212):** CAPRI's crops list their residues' nutrients among their outputs (PACT_TO_O: MANN, MANP, MANK) and its
  TOOU values them; their value is the crops' secondary revenue SREV, earlier read as the straw's (K207's trace), and
  CAPRI's 2030 data value the straw at zero (its baseline run's FODDMARKUP files, the project lead's upload: the straw
  balance's dual 0 in all 250 regions, UVAG(STRA) at most 2e-4 EUR/t). The crop's residues per ha at the solution (the
  deliveries the regional model's nutrient balance takes at the solve's yields, supply/fertilisation.py _npk_spec,
  RegionalResults.last_fout and last_fout_mix) at the member state's unit value of the output (CAPRI's base year value x
  p_inflationFactor, capmod/inflation_and_trend_interpolation.gms l. 22-23, 67-72, ported in
  coupling/equations/inflation_and_trend_interpolation.py; npk_region_2030.csv gains fout_uvag_eur_t,
  tools/build/build_npk_balance_2030.py from sim_ini_21730, its other columns and outputs byte-identical; the kept
  extract fout_uvag_bas.parquet) are outputs of the crop's TOOU in the income (calc_inc_indic.py DATA_TOOU_FOUT in
  DATA_MGVA) and the items MANN, MANP, MANK of the account by item; not in the solution (CAPRI's objective sells none).
  Checked against CAPRI's 2030 reference: FR24's soft wheat 105.05 EUR per ha, its SREV. Measured on the mini-EU pair:
  the residues 2,051.5 EUR million at the baseline (soft wheat 192.3, maize 113.1, barley 109.7, rape 71.6: CAPRI's
  SREV), the market crops' income now CAPRI's within 5%; the baseline's MGVA 40,034 against CAPRI's 38,358, the fodder
  activities 1,684 above CAPRI's (KNOWN_ISSUES K213, open). K211 stays open for the straw balance alone, slack at
  CAPRI's reference. Tests: test_eaa.py (2), test_water_income.py (1, slow).
- **CAPRI's market bounds as the default (26-27 November 2026; the project lead, 27 November 01:17: "yes"; register
  DEP-50, DEP-38, DEP-39):** market.bounds = "capri". (1) CAPRI's second market solve after an infeasible one
  (arm/simu_market.gms l. 95-145; market_chain.simu_market_widen): the unknowns the semismooth Newton holds at a bound
  with their paired equation unmet are widened by widen_bounds.gms's rules, the fudge rows switched on where a widened
  lower bound is at or below 0, and the bounded system solved again; under -90% pork from the fixed point 6 processing
  cells, their widened lower bounds equal to widen_bounds.gms l. 125-129 by hand (test_supply_system_ad.py, new test).
  (2) The bounded system's Jacobian from the system's own (each complementarity row depends on its unknown and its
  equation only): the bounded solve 28.6 s -> 1.7 s. (3) The fixed point's equilibrium kept where it lies within
  CAPRI's start bounds (market_chain.within_capri_start_bounds, about 8 s); the bounded solve only where a bound is
  violated. (4) The system no longer kept on the market module after a solve (its CasADi graphs, some GB, were carried
  by the regional solves' forked workers: a mini-EU run had a worker killed for memory) and sv.bilat_last_r set before
  the run's first bounded solve. Mini-EU Green Deal pair: no bound violated in its 23 market solves, 920 s (about
  1,030 s without the bounds; 2,231 s before (2)-(3)); activities, outputs, prices, the environmental tables and the
  accounts within 4e-6 relative of the run without the bounds, welfare within 8e-5 (Norway's ProfitAgr: the check's
  evaluation of the market's functions at the same prices moves their lagged state, K147); the inner fertiliser
  distribution of one scenario region splits its totals differently across the crop groups (its optimum is not unique).
  The cloud suite of 82c7797 (27 November 2026: 670 passed, 1 failed, one file stopped after 86 minutes) found two
  faults, fixed in the commit after it: (5) the import prices' and the trade systems' CasADi functions were cached by
  the commodity's name and Python id, which is reused once an object is freed; a new commodity of the same name at a
  freed one's address took the stale function with another set of flows (test_capri.py, one region's baseline in a
  long-lived worker: Slice (start=266, stop=267) out of bounds). The entry now keeps a weak reference to its
  commodity and is rebuilt when that is gone (test_import_prices_ad.py, new test). (6) The test of the chain against
  the fixed point compares the unbounded solves, as written before the default changed: market.bounds "none" there
  (with the bounds, "ipopt" takes CAPRI's second solve, a least-infeasibility IPOPT solve of the whole market, over an
  hour); 14 passed in 12 minutes on this machine.
- **K127 and K129 resolved, K219 found, K79 and K196 measured on the full-EU checkpoint (28 November 2026):** K127
  bisected (the test's sequence at older commits, each with the settings it had): with the market supply function on,
  the default, the N manure trade under the tax was zero until CAPRI's two directions of trade per region (K164,
  29ce061) and moves since (911 t at 10d3870; 909 t with the function off, as the test runs); the test's xfail removed.
  K129: at ddcad70's full-EU Green Deal (the cloud's checkpoint) BG020000 is on CAPRI's branch (fallow 14.3 -> 60.6
  thousand ha, CAPRI 61.6); K219: 10 of 215 EU regions are more than 10% of their crop area from CAPRI's Green Deal
  (median 2.6%). K79: October's two-state jumps gone; in the carbon tax RO050000's soya oscillates to the end and
  CAPRI's rule stops with two rows above 0.05%. K196: the N-surplus dual's median ratio to CAPRI's 0.951 (0.856 at
  9867411, other settings). The step report now names the run's other stop tests (the inner balances) when CAPRI's
  verdict alone says stop (capri_mod/runlog.py; test_runlog.py). The buffer strips' cut kept as CAPRI writes it (the
  project lead, register DEP-8). No run changes.
- **The pesticide module's crops and income; CAPRI's emission-tax report; LULUCF in the market (29 November
  2026):** K220: the module left out grain maize and wine (the data's CAPRI codes MAIZ and TWIN, the model's CORN and
  WINE) and the crops of CAPRI's mean technology T (FLOW, NURS, OCRO, OIND, OOIL, GRAE, GRAI); the loader takes the
  model's codes and the spec the mean technology; the income takes PLAP out of every crop under the module, as
  CAPRI's PACT_TO_I (Denmark's Green Deal with supply.pest_disagg "agg5": no PLAP left, 22 crops with the five
  aggregates, the gross account's difference to the activity-based income 0, the baseline's levels unchanged).
  CAPRI's report of the emission taxes (reports/sol_simy.gms l. 1728-1751, def_indic.gms l. 96-102; capri_mod/income/
  emission_tax.py, block emission_tax): the tax, the allowance and the net tax on GWPA and GLUC, the member states'
  sums, the EAAG rows, ProfitAgrNetTax (welfare.gms l. 851-855: less GWPA's net tax; the GLUC tax an item apart, as
  CAPRI's); the allowance's reference a scenario field, emission_tax_reference ("none", CAPRI's carbon-tax files;
  "baseline", its Green Deal file's reference run); the setting income.emission_tax_gwp: "capri", CAPRI's report as
  coded, whose factor p_globWarmPot + 1 is 2 on GWPA and GLUC with the GHG options on (envind/gascoeff.gms l. 508),
  twice the tax the supply model's objective charges, or "supply_model", the objective's (a question for the project
  lead). K221: with biochar on the scenario's carbon balance failed silently (two shapes of biochar_option.csv under
  one cache key); fixed, and the accounts' warnings name the failing line. LULUCF in the market (plans/lulucf/
  LULUCF_MARKET_PLAN.md in the developer notes): CAPRI's lulucf_market block for the market regions without supply
  models (arm/market_model.gms l. 2001-2372; capri_mod/market/equations/market_model/lulucf.py, market/lulucf.py),
  the coefficients from the market's call of calc_lulucf_carbon (the base land luc_market_land_bas.csv, by
  tools/build/build_luc_market.py), the GLUC cost per ha in the land rents (rentFromProdpriceLand_,
  rentForForeOlndArtif_), at its fixed point with the land per market region in each land solve (register DEP-44:
  Newton's method on the cost, with a continuation along the price where it does not settle from the latest cost; a
  plain iteration swings, Brazil at EUR 10 per t; the land solve split per region in market/land_market.py, moved out
  of supply.py, bit-identical without a price; a warning where the land falls below CAPRI's v_land.lo; beyond CAPRI
  and experimental, market.lulucf_cost_form "marginal", each land type's marginal GLUC with CAPRI's total cost, not
  recommended as it stands: register BEYOND-14), under the scenario's lur_tax_non_eu or CAPRI's Green Deal file's
  rule (the shocks' mitisec "lulu" or "aglu": the LULUCF price 2.5% of the agricultural one, lulucf_price_share, the
  market regions' at the buy-in's share; pol_input/greendeal/oth_pol.gms l. 70-83, 183-200, 307) (CAPRI's p_carbonTax(rmsnosup, "GLUC"), 0 by default: as coded no CAPRI star 3.0 file sets
  it); checked at CAPRI's 2030 reference (capri_data/validation/lulucf_market_2030, built from the raw set's dataOut by
  tools/build/build_lulucf_market_validation.py): the soil carbon CO2 and N2O and the burning equal CAPRI's reported
  items in every region (within 1e-9), CO2BIO within 7% and the histosols' CO2 and CH4 within 15%, the forms of
  CAPRI's report (sol_market's calc_lulucf_carbon call) and its market rows differing there.
- **CAPRI's land-use change estimation in the EU regional NLP under a GLUC price; the EU's estimation in CAPRI's form
  (29 November 2026; the project lead, 13:19 "OK", 14:50 "can we work on lulucf?"; register DEP-8, KNOWN_ISSUES K223):**
  under a carbon price on GLUC (the scenario's lur_tax, or the shocks' mitisec "lulu"/"aglu": CAPRI's 2.5% of the
  agricultural price) the regional NLP carries CAPRI's land-use change estimation (supply/supply_model.gms l.
  2428-2479, as CAPRI has it with %luc_supply% on; capri_mod/supply/regional_nlp/luc.py, spec supply/luc_nlp_spec.py):
  the transitions and the duals of the class balances as variables, e_luClassFinal from the land market's columns,
  e_luClassInitial, e_FocLUC with e_derivativeOfGammaLUC (multiplied by the transition, so IPOPT divides by nothing),
  and the objective prices GWPLUC_'s gases with the ported rows (CO2SEQ stays co2seq.py's); setting supply.luc_in_nlp
  (true; false: the price on CO2SEQ only, the form until today). Without a price the block is solved after the regional
  solve as before (CAPRI has it inside, where without a price it changes nothing else). Checks: the block's rows give
  the after-solve transitions within 1e-8 and the accounts' GLUC within 1e-9 at three land states in Denmark and Malta
  (six spike transitions), GLUC's implicit derivative with respect to the land the finite difference within 1e-5
  (capri_mod/tests/test_luc_nlp.py); in Denmark under the EUR 50 carbon tax, CAPRI's 2.5% rule (EUR 1.25 per t on
  GLUC) moves 73.4 thousand ha into forest (other land -50.0, arable -22.4) and GLUC from -1,761 to -3,859 kt CO2-eq
  (CAPRI's GLUC is the yearly flow of the stock change: a hectare from forest to arable costs about EUR 57 a year at
  EUR 1.25, EUR 2,260 at EUR 50). The 12-unit Green Deal without a price is unchanged in every result block but the
  LULUCF report (below). The after-solve estimation (environmental/luc.py) now solves CAPRI's first-order system
  (market/luc.py solve_region): it solved the unweighted posterior, which carries the annual factor on the duals
  (the 12-unit Green Deal's LULUCF items move by at most 0.5% of a unit's CO2BIO, CO2SOI or CO2HIS, the yearly
  transitions by up to 0.03 thousand ha); its priors are CAPRI's simulation priors (supply/prep_sim_luc.gms l.
  226-412; tools/build/build_luc_priors_2030.py from the raw set: sim_ini_21730's DATA and the EU default matrix
  dat/envind/transition_matrix_EU28), which reproduce CAPRI's 2030 transitions in all 250 units within 3.6e-10. The
  former prior, CAPRI's 2030 solution as the mode, gives the same posterior at any land (gamma priors at relative
  standard error 1) but for 84 tiny spike transitions; CAPRI's prior is the form another year needs. Settings:
  environment.luc_tol (luc_ipopt_tol and luc_bound_relax_factor retired). Found on the way: float() of a CasADi symbol
  is NaN without an error (the LULUCF rows' helper now keeps CasADi values). Data: the project lead's 2030 baseline GDX
  files of the day published to the raw set.
- **K222: the market's land-use-change Newton no longer stalls on its objective's round-off (29 November 2026):**
  where Phi's decrease along the step is below its round-off the full step is taken if it lowers the balances'
  residual (capri_mod/market/luc.py solve_region); before, the line search ran to the iteration limit with the
  balances at up to 1e-2 thousand ha (AFR_LDC at its calibration land). Without a price the rents and land are
  unchanged; 1,300 of 8,092 transitions at four price sets move by at most 4e-7 of themselves.
- **K224: NECR's input cost in the income (29 November 2026):** CAPRI's 2030 reference charges NECR its fertilisers'
  need at UVAG (TOIN = FERT in all 119 units with NECR; Denmark 74.69 EUR per ha in 2030 money), the model's income
  none (crop_toin_y skipped a crop without a base cost or a year row). crop_toin_y now gives such a crop CAPRI's TOIN
  at "Y", its NPK need's value (capri_mod/income/income_module.py): Denmark's NECR MGVA 587.73 -> 529.25 EUR per
  ha (CAPRI's 529.25, 2017 money), the EU's 14.47 EUR million more input cost; the model's value equals CAPRI's TOIN
  within 1e-3 EUR per ha in every unit (capri_mod/tests/test_necr.py). The NLP's solutions are unchanged.
- **The model's codes that were not CAPRI's, renamed to CAPRI's (4 December 2026; the sets plan's S2-S3, stage 1;
  register DEP-9):** grain maize CORN -> MAIZ and wine WINE -> TWIN (activity and market product), the sows PIGS ->
  SOWS, the laying hens LAYS -> HENS, the poultry fattening BROI -> POUF, and the market's sugar SUGR -> SUGA, butter
  BUTR -> BUTT, skimmed milk powder SKIM -> SMIP, whey powder WHEY -> WHEP, poultry meat POUL -> POUM: in the data (by
  column, CAPRI's herd table and CAPRI-coded tables kept), the work tables of capri_data/sources, the code, the tests,
  the schema and the current-state docs. A run written before is read with the current codes
  (capri_data/codes/model_codes_renamed.csv; capri_mod/data/renamed_codes.py). The files that held the model's column
  beside CAPRI's same-coded one (TWIN) rebuilt with one; the 2030 trajectories rebuilt without the aliases' copies.
  No number changes: every renamed file is the old one with its labels mapped; one lookup that would have changed with
  the codes (the feed rations' share rules read CAPRI's herd table by the model's codes) is kept as it was and
  recorded as KNOWN_ISSUES K254. Wheat, paddy rice and olive oil (SWHE -> WHEA, PARI -> RICE, OLIV -> OLIO as market
  products only) are stage 2.
- **K254, K255, K256 fixed (4 December 2026):** the feed rations' share rules weigh the rations by the supply base's
  herds (loaders.load_regional_animal_numbers: the heifers, the laying hens and the poultry for fattening no longer
  count 0, K254); each run reads the supply elasticities of its year, the 2030 runs elas_2_1730's from the raw set
  in place of the 1717 copy (the copy of CAPRI's last baseline calibration; capri_supply_elas_market_<year>.csv,
  supply_elas_eu_<year>.csv, supply_elas_region_<year>.csv, the 2017 ones byte-identical under the year's name;
  K255); the five files the builder audit found stale rebuilt (NECR's winter cover share and 2030 PMP rows, the
  recipe tables, K256). On the 20-unit Green Deal pair the three together move the Green Deal's results by at most
  8.5e-7 relative and the baseline's by 8.7e-6, but for two feed cells (PT180000's poultry FENE 8.8%, AT330000's FROO
  dual 1.2e-4).
- **K253: the GL food demand of the base year (4 December 2026):** a base-year run's market takes the base year's
  elasticity file's GL terms on CAPRI's ex-post point (DATA_CAL "BAS"), the commitments re-fitted at the start as
  CAPRI's ex-post simulation does (gl_demand_*_2017.csv, tools/build/build_gl_demand.py --year 2017); the 2030 files
  moved to the baseline's folder as gl_demand_*_2030.csv, byte-identical. The 2030 runs are unchanged.
- **Threads in the market's solves (4 December 2026; the project lead: "all the cores"):** market.ipopt_blas_threads
  (MUMPS's BLAS in the market's IPOPT solves) and the new market.mkl_threads (MKL's PARDISO in the chain's Newton and
  IPOPT's pardisomkl) default to 0, every core of the process, a count capped at them; set for the market's solve and
  given back after, so the regional workers keep one thread each. Until then MUMPS's BLAS ran on 1 thread and PARDISO on
  the run's MKL_NUM_THREADS=1 (job l's chain).
- **The base year's market terms from CAPRI's 2030 calibration (4 December 2026; the project lead's choice (b)):**
  CAPRI's ex-post run reads the "1717" elasticity file, a copy of the installation's last baseline calibration (2050's
  on the project lead's), so its base-year results depend on that history; the model's base-year inputs take CAPRI's
  2030 calibration's terms (tools/lib/_calibration.py), as CAPRI's ex-post gives them after a 2030 calibration: the GL
  demand, the welfare base's NQ Hessians, the biofuel processing Hessian, the crushing elasticities and the supply
  elasticities of 2017 rebuilt (the GL food demand's own-price elasticities at the 2017 point: median -0.65 against
  -1.03 with the 2050 terms). use_components and processing_seeds at the base year's point (Data_CAL "BAS") too. The
  2030 runs are unchanged.
- **K253: the dairy blocks of the base year (5 December 2026):** build_dairy_processing.py and
  build_dairy_world_blocks.py take --year: the base year's from CAPRI's ex-post market solution (market_base_1717.txt,
  the 2017 calibration run's dataOut at Data_CAL "BAS") with the 2030 calibration's dairy Hessians, demand
  elasticities and raw milk supply slopes; the 2030 files moved under the year's name (byte-identical); the market's
  dairy blocks and the bridge's dairy yields read the run's year. capri_mod/market/inputs.py named the world blocks'
  builder build_dairy_world_markets.py (another builder's): corrected. 52 base-folder files left.
- **K253: the N deposition of the base year (5 December 2026):** n_deposition_regional_<year>.csv, the base year's
  from CAPREG's 2017 ATMOSD (the same per ha as 2030's); the 2030 file moved (byte-identical); the loaders, the
  leaching row and the 2030 builders read the year's file. 28 base-folder files left.
- **K253: the crops' input costs of the base year (5 December 2026):** build_plant_protection_cost.py takes --year:
  the same CAPREG 2017 costs per ha, the yield-dependent parts at CAPRI's yield growth of the year (2030: 2017 -> 2030,
  median 1.07; 2017: 1, as define_inputs.gms at the base year). The 2030 file moved to the baseline's year folder
  (byte-identical); the supply reads the run's year. 27 base-folder files left.
- **K261 fixed (5 December 2026):** the options on applied manure (the inhibitor, fertiliser timing) weighted by the
  base year's animals (MANN x LEVL at "bas"), as CAPRI's ghgMiti.gms l. 557-565, not by CAPRI's 2030 run's:
  fert_side_effects.csv equals CAPRI's othImpact to 1e-15 in all 234 regions (N2OAPP and NOXAPP were up to 0.034 off);
  the file of no year since.
- **K253 (5 December 2026, evening):** the base year's counterparts of the base folder's last 27 files of CAPRI's 2030
  run (the ammonia options and the N cascade, the leaching, the mitigation options, the histosols, the catch crops' cost,
  the market's land use change; manure_n2o_tech found by the trace): each builder with --year 2030 | 2017, the 2030 files
  moved under the year's name (byte for byte), the base year's from CAPREG's 2017 data where the input is data of the
  base point (capreg_y_2017.parquet), with the 2030 calibration's terms where CAPRI's base-year calibration is in no file
  in hand (choice (b) by analogy) and without CAPRI's ini-run costsaving0 (DEP-30's rule at the base point); the
  market's LUC with the supply side's one-year step (K252). fert_side_effects.csv after K261 of no year; five files of
  DEP-8 (builders outside the trace) found and declared.
- **K253: the five files of DEP-8 (5 December 2026, night):** the buffer strips, the landscape features (and the strips'
  MaxShare with them), rotational grazing and biochar: their three builders take --year and are in the pipeline's trace;
  the 2030 files moved under the year's name (byte for byte), the base year's on CAPREG's 2017 levels, animals and
  grassland N (capreg_y_2017.parquet with GROF's NMIN and NMAN) and the year's other option tables; the model reads the
  run's year. No file of the base folder holds CAPRI's 2030 run without its year (BASE_FOLDER_OF_THE_YEAR empty).
- **K235: the winter cover in CAPRI's form (5 December 2026, night):** supply.catc_option_cal "capri" (S609; "model" the
  default): CAPRI's IniShare max(SAPM, EFA), its cost curve there and its ini run's costsaving0 in pmpParLin
  (cover_crops.gms l. 349, 550-744; winter_cover_option_<year>.csv *_capri), only where a run frees the option.
- **K246 fixed (5 December 2026, night):** CAPRI's reported 2030 manure and enteric methane compute the digestibility at
  '%SIMY%', where DATA(FLEG) is not set, so other arable fodder is def_digestibility.gms's legume silage row, not the
  grass-legume mix by FLEG; the report's data in the methane port drop FLEG (tools/lib/methane_inputs.
  with_report_rations), and chain_ration_2030.csv is rebuilt. The cattle's CH4MAN per head against CAPRI's 2030
  EMISCALC: median 0.9977 (0.930-1.008) -> 1.0003 (0.989-1.024), France 0.974 -> 0.999.
- **K147 and K231 with the market system (5 December 2026, night):** the fixed point's lag is now 1.3e-9 at the base
  (below market.tol), the market system has none. The milk shock solves to -15% along a continuation in its size; at -20%
  the dairy blocks reach a perverse branch at the floor (Norway's cheese x17.8), beyond no solution: not a solver
  failure (the shock cuts every supply-model region's raw milk). CAPRI's market pre-steps (simu_prestep.gms) found not
  ported.
- **CAPRI's market pre-steps ported (6 December 2026, night; the project lead: "3 port"):** capri_mod/market/
  market_prestep.py, before a market system solve from a start (market.solver "chain" / "ipopt", the solver battery;
  the default fixed point unaffected): CAPRI's product groups and its rounds (arm/simu_prestep.gms, process_solution.gms,
  set_prestep_bounds.gms), each group's sub-model by the chain's Newton with every other unknown held. market.prestep
  "capri" (S610, default; "off"), market.prestep_max 15 (S611), market.prestep_steps 3 (S612, the departure for
  CAPRI's CONOPT time). CAPRI's sets XXGRP, XXGRP_XX, OIL, xxOmYani as data (build_code_lists.py). One step from the
  base: wheat +5% and milk x0.90 solve by Newton in 3 steps after the pre-steps (the continuation needed without), milk
  x0.80 solves only with them, milk x0.60 only without; where both solve, the same solution (within 7e-11). K231's
  perverse point at -20% is a second solution reached by the size continuation; from the base the system solves to
  -40% on a smooth branch; -50% and beyond unsolved.
- **The retry without the pre-steps (5 December 2026, 23:30; beyond CAPRI, the project lead's "ok"):**
  market.prestep_retry (S613, true): where the market system's solve after CAPRI's pre-steps fails, the same method
  again from the start without them; milk -40% (x0.60) now solves on the retry. false gives CAPRI's order alone.
- **The PMP check (6 December 2026; the independence plan's stage 2.5):** capri-mod's PMP recipe against CAPRI's terms
  at 2017 (99.5% within 5%), 2030 (89.1%, on the 2030 reference's results), 2040 and 2050 on CAPRI's calibration runs
  (93.8%, 94.9%); KB plans/PMP_CHECK_2026-12-06.md. K262: the recipe builder stops without CAPRI's PELA estimates (the
  rebuild of 4 December had dropped them silently), then (with the project lead's upload) reads them from the raw set:
  the recipe's tables are back to their values before 4 December (no model input had changed); CAPRI's 2030 supply
  calibration runs on the raw set (2030 on CAPRI's calibration point: 93.2%); tools/check/pmp_recipe_check.py reads
  the recipe's Parquet tables.
- **K264 and the supply point elasticities (6 December 2026, the independence plan):** the market supply Hessian's
  measurement takes CAPRI's point elasticities of each price experiment (hessian.p_netPutElas, pricescen/reporting.gms
  l. 82-113) and stores them beside the cached Hessian, as CAPRI's supply_elas file holds p_elasSupp with
  p_hessNqSupp; market.hessian_yields "capri" (the default): the yields held in the experiments and CAPRI's yield term
  on the diagonal (calibrate_supply.gms l. 193-198, 446-455). tools/check/supply_point_elas_check.py compares with
  CAPRI's 2030 p_elasSupp of the raw set (replaces pmp_supply_elas_check.py). Austria: 24 of 28 own-price elasticities
  within 5% of CAPRI's (17 with the yields responding inside the experiments); the crops' Hessian diagonal 6-14% lower.
- **K263: the PMP recipe on CAPRI's own 2030 calibration point (6 December 2026):** the calibration runs of the supply
  models (raw set), the young animals' prices of CAPRI's calibrated market point (p_uvagStore), fallow's two
  technologies where premiums do not pay it: CAPRI's 2030 terms reproduced within 5% in 96.2% of the pairs (89.1%),
  2017 in 99.7%. Only supply.pmp_source "recipe" reads them. land_rents_capri_2030.parquet removed (no reader).
  Then CAPRI's arable rent as its PMP terms see it (the ARAC and FRUN rents weighted, left at 99% by the land supply
  calibration's 1% experiment, cal_land_nests.gms l. 238-243, 977), the energy crops on FRUN's rent, grass's greening
  term: 2030 97.8%, 2040 98.2%, 2050 98.6%, 2017 99.7%; grassland's spread by country left.
- **K260 fixed (5 December 2026):** DEP-51's T1 - T2 switch (supply.greendeal_plap_mix_capri_step) now subtracts the
  T1 - T2 cost of the pesticide aggregates that CAPRI's calibration absorbed (its aggregates at 1.25 and 0.75 times the
  mean, techf.gms l. 92-93 with the module on: 0.5 x Plantp_cost; plantp_cost_t1_t2_eur_ha of
  plant_protection_capri_step_2030.csv). Without it the Green Deal's shift towards T2 was 25-35% above CAPRI's since
  ckpt10 and the N-surplus dual 0.92 of CAPRI's (0.996 at ckpt9). The DEP-51 register row corrected.
- **K259 fixed (5 December 2026):** the entitlement row's multiplier at the calibration point is CAPRI's (its calibration
  model holds the row; the reference's D_sumEntl, the cut in 13 regions and part of it in 2): supply.entitlement_cal_dual
  "capri" keeps the row in the calibration at it (cap14_entitlement_dual_2030.csv, tools/build/build_entitlement_dual.py);
  before, its multiplier was 0 at the base and the Green Deal's overshoot took the cut off those regions' crops.
- **K258 fixed (5 December 2026):** the Green Deal's landscape floor and the fallow's bound under it are sized on
  the baseline's UAAR as CAPRI's (p_baselineDataout; here the land types ARAC + GRAS + FRUN at the land market's base),
  not on the region's projected land data (3-4% lower in BG010000 and AT120000 at 2030; the floor below CAPRI's in 59
  regions, by 38 kha). capri_mod/supply/equations/greendeal/landscape.py p_baselineDataout_UAAR.
- **K257 fixed (5 December 2026):** a region whose reported solve has no cattle member herds (a projected year's first
  solve: the split columns wait for its duals) is no longer left out of the environmental table; the manure CH4's
  member factors apply only where the solution has the members' herds (capri_mod/environmental/member_emissions.py).
  Found as a warning in two 2030 tests (IT200000, ES410000); runs of several loops were not affected.
- **K253: the NH3 factors of the base year (5 December 2026):** build_nh3_factors.py takes --year: the base year's
  from CAPREG's 2017 results (the raw set's res_17<CC>/DATA2 at "Y", kept as capreg/nh3_rows_2017.parquet; the
  regional totals from CAPREG's "Impact" column, where 2030's dataOut has them in "NITF"); pigs' and poultry's
  shares 7-59% above 2030's at the median. The 2030 files moved to the baseline's year folder (byte-identical); the
  ammonia accounts read the run's year. 29 base-folder files left.
- **K253: the non-EU land owners' elasticities of the base year (5 December 2026):** build_noneu_land_welfare.py takes
  --year (2017: the 2030 calibration's p_elasLU with PPri Inpe at "BAS"); noneu_land_elas_2030.csv moved to the
  baseline's year folder (byte-identical); the market's welfare reads the run's year. The file was missing from the
  K253 classification: its builder reads the raw set and is not in the pipeline's trace.
- **K253: the non-EU feed demand of the base year (5 December 2026):** build_feed_demand_nonEU.py takes --year: the
  base year's feed shares at Data_CAL "BAS", the 2030 calibration's p_ElasFeed (choice (b)) weighted with the base
  year's feed; the files named feed_demand_nonEU_<year>.csv with the companions after the year. The 2030 files moved
  (byte-identical); the market's feed reads the run's year. 31 base-folder files left.
- **K253: the feed bulks of the base year (5 December 2026):** build_feed_bulks.py, build_feed_bulk_grof.py and
  build_feed_byproducts.py take --year: the base year's feed and Arm1 prices from CAPRI's ex-post market solution, the
  use items from CAPRI's base data (sim_ini_21730 at "BAS": the solution lacks INDM, which made barley's feed share
  0.91 in a first build), the bulks' GROF at "BAS", the residual feeds from the 2017 bilateral market. The 2030 files
  moved under the year's name (byte-identical); the market's feed reads the run's year. 34 base-folder files left.
- **K253: the non-EU market supply functions and land block of the base year (5 December 2026):**
  build_noneu_market_supply_nq.py takes --year: the base year's supply functions with the 2030 calibration's Hessian on
  Data_CAL "BAS" (INPE 1), the land block at CAPRI's ex-post market solution (market_base_1717: land and rents at 2017,
  matching Data_CAL "BAS"), the 2030 calibration's p_bLu and the MNL constants re-fitted there as arm/trim_elas.gms
  l. 432 (the model's choice: CAPRI's ex-post constants are in no file in hand). The 2030 files moved under the year's
  name (byte-identical); the market's supply, fixings, feed, land market and welfare read the run's year. 39
  base-folder files left; noneu_land_elas.csv (build_noneu_land_welfare.py, outside the pipeline) found to hold the
  2030 calibration's terms too (KNOWN_ISSUES K253).
- **K253: the non-EU feed energy balance and feed functions of the base year (5 December 2026):**
  build_feed_energy.py and build_noneu_feed_nq.py take --year: the base year's feed conversion factors fitted at
  Data_CAL "BAS" (within 5.8e-7 of CAPRI's own pv_feedConv "BAS"; build_feed_energy now checks its fit against CAPRI's
  stored factors), the feed functions with the 2030 calibration's Hessian on the "BAS" prices, INPE 1 (computed as
  p_infl ** (year - 2017) in place of the constant 1.019^13). The 2030 files moved under the year's name (content
  identical; noneu_feed_totals_2030.csv re-sorted by the renamed codes); the market's feed and welfare read the run's
  year. 43 base-folder files left.
- **K253: sugar processing, the processing yields and the EU market supply functions of the base year (5 December
  2026):** build_sugar_processing.py, build_processing_yields.py and build_eu_market_supply_nq.py take --year: the
  first two at sim_ini_21730's DATA "BAS" (CAPRI's ex-post market solution has no GROF of sugar beet, olives and paddy
  rice), the EU market supply functions with the 2030 calibration's Hessian (choice (b)) on the producer prices and
  production at Data_CAL "BAS", INPE 1. The 2030 files moved to the baseline's year folder under the year's name
  (byte-identical; eu_market_supply_base_2030.csv re-sorted by the renamed codes, content identical); the market's
  supply, fixings and sugar block and the bridge's processing yields read the run's year. 48 base-folder files left.
- **K253: the processing demand functions of the base year (5 December 2026):** build_processing_nq.py --year 2017
  writes processing_nq_hessian_2017.csv and processing_nq_base_2017.csv: the Hessian of CAPRI's 2030 calibration (the
  project lead's choice (b)), the Armington prices, processing and use at Data_CAL "BAS" (the ex-post point), P_INPE
  at the base year (DATA "BAS" x p_infl**0: 1). The 2030 files moved to the baseline's year folder under the year's
  name (byte-identical); the market's processing and welfare read the run's year. 59 base-folder files left. The
  non-EU feed demand builder's three outputs rewritten in its own row order (content unchanged).
- **The GitHub workflows (8 December 2026; the project lead: "fix ... the github python application tests"):** the
  "Python application" workflow's weekly run takes the fast suite, as every other event (the full one only by hand):
  GitHub's hosted runner (2 cores) had run a quarter of the full suite's 1044 tests in 3 hours when it was shut down on
  6 December, and the full suite runs on the 4-core cloud session before each merge into dev. The fast suite's one
  failure on the pull request of dev a564136 (test_luc_market) is fixed on dev since 137aeb5 (the test reads CAPRI's
  2030 files from the baseline's folder). The actions on Node.js 24 (checkout v5, setup-python v6, cache v5,
  upload-artifact v6, download-artifact v7): GitHub forces Node.js 20 actions onto Node.js 24 and warned in every run.
- **K265 fixed: CAPRI's net put in the supply models' margins (8 December 2026; the project lead: "ok go on"):** CAPRI's
  SUPBAL_ sells an output's production less the seed and losses its farms keep in constant proportion, production x (1
  - p_onFarmShare) (supply_model.gms l. 4606-4609), and LINEAR_ values only that net put at UVAG (l. 4642); the model
  valued yield x price, so a price change moved a crop's margin by 1 / (1 - p_onFarmShare) times CAPRI's (Portugal's
  barley, share 0.325: 5.60 against CAPRI's 3.80). Now: CAPRI's p_onFarmShare of every output per member state at the
  run's year (tools/build/build_onfarm_share.py, from sim_ini_21730's DATA; supply/onfarm_share_<year>.csv replaces
  feed/fodder_onfarm_share_<year>.csv, the fodders' shares unchanged), taken on every output value in the objective
  (the crops' revenue, the yields' price response, the pesticide loss, the organic yield gap, the technology mix, the
  animals' market products, the dairy and cattle splits, the genetics' milk; equations/supply_model/markets.py
  SUPBAL_netPutShare), CAPRI's NEG_OUTPUT (a share above 1, the base year's Slovenian sunflower: the crop fixed,
  prep_sim.gms l. 338-349) and the market supply Hessian's yield term on the net put (calibrate_supply.gms l. 446-455's
  v_netPutQuant). The income keeps CAPRI's TOOU, the whole production (DATA_MGVA's TOOU_ONFARM; the accounts' items
  and the pesticide module's output change at their whole value). The market's quantities were the net put already
  (CAPRI's PROD / GROF, bridge._marketed_supply).
- **The agreed tolerance and K266 (8 December 2026; the project lead: "ok" to 1% for the pairs where the model and
  CAPRI use the same terms, each remaining gap explained in KNOWN_ISSUES):** tools/check/supply_point_elas_check.py's
  TOL = 0.01, the pairs outside it listed (the 5% and 25% shares it prints are reporting bands). The market supply
  Hessian's measurement in CAPRI's form for the comparison, market.hessian_feed_bulks "capri" (S615; not the default):
  the feed bulk prices held in the product experiments, as CAPRI's experiments change the product's price alone
  (calibrate_supply.gms l. 193-198), and one experiment per bulk (columns FEEDBLK:<bulk>, CAPRI's p_hessNqSupp(XX,
  feed_trd), l. 474-478); --feed-bulks capri in the check. The default keeps the model's form (the bulk prices move
  with the products, so a product's column holds the animals' feed-cost response, and the market's supply function
  anticipates through the products' prices the bulk prices the supply models see next): registered DEP-65 (the project
  lead: measure first, the market unchanged). Austria with the bulk prices held: maize 1.286 and barley 2.817, CAPRI's
  (1.216 and 2.787 with them moving); 24 of 28 own-price pairs within 1%, the young cattle and lambs left (K266).
- **K266, the young cattle: CAPRI's experiment at other unit values (8 December 2026):** the model's young cattle
  respond as CAPRI's PMP terms imply at CAPRI's 2030 unit values (Austria and Portugal by hand, to 0.2%); CAPRI's
  calibration measured them at other unit values, which its p_hessNqSupp and p_elasSupp of the same experiment give
  (calibrate_supply.gms l. 443-452, reporting.gms l. 97-100): Austria's young cows 1418.0 EUR per head against the
  2030 UVAG of 1206.3. At the experiment's unit values the model's elasticities equal CAPRI's in all 9 young-cattle
  pairs of PT, AT, MT to 1e-4. supply_point_elas_check.py prints both unit values and the model's elasticity at the
  experiment's one (capri_yani_price_points, p_netPutElas_yani_den, yani_experiment_uvag;
  capri_mod/tests/test_yani_price_point.py); on the same terms 74 of 77 own-price pairs within 1%, the lambs left
  (the model 2-7% above CAPRI's PMP terms). (The cause found the same evening: the model's young-animal value, K267.)
- **K267: the supply models' young animals at CAPRI's producer price (8 December 2026):** CAPRI's supply models hold
  a young animal at PPRI (equal to the supply balance's dual PSHW and the expected unit value UvagE in its 2030
  reference; LINEAR_ at DATA(MS, "UVAG", OMYANI, "Y"), moved by PPri, arm/set_prices.gms l. 49-51), while the model
  took the reported UVAG, the accounts' unit value (Austria's young cows 1418 against 1206 EUR per head, Portugal's
  2204 against 2703), and gave the lambs no 2030 factor. tools/build/build_young_animal_prices_2030.py writes
  trajectories/capri_young_animal_prices_2030.csv from the raw set's reference dataOut (the extract kept in
  capri_data/sources); capri_mod/projection/prices.py gives the supply models the PPRI factor and the accounts the
  UVAG one (equal to capri_price_ratios' before), the lambs included (capri_mod/tests/test_young_animal_prices.py).
  supply_point_elas_check.py compares CAPRI's experiment's unit value with the model's. Portugal, Austria and Malta
  after it, in CAPRI's form: all 77 own-price pairs within 1% of CAPRI's.
- **Turkey's young-animal values per head (8 December 2026, with K267):** the median of the other countries until now
  (build_young_animals.py's pattern missed the national row TUR; piglets 25.4 against CAPRI's 40.6 EUR per head);
  the builder reads TUR, its --national-values step set them from CAPRI's base year UVAG (every other country
  unchanged), the 2030 tables rebuilt on the raw set's sim_ini (every other row identical).
- **K269: stand-ins for missing country or regional values removed (8 December 2026; the project lead: "The median
  fallback is a proxy ... unless capri does the same"):** CAPRI fills nothing with a median or mean across countries.
  The 2030 price ratios' EU median (no grown or sold product used it) and the variable costs' EU mean (no grown crop)
  removed, the grass dry matter share's median too (no region used it); a missing value stops, or keeps the 2017 value
  where CAPRI's rule for a price its market does not set gives that (inflation_and_trend_interpolation.gms l. 69-72).
  Guard tests: capri_mod/tests/test_price_ratios.py. The trajectory's per-activity median growth (the project lead's
  "ok", 20:19: CAPRI's own regional factor everywhere): seven grown cells used it at 2030 (the heifers' yield of
  Albania, Bosnia and Herzegovina, Montenegro and Slovakia's regions, 1.026; CAPRI's own, its replacement heifers' HEIR,
  1.0, written by build_trajectory_capri_ref.py since); the herd table's COWS total is the projected DCOW + SCOW (it
  stood at 2017); with CAPRI's results of the year a cell without its region's factor stops the projection (none at
  2030; test_trajectory_own_factor.py). The trend trajectory captrd_2030 had 4,003 such cells (K270, the same day:
  rebuilt, none since). The cost tables' bought feed construct (an EU cereal mix) cancels in the default form:
  the supply, the income and the accounts take each fed herd's solved ration at CAPRI's prices. test_capri.py's
  pesticide yield test on CAPRI's net put (broken since K265).
- **K271: CAPRI's bull and heifer rows are herds; the trajectories' herd factor built, not yet the default (8 December
  2026; the project lead: "where does it enter the coco?", "ok proceed"):** COCO1 sets the aggregates' levels
  (coco1_anim.gms l. 532-588), CAPREG splits them in halves (split_acts_o.gms); in CAPREG's 2017 results and CAPRI's 2030
  reference the BULF and HEIF rows are herd-type (their HERD the members' sum, their LEVL ~0.77 and ~0.91 x HERD). The
  model's animals are CAPRI's stall places (K180): captrd_import.DATA_HERD and trajectory_factors' days give each
  model animal its herd's factor (sum LEVL x DAYS of its CAPRI activities) and its yield per head (yield x levels over
  herd), with CAPRI's days at the simulation start (tools/build/build_animal_days.py, kept extract animal_days.parquet:
  sim_ini_21730's DAYS at BAS = CAPREG's, at Y = the 2030 reference's). Behind the trajectory builders' --herd-days
  until the 2030 tables that divide by the herd's growth are rebuilt with it (they read CAPRI's material outside the
  repository); build_trajectory_capri_ref.py takes the year (--sim).
- **K270: the trend trajectory captrd_2030 rebuilt from CAPTRD's results per region, on CAPRI's 2017 base (8 December
  2026; the project lead: "ok proceed", "they have to agree"):** tools/build/build_captrd_trajectory.py reads p_result
  from the raw set (kept extract captrd_series_levl_yild.parquet) and builds the factors with the function of CAPRI's
  2030 reference (capri_mod/projection/captrd_import.trajectory_factors; capri_ref_2030 rebuilt through it identical):
  the 2030 series over CAPTRD's base mean BASM, which is CAPRI's 2017 results (94.5% of the levels equal to 1e-6), so the
  model's 2017 data times the factor is the trend's level, as CAPRI's simulation year takes it (DATA(Y) = DATA(TRD)); no
  band (the setting projection.captrd_factor_bounds removed), CAPRI's zeros, the heifers HEIF + HEIR and the calves' four
  activities, the land types from CAPRI's land aggregates (ARAC and FRUN as calc_lulucf_carbon.gms l. 65-68 sums them).
  Cells on the per-activity median at 2030: 4,003 -> 0; the projection stops on a cell without its region's factor with
  either trajectory, and takes the trend's levels as they are (no land rescaling where the trajectory has the land
  types). Found on the way: CAPRI's aggregate rows BULF, HEIF, CACR are not the sums of their split activities (K271,
  open).
- **K279: the land supply estimation ported for the PMP recipe (11 December 2026):** tools/build/
  build_land_supply_recipe.py ports CAPRI's estimation of the land owner's cost function (Trustee land market):
  priors from JS Ay's estimates with CAPRI's gap filling, the highest posterior density estimate. Its posterior
  elasticities replace those of CAPRI's stored land terms in the recipe's land-nest adjustment at 2030: the
  permanent crops of MT, EL23, EL24 and IT92 now within 1% of CAPRI's terms (2-8% below before); all terms 99.84%
  within 1%. dat/capreg/prior_ela_lnd.gdx added to the raw set.
- **K277: the land balances' base use at the base levels (11 December 2026):** the equality rows of CAPRI's
  LandBalNoSlak_ took their base use at the solve's start, which floors every activity at 0.001 thousand ha, so
  each column without a base level added 1 ha of phantom land use and the crops grew by that much at every solve
  (Montenegro's arable crops +0.06% at the base). Where CAPRI's crop diversification rule then held the base at its
  limit, the measured elasticities carried the rule's release (Montenegro's cereals 2-5% below CAPRI's). With the
  base use at the base levels, Montenegro's base is its calibration point and its 26 own-price elasticities are
  within 1% of CAPRI's (K266).
- **K275: the CO2 from urea and liming at the run's year (9 December 2026):** CAPRI's CO2UREA takes the year's urea
  share FracUseFert (sim_ini_21730 at 2030, CAPREG's time series at 2017) less the share the urea substitution
  switches; the model took the literature review's share (the option's bound) for both, so at full adoption its CO2
  from urea was 0 where CAPRI's is not (CZ 0.1244 of mineral N). New builder build_crop_co2_coef.py, files
  crop_co2_coef_<year>.csv (the shares equal CAPRI's CO2UREA / NMIN in all 33 member states at both years; the liming
  per ha of the year too); K93's reading of 29 October corrected.
- **K274: Turkey's national row TUR in two more builders (9 December 2026):** Turkey's regions had no product values
  per market (build_livestock_output_coef.py read the '<MS>000000' unit values only), so their price response stayed at
  the base year's MREV and 2017 prices (EGGS 0.63, POUM 1.24 of CAPRI's elasticities, exactly 1 / Turkey's 2030 price
  ratio); the PMP recipe's 2017 data had no Turkish unit values either (37 of the 52 terms outside 1%). Both read TUR
  now: Turkey's 32 own-price elasticities within 1% of CAPRI's, its 2017 recipe terms all within 1% (99.9% of all).
- **K268: the feed energy bulk's 2030 price as CAPRI's supply models hold it (8 December 2026; the project lead:
  "maybe ... dep-14 needs fix"):** checking every price CAPRI's supply models hold against the reported one (its 2030
  reference's supply balance dual PSHW against UVAG) left FENE in Norway, Turkey and the United Kingdom (UvagE 146.71,
  173.06, 144.39 against UVAG 191.48, 204.31, 364.73 EUR per t) besides K267's young animals and the fodders (by
  design). tools/build/build_feed_bulk_prices_2030.py, trajectories/capri_feed_bulk_prices_2030.csv; the rations'
  2030 bulk prices at UvagE (projection/prices.py load_feed_bulk_prices, ration_bulk_price_index).
- **CAPRI's supply calibration elasticities in the repository (8 December 2026; the project lead: "put even them"):**
  tools/build/extract_capri_supply_calibration.py keeps CAPRI's p_elasSupp and p_hessNqSupp of 2030, 2040 and 2050 for
  the 35 member states (capri_data/validation/supply_calibration/, from the raw set's results/arm/supply_elas files);
  supply_point_elas_check.py reads them there (before, from the raw set).
- **Runs added to the published results stores without downloading them (4 December 2026; the project lead: "is not
  there a way to update without downloading?"):** tools/run/copy_store_runs.py --sparse copies runs into a store of which
  only the runs table, the other tables' Delta logs and RUNS.csv are at hand (an append writes new Parquet files and a
  new log entry and reads only the log); the copied ids are recomputed from the files the copy wrote
  (io_results.verify_run's long_files) and RUNS.csv is the published one with the copied runs' rows added. Laid over
  the published store, the new files give the full copy's store (capri_mod/tests/test_copy_store_runs.py; and on the
  store's ckpt14 runs, the full and the sparse copies' rows, logs, metadata and RUNS.csv identical).
- **K225: the cattle split columns calibrated as CAPRI's member activities (29 November 2026):** the regional NLP's
  calibration held the split columns as activities only with the members' rations; elsewhere (the form without them,
  and Finland's calves in the default) they were free in the least-squares fit and set the fodders' base multipliers
  (DE110000 grass 12.6 against 11.2 EUR/t; FI180000 5.6 against 3.6). Now held in both forms
  (supply/regional_nlp/calibration.py): the base fodder duals at their base values, the base unchanged (1e-6), the
  Green Deal step's activities within 0.4% (without the members' rations) and 0.1% (Finland, the default).
- **The supply side at CAPRI's prices, a check tool (29 November 2026; KNOWN_ISSUES K196):**
  tools/check/check_supply_gd.py runs the run script's Green Deal with CAPRI's Green Deal prices handed to the supply
  models after each market solve (the EU blocks' PMRK, the member states' raw milk PPRI, Norway's), the young animals
  cleared between the solves: each region's response at CAPRI's prices, for K196's full-EU run (DK000000 + DE110000:
  18 iterations).
- **CAPRI's stop rule with %ghgAbatement%; its abort on negative own-price effects (29 November 2026; KNOWN_ISSUES
  K198):** the loop goes on through the third step with %ghgAbatement% on (capmod/price_forecast.gms l. 374), which
  the Green Deal group's and the carbon tax's CAPRI files set (PolicyScenario.ghg_abatement): such a scenario stops
  at its fourth step at the earliest. The market supply Hessian is checked as CAPRI's calibrate_supply.gms l. 482-497
  checks it, on the rows CAPRI's matrix has (the dairy products' rows, derived from milk at fixed shares, are not:
  their entries are milk's cross response); the Hessians cached here pass.
- **The LUC priors' builder reads its CSV inputs exactly (29 November 2026; KNOWN_ISSUES K88):** tools/build/build_luc_priors_2030.py read luc_2030.csv and regional_units.csv with plain pandas (test_exact_io's check, the cloud suite of test/luc-necr); now capri_mod.csvio.read_csv. luc_priors_2030.csv rebuilt: 180 of 9,000 modes change in the last digit (at most 5e-16 relative).
- **Rice CH4 and NOx in the accounts; the register's statuses (29 November 2026; KNOWN_ISSUES K189, K198):**
  CAPRI's GWPCH4RIC_ (supply_model.gms l. 3161-3169) at its IPCC default of 200 kg CH4 per ha (envind/gases.gms
  l. 453; parameter EF_CH4_RICE) with the rice option's factor (MC_GHG_Miti_Factor, 1: COMB2_RICE is not a column,
  and CAPRI's reference and Green Deal step adopt it nowhere) in GCH4 and GGWP, so in the emission tax's coefficient
  of PARI (5 t CO2-eq per ha at GWP 25); CAPRI's NOXMAN_, NOXAPP_, NOXGRA_ on the loss cascade's NOx shares at the
  solution, the mineral N's at GASTOTNETF_'s share (CAPRI's NOXSYN) and NOXTOT_ (capri_mod/environmental/nox.py, the
  cascade's pass now shared with the leaching, unchanged). CAPRI's rice CH4 in every unit of its 2030 reference and
  Green Deal step within 1e-12 (capri_mod/tests/test_rice_nox.py). At a 2030 run (DK000000, IT110000): IT110000's
  rice CH4 at the baseline CAPRI's reference PARI x 5 t; DK000000's NOx at the baseline within 0.6% of CAPRI's
  reference with endogenous technologies (the cascade's source), its manure NOx 10% and application NOx 3% above
  CAPRI's greendeal_ref (ghgAbatement off), whose per-head losses differ (K189). The premium items DPCN, DPADDSHGM, DPENERCRP,
  DPSILA pay nothing in CAPRI's 2030 runs and DPNONCAP's rates outside the EU are CAPRI's already (1,575 cells, 7e-15):
  nothing to port. The register's statuses corrected (DEP-8: K93 resolved; DEP-48: NECR a fixed model activity;
  DEP-59 to DEP-62 in the model since 28 November; DEP-53 waits for the animal options per member). The Green Deal's
  solution does not change (no emission price).
- **K217: the histosol shares of Albania and Bosnia as CAPMOD's (28 November 2026):** CAPMOD's supply call has no
  FAO peat share (calc_lulucf_carbon.gms l. 851 kills p_peatsh after the market model's call, which runs first), so the
  Western Balkans' fallback is p_peatsh_def / 100: 0.0006 for Albania and Bosnia, where tools/build/build_histosol.py
  had FAO's 0.00049 and 0.00143. The builder follows CAPMOD's sequence; histosol.csv rebuilt (only AL000000 and
  BA000000 change: shares, CO2HIS, CH4HIS, N2OHIS per ha, the fallowing's calibration); all 250 units now equal CAPMOD's
  file and the LULUCF port's coefficients, and CAPRI's Green Deal reference (dataOut N2OHIS of AL and BA 0.0122571 kg
  per ha of ARAB; CAPRI's supply-only calibration run, which has no market call, keeps FAO's: test_capri.py's histosol
  test re-anchored on the reference). Test: test_lulucf_parameters.py (1 new).
- **K218: the fertiliser priors' slack at CAPRI's size (28 November 2026):** CAPRI's Green Deal group frees the slack
  of the priors' partial derivative (v_fertDistPartialSlack, set_fert_priors.gms l. 773-782) for flows with a prior
  mode below 5e-3 and gives the listed (region, group) pairs +-(mode + 0.1); the settings
  fertiliser.partial_slack_tiny_t and partial_slack_listed_add_t had 5 and 100 t, reading these as 1000 t. They are t
  (v_fertDist is in t, fert_dist_results.gms l. 389; priMode = kg/ha x 1000 ha; sim_ini's priMode of IT31's manure N to
  barley 0.2188 = the model's mode): now 0.005 and 0.1. Found by DEP-10 item 11's trace: IT31's first Green Deal solve
  failed (2728 iterations), with CAPRI's sizes it solves in 227 without an exemption. In the ES51 + IT31 Green Deal
  pair no relaxation is left (before: ES51 "duals", IT31 "caps:SUGB"); prices within 6.1e-6, activities within 0.3%
  but IT31's sugar beet (8.2 -> 5.8 ha), the fertiliser allocation of the small groups moved (IT31's barley mineral N
  0.14 -> 96.2 kg/ha, CAPRI's step 96.3). The baseline is unchanged. In the 20-unit pair the allocations of PT18,
  NL22 and HU22 move (PT18's sugar beet mineral N 24.2 -> 75.5 kg/ha, CAPRI's 90.8), prices within 6.0e-7; NL22
  needed the inner duals widened once at 10898e7, not at 8dca08e (its groups' split is not unique: the solve's
  path). Tests: test_capri.py (1 new),
  test_assignments_a5.py. Also corrected: inner_fert.py's docstring said the model writes CAPRI's normalized first-order
  condition; CAPRI's switch p_useNormalizedFertDistInFOC is 0 (the model's row is CAPRI's x the mode).
- **DEP-37: ProcFudge_ per behavioural region in the other products' processing (28 November 2026):** CAPRI's
  ProcNQ_ and ProcFudge_ are per RMS (arm/market_model.gms l. 1140-1163); the crushing had them per RMS, the other
  products' processing per model region (the EU's two blocks sum its 26 member-state regions; MED, MER_OTH, URUPAR and WBA several
  RMS each), so an RMS whose ProcNQ_ falls below 0 was carried by the cell's sum. Now the sum over the cell's RMS of
  ProcFudge_ on each RMS's share of the base (processing_ad.proc_nq_function, the parameters' rms_q0). At the full-EU
  Green Deal checkpoint's EU prices (a diagnostic with the market price ratios) 2 of 537 EU member state x product
  cells cross 0: Malta's apples and Greece's wine. ProcFudge_ stays always on (CAPRI's after the widening; the same
  outcome to 1e-5 of the base). The 20-unit Green Deal pair (8dca08e against 10898e7): activities and prices within
  3e-12 (the per-RMS terms' 1e-11; at that pair's prices no RMS's processing reaches 0). Tests:
  test_processing_ad.py (1 new).
- **CAPRI's carbon balance and soil carbon sequestration, CO2SEQ (28 November 2026; register K189):**
  reports/calc_cbalance.gms with CAPRI's approach B (%CarbSeqApp% = B: the century model's slopes on the change of the
  residues' and the manure's carbon input against CAPREG's 2017 balance, over max(20, simulation - base year)), one
  function per statement in capri_mod/environmental/equations/calc_cbalance.py (the products' composition and carbon
  contents, the feeds' and the young animals' carbon, the respiration per MJ of net energy, the dry matter and energy
  contents, CAPREG's base, the animals' carbon excreted, the manure trade's, manure management's methane and CO2,
  the housing runoff, the grazing and applied inputs, the residues, the options' sequestration per ha and their terms
  in CO2SEQ, GROF CO2SEQ, the remaining cropland's and grassland's CO2SOI), the crop residues of envind/cropresidues.gms
  (IPCC 2006 table 11.2, its fills and adjustments) in equations/cropresidues.py, run in CAPRI's order by
  capri_mod/environmental/carbon_balance.py region_balance. The data: tools/build/build_carbon_balance.py from
  sim_ini_21730 (CAPRI's code tables after def_cbalance.gms, the century model's, IPCC's table, MITERRA's manure
  shares and runoff of 2030, DATA at "Y") and CAPREG's res_17<CC>.gdx (CRESID, INPGRA, INPAPP, UAAR); capri_data/2017/
  environment/carbon_*.csv, capri_data/baselines/capri_greendeal_ref/1730/environment/crop_residues_2030.csv,
  carbon_dm_energy_2030.csv, manure_n_shares_2030.csv; CAPRI's sets of the balance in capri_data/codes/capri
  (tools/build/build_code_lists.py). Checked at CAPRI's 2030 reference solution, every EU regional unit (250), from its
  levels, rations, young animals, manure methane and N, the member states' feed use, straw and manure trade: the
  carbon per head of every animal, EXCRET, MTRADE, CH4MAN, CO2MAN, RUNANI, INPGRA, INPAPP, CRESID, CO2SEQ per crop,
  GROF CO2SEQ and CO2SOI of CRPCRP and GRSGRS within 2.4e-13 of CAPRI's reported values
  (tools/check/check_calc_cbalance.py; on the way the default products of Map_prd needed every ROWS element: sugar
  takes molasses' composition). Two of CAPRI's statements look like errors, ported as written (KNOWN_ISSUES K189).
  In the run's results (block carbon, per regional unit; the lulucf block's CO2SEQ, its CO2SOI and GLUC with it):
  capri_mod/environmental/carbon_report.py takes the year's items at the run's solution as CAPRI's %carbstep% 2 does
  after the market (reports/sol_simy.gms l. 2682-2684): the crops' levels and UAAR, the residues at the scenario's
  yields of the year, the model's animals split into CAPRI's by their levels at "Y" (the project lead's choice until
  the cattle's members are in the model), each with its model animal's ration and manure N per head and its own young
  animals, the accounts' manure methane, the manure trade, the straw, the member states' feed use from the market's
  solution (MarketModule ev.feed_now_ms, the project lead's choice) and the fodder from the units' rations, the LUC
  estimation's remaining cropland and grassland; with the Green Deal group or an emission tax (CAPRI's
  %ghgAbatement%) the winter cover's, the tillage options' and the legume share's terms (the winter cover's initial
  share: CAPRI's cover_crops.gms l. 309-349 in capri_mod/supply/equations/cover_crops.py, wintercov_inishare_2030.csv;
  the legume share's sequestration: envind/leg_share.gms l. 80-83, leg_share.othImpact_CO2SEQ_LegSh). Departures
  (the inputs, not the statements): the members' rations and manure N per head their model animal's, the straw per
  ha the year's at "Y". The winter cover's initial share with CAPRI's EFA 2015 catch-crop areas (dat/envind/ccEfa.gdx,
  the project lead's file of 28 November 2026; its extract capri_data/sources/raw/capri/dat/envind/ccEfa.parquet; the
  same 134 values as the gdxdump ccEfa.csv uploaded on 7 November, which the extractors had stopped writing on 29
  October as read by no code): at CAPRI's Green Deal step the winter cover term of CO2SEQ (a non-grass crop's CO2SEQ
  less GRAE's) equals CAPRI's in all 220 units that have it within 1.1e-6 (49 units off with SAPM's share alone). The 20-unit Green Deal pair (3cf546d against 8dca08e, the same units): every result equal at rtol 0 but the
  run's metadata and the two new blocks; the base's EXCRET and INPGRA within 2.6% of CAPRI's reference in the 19 EU
  units, CRESID within 7% in 16 (AT330000 43% below, IR010000 30%, PT180000 16%: the model's own 2030 levels),
  INPAPP -46% to +40% (the units' manure trade and straw); GROF CO2SEQ's change in the step (check only, CAPRI's step res_2_1730greendeal_lnds8_..._oth00defaultA):
  the same sign in 17 of 19 units, within 20% in 9, the 19 units' sum +1,800 against CAPRI's +1,596 (1000 t CO2);
  opposite in RO040000 and IR010000. The run pickle keeps both blocks (tools/run/run_f2f_2030.py, {unit: {item:
  value}}). Tests: test_calc_cbalance.py (10).
- **The premium cut of a region without a ceiling above EPS (28 November 2026; register K140):** prmcut.gms l. 203-219
  leave such a region's CEILCUT at its reset 0, which p_premPaym does not take, so its units take the cut of the level
  above (l. 226-250); the port gave it a cut of 1 (capri_mod/policy/equations/prmcut.py p_premData_CEILCUT). Ile-de-
  France (FR100000, LFA ceiling -0.00015 million EUR) now takes France's cut 0.634 and Midi-Pyrenees (FR230000, -0.00012)
  its NUTS 1 region's 0.5925: their 28 effective LFA premiums equal CAPRI's 2030 reference within 1.1e-8; no other
  premium of the ported schemes moves (all EU units at the trend levels). The 2030 premiums rebuilt
  (capri_cap_premium_2030.csv: Ile-de-France's crops 3% lower). The 0.984 CAPRI reports as France's CEILCUT is
  reports/aggreg_pp.gms's, from the effective payments, not prmcut's. Tests: test_premium_cut.py (1 new).
- **CAPRI's LULUCF report (28 November 2026; register K189):** the statements of calc_lulucf_carbon.gms's report
  call (reports/sol_simy.gms l. 1684-1700), from which CAPRI's reported LULUCF items come:
  capri_mod/environmental/equations/calc_lulucf_carbon_report.py (the totals by source, IPCC and CRF, the per-ha
  values, the data cube CAPRI reports: IPCC's, forest management's biomass and the burning from the CRF, the forest
  correction factors; GLUC, GCO2, the GROF totals) and environmental/lulucf.py report_call. Checked at CAPRI's own 2030
  reference: CO2BIO, CO2BIOfrom, CO2BIOto, CO2SOI, N2OSOI, the burning, CO2HIS, CH4HIS and GLUC equal CAPRI's
  reported GROF items in all 26 member states within 1e-12 (CO2SOI and GLUC with CAPRI's CO2SEQ, which its report adds
  on the remaining cropland and grassland: reports/calc_cbalance.gms, not yet ported). In the run's results: the block
  "lulucf" per unit and the EU (results_items.csv: CAPRI's DATA(RU, "GROF", gas)), from each unit's LUC estimation at
  its solution, its land types and its idled histosols (v_Miti = the idled area over CAPRI's histosol area of
  idleHisto_), without CO2SEQ. Tests: test_lulucf_report.py (13).
- **The LULUCF rows of CAPRI's supply model (28 November 2026; register K189):** capri_mod/supply/equations/
  supply_model/lulucf.py, CAPRI's compiled forms (%debugBIOSOIEqu% is on in supply_model.gms l. 66: the per-transition
  rows GWPCO2BIOlucpos_, GWPCO2SOIlucpos_): LANDSHARE_, bioMassPerHa_, GWPCO2BIO_, socGrslnd_, SOCFactor_,
  GWPCO2SOI_, GWPN2OSOI_, the burning, GWPCO2HIS_, GWPCH4HIS_, GWPLUC_; capri_mod/environmental/lulucf.py the
  coefficients' supply call for the model's units (r_ragg their member state) and the rows per unit at a solution, the
  variables CAPRI fixes held at the coefficients (set_miti_bounds.gms l. 755-784). COCO2's forest correction factors
  (tools/build/build_lulucf_corf.py -> capri_data/2017/environment/lulucf_corf_coco2.csv) and CAPRI's average at the
  simulation year (prep_lulucf_carbon.gms l. 204-205: over 2015-2019, divided by 5, the missing 2019 as 0, so 4/5 of
  COCO2's factor; the same rule gives 10,019 of the CRF file's "Y" values). Checked at CAPRI's own 2030 reference
  (its transitions and land in luc_2030.csv, summed per member state, against capri_gd_effect.csv): CO2HIS, CH4HIS,
  the burning, N2OSOI and CO2SOI (CAPRI's reported CO2SOI includes CO2SEQ) equal in all 26 member states within 1e-12;
  CO2BIO in 9, within 0.94% elsewhere: CAPRI reports from its report call of calc_lulucf_carbon (reports/sol_simy.gms
  l. 1684-1720), which weights cropland's and grassland's biomass with the class's climate shares, the row with the JRC
  classes' (a point for the project lead). The LULUCF inputs renamed *_2030.csv (the data layout's year rule). Found
  on the way: K217 (the histosol shares of Albania and Bosnia). Not yet in the run's accounts. Tests:
  test_lulucf_rows.py (8).
- **The LULUCF block's inputs and coefficients in CAPRI's form (28 November 2026; register K189, the project lead's
  order of 27 November 21:59):** (1) CAPMOD's 8 LULUCF inputs (capmod.gms l. 592, 797: lulucf_parameter_sup.gdx and
  _mrk.gdx, sent by the project lead) as CSV (tools/build/build_lulucf_parameters.py -> environment/lulucf_*_2030.csv, the
  union of the two files, which agree on every common key). (2) envind/calc_lulucf_carbon.gms's per-hectare parameters
  (capri_mod/environmental/equations/calc_lulucf_carbon.py, one function per CAPRI statement block): the climate
  shares, the land use shares, the biomass stocks and CO2 per ha, forest management's CO2, the forest correction
  factors, the soil organic carbon and its stock change factors, the burning and the histosols' gases; CAPRI's LULUCF
  sets as code lists (tools/build/build_code_lists.py). Checked against CAPRI's run: the 45 market regions' derived
  values in sim_ini_21730 (p_sharClimLuJRC 3,012, p_soilCarbon 3,085, p_SOCfactor 1,008, p_BioHisBur 668 records)
  from the market file's inputs, every record equal within 6.4e-16 relative (tools/check/check_calc_lulucf_carbon.py).
  GAMS's assignments read the assigned symbol's values from before the statement; the any_lu completion reproduces
  CAPRI's records only so. Not yet used by the model's run (the LULUCF rows as accounts are the next step). A point for
  the project lead: CAPRI converts the histosols' CH4 factors with 44/12. Tests: test_lulucf_parameters.py (9),
  test_calc_lulucf_carbon.py (10).
- **K216: NECR's 2030 premium (28 November 2026):** CAPRI's 2030 reference pays NECR a premium in 119 units (51.69 EUR
  million in the model's 2017 money; Denmark 233.94 per ha), which the model's 2030 premiums had left out (they took
  the 2017 table's columns). NECR's column at 2030 and its scheme shares rebuilt; NECR is fixed, so only its income and
  the premium accounts change. The 2017 builders and labour_coef leave NECR out, as CAPRI's data have none there.
- **K215: the 2017 young-animal tables' base net exports with the suckler cows and heifers (28 November 2026):**
  tools/build/build_young_animals.py read the raw herd table (CAPRI's SCOW, HEIF) by the model's names, so those heads
  were 0 in base_net_export; read by the table's columns now. The field is read by no model code: no run changes.
- **K214: the builders' fallback units a fixed list (27 November 2026):** the EU-wide fallbacks, medians and averages of
  five builders are taken over the units of the EU and Norway (tools/lib/_model_regions.FALLBACK_UNITS), as decided on
  4 November 2026; the list was read from the setting run.supply_countries_outside_eu, so CAPRI's 250 units, its default
  since 24 November, would have moved them on a rebuild (CAPRI's reference trajectory: 136 of 143 EU growth factors).
  No data file had been rebuilt since; the five builders rebuild their files unchanged. No run changes.
- **CAPRI's new energy crops (NECR) as a model crop (27 November 2026; the project lead: "Do NECR now"; register DEP-9,
  KNOWN_ISSUES K138):** a fixed crop on permanent land (CAPRI's MFCACT, sets.gms l. 131-143), with no base-year level
  (CAPREG has none in any country) and its level and output at the simulation year CAPRI's, which its trend projection
  sets (capmod/load_base_data_and_trends.gms l. 337-341, 598-599; sim_ini_21730's DATA(RU, NECR, LEVL | OCRO, "Y"):
  tools/build/build_necr_2030.py -> necr_2030.csv, 119 units, 251.4 thousand ha in the EU; ProjectionModule.DATA_NECR_Y
  with CAPRI's 2030 reference as the trajectory); its one output OCRO at OCRO's unit value (PACT_TO_Y NECR.OCRO,
  sets.gms l. 5411; region_build.UVAG_PACT_TO_Y); no inputs (CAPRI's PACT_TO_I rows carry no data at "Y"); its nutrient
  coefficients CAPRI's 2030 reference's, already in the 2030 environment data. Until now its area sat in the land data
  as idle permanent-crop land, outside the UAA and the accounts. Denmark's 2030 baseline: the activities unchanged
  (2e-7); the UAA 2,659.48 kha, CAPRI's UAAR (99.6 below before); OCRO's gross production 128.58 kt, CAPRI's (103.69
  before); the EAA's gross output +35.2 EUR million. Seven units' Green Deal pair (DK, AT12, DE21, FR21, ES41, PL41,
  IT32): the baseline's activities within 1.6e-6 of the run without NECR; the Green Deal step's activities within
  0.15% and its prices within 1.1% (its targets are shares of the UAA, which now includes NECR: Denmark's organic
  area +10.1 thousand ha). Test: test_necr.py (3).
- **The carbon tax scenario cites CAPRI's carbtax50_endotech_set14td.gms (27 November 2026, the project lead):** the
  file of CAPRI's EUR 50 tax on the Green Deal reference's CAP policy (pol_input/cap_after_2014/ref.gms, as
  pol_input/greendeal/ref.gms l. 23); carbtax50_endotech_set12.gms builds on mtr_rd.gms. The tax is the same; the
  scenario keeps the Green Deal reference's mitigation options, and its note records where the file's own list
  differs (l. 188). No run changes.
- **CAPRI's pesticide module, its agg5 stage (25-27 November 2026; register DEP-51, DEP-59 to DEP-62; the project
  lead's choice of 26 November: CAPREG's p_pestPar read, pest_cor.gms not ported):** setting supply.pest_disagg
  ("none", CAPRI's default; "agg5"). (1) The data: CAPREG's 2017 applications of the five aggregates (g per ha), their
  unit values (EUR per kg) and maxDamage (tools/build/build_pesticides_2017.py; code list pesTSAgg). (2) CAPRI's
  calibration at 2030 (supply/cal_pesti.gms, capri_mod/supply/equations/cal_pesti.py): the yield's value without
  damage, the marginal fertiliser cost, the price-damage ratio, the power and linear damage functions, cell by cell
  in CAPRI's loop, with CAPRI's test of it (pesti_test.py; tools/build/build_pesticide_calibration_2030.py ->
  pesticide_margins_2030.csv, pesticide_par_2030.csv). (3) The supply model: the yield factor yldPestFac_ on the
  crops' output, the fodder balances, the nutrient need (on DATA(crop, FNUT)'s part), the residues and the N surplus
  rows (CRESID, EXPPRD, BIOFIX), the regional use rows pestiUse_ and pestiTot_ with v_pestiQuantReg's bounds and the
  quota of a quota scenario (define_inputs.gms l. 141-166), the emission tax on the residues' and fixation's N2O the
  yield factor moves; the accounts take the solve's yield factors. (4) The applications as CAPRI's runs have them
  (setting supply.pest_applications, "exogenous" the default): CAPRI's reference policy files fix them
  (pol_input/cap_after_2023/ref.gms l. 21-23: "otherwise supply is unstable"; set_supply_bounds.gms l. 180-189), a
  scenario moves them by a change factor (define_inputs.gms l. 117-136): the Green Deal's from PLAP's target and the
  organic area's (conventional_io.gms l. 128-134, organic_io.gms l. 74-76), with no separate yield loss and PLAP's
  change 0 under the module; "endogenous" leaves the calibrated cells free. (5) CAPRI's fixation N2O (GWPN2OFIX_) in
  the accounts on CAPRI's report basis (envind/gases.gms l. 600-616: the reported NITF x BioFix x the need
  multiplier), outside GN2O and the tax as in CAPRI (register DEP-8): Denmark's 139.41 kt CO2-eq at the base, CAPRI's.
  Two possible CAPRI errors followed as coded and reported to the project lead: the organic cut to the pesticides
  counted twice (20% target and 10% organic: x 0.72, not x 0.80), and the organic yield gap x 0.45 with the module
  where the comment implies 0.55 (organic_area.gms l. 182-186). Checked on seven units' Green Deal pair (DK, AT12,
  DE21, FR21, ES41, PL41, IT32; 24 iterations each, no non-optimal regional solve): the baseline with the module equals
  the one without to 4e-8 (levels and outputs); in the Green Deal step, yields with the module against without: soft
  wheat -7.6% against -5.6%, barley -10.5% against -8.8%, sugar beet -12.3% against -7.8%, grain maize -11.2% against
  -11.7%. CAPRI's Green Deal result ran with the module off. Tests: test_pesti_supply.py and the calibration's tests.
- **The UK, the Western Balkans and Turkey on the GUI's maps (27 November 2026, the project lead: the scenario
  comparison's map of the regional units did not show the UK; "do the same" for the Western Balkans and Turkey):** the
  NUTS-2024 table (capri_data/codes/capri_units_nuts2024.csv) links the EU's and Norway's units only, the UK is not in
  NUTS 2024, and CAPRI's Green Deal extract kept only the member states, so the comparison's regional table dropped
  those 29 units on both sides. Now: one shape per unit (capri_gradio/geo/build_units_outside_nuts2024.py ->
  units_outside_nuts2024.csv; Eurostat GISCO, 1:20 million): the UK's NUTS-1 regions of NUTS 2021, London joined to the
  South East as CAPRI's UKJ00000 holds both (capdis/sets/sets.gms l. 2640-2641); the Western Balkans' countries (NUTS
  2024 level 0); Turkey's NUTS-1 regions (NUTS 2024 level 1), in place of the NUTS-2 shapes they cover. One shape per
  unit, so no split by area weights (Eurostat has no UAA by region for these countries). The GUI's mapping and
  boundaries add them (results_data.nuts_mapping, nuts_geometry; capri_mod/nuts_reporting.py and the NUTS-2024 table
  unchanged); CAPRI's levels of the same Green Deal pair for those units in
  capri_data/validation/greendeal_2030/capri_gd_effect_outside_eu.csv (tools/build/extract_capri_gd_pair.py; the member
  states' file unchanged to the byte). The comparison's scatter and correlation stay on the EU's units. A check on the
  Space's Green Deal run (88c2e99e3db9): the 29 units on both maps; the UK's GRAI +4.1% to +5.4% here against CAPRI's
  +8.0% to +11.0%. Test: test_results_browser.py (1).
- **The split of the large modules (26 November 2026; the plan of 25 November, the project lead: modules over 1,000
  lines into parts with names a reader understands):** each large file stays as the main file, slim, with its entry
  points, and re-exports every name its parts define, so no import elsewhere changes; the code moved as it was (the
  classes' methods into mixin blocks the class is composed of, ahead of its other bases, so the methods resolve as
  before). supply/supply_module.py (3,690 lines -> 256) into supply/regional_supply/ (tables, pmp_calibrator,
  regional_model, net_revenues, constraints, solve, region_build, n_balances, region_loop); supply/capri_regional_nlp.py
  (2,096 -> 284) into supply/regional_nlp/ (solver_options, feed_terms, problem, fertilisation, abatement, calibration,
  response; the switches other modules set, KKT_MODE and SOLVE_PROBE, and the solve stay in the main file);
  feed/equations/req_or_man_fnc_req.py (2,739 -> 84) into feed/equations/requirements/ and req_or_man_fnc.py (1,949 ->
  101) into feed/equations/manure_output/ (by animal group, in the GAMS file's order); the CAPTRD equation modules
  national_supports.py (1,837 lines), biofuel_trends.py (1,651), fix_est.py (1,508) and load_aglink2023dgAgri.py (1,488) into national_support/,
  biofuel_trend/, estimation_bounds/ and aglink2023/; projection/equations/load_base_data_and_trends.py (1,442) into
  year_data/; model.py (1,722 -> 449) into coupling/run_scenario.py (CAPRIModel._run_scenario, 1,198 lines: one
  function, its steps not yet apart) and coupling/result_tables.py. The parts get their parent module's names as the
  earlier blocks do (capri_mod/utils/mixins.py inject_names, coupling/__init__.py inject); the code-number
  classification follows the code (04_code_data_status.sql). Checked: a mini-EU Green Deal pair before and after
  equal to the last digit (every number of the results equal; only the run's metadata, its times, differ); one file-relative path
  in the moved year_data/residues.py corrected for the deeper folder (test_feed_chain); the tests that read the modules' source read the parts too.
- **The fodder at the solution's dual (26 November 2026, the project lead: "switch it to CAPRI's form"; KNOWN_ISSUES
  K213, register DEP-54):** PSHW, the fodder crops' output value per t fed, is the fodder balance's dual at the solution
  (SupplyResult.fodder_duals) in the baseline and in a scenario, as CAPRI's (reports/sol_simy.gms l. 737-757); the fed
  fodder at the same dual (UVAG(FODDI, SIM) = PSHW with FODDMARKUP 0, l. 756-757; IncomeDistributionModule.
  feed_by_animal), and the milk for feeding the animals produce (COMF, SGMF, CAPRI's FODDO) too (milk_for_feeding_output),
  in the income and in the account by item. Until then the fodder kept the balance's reference value in a scenario.
  Measured on the Denmark and Croatia Green Deal pair: the solution and each region's MGVA unchanged (an internal flow:
  4,986.3 and 1,250.8 EUR million at the baseline), the accounts' DIFF 0; Denmark's fodder activities -307.9 against
  -342.7, its herds 1,824.9 against 1,859.7 at the baseline (the model's duals there 4% above CAPRI's 2030 values, other
  fodder 40.51 against 38.91 EUR/t). The account at producer prices moves with it (Denmark's EAAP TOOU 9,769.4, TOIN
  5,931.9, MGVA 4,505.0: the fodder outputs count at (NETF / GROF)^2, the fed fodder in full). Tests:
  test_sol_simy_mitigation.py (the fed fodder at the dual), test_water_income.py (slow).
- **The accounts' and the welfare's aggregates (26 November 2026; registers DEP-56, DEP-58):** the product and account
  aggregates of a member state's accounts (reports/aggreg_res_data.gms l. 50-91: OAGG, EAAGA, R_T_OAGG less CERE's WHEA
  and OANP's MILK; coupling/equations/aggreg_res_data.py), the regional aggregates of the member states' accounts where
  all their member states are in the run (REGAGG by MAP_RR: A_EU_WEST, A_EU_EAST, EU_WEST, EU_EAST, EU, EU27yr19;
  sol_simy.gms l. 2317-2403; sol_simy_ms.py DATA_BALPOS_REGAGG, DATA_UVAG_REGAGG, DATA_UVAP_REGAGG, DATA_UVAB_REGAGG),
  and the welfare by product's product aggregates and market and world regions (welfare.gms l. 864-868, 897, 901-902;
  market/equations/welfare.py p_welfareRes_rmAgg, p_welfareRes_OAGG, p_welfareRes_RW): capri_mod/income/
  eaa_aggregates.py, in results["eaa_ms"] and results["welfare_products"]. The young animals bought are now by CAPRI's
  IYANI (over the categories each activity uses, by value; heads from the young-animal tables), the manure and the milk
  for feeding of the animals' other outputs in quantity. CAPRI's sets as its run built them (build_code_lists.py: OAGG,
  EAAGA, REGAGG, R_T_OAGG, RMS_TO_RM, RW_TO_RM). Denmark at the baseline against CAPRI's 2030 reference (EUR million,
  2017 money, a check only): CERE 1,131.4 against 1,131.5 (GROF 8,809.6 and NETF 7,670.8 both CAPRI's), MEAS 3,777.3
  both, VGPM 353.2 both, IANC 1,097.4 against 1,090.4 (heads 20,744 against 20,935), MANC 634.2 against 635.5, FODC
  449.9 against 415.1 (the fodder at the model's duals; its GROF without CAPRI's straw, K211); the welfare's CERE -67.0
  against -65.7, MEAS 2,059.4 against 2,028.3, ALLP 2,400.3 against 2,367.7. Not done: the welfare's market-model split
  (MARRC); CAPRI's AGGA in its Danish reference is MGVA less the rents (not traced; the model's AGGA is MGVA). Tests:
  test_eaa_aggregates.py (3).
- **Income I2c, a member state's accounts at producer and basic prices (26 November 2026; register DEP-56):** where
  all of a member state's units are in the run, CAPRI's member-state row: the units' gross accounts by item summed in
  CAPRI's codes (the crops' products by PACT_TO_Y, the animals' market products, their other outputs split into
  manure, milk for feeding and young animals: income/eaa.py _other_output_parts), NETF = GROF - SEDF - LOSF - INTF
  (reports/sol_simy.gms l. 1964-1970) with the final products' seed and losses in proportion to production at CUR
  (l. 1889-1898; sim_ini_21730's DATA, tools/build/build_ms_farm_balance.py -> ms_farm_balance_2017.csv,
  ms_farm_balance_2030.csv), the young animals' internal use (l. 789-799), the fertilisers' purchases summed over the
  regions (l. 315, 866), the manure's NETF 0 (l. 874); UVAP = UVAG x NETF / GROF (l. 2389-2390); UVAB a market
  product's UVAG plus the base year's wedge (reports/sol_market.gms l. 1336-1337), a good outside the market part its
  base year UVAB by inflation (l. 70; ms_unit_values_2017.csv); EAAP, EAAB, TOOU, TOIN, GVAP, GVAB, MGVA (l. 2547-2562).
  Ported (coupling/equations/sol_simy_ms.py, market/equations/sol_market.py DATA_UVAB_MARR) and applied in
  capri_mod/income/eaa_ms.py (results["eaa_ms"], block "eaa_ms" of the long table). CAPRI's sets END, IOE, MARR and
  O_TO_YANI as its run built them (build_code_lists.py). The regional account now holds the fodder crops' outputs in
  fresh matter at UVAG(FODDO) (CAPRI's unit; the grassland's margin is in dry matter), the NPK need in quantity (kt)
  and the animals' market products' tonnes (products_t). Measured on a Denmark and Croatia Green Deal pair (EUR
  million, 2017 money; CAPRI's 2030 reference deflated by 1.019^13, a check only): Denmark's ratios NETF / GROF are
  CAPRI's to the third decimal and its items at producer and basic prices within 0.5 of CAPRI's but where the gross
  account differs already (other crops OCRO 34.0 below, INPO 3.7, PLAP 4.8, IPHA 2.3: income I2), the milk for feeding
  (CAPRI's NETF twice its GROF in a member state of one unit: 46.7), the chicks in OTHER_O (15.3) and the options'
  items (mitiO 23.1, mitiI 158.3, at the region: DEP-54); EAAP TOOU 9,757.5 against 9,799.6, TOIN 5,896.8 against
  5,740.6, MGVA 4,528.2 against 4,749.8 (PRME 667.5 against 690.8, income I1); EAAB TOOU 8,157.2 against 8,175.8, TOIN
  3,757.5 against 3,761.2, GVAB 4,399.7 against 4,414.7. The young animals' heads are CAPRI's (Denmark's bulls 118.03
  against 118.03 thousand produced, piglets 19,871 against 19,869). Tests: test_eaa_ms.py (6), test_water_income.py
  (the fodder's unit, slow).
- **The farms' profit and the domestic support by market product (26 November 2026; register DEP-58):** CAPRI's
  ProfitAgr(XX1), the activities' MGVA x levels by their main product in PACT_TO_XX, INPE the activities and items
  outside the market's products, LAND minus the rents (reports/welfare.gms l. 441-460), and PSEs(XX1), minus the premium
  outlays of the product's outputs over CAP_TO_TRD, INPE the others' (l. 714-749): ported (market/equations/welfare.py
  p_welfareRes_ProfitAgr_INPE, p_welfareRes_ProfitAgr_LAND, p_welfareRes_PSEs_XX1, p_welfareRes_PSEs_INPE,
  p_welfareRes_EAAG_PSEs; p_welfareRes_ProfitAgr now by product) and applied per member state of the run's units
  (capri_mod/income/welfare_products.py; results["welfare_products"], block "welfare_products" of the long table). The
  sets are CAPRI's as its run built them (sim_ini_21730: capri_data/codes/capri/PACT_TO_XX.csv, CAP_TO_TRD.csv,
  tools/build/build_code_lists.py; its other outputs unchanged); the income gives the technology mix's MGVA per crop
  (MGVA_mix). Measured on the mini-EU Green Deal pair (the solution identical; EUR million, 2017 money): in every member state the rows add up to its ProfitAgr and PSEs; Denmark's against CAPRI's 2030 reference (ref2030_welfare.parquet, a check only) dairy 1,758.1 against 1,738.5, pork 1,930.1 against 1,896.8, beef 100.2 against 92.6, wheat -9.7 against -11.1, barley -30.8 against -28.1, LAND -793.0 against -805.7; PSEs by market product within 0.5 (barley -167.9 against -167.4, wheat -131.2 against -130.8), INPE -245.8 against -270.3 (CAPRI's new energy crops, K138); ProfitAgr's INPE 838.4 against 1,024.3 (the options' net cost, -135.1, booked there; the model's Denmark 121.8 below CAPRI's). Tests: test_welfare_products.py (3).
- **Income I2b, the accounts at producer and basic prices of a regional unit (26 November 2026; register DEP-56):**
  CAPRI's EAAP = NETF x UVAP / 1000 and EAAB = NETF x UVAB / 1000 (reports/sol_simy.gms l. 2547-2548), a regional
  unit's NETF its mineral fertilisers' purchases at the solution (NETF = - v_netPutQuant, l. 309), the premiums PRME
  (l. 2552-2554), TOIN, GVAP, GVAB and EAAP's MGVA (l. 2558-2562); ported (coupling/equations/sol_simy.py
  DATA_NETF_FNUT, DATA_EAAP_IO, DATA_EAAB_IO, DATA_EAAP_PRMDE, DATA_EAAP_GVAP, DATA_EAAB_GVAB, DATA_EAAP_MGVA) and
  applied at each regional solution (capri_mod/income/eaa.py eaap_eaab: the regional NLP's purchases of N, P2O5,
  K2O). UVAP and UVAB are the member state's base year values moved by inflation (capmod/
  inflation_and_trend_interpolation.gms l. 69-70, DATA_UVAP_IO_SIMY, DATA_UVAB_IO_SIMY), from sim_ini_21730
  (tools/build/build_fnut_unit_values.py -> capri_data/2017/environment/fnut_unit_values_2017.csv; the kept extract
  fnut_uvap_uvab_bas.parquet). In results["eaa"] (the purchases' NETF, UVAP, EAAP, UVAB, EAAB) and the welfare
  table (EAAP_TOIN, EAAP_GVAP, EAAP_PRME, EAAP_MGVA, EAAB_TOIN, EAAB_GVAB). Checked at the 2030 baseline of DE110000
  (one unit's run) against CAPRI's 2030 reference (dataOut, a check only, 2017 money): NITF purchases 29.757 kt
  against 29.758, EAAP TOIN 45.911 against 45.913 (58.640 in 2030 money), PRME 132.08 against 132.07, the unit values
  CAPRI's (NITF 869.355 EUR/t, 1,110.354 in 2030 money). Not reported: EAAP's PRMD (the declared premiums; the
  model's activities carry the paid ones), outside MGVA. Also: two tests of K207 left CAPRI's fixed other animals out
  (OANI has no manure and no PMP terms; the cloud report of 5fc3c79). Tests: test_eaa.py (2), test_water_income.py
  (the regional account).
- **The fodder crops' output at CAPRI's UVAG(FODDO); a faster run (26 November 2026; KNOWN_ISSUES K213, register
  DEP-54):** CAPRI's report values a fodder crop's output at the solution at YILD x UVAG(FODDO), UVAG(FODDO) = PSHW x (1
  - p_onFarmShare) + FODDMARKUP (reports/sol_simy.gms l. 753; coupling/equations/sol_simy.py DATA_UVAG_FODDO), and its
  simulations run without the baseline run's markups (they are written per country, l. 748, and loaded by a name
  without the country code, capmod/create_sim_ini_gdx.gms l. 519): Denmark's other fodder at 49.69 x 0.3761 = 18.69
  EUR/t in the 2030 reference, where the model's margin carried the base year's price, 38.91 in 2017 money (14.63 at
  CAPRI's). The income and the account by item now take YILD x UVAG(FODDO) with the fodder balance's value per t fed as
  PSHW (IncomeDistributionModule.crop_fodder_output; the technology mix's output difference too), FODDMARKUP 0 as
  CAPRI's runs (the project lead, 26 November: the markups a question for Bonn). p_onFarmShare, (SEDF + SEDM + LOSF) /
  GROF of the member state (supply/pmp.gms l. 41-49, capri_mod/supply/equations/pmp.py), from sim_ini_21730's DATA at
  "Y" and "BAS" (tools/build/build_fodder_onfarm_share.py -> fodder_onfarm_share_2030.csv, fodder_onfarm_share_2017.csv;
  the kept extract fodder_onfarm_items.parquet). Measured on the mini-EU Green Deal pair (20 units, EUR million, 2017
  money): the solution identical; the baseline's fodder activities' income -1,648 (other fodder -214.0 against CAPRI's
  -208.3, intensive grassland -282.7 against -310.4, extensive 237.3 against 218.7, fodder maize -32.3 against -31.3);
  the account's fodder outputs CAPRI's EAAG (fodder maize 559.6, other fodder 486.2, grass 673.3); the baseline's MGVA
  38,386 against CAPRI's 38,358 (40,034 before); the Green Deal's change of MGVA -1,559 (-1,852). The money deflator is
  read once per root, base year and year (capri_mod/data/inputs.py; it was read from its file at each call, about 20%
  of a one-unit 2030 baseline's time in a profile; that run's results identical with the cache): the same pair in
  1,013 s against 1,434 s, the market supply Hessian of the baseline in 209 s against 382 s. Tests: test_water_income.py (2, and the income's sums with the fodder term).
- **Income I1, the crops' inputs at CAPRI's simulation-year coefficients (26 November 2026; register DEP-54):** at the
  2030 market year a crop's income takes CAPRI's TOIN at "Y" (coupling/equations/calc_inc_indic.py DATA_TOIN_Y,
  IncomeDistributionModule.crop_toin_y): TF_I x its directly yield-dependent inputs at define_inputs.gms's coefficients
  DATA(BAS) (1 - f + f G) (l. 108-112) at UVAG(2030) (input_coefs_2030.csv gains iy_uvag_eur_ha,
  tools/build/build_input_coefs_2030.py; its other columns byte-identical), plus its 2030 NPK need at its unit value
  (capri_mod/fert/npk.py), in place of the margin's 2017 cost (CAPREG's TOIN, variable_costs.csv). Per crop the rebuilt
  TOIN reproduces CAPRI's 2030 TOIN at its solution (dataOut, a check only) within about 2% in the units checked
  (Denmark's soft wheat 1,761.2 against 1,764.8 EUR/ha in CAPRI's 2030 money; PT18 intensive grass 494.6 against 493.3
  in 2017 money, the margin 393.0), where the margins' 2017 cost was off by up to 25%. Measured on the mini-EU Green
  Deal pair (20 units, EUR million; the solution identical): the baseline's income 36,305 -> 36,654, the Green Deal's
  change -1,623 -> -1,578 (-4.3%); against CAPRI's 2030 reference income of the 20 units (EAAG MGVA in 2017 money, a
  check only) 0.946 -> 0.956 of it (0.862 in the margins' form before I1). Tests: 2 more by hand.
- **Income I1: the region's income at the solution in CAPRI's form (26 November 2026;
  claude/income_i1_progress_2026-11-25.md, KNOWN_ISSUES K205, register DEP-54):** each regional solve sets the region's
  income (SupplyResult.income, capri_mod/income/income_module.py income_parts; SupplyResult.gross_margin is its MGVA),
  and the welfare table's MGVA and ProfitAgr and the income module take it. CAPRI's indicators per activity at the
  solution (reports/calc_inc_indic.gms l. 30-49: coupling/equations/calc_inc_indic.py DATA_MGVA) with the solved ration
  at its report prices in place of the feed the herds' margins carry (sol_simy.gms l. 254-257), summed as CAPRI's
  activity-based income AGGT (sol_simy.gms l. 2586-2587, coupling/equations/sol_simy.py DATA_AGGT_MGVA) with the
  mitigation options' cost an input (mitiI) and their revenue an output (mitiO); ProfitAgr = MGVA - RENT (welfare.gms l.
  841-846, market/equations/welfare.py p_welfareRes_EAAG_ProfitAgr). CAPRI's report of the options per activity ported
  (reports/sol_simy.gms l. 1049-1465, one function per statement with the GAMS quoted: the cost, revenue, PMP cost and
  subsidy per activity and their special cases, DATA's mitiSubs, PRME, the effort's price, mitiI and mitiO) and
  evaluated per region at the solution (capri_mod/income/mitigation_items.py): the fertiliser options, the inhibitor on
  manure, the ammonia options and anaerobic digestion (each sub-activity's shares, places per unit and CAPRI's
  CostParLin, CostParSqr and revenue carried through the solve; ammonia_tech_model.csv gains kappa2 and AD's revenue,
  its other columns byte-identical), the winter cover (the catch crops' input cost, which CAPRI books in CATC's own
  inputs), tillage, the legume share, urea substitution, the histosols' fallowing (CAPRI's restoration cost, 216 EUR/ha,
  no_histosols.gms l. 121-131) and the herd options. The subsidy is 0, as in CAPRI's runs without ghgMitiSubsidy. Urea
  substitution on the N bought, as CAPRI's supply model charges it (register FIX-10, income.urea_cost_base; CAPRI's
  report books the per-t cost per ha of each crop). The welfare table reports mitiI, mitiO and mitiPmp (the PMP cost,
  apart) beside MGVA. The supply results keep the solved feed's report prices, the feed value the herds' linear terms
  leave out and the fodder balances' duals unclipped (CAPRI's PSHW, for the fodder's scenario value per activity and the
  product accounts of I2). Measured on the mini-EU Green Deal pair (20 units; EUR million: the baseline's income 33,068
  in the margins' form, 36,305 in CAPRI's, the herds' solved rations at their report prices 9,255 against the 12,803
  their margins carried, Denmark's dairy cows 1,162 EUR per head against 1,829, CAPRI's 2030 rations at its 2030 unit
  values deflated about 1,165; the options' cost 340 and revenue 28; the Green Deal's change -861 (-2.6%) in the
  margins' form, -1,623 (-4.5%) in CAPRI's; the new income equals the old less the feed gap and the options' net cost to
  1e-12, RENT and PSEs unchanged). The solution is unchanged (the run's levels and prices identical to the gate's).
  Found by the measurement: the first form of the welfare table stored the baseline's duals on the model's slotted
  state, which refused the attribute, so the table was None in both runs, and the run script silenced the warning; the
  store is gone and the run script shows the welfare table's warnings. Tests:
  capri_mod/tests/test_sol_simy_mitigation.py (19, by hand).
- **The animals' costs in CAPRI's objective form (25 November 2026; register DEP-13 step 3, the project lead's choice
  of CAPRI's objective form):** CAPRI's p_linObjeCont (capmod/define_objc.gms l. 39-44) and IobjCont (sets.gms
  l. 5059-5067: the inputs but IS's, the chicks, water and the mitigation input) in supply/equations/define_objc.py.
  The animals' input costs by item (tools/build/build_livestock_input_cost.py): livestock_input_cost.csv, 2017, the
  inputs of IobjCont at the member state's UVAP, the young animals and the feed, adding up to CAPREG's TOIN in all
  4,677 rows (7.7e-15); livestock_input_cost_2030.csv, the inputs at CAPRI's 2030 start, which times TF_I equal
  CAPRI's 2030 coefficients in all 24,238 regional rows (5e-15). At 2030 the herd's cost takes the year's inputs in
  place of 2017's (x_Y x TF_I / deflator; projection_module.p_linObjeCont_animals_Y), and the young animals' and
  feeds' price changes go to the table's YOUNG and FEED (projection/prices.py). In the regional NLP the herd's linear
  term leaves out the table's FEED, which QUADRF_ charges (supply.animal_cost_form "capri", the new default; "toin"
  is the former subtraction of the base ration's cost). The Green Deal's INPO change acts on the table's INPO
  (supply/policy.py). Measured on the mini-EU Green Deal pair (20 units) against dev 62c2474: the 2030 baseline's
  levels equal (largest relative difference 2.1e-7); the Green Deal's indicators equal to 0.1 percentage point, its
  regional levels within 0.08% (NL22 calves -0.08%, the suckler cows -0.05 to -0.07%); the reported MGVA +0.28% at
  the baseline (+93.5 of 32,975 EUR million over the 20 units) and +0.24% in the scenario, from the year's inputs. A
  first gate found the herds' change not reaching their intensity splits' columns in this form (livestock.py
  dinpo_rel: herds up to 0.62% off, DE940000's Farm-to-Fork solve non-optimal in test_p_balance); fixed. The
  income's TOIN at the solution follows with income I1. Tests: capri_mod/tests/test_livestock_input_cost.py (4);
  the two Green Deal input tests on the input cost table's INPO, the former form under animal_cost_form "toin".
- **The 2030 rations, requirements, methane and fodder from the ported chain (25 November 2026; the project lead's
  order of 25 November, item 5):** `projection.ration_source` defaults to "chain": with CAPRI's 2030 reference as the
  trajectory the projection takes its 2030 factors on 2017 from the ported feed chain's start (capri_mod/feed/chain.py;
  tools/build/build_ration_trajectory_2030.py --source chain: chain_ration_2030.csv, chain_fodder_2030.csv), not from
  CAPRI's solved 2030 results (capri_ref_*, kept for comparison and rebuilt byte-identical). The methane per head in
  CAPRI's order (capri_mod/environmental/methane_per_head.py: envind/gascoeff.gms, digestibility.gms, gases.gms, and
  MITERRA's shares and CH4 losses of envind/ammo.gms with %storgrazInv% off in equations/gascoeff.py and ammo_ch4.py;
  CAPRI's raw methane tables from its code, tools/build/build_gascoeff_tables.py), %CH4ENTfromFEED% on (two docstrings
  said off: corrected), on the rations of CAPRI's report at the solution (reports/sol_simy.gms l. 254-257,
  capri_mod/coupling/equations/sol_simy.DATA_FEED_SIMY: the start's feed input coefficients, which the calibrated
  reference reproduces; the year's data at "Y" carry the trend rations, in Alentejo's dairy cows 9.3 t of grass per
  head against 27.1 t). The fodder fed per ha from the start's feed use of the fodder bulks (adjust.gms l. 72-73).
  Checked: the 2017 methane per head of all 35 countries with CAPREG's base year equals CAPREG's DATA2 within 1.8e-7
  (tools/check/check_methane_2017.py); against the factors from CAPRI's solved reference, the rations and requirements
  within 1.6% (but DE91's bulls), the fodder per ha within 3e-5 (1,106 rows; CAPRI's file has 14 more, member-state
  copies), the enteric CH4 within 1.4% (2,246 rows), the manure CH4 96.6% within 5% (2,746 rows; largest -13%, cattle
  in ES53 and Swedish regions: the products' mix within the feed bulks, the start's against the solution's). Norway's
  MITERRA data from the project lead's installation (docs/EXTERNAL_SOURCES.md, dat_local/miterra; tools/build/
  extract_capri_dat.py): the dat mirror's p_NO_ControlStrategies had the hens' and other poultry's low-emission housing
  shares of 2000 swapped and none for 2020; with them Norway's poultry methane equals CAPREG's in 2017 and CAPRI's in
  2030, and Norway's ammonia technologies start with low-emission housing at 54% (hens) and 85% (other poultry),
  concrete storage at 0 (CAPRI's rule, ammo_tech.gms l. 2054-2067; until now 0 and 50%). Tests:
  test_methane_chain.py (the shares, MCFMS and the report's rations by hand, the raw tables' counts, Denmark's 2017
  values), test_ration_2030.py on both files.
- **K203, the low-N feeding option's manure N effect at 2030 (24 November 2026; K194):** CAPRI's low_n_feed.gms
  scales the option's manure N effect by (MANN + CRPR_EXPT) / MANN of the simulation year, which its simulation has
  just recomputed for 2030 (feed/req_or_man_fnc.gms in its manure mode, capmod.gms l. 1090); the builder
  (tools/build/build_lownfeed_effects.py) took sim_ini_21730's 2017 values of both. It now takes the 2030 reference's
  MANN and CRPR_EXPT by calc_nexport.gms on its 2030 items (K202). The dairy cows' manure N effect 2.8% larger at the
  median, the other animals' within 1%. Six-unit Green Deal probe at CAPRI's prices, with K202, against 08330ab: the
  baseline unchanged, the Green Deal changes 0.03-0.04 points on average, the N-surplus dual 0.882 -> 0.880 of CAPRI's.
- **K202, the N in livestock products (24 November 2026; register DEP-13):** the report item n_animal_products at
  2030 takes CAPRI's 2030 values: CAPRI's simulation recomputes the N in products before it solves (capmod.gms l. 1090,
  feed/req_or_man_fnc.gms in its manure mode runs fert/calc_nexport.gms for "Y"), so tools/build/
  build_livestock_n_export_2030.py ports calc_nexport.gms (calc_nexport_CRPR_EXPT, which gives sim_ini_21730's 2017
  CRPR_EXPT from its 2017 items in all 4,232 regional cells) and applies it to the 2030 reference's items, over the
  model's 2030 heads (ProjectionModule.req_or_man_fnc_CRPR_EXPT_Y), in place of 2017 x the yield factor. The 2017
  value of the bulls and fattening heifers from CAPRI's elementary activities: res_17's aggregates BULF and HEIF carry a
  CRPR_EXPT that does not add up (0.606 and 0.617 of their members' sum). EU N in products 2017 2,598 -> 2,628 kt
  (bulls 41.0 -> 62.6), 2030 base 2,626 -> 2,650 kt. Reporting only (the N in products enters no row of the regional
  model). Test: capri_mod/tests/test_livestock_n_export_2030.py.
- **K201, the bulls' and heifers' 2030 rations (24 November 2026; register DEP-13):** the 2030 ration factors
  (tools/build/build_ration_trajectory_2030.py, CAPRI's 2030 over 2017 per feed and requirement) took the 2017 ration
  builder's CAPRI aggregates BULF and HEIF, which have no DAYS in CAPRI's 2030 reference: the bulls had no 2030 factor
  (their 2030 ration and requirements the 2017 ones x the yield factor, the energy factor 5.8% above CAPRI's at the
  median), the heifers' 2030 total was HEIR's alone. The factors now take CAPRI's elementary activities in both years
  (BULL, BULH; HEIL, HEIH, HEIR), as its requirement rows REQSN_ and REQSE_ (whose p_animReq equals dataOut's
  requirements in all 16,828 regional cells). The EU bulls' 2030 base feed: cereals -15%, energy-rich feed -27%, other
  feed -35%, protein-rich feed -6.5%, silage maize +12.5%; their energy requirement -3.5%. The six-unit Green Deal
  probe at CAPRI's prices against 27ff806: the baseline unchanged, the Green Deal changes 0.03 points on average, the
  N-surplus dual 0.881 -> 0.882 of CAPRI's (the probe fixes the prices: the feed markets' response is not in it).
  Test: capri_mod/tests/test_ration_2030.py.
- **DEP-13 step 2, CAPRI's 2030 outputs per head (24 November 2026; K200, K201):** with CAPRI's 2030 reference as
  the trajectory each animal's final products per head are CAPRI's 2030 (tools/build/build_livestock_output_2030.py:
  CAPRI's 2030 production, LEVL x DATA at 2030 of the reference's dataOut over the animal's CAPRI activities, over the
  model's 2030 base heads; ProjectionModule.SUPBAL_outputsPerHead_Y, quoting SUPBAL_'s total output), in place of the
  2017 per head x the yield factor f, which was exact for the main outputs only (sows' pork 1.049 of CAPRI's at the
  median, the suckler cows' beef 1.013, the dairy cows' cull beef 0.955-1.051 over 10-90%). Each product's value per
  head follows its quantity. The 2030 base production of each product is now CAPRI's, region by region within 0.08%
  of sim_ini_21730 DATA at "Y" (sim_ini's member state rows are not the sums of their regions, so the totals are
  summed from the regions). A trend projection (CAPTRD) keeps its outputs following its own yields. K200 fixed with it:
  the milk sheep and goats' output per head was the value-weighted mix of their milk and meat factors, so the market
  bridge passed their milk and meat at 0.979 of their sum in the EU (Spain 0.937); an animal's output is now the sum
  of its products (SUPBAL_animalOutputSum). Six-unit Green Deal probe at CAPRI's prices (FR52, DE21, IR01, NL22, ES41,
  PL52; 12 iterations), against df7a08c: the baseline's levels within 0.061%; the Green Deal changes move by 0.19 points
  on average for the animals (largest the suckler cows, ES41 -33.7 -> -35.1%, CAPRI -22.4) and 0.10 for the crops; the
  mean gap to CAPRI's step 2.78 -> 2.77 points (animals), 5.20 -> 5.24 (crops); the N-surplus dual 0.884 -> 0.881 of
  CAPRI's at the median. Found on the way (K201, fixed the same day): the bulls' 2030 rations and requirements are not CAPRI's (the
  ration builder reads the aggregate BULF, which has no DAYS in the 2030 reference), nor fully the heifers'.
- **DEP-54, the non-EU supply countries' feed bulks within the market solve (24 November 2026; K199):** CAPRI's
  feedBlk_ (arm/market_model.gms l. 972) is defined for every RMSSUP; the model's market left the non-EU countries with
  supply models out of the bulks' price responses (market/feed.py `_feed_bulk_elas`; `sup_feed_use` had no response
  term), so their bulks moved only between supply-market iterations. With CAPRI's non-EU supply models (plan item D2)
  this made a cobweb on the UK's and Serbia's energy-rich feed (FENE rows changing by 18-26% between Green Deal
  iterations; Serbia's is all FENI, 147.9 of the Western Balkans' 150 kt FENI their own), and the run did not converge.
  Their bulks now respond within the solve as the member states' (`feed_bulk_market_factor` with the region's prices
  against `seen.sup_price_seen`; market/use_ad.py the same; test_feed_ad.py). With D2 the baseline converges in 7 loops
  and a full Green Deal run capped at 24 iterations follows the step reports of the run without D2 (9867411). With the
  default (Norway only), a Green Deal probe of six EU units and Norway's six with and without the fix (30 iterations):
  the EU units within 0.005%, Norway within 0.07% at the same baseline loop; the baseline meets CAPRI's stop rule one
  loop earlier, so Norway's final levels differ by up to 0.7% (baseline) and 0.9% (Green Deal).
- **D2, CAPRI's non-EU supply models (24 November 2026, an option, not the default):** with
  `run.supply_countries_outside_eu` set to CAPRI's list (Norway, the UK, Turkey, the Western Balkans), the full Green
  Deal run capped at 24 iterations (6,874 s; 9867411 met the stop rule at 29) brings the non-EU countries' activity
  changes to within a mean 0.47 points of CAPRI's for Turkey, 1.04 for the UK and 0.67 for the Western Balkans (1.36,
  3.64 and 1.63 without their supply models). Their largest gaps are shared: fallow land falls where CAPRI's barely moves
  (Turkey -3.8% against 0.0, the UK -8.1 against -3.9), fodder maize rises more (the UK +11.3 against +7.7). The EU's
  effect, against the default run on the same code capped at 24 iterations too (9867411 predates DEP-21 and K189, so it
  is not the comparison): the EU27 activities' changes differ by at most 0.13 points (soya and pulses), their mean gap
  to CAPRI's is 1.03 points in both; the EU27 prices' changes differ by at most 0.17 points (soya cake). Neither run met
  the stop rule at 24 iterations, and both end on the same rows (Spain's maize, sugar and pulses at 0.29-0.32%). The
  run takes 6,874 s against 6,567 s, both with a cached market Hessian. The regional solves relaxed by the run's NLP
  fallback (mineral caps, or DEP-49's retry) differ: ES13, ES51, HU23 and NL22 with D2, IT31 without.
- **DEP-23 closed, no departure (23 November 2026):** the activities held at their level for lack of a positive CAPRI
  own PMP term (SupplyModule._uncalibrated) are all at 0 at the 2030 market year: the 388 crop and 3 animal cells with a
  base-year level and no own term have a 2030 trajectory factor of 0, and in CAPRI's 2030 data they have no level and no
  main-output yield at "Y" (sim_ini_21730 DATA), are not bounded (set_supply_bounds.gms l. 27-37, levels above 1e-8
  only) and are 0 in CAPRI's 2030 reference and Green Deal step. The register's "71 cells, at most 2% of an activity's EU
  level" was the run of 28 October (r166), before the 2030 trajectory took those levels to 0. A data test guards it
  (capri_mod/tests/test_pmp_held_cells.py); the row moved to the register's history.
- **DEP-10 item 1b, NUTNED_'s additive need factor held when the yields move (23 November 2026):** CAPRI fixes
  v_cropNutNeedMultFact and v_cropNutNeedAddFact in simulation (supply/prep_sim.gms l. 30-31), and fert/fertned.gms moves
  DATA(crop, FNUT) alone, so the part of NUTNED_'s need that the additive factor carries does not follow the yields.
  The model's need per crop moved as a whole with DATA's factor r; it now moves as (1 - s) r + s
  (equations/supply_model/nutrients.py NUTNED_needYieldFactor), in the fertilisation block's need columns, the P
  accounts' NUTNED_ and the accounts' fertiliser distribution; the legume share's term keeps acting on the part that
  follows DATA (the groups' need_yf). s, npk_crop_coefs_2030.csv's new add_share, comes from CAPRI's 2030 report
  (nutNed_lhs, nutNed_retention, nutNed_biofix, now extracted too) and sim_ini_21730's two factors (kept as
  crop_nut_need_factors_2030.parquet; v_cropNutNeedMultFact added to the sim_ini reference export): median N 0.033,
  P 0.057, K 0.049; 0 for fallow and set-aside, which have no DATA. The decomposition reproduces CAPRI's need per crop:
  the factor left is DEFR x 1.015038 for every arable and permanent crop and DEFR x 1 for grassland (besides its
  SQRT(1 +- 0.2)) in every unit, exact for P and K; where a group mixes crops with and without the 1.015038 (vegetables,
  industrial crops) the group's factor is used, within 1.5% of a crop's additive part. Six-unit Green Deal probe at
  CAPRI's prices (12 iterations, FR52, IT20, NL22, ES51, DE21, ES41): the baseline unchanged; in the Green Deal the units'
  mineral N +0.02%, mineral P2O5 +0.06%, N surplus and its duals unchanged (within 0.2%), the six units' activity totals within 0.09%; ES51 now needs its potato
  cap exempted by solving (DEP-10 item 11), where the probe before did not.
- **The departures register brought up to date (23 November 2026):** DEP-14, DEP-20 and DEP-21, closed today, moved to
  its history as the register's rule says (they had been marked closed in section 3.2); DEP-10's row rewritten with its 14
  items measured at the 2030 base (all 221 units) and in the Green Deal at 9867411: items 1-3 and 7 act in no unit at the
  base, item 5 makes no difference, 4 and 9 were removed; the need multiplier read again (CAPRI's two fixed factors are
  inside the reported need; kappa a residual, 0.988-1.005). KNOWN_ISSUES K50 notes it. (8e54ffd had counted items 7 and
  kappa on a supply module built at the 2017 levels; corrected the same evening from the projected 2030 model.)
- **DEP-21 closed, the Green Deal's input changes on CAPRI's simulation-year coefficients (23 November 2026):** CAPRI
  rebuilds its yield-dependent input coefficients from the base year's in the simulation, DATA(BAS) x (1 - f + f G) x
  TF_I (capmod/define_inputs.gms; capri_mod/supply/equations/define_inputs.py TF_I, p_yieldGrowth, DATA_IY_Y; its 2030
  reference coefficients equal the statement in all 15,449 EU rows), and the Green Deal's plant-protection and
  other-input changes enter through TF_I, valued at the member state's UVAP of 2030. At the 2030 market year the
  model's change now acts on CAPRI's coefficients (input_coefs_2030.csv, tools/build/build_input_coefs_2030.py;
  supply/policy.py _sim_input_cost): 5.2% (PLAP) and 3.6% (INPO) above the 2017 basis at the median; the animals'
  INPO with its yield factor; the yields' input update at UVAP. The organic target's fertiliser part was already on
  CAPRI's crop groups (the register's row was out of date). Six-unit probe at CAPRI's prices: base unchanged; the mean
  gap over 46 activity totals 1.61 -> 1.55 points (rye, potatoes, sugar beet, soya closer; oats, durum further); the
  N-surplus duals within 0.05%. Tests: test_input_coefs_2030.py.
- **K189's two fertned items closed (23 November 2026):** (1) the price-driven O_HP needs no port: in sim_ini_21730's
  base data O_HP equals the main output's yield exactly in all 7,312 region x crop rows with a base level (the earlier
  "within 0.3%" was over the animals too); NECR, without a base level, has no price-driven yield in CAPRI nor in the
  model. (2) The residues' technology factor at the moved MANN (fertned.gms l. 324-335, run in the simulation year):
  the mix columns' residue N in the pool and in the permanent crops' own residues at the solve's MANN
  (FertilisationBlock._mix_res_diff, npk.fout_at_yields); the table's mann_diff at the base yields (5,228 rows within
  5e-16). Six-unit probe: within 0.03 points everywhere (the price-driven yield updates leave the straw).
- **The Green Deal standing check at dev 9867411 (23 November 2026; capri_comparison.toml):** converged in 29
  iterations, all regional solves optimal (5,856 s with the baseline's market supply Hessian from the cache; the first
  attempt measured it, 2,453 s, as the feed bulks' prices changed its key, and stopped at the 2-hour limit at
  iteration 21 on the same path). Against CAPRI's step (tools/check/compare_capri_gd.py), b30fa20 -> 9867411: EU
  activities' mean gap 0.99 -> 0.97 points (same sign 91%), the member states' median gaps 1.08 -> 1.02 on average;
  EU producer prices' mean gap 0.45 -> 0.56 (model / CAPRI median ratio 0.97). Closer: fodder maize +18.6 -> +16.1%
  (CAPRI +17.3), intensive grassland -49.7 -> -50.7 (-54.8), extensive +46.6 -> +47.5 (+51.8), oats -2.9 -> -2.2
  (-0.9); further: the cereals' prices 0.3-0.6 points higher (barley +11.1 -> +11.5%, CAPRI +10.8; rye +14.6 -> +15.2,
  +14.7; oats +11.0 -> +11.6, +10.8), maize -9.4 -> -8.7 (-10.0). The N-surplus dual 0.848 -> 0.856 of CAPRI's at
  the median over 215 units (FR52 4.88 -> 4.90, CAPRI 6.20; PL52 1.90 -> 2.03, 2.89; K196). The changes since b30fa20
  (DEP-14, DEP-53, the ration-fat limit, the legume share, tillage and urea substitution) are not separated. Run
  e5aef880da34 (reference 69c929bd1b57) on nuvolaTeam/capri-mod-results and in the Space's store.
- **DEP-14 closed, the purchased feed bulks' prices as CAPRI's (K197; 23 November 2026, the project lead's
  decision):** the 2030 baseline's five bulks take CAPRI's 2030 unit value of the bulk over its 2017 one over the
  deflator (its 2030 reference holds them at their 2017 values in every EU member state: 0.783 in the model's money;
  before, a CES of the products' 2030 prices with FENE and FMIL at 1); a scenario moves them by CAPRI's
  arm/set_prices.gms Laspeyres (market/equations/set_prices.py DATA_UVAG_FEED_TRD_Y, MarketModule.feed_bulk_uvag_ratio,
  CAPRI's GROF from sim_ini_21730 in feed_bulks_grof.csv, tools/build/build_feed_bulk_grof.py) in place of the
  market's feedBlkPrice_ CES. Applied to CAPRI's own step prices the statement reproduces its step's FCER, FOTH and
  FMIL prices to the fourth digit and FPRO within 0.9%. Six-unit Green Deal probe at CAPRI's prices: the baseline
  unchanged (0.002%), the scenario's changes 0.26 points apart on average, the mean gap to CAPRI 2.36 -> 2.39 points.
  Our view that CAPRI's frozen 2030 level is an artefact of its trend step: DEPARTURES_FROM_CAPRI.md.
- **DEP-53 narrowed, the ration fat limit and the supplements on CAPRI's 2030 intake (23 November 2026, the project
  lead's decision):** linseed's, nitrate's and 3-NOP's dosage, cost and effects per activity on CAPRI's 2030
  p_animReq of sim_ini_21730 (DRMA, ENNE, CRPR, DRMN, DRMX per head and day; tools/build/build_supplement_effects.py;
  before breeding.gms's estimate from the model's 2017 requirements: the requirement effects 0.97-1.07 times
  the former at the median, the costs the same at the median), the fat row's intake 365 x CAPRI's DRMA by the activities' places (supplement_effects.csv
  dm_intake), and the slack's penalty at the current herd (CAPRI's v^2 X = z^2 / X; it was at the base level).
  equations/breeding.py and the ration's req_DMIN, req_DMAX removed (no user left). The base fat share against
  CAPRI's ini run: median 1.015 (quartiles 0.95-1.07), above 5% in 82 of 1,074 region-animals (93 before). At a tax
  of 300 (six units, one iteration at the same prices) the row binds in none (FR52's dairy cows: fat 4.99% at 29.5%
  linseed, before 27.2%).
- **A run's results were not written since the fat limit (a32d763):** the regional result's supp_fat was not
  declared in results_items.csv, so writing a run with linseed stopped (found by the probe above). Declared, with named
  fields (perc, slack, share); test_results_long.py's check now reads `res.x =` as well as `result.x =`.
- **DEP-20 closed, the Green Deal targets by year as CAPRI's data (23 November 2026):** the batch of CAPRI's Green
  Deal production runs (GUI/batchfiles/greendeal_scen2.txt, P. Witzke; from the project lead's GUI.zip, now in
  capri_sources/gui with the GUI definition) is read by tools/build/build_greendeal_batch_targets.py: its section
  "f2f", the GUI settings by their GAMS names (capri_gui_definition.xml) and the settings of CAPRI's scenario name
  (greendeal_scenarios.gms l. 192), the section's values and each year's block, each block's reference for carbon
  accounting checked to be the year before's scenario name (5 checked). Output capri_data/scenarios/greendeal_group/
  greendeal_targets_by_year.csv: 2025 lnds7 org15 pest13 mine10crp surp20, 2030 lnds8 org18 pest20 mine13crp surp30,
  2035 lnds9 org22 pest26 mine17crp surp40, 2040 and 2050 lnds10 org25 pest32 mine20crp surp50 (diet00 oth00). The
  constant GREENDEAL_2030_TARGETS is replaced by policy.greendeal.greendeal_targets(year) and
  greendeal_series_scenario(year); greendeal_2030_scenario() is the 2030 row, unchanged. Test:
  test_greendeal_series.py.
- **Settings of older forms retired (23 November 2026; the project lead's decision):** nine settings whose other
  value only reproduced an earlier form of the model are removed with that form's code, the model keeping the CAPRI
  form each chose: `market.noneu_supply_nq`, `market.noneu_land_market`, `market.feed_bulk_in_market`,
  `market.noneu_feed_nq`, `market.sup_milk_in_market`, `market.trq_joint` (the Newton-Krylov solve keeps its own
  sequential quotas), `outer_loop.manure_pool_solver` (the pool market's convex QP form now only the tests'
  cross-check of CAPRI's NLP, test_manure_pool_nlp.py), `supply.fert_option_cal_relsubs0` (the fertiliser options and
  the mineral N inhibitor calibrated with CAPRI's relSubs0 x costParLin; urea substitution keeps its own form) and
  `environment.base_mineral_n` (CAPRI's 2030 reference mineral N; the 2017 table only for a region outside it). A
  settings file naming one stops the run (unknown setting). The defaults' results are unchanged (the removed branches
  were the non-default ones). docs/dev/DEPARTURES_FROM_CAPRI.md, docs/dev/SETTINGS_INVENTORY.csv. tools/run/
  copy_store_runs.py: copies scenario runs with their references between results stores and recomputes their ids.
- **K93, the ration-fat limit with linseed built (SupplementPerc_; 21-22 November 2026):** CAPRI's SupplementPerc_
  (supply_model.gms l. 608-633) as rows of the regional model, per cattle animal with the linseed column: the ration's
  fat (its feed bulks' per kg as fed and the linseed's) over the dry-matter intake equals a percentage of at most 5% plus
  a slack (set_miti_bounds.gms l. 471-476), the slack penalised in GHG_Mit_Cost_ by 999999 x share^2 x herd x intake /
  1000 (l. 5103-5112); written in the total form (the row times the herd over its base level, equations/supply_model/
  feeding.py SupplementPerc_; mitigation.py GHG_Mit_Cost_supplementSlack). The feed bulks' fat: tools/build/
  build_supplement_fat.py, supplement_fat.csv, CAPRI's TotFAT (line_nitr.gms l. 175-176) from digestibility.gms's ether
  extract at the simulation's data (sim_ini_21730 at Y); digestibility.gms's statements as named functions
  (equations/digestibility.py, now also under 3-NOP's fibre and fat: 26 values of supplement_effects.csv change in the
  sixteenth digit) and breeding.gms's intake estimate (equations/breeding.py). Departures: register DEP-53 (the intake
  estimate, one row per model animal, the penalty at the herd's base level); DEP-8 narrowed. The baseline is
  unchanged; with an emission tax the row binds where the ration is already fatty (six units: at 100, NL22's bulls,
  linseed 5.2% of the herd against 6.3% without it; at 300 and the same prices, FR52's dairy cows, 27.2% against 29.5%,
  and NL22's cows and bulls through their rations). The model's base fat share is 1.04 times CAPRI's ini value at the
  median (K93).
- **K93, the legume share in temporary grassland built (21 November 2026):** CAPRI's LegSh (envind/leg_share.gms;
  tools/build/build_legsh_option.py, legsh_option.csv from miti_data_jul15 and CAPRI's simulation data; equations/
  leg_share.py): a share of other arable fodder, OFAR's fixation x (1 + othImpact x share) in NUTNED_ (the share of
  OFAR's need removed, with v_cropNutNeedAddFact added to the sim_ini export), the N-surplus row and the accounts, the
  cost per ha of OFAR on its temporary grassland part, calibrated with DEP-30's rule in place of CAPRI's
  p_fertCostGains. The baseline keeps it at 0; at CAPRI's Green Deal prices CY 0.121 (CAPRI 0.095), 0 where CAPRI has
  0 (DE21, FR52, ES41), ES62 0 against 0.927 on 0.07 thousand ha (the need's value there about the surplus dual, CAPRI's 1.16 times its own; K196).
  DEP-8 narrowed; SupplementPerc_ remains (K93).
- **K93, conservation and no tillage and the urea substitution built (21 November 2026):** CAPRI's ConsTill, NoTill
  (envind/tillage.gms; tools/build/build_tillage_options.py, tillage_options.csv from CAPRI's tillage.gms statements,
  its SAPM survey shares, its tillage regions and crops) and UreaSubst (envind/ammo_tech.gms;
  tools/build/build_urea_subst_option.py, urea_subst_option.csv) as columns of the regional model with CAPRI's cost
  curves (equations/tillage.py, equations/ammo_tech.py, GHG_Mit_Cost_), NoTill's N2O of mineral N in GASTOTNETF_ and
  its leaching in LEACHN_ (LEACHN_B2), the urea substitution's NH3 in GASTOTNETF_; the accounts take the shares (direct
  N2O, leaching, NH3 of mineral N, CO2 from urea). No yield effect (the Green Deal's NoYieldEffect 1). CAPRI leaves the
  urea substitution's cost in base-year money (KEPT-9), reproduced. The baseline keeps the base; in a six-unit Green
  Deal probe at CAPRI's prices the shares are CAPRI's within 0.006 (NoTill ES51 0.120, CAPRI 0.115; 0 in FR52, NL22,
  IT20, DE21 as CAPRI's; UreaSubst DE21 0.019, 0.017; ES41 0.025, 0.025), the N-surplus dual unchanged. New code list
  CFACTOR_ARAB, the raw source tillageCover.parquet; the pipeline's build_code_lists entry re-traced (it lacked 16
  of the code lists the builder already wrote). LegSh and SupplementPerc_ remain (K93).
- **The Bonn comparison run (measured 20 November 2026):** the full-EU 2030 Green Deal with
  capri_mod/settings/capri_comparison.toml (FIX-5 and FIX-6 as CAPRI codes them, the crop-level switch on, the
  greening rows on) at this batch's code, converged in 27 iterations (no non-optimal regional solve kept). Against
  CAPRI's Green Deal step (tools/check/compare_capri_gd.py): EU activities' mean gap 1.1 points (same sign 89%),
  member states' 4.45 (median 1.34), EU producer prices' 1.2 (model / CAPRI median 0.89). Against the run of
  19 November with FIX-5 and FIX-6 as coded but without K185 and the switch (1.0, 4.63, 1.2): barley -3.1 -> -5.0%
  (CAPRI -3.8), rye -8.6 -> -9.9 (-11.9), other cereals -5.2 -> -6.6 (-7.3), their prices 0.6 points higher, closer to
  CAPRI's; pulses -0.2 -> +0.8% (-0.8), their price +1.0 -> -0.1% (+2.1); member states' set-aside further from
  CAPRI's (Portugal's fallow +158 -> +187% against CAPRI's -22%, on 5 thousand ha in Alentejo, where other arable
  fodder falls -19% against -6%).
- **K185:** fallow and set-aside have no nutrient need, as CAPRI's fert/fertned.gms sets it for a crop without a
  main-output yield (capri_mod/supply/equations/fertned.py, DATA_FNUT): they no longer pay their group's N need in
  NUTNED_. At CAPRI's Green Deal prices (five units) fallow FI18 +9.8 -> +16.1 thousand ha (CAPRI +52.3), FI19
  +43.2 -> +52.0 (+85.6), LT +149.7 -> +153.1 (+153.1); the units' absolute area gaps 844 -> 769 thousand ha.
- **DEP-51's crop-level part (19 November 2026):** CAPRI's reference values each crop's plant protection at its
  pesticide module's aggregates, its Green Deal step at PLAP x price; per crop the two differ (DE80 barley 70 against
  121 EUR/ha in CAPRI's money), so CAPRI's step raises the cereals' cost before any policy. With it, the T1 - T2 part
  and FIX-5/6 as CAPRI codes them (five units at CAPRI's prices, comparison only) DE80 barley +8.7 -> -6.4% (CAPRI
  -9.0), rye -1.5 -> -8.9 (-8.7): DE80's barley gap is CAPRI's step, not a porting error. Documentation only
  (docs/dev/CAPRI_DEPARTURES_REGISTER.md DEP-51).
- **FIX-5 and FIX-6 measured (19 November 2026):** the full-EU 2030 Green Deal run with both CAPRI-error fixes set to
  CAPRI's coding (`supply.greendeal_inputs_keep_tech_change` and `supply.organic_topup_at_fuel_cost` false;
  comparison only) against the same code with both in force: EU producer prices' mean gap to CAPRI 1.6 -> 1.2 points
  (the crop prices 0.3 to 1.8 points higher, the animal products within 0.2), EU activities' 1.2 -> 1.0, member
  states' 5.2 -> 4.6; the cereal areas of Lithuania and Finland close to CAPRI's (mean gap 13.1 -> 2.4 and 10.7 ->
  2.9 points), Latvia's and Slovakia's further (8.6 -> 15.5, 2.3 -> 7.5). The fixes stay in force by default; the
  runs compared with CAPRI's results take CAPRI's coding (the project lead's decision of 19 November 2026), with the
  new settings file capri_mod/settings/capri_comparison.toml (`--settings`; test
  test_capri_comparison_settings_run_fix5_and_fix6_as_capri_codes_them).
- **K48, the coupled-support check redone (19 November 2026, at 640a4e5, after K143):** against CAPRI's cap_after_2014
  run without voluntary coupled support, the replacement cows' price -0.5% (CAPRI -0.2; first check -14.5), male
  calves +18.2 (+21.2), female calves +24.3 (+31.9), lambs +13.2 (+10.7), beef +2.1 (+2.2); the other 29 indicators'
  mean absolute deviation 0.49 points (first check 1.24 over 28), correlation +0.97. Documentation only.
- **DEP-51 registered (the project lead's decision, 19 November 2026):** one representation of plant protection in the
  base and the scenario (PLAP with CAPRI's technology factors, calibrated at the base). CAPRI's 2030 Green Deal
  reference ran with its pesticide module (pestDisaggStage 5_aggregates: T1 and T2 apply the same pesticides per ha),
  its Green Deal step with "none" (PLAP +-0.4 per technology): the step adds a T1 - T2 cost of 0.8 x the PLAP cost
  before any policy acts (DE21 soft wheat about 139 EUR/ha, about -5.5 points of yield through the shift to T2).
  Comparisons with CAPRI's Green Deal step state it. Documentation only.
- **K180:** the bulls and heifers count CAPRI's census herds of all the activities they hold (bulls BULL + BULH,
  heifers HEIL + HEIH + HEIR), not one activity's (the low-intensity bulls, the fattening heifers): a model head is one
  animal; Slovakia's replacement heifers enter the model. Every per-head table rebuilt, totals unchanged; outside
  Slovakia the solution is the same (within the solver's tolerance).
- **K172, the 2017 bulls explained:** CAPRI's 2017 regional bull rows do not add up to its national ones (FR 934
  against 1,177); the model reproduces the regional rows (the -10.4% of the baseline check); the 2030 bulls are
  CAPRI's within 0.3%.
- **GUI:** capri-mod's logo beside the page's title (drawn at its size from the first paint); the tabs read as a menu
  (bold labels on a framed ground, the open tab in the accent colour). Commits 2899a64, ab93d86, 9f57e65.
- **K175, corrected reading:** the model's fertiliser options are not above CAPRI's: on mineral N CAPRI's precision
  farming share is 0.213 (model 0.191), its inhibitors 0.251 (0.346), and both models sit at Tot_MitFert_'s cap in ES42
  with a different mix (the earlier figures were CAPRI's per-crop shares, which mix mineral and manure N).
- **GUI:** runs with Gradio 5 and Gradio 6 (the GitHub runner installed 6.32: Chatbot(type) dropped, css and show_api
  moved; commit 43c2a61).
- **K65 closed, DEP-4 closed:** the cattle member splits on by default (`supply.use_cattle_member_splits = true`,
  CAPRI's setting: replacement heifers and the four calf activities with their own levels, young animals cleared per
  sex). The full-EU Farm-to-Fork run with them converged in 14 iterations at 70b07ae (13 November: not in 50); on the
  mini-EU Farm-to-Fork at the same commit every compare_runs.py indicator is within 0.1 point of the pooled form
  (calves x1.34 female, x1.25 male against x1.36 pooled). `false` keeps the pooled markets, to compare.
- **K165:** raw milk without a world pool (register DEP-5, DEP-31 closed; PROXY_AUDIT S185 closed): every region
  already cleared its raw milk in its own dairy block at CAPRI's 2030 delivery, so the pooled world ratio, its world
  balance and the non-EU use factor bounded to [0.2, 5] are removed from the calibration, the fixed-point solve, the
  Newton-Krylov solve and the whole-market system (which returns each region's raw milk balance as a check instead).
  The factor was 1.0000000000000002 on the mini-EU Farm-to-Fork at 70b07ae. The pool's ratio still reached the EU
  market supply function of other vegetable oils (OTHO's raw milk term); that term now takes each member state's own
  raw milk price, as CAPRI's ProdNQ_. No world raw milk price is reported (the project lead's decision). Mini-EU
  Farm-to-Fork before and after: 7 iterations each; prices within 1.7e-05 (baseline) and 2.4e-04 (scenario), regional
  activities within 6.4e-05 in the baseline; in the scenario NL220000 lands on another branch of its arable mix from
  the first scenario solve (grain maize 3.2 against 0.4 thousand ha, broilers -0.6%; K129).
- **K164:** the regions' manure trade in CAPRI's form (supply.manure_trade_form "capri", the default; "net" the former): exports and imports each with its own cost, as changes from the gross trade at CAPRI's calibration point down to zero, at CAPRI's slopes in the model's money, the direction a region does not trade opening at CAPRI's calibrated constant (an importer can start to export, an exporter's imports respond); the pool market takes the same bounds. Spain and Poland at CAPRI's Green Deal prices: manure moved between regions 184 -> 260 kt N (CAPRI 282), herds' mean gap to CAPRI 4.9 -> 3.8 points.
- **K163:** the gross N balance's crop residues are CAPRI's per-crop e_CRESID coefficient, DATA(crop, MANN) less the deposition, not NCRD (the same regional total, another spread: DE21 rapeseed 70 instead of 138 kg N/ha, other arable fodder 195 instead of 69); the surplus row's crop coefficients change, the regions' residue totals do not; the same for each crop's share of NUTNED_'s arable residue pool (fertDistCres_). Full-EU Green Deal pair: activities' mean gap to CAPRI 2.5 -> 2.1 points (pulses -12.0 -> -2.5%, CAPRI -0.8; durum -18.6 -> -7.8, CAPRI -15.3), prices' 1.8 unchanged.
- **Results page (Gradio):** the results only by default (the Assistant, Scenario and Run tabs built hidden; `--all-tabs`, or CAPRI_ALL_TABS=1 on the Space, shows them); each code with its name beside it (CAPRI's own texts, codes/capri ROWS, COLS, RALL; the model's own codes by the CAPRI codes they stand for); each run with its date; each tab opens with a sentence on what it shows.
- **Full-EU Green Deal pair on the batch (K159 to K162, the market chain of DEP-50; full_gd_k162):** 19 iterations, 2,974 s, no non-optimal regional solve kept. Against CAPRI's Green Deal step (EU27, % change): activities' mean gap 2.5 points (K158 run 3.4), same sign 91%; producer prices 1.8 points (2.2); beef +18.1 (K158 +15.0, CAPRI +20.1), milk +10.5 (+9.2, +11.2), pork +10.2 (+8.9, +12.9); GRAI -48.1 (-38.8, -54.8), GRAE +44.5 (+35.8, +51.8); suckler cows -26.1 (-22.7, -28.8). Worse: bulls -10.3 (-8.4, -7.9), Italy's and the Netherlands' member-state gaps.
- **K131 closed:** the Green Deal market check (tools/check/check_market_gd.py) did not pass CAPRI's FMIL bulk change, so the dairy products' feed stayed at its base there; with it every EU dairy price is within 0.35 points of CAPRI's, the EU's 116 prices within 0.10 on average. An error of the check; runs set the bulk from the supply models.
- **K162:** the permanent crops' own residues in NUTNED_ are CAPRI's per crop (levl x DATA(crop, MANN/MANP/MANK)),
  not the group's total spread by area (GRAE and GRAI had the same value; ES41 29.94 kg K/ha each against CAPRI's
  18.03 and 41.85). Under the Green Deal the grassland's K need net of its own residues fell to about zero and its K
  need multiplier to -12.1, rewarding GRAI over GRAE. The groups' base totals unchanged (to 8e-15).
- **K139 closed:** PL34's forest conversion was fixed by K156 (K158 Green Deal pair: forest -1.0%).
- **DEP-49 as a fallback (the project lead's decision):** every regional solve uses CAPRI's e_focFertDist (an
  equality); a solve that fails with it is retried once with the lower-bound complementarity (cold), recorded as
  nlp_relaxed "foc_fb". Always on, the complementarity rows kept IPOPT from a feasible point in ES41's Green Deal
  solves (with the equality: converged in 20 iterations, no non-optimal solve). Setting
  fertiliser.foc_lower_bound_complementarity: "fallback" (default), "always", "off".
- **K161 (the project lead's decision):** the fodders' 2030 base value is CAPRI's own regional unit value of the fed
  fodder (dataOut UVAG, the dual of SUPBAL_ per t fed, in 2017 money; tools/build/build_fodder_value_2030.py), in
  place of the 2017 ration price times the member state's 2030/2017 ratio (median 0.87 x CAPRI's for grass, 0.96 for
  silage maize). No effect on quantities (the balance is an equality, so its base dual is a constant on the feasible
  set; ES41 under the Green Deal identical to the last digit): it changes the dual only. The rations take the same
  projected value as the fodder's price (they kept the 2017 value, which set the dual at the 2030 base: ES41 grass 20.8
  against CAPRI's 11.28; now 11.9), again with no effect on quantities.
- **K160:** CAPRI's NUTNED_ multiplies the need by SQRT(1 + p_technFact(Yield, A) + 0.2 $ GRAI - 0.2 $ GRAE); the
  model's grassland need lacked the split (parameter GRASS_NEED_YIELD_SHIFT; fert/npk.py grass_need_factor). The
  first check of its effect in ES41 was run on the 2017 data without the 2030 projection and is withdrawn (its grass
  value of 1.67 x CAPRI's was the unprojected 2017 value).
- **The market under CAPRI's bounds (DEP-50, the project lead's decision):** the fixed point, then the semismooth
  Newton on the bounded system's MCP form from its equilibrium (market_chain "ssn"); market.bounds stays "none" by
  default. The bounds no longer fix cells whose equations the square system keeps. Battery and diagnosis in
  docs/dev/MARKET_BOUNDS_PLAN.md; trust-region least squares tried and not kept.

## 15 November 2026, late evening — G3.4 step 4: the dairy floors and the K83 rows as fudge cells

- The dairy blocks' net supply (max(0, supply - processing)) and the K83 units' rows (the EU's units outside a run on
  a subset, through their member states' ProdNQ_) are now fudge cells of the lifted system, like the ProdNQ_ cells:
  mode 0 the model's floor (market.bounds = "none", the default: the system as before; the 7 tests of
  test_supply_system_ad.py pass), 1 CAPRI's ProdFudge_, 2 the row within CAPRI's bounds.
- ProdPriceFudge_ and tradeFlowFudge_ need no port: the first feeds only Yield_ (no feedback in CAPRI's default, not
  ported), the second exists only with Armington commitments (none in sim_ini_21730; DEP-12).
- The solver battery gets two large shocks (milk-90, pork-90). Its first run with market.bounds = "capri" did not
  finish on wheat+5 (IPOPT under the bounds over 19 minutes, stopped); open (docs/dev/MARKET_BOUNDS_PLAN.md).

## 15 November 2026, evening — the fertiliser block's first-order condition at the flows' lower bound (DEP-49, K159)

- **DEP-49 (the project lead's decision):** the inner fertilisation model's first-order condition with the flows'
  lower-bound multiplier: a flow above 0.001 x its prior mode meets CAPRI's e_focFertDist, a flow at the bound only its
  inequality (a smoothed Fischer-Burmeister function). Settings fertiliser.foc_lower_bound_complementarity (true;
  false = CAPRI's equality), foc_fb_smoothing, flow_lower_bound_mode_share (CAPRI's 0.001). Inside the bounds CAPRI's
  solution (DE11's baseline within 1e-5; test_fertiliser_first_order_condition_with_the_bound_multiplier_is_capris_inside_the_bounds).
- **K159 still open:** NL22 (DE11 + NL22, one iteration, Farm-to-Fork) still ends locally infeasible; its first-order
  conditions now hold and its accounts close, the K balance of its grain-maize group does not at the point reached.
- Not yet in the full runs: validated with the batch (the project lead's plan of 15 November 2026: the fixes of step 3
  and step 4 committed on the work branch after their own tests, one full Green Deal pair and the suite at the end).

## 15 November 2026 — the idled histosol area on the current land (K158)

- **CAPRI's idleHisto_ bounds the idled histosol area by the current land (KNOWN_ISSUES K158).** supply_model.gms
  l. 2284-2295: v_Miti x share x v_actLevl(GRSLND) x v_landshare(GRAS) for grassland, x v_actLevl(CROP) for cropland,
  v_Miti <= MaxShare. The model's bound was MaxShare x share x the base area. Now, with the land market, the row
  F - MaxShare x share x L <= 0 on the land types' columns (GRAS; ARAC + FRUN). Under the Green Deal's landscape floor
  each hectare turned into grassland brings idled histosol for the floor; CAPRI's Ireland IR02 turns arable land into
  grassland for it.
- **The full Green Deal pair** (res_2_1730greendeal2030_gdk158; 18 iterations, 4,751 s, no non-optimal regional
  solve): IR02 arable land 233.1 thousand ha (CAPRI 237.7; before 647.6), grassland 2,344.9 (2,361.5; before 1,892.4),
  OFAR 107.0 (108.9), soft wheat and barley at CAPRI's levels (4.3, 11.5), VSET 43.8 (43.3; before 71.3). EU
  grassland land type +1.1% (CAPRI +1.2%; before +0.1%), idled histosols 1,789 thousand ha (CAPRI 1,819). EU activity
  gap 3.4 points (3.3), price median ratio 0.83 (0.82). The GRAI/GRAE shift (GRAI -38.8% against -54.8%) stays open.
- **A point for the project lead:** in CAPRI's form a hectare turned from cropland into grassland takes the
  grassland's histosol share (IR02 6.1%, its cropland 0%), so land-use change makes idle-able histosol area. A physical
  alternative would carry the histosol area with the land transitions; the model follows CAPRI.
- Test: test_idled_histosol_area_is_bounded_by_the_current_land.
- **Open (K159):** in the P accounts test's two-region, one-iteration Farm-to-Fork run, NL22's solve now ends at a
  non-optimal point: IPOPT's path reaches a corner where the inner fertilisation model's first-order condition
  (CAPRI's e_focFertDist, an equality) cannot hold with a manure flow at its 0.001 x mode bound. The test now runs on
  DE11 and Weser-Ems DE94 and requires optimal solves; NL22 recorded as K159.

## 15 November 2026 — CAPRI's bounds on forest and other land, the idled histosol grassland in the permanent-grassland rule (K156-K157)

Tracing the Green Deal run's herd gap (EU N excretion -9.2% against CAPRI's -12.1%) found two more departures in the
supply models' land:

- **CAPRI's bounds on the land types forest and other land (KNOWN_ISSUES K156).** supply/prep_sim_luc.gms l. 589-595:
  L0 - min(0.9 L0, 0.35 ARTO) <= L <= L0 + min(9 L0, 0.35 ARTO), Corsica 0.98 and 0.75; under a landscape floor
  (Trustee_land, DATA(FALL, FLOOR)) the forest at least 0.99 x its base (l. 597-612). The model's land market had none:
  under the Green Deal the EU's forest fell 3.1% (CAPRI 0.6%), 114 regions below 0.99 x base (CAPRI none), and other
  land rose 7.8% (CAPRI -2.4%). Now rows forest_lo/up, other_land_lo/up and forest_floor (land.py
  `_land_type_bounds`, a scenario row kept out of the calibration as the floor's); parameters LUC_* in
  model_parameters.csv (SETTINGS_INVENTORY S521-S527).
- **The idled histosol grassland in the permanent-grassland rule (K157).** CAPRI's permGrasGreening_ sums GRSACT =
  GRAE, GRAI, IHISGR, FALLGR (sets.gms l. 2958) against the base GRAE + GRAI; the model's rule counted GRAE + GRAI
  alone, so the productive grass could not fall where histosol grassland was rewetted and the idled area took new
  land (Ireland's IR01 grassland +151 thousand ha against CAPRI's +13). The grass histosol column now enters the row.

The full Green Deal pair with both (res_2_1730greendeal2030_gdk157; 18 iterations, 4,710 s, no non-optimal regional
solve): EU forest -0.4% (CAPRI -0.6%), no region below 0.99 x base; other land -1.0% (-2.4%); IR01's productive
grass 1598.8 thousand ha (CAPRI 1611.0, before 1750.5). Activity changes within a mean 3.3 points of CAPRI's (from
3.5; 91% the same sign, from 89%); EU producer prices at a median 0.82 of CAPRI's changes (from 0.75; beef +15.1%
against +20.1%, before +13.9%). The herd gap narrowed only a little (N excretion -9.9%; intensive grassland -39.7%
against -54.8%), so the forest loss was not its main cause; fallow moved slightly away (+86.1% against +90.9%, before
+91.9%). Open there: CAPRI turns arable land into grassland in Ireland's IR02 (+469 thousand ha) and some other
regions, the model does not (EU grassland land type +0.1% against +1.2%). Tests:
test_forest_and_other_land_keep_capris_bounds, test_permanent_grassland_rule_counts_the_idled_histosol_grassland.

Farm-to-Fork, NL32 run alone (the K57 test): with K157 NL32 meets the tiered N target in CAPRI's form instead of
taking JRC121368's relaxed target. It idles all of its histosol grassland (30.8 thousand ha, CAPRI's bound), and its
dairy cows fall 94.2 -> 23.6 thousand (71.3 with the relaxation). No other uncapped Dutch region run alone needs the
relaxation; the path (K57) stays without a test case. Not checked against CAPRI (no Farm-to-Fork result of CAPRI for
NL32). The test is renamed test_nl32_meets_the_tiered_n_target_in_capris_form_by_idling_its_histosol_grassland.

## 15 November 2026, night of 14-15 November — the Green Deal gap analysis: ammonia options, the mineral N's losses, the 2030 base mineral N, the technology splits in both directions (K152-K155); CAPRI's market bounds; the documentation split

The gap analysis against the project lead's CAPRI Green Deal run (res_2_1730greendeal_lnds8_org18_pest20_mine13crp_surp30_diet00_oth00defaultA
and its reference; claude/gap_analysis_gd.md) found four departures from CAPRI in the supply models, now ported or fixed:

- **The animals' ammonia options at their initial shares (KNOWN_ISSUES K152).** CAPRI's capmod runs have
  ghgTechAmmEndog = 0 (capmod/set_global_variables.gms l. 229 runs before the policy file; refpol_endotech_all_sup.gms
  sets 1 only if not set), so supply/set_miti_bounds.gms l. 209-211 fixes them at IniShare; the project lead's Green
  Deal run has every one fixed, the _max run has them free. CAPRI's switch is an endogenous-technology setting,
  `endotech.ghgTechAmmEndog`, 0 by default (CAPRI's); 1 gives the _ini/_max behaviour (the options as choices under an
  N incentive, the model's rule until now) and is the JRC121368 reference's, whose report shows them adopted (Table 17).
- **The mineral N's losses as CAPRI's variables in NUTNED_ (K153; K129).** GASTOTNETF_, RUNTOTNETF_ and GASRUNTOTNETF_
  (supply_model.gms l. 3335-3394) with the fertiliser options' othImpact (1 - (1 - lit)(1 + NMIN): NH3SYN, NOXSYN,
  N2OSYN, NO3SRUN) and winter cover's runoff reduction, as the base efficiencies plus the change from the base point
  (capri_regional_nlp.py `_netf_eff`); the residues' availability with the N2O loss (l. 1196, 1211). The inner model's
  first-order conditions keep the base loss (CAPRI's p_emiLoss), the residues' factor there as CAPRI writes it (the
  mineral N's total loss, l. 1629-1633). Data: fert_side_effects.csv gains NOXSYN (the full LitRevFertTech dump; the
  builder's weighted means now in a fixed order, which moved some values by at most 4e-16).
- **CAPRI's 2030 base mineral N per crop (K154).** The base was CAPRI's 2017 NMIN per ha on the 2030 levels (Romania
  32% below CAPRI's 2030 reference purchases, France 24% above). New setting `environment.base_mineral_n`, default
  "capri2030": CAPRI's 2030 inner-model flow per crop (npk_crop_coefs_2030.csv), which sums to CAPRI's purchases;
  "capri2017" the former base.

- **The technology and intensity splits in both directions (K155).** The regional NLP gave every column a lower
  bound 0, so the crops' technology mix columns (x_T1 = X/2 + z, x_T2 = X/2 - z) and the dairy and cattle intensity
  splits' columns could not go below their calibration point: since 8 November 2026 no scenario could move land to
  CAPRI's low-yield technology T2 (or heads to the high-intensity activities). Their two rows now bound them alone.
  Found through Castilla-La Mancha (ES42), where the Green Deal pair had barley -51%, sunflower and pulses -90%
  against CAPRI's -1%, +15%, +24%: there a 2 ha group (fodder root crops) met its N need under the caps only by the
  region's mineral N efficiency (the inhibitor on 65% of the region's mineral N). ES42's recorded problem with the
  fix: barley 829, sunflower 195, pulses 166 thousand ha (CAPRI 845, 215, 200).

Checks: BG02's traced Green Deal problem, recalibrated with the losses: wheat 211, maize 124, sunflower 159, fallow 62
thousand ha (CAPRI 225, 124, 169, 62; before 109, 16, 80, 104). **The full Green Deal pair with K152-K155**
(res_2_1730greendeal2030_gdk155; baseline 5 iterations, scenario 17, every regional solve optimal), against the project
lead's CAPRI run, before and now: EU27 activities' mean gap 3.7 -> 3.5 points (the same sign 83% -> 89%), the member
states' 12.2 -> 9.3 points; prices' mean gap 2.7 -> 2.6 points, median ratio 0.75. EU production now within about 2
points of CAPRI's for wheat, maize, rapeseed, sunflower, sugar beet and fodder maize (rye -15.5% against -20.9%,
barley -7.0% against -9.3%, pulses -17.6% against -10.9%); rye -12.1% (CAPRI -11.9%), maize -11.0% (-10.0%), fallow
+91.9% (+90.9%). RO05 now near CAPRI (maize -6.1% against -11.0%, fallow +61.9% against +62.1%); ES42 no longer
collapses (barley -1.2% against -1.4%). Open: the herds fall less than CAPRI's (fattening pigs -6.2% against -9.2%,
suckler cows -21.5% against -28.8%) and the animal prices rise less (beef +13.9% against +20.1%, pork +8.1% against
+12.9%): with the crops now at CAPRI's, a gap on the livestock side (the run with K152-K154 only had pigs at -7.9%,
its crop errors partly offsetting); DE21 (wheat -22.9% against +1.4%: the farmland does not expand past the
entitlements as CAPRI's does, CAPRI's D_sumEntl at the cut, the model's dual below it); ES42's pulses and maize
(CAPRI adopts 429 thousand ha of catch crops there, the model its minimum). Tests: test_mineral_n_losses.py (CAPRI's
GasRunTot of BG02 reproduced to 3e-6 from the model's data; the efficiencies exact at the base),
test_ammonia_options_held_at_initial_shares_by_default, test_techn_mix.py::test_mix_columns_move_to_the_low_yield_technology
(ES42 alone: z below 0, sunflower, pulses and barley above 60% of base); the full suite 479 passed, 2 skipped, 1 xpassed (the 18 that failed
for memory with two test processes on 8 GB passed alone), and its 3 git-using tests in the worktree.

**The port of CAPRI's market bounds (docs/dev/MARKET_BOUNDS_PLAN.md), steps 1-4 written, `market.bounds = "none"` the
default (nothing changes in the default runs):** CAPRI's start bounds of set_start_val.gms on the whole-market system's
unknowns (capri_mod/market/market_bounds.py, checked against CAPRI's dump by tools/check/check_capri_market_bounds.py),
the IPOPT solve with them, the widening of widen_bounds.gms after a least-infeasibility solve, ProdFudge_ (GAMS's ncpCM
form, supply_system_ad.prod_fudge) on the floored market supply cells, and with `market.bounds = "capri"` CAPRI's
v_procQuant and v_feedQuant as unknowns of the lifted system (the project lead's choice: CAPRI's form) with ProcFudge_
and FeedFudge_ and their bounds and widening (test_supply_system_ad.py: with the modes at the model's form the system
is the one before, and no fudge is needed at the calibration point). Not yet tested in a solve with the bounds;
ProdPriceFudge_ (the non-EU land block's producer prices, not the milk prices as the plan said), the dairy blocks'
floors, the K83 rows and tradeFlowFudge_ still to write. Also: K151 resolved (cheese and casein: a reporting
difference); K150 fixed: outside the EU a dairy block's raw milk base is CAPRI's delivery to the dairies (Turkey
13,145 kt, was FAO_agg's 20,173). The plans of the next steps: docs/dev/MITIGATION_OPTIONS_PLAN.md (CAPRI's mitigation
options not built, K93; ConsTill, NoTill and UreaSubst move in CAPRI's own Green Deal pair) and the benchmark protocol
for the external validation (a Claude doc).

**Documentation.** The README rewritten after the project lead's review (shorter; the architecture figure; the solvers
and orchestration described; dated status moved to this file's "Current state"). The development notes moved to
`docs/dev/` (the former `docs/design/` and `docs/archive/`, and eight notes from `docs/`: the sprint and registry logs,
the land-rent plan, the PMP elasticity wiring, the synthetic-data audit, the data fixes, the market solve check and
the module coupling review), with a README there; `docs/` keeps the documentation of the model, the registers, the
validation checks and the data. Every reference was rewritten (176 files); no relative link is broken.

## 14 November 2026, evening — names without plan codes; the plan codes in prose explained

The names of modules, functions, settings, solver values and files no longer carry the project's plan codes, and the
code's comments and docstrings, the settings' comments, the declared CSV notes and the reference documents say what a
code stood for instead of the code (the project lead, 14 November 2026: the project is to be shared). The plan
documents keep their codes, with a glossary at the top of each. Old names, for reading the entries below:

| Before | Now |
|---|---|
| capri_mod/market/market_g3.py, `g3_market_solve` | capri_mod/market/market_chain.py, `chain_market_solve` |
| `market.solver = "g3_newton"` / `"g3_ipopt"` | `"chain"` (Newton, then the slope continuation, then IPOPT) / `"ipopt"` |
| `market.g3_tol`, `g3_max_iter`, `g3_settle_evals` | `market.chain_tol`, `chain_max_iter`, `chain_settle_evals` |
| `market.g3_linear_solver`, `g3_newton_step`, `g3_stall_steps` | `market.newton_linear_solver`, `newton_step`, `newton_stall_steps` |
| `market.g3_slope_steps` | `market.trq_slope_steps` |
| `market.g3_ipopt_linear_solver`, `g3_hsllib` | `market.ipopt_linear_solver`, `hsl_library` |
| `market.g3_bounds`, `g3_widen_tries`, `g3_phase1_proximity` | `market.bounds`, `widen_bounds_tries`, `widen_phase1_proximity` |
| tools/check/g3_*.py | tools/check/market_system_*.py, market_solver_battery.py |
| G3_SYSTEM.md, G3_MARKET_INVENTORY.md, G3_4_BOUNDS_PLAN.md | MARKET_SYSTEM.md, MARKET_EQUATIONS_INVENTORY.md, MARKET_BOUNDS_PLAN.md |
| S1_S2_DESIGN.md, S1_MIX_COLUMNS.md, S7_DEMAND_CALIBRATION.md | CROP_TECHNOLOGIES_AND_SPLIT_ACTIVITIES.md, CROP_TECHNOLOGY_MIX_COLUMNS.md, MARKET_DEMAND_CALIBRATION.md |
| STAGE3B_PLAN.md, STAGE3_BEHAVIOUR_CHANGES.md, STAGE5_INVENTORY.md | REFACTOR_SUPPLY_PARAMETERS_PLAN.md, REFACTOR_BEHAVIOUR_CHANGES.md, REFACTOR_SCENARIOS_RESULTS_PLAN.md |
| PORTS_STAGE4.md, N6_CODE_TABLES.md, G_REVIEW_2026-11-01.md, sota/SOTA_ML_STEP1.md | MARKET_TRQ_PORT.md, SUPPLY_CODE_TABLES.md, MARKET_NLP_REVIEW_2026-11-01.md, sota/SOTA_SHORT_SERIES_PROJECTION.md |
| tools/check/k79_trace.py, k79_multistart.py, k89_trace.py, k97_nan_regions.py | outer_iteration_trace.py, regional_multistart.py, regional_failure_trace.py, regional_nan_rows.py |

The market solve's log line reads "market solve by the chain" (was "by G3").

## 14 November 2026, afternoon — G3.3 solver battery; PMrk_ and MarketPriceAgg_ ported; the market against CAPRI's own (Test A, the Green Deal response)

- **G3.3 (docs/dev/G3_SYSTEM.md, the solver battery):** the chain Newton (PARDISO) - continuation on the quotas'
  slope - IPOPT (MUMPS) solves all 7 supply shocks of tools/check/g3_solver_battery.py, prices within 2.5e-8 of the
  fixed point's. New: the stall rule (market.g3_stall_steps), the dogleg step as an option (market.g3_newton_step),
  IPOPT's linear solver and HSL's library as settings (market.g3_ipopt_linear_solver, market.g3_hsllib), HSL's MA28
  for Newton (market.g3_linear_solver = "ma28"). The dogleg, HSL's MA27/57/86/97 in IPOPT and MA28 measured, not
  adopted. The default solver is unchanged (the fixed point).
- **PMrk_ (DEP-32 removed):** the market price of a region without production of a bilateral commodity is its Armington
  price + the calibrated margin Pd0 - PA0 (CAPRI's PMrkMrg), in the default solve and in G3's system; 542 cells.
- **MarketPriceAgg_:** the border measures where the exporter is an aggregate policy block (MER: the EU's imports from
  Mercosur under the entry prices and the flexible levies) take CAPRI's quantity-weighted average market price.
- **Test A** (tools/check/check_capri_market_dump.py, the market at CAPRI's calibration point against CAPRI's dump
  chk_market_data_greendeal_greendeal_scenarios, a reference for checking only): prices of 2,160 cells within 1.5e-4,
  16,728 trade flows within 1e-3, Armington prices within 1e-3 except casein in EU East (2.2%). Found: K150 (the
  non-EU regions' raw milk base from FAO_agg, not CAPRI's market data); K151 found and resolved: EU cheese and casein
  407 kt (EU West cheese) below CAPRI's in both production and use is CAPRI's processing, which the dairy blocks net
  out of their market supply (ProcNQ_ inside them) and CAPRI reports as a use; not a gap (the tool nets it out).
- **The Green Deal response** (tools/check/check_capri_gd_market.py: the market solved at CAPRI's baseline supply and
  at CAPRI's Green Deal supply, feed bulks and supply-side prices, from the project lead's two CAPRI result files; a
  check only): the changes of the EU's market prices within a median 0.08 points of CAPRI's (95% within 0.64), its
  domestic use 0.16 (1.3), imports 0.12 (1.6), exports 0.14 (3.2); all market prices 0.04 (0.53). With PMrk_ the 542
  cells it covers within a median 0.02 points. CAPRI's results file does not update the market regions' raw milk
  price (PMRK MILK unchanged in all 36 entries); its member states' producer price rises 10.7% (weighted), the
  model's EU blocks 11.0% and 10.3%.
- Suite: the market tests touched (24) pass; the fast suite (see below).

## 14 November 2026, early morning — G3.2c-e and first G3.3 trials; the validation pair on today's dev

- The validation pair on dev ffb8a0b (P2 step 2, K145, K146; the data identical to the later commits): the full-EU
  Farm-to-Fork (full_f2f_s2) converged in 14 iterations as full_f2f_prem, every indicator within 1.0 point of it
  (pork price +22.2 -> +21.2, beef price +31.8 -> +31.4, pigs -13.9 -> -13.5; mean absolute deviation from CAPRI's
  JRC121368 figures 4.74 in both); the Green Deal 2030 (full_gd_s2) in 20 iterations (full_gd_prem 19), every
  indicator within 0.1 point.
- G3.2c checks at the default solve's solutions (12 captured solves of a mini-EU Farm-to-Fork): the EU and non-EU
  supply rows reproduce exactly; the land / FEDE block's raw milk lag is spent there (5.4e-7 EUR/ha, 5.3e-10); the
  young-animal markets keep the 4-round cap's residual (8.0e-7 of net supply at the first scenario solve, 1.7e-9 at
  the last); crushing, the dairy products, biofuels and the residual feeds are functions of the evaluation's prices
  (tools/check/g3_supply_residuals.py, g3_land_fede_residuals.py; a stale docstring in dairy.py corrected).
- G3.2d: the equilibrium is a fixed point of one evaluation within 6e-11 there (g3_fixed_point.py); the use side as one
  CasADi function (capri_mod/market/use_ad.py, with the EU's residual feeds' output), equal to demand_response within
  1e-12.
- G3.2c/e: the supply side as one CasADi function with the blocks the default solve solves inside each evaluation as
  unknowns and equations (capri_mod/market/supply_system_ad.py: the young-animal prices, the member states' and the
  other regions' dairy blocks; Norway, the K83 units, the member states' milk response); the market as one system
  F(x) = 0 (capri_mod/market/market_system_ad.py; 3,166 unknowns and equations at the captures, every block within the
  default solve's tolerances). Structure: 542 empty region-commodity balances; without them and with their prices
  held, square with full structural rank, one strongly connected block of 2,621. The lifted form (CAPRI's: the
  Armington ratios, supply and use as unknowns) is 0.27% dense against 32%.
- G3.3 first trials (g3_newton_trial.py, g3_ipopt_trial.py): Newton from the previous solution reaches the default
  solve's equilibrium (prices within 4e-9) in 2-3 steps at the last solve of a run, in 30 damped steps at the first
  scenario solve (the quotas' steep sigmoids; CAPRI's own quota calibration raises their slope stepwise); IPOPT on the
  lifted form (MUMPS with METIS ordering, mumps_mem_percent 100) reaches the same equilibrium in 2 iterations / 20 s at
  the last solve (the default solve 13 s) and 25 iterations / 127 s at the first scenario solve (the default 42 s).
- Found: the default solve meets market.tol at its own last evaluation, but the non-EU land and FEDE blocks read the
  previous evaluation's raw milk prices, so its balances re-evaluate above it (1.3e-7 on the base market); the
  young-animal / raw milk rounds stop after 4; Norway's raw milk row takes the young-animal prices of a clearing
  without the milk price change. Recorded in G3_SYSTEM.md; nothing of the default solve changed.
- Tests (slow): test_use_ad.py, test_supply_system_ad.py.

## 14 November 2026 — G3.1 (capture and replay of the market solves) and G3.2a-b (import prices, trade system in CAPRI's form)

- G3.1: `diagnostics.capture_market_dir` (off by default) writes every market solve (the market module's whole state
  before it, its arguments, the run's settings, the equilibrium after it; the module's attributes stored once each by
  content) and tools/check/replay_market.py solves each again and compares bit for bit. Mini-EU Farm-to-Fork with
  capture on: its results equal the run without (7 iterations, every indicator), and all 12 solves replay bit for bit
  (392 MB of capture).
- G3.2a: capri_mod/market/import_prices_ad.py, the import prices of a bilateral commodity in CasADi with every policy
  regime (bilateral and global quotas with the ncpcm minimum, entry prices, flexible levies): equal to
  BilateralCommodity.import_prices within 2e-16 on the 2017 and 2030 markets.
- G3.2b: capri_mod/market/trade_system_ad.py, the trade system with supply and use as unknowns (CAPRI's form): the
  balances, flows and quota equations equal the numeric ones within 3e-14 on the 2030 market.
- docs/dev/G3_SYSTEM.md: what is built, and the supply side's blocks for G3.2c. Tests: test_market_capture.py,
  test_import_prices_ad.py (all slow). Nothing of the default solve changes.

## 14 November 2026 — the compressed CSVs as plain CSV

- The project lead: no xz compression on the CSVs. capri_marginal_terms_ref_2030, capri_gd_effect,
  capri_gd_market_2030 (validation/greendeal_2030) and capri_vcs_effect (validation/coupled_support_2030) are plain
  CSV (decompressed byte for byte; 22 MB against 5.4 MB compressed). Their writers (extract_capri_marginal_terms.py,
  extract_capri_gd_pair.py, extract_capri_gd_market.py, extract_capri_vcs_pair.py) write plain CSV; every reader,
  test, document, the file catalogue, the pipeline's trace and MANIFEST.json take the new names (the history in this
  file and the registry log keep the old ones).
- As CSVs under capri_data they now have declarations (31_validation.sql: keys checked unique; empty cells where one
  of the runs has no record) and a data kind (06_data_kind.sql); capri_vcs_effect.csv's builder is recorded as
  untraced (make_provenance.py UNTRACED: it reads a CSV export of CAPRI's run without coupled support).
- The tools that read a former source table by its old name (tools/lib/_sources_io.py, convert_inputs_to_parquet.py,
  reproduce_builders.py) still accept .csv.xz; no data file uses it.
- Checks: validate_data 0 violations; test_data_schema, test_norway (it read the file with lzma), test_results_browser,
  test_exact_io, test_capri_reference_trajectory_reproduces_its_crop_levels.

## 13 November 2026, night — P2 step 2: the 2030 baseline premiums from the ports; K145 (wine), K146 (Switzerland's support per tonne); G3.0

- P2 step 2 (tools/build/build_price_trajectory_2030.py, `_ported_premiums_2030`): the model's 2030 premiums
  (capri_cap_premium_2030.csv, capri_livestock_premium_ratio_2030.csv) for every region the premium ports cover (the
  EU's units and member states, capri_mod/policy/premiums.py at CAPRI's trend levels; Norway, norway.py) are the
  ports' instead of CAPRI's 2030 reference rows, so no CAPRI result is a premium input there; the UK, the Western
  Balkans and Turkey keep the reference's rows (not ported). The data base activities DCOW, BULF, HEIF take their
  members' total premium per head of their herd on CAPREG's 2017 level (T30 H17 / (H30 L17), claude/
  p2_integration_design.md). Against the files from the reference rows: crops equal within 1e-4 but 816 cells, 71
  above 1%, all at K140's points (Praha x2 to x18 on 11.7 of Czechia's 3,893 kha, Ile-de-France +3%, Swedish fallow
  +4-9%: now in the model, K140); livestock ratios 17 cells above 1% (11 Praha's, the others within 1.5%). Greece's
  dairy cows (13 units) now have no 2030 premium, as in CAPRI's reference (levels, no PRME); before, the empty cell
  kept the 2017 premium (63-72 EUR/head).
- K145 (fixed): the 2030 wine premium was never set (the builder's column map held only CORN -> MAIZ, not WINE ->
  TWIN), so the model kept the 2017 premium at 155 regions (EL110000 637.7 EUR/ha against CAPRI's 2030 536.4, 419.95
  in 2017 money); the map is read from codes/model_activities.csv.
- K146 (fixed, found in G3.0): CAPRI's producer price carries the support per tonne (PPri_: PSEi + PSEd + AREP
  (1 - DECP)); its 2030 market data have it for Switzerland only, which build_noneu_market_supply_nq.py did not
  take, so Switzerland's supply terms in 22 product prices (528 terms) were too large by PPRI0 / (PPRI0 - PSEd)
  (soya x1.83, pulses x1.35, sugar x1.25, beef x1.12); the builder writes support_y and h_ratio = h (PPRI0 - support)
  / INPE (raw milk, the rents and FEDE unaffected).
- G3.0: docs/dev/G3_MARKET_INVENTORY.md refreshed against the code (123 equations: 26 ported, 39 in another form,
  2 departures, 1 to check, 39 not ported of which 32 inactive in 2030, 13 off, 2 not needed, 1 replaced), with the
  default solve's inner fixed points and glue, and CAPRI's starting bounds and widen_bounds rules per variable family.
- K65 (full-EU Farm-to-Fork with the cattle member splits, not saved): converges, but the young-animal imbalance
  falls 2.9% per iteration; CAPRI's stop rule met at iteration 15, the young animals at 0.0051 in iteration 50 when
  the run reached its time limit. The default stays off (KNOWN_ISSUES K65).
- Checks: mini-EU Farm-to-Fork (20 units) before and after (mini_a, mini_b): converged in 7 iterations both, the
  JRC121368 indicators equal to 0.1 point, the EU baseline levels equal (the baseline calibration absorbs the premium
  changes), the scenario's levels within 0.001%; validate_data 0 violations; tests test_premium_baseline_2030.py,
  test_market_layers.py (K146); the full suite passes (468 tests on this branch, with the test-suite review's changes
  beneath it: 381 in two processes, the 69 that failed there for memory and for a folder missing in the test copy and
  the 12 kept for serial runs one at a time).

## 13 November 2026 — P2: CAPRI's premium cut, policy.gms, the CAP 2014-2020 coupled and area schemes and the rural development payments (not yet used by the model)

- capri_mod/policy/premium_cut.py: policy/prmcut.gms, the premiums a region is paid when a scheme's paid quantity or
  value exceeds its ceiling (the cut 1 / max(1, used / ceiling) by ceiling region, EPS ceilings, the cut passed down
  to the units, PRME = PRMD x cut x weight).
- capri_mod/policy/cap14_premiums.py: the coupled schemes' 2030 rates and ceilings (VCS and cotton: each item of its
  last year, def_policy.gms) and their declared premiums per activity through CAPRI's premium groups.
- Data: cap14_coupled_rates.csv (the files' rates per premium group, build_cap14_entitlements.py), codes/capri/
  PSG_TO_A.csv (build_code_lists.py); the coupled schemes' labels without trailing blanks, as GAMS reads them.
- Checks (CAPRI's 2030 reference, as checks): the area schemes' cuts (BPS, SAPS, greening, young farmers,
  redistributive, ANC) equal CUTT in all 701 unit x scheme pairs of the EU (with CAPRI's PRMD and weights, the trend
  levels); the crop coupled schemes' cuts in FR, EL, ES and IT in 799 pairs within 4e-6.
- The area schemes' declared premiums (cap14_premiums.area_premiums): 1000 EUR/ha per PGSAPS activity (the rates of
  CAP_2014_2020.gms, cap14_settings.csv area_rate_PGSAPS) where the member state has a 2030 ceiling of the scheme
  (entitlements.ms_ceilings, K136), the application type being set only there. Cut to the ceilings with the trend
  levels they give CAPRI's 2030 reference PRME at all 17928 unit x model activity x scheme records (greening and young
  farmers 6682 each, redistributive 2958, SAPS 1581, ANC 25) within 1e-7. The BPS (dp_bps) per region needs
  implement_bps.gms's convergence: P2c.
- The SAPS scheme written DPBPS_SAPS, as CAPRI's set PSDPAY and results write it (dpbps_SAPS in the gms file; a GAMS
  label keeps the case of its first declaration): the builder takes the area schemes' spelling from PSDPAY.
- P2b, policy.gms (capri_mod/policy/declared.py): the declared premium per activity and the entitlement weight from
  a year's declarations (rates per premium group and application type by region): the activities of each scheme, the
  rates broken down from the EU aggregates (REGEU1015, then REGAGGP) to the member states, NUTS 1 and NUTS 2 where a
  region has none (EPS stops it), the application factors (per level, per slaughtered head, per yield, per historical
  yield, per livestock unit), the entitlement weights (p_EntlWght1, EPS = none), the re-aggregation by level to NUTS 1,
  the member states and the EU aggregates. cap14_premiums now writes the coupled and area schemes' declarations (the
  application type per level where the region has a ceiling) and takes PRMD from declared.py.
- Check (CAPRI's 2030 reference PRMD, as a check; trend levels of sim_ini): all 22564 unit x activity x scheme records
  of the coupled and area schemes (crops and animals) and the 1893 member states' within 1e-6, none missing or extra
  at the units; the EU_WEST and EU_EAST rows differ by up to 2.9e-4 (169 records, unexplained; EU027000 matches; no
  2030 scheme has a ceiling at those aggregates, so no premium depends on them). The effective premiums of the area
  schemes are unchanged (17928 records within 1e-7).
- Data: CAPRI's region hierarchy and main outputs in codes/capri (MAP_RR, R_RAGG, REGAGGP, REGEU1015, MSAGG, NUTS1A,
  SRNUTS1; build_code_lists.py); the entitlement weights and policy.gms's flags (2017/policy/
  premium_entitlement_weights.csv, premium_settings.csv; tools/build/build_premium_policy_inputs.py, from sim_ini's
  p_EntlWght1, ntslvl, p_AggregNUTS2, added to the sim_ini extract). The livestock units are CAPRI's
  dat/policy/livestock_units.gms already in capri_data/pipeline/captrd/dat/p_luunits.csv (equal to sim_ini's
  p_LUUnits); the premium modification factors come with P2c (in 2030 only the decoupled Agenda 2000 animal schemes
  have them).
- P2c, the rural development payments (capri_mod/policy/rd.py): extend_rd_baseline.gms (the plan carried forward,
  the NUTS 2 weights of the 2007-2013 money by CAPRI's rules 1, 3 and 4, the unspent plan spread, every year after
  2013 the 2007-2013 average) and rd_logic.gms (the regions with RD money, the ceilings from the measures' spend or
  plan, the agri-environment money split by FADN farm types, the LFA, Natura 2000 and agri-environment rates from the
  CLUE land partition and FADN, the rates scaled to 1.5 times the ceiling, Sweden's expert data), then def_policy's
  fill to 2030. GAMS's EPS kept throughout (4,998 public-spend cells of rd_budget.gdx are EPS: a region with EPS spend
  takes no share of the unspent plan and its plan does not reach the ceiling; tools/lib/_gdx.read_symbol takes an
  eps marker).
- Checks (as checks): at the trend levels the 2030 RD declarations equal sim_ini's (2,607 ceilings, 3,658 rates), the
  declared premiums CAPRI's 2030 reference PRMD at 21,673 of 21,733 records (the 60 others Praha's), the effective
  premiums PRME at 19,812 of 20,098 records within 1e-4 (K140).
- Found on the way: CAP_2014_2020.gms l. 77 kills p_entlWght1 after the base-year pass, and no later file sets one,
  so the year's policy.gms has every entitlement weight at 1 (CAPRI's 2030 reference confirms it: an animal's RD
  premium is PRMD x cut); cap14_premiums no longer passes sim_ini's weights to it (the coupled and area results are
  unchanged: sim_ini has none for them). The restart file's weights and rd_logic's livestock-unit weights still scale
  rd_logic's rates (Natura 2000's over the member states and units only, RS). mtr_until2013.gms redefines the premium
  groups PGFRM and PGREF at run time (arable + grass crops): premium_group_edits.csv, applied by cap14_premiums.data().
- Data: 2017/policy/rd_*.csv (tools/build/build_rd_inputs.py from rd_budget.gdx, CAPRI's dat files and the RD gms
  files' set literals), premium_group_edits.csv (build_cap14_entitlements.py); cap14_entitlement_levels.csv now holds
  all production activities' trend levels (the entitlement limit reads the crops'); codes/capri NUTS0, SRNUTS2,
  SRNUTS2_EXT, PSDPAY_RD, PSDPAY_AE.
- The Nordic aid (policy/nordicaid.gms; capri_mod/policy/nordic_aid.py, tools/build/build_nordic_aid.py): the 1995
  declarations carried to 2030, per livestock unit, per ton of milk (per yield) and per ha; its declared premiums
  equal the reference PRMD at all 198 records (with sim_ini's 2030 milk yields). The GAMS table parser reads "+"
  continuation blocks; policy.gms's application types are read without case (perLivestockUnit).
- The complementary national direct payments (CAP_2013_2020_CNDP.gms, CNDP_2015_2020.gms) in the coupled files: the
  coupled rates as written, the decoupled ones the ceiling over the member state's level of the group
  (cndp_decoupled_groups.csv); all 2377 reference PRMD records within 1e-6. The coupled files are read through their
  wrappers (each one's $include and ceiling divisor: VCS and cotton EUR / 1e6, CNDP thousand EUR / 1000), an item
  assigned twice keeps the later value (24 in the CNDP file). VCS and cotton unchanged.
- K136: only the schemes of CAPRI's sets psdpay_vcs and psdpay_cscs are taken out of the BPS ceiling (codes/capri
  PSDPAY_vcs.csv, PSDPAY_cscs.csv); the CNDP are national money (CAP_2014_2020.gms l. 178).
- The BPS internal convergence (implement_bps.gms; capri_mod/policy/bps.py): the member state's BPS ceiling of each
  reform year distributed by the units' MTR payments (the key, an input until calc_mtr is ported), the average unit
  value per BPS region, the tunnel (target share, gap closure in equal steps to the final year), the linear model and
  the 30% rule, the year's rate the last reform year's. The member states' BPS regions and options transcribed from
  bps_convergence.gms (2017/policy/bps_convergence_regions.csv, bps_convergence_options.csv, declared). Check: the six
  member states whose model ends at a flat rate (DE, AT, NL, SE, MT, FI) give CAPRI's 2030 reference rate at all 67
  units whatever the key (within 2e-8), confirming the entitlements (the crops' trend levels), the 2020 rate carried
  to 2030 and K136's ceilings by year. K141: CAPRI's last convergence step takes the overshoot left after the 30% rule
  off in million EUR per thousand ha (no factor 1000, implement_bps.gms l. 309): a CAPRI bug, kept as CAPRI computes it
  by the project lead's decision.
- The BPS key (capri_mod/policy/mtr.py, tools/build/build_mtr_inputs.py, port A): sim_ini_21730 is written at the
  simulation start and holds the time series without mtr_until2013.gms's declarations, which CAPRI's 2030 run executes
  on it (CAP_2014_2020.gms -> mtr_RD.gms); the port executes them in their order (116 literal assignments as data, 39
  rule statements whose labels and numbers come from the statement, mtr_rules.csv), then def_policy.gms's fill,
  calc_mtr_top.gms's aggregates and EU-10 scaling, policy.gms and prmcut.gms at the base year's data, the modulation
  and national ceiling correction, the decoupled budgets (no scheme is coupled in 2030: the coupling loop stops at
  %endofMTR%), DPFRMS / DPFRMF / DPREG and the policyIUV pass at the 2030 levels. Check: the 2030 BPS rates are
  CAPRI's reference at every unit of BL, EL, ES, IT, PT, IR (3e-5) and the flat-rate member states; France within 0.6%
  but Corsica 5% low; Croatia by a uniform IUV; sim_ini's NA sheep rates taken as absent (K142).
- The tables of mtr_until2013.gms parsed (coupling, decoupling targets, modulation) equal sim_ini's compiled copies
  cell by cell; gams_table keeps EPS apart from a written zero on request; sim_ini's extract writes its acronyms.
- All ported schemes together (capri_mod/policy/premiums.py): coupled (VCS, cotton, CNDP), area schemes, the BPS
  (rates and the units' ceilings, implement_bps.gms l. 147-160, 315), RD, Nordic aid and Ireland's suckler cow
  welfare payment (DPIRSCOW, mtr_until2013.gms l. 351-352), declared at the year's trend data (sim_ini's DATA "Y",
  now in mtr_base_data.csv) and cut by prmcut. Check at CAPRI's trend levels: the EU's 2030 premiums 47,262 against
  CAPRI's reference 47,260 million EUR; 92% of the unit x activity totals within 1e-4 (p90 1.7e-5); the differences
  France's BPS (K142) and the RD port's (K140). Not ported: Norway's payments (norw_pol.gms) and DPNONCAP, which in
  2030 pays outside the EU only.
- The premiums respond to a scenario (capri_mod/policy/premium_response.py, supply.premium_response = "capri",
  CAPRI's calculate_premiums.gms): at each step up to the tenth (supply.premium_response_max_step) prmcut on the
  weighted levels of the last steps (outer_loop.capri_step_weights), the ported premiums' change over their value at
  the trend levels applied as a factor on the model's premium per activity (the supply model's
  premium_factor_regional). Each CAPRI activity at its trend level times its model activity's change against the
  model's own baseline (DEP-48), so every factor is 1 at that baseline and the levels' units cancel; not run in the
  calibrated baseline. A first version had put CAPRI's activities at the model's levels in the model's units
  (stalls, poultry in thousands): factors up to 2.3 at the first step. The model's own splits (dairy z, the bulls'
  and heifers' intensity pairs) give each CAPRI activity its own change. Full EU, the response on (the default):
  Farm-to-Fork (full_f2f_prem) converged in 14 iterations as without it (full_f2f_k136, the same inputs otherwise),
  every indicator within 0.5 point (sheep and goats -10.6 -> -10.1, CAPRI -9.4; beef animals -20.6 -> -20.4; beef
  price +32.0 -> +31.8); Green Deal 2030 (full_gd_prem) in 19 iterations as full_gd_k136, within 0.3 point (sheep
  and goats -7.4 -> -7.1, beef animals -13.6 -> -13.4); full_gd_k136 predates the entitlement-limit inputs' last
  rebuild (cap14_coupled_ceilings, cap14_entitlement_levels, cap14_settings), so that difference is in the comparison too.
- Norway's payments (capri_mod/policy/norway.py; norw_pol.gms, def_no_policy.gms, policy.gms): the national rates
  times the units' factors, carried to the year as def_policy.gms carries them, a data base activity's rate on its
  variants (codes/capri/DACT_TO_PACT.csv, new). At 2030: CAPRI's reference PRME at all 108 Norwegian unit x
  production activity cells (test_norway.py). The output payments (DPNOR6, DPNOR7) pay nothing in CAPRI's simulation
  year (policy.gms l. 97 reads the yields at the year's column, empty in CAPMOD): a CAPRI bug, kept as CAPRI computes it by the project lead's decision (K144). Not yet used
  by the model (step 2 of P2: the baseline premiums from the ports).
- Fixed K143: a regional premium factor on animals compounded at every solve of a regional model (the solve did not
  restore livestock_premium_coef). With the premium response the mini-EU Farm-to-Fork run diverged on it; earlier,
  tools/run/run_vcs_2030.py's coupled-support experiment overstated the animals' response (to be redone).
- The model's baseline premiums are still CAPRI's 2030 reference PRME (capri_cap_premium_2030.csv). Replacing them
  by the ports at the trend levels (step 2): CAPRI's aggregates DCOW, BULF, HEIF carry their members' total premium
  over a level that moves with the herd, so a per-stall premium from the ports is possible without CAPRI's results;
  open, because the ports do not cover the UK, the Western Balkans and Turkey (claude/p2_integration_design.md).
- Tests: capri_mod/tests/test_mtr.py, test_premiums.py, test_premium_response.py, test_norway.py.
- Tests: capri_mod/tests/test_premium_cut.py.

## 13 November 2026 — CAPRI's endogenous entitlement limit (K136)

- **Ported** policy/def_endCut.gms with supply_model.gms's sumEntl_ and overShotEntl_: in each region whose member
  state has a ceiling of a cut scheme, a hectare of crops beyond the trend area loses the area payments per ha (one
  overshoot column at the member state's cut, one row; setting `supply.entitlement_limit`, CAPRI's default on). Left
  out of the calibration, as in CAPRI's PMP terms.
- **The 2030 ceilings** are computed by capri_mod/supply/entitlements.py from CAPRI's CAP 2014-2020 tables
  (tools/build/build_cap14_entitlements.py: Annex II, the shares, the transfers, the coupled ceilings, the trend
  levels; capri_data/2017/policy/cap14_*.csv), as CAPRI's chain does at run time. They equal the 2030 reference's
  CEILVAL for all 27 member states and 6 schemes.
- **Four-region Green Deal check:** the row binds with the dual at CAPRI's cut in IR020000 (186.55 EUR/ha), NL120000
  (272.64) and PL340000 (139.77).
- The region's result has `entitlements` (cut, limit, eligible area, overshoot, premium lost, dual); the run's pickle
  too.
- New known issues: K138 (NECR is not a model activity), K139 (PL340000 converts all its forest to farmland in the Green
  Deal). KNOWN_ISSUES' index counts corrected (24 open, 114 resolved).
- Tests: test_cap14_ceilings_follow_capris_chain, test_entitlement_limit_in_the_2030_regional_model.
## 13 November 2026 — the results browser: Farm-to-Fork against JRC121368 in the same tab

- The "Green Deal vs CAPRI" tab is now "Scenarios vs CAPRI", with a choice of comparison: the Green Deal 2030 run
  against CAPRI's own step (as before), or a Farm-to-Fork 2030 run against the figures JRC121368 published from CAPRI
  (the F2F and BDS targets and CAP 2014-2020 scenario): EU27 bars of herds and production, prices and the environment,
  the gaps, a table with each figure's source and a CSV. JRC121368 has no member-state figures, so that comparison is
  EU27 only.
- **JRC121368's figures are data now**: capri_data/validation/farm_to_fork_2030/jrc121368_eu27.csv, each with its
  table, page or text, kept by hand. tools/check/compare_runs.py read them from its own code until now, rounded to
  half points and without sources. Checked against the report (the uploaded EUR 30317 EN): the table and text figures
  as written (cereal price 8.2 instead of 8, beef price 24.1 instead of 24); the others measured on Figures 5 and 7
  (the same charts' table-backed bars measure within 0.1-0.2 points of their tables). Changed by 0.3 points or more:
  milk price 1.5 -> 1.1, beef animals -18 -> -17.7, poultry heads -16.5 -> -16.2. The Farm-to-Fork mean gap reported
  from earlier runs was computed with the old figures.
- compare_runs.indicators: NaN for an indicator whose block the run does not hold, instead of an error.
- Test: test_the_farm_to_fork_comparison_reads_jrc121368_with_its_sources.

## 13 November 2026 — the results browser: a Green Deal vs CAPRI tab

- capri_gradio: a "Green Deal vs CAPRI" tab sets a stored Green Deal 2030 run beside CAPRI's own 2030 Green Deal step
  (the project lead's run against its reference): % changes of the activity levels and the N balance items (EU27
  and per member state), of the EU producer prices and the EU crop yields; one activity's regional changes as two maps on a shared colour scale
  and a scatter of the model's against CAPRI's, with the correlation; tables and a CSV.
- tools/build/extract_capri_gd_pair.py also keeps the crop yields at every level and CAPRI's N balance items (NITF:
  MINFER, EXCRET, BIOFIX, ATMOSD, EXPPRD, SURTOT and the loss items); capri_gd_effect.csv.xz rebuilt (79,802 rows).
- Test: test_the_green_deal_tab_compares_the_run_with_capris_step.

## 13 November 2026 — the idled histosols in the reported land (K137)

- The environmental table's arable land, grassland and UAA include the histosols the regional model idles, as CAPRI's
  land types and UAAR do (dataOut's GRAS includes IHISGR, ARAC IHISCR). Before, the Green Deal's surplus per ha computed
  from the table looked short of its -30% in 28 manure-heavy regions while the N-surplus row met it exactly; the EU UAA
  of the Green Deal 2030 run grows +3.4% with the idled histosols against +2.3% as reported before (CAPRI +1.3%).
- Test: test_emission_tax_in_supply_follows_capri checks the reported grassland of IR010000's idled histosols.

## 13 November 2026 — the Green Deal targets through CAPRI's geo_to_ms maps (K135)

- The landscape and organic targets reach a region as in CAPRI: the sum over the Eurostat codes that geo_to_ms_landscape
  and geo_to_ms map to its member state (new capri_data/scenarios/greendeal_group/greendeal_geo_to_ms.csv, built by
  build_greendeal_targets.py from CAPRI's GMS files). Neither set maps LU or PT: Luxembourg takes Belgium's targets,
  Portugal and the regions outside the EU have none, and a code's empty cell gives 0. Before, the targets were looked up
  by the region's country (Portugal 3.08 landscape and 19.2 organic points; Luxembourg its own values; Ireland's permanent
  crops and Malta's grassland the UAA target).
- Test: test_green_deal_targets_follow_capris_geo_to_ms_maps.

## 13 November 2026 — the activity bounds as CAPRI's: set-aside, fallow, per technology (K132-K134)

- The voluntary set-aside takes CAPRI's 1e-6 .. 1e5 (1000 ha) bounds only where the data have a VSET level above 1e-6
  (set_supply_bounds.gms l. 42-43, `RegionalSupplyModel.VSET_DATA_MIN`); without one it takes the absent rule. Before,
  VSET was exempt everywhere and grew from zero in the regions whose CAPRI 2030 data have fallow only (PL, CZ, RO, SK,
  CY, MT): 1.2 Mha in the Green Deal 2030 run.
- With a landscape floor the fallow may take half the UAA per technology (set_supply_bounds.gms l. 159-160): without
  it RO010000 was infeasible under the Green Deal's 8% target once VSET followed CAPRI's rule.
- The activity bounds are the sums of CAPRI's per-technology bounds (K134): crops with T1 and T2 (half the level each)
  may reach max(10 x level, level + 200); the number of technologies is a new column of
  capri_data/codes/model_activity_classes.csv, checked by build_code_lists against sim_ini_21730's p_technFact.
- Tests: test_vset_bounds_only_where_capri_data_have_set_aside, test_fallow_takes_half_the_uaa_per_technology_under_the_landscape_floor,
  test_activity_bounds_sum_capris_per_technology_bounds.
## 13 November 2026 — CAPTRD-MOD: the NUTS 2 bounds, solve and rem_tiny; CONOPT's phase 1; the tie-break

- **Stage 3 completed for one year.** `estimate_nuts2.py` gains the bounds (fix_est.gms per region, then
  estimate_nuts2.gms l. 92-402), the solve with est_nuts2_grid.gms's retries (`captrd.nuts2_max_tries`, 75) and
  rem_tiny.
  - Ireland and Austria 2030: the bounds equal CAPTRD's stored ones, and 100% of positions are within 2% of its step3.
  - SK and FR 2030: 98.8-100% (test_captrd_estimate_nuts2.py).
- **Fixed:** comi_bounds.gms l. 278's yearly 0.25% growth of the previous milk yield is the member state's only
  (`$ sameas(Rest, MS)`); the port applied it to the regions too.
- **The infeasible point as CONOPT finds it** (`captrd.nlp_infeasible_marginals = "slp"`, now the default): a
  sequential LP from the solve's start, with the marginals at a simplex vertex. 2030 member states: 94.6% of positions
  within 2% of CAPTRD's step3, against 92.5%, and none worse (DE 87.9% to 98.3%, ES 86.4% to 95.4%, FR 84.5% to
  91.3%).
- **The tie-break** (`captrd.nlp_tie_break`): after a feasible member-state solve, the positions outside the objective
  are moved to the optimum nearest the start, as CONOPT leaves them. Denmark's olive oil trade goes from 5e8 to 1.11
  (CAPTRD 1.11), with the objective unchanged.
- Registered in DEPARTURES_FROM_CAPRI.md (the solver section) and CAPTRD_MOD.md §12.8-12.9.

## 12 November 2026 — CAPTRD-MOD stage 3: the NUTS 2 estimation's equations

- New capri_mod/pipeline/captrd/estimate_nuts2.py: m_trendNT2's equations for the regions of one member state under its
  fixed result (the nine blocks shared with m_trendMS, REQS_ with the member state's feed contents; MSGROF_, MSLEVL_,
  MSLANDUSE_, MSFEEDI_, MSlosfFoddo_, MSindmMaif_, EFED_) and SSQS_ with the regional weights. At CAPTRD's stored step3
  of Ireland's two regions in 2030 all 448 equations hold within 1e-3 (test_captrd_estimate_nuts2.py). Next: the
  bounds of estimate_nuts2.gms, the solve, rem_tiny.

## 12 November 2026 — CAPTRD-MOD stage 2e: positions outside the model held; the widening's path

- Fixed: a position referenced only in a term whose condition is off is in no equation and not in the objective (GAMS
  does not generate it); the port made it an NLP variable and IPOPT pushed it into its open box (about 40 per member
  state at 1e5: GROF of the dairy products, MAPR of the crops). It is now held at its start; clean_tiny returns the
  levels CAPTRD stores (estP: observations or a support).
- Found: the widening's path moves the result by several points (Denmark's share within 2% of step3: 94.3% before the
  fix, 84.2% after, on the port's bounds); on CAPTRD's own final bounds 95.4% (0.5%: 88.1%), which the test now checks.
- Trade positions free of the objective at the middle of their box (Denmark's olive oil imports and exports 5e8
  against CAPTRD's 1.1), harmful for the EU's gross trade built from the members': IPOPT's warm start (tested: France's
  share within 2% of step3 31.6% against 84.5%) and a proximity term not adopted; decided by the project lead: the solve
  kept as it is, the free trade positions dealt with in stage 4 (estimate_eu_trade.gms).

## 12 November 2026 — CAPTRD-MOD stage 2e: Solve2 against Step3; clean_tiny and the step3 copies

- Solve2 against CAPTRD's Step3 (DK, AT, FR 2030): on CAPTRD's own final bounds the port is feasible at the first solve
  and reaches the same optimum; apart from the fossil fuels its objective is at or below Step3's. The gap reported
  earlier (1.2-1.9 times Step3's) is the fossil fuels' HCOM, which the estimation sets to zero (MBAL_ with no supply
  term, in CAPTRD's Solve1 too) and copy_labour_biofuel_on_presult.gms then overwrites with the Expert supports.
- New: clean_tiny.gms (capri_mod/pipeline/captrd/clean_tiny.py) and copy_labour_biofuel_on_presult.gms
  (step3_copies.py); estimate_nlp.solve(widen=False) for clean_tiny's single solve; the sets ColsTiny, RowsTiny,
  ColsTinyFodd, FODF, FEDACT_TO_FODDI (build_captrd_sets.py). Against Step3 on the positions it holds, within 2%: DK
  94.3% (Solve2 alone 84.0%), AT 97.9% (89.6%), FR 87.3% (77.2%); the rest the solves' points in the objective's flat
  directions (trade, the young cattle's feed mix). Tests: test_captrd_estimate_nlp.py (DK, extended),
  test_captrd_step3_copies.py.

## 12 November 2026 — the market alone against CAPRI's Green Deal market

- New check tools/check/check_market_gd.py with its data capri_data/validation/greendeal_2030/capri_gd_market_2030.csv.xz
  (tools/build/extract_capri_gd_market.py, from the two Green Deal result files): CAPRI's last market solve of a
  converged run, with CAPRI's own supply-model results as the supply side (member states' production and raw milk
  delivered, feed bulk indices, the prices the supply models saw). Control (every input at the reference): all 2,610
  prices back to CAPRI's within 5.4e-6. Green Deal: EU price changes within 0.31 points on average (90th percentile
  1.05, correlation 0.990); cereals, oilseeds, meats and eggs within about 0.4, beef -0.6; the other producing regions
  0.17 on average. Open: the dairy products (KNOWN_ISSUES K131). The market's equations and parameters reproduce
  CAPRI's response to the Green Deal supply shock; the gaps of the model's own Green Deal run are then mainly on the
  supply side and in the coupling. The solve method (G3) is not tested by it.
- MarketModule.supply_rows_by_member_state and capri_base_supply_rows: the EU's supply one row per member state, as a
  run passes it. tools/check/check_market_base.py and three tests (test_market_nk, test_welfare,
  test_market_module_reproduces_its_own_prices) passed the two EU blocks' totals as rows, which gave the dairy block
  no member state's milk; with member-state rows the base check's prices (9.4e-8) and flows (5.3e-7) are CAPRI's in
  every region, Norway's dairy included (before up to 17% and 2x); K109's production gaps remain. The dairy block now
  stops on a supply row named after an EU block.

## 12 November 2026 — CAPTRD-MOD stage 2e: the equations of the member states' estimation

`capri_mod/pipeline/captrd/estimate_ms.py` holds the equations of CAPTRD's NLP m_trendMS (captrd/equations.gms, the 39
blocks of its model statement) and its objective SSQS_, with GAMS's domain conditions, for one member state and
ex-ante year; the same code gives the residuals at a point or, with symbolic variables, the NLP's constraints.
Evaluated at CAPTRD's own step2 (Solve1's result) of all 35 countries in 2018-2050, the 229,231 checkable equations
hold within 1e-3 (`test_captrd_estimate_ms.py`: Denmark in the fast suite, six more countries in the slow one).

- The stored step2 is the estimation's after CAPTRD's reporting: the animal requirements are stored as absolute
  amounts (captrd.gms l. 1205-1218; in the estimation they are relative to the requirement function), DOMM is
  re-summed over all domestic uses (the estimation's is DEMD, aggreg_and_report.gms l. 293-294). Both are undone
  before the check (`from_stored`). Left out: equations whose terms the reporting overwrites (INHA of the product
  groups, HFCS) or that hold free variables CAPTRD does not store (STCM of the young animals, LOSF of the milks, the
  weights of activities without data).
- New inputs: CAPRI's sets arbAct, SECOD, RESIMP, RESIMP_T_O, MLKSECO, MLKO, O_TO_YANI and CAPTRD's ROWS_LAB, MLKCNT,
  LO_TO_HI, SplitActsLo, BULF (`build_captrd_sets.py`); p_carcassShare, p_startWgt (CAPRI's constants of
  feed/feed_decl.gms) and p_NCNC_CONT as in sim_ini_21730 (`tools/build/build_captrd_estimation_params.py`, from a
  kept extract). The fill and fibre feed contents and the empty days, which CAPTRD's stored results do not hold, come
  from the port's own data preparation.
- The bounds (fix_est.gms with comi_bounds.gms and biofuel_bounds.gms, and estimate_ms.gms's own;
  `capri_mod/pipeline/captrd/estimate_bounds.py`): with Solve2's supports, CAPTRD's results of the year and the
  port's prepared data, 43,874 of 47,172 bounds of Denmark, Austria, France, Poland and Spain in 2020, 2030 and 2050
  equal the ones CAPTRD stores (`test_captrd_estimate_bounds.py`, slow suite). The rest: CAPTRD stores the bounds after
  widening them for infeasible solves (estimate_ms.gms l. 222-420), not yet ported (foodSh, processing yields,
  calories, a few trade rows), and the food intake INHA with HCOM, open.
- Found: CAPTRD's stored supports, wVarErr and bounds are those of its last solve (Solve2), and Step3 is the result of
  a further cleaning solve (clean_tiny.gms), so neither step2 nor step3 can be reproduced from the stored inputs
  alone; fix_est.gms l. 810 raises 1.02 to the year, in effect no upper bound on artificial land (kept as coded).
- The food intake's bounds (INHA, fix_est.gms l. 269-279) as GAMS reads them: the second term's `$` conditions only
  its exponent, so where BAST exists the bounds are BAST x 0.98^n + BASM and BAST x 1.02^n + BASM, not a choice
  between BAST and BASM as the code's layout suggests (CAPRI-ERROR, kept as coded). With it 45,983 of the 47,172
  bounds equal CAPTRD's; the rest are mostly bounds CAPTRD widened in its infeasible solves.
- In progress: the solve with CAPTRD's widening of infeasible solves (estimate_ms.gms l. 222-436;
  `capri_mod/pipeline/captrd/estimate_nlp.py`, IPOPT in place of CONOPT, settings `captrd.nlp_*`). Denmark 2030's
  Solve2 on the port's bounds is infeasible at first, as CAPTRD's evidently was, and feasible after about 16 tries;
  the widened bounds equal CAPTRD's stored ones on 1,610 of 1,625 lower and 1,582 of 1,625 upper bounds
  (`test_captrd_estimate_nlp.py`, slow suite). Departure: CONOPT's active set has no IPOPT counterpart, so a bound
  counts as binding within a tolerance (`captrd.nlp_at_bound_tol`, `nlp_marginal_tol`). Open: the solution against
  CAPTRD's Step3 (about 36% of the positions within 0.5%; Step3 is a further cleaning solve's result).
- Set iteration in the estimation's code no longer depends on Python's string hashing (sorted sets), so two runs give
  the same widening path.
- The widening closer to estimate_ms.gms l. 252-353: STCM is opened with the other positions (l. 276, 321); the zero
  floor of the positions with a positive base year also reaches positions without a lower bound (GAMS's MAX(0, -inf));
  after 25 tries the binding lower bounds of OIND's and OCRO's levels go to zero where they have no production
  (l. 330-346); between tries the levels stay at the last solve's, those with data go back to estP (l. 349-353); the
  try counts of biofuel_bounds.gms (below 30) and of the OIND/OCRO rule are nRepeatedSolves before its increment.
  On Denmark 2030 the widened bounds change by one position (a scratch run with the same inputs: 13 lower and
  41 upper bounds differ from CAPTRD's, against 12 and 41). The remaining gap is the solver's: at the first general
  widening (try 7) IPOPT's infeasible point lies at 57 lower and 52 upper bounds with multipliers, the food intake's
  (INHA) lower bounds and the food shares' (foodSh) upper bounds together, coupled by HCOM_ (INHA x population =
  (HCOM + LOSF) x foodSh); CAPTRD opened INHA's lower bounds only, as an active-set solver puts the marginal of such a
  degenerate pair on one of the two.
- Solve1 checked against CAPTRD's step2 (`test_denmark_2030_solve1_objective_equals_captrds`, slow suite): with CAPTRD's
  support1, the port's bounds on it and Solve1's wVarErr, the port's optimum for Denmark 2030 is 0.5127 against 0.5138
  for CAPTRD's step2 under the same objective (feasible after 17 tries); 65% of the positions lie within 0.5% of
  step2, 84% within 2%, the rest mostly trade positions and other directions the objective leaves nearly free. CAPTRD
  stores Solve2's wVarErr only: Solve1's is rebuilt from the 2d chain's expert positions (define_stats_and_supports.gms
  l. 646-663) and, where stage 2f adds a trust level, from the trend's error variance (l. 327-329, inverted from the
  stored wVar and wR2, l. 177-179). With the stored wVarErr step2 would score 2.27 against 0.23: stage 2f puts
  FEDM.OCER, FEDM.MOLA and INDM.OCER at DG AGRI's values, about a hundredth of support1, with standard errors near
  0.2 where Solve1's are near 156.
- The widening's marginals as CONOPT reports an infeasible model (setting `captrd.nlp_infeasible_marginals`, "phase1",
  the new default): after an infeasible IPOPT solve, the least sum of the equations' violations within the bounds is
  solved, and its point and marginals mark the bounds to open; IPOPT's own infeasible stop ("ipopt", the behaviour
  before) also carries the objective's pull on the bounds. Denmark 2030's Solve2: 12 of the 3,250 widened bounds differ
  from CAPTRD's (54 before), feasible after 26 tries (15 before); Austria 2030's Solve1 reaches CAPTRD's objective,
  1,084.8 against 1,092.9 (787.6 before, from INHA, foodSh and HCOM bounds CAPTRD did not open: with "phase1" its
  INHA.BARL lower and foodSh.BARL upper bounds are CAPTRD's); Denmark 2030's Solve1 0.51391 against 0.51385. The
  widening path turns on near-ties: two of four runs of the Solve2 test on the same code gave 25 differing lower
  bounds instead of 7 (run-to-run variation not yet traced), so the test allows 2%. Solve1
  of Denmark 2050 and France 2030 (with "ipopt"): 0.1398 against 0.1406 and 0.01187 against 0.01190. Open: Poland and
  Spain 2030, whose objective is dominated by the milk losses LOSF.COMI (a support near 1 with a small variance,
  comi_bounds.gms holding it near 700), whose bounds open by 0.995^n with the try count n, and Denmark 2020
  (HCOM.BARL), not yet rerun with "phase1".
- The phase-1 solve keeps close to the infeasible solve's point (setting `captrd.nlp_phase1_proximity`, 1e-6 x the
  squared scaled distance): without anything in its objective on the positions, the interior-point solve drifted the
  free ones to the middle of their bounds (Spain 2030's Solve1 up to 6e7, its final SSQ 1.9e7 against CAPTRD's 821),
  where CONOPT's phase 1 moves from the given point. Solve1 with it: Spain 2030 542.8 against CAPTRD's 821.4, Austria
  2030 1,086.7 against 1,092.9; Denmark 2020 (phase 1 before the proximity term) 1.4647 against 1.4635. Denmark
  2030's Solve2: 7 lower and 4 upper bounds of 1,625 differ from CAPTRD's (17 tries). Poland 2030 open (2.85e6
  against 2.21e6, phase 1 before the proximity term; the milk losses' bounds).
- The run-to-run variation traced: CAPTRD's data preparation (prepare.py, requirements.py) summed over Python sets,
  in hash order, so each process's prepared data differed in the last bits (1,025 of Denmark's 80,030 values, at most
  6e-15 relative: the product groups, DOMM, UAAR, LU and the requirement functions), and the estimation's widening,
  which turns on near-ties, took different paths from them. The sums now run over sorted members: two preparations of
  Denmark in separate processes are bit-identical. Denmark 2030's Solve2 on it: 16 tries, 8 lower and 10 upper of the
  1,625 bounds differ from CAPTRD's stored ones (the test allows 2%).
- Poland 2030's Solve1: comi_bounds.gms sets LOSF.COMI's bounds again at every try and release_comi_yields.gms opens
  them by 0.995^n at try n, so the final bound records the try: CAPTRD's (749.07 x 0.995^25) says its Solve1 of Poland
  2030 took at least 26 tries, where the port's (x 0.995^15, IPOPT's marginals) last opened it at try 15. The
  objective, dominated by LOSF.COMI (a support of 1.2 with a small variance against a bound near 700), follows the try
  count; a footprint of CONOPT's path the port does not reproduce.
- FIX-7 implemented (the project lead, 12 November 2026): ARTIF's upper bound (fix_est.gms l. 810) has a misplaced
  parenthesis, 1.02**(OrdT(ExAnte)) - OrdT("BAS") for 1.02**(OrdT(ExAnte) - OrdT("BAS")); capri-mod fixes the parenthesis
  (setting `captrd.artif_upper_bound_as_coded`, false; the parity tests against CAPTRD's stored bounds set true). The
  statement's max with the previous upper bound, CAPTRD's standard 1e9 (estimate_ms.gms l. 56), is kept as coded, so
  where that is 1e9 the bound stays 1e9 (about 1e20 as coded): the fix changes the bound's value, not whether it binds;
  in CAPTRD's stored results ARTIF never grows faster than 2% a year.
- An IPOPT solver error (insufficient memory, an internal error or exception) now stops the estimation instead of being
  taken for an infeasible model and widened (CAPTRD aborts on a solver error, estimate_ms.gms l. 230, 243).

## 12 November 2026 — manure pools: CAPRI's autarky buffers (p_mTradeAddCost)

The pool market now adds CAPRI's autarky buffer to the trade cost of every link unused at the calibration point
(manuremarket/declare_manure_market.gms l. 396-436): (buffer_k + buffer_l) / 2, CAPRI's 10 EUR per t, and in the
Green Deal group 50,000 EUR per t for its isolated pools (UK, MT, NO, the Western Balkans, TUR, CY), which closes
them. The links CAPRI's calibration uses are taken from p_priorMTrade, from the pools that export to those that import
(at the 2030 calibration point BL, DE and NL to FR). The builder `build_manure_pool_market.py` adds each region's base
net export and its buffers (`manure_pool_market_2030.csv`); setting `outer_loop.manure_pool_autarky_tol`.

- Full-EU Green Deal 2030: converged in 21 iterations (19 without the buffers), the worst pool's gap falling at every
  step; the equilibrium within 0.4 points of the run without them (beef price +13.4% against +13.3, GHG total -13.7%
  against -13.6, fertiliser N2O -33.0% against -32.6). Malta's N exports, 96 t without the buffers, are zero.
- CAPRI's slope as coded against its documented elasticity (four countries, Green Deal 2030): as coded
  (`manure_pool_es_slope = "capri_code"`, the default) 14 iterations; as documented ("capri_doc", a slope 1000 times
  smaller) not converged in 60 iterations, the pools' gap swinging between 23% and 300%.

## 12 November 2026 — the run log's solver level, as CAPRI's GUI shows a run

- run.verbosity = "solver" (new level, between detailed and debug): each solve as CAPRI's GUI shows GAMS's output while
  a task runs (gui2014.pdf, "Interaction with GAMS": GAMS's log piped into the GUI's window, its title lines into the
  title bar). Per regional supply model and solve: "Generating NLP model supply <region> (<warm/cold> start): <n>
  variables, <m> constraints", IPOPT's own iteration log (run.solver_log_print_level, IPOPT's file print level, 5) and
  its status, iterations and time, written in region order once the supply side has solved (the regions solve in
  parallel processes; each process's solvers write to their own temporary file, read back with the result); per
  market solve each iteration's largest relative residual, product, region, quota move and damping (fixed point) or
  evaluations (Newton-Krylov); per manure pool market its QP's size and Clarabel's status. The logs are not kept with
  the results. Output only: the results do not depend on the level.
- The Gradio app's Run tab: the same choice of log level (capri, detailed, solver), the run's log in a window (its last
  400 lines), the last title line above it, and the step report's line per iteration (the app's former iteration pane
  matched a title format no longer written).

## 12 November 2026 — the raw dataset without version tags

- tools/pipeline/capri_raw_manifest.json no longer names a tag per file (the project lead's choice, 12 November 2026):
  the tags v2026.11.10, v2026.11.11 and v2026.11.11.1 no longer resolved on Hugging Face (the repository's history is
  intact). Each file stays pinned by its SHA-256; the manifest names the dataset commit the files are at ("revision")
  and keeps the uploads' notes as a dated history. make_raw_manifest.py and publish_raw_batch.py take --date (and record
  the commit) instead of --version; the dataset card says the same. The tag v2026.11.11.2 still exists on the dataset.

## 12 November 2026 — manure pools: CAPRI's pool market (m_mPoolMarket) ported and the default (DEP-17)

- outer_loop.manure_pool_form = "capri" (new, the default): CAPRI's manure pool market (manuremarket/
  declare_manure_market.gms l. 99-204, simu_manure_market.gms l. 34-89) per nutrient, capri_mod/coupling/manure.py
  `_clear_pool_capri`: each region's linear excess supply refitted at its manure value and net trade of the last solve,
  CAPRI's slope p_mPoolSupSlope, the regional NLP's trade costs, the pools' trade costs; a convex QP (Clarabel). The
  former form stays as "schedules". outer_loop.manure_pool_price_update = "capri" again (CAPRI's averaging; "damped"
  11-12 November 2026).
- The region's manure value (CAPRI's PSHW, ManureNPK_.M) is recorded with each regional NLP solve
  (capri_regional_nlp.py `manure_values`, res.manure_value: the multiplier of the fertilisation block's EXCR pool row).
  At the start of the Green Deal run it is CAPRI's calibration dual in the model's 2017 money: P and K 0.783 of CAPRI's
  (the deflator 1.2772), N 0.78-0.94.
- New input capri_data/baselines/capri_greendeal_ref/1730/environment/manure_pool_market_2030.csv (250 CAPRI regions x
  MANN, MANP, MANK) from CAPRI's priFertDist_<MS>1730defaulta.gdx (the raw dataset v2026.11.11.2), tools/build/
  build_manure_pool_market.py, with its kept extract capri_data/sources/raw/capri/results/fert/manure_pool_inputs_2030.parquet;
  four units added to the model's catalogue (codes/model_units.csv).
- Units, from CAPRI's code and its listing: the supply model's manure trade is in kt (as the model's, in t, with the
  same cost slope); CAPRI's pool model takes its slope from the supply in t with the trade in kt, so its regional excess
  supply responds 1000 times more than the elasticity 0.01 written. outer_loop.manure_pool_es_slope = "capri_code"
  (CAPRI's numbers, the project lead's choice) or "capri_doc". One region-nutrient has a negative slope (NL410000 MANN,
  dual -824 EUR per t); the problem stays convex there (its trade cost slopes outweigh it), checked at every solve.
- Checks, Green Deal 2030 (greendeal_lnds8_org18_pest20_mine13crp_surp30), CAPRI's averaging: Austria, Ireland, Spain,
  Slovakia 14 iterations (the pool gap falling at every step; "schedules" with CAPRI's averaging 19, oscillating;
  "schedules" damped 8), the indicators within 0.1 point of the damped run's; full EU 19 iterations ("schedules"
  damped 16; "schedules" with CAPRI's averaging not converged after 36), prices within 0.1 point of the damped run's
  (beef +13.3% against +13.4, milk +7.9 against +8.0), GHG total -13.6% against -13.8, fertiliser N2O -32.6 against
  -33.0.
- Remaining differences (DEP-17, narrowed): the trade cleared as deviations from CAPRI's base trade (no calibration
  wedges, no fixed third-country exports in the balance), the cost constants from the regions' reduced costs, exports
  at most the manure produced, CAPRI's autarky buffers (p_mTradeAddCost) not ported.
- MODEL_CONTENT_PLAN §13 brought up to date (it was of 4 November).

## 11 November 2026 — manure pools: the damped price step again; the Green Deal against CAPRI's own run

- outer_loop.manure_pool_price_update = "damped" again (the project lead's choice of 11 November 2026, until CAPRI's
  pool market m_mPoolMarket is ported; DEP-17). CAPRI's averaging of the pools' last clearing prices, written for
  CAPRI's pool market, kept the regional crop and feed mixes swinging on capri-mod's pool market (cleared on the
  regions' exact trade schedules): the full-EU Green Deal 2030 had not converged after 36 iterations (2 hours; largest
  change between iterations 0.3-3.9%, Austria's and Ireland's cereals and feed, Spain's maize); with the damped step it
  converges in 16 iterations, 52 minutes. Austria, Ireland, Spain and Slovakia alone: 19 iterations ("capri"), 8
  ("damped"), 6 without manure trade; the same four countries on the code before the switch of the 2030 base point
  (7e15416) follow the same path as today's, so that switch is not the cause.
- Full-EU Green Deal 2030 (greendeal_lnds8_org18_pest20_mine13crp_surp30) against CAPRI star 3.0's own run of the same
  scenario (capri_gd_effect.csv.xz): activity changes' mean gap 7.0 points, same sign 83%; producer prices' mean gap 3.8
  points, the model's changes 0.63 of CAPRI's (median): milk +8.0% against +11.2%, beef +13.4 against +20.1, pork +7.9
  against +12.9, soft wheat +5.5 against +8.9; fattening pigs -6.1% against -9.2, broilers -5.9 against -8.1;
  voluntary set-aside +164% against +80, fallow +66 against +91; histosols idled 1,647 against 1,819 thousand ha.
  The supply cuts are smaller than CAPRI's and the prices rise less: the regional supply models, not the market.
- Mini-EU Farm-to-Fork (no manure trade) unchanged.

## 11 November 2026 — correction: CAPRI's calibration point is the reference run's

- The notes that called res_2_1730greendeal_refpol_endotech_all_ini CAPRI's 2030 calibration run, from which the Green
  Deal baseline is simulated, were wrong. CAPMOD's calibration point (sim_ini_21730, DATA "Y" and "TRD") equals the
  reference run's levels (res_2_1730greendeal_refdefaulta) in all 74 member-state positions checked, while the ini run
  differs (e.g. Ireland's potatoes 3.5 against 8.3 thousand ha, France's voluntary set-aside 358.5 against 431.7):
  refpol_endotech_all_ini is a scenario run from that point. The model's 2030 base point since 10 November is
  therefore CAPRI's calibration point, with CAPRI's PMP terms of the same calibration (no departure). Corrected:
  tools/lib/paths.py, docs/BASELINE_REPRODUCTION.md.

## 11 November 2026 — CAPTRD-MOD stage 2f: DG AGRI's supports after the first estimation

- capri_mod/pipeline/captrd/eu_supports.py: define_eu_supports.gms for one ex-ante year (between Solve1 and Solve2):
  DGAgri1 extrapolated beyond %lst_dgagri% by CAPRI's logistic from Step3, the EU parts' DGAgri1 spread over their
  members by Step2, the long-run merge, UAAR's bounds, adjust_to_biof_supports.gms on DGAgri1, the supports from DGAgri1
  where there is no expert support, the implied NTRD, DDGS, IMPT and EXPT, the areas scaled to UAAR, the young animals,
  DG AGRI's trust levels, the deletions, wVarErr. CAPRI's constants with their 04_code_data_status rows.
- test_captrd_eu_supports.py on CAPTRD's stored Solve1 results (step2) and the earlier years' Solve2 results (step3):
  of the member states' positions in 2020-2070, support 434,701 of 455,713 equal, TrustLevl 107,619 of 107,958,
  wVarErr 105,922 of 107,647 (where a trust level is set), DGAgri1 26,017 of 28,151; the rest rewritten after this
  stage, inherited from stage 2c's EU parts (DGAgri1 of the cereals' and rape oil's INDM, FEDM, PRCM, DOMM differ there
  already, from p_data that CAPTRD's stored P_Data no longer holds), the fossil fuel prices open since support1, and 406
  support positions open (listed in the test). The 72 trust levels of NO000000 and TUR that stage 2d left open are
  equal.
- Found: CAPTRD's stored Step2 and Step3 hold the reporting's DOMM (the sum of the domestic use positions; the
  estimation's is DEMD, aggreg_and_report.gms l. 293-294) and the reporting's product groups where the estimation had
  none; S_RowsEst1 and S_ColsEst1 have no LABT and no QUTS, QUTA, QUTB (captrd.gms l. 559, 946-948): eu_supports.est_sets.
  An explicit zero (EPS) Expert of NECR.LEVL carries a trust level in CAPTRD that the port, which keeps no zero records,
  does not (69 positions).

## 11 November 2026 — the data folder keeps the base years only: CAPRI's 2030 baseline in baselines/

- capri_data/2030 moved to capri_data/baselines/capri_greendeal_ref/1730 (first as 2017_2030, renamed the same day to
  CAPRI's %BAS%%SIM% naming, the project lead's choice) (the project lead: the data folder keeps
  only the base years; a baseline has its own place, named by its origin and its years, so that another, a Green Deal
  reference to 2040 for instance, goes beside it). Its module folders are unchanged; its five projection tables (CAPRI's
  2030 price ratios, premiums, livestock premium ratios, rations and fodder) are in trajectories/. Contents unchanged.
- The setting run.baseline (default capri_greendeal_ref) picks the baseline; capri_mod.data.inputs.year_dir locates a
  file of another year than the base year in it (the data adapters, the market's inputs and loaders.resolve_data_file),
  trajectories_dir the projection layer's tables; the builders write there (tools/lib/paths.py: data_year,
  BASELINE_DATA). capri_data/README.md rewritten (it still described shared/ and trajectories/); docs/dev/
  DATA_LAYOUT.md step (d).
- The raw dataset's manifest (tools/pipeline/capri_raw_manifest.json) without the five untrusted debug dumps removed
  from nuvolaTeam/capri-mod-raw (version v2026.11.11.1: 143 sources, 10,459 files, equal to the dataset's listing);
  runs/ ignored by git.
- Checks: validate_data 0 violations; the data the model loads (load_all_data, 62 tables) equal to before the move; the
  mini-EU Farm-to-Fork run equal to the run before the move (0 regional activity levels differing); the 52 builder runs
  that write the moved files reproduce all 121 of their files identically (reproduce_builders); the fast suite, 327 passed (with test_layers and
  test_base_year's mirror on the new layout, and tools/check/compare_capri_gd.py reading its table with exact floats,
  failing test_exact_io on dev since 10 November).

## 11 November 2026 — CAPTRD-MOD: CAPRI's GLOBIOM long-run conversion, switchable

- `capri_mod/pipeline/captrd/globiom.py` ports global/convert_globiom.gms (the GLOBIOM-EU branch) and
  global/create_longrun_info.gms: GLOBIOM-EU's projections mapped to CAPRI's regions (through FAO codes) and codes,
  sugar, DOMM, the world price, the change factors from B2000, the demand and trade shares, the base year's factors
  from CAPREG's time series, the global database (p_dataMarket) and the UN population; p_longRunInfoAll with
  Taiwan = China.
- Parity on GLOBIOM-EU's EUCLIMIT6 file (test_captrd_globiom.py): the same 452,241 records as CAPRI's
  p_longRunInfoAll (and as p_globiomInfo without Taiwan); all equal but 128 of the 2017 factors (population and
  Switzerland's DOMM), which come from the global database and population files, whose versions differ from that run's.
  The EUCLIMIT6 and Brightspace branches of convert_globiom.gms differ only in the input file and the scenario lines,
  so the Brightspace conversion (the reference run's selection, no CAPRI conversion of it in hand) runs the same code.
- Found: the prices (UVAP) come only from the GLOBIOM regions that produce (l. 1744 excludes the plain price sum); the
  EU aggregates take their FAO codes from fao_codes_new.gms l. 559, which CAPMOD's run skips.
- Setting `captrd.longrun_from_globiom` (default false: the long-run file as the reference run had it, without GLOBIOM
  long-run supports); `longrun_supports.info_source` picks the source.
- `tools/lib/gams_preproc.py` selects the GAMS branch of a set of control variables; `tools/lib/gams_sets.py` and
  the preprocessor take only column-1 dollar lines as compile-time commands (an indented $ is a condition; the
  builders that use gams_sets reproduce their files unchanged). `tools/build/build_captrd_globiom_sets.py` writes the
  conversion's sets (sets/globiom, 44_captrd_globiom.sql); `build_fao_agg_reference.py --parquet` also writes Parquet.

---

## 11 November 2026 — CAPTRD-MOD: %constBionergy% at CAPRI's default

- The setting `captrd.const_bioenergy` is now on, CAPRI's default (captrd.gms l. 94-97), by the project lead's
  decision. As in GAMS (biofuel_trends.gms l. 1299), biofuel_trends.py applies it only when the long-run selection
  (`captrd.longrun_scenario`) is globiom_eu_bright_s0_2023+REFERENCE+REFERENCE, the default selection: the EU28 member
  states' biofuel positions are then held at their 2020 values after 2020.
- The reference run results_1770 did not apply it, so a run with the defaults no longer reproduces its biofuel
  positions after 2020; the parity tests set it off explicitly, as before.

---

## 11 November 2026 — CAPTRD-MOD stage 2d: the supports as the first stage leaves them (support1)

- `capri_mod/pipeline/captrd/final_supports.py` ports the rest of define_stats_and_supports.gms up to support1
  (l. 589-675): adjust_to_biof_supports.gms per ex-ante year (with %use_KWS_supports% off), the overwrite of the
  supports by the Expert, the crop areas scaled to UAAR, adjust_trade_supports.gms (its oils block is off as coded),
  and the wVarErr formulas of the expert positions (not compared yet: stage 2f changes wVarErr).
- BIOF.SUGA's Expert is now deleted only for the member states with a biofuel expert support above 2e-13 (MSest, as
  in GAMS): this fixes the 6 tiny BIOF.SUGA positions that were wrongly put down to stage 2f.
- supports.py: DG AGRI's scaled prices as the member states' UVAG support (l. 355-356, `uvag_from_dgagri1`), and the
  DAYS/DAILY supports of activities with LEVL observations but none of their own (l. 290-293).
- Found in the stored results: CAPTRD's stored Step1 of DOMM is the reporting's sum of the domestic use positions
  (aggreg_and_report.gms l. 293-294); the estimation's DOMM is in DEMD. The tests now rebuild the trend supports from it
  (tests/captrd_pre_expert.py), and no longer let stored ex-ante supports fill positions the trend supports leave
  empty. This fixes CS000000's DOMM.COMI (4 positions before put down as "not stored").
- New sets: Oseeds, tradeEst, ShiftSugbPos, SED_TO_OIL, OIL_TO_CAK, BIO_PRCD (43_captrd_final.sql).
- Parity (test_captrd_expert_support.py):
  - Expert and TrustLevl: 39,495 of 39,567 member-state positions after 2018 equal; the other 72 are stage 2f's
    trust levels of NO000000 and TUR.
  - support1: 441,600 of 474,390 equal. 32,750 are rewritten after this stage (YILD, requirement rows, HFCS) or cannot
    be rebuilt from the stored Step1 (the product groups' prices and consumption). Open: 40 fossil fuel prices (UVAG of
    DISL and GASL of NO, EL, IR, UK, 2020-2040) that our DGAgri1 holds and CAPTRD's support1 does not.

---

## 11 November 2026 — CAPTRD-MOD stage 2d: the expert supports assembled

- `capri_mod/pipeline/captrd/expert_support.py` ports the end of captrd/expert_support.gms (l. 787-860) and the
  storage of the expert supports in define_stats_and_supports.gms (l. 485-500, 589-596 in part, 627-645):
  - the herd and level floor of the member states' animal activities (90% a year, or a linear decline to 20% by
    Lst_exAnte);
  - TOOU as an expert support with a low trust level where the output's price has expert information;
  - the stop where a position has both an Absolute and a PercentChange support;
  - Expert (Absolute, else (1 + PercentChange/100) x BASM), BIOF.SUGA deleted without MAPR.SUGA observations (only
    l. 175 of adjust_to_biof_supports.gms; its support adjustments are not ported yet), the member states' sugar
    beet trade = BAST, else BASM, and TrustLevl (COCO's, else the expert's, else 10).
- national_supports.py: MAPR.MILK added to the dairy positions it may rewrite (expertdairy_map, expert_support.gms
  l. 686).
- The tests of the dairy and national supports now read the supports from before the expert supports
  (tests/captrd_pre_expert.py); CAPTRD's stored support is the one the experts overwrote. This changes TUR's share
  of direct milk sales (HCOM/GROF), which is taken from the trend supports.
- Parity (test_captrd_expert_support.py, all ported sources chained in expert_support.gms's order): of the 39,567
  member-state positions after 2018, 39,485 equal CAPTRD's Expert and TrustLevl (39,495 after the next entry). The national supports: 7,282 of 7,410 changed positions equal (was 6,701 of 6,829).

---

## 11 November 2026 — CAPTRD-MOD stage 2d: the long-run supports

- `capri_mod/pipeline/captrd/longrun_supports.py` ports captrd/longrun_supports.gms with GlobiomAact and
  FixExogenFactGlobiom off:
  - the B2000 means;
  - the scenario's change factors, with the bright and cv50 corrections;
  - Longrun of the long-run years, interpolated, cleaned and scaled to BAST;
  - HCOM.SUGA per head;
  - the merge of the national PercentChange with Longrun from %phaseInYr% (Longrun1), and Longrun1 as Absolute where
    nothing else is given.

  The long-run selection is the new setting `captrd.longrun_scenario` (the reference run's
  globiom_eu_bright_s0_2023+REFERENCE+REFERENCE). Its records come from longrun_info_fac_defaulta.gdx as CSV
  (`tools/build/build_captrd_longrun.py`, 42_captrd_longrun.sql); none in the file in hand, as in the reference run.
- Parity (test_captrd_longrun_supports.py, after the national supports):
  - no Longrun or Longrun1 records, as in CAPTRD's results;
  - all 158,370 B2000 values equal CAPTRD's (now exported from results_1770.gdx with expertLo and expertUp);
  - the file changes only HCOM.SUGA, 315 Absolute supports, all equal to CAPTRD's Expert.

  The GLOBIOM merge itself is ported but not checked against CAPRI: the reference run had no long-run data.
- test_captrd_national_supports.py: the expert bounds of the national and agriprod supports equal CAPTRD's stored
  expertLo and expertUp (1,181 and 1,022 after 2018).
- Received: GLOBIOM-EU's raw Brightspace 2023 file (dat/global/globiom_eu_bright_s0_2023+REFERENCE+REFERENCE.gdx),
  the input of CAPRI's global/convert_globiom.gms for that scenario (not ported yet).

## 11 November 2026 — CAPTRD-MOD stage 2d: the population path; the reference run had no GLOBIOM long-run data

- `capri_mod/pipeline/captrd/macro.py` ports two pieces:
  - the population of the Aglink load's macro data p_aglinkMacro (baseline/load_aglink2023dgAgri.gms l. 905-1068):
    SSP2's 2000 population × Aglink's population growth (the EU countries' own, else the Aglink region's), SSP2's
    growth after %lst_dgagri%, linear between the SSP years, summed to the CAPRI regions, the base-year mean;
  - CAPTRD's INHA.LEVL p_data after BAST (captrd/longrun_supports.gms l. 368-389), with the UN-population fallback.

  Inputs as CSV (`tools/build/build_captrd_macro.py`, 41_captrd_macro.sql): aglink2023macro.xlsx,
  data_SSPV3_update.gdx, reg_mappings.xlsx, allpop.gdx. GDP and the Venezuela and Taiwan base values are not ported
  (CAPTRD does not read them).
- Parity (test_captrd_macro.py): all 350 values (35 regions; 2019 and the ex-ante years) equal CAPTRD's stored P_Data.
- Found: the reference run's long-run selection, globiom_eu_bright_s0_2023+REFERENCE+REFERENCE, is in none of the
  long-run files the project lead holds:
  - longrun_info_fac_defaulta.gdx;
  - GLOBIOM_EU_longrun_defaulta.gdx (EUCLIMIT6 50CV);
  - GLOBIOM_GL_longrun_defaulta.gdx (SSP2).

  CAPTRD's results_1770 hold no Longrun or Longrun1 records, while B2000, which the same file always writes, holds
  183,610. So the GLOBIOM long-run supports did not enter that baseline. Building the scenario needs
  dat/global/globiom_eu_bright_s0_2023+REFERENCE+REFERENCE.gdx (global/convert_globiom.gms l. 284, 471).

## 11 November 2026 — CAPTRD-MOD stage 2d: the national expert supports

- `capri_mod/pipeline/captrd/national_supports.py`: CAPTRD's national expert supports (captrd/national_supports.gms,
  with the reference run's switches: aglinkTightLink off, useAgriInfo on). It works on p_ExpertSupprt as the earlier
  sources leave it (Absolute, PercentChange, TrustLevl, expert bounds):
  - the dairy absolutes also as PercentChange;
  - the member states' NECP herds (dat/baseline/necp_expert.gms), interpolated as coco/time_avg.gms, the base mean;
  - the default national supports (trust 7.01, 6.01 for herds without disaggregate data);
  - the 31 country blocks with their bounds, CS000000's dairy-herd support floored;
  - the dairy supports of absDairyRunr back to Absolute after 2020.

  Inputs as CSV (`tools/build/build_captrd_national.py`, 40_captrd_national.sql). `tools/lib/gams_text.table_records`
  reads quoted labels with blanks ('Mature sheep').
- Parity (test_captrd_national_supports.py): the earlier ports are chained in expert_support.gms's order, on the
  supports before the expert supports (supports.py on CAPTRD's Step1: CAPTRD stores the support only after the expert
  supports overwrite it). Of the 6,829 positions the file changes after 2018, 6,701 are equal to CAPTRD's Expert and
  TrustLevl. The other 128:
  - NO's and TUR's trust levels, which define_EU_supports.gms sets again;
  - CS's DOMM.COMI, stored only as the reporting re-aggregate;
  - Luxembourg's dairy HERD, whose BASM is not stored.
- Found:
  - the block headed "HU" (l. 1097-1122) assigns Croatia's positions, kept as coded;
  - TUR's market supports get no trust level, because their condition needs expertdairy_map, which holds no POUM or
    SGMT (l. 1481-1484); kept as coded;
  - the PercentChange the file leaves are equal to CAPTRD's although longrun_supports.gms is not ported yet.

## 11 November 2026 — CAPTRD-MOD stage 2d: Eurostat's recent production; the CasADi wheel's SPRAL build

- `capri_mod/pipeline/captrd/agriprod_supports.py`: CAPTRD's short-run supports from Eurostat's recent production
  statistics (captrd/agriprod_supports.gms, dat/coco/Agri_Prod.gdx): the December survey series completed and derived
  (other cattle, fattening pigs, sheep and goats, Malta's 2017 milk, cow milk, milk yields), three-year means around
  2017 and 2018, change factors to 2018-2020, and for 2020 the target animal activities' herds and levels, the dairy
  yields and cow milk with trust 9.02 (3.02 up to 1), the fattening activities' bounds of days, daily growth and meat
  yields, the dairy herds' and cow milk's 1% bounds, and 2017/2016 set to BASM and p_data where a 2020 support exists.
  The PercentChange supports it deletes are returned as positions. Inputs as CSV
  (`tools/build/build_captrd_agriprod.py`, 39_captrd_agriprod.sql). Not ported: the blocks for 2019 and 2018, which
  run only when those years are ex-ante simulation years (not in the reference run); the module stops if they are.
- Parity (test_captrd_agriprod_supports.py): of 1,224 values of 2020, 1,150 equal to CAPTRD's results_1770 with
  their trust levels; the other 74 are later sources' (65 national_supports.gms's, its trust levels ending in .01 and
  its rules for Greece; 39 positions this file deletes for want of recent data that a later source fills, the two
  groups overlapping). The bounds are not in CAPTRD's stored results and are not compared.
- CasADi SPRAL/OpenMP wheel (from the project lead's Red Hat logs): SPRAL built with `make -j1` (its Makefile misses
  module dependencies: the parallel build stopped at 'spral_matrix_util.mod', then 'spral_ssids_contrib.mod'); the core
  build's own mockups pinned to v111 too (`-DBUILD_MOCKUPS_VERSION`: with WITH_MOCKUP_* the core clones them from
  master and compiles the WORHP plugin against that copy, so the earlier pin did not reach it); a changed patch is
  applied again by the script.

## 11 November 2026 — CAPTRD-MOD stage 2d: the biofuel trends; the CasADi wheel's mockups

- `capri_mod/pipeline/captrd/biofuel_trends.py`: CAPTRD's expert supports for the biofuel sector from PRIMES
  (biofuel/biofuel_trends.gms with the reference run's switches): PRIMES's results aggregated, gap-filled and
  interpolated; demand, production, trade, second generation and non-agricultural fuels as PRIMES's change on the 2015
  data; new energy crops (member states and NUTS 2, EPS kept as CAPTRD does); processing coefficients from Aglink's
  yields (the Aglink stage now keeps p_BFyld); feedstock use from base shares and p_potentialStocks; DDGS; fossil fuels,
  excise taxes, prices; trust levels. Inputs as CSV (`tools/build/build_captrd_biofuel.py`, 38_captrd_biofuel.sql).
- Parity (test_captrd_biofuel_trends.py): all 28,798 comparable values equal to CAPTRD's results_1770, trust levels
  as CAPTRD stores them, but for two documented later-stage changes.
- Found: GAMS evaluates an assignment's right side on the values from before the statement (the cereal and sugar
  shares; the gap filling); the reference run did not apply %constBionergy%, which CAPRI's code switches on for its
  long-run selection: setting `captrd.const_bioenergy`, off as that run (for the project lead to decide).
- CasADi SPRAL/OpenMP wheel: the solver mockups pinned to v111, the release CasADi 3.8.1 was built against (v114 on
  lack WORHP's `ScaledKKT`, where the Red Hat build stopped).

## 11 November 2026 — the run log in CAPRI's style; no environment variables

- `capri_mod/runlog.py`, setting `run.verbosity` (quiet, capri, detailed, debug; default capri): CAPRI's section titles
  (util/title.gms: the section, the previous one, the seconds since it and the minutes since the start; here with the
  wall clock) and its run-log lines (capmod.gms's caplog: run started, data preparation, "enters simulation loop Nr.",
  supply side solved, global market model solved, finished), with one line of step report per iteration (CAPRI's
  stop-rule rows above 0.05% and the largest changes, the time split). "detailed" adds the model's own timed lines.
- Not CAPRI's (the project lead's choice): the same lines written beside the output (`<out>.log`, `run.log_file`) and
  the step report as CSV per iteration (`<out>_steps.csv`: times, stop tests, solve status; `<out>_iterchg.csv`: every
  item's change between iterations, CAPRI's p_iterChg with its sign; `run.step_report`).
- Where CAPRI reports its market solver's number and sum of infeasibilities, the log reports the market's balance
  residuals: the products whose largest relative residual is above `market.tol`, and the largest. A supply model not
  solved to optimality is named (CAPRI aborts there; this model keeps IPOPT's last point, as before).
- No environment variables: the worker count and the solver cache are the settings `run.n_workers` and
  `run.nlp_cache_size` only (`CAPRI_WORKERS`, `CAPRI_NLP_CACHE` no longer read); the runners already fix Python's hash
  seed themselves; `run_f2f_2030.py` creates its output folder (e.g. `runs/`). The app and the check tools pass
  `run.n_workers` as a setting; the solver build notes (tools/solvers/README.md) no longer export variables.

## 11 November 2026 — CAPTRD-MOD stage 2d: DG AGRI's dairy data

- `capri_mod/pipeline/captrd/dairy_supports.py`: CAPTRD's expert supports from DG AGRI's dairy data
  (captrd/expert_support.gms l. 365-760: the 2015-2020 values from DG AGRI's tables, the growth rates with the yield
  shift, the recent yield growth and Aglink's correction, the dampened logistic extrapolation with p_maxmin, the
  derived milk positions, the trust levels, the share of direct sales) and HCOM.COMI from that share
  (define_stats_and_supports.gms l. 510-519). Inputs as CSV: `tools/build/build_captrd_dairy.py` (dairy_targets_agri.gms,
  recent_mlk_yld.gdx), declared in `capri_data/schema/37_captrd_dairy.sql`.
- Parity (test_captrd_dairy_supports.py): every comparable record equal to CAPTRD's results_1770 (values and trust
  levels); the records later sources rewrite (2020: agriprod_supports.gms; eight countries: national_supports.gms) are
  left to those stages.
- Fixed: the setting `captrd.lst_dgagri` (2030) contradicted CAPTRD, which sets %lst_dgagri% to 2040 for
  aglink2022/2023/2024dgAgri (captrd.gms l. 246-249); it is now derived from `captrd.aglink`
  (`timesets.lst_dgagri_for`). The time sets of the reference run are the same either way; the dairy growth rates
  needed it.

## 10 November 2026 (night): CAPTRD-MOD stage 2d, expert_support.gms's own rules

- capri_mod/pipeline/captrd/expert_rules.py: fresh milk net trade, sugar and beet prices and balance positions, the
  nutrient intake trends, isoglucose, UAAR, the breeding animals' slaughter weights and sheep milk yield (expert_support.gms
  l. 51-322; the sources it includes are separate pieces). Against CAPTRD's Expert and TrustLevl of 2020-2070: 12 rules
  equal in every record and trust level; sheep milk's values equal, 9 trust levels set by a later source; the beet trade
  positions set by a later source (not yet ported). Isoglucose gives nothing, as in CAPTRD: the HFCS share it needs
  (HCOS) is not a CAPRI column and CAPTRD's DGAgri holds none (test_captrd_expert_rules.py).

## 10 November 2026 (late night): CAPTRD-MOD stage 2d begun, the COCO nowcast supports

- define_stats_and_supports.gms l. 377-455 and 522-534 ported (capri_mod/pipeline/captrd/coco_supports.py): the data of
  the years COCO nowcasts (2018 in the reference run) as expert supports, with their trust levels, overwriting the other
  experts' for those years. Against CAPTRD's Expert of 2018: 91,794 of 91,880 common records equal; the others and the
  197 only here are biofuel (216) and sugar (65) positions that expert_support.gms and adjust_to_biof_supports.gms
  rework (not yet ported), and 2 not traced (test_captrd_coco_supports.py).
- Found in CAPRI's code: the flag "closeToBas" (l. 392-394) is assigned to itself, so it is never set and the exception it
  guards (the columns colsNoCoco in the last ex-post year) never applies. Kept as coded.

## 10 November 2026 (late night): CAPTRD-MOD stage 2c, the DG AGRI baseline scaled to CAPRI's base period

- captrd/scale_DG_AGRI_baseline.gms ported (capri_mod/pipeline/captrd/scale_dgagri.py): DGAgri to DGAgri1, the
  outlook's relative changes applied to CAPRI's base-period values (BAST, BAST2), prices and yields from the member
  state's, its EU part's or the EU27's outlook, market balances and activity levels, the biofuels' guarded factor. The
  reference run's "Scaling to DG Agri baseline: off" acts only in scale_biofuel_to_dgagri.gms; this file always runs.
- Checked on CAPTRD's own results, chained to the Aglink stage (test_captrd_scale_dgagri.py): DGAgri as the stage leaves
  it equal in all but 2 of 123,918 compared records; DGAgri1 of the years define_EU_supports.gms does not rewrite
  equal for the member states, Norway, Turkey and the UK but 57 records, and for EU014000 but groups with a constant
  ratio to CAPTRD's (the factor's base differs). The residuals point to p_data values CAPTRD's stored P_Data no
  longer holds (removed or changed by a later stage, not traced). The input's population after 2018 is left out: CAPTRD
  writes it after this stage (its HCOM.LEVL of DGAgri, which this stage computes, covers 2000-2018 only).
- The Aglink test's last unexplained exclusion, HCOM.LEVL of DGAgri, is this stage's (l. 170-174).

## 10 November 2026 (night): CAPTRD-MOD, the Aglink-COSIMO stage and the requirement functions in the chain

- CAPTRD's Aglink-COSIMO load (baseline/load_aglink2023dgAgri.gms: the DG AGRI outlook mapped to CAPRI's positions for
  the EU27, its two parts, the UK, Norway, the Western Balkans and Turkey) ported: capri_mod/pipeline/captrd/aglink.py,
  with CAPTRD's p_data at that point (CAPREG's years and base-year values) as input. Against CAPTRD's own DGAgri
  (results_1770): every record present in both equal; 123,133 compared once the writes of CAPTRD's later stages are left
  out, each with its line (aggreg_and_report.gms, scale_DG_AGRI_baseline.gms; one, HCOM.LEVL, attributed but not
  traced). Not ported: the detailed macro data of l. 899-1058 (an output for CAPMOD and the long-run supports).
  Test: capri_mod/pipeline/tests/test_captrd_aglink.py.
- Its sets: tools/lib/gams_sets.py reads GAMS set definitions (data lists, tuples, ranges, set.NAME, aliases,
  $include, $setglobal, $if) from CAPRI's own files; tools/build/build_captrd_aglink_sets.py reads the Aglink files with
  it and transcribes the few set assignments with their line numbers (capri_data/pipeline/captrd/sets/aglink2023dgAgri,
  100 sets). CAPRI's fuel densities and oil equivalents (p_density, p_oilEqu) are sources now
  (tools/build/convert_sources.py).
- The animal requirement functions (requirements.py) run in prepare_run after the statistics (captrd.gms l. 944);
  Denmark's chained energy and protein Const and Slope equal CAPTRD's (test_captrd_prepare.py).
- CAPREG's base-year file of Spain from the CAPRI GUI's CSV export (build_capreg_base_reference.py reads the
  export; it equals the text dump in all records of Denmark).
- Fixed: the results store's digest of a run in batches (io_results.rows_digest_batches, tools/run/verify_ids.py)
  ran the Unix sort program (since 225d08d's successor d2e6d06), against the rule that no file runs a Unix tool
  (test_portable_paths); it sorts in chunks and merges in Python now (the same digest: checked equal to the sorted
  lines' and on the published store's 10 runs).

## 10 November 2026 (night): the market supply Hessian's shocks reach the rations' feed prices

Found while diagnosing the Green Deal price gap with CAPRI: the market's feed bulks responded to their own price with
+0.15 (the model's market supply Hessian, FEEDBLK rows) against CAPRI's about -0.97 (p_hessNQSupp of CAPRI's Green Deal
run). Each price shock of the Hessian (coupling/hessian.py) set the member states' feed bulk price ratios but not the
feed prices of the rations inside the regional models (seen.feed_prices, set by CAPRIModel._update_rations in the outer
loop), so in every shock the feeding block bought its feed at the base state's prices. DE11, cereal bulk +10%: no feed
and no herd moved as the Hessian measured; with the prices set, cereal feed -9.9% (own response -0.99) and herds -1 to
-7%. Each shock now sets the feed prices from its bulk ratios, as the outer loop does; the base re-solve and the end
restore the base state's. Test: test_capri.py test_hessian_shocks_reach_the_rations_feed_prices (fails before the fix).

Effect, mini-EU Green Deal 2030 (20 units, greendeal2030; before: dev 10eea8e): the Hessian has 48 columns with a
response (35 before); the scenario converges in 21 iterations as before; EU prices move by at most 0.1 point (cereals
+0.8 -> +0.7), cereal production -9.5% -> -8.5%, oilseeds -11.3% -> -10.6%, herds and emissions by 0.4 point or less.
So the fix is not the cause of the price gap with CAPRI (prices about 0.6 of CAPRI's): at a converged state the result
depends little on the Hessian, which shapes the path to it. Tested: this test and the Hessian-related tests; the full
suite was not rerun.

## 10 November 2026: CAPRI's Green Deal 2030 step as a validation pair

- Data: capri_data/validation/greendeal_2030/capri_gd_effect.csv.xz (tools/build/extract_capri_gd_pair.py): CAPRI's
  2030 Green Deal step (lnds8 org18 pest20 mine13crp surp30) against the Green Deal reference, levels and % changes as
  the coupled-support pair keeps them (supply LEVL, PRME by EU27, member state and NUTS 2; PROD, YILD and the market
  items by EU27 and member state); the reference is CAPRI's shipped run (5 November 2025, GAMS 45.7), the step the
  project lead's run from it (10 November 2026, GAMS 53.3) (docs/EXTERNAL_SOURCES.md).
- Checks: the reference's GDX and the baseline dump the model is calibrated to agree in every record of the member
  states and EU27 in 2030 (891,502, to the dump's 15 digits): the same run in two formats (corrected on 10 November
  2026: first described as the project lead's own run, which its META does not support). CAPRI's EU27 effect: soft wheat -1.9%, durum
  -15.3%, maize -10.0%, extensive grassland +51.8%, intensive -54.8%, fallow +90.9%, suckler cows -28.8%, pigs
  -9.2%; producer prices of cereals +9 to +17%, beef +20.1%, milk +11.2%.

## 10 November 2026: data layout step (b), the year folders

- Data: `capri_data/shared/` is `capri_data/codes/` (the code lists; the inputs' where-key "shared" is "codes");
  `capri_data/trajectories/` and the 43 files of `capri_data/2017/` named for 2030 are in `capri_data/2030/`, under
  the same area subfolders (56 moves, docs/dev/DATA_LAYOUT.md). The rule is
  `capri_mod.data.inputs.year_of_file`: a file whose name carries a year other than the base year lives in that year's
  folder; a year range (`cap_greening_2013_2020.csv`) names the period of a base-year file and stays. The readers
  (RunInputs.path, market inputs, loaders.resolve_data_file) and the builders follow it;
  `build_npk_balance_2030.py` writes its two 2017 manure P/K coefficient files to the base-year folder.
- Not yet: the column splits of five files that carry 2017 and 2030 columns (DATA_LAYOUT.md).
- Checks: the loaded data dict is identical before and after the move (all 62 keys); the mini-EU F2F run is
  identical to the run before the move (compare_pickles_exact, rtol 0); the 102 builders that read or write moved
  files reproduce their committed outputs (reproduce_builders); the suite (365 tests; four tests now follow the layout);
  test_a_file_carrying_another_year_lives_in_that_years_folder_a_period_does_not.

## 10 November 2026: P1, CAPRI's obligatory set-aside (SETA_)

- CAPRI's SETA_ (supply_model.gms l. 2219-2241): an arable activity with a set-aside rate r needs r / (1 - r) ha of
  obligatory set-aside ISET per ha on arable land. CAPRI's ISET has no output, input cost, premium or PMP term in its
  2030 data, so the model substitutes it into the arable land balance (supply/land.py _obligatory_set_aside; the base
  use unchanged) and reports it (set_aside table ISET, SupplyResult.iset; results_items). The rates are a scenario
  table, set_aside_rates.csv (region, activity, setr_pct; PolicyScenario.set_aside_rates).
- Scenario folder set_aside_10: CAPRI's scen/set_aside/set_aside_10.gms, 10% on its Grandes Cultures in the EU
  (tools/build/build_set_aside_scenario.py; schema set_aside_rates).
- Checks: test_obligatory_set_aside_as_capris_seta; the mini-EU set_aside_10 run converged in 5 iterations, ISET =
  0.1111 x the rated area in every unit; runs without rates unchanged but for the new ISET column (0).

## 10 November 2026: S6 items 3-5 closed in the registers

- Item 4 (the fertiliser calibration where CAPRI's 2030 posterior admits no allocation at the model's base): with the
  base at CAPRI's Green Deal baseline, of the Romanian, Hungarian HU10-HU12 and ES620000 units only RO020000 (N) needs
  it: its other arable fodder crops' need at the base is 4.4% above the group's prior supply (81% with the calibration
  run's base); the model's need per ha is CAPRI's NITF within 1% and CAPRI's own reported flows fall short by about as
  much, so a term of CAPRI's NUTNED_ the model does not carry is the likely cause, not yet identified (DEP-10).
- Item 3 (Green Deal mineral caps exempted by solving): the remaining cases registered by pattern, tiny-prior groups
  outside CAPRI's slack list and large groups with almost no manure prior under the 13% cut (DEP-10); to recheck on the
  next full-EU Green Deal.
- Item 5 (the numerical safeguards): registered (DEP-10, DEP-18). A further check for K129, re-solving every solution
  kept at IPOPT's acceptable level from the other starts and the region's last optimal solution, was tried on the
  mini-EU Green Deal and dropped: the starts agreed in every iteration, indicators unchanged, about 30% more time.
  K129 corrected: the region's branch follows the coupled iteration's path; at most iterations its problem has one
  solution the starts agree on.

## 10 November 2026 (night): the 2030 baseline at CAPRI's Green Deal baseline

- The project lead's decision: the model's 2030 baseline reproduces CAPRI's 2030 Green Deal baseline
  `res_2_1730greendeal_refdefaulta` (CAPMOD's simulation of the reference policy refpol_endotech_all_sup, the run CAPRI's
  Green Deal scenarios are compared with), not its calibration run `res_2_1730greendeal_refpol_endotech_all_ini`. The
  two runs' prices agree within 0.01%, but levels and yields moved in places (crops: Ireland's other fodder +38
  thousand ha, Romania's RO02 fallow 3.4 against 13.6, France's voluntary set-aside +25 in FR61; fattened pigs; 66
  yields by more than 1%), and CAPRI's catch crops are far fewer in the baseline (EU national rows 2.35 against 9.2
  million ha). The fertiliser priors and the other 2030 coefficients were already the baseline's.
- One location for the run, tools/lib/paths.BASELINE_REF, read by every builder of the base point: the trajectory
  (levels, yields), CAPRI's land types, rations and fodder, the dairy and cattle splits' 2030 terms, land rents, labour
  and set-aside premiums, premiums by scheme, manure trade, CAP ceilings' weights, CAPRI's marginal terms and unit
  values (capri_marginal_terms_ref_2030, renamed from _ini_), and the levels that scale CAPRI's PMP terms
  (pmp_capri_2030*, so the Hessian at the model's base is CAPRI's own; the linear terms are the model's, calibrated at
  the base as before) and the PMP recipe's calibration point. The N cascade checks (extract_gd2030_nbalance,
  build_n_cascade_validation, build_p_balance --ini) still read the calibration run.
- Catch crops (tools/build/build_cover_crops.py): a region CAPRI reports without CATC has 0 (GAMS stores no zero;
  until now the member state's share was taken there); the cost per ha is CATC's TOIN in the baseline, else the
  region's TOIN in the calibration run (column cost_source; KNOWN_ISSUES K130).
- reproduce_builders: the marginal-terms extraction runs before its readers.
- The projection's land reconciliation (capri_mod/projection/reconcile.py: each region's crop areas rescaled to its
  2017 ratio of cropped area to land) is skipped for a trajectory of CAPRI's own results (capri_ref_*), which are one
  consistent solution: it had moved them by the change of the ratio between 2017 and 2030 (Denmark +4.1%, Croatia +2.3%,
  PT18 +1.2%), which the baseline calibration then reproduced (KNOWN_ISSUES K120). Trend projections (CAPTRD) keep it.
- Tests anchored on the calibration run's values (IT400000 and PL120000 set-aside factors, FR240000's pulses, DE110000's
  dairy MANP) take the Green Deal baseline's.
- Checks (mini-EU, 20 units): the 2030 baseline's crop levels against CAPRI's Green Deal baseline 7.4 thousand ha off
  (of 25,505; median 0.004%, largest 0.75%, Norway's grassland), against 418 before (median 0.50%, 29 cells beyond 5%);
  228 with the base switch alone, the rest the reconciliation. Green Deal and Farm-to-Fork indicators within 0.4 point
  of the previous mini runs (manure N2O -13.5% against -13.0% in the Green Deal); relaxed mineral caps: Green Deal
  IR010000 (inner duals), HU220000 no longer; Farm-to-Fork NL220000 no longer, HR000000 inner duals in place of the
  root-crop exemption. The full-EU effect not yet measured.

## 9 November 2026 (late evening): S6, CAPRI's fertiliser priors' slack and a residue relaxation per nutrient

- CAPRI's Green Deal group frees the slack of the fertiliser priors' partial derivative in its listed regions
  (supply/set_fert_priors.gms l. 664-785, v_fertDistPartialSlack; e_fertDistPartial (partial + beta) (x + slack) =
  alpha - 1, no cost): in 28 NUTS 2 regions every flow with a prior mode below 5 t within +-mode, and the 30 listed
  (region, group) pairs' flows within +-(mode + 100 t). Ported: tools/build/build_fert_partial_slack.py,
  capri_data/scenarios/greendeal_group/fert_partial_slack.csv, the scenario flag PolicyScenario.greendeal_group (set by
  the Green Deal group's scenarios), the settings fertiliser.partial_slack_tiny_t and partial_slack_listed_add_t.
  HU210000 under the Green Deal no longer needs its root-crop cap exempted (10 ha, a prior of 0.6 t mineral N).
- CAPRI's limCres relaxation of every group of one nutrient (ES300000, phosphate, simy > 2025;
  minfert_redu_by_crop.gms) was dropped by the extraction: extracted (column fnut of mineral_redu_limcres.csv) and
  applied per nutrient.
- Checks (the project lead's decision: no full-EU runs for changes of limited reach): mini-EU Farm-to-Fork unchanged at
  one decimal (NL220000, in CAPRI's list, now needs the inner duals widened); mini-EU Green Deal 18 iterations against
  23, cereal production -9.6% against -8.6%, almost all of it BG020000 ending at another crop mix: the run
  settling on another branch of the region's response (K129, outside CAPRI's list); the full-EU effect not yet measured.

## 9 November 2026 (evening): S6 items 1, 2 and 6 (the regional NLP departures)

- Item 1: the ecological set-aside rule (ecoSetAside_) is held at the base only where the base misses it by round-off
  (supply.ecosetaside_hold_tol, 1e-6 thousand ha: 5 EU regions within 1e-7 at the 2030 base, as CAPRI's rows binding
  there); a larger gap is warned about (DEP-10).
- Item 2: the organic area target's mineral-N caps per fertiliser crop group take CAPRI's target of the group
  (p_organicAreaTargetCrops(ru, ngrp): crops_to_ngrp of pol_input/greendeal/load_organic_targets.gms, vegetables at the
  UAA target as l. 187; capri_data/scenarios/greendeal_group/organic_ngrp_class.csv), not the crops' area-weighted
  conversion; outside the EU the crops' conversion as before.
- Item 6: the dairy and cattle split columns move their animal's manure N, P2O5 and K2O by CAPRI's MANN, MANP, MANK of
  the two activities (until now N only; the phosphate balance follows), and the splits' per-head terms (shares,
  fattening lengths, milk, feed, young animals, manure) are CAPRI's at its 2030 calibration point (the "_2030" columns
  of dairy_intensity.csv and cattle_intensity.csv, from res_2_1730greendeal_refpol_endotech_all_ini), used at the 2030
  market year; the PMP terms keep their 2030 variant. The EU land-use change's priors centred on CAPRI's 2030 solution
  instead of its observed transitions registered (DEP-10), to be fixed with S13.
- Checks: full-EU Green Deal at 34ea751 (items 1-2): 32 iterations, indicators unchanged at one decimal against
  1b97161, RO050000's vegetable cap now exempted; full-EU Farm-to-Fork: 13 iterations, indicators within 0.5 point
  (beef price +30.0 against +29.5); mini-EU Farm-to-Fork with item 6: indicators unchanged at one decimal, the
  low-yield dairy shift 13.2 -> 14.1 thousand cows; suite 362 passed, 8 skipped, 1 xfailed.

## 9 November 2026: the market's land-use change outside the EU (luc_market); result names as CAPRI's; K128

- capri_mod/market/luc.py: CAPRI's land-use-change estimation of the market (arm/market_model.gms LinkLuWithShares_,
  luClassInitial_, luClassFinal_, FocLUC_, derivativeOfGammaLUC_; on with REPORTS_ENV): per non-EU region with the land
  block, the final land per UNFCCC class from the land types and the 36 transitions as the mode of CAPRI's gamma
  priors under the initial and final balances. Data from sim_ini_21730 (tools/build/build_luc_market.py:
  luc_market_priors.csv, luc_market_classes.csv, luc_market_shares.csv; p_lucPriorMrk, p_shFstInSecMrk and the
  calibration-point transitions added to the sim_ini extract). At CAPRI's calibration land it reproduces CAPRI's
  transitions in the 45 regions within 1.2e-8. Reported with every market solution (MarketEquilibrium.luc; the run
  pickle's luc_market); setting market.luc_market (true). Registered: DEP-44 (solved after the market solve; no
  feedback without lulucf_market, not ported).
- Runs named as CAPRI names its result files (res_2_1730<short name>[_<n>u][_<label>]), with a status and a run record,
  and the store's catalogue results/RUNS.csv (README, "Result names and the run catalogue").
- K128: Farm-to-Fork's meat prices against JRC121368 checked against CAPRI's own market inputs (base, demand
  elasticities, Armington, quotas): no departure found.

## 2 November 2026 (night): refactor stage 4, second half (batches 1-6, first part)

- The environment's and the coupling's state in declared objects (capri_mod/environmental/state.py: par, ev, seen,
  res; capri_mod/coupling/state.py: par, sv, ev, seen, res), the old names raising through MOVED_ENV / MOVED_MODEL;
  the state kit shared in capri_mod/statekit.py. Seven write-only fields removed. The manure pools' state swapped by
  paths. docs/dev/ENV_COUPLING_STATE_INVENTORY.md has the inventory, the moves and what is left.
- Numbers: NH3/N and urea N/CO2 in units.py; parameters ENDO_MAN_AV_SLOPE_N, ENDO_MAN_AV_CEILING, ENDO_MAN_AV_FLOOR,
  ENDO_MAN_AV_FLOOR_KG (fert/endoManAvail.gms l. 61-81), NITRATE_CH4_REDUCTION (envind/line_nitr.gms l. 100-102),
  FRAC_GASF (IPCC 2006); nine numerical settings (Hessian thresholds and progress, the manure pools' recovery, the
  mineral caps' room). One definition of the manure availability slope (fert/npk.endo_slope).
- Tables: "price follows" (beet, durum wheat, Norway's raw milk) as capri_data/codes/model_price_follows.csv; CAPRI's
  FEED_TRD exported and read by the price step; the nutrient sources defined once.
- Every batch's mini-EU run identical to the previous one at 1e-12. Not yet in a full Farm-to-Fork / Green Deal run.

## 2 November 2026 (evening): refactor stage 3, N6 second part; the sim_ini extract

- The supply's remaining code tables as data (docs/dev/N6_CODE_TABLES.md, second part): model_activity_classes.csv
  gains the organic target group and yield gap, the pesticide yield loss, the animals' price source, the PMP share
  term's arable set and the young-animal outputs; model_cattle_splits.csv; capri_pmp's code aliases from
  model_activities.csv. build_code_lists checks them against CAPRI's MCACT, EPRD_TO_GRP, AACT_TO_XX, OYANI, MAACT and
  SplitActs, and the N cascade's technology lists (kept in the equations, as CAPRI writes them) against MitiTechAmm.
  Removed: ORGANIC_CROPS (read by no code) and _MS_ALIAS (it reached no region). Finding recorded: sheep and goat milk
  (SHGM) earns the cow milk price in the model, CAPRI's AACT_TO_XX gives SGMT.
- Mini-EU run identical to the previous one at 1e-12 (only the run metadata differ).
- tools/build/build_simini_reference.py: CAPRI's calibrated 2030 market state from sim_ini as CSV (37 symbols), for the
  market's move onto CAPRI's regions; the two sim_ini uploads are identical on all 37.

## 2 November 2026: refactor stage 3, N6 first part; nurseries on permanent-crop land (DEP-43)

- The supply's land and crop classes as data: `capri_data/codes/model_activity_classes.csv` (fixed activities, the
  crops on each land type, the fodder flag, the crop-diversification group) and `model_land_types.csv`, checked by
  build_code_lists against CAPRI's sets (landTypesMrk, FODCRP, landTypes_to_pact, cropDivGrps_mCact) through the
  model_activities crosswalk (docs/dev/N6_CODE_TABLES.md). The land market's land types read from its data.
  Mini-EU run identical to the previous one at 1e-12.
- DEP-42 registered: OFOD (OFAR + ROOF) one crop-diversification group, kept until S1/S2 splits OFOD.
- DEP-43 fixed (a behaviour change, the project lead's decision): nurseries on permanent-crop land as CAPRI's
  landTypes_to_pact, in the supply model, the environmental accounts and the base builder (land_availability.csv:
  181.2 kha from arable to permanent land). Mini-EU differences in the register (DEP-43).
- The builders' tests back in the suite (revert of 07db727, the project lead's decision).
- docs/dev/MODEL_CONTENT_PLAN.md: the model-content work after the refactor in one plan; the revised order in
  ARCHITECTURE_REFACTOR §3.
- Checks: test suite 279 passed, 2 skipped. Not yet in a full Farm-to-Fork / Green Deal run (those follow stage 5).

## 2 November 2026: refactor stage 3, the supply's parameters and state objects (batches 1-4)

- capri_mod/supply/state.py: each regional model and the supply module hold what they keep between calls in declared
  slot objects, `par`, `sv`, `ev`, `seen`, `res` (docs/dev/STAGE3B_PLAN.md, the project lead's decisions of
  2 November 2026; the fields in docs/dev/SUPPLY_STATE_INVENTORY.md). A former attribute name raises RuntimeError
  (MOVED); a test scans the code for the private ones used as strings.
- The market supply Hessian saves and restores the regional models' fields by declared lists (NLP_STATE, SOLVE_STATE;
  the prefix "_nlp" before), as names or paths; the workers' per-region state and caches (_PAR_STATE, _PAR_CACHES) as
  paths. The sets and the copies are those before the moves.
- Removed: twelve attributes written and never read (eleven on the regional models, one on the supply module), two
  reads that always took their default, and the dairy output's scaling by `_dairy_yield_base` (its writer went in
  3a264a2). The class defaults of `yani_price_ratio` and `_manure_ctx` went with their moves (every read has the
  default None).
- The run script's CAPRI_DUMP_REGIONS dump reads the fields by name or path; its keys lose the leading underscore.
- Checks: each batch's mini-EU Farm-to-Fork run identical to the previous one at 1e-12 (only the run metadata differ);
  the test suite after every step. Batch 1 was gated with the K79 change (gate 14, KNOWN_ISSUES K79); batches 2-4
  with full runs (gate 15: Farm-to-Fork and Green Deal identical to gate 14's, largest difference 0).
- The numbers as data (N1, N2, N4, N5): the model's parameters through the run's inputs
  (`<data_dir>/shared/model_parameters.csv`), the supply's parameters read where used; the supply's 22 CAPRI constants
  as sixteen parameters with their GAMS citations (the organic target scaling written once); the physical constants
  named in `capri_mod/units.py`; the numerical and technical numbers in `defaults.toml`. Not done yet: N3 (stage 5)
  and N6 (the code tables).
- The three changes left out of the moves (docs/dev/STAGE3_BEHAVIOUR_CHANGES.md, the project lead's decision):
  `sv.n_relax_sticky` restored by the Hessian, `ev.ghg_nr_obj` out of its restore list, `use_fert_allocation` passed as
  an argument instead of an instance copy; no effect on the default runs.
- `CITATION.cff`: the project lead's text.

## 30 October 2026 (batch 9, one gate): the refactor's stages 3b-4c, the data sources as CSV, CAPTRD's fixes and statistics, the region tables from the data, the SQL declarations apart from the code lists

**Refactor (moves, each checked by a Farm-to-Fork run equal to r190 to the last digit).**
- **Stages 3b and 4b:** the inputs read through one data adapter (RunInputs, capri_mod/data/inputs.py): the supply
  module's (3b), then the environment's, fertiliser's and water's (4b).
  - Separate commits, behaviour changes: a missing supply or environment input now stops the run.
- **Stage 4a:** the environmental module split into blocks (GHG, nitrogen, ammonia, phosphorus, biodiversity):
  1,954 → 673 lines.
- **Stage 4c:** model.py's coupling split into capri_mod/coupling (Hessian, feed, young animals, price step, manure,
  bridge, reporting): 3,048 → 1,572 lines.
- **The checks.** Stage 3 was checked by r192 and stage 4 by r193, each equal to r190 apart from metadata. Stage 4
  also passed the full test suite: 241 passed, 9 skipped.

**Data and tools.**
- **The data sources that were not CSV are CSV** (the project lead's choice: all data files).
  - The builders read the converted files, and each reproduces its outputs identically.
  - The files no code read were removed and their writers stopped.
  - The world price provenance is a checked note.
- **histosol.csv rebuilt with every record.** The builder dropped the last one. Effect: ef_n2o_grass in 39 regions.
- **The region tables come from the data** (the project lead: no hard-coded tables).
  - The trade regions' code list (capri_data/codes/model_trade_regions.csv) is now the declared master, with CAPRI's
    region code of each. The model and the builders read it.
  - The EU trade blocks come from eu_market_blocks.csv. Its stale Norway row is removed: since K56 Norway is its own
    market region, as in CAPRI.
  - The countries with supply models outside the EU follow from the regional units (definitions.SUP_NONEU). The UK,
    Turkey or the Western Balkans become supply-model market regions as soon as they get regional units.
  - Every Norway test and non-EU list in the model goes through definitions.is_eu (stage H1 in the model).
  - The inventory of the remaining code tables, and the plan to read them from data (H1-H4), is in
    docs/dev/HARDCODED_TABLES.md.
- **capri_data/schema holds only the SQL** (and schema.json). The code lists and the unit catalogue moved to
  capri_data/codes.
- Declared: 404 files, 0 violations.
- SENSITIVITY_ANALYSIS.md removed (the project lead's request).

**CAPTRD-MOD.**
- **FIX-3 confirmed** by the project lead.
- **FIX-8 built** (`captrd.zeros_as_missing`): a recorded zero is an observation and only an absent value is missing.
  - The level-weighted BAS and BSY no longer count a missing year as 0.
  - CAPREG's series hold no true zeros, so Denmark's and Ireland's statistics are unchanged. The fix acts once the
    data layer passes true zeros.
- **FIX-9 (was KEPT-2)** (`captrd.nuts2_column_filter_as_coded`): the NUTS 2 column filter applied per region.
  - It keeps the columns of CAPTRD's own NUTS 2 estimation, LOSF among them (the project lead's choice).
  - On Ireland it deletes the NUTS 2 years of UVAG, EAAG, SEDF, INHA and QUTS (69 series).
- **The statistics (prep_data_for_estimation.gms l. 205-320) for all 35 countries against CAPTRD's own:**
  - nW, WAve, wVar and BAS are equal for 99.95% of the series or more.
  - The rest of WAve and wVar is set-aside, UAAR and LU of the EU-15 in 1989-2005. CAPRI's shipped results hold the
    Commission's official set-aside areas (dat/policy/expost.gms), while the CAPREG time series CAPTRD read hold
    CAPREG's calibrated ones. Traced with the project lead's files: no CAPTRD code in the installation restores the
    official areas (docs/dev/CAPTRD_MOD.md section 12.4).
  - The differences in nObs are set by CAPTRD steps not ported yet.

**Design.**
- **Step G, the market solve with IPOPT and exact Jacobians** (docs/dev/MARKET_IPOPT_DESIGN.md). The project lead's
  decisions:
  - the objective ½‖z − z₀‖²;
  - each market block written once, in CasADi, as a move stage;
  - the exact Hessian;
  - the TRQ first.

**Gate.**
- **Farm-to-Fork 2030 (r194).**
  - Converged in 13 iterations, like r190. The convergence path is the same at every iteration.
  - Supply, market and prices are equal to r190.
  - The only differences are the histosol fix's: histosol N2O and the GHG totals of 7 Portuguese regions, by at most
    0.009%.
  - Norway's removal from the EU_WEST stop-rule aggregate changed nothing in this run.
- **Green Deal 2030 (r195).**
  - Converged in 22 iterations, like r191, along the same path at every iteration.
  - Supply, market and prices are equal to r191.
  - The only differences are the histosol fix's, in the same 7 Portuguese regions.
- **Builders.** The 15 builders this gate changed reproduce their 49 output files identically.
  - extract_capri_vcs_pair cannot be rerun (its input is a GDX inside a zip). Its EU list was checked equal to the
    table's before the change.
- **Test suite:** 252 tests, 250 passed, 1 skipped, 1 failed.
  - The failing test, test_denmark_with_the_coco_data, had been skipped at the earlier gates because the reference
    files were not linked. It was out of date: it read the statistics positions as years and compared the stored
    quotas against CAPTRD's nObs. It failed the same way on origin/dev.
  - Corrected and rerun on its own: passed.
- **The procedure from now on (the project lead, 30 October 2026).**
  - The Farm-to-Fork and Green Deal runs are made once per gate, when the project lead and Claude agree it is ready.
  - Between gates: the test suite, the reproduction of the changed builders, the declaration checks.
  - The market supply Hessian's cache is shared by the worktrees, its key holding the supply code's fingerprint.

## 30 October 2026 (batches 7 and 8, one gate): the UK and the Western Balkans as trade regions, Norway's raw milk in the market (step F), manure as CAPRI (K105), the market base at CAPRI's production of the market year (K106), the data declared in SQL, the CAPTRD-MOD data preparation, the register of departures

**Model.**
- **The UK (GBR) and the Western Balkans (WBA) as trade regions** of their own, as CAPRI's market regions UK000000 and
  WBA (28 trade regions; before, both folded into ROW). The market data rebuilt on them; the builders that read CAPRI's
  data per behavioural region now map a region by its market region (CAPRI's RMS_TO_RM), so the Western Balkan
  countries AL, BA, CS, KO, MK, MO sit in WBA in every market file, not in ROW.
- **Step F: Norway's raw milk in the market** (`market.sup_milk_in_market`, CAPRI's ProdNQ_ MILK re-anchored to the
  supply models' milk, simu_calibration_to_supply.gms l. 423-427). M8 found already done.
- **K105, manure as CAPRI:** the manure-application row (170 kg N/ha) removed. CAPRI's Green Deal runs set the Nitrates
  Directive switch only after an `$exit`, so the cap is off there. The manure of the split columns now reaches NUTNED_
  in every run. Also under K105: the 0.05 cap on PELA cross terms and its path removed; the validator's specialty-cost
  cap removed; Norway's price step reads the settings.
- **K106, the market's base at CAPRI's production of the market year:** crushing and biofuel parameters per market year
  from CAPRI's calibrated market data (PROD = PROC x PRCY). The crushing is summed over CAPRI's behavioural regions:
  the trade blocks MED, MER_OTH and URUPAR hold PROC but not PRCY, and before, ROW's soybean oil yield was 0.083 against
  0.186. The bilateral export cap at 0.98 of the base supply was removed. Base supply against CAPRI's market data:
  0 of 1,228 cells off by more than 1e-4.
- **K104:** the payments report counts fallow land in CAPRI's UAAR (EU total EUR 49.1 bn, before 46.9 bn).
- **K93:** CO2 from urea on the urea share of CAPRI's simulation (FracUseFert); UreaSubst scoped in CAPRI's form.
- **K89:** under a tiered N target a failed solve is tested without the N row before the cap search.
- **K73/K74 reviews:** the pesticide yield loss on CAPRI's pesticideCrops (S11); unreached fallbacks removed; the
  winter cover bound and the yield-gap map as CAPRI.
- **Beyond CAPRI, off by default:**
  - the exact-KKT market supply Hessian (`market.hessian_method = "kkt"`);
  - the Newton–Krylov market solve (`market.solver = "newton_krylov"`). The pooled MILK ratio is held as in the fixed
    point. One market, Japan's sunflower cake (30 t, autarkic), has a flat family of equilibria that the method cannot
    select from. The planned answer is IPOPT minimum distance (step G).

**Data and tools.**
- **Every CSV under capri_data declared** in SQL (388 files, 0 violations):
  - provenance generated from the pipeline trace (01), with checked notes (02);
  - the numbers in the model's code censused (03) and classified (04);
  - schema.json generated from the declarations.
- The JSON stores INPUT_MANIFEST, INPUT_SCHEMA and DATA_SOURCING_REGISTRY retired.
- K103: unread or untraced files removed or given builders. The EU27 reference levels get a builder.
- tools/pipeline/builders.json regenerated from a traced rebuild (135 tasks).
- Refactor stage 3a: the regional supply model's methods split into block mixins, unchanged.
- **CAPTRD-MOD** (capri_mod/pipeline/captrd), CAPTRD's data preparation ported:
  - the load and cleaning of the ex-post years;
  - BASM;
  - the COCO stage over all countries;
  - livestock units and biofuel coefficients;
  - the labour bounds (labour_ageline.gms: DK, AT and BL equal CAPTRD's to 1e-15);
  - the policy data.

  The statistics and base-year values (prep_data_for_estimation.gms l. 205-320) are in progress. On the way, the set
  of estimated columns was found to hold the nutrient contents for good, which CAPTRD adds only for one deletion
  (captrd.gms l. 833-838); corrected.
- **docs/dev/CAPRI_DEPARTURES_REGISTER.md** (the project lead's request): one index of the CAPRI code errors fixed (FIX)
  or kept as coded (KEPT), the departures in force (DEP) and the additions beyond CAPRI (BEYOND), each with its CAPRI
  reference, setting and status, and the documents still to align.

**Gate.**
- **Test suite:** 246 tests, 243 passed, 3 skipped. The full run left two Norway tests failing, both out of date:
  - the region count, now 28;
  - Norway's market milk, which since step F is the supply models' milk plus its raw milk supply response; the test
    now checks that relation, exactly.

  The two tests were corrected and rerun on their own.
- **Farm-to-Fork 2030 (r190):**
  - converged in 13 iterations (r188: 10), with no non-optimal regional solve kept;
  - prices moved from r188 by up to +2.3 points (beef +2.3, pork +1.2, poultry +0.8, oilseeds +0.7, vegetables and
    permanent crops +0.7, cereals +0.1); quantities by at most 0.6 points;
  - mean absolute deviation from JRC121368 over compare_runs' 20 indicators 4.05 (r188: 4.22).
- **Green Deal 2030 (r191):**
  - converged under CAPRI's rule in 22 iterations (r189: 21);
  - prices moved from r189 by up to +1.2 points (beef +1.2, pork +0.5, poultry +0.4, oilseeds +0.4); quantities by at
    most 0.2 points;
  - mean absolute deviation 8.54 (r189: 8.63).
- **Closed with the gate:** K74 (every supply finding run) and K105.

## 29 October 2026 (batch 6, one gate): CAPRI's non-EU feed energy balance (M3), the EU feed bulks in the market (M4), the inputs without builders (K99-K101), the data census (K102)

**Model.**
- **M3, CAPRI's non-EU feed demand** (arm/market_model.gms FeedNQ_ and FeedBal_, l. 1018-1047;
  `market.noneu_feed_nq`, CAPRI's form by default): each non-EU behavioural region without supply models feeds by its
  normalised-quadratic feed function (p_hessNQFeed completed as arm/market1.gms; the terms reproduce CAPRI's
  p_ElasFeed to 1e-14), with its feed energy price FEDE clearing the feed energy against the energy its animal output
  needs. The feed conversion factors are CAPRI's arm/feed_conv.gms, ported (its fit is separable by region and solved
  exactly; the share raised in 10 of 45 regions), the calorie contents CAPRI's USDA table. FEDE also moves the regions'
  market supply functions (their FEDE column). Before: one constant-elasticity feed function per trade region.
- **M4, CAPRI's EU feed bulk demand inside the market** (feedBlk_, `market.feed_bulk_in_market`): the member states'
  bulks respond to the prices within a market solve, from the supply models' bulks at the prices those models saw, with
  the elasticities measured on the supply models (the market supply Hessian's FEEDBLK rows). Same fixed point as before,
  another path.
- Market step E prepared: with CAPRI's two EU trade blocks (`market.eu_blocks`, off by default) the member states' raw
  milk and the young-animal markets clear inside the market as with one EU.
- **K99**: feed_requirements.csv removed (no builder, contradictory records; its fallback concerned only region-animal
  pairs without a base herd). **K100**: the national nutrient table without builder replaced by CAPRI's regional
  coefficients on the model's crops (build_nutrient_coefs_regional.py).

**Data and tools.**
- **K101**: every input a run reads has a builder, but for the two declared tables (the member-state code map, the
  parameter table, five rows checked against CAPRI's code): eleven files given builders, same values (several gained the
  digits their dumps had cut); the EU supply elasticities rebuilt on the model's 27 member states and codes (the project
  lead's decision; before CAPRI's EU28, the UK included).
- **K102**: data files that no run and no builder reads: four orphans removed; the extractors write only what the model
  or a builder of its inputs reads (the project lead's decision); 128 source files read by no code removed, the
  reference material kept (JRC121368's text and results, the NUTS correspondences).
- DuckDB declarations for the PMP terms, land rents and elasticities, the market's base inputs, the feed energy balance
  and the Green Deal targets (59 files, 0 violations).
- The pipeline file (tools/pipeline/builders.json) regenerated from a trace of every builder: 132 invocations, 298
  files, all reproduced byte-identical, 0 problems.
- CITATION.cff (the project lead's metadata, licence GPL-3.0-only, CAPRI cited).

**Gate.** Test suite 230 passed, 5 skipped (three tests corrected first: the world production coverage now requires
CAPRI's FAO_agg balance for every non-EU base production of a product the balances map, where a 90% share had been
guessed; the M3 test's expected beef change includes the dairy block's milk price; the feed-energy builder writes its
share without rounding). Farm-to-Fork 2030 (r188): converged in 10 iterations (r186: 12), no NaN warning; prices up
to +0.9 points from r186 (pork +0.9, poultry +0.9, beef +0.8, cereals +0.3), quantities within 0.3; mean absolute
deviation from JRC121368 over compare_runs' 20 indicators 4.22 (r186: 4.28). Green Deal 2030 (r189): converged under
CAPRI's rule in 21 iterations (r187: 17), no NaN warning; prices up to +0.4 points from r187 (beef, pork, poultry +0.4,
milk +0.2), quantities within 0.2; mean absolute deviation 8.63 (r187: 8.65). Closed with the gate: K73 (every market
finding run), K101 (the census repeated on both gate runs' manifests: every file read has a builder but the two declared
tables). K79 stays open: HU230000 ended with another crop mix than in r187 at a near-equal objective (the region's
several optima).

## 29 October 2026 (batch 5, one gate): non-EU market supply as CAPRI's, 3-NOP, K79's warm start, K97, the registry migration, the run manifest

**Model.**
- **Market step D, non-EU supply as CAPRI's market supply functions (K54-3)**: every non-EU market region's supply
  is CAPRI's ProdNQ_ (p_hessNQSupp at the 2030 calibration point, summed over the region's CAPRI regions) with the
  cross-price terms and raw milk's (its cross terms shift the region's dairy-block milk supply), instead of one
  own-price constant elasticity per product (`market.noneu_supply_nq`, CAPRI's form by default). CAPRI's Hessian is
  completed as its market model completes it on loading (tools/lib/_capri_nq.py, arm/market1.gms l. 539-574:
  symmetric, tiny terms and products without ProdNQ_ deleted); the stored terms reproduce CAPRI's p_elasSupp (23,647
  terms, 1e-14). Held at calibration: the feed energy price (M3) and the land rents of CAPRI's market land use (4.4%
  of the terms' size). The welfare report integrates the linear functions.
- **K98**: the EU's other oils and fish builder had read only the stored half of the cross terms (133 of 817).
- **K93, 3-NOP** (envind/line_nitr.gms): dairy and suckler cows, CH4ENT -25% to -57% (median -35%) by CAPRI's formula
  in the ration's fibre and fat (CAPRI's digestibility table from its code to CSV, digestibility.gms's regional steps),
  about EUR 95 per cow and year; acts under an emission price only. The accounts keep linseed and nitrate's overlap
  with 3-NOP present. In CAPRI's own Green Deal 2030 result the options still not built carry no level (LegSh 0.002%).
- **K79 (the project lead's decision)**: the regional warm start from the last solution as it is.
- **K97**: the crop-diversification row's log floors sized to IPOPT's bound relaxation (LV000000's jump-check cold
  starts: 3000 iterations of NaN).
- K72, K86, K90, K91, K94-K96 (see KNOWN_ISSUES).

**Data and tools.** Registry migration (KNOWN_ISSUES_REGISTRY_LOG.md); run manifest (commit, software, every input
read with its SHA-256; compare_runs lists differing inputs); declarations for the market supply functions, CAPRI's
XX1, FEED_TO_O, MS_RU; the builder tracer records imported modules; CAPRIModel imported on first use.

**Gate.** Test suite 228 passed, 5 skipped (the four pipeline tests whose CAPRI reference files are not built here,
the live-API test). Farm-to-Fork 2030 (r186): converged under CAPRI's rule in 12 iterations (r182: 12), no NaN warning;
the aggregated EU indicators within 0.2 points of r182; mean absolute deviation from JRC121368 4.28 (r182: 4.29).
Green Deal 2030 (r187): converged in 17 iterations (r183: 21), no non-optimal regional solve, no NaN warning; the
aggregated EU indicators within 0.2 points of r183 (cereal price -0.2, cereal production +0.2, the others within 0.1);
mean absolute deviation from JRC121368 over compare_runs' 20 indicators 8.65 (r183: 8.63).

## 29 October 2026 (batch 4 and the data batch, one gate): the data pipeline in doit, one writer per table, the data declared in DuckDB; K45, K72, K79

**Batch 4 (model).**
- **K79, the project lead's decision**: the jump check switches a regional solve to another start's solution only
  where it gains more than `supply.nlp_jump_gain` = 1e-6 (relative; in r181 938 of 961 switches gained 1e-9 or less).
  The setting enters the run's fingerprint and the market supply Hessian's cache key, so the Hessian is measured anew.
- **K45**: no double count (CAPRI's Egypt and Algeria enter ROW in every market file); the four trade regions without
  any data (EGY, DZA, SAU, IRN) removed: 26 trade regions.
- **K72**: `armington_params.csv` and its loader removed (its one used column, `eps`, acted on no result: a run without
  it and one with it doubled gave identical results); left in K72: the livestock rows of the EU producer prices.
- K89 diagnosed (the failing solves are one episode in NL320000, the cap search before JRC121368's relaxed target) and
  left as it is (the project lead's decision); `tools/check/k89_trace.py`.
- Run metadata: the Hessian's shocked prices and responding columns; the jump-check record in the run file.

**Data batch.**
- **One writer per table** (docs/dev/DATA_PIPELINE_DOIT.md; K88 census): every file a builder writes has one
  writer, no builder reads its own output, no dependency cycle. `build_crop_economics_2017` builds `yields.csv`,
  `variable_costs.csv` and `capreg_producer_prices.csv` from scratch, `build_eu_producer_prices` the EU producer
  prices (the rows no builder computes declared in `sources/unsourced/producer_prices_no_builder.csv`, K72);
  `build_shg_split` retired; one extractor for CAPRI's Green Deal N balance; builders load only the tables they use.
- **`world_prices.csv` gets its builder** (`tools/build/build_world_prices.py`): every row from CAPRI's FAO_agg world
  prices (OLIV and FPRI derived as before), at the source's full precision instead of the 2 and 1 decimals held
  (largest changes OLIV -0.020%, RAPC -0.018%); the placeholder rows FATS and OFOD_M removed. A 20-region
  Farm-to-Fork run: every EU indicator unchanged at 0.1 points.
- **The pipeline in doit**: `dodo.py`, `tools/pipeline/builders.json` (117 builder invocations, generated by
  `tools/check/make_pipeline.py` from a strace of every builder), `tools/check/rebuild_from_blank.py`. All 289 outputs
  deleted and rebuilt by doit: every file identical to the committed one.
- **The data declared in DuckDB** (docs/dev/DATA_SCHEMA_DUCKDB.md; `capri_data/schema`,
  `tools/check/validate_data.py`): CAPRI's code lists (PACT, MPACT, MCACT, MAACT, XX, RALL from the CAPMOD restart
  file) and the model's codes mapped to them; CAPRI's unit catalogue (CAPRIunits.gms) with the model's two own units;
  the core 2017 supply inputs (areas, land, herds, yields, costs, EU producer prices) with a unit per item, marked
  capri / builder / open. 0 violations. Open units: the yields of OCRO, OIND, NURS, FLOW, HFRS, OANI and OANI's cost,
  the livestock EU producer prices.
- New open items: **K90** (the wheat market's world price is CAPRI's SWHE, 171.9, not WHEA, 196.6; kept), **K91**
  (captrd_2030.json, the non-default trend trajectory, has no extractor).

**Gate.** Test suite 224 passed, 5 skipped (the four pipeline tests whose CAPRI reference files are not built here,
the live-API test; +4 data declaration tests). The market supply Hessian measured anew in each run (its key holds the
jump tolerance). Farm-to-Fork 2030 (r182): converged under CAPRI's rule in 12 iterations as r180; every result as
r180's (activities within 1e-6 relative, price changes within 2e-5 points; mean deviation from JRC121368 4.29).
Green Deal 2030 (r183): converged in 21 iterations (r181: 37), no non-optimal regional solve; the aggregated EU
indicators within 0.2 points of r181 (cereal price +0.2, cereal production -0.2, fertiliser N2O -0.1); single prices:
maize +0.48 points, other cereals +0.24, rye +0.18, soya +0.17, the rest below 0.15; EU maize area -1.1%. The cause:
HU230000 ended at the worse of its two optima (objective 5e-3 relative worse; r181's last check had corrected it),
KNOWN_ISSUES K79 with the options. Mean
absolute deviation from JRC121368 over compare_runs' 24 indicators: Farm-to-Fork 4.44 both, Green Deal 7.92 (r181)
and 7.90 (r183).

## 28-29 October 2026 (batches 2 and 3, one gate): the ammonia chain in dependency order (K88 census); the jump check recorded

- **K88 census** (tools/check/reproduce_builders.py, each builder alone on dev): 305 of 314 outputs byte-identical, 7
  files written by several builders in turn reproduced by their last writer, 2 not reproduced: the build list ran the
  ammonia technology model (which reads ad_option.csv) before the AD option, and the AD option (which reads
  n_cascade_factors.csv) before the N loss cascade. The list now runs CAPRI's ammonia input tables, the cost curves, the
  technologies, the cascade, the fertiliser side effects, the AD option and the technology model in that order; the
  chain was rebuilt: ammonia_tech_model.csv (initial technology shares, up to 1.6e-4 relative) and ad_option.csv
  (2.6e-11) change, fert_side_effects.csv is rewritten with equal values, nothing else changes. The other reads of
  files built later in the list are of CAPRI extracts that the census shows unchanged.
- **The jump check recorded** (K79): metadata nlp_jump_check (per outer iteration, the regions checked and those whose
  solution another start replaced) and outer_history[...]["jump_check"] (per region: the largest move, the starts
  solved, the one kept, the objectives). Results unchanged.
- **Supply audit S2** (KNOWN_ISSUES K74): with the organic target and CAPRI's crop-specific mineral reduction together
  (Green Deal 2030: org18, mine13crp), a crop group in CAPRI's small groups (p_checkSmallMine: below 30 kg mineral N
  per ha at baseline, or CAPRI's listed region x group pairs) now keeps the mineral reduction's cap (factor x
  baseline, no backsliding), as CAPRI's minfert_redu_by_crop.gms sets it after the organic target's file
  (greendeal_scenarios.gms l. 140, 154; l. 233-235); before, the lower organic cap was kept. Other groups: the more
  stringent of the two, unchanged. Farm-to-Fork (JRC121368: no mineral reduction) is not affected.
- **Supply audit S5, the inhibitor on manure:** CAPRI's curvature carries a manure-saving term (ghgMiti.gms
  l. 1036-1050: NMAN x p_manureShadVal x ((1 + NMAN MaxShare)^-2 - 1) / MaxShare, p_manureShadVal = the member state's
  unit value of mineral N x the availability of excreted manure N; EmiCalman is commented out in CAPRI). Added behind
  supply.fert_slope_with_saving, the switch of the same term for the mineral options, off by default (K77): results
  unchanged. The term as RegionalSupplyModel._saving_slope, shared by both, tested. The inhibitor's maximum share
  (1 - grazing share of manure N) found in CAPRI (l. 115-119; it was listed as unsourced).
- The PMP calibrator's elasticity cap and share term (left after S13) reach only 14 cells: set-aside of 2e-6 to 5e-5
  thousand ha in Belgian and Dutch regions with a positive CAPRI term; held activities do not use it.
- The supply audit's claims table (docs/dev/audit/supply_claims.csv) brought up to date with S1-S13: 15
  "unregistered difference" rows now fixed (14) or open (the inhibitor's slope; the PMP calibrator's elasticity cap and
  share term, whose reach after S13 is not checked).
- **Refactor stage 2b** (the market's calibration parameters and per-evaluation state as explicit objects: par, ev,
  sv, seen; capri_mod/market/state.py): rebased onto this batch; 13 uses of the old attribute names in code written
  after it (the welfare report, the lazy market supply Hessian, their tests; 7 of them string getattr reads or writes
  that would have done nothing) moved; a guard makes any read or write of an old name raise (state.MOVED). Check: the
  mini-EU Farm-to-Fork run (20 units, 7 iterations) identical to 1e-12 with and without stage 2b.
- **A regional solve that raises stops the run.** Until now the region was dropped with a warning and the run went on,
  able to report convergence without it: the mini-EU run solved Norway's unit alone and "converged" (the cause: a fault
  of this batch's S5 change, fixed before any gate run). No reference run ever dropped a region.
- **Market audit M9, dairy processing as CAPRI's ProcNQ_**: the processing of the dairy products (CAPRI's 37
  own-price terms per member state, Norway and the Western Balkans: cheese 429 kt of EU processing, fresh milk products
  83, butter 10, casein 8) falls as the product's Armington price rises (- h / INPE x ARM1P0 x (ratio - 1)), kept
  positive by ProcFudge_; before, it was held at base. Its change enters each block's FatsProtBal_ (raw milk's fat
  and protein = the products' less their processing) and the block's net supply, and the processors' profit in CAPRI's
  welfare report (ProfitProc). Test: at a 10% dearer cheese, less cheese processed, fat and protein balanced in every
  member state with dairy processing.
- **EU supply of other vegetable oils and fish as CAPRI's ProdNQ_** (market audit, programme step D): per EU member
  state CAPRI's own terms (p_hessNQSupp at the calibration point: other oils 58 terms with raw milk cross terms, the
  three fish products 23-29), in price ratios (h x PPRI0 / INPE, INPE the 2030 price of the non-agricultural good,
  1.2772, as CAPRI's market model sets it), summed per EU market region; the constant not recalibrated, as in CAPRI
  for products no supply model produces. They reproduce CAPRI's p_elasSupp at the calibration point (France's other
  oils 0.979). Before, an EU median elasticity against base. New input eu_market_supply_nq.csv
  (tools/build/build_eu_market_supply_nq.py); tested.
- **Found with M9**: the dairy products' use in the market is net of processing (the dairy blocks' net supply is
  production less processing), but the use split gave them CAPRI's processing share: 4.5% of the EU's cheese use
  (about 413 kt) was labelled processing and held fixed, outside the food response. Their split now has no
  processing part.
- Reports and tools: reproduce_builders.py --trace (each builder under strace: reads, writes, read-modify-writes,
  code, CAPRI sources); docs/dev/DATA_PIPELINE_DOIT.md (the data pipeline as doit tasks: findings and steps).
- **Gate of batches 2 and 3** (the project lead's decisions of 28 October: one gate per batch, batches 2 and 3 merged;
  this batch: the K88 ammonia rebuild in dependency order, the jump record, the drift report, supply audit S2 and S5,
  refactor stage 2b, market M9 and the EU supply of other oils and fish): test suite 220 passed, 5 skipped (the four
  pipeline tests whose CAPRI reference files are not built here, the live-API test), 19 min. Green Deal 2030 (r181):
  converged under CAPRI's rule in 37 iterations (r177: 18), the market supply Hessian from the cache (measured by r179
  on this batch's baseline; the code changed after it does not touch the baseline's supply models: S2 acts under the
  Green Deal's caps only, S5 is off, the rest is market side; the key's base totals matched); EU indicators as r177's
  (largest price difference 0.17 points, tobacco; milk +0.06, cheese -0.10), mean deviation from CAPRI over 20
  indicators 8.66 both; nothing drifting at the stop. The iterations: a Hungarian swing at iteration 30 (pulses 52%,
  HU230000; KNOWN_ISSUES K79 with the jump record). Farm-to-Fork (r180): 12 iterations (r178: 13), its Hessian
  measured in the run (50 shocks, 2,261 s); EU indicators as r178's (cheese price -0.26 points, milk +0.14, whey
  +0.17; mean deviation from CAPRI 4.29 against 4.28). The data pipeline steps (one writer per table, dodo.py, the full
  rebuild) moved to the data batch (docs/dev/DATA_PIPELINE_DOIT.md): they change how the data is built, not the
  model, and their check is a byte-identical rebuild.

## 28 October 2026: supply audit S12, S13; nurseries in the PMP recipe; the regional solves' jump check (K79) (batch 1)

- **S12** (KNOWN_ISSUES K74): the emission tax on mineral N and the accounts' soil N2O of mineral N take CAPRI's
  N2OSYN and mineral N2OAMM from the region's MITERRA loss fractions (gases.gms (7), (9)); IPCC's factors only where
  CAPRI's fractions are missing (Norway).
- **S13** (the project lead's decision): the elasticity calibration path removed; an activity without a positive own
  PMP term is held at its level, as CAPRI (docs/PMP_CAPRI_2030.md). The market supply Hessian's cache key carries it.
- **Nurseries (NURS)** in the PMP recipe builder's activity list, as CAPRI's 2030 terms.
- **Why Farm-to-Fork's tomato price differs from dev's** (r172 on this branch +13.8%, dev's r170 +9.1%): S13. In dev's
  market supply Hessian two cells without a CAPRI PMP term, Swedish and Irish tomatoes, carried own-price terms of
  111,240 and 40,132 (95% of the EU's tomato term, 159,653); held, they are 5.9 and 1.3, the EU term 8,288, every other
  member state's term unchanged. The market therefore took EU tomato supply as about 19 times more price-responsive
  than the supply models are: its price moved little per step and climbed slowly (the price passed to the supply
  models: +1.7% at the first step, +8.9% at the twelfth, still rising 0.4 points per step). CAPRI's stop rule ended
  r170 there with two rows above 0.05% (Portuguese potatoes 0.93%, tomatoes 0.36%), which the rule allows (it counts
  products, the largest change over the trade blocks: price_forecast.gms l. 345-371, as here). r170's tomato result is
  therefore not at its equilibrium: its supply models produced 15,403 kt where its market reported 16,452 kt. In r172
  the price reaches +13.8% by the eighth step and stays, supply models and market agree (15,805 kt). A geometric
  extrapolation of r170's last steps gives roughly +13.5% (a rough figure). Other products whose Hessian S13 changes
  at EU level: tobacco +16%, pulses +4.5%, apples +1%; the rest less. Swedish tomatoes are also what swung in r168's
  iterations 17-20 (K79; not checked yet whether the same cells).
- **Jump check** (`supply.nlp_jump_check`, 0.1; K79): when a regional solution's levels move by more than 10% (of the
  larger of the level and 1% of the region's largest) from the previous iteration's, the other starting points are
  solved too and the lowest objective is kept. Beyond CAPRI's practice (its CONOPT solve starts from the previous
  solution only); it addresses solutions that alternate between local optima of non-convex regional problems
  (BG010000, HU330000, HU230000). Off with 0.
- **Gate of batch 1** (the project lead's decision of 28 October: one gate per batch of changes; this batch: S12, S13,
  NURS, the jump check, the drift report, the K88 rebuild, the Parquet reader): test suite 194 passed (26 min).
  Green Deal 2030 (r177): converged in 18 iterations under CAPRI's rule (dev's r171: 30; the supply-audit run r174
  without the jump check: not converged in 60), its Hessian measured in the run (2,525 s); EU results within half a
  point of r171 (cereal area -5.17% against -5.28%, maize price +8.86% against +9.34%; milk, beef, pork within 0.02
  points; histosol fallow the same); the Swedish tomato swings of r171's iterations 17-26 are gone (S13), and so are the
  recurring 30% moves of Bulgarian maize and rapeseed and Hungarian pulses (iterations 9-16 of r171); one single swing
  left (Bulgarian oats, iteration 13). The run does not record when the jump check acts, so the two causes are not
  separated. Farm-to-Fork (r178): 13 iterations; equal to the supply-audit run r172 within 8e-5 relative (the K88
  rebuild: base values within 1e-6); against dev's r175 tomato price +13.80% against +9.09% (above), pulses price
  +4.28% against +4.62% (S13 holds the Danish and Dutch pulse cells without a CAPRI term), everything else within 0.05
  points. The drift report: Green Deal 2030 one item at the stop (Slovak maize production -0.051%, about 0.09% to
  come); Farm-to-Fork none (Portuguese potatoes alternate).

## 28 October 2026: a report of items still moving one way when the loop stops (beyond CAPRI)

- `outer_loop.drift_report_steps` (3; the project lead's decision; decides nothing): when the supply-market loop ends,
  the items of CAPRI's stop rule whose last three changes had one sign, the last still above 0.05%, with the rate at
  which their changes shrink and a rough estimate of the movement still to come (metadata capri_stop drift; a warning
  when the loop stopped). CAPRI's rule stops with two rows or fewer above 0.05% (it counts products,
  price_forecast.gms l. 345-371, as here), so it can stop while a product still drifts: Farm-to-Fork r170 stopped with
  the tomato price rising 0.36% per iteration (DEPARTURES_FROM_CAPRI, "Beyond CAPRI").
- Gate: batch 1 (above).

## 28 October 2026: CAPRI's welfare report as levels (M7)

- The market's welfare components are reported as CAPRI reports them (the project lead's decision): levels, the change
  from the calibration point plus CAPRI's base value of each component (reports/welfare.gms): household expenditure at
  the calibration prices (CSSP), processing x price or crushing margin (ProfitProc), dairy products x processing
  margin (ProfitDairy), the revenue of the regions without supply models less their land and feed-energy netputs
  (ProfitAgr, CAPRI's SUPREMA accounts as its 2030 reference), minus 20% of their feed cost (ProfitFeed). Before, the
  components other than tariffs and quota rents were changes only.
- The base values per CAPRI region come from CAPRI's own 2030 data with welfare.gms's formulas
  (tools/build/build_welfare_base.py, capri_data/2017/market/welfare_base_2030.csv). Against CAPRI's 2030 reference
  levels (ref2030_welfare.csv): CSSP and ProfitDairy equal in all 80 regions; ProfitAgr median ratio 1.04, ProfitProc
  1.05 (the reference run's own change from its trend point is in CAPRI's levels); ProfitFeed not comparable (the
  reference's level is dominated by that change).
- Comparisons of two runs (CAPRIModel.compare) take the difference of the levels: unchanged.
- Gate: test suite 192 passed; Farm-to-Fork r175 equal to dev's r170 and Green Deal 2030 r176 equal to r171 in every
  result but the market welfare levels (prices, activities, production, environment, supply welfare to 1e-10); the
  market welfare changes (scenario less baseline) equal within 4e-16 of their levels in all 240 cells; same iterations
  (12 and 30).
- outer_loop.max_outer_iter raised from 25 to 60 (the project lead's decision). CAPRI's GUI default is 99 steps; a
  scenario that has not met CAPRI's stop rule after 60 iterations ends there and is reported as not converged
  (unchanged). Runs that converge before 25 iterations are not affected.

## 28 October 2026: CAPRI's switches of its Green Deal scenario file

- **Slower price smoothing for problem products** (`outer_loop.capri_step_special`, CAPRI's p_stepWgtSpecial,
  define_stepWeights.gms l. 41-50): entries [member state, product, srt]; the price passed to that member state's
  supply models averages the baseline price and every step's market price, step j of k weighted max(0, 1 - srt (k + 1
  - j)). Empty by default, as CAPRI's Green Deal runs (greendeal_scenarios.gms l. 82: the Maltese milk entry is
  commented out). CAPRI's member-state producer prices follow their block's market price with a fixed margin (PPri_),
  as here; the smoothed price reaches the member state's models as a departure from its market's price.
- **Negative raw milk prices** (`PolicyScenario.negative_milk_price`, CAPRI's negProdPriceAllowed(rms, "MILK"),
  greendeal_scenarios.gms l. 66-67): set by the Green Deal group (Farm-to-Fork and Green Deal 2030 too); without it a
  member state's raw milk price is held at its positive floor (1e-7 of base), fat and protein still clearing, the
  member state recorded (metadata milk_price_floor, a warning). Before, the price had no lower bound in any scenario.
- Gate (with the Hessian change below): test suite 192 passed; Farm-to-Fork r169 equal to the dev run r170 and Green
  Deal 2030 r171 equal to r168 in every result (prices, activities, production, 19,006 environmental values); only run
  metadata differs. r164 was not a clean reference for dev (it ran on the data before the K87 rebuild of the mitigation
  effects): its baseline differs from dev's by up to 6e-7 relative.

## 28 October 2026: the market supply Hessian measured when a scenario needs it

- **Why**: the test suite's time was mostly the market supply Hessian (CAPRI's p_hessNQSupp, calibrate_supply.gms),
  measured at the end of every baseline run, also in the 21 tests that only check a baseline (the projection test:
  1,449 s measuring, 61 s from the cache; a 6-region baseline test 301 s against 14 s). CAPRI calibrates its market
  supply functions as a task of its own after the baseline (calibrate_supply), and its simulations load them.
- **Now** (the project lead's decision): a baseline run records what the measurement needs (its price signal, its
  supply results, its region set and settings); the next run, if it is a scenario on that baseline, measures the Hessian
  (or reads it from the cache) first, from the state the baseline left, before it changes anything. A scenario that runs
  its own baseline measures it right after that baseline. A baseline run alone measures nothing.
- **Unchanged**: a baseline followed by its scenario (every reference run, ProjectionModule): the measurement starts from
  the same state with the same inputs, so the cache key and the Hessian are the same.
- **Changed in multi-run sequences only**: a baseline's market no longer uses the Hessian an earlier baseline left
  (another solution, possibly another region set): it runs as a model's first baseline always did. A scenario whose
  baseline is in the cache but whose Hessian is not at hand (another run came after the baseline) runs its baseline
  again and measures from it, where the Hessian of whichever baseline ran last was used before.
- Checked: measured lazily, the 6-region Hessian of test_livestock_gross_output_is_marketed_product equals the one
  the eager code measured, term by term (513 terms, bit for bit); the reference runs reproduce dev's (above).
- Tests: test_market_supply_hessian_measured_at_base_and_at_scenario_state (a baseline alone measures nothing; the
  scenario's log holds the baseline's Hessian, then the scenario-state one), test_hessian_skip_of_unreached_regions_is_exact
  (measured by a world-price-shock scenario on the baseline).
## 28 October 2026: CAPRI's stop rule the default (K79)

- `outer_loop.stop_rule = "capri"` (the project lead's decision): CAPRI's rule (capmod/price_forecast.gms: the loop goes
  on while more than two items change by more than 0.05% between iterations), with the model's inner balances settled.
  Set back on 27 October because the Green Deal 2030 run r165 had not stopped by iteration 20; r165 was stopped by hand
  there, before its two-hour limit (r168 too had 14 rows above 0.05% at iteration 20).
- r168 (Green Deal 2030 under CAPRI's rule, its Hessian measured in the run (38 min), every region's levels recorded per iteration,
  diagnostics.record_regional_levels): stops after 30 iterations (5,761 s), 0 rows above 0.05% at the last. EU
  indicators within 0.4 points of r166 (the model's rule, 9 iterations). The large swings were single regions jumping
  between two states (BG010000 maize +-115 to 131 kha, iterations 3-10; HU230000 and HU330000 fodder and maize,
  iterations 4-16; Swedish tomatoes, 17-20), then a geometric tail (KNOWN_ISSUES K79, open for the jumps).
- Farm-to-Fork under CAPRI's rule: r164, 12 iterations.
- Test suite: 189 passed (20 min, the stored Hessians of the dev worktree: no Hessian measured).

## 27 October 2026 (night): builder reproduction audit (K86, K87), CAPRI's stop rule the default (K79), the legacy nitrate limit retired (K33), orphans removed, CAPRI's welfare report (M7)

- **Builder reproduction audit** (tools/check/reproduce_builders.py, which also records every builder's command): each
  of the 117 builder invocations run on the committed inputs and its outputs compared with the committed files; files
  several builders write in turn checked as a chain (`--chain`). Found and fixed:
  - **K86:** the ammonia cost curves left out Denmark, Lithuania and Croatia (a fixed list of an older CAPRI's member
    states without regional detail), and build_ammonia_technologies took the missing curves as 0: their housing,
    storage and air-purification options had no farm-size cost terms and no curvature (air purification for pigs 0 EUR
    against 7.9 in DE110000). Now every regional unit, as CAPRI (ammo_tech.gms); the builder lists the units left
    without a curve (Prague: no holdings per farm-size class in the data; Norway: no ammonia options, registered). The
    AD option and the Nitrates Directive tables had the same list; their outputs are unchanged (Croatia is not in
    CAPRI's AD base data).
  - **K87:** crop_cost_shares.csv rounded to 3 decimals and without the single-unit member states; the max-mitigation
    unit values without TABO; files written before the full-precision decision (market, fertiliser distribution, land-use
    change, greening, cost savings: 3e-10 to 5e-6) rebuilt, and the files built on the cost savings with them
    (genetics, low-N feed and supplement effects, histosols). Two builders no longer write stray files (an uncommitted
    pela_cross_price.csv; a backup copy of the trade flows). Re-audit: every rebuilt builder reproduces its files; the
    base-table chain (extract_all_from_data2 ... build_eu_producer_prices) reproduces yields, variable costs and
    CAPREG producer prices.
- **CAPRI's stop rule made the default and set back the same evening** (outer_loop.stop_rule; the project lead's
  decisions, K79, DEPARTURES_FROM_CAPRI). With it the loop stops
  when no more than two items (member-state production and feed, trade-block prices) change by more than 0.05% between
  iterations (capmod/price_forecast.gms), with the model's inner balances settled as well (N-balance price, manure
  pools, young animals, base calibration). The model's own rule (prices within 0.5%) ended Farm-to-Fork with 14
  production rows still above CAPRI's threshold (r161, r163: largest Latvian oats 1.1%, halving each iteration: slow
  convergence of the price forecast, not solver creep). Farm-to-Fork with it (r164): CAPRI's rule stopped the loop after 12
  iterations (r163: 9 under the model's rule) with two rows above the threshold (Portuguese potatoes 0.93%, tomatoes
  0.36%), which CAPRI's rule allows. The Green Deal 2030 scenario did not converge under it (r165: at iteration 20 of
  the scenario 28 rows above 0.05%, the largest about 50%, an oscillation; stopped before its two-hour limit), so the
  default is the model's rule again until that is found and fixed; CAPRI's verdict is still recorded every iteration.
- **K33 retired** (the project lead's decision): the legacy nitrate_limit instrument (not CAPRI's; used by no CAPRI
  scenario), its constraint row, the Mitscherlich intensity margin it drove (supply/intensity.py), the livestock
  intensity bounds only it read (and their builder), and the unsourced per-head animal rows of nutrient_coefs.csv
  (they also entered each region's reported nutrient_balance). Two tests that exercised only the instrument removed
  (182 tests with the two guards below).
- **Orphans removed** (the project lead's decision): input_requirements, pmp_diagonal_terms, pmp_crossgroup_terms
  (2017/supply) and manure_ch4_ef_regional: no builder, read by nothing; their two loaders and metadata entries.
  INPUT_MANIFEST.json: 93 declared inputs (also two entries of files removed earlier).
- **OANI**: gross output 0 where the activity's level is 0 (it read NaN; no output coefficient).
- **Exact-I/O guards** (capri_mod/tests/test_exact_io.py, static, seconds): every pandas CSV read of the model, builders
  and checks parses floats exactly (the last three inexact reads fixed); no builder adds a rounding of the values it
  writes. 72 roundings in 20 builders remain from before the exact-I/O decision (K88): listed, may only shrink, to be
  removed with a rebuild. Delta Lake for the model's inputs considered and not taken (the format would not undo a value
  rounded before it is written); the project lead decided that the builder-written inputs move to plain Parquet (a
  separate step), sources and hand-maintained tables stay CSV.
- **CAPRI's welfare report (M7)** replaces the first-order consumer and producer surplus (reporting only;
  docs/WELFARE.md): per market region, the consumers' money metric of the GL demand system in CAPRI's sequence; the
  profits of processors (ProcNQ_), crushers (in the margins), biofuel plants and dairies (DairyNQ_ in the margins,
  raw milk an input) from their own functions; the farms and feed users of the regions without supply models (the
  model's supply and feed functions, the dairy blocks' raw milk supply); tariff revenues and quota rents per flow;
  for the regions with supply models their MGVA, land rents and the premiums' budget cost (results["welfare_supply"]).
  CAPRIModel.compare sums them to CAPRI's total change. The market's components are changes against the calibration
  point (CAPRI's levels add base values set by convention; to be decided). CAPRI's 2030 reference welfare levels
  stored as a source (capri_res/ref2030_welfare.csv, from scen_ref_2030); its land accounts (CAPRI's land market:
  the farms' profit MGVA less the land rents, the rents the land owners') are the model's too, the rent at the
  solution from the supply models' land rows. Tests: test_welfare.py.
- **Docs**: DATA_DICTIONARY's core tables on the 221 units; README (NUTS 2024 reporting in place; nitrogen instruments);
  KNOWN_ISSUES K79 diagnosis, K86, K87.
- **Reference runs.** r163 (the evening entry's Hessian change and the K82 ammonia rebuild, before this entry's
  changes; Farm-to-Fork): 9 iterations, mean absolute deviation from CAPRI 4.34 as r161, every indicator within 0.1
  point; the Hessian skipped 4,169 of 15,219 regional re-solves (its time, 76 min, is not a clean measure: a builder
  audit ran beside it). The French olive and table-grape jumps of r161 (K79) did not recur.
  r164 (this entry's changes, Farm-to-Fork, CAPRI's stop rule): 12 iterations, CAPRI's rule satisfied (two rows above
  0.05%), mean absolute deviation from CAPRI 4.33 (r163 4.34), every indicator within 0.2 point of r163; the Hessian
  43 min (r161 67 min); no non-optimal regional solve; IPOPT met NaN at trial points of one region (ES240000, a linear
  row) and recovered (all solves optimal). r165 (Green Deal 2030, CAPRI's rule): no stop by the scenario's iteration 20
  (28 rows above 0.05%), stopped by hand. r166 (Green Deal 2030, the model's rule, with the welfare report and the
  progress lines): 9 iterations (r162: 8), 36 min; every indicator within 0.2 point of r162, mean absolute deviation
  from CAPRI 8.58 (r162 8.55); no non-optimal regional solve; CAPRI's rule at the last iteration: 30 rows above 0.05%,
  largest 2.8% (Norwegian pulses), the largest swing by iteration Bulgarian soybeans 133%, Bulgarian maize 54%, Spanish
  maize 26%, Slovak pulses 19%, Slovak other cereals 26%, Cypriot wheat 9.9% and 4.6%. Market check of the welfare
  merge: a market solve at base EU supply and with 10% less EU beef and 5% less wheat gives identical prices,
  quantities and trade flows before and after it. Test suite (28 October 2026, 189 tests): 188 passed in two runs (the 14 longest, then the rest); test_parameter_file_and_code_agree failed on two parameters left by the K33 removal (INTENSITY_K, INTENSITY_M_MIN), removed in 7021a20, then passed. The tests' time is mostly the market supply Hessian, measured at the end of every baseline run and stored per worktree (the projection test: 1,449 s measuring, 61 s from the store).

## 27 October 2026 (evening): market supply Hessian, regions a shock does not reach not re-solved; option 4 tried and dropped

- **The market supply Hessian from the baseline's full state** (market.hessian_skip_unchanged, default true): the base is
  re-solved first and every shock starts from the same state (the regional models' whole solve state, not only the
  warm starts: RegionalSupplyModel.SOLVE_STATE); a region whose shocked problem, start and warm-start state equal the
  base's (the price does not reach it) is not built or solved again, as its solve would repeat the base's exactly. The
  same Hessian as re-solving every region from that state, entry by entry (five-region check, 5,183 entries); 111 of
  250 regional solves skipped, measurement 80 s -> 59 s. With the switch off, the measurement as before.
- **Faster regional build, results bit-identical**: the ammonia N cascade skips options without effect; crop nutrient
  coefficients from a dictionary instead of a pandas lookup per call. A regional solve that raises is now always
  warned about (before only with verbose).
- **Option 4 (exact first-order response from the optimality conditions, sIPOPT-style) tried and removed** (the project
  lead's decision): own-price responses agreed with re-solving (97% of entries within 1%), cross-price responses did not
  (45%). Re-solving with shocks of -1%, +0.5%, +1%, +2% showed why: the re-solves are deterministic and linear for
  upward shocks (Irish barley against the beef price -204.9, -205.3, -205.1), but the regional supply responses have
  kinks at the baseline (Irish wheat against the beef price -51.5 for a fall, +3.4 for a rise; German wheat against the
  sugar price +12.2 / -23.6): a constraint switches at the base point. The derivative at the base active set matches
  neither side; CAPRI's measurement (calibrate_supply.gms, +1%) takes the upward side, as the re-solve does. No speed
  gain either: building the regional problem, not IPOPT, is the cost. tools/check/compare_hessians.py kept.

## 27 October 2026 (afternoon): the model on CAPRI's regional units; results on NUTS 2024; water and income reports

- **The model's regions are CAPRI's 221 regional units** (EU27 215, Norway 6) under CAPRI's 8-character codes
  (`capri_data/shared/regional_units.csv`), as decided on 27 October: every region-keyed file rebuilt by its builder from
  CAPRI's own row of the unit; the NUTS-2016 crosswalk, the region map and the splits, merges, national copies and
  re-splits that stood between CAPRI's data and the 248 NUTS-2016 regions removed (with their sources: SSB, p_REGIO,
  Eurostat cattle). On the 196 units that were one NUTS-2016 region each, the rebuilt files equal the old ones except
  where the old value was a proxy or a stale fill; each difference and its cause is in
  docs/dev/REGIONAL_UNITS_REBUILD_LOG.md (Italy's regional N deposition instead of the national value; CAPRI's own
  fertiliser substitution, grass and cattle intensity and set-aside terms instead of medians; crops absent from a member
  state at 0 instead of a template; fattening pigs where CAPRI has them). Builders written for files that had none
  (N deposition and substitution, livestock intensity bounds, PELA cross-price by region).
- **The fodder band rows removed** (kept until the move, 27 October morning): the units' NLP form has CAPRI's fodder
  equality only; bit-identical results in six regions, baseline and Farm-to-Fork.
- **K85 (fixed)**: animals a region does not have read a NaN input cost once the unsourced per-head columns of
  variable_costs.csv were emptied; 16 regions stopped at IPOPT's Invalid_Number_Detected in the first run on the units
  (r160, not used). Such an activity (fixed at 0) now costs 0, one with a base level without CAPRI cost raises, and the
  regional NLP refuses non-finite inputs.
- **Farm-to-Fork 2030 on the units (r161)**: converges in 9 iterations (r156 on NUTS 2016: 10), every regional solve
  optimal; the 20 indicators' mean absolute deviation from JRC121368 4.34 (r156: 4.44); indicators within 0.7 points of
  r156 (pork price +18.7 against +18.0, sheep and goats -10.1 against -10.7). The market supply Hessian measured again
  for the units (67 min); the run itself 36 min. Mineral fertiliser caps relaxed in BG020000-BG060000 (PERM), HR000000
  (ROOF), duals in HU220000 (r156: the same Bulgarian and Croatian regions under NUTS-2016 codes, DEA1, LT01).
- **Green Deal 2030 on the units (r162)**: converges in 8 iterations (r157 on NUTS 2016: 9), every regional solve
  optimal; every indicator within 0.3 points of r157 (cereal production -7.3% against -7.5, sheep and goats -8.0
  against -8.4, N surplus -27.1 and GHG -14.4 in both). Its own Hessian (the first attempt ran into the 2-hour limit
  with the Hessian measured; the rerun read it from the cache: 37 min). Mineral caps relaxed in the same regions as r157
  under CAPRI's codes (Bulgaria, Hungary, Ireland, Portugal's North and Azores).
- **K84 fixed as CAPRI**: an unreachable landscape floor is no longer lowered. CAPRI keeps it (supply_model.gms
  e_setaLandscape; widen_bounds.gms widens feeding, nutrient, land-use-change and fertiliser bounds, never the floor)
  and carries on with the solver's last point; so does the model, recorded in nlp_fallback with the note that CAPRI's
  Green Deal runs have the land market on. Only runs without the land market are concerned (the reference runs meet
  every floor). `landscape_shortfall` removed with the fit; the landscape test runs in 16 s instead of 80.
- **Hessian cache Parquet only**: the 205 market supply Hessians cached as CSV were converted to Parquet (each read to
  the last digit and checked equal after the conversion) and the CSV reader removed. Caches are Parquet, the pipeline
  store Delta, model inputs CSV, as decided on 27 October.
- **Builder intermediates as Parquet**: the two tables our builders compute and only other builders read,
  `abatement/ammonia/ammonia_cost_curves` and `ammonia_technology_effects`, are Parquet (each equal to the exact CSV
  read; the downstream builders' outputs unchanged to the last digit). Extracts of CAPRI, Eurostat and Outlook data stay
  CSV (input data; for about 25 the repository's only copy). The ASCII-header test covers Parquet columns too. Found on
  the way (K82 follow-up): the ammonia cost curves, technologies and technology model had not been rebuilt with exact
  CSV reads (up to 2.6e-14 relative in the model's ammonia_tech_model.csv); rebuilt.
- **Results on current NUTS (task 237)**: `capri_mod/nuts_reporting.to_nuts2024` maps unit results to the NUTS-2024
  regions (`capri_data/shared/capri_units_nuts2024.csv`, `tools/build/build_nuts2024_reporting.py`): unit -> NUTS 2016
  with CAPRI's correspondence and its splits and merges, then Eurostat's 2016-2021 and 2021-2024 changes (Croatia,
  Norway, NL31/NL33 -> NL35/NL36, Portugal's PT16-PT18). 202 of 217 groups are one unit to one region; the others are
  split by the regions' UAA (Eurostat ef_lus_main 2023; the 2020 census for BG, EL, ES, IT, LT, PL, SI, which have no
  NUTS-2 data for 2023 yet). Extensive values are split, intensive ones reported as the group's basis-weighted mean: a
  region of a multi-region group gets an area share of the group's result, not a result of its own. CAPRI has no unit
  for Brussels, Berlin, Bremen, Hamburg, Ceuta, Melilla, the French outermost regions and Svalbard.
- **Water and income reports restored on the units (task 236)**, outside the run as before:
  - water (`capri_mod/water`): irrigated areas from the FSS irrigated share (IRR2; the old module read the irrigable
    share IRRI) of each unit times its UAA, rice entirely and one share for the other crops CAPRI's water module
    irrigates (CAPRI fits crop shares to FSS crop data not among our sources: a departure, DEPARTURES_FROM_CAPRI.md);
    maize and wine, missed before (CAPRI's MAIZ, TWIN), included; CROPWAT's net irrigation requirement. Base 2017:
    11.2 Mha irrigated, 32 km3 net requirement; Ireland has no share in CAPRI's data, Norway no CROPWAT requirement;
  - income (`capri_mod/income`): CAPRI's ProfitAgr form, the sum over activities of (revenue - input cost + premium) x
    level; before, the policy module's CAP payments were added to net revenues that already held CAPRI's premiums
    (counted twice) and grassland was left out. The supply models keep the premium part of each net revenue
    (`premiums`; results unchanged).
- Tests: NUTS 2024 mapping and reporting (5), water and income (3), the own-price response in five contrasting units
  (arable, eastern arable, Mediterranean permanent crop, grassland cattle, intensive pigs). `tools/run/run_mini_eu.py`:
  the Farm-to-Fork run on 20 units covering the model's structures, against an earlier mini-EU run (task 239).
- Verification: full test suite 205 passed, 1 skipped (the live Eurostat query); the five new response tests failed
  at first with responses of 1e-6: their shock fell on a region's second solve, where the late split and histosol
  columns are calibrated (at that solve's prices), so the calibration took the shock up. The tests now solve the base
  twice, as a run's baseline does (wheat +15.0% in FR240000 for a 20% price, rye +39.1% in PL120000, bulls +17.0% in
  IR010000, fattening pigs +18.7% in NL220000, olives +2.5% in ES610000); the DE110000 test, whose weak check (no fall)
  had hidden the same effect, too. Reference runs on the units: r161 (Farm-to-Fork), r162 (Green Deal 2030).

## 27 October 2026 (morning): the test suite in half the time; two model issues found by its timing (K83, K84)

- **Every test gets a model as just built** (a copy, 0.7 s): the tests shared one model, so each started from the state
  the tests before it left (warm starts, calibrations taken at another test's point, the market's state). Results and run
  time depended on the order, and so did the market supply Hessian's cache key (the baseline solution): each suite run
  measured its Hessians again (the CAP-support test 429 s measuring, 18 s from the cache). The cache file is now written
  whole and renamed, so parallel test processes read a complete file or none (no change to any result: the Farm-to-Fork
  and Green Deal 2030 reference runs equal r155 and r154 exactly).
- **K83 (open)**: a one-region Farm-to-Fork run (DE11) with two supply-market iterations: the market diverged in both
  scenario steps (2 x 100 steps, 550 of the winter-cover test's 590 s); with one iteration it converges in 27 steps. Full-EU
  runs not affected. The winter-cover test runs one iteration.
- **K84 (open)**: the landscape floor's fit (land market off) ends on its last margin step in the regions examined (EL65,
  ITH1: 11 failed IPOPT solves; FRM0 ~580 s), so the recorded shortfall is mostly that margin. The test takes EL65 first.
- The organic no-op test at IPOPT's tolerance between two solves (K80), 1e-4 as the pesticide no-op test (1e-5 was
  exceeded by 1.08e-5).
- Tests handed out longest first, one at a time (pytest-xdist maxschedchunk 1; durations in capri_mod/tests/durations.json,
  refreshed by tools/check/test_durations.py). Full suite on 2 processes: 56 min -> 31 min (198 passed, 1 skipped).

## 27 October 2026: the switches whose alternative never ran removed; run options that mirrored a setting; water and income modules

A review of the reference runs (r150 Farm-to-Fork, r151 Green Deal 2030; recorded runs since about r100) found no
non-default value for any of the 79 switch or choice settings. The project lead's decision (docs/dev/
SETTINGS_INVENTORY.md, update of 27 October; the CSV's column `status_27oct`):
- removed with the code of their unused value, the value every run used now built in: the earlier capri-mod forms
  (the supply audit's "before 24 October" branches, the square-root need rule, the staged NLP tolerance, the secant
  young-animal update, the legacy elasticity mode, the ration's own nitrate ingredient, the grassland row with a fifth
  of arable land, PMP cross terms "previous", ...) and the "model without this block" switches of blocks CAPRI always
  has (manure techniques, intensities, genetics, histosols, activity bounds, LUC, dairy block, GL demand, processing
  functions, TRQs, young-animal markets, baseline calibration, ...): 49 keys of defaults.toml;
- kept: CAPRI's own options, the CAPRI-ERROR-FIX parity switches, the numerical and comparison options,
  `market.market_supply_nq` (the fast tests run without the Hessian), the fodder band rows (to go with the regional
  units, which recompute the Hessian), and two departures still to be brought to CAPRI's setting (K65, K77);
- 19 options of tools/run/run_f2f_2030.py that only set a setting (use `--set section.key=value`; `--verbose` is
  `--set diagnostics.trace_outer=true`); the scenario overrides stay;
- the water and income modules (no run called them; each had only its own test), to be restored on CAPRI's regional
  units; tools/check/scenario_elasticity_check.py (it compared the removed legacy elasticity mode).
The market supply Hessian's cache key keeps the removed rules' values, so the cached Hessians stay valid.
Verification (with the calibration check of c4271af and the exact Hessian read of K82, e26234c): the full tests pass
(198; the live Eurostat query skipped); Farm-to-Fork 2030 (r155) and Green Deal 2030 (r154), reading the Hessians from
the cache, equal r150 and r151 to the last digit in every result (metadata only differ). Pushed to dev on 27 October
2026. r150 (Farm-to-Fork) and r151 (Green Deal 2030) are the reference runs.

## 26 October 2026: the conic form removed; a failed regional solve kept as CAPRI keeps it

- **Conic form removed** (the user's decision). No run had used it since r110 (no conic fallback in any run's
  metadata). The plain QP (`qp_solver.solve_qp`, Clarabel) did run in r146/r147, for the 13 regions without any
  agriculture in the data (zero areas and herds, no rations: PL31-PL34 and HR05-HR06, codes of a NUTS version the data
  fill under PL7x/PL8x and HR02-HR04, and the city regions DE30, DE50, DE60, BE10, AT13, ES63, ES64); they now go
  through the NLP with the same (zero) levels. A first coverage listing by function had missed this (it tested one line
  per function; corrected to statement level, which also changes 11 other entries of the list of never-run functions). Removed: `capri_mod/supply/feed_conic.py`,
  `capri_nlp.py` (its cascade-loss helper moved into `capri_regional_nlp.py`), `qp_solver.py`, the built-in
  interior-point fallback of `convex_qp.py` (Clarabel is required and stays for the manure-market pools), the plain QP
  path without feeding inside and its fallbacks (landscape-floor and balance-target fits on the QP, least-distance QP,
  SciPy trust-constr), the conic form's crop-group allocation check (`fert_dist_inside`), CAPRI's NUTMIN_ floor of the
  conic form (`use_min_mineral_share`, off in star 3.0 with the inner fertiliser model), the EU ration chosen outside
  the supply models (`Ration.solve`; with it `supply.fodder_at_shadow_price` and the ration and fodder dampings, which
  acted only there: DEPARTURES_FROM_CAPRI), `tools/check/nlp_check` and `tools/check/compare_qp_solvers.py`; settings
  `supply.supply_form`, `supply.use_feed_in_supply`, `supply.qp_solver`, `supply.trust_constr_maxiter`,
  `supply.conic_*`, `fertiliser.fd_nlp_max_iter`, `outer_loop.manure_pool_qp_max_iter`; run options `--supply-form`,
  `--qp-solver`, `--feed-in-supply`, `--no-feed-in-supply`, `--nutmin`.
- **Failed regional solve** (K55, the user's decision): where IPOPT fails from every start and JRC121368's N-target
  relaxation and the landscape-floor fit do not help, the region's last IPOPT point is kept, warned about and recorded
  (`result.nlp_nonoptimal`, `converged = False`, `metadata["nlp_fallback"]`, the run's `nlp_nonoptimal`), as CAPRI
  re-solves with widened bounds and carries on with a non-optimal solve (supply/simu_supply.gms, widen_bounds.gms:
  p_INFES); a regional model that cannot be built stops the run, as CAPRI aborts on an execution error.
- Renamed with the form: `_last_conic_duals` -> `_last_duals`, `_conic_ok` / `_conic_failed` / `_conic_status` ->
  `_nlp_ok` / `_nlp_failed` / `_nlp_status`; `result.conic_failed`, `conic_status`, `land_market_failed`,
  `fert_dist_status`, `fert_dist_priors` and the run's `conic_fallbacks`, `ipopt_polished`, `fert_dist_nlp`,
  `fert_dist_open` removed (always empty in the NLP form).
- Tests: the conic-only tests removed (the emission-tax test of the conic model, IPOPT polish, NUTMIN_, fertiliser
  distribution inside, the conic P accounts); the NLP failure test rewritten for CAPRI's handling.
- Gate: r149 (these changes without K81) reproduces the reference r145 exactly: same converged prices and quantities,
  same market supply Hessian (cache hit); differences only in metadata and in the duals of the 13 empty regions (zero
  before, the NLP's now). r150 (with K81) moves the 2030 baseline slightly at member-state level (new Hessian),
  converges in 10 iterations instead of 9, deviation from JRC121368 4.44 as before, indicators within 0.1 point.

## 26 October 2026: K75 found and fixed (a lagged fodder constraint in the NLP form); CAPRI's stop rule and price forecast as options

- **K75 fixed.** In the NLP form CAPRI's fodder balance SUPBAL_ is the equality with the feed columns; the conic form's
  band row stayed in the problem with the animals' fodder per head from the previous solve, binding, so each iteration's
  feeding tightened the next iteration's fodder constraint. Found by re-solving FRD1's traced problems of iterations 12
  and 25 with one part of the problem swapped at a time (the band rows alone moved its suckler cows by 36 thousand
  head). `supply.nlp_fodder_band_dropped = true` drops them (false restores them); the market supply Hessian's cache
  key carries the setting. Run r139: Farm-to-Fork converged in 12 iterations (before: not in 25), deviation from
  JRC121368 4.44 (before 4.83). Test: test_nlp_form_has_capri_fodder_equality_without_lagged_band.
- `market.hessian_scenario_iter` back to 0 (CAPRI's): re-measuring the Hessian at the scenario's state did not help (r132).
- CAPRI's stop rule (capmod/price_forecast.gms) in `capri_mod/utils/capri_stop.py`: its verdict is recorded every
  iteration (`outer_history[...]["conv"]["capri"]`, metadata `capri_stop`); `outer_loop.stop_rule = "capri"` lets it
  decide. CAPRI's price forecast (weighted average of the market's last prices) for every price as an option,
  `outer_loop.price_update = "capri"`. Tests: capri_mod/tests/test_capri_stop.py. Registered in DEPARTURES_FROM_CAPRI
  (the defaults stay the model's own until the comparison runs decide).
- Regional solves: a worker process that dies no longer hangs the run (concurrent.futures instead of
  multiprocessing.Pool; the regions left are solved in the parent, with a warning). Two runs with two workers each on
  8 GB had hung for an hour and a half. Test: test_dead_worker_does_not_hang_the_regional_solves.
- K79 opened: a few member states' production keeps moving between iterations by more than CAPRI's 0.05%.
- Tried and removed: an Anderson (secant) update of the supply-market loop (r143: 12 iterations as the adaptive step,
  CAPRI's averaging 9). Kept off: the exact CasADi Jacobian of each commodity's trade system (`market.exact_jacobian`,
  step G1 of the market programme: same equilibrium, no speed gain on its own; the base of the joint Newton planned in
  the refactor's market stage).
- Runs: r133/r134 lost (hung); r135 = r130 again (the worker change does not alter results); r136 (CAPRI's price
  forecast, before the fix) met the model's tolerance in 9 iterations with the suckler cows still falling, results
  within 0.8 points of r135; r139 (the fix) converged in 12 iterations.
- README: AI readiness, reusability and reproducibility (chapter 9); scope paragraph; settings in 7.6; current results.

## 25 October 2026: K75 option 2(b), the market supply Hessian measured again at the scenario's state; M3 scheduled

- `market.hessian_scenario_iter = 8` (departure from CAPRI, chosen by the user for K75): in a scenario, at outer
  iteration 8, the market supply Hessian is measured again with the supply models at the scenario's state (its
  young-animal and member-state milk prices in the cache key); the baseline's Hessian is CAPRI's and unchanged.
  `market_supply_hessian_log` in the run metadata lists every measurement.
- Bug found in r131 and fixed: building the Hessian's cache key raised a TypeError (a string added to the key tuple
  inside `repr`), so r131 ran without CAPRI's market supply function at all (baseline and scenario: own-price
  anticipation). The exception was caught and its warning silenced by the run script. r131 is discarded. Now:
  a failure is recorded in `market_supply_hessian_info` (`source = "failed"`, or `scenario_error`), the run script
  shows both warnings, and test_market_layers.py::test_market_supply_hessian_measured_at_base_and_at_scenario_state
  checks both measurements on two regions (88 s).
- r132 (the fix; 6,764 s, of which 3,735 s the scenario's Hessian): option (b) does not fix K75. The run follows r130 within 0.003 of the calf ratio, the calf price still creeps, not converged (only Portugal's milk gap, 0.0053). The scenario's Hessian differs from the baseline's by -10% in the calves' own response. See KNOWN_ISSUES K75.
- M3 (non-EU FeedNQ_ with FeedBal_): the user decided to port it at the refactor's market feed block step, after
  that block reproduces the frozen reference; registered in DEPARTURES_FROM_CAPRI until then.

## 24 October 2026 (evening): supply audit S5-S10 as CAPRI; the tariff on price plus transport (M10); raw milk inside the market (M5); K75 narrowed

**K75.** The suckler-cow drift is not the regional solves: run r127 re-solved the drifting regions (FRK1, FRD1, IE04,
FRG0, BE33, PT20, PT11) six times at the final prices and got the same herds to 3 decimals. Run r126 (price relaxation
1.0) stopped as "converged" after 13 iterations while still drifting, so a looser step is not a fix. The drift is the
outer loop's own slow mode through the young-animal and member-state milk prices.

**Runs.**
- r128: every change of this section on, the saving curvature included. Not converged in 25 iterations. The baseline's
  precision farming moved off its initial shares (K77).
- r129: the same, with supply.fert_slope_with_saving off (the default). Not converged in 25 iterations (the run time
  includes the Hessian measured again: 50 min; base re-solve 0.08 kt off). Against r123:
  - prices lower: beef +14.5% (r123 +19.8%), milk +18.9% (+23.1%), pork +23.5% (+28.3%), poultry +20.1% (+24.7%),
    cereals +11.4% (+12.6%);
  - livestock falls less: beef animals -13.4% (-17.8%), pigs -16.7% (-18.4%);
  - EU N surplus -31.4% (-31.2%), GHG -17.5% (-18.2%);
  - nitrification inhibitors 16.2% (16.3%; JRC121368 Table 17: 18%), precision farming 24.6% (24.8%);
  - histosol fallowing 52.7% of the histosol area (r123 21.7%; CAPRI's Farm-to-Fork about 9%, K59). Idled histosols
    now count towards the landscape floor as in CAPRI, and fallowing them is cheap against set-aside here; to be
    checked against CAPRI's histosol costs.
  - Which change moves the prices is not decomposed. Candidates are the Hessian measured from the baseline's state
    (K76), M5, and S6/S7.
- Convergence improved but is still not reached. The member states' milk gaps are below the tolerance from the 13th
  iteration (Portugal 0.0026; r123 0.0053-0.0068) and the young-animal imbalance is 0.0017. The beef price still
  creeps (+0.0005 per iteration) and suckler cows still fall about 12 thousand per iteration.
- r130 (r129 again, with the convergence tests recorded per iteration in outer_history; 50 min with the cached
  Hessian; same results): from the 9th iteration only the member states' milk test fails, at 0.0052-0.0055 against
  0.005, and it is Portugal alone.
  - Portugal's delivered milk rises (0.905 -> 0.920 of base) while its price falls (1.434 -> 1.392).
  - The Azores (PT20) add dairy cows against the falling milk price (63.5 -> 68.6 thousand).
  - Read as the cattle sector's slow mode showing through a small dairy block (K75).

**K76: the market supply Hessian's measurement left the baseline's models in another state (found and fixed 24 October
2026).**
- The shocks ran in a chain. Each warm-started from the previous shock's solution, and so did the final base re-solve,
  which was meant to leave the models as they came.
- In DE11 the re-solve ended at another stationary point of the non-convex NLP: 12 kt off the baseline. The next
  baseline from that state had 2% less wheat.
- A scenario run right after a measured Hessian therefore started from a state the baseline never had. The cached
  Hessians used by runs r122-r127 did not re-run the shocks, so those runs' scenarios did not have this.
- The measured terms are affected too: each shock was taken from a drifted point.
- Found when the cache keys changed (the new rules above) and the tests measured the Hessian instead of reading it:
  test_mineral_fertiliser_cap_binds and test_cap_support_not_double_counted failed after another test's run. With all
  of today's rules switched off they still failed, so this predates them.
- Now every shock starts from the baseline's state. The regional NLPs' _nlp_* warm starts and path state, and the
  N-price loop's state, are restored before each shock and after the base re-solve.
- DE11's base re-solve now deviates by 0.0035 kt, and the next baseline equals the calibrated base.
- The Hessian cache key carries the measurement ("shocks-from-base"), so every Hessian is measured again.

**Supply audit (K74; docs/dev/ARCHITECTURE_REFACTOR.md 5.1b):**
- S6: a crop's nutrient need per ha follows its yield as in CAPRI's fert/fertned.gms.
  - The main-output part is linear in the yield. The straw part follows the scenario's yield shifts only;
    supply/endog_yields.gms leaves straw unchanged.
  - Crops at fertned's floor (15 kg/ha) or cap stay fixed.
  - The model used sqrt(yield ratio) on the whole need. CAPRI's SQRT in NUTNED_ acts on the technology variants'
    yield factor, not on yield changes.
  - The shares per CAPRI region, crop and nutrient come from CAPRI's 2030 dump (straw yields, need, the bounds). Built
    by build_npk_balance_2030.py, with CAPRI's straw content and caps read from the vendored envind/gascoeff.gms and
    fert/fertpar.gms. Columns main_share and straw_share were added; every other column is unchanged.
  - One function, capri_mod.fert.npk.need_yield_factor, is used at every site: the NLP's NUTNED_ per nutrient, the N
    row, the mineral caps and floors, the accounts, the inner distribution and the P balance.
  - Setting fertiliser.need_yield_rule; "sqrt" restores the old rule.
- S7: the crops' input costs follow their yields as in CAPRI's capmod/define_inputs.gms.
  - For each directly yield-dependent input i: f_i x cost_i x G x TF_I x (rho - 1). f_i is from inputs/yieldIY.gms
    (vendored); G is CAPRI's 2030 / 2017 yield growth, bounded 0.5-1.5 as CAPRI.
  - PLAP and INPO use the Green Deal's TF_I.
  - It applies after the scenario's yield shifts and after the price response.
  - New columns yd_rest/yd_plap/yd_inpo_eur_ha and yield_growth in plant_protection_cost.csv. CAPRI's 2030 yields
    extracted to capri_data/sources/capri_res/yild_2030_ref.csv.xz. The other columns are unchanged.
  - Setting supply.yield_dependent_inputs.
- S8: the permanent-grassland rule's multiplier at calibration is CAPRI's assumed dual, |arable rent - grassland
  rent| (supply/prep_cal.gms l. 118-131), instead of zero. Setting supply.perm_gras_cal_dual.
- S9: catch crops count on the ecological set-aside row at CAPRI's weight 0.3 where the NLP's winter-cover option is
  present.
  - The base gap includes CAPRI's 2030 catch-crop share.
  - ISET, GSET and TSET have no area in CAPRI's 2017 or 2030 data, so SETA = FALL + VSET at weight 1 is CAPRI's own.
- S10, landscape floor: idled histosols count on the landscape floor (CAPRI's setaFallow). The floor's SETF is
  FALL + VSET, the model's SETA (checked in CAPRI's 2030 dump).
- S10, crop diversification: under the floor, the diversification limit is lowered by CAPRI's formula
  (pol_input/greendeal/landscape.gms l. 75-90).
- S5, cost base: in the NLP form, the fertiliser options' cost is charged on the fertilisation block's N purchases
  (CAPRI's GHG_Mit_Cost_: - cost x v_netPutQuant(NITF)). Their calibration uses the base purchases.
- S5, curvature: CAPRI's pmpParSqr (ghgMiti.gms l. 1016-1035).
  - The fertiliser saving, valued at the member state's NITF price, is in the curvature:
    + nmE x p x ((1 + nmE m1)^-2 - (1 + nmE m0)^-2) / (m1 - m0), with nmE = NMIN + EmiCalmin. EmiCalmin is the
    inhibitor's literature side effects on the base mineral losses.
  - The curvature turns non-positive in 96 region-options, mostly precision farming (NMIN about 0.5). CAPRI's total
    cost with the convex endogenous saving has its stationary points at both shares. The NLP form keeps these options
    as CAPRI does; the conic form leaves them out (registered).
  - Setting supply.fert_slope_with_saving, OFF by default since 25 October (K77): together with the cost on the purchases
    it moved the 2030 baseline off its initial shares (FR10 precision farming 0.44; run r128, EU 9.6%).
  - Switches for the parts without one: supply.fert_cost_on_purchases (cost base) and supply.eco_setaside_catch_crops (S9).
  - This replaces the registered note that the term "cancels": it does not. The NLP's fertilisation block carries the
    convex saving, and the curvature has to offset it.

**Market audit (K73):**
- M10: a tariff change applies to price plus transport cost of the importer's external flows (CAPRI impPrice_), per
  importer region.
  - tc column added to bilateral_flows_*.csv by its builder; every other column of every bilateral file is identical.
  - The EU, EU27 or an EU region maps to the EU rows.
- M7: welfare is labelled EUR million, with the base domestic price as base.
- M5 (implemented; its run is pending): each member state's raw milk follows its own milk price inside the market,
  through the measured Hessian per member state.
  - It is cleared against its dairies in the dairy block, jointly with the young-animal markets.
  - The member state's milk price moves the other products' and the young animals' supply.
  - Setting market.milk_in_market.
- The market supply Hessian's cache key now includes the rules above, so it is measured again.

**Tests:** fast suite 150 passed (53 min: the tests' Hessians are measured again under the new cache key).

## 24 October 2026: the mineral-cap exemptions found by cause (K71); every patched input rebuilt by its builders (K70); the CAPTRD variance floor; the market split by block

**K71, mineral caps.** The blanket fallback (every mineral cap of a failing region raised to 1.1 x base) is gone.
- Cause, traced in BG33: CAPRI's organic rule (organic_minfert_redu.gms) caps a group's mineral N at
  baseline x (1 - its conversion). Bulgaria's permanent-crop conversion is 79.5 points (organic_targets.gdx), so
  PERM's cap falls from 10.4 to 2.1 kg N/ha. Its need net of own residues is about 7 kg/ha of effective N, and its
  manure prior (0.002 kg/ha, bounded at 1000 x the mode as in CAPRI's prep_sim.gms) cannot supply it.
- r101 did not hit this because zero-level permanent crops could enter the group and enlarge its capped area. They
  can no longer do so (absent_activities_fixed, CAPRI's rule).
- Now: after the widened duals, only the groups concerned are exempted, one at a time, at their baseline
  (fertiliser.exempt_cap_factor = 1.0, CAPRI's p_checkSmallMine level). The set is pruned to the smallest that solves
  and recorded as nlp_relaxed ("caps:PERM").
- Single-region tests: PERM in BG32, BG33, BG34, BG41, BG42, FI19, FI1C; PERM+ROOF in HR04 and LT01; NL12 none.
- Also fixed on the way: after a relaxation, the ammonia-fixed re-solve used the strict spec.

**K70, inputs without a builder.**
- `tools/build/build_supply_elasticities_regional.py`: PELA 2005 own-price slice with CAPRI's upper-bound rule;
  reproduces the file.
- `tools/build/build_patched_inputs.py`: runs the seven builders that patch yields.csv, producer_prices.csv and
  armington_params.csv, in their order; `--check` reproduces all three and every other file they write.
- `manure_n2o_tech.csv` rebuilt by build_manure_n2o: 29 rows added (AirPurCovHigh for pigs in 15 EU regions, offered
  by ammonia_tech_model.csv, missing from the old file); all other rows unchanged.
- New open issue K72: 146 of the 248 cells of armington_params.csv have no builder (eta and eps of about 30 products
  are round numbers of unrecorded source).

**CAPTRD-MOD.** The stored error variance's floor is (0.05 x |wAve|)^2, a variance, instead of CAPRI's 0.05 x |wAve|
(CAPRI-ERROR-FIX; `captrd.variance_floor_squared`; no effect on results until Steps 2-3 are ported).

**Architecture (docs/dev/ARCHITECTURE_REFACTOR.md).**
- Stage 1: `market_module.py` (3,243 lines) split by block into `calibration.py`, `biofuel.py`, `dairy.py`, `feed.py`,
  `demand.py`, `processing.py`, `supply.py`, `bilateral_solve.py` (mixins of MarketModule) and `equilibrium.py`; code
  unchanged. Gate: the Farm-to-Fork run r111s equals r111 within 1e-10 (`tools/check/compare_pickles_exact.py`).
- Stage 2a: `capri_mod/market/inputs.py` (MarketInputs), the market's data adapter, is the only market code that
  reads files; it uses the model's data directory and base year (the blocks read a fixed capri_data/2017 path
  before). Eleven loaders that silently switched a block off on any error now stop the run. Test
  `capri_mod/tests/test_market_layers.py`. Gate: run r111a equals r111 within 1e-10.

**CAPRI-claim audit of the market (docs/dev/ARCHITECTURE_REFACTOR.md section 5.1; table
docs/dev/audit/market_claims.csv).** 75 claims: 23 verified, 16 registered, 15 unregistered differences,
17 unsourced, 4 unverifiable (KNOWN_ISSUES K73). The project lead's decision: every item that is not a verified port
is brought to CAPRI's equations, inside the layered structure (section 6).

**Conformity step 1 (M1, M8, CET yields; run r112).**
- Food demand: consumer prices move with CAPRI's Armington price (Cpri_ = Arm1P + margins): ARM1P0 x (ratio - 1)
  instead of the model's base world price x (1 + AVE). ARM1P added to gl_demand_goods.csv (build_gl_demand.py;
  CAPRI's RMS_TO_RM now in capri_data/shared/rms_to_rm.csv).
- Processing (ProcNQ_): H x ARM1P0 x (ratio - 1) per behavioural region (processing_nq_hessian.csv gains arm1p_x,
  arm1p_y).
- Crushing per behavioural region (new processing_seeds.csv, build_processing_seeds.py): margin = - seed ARM1P +
  oil and cake PPRI x their CET yields (ProcMargO_, procYield_ with p_rhoProc 0.01); ProcFudge_ (a smooth max(q, 0))
  instead of the 1%-of-base floor; output = crush x CET yields. Exact at base (7.5e-12).
- Run r112 (Farm-to-Fork 2030, default settings): converged in 11 iterations, no conic fallbacks. Against r111: milk
  price +23.3% (r111 +24.6), oilseed price +13.9 (+14.5), vegetables and permanent crops +13.2 (+13.9), cereal
  +11.9 (+12.1), beef +18.0 (+17.5); herds and environmental aggregates within 0.5 points.

**Conformity step 2 (CAPRI's Armington balance ArmBal1_; run r113).** Use = HCON + FEED + PROC + BIOF per region,
split by CAPRI's 2030 components (new use_components.csv, build_use_components.py; HCON + FEED + PROC + BIOF
reproduces CAPRI's ARM1 within 1e-4). Each component has its own equation where CAPRI has one and is fixed where CAPRI
has none. The generic own-price response QD0 (P/P0)^eta on the rest of use is gone, and with it the use of the eta
column of armington_params.csv, the FAO_agg EU elasticities (audit M2) and the EU p_ElasDem medians. At base the
demand equals the old one within 8e-11. Raw milk outside the EU stays a pooled world market with fixed use (CAPRI:
not traded, cleared in its dairy blocks; recorded as M11).
- Run r113: converged in 12 iterations, no conic fallbacks; every EU aggregate within 0.2 points of r112 (beef price
  +18.2 against +18.0). PT30 needed the widened inner-model duals (new).
- Removed as unused (orphans under ArmBal1_): the eta, sigma and rho2 columns of armington_params.csv (the market
  reads CAPRI's p_rhoArm1/2 from armington_rho.csv; eps stays), eu_demand_elas_overrides.json,
  fao_demand_own_elas_eu.json and tools/build/build_demand_elas_capri.py; the builders no longer write those columns
  (build_patched_inputs.py --check reproduces the files); the tests of tobacco and textile crops check CAPRI's
  processing functions instead of the removed overrides.

**Supply audit (docs/dev/ARCHITECTURE_REFACTOR.md 5.1b; docs/dev/audit/supply_claims.csv; KNOWN_ISSUES K74).**
145 claims: 48 verified, 60 registered, 17 unregistered differences, 13 unsourced, 7 unverifiable.
- S1 fixed (run r114): with feeding inside the regional model the animals' net revenue no longer gets the feed-price
  change, which the model's feed purchases already carry (CAPRI costs feed once, QUADRF_). Run r114: converged in 11
  iterations; livestock prices 0.3-0.4 points lower (pork +29.5 against +29.9, beef +17.9 against +18.2), herds
  0.1-0.2 points higher; other aggregates unchanged. The double count was small in Farm-to-Fork because the EU feed
  bulk prices move little (cereal bulk 0.93-0.97 of base, protein bulk about 1.0).
- S3/S4 (and the plant-protection and other-input part of S11): CAPRI's form of the Green Deal input changes
  (SupplyModule._apply_greendeal_input_changes; organic_io.gms, conventional_io.gms, define_inputs.gms). One regional
  change per input on every activity: plant protection -o_R with the organic target alone, -r overall with the
  pesticide target; other inputs +(r - o_R), animals included; the organic crops' other inputs topped up by
  2 x their crop target x their fuel cost. CAPRI's organic crop set and crop targets (no grassland, fodder, other
  oilseeds or minor crops; Portugal has no arable or permanent-crop target in CAPRI's data), and the organic yield gap
  only on the grouped organic crops with a gap estimate, borrowing CAPRI's Central-European value where the region's
  macro-region has none (organic_area.gms l. 176-181; was a flat 20%, ORGANIC_YIELD_GAP, removed). Replaced: +100% other inputs on converted land, +50% x the
  conventional share, PLAP cut per crop, and the parameters ORGANIC_OTHER_COST_RISE, PESTICIDE_OTHER_COST_RISE and the
  fallback shares OTHER_COST_SHARE, PPP_COST_SHARE.
  - Data: plant_protection_cost.csv's other-input cost per ha now includes its unit value (it was CAPRI's bare
    coefficient, about 20% low; median ratio 1.25); new columns eful_eur_ha, eful_inpo_eur_ha and, for the animals,
    inpo_toin_share. crop_cost_shares.csv keeps only fert_cost_share (the other two columns had no use left).
  - Two CAPRI code errors corrected by default, each with a parity switch (DEPARTURES_FROM_CAPRI):
    supply.greendeal_inputs_keep_tech_change (the compile-time scenAugmentsTechChange off replaces the 2017-2030
    input-saving progress) and supply.organic_topup_at_fuel_cost (the top-up valued at INPO's unit value).
  - Registered: the changes act on CAPRI's 2017 coefficients (not its simulation-year ones, which also carry the
    yield-dependent input adjustment). The fertiliser side of the organic target keeps the model's crop mapping.
  - Runs: r116 (S3/S4) and r117 (S3/S4 + M6) do not converge in 25 iterations (KNOWN_ISSUES K75). Cause found: from the
    10th iteration Brittany's warm-started NLP ended at a worse stationary point (livestock at its lower bounds,
    objective 9% worse, reported as solved) and stayed there; a cold start finds the better optimum every time.
    Safeguard supply.nlp_warm_check (0.01): such a warm result is checked against the other starts and the lowest
    objective kept. Run r118 (S3/S4 + M6 + check): Brittany as in r115; against r115 crop prices +0.7-1.0 points,
    beef +1.9, pork -1.2, milk -0.3; crop production -0.5 to -0.9, beef -1.2. Still not converged: Portugal's
    member-state milk gap 0.0051-0.0065 from the 11th iteration, drifting with the beef premium (K75). Not accepted
    as results yet.

**Market, 24 October (continued).**
- K75, young-animal markets inside the market (CAPRI's yaniMarket_ with the market supply functions): the market supply
  Hessian gets young-animal rows and columns (calibrate_supply.gms l. 437-458), the market clears the young-animal
  prices with the products in every evaluation (MarketModule._yani_clear), the outer loop passes them on with the
  products' adaptive step; market.market_supply_nq switched to CAPRI's setting (true), young_animals.in_market = true.
  Raw milk enters the supply functions at the models' price (its trade-system ratio is the pooled world ratio).
  The Hessian is measured once per baseline (50 shocks, 49 min on 2 cores) and cached. Run r123: young-animal
  imbalance 0.0004 at the 15th iteration; 25th iteration equal to r119 within 0.1 point; still not converged
  (Portugal's milk gap 0.0053-0.0068, a late calf-price creep; K75).
- M11 fixed (run r115): raw milk outside the EU is no longer one pooled world market. Each region with a dairy block
  clears its raw milk inside the block (ProdNQ_ against DairyNQ_), supply and use carrying the block's quantity; a
  region without a block keeps its base. Run r115 equals r114 within 1e-10 in every stored result: the pooled
  raw-milk market fed nothing else (the EU and Norway take their blocks' prices; the dairy blocks see product prices).
  From run r116 the region's reported raw-milk price is its block's, and the run file stores raw milk per region.
- M6 fixed (run r117, not converged: K75): feed_bulks_no.csv rebuilt with Norway's feed rho capped at 2.0 (arm/market1.gms l. 98; FCER and FPRO 6 -> 2,
  FENE 5 -> 2); the other feed-bulk files are unchanged.

**Tests:** fast suite 136 passed; pipeline tests 23 passed, 1 skipped.

## 23 October 2026 (evening): the proxy removals; CAPRI's Pillar II budgets; CAPTRD-MOD Step 1

**Proxies removed (docs/dev/PROXY_AUDIT.md, "Status after the removal").**
- **Land:** the land-supply fallback is gone, along with land_supply_elasticity, land_expansion_cap, land_inner_max
  and land_tol. Land moves only through CAPRI's land market, which is active in 235 of 248 regions; the other 13 have
  no farmland. The outer loop's land criterion became the regional N-balance price (outer_loop.nbal_update_tol).
- **Policy:**
  - the payments engine takes CAPRI's 2030 budgets per scheme (CEILVAL: DPPIL1, DPRD_LFA, DPRD_N2K, DPAE, DPNAT,
    DPTOTAL) and the per-activity premium split (PRME by scheme). Files: cap_ceilings_2030.csv,
    premium_scheme_shares_2030.csv;
  - Pillar II scenario changes act through per-region premium factors;
  - InterventionSystem, PaymentType, DirectPaymentScheme, EcoScheme and the participation-rate presets are deleted.
  - CAPRI's intervention stocks are not active in its 2030 data (PADM and INTM Eps), so nothing was ported.
- **Data:**
  - animal yields rebuilt per model head;
  - N exported in animal products: CAPRI's coefficients (livestock_n_export_coef.csv);
  - crushing: CAPRI's parameters (crushing_parameters.csv);
  - non-EU supply: CAPRI's elasticity where CAPRI has one, else none;
  - member-state codes in one CSV;
  - the land-market data moved from JSON to CSV;
  - the fertiliser module was deleted.
- **Tests:** the elasticity provenance test follows the "no literature defaults" rule. A cell without a CAPRI value
  is NaN and labelled NO_CAPRI_VALUE.

**CAPTRD-MOD started (docs/dev/CAPTRD_MOD.md section 12).**
- New package `capri_mod/pipeline/captrd`:
  - `step1.py`: CAPTRD's trend estimator and statistics;
  - `timesets.py`: CAPTRD's time sets.
- Parity references in `capri_reference/`, built by two new tools:
  - CAPREG's time series (35 countries, 35.3 million records);
  - CAPTRD's own results, results_1770.gdx.
- On CAPTRD's own estimation data the port reproduces Step 1 for 99.78% of 96,478 comparable series.
- **CAPRI code error found and confirmed:** series with 2–4 observations get Step1 = 0 (estimate_trends.gms
  l. 160-171). It is corrected by default (CAPRI-ERROR-FIX, docs/dev/DEPARTURES_FROM_CAPRI.md), with
  `captrd.short_series_grid_as_coded = true` for parity.
- The listed "BASYRS5 spans 7 years" defect is not one in the reference configuration: the window is five ex-post
  years.

**Tests:** six tests relied on behaviour removed with the proxies and were updated:
- the bare SupplyModule reference, now K68;
- the default elasticities;
- the feed share cap of 0.98;
- one supply solve per run, since the land loop is gone: the split columns enter from the second solve;
- the solver-scale reproducibility tolerance.

**Fixed after the package (23 October 2026, night):**
- **K68:** the activities' calibration now carries CAPRI's land rent, so the plain supply solve reproduces the base
  (within 0.01 kha on DE11, DE14, FRH0, ITC4).
- **EE00 SUGB yield:** the unsourced 500 t/ha is set to 0 (docs/dev/DATA_FIXES.md).

- **K69 solver error:** the CAP crop-diversification index (a Shannon index with logarithms) left out the
  zero-level activities; with them fixed at zero, IPOPT's trial steps took the logarithm below its floor. With
  CAPRI's setting (`absent_activities_fixed = true`) a 2030 baseline then runs without invalid values (24 regions had
  them). Full run r109 under way.
- **tools/ reorganised** (tools/README.md):
  - new folders build/ run/ check/ gams/ lib/, with `tools/lib/paths.py` to find the repository root and tools by
    name;
  - 18 tools removed (superseded exports, report generators, broken diagnostics, applied one-off migrations,
    builders of unread files), together with 3 orphan data files;
  - every reference updated (218 files).
- **Data pipeline, step 2 of the CAPTRD-MOD plan** (docs/DATA_PIPELINE.md):
  - the Eurostat adapter (SDMX-CSV) and the FAOSTAT adapter (bulk files, chunked);
  - the store (raw files, Delta tables), the manifest with checksums, and the command line
    `python -m capri_mod.pipeline`;
  - the catalogue of COCO's inputs: 108 datasets mapped from CAPRI's code, checked live;
  - tests offline on real samples, plus live tests on request.

**K69 fixed:** absent activities are held at zero as in CAPRI (default `absent_activities_fixed = true`). The
permanent-grassland and crop-diversification rules leave them out. Reference run r110 converges in 11 iterations,
with no conic fallbacks, and every EU aggregate is within 0.8 points of r101. Open: more regions relax the mineral
caps (K71).

**Earlier state (before the fix):** the Farm-to-Fork 2030 runs (r103, r105) stop at 25 iterations unconverged.
- **The symptom:** the EU sugar price cycles with period three.
- **The cause:** zero-level activities enter freely once the literature elasticities are gone. Estonia's sugar beet
  jumps 0 → 171 kha on an unsourced yield of 500 t/ha; 88 zero-level activities enter in r105.
- **What was tried:** CAPRI's setting (absent_activities_fixed = true, r108) brought back the NLP degeneracy recorded
  for that departure (NaN in the constraint function), so the run was stopped.

## 23 October 2026 (afternoon): the breeding options' calibration as CAPRI's; one settings file; no presets without a source

The project lead's requests: "fix everything and go to next"; then, on the settings: "no proxies, find the data or get
my help" and "follow capri apart the errors and then we describe the difference".

- **K67 F2: the animal options' PMP slope nets CAPRI's cost-saving drop.**
  - CAPRI: pmpParsqr = max[floor x |c|, c (relSubs1 - relSubs0) - (costsaving0 - costsaving1)] / (MaxShare -
    IniShare) (breeding.gms l. 447-458; low_n_feed.gms l. 265-272; line_nitr.gms). costsaving0 and costsaving1 are
    the options' marginal values in CAPRI's two calibration runs (ini, and max with every breeding, supplement and
    low-N feed option at its maximum share).
  - capri-mod left the drop out, under a registered deviation whose reasoning was reversed: the planned slope is the
    total curvature of the option's net cost, of which the model's own fall is a part, so leaving it out counts that
    curvature twice.
  - Now column `dsav` of genetics_, lownfeed_ and supplement_effects.csv: CAPRI's drop from its runs
    (capri_costsavings_2030.csv), per model head adopting (tools/lib/_capri_costsavings.py: sum over the CAPRI members
    of MaxShare x (M0 - M1) / (capri_level_ratio x sum of MaxShare x LEVL)), per unit of the technology parameter.
  - Median effect on the planned slope: nitrate -24%, low-N feed -8%, linseed -2%, genet_eff +28% (its marginal value
    rises towards the max run).
  - The drop is CAPRI's model's, not capri-mod's: capri-mod's own max run would be the self-consistent alternative (not
    built; stated to the project lead).
- **K67 F3: the breeding options' cost floors per place.** CAPRI's floors (2 and 20 EUR) are per animal place; they
  are now converted per model head with the stock factor over capri_level_ratio, as the ammonia options' costs (K63).
- **K67 F4: adoption of the animal options as CAPRI reports herd shares.**
  - Share of the eligible herd in livestock units: results['adoption_lu'], with CAPRI's LEVW / LEVL per model head in
    the new capri_data/2017/supply/livestock_units.csv (tools/build/build_livestock_units.py).
  - The baseline is read from the baseline run, and the MaxShare ceiling is shown in brackets (tools/check/compare_runs.py).
- **Runs** (Farm-to-Fork 2030; mean absolute deviation from JRC121368, 20 indicators):

  | Run | PMP terms | Deviation | Iterations | Minutes |
  |---|---|---|---|---|
  | r99 | CAPRI's 2030 terms (default) | 4.89 (r97: 4.97) | 15 | 34 |
  | r100 | recipe | 5.03 (r98: 5.02) | 11 | 28 |

  - Every indicator moves by less than 0.7 points.
  - Low-N feed covers 42.7% of manure N (r97 42.5%), or 65.4% of the eligible herd in livestock units.
  - Breeding stays at its cap, 0.2% of the eligible herd.
- **K66 checked without CAPRI's regional results** (the project lead has no CAPRI Farm-to-Fork results to export).
  - The farmland expansion is broad: regions with N prices of 1-10 EUR/kg give +3.1 of the +6.0 points (r97, land
    types), regions above 100 EUR/kg 0.7.
  - Forest falls by 16.7 Mha, of which about 10 to farmland and 7 to other land, through the cross terms of CAPRI's
    own land-type matrix.
  - capri-mod's land market is CAPRI's Trustee_land form, with ARTIF fixed and the total-land row an inequality; both
    differences would make it expand less, not more.
- **One settings file** (the project lead's decision, 23 October 2026).
  - Every run switch, tolerance, iteration limit and algorithm choice is in capri_mod/settings/defaults.toml: 157
    keys in 10 sections, each commented with CAPRI's equivalent.
  - The code reads them through `setting(...)` class attributes, so assigning to one is an error. There is no
    second default: the class duplicates and getattr fallbacks that disagreed are gone. Nothing is carried by hand
    to a projected model: ProjectionModule.CARRIED_SETTINGS is removed.
  - This fixes a bug the inventory found: `--no-gl-demand` had no effect in 2030 runs.
  - The 14 model_setting rows left model_parameters.csv; the run tool takes --settings FILE and --set key=value, and
    writes the effective settings next to each result (<out>.settings.toml).
  - docs/dev/SETTINGS_INVENTORY.md and .csv list every setting and constant with its home.
  - **Behaviour-neutral, checked**: 2030 Farm-to-Fork on four regions through the projection (CAPRI's terms and
    recipe) gives 0 differences against the code before; the full runs r101 / r102 reproduce r99 / r100 to the last
    digit (activities, prices, accounts, metadata).
  - One consequence for a SupplyModule built without CAPRIModel (tests, a few tools): it now runs with the model's
    settings (land market on, CAPRI's land rules, ammonia options); before, RegionalSupplyModel's own class defaults
    (off) held there until a CAPRIModel overwrote them. Two tests of the fallback land supply set the old values
    explicitly.
- **Tests**: 160, all pass (27 minutes). New: test_option_costsaving_drop_follows_capri,
  test_settings_layer_is_the_one_source_of_run_settings.
- **Departures from CAPRI's settings described** (docs/dev/DEPARTURES_FROM_CAPRI.md).
  - Two corrections of CAPRI code errors kept (CAPRI-ERROR-FIX): AD on dairy cows' CH4, and the sign of the application
    options in LEACHN_.
  - Five defaults that differ from CAPRI's for practical reasons are marked DEPARTURE and are to be switched one at a
    time, with a full run after each: the EU trade blocks, the market supply calibrated to the supply models, fodder
    at its shadow price, absent activities without a variable, and the cattle member splits (K65).
- **Deleted** (the project lead's decision: no presets without a CAPRI source, no orphans).
  - Scenario presets: CAP_REFORM_2030, WTO_LIB, CAP_2023_2027, N_LIMITS_TIGHTER, WTO_FALCONER, GREEN_DEAL_F2F.
  - Unused or wrong code: capri_mod/data/capri_reference.py, definitions.BASE_YEAR (2012), PROJECTION_YEARS,
    PROCESSING_OUTPUTS, NTM_AVE_PCT, utils.calibrate_demand_elasticities, and the uncalled Armington premium with its
    three parameters.
- **Proxy audit** (docs/dev/PROXY_AUDIT.md: 105 items):
  - 28 are never reached and go, with a loud failure in their place;
  - 4 are CAPRI's own numbers and get their citation;
  - 12 are to be replaced with CAPRI data already in the workspace;
  - the rest are CAPRI-form rewrites or the project lead's decisions.

## 23 October 2026 (night): CAPRI's cap on the breeding options; oilseed codes; the young-animal markets' exact response; tolerances as parameters

The project lead's request: "Fix tests, the still open issues and the cattle activities with their own levels and the
young-animal markets by sex".

- **Breeding options capped as CAPRI's** (K67).
  - CAPRI caps every breeding option at MaxShare 0.002 unless %fixGenet_eff_to_iniValues% is off (envind/breeding.gms
    l. 65-77; only its agora policy files set it off), lowered to its max calibration run's level where smaller
    (l. 375-379).
  - tools/build/build_genetics_effects.py used MaxShare 1: higher ruminant efficiency covered 79% of non-dairy ruminants
    under Farm-to-Fork.
  - Now column max_share in genetics_effects.csv, applied by the endotech setting fixGenetToIni: 1 in star 3.0's and
    the JRC121368-era settings, as CAPRI's default; 0 restores MaxShare 1.
  - The builder also read the cattle file's member-split rows for the heifers' eligible share (0.97 instead of 0.13);
    now it reads the intensity pair's row. The delivered file predates those rows, so no run was affected.
- **Low N feed** (42.5% of manure N against Table 17's 0%): checked against CAPRI's code (low_n_feed.gms). Its effects,
  costs, eligible shares and calibration are CAPRI's star 3.0. Its adoption follows from the N-surplus duals (K66).
  Table 17's 0 cannot be reproduced from star 3.0's code.
- **FRH0's set-aside and the farmland expansion** (K66, open).
  - The per-hectare N target is CAPRI's e_SURTOTHa (surplus over the current land types), so extra land dilutes the
    surplus and the land market supplies it.
  - EU UAA +5.5% against CAPRI's +3% (now reported by tools/check/compare_runs.py as "UAA", outside the 20-indicator mean).
  - Where the target binds at extreme prices, forest and other land convert (BE33 +71%; BE32, BE35, NL23).
  - Not changed: the rule for which regions get JRC121368's 36% cut waits for CAPRI's regional Farm-to-Fork results.
- **Young-animal markets per sex** (K65, narrowed, still off).
  - The price update can take each region's response from its solved NLP: `CapriRegionalNLP.response`, the KKT
    sensitivity in the active rows' null space, and `RegionalSupplyModel._yani_response`.
  - Checked against finite differences (FRH0, cattle goods within 1%) and on 12 regions (0.005 reached in 8
    iterations).
  - It is used only with the cattle member splits on, so default runs are unchanged.
  - The full Farm-to-Fork run (r96) still did not converge: the male calves' price rose above 6 x base, the female
    calves' below zero.
- **Oilseed product codes** (the project lead's question): PROCESSING_OUTPUTS and FEED_ITEMS (capri_mod/data/
  definitions.py) and the cake columns of feed_requirements.csv used RAPM, SUFO, SUFM, SOYM, codes of no market. They
  now use CAPRI's RAPO / SUNO / SOYO (oils) and RAPC / SUNC / SOYC (cakes), as the market and crushing do.
  - No results changed: the lists were read only by a test (which exempted those codes, now none) and by a fallback no
    region uses.
- **Convergence tolerances as parameters**: OUTER_TOLERANCE, SUPPLY_GAP_TOL, LAND_UPDATE_TOL, MANURE_POOL_TOL,
  YANI_TOL, BASE_CAL_TOL in model_parameters.csv (were constants in model.py); same values. Moving all settings into
  one settings file is agreed as the next step.
- **Full runs** (Farm-to-Fork 2030, two workers; mean absolute deviation from JRC121368, 20 indicators):

  | Run | PMP terms | Deviation | Iterations | Minutes | Breeding (milk yield / ruminant efficiency) |
  |---|---|---|---|---|---|
  | r97 | CAPRI's 2030 terms (default) | 4.97 (r94: 4.62) | 11 | 27 | 0.0% / 0.2% (r94: 15.5% / 78.7%) |
  | r98 | recipe | 5.02 (r95: 4.69) | 11 | 28 | 0.0% / 0.2% |

  The change in deviation is the breeding cap. The milk price rises more (+25.2 against +20.9; CAPRI +1.5) and enteric
  methane falls less (-10.6 against -11.9; CAPRI -14.6). Other indicators move by 1.3 points at most.
- **Tests**: all 158 pass (22 slow), 27 minutes. Test-time review (the project lead's request):
  - The slow tests take most of the time: the ten slowest about 800 s of the 1,600. Each checks a different mechanism
    (worker-process identity, the two N-target relaxations, set-aside, projection identity and 2030 reference,
    Norway, the fertiliser distribution, the P accounts, the organic and pesticide targets), so none is a duplicate to
    drop.
  - Two were trimmed without losing what they check: the parallel-solve identity on two regions instead of four
    (112 to 95 s), the set-aside requirement on two outer iterations (77 to 58 s).
  - The larger saving would come from sharing cached baseline runs between tests, a next step with the settings
    work.

## 22 October 2026 (evening): labour accounts; CAPRI's set-aside split; CAPRI's cattle activities and per-sex young-animal markets (built, off: K65); the CAPTRD-MOD design

The project lead's requests: "can you do both?" (labour accounts and the set-aside split), "ok proceed" (CAPRI's
endogenous cattle activities each with its own level), "ok" (young-animal markets per sex), then "Package now, fix
after" when those markets did not converge.

- **Labour accounts, as CAPRI's** (`results["labour"]`; tools/build/build_labour_setaside.py ->
  capri_data/2017/supply/labour_coef.csv).
  - CAPRI's GROF LABT = sum of LABT x LEVL / 1000 (million hours), with the family (LABF) and paid (LABP) parts.
  - Per model activity and region, from CAPRI's members (hours per CAPRI unit; animals per model head through
    capri_level_ratio). 2017 coefficients from the res_17 dumps; 2030 ones from CAPRI's 2030 reference, used at the
    2030 market year.
  - An account after the solve, as in CAPRI, where labour is an indicator, not a constraint of the supply model.
  - At the base points the regional totals are CAPRI's within 2%: 2017 DE11 20.60 against 20.66, FR52 115.1 against
    115.6, IT20 179.8 against 182.9; 2030 DE11 21.94 against 22.00, ES41 216.0 against 220.0.
- **CAPRI's two set-aside activities reported** (`results["set_aside"]`; set_aside_split.csv).
  - The model's SETA is CAPRI's VSET (voluntary set-aside) and FALL (fallow), which differ only in premium and
    labour.
  - Reported split: VSET = s X0 + w (X - X0), FALL = X - VSET. Here s is CAPRI's VSET share and w = q_FALL /
    (q_VSET + q_FALL), the share of a common change CAPRI's own PMP terms give VSET (technology blocks collapsed;
    2017: the recipe's 2017 terms, as CAPREG's file holds one technology's term).
  - Premiums and labour follow per activity.
- **CAPRI's cattle activities with their own levels, and the young-animal markets per sex: built, switched off**
  (KNOWN_ISSUES K65).
  - CAPRI optimises HEIR (replacement heifers) and CAMF, CAFF, CAMR, CAFR (calves) on their own, and clears young
    animals per sex (INPANI_).
  - Built:
    - split columns per CAPRI activity, each member bounded at zero, with PMP block E' diag(q) E
      (`RegionalSupplyModel.CATTLE_SPLIT_MEMBERS`, `cattle_split_hessian`);
    - the splits' rows in tools/build/build_cattle_intensity.py (young animals bought and sold per sex);
    - per-sex balances (young_animals_by_sex_2017.json);
    - the animals' herd terms grouped for the members (<stem>_animals_members.csv, tools/build/build_animal_pmp_capri_2030.py
      --splits);
    - the splits' response in the young-animal price update.
  - The Farm-to-Fork 2030 run did not converge with them:
    - r89 diverged (male calves x 8, female -1);
    - r90 (the splits' response added) fell only from 0.052 to 0.033 in six iterations;
    - r91 (Broyden update of the price Jacobian) oscillated in every good;
    - r92 (own-response scaling, kept as `CAPRIModel.use_yani_secant`, off) stayed at 0.035-0.05.

    Cause: the price update predicts the supply response from the PMP terms alone, which ignores binding constraints.
  - `RegionalSupplyModel.use_cattle_member_splits = False` keeps the validated state of r86 / r87: the intensity
    pairs only, pooled young-animal markets, and the default data files (unchanged, rebuilt identically by their
    builders).
  - Making the switch exact found one leak: the greenhouse-gas cost derivatives (supply/ghg_tax.py) looped over every
    split key in the data (a 1e-7 difference that, after four iterations, sent the non-convex supply models down
    another path). The switch now also covers that loop and the order of two sums and of the split's bound rows.
    Four regions, baseline plus three Farm-to-Fork iterations: identical to the last digit with the afternoon code.
- **CAPTRD-MOD design** (docs/dev/): the agreed design of the data pipeline and baseline projection layer
  (CAPTRD_MOD.md, a living document), the map of CAPRI's CAPTRD code with file:line citations (CAPTRD_MAP.md) and four
  state-of-the-art reviews (sota/). No model code changed by it.
- **Full runs** (Farm-to-Fork 2030, two workers, defaults; mean absolute deviation from JRC121368 over 20 indicators):

  | Run | PMP terms | Deviation | Iterations | Minutes | Against the afternoon's run |
  |---|---|---|---|---|---|
  | r94 | CAPRI's 2030 terms (default) | 4.62 | 12 | 30 | r86: every indicator, the EU activity levels and the young-animal prices identical |
  | r95 | recipe | 4.69 | 11 | 26 | r87: identical in the same way |

  - New accounts in these runs (EU27, baseline to Farm-to-Fork, CAPRI's terms):
    - labour 13,305 to 12,750 million hours (-4.2%; family -2.1%, paid -5.8%);
    - voluntary set-aside 2,762 to 10,109 kha, fallow 5,029 to 10,306 kha;
    - their premiums 745 to 2,242 and 899 to 2,001 million EUR.
  - r93, run before the GHG-cost leak was closed, converged in 11 iterations with indicators within 0.2 points of r86
    (deviation 4.64).
- **Open findings, unchanged by this work:**
  - FRH0's set-aside grows from about 5 to about 708 kha under Farm-to-Fork (about 36% of its UAA), with an N-surplus
    dual of 29 EUR/kg and pigs -66%. Not yet investigated.
  - Two technologies are adopted far above CAPRI's rates: higher ruminant efficiency (79% against CAPRI's 9%) and low
    N feed (43% against 0%).
- **Tests**: two adapted to the switch (the bull and heifer split test now also runs with the member splits on; the
  per-sex data test reads the per-sex file and checks it adds up to the pooled one).
  test_data_headers_are_ascii now exempts a provider's file kept byte for byte (<name>_original.csv: Statistics
  Norway's table, added this afternoon, has a byte-order mark and Norwegian headers). All 158 pass (22 slow), 26
  minutes.

## 22 October 2026 (afternoon): the recipe's land nest; Norway's pig census; ammonia options at base; 2030 curvature of the intensity splits

The project lead's request: "fix the land and open items".

- **Land-nest adjustment in capri-mod's own PMP terms** (K61; tools/build/build_pmp_recipe.py step 2b): CAPRI's
  p_landNestElasContrib (cal_land_nests.gms l. 729, trustee land market) and its use in forecast_activity_slopes.gms
  (l. 103-141) ported. The land types' posterior own-rent elasticities are recomputed from CAPRI's exported land
  matrices with the land owner's bordered Hessian (declare_calibration_models_for_land_supply.gms; CAPRI's estimation
  makes them an exact function of that matrix but does not export them); CAPRI's 2017 land matrices stored as
  capri_data/sources/capreg/pmp_quad_landtypes_2017.csv. CAPRI's literal share (the crop's level over ARAB + ANNC +
  ARAC) kept: it reproduces CAPRI's terms better than the share in ARAC alone (crops within 1% of CAPRI's: 2017 78%
  against 63%, 2030 62% against 42%; without the adjustment 68% and 49%). Effect on the model-form terms: permanent
  crops steeper (medians: olives +13 to +17%, wine +5 to +8%, fruit +1 to +6%), arable crops unchanged at 2030 (medians within 0.1%).
- **Inflation year of the recipe's 2017 terms**: 14 years of p_infl (CALYEA 2018), inferred from CAPRI's CAPREG terms:
  the group terms within 1% of CAPRI's in all 1,447 pairs (3% with 13 years). Recipe against CAPRI: activity terms
  within 5% 80.5% at 2030, 89.6% at 2017 (76.8%, 87.1% before). Still off: a regional tail in the estimated crops
  (docs/PMP_CAPRI_2030.md).
- **Norway's pigs by Statistics Norway's census** (K56): NO01, NO03, NO04, NO05 share CAPRI's NO08 + NO09 + NO0A pig
  herds by SSB's 2017 county census (sows: breeding pigs; fattening pigs: pigs slaughtered or sold live) instead of
  Eurostat's cattle shares (SSB's file, downloaded by the project lead, read by tools/build/build_ssb_pigs.py; the earlier
  transcription from ssb.no matched it in every cell); the project lead's 2020 file of pig places (SSB) is the check (it cannot separate NO01
  from NO03). NO04 now 0.54-0.56 of the pool (cattle key 0.42), NO05 0.09-0.10 (0.36). Changed: the four regions'
  herds and piglet net exports only (per-head coefficients are per territory group; rebuild checked file by file).
- **Ammonia options at their base shares without a policy incentive** (K63, closed): the poultry storage and spreading
  options that left their initial shares at the 2030 baseline (ITC4 broilers' covered storage 0.43, CAPRI 0) did so
  because the calibrated base is a saddle along the options' joint direction and IPOPT's interior start left it;
  CAPRI's costsavings0 (ammo_tech.gms l. 3366-3379) makes its base a first-order point and CONOPT stays there.
  `RegionalSupplyModel.amm_fix_without_policy` (default on) holds them at their base shares without an N-surplus row,
  mineral cap or emission tax, and re-solves with them held where the N-surplus row is slack - the conic form's rule.
  At the 2030 baseline every option in ITC4, DE94, FRH0, NL22 is at its initial share.
- **Intensity splits at 2030** (K61): CAPRI's 2030 p_pmpQuadTechn of DCOL/DCOH, BULL/BULH, HEIL/HEIH, GRAE/GRAI
  (tools/build/build_intensity_q_2030.py; the three intensity builders add q_<x>_capri2030 / _recipe2030 beside the base
  year's columns, which are unchanged) taken at the 2030 market year with pmp_source capri2030 or recipe. Medians
  2030 / 2017: dairy 1.8, bulls 1.4, heifers 1.3.
- **K13 (milk price)**: tools/gams/export_capmod_results.gms for the project lead: dumps CAPRI's CAPMOD 2030 result files
  (Farm-to-Fork / Green Deal runs, if present in the installation) - the data K13 needs.
- **Market flag (K64), fixed**: traced to Norway's tobacco row - Norway's supply models returned 6.4e-6 kt of tobacco
  (solver residue on an activity without a base level), which no trade flow could take, as Norway has no base
  production. CAPRI has no variable for such an activity; `RegionalSupplyModel.absent_output_cleared` reports the
  residue (|level| <= 1e-4) as zero. A bound row holding those activities at zero was tried first and dropped: it
  degenerated the NLP form's fertiliser block (EL62 fell back to the conic form, eleven regions relaxed their mineral
  caps, 82 minutes).
- **Full runs** (Farm-to-Fork 2030, two workers, mean absolute deviation from JRC121368 over 20 indicators):

  | Run | PMP terms | Deviation | Iterations | Minutes | Market |
  |---|---|---|---|---|---|
  | r86 | CAPRI's 2030 terms (default) | 4.62 (r83: 4.62) | 12 (14) | 32 (36) | converged (r83: flag) |
  | r87 | recipe, with the land nest | 4.69 (r85: 4.75) | 11 (11) | 28 (58, one worker) | converged (r85: flag) |

  No conic fallbacks; mineral caps relaxed in HR03, HR04, LT01 as before (r83 also PT11). Ammonia adoption at the
  baseline now at CAPRI's initial shares (covered storage 9.1% against 12.7% in r83 - CAPRI reports 14% in JRC121368
  Table 17 with its own weights; low-emission spreading 41.2% against 43.0%); Farm-to-Fork adoption within 1 point of
  r83 (histosol fallowing 21.9 against 21.0, higher milk yield 15.5 against 16.2, the others within 0.6).
- **Tests**: five new (recipe against CAPRI's terms, the land-nest elasticities, the 2030 curvature of the splits,
  Norway's pig split, the ammonia options at base - slow); all 156 pass (22 slow), 24 minutes.

## 21-22 October 2026 (night): CAPRI's 2030 PMP terms; ammonia option costs; milk price step

- **CAPRI's own 2030 PMP terms, as an option** (`--pmp capri2030`, `SupplyModule.pmp_source`; KNOWN_ISSUES K61,
  docs/PMP_CAPRI_2030.md). Exported from the project lead's CAPRI installation (`tools/gams/export_pmp_2030.gms`, 35
  countries; `tools/build/build_pmp_2030.py`) and transferred to the model's activities and regions:
  - crops (`tools/build/build_pmp_capri_2030.py`): technology terms collapsed per crop, group terms on the groups' levels at
    full size, territories aggregated exactly for a quadratic cost; Austria's crop supply elasticities move close to
    CAPRI's own simulated ones (rapeseed 9.7 against CAPRI's 12.4, our calibration 2.6; barley 3.0 / 3.4 / 0.9);
  - animals' herd terms (`tools/build/build_animal_pmp_capri_2030.py`; the intensity splits' curvature stays 2017);
  - feed-PMP slopes of the 2030 calibration (`capri_slope_2030`, `tools/build/build_feed_ration.py`);
  - the land market's 2030 land-type terms (`tools/build/build_land_market.py --year 2030`, whose 2017 mode reproduces the
    2017 file exactly).
  The groups can be switched separately (`--pmp-parts crops,animals,feed,land`). Default unchanged (our elasticity
  calibration) until the project lead decides. A first version of the animals' terms had a scaling error (herds 100
  to 25,000 times too steep; Farm-to-Fork deviation 11.4); found from that run and fixed, with a test.
- **capri-mod's own PMP calibration with CAPRI's recipe** (`--pmp recipe`, the project lead's request): the terms
  computed from CAPRI's estimates (estnlp VB, VD, PELA) and the calibration point's data as supply/define_pmp_terms.gms
  does (`tools/build/build_pmp_recipe.py --year 2030|2017`; transfer as for the exported terms). Against CAPRI's own terms
  (`tools/check/pmp_recipe_check.py`): 2030 77% of 11,694 activity terms within 5% (89% within 20%), 2017 against CAPREG 87%
  (97%), group terms 89% / 100%. Farm-to-Fork with it (r85): mean deviation from JRC121368 4.75 (CAPRI's exported
  terms 4.62, the elasticity calibration 5.30), 11 iterations. Not ported yet: CAPRI's land-nest adjustment. Why the
  elasticity calibration differed (`tools/check/pmp_elasticity_target_check.py`): it delivers its own targets; its targets and
  its capped cross terms left out CAPRI's within-group substitution.
- **Default PMP terms at 2030: CAPRI's exported terms** (`SupplyModule.pmp_source = "capri2030"`, the project lead's
  decision of 22 October 2026); `--pmp elasticity` and `--pmp recipe` remain.
- **Slow tests** (three failures, no model error): the set-aside test counted cells below 1 ha (German paddy rice
  1.3e-6 -> 0.0017 kha, a relative change of 1,379); the relaxed-target test's region NL12 now meets the tiered target
  by itself (since K59/K60: dairy cows -80% at 2017 prices), so the test forces a target it cannot meet; the land-rent
  test read the base model because `ProjectionModule._solve` did not record its projected model (now it does).
  Rerun: 3 passed. Fast suite after the night's changes: two tests updated (the 2030 matrix test now expects the
  animals' herd terms, merged into pmp_capri_2030 by the loader; the coverage test leaves out inputs declared
  `alternative_to` another, i.e. the recipe terms, not read by the default run), 130 passed. All 151 tests pass.
- **Ammonia options' cost basis (K63)**: per place of the model's heads (stock_factor / capri_level_ratio) and CAPRI's
  x 1000 for poultry's housing and air purification (ammo_tech.gms l. 153-157, 640-643). At the 2030 baseline every
  non-poultry option is within 0.04 of CAPRI's initial share (before: up to 0.37); poultry's storage and spreading
  options open.
- **Member states' milk price step (K62)**: CAPRI's step weights tried as default and not kept (Spain's milk price
  swung, gap 0.34 at the 9th iteration); the adaptive step stays.
- **Market flag (K64)**: the market's 1e-6 residual reported, not loosened.
- **Full runs** (all with Norway's pigs and K63; one or two workers as noted):

  | | iterations | minutes | mean deviation from JRC121368 (20 indicators) |
  |---|---|---|---|
  | Farm-to-Fork, our terms (r77, 1 worker, two runs in parallel) | 12 | 56 | 5.30 |
  | Farm-to-Fork, CAPRI's crop terms (r78, idem) | 11 | 61 | 5.11 |
  | Farm-to-Fork, all CAPRI terms (r83, 2 workers) | 14 | 36 | **4.62** |
  | Green Deal 2030, our terms (r79, 2 workers) | 14 | 32 | (no CAPRI result in hand) |
  | Green Deal 2030, CAPRI's crop terms (r80, 2 workers) | 10 | 29 | |
  | Green Deal 2030, all CAPRI terms (r84) | 16 | 39 | |

  Farm-to-Fork with all CAPRI terms against our terms: pork price +28.7 against +38.9% (CAPRI +43), poultry price
  +24.4 / +32.7 (CAPRI +18), milk price +21.4 / +29.7 (CAPRI +1.5, K13), pigs -18.4 / -21.5 (CAPRI -14.5), poultry
  -16.8 / -20.7 (CAPRI -16.5), cereal production -14.1 / -12.3 (CAPRI -15), GHG -18.4 / -19.2 (CAPRI -14.8).
- Two runs in parallel with two workers each exceed the workspace's 8 GB (a worker was killed and the run hung): run
  them one at a time, or with `CAPRI_WORKERS=1`.

---

## 21 October 2026 (evening): Norway's pigs

- **Norway's supply regions have CAPRI's pig herds (KNOWN_ISSUES K56).** Norway's regions NO01-NO07 had PIGS = PIGF = 0:
  `tools/build/build_capri_base.py` read the census total 'PIGS'.'HERD' and `tools/build_pig_split.py` set PIGF = total -
  sows, and CAPRI's Norwegian data (res_17NO) have no census total, only SOWS and PIGF HERD. `tools/build/build_norway_pigs.py`
  sets PIGS := CAPRI's SOWS HERD and PIGF := CAPRI's PIGF HERD through build_capri_base's region spec (imported): NO02,
  NO06, NO07 their own CAPRI region; NO01, NO03, NO04, NO05 Eurostat cattle shares of NO08 + NO09 + NO0A, a proxy for
  pigs inherited from build_capri_base (all their other items use it). Totals: sows 49.8, fattening pigs 451.4 thousand
  head (= NO000000's HERD).
- **Head definition.** Norway's PIGF head is CAPRI's fattening place (HERD), the EU rows' the census stock of non-sow
  pigs (DE11: 953.6 census, CAPRI PIGF HERD 604.1). Every per-head coefficient is CAPRI's regional total over the
  model's heads, so Norway's base totals are CAPRI's whatever the head: pork 139.76 kt (LEVL x PORK of SOWS 3.98 +
  PIGF 135.78 = NO000000's GROF PORK), manure N 9.18 kt (1.66 + 7.53), manure P2O5 and K2O 4.58 kt each (CAPRI's MANP
  = MANK for pigs), CH4, feed (FCER 401, FPRO 757 kt), costs, revenue, premiums, piglets (3.61 per fattening place a
  year). Norway's per-head values are not comparable with the EU's (pork per PIGF head 0.30 t, DE11 0.16 t);
  capri_level_ratio (model heads per CAPRI LEVL) is 0.28 for Norway's PIGF, 1 for its sows.
- **Files rebuilt by their builders** (`build_norway_pigs.py --rebuild`: build_shg_split's coefficient tables and
  steps, then build_npk_balance_2030.py and build_capri_level_ratio.py): animal_numbers.csv; livestock_output,
  _output_by_product, _revenue, _cost, _output_value, _product_value, _product_value_by_market, _premium coefficients;
  livestock_feed_coef.csv, feed_ration_2017.json, young_animals_2017.json (piglets); livestock_manure_n/p/k_coef.csv,
  livestock_ch4ent/ch4man_coef.csv; capri_level_ratio.csv. Only Norway's pig cells changed (checked against a copy
  of capri_data, tolerance 1e-9). `tools/build/build_manure_n2o.py` no longer reproduces manure_n2o_tech.csv (it would add 29
  AirPurCovHigh pig rows in EU regions); that file is kept as it was (its Norwegian rows are the same either way).
  Already complete for Norway, unchanged: nh3_factors_capri.json, ammonia_tech_model.csv, manure_housing_losses_2030.csv,
  manure_n2o_factors.csv, the 2030 trajectories (ratios). Norway has no rows in lownfeed_effects.csv for any animal.
- **Market: no code change.** NOR's supply per product is its supply models' output where they produce it
  (`MarketModule.supply_response`, `_align_sup_base`), so pork moves from CAPRI's market supply function to the supply
  models by itself, its Hessian under `market_supply_nq` is measured on them, piglets clear in Norway's young-animal
  market and its feed bulks follow its herds with the pigs. test_norway_market.py checks the herds, the per-head pork
  and manure N against CAPRI's totals, and NOR's pork = its supply models' in a baseline with NO01.
- **Found on the way**: the ammonia options' cost per model head was CAPRI's cost per place x DAYS/365, a model head
  counted as one CAPRI LEVL unit (Norway's fattening pigs, 0.28 heads per LEVL: 0.28 of CAPRI's cost; EU PIGF median 0.52).
  Fixed the same evening, KNOWN_ISSUES K63 (see the next section).

---

## CAPRI's land rents in the calibration; histosol fallowing; PMP structure; Norway's crushing (21 October 2026, afternoon)

- **Land rents as CAPRI** (docs/dev/LAND_RENT_CALIBRATION_PLAN.md, follow-up of K58). CAPRI takes the land rents as given
  in its calibration (supply/cal_land_nests.gms; prep_cal.gms l. 125-156 subtracts the "assumed land rent" from the
  activities' costs). `tools/build/build_land_rents.py` -> `land_rents_2030.csv`: D_AREA of ARAC, FRUN and grassland at CAPRI's
  2030 reference (248 regions; 27 take their member state's; non-positive values, not CAPRI calibration rents, are not
  used: grassland in 10 regions, PT20). At the 2030 market year the land market's constants are
  set at these rents (they were the model's own base duals) and the NLP calibration fixes the land balances'
  multipliers at them; the ridge stays for other undetermined pairs. The 2017 base keeps the model's own duals
  (no CAPRI EU rents for 2017 in hand; registered).
- **Grassland land row an equality (K60)**: it kept the land data's headroom (IE04 173 kha): grass could grow onto it at
  no land cost.
- **Histosol fallowing (K59)**: the idled area was on the upper land row only, so it was held at zero wherever the pair
  is tight; no histosol was ever fallowed (CAPRI's Farm-to-Fork: 2 -> 9%). Now on both rows.
- **PMP cross terms in CAPRI's structure (K61)**: only between crops of CAPRI's groups; no uniform term elsewhere.
  `tools/check/pmp_cross_term_check.py` (CAPRI's decomposition experiment): every group's response within 0.06 points across
  the structures - with capri-mod's caps the cross terms are small. CAPRI's group curvature at its size needs CAPRI's
  2030 PMP terms (open).
- **Norway's soya crushing** (405 kt, CAPRI's FAO_agg and p_ElasProc; `tools/build_crushing_nor.py`). Norway's pig
  activity stays open: its herd source has no Norwegian pigs (K56).
- **Docs corrected**: MANURE_MARKET.md (the manure columns' tax term is exact since K55(6)); P_BALANCE.md (open points 3
  and 4 were fixed on 20 October).
- **Full runs** (land rents in the calibration, K59, K60, ridge K58): Farm-to-Fork converged in 15 iterations, 32.8 min (r69), mean deviation from JRC121368 5.34 over 20 indicators, histosol fallowing 21.8% (CAPRI 9%); Green Deal 2030 converged in 21 iterations, 47 min (r71), Portugal's milk price in a two-cycle from the 10th iteration (gap 0.005 / 0.03 alternating, K62). The market's largest relative residual stayed about 1e-6 (TOBA, SUNF) after 100 rounds, reported as 'MARKET NOT CONVERGED' in the run summary (KNOWN_ISSUES K64).

---

## NLP calibration fixed (K58); three Dutch regions back in CAPRI's form (K57); Farm-to-Fork in 26.5 minutes (21 October 2026)

- **Found.** NL11, NL13 and NL32 (and NL34 once) failed in IPOPT at the tiered Farm-to-Fork N target in every scenario
  iteration, and the conic form stood in (r54-r63). It is not a regression: the pre-merge version fails on NL13 the
  same way, but recorded nothing (warning only); the fallback log (K55) made it visible. They rank 11th-14th by CAPRI's
  baseline N surplus, just below JRC121368's nine capped regions, and get the full tiered cut (NL13: 65.5 kg N/ha
  against 141.7 at 36%).
- **Fixed (agreed with the user).** In the NLP form, where CAPRI's form fails at the tiered target, JRC121368's rule
  for regions whose target "generated infeasibilities in the model" (sect. 4.3.4: the EU-average cut, 36%) is tried in
  CAPRI's form first, kept for the scenario and recorded in `metadata["nlp_fallback"]`. The model already applied this
  rule when the conic form failed. If CAPRI's form fails at the relaxed target too, the conic form at the tiered target
  stands in, as before. REGISTERED: IPOPT's infeasibility is local, not a proof; these regions now get a looser target
  than the conic form reaches.
- **Speed.** The failed attempts (up to three starts x 3,000 IPOPT iterations per region and iteration) were most of
  the NLP form's slowdown: supply time per iteration 165-185 s (r60, r63) -> 82-105 s (r65).
- **NLP calibration (K58).** The multiplier fit of `CapriRegionalNLP.calibrate` was degenerate where a row and a
  bound are active on the same variable (grassland_lo with land_GRAS at its bound): unregularised, it returned
  multipliers of 6e13 and grass's linear term took them (5e10 EUR/ha in IE04), an objective gradient of 1e14 that made
  IPOPT's tolerances meaningless and its solutions path-dependent (IE04's carbon-tax response: suckler cows 370 or
  315 kha by two equivalent code paths). A ridge term (CAL_RIDGE 1e-10) picks the least-norm multipliers; the fit's
  residual is unchanged. DEPARTURE (stated): CAPRI takes the duals of its calibration solve.
- **Farm-to-Fork 2030 (r67, with both fixes):** converged in 12 iterations, 1,587 s (26.5 min, 2 cores); every region
  in CAPRI's form (NL11, NL13, NL32, NL34 at JRC121368's relaxed target); mean absolute deviation from JRC121368 5.55
  on 20 indicators (r52, before the decisions of 20 October and Norway: 5.75). Largest moves against r52: N surplus
  -32.0% (r52 -29.5, CAPRI -33.5), fertiliser N2O -36.5 (-34.2, CAPRI -40.4), poultry price +34.7 (+33.3, CAPRI +18).
  Against r65 (K57 only, before K58) every indicator within 0.6 points. Norway's last price gap 0.0027 (beef).
- **Green Deal 2030 (r66, before K58):** converged in 14 iterations, 1,993 s (33 min); no region outside CAPRI's form;
  against r51 every indicator within 1.7 points; winter cover 32.2% of the eligible area (r51 26.1%: the share is now
  the regional model's choice).
- **Green Deal 2030 (r68, with both fixes):** converged in 13 iterations, 1,692 s (28.2 min); every region in
  CAPRI's form; against r66 every indicator within 0.3 points. No CAPRI result for these settings is at hand.
- **Phosphate accounts (conic form, or no fertilisation block):** CAPRI's need multiplier for P is calibrated at the
  base and fixed in simulation; the accounts recomputed it with the scenario's manure-trade setting (Farm-to-Fork: no
  trade after a baseline with trade), so their mineral P2O5 differed from the regional model's (DE11 6,464 against
  7,317 t). The base manure now follows the first setting seen for the region, as the regional model's block does.
  NLP-form runs (r67, r68) use the block's purchases and are unaffected.
- **Plan:** CAPRI's land rents in the calibration instead of fitted land multipliers (docs/dev/LAND_RENT_CALIBRATION_PLAN.md).
- **Tests:** 143 (20 slow) pass, 25.8 min. New: test_nlp_form_takes_jrc121368_relaxation_where_the_tiered_n_target_fails;
  test_jrc_relaxed_n_target_is_kept checks the NLP form stays in CAPRI's form (it passed before while NL12 was in the
  conic form); test_emission_tax_in_supply_follows_capri and test_p_accounts_from_the_nlp_solution failed before K58 and
  the phosphate fix.
- **Orphan debugging switches** used to find this were not kept.

---

## Norway as its own market region, as CAPRI (KNOWN_ISSUES K56, 21 October 2026)

Norway's supply regions (NO01-NO07) fed the EU's market supply and EU totals while CAPRI's bilateral data counted
Norway (NO000000) in ROW: Norway was counted twice (about 1% of EU totals). The user's decision: as CAPRI, where
NO000000 is a market region of its own (aggregation/defaultA.agg) linked to supply models (RMSSUP).

- **Data.** Trade region NOR (`definitions.TRADE_REGIONS`, 30 regions; the EU27 block holds no Norwegian country);
  `tools/build/recalibrate_trade_2017.py` REGION_MAP maps NO000000 to NOR, and every per-region market file was rebuilt
  with its builder from CAPRI's own NO000000 data: bilateral flows, regions and TRQs (2017, 2030, `_eu2`), tariffs,
  world and dairy base balances, GL food demand, processing functions, non-EU feed demand (Norway has none: CAPRI's
  FeedBal_ is for non-RMSSUP regions), biofuel markets, regional supply elasticities, the dairy blocks (the EU's block
  and balance now hold the EU member states only; Norway's block is a non-EU one), `feed_bulks_no.csv` (+ Norway's use
  per product). ROW before = ROW + NOR now, to the files' rounding (largest difference 0.007 kt); every other region
  unchanged. Side effects: FPRI world price 252.66 -> 252.74 EUR/t (Norway's exports now count in the export-weighted
  price), dairy eta in armington_params.csv by at most 3e-4.
- **Market (CAPRI's RMSSUP treatment, `market_model.gms` ProdNQ_, feedBlkPrice_, feedShareEqu_, yaniMarket_).** NOR's
  supply is its supply models' output (fixed in a market solve; anticipated against the prices its models saw with
  CAPRI's p_elasSupp of NO000000; with `market_supply_nq`, its own Hessian); the base is calibrated at it; its raw milk
  goes to its own dairy block, delivered by its supply models; its feed follows its herds through its bulks on CAPRI's
  feed share of its use; its young animals clear in its own market. Its supply models see Norway's prices, also in
  their feed bulk and young-animal prices, in the outer loop's convergence test as CAPRI's (below).
- **Norway's price signal (convergence).** First passed as the EU signal plus a relaxed departure (as the EU trade
  blocks). Full Farm-to-Fork runs did not converge in 25 iterations (r54-r60), and the cause was this form. Every move
  of the EU signal moved Norway's prices too. On a subset run the EU's other-cereal and oat targets crept up 0.3% per
  iteration, and Norway's cereals lagged 1-2% behind their own, nearly flat, prices for ten iterations. Norway's price
  is now a level of its own, relaxed toward Norway's market price with its own adaptive step per product (halved on a
  direction flip, floor 0.1). This is the form already used for the member states' milk prices, and it matches
  CAPRI, which passes Norway's own market prices to its models. Also: the young-animal imbalance is scaled by at least
  10% of the product's total (Norway's thin markets gave relative noise, r54).
- **Norway in the convergence test, CAPRI's rule** (capmod/price_forecast.gms). A price change counts only where
  production exceeds 10 x p_minAbsProdIterChg (0.5 kt, capmod.gms l. 384), i.e. 5 kt (`SUP_GAP_MIN_PROD`). From the 15th
  iteration on, Norway's changes are set to zero: `p_iterChg("NO000000",ROWS,STEP) $ (ORD(step) ge 15) = 0`, with
  CAPRI's comment "Norway reacts very sensitive and seems to jump around" (`SUP_GAP_LAST_ITER`). Before this, Norway's
  prices of products it does not produce (maize, wine, olive oil, tobacco) swung 13-75% (r56-r58). Its other cereals
  (about 2.6 kt) moved 1-5% while every EU gap was below tolerance (r62, iterations 12-15). Norway's prices are still
  relaxed and reported after iteration 15, and its last gap is in the run metadata (`nor_price_gap`).
- **Reporting.** Norway is out of the EU27 market rows and `env_EU_*`; `flatten_outputs` adds `prod_NOR_*`,
  `price_NOR_*`, `env_NO_*`; tools/run/run_f2f_2030.py (activity and output totals) and tools/check/compare_runs.py (accounts)
  compare the EU27 without Norway with CAPRI.
- **Checks** (diagnostic runs on small region sets, which do not converge, K10). Baseline on DK01 + IE04 with and
  without NO01-NO07: EU27 production, use and prices identical (difference 0); NOR production = Norway's models' output
  (barley 550.1, milk 1597.5 kt), Norway counted once in world totals; base residual of the market 1e-9 with prices at
  the reference. Farm-to-Fork on the same regions, 4 outer iterations: Norway's prices move with its own market (barley
  +2.6%, beef -0.1%, raw milk +0.8%) while the EU's move by -4.1%, +2.7%, +4.5%. 9 tests in
  capri_mod/tests/test_norway_market.py.
- **Open.** The model's Norway has no pig activity (its pork is CAPRI's market supply function at Norway's price);
  Norway's oilseed crushing has no crushing function (as ROW's); a run without Norway's regions keeps NOR at CAPRI's
  base with its elasticities. Results of runs made before this change carry Norway in the EU totals.
- **Orphan removed.** `MarketModule` still built one CES import aggregator per region and product (`ArmingtonDemand`,
  `_build_armington_systems`) from `shared/trade_flows_2017.csv`, with a default sigma of 3 and uniform shares for
  small importers; nothing read them since the bilateral market replaced the old structure. Removed, with the model's
  load of `trade_flows.csv` (out of `INPUT_SCHEMA.json`; the file stays as an input of
  `tools/check/validate_world_prices.py` and `tools/build/recalibrate_trade_2017.py`). The start-up line now counts the bilateral
  market's trade regions (30; it printed the old file's 26).

---

## The user's decisions on the review findings (20 October 2026)

Details: KNOWN_ISSUES K51, K52, K54, K55, K56; docs/WINTER_COVER.md.

- **Interface (K52):** FARM_TO_FORK, FLAT_RATE_BPS, UKRAINE_SHOCK and the unused WORLD_PRICE_SHOCKS removed;
  `trq_volume_changes` on CAPRI's EU tariff-rate quotas in the bilateral market (the hand-entered TRQHandler removed);
  a world-price shock under `scenario="BASELINE"` is a scenario against the unshocked baseline; `surplus_cut=0` and
  `biofuel_mandate=0` read as given; the pesticide docstring corrected; a base year other than 2017 and a trajectory
  demand factor other than 1 raise an error (no consistent closure for a demand factor alone).
- **Market (K54):** non-EU supply with CAPRI's own-price p_elasSupp per region (`tools/build/build_supply_elas_nonEU.py`;
  cross-price terms REGISTERED); the crushing margin with oil and cake at producer prices (ProcMargO_); Norway's feed
  bulk price indices from CAPRI's Norwegian bulks; `market_max_iter` = the bilateral Newton rounds; the premium market
  structure, the inert FAO fallback and the unused oil-yield code removed (two data files archived).
- **Supply (K55):** where IPOPT fails the region's solve is done in the conic form (feeding inside), recorded in
  `metadata["nlp_fallback"]`; winter cover chosen in the NLP form with CAPRI's cost curve, the Farm-to-Fork requirement
  its floor, BioFix N in the residue pool and the surplus row, the catch crops' N2OCRO under the tax
  (`tools/build/build_winter_cover_option.py`); the cascade's losses bounded at zero in the NLP form, as CAPRI bounds
  v_emiLoss; with manure trade off, all manure P and K applied in the region (as N); warnings when conic-only switches
  are set in the NLP form; docstrings corrected.
- **Not applied, following CAPRI:** the Nitrates Directive minimum shares (CAPRI's Green Deal settings have NDtech off).
- **Speed (Farm-to-Fork 36 min against the 30-minute budget):** staged IPOPT tolerances added as an option
  (`CAPRIModel.nlp_staged_tol`, off: 275 s against 258 s on 40 regions). Persistent supply workers that keep each
  region's IPOPT solver between outer iterations were tried and removed: a region's problem keeps its structure from
  the third outer iteration, but the solvers of a worker's regions need about 3 GB per worker, and the run was killed
  for memory in this 8 GB container. About half of the regional solve time is building the CasADi graph (0.14-0.25 s)
  and the IPOPT solver (0.37 s) per region and outer iteration; IPOPT itself takes about 0.08 s.
- **Found:** Norway's supply regions are in the EU market and totals and Norway is in ROW too (K56; the user's
  decision: Norway as its own market region, as CAPRI, next).

## CAPRI's phosphate balance in the environmental accounts; organic area (20 October 2026)

Details: docs/P_BALANCE.md.

- **Gross phosphate balance in CAPRI's form** (reports/calc_nbalance.gms with FNUT = PHOF; capri_mod/environmental/
  p_balance.py, `EnvironmentalModule.compute_phosphorus_balance`), in P2O5 as CAPRI reports it, t P2O5 in the table:
  `p_input` (IMPORT), `p_uptake` (EXPPRD), `p_surplus` (SURTOT), filled for the first time, and `p_mineral_input`,
  `p_manure_excretion`, `p_manure_net_export`, `p_crop_residues`, `p_runoff` (RUNANI, CAPRI's N runoff share on manure
  P2O5 through the loss cascade), `p_surplus_soil` (SURSOI). Mineral P2O5 and manure applied are the NLP form's
  fertilisation block's; in the conic form, CAPRI's NUTNED_ for P summed over the crop groups with the block's data
  (equal to the block's purchases at NLP solutions). EU totals in `flatten_outputs` (`env_EU_p_*`).
- Data: `tools/build/build_p_balance.py` -> `p_balance_crop_coefs_2030.csv` (CAPRI's P2O5 retention PRET and residue output
  PCRD per ha of the model's crops) and the extracts of CAPRI's P balance items from the Green Deal 2030 reference
  and its "ini" run (`sources/capri_res/gd2030_*_pbalance.csv`).
- Check: with CAPRI's own levels the formulas give CAPRI's items (DE11, NL22, PL22, DK: EXCRET, CRESID, RUNANI,
  SURTOT, SURSOI exact or within 1e-6, EXPPRD within 0.02%). At the model's base data against CAPRI's 2030 reference
  (EU, kg P2O5/ha): excretion 27.8 / 27.6, mineral 15.6 / 15.6, residues 24.0 / 24.1, removal 53.1 / 53.4, surplus
  14.4 / 13.9; regionally the levels differ (DE11 excretion 19.3 kt against 15.7; 2017 herds against CAPRI's 2030).
- `organic_area`: the area converted by the organic target (crop area x converted share; `SupplyResult.organic_conv`,
  a one-line accessor in supply_module.py). 0 without a target: no baseline organic area in CAPRI's data.
- Open points found (docs/P_BALANCE.md): manure P2O5 does not follow the split columns; the block applies CAPRI's P
  net-export share with manure trade off; option shares that drive the cascade's housing runoff below zero (NL22's
  bulls and heifers at the NLP baseline), which CAPRI's bounds on v_emiLoss rule out. KNOWN_ISSUES K52 (l) closed.

## Documentation rewritten; interface fixes from the audit (20 October 2026)

- A README rewrite was drafted and, at the user's request, not adopted: the previous README is kept, with its stale
  counts and the sections touched by later changes corrected. The architecture and data-layer diagrams
  (`docs/architecture.svg`, `docs/data_layer.svg`) were redrawn. Superseded documents moved to `docs/dev/archive/`. `SENSITIVITY_ANALYSIS.md` rewritten (its examples called `run()`
  arguments that do not exist).
- Fixed: the NLP calibration is kept per mitigation setting (K53); `ProjectionResult.increment` (always empty) now
  holds the % changes of the flat outputs; `flatten_outputs` adds the EU's market production and prices and the EU
  totals of the environmental accounts; `tools/run/run_tests.py` handles `pytest.mark`, `monkeypatch`, `tmp_path`; the
  N balance columns are documented in t N (they are), the run summary prints kt; requirements name CasADi/IPOPT as the
  default supply solver. Found and documented, behaviour unchanged pending a decision: KNOWN_ISSUES K52.

## Leaching and the indirect N2O of leached and run-off N; inhibitors' NO3 effects (20 October 2026)

Details: docs/N_CASCADE_SPEC.md ("Leaching"), KNOWN_ISSUES K51, README 10.2c.

- **Leaching share of the soil surplus** in CAPRI's form (LEACHN_; `capri_mod/supply/n_leaching.py`,
  `tools/build/build_n_leaching.py`): base share p_Nemidat, winter cover 0.35, nitrification inhibitors on mineral N and
  manure (NO3SLEA, NO3MLEA), low-emission application (v_ammoAppLeaAgg); tillage, buffer strips, biodiversity
  options and biochar held at CAPRI's Green Deal reference (REGISTERED). At the base, CAPRI's realised share.
- **Indirect N2O of leached and run-off N allocated to crops** (gases.gms N2OLEA) in the accounts
  (`ghg_leaching_n2o`, `leach_share`, `n_runoff_leached`); capri-mod had none before. From CAPRI's own regional items
  the formula gives CAPRI's crop N2OLEA within 6% (DE11, NL22, PL22, DK; `test_n_leaching_follows_capri`).
- **Emission tax**: mineral N carries the indirect N2O of its runoff and leaching (`SupplyModel._ef_mineral_lea`,
  both forms) at CAPRI's reference leaching share.
- **Inhibitors' NO3 effects** (NO3SLEA, NO3SRUN, NO3MLEA, NO3MRUN) from CAPRI's literature review, kept as endoLeach on
  keeps them, manure weighted as ghgMiti.gms l. 557-563 (`tools/build/build_fert_side_effects.py`).
- **DEPARTURE FROM CAPRI (the user's decision)**: CAPRI's LEACHN_ adds v_ammoAppLeaAgg, so adopting low-emission
  application lowers leaching, against CAPRI's own data (Leach -0.24 = +24%) and its runoff equation; capri-mod
  subtracts it (`n_leaching.AMMAPP_SIGN = "consistent"`; `"capri"` reproduces CAPRI).
- Tests under the NLP default: the conic-only tests pinned to the conic form, the no-op pesticide check at IPOPT's
  tolerance (1e-6) in the NLP form; the JRC121368 N-target relaxation is now keyed to the supply form (a relaxation the
  conic form found had carried over to NLP runs; the NLP form meets NL12's tiered target, as CAPRI did).
- Runs with leaching (NLP form): Farm-to-Fork r52 converged in 12 iterations (2,130 s), Green Deal 2030 r51 in 15
  (2,131 s). Leaching changes only the accounts here (no tax): every price, herd, production and adoption figure equals
  the runs without it (r48, r47). EU leaching N2O at the 2030 baseline 7.48 Mt CO2-eq (Farm-to-Fork settings) and 7.71 (Green Deal
  settings); Farm-to-Fork -27%, Green Deal -20%; GHG total -17.7% (before -17.5%; JRC121368 -14.8%) and -13.3% (before -13.1%); deviation from JRC121368
  5.77 (before 5.76). Full test suite: 120 passed.

## NLP form by default; anaerobic digestion; winter cover in the cascade; Nitrates Directive data (20 October 2026)

Details: docs/AD_SPEC.md, docs/N_CASCADE_SPEC.md, KNOWN_ISSUES K50 and K51.

- **Default supply form is CAPRI's NLP form** (`CAPRIModel.supply_form = "nlp"`; the user's decision, closer to CAPRI's
  own model). The conic form stays as `--supply-form conic`.
- **Anaerobic digestion** (`tools/build/build_ad_option.py` -> `ad_option.csv`): CAPRI's cost curve, initial and maximum
  shares and calibration (ad_data_and_cali.gms), shares as CAPRI reports them (v x L(1-G)); N effects through the
  cascade, CH4 effect 1 - v(1 - QE_AD/QE_NOC) in the manure CH4 account. Applied to dairy cows too, where CAPRI as
  coded has none (ad_data_and_cali.gms l. 588); `EnvironmentalModule.ad_dairy_ch4 = "capri"` reproduces CAPRI.
  Cattle volatile solids from CAPRI's table until the run's p_VSER is in hand (REGISTERED).
- **Winter cover in the cascade**: CAPRI's WinterCov share = the catch-crop share; 0.35 x share off the surface runoff.
- **Nitrates Directive minimum shares** built from CAPRI's nvz.gdx (`tools/build/build_nitrates_directive.py`), not applied
  (CAPRI's ini run shows no effect; a CAPRI simulation run is needed to see whether they bind).
- Results (NLP, against the runs before these changes): Green Deal 2030 r47 (r43): 15 iterations, 2,218 s; AD
  1.0 -> 2.2%; manure CH4 -7.4 (-5.9); GHG -13.2 (-13.0); sunflower price +3.0 (+5.4); other indicators within 0.5
  points. Farm-to-Fork r48 (r45): 12 iterations, 2,110 s (over the 30-minute budget); AD 1.0 -> 3.8%; manure CH4
  -17.0 (-13.6; CAPRI -12.2); GHG -17.5 (-17.1; CAPRI -14.8); deviation from JRC121368 5.76 (5.57).
- `tools/check/compare_runs.py`: adoption rows for the concrete-basin storage options and AD.

## CAPRI's N loss cascade; concrete storage options; the NLP form converges for the Green Deal (20 October 2026)

Details: docs/N_CASCADE_SPEC.md, docs/AD_SPEC.md, KNOWN_ISSUES K50 and K51, docs/NLP_PORT_DESIGN.md.

- **N loss cascade in CAPRI's form** (`capri_mod/supply/n_cascade.py`; factors `tools/build/build_n_cascade.py`): GRAZN_ to
  APPLN_, the runoff equations and GASTOTNETF_ with CAPRI's p_Nemidat built from the MITERRA CSVs. With CAPRI's own
  option shares it reproduces the per-head losses of CAPRI's Green Deal "ini" reference run to 1e-6 (712 values,
  DE11, NL22, PL22, DK; `test_n_cascade_reproduces_capri`). The ammonia options now act through it in both forms:
  the manure keeps the N of every loss they avoid (GasRunTot), the NH3 part goes to the ammonia accounts, the N2O
  by stage to manure N2O. It replaces capri-mod's NH3-only cascade, in which the manure-management options mixed
  as alternative systems.
- **endoLeach is on in capmod** (set_global_variables.gms l. 55), not off as the option data had assumed: the
  concrete basin ManStorCon, CovStorLowCon and the pigs' AirPurCovLowC are built with CAPRI's costs, initial shares
  and maxima, and LowEmHous and CovStorHigh carry the basin's cost (`build_ammonia_technologies.endo_leach`,
  `build_ammonia_tech_model.py`); 528 of 532 initial shares of the four regions within 2e-4 of CAPRI's run.
- **NLP form, Green Deal**: a relaxation of the mineral caps once needed is kept for the scenario (CAPRI sets its
  exemptions once); without it relaxed regions switched between the relaxed and strict problem every iteration and
  the run did not settle (r40). A warm start is cut at 200 IPOPT iterations, then a cold start from the same point.
  Outer-loop trace per iteration: time, IPOPT's starts, regions that moved most.
- Results (EU, % from the 2030 baseline; conic / NLP):
  - Green Deal 2030 (r44 / r43): converged in 17 / 10 iterations, 2,128 / 1,771 s; pork price +5.6 / +9.1, milk
    +10.2 / +11.9, poultry +5.7 / +10.2; pork production -5.2 / -8.3; cereals -6.1 / -4.3; mineral N -33.6 / -30.1;
    N surplus -28.3 / -26.7; GHG -11.9 / -13.0; NH3 -31.5 / -32.6 (before the cascade: -33.7 / -34.3).
  - Farm-to-Fork (r46 / r45): 11 / 12 iterations, 539 / 2,009 s; mean absolute deviation from JRC121368 4.38 / 5.57
    (unchanged); covered storage 9.1 -> 28.5 / 10.5 -> 30.9 % (CAPRI 14 -> 34; before 15 -> 41); ammonia -40.5 / -40.0
    (before -42.3 / -41.3; CAPRI -33.0).
  - Default stays conic: closer to CAPRI's published Farm-to-Fork result and four times faster there.
- Data from CAPRI: nvz.gdx (NVZ areas, slopes, soils), cost-savings ini/max (v_Miti, supplements, fertiliser
  distribution of CAPRI's calibration runs), soc_data, waterMetersPerHa, landscape_nuts2, Norway's MITERRA mirrors,
  converted to CSV (`tools/build/gdx_dump_symbol.py`, now with `--nonzero`). AD specification checked against CAPRI's run
  (docs/AD_SPEC.md); AD itself not yet in the model.

## The regional supply model in CAPRI's own NLP form (20 October 2026: option, not default)

Details: docs/NLP_PORT_DESIGN.md; KNOWN_ISSUES K50. `CAPRIModel.supply_form = "nlp"` or
`tools/run/run_f2f_2030.py --supply-form nlp`; the default stays `"conic"`.

- CAPRI's equations block by block, solved with IPOPT (CasADi): feeding (REQSE_ equalities per head, FEDUSE_,
  QUADRF_), fodder balances as equalities, NUTNED_ for N, P2O5 and K2O per crop group with the inner fertiliser model's
  first-order conditions inside, mineral purchases priced at CAPRI's unit values, endogenous manure availability
  (endoManAvail.gms), CAP greening (permGras, ecoSetAside, cropDiv), the N-surplus target with the purchases
  (e_SURTOTHa), CAPRI's mineral caps and organic area target as inner-model regulations, the ammonia, fertiliser and
  manure-inhibitor options with CAPRI's loss cascade, the emission tax (mineral N2O on the purchases, the
  inhibitor's side effects as the accounts count them). LUC transitions (CAPRI's gamma-prior model) after each
  regional solve. Data: tools/build/build_npk_balance_2030.py, build_cap_greening.py, build_luc_2030.py.
- Calibrated so the base is a first-order point (CAPRI's PMP logic): the baseline reproduces the base exactly (all
  cells within 0.1%; conic form 59%).
- Speed: the PMP quadratic's derivatives given to IPOPT directly (solver creation 0.35 s -> 0.12 s, same
  derivatives), data as CasADi parameters with solvers cached by structure within a process, IPOPT's warm start
  from the last primal-dual point. Sending workers' solvers back to the main process ran out of memory and was
  dropped.
- Farm-to-Fork (r38): converged in 12 iterations, 1,346 s; mean absolute deviation from JRC121368 5.6 (conic r37:
  4.4, identical to r27). Green Deal 2030 (r39): Finland's manure pool did not settle in 25 iterations (57 min).
  Hence the conic default. Details: docs/NLP_PORT_DESIGN.md "Scenario results".
- Fixes found on the way (the first runs, r35 and r36, deviated by 15.4): the crops' N need was their group's need
  spread by area (fallow 86 kg N/ha instead of CAPRI's 3.7; tools/build/build_npk_balance_2030.py now takes each crop's
  NITF/PHOF/POTF); the grassland split column did not move NUTNED_ and the animal split columns not ManureNPK_; the
  split columns entering after the first solve were left uncalibrated; the NLP form did not report the N-surplus and
  mineral-cap duals; a start with a regulated flow above its cap left IPOPT infeasible; the organic I/O change and
  the NLP form both removed the converted land's fertiliser cost. CAPRI's organic area target is now the inner
  model's regulations (organic_minfert_redu.gms); unmet group needs under the caps get CAPRI-style relaxations
  (duals, then caps at 1.1 x base), recorded as nlp_relaxed.

## capri-mod-proto (from Sprint 9t): the nitrogen target as a plain constraint (October 2026)

Prototype branch; 9t is kept as `capri-mod-9t.zip`. Details: docs/dev/archive/PROTOTYPE_NI_INSIDE.md.

- CAPRI's nitrification inhibitor on applied manure (NITR_INH, N2OMAN) is a decision of the regional conic model:
  one regional share s = T / W (T manure N treated, W = the herds' manure N), T <= smax W, the N row relieved by
  sub x NMAN x T, cost S0 T + 0.5 slope T^2 / W (perspective, rotated cone) less the emission tax saved. CAPRI's own
  relation; the external rule at a given N price is kept behind `RegionalSupplyModel.ni_inside_model = False`.
- With it, nothing in the regional problem depends on the N-balance price: N-target regions are solved once per land
  step, the target is a plain constraint as in CAPRI's NLP, and its dual is the reported N price (the bracket +
  secant search `_next_nbal` serves only the switch off).
- A Clarabel solve that stalls (InsufficientProgress; IE05 under Farm-to-Fork, inhibitor at its maximum share) is
  re-solved with more static regularisation (1e-7, then 1e-6). Before, the region fell back to the problem without
  technologies, its dairy supply jumped and Ireland's milk price kept the run from converging.
- Farm-to-Fork: converged in 13 iterations, 353 s (9t: 23, 756 s); gap 4.29 (4.26), largest indicator difference
  0.4 points. Green Deal: 20 iterations, 584 s (18, 799 s), largest difference 0.8 points.
- Test: the inhibitor share decided inside equals CAPRI's first-order condition (DE21 under the emission tax).
- Test fix (also needed in 9t): the low-rent land check allowed successive runs to differ by 1e-4, the land loop's own
  stopping tolerance; after the whole suite in one process SK01 alternates 0.06606 / 0.06618 (9t identical). Now 5 x
  LAND_TOL; the swings it guards against were 0.045 / 0.09. 92 tests pass in one process (770 s).
- NLP check (`tools/nlp_check`, docs/dev/archive/NLP_CHECK.md): captured regional problems in CAPRI's original form (feeding per
  head, CAPRI's exact ammonia loss cascade, one regional share per fertiliser technology, the inhibitor's share)
  solved with IPOPT (CasADi) from five starts. Found two bugs, both also in 9t (docs/KNOWN_ISSUES.md):
  - K1: the ammonia options' N saved was linearised as slope x (share - base share), losing the cross term of the
    manure-management and spreading options; CAPRI's N balance was violated by 8-365 t N. Now the tangent at the
    previous solve's shares (exact at a converged point).
  - K2: the options' quadratic cost lacked the sub-activity weight (w times too small; adoption too cheap in split
    activities). Fixed in the cost cone.
  After both: the conic optimum equals CAPRI's exact optimum (objective within 1e-8-6e-7, IE05 1e-5; N prices equal).
  Fertiliser shares per crop vs one regional share: same optimum (the registered departure costs nothing there). No
  local optima found. CAPRI's literal per-head feeding is hard for IPOPT (FRH0, IE05 infeasible from most starts).
- A failed conic solve now warns (region, status) instead of silently switching to the model without technologies.
- Test warnings: the expected "outer loop did NOT converge" of the deliberately short test runs is filtered; the suite
  runs without warnings.
- Runs after the fixes: Farm-to-Fork 13 iterations, 349 s, gap 4.28; Green Deal 20 iterations, 544 s.
- K3: the failed-solve warning is shown in run logs (the runner silenced all warnings) and the regions are listed in
  `meta['conic_fallbacks']`.
- K8: the emission tax on the N kept by the ammonia options priced on the cascade's tangent; NLP check under a
  50 EUR/t tax: conic = CAPRI's exact form within 1e-6.
- K11: K2's weight moved from the cone to the cost (U priced with 1 / w): written in the cone, Clarabel declared three
  Romanian regions PrimalInfeasible under the tax. Same optimum elsewhere (1e-8).
- IPOPT polish (K4): a regional solve Clarabel leaves AlmostSolved or stalled is completed by IPOPT (CasADi) on the same
  convex problem from Clarabel's point; kept only when feasible and at least as good. IE05's Farm-to-Fork solve is now
  CAPRI's exact optimum (was 1e-5-1.6e-3 short). EU indicators unchanged; Farm-to-Fork ~480 s (was 349 s). CasADi is a
  standard dependency (requirements.txt, pyproject.toml). Test: the polish returns Clarabel's optimum on a small
  problem (93 tests).
- EU agricultural outlook 2020-2030 as a check of the 2030 baseline (docs/OUTLOOK_2030_CHECK.md): annex balances in
  capri_data/validation/eu_outlook_2020_2030.csv, tools/check/compare_outlook_2030.py. It found K12: since Sprint 9p the
  model's dairy cows, heifers, bulls, calves and sheep/goats had no 2030 yield factor (CAPRI's reference reports only
  their intensity variants) and gave 2017 output per head - EU cow milk 139.6 Mt against CAPRI's 154.3. Fixed in
  tools/build/build_trajectory_capri_ref.py (components' level-weighted yields; sheep and goats' milk and meat separately,
  ProjectionModule._project_livestock) and herd aliases in tools/build/build_trajectory_model_keys.py. Baseline cow milk
  157.2 Mt (CAPRI +1.9%). Farm-to-Fork gap 4.28 -> 4.43: the milk price rises more (+32.3, CAPRI +1.5; K13).
- K14: a Clarabel solve declared infeasible (PrimalInfeasible / DualInfeasible) is re-checked with infeasibility
  tolerances 1e-12 before falling back: FI1C under the Green Deal was wrongly declared DualInfeasible (finite optimum,
  IPOPT agrees) and the run did not converge in 60 iterations. Green Deal now: 20 iterations, no fallbacks.
- K15 conditioning: the placeholder nitrate row (999999 kg N/ha x UAA) is added only with a nitrate limit, and
  activities absent from a region at base are fixed at zero (CAPRI's regional model has none). IPOPT completion calls
  per Farm-to-Fork run 63 -> 30-39, run ~420-440 s; results unchanged. Green Deal: 20 iterations, 699 s, no
  fallbacks, no IPOPT completion in the final results.
- K16: the market took the supply module's EU output for a product whenever it was positive, including solver noise.
  In a run on a subset of regions (the emission-tax test: IE04 and NO01) a product none of them grows came back as
  ~1e-15 kt after K15 and replaced the EU's base supply; the EU price ran to 1e7 and IE04's herds swung (dairy cows
  x4, suckler cows and sheep to zero). Supply below 1 kg (1e-6 kt) now counts as none. Full-EU runs unaffected (every
  such product has real EU supply).
- K13 (Farm-to-Fork milk price) diagnosed, not changed: the dairy block is CAPRI's (p_hessNQDairy reproduces p_ElasDair
  element by element; DairyNQ_ for raw milk active as in CAPRI); the market's derived demand for raw milk is about -0.2
  (tools/check/milk_shock_check.py: milk -10% -> price +55%), so JRC121368's -10% / +1.5% cannot come from CAPRI's own
  parameters. Needs CAPRI's Farm-to-Fork dairy market results. K17: the reported world raw milk price was the EU's.
- K9: CAPRI's minimum mineral share NUTMIN_ (p_minShareMinFert, fert/fertpar.gms) in the regional model, on the
  crop-need row with a base-calibrated correction; the row now carries every term that changes mineral N inside the
  conic model (ammonia options, inhibitor, fertiliser technologies, nitrate additive). K18: the inhibitor's relief on
  the mineral fertiliser cap row. K19: the grassland split's mineral N on the crop-need row (the unit balance's, as the
  accounts). Farm-to-Fork: allocation failures 8 -> 3, no region with negative mineral N; the N target cuts herds more
  (sheep -10.3%, CAPRI -9.5%; pigs -22.5%, CAPRI -14.5%; pork price +40.9%, CAPRI +43%); gap to JRC121368 4.5
  unchanged.
- K9, option 3: CAPRI's inner fertiliser distribution model (supply_model.gms, useInnerFertDistModel) inside the
  regional model. After each conic solve the inner model is checked at the solution's own totals (mineral N from
  the crop-need row, manure applied, residue pool); where it has no solution the region is solved in CAPRI's
  coupled, non-convex form with IPOPT (capri_mod/supply/capri_nlp.py: the regional problem as the conic model
  writes it, plus flows per crop group and source, NUTNED_, fertDistExcr_ and e_focFertDist), warm started from
  its previous coupled solution, two IPOPT settings per start (monotone barrier; adaptive on the scaled objective),
  1000 iterations each. The report shows the coupled allocation where the region was solved in that form, elsewhere
  the inner model's at the balance's own totals as before (the two mineral N totals differ by ~0.02%: K20).
  Applied only where the allocation exists at the calibrated base (CAPRI's base is consistent by construction):
  RO22 is flagged. Farm-to-Fork: FRI2 and IE05 coupled, allocation failures 3 -> 1 (RO22), EU indicators within
  0.3 points (FRI2 suckler cows -5%, IE05 calves -5%), 16 iterations, ~15 min. Green Deal: 30 iterations, 1792 s
  (was ~13 min), indicators as before; FRI2's coupled form not solved (KNOWN_ISSUES K9). K20 found on the way. NLP builder moved from
  tools/nlp_check into the package (the tool imports it); it now writes the crop-need row and K18 as the conic model.
- K9, CAPRI's priors (16 October 2026, later): the prior modes of the crop-group allocation are fixed once before
  the simulation, prior per ha x the group's area at the starting point (prep_sim.gms -> set_fert_priors.gms,
  UPDATE_FERTMAX_IN_STEPS off), and every flow lies within 0.001 and 1000 x its mode, as CAPRI bounds v_fertDist -
  in the coupled form, the existence check and the report. They followed the current areas, so shrinking groups
  (FRI2 pulses, rapeseed) made the first-order conditions singular: FRI2's coupled form failed at every Green Deal
  iteration, at ~8 s per failed attempt. Farm-to-Fork 891 -> 397 s, Green Deal 1792 -> 997 s, FRI2 solved; the
  indicators move by at most 0.3 points.
- K21: the manure spread over the crop groups is CAPRI's v_ManureNPK - excreted, less the losses in housing and
  storage (GASANI, RUNANI) and net exports; it was excreted after trade (49% too much in the median region; RO22
  14.7 kt against CAPRI's 0.44 kt). CAPRI's loss shares per region and animal from its 2030 reference
  (tools/build/build_manure_losses.py, which checks EXCRET - MTRADE - GASANI - RUNANI = fertDist_excr in all 268
  regions; capri_data/2017/environment/manure_housing_losses_2030.csv), plus the N the ammonia options keep. Green
  Deal: every allocation exists or is solved coupled (none open), 928 s, indicators unchanged. RO22 stays flagged
  in Farm-to-Fork, which trades no manure as JRC121368 while the priors come from a run that does.
- K21, RO22: where CAPRI's star 3.0 posterior has no crop-group allocation at the run's own base (RO22 in
  Farm-to-Fork, which trades no manure while the posterior was estimated with two thirds of RO22's manure exported),
  the priors are calibrated at that base as CAPRI calibrates them at its baseline (fert/ferttrm_years.gms blanket
  priors, posterior by the inner model, used as the simulation prior; InnerFertDist.calibrate, per manure-trade
  setting). No allocation is left open in either scenario.
- Projection layer: vineyards are carried between periods. The perennial list used CAPRI's code TWIN, which the
  model does not use (its vineyards are WINE), so vineyards were re-optimised every period; it now takes the
  supply model's PERMANENT_LAND_CROPS (one definition). No effect on single-year runs (all reported runs).
- README and capri_mod/projection: the model is comparative static per simulation year, as CAPRI; the projection
  layer is a multi-year loop carrying perennial areas along the baseline path only (it was called recursive-dynamic).
  CAPRI's own recursive-dynamic mode (RECDYN, off by default) is not implemented.
- K22: a region whose tiered N target had to be relaxed (JRC121368's 36%) starts from the relaxed target for the
  rest of the scenario instead of failing the tiered one at every iteration (NL12: ~12 failed solves per run); the
  warning says what follows.
- docs/dev/archive/CAPRI_COMPARISON.md section 1 rewritten: CAPRI component, CAPRI behaviour, capri-mod behaviour, how to match.
- Market: Anderson acceleration of the bilateral market's steps (market_acceleration = "anderson", memory 5; the
  purpose of CAPRI's group and full-system stages): Farm-to-Fork market time 101 -> 71 s, steps per solve 23-54 ->
  15-49, results identical. A market solve that does not converge is now warned about and recorded
  (meta["market_converged"]).
- Market products: rye (RYEM) and oats (OATS) are separate markets, as in CAPRI (arm/arm_sets.gms CERE_DEF); before,
  their supply was added to the other-cereals market (OCER) and they earned OCER's price. Data rebuilt by the same
  builders with the split mapping (bilateral flows and regions, world market baseline, non-EU feed demand, EU feed
  bulks, biofuel feedstocks, feed by-products); only the OCER, RYEM and OATS rows changed. World prices from FAO_agg
  World PMRK (RYEM 156.85, OATS 144.67 EUR/t); Armington rho1 / rho2 CAPRI's (3.4 / 6.8, 2.2 / 4.4); EU tariff rows
  from CAPRI's import prices (K25); non-EU tariffs rebuilt (OCER's column changes since it no longer holds rye and
  oats). The non-EU food demand elasticity of RYEM and OATS stays at OCER's -0.2, the value they had inside OCER
  (not CAPRI's; K24, fixed below).
- feed_cereal_mix_2030.csv (weights of the feed-cereal price level in the supply models) is now written by
  tools/build/build_feed_bulks.py from CAPRI's 2030 FCER feed use per cereal; it was a hand-entered table with rye and oats
  inside OCER (and soft wheat only: wheat 39.9 -> 40.4 Mt, CAPRI's WHEA). Rice stays out (no model producer price).
- 2030 baseline against CAPRI's reference (EU27): production RYEM 9.10 Mt (CAPRI 8.99), OATS 13.12 (12.54), OCER
  14.79 (14.55); net exports RYEM -0.19 Mt (-0.19), OATS +0.85 (+0.85), OCER -5.79 (-5.80). Farm-to-Fork: EU
  price changes RYEM +7.9%, OATS +6.0%, OCER +12.1% (the joint OCER market before: +8.7%); EU indicators within 0.1
  point of the previous run (gap to CAPRI 4.51, before 4.50), 12 iterations, 391 s. Green Deal: RYEM -2.8%, OATS -3.0%, OCER +12.1% (joint
  OCER before: +1.3%); EU indicators within 0.1 point (gap 21.44, before 21.45), 29 iterations, 1024 s (928 s before,
  same iteration count). The split moves the separate cereal prices, not the EU aggregates.
  Test test_rye_and_oats_are_markets; 100 tests pass (804 s).
- K24 fixed: the cereals' food demand elasticities are CAPRI's p_ElasDem (elas_2_1717defaulta), the EU row the
  member-state median (eu_demand_elas_overrides.json; the method of the existing oil and cake entries, reproduced
  as a check), the non-EU regions the median over CAPRI's non-EU regions (armington_params.csv eta). Before: -0.2
  (OCER, CORN, PARI, RYEM, OATS), -0.205 (BARL), -0.039 (SWHE), source not recorded; now -0.47 to -0.51, wheat
  -0.22 (EU) and -0.36. tools/build/build_demand_elas_capri.py. Farm-to-Fork: cereal price index +6.5 -> +6.2% (CAPRI
  +8), every other indicator within 0.2 points, gap 4.50 -> 4.49 (14 iterations, 468 s). Green Deal: within 0.2
  points, gap 21.42 -> 21.40 (29 iterations, 988 s).
- Market products: table grapes (TAGR) and tobacco (TOBA) are markets, as in CAPRI (arm/arm_sets.gms CROPS_DEF);
  before, both were activities at the 2030 reference price. Same builders as rye and oats, with the two products
  added: CAPRI's bilateral flows and regions (2017, 2030), FAO_agg base balances, world prices (FAO_agg World PMRK:
  TAGR 1340.18, TOBA 3593.21 EUR/t), Armington rho1 / rho2 (market1_ch.gms: 3.7 / 7.4, 1.8 / 3.5), non-EU supply
  elasticities (CAPRI market regions, production-weighted), EU tariff rows from CAPRI's import prices (7.75%,
  5.8%) and non-EU tariffs. Demand: TAGR CAPRI's p_ElasDem (EU -0.49, non-EU -0.50). Tobacco has no human
  consumption in CAPRI's member states: its use is processing, priced by p_hessNQProc, which CAPRI sets
  (arm/trim_elas.gms) to an elasticity of -0.1 on a margin of 0.2 x price, i.e. -0.5 on the price; the EU row takes
  that value from CAPRI's 1730 calibration (-0.5 in all 26 member states); non-EU p_ElasDem (-0.78).
  tools/build/build_demand_elas_capri.py (renamed from build_cereal_demand_elas.py).
- 2030 baseline against CAPRI's reference (EU27): table grapes production 1.53 Mt (CAPRI 1.47), net trade -1.41 Mt
  (-1.41); tobacco 94 kt (96), net trade -333 kt (-333). Farm-to-Fork: table grapes price +7.2%, tobacco +1.5%;
  the vegetables-and-permanent-crops price index (unweighted, now with table grapes) +13.4 -> +12.6% (CAPRI +15);
  every other indicator within 0.1 point; gap 4.49 -> 4.53 (14 iterations, 451 s). Green Deal: table grapes +7.4%, tobacco +0.6%;
  vegetables-and-permanent-crops price index +12.5 -> +11.9%; every other indicator within 0.1 point; gap 21.40 ->
  21.43 (29 iterations, 1008 s). Test test_table_grapes_and_tobacco_are_markets; 101 tests pass (808 s).
- Sheep and goats: CAPRI's two activities, SHGM (milk) and SHGF (fattening), replace the model's SHGP
  (tools/build/build_shg_split.py, following the pig split). The meat market's model code SHGM, which collided with CAPRI's
  milk activity, is now CAPRI's SGMT (data files rebuilt; checked rename-only). Herds: the census SHGO split at
  CAPRI's 2017 HERD shares per region group (EU 60.0 and 19.0 million head; CAPRI's national HERD sums 60.0, 19.0).
  Every per-head table rebuilt by its builder with CAPRI's activities one to one; each builder was first checked to
  reproduce the current files with the old mapping. Yields, per-head costs and the producer price of the two from
  CAPRI's YILD, TOIN and CAPREG prices. Code: activity lists, ration rules (CAPRI's fibre-rich feed factors 0.8 and
  0.5 instead of their mean, 0.65), PMP elasticity product (SHGM: raw milk; SHGF: sheep and goat meat), price map,
  projection (SHGM's milk at its own CAPRI yield factor, its meat at SHGF's). CAPRI books no market revenue for milk
  sheep in Denmark, the Netherlands, Sweden and parts of Finland (no milk): GAMS reads the absent item as 0, so their
  revenue is total output (TOOU) with no market part; before, the missing value turned the margin into NaN.
  K26 fixed on the way (sheep milk value counted twice in the 2030 price projection).
- Results: base anchors unchanged. Farm-to-Fork 2030: milk sheep -17.3%, fattening +6.2% (SHGP before -10.8%; CAPRI
  sheep and goats -9.5%); milk price +33.2 -> +37.2%; gap 4.53 -> 4.82 (12 iterations, 402 s). Green Deal: milk sheep
  -51.6%, fattening -8.3%, sheep and goats -35.8 -> -41.2%; gap 21.43 -> 21.46 (29 iterations, 914 s). The Farm-to-Fork
  changes come mostly from the Dutch N-target regions (K27): fattening sheep expand far beyond their calibration
  there, EU sheep meat production rises 26% and its price falls 16.6%. This is open and not a defect of the split;
  the same mechanism moved SHGP before (NL32 x10).
- K27 fixed: CAPRI's bounds on endogenous activity levels in every regional model (supply/set_supply_bounds.gms:
  0.1 to max(10 x, + 100) the simulation's data level; set-aside and fixed activities exempt), which the model did
  not have: under Farm-to-Fork 923 region-activities fell below a tenth of their level and 13 rose above the upper
  bound, among them Dutch fattening sheep (NL12 10 -> 2,923 thousand head, its dairy cows to 0). NL12 and NL32 now
  prove infeasible at the tiered N target and take JRC121368's 36% relaxation. And CAPRI's lambs as a young-animal
  balance (SHGM produces YLAM; SHGF and SHGM's replacement use ILAM), missing since the sheep split. Farm-to-Fork:
  gap 4.82 -> 4.54 (14 iterations, 488 s); sheep and goats -9.5% (CAPRI -9.5%); EU sheep meat +2%, price -1.7%
  (before -16.6%); milk price +37.2 -> +34.8%. Green Deal: gap 21.46 -> 21.90 (30 iterations, 866 s): sheep and goats
  -41.2 -> -38.4%, meat prices 2-3 points higher (beef +50.2%, pork +124.6%, poultry +110.7%). Tests test_capri_activity_bounds,
  test_lamb_balance_links_sheep_activities; 103 tests pass (819 s).
- K27, bound units: CAPRI's additive 100 in the activity bounds is in its LEVL units; it is now converted to the
  model's herd units per region and animal (tools/build/build_capri_level_ratio.py, capri_level_ratio.csv: model herd per
  CAPRI LEVL in 2017; fattening sheep about 0.5, bulls 0.35, heifers 0.19, poultry 253-1,000), replacing a scaling
  of poultry only. Farm-to-Fork gap 4.54 (unchanged), sheep and goats -9.5%, sheep meat price -1.0%; Green Deal no
  indicator moves by more than 0.05. The Dutch corner solutions that remain are K29 (open).
- K28 fixed: tools/build/build_trajectory_capri_ref.py kept CAPRI's calves aggregate CACR out of its extract, so a rebuild
  changed 77 calves' yield factors (now kept: extract and trajectory equal the stored ones exactly);
  capri_cap_premium_2030.csv rebuilt by tools/build/build_price_trajectory_2030.py (the file was an older output: 192
  regions, CAPRI's codes only; the new one is identical on every old cell and adds 56 regions and WINE, COTT, OFIB,
  OFOD, SETA: 1,515 more 2030 premium cells; scenario changes move by less than 0.05 points). The fodder trajectory
  reproduces exactly on a clean rebuild.
- Table olives: CAPRI's TABO is an activity and a market product of its own (arm/arm_sets.gms), apart from olives for
  oil (OLIV, sold as olive oil OLIO). The model pooled both in OLIV (5,010 kha), with yield, cost and price of the
  pool, and sold the pool as olive oil through the oil yield of olives for oil only. tools/build_tabo_split.py:
  areas and nutrient needs from tools/build/build_capri_base.py with OLIV and TABO mapped one to one (on copies; only the
  two columns taken over; OLIV + TABO equal the old area in every member state, Croatia's placed 0.96 kha
  differently between HR03 and HR04), yields, costs, premiums and prices from tools/build/build_crop_economics_2017.py
  (first checked to reproduce the current files). EU 2017: OLIV 4,703 kha, TABO 307 kha (CAPRI 2030 reference
  306 kha); TABO median yield 2.38 t/ha, cost 8,132 EUR/ha, price 3,267 EUR/t; the olive-for-oil price median 772
  -> 545 EUR/t (no longer mixed with table olives). Where CAPRI has no table olives in the member state (161
  regions) TABO's yield and cost are 0 (GAMS reads the absent item as 0; NaN stopped the re-solve).
  Market data by the same builders as table grapes: bilateral flows and regions, FAO_agg base balance, world price
  (World PMRK 989.95 EUR/t), Armington rho1 / rho2 4.1 / 8.1 (market1_ch.gms), non-EU supply elasticity, EU tariff
  row from CAPRI's import prices (7.2%), non-EU tariffs, demand p_ElasDem (EU -0.50, non-EU -0.50). Every builder's
  other rows and columns are unchanged. 2030 trajectories: CAPRI's 2030 unit value of TABO added to the extract
  (tools/build/extract_capri_marginal_terms.py, rerun on res_2_1730greendeal_refpol_endotech_all_ini; every other value
  identical), TABO's price ratio and 2030 premium; capri_ref_2030.json gains TABO's level and yield factors (EU
  1.00 and 1.02; nothing else changed). Code: crop and market lists, permanent land crops, yield-gap group, residue
  and land-use lists, fertiliser groups, price map; the OLIV/TABO pooling in the supply and environment modules
  removed. Supply elasticity of TABO: the EU-wide value of OLIV, 0.197 (K30).
- Results: base anchors unchanged (olive base fidelity 0.15%). 2030 baseline against CAPRI's reference (EU27): olives
  for oil 4,899 kha (CAPRI 4,878; the pool before: 5,220, +7.0%), olive oil production 2,319 kt (2,328; before
  +7.2%), table olives 308 kha (306), production 976 kt (971), domestic use 895 kt (891). Table olives' market price
  is 66% below CAPRI's producer unit value (1,111 against 3,280 EUR/t), as for olive oil (-59%): the market level
  follows CAPRI's World PMRK (990 EUR/t), a reporting difference described in docs/BASELINE_REPRODUCTION.md.
  Farm-to-Fork: olive oil price +15.0 -> +13.2%, table olives +13.1%; every EU indicator within 0.1 point; gap
  4.54 -> 4.55 (14 iterations; 732 s, run in parallel with the Green Deal one). Green Deal: olive oil +4.4 -> +0.6%,
  table olives +15.7%; pork and poultry prices 0.8 and 0.6 points lower, the rest within 0.2; gap 21.90 -> 21.79
  (29 iterations; 1,435 s in parallel). Test test_table_olives_are_a_market_of_their_own; 104 tests pass (900 s).
- Found on the way: min_share_mineral_fert.csv had tobacco under table olives' code with VEGPERM's 0.5 (row
  'TOBA,TABO'); now TABO 0.5 (VEGPERM) and TOBA 0.4 (CAPRI's default, fert/fertpar.gms). crop_cost_shares.csv gains
  TABO (other inputs and fertiliser shares reproduce CAPRI's regional res_17 the way the existing rows do; plant
  protection see K31). tools/build/build_feed_bulks.py lacked table grapes (and table olives) in its product maps: no
  effect, CAPRI books no feed use of either (output files unchanged). captrd_2030.json (the alternative CAPTRD
  trajectory, not the default) re-keyed by tools/build/build_trajectory_model_keys.py: it still carried the retired
  SHGP/SHGO keys and lacked the herd aliases added for K12 (BCOW, HFRS, CALV, LAYS, BROI); CAPRI-keyed entries
  unchanged.
- K31 fixed: crop_cost_shares.csv (EU-wide input-cost shares, the fallback where CAPRI has no regional cost for a
  crop) is now written by tools/build/build_crop_cost_shares.py from CAPRI's 2017 results; it had no builder. Plant
  protection: olives for oil 0.249 -> 0.422, citrus 0.112 -> 0.126, grass 0.031 -> 0 (no plant protection on grass
  in CAPRI); every other value within 0.01 (the cotton row, CAPRI's TEXT over all member states, reproduces; it is
  the textile crops' row since the merge below). Flowers, nurseries, other marketable and other industrial crops gain rows. Base anchors
  unchanged; scenario runs at the end of the batch.
- Textile crops: CAPRI's one activity TEXT (cotton in Greece, Spain and Bulgaria; flax and hemp elsewhere) with its
  own market product (arm/arm_sets.gms CROPS_DEF) replaces the model's split of the same CAPRI data by country into
  cotton (COTT) and other fibre crops (OFIB), which had no CAPRI basis (tools/build_text_merge.py; areas unchanged,
  534.7 kha, each region held one or the other). Through the split, other fibre crops had no plant-protection cost
  row (the builder took cotton only; 144 kha on the EU-wide fallback share) and cotton found no fertiliser
  distribution prior (the priors were filed under OFIB). Regional data by the builders with TEXT one to one:
  areas, nutrient needs (nutrients_regional.csv gains TEXT), yields, costs, premiums, prices, plant-protection and
  input costs, fertiliser priors (rename only), crop cost shares. EU fallback rows from CAPRI's 2017 member-state
  data (production- or area-weighted): price 464.01 EUR/t (the file had cotton 43.6 and other fibre 200.0, source
  not recorded), mineral N/P/K 20.5 / 36.3 / 62.7 kg/ha (before 100/50/80 and 60/30/50); minimum mineral share 0.4
  (CAPRI's default, as before). Market: bilateral flows and regions, FAO_agg base balance (world 24,427 kt, EU 444
  kt), world price (World PMRK 1,261.81 EUR/t), Armington rho1 / rho2 8.2 / 16.5 (market1_ch.gms), EU tariff row
  from CAPRI's import prices (0.0%), non-EU tariffs. Demand: textile crops have processing use only in CAPRI;
  p_hessNQProc follows CAPRI's rule for other processing (arm/trim_elas.gms, "assume elasticity of 0.5": -0.5 on a
  margin of 0.2 x price), i.e. -2.5 in every region with textile processing (EU and non-EU; no p_ElasDem exists).
  Supply elasticity: CAPRI's per-member-state value (capri_own_price_elasticities.csv) weighted by textile area,
  0.394 (before cotton 0.20, other fibre 0.15, unsourced). Trajectories: textile premiums and the price map keyed
  by TEXT; the retired model keys (COTT, OFIB, and SHGP/SHGO left in entries whose model and CAPRI keys coincide)
  are dropped by tools/build/build_trajectory_model_keys.py; CAPRI-keyed entries unchanged.
- Results: base anchors unchanged. 2030 baseline against CAPRI's reference (EU27): textile area 555 kha (CAPRI 551),
  production 1,372 kt (1,353), domestic use 1,030 kt (1,011); the market price level is CAPRI's World PMRK (1,262
  EUR/t) against an EU producer unit value of 620 (the reporting difference of docs/BASELINE_REPRODUCTION.md).
  Farm-to-Fork: textile price -6.2%; sheep and goats -9.3 -> -10.1% (CAPRI -9.5), the IPOPT-polished regions now
  include NL11, NL13 and IE05 (K29's corner regions), every other indicator within 0.3 point; gap 4.55 -> 4.57 (12
  iterations, 427 s). Test test_textile_crops_are_one_activity_and_market.
- The environmental land-use indicators (arable land, permanent crops, grassland) follow CAPRI's aggregates
  (sets.gms landUse_TO_landUseAgg: ARAC, FRUN, GRAS): tobacco and textile crops were counted as permanent crops,
  silage maize and other fodder as grassland, nurseries in none of the three. Reporting only; total UAA unchanged.
- Palm oil (PLMO) and other vegetable oils (OTHO): CAPRI market products (arm/arm_sets.gms CROPS_DEF) without a
  supply-model activity, now markets. Data by the same builders: bilateral flows and regions, FAO_agg base balances
  (world 73,091 and 34,685 kt; EU production 105 and 2,575 kt), world prices (World PMRK 505.12 and 1,262.12 EUR/t),
  Armington rho1 / rho2 (palm oil 5.3 / 10.6, market1_ch.gms; other oils CAPRI's default 8 / 10, arm/market1.gms),
  non-EU supply elasticities (CAPRI market regions, production-weighted: 0.56, 0.39), EU tariff rows from CAPRI's import
  prices (5.5%, 5.9%), non-EU tariffs, demand p_ElasDem (EU -1.39, -1.28; non-EU -1.25, -1.12), the method of the
  other oils. Palm oil as a biodiesel feedstock is now priced by its market (tools/build/build_biofuel_market.py; before
  held at the 2030 reference price); the EU's biodiesel share of palm oil use is 28.6%.
  EU supply of other vegetable oils: CAPRI's market supply function (per member state PROD in data_market; own-price
  p_elasSupp, EU median 0.977), responding to the EU price against base (MarketModule.EU_MARKET_SUPPLY). The market's
  anticipation of the supply models' response (EU supply relative to the price they last saw) would hold a product
  without a supply model at its base at convergence. Palm oil has no EU supply in CAPRI's market model; FAO_agg's
  105 kt (Belgian refining) stay at base.
- Results (end of batch, textile crops and oils together; base anchors unchanged). 2030 baseline against CAPRI's
  reference: other vegetable oils production 2,575 kt (CAPRI 2,598), palm oil EU use 7,672 kt (7,567). The EU use of
  other vegetable oils, 4,086 kt, is CAPRI's bilateral 2030 market (EU own supply 2,000 + imports 2,108 = 4,108);
  the reference balance file reports 5,707 summed over member states, a difference not traced. Farm-to-Fork: palm oil
  +0.6%, other vegetable oils 0.0% (no shock reaches them: no feedstock use, no supply-model link; CAPRI links the
  oils through cross-price demand terms the model does not have, docs/dev/archive/CAPRI_COMPARISON.md), rapeseed oil +3.1%;
  every EU indicator within 0.1 point of the textile run; gap 4.57 (12 iterations, 698 s, run in parallel with the
  Green Deal one). Green Deal against the run before the textile and oil changes: pork and poultry prices +2.3
  points, beef +0.4, milk +0.6, other indicators within 0.4; gap 21.79 -> 22.13 (30 iterations, 1,203 s); the two
  changes were not run separately in this scenario, so the shift is not attributed between them.
  Test test_palm_and_other_vegetable_oils_are_markets.
- K30 fixed: the crops neither regional CAPRI elasticity source covers (permanent crops, vegetables, tobacco, textile
  crops, table olives) take CAPRI's calibrated own-price supply elasticity of their member state
  (capri_own_price_elasticities.csv, read by no module before) instead of one EU-wide hand-entered value: 1,803
  region-crop cells. The hand-entered values matched CAPRI except tobacco (0.213; CAPRI 0.44 in every member state).
- K32 fixed: the PMP elasticity source reached model regions through the NUTS crosswalk alone (140 of 248); it now
  maps through the shared region map and falls back to the member state's national row, and CAPRI's fodder on arable
  land (OFAR) reaches the model's other fodder (OFOD; before 0.12 everywhere, CAPRI median 1.05). Grown arable area on
  literature elasticities 14.1 -> 1.1 Mha; all grown area 95.8 -> 69.6 Mha (grass 51.6 Mha and set-aside 8.1 Mha have
  no CAPRI elasticity in either source). Base anchors unchanged (base fidelity 0.24 -> 0.29%).
- producer_prices.csv (the EU-wide crop price, a fallback where a member state has no CAPRI price): crop rows
  rewritten as CAPRI's production-weighted EU price by tools/build/build_eu_producer_prices.py; they were of unrecorded source
  (other vegetables 30.8 EUR/t -> 509.1, tomatoes 33.5 -> 394.5, other fruit 24.4 -> 889.2, tobacco 43.8 -> 3,003.4,
  wine 95.5 -> 1,430.1; the textile row, set from member-state data, reproduces at 464.01); rice and table olives
  gain rows (other marketable and industrial crops, nurseries and flowers get none: CAPRI carries them as values). Base anchors unchanged (regions use CAPRI's regional or national prices).
- nutrient_coefs.csv: the retired SHGP row removed and a row name with stray bytes restored to OANI (K33).
- K25 explained, no change: CAPRI's bilateral rows carry the EU's specific duty on rye (TsAppl 94 EUR/t) for Russia
  and others, Ukraine enters without it; the 33.8% is that averaged over origins.
- Results of K30, K32 and K34 together (base anchors unchanged, base fidelity 0.29%): Farm-to-Fork gap 4.57 -> 4.54
  (12 iterations, 612 s, run in parallel with the Green Deal one): beef price +15.9 -> +17.1% (CAPRI +24), pork +38.9
  -> +36.2% (+43), poultry +26.0 -> +24.9% (+18), oilseed prices +15.0 -> +14.3% (+11), oilseed production -14.4 ->
  -13.2% (-15.5), beef animals -15.7 -> -17.0% (-18), sheep and goats -10.1 -> -11.4% (-9.5); others within 0.7.
  Green Deal gap 22.14 -> 20.79 (28 iterations, 1,141 s): pork price +126.2 -> +110.2% (CAPRI +43), poultry +112.3
  -> +99.2% (+18), beef +50.5 -> +53.2% (+24), oilseed production -12.2 -> -9.8% (-15.5), cereal price -0.9 -> -0.4%
  (+8). The three fixes were not run separately, so the shifts are not attributed between them.
- Tests: the 13 tests over 30 s (full-EU or multi-solve; 642 of the suite's 918 s) carry a `slow` marker (pyproject.toml);
  per step `pytest -m "not slow"` runs the other 94, the batch-end run takes all. No parallel test runs.
  test_elasticity_provenance_is_complete accepts the CAPRI_COUNTRY label (K30); the projection-calibration test bounds
  the fodder crops at 5% instead of 1.5% (they are not calibrated: the fodder balances hold them; IE04 silage maize
  -2.9% with CAPRI's fodder elasticities). New: test_supply_elasticities_reach_every_region_from_capri. K36 registered
  (baseline drift where projected fodder and herds' fodder use disagree).
- K36 fixed: the fodder balance rows are exact at the baseline in both directions. They were exact only when the herds'
  fodder use exceeded the fodder output (rhs = max(0, gap)); with use below output (projected 2030 data of FI1D,
  ITF4/5, ITG1, ITI1, LU00 ...) the band forced the fodder area down to the use, and the land went to cereals (FI1D
  barley 43 against a projected 33 kha). The baseline calibration now stops per region instead of stopping for all
  regions when the worst one stalls. FI1D, ITF5, ITG1, LU00 on their own: cereals within 0.3% of their projected
  levels. Base anchors unchanged (the 2017 base balances hold exactly). Full EU 2030 baseline: region-activities more
  than 5% off their projected level 61 -> 1 (fodder included; RO42 soybeans 5.9%), more than 1.5% 218 -> 4; EU
  aggregates against CAPRI's reference barely move (activity median 1.1 -> 1.0%, production 1.2 -> 1.1%).
  Farm-to-Fork gap 4.54 -> 4.58 (12 iterations, 733 s in parallel): cereal price +6.4 -> +7.1% (CAPRI +8), milk
  +34.3 -> +35.5% (+1.5), beef animals -17.0 -> -18.1% (-18), sheep and goats -11.4 -> -12.9% (-9.5), enteric CH4
  -14.4 -> -15.3% (-14.6). Green Deal gap 20.79 -> 19.99 (29 iterations, 1,263 s): pork price +110.2 -> +93.2%
  (+43), poultry +99.2 -> +84.5% (+18), beef +53.2 -> +61.3% (+24), beef animals -41.8 -> -45.7% (-18).
- CAPRI's market supply functions measured on the supply models (supply/calibrate_supply.gms,
  arm/simu_calibration_to_supply.gms), as an option (`market_supply_nq`, run_f2f_2030.py --market-nq; off by
  default): at the converged baseline each product's price is raised by 1% in every regional model (35 products), the
  member states' responses form the Hessian of the market's linear supply (own- and cross-price, feed columns), cached
  on disk (.cache/market_supply_hessian, about 9 min to build); in the market the EU supply of the supply models'
  products follows it through their latest output at the prices they saw. Every diagonal positive; EU own-price
  responses plausible (milk 0.54, wheat 1.4 relative to output). Tested on Farm-to-Fork against the same run without it:
  13 outer iterations against 12, 493 s against 432 s, and results moved within the outer loop's tolerance (beef price
  +17.6 -> +19.4%, beef production -15.4 -> -16.5%, the rest within 0.5; gap 4.58 -> 4.48). It does not speed the loop
  and, as in CAPRI, the equilibrium is the supply models'; kept off.
- CAPRI's food demand (step 2 of docs/dev/archive/MARKET_STRUCTURE_PLAN.md): human consumption from CAPRI's Generalised Leontief
  system per behavioural region (arm/market_model.gms:826-916), with its cross-price and income terms, on by default
  (`food_demand_gl`). tools/build/build_gl_demand.py extracts p_pdGL, p_pbGL and the calibration point for 80 regions
  (gl_demand_*.csv; CAPRI's human consumption reproduced to 1e-7). Consumer prices move additively with the domestic
  price (Cpri_); the GL applies to CAPRI's human-consumption share of each region's use, the other uses keep their
  functions. The commitments are re-fitted to the model's base as CAPRI's trim_gl_commits.gms does
  (`gl_refit_commitments`, least-squares change of d, exact). Checks: elasticities = CAPRI's p_ElasDem (DE) to 5e-6,
  homogeneity 1e-15, demand unchanged at base. Farm-to-Fork gap 4.58 -> 4.22 (17 iterations, 565 s): beef price
  +17.6 -> +23.3% (CAPRI +24), pork +35.0 -> +40.7% (+43), vegetables and permanent crops +12.4 -> +15.7% (+15),
  poultry +24.3 -> +29.4% (+18), milk +35.5 -> +41.1% (+1.5). Green Deal does not converge (K37). New test:
  test_food_demand_is_capris_generalised_leontief. run_f2f_2030.py --no-gl-demand for the earlier demand.
- CAPRI's two EU trade blocks (step 3), as an option (`MarketModule.eu_blocks`, run_f2f_2030.py --eu-blocks): EU_WEST
  and EU_EAST (gams/aggregation/defaultA.agg), each a region of the bilateral market with CAPRI's West-East flows
  (tools/build/build_bilateral_market.py --eu-blocks), the member states inside: supply from their models, GL demand, feed
  bulks, dairy blocks and biofuel feedstocks per member state at their block's prices; the EU's quotas filled by both
  blocks; the supply models of each member state see their block's prices. EU-level data without member-state detail
  are split with CAPRI's 2030 member-state balance (tools/build/build_eu_ms_balance.py, eu_ms_balance_2030.csv). An EU27
  row in the market results reports the EU (sums; production-weighted prices). Base residual 1.6e-9; the one-region
  run is unchanged. Farm-to-Fork: 13 iterations, 467 s, gap 4.22 -> 4.65 (beef price +27.6%: West +29.1, East +11.2;
  poultry +36.2%: West +43.9, East +13.6). Green Deal: unconverged as without the blocks (K37), gap 22.98 -> 22.17.
  Registered: Norway's supply models feed EU_WEST (they fed the one-region EU); young animals clear EU-wide; the market
  supply Hessian is not available with the blocks. New test: test_eu_trade_blocks_data_and_split.
- K37 registered: Green Deal unconverged with the GL demand (young-animal prices at capri-mod's bound of 5 x base).
- bilateral.py: tariff-rate quotas and tariff changes act on one importer row or on the rows of the EU trade blocks.
- Batch of 19 October 2026 (K37, step 3 leftovers, processing, the last market products):
  - K37 fixed: young-animal prices bounded as CAPRI's (+-10 x level, negative allowed; set_start_val.gms,
    widen_bounds.gms) instead of 0.2 and 5 x base; Newton step limited to 30% of the current or the base price; young
    animals clear per market as CAPRI's yaniMarket_ (the EU, or each trade block). Green Deal converges.
  - CAPRI's processing functions (arm/market_model.gms ProcNQ_; tools/build/build_processing_nq.py, processing_nq_*.csv):
    oilseed crushing linear in the crushing margins with CAPRI's Hessian (cross terms among rapeseed, sunflower,
    soybeans), the processing part of the other products' use linear in their prices (cross terms among the
    vegetable oils), replacing the own-margin crushing elasticity and the own-price response of processing
    (`processing_nq`).
  - Fish (FFIS, SFIS, OAQU) and coffee, tea, cocoa (COFF, TEAS, COCO) are markets (58 market commodities): bilateral
    flows, world prices (CAPRI's FAO_agg World PMRK; the three fish share CAPRI's 2,617 EUR/t), Armington and supply
    elasticities, tariffs, demand elasticities by the same builders; GL food demand (their prices were held fixed);
    fish fed in CAPRI's FPRO bulk (other vegetable oils too, which had no feed mapping); EU fish supply from CAPRI's
    market supply functions (EU_MARKET_SUPPLY, p_elasSupp EU medians 0.95-0.98). Every earlier row of the rebuilt
    files unchanged (checked).
  - Legacy world base retired: MarketModule._calibrate_baseline takes production and use from CAPRI's bilateral
    market data of the market year (raw milk: CAPRI's FAO_agg balance), not from hard-coded world totals with fixed
    regional shares.
  - Results, one EU region: Farm-to-Fork gap 4.22 -> 4.44 (16 iterations, 501 s): vegetables and permanent crops
    price +15.7 -> +13.4% (CAPRI +15), pork +40.7 -> +38.7% (+43), cereals +7.9 -> +7.3% (+8), other indicators
    within 0.6. Green Deal converged in 30 iterations (997 s), gap 22.98 -> 22.48: pork price +112.2 -> +104.4%,
    poultry +103.7 -> +99.8%, milk +85.1 -> +81.6%, vegetables and permanent crops +16.2 -> +14.0%. Two trade blocks:
    Farm-to-Fork gap 4.91 (17 iterations, 552 s), Green Deal converged in 42 iterations (1,325 s), gap 22.13.
  - K13 (milk price) re-measured with tools/check/milk_shock_check.py: EU raw milk delivered -5% / -10%, all else at the
    baseline: milk price +31.9% / +67.7% (October: +26% / +55%), butter +38.8%, cheese +23.8% at -10%. CAPRI's GL
    makes the market's derived demand for raw milk even less elastic (consumer prices move additively with the
    market price); CAPRI's +1.5% under -10% milk is further from what star 3.0's coefficients give. Still open,
    waiting for CAPRI's Farm-to-Fork dairy market results.
  - Tests: test_fish_and_tropical_products_are_markets_and_processing_is_capris; 110 pass. One test's market solve
    on a region subset stopped 2.6e-7 short of the 1e-7 tolerance (SOYO, warned).
- Green Deal settings and the pesticide rule (19 October 2026, K38):
  - `greendeal_2030_scenario()` (capri_mod/policy/greendeal.py; `run_f2f_2030.py --scenario greendeal2030`): CAPRI's
    2030 settings from Witzke's production batch, lnds8 org18 pest20 mine13crp surp30, manure trade on;
    GREENDEAL_2030_TARGETS, GREENDEAL_2040_TARGETS. `--targets` reads mineRedu as CAPRI's string (e.g. 13crp).
  - `PolicyScenario.pesticide_rule`: `star3` (star 3.0 pesticides.gms -> conventional_io.gms with yield 'off': no
    yield loss) for the Green Deal group, `jrc121368` (10% yield loss at a 50% cut) for Farm-to-Fork as the report;
    `run_f2f_2030.py --pesticide-rule`. Scenario names print 00 for zero settings as CAPRI's.
  - Runs (one EU region): end-point targets with JRC121368's rule (r22) / with star 3.0's rule (r23_gd_star3pest) /
    CAPRI's 2030 settings (r23_gd2030): pork price +104.4 / +62.8 / +6.2%, milk +81.6 / +64.8 / +10.9%, beef
    +81.6 / +66.2 / +7.9%, cereals production -14.2 / -6.2 / -5.7%, EU N surplus -46.2 / -46.5 / -27.9%, GHG -32.2 /
    -29.6 / -12.2%. Most of the earlier Green Deal livestock price rise came from the settings. No CAPRI result for
    these settings is at hand.
  - Test: test_greendeal_2030_settings_and_pesticide_rule.
- The audit's model concerns (19 October 2026, K39-K48):
  - Oil processing: the audit compared the oils' processing Hessian with p_ElasDem (-0.72) instead of p_ElasProc
    (-1.88, what the Hessian gives): no mismatch. Found instead: CAPRI's ProcNQ_ divides by the 2030 INPE price
    (1.019^13 = 1.2772), the model by 1 (K39, fixed); with it the crushing elasticities equal p_ElasProc exactly.
  - Minimum mineral share: CAPRI has NUTMIN_ only without the inner fertiliser model, its default; the model had both
    (K40, fixed: as CAPRI by default, `--nutmin on` forces it). Its base allocation check ran under the Green Deal's
    mineral caps and called 11 regions data failures (K41, fixed); the coupled form now solves in more regions and
    fails in four to five (IPOPT iteration limit), retried every fourth iteration after two failures.
  - Rations: no ration is chosen outside the supply models any more (K42); the fodder balance's base gap is the
    base ration's, not the current one's (K46, found by decomposing this batch; it moved the cattle chain most).
  - Hard-coded values: non-EU feed functions rebuilt from CAPRI's 2030 calibration for every trade region (K43:
    world use on the generic own-price response 7.0% -> 1.3%); the inert Engel income term and the invented
    fallbacks (200 EUR/t, 100 kt, -0.25) removed (K44).
  - Young animals: checked against CAPRI's own market run without voluntary coupled support (tools/run/run_vcs_2030.py
    now compares them): CAPRI's calves move twelve times its beef price; the model's calves +15.0% (CAPRI +26.3%),
    lambs +17.0% (+10.7%), replacement cows -14.5% (-0.2%) (K48). The cattle chain's equilibrium shifts by several
    points with changes outside it (K47, open). Egypt's oilseed rows (K45, open).
  - Runs (one EU region; r27): Farm-to-Fork 11 iterations, 791 s, gap 4.44 -> 4.38 (cereal price +9.8%, beef +20.3%,
    pork +33.1%, poultry +25.3%, milk +37.5%; sheep and goats -6.8%). Green Deal end-point targets 25 iterations,
    1,298 s: beef price +41.7%, pork +39.0%, milk +46.7% (r23 star 3.0 pesticide rule: +66.2 / +62.8 / +64.8).
    Green Deal 2030 17 iterations, 3,546 s (other jobs on the 2 cores), pork price +5.6%, milk +10.5%, EU N surplus
    -28.0%. Run time then cut (K41): measured alone 2,539 s -> 1,692 s (16 iterations; the coupled fertiliser solves
    try what solved the region last first, the warm start with the adaptive barrier, the inner model's iterate before
    the generic start; a region failing twice is retried every fourth iteration); EU indicators within 0.15 points.
  - Tests: test_processing_inpe_and_nonEU_feed_are_capris_2030, test_rations_are_chosen_only_inside_the_supply_models;
    test_min_mineral_share_floor_follows_capri checks CAPRI's switch rule.
- Diagnosis of the crop-group allocation failures (20 October 2026, K49): tools/check/diagnose_fert_dist.py and the
  supply module's dump (env CAPRI_FD_DUMP, off by default); IPOPT's per-call log (env CAPRI_FD_LOG). The failures
  are not the solver: at the conic solution no allocation exists under CAPRI's constraints (mineral N above the sum
  of the per-group Green Deal caps; mineral N <= 0 in PT30). Next: the regional model in CAPRI's own NLP form.
- Package size: the 30 MB limit was lifted (19 October 2026); the zip carries every file again, including
  capri_data/validation/greendeal_2030/capri_marginal_terms_max_2030.csv.xz and
  capri_data/sources/capri_star/p_elasSupp_own_price.txt.xz (only __pycache__ and .pytest_cache are left out).
- tools/check/compare_runs.py: the cereal price index now includes rye, oats and other cereals (value-weighted, as
  before for wheat, barley and maize); the vegetables-and-permanent-crops index includes table grapes once they have a
  market. Indicators of earlier runs change accordingly (Farm-to-Fork cereal price +6.2 -> +6.5% for the run before K24).
- The same fixes, without the prototype's model change, are tagged 9t.1 (capri-mod-9t1.zip). Comparison of 9t, 9t.1
  and the prototype in three scenarios: docs/dev/archive/COMPARISON_9t1_PROTO.md.

## Sprint 9t: one parameter file; land supply of combined CAPRI regions (October 2026)

- **`capri_data/shared/model_parameters.csv`** holds every constant the economics and accounts rest on (55 rows:
  CAPRI's parameters, IPCC factors as CAPRI uses them, JRC121368's assumptions, the Nitrates Directive limit, two
  literature values for the nitrate-limit option, the outer loop's damping and the land-rent rule as model settings),
  each with unit, kind and source; `capri_mod/params.py` reads it. Numerical tolerances stay in code. A test keeps
  file and code in step (no row unused, no parameter missing). Orphans removed on the way (an unused Nitrates
  Directive constant, an unused nitrate CH4 factor, an unused organic-gap share). Results identical: a 6-region
  Farm-to-Fork and carbon-tax run compared value for value before and after.
- **Land supply of combined CAPRI regions** (`tools/build/build_land_market.py`): the land owners of several CAPRI regions
  respond each to the same rents, so their combined supply is the sum of their responses - curvature
  (sum Q_c^-1)^-1, not the area-weighted average of the matrices, which overstated it (FI1D about twice). Ireland's
  NUTS-2016 regions take their own shares of the NUTS-2013 regions (IE04 = 65.4% of IE01, IE05 = 86.2% of IE02, IE06
  the rest of both) instead of one pooled matrix, which had spread IE01's flexible land onto IE05.
- With them, IE05's nitrogen-balance price had two branches (the balance slack from ~10 EUR/kg N up, ~335 when only
  herds can still cut it) and the search, reset each outer iteration, did not always close its bracket in 8 solves:
  the run alternated between the branches and stopped unconverged at 25 iterations. 16 solves per region and
  iteration close it (NBAL_INNER_MAX); converged in 23 iterations, 756 s.
- Farm-to-Fork: indicators within 0.1 point, gap 4.26 (4.27); Irish grassland +22 and +50 kha in IE04 and IE06.
  Green Deal: within 0.5 point (beef price +34.6%), 18 iterations, 799 s.
- 92 tests.

## Sprint 9s: synthetic data removed (October 2026)

Audit first (docs/dev/SYNTHETIC_DATA_AUDIT.md: a full run under line coverage, every fallback evaluated for all 248
regions, the 2017 inputs compared cell by cell with CAPRI's 27 member-state results), then:
- **Crop premiums, costs, prices, yields from CAPRI for every region** (`tools/build/build_crop_economics_2017.py`):
  1,957 region x crop cells had taken their premium from `cap_payments.csv` - the loader's random generator written
  to disk - because the premium file covered 192 regions in CAPRI's codes (fodder, set-aside, wine, fibre never
  matched); wine and fibre costs were template fills, fibre yields a lognormal draw, wine prices national fills in
  36 regions. The loader's cap on horticultural costs (2x the EU median: other fruit in Austria 8,747 EUR/ha against
  CAPRI's 27,000-37,000) is removed. `cap_payments.csv` now holds CAPRI's premium per ha of UAA (budget report only).
- **Methane and CO2 as CAPRI accounts them** (`tools/build/build_ghg_coefs_2017.py`): manure and enteric CH4 per head
  from CAPRI's CH4MAN / CH4ENT (regional; 2030 by CAPRI's reference factors) instead of IPCC flat factors (EU 2017
  manure CH4 1,072 kt flat against CAPRI's 1,396); CO2 from liming per ha of every crop (CAPRI's UAAR CO2LIM, DE11
  116 kg/ha) instead of 600 kg limestone on arable land; CO2 from urea = mineral N x the member state's urea share x
  44/28 instead of 30% x 0.2. GHG reported as all items, **non-CO2** (compared with JRC121368) and CAPRI's **GGWP**
  (non-CO2 + liming), the emission tax's base (supply_model.gms GWPTOT_).
- **Yield response to price**: CAPRI's p_yieldElas (cereals 0.3, oilseeds and potatoes 0.2, others 0) instead of
  0.15 for every crop.
- **No generators, no generic fallbacks**: the loaders' synthetic branches and the environmental module's IPCC /
  literature fallback tables (N excretion, N fixation, N content, manure N2O 2%, ammonia, deposition) are removed;
  a missing file or region raises, and a test checks every region with a herd or crops has CAPRI's coefficients.
  CAPRI tables kept as dictionaries in code (cost shares, feed-cereal weights) moved to CSV.
- Results: the 2030 baseline against CAPRI's reference is unchanged (activities 1.3%, production 1.1%); Farm-to-Fork
  gap **4.31 → 4.06** (cereal price +8.8 against CAPRI's +8, veg+perm price +13.5 against +15, cereal production
  -15.0 = CAPRI, manure CH4 -14.6 against -12.2), 562 s; Green Deal 817 s, prices 1-3 points lower,
  manure CH4 -18.2% (was -20.6%), herds within 0.6 points.
- Then the open items: CAPRI's **fixed activities** (OOIL, OIND, OANI held at their data level, sets.gms FACT) and
  no other-oilseed market (CAPRI has none; the invented world total removed); CAPRI's **grass** dry matter (0.22) and
  fresh yields in every region (56 regions had template yields); CAPRI's **land market** for Ireland (IE01 + IE02)
  and FI1D. Farm-to-Fork gap 4.06 → 4.27, all of it Ireland's land response (grassland +750 kha under the
  per-hectare surplus target); Green Deal within 2.6 points; 531 / 836 s.
- 91 tests.

## Sprint 9r: regional solves in parallel; CAPRI's tariffs for every trade region (October 2026)

- **Parallel regional solves.** At given market prices the regional supply models are independent (CAPRI solves
  them one after another, or as parallel GAMS grid jobs), so `SupplyModule.run` now spreads them over worker
  processes, one per core (`CAPRI_WORKERS` or `SupplyModule.n_workers` to change it; 1 = in one process). The
  workers are forked for each supply call, so they start from the module's current state; each returns its region's
  result, regional model, land and N-price state and cache entries, merged in the regions' order. Results are
  identical to the last digit: full Farm-to-Fork and Green Deal runs compared with the one-process runs, every
  saved figure equal.
- Run times on 2 cores: Farm-to-Fork 799 → 463 s, Green Deal 1537 → 881 s; test suite 782 → 545 s. The supply
  share falls to about 60% of a run; the rest (market, emission-tax coefficients, reporting) is one process.
- **Tariffs.** The market's domestic price levels take a tariff per trade region and commodity. Only the EU row came
  from CAPRI; for the other 28 regions there was no data file and the loader drew them at random, from a module-level
  generator, so every model built in a process got different tariffs (and different oilseed-crushing parameters,
  which use the price levels): two models in one process differed by up to 1.3 kha in a region. Now
  `tools/build/build_tariffs_2017.py` gives every region CAPRI's own measure, as the EU row: total protection on its imports
  from outside the region, ImportP / (Fob + TCost) − 1 over CAPRI's 2017 bilateral flows (the EU row recomputed this
  way from the member states agrees to 0.1 point). Farm-to-Fork: no indicator moves by more than 0.1 point, gap 4.31
  (4.30); Green Deal unchanged. The loader no longer generates tariffs (EU row only, with a warning, without the file).
- 88 tests (new: parallel and one-process solves equal).

## Sprint 9q: CAPRI's 2030 rations and fodder in the projected baseline (October 2026)

- The 2030 rations and requirements are CAPRI's 2030 reference's per head (factors per region, animal and feed on the
  2017 rations; `tools/build/build_ration_trajectory_2030.py` → `capri_ref_ration_2030.csv`), and the fodder balances'
  usable fodder per ha follows CAPRI's FEDM / LEVL of the fodder crops (`capri_ref_fodder_2030.csv`; silage maize for
  biogas in Germany). Before, the 2017 mix scaled by one factor did not match the projected fodder output.
- Regional drift of the baseline from its projected levels: median 0.01%, 90th percentile 0.36% (fodder crops 1.1%,
  was 17%). Against CAPRI's 2030 reference: activities 1.3%, production 1.1%, domestic use 1.6% (medians). Farm-to-Fork
  799 s (fewer calibration rounds); gap 4.30.

## Sprint 9p: projection layer - CAPRI's reference as the baseline, baseline calibration (October 2026)

- **Trajectory**: CAPRI's 2030 reference (CAPMOD's reference run over CAPRI's 2017 results: levels, yields, land
  types per region; `tools/build/build_trajectory_capri_ref.py` → `capri_ref_2030.json`, default in
  `tools/run/run_f2f_2030.py`; `--trajectory captrd` for the trend projection). Land now follows CAPRI's 2030 land types
  per region (the projection read no land block and kept 2017 land). Projected data vs CAPRI's reference: median
  2.7% → 1.0%.
- **Baseline calibration** as CAPMOD's: the baseline of a projected year moves the regional models' linear terms by
  Q (x − target) until each region reproduces its projected levels (fodder crops excepted). Regional drift median
  0.73% → 0.13%, 90th percentile 12.6% → 3.9%; the scenario starts from the calibrated baseline. Baseline adds ~2
  outer iterations (Farm-to-Fork 785 → 984 s).
- **Feed bulk prices 2030** in the rations: CAPRI's feedBlkPrice_ CES of the 2030 product prices per member state.
- Against CAPRI's 2030 reference: activities 3.8 → 2.6%, production 3.4 → 1.4%, domestic use 2.8 → 1.7% (medians).
  Farm-to-Fork gap 4.37 → 4.23 (milk price +27.8%, pork +35%, sheep −8.7%).
- Open: fodder crops in the projected baseline (rations of 2017 scaled; CAPRI's 2030 reference rations would close
  it: closed in 9q). 87 tests.

## Sprint 9o: pigs, manure N2O and ammonia diagnosed; market speed (October 2026)

- **Pigs (−21.9% against CAPRI's −14.5%)**: the whole overshoot is two regions. Brittany and Lombardy lose all their
  pigs (11.2 of the 28.0 M places lost); the rest of the EU loses 14.4%, CAPRI's figure. Their N prices (EUR 63 and 71
  per kg N) come from the tiered target: CAPRI's baseline surplus of 176 and 217 kg N/ha gives cuts of 57% and 65%,
  against 36% for the nine regions JRC121368 relaxed - which the model takes as the nine highest surpluses per ha (all
  Dutch, Belgian and Maltese). The report names them only as "high GNB values associated with high animal numbers"
  that "generated infeasibilities". Sensitivity (s87: the nine with surplus above 150 kg/ha and the most manure N:
  Brittany, Lombardy, Ireland's IE05, Dutch, Belgian and Danish regions): pigs −18.8%, gap 4.36 → 4.15, but pork +27%
  (CAPRI +43). Default unchanged (the report does not name the regions); recorded.
- **Manure N2O (−23% against −3.2%) and ammonia (−44% against −33%)**: manure N falls 21% (herds, a quarter of it in
  Brittany and Lombardy); technologies −2.2 Mt CO2-eq net, where CAPRI's ammonia options add +6.2 Mt. Inhibitors on
  manure are adopted on 49% of manure N: with CAPRI's calibration any region whose N price exceeds ~EUR 0.4/kg N adopts
  them, and the model's binding regions are at EUR 5-70. Both follow the regional N prices; no defect in the accounts.
- **Market speed**: the trade system's prices computed once per evaluation instead of twice; supply and demand
  arithmetic in arrays; the market loop's damping now recovers after a damped step (a single halving had slowed every
  later step: market solves ran to their 60-step limit, now ~40). Farm-to-Fork: 865 → 747 s, results within 0.1 point.

## Sprint 9n: milk price re-checked; speed and reproducibility (October 2026)

- **Milk price (Farm-to-Fork +28.9% against CAPRI's +1.5%)**: re-examined, no defect found. EU milk delivered falls
  6.5%; product prices rise 5-21% (butter +21%, cheese +8.5%); fat +30%, protein +16%; raw milk +29%. Star 3.0's
  block passes this on as CAPRI's equations do (product price = fat and protein value + processing margin, margins
  falling with throughput, raw milk almost all fat and protein value); member states move with their own milk (the
  Netherlands −17% milk, +44% price; Germany +1%, +16%). JRC121368's +1.2% with milk −10% cannot come from star 3.0's
  coefficients; settling it needs a star 3.0 scenario result with a dairy shock.
- **Speed** (behaviour unchanged; profile of a full Farm-to-Fork run): scalar pandas lookups in the organic and
  pesticide cost terms, the breeding columns and the biofuel state replaced by dicts and arrays; the N balance of one
  unit of an activity memoised (it reads only the activity's own yield and factors); the conic regional problems
  assembled from sparse blocks instead of a cell-by-cell LIL matrix; the biofuel feedstock loop skipped where only
  biofuel use is needed; the demand reference frames built once. Farm-to-Fork 2030: 84 s → 67 s per outer
  iteration (−21%), 1006 → 865 s for the run.
- **Reproducible runs**: string hashing is randomised per Python process and the model iterates sets of names in a
  few places, so two runs of one scenario differed by up to ~0.2% (degenerate regions more: Dutch laying hens 10-20%).
  `tools/run/run_f2f_2030.py` and `tools/run/run_vcs_2030.py` fix `PYTHONHASHSEED=0` (re-exec), the Dockerfile sets it; with
  it a run repeats exactly. Farm-to-Fork gap 4.36.

## Sprint 9m: inhibitors on manure under the emission tax (October 2026)

- CAPRI's nitrification inhibitors on applied manure (NITR_INH_MAN) were decided at the nitrogen price only. Under
  the tax their value per t of manure N now adds the tax on what they save, as the accounts count it: the mineral N
  they displace (soil N2O), application N2O x CAPRI's literature effect N2OAPP (0.38 in Upper Bavaria), less the
  indirect N2O of the extra application NH3 (NH3APP −0.23); the animals get the tax saved at the adopted share.
- EUR 50/t, full EU 2030 (s84): adopted on 34% of manure N; GHG −10.5% (s83 −9.5%), manure N2O −15.9% (−10.3%),
  fertiliser N2O −14.4%, ammonia +1.9% (−2.5%): the tax trades ammonia for nitrous oxide, as CAPRI's literature
  factors imply.
- 86 tests.

## Sprint 9l: fertiliser options under the emission tax (October 2026)

- Under CAPRI's ghgTax the fertiliser-efficiency options are in the regional model without a nitrogen row: crops'
  mineral N becomes the conic model's variable (as with a nitrogen row), taxed at the accounts' soil N2O factor (the
  crops give back the part their own emission coefficient carries); options with CAPRI's literature side effects
  (nitrification inhibitors, p_litRevFertTechs) carry those instead of their N saving, as the accounts count them.
- EUR 50/t, full EU 2030 (s83): GHG −9.5% (s82 −8.0%), fertiliser N2O −13.3% (−2.3%), N surplus −10.8%, ammonia
  −2.5%; inhibitors on 15% and precision farming on 20% of the area.
- Still outside the tax: inhibitors on manure (decided at the nitrogen price only; closed in 9m).
- 86 tests.

## Sprint 9k: manure and ammonia in every EU solve (October 2026)

- **CAPRI's crop nutrient balance (NUTNED_) in every EU solve**: the crop-need row (all manure, imports included,
  within the crops' need at the manure's availability) was built only under a nitrogen target; CAPRI has it in every
  run. `SupplyModule._manure_context` hands each EU regional model its manure N per unit, crops' base mineral N and
  base yields (`use_nutned_always`, on); Norway is left out (msNoEU).
- **Manure trade in every EU solve with trade on**: the pool columns no longer need a nitrogen row. Their cost is
  the pool price alone: CAPRI calibrates its trade-cost constants from the base duals (define_manure_trade_costs.gms
  FINALIZE), which with a fixed fertiliser price absorbs the fertiliser bought or saved per t traded; the old
  `sub x p_f` terms also leaked into the pool clearing (the price was read back from the column's cost, so each pool's
  price carried its regions' own fertiliser terms). The pool clearing now reads the price the region was solved at.
  Baseline trade deviation: 0.1 kt N.
- **Emission tax on the ammonia options and manure trade**: under CAPRI's ghgTax the ammonia options are in the
  regional model without a nitrogen row, each with its emissions per unit of share (manure N2O through the loss
  cascade, a finite difference of the accounts; indirect N2O of the NH3 kept; soil N2O of the mineral N it displaces);
  traded manure carries the soil N2O of the mineral N bought or saved. Without a nitrogen row or a tax they stay at
  their base shares (CAPRI's thresh calibration), as before.
- Full EU 2030: Farm-to-Fork unchanged (gap 4.37); Green Deal unchanged within 0.8 points (pool prices now reported,
  EUR 25-28/kg N in the livestock pools); EUR 50/t tax: GHG −8.0% (−6.8% before), manure N2O −10.3% (−3.2%),
  ammonia −0.9% (−2.5%): low-emission spreading falls 40.8% → 32.5% (its NH3 kept raises application N2O), covered
  storage rises 15% → 28%, air purification to 6%, acidification to 1.4%.
- Fertiliser options under a tax alone: still only with a nitrogen or mineral-N row (closed in 9l).
- 85 tests.

## Housekeeping (October 2026)

- **Licence: GNU GPL version 3** (GPL-3.0-only): `LICENSE` holds the GPLv3 text, `NOTICE` the copyright and GPL
  notice; `pyproject.toml` and `CITATION.cff` updated (the citation file still said MIT).
- **Container**: `Dockerfile` (Debian bookworm-slim, Python 3.11 in a virtual environment, non-root user; default
  command the test suite) and `.dockerignore`. `requirements.txt` and `pyproject.toml` now list Clarabel as required
  (the regional problems with feeding inside use it) and name the package `capri_mod` (they still said
  `capri_python`).
- **`capri_data/fao_2021` moved to `capri_data/sources/fao_2021`**, with `shared/trade_flows_2021.csv`: FAOSTAT 2021
  extracts that the model does not read (its trade and balances are CAPRI's); `tools/build/recalibrate_trade_2017.py`
  reads the CSV from there. 87 declared inputs.
- README: chapter "Contributors" removed; manure market default and install instructions corrected.

## Sprint 9j: manure trade checked against CAPRI (October 2026)

- **Base manure trade rebuilt** from CAPRI's 2030 Green Deal reference with endogenous technologies (MTRADE.NITF,
  EXCRET.NITF per CAPRI region, per group of CAPRI and model regions; `tools/build/build_manure_trade_base.py`). The old
  file had no builder and matched by CAPRI code: Belgium, Italy, Poland, Sweden, Romania, Ireland and others had no
  trade (73 exporting and 76 importing regions; now 113 and 111; 1.2 Mt N between EU regions).
- **The base trade counts only where the run trades manure** (`EnvironmentalModule.set_manure_trade`, also in the
  supply models' balance): Farm-to-Fork as JRC121368 (no trade) keeps all manure in its region in the scenario and
  its baseline, as the report's CAPRI. F2F gap 4.53 → 4.36.
- Green Deal (star 3.0 settings, trade on): 1.1 Mt N of manure moves against the base pattern; the importing regions
  no longer give up crops (−4.2% crop area against −5.4% elsewhere). The runner reported pool prices from the
  unprojected model (0): fixed.
- 84 tests.

## Sprint 9i: no post-solve modules; CAPRI's emission tax inside the supply models (October 2026)

- **Feed module retired**: the post-solve requirement functions and feed balance (off by default, superseded by
  feeding inside the supply models since Sprint 4) are gone with their data (`coco_feed_availability_national.csv`,
  `capreg_feed_requirements.csv`); `results["feed"]` now reports the supply models' feed use per region, animal
  and bulk.
- **Post-solve abatement retired**: the net-revenue MACC, the EcAMPA measures at full uptake and CAPRI's portfolio
  applied after the solve (`capri_mod/abatement/`, `ecampa_measures.csv`, `capri_ghg_mitigation.csv`,
  `capri_mitigation_potential.csv`). CAPRI's options are endogenous in the supply models.
- **CAPRI's emission tax (ghgTax)** in the supply models (`capri_mod/supply/ghg_tax.py`): each column's emission per
  unit at the baseline solution (finite differences of the accounts; cattle enteric CH4 per t of feed fed), EU
  regions only; `PolicyScenario.carbon_tax`, `carbon_tax_scenario()` (the proxy payments it used are gone),
  `run(carbon_price=)`, `run_f2f_2030.py --scenario carbontax`. EUR 50/t: GHG −6.8%, enteric CH4 −10%.
- 83 tests, 88 declared inputs.

## Sprint 9h: CAPRI's feed bulks complete, residual feed markets (October 2026)

- **All five tradable feed bulks per member state** (FCER, FPRO, FENE, FOTH, FMIL; `feedBlkPrice_`, `feedShareEqu_`,
  p_rhoFeed 6/6/5/0.5/0.5): every ration's bulks priced at the member state's index (before: FCER and FPRO only,
  energy-rich, other and milk feeds at base prices); feed use of the FENE, FOTH and FMIL products from the supply
  models' bulks. Feed shares now of total use including processing; the feed correction is added to the row
  (crushing demand kept). Dairy feed per member state's FMIL bulk.
- **FENI and FPRI are market commodities** (45): CAPRI's bilateral flows, prices and elasticities; EU output by
  CAPRI's `MaprFeed_` from cereals' and sugar's food, processing and biofuel use (`tools/build/build_feed_byproducts.py`,
  `feed_byproducts.csv`); non-EU p_elasSupp and p_ElasFeed (`build_feed_demand_nonEU.py`). Baseline exactly
  CAPRI's 2030 EU output and use. docs/FEED_MARKETS.md.
- Farm-to-Fork 2030: gap 4.59 → 4.53; FENI and FPRI prices −10%. 87 tests, 91 declared inputs.

## Sprint 9g: CAPRI's feed options on, as star 3.0 runs them (October 2026)

- **Low-nitrogen feeding** (`envind/low_n_feed.gms`, `ghgTechLowNFeed 1`): per region and animal from CAPRI's
  requirement corrections p_animReqCorrFac and res_17 manure N (`tools/build/build_lownfeed_effects.py`,
  `lownfeed_effects.csv`); a column of the regional models; curvature per unit of the eligible share (also fixes the
  breeding options where the eligible share is below 1).
- **Linseed and nitrate** (`envind/line_nitr.gms`, `ghgTechLineNitr 1`, a switch): requirement effects as
  supply_model.gms REQSE_/REQSN_, maximum shares from CAPRI's max calibration run (LINE_Tot, Nitr_Tot now extracted
  by `tools/build/extract_capri_costsavings.py`), CAPRI's costs halved, CH4ENT in the emission accounts
  (`tools/build/build_supplement_effects.py`, `supplement_effects.csv`). 3-NOP registered. The ration model's early
  nitrate ingredient is ignored when these columns exist.
- Farm-to-Fork 2030: gap 5.15 → 4.59; low-N feed 42% of manure N (Table 17: 0%), linseed 0.8%, nitrate 0.2% (7%).
- `tools/run/run_tests.py` uses its own fixtures even with pytest installed. 86 tests, 90 declared inputs.

## Sprint 9f: CAPRI's dairy block on, as star 3.0 runs it (October 2026)

- Rule: a block star 3.0 runs is on and judged against its own CAPRI reference; the Farm-to-Fork gap is recorded.
- **Nine dairy products traded**: FRMI, CREM, COCM, WMIO, CASE become market commodities (43) with CAPRI's bilateral
  flows, FAO_agg world prices and balances, Armington and p_ElasDem elasticities (`tools/build/build_dairy_trade_params.py`;
  the four traded before get CAPRI's weighted p_ElasDem too). Non-EU dairy demand follows the regions' p_ElasDem.
- **Raw milk, fat and protein per member state** (FatsProtBal_, ProcMargM_, DairyNQ_ per RMS); regional models get
  their member state's milk price, relaxed per member state; convergence on member states >= 1% of EU milk (Cyprus
  circles; reported in `metadata["milk_small_ms_gap"]`).
- **Dairy block on by default** (`use_dairy_block = True`; `--no-dairy-block`).
- Baseline: dairy products within 3.6% of CAPRI's 2030 reference; domestic-use median 3.7 -> 3.0%.
  Farm-to-Fork: raw milk +34% (CAPRI +1.5), dairy cows -7.8% (-10), sheep -12.2% (-9.5); gap 3.77 -> 5.15 (milk
  price 1.6 points). Outer-loop trace names the region and loop that keep a run open. 84 tests. docs/DAIRY_PROCESSING.md.

## Sprint 9e: CAPRI's inner fertiliser model and the mineral fertiliser reduction (October 2026)

- **Inner fertiliser distribution model** (star 3.0 default `useInnerFertDistModel`; `capri_mod/fert/inner_fert_dist.py`):
  CAPRI's posterior-mode allocation of mineral, manure and residue N over its 17 crop groups (gamma priors,
  `NUTNED_`, `fertDistExcr_`, `fertDistCres_`, beta regulations), on CAPRI's 2030 priors
  (`tools/build/build_fert_dist_priors.py`: crop-level dump flows summed to the groups; postModePerHa reproduced to 4e-5
  against CAPRI's priFertDist results; 250 CAPRI regions + country fallback). Returns CAPRI's priors exactly at the
  baseline's totals in every region (tested). Reported per run as `results["fert_dist"]`. With all flows positive
  it leaves the regional totals as they were (the sum of `NUTNED_` is the balance's identity), so it changes no
  result by itself; Farm-to-Fork with it and the old technology base: gap 3.31, every indicator within 0.1 point.
- **Mineral fertiliser reduction, `mineRedu`** (Green Deal; scenario shock, EU27): "20" as `minfert_redu_uaa.gms`
  (mineral N per ha of land <= baseline x 0.8), "10/13/17/20crp" as `minfert_redu_by_crop.gms` (caps per crop group
  from the baseline's allocation, groups below 30 kg/ha and CAPRI's listed pairs held at baseline - read from the
  GAMS file by year, `tools/build/build_mineral_redu_rules.py` - the "f2f" and "limCres" regulations in the inner model).
  A mineral-N row in each regional model with the balance's own coefficients; fertiliser technologies act on it.
  The ammonia options' manure N kept from losses displaces mineral N on that row too.
  `greendeal_scenario(mineRedu=)`, `run_f2f_2030.py --mine-redu`. Green Deal 2030 with 20crp against mine00:
  cap binding in 49 regions (median 3.3 EUR/kg N), cereal price +1.7 points, cereal output -1.1, fertiliser N2O -0.8.
- **Fix: the fertiliser technologies' base.** Inside the conic model they scaled each crop's whole mineral
  coefficient, which includes its share of the manure-covered need; the accounts scaled the mineral rate only, so
  the nitrogen row counted ~40% more mineral N saved than the reported balance (Upper Bavaria wheat 108 against 77
  kg N/ha). They now act on the mineral rate in the rows and in the costs, as CAPRI's mineral x (1 + E). Farm-to-Fork:
  N surplus -32.1 -> -34.3% (CAPRI -33.5), herds -1 to -3 points more (pigs -23.1%, dairy cows -13.7%), fertiliser
  N2O -42.9%; **20-indicator gap 3.31 -> 3.77**, all of it from this fix (s63: old base, 3.31).
- `OWN_RESIDUE_CROPS` = CAPRI's permanent groups (GRAS, APPL, CITR, TAGR, WINE, OLIV); OFRU and NURS are arable
  groups in CAPRI (VEGE, OAFC). Star 3.0's "minimum shares of anorganic fertilizers" is false: no floor (doc fixed).
- Removed orphan `capri_fertiliser_allocation_2030.csv` (153 regions, unread). 83 tests; 88 declared inputs.
  docs/FERTILISER_ALLOCATION.md.

## Sprint 9d: the biofuel loop closed - DDGS, CAPRI's feed bulks, processing, mandates (October 2026)

- **DDGS** is a market commodity (38): output from the ethanol plants' cereal feedstocks (`prodQuantBiofBy_`,
  CAPRI's 72.3 Mt reproduced in every region), traded (rho1 1.2, rho2 2.4), its producer price in the plants'
  feedstock cost (`biofFeedCost_`). Stays a market without BIOF_M, as in CAPRI.
- **CAPRI's feed bulks** (`feedBlkPrice_`, `feedShareEqu_`; `tools/build/build_feed_bulks.py`): per member state cereals
  (FCER) and protein-rich feed (FPRO, with DDGS) are split into products by a CES (rho 6) on their prices; the
  bulk follows the member state's herds and rations, its price index goes to the rations and per-head feed costs.
  Replaces the single EU cereal index and cake index (`CAPRIModel._feed_shares`, `_cake_feed_shares`,
  `FEED_DEMAND_COMMODITIES` removed).
- **Non-EU DDGS feed** from CAPRI's p_ElasFeed; `feed_demand_nonEU.json` now built by
  `tools/build/build_feed_demand_nonEU.py` (reproduces the earlier 125 entries exactly; adds DDGS and Ethiopia).
- **Non-fuel ethanol processing** from CAPRI's `ProcNQ_` (own-price Hessian `p_hessNQProc`).
- **Mandate shock** `PolicyScenario.biofuel_mandate` (`change_biof_mandate.gms`), `run_f2f_2030.py --biofuel-mandate`.
- Farm-to-Fork 2030: gap 3.31; beef/pork/poultry prices +0.4–0.6 points; EU DDGS −7%, price −3.8%. Baseline:
  DDGS within 2.3% of CAPRI, domestic-use median deviation 3.7%. 81 tests. docs/BIOFUEL_MARKET.md.

## Sprint 9c: endogenous biofuel markets, CAPRI's BIOF_M (October 2026)

- **Bio-ethanol and bio-diesel are market commodities** (37 now) with CAPRI's equations per CAPRI market region:
  supply on the processing margin (`SupplyBiof_`; non-agricultural, second-generation and exogenous output fixed),
  use from the mandate plus a sigmoid in the price against fossil fuel (`biofDemShare_`, `biofDem_`, `Cpri_`),
  bilateral trade with CAPRI's 2030 flows and Armington elasticities (rho1 2.2, rho2 4.5). Calibrated as
  `biofuel/def_biofuel_params.gms` to CAPRI's 2030 reference (`tools/build/build_biofuel_market.py`, replacing
  `build_biofuel_feedstock.py`; `market/biofuel_market.csv`); every region's output and use reproduced.
- Feedstock use follows the biofuel output, now in every region (non-EU too).
- star 3.0's GUI default and capri-mod's: `CAPRIModel.biofuel_markets`, `PolicyScenario.biofuel_markets`,
  `run(biofuel_markets=)`, `run_f2f_2030.py --no-biofuel-markets`; held for the scenario and its baseline.
- Farm-to-Fork 2030: EU ethanol output −4.3%, biodiesel −1.4%, ethanol price +8.6%; feedstock use for biofuels down
  (other cereals and wine −24%); gap 3.29 → 3.32. Baseline: EU biofuel output and use within 0.1% of CAPRI.
- REGISTERED then, closed in Sprint 9d: DDGS and glycerine at reference prices (no DDGS market, DDGS not in rations); non-fuel ethanol use
  fixed. docs/BIOFUEL_MARKET.md. 80 tests.
- Orphans removed: `MarketModule._demand_response_ref` (a pre-vectorisation copy of `demand_response` with no
  caller), `tools/build_biofuel_feedstock.py` and its uncompressed extract (superseded by `build_biofuel_market.py`).

## Sprint 9b: scenario settings as star 3.0 does (October 2026)

- capri-mod's defaults are star 3.0's (installation GUI, docs/SCENARIO_SETTINGS.md): manure trade on by default.
- Each scenario carries its own settings (`PolicyScenario.manure_trade`, `surplus_rule`, `endotech`), applied to the
  scenario and its baseline: `greendeal_scenario()` = star 3.0's files (surptot.gms rule, manure trade on, genomics
  0); `farm_to_fork_scenario()` = JRC121368 (tiered rule, 36% cap, manure trade off, genomics 0.2).
- `run_f2f_2030.py --scenario f2f|greendeal` (default f2f) replaces `--config`. Green Deal switches accept CAPRI's GUI
  values only. Farm-to-Fork gap 3.29. 79 tests.

## Sprint 9a: scenario configurations - star 3.0's surplus rule; pig diagnosis (October 2026)

- **Surplus target as scenario configuration**: CAPRI star 3.0's `surptot.gms` cuts every EU NUTS2 region's baseline
  surplus per hectare by surpRedu% (homogeneous 50%); JRC121368's tiered rule with the nine-region 36% cap is kept.
  `PolicyScenario.surplus_rule` / `surplus_cut`, `greendeal_scenario(surplus_rule=)`, `run_f2f_2030.py --surplus-rule`
  and `--config jrc121368|star3` (whole configurations: surplus rule, manure trade, genomics).
- Farm-to-Fork under star 3.0's own configuration: EU surplus -46% (JRC121368 -33.5%), pigs -23%, gap 8.1 against the
  report; the report's configuration gives 3.29. JRC121368 is comparable only with its own configuration.
- Pigs: the overshoot sits in Brittany and Lombardy (N price EUR 68 and 55/kg, pigs -100%) where, without manure trade,
  only animals can carry the cut.
- Dairy block in the bilateral market: the EU raw milk price comes from the block (it had been dropped). Still opt-in
  (raw milk +86% with the block).

## Sprint 8m: CAPRI's bilateral market, TRQs, and a 2030 baseline on CAPRI's trend projection (October 2026)

- **CAPRI's market model** (`capri_mod/market/bilateral.py`, `MarketModule._solve_bilateral*`, default
  `market_structure = "bilateral"`): a market price per region, total use an Armington aggregate of domestic sales
  and imports (rho1), imports a CES over origins (rho2; CAPRI's `market1.gms` / `market1_ch.gms` values), bilateral
  flows priced at the exporter's price plus CAPRI's transport costs and tariffs. Data from CAPRI's own market
  results of the run's year (`tools/build/build_bilateral_market.py`: 2017 base market, 2030 Green Deal reference);
  CAPRI's flows kept at calibration with domestic sales absorbing the model's production; baseline runs
  recalibrate at each outer iteration (reference prices); successive linearisation with an exact Newton solve
  per product. Replaces one world price per commodity and the EU premium (kept as `"premium"`).
- **EU tariff-rate quotas** with CAPRI's sigmoid (slope 200 around 97% of the quota), solved per quota with its
  flow. In CAPRI's 2030 reference the EU's meat quotas are far from filled: no effect under Farm-to-Fork.
- **Market products as CAPRI trades them**: wheat = soft + durum (durum price follows), olive oil and milled rice
  at CAPRI's processing yields (`tools/build/build_processing_yields.py`); the invented durum world market removed.
- **Projection fixes**: CAPRI's trend projection read by the model's names and regions
  (`tools/build/build_trajectory_model_keys.py`: 246 of 248 regions had fallen back to EU medians); livestock output
  per head and requirements follow the projected yields (2030 cows gave 2017 milk); crop areas follow CAPRI's
  trend levels per activity.
- **Baseline reproduction** against star 3.0's 2030 reference: median deviation 9.5% -> 3.8% (activity levels),
  9.4% -> 3.8% (production), 11.3% -> 4.8% (domestic use). Fattening cattle settled as a unit difference.
- **Farm-to-Fork 2030 gap 4.51 -> 3.30** (3.48 with the market alone): cereals +8.0% (CAPRI +8), beef +17.1% (+24),
  pork +33.8% (+43), poultry +22.7% (+18), pigs -21.1% (-14.5). 78 tests.

## Star 3.0 as the reference: technology settings, world market base, placeholders, baseline check (October 2026)

- **Technology settings are scenario configuration** (`capri_mod/policy/endotech.py`): `ghgTechMYld` and
  `ghgTechFEff` as in CAPRI's `refpol_endotech_all_sup` (loaded by the Green Deal scenario file, launch value wins,
  same value in reference and policy run). `PolicyScenario.endotech`, `CAPRIModel.run(endotech=...)`,
  `run_f2f_2030.py --endotech`; the baseline a scenario is compared with uses the scenario's settings (cache and
  genomics calibration kept per setting). Default star 3.0: milk-yield genomics off (0), feed efficiency 0.1;
  `--endotech jrc121368` gives the JRC-era 0.2. `genetics_effects.csv` is now per unit of the parameter. Gap at
  the default: 4.36, unchanged.
- **World market base from CAPRI** (`tools/build/build_world_market_baseline.py`, `world_market_baseline.json`): every
  region's base balance of 32 market commodities from CAPRI's FAO_agg (base period), and the EU's base
  self-sufficiency from it. Before: world sugar was sugar cane (1,768 Mt vs 168), pork 171 Mt (120), eggs 126 (84),
  maize 1,591 (1,136), wine 70 (27) from an extract and invented allocations.
- **Sugar as CAPRI makes it** (`tools/build/build_sugar_processing.py`, `sugar_processing.csv`): sugar = beet x the
  member state's sugar per beet (CAPRI 2030 reference; EU 0.156, not the fixed 0.135); beet's price follows the
  sugar price (`arm/set_prices.gms`); the world sugar-beet market removed.
- **Placeholders removed**: FATS and OFOD_M markets (no supply, no use, invented data). **Rye and oats** reach the
  other-cereals market (they reached none). **Dairy products** without the dairy block at CAPRI's member-state
  yields (cheese 0.068 t per t of milk, was 0.0456).
- **Baseline reproduction check** (`tools/check/compare_baseline_capri.py`, docs/BASELINE_REPRODUCTION.md): the 2030
  baseline against CAPRI star 3.0's own 2030 reference, no version gap. Median deviation: activity levels 9.5%,
  production 9.4%, domestic use 11.3%, relative prices 28%. Findings: fattening bulls and heifers, fruit and
  vegetable prices, 2030 self-sufficiency, milk yield. `capri_eu27_levels_2030_ref.csv` (EU levels) replaces the
  file the projection test used, which held France's levels.
- Farm-to-Fork 2030 gap 4.36 -> 4.51: beef price +9% (+12.8 before; CAPRI +24), poultry +16% (+20.6; +18), pork
  +21% (+19.6; +43). The EU premium approximation responds to CAPRI's world size by lowering the beef premium; the
  full bilateral market is planned (docs/ARMINGTON_MARKET.md, Sprint 8).

## Dairy Stage 4: CAPRI's dairy block outside the EU (October 2026)

- CAPRI solves its dairy block in every market region, with raw milk from its own supply function outside the
  EU. `tools/build/build_dairy_world_blocks.py` (53 non-EU market regions -> 24 trade regions) and
  `MarketModule._dairy_world_params` / `_dairy_solve`: each region's butter, SMP, cheese and whey now respond
  through its raw milk supply (CAPRI elasticities 0.7-1.0) and its dairies' product choice, instead of a flat
  0.2-0.3 elasticity per product. The EU and non-EU blocks share one solver (`_dairy_algebra`).
- Farm-to-Fork with the blocks: world dairy prices +2.6-3.5% (before 5-8%), raw milk +28% (+30%), gap 5.35. The
  rest of the milk price comes from inside the EU: the products that clear in the EU (fresh milk products about
  half of the milk) have inelastic demand and fixed trade. The blocks stay opt-in (`--dairy-block`).

## Cattle genomics in the supply model; dairy Stage 3 (October 2026)

- **Cattle genomics** (`envind/breeding.gms`; `tools/build/build_genetics_effects.py`, `genetics_effects.csv`;
  `RegionalSupplyModel._genetics_columns`, default on): higher milk yield for dairy cows (gain toward the DK/PT/SE/FI
  2030 yields x 0.2, as the endotech references of JRC121368's era; requirements and manure N recomputed with
  breeding.gms's own functions; cost max(EUR 20, 10% of the extra milk revenue)) and lower energy need for
  non-dairy ruminants (energy -10%, protein -5%, manure N accordingly; not replacement heifers or milk sheep;
  cost max(EUR 2, 0.5% of feed cost)). Inside each regional model as columns on the manure rows and the feed
  requirement rows, with CAPRI's calibration (no adoption at base, relSubs0/relSubs1, curvature). Farm-to-Fork:
  higher milk yield 0 -> 3.3% of dairy cows (JRC121368 Table 17: 0 -> 15%), ruminant efficiency 0 -> 33% (5 -> 9%);
  beef animals -14.5 -> -13.5%; gap 4.30 -> 4.36. The efficiency option spreads and the yield option is held back
  for the same reason as the other nitrogen-driven options: the model's regional nitrogen price.
  Note: superseded - the milk-yield setting is now a scenario parameter, default star 3.0's 0 (see above).
- **Dairy Stage 3** (opt-in with the dairy block): EU feed use of dairy products follows the calves' milk feed
  (CAPRI's FMIL block, CES 0.5); EU food use has CAPRI's own and cross-price elasticities among the nine
  products. Farm-to-Fork with the block: whey use -21% (exports up, as the report says), raw milk +30% (+34%
  before), dairy cows -7.0%, gap 5.44. Still opt-in: product prices rise 9-16% where CAPRI's +1.5% for raw milk
  implies they barely moved.

## Biofuels and dairy into the market; the EU price reported with one premium (October 2026)

- **Biofuel feedstock demand inside the market (crushing stage 4).** CAPRI's biofuel block (`biofFeedCost_`,
  `biofFeedCostAgg_`, `Biof_`, `prodBiof_`) per member state, as CAPRI runs scenarios without endogenous biofuel
  markets (`p_endoBioMarket = 0`: biofuel output and prices fixed, feedstock mix free, CES elasticity 4). Data from
  CAPRI's 2030 reference market results (`tools/build_biofuel_feedstock.py`); the builder reproduces CAPRI's own
  `BiofFeedCost` exactly in every member state (glycerine at CAPRI's fixed 600 EUR/t). The biofuel part of EU use
  (rapeseed oil 52%, soybean oil 23%, sugar 12%, cereals 4-7%) follows the CES instead of the food response. The
  post-solve `BiofuelModule` (hard-coded yields, feedstock splits, a 6.5% blending share, a demand the market never
  saw) is retired; `run(biofuel_output_scale=...)` sets a mandate scenario. Farm-to-Fork gap 4.64 -> 4.62.
- **The reported EU price carried the Armington premium twice.** `MarketModule.solve` wrote wedge x premium into the
  domestic prices for the demand calculation and the report multiplied by the premium again. Supply was always shown
  world x premium once, so no quantity changes; every reported EU price change of a commodity with a premium was
  inflated. Farm-to-Fork, reported before -> paid: cereals +10.4 -> +5.7%, oilseeds +19.9 -> +11.8%, beef +28.6 ->
  +13.7%, pork +39.5 -> +20.2%, poultry +45.4 -> +21.1%. Pork and beef now fall short of CAPRI's (+43, +24), poultry
  is close (+18). Earlier comparisons of prices with CAPRI in this log and the sprint document used the inflated
  figures.
- **Livestock output by CAPRI final product** (`tools/build/build_livestock_products.py`,
  `livestock_output_by_product_coef.csv`): the market bridge splits each animal's output at the region's own
  composition - dairy cows into milk and cull-cow beef (now in the beef market), sheep and goats into meat and milk
  (5.3 Mt of sheep "meat" was mostly milk; sheep milk is now raw milk and its value moves with the milk price,
  `SHGP.MILK`), laying hens into eggs and hen meat. Replaces milk = dairy-cow output x 0.9575. Sheep and goats
  -12.8% (CAPRI -9.5; -14.9 before).
- **World dairy-product balances from CAPRI's FAO_agg** (`tools/build/build_dairy_world_markets.py`): CAPRI's codes BUTT,
  SMIP, WHEP never matched the market's BUTR, SKIM, WHEY (every region got an invented share of a hard-coded world
  total) and the primary cheese item was not cheese (USA 28 kt against CAPRI's 5,889).
- **CAPRI's dairy processing** (`MarketModule.dairy_block`, `tools/build/build_dairy_processing.py`,
  `docs/DAIRY_PROCESSING.md`), opt-in (`use_dairy_block`, `run_f2f_2030.py --dairy-block`): `DairyNQ_`,
  `ProcMargM_`, `FatsProtBal_` per member state with CAPRI's Hessian (reproduces `p_ElasDair` to 7e-5), nine
  products, raw milk priced by its fat and protein. With it the Farm-to-Fork milk price is +34% (CAPRI +1.5%) and
  dairy cows -5.9% (CAPRI -10): CAPRI's block passes product prices to raw milk at about 2.5x (processing margins
  are half the product price), and the model's dairy-product markets rise 11-19% where CAPRI's evidently barely
  move - they lack CAPRI's herd-driven feed demand for whey and skimmed milk powder (pigs and calves) and its
  cross-price food demand. Gap 5.63 with the block, 4.30 without; off by default until those are in (Stage 3).
- Farm-to-Fork 2030 default: gap **4.30** (4.64 before; mostly the corrected price report).

## Manure N2O: CAPRI's loss cascade and housing equation (October 2026)

- **Loss cascade.** CAPRI applies its N2O loss factors to the N LEFT after NH3 (and NOx) losses at the same stage
  (supply_model.gms HOUSN_, APPLN_: "the N2O loss factor is applied after the losses of NH3 and NOX"), so NH3 kept by
  a cover, low-emission housing or spreading reaches the field and raises application N2O. The model scaled its stage
  factors by excreted N only. Now housing and application N2O follow the N left at each stage at the regional option
  shares against the base shares (`ammonia_techs.stage_n`, `EnvironmentalModule._manure_n2o_cascade`).
- **CAPRI's housing equation.** CAPRI computes manure-management N2O at housing level and moves the storage options'
  N2OSTO effects to N2OHOU (ammo_tech.gms), but HOUSN_ sums only the housing options and the combined air
  purification + cover options: the plain covers' N2OHOU entries (-58 to -90% per adopting unit) are never used. The
  model applied them - covers then cut manure N2O instead of raising it through the cascade.
  `tools/build/build_manure_n2o.py` now keeps housing effects for HOUSN_'s options only.
- Farm-to-Fork 2030: manure N2O -28.8% -> **-21.5%** (CAPRI -3.2%); gap 4.71 -> 4.64. The technologies' share is now
  reported (`ghg_manure_n2o_tech`): -1.8 Mt CO2eq, against +6.2 Mt for CAPRI's ammonia technologies (JRC121368
  Table 18: housing and storage +0.9, application +5.2). Of the model's -1.8 Mt, nitrification inhibitors on manure are
  -4.8 Mt (43.7% adoption, -36% application N2O) - more than CAPRI's -1.8 Mt for ALL inhibitors, mineral included; the
  ammonia options alone add +2.9 Mt. The open part is the manure inhibitors' adoption: CAPRI's own cost terms for
  that option (target N2OMAN) are not in the data received; the model uses the mineral option's (86 EUR/t N) with
  CAPRI's default calibration.

## CAPRI's bull and heifer splits (Sprint 7c); Friesland (October 2026)

- **Bulls and heifers at two intensities**, as CAPRI (BULL/BULH, HEIL/HEIH; `tools/build/build_cattle_intensity.py`,
  `cattle_intensity.csv`). They differ in fattening length (DE94 bulls 173 vs 270 days, heifers 78 vs 223), slaughter
  weight, daily feed and manure; each animal takes one young animal. The model's bulls and heifers are census heads,
  i.e. stalls, so per stall-year the flow items scale with 365/days: a low-intensity bull stall turns over more animals
  (young animals bought +86% median), with 10% less manure N and 14% less energy per day than the average stall. One
  column per animal moves stalls from high to low, built like the dairy split (manure rows, feed requirement rows, PMP
  from CAPRI's own terms, calibrated at base on the duals) plus beef output, the young-animal balance and the
  young-animal price. Farm-to-Fork 2030: low-intensity bull stalls 33.6% -> 34.1%, heifers 7.2% -> 6.5%; EU aggregates
  move by at most 0.2 points (gap 4.71).
- **Friesland (NL12, EUR 16,000/kg N)**: its baseline balance matches CAPRI's item by item (surplus 246 vs 247 kg
  N/ha), so the price is the tiered rule itself: a 70% cut (to 75 kg N/ha) on a dairy region whose mineral fertiliser
  is 101 kg/ha. Sensitivities: with Friesland among the relaxed regions the gap is 4.58 and no region exceeds EUR
  2,300/kg; relying on the infeasibility rule alone (no regions capped up front) relaxes exactly nine regions, all
  Dutch, but leaves three Belgian ones feasible only at EUR 28,000-145,000/kg (gap 5.26). Kept: the nine highest
  baseline surpluses up front plus the infeasibility rule; Friesland stays a documented sensitivity
  (`--capped-regions=+NL12`) until CAPRI's Farm-to-Fork output shows which regions were relaxed.

## Split NUTS regions, the Dutch importing regions, poultry (October 2026)

- **CAPRI regions split or merged between NUTS versions.** Regional tables were mapped with a first-candidate rule,
  so a split parent landed whole on one part: Finland's FI1B (Helsinki-Uusimaa) carried all of Etelae-Suomi's
  manure, revenue, costs and land on its own herd and area (990 kg N per dairy cow, 4.8 kg N per laying hen, arable
  land 709 kha on 121 kha of crops); FI1C took Laensi-Suomi's values (a wrong correspondence entry); Poland's renamed
  and split regions, Saxony, Bolzano/Trento, Budapest, Ireland and the merged FI1D took national averages.
  `tools/lib/_model_regions.py` now holds the NUTS splits and merges and builds region groups: per-head tables divide a
  group's CAPRI total by the group's herd; ratio tables take the group's CAPRI region; `shared/region_capri_map.csv`
  carries the same map for the model's runtime lookups. 21 data files rebuilt; only the 19-24 affected regions
  changed in any of them; per-head manure-N outliers (beyond 3x the median) 79 -> 46, the rest bulls and heifers.
- **Dutch importing regions: JRC121368's rule for infeasible targets.** The report set the cut "at the EU average
  (36%)" where the tiered target "generated infeasibilities in the model". The model applied it only to the nine
  highest baseline surpluses; now any other region whose target proves infeasible in the land-market problem gets
  the same rule (`_relax_n_target`): NL11, NL13, NL23, NL32, NL34 - regions that import 52-123 kg N/ha of manure in
  CAPRI's 2030 reference, held fixed without the manure market. No region falls back to the plain problem any more.
  Tried first and dropped: manure trade allowed only to shrink from CAPRI's baseline flows (importers send back,
  exporters keep). The Dutch pool cannot clear - its exporters (NL41, NL22, the capped regions) would have to take
  back 52 kt N under their own targets - and the imbalance stayed at 11% of supply.
- **Poultry in small regions** (Swedish broilers -100%): not a curvature defect. The surplus row charges each animal
  N price x its N surplus; Swedish broilers earn EUR 29 of output per kg of N in the balance (layers 42, dairy 30),
  so at the Swedish N price (EUR 70/kg under the land rules) they cannot cover it - the same arithmetic as CAPRI's
  e_SURTOTHa. Dairy holds because grassland is conserved and its grass must be fed. FI1D's poultry looked similar for
  a different reason - per-head values 15x too low from the split mapping - fixed above.
- Farm-to-Fork 2030, gap to JRC121368: **4.85 -> 4.70** (data fixes 4.92, relaxation 4.70); with the manure market
  4.77. Remaining region above EUR 1,000/kg: Friesland (NL12, EUR 16,000/kg), feasible only by replacing dairy cows
  with suckler cows; it is the 15th-highest baseline surplus and may be among the report's unnamed nine
  (`--capped-regions=+NL12`).

## CAPRI's land rules are the default: the grassland balance fixed (October 2026)

- **Why the land rules ran away.** Under CAPRI's no-idle-land rule the model's grassland row became an equality. That
  row was the model's own soft limit - grass, fodder maize and other fodder together at most grassland plus a fifth of
  arable land - not CAPRI's balance. Held exactly, it fixed arable fodder at its base area plus a fifth of any arable
  change: Ostra Mellansverige kept 69 kha of fodder leys at 49 kg N/ha surplus at an N price of EUR 332/kg, and
  the cattle eating them, while poultry and pigs went. CAPRI's LandBalNoSlak_(GRAS) holds only the grassland
  activities (GRAE + GRAI) to the grassland area; fodder maize and other fodder are arable crops, already in the
  arable row. With CAPRI's balance (`_build_constraints`, `_land_augment`, under `land_no_slack`):
  Swedish N prices EUR 270-360 -> 50-70/kg, FI1D 852 -> 42, Luxembourg 117 -> 32; regions above EUR 100/kg 11 -> 4.
  The no-idle-land rule alone had shown it: 9 regions above EUR 100/kg without the per-hectare target.
- **Farm-to-Fork 2030, gap to JRC121368: 5.81 -> 4.85** (land rules, no manure trade, the JRC setup): cereal price
  +10.4% (CAPRI +8), pork +40 (+43), dairy cows -13.1 (-10), beef animals -14.8 (-18), poultry -16.8 (-16.5), EU
  farmland +1.8% (+3; the old default -1.9%). With the manure market as well: 4.68. Default since this entry;
  `--no-land-rules` restores the old setup.
- Still extreme: five Dutch regions (NL11, NL12, NL13, NL23, NL32/34) that IMPORT manure in CAPRI's 2030 reference
  (52-123 kg N/ha). With the manure market off those imports stay fixed per hectare - fallow land included (NL34
  set-aside: 31 kg deposition + 86 kg imported manure) - so the tiered target (61-70% cut) cannot be met and the
  solve falls back; with the manure market the imports respond and the land market solves everywhere.

## CAPRI's regional baseline surplus for the N target; catch crops and the landscape floor (October 2026)

- The tiered Farm-to-Fork N target starts from CAPRI's own baseline surplus per ha. The input file matched only CAPRI
  codes in the newest NUTS version and gave **82 regions** their own surplus pattern scaled to CAPRI's national value
  - a proxy, although CAPRI's regional values were already in `capri_gnb_components_2030.csv` under old NUTS codes
  (Italy, Belgium-Luxembourg, Sweden, Finland, Bulgaria, Romania, Poland, Hungary, Ireland). Rebuilt by
  `tools/build/build_capri_baseline_surplus.py` through the NUTS correspondence plus NUTS splits and merges (FI1D = FI13 +
  FI1A; ITH1/2 from IT31; Saxony; Mazowieckie; HU10; Ireland's 2016 regions): 221 regions from their CAPRI region,
  17 from member states CAPRI holds as one region, 10 city regions from the national value (REGISTERED).
  Examples: Valle d'Aosta 250 -> 48.5 kg N/ha (required cut 70% -> 26%), Piemonte 216 -> 97, Luxembourg 235 -> 157
  (68% -> 49%), Swedish regions ~100 -> 70-79, Romania RO31 -89 -> 27. The nine capped regions are unchanged.
- Catch crops: CAPRI's winterCover_ row adds the landscape rule's fallow floor to the area that can carry a catch
  crop (supply_model.gms: "in case fallow land is expanded only to meet the set aside target, take out from the
  calculation, otherwise we can easily end up with negative values and infeasibilities"); the model did not. Where the
  floor fills most of the arable land (Tyrol: 22 kha floor on 14 kha of arable land; Bolzano, Trento, Corsica,
  Salzburg) the floor and the catch-crop minimum could not both hold, the land-market solve failed and the fallback
  emptied the regions' grassland and herds (Tyrol dairy cows 68 -> 3, Bolzano 60 -> 0).
- An unreachable landscape floor is now relaxed inside the land-market problem (`_fit_aug_row`) instead of dropping
  to the plain problem, where land may idle. An unreachable N target still falls back (its least reachable surplus
  is an extreme corner); `land_market_failed`, the shortfalls and every constraint's dual are now in the run output.
- Farm-to-Fork 2030, gap to JRC121368 (20 indicators): default 5.89 -> **5.81**. CAPRI's land rules re-measured with
  the corrected targets: without manure trade 6.09 (11 regions above EUR 100/kg N: Swedish regions, FI1D, Madeira,
  Luxembourg, Brittany - farmland added from forest must be grazed, so cattle rise and poultry go); with the manure
  market 5.28, EU farmland +2.7% (CAPRI +3%; default -1.9%), no land-market failures. Defaults unchanged: JRC121368's
  CAPRI kept manure in its region, and the land rules alone are still worse than the default.

## Manure N2O by stage, with the technologies' effects (October 2026)

- Manure N2O follows CAPRI's gases.gms by stage: per t of manure N, housing and storage (N2OMAN), application
  (N2OAPP), grazing (N2OGRA) and leaching (N2OLEA) from CAPRI's 2017 results per region and animal (median 1.6% of
  manure N in all, against the flat 2% before), and indirect N2O from the manure NH3 (N2OAMM) as its own item. The
  ammonia technologies move them as in CAPRI (ammo_tech.gms: storage effects applied at housing level): covered
  storage cuts housing/storage N2O (-55 to -91% per adopting unit), low-emission spreading raises application N2O
  (+44%); inhibitors on manure cut application N2O (-36%). Data: `manure_n2o_factors.csv`, `manure_n2o_tech.csv`
  (`tools/build/build_manure_n2o.py`).
- 2030 Farm-to-Fork: manure N2O -27.1% (CAPRI -3.2; -18.4 with the flat factor); by stage housing/storage -36.5%,
  application -30.0%, grazing -16.7%. GHG total 391 Mt in the baseline (CAPRI 372), -22.5% (CAPRI -14.8); gap 5.81 ->
  5.89. CAPRI's own structure moves the model further from JRC121368 here: herds fall more than CAPRI's, inhibitors
  on manure are adopted on 41% of manure N, and without CAPRI's emissions by source the residual cannot be located
  further. Tests 66/66.

## GHG accounts: unit bug fixed, soil N2O by source, histosols (October 2026)

- **Bug fixed: soil N2O, liming and urea CO2 were 1000 times too small** (1000 ha x kg/ha divided by 1e6 gave Mt
  where every other gas is in kt), so the GHG total left them out: EU soil N2O 83 kt instead of 83 Mt. The
  "fertiliser N2O" indicator (a ratio) was not affected; the GHG total was.
- **Soil N2O by source, as CAPRI (gases.gms):** mineral N (N2OSYN: the balance's mineral N x direct + volatilised
  indirect factors; 52.9 Mt in the 2030 baseline), crop residues (N2OCRO: residue N x EF1; 43.9 Mt), histosols
  (N2OHIS; 13.2 Mt), manure (N2O_MAN, unchanged). Before, soil N2O was crops' total N need (16.6 Mt N, mineral and
  organic) rescaled by the mineral ratio.
- **Histosols** (`histosol.csv`, `tools/build/build_histosol.py`): organic-soil shares (p_OrgSoilOri), climate-weighted IPCC
  2013 factors (FAO land use 2000 by climate zone), and CAPRI's fallowing option (no_histosols.gms: idled histosol
  area still occupies its land; CAPRI's curvature from its calibration runs; linear term from the model's own base
  land dual). Fallowing stays ~0 under Farm-to-Fork (Table 17: 2% -> 9%): the model's land rents at base are a few
  EUR/ha (CAPRI's ~100), so the rent fall that drives CAPRI's adoption is absent.
- 2030 Farm-to-Fork: GHG total (now every source) 401 Mt in the baseline (CAPRI 372), -20.4% (CAPRI -14.8; -17.0
  before, without soil N2O); gap 5.73 -> 5.81. Manure N2O -18.4% against CAPRI's -3.2% is the largest source gap,
  now visible in `tools/check/compare_runs.py`. Tests 65/65.

## Sprint 7b - CAPRI's two dairy activities, DCOL and DCOH (October 2026)

- CAPRI models dairy cows as a low-yield (DCOL) and a high-yield (DCOH) activity, half the herd each at base, with
  their own milk, feed requirements, manure N, costs and PMP terms (Brittany: 5,357 vs 8,927 kg milk, 126 vs 212 kg
  N per cow). As for the grassland split, the model keeps DCOW and adds the cows moved from DCOH to DCOL as one column:
  manure rows (N balance, manure application, crop-need limit, mineral-N allocation) by the manure-N change, the
  cows' energy, protein and dry-matter rows in the conic feed block by the requirement changes, CAPRI's PMP terms
  (p_pmpQuadTechn), linear term calibrated on the base duals (the requirement rows' included), milk revenue under the
  current milk price; milk output, manure N2O and ammonia follow it. Data `dairy_intensity.csv`
  (`tools/build/build_dairy_intensity.py`).
- 2030 Farm-to-Fork: low-yield cows 50% -> 51.8% of the herd (321,000 cows); dairy cows -12.0 -> -11.7% (CAPRI -10);
  gap 5.72 -> 5.73 (5.68 in a first run that converged in 9 iterations instead of 13). Tests 64/64.

## Organic target: CAPRI's scaling; superseded country table removed (October 2026)

- The organic target already follows CAPRI: every EU member state takes CAPRI's percentage-point targets by crop
  group (organic_targets.gdx, organic_targets_UAA.gdx), which net out its existing organic area, applied uniformly to
  its regions as CAPRI does. A per-country table of 2018-2019 Eurostat organic shares, used before those targets were
  loaded, was no longer reached for any EU region: removed (the EU 10% remains as the only fallback).
- Scaling to a target other than 25% now uses CAPRI's (target - 12) / (25 - 12) instead of target / 25 (identical at
  25%, so the Farm-to-Fork results do not change).
- New sources, not yet used: `orgsoil_share` (p_OrgSoilOri, for histosol fallowing) and the Integrated Farm
  Statistics 2010/2020 by CAPRI region and activity, total/organic/conventional (`sources/ifs/`). The regional organic
  shares are not used for the target, because CAPRI does not use them.

## Items not yet modelled: first pass (October 2026)

- **Inhibitors on manure now work with the technologies inside.** CAPRI's nitrification inhibitors on applied manure
  (target N2OMAN) were applied only when the technologies were decided outside the regional model; with them inside
  (the default) they were skipped, so adoption was always 0. They are now decided at the region's N price in both
  cases (manure N counts x (1 + share x NMAN) toward crop need; cost per t of manure N as calibrated), with CAPRI's
  application NH3 side effect (p_litRevFertTechs NH3APP: +25% on treated manure, times (1 + NMAN), on the cascade's
  application loss). F2F: adoption 41% of fertilised area, **gap 6.41 -> 5.70**; ammonia -41.6 -> -38.5% (CAPRI -33),
  pork price +35 -> +29.5% (+43), poultry price +37.5 -> +32% (+18). Converges in 19 iterations (11 before).
- **Mineral-fertiliser side effects** of nitrification inhibitors (N2O -19%, NH3 +12% per kg N) in soil N2O and
  ammonia; GHG total now summed after the last soil-N2O adjustment (it missed the rescaling to the final mineral input).
- **Fodder values in 2030**: the fodder balance's base values take CAPRI's 2030/2017 fodder unit-value ratios (2017
  money; grass 0.43 in France). Together with the side effects: gap 6.13 -> 6.29.
- **Pesticide and organic targets on CAPRI's regional costs**: plant protection (PLAP x UVAG), other inputs and
  fertiliser per ha by region and crop replace EU-wide shares that rested on two member states. Gap 6.29 -> 6.41.
- **Coupled-support test**: CAPRI's 2030 pair (reference vs no voluntary coupled support) extracted; the model given
  CAPRI's premium changes reproduces CAPRI's response with a mean deviation of 1.23 points over 29 indicators
  (correlation +0.81). Largest gaps: suckler cows -2.1% (CAPRI -7.4), durum wheat area +0.2% (-6.8; Italy -10.6),
  pulses price +7.4% (+2.8).
- **CAPRI's mitigation calibration runs** (costsavings ini/max, v_Miti) extracted. Genetics: the ruminant-efficiency
  option is capped at ~0.2% in the installation's 2030 calibration and the milk-yield option is absent, so it is not
  built; low-N feed has 0 adoption in JRC121368's Farm-to-Fork; tillage acts on soil carbon only. Histosol fallowing
  needs p_shareOrganicSoil (requested). Winter cover crops: next.
- **Winter cover (catch) crops** under the Farm-to-Fork targets, as CAPRI's Green Deal files set them (organic_io.gms
  coverCrop 50% x organic target; conventional_io.gms pesticide cut / 2 on the remaining target): minimum catch-crop
  area = [0.5 o + 0.5 max(0, r - o)] x (UAAR - area under winter cover) + baseline catch crops; CAPRI's winterCover_
  row (winter-covering crops <= UAAR - catch crops); their N (BioFix = p_cInput / 24 x 0.75 x 0.5, 29 kg N/ha median)
  enters the balance as fixation and supplies crop need (mineral N falls by as much), with residue N2O. Data:
  `cover_crops.csv`, `winter_cover_share.csv` (`tools/build/build_cover_crops.py`). REGISTERED: CAPRI subtracts winter
  cover with the shares as given (NUTS2 entries for Austria and a few German regions only), which puts the
  requirement above the area that can carry a catch crop in 100 regions; the filled shares are used in both. F2F:
  catch crops 16% -> 41% of the eligible area (JRC121368 Table 17: 23% -> 32%), fertiliser N2O -44.4 -> -46.1%
  (CAPRI -40.4), gap 5.70 -> 5.72. Catch-crop costs are fixed per region and do not change decisions.
- Tests 63/63.

## CAPRI's land rules as default: not yet; manure pools fixed under them (October 2026)

- Fixed: with CAPRI's land rules and the manure market, the pools never cleared (Latvia "1.0"): the pool equilibrium
  QP failed silently in Clarabel (pool prices of hundreds of EUR/kg N against slopes differing by orders of
  magnitude), and a failed solve kept the old prices. The QP is now scaled, Clarabel's AlmostSolved is accepted (the
  realised clearing is tested anyway) and a failure shows in the trace. Land rules + manure market: converged in 9
  iterations, **gap 5.03** (best so far; manure market alone 5.23).
- Land rules without manure trade (the JRC121368 setup), current code: gap 7.52 against 6.13 by default. 15 regions
  reach nitrogen prices above EUR 100/kg (4 by default): Brittany and Lombardy (pigs and poultry vanish), and also
  Luxembourg, Valle d'Aosta, three Swedish regions, FI1D, Madeira, where farmland grows 30-45% from forest
  and other land (the per-current-hectare target makes each added hectare worth target x N price) and herds swing
  to sheep. Land rules stay off by default until these are understood. Details in docs/dev/COUPLING_SPRINTS.md.
- Sensitivity option `tools/run/run_f2f_2030.py --capped-regions` (model setting `jrc_capped_override`, carried to the
  projected model): which regions get JRC121368's 36% cut. Brittany and Lombardy added to the nine: land rules 7.52
  -> 5.34, default 6.13 -> 5.53. No caps at all: land rules 10.44. Not a default: the report does not name the nine.
- Tests 62/62.

## Manure trade, Norway, pool convergence (October 2026)

- Fixed: EU policy instruments (surplus target, organic, pesticides, landscape, nitrate limits) were applied to Norway;
  CAPRI's Green Deal files restrict them to EU27yr19. Default gap 6.33 → 6.13.
- Fixed: manure pools stopped clearing once feeding moved inside the supply models (trade schedules from duals of a
  QP that lacks the feed block); they now use the conic solve's multipliers: pools clear in 10 iterations.
- Found: CAPRI's Green Deal reference in the installation runs with the new manure trade module on. With the manure
  market: gap 5.23, pigs −13.7% (CAPRI −14.5), beef price +24.0% (+24), manure CH4 −11.8% (−12.2). Off by default:
  JRC121368's CAPRI had no manure trade (report sect. 4.3.4, a stated limitation); the market is for today's CAPRI. With CAPRI's land rules too, the Latvian pool
  did not clear on the full EU (fixed in the entry above).
- Trace: pool imbalance, worst pool and EU conservation in the outer-loop trace. Tests 62/62, anchors 8/8.

## Sprint 7a — CAPRI's extensive and intensive grassland (October 2026)

- CAPRI's GRAE/GRAI split as the grassland area moved from intensive to extensive (one column per regional model):
  N balance by CAPRI's per-activity removal, residues, fixation and need-based mineral rate (the accounts use the same
  function), grass fodder by the yield difference, mineral need, CAPRI's own PMP terms (p_pmpQuadTechn), linear term
  calibrated on base duals. Data `grass_intensity.csv` (`tools/build/build_grass_intensity.py`).
- 2030 Farm-to-Fork: gap 6.71 → 6.33; idled area −7.5 → −2.9%, grassland −17 → −5%; N price median €10.5 → 6.1/kg;
  pork price +47.5 → +35.0% (CAPRI +43), poultry price +49 → +38% (+18). With CAPRI's land rules the model now
  converges (12 iterations; before: not converged, gap 21.5): gap 7.66, farmland +3.9% (CAPRI +3%); Brittany and
  Lombardy remain extreme (pigs and poultry vanish). Land rules stay off by default. Tests 62/62, anchors 8/8.

## World prices and Armington parameters: one commodity set (October 2026)

- `armington_params.csv` (39 rows) and `world_prices.csv` (43 rows) differed by four price-only rows: SOYA_OIL and
  SOYM, older names duplicating SOYO and SOYC at the same CAPRI prices, and WMLK, CREM (whole milk powder, cream),
  dairy products outside the market set. No module read them (the biofuel module used `SOYA_OIL` only as a key of
  its oil-yield table, now `SOYO`). Removed as orphans: both files now hold exactly the market module's 39 traded
  commodities (`definitions.MARKET_COMMODITIES`); provenance of the removed rows kept in
  `sources/world_price_provenance.json`. Data dictionary and manifests corrected (they gave 32 and 37 rows).
  Validator 12/0/0, anchors 8/8, tests 61/61.

## Supply QP solver: Clarabel leading (October 2026)

- `CAPRIModel.qp_solver` defaults to `"clarabel"`; the built-in active-set + least-distance chain stays as the
  automatic fallback (Clarabel missing or not solved) and as the comparison backend (`qp_solver = "builtin"`,
  `tools/check/compare_qp_solvers.py`). Regional models with feeding inside were already conic and solved by Clarabel.
- Comparison, full EU baseline + Farm-to-Fork (2017 base), each backend in its own process: world prices agree to
  5e-5, N surplus/NH3/enteric CH4 to 2e-5, 11,160 activity levels to a median 5e-6 (largest 3.4% on a 0.9 kha
  activity), same run time (681 vs 701 s). 2030 Farm-to-Fork: all indicators within 0.3 points, gap 6.68 → 6.71,
  converged in 14 iterations (12 with builtin).
- `test_projection_null_trajectory_reproduces_base` now builds a fresh model for its reference run: the session
  model's state from earlier tests let the outer loop converge from a different point (1e-6 apart under Clarabel);
  the 1e-9 identity holds from equal states. Tests 61/61, anchors 8/8.

## Sprint 6a — CAPRI's 2030 prices in the baseline (October 2026)

- The 2030 baseline takes CAPRI's 2030 reference prices and premiums in 2017 money: unit-value ratios over CAPRI's
  input index (1.277, all member states) for crop prices, livestock product values by market, young animals and
  feed cereals; CAPRI's 2030 PRME for premiums (`tools/build/build_price_trajectory_2030.py`,
  `capri_mod/projection/prices.py`; `--base-prices` restores 2017 prices).
- CAPRI's Farm-to-Fork reference (`refpol_endotech_all_ini`, `_max`) extracted: per-activity marginal terms and
  2030 unit values (`tools/build/extract_capri_marginal_terms.py`, validation only).
- Prices checked against CAPRI's own 2030 baseline (`p_uvagStore`: identical); oilcake prices from the market baseline.
- 2030 Farm-to-Fork: gap 6.91 → 6.68; pork price +47.4% (CAPRI +43); poultry price +48.9% (+18); nitrogen prices
  unchanged. Tests 61/61, anchors 8/8.

## Sprint 5 — pig activities and product values (October 2026)

- CAPRI's sows (`PIGS`) and fattening pigs (`PIGF`) replace the single pig activity; all pig coefficients rebuilt
  from `res_17*` (`tools/build_pig_split.py`); piglets clear on the young-animal market; `YPIG` elasticity wired;
  sows' protein-feed limit 30% (CAPRI).
- Defect fixed: a meat price moved CAPRI's `MREV`, which for sows, raised calves and replacement heifers is
  young-animal sales (double-counted with the young-animal markets) and for suckler cows a quarter of their beef.
  Revenue now moves by final-product quantity × price change, per market (`livestock_product_value_by_market_coef.csv`);
  the same value share weights livestock elasticities. Sow response to +5% pork: 0.55–0.63 → 0.10–0.12.
- 2030 Farm-to-Fork: gap 6.75 → 6.91; beef animals −14.5% (CAPRI −18), beef production −14.4% (−14), pigs −28.5%
  (−14.5). Tests 61/61, anchors 8/8.

## Sprint 3 — land rules (October 2026)

- Land market: total land conserved (equality); no-idle-land rows at base use, capped at the row limit; the
  rent-elasticity land expansion is off where the land market solves under no-idle-land. Default results
  unchanged (6.75); CAPRI's rules converge without the current-hectare target but raise nitrogen prices
  (docs/dev/COUPLING_SPRINTS.md).

## Sprint 4 — feeding inside supply on by default (October 2026)

- `tools/check/validate_gnb_eurostat.py`: base balance against Eurostat's gross nutrient balance by member state
  (mineral 0.99, manure 1.14, pig manure 1.76 — CAPRI's own pig coefficients, as JRC96482 found).

- `use_feed_in_supply = True` (model and supply module); `run_f2f_2030.py --no-feed-in-supply` for the old path.
  Farm-to-Fork average gap 7.69 → 6.73, converged in 12 iterations; anchors and tests unchanged.

## Sprint 2 (in progress) — manure value (October 2026)

- `EnvironmentalModule._manure_marginal_factor`: mineral N replaced per unit of manure N at CAPRI's marginal
  availability under `endoManAvFact` ((g0 + b m0) / mineral efficiency, b = −0.0015 flattened as in
  `fert/endoManAvail.gms`), from the reference run's per-region deliveries; the minimum-floor reduction removed.
- `tools/build/build_capri_gnb_components.py`: also extracts `fertDist_excr/mine_perha`,
  `nutNed_excr_unavailable_perha`, `nutNed_mine_loss_gasRunTot_perha`.
- Farm-to-Fork average gap 7.66 → 6.77. Land rules tested (docs/dev/COUPLING_SPRINTS.md): not adopted yet.
- Legume removal on CAPRI's gross need (NITF + fixation; JRC96482 eq. 1): soya −66 → −33%, soya price +96 → +29%.
- Market: adaptive damping of the EU Armington premium between outer iterations (eggs cycled).
- `tools/diag_n_abatement.py`: nitrogen-target abatement by channel and shadow price for one region. Diagnosis:
  supply elasticities and target sizes match CAPRI; CAPRI's own options remove about a tenth of a livestock
  region's surplus even at maximum; CAPRI's Farm-to-Fork scenario results (surplus-constraint duals) are needed
  to tell lower prices from smaller regional cuts.

## Sprint 1 — gross nitrogen balance on CAPRI's definition (October 2026)

- `environmental_module`: per-crop removal, residues and fixation from CAPRI's 2030 coefficients
  (`capri_crop_n_coefs_2030.csv`, `capri_gnb_components_2030.csv`); residue credit at CAPRI's availability,
  arable pool distributed by need, own residues for grassland and permanent crops; manure cover distributed by
  need (removal net of fixation); `__credit__` factor so fertiliser technologies scale mineral N net of credits;
  organic factor on the mineral rate only.
- `supply_module` N row: crop coefficients are the crop's own balance at current yields and factors (exact
  agreement with the accounts); animal coefficients at the technology factor.
- `model.py`: per-commodity adaptive price damping; `trace_outer` (carried to projected models) prints the
  outer-loop trace (`run_f2f_2030.py --verbose`).
- `compare_runs.py`: cereal and oilseed price indices weighted by base production value.
- Regression anchor `n_surplus_median_kg_ha` 60.9 → 87.6 (explained in the anchor file: output side now matches
  CAPRI, the gap is 2017 inputs against CAPRI's 2030 projection).
- Farm-to-Fork average gap 4.6 → 7.7 (see docs/dev/COUPLING_SPRINTS.md for why, and Sprint 2).

## New capability

**Projection layer (`projection/`)** — versioned trajectory input with mandatory
provenance, weighted least-squares reconciliation, recursive loop, and baseline
drift reported separately from the policy increment. Driven by CAPRI's own
`captrd` baseline. Two correctness properties hold: a null trajectory reproduces
the comparative-static result **exactly**, and the projection reproduces CAPRI's
independent 2030 reference at +0.997.

This changes what the model *is*: it is no longer purely comparative-static, and
the README description was updated accordingly. Three caveats bound the claim —
validation covers a **single step** to 2030, not multi-period recursion; only
**perennial areas** are carried between periods, so herds are re-optimised each
period and livestock adjustment speed is overstated; and the trajectory is
**exogenous**, adopted rather than generated.

**Nitrogen intensity margin (`supply/intensity.py`)** — N per hectare is now a
decision variable with a Mitscherlich yield response, normalised so the base
year is reproduced exactly. Without it a nitrogen constraint could only cut
*area*, overstating the response roughly tenfold.

**Farm-to-Fork instruments** — all four CAPRI targets are now representable:
landscape elements (a fallow floor, as `landscape.gms` does it), organic area
share (I/O adjustment, as `organic_io.gms` does it), the tiered nutrient-surplus
rule, and the pesticide yield-loss channel.

**Base-year reconciliation (`data/reconcile_base.py`)** — reproduces CAPRI's
`coco`/`capreg` step: weighted least-squares projection onto accounting
identities, the same Highest Posterior Density family CAPRI uses. Reconciling
already-consistent data changes it by 9.09e-13 (machine precision), the gate that
catches a reconciler which rewrites rather than reconciles.

Tested against the three area vintages in `capri_data/archive/` — a Eurostat-derived
matrix (107,828 kha), COCO-reconciled (125,775), CAPRI final (144,719). It closes
**32%** of the distance. **That test is weaker than it first appears**: the
"Eurostat" file is already mapped to CAPRI activity codes, and 35% of its values
carry repeating decimals, so it is share-allocated rather than measured regional
data. It measures recovery of regional detail from allocated totals, *not* whether
raw Eurostat can be turned into CAPRI data — which remains untested. **The residual is definitional, not a
reconciliation failure**: GRAS alone is 18,393 kha of it (Eurostat 13,640 vs CAPRI
44,819 — different grassland definitions), OLIV 1,884 vs 4,808, and CORN runs the
other way because Eurostat's maize includes silage.

That splits a problem previously treated as one: **reconciliation** (making numbers
internally consistent) is now solved and ours; **concordance** (mapping external
statistical categories onto CAPRI activities) is separate and, on this evidence,
larger. Conflating them is why "just use Eurostat" looks easier than it is.

**Yield-price response** — yields now move with own price, as CAPRI's stage-one
decision does (*"updated depending on price changes against the baseline"*,
documentation ch. 5). Previously a price shock moved area only, a pure extensive
margin that understated supply response. `YIELD_PRICE_ELASTICITY = 0.15`, a
short-run literature value, exposed rather than buried. At an unchanged price the
factor is exactly 1.0, so base fidelity is untouched (0.47%, 248/248 converge).

**NUTS version correspondence** (`capri_data/shared/nuts_version_correspondence.json`)
— 184 CAPRI region codes mapped across NUTS scheme versions, extracted from
`build_general_set_structure.gms`. CAPRI's result files use *old numeric* codes
for member states that changed scheme (`IT110000` where NUTS-2016 says `ITC1`), so
every Italian validation lookup had been matching **zero** regions and silently
returning nothing. Spain was unaffected because its codes are numeric in both
schemes — which is why the gap survived until Italy was tried. Not in the
published documentation: the Annex Code Lists map items, not regions.

**Water demand (`water/`)** and **farm-income distribution (`income/`)**.

---

## Defects fixed

Every one was surfaced by an **external reference**, not by an internal
consistency check. That is the single most useful lesson in this log.

| Defect | Effect |
|---|---|
| **CAP support double-counted** | The calibrated net revenue already contained `cap_premium`, and the solve *added* the absolute payment on top — ~29% supply inflation in **every scenario ever run**. The same inflation sat in the baseline, so scenario-vs-baseline comparisons were measuring the double-count rather than the policy. Adders now pass as a delta, ending the double-counting |
| All policy instruments inert | Scenarios returned baseline numbers while reporting success — four separate causes |
| Nitrogen balance meaningless | Median −170,196 kg N/ha, from a grass fresh-matter artifact and a manure-N scale error |
| Permanent crops destroyed | Olives 78% error in every base solve; invisible to a fidelity measure that only checked annual crops |
| **Arable land bound cut the base year** | **Base fidelity 11.28% → 0.47%.** ARABLE land and crop areas disagreed in 54 of 248 regions by 9,960 kha (LT02 12.7x); the solver shed 9,976 kha, losing most cereals in those regions. Not solver noise — a data conflict, and fixable |
| Grain maize silently excluded | `MAIZ` (not an activity) listed instead of `CORN` in three modules — fertiliser group, pesticide target, abatement N₂O |
| **Grass unit fixed at source** | CAPRI reports grass yield as fresh matter in kg/ha; every other crop is t/ha. The raw value caused the same defect **five times** — 99.3% of nitrogen uptake, 99.9% of gross margin, 4.5 bn kt of grass output — each patched where it surfaced. Now converted once at load time, five patches removed, results identical. Exposed a sixth dependency: the fertiliser module's plausibility guard had been silently dropping grass *because* of the bug |
| **Livestock output was not a product** | `gross_output` used CAPRI's `YILD`, which for breeding and suckler activities measures offspring or liveweight, not a marketed product — one region reported 3.9 billion tonnes of pig. Now built from CAPRI's final-product items (milk, beef, pork, poultry, eggs, sheep and goat) for all 27 member states plus Norway; EU totals match real 2017 production within 0.94–1.08. Building it hit five traps, including a region pattern of mine that silently dropped every letter-coded region |
| **Ireland: no livestock, and placeholder land** | Herds were absent (CAPRI's two NUTS-2013 Irish regions don't map onto NUTS-2016's three), and adding them exposed that Irish crop areas, yields and costs were synthetic placeholders — maize, sunflower and sugar beet Ireland doesn't grow, on 15% of its real land. Rebuilt from CAPRI using a Eurostat table that lists Irish cattle under both region schemes, which fixes the split exactly. EU livestock output now equals CAPRI's EU27 total to the tonne. Irish grass yield is still a placeholder |
| **Base data rebuilt from CAPRI for every region** | It had been a template overwritten by CAPRI only where a code matched: ~3.5 Mha of placeholder crops, 100 of 248 regions with no CAPRI source (all of France, Greece, Sweden, much of Italy and Poland), and two whole categories missing — fodder on arable land (14.3 Mha) and fallow (5.5 Mha). Poland was counted twice (21 rows for 17 regions); Ceuta, Melilla and Brussels held 1.6 Mha of phantom farmland. Now one tool builds all 248 regions; every country within 0.93–1.03 of CAPRI's own agricultural area. EU wheat production 113.6 → 126.6 Mt (real ~130); grain maize 91.7 → 66.5 Mt (real ~65) |
| **Table olives mapped, grass yield resolved** | CAPRI separates olives for oil from table olives (307 kha); both are olive groves, so EU olive area now reads 5,010 kha against a real ~5,000. Separately, the model's grass yield had no verified basis against CAPRI — because CAPRI has none: its grass price is a dummy 1000 EUR/t and its grass "yield" equals revenue, so it is a value construct. The model's 4.64 t DM/ha median is plausible on its own terms |
| **Paddy rice added** | A documented CAPRI activity the model lacked: 427 kha EU-wide, concentrated in Lombardy, Piedmont and Andalucía. Now the 30th crop activity |
| **Fitness for use, in machine-readable form** | Every other data file records where an *input* came from; nothing recorded how far an *output* could be trusted except README prose. `FITNESS_FOR_USE.json` declares 19 outputs with a status (`validated`, `use_with_care`, `overstated`, `not_supported`), and `capri_mod/fitness.py` queries it with fallback from specific to general. An unrecorded key returns `unknown`, not `validated` — silence is not a clean bill of health. Writing it caught two stale README claims: farm income described as contaminated after being fixed, and permanent crops as under-responding when they now overshoot |
| **CAPRI's over-fertilisation limit on fertiliser technologies** | Fertiliser-efficiency technologies can now only remove over-fertilisation, as in CAPRI (`Tot_MitFert_` and the regional maximum shares of `envind/ghgMiti.gms`), using CAPRI's regional factors (`p_CropNutNeedMultFact`, 2030). Before, they could "save" any fertiliser, so moderate-surplus cattle regions met the nitrogen target almost for free and expanded their herds. 2030 Farm-to-Fork: dairy cows −5.4 → −8.4%, enteric methane −7.4 → −10.5%, beef price +6.1 → +11.1%; average gap from CAPRI 5.5 → 4.5 points |
| **Fertiliser options on CAPRI's jul15 data** | The Green Deal runs use `miti_data_jul15`; the model's table came from `tdev`. From jul15 (supplied by the project lead): VRT_SRUC added (regional cost curves), NITR_INH with CAPRI's QEmitt = 0.9 × no control (NMIN 0.09, not 0.48) and its over-fertilisation cap, maximum share 0.56–0.66; inhibitors on applied manure (N2OMAN) activated (wrong lookup key). Precision farming + VRT 9 → 22% (CAPRI 35%); average gap 4.31 → 4.46 |
| **Livestock curvature on the margin's basis** | Livestock margins use CAPRI's total output value (TOOU) but the PMP curvature still used market revenue (MREV); suckler cows (MREV €68, TOOU €620 per head, mostly calves) were about nine times too responsive, growing +22% where the nitrogen price stayed low. Curvature now on TOOU; commodity prices move only the market part of revenue; cattle elasticities value-weight product and young animals (CAPRI's 2020 calibrated YCAM…YCOW; the 2017 file holds dummies of 1). Ireland added to the young-animal data (national-code bug). Beef price +12.7% (CAPRI +24), beef production −7.6% (−14), average gap 4.31 |
| **Livestock supply elasticities from CAPRI** | Every animal activity was calibrated to a hard-coded literature elasticity (0.10–0.25) in all 248 regions; CAPRI's calibrated product supply elasticities per member state (elas_2_1717, already in the project: milk 0.47–0.58, beef 0.65–0.70, pork 0.57–0.72, poultry 0.71–0.79, sheep 0.82) now replace them. +10% beef price: bulls +1.7 → +4–7%. Pork price +21 → +32% (CAPRI +43), pigs −18.9 → −22.5% (−14.5) |
| **CAPRI's young-animal markets** | Calves, young cattle and replacement cows are bought and sold by the cattle activities at EU prices that keep each good's EU net balance at the baseline level (CAPRI `yaniMarket_`); damped Newton update from the regions' PMP matrices. Coefficients rebuilt per model head (CAPRI regional flow / model heads): per CAPRI head they gave EU base balances far from CAPRI's. On by default; calf price +35% under Farm-to-Fork; converges in 10 iterations |
| **Beef production reported** | EU beef production change added to the comparison (JRC121368: −14%); the model gives −5.5% |
| **Ammonia options on CAPRI's structure** | Housing, storage covers, air purification and acidification are alternative manure systems sharing one limit in CAPRI (`TotMit_`, NH3MAN); the model had treated housing and storage as separate stages, so both reached their maximum on the same animals. The cost curvature now follows CAPRI's calibration (`ammo_tech.gms`: relative subsidies, "VERSION B"); the model had none for application, acidification and poultry/sheep options, so they jumped to their maximum. Losses now cascade from house to storage to field, with CAPRI's combined pig/poultry options and the −80% storage effect of low-emission housing. Table 17 adoption: housing 66 → 19% (CAPRI 12), covers 61 → 36% (34), air purification 31 → 14% (10), acidification 46 → 1%, spreading above 100% → 73%; ammonia −37.7 → −34.9% (CAPRI −33) |
| **Fertiliser options: CAPRI's active set and cost basis** | CAPRI's Green Deal reference (`refpol_endotech_all_sup.gms`) activates precision farming, VRT_SRUC, timing and inhibitors only; the model also offered the GAINS combinations and VRT_L/M/H, which took the over-fertilisation room. Costs are per tonne of crop N need in CAPRI's cost equation; the model charged them per hectare (about ten times too much). Calibration as CAPRI (relative subsidies 1.2/0.2, or 0.8/0 where the regional maximum is below 1). Precision farming 1.5 → 9% (CAPRI 35%); VRT_SRUC not in the project's data |
| **Table 17 comparison basis** | CAPRI's baseline column matches its initial shares as shares of all animal units weighted by excreted N, not of eligible units; the old comparison multiplied CAPRI's figures by the eligible share. Reports now show baseline and scenario on that basis |
| **Land-convergence test assertion** | `test_land_supply_converges_resets_and_is_inert_at_base` failed whenever the first land update was exactly zero (hash-seed dependent, e.g. `PYTHONHASHSEED=3`), since land is now settled within each iteration; the assertion allows rounding noise |
| **Land market: CAPRI placeholder matrices ignored** | CAPRI's land-market data carries default values (100 / −5) for unused aggregate codes. One of them had been taken as the parent of four Polish NUTS 2021 regions, giving them land-market curvature 100,000 times their neighbours'. They now use Poland's national matrix scaled by their share |
| **Fodder balance includes all grass-eating animals** | The fodder-balance builder read the raw head counts, whose names for suckler cows, heifers and sheep (SCOW, HEIF, SHGO) differ from the model's, so those animals were silently left out of every fodder balance and their fodder tied to no land. Fixed with one shared name map. Under Farm-to-Fork, suckler cows are no longer cut disproportionately (−18.8% instead of −28.9%) and dairy cows fall more (−5.4%) |
| **Livestock margins on CAPRI's basis** | Livestock revenue and costs are now both CAPRI's regional totals (total output and total inputs) divided by the model's head counts. Costs used to be per-head values on CAPRI's own head basis, so bulls and heifers showed margins near 90% of revenue (CAPRI 10–34%). Base unchanged; Farm-to-Fork results move little, because in PMP the response depends on curvature, not on the base margin |
| **Ammonia technologies in all regions** | 33 regions whose NUTS 2021 codes have no regional CAPRI entry (Ireland, parts of Poland, Croatia, Lithuania and others) were missing from the technology table; they now take their country's national values, the model's registered rule for such regions |
| **Clarabel available for all quadratic programs** | `CAPRIModel.qp_solver = "clarabel"` makes the regional supply models and feed rations use Clarabel's interior-point method, with the built-in solver as fallback. Default stays `"builtin"`: in the full comparison Clarabel solved every problem but the model did not converge with it (25 iterations, 654 s vs 7 iterations, 242 s), because parts of the code re-detect binding constraints from the solution; switching them to Clarabel's own multipliers comes first |
| **Markets solved with a Newton-type method** | Market equilibrium prices are now found with SciPy's `root` solver on the same excess-demand equations, as CAPRI solves its market model as a system of equations. Markets now clear to 10⁻¹³ or better instead of 1%; the 2030 Farm-to-Fork run needs one outer iteration fewer and takes about 200 s instead of 250, with results unchanged within 0.2 points. The previous method stays as automatic fallback (`market_solver = "tatonnement"` to force it) |
| **`requirements.txt` restored** | The README's `pip install -r requirements.txt` pointed to a file that was not in the project. It now exists, matching `pyproject.toml` (pandas, NumPy, SciPy) plus Clarabel, the optional solver for the manure-market pool equilibrium |
| **CAPRI's ammonia technologies, on by default** | CAPRI's ammonia technology table rebuilt from its code and data (costs, initial and maximum shares matching CAPRI's own runs, emission effects); farmers adopt housing, storage and spreading measures under the nitrogen price, as in CAPRI's Farm-to-Fork run. 2030 Farm-to-Fork ammonia now falls 34.4% (CAPRI 33%) and pigs 14.4% (CAPRI 14.5%). Also fixed: a region whose environmental indicators failed was dropped silently; it now raises a warning |
| **Nitrogen target as CAPRI applied it** | JRC121368 states that for the nine regions with the highest nitrogen surplus the tiered target was infeasible and was set to the EU average cut (36%). The model now does the same (Belgian and Dutch livestock regions and Malta). Pigs now fall 15.7% under Farm-to-Fork (CAPRI 14.5%), the pork price rises less |
| **Two documents moved to `docs/`** | `DATA_FIXES.md` and `PMP_ELASTICITY_WIRING.md` now live in `docs/` with the other design and history notes; the documentation check follows the new path |
| **Documentation brought up to date** | All Markdown files reviewed: status lines and results updated in `docs/` and the README, a design note added for the manure market (`docs/MANURE_MARKET.md`), this period's fixes added to `docs/dev/DATA_FIXES.md`, new data files to the data dictionary. `INIT_GIT.md` and `CAPRI_REFERENCE.md` removed |
| **Manure market finished; default stays off on evidence** | CAPRI's per-hectare-of-current-land surplus is now a setting (`surplus_per_current_ha`). Scored against twenty JRC121368 indicators, the default model (manure market off) is closest to CAPRI (mean deviation 4.4 points, against 6.5 with the market on, with or without the per-hectare form). The market improves herds and environmental results but overshoots crops, so it remains an option (`use_manure_market`), documented with that limitation |
| **Manure market converges fast (quasi-Newton)** | Each country pool's price response is corrected with what its regions actually did the previous iteration. The full 2030 Farm-to-Fork with the manure market now converges in 17 iterations, under 5 minutes in total. Sheep, pigs, the beef price and greenhouse gases are close to CAPRI; crop prices still overshoot. Off by default |
| **Silent fallback found and fixed; crop-need limit added** | Regional models had no access to the environmental module, so the manure market silently used a cruder substitution factor (North Brabant 0.20 instead of 0.03) and CAPRI's manure-within-crop-need limit, newly added, was skipped. The module is now passed to every regional model and fallbacks warn. Market results since the substitution fix need re-running. Off by default |
| **Full-EU manure market converges** | With adaptive price steps and up to 60 iterations for market runs, the full 2030 Farm-to-Fork with the manure market converges in about 10 minutes (every pool within 3%, 0.6% of EU manure unaccounted). Pigs, sheep, beef and poultry prices and greenhouse gases are close to CAPRI; crops overshoot. Off by default |
| **Full-EU manure market: faster, nearly converged** | A run may now stop only when every pool clears and no manure is unaccounted EU-wide. The full 2030 Farm-to-Fork with the market on takes 7.5 minutes (was 23) and ends within 4.3% of clearing after 40 iterations. Pig, sheep, beef-price and greenhouse-gas results move close to CAPRI's, but crop prices overshoot; provisional until it converges. Off by default |
| **Manure pool prices from the solver's shadow prices** | Each country's manure price is now the exact shadow price of its pool balance, so pools whose regions are not trading no longer keep stale prices. On the full EU, the worst pool imbalance falls to 6% within six iterations (Malta, Cyprus and the Baltic pools no longer lag) |
| **Interior-point solver for the manure market** | The country-pool equilibrium is now solved with a Newton-type interior-point method: Clarabel when installed (`pip install clarabel`, optional dependency `solvers`), otherwise a built-in equivalent. On the full EU it now solves at every iteration, and manure lost in uncleared pools fell from 2.4 million tonnes of nitrogen to 30 thousand. Small island and Baltic pools still lag. Off by default |
| **Manure market: exact substitution and fertiliser floor** | Traded manure now uses the balance's exact substitution factor, and counts in full where a region already uses no mineral fertiliser. With the market on, every region's reported surplus matches what it meets (all 105 test regions on target) |
| **Manure market rebuilt on the existing substitution** | The nitrogen balance already lets manure replace mineral fertiliser with CAPRI's availability factors; the separate fertiliser allocation counted that twice and has been removed. Traded manure now enters both the regional models and the reports the same way, and the reported surplus matches what each region meets (median ratio 1.000). Off by default until the full-EU run is validated |
| **First full-EU run with the manure market** | The 2030 projection now carries the market settings. The first full run took about 14 minutes and did not converge within 25 iterations; its results are not usable yet, and the reported nitrogen balance appears not to include the traded manure. Off by default |
| **Manure-market tolerance is a setting** | `CAPRIModel.manure_pool_tolerance` sets how closely each country's manure pool must clear before a run may stop, as a share of its manure supply; the default is 3%. It only applies when the manure market is on |
| **Manure market convergence tuned** | Longer price steps while far from clearing, damped steps once close: the pool imbalance falls below 10% in 7 iterations and keeps falling without oscillating (2.8% after 25). Results are already stable at that point (pigs −18%, cattle −19% across the six test countries) |
| **Manure market now clears steadily** | Solved on the shipment side with the model's own solver, the connected manure market converges steadily (pool imbalance 95% → 3% over 25 iterations) with prices moving together across countries. It needs more iterations to reach full clearing; off by default until then |
| **Manure market: exact clearing in progress** | The connected manure market now prices on each region's exact willingness to export or import, and two bugs found on the way were fixed. The price solve itself does not succeed yet, and the convergence check must require every country pool to clear. Off by default |
| **Manure market: imports do happen; price search still to fix** | Regions do import manure once the pool price covers their own nitrogen target and fertiliser saving (about €6–20 per kg of nitrogen, because the target binds everywhere); an earlier statement that none imported was wrong. The connected price search still does not converge, because regions switch abruptly between importing and exporting. Off by default |
| **Cross-border manure market built, not yet clearing** | CAPRI's 34 country pools are connected at its distance-based costs, and prices across countries now move together. But in testing no region imports manure, so the market does not clear and its results are not usable yet; the cause (importers' own nitrogen targets or the manure-application limit) is next. Off by default |
| **Cross-border manure: CAPRI's design found** | CAPRI's manure market has one pool per country, with every pair of countries connected at a transport cost (about €0.70 per kg of nitrogen for 300 km). That is how the Netherlands and Denmark place manure abroad. Distances come from a CAPRI data file, requested |
| **National manure market added (off by default)** | Regions can now trade manure within their country, with manure replacing fertiliser in importing regions. Tested on France, Italy, the Netherlands and Denmark: Brittany's pig cut under the nitrogen target falls from 49% to 5% and Lombardy's from 62% to 28%, as manure goes to regions that can use it. Dutch and Danish regions still cut heavily, because CAPRI's exports of manure out of the country are not yet modelled |
| **Fertiliser allocation implemented, off until the manure market joins it** | CAPRI's fertiliser allocation (manure replaces mineral fertiliser) is in the regional model behind a switch. Tested on its own it makes herd cuts less effective per head, so pig regions cut more — CAPRI's own economics; the relief in CAPRI comes from the manure market that substitution makes work. It stays off until that market is added; default results unchanged |
| **Fertiliser allocation: first attempt reverted** | The first implementation of CAPRI's fertiliser allocation moved results the wrong way (pig and cattle cuts became larger, not smaller), most likely because the nitrogen row's crop terms already include a fertiliser-intensity response that the allocation double-counts. Reverted; CAPRI's fertiliser prices kept for the redesign |
| **Root cause of the nitrogen-target problems found** | CAPRI allocates fertiliser inside its supply model: crops' nitrogen need is covered by manure first and mineral fertiliser makes up the rest, so manure replaces fertiliser. In the model, fertiliser per crop is fixed whatever manure is available. That is why manure trade cannot work, why shadow prices reach €30–80 per kg, and why pig regions abandon land or halve herds. Next: CAPRI's fertiliser allocation in the regional model |
| **Excretion per animal is fixed in CAPRI too** | CAPRI's manure nitrogen per animal is a fixed coefficient; feeding changes it only through optional mitigation technologies. So that is not why its pig regions cope better. Next check: CAPRI counts manure net of gaseous losses in the surplus, possibly unlike the model |
| **Nitrogen target: land abandonment found** | Brittany's fertiliser rise is land expansion, not a bug. But in Lombardy, North Brabant and Ireland farmland falls by 24–44% under the nitrogen target: capping the total surplus on base farmland makes abandoning land a way to comply. CAPRI's per-hectare form avoids that, but triggered the opposite extreme here earlier; both trace to the very high nitrogen shadow prices in livestock regions |
| **Nitrogen target: regional pattern** | Under the nitrogen target alone, cattle fall 30–40% in Ireland and around 20–27% in western France, while extensive central French grassland regions barely move, meeting their small cut through fertiliser alone. Half of the EU cattle cut comes from ten regions. One oddity (Brittany's mineral fertiliser rises) is flagged for checking |
| **Farm-to-Fork decomposed by instrument** | Run one at a time, only the nitrogen target moves livestock (beef cattle −12.8%, dairy −7%, pigs −22%); landscape, organic and pesticide targets raise cereal prices but change herds by under half a point. CAPRI's organic target excludes grassland and fodder too, so the cattle gap lies in how the nitrogen target acts on cattle regions |
| **Livestock responsiveness verified** | Every livestock activity responds to its own price at exactly the CAPRI elasticity it was calibrated to (cattle 0.09–0.17, pigs 0.20, poultry 0.18–0.24, sheep 0.12). An old note saying ruminants were damped is outdated. The beef gap therefore comes from how Farm-to-Fork's instruments act on cattle |
| **Herd links tested again, priced; not the beef lever** | Young animals traded within each country at national prices, as in CAPRI, changed German cattle numbers by under 2 points under Farm-to-Fork. Reverted; the beef supply gap lies elsewhere, most likely in the damped response of ruminants already noted in the records |
| **Herd links: first attempt reverted** | CAPRI's young-animal balances were built for 232 regions and tried as fixed regional balances. The base stayed exact, but Farm-to-Fork stopped converging and cattle fell less, because cows, calves and fattening had to shrink together. CAPRI lets regions trade young animals; that trade is needed first. Data kept, model unchanged |
| **Beef price: market verified, gap is on the supply side** | CAPRI's EU beef quota is 95% full, but the model's tariff already equals CAPRI's out-of-quota cost at the margin, so a quota cap would add nothing real. With CAPRI's 18% beef herd cut, the model's own market gives about +28%, CAPRI's range; the gap is that beef supply falls only 7% here. Next: herd links |
| **Base demand no longer cut by tariffs** | Demand measured price changes against the base world price instead of the base domestic price, so every tariff-protected market started with demand cut by its tariff. EU beef demand was 17% too low, making the EU look like a large beef exporter and damping its price. Fixed; base results unchanged. Farm-to-Fork beef price +10.3% (was +4.8%; CAPRI +24%), pork +26.4% (CAPRI +43%), poultry +19% (CAPRI +18%) |
| **EU prices reported as farmers receive them** | Market results now report the EU producer price including the Armington premium (world price × tariff kept as `wedge_prices`); model behaviour is unchanged. Under Farm-to-Fork 2030, poultry, milk and vegetable prices now match CAPRI. Beef stays low because the EU beef base balance shows far more net exports than FAO's — the next fix |
| **Meat prices: mostly a reporting error** | The model already clears the EU market with CAPRI's Armington structure, and farmers respond to it, but reported EU prices left out the Armington premium. With it, poultry, wheat and milk prices match CAPRI under Farm-to-Fork and pork comes much closer; beef remains too low and rapeseed too high |
| **Why meat prices barely move: diagnosed** | Every region's price is the world price plus tariff, so an EU supply cut moves EU prices only as far as world prices. CAPRI gives each region its own producer price, with imports as imperfect substitutes (Armington). Design for adopting CAPRI's structure in `docs/ARMINGTON_MARKET.md` |
| **Ammonia: CAPRI's accounting replaces a proxy** | Ammonia was housing emissions plus a flat 10% for soils, so it could only follow herd numbers. It now uses CAPRI's own factors per region — the share of excreted nitrogen lost from housing, storage, spreading and grazing for each animal, and the share of mineral fertiliser nitrogen — so fertiliser cuts reduce ammonia too. Base totals within 6% of CAPRI's |
| **Surplus rule checked against CAPRI** | The model applies JRC121368's tiered nitrogen-surplus rule; the current CAPRI code applies a flat 50%. Applied mechanically, the tiered rule implies an EU cut of −37.5% and the flat one −50%, against the study's −33.5%, so the tiered rule (the study's) stays. It requires the densest regions to cut 76–88% of their surplus, which drives the pig overshoot |
| **Manure pool tested and set aside** | A national manure pool as in CAPRI clears, but only at prices of €58–98 per kg of N, because the regional nitrogen targets bite extremely hard in pig regions; outcomes were absurd, so it was reverted. Settling this needs CAPRI's own Farm-to-Fork scenario output |
| **Why pigs fall 22%: diagnosed** | Without the fodder equality, pig regions grew silage maize that was never fed, purely to absorb manure nitrogen — a loophole that had made pigs match CAPRI for the wrong reason. CAPRI's valve is manure trade through a national pool that must clear; that is the next module |
| **EU ration on by default; fodder balance as CAPRI's equality** | The feed ration is now on by default, as in CAPRI; Farm-to-Fork still runs in about 3 minutes, and the cereal price and production now match CAPRI's. The fodder balance enforces CAPRI's equality (production may not exceed use), so fodder areas follow herds. Open: pigs now fall 22% against CAPRI's 14.5% |
| **Land market on by default, as in CAPRI** | CAPRI's land-market terms are per hectare, the model's land in thousand hectares; with that factor the land-supply elasticities fall in CAPRI's range. The land market is now on by default, as CAPRI's is: two regions that had no feasible solution under Farm-to-Fork now solve properly, results move by about one point, and the full 2030 run takes about 3 minutes instead of 10–12 |
| **Licence changed to Apache-2.0** | The project is now licensed under the Apache License, Version 2.0 (previously MIT): `LICENSE` holds the full Apache 2.0 text, a `NOTICE` file carries the copyright line, and `pyproject.toml` declares `Apache-2.0` |
| **Land market: all regions, and the run-time result** | Split regions (Trento and others) now have land-market data too. With the land market on, the full 2030 Farm-to-Fork runs in about 2 minutes instead of 10–12, with no slow solves; results shift because land demands can be met by converting forest and other land. Default stays off until the land-use change is checked against CAPRI |
| **Land market (switch, off by default)** | Land-type areas are now variables in each regional problem when `use_land_market` is on, with CAPRI's land-market costs; the base is identical. In Epirus, Farm-to-Fork's fallow floor is now met by converting other land, without the slow solver path, and cereals are no longer wiped out |
| **CAPRI land-market data built** | CAPRI's land-market matrices for six land types (arable, grassland, permanent crops, forest, other land, artificial) and their base areas, for 202 regions, from the files supplied. Ready for land-use flexibility |
| **Why two regions are infeasible under Farm-to-Fork** | CAPRI's landscape floor applies to total agricultural area, but the model keeps each region's arable land fixed; in Trento and Epirus, almost all grassland, the floor exceeds all arable land. CAPRI makes land types variable and converts grassland or other land to arable, within its permanent-grassland rule. Design in `docs/LAND_USE_FLEXIBILITY.md` |
| **Run-time overhead removed, results identical** | Profiling showed most market time in single-cell pandas operations inside loops added this month, and much supply time in re-reading fixed data. Both rewritten with the same arithmetic on arrays and cached values; each change verified to give identical results (differences 0 and 6×10⁻¹⁵) |
| **Faster, exact regional solves** | Farm-to-Fork run time is dominated by regional solves falling back to a slow general solver. On feasible problems an exact least-distance solver now runs first: it matches the old fallback's result in 29 of 30 captured cases and finds a 3.5% better optimum in the 30th (where the old solver stopped short), in about 0.5 ms instead of 1 s. Two mountain regions turned out to be genuinely infeasible under Farm-to-Fork (landscape floor vs arable land) and are unchanged for now |
| **EU ration wired in (switch, off by default)** | The ration now feeds livestock feed costs, the fodder balance and EU feed demand when `use_ration` is on; the baseline is unchanged. Testing found that the 2030 projection did not pass the switch to its model (fixed) and that undamped rations made the outer loop oscillate (ration updates now damped like prices) |
| **Fodder balance: first Farm-to-Fork result** | With herds tied to fodder, ruminant herds fall more, toward CAPRI (dairy −8.8% vs −10%), and manure methane now matches CAPRI (−12.5% vs −12.2%). Fodder areas do not yet follow herds down, because the balance allows unused fodder; CAPRI's is an equality, which comes with the ration wiring |
| **Fodder balance in the supply model** | Herds are now tied to the fodder they eat, as in CAPRI: regional fodder use must be met by regional fodder production. It replaces an older roughage constraint that never bound (it allowed generous "buy-in"). The balance is exact at base and carries CAPRI's fodder value as its shadow price, so fodder area follows herds in both directions |
| **73 regions now get CAPRI's regional livestock data** | The NUTS correspondence did not map CAPRI's codes for all of France and several German, Bulgarian, Greek, Italian, Swedish, Norwegian and Polish regions, so they received national averages for revenue, manure and feed per head. Pairs were found by matching agricultural areas and confirmed on dairy herds (which caught one coincidental match in Italy and two others); all livestock coefficients and the ration data were rebuilt. Brittany's dairy manure, for instance, rises from 141 to 169 kg N per head |
| **Fodder balance designed** | CAPRI's fodder balance read (use = production net of on-farm losses) and its regional data located; the design (`docs/FODDER_BALANCE.md`) fits the calibrator's existing treatment of binding constraints. One data check remains: our base fodder areas are smaller than CAPRI's in some regions |
| **All CAPRI ration rules in; a missing fodder balance found** | The ration model now has all of CAPRI's share rules, including the data-driven fodder ones, and a fallback solver (no failures). Building it revealed that the supply model has no fodder balance: herds are not tied to the fodder they eat. That link comes before the ration is wired in |
| **CAPRI's feed-share rules in the ration model** | CAPRI's minimum and maximum feed shares turned out to be rules in its code rather than stored data; the fixed rules are now in the ration model. Dairy and bull rations now respond plausibly (cereals −2% instead of −52% to −77% for a 10% cereal-price rise); suckler cows and heifers wait for CAPRI's data-driven fibre rules |
| **CAPRI's feed-PMP terms adopted in the ration model** | CAPRI's calibrated ration slopes (`pmppar`, sign convention verified against base optimality) now drive the ration model; the base stays exact. Responses barely change, which shows the reconstruction was faithful and that CAPRI's restraint on cattle rations comes from its feed-share constraints — still to be obtained |
| **EU ration programme built (not yet wired)** | `capri_mod/feed/ration.py` implements CAPRI's feed PMP per region and animal; all 2,084 base rations are reproduced exactly. Without CAPRI's minimum and maximum feed shares, cattle rations react far too strongly to prices, so wiring waits for those bounds (`Chk_feeddataTOP*.gdx`) |
| **EU ration data built; impossible rice data removed** | `tools/build/build_feed_ration.py` builds base rations, nutrient requirements, contents and feed prices for every EU region and animal from CAPRI's 2017 results (235 regions, 2,084 entries, energy and protein closing exactly). `pari_activity.json` turned out to be an undeclared source extract no longer read at run time and was removed; La Rioja's rice (81 ha at an impossible 25.4 t/ha) was removed from the live tables |
| **EU tariffs set to CAPRI's** | EU tariffs now equal CAPRI's 2017 total protection on EU imports (ad valorem, specific duties and quota effects together). Several were far off — sheep meat 52% vs 0.1%, cheese 40% vs 6%, butter 82% vs 38%, whey 12% vs 66% — while beef was already close (65% vs 58%). The effect on Farm-to-Fork meat prices is tiny, which shows the meat-price gap comes from market structure, not tariff levels |
| **Loose ends closed** | Olive world price per tonne of olives from CAPRI's olive-oil price and EU oil yield (21.3%); whole milk powder mapped; other oilseeds confirmed to have no CAPRI world price; the sheep 'arbitrage' anomaly traced to a code collision (CAPRI's SHGM is the dairy-sheep activity), correcting an earlier explanation; German land rents now official Destatis 2016 values by federal state (mean €304/ha, was a uniform derived €172). The EU oilseed seed balances now use CAPRI's data (EU rapeseed crush within 1.3% of CAPRI's, was +10%), which also exposed and fixed a latent crushing bug: the EU base crush read a value that calibration later rescales |
| **Comparison with CAPRI: modules and coupling** | `docs/dev/archive/CAPRI_COMPARISON.md`: every capri-mod module against its CAPRI counterpart, a link-by-link coupling scorecard, the Farm-to-Fork validation read against it, and the remaining gaps in order of effect |
| **EU ration choice: design complete, data verified** | CAPRI's ration mechanism read in full: nutrient requirements per production day, feed PMP terms that make the observed ration optimal at base, assumed feed elasticities (cereals and fodder −10, protein −5, energy −0.5), requirements trimmed to the data at calibration, and links to mitigation options. The 2017 regional data close for all 4,518 region × animal cases (energy and protein to a median of 0.00%) |
| **Feed demand responds to feed prices outside the EU** | Non-EU feed demand for cereals and cakes now follows CAPRI's feed-price elasticities, own and cross. Under Farm-to-Fork the sunflower-cake price fall halves (−23% → −12%), the cereal price rise eases (+12.1% → +11.6%) and convergence returns to 7 iterations. The EU counterpart — CAPRI's ration choice in the supply models — is designed in `docs/FEED_RATION.md` |
| **Oilseed crushing (stage 3): cakes as feed, proxy removed** | Cake feed demand follows herds' protein-rich feed, and livestock protein-feed costs follow a cake price index weighted by CAPRI's EU feed use. The soybean-meal proxy price is gone. Under Farm-to-Fork cake prices fall as herds shrink; the size of the fall (sunflower cake −23%) shows that feed demand still lacks its own-price response, which is next |
| **Oilseed crushing (stage 2)** | Crushing runs inside the market in every region, as in CAPRI: crush responds to the crushing margin with CAPRI's calibrated response, oil and cake supply = crush × yields, crush is part of seed demand. Fixing the projection identity test also removed a pre-existing leak: the market's base tables are now restored at every baseline, so results no longer depend on a model's run history |
| **Six oil and cake markets added (crushing, stage 1)** | Rapeseed, sunflower and soybean oils and cakes are now market commodities (39 in total), with CAPRI's balances, world prices, trade, Armington, demand and tariff parameters; EU oil demand uses CAPRI's EU-specific elasticities. The base clears exactly at CAPRI's prices and all existing results are unchanged. EU supply is held at base until crushing (stage 2) makes it endogenous |
| **Trade table rebuilt on CAPRI's own trade partition** | The trade table double-counted EU trade (CAPRI reports the EU block under two codes), dropped eleven genuine trading regions as if they were reporting aggregates (including Uruguay–Paraguay, which supplies most EU soybean imports), merged another region into South Africa, and had no trade at all for sugar, wine, whey and sheep meat. CAPRI's trading regions were derived from its own numbers (they reproduce its world totals exactly for all 71 products) and the table rebuilt; EU imports now equal CAPRI's to the tonne (soybeans 14.6 Mt, was 26.4). Six oil and cake columns added for the crushing module |
| **World prices replaced with CAPRI's own** | The world price file differed from CAPRI's base-period world prices for most commodities, and its oilseed rows held cake prices (soybeans at a third of their value). Replaced from CAPRI's `FAO_agg` market data with an explicit code map; the reproduction anchor and test now read the file instead of hard-coding the old values. Base and Farm-to-Fork results unchanged (the model works on price ratios); correct levels are needed for crushing margins |
| **Oilseed crushing: base data from CAPRI's own market database** | Balances of the three seeds and their six oils and cakes for all 21 trade regions, from CAPRI's `FAO_agg` market data (base period); EU crush and yields derived (rapeseed 41.8% oil / 54.1% cake, sunflower 42.0 / 52.8, soybean 18.6 / 78.8). The crushing design now maps every coupling link the module creates |
| **Oilseed crushing designed** | CAPRI's crushing mechanism read from its market model (margin, crushing response, Leontief oil and cake output) and CAPRI's 2030 oil and cake balances identified; design in `docs/OILSEED_CRUSHING.md`. It will replace the soybean-meal proxy price. CAPRI's calibrated market elasticities (`results\arm\elas*.gdx`) requested |
| **Livestock unit audit: manure and feed per animal now match CAPRI** | Comparing EU totals per animal with CAPRI showed manure and feed per head had used CAPRI's per-unit values on census herds — bulls, heifers, calves and broilers carried 3–12× too little manure, pigs and sheep too much, nearly cancelling in the EU total. Rebuilt from CAPRI's 2017 totals as revenue already was. The nitrogen target now reaches beef and poultry: beef −10% (was −5%), poultry −8% (was −2%), manure methane −11.7% (CAPRI −12.2%). Simplification register added to the coupling review |
| **Feed demand follows herds** | Cereal feed demand in the market now follows herd sizes, at each cereal's feed share from CAPRI's 2030 balance — fewer animals, less feed demand. The cereal price rise under Farm-to-Fork falls from +13.8% to +10.2% (CAPRI +8%) and cereal production moves to 0.96× CAPRI |
| **Coupling review; prices now reach livestock** | A review of how the modules are coupled (`docs/dev/MODULE_COUPLING_REVIEW.md`) found that market prices never reached livestock: the price signal was keyed by commodity and margins looked it up by activity. Fixed. The review also documents the open gaps — feed demand independent of herds (likely behind the cereal price overshoot), no oilseed crushing, side modules outside the loop |
| **Livestock respond to prices: pigs now match CAPRI** | Animals' price response was calibrated on an inflated revenue (price × yield, ~20× too high for pigs), damping every price and feed-cost change; it now uses CAPRI's market revenue per head, as the margins already did. A numerical floor that pinned poultry's curvature was relaxed. Feed costs now include soybean meal. Pigs −15.8% (CAPRI −14.5%), manure methane −10.6% (−12.2%). Livestock comparisons now use herd sizes (output is unverified for most animals) |
| **Fertiliser allocation, stage 2: fertiliser follows crop need** | Mineral fertiliser now covers what crops need beyond what manure supplies, with CAPRI's regional availability and its minimum-mineral floor (40% of an arable crop's need must be mineral) — so herds are a strong lever on the surplus where manure is saturated, a weak one where it is well used. Base year identical by construction, pinned by a new test. Fertiliser N₂O −32% (CAPRI −40%, was −28%); crops still match |
| **Fertiliser allocation, stage 1: manure trade** | CAPRI's fertiliser allocation read from its code and verified against its reference numbers; calibration data extracted (153 regions, 47 crops). Manure now moves between regions as in CAPRI (11% of EU manure N; Weser-Ems exports 31%), which brings regional surpluses closer to CAPRI's on every measure. Surplus anchor re-based with that evidence. Design for the remaining stages in `docs/FERTILISER_ALLOCATION.md` |
| **Organic land is fertiliser-free; poultry diagnosed** | Organic conversion now removes mineral nitrogen, not just its cost (CAPRI's `organic_minfert_redu.gms`): fertiliser N₂O −26% (CAPRI −40%). Poultry's non-response traced to its margin's unit chain, not the feed table, which matches CAPRI's per-bird figures |
| **Nitrogen balance aligned with CAPRI's reference run** | Using the full CAPRI 2030 reference results: the nitrogen target now starts from CAPRI's own baseline surplus per region, the balance no longer subtracts "animal products" (manure now counts in full), and deposition comes from CAPRI's regional values. Farm-to-Fork herds now nearly match CAPRI: dairy −9.3% (−10%), beef −12.8% (−14.5%), pigs −10.7% (−15.5%); methane and GHG move with them. Poultry, fertiliser N₂O and meat prices remain open |
| **Livestock fixes; gap narrowed down** | A post-solve "safety rail" overrode policy responses and corrupted shadow prices under the nitrogen target — skipped there now. Corrected the livestock-to-market codes (an earlier fix had used codes that don't exist here — beef came from bulls and calves only). Animal feed costs now follow cereal prices. EU herds still respond about half as much as CAPRI's; the cause is narrowed to the composition of the nitrogen balance, not prices |
| **CAPRI's fertiliser technologies; crops now match** | Fertiliser now falls as in CAPRI's code: efficiency technologies adopted under the nitrogen price, with CAPRI's own efficiency formula and cost terms, and no yield loss — replacing a yield-loss channel. A manure-application constraint (Nitrates Directive) stops regions keeping animals while abandoning fields. Farm-to-Fork 2030: cereals 0.97×, oilseeds 1.12×, vegetables and permanent crops 1.00× CAPRI. Remaining gap: herds respond about half as much as CAPRI's |
| **Nitrogen target: convergence, accounting and three bug fixes** | Farm-to-Fork now converges in 7–8 iterations (was not converging in 25): land and the nitrogen price are settled within each iteration. Fixed a fallback-solver crash, per-run resets that wiped other regions' land-market state, land expansion "diluting" the target (now a regional cap), and uptake accounted at base yields in both the constraint and the environmental report. N surplus −30.0% (CAPRI −33.5%), fertiliser N₂O −36.6% (−40.4%). Crops now carry too much of the adjustment: fertiliser falls through yield loss here, whereas CAPRI uses nitrogen mitigation technologies — the next change |
| **Environmental results restored; first Table 15 comparison** | Every run's environmental table had been empty: two bugs (an undefined name, a missing `@dataclass`) failed every region inside a loop that swallowed errors. Fixed and pinned by a test. Against CAPRI's Table 15: N surplus −29.8% (−33.5%), enteric methane −13.1% (−14.6%), GHG −12.4% (−14.8%); mineral fertiliser barely falls (N₂O −2% vs −40%) — next to reconnect |
| **Nitrogen target on the full balance; livestock reaches the market** | The nutrient target now binds the gross nitrogen balance, as JRC121368 specifies, instead of applied nitrogen — so manure counts and herds respond: Farm-to-Fork dairy −6.9% (CAPRI −10%), beef −12.7% (−14.5%), pigs −9.9% (−15.5%). And a broken bridge block, using activity codes that don't exist and arbitrary "market slot" factors, had kept meat markets disconnected from the herds in every scenario; meat prices now respond (pork +23% where supply falls 30%). EU meat prices still react far less than CAPRI's (pork +4% vs +43%) — recorded as the next market question |
| **CAPRI's Green Deal switchboard; Farm-to-Fork in 2030** | `greendeal_scenario()` mirrors `greendeal_scenarios.gms` — same settings, units and result names; unimplemented options refused. The projection now runs scenario objects, reusing each year's baseline. Run in 2030 as CAPRI does: farmland +3.6% (+3%), cereals 0.85× (0.77× on the 2017 base), oilseeds 1.04×, vegetables and permanent crops 1.14×. The 2030 scenario converges in exactly 25 iterations, the cap |
| **Organic yield gap in CAPRI's actual mode** | The organic gap was discounted by 0.45 whenever the pesticide instrument was active. CAPRI does that only in its endogenous-pesticide mode; the Farm-to-Fork study used an explicit 10% loss, in which the organic gap applies in full. Removed: wheat and barley yields now −11% as in CAPRI, cereals 0.67× → 0.77×. Oilseeds (1.09×) and vegetables and permanent crops (1.16×) now slightly overshoot — they had matched partly because of the discount; nothing re-tuned. Iteration cap 15 → 25 (this scenario converges in 16) |
| **Farm-to-Fork matches CAPRI's area split; five times faster** | 79% of scenario run time was a slow fallback solving 11 **infeasible** regional problems — mountain and island regions where the landscape floor cannot fit on their arable land — and returning constraint-violating answers the model used. The floor is now fitted exactly to what the land can hold and the unmet part reported (81.7 kha, 0.8%). All regions converge; a full comparison takes ~2 minutes instead of ~10. With a bracketed land update the scenario converges in 11 iterations: **farmland +3.7% (CAPRI +3%), cereal area −3.7% (−4%), oilseeds 0.97×, vegetables and permanent crops 0.97×**. Cereals 0.67× — now exposed as a weaker yield response |
| **Land rents from Eurostat; land market converges robustly** | Regional land rents now come from Eurostat (`apri_lrnt`, 2017): 209 of 248 regions published, Germany and Cyprus on a flagged fallback. The CAPRI accounts rents used before overstated land's value up to sevenfold in places (Slovakia 340 against 48 €/ha), suppressing the land response. With the steeper response, the land update oscillated in low-rent regions; a secant step now settles it in 3–4 iterations |
| **Faster solves; real shadow prices; land responds to rent** | A profile put half of run time in the nitrogen intensity routine and 11% in `_base_levels`; both rewritten with **zero difference** in results (binding-ceiling solves 3.8× faster). The reported shadow prices could only be non-zero for a violated constraint — now real duals, labelled per row, which withdraws an early finding that land never binds. Agricultural land now responds to the land rent (CAPRI's land market; elasticity 0.15 from its land-use nest, rents from its accounts), one solve per region per outer iteration, carried statelessly. Farm-to-Fork re-run against CAPRI's Figure 5 (farmland +3%, oilseed area −4%) pending. A remaining cost, solver cycling in 11 of 248 regions per scenario iteration, is diagnosed and recorded |
| **Sugar trade from CAPRI; source files checked; README counts gated** | Sugar now carries CAPRI's own extra-EU trade (imports 2,969 kt, exports 855 kt, from the bilateral 2030 reference), so its EU price can respond. Durum remains a documented gap: CAPRI trades wheat as one commodity, and the market's EU durum balance is near-even, so the first attempt made the premium so steep that Farm-to-Fork stopped converging — fixed by applying the traded-goods rule to the rebuilt flows; converges in 7. The source price tables and CAPRI's regional selection are now shape-checked (40/40 files, gzip included). The documentation gate checks README counts against the code — and caught a stale input count on its first run |
| **Trade check against CAPRI; abatement layers labelled** | Under Farm-to-Fork, EU cereal imports rise +40% (CAPRI +39%, durum excluded for lack of trade data) and exports fall −44% (CAPRI −38%), reported by a new `eu_gross_trade` from the market's own Armington clearing. CAPRI's mitigation portfolio is now the primary technological abatement (`abatement_capri`); the EcAMPA measures are kept as an independent literature comparison (`abatement`), with fitness-for-use entries for both |
| **Abatement from CAPRI's own mitigation portfolio** | Replaces reliance on a 10-row literature table with CAPRI's data: its technology table (20 options × 27 countries) and its full-potential run against the 2030 reference. The adoption rule is CAPRI's own and reproduces its calibration for all 245 options at zero price. At full potential, per source, on this model's emissions: enteric −10.8% (CAPRI −12.0%), manure methane −22.3% (−21.8%), manure N₂O −29.4% (−30.0%). Also corrected along the way: CAPRI's reductions had first been read per unit of an aggregate that grows 17%, overstating them twofold |
| **Oilseed seed quantities reach the market intact** | The bridge multiplied rapeseed and sunflower seed by the oil extraction yield (0.42) and handed the result to the seed market, so the market saw EU rapeseed at 7.4 Mt instead of ~19 (CAPRI's 2030 reference: 22.4). Found by comparing against CAPRI's own EU27 market balance, now stored as a validation reference — which also confirms the corrected EU balance (wheat self-sufficiency 1.27 against CAPRI's 1.31). Oilseeds under Farm-to-Fork 1.40× → 1.33× |
| **Pesticide target on conventional area only** | CAPRI treats the 50% pesticide cut as a total target: organic conversion already delivers part of it, and only the remainder falls on conventional land (`conventional_io.gms`). This model applied the full cut, the yield loss and the extra input costs to every hectare, double-counting wherever organic and pesticide instruments combine. Fixed: **vegetables and permanent crops 1.21× → 1.08×** CAPRI, oilseeds 1.48× → 1.40×. Run instrument by instrument, the landscape floor matches CAPRI's own attribution (cereal area −8.8% against −9%); the remaining oilseed excess sits in the pesticide cost channel |
| **Results no longer depend on a model's history** (run history dependence) | A run with a world price shock overwrote the market's base world prices and nothing restored them, so every later run on the same model inherited the shock — a baseline after a +20% wheat-price run gave DE11 wheat 111.2 instead of 91.2. This predates the current work. The market calibration also froze at an instance's first-ever solve. Now each run starts from the true base, each baseline recalibrates, and scenarios reuse their baseline's calibration. The null-trajectory projection test passes even after a deliberately shocked first run |
| **Consistent EU market; scenarios converge fast** | The market's EU production was the residual of a hard-coded world total (wheat 55.9 Mt against ~139), so EU consumption came out at 28.4 Mt of wheat. Now EU production is the model's own output and consumption keeps FAO's self-sufficiency — wheat 99.4 Mt; the baseline converges in 2 iterations instead of 11. The Armington premium now uses gross trade, applies only to traded goods (sugar beet was flipping between bounds every iteration), and the market anticipates the supply response. **Farm-to-Fork converges in 6 iterations; a full comparison takes ~10 min.** Cereals −15.0% against CAPRI's −15%. Also fixed: a world-price shock persisted into every later run on the same model |
| **Land conserved; CAPRI's own Green Deal targets** | The arable constraint left out set-aside and fodder, so a landscape floor grew set-aside out of nothing (DE40: +52 kha, cereals unchanged) and ~14 Mha of slack meant the constraint could never bind. Fixed, with one crop classification shared by the constraints and the land data — base fidelity improved 0.59% → 0.22%. CAPRI's per-member-state landscape and organic targets (from its own GDX files) replace flat 10% and 25%: organic conversion is burden-shared by member state and crop group. **Cereals −15.3% against CAPRI's −15%.** Diagnosing the remaining price overshoot found the market's EU base balance departs from FAO (wheat consumption 28.5 Mt vs 108.9) — recorded as the next fix |
| **EU prices now formed in an Armington market** | The oilseed and permanent-crop overshoot had a structural cause: every EU price was a fixed wedge on the world price, so the EU was a price-taker. The model held Armington parameters — CAPRI's own values — but they only split imports among supplier countries and never touched prices. And farmers responded to the world price, not the EU price. Under Farm-to-Fork, EU prices rose 1.6–3% against CAPRI's 8–15%. Fixed with an Armington premium from the standard first-order condition, with supply responding to the EU price; exactly 1 at base, all anchors unchanged. A cobweb oscillation followed and was damped. **Oilseeds 1.40× → 0.93×, vegetables and permanent crops 1.39× → 1.05×**, prices now +7.5–9.5%. Cereals fall to 0.65× with their price almost exactly CAPRI's — so the earlier cereal match was partly two errors cancelling. Rice also added to the supply-to-market bridge |
| **Three "Not sound for" items fixed** | **Wine**: only 11 of the "101 regions" actually grow wine; each now falls back to its country's own CAPRI price (Sicily 95.5 → 1,361.6 EUR/t) instead of the EU average. **Croatia**: split by crop from CAPRI's regional data instead of one cattle key, which had put 91% of the olives in continental Croatia — Adriatic olives now 18.0 kha, verified against CAPRI's national 18.6. **Saxony**: split by crop from the pre-2013 codes — maize in upland Chemnitz 7.1 → 0.9 kha, lowland Leipzig 2.4 → 7.8. National totals preserved exactly. Norway, Irish nitrogen, the overshoot, multi-period projections and economy-wide effects remain, each for a stated reason |
| **Livestock intensity margin** | CAPRI carries every dairy herd as a low- and a high-intensity variant (`DCOL`/`DCOH`) so it can extensify under a nutrient target instead of only shrinking. In the base year the split is mechanical — half the herd each, yields averaging to the one already used — so the value is the response channel. Bounds extracted per region (EU median 5.39 and 8.99 t milk/head); a nitrogen ceiling moves the dairy yield toward the low bound, carrying revenue and reported output with it. In `NL11` under a 100 kg N/ha ceiling the herd falls 1.6% while milk output falls 10.5%. Inert when no ceiling binds; base fidelity and all anchors unchanged |
| **Oilseed and permanent-crop overshoot documented** | Cereals land at 0.93× CAPRI but oilseeds and permanent crops at 1.40× and 1.39×. Six explanations tested and ruled out by measurement (yield channel, land pinning, price feedback, elasticities, uniform organic shock, catch crops). The residual is concentrated in vegetables (−9.3%), which CAPRI reports merged with permanent crops — so its reference cannot be split to check them. Recorded as a bounded limitation rather than left as an open question |
| **Rice given a market, and the last four activities mapped** | Paddy rice competed for land but had no market balance; CAPRI's own world price (411.42 EUR/t) and FAO data for 24 regions were already held, so `PARI` is now a market commodity — world rice balances at 386,384 kt with the real producers. The four activities left unmapped (other marketable crops, other industrial, nursery, flowers — 1,721 kha) are now activities in their own right. **The model's agricultural area now equals CAPRI's exactly: 166,690 kha, 100.0%.** The manifest caught the row-count changes from adding rice before anything absorbed them |
| **Five inputs were undeclared in both manifests** | `livestock_output_coef`, `livestock_revenue_coef`, `nutrients_regional`, `organic_yield_gap` and `capri_own_price_elasticities` were loaded and used but declared nowhere, so the validator's shape check skipped them — a truncated livestock coefficient file would have passed silently. Found while updating the README, whose claim that "every input is declared" turned out to be false. Now declared in both manifests with shapes; validator coverage 25 → 30 files, verified by truncating a file to 99 rows and confirming it is caught |
| **Wine's regional price was silently dropped** | The price file uses CAPRI's codes (`TWIN` for wine, `TEXT` for fibre, `OFAR` for fodder), so five crops fell back to the EU-wide price — the same silent-drop family as MAIZ/CORN. Wine was priced at 95.5 EUR/t against CAPRI's median 1,362, leaving it on a **negative margin** (Spain −712, Aquitaine −1,413 EUR/ha) where real margins are 2,000–6,000. Found by decomposing the permanent-crop group: olives (4.5 Mha) already matched CAPRI at −0.10%, and the contraction was wine alone. Fixed: wine −11.3% → −2.6%, permanent crops −4.1% → −1.7% area |
| **CAPRI's area/yield decomposition obtained** | The published report (user-supplied PDF; the online fetch truncated before the results) gives what every comparison here lacked: cereals area −4% and yields −11% for a −15% supply fall; vegetables and permanent crops **area stable at +0.1%** with the whole −12% coming from yields. Against this: our cereals are close (−13.9% production, −2.4% area), but our permanent crops lose 4.9% of area where CAPRI loses none. The open question is now why permanent-crop area moves at all. The annex also independently confirms the organic yield-gap table and PESETA region membership already wired in |
| **Organic target applied at double CAPRI's shock** | The 25% organic target was applied as if every hectare converted. CAPRI converts the *distance* to the target — `p_organicAreaTarget = 0.25 - 0.10` in its own code, a 15-point shock. Corrected: cereals now −13.8% against CAPRI's −15%, and our cereal *yield* effect is −11.6% against CAPRI's published −11%. The remaining overshoot (oilseeds 1.40×, permanents 1.44×) is now on the area side |
| **Yield shocks never reached reported output** | The pesticide yield loss and organic yield gap were applied to net revenue only, not to yields, so production was computed on unshocked yields. This **reverses** the long-standing "cereals under-respond" finding: CAPRI's −15% cereal figure decomposes into −11% yield and −4% area, and our *area* falls 5.9% — more than CAPRI's. We had been comparing our area against CAPRI's production, the fifth apples-to-oranges error in this project. Fixed, plus CAPRI's 0.45 double-counting factor (previously tested and rejected on the wrong metric): cereals now −13.5% against −15% |
| **Two "Validated" claims corrected by audit** | After two investigations found stale summary figures rather than live defects, the standing claims were re-checked. "Crop elasticities match CAPRI within ~10%" was false for annuals (barley 0.51×, rape 0.14×) — it had been measured against literature targets, not CAPRI's values. "N excretion matches CAPRI `MANN` within ~12%" is withdrawn rather than restated: it predates the poultry unit conversion and a re-measurement runs into the same unit ambiguity that has produced two false readings. What *is* verified is the absolute check — manure nitrogen 7.5 Mt against a real EU ~7 |
| **Scenario implementation verified against the published report** | JRC121368 fetched directly (it is public; no CAPRI installation needed). Every implemented channel matches its specification: −50% plant-protection expenditure, +50% other costs, 10% yield loss, and for organic zero fertiliser/pesticides, +100% other costs, FADN yield gaps. The 10% yield loss traces to Sánchez et al. (2019) — CAPRI's own reading of the literature, not a tunable parameter |
| **World production: 6.7% allocated, not 23.4%** | A figure quoted throughout this project was 3.5× too pessimistic — it predated the FAO_agg extension being counted against both real sources. 26 of 29 trade regions carry real data; of the rest, 5.9 points are `ROW` (a residual by construction), leaving Iran and Saudi Arabia at 0.8% combined. Also removed a seeded ±8% noise multiplier on the allocated regions: reproducible, but invented variation presented as data. All anchors unchanged |
| **A safety rail overrode policy constraints** | A post-solve clamp caps each activity at a multiple of its base; running after the optimisation, it pushed solutions off constraints the solver had satisfied. A 10% set-aside requirement was cut to 1.5× base (floor 56.2 kha → reported 24.7). Price shocks only arise from the second iteration, so single-iteration runs looked right while **every converged policy run quietly relaxed its land constraints** — EU-wide, set-aside delivered 9.9 Mha against 15.6 required. Constraints now win over the rail. It did *not* change the policy headline, so it was not the cause of the under-response |
| **CAPRI's own elasticities for all 26 countries** | Permanent crops, horticulture and livestock vary only 1.0–1.6× across member states (tomatoes 1.0×, pork 1.1×) — genuinely EU-wide constants. Annual crops vary by up to two orders of magnitude (barley 9.9×, rape 16×, other cereals 56×, sunflower 141×), so per-country targets are mandatory. Wheat is absent from the parameter entirely, and an earlier "CAPRI 2.00" for wheat in this project was an assumption of mine, not a CAPRI value |
| **Plant-protection costs from 2 countries, not 27** | Shares derived from Spain and Italy alone were understated ~3x (wheat 5.7% → 17.6%). The check is decisive: applied to the base year the old shares imply €3.6bn of EU pesticide spending against a real €11–12bn market; the new ones imply €10.8bn. Correcting it alone made scenarios *weaker* — a bigger share means banning half of it saves more — which exposed the missing other half below |
| **CAPRI's +50% other-cost shock was switched off** | `PESTICIDE_OTHER_COST_RISE` was zero, for a documented and sound reason: the model had no equivalent of CAPRI's `INPO` category, and using the plant-protection share instead cancels the saving exactly. That precondition changed once `OTHER_COST_SHARE` was derived from `INPO` across all 27 dumps; restored to CAPRI's 0.50. French wheat margin −13.6%, rape −31.6% at the 50% target |
| **Farm-to-Fork figures were a 30-region subset** | Every F2F number reported here had been computed on the first 30 regions in index order — all German and Austrian, containing almost no permanent crops. EU-wide over all 248 regions the model under-responds: cereals 0.44x of CAPRI, oilseeds 0.73x, permanent crops 0.40x, where the subset showed 1.22x, 1.25x and 0.72x. The claim "all three within ±25%" was false. Same failure as `max_outer_iter=1`: a convenience setting became a published result. Comparison now lives in `tools/run/run_policy_comparison.py`, EU-wide and converged by default |
| **Market module vectorised** | 2.3 million scalar pandas lookups per run, 137 of every 140 seconds. Vectorised with identical results (anchors unchanged, prices still 12/12): a converged 10-region run fell from 59s to 19s, and a full EU two-scenario comparison now takes 9 minutes — so there is no longer a reason to use a subset |
| **Organic yield gaps from CAPRI's own FADN data** | The flat 20% gap is replaced by CAPRI's estimates by macro-region and crop group (JRC Seville, SUPREMA project), which it loads from an external file rather than hard-coding: Southern Europe fruits 22.5% and olives 11.6%, Central Europe fruits 51.3% and cereals 42.9%. With this and the cost-channel fix, all three crop groups land within 25% of published CAPRI (cereals 1.22x, oilseeds 1.25x, permanents 0.72x, from 0.45x) |
| **Farm-to-Fork cost channels were wrong** | CAPRI's pesticide and organic scenarios raise the *other inputs* cost category by 50% and 100%; this model applied that rise to the plant-protection share, where it cancelled the expenditure saving exactly and left the cost channel a no-op. Organic used a flat 15% premium where CAPRI doubles other inputs and removes fertiliser and plant protection. Other inputs are 48% of cost for table grapes against 9% for wheat, so the shock should bite ~4x harder on permanents. Fixed from CAPRI's own cost structure across all 27 countries: oilseeds now match exactly (1.00x, was 0.87x), permanent crops 0.45x → 0.58x |
| **Permanent-crop policy gap localised** | Running the four Farm-to-Fork instruments separately shows no channel is missing — each is about a third as strong as CAPRI's on permanent crops. Points at three measurable parameters rather than a structural unknown |
| **Farm income was not a margin** | Livestock revenue came from `YILD` (not a marketed product for breeding and suckler activities), and `gross_margin` reported the PMP *calibration* terms rather than the margin — 55,531,046 against an actual 428,136 thousand EUR for one region. Also found: CAPRI's dummy grass price of exactly 1000 EUR/t (grass isn't traded) had been copied in, making grass the largest item in every regional margin. Income now responds: organic 25% costs −10.8% of income, the nutrient rule −5.3%, where all instruments previously read ~−0.1% |
| **Poultry counted in the wrong unit** | CAPRI reports poultry in million head, everything else in thousand; per-head coefficients understated poultry manure, feed and emissions a thousandfold. Converted at load |
| **Nitrogen balance had two errors that cancelled** | Manure was counted twice on the input side, and fodder crops were credited with ~double the nitrogen they remove (fresh-matter yields against a dry-matter coefficient). Together they produced a plausible-looking 54 kg N/ha. Mineral nitrogen now comes from CAPRI's own NMIN per region and crop: mineral 10.2 Mt (real ~10.8), manure 7.2 (real ~7), surplus 44.5 kg N/ha (real ~46) |
| **Poultry head counts in mixed units** *(found, not fixed)* | Most regions in CAPRI's million head, three (Lombardy, Campania, Helsinki) in thousands. Output unaffected; effect on nitrogen excretion and feed not yet measured |
| **Solve state leaked between runs** | The restore block *enumerated* fields; the list fell behind twice (`nutrient_coefs`, then `yields`). Altered values persisted into later solves, so results depended on what ran before them. Now snapshots every restorable attribute |
| Permanent-crop elasticities inverted | 10× *less* elastic than annuals, where CAPRI has them 2.47× *more* |
| Livestock yields unit-inconsistent | ~56 regions in tonnes, ~192 in kg; drove the MACC 2–3× too high |
| Consumption fabricated | A clamp invented supply where exports exceeded production |
| Set-aside mapped to the wrong instrument | Modelled as an arable cut; CAPRI uses a fallow floor |
| Market price test asserting stale values | Failed for the life of the project against deliberately-corrected data |
| Hard-coded 2017 paths | Re-basing would have silently fallen back to literature defaults |
| Organic target missing | Only a payment *rate* existed, not an area *target* |

---

## Farm-to-Fork comparison (JRC121368)

**Now a single estimate, not a range.** The plant-protection cost was derived
from CAPRI data (see below), which removed the reason for reporting bounds.

| | CAPRI-mod | CAPRI published (JRC121368) |
|---|---|---|
| Cereals | −18.5% | −15% |
| Oilseeds | −12.3% | −15% |
| Permanent / fruit & veg | −9.4% | −12% |

Oilseeds (1.07x) and permanent crops (0.86x) are close. **Cereals still
**All three land within ±25% of CAPRI, with errors in both directions** —
cereals 1.24x over, oilseeds 0.86x and permanent crops 0.78x under. Errors that
do not share a sign argue against a systematic bias.

A large part of the previously-reported cereals overshoot was **a measurement
error of mine, not a model defect**: every comparison had been run with
`max_outer_iter=1`, which executes one supply–market pass and so suppresses the
price feedback. When EU cereal supply falls, prices rise and cushion the area
response; CAPRI's published results include that, ours did not. Running to
convergence moved cereals from −22.6% to −18.5%, closing roughly half the gap.

A convenience setting chosen for speed while iterating became a published
result — the same class of mistake as the stale documentation found elsewhere
here: correct in its moment, wrong once the context changed.

**Fixed at the cause, not the symptom.** The old code printed the
non-convergence warning only when `verbose=True`, so every comparison — all run
with `verbose=False` — failed in silence. A non-converged run now always raises
a `RuntimeWarning` and records `metadata["outer_converged"] = False`, and
`test_unconverged_run_warns_and_is_recorded` pins both that it fires when it
should and stays quiet when it shouldn't.

**The pesticide cost is CAPRI-derived, not assumed.** Built as
`PESTOTAL (g a.i./ha, capreg) / 1000 x UVAB.PLAP (EUR/kg, coco)`. Two unit checks
were run rather than assumed: summing PESTOTAL x area over Spain gives 89,888 t
against a national quantity of 83,104 t (within 8%, fixing the unit as grams per
hectare), and `UVAB x NETF` reproduces `EAAB` exactly at EUR 1,110.7m — which is
Spain's real annual pesticide spend.

**Confirmed independently on a second country.** Both checks were re-run from
scratch on Italy and passed *better*: reconciliation within 2% (against Spain's
8%), and `UVAB x NETF` matching `EAAB` to the decimal (947.6 vs 947.59 m EUR).
Two countries agreeing on the unit interpretation is far stronger than one.

**Country variation is real**, which is why one country was not enough: Italian
costs run a median 1.15x Spanish, but from 0.95x for maize to ~1.7x for olives,
citrus and apples. Mediterranean permanent crops are where the two disagree most.
Shares are now the median across both countries.

---

## Known assumptions carrying weight

- **`PPP_COST_SHARE`** — now **CAPRI-derived** (from `PESTOTAL` x `UVAB.PLAP`,
  two member states, units verified independently in each), no longer assumed.
  The residual uncertainty is country coverage: ES and IT differ by a median
  1.15x, and by ~1.7x for Mediterranean permanent crops.
- **Permanent-crop elasticities** — CAPRI's *relative* structure (2.47× annuals),
  not its absolute levels, which are member-state market elasticities rather than
  regional PMP targets.
- **Organic yield gap 20%, cost premium 15%** — literature (Seufert 2012, Ponisio 2015).
- **Mitscherlich curvature k = 3.0** — agronomic literature; not tuned to fit CAPRI.

---

## Documentation coverage check

`tools/check/check_doc_coverage.py` asserts that every registry entry recorded as a new
capability or fixed bug is mentioned in a user-facing document. It exists because
the same failure recurred **five times**: the work went into the registry and the
README lagged, caught each time by a human asking rather than by anything
mechanical.

Its first tightened run found a real gap — the CAP double-counting bug, one of the
most significant defects in this log, was absent from both the README and the
CHANGELOG.

A first version was too loose to be useful: it matched substrings, so a
deliberately-undocumented probe entry *passed* because "deliberate" occurs inside
"deliberately". A checker that cannot fail is worse than none. It now matches on
word boundaries and requires either the full entry key, a file path the entry
names, or two distinctive words in the same document — and is verified to fail on
a probe.

## Regression anchors

`capri_data/validation/REGRESSION_ANCHORS.json` + `tools/check/check_regression.py`.

A machine-checkable snapshot of the numbers that **external references**
validated. It reports *which validation broke*, not merely that a number moved —
each anchor names the reference it was checked against, so a failure points at a
source you can go and re-read.

```bash
python tools/check/check_regression.py            # exit 1 on breach
python tools/check/check_regression.py --update   # accept an intended change
```

Eight cheap anchors run every time (regions, convergence, base fidelity, olive
fidelity, N surplus, world balance, price reproduction, CAP budget); two
expensive ones (MACC, projection correlation) are recorded but checked on demand.

Two design points worth keeping:

- **Olives have their own anchor.** The aggregate base-fidelity measure looks
  only at annual crops and did not see the permanent-crop collapse. An anchor
  that shares a blind spot with the bug it should catch is worthless.
- **`--update` is how an intended change is accepted, not how a failure is
  silenced.** Verified to exit 1 on a breach and 0 when clean, so it is usable
  in CI.

Run it before and after any base-year re-base — that is the situation this
exists for.

---

## Still open

Gap = mean absolute deviation from JRC121368's 20 indicators. Default (CAPRI's land rules, no manure trade, cattle
genomics) 4.36; 4.30 without genomics; 4.64 before the EU price was reported with one premium;
with the manure market 4.77 (measured before the manure N2O fixes); the old default (idle land allowed, target on base farmland) 5.81.

- **Friesland (NL12)**: N price EUR 16,000/kg - its baseline matches CAPRI's, the tiered rule asks a 70% cut; feasible
  only by replacing dairy cows with suckler cows. With it relaxed: gap 4.58 (`--capped-regions=+NL12`); needs CAPRI's
  Farm-to-Fork output to know whether it was one of the report's nine.
- **Dutch importing regions** (NL11, NL13, NL23, NL32, NL34) get JRC121368's 36% cut for infeasible targets; their
  N prices stay high (NL23 EUR 2,300/kg, NL34 940).
- **Which nine regions JRC121368 relaxed** to a 36% cut: not named in the report; the model takes the nine highest
  baseline surpluses per ha. Brittany and Lombardy fit the report's description (sensitivity `--capped-regions`:
  land rules 7.52 -> 5.34). Needs CAPRI's Farm-to-Fork output.
- **Prices** (one premium): pork +20% (CAPRI +43), beef +14% (+24), poultry +21% (+18), cereals +5.7% (+8), oilseeds
  +11.8% (+11), vegetables and permanent crops +9.7% (+15); pigs -25% (-14.5) without manure trade.
- **Nitrogen prices** still high in some livestock regions (Brittany ~EUR 30/kg by default).
- **Baseline manure exports**: kept — fixed export shares in baseline and scenario with the market off, endogenous with it on (see sprint doc); **poultry price** +37% against +18%; **manure CH₄** −20% against −12%; **ammonia** −42% against −33%;
  fertiliser technology adoption below Table 17 (inhibitors 6% vs 18%, precision farming 25% vs 35%).
- **Dairy block** (opt-in, EU and world): raw milk +28% against CAPRI's +1.5% (read from JRC121368 Figure 7);
  the EU-cleared products (fresh milk products, cream) carry it. Needs the figure checked and, ideally, CAPRI's
  Farm-to-Fork market results for dairy products.
- **Genomics adoption**: milk yield 3.3% (Table 17: 15%), ruminant efficiency 33% (9%) - the nitrogen price again.
- **Manure N2O**: -21.5% against JRC121368's -3.2% (cascade and housing equation in; the rest is the manure
  inhibitors' adoption, 43.7%, whose CAPRI cost terms (N2OMAN) and Farm-to-Fork N shadow prices are not in the data
  received). Genetics, low-N feed and tillage: not built, with CAPRI's own evidence (see the entry above).
- Biofuel output is fixed at the 2030 reference, as in CAPRI's scenarios without `BIOF_M`; CAPRI's endogenous
  biofuel supply and demand (sigmoid functions, fossil fuel prices) are not built.
- Coupled-support response: suckler cows and Italian durum wheat respond less than in CAPRI.
- Phase 2 (base-year update) not started; the base year remains 2017.
- Future (decided 15 October 2026, not scheduled): CAPRI's original NLP for the regional supply models, solved
  with IPOPT, as a switchable solver (`supply_solver`), Clarabel stays the default and the fallback. Literal CAPRI
  form: exact ammonia loss cascade, one regional share per fertiliser technology; feeding in total form (exact by
  algebra; IPOPT fails on the per-head form). The shadow trial found the same results as the conic model at ~7x the
  supply time (docs/dev/archive/NLP_CHECK.md); needs a parametric CasADi build per region, warm starts and a fallback for the
  ~0.5% of solves IPOPT does not finish.
