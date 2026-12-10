# Known issues and bugs (from October 2026)

Found by running the model, its tests and the NLP check (`tools/nlp_check`: the regional problems in CAPRI's original
form, solved with IPOPT). The tables give one line per issue; the details follow below, one section per issue: what
was found, where it acts, whether the tagged release 9t (`capri-mod-9t.zip`) carries it, and its status. 9t.1 is 9t
with every fix below except K5, which needs the prototype's model change.

The data sourcing registry's log of checks, fixes and decisions (201 entries, moved 29 October 2026) is in
[KNOWN_ISSUES_REGISTRY_LOG.md](dev/KNOWN_ISSUES_REGISTRY_LOG.md), verbatim, with the triage of its open entries against
the code: they became K92-K96, joined K73, K80, K91, or were closed or historical.

## Open (18)

| # | Issue | Status |
|---|---|---|
| [K271](#k271) | CAPRI's BULF and HEIF rows are herds in stock, not the sums of their split activities' levels (Spain's ES42 bulls 27.4 against BULL + BULH 138.3; their HERD is the members' sum, their LEVL ~0.77 and ~0.91 x HERD); the model's animals are CAPRI's stall places (K180), while the trajectories' factors were levels (the heifers' a herd-type row plus a level): level and herd growth differ by more than 1% in 50-84% of the regions for every animal whose days change | the herd factor (sum LEVL x DAYS, CAPRI's days of the simulation start) built behind the trajectory builders' --herd-days (8 December 2026, the project lead's "ok proceed"); the default after the 2030 tables that divide by the herd's growth are rebuilt on CAPRI's material outside the repository (ration factors per head, young animals, manure members, options' member tables); the CAPREG step that makes the rows herd-type not found |
| [K266](#k266) | Supply point elasticities outside the agreed 1% of CAPRI's after K265 (Portugal, Austria, Malta): the crops' gaps came from the experiment's form (DEP-65), the young animals' from their value in the supply models (K267) | narrowed (10 December 2026): job t's 35 member states (99de0014) 98.2% of own-price pairs within 1%; 17 outside: Turkey 5 (fixed since by K274), the Netherlands 4 (closed by K276's fix: NL 25 of 25 within 1%), Montenegro 5, Germany 3, not yet traced |
| [K253](#k253) | Files of the base year's folder built from CAPRI's 2030 run: 66 of 77 traced hold its numbers (the market's terms at CAPRI's 2030 calibration point, the mitigation options' and the N cascade's terms, NH3 factors, N deposition, histosols), not named with the year | the base year's counterparts built for every file of the classification, 5 December 2026 (fert_side_effects.csv of no year after K261; five files of DEP-8 found and declared): the options, the N cascade, the leaching, the histosols and the market's LUC by year (CAPREG's 2017 data where the input is data, the 2030 calibration's terms where CAPRI's base-year calibration is in no file in hand, choice (b) by analogy; DEP-30's rule for costsaving0; the market LUC with K252's one-year step); earlier the market's terms, the NH3 factors, the N deposition, the input costs |
| [K13](#k13) | Farm-to-Fork milk price | narrowed (4 December 2026): on CAPRI star 3.0's own Green Deal step within 0.4 points (ckpt13); the gap to JRC121368 is another CAPRI version's |
| [K79](#k79) | Member-state production that keeps moving between iterations | open (a comparison only): RO000000's soya in the carbon tax, a damped oscillation CAPRI's stop rule ends at iteration 12 (1.6%); its supply elasticity is CAPRI's (7.64 against CAPRI's 8.28, 3 December 2026), so CAPRI's behaviour; waiting for CAPRI's own tax run to compare |
| [K92](#k92) | Farm-to-Fork changes furthest from JRC121368, besides the milk price | narrowed (4 December 2026): on CAPRI star 3.0's own Green Deal step the prices and herds within 0.7 points (ckpt13); the gap to JRC121368 is another CAPRI version's |
| [K128](#k128) | Farm-to-Fork's meat prices against JRC121368: beef +29.5% against +24.0%, poultry +20.4% against +18.0%, pork +20.5% against +43.0%, with EU production close to CAPRI's | narrowed (4 December 2026): beef, pork, poultry prices within 0.3 points of CAPRI star 3.0's own Green Deal step (ckpt13); the gap to JRC121368 is another CAPRI version's |
| [K140](#k140) | The rural development port: 286 of 20,098 effective RD premiums differed from CAPRI's 2030 reference (Praha's rates, Ile-de-France's inherited LFA cut, Sweden's technology-differentiated extensification measure) | open (13 November 2026); in the model's 2030 premiums since 13 November 2026; Ile-de-France's cut fixed 28 November 2026 (prmcut.gms's cut of a region without a ceiling above EPS); Sweden's technology shares in the scenario's cut ported 3 December 2026 (its base gap stays); Praha open |
| [K142](#k142) | The BPS key (the MTR port): Croatia's key not found in CAPRI's chain (a uniform IUV used); sim_ini's NA sheep rates of 2002 taken as absent; France's Corsica 5% below CAPRI's 2030 BPS rate | open (13 November 2026) |
| [K147](#k147) | The market solve's convergence test does not control a lag: the non-EU land and feed energy blocks read the previous evaluation's raw milk prices, so the balances re-evaluate above market.tol (1.3e-7 on the base market) | open: accepted; measured 5 December 2026: the lag now 1.3e-9 at the base, below market.tol; the market system (market.solver "chain") has none (its hand-off through the fixed point's evaluation 1.25e-7 at the base, not traced) |
| [K206](#k206) | The ported baseline feed calibration ends at a slightly worse local optimum than CAPRI's in five countries (PT, TUR, BG, ES, CZ); every coefficient within 1% of CAPRI's | narrowed (10 December 2026): with the warm re-solves BG 99.5% of cells within 1e-4 of CAPRI's (82.7%), PT 80.7% (68.5%), ES 93.9% (90.5%); CZ 95.0%, TUR 75.8% unchanged; all within 1% |
| [K219](#k219) | The Green Deal's regional crop mix against CAPRI's own run: 10 of 215 EU regions more than 10% of their crop area away (Finland's fallow and set-aside, the grassland splits in EL, IT, AT; AT340000's land supply), median 2.6%; on ckpt9 (e718437) 8 of 215, median 2.04% (FI180000, FI190000, FI1A0000 below 10%) | narrowed (10 December 2026, ckpt20): median 0.67% (ckpt9 2.04%), 5 regions above 10% (8): the grassland splits of AT330000, AT340000, EL430000, EL410000 and EL210000's arable land; Finland below 5% |
| [K231](#k231) | The market's fixed point stops at the battery's milk -90% shock: the quotas' inner Newton (_bilateral_inner_trq) raises numpy's LinAlgError (the least-squares fallback's SVD did not converge) | 5 December 2026, the market system along the shock: solved to -15% with plausible dairy prices; -20% a perverse branch of the dairy blocks at the floor (Norway's cheese x17.8) on the size continuation's path; not a solver failure (the shock cuts every supply-model region's raw milk); the battery's milk shock at -10%/-15% (the project lead, 21:16); CAPRI's market pre-steps ported (market.prestep, 6 December): from the base the system solves to -40% on one smooth branch (the -20% perverse point a second solution, the size continuation's); -50% and beyond unsolved |
| [K233](#k233) | The fertiliser options' 2030 baseline shares in CAPRI's form against CAPRI's own reference: PT30's inhibitor on mineral N stays at 0 (CAPRI's at its bound, 0.588), NL41's inhibitor on manure at 0 (0.107), ES13's moves to 0.027 (0); timing on manure above CAPRI's in BG02, ES12, RO01 | open (30 November 2026) |
| [K235](#k235) | The tillage options (and DEP-8's ini-run options) calibrated with the model's own marginal value at the initial share: CAPRI's ini-run numbers (costsaving0) to be ported | open: the tillage options in CAPRI's form by default (30 November 2026); the ammonia options in CAPRI's form with the model's own marginal; the buffer strips and landscape features in CAPRI's form (2 December 2026); the winter cover in CAPRI's form as supply.catc_option_cal "capri" (5 December 2026; CAPRI's IniShare max(SAPM, EFA) and ini-run costsaving0; "model" the default until the project lead decides); left: CAPRI's numbers for the ammonia options, RedFert |
| [K236](#k236) | The legume share and the urea substitution at the 2030 baseline in CAPRI's form: the legume share at 0 in PT300000 (CAPRI's ini run 1); the urea substitution not comparable with CAPRI's ini run (its costs set to 1e-10 there, ammo_tech.gms l. 2825-2832) | open (30 November 2026) |
| [K242](#k242) | The farms' profit per product of the non-EU market regions (ProfitAgr per netput, DEP-43's attribution): CAPRI's 2030 reference run reproduced in all 45 regions (1,582 cells within 4.6e-6), its Green Deal step not (median 0.27%, up to 8.7%; the land rows exact); Switzerland's raw milk 2.1% | open: needs the step's own report data (toWelfare.gdx, CAPRI's scratch folder); the model's total ProfitAgr unchanged |
| [K247](#k247) | CAPRI's milk feeds FMIL have a gross energy of 0.0007-4.31 Mcal per kg DM by member state: under %MLK_DISAGG% YES three of their products (WMIO, WHEP, CASE, the parts of whole milk powder) have no composition and no default product (DEF_PRD), so they count with GE 0 | fix available, CAPRI's form the default (environment.milk_products_ge, register FIX-19): the three products with a default product give FMIL 3.99-5.53 and the calves' enteric CH4 +1-2% (median, up to +27%) on CAPRI's 2030 rations; the default for the project lead to decide (2 December 2026) |

## Resolved (254)

| # | Issue | Status |
|---|---|---|
| [K276](#k276) | NL410000's 2030 baseline was not at CAPRI's calibration point (crops -5 to -15%, animals about +1%; the only region of the 4,355 crop cells): the baseline adopted fertiliser timing on applied manure (0 to 0.899), an option CAPRI's 2030 reference does not have | fixed 10 December 2026 (the project lead's decision, "as CAPRI"): supply.fert_options_without_ghg_abatement "initial", the fertiliser options at their initial share outside %ghgAbatement%; NL410000's crops at CAPRI's 2030 levels, NL's 25 own-price elasticities within 1% |
| [K272](#k272) | The sheep and goats for milk of the member states where CAPRI books no market revenue for them (SHGM without milk: DK, FI, IR, NL, SE, UK) did not respond to the sheep meat price: the market products' price change applied only where MREV > 0, where CAPRI values every output's net put at its price (LINEAR_); the sheep meat's own-price elasticity 0.62-0.96 of CAPRI's (NL 0.332 against 0.535) | fixed 9 December 2026: every one of the six within 0.1% of CAPRI's (NL 0.534), the lambs' cross elasticity too (NL -0.168 against -0.414 before) |
| [K270](#k270) | The trend trajectory captrd_2030 (`--trajectory captrd`, CAPRI's CAPTRD results 1770) had regional factors only where the 2017 value was at least 1 and within [0.2, 5] (projection.captrd_factor_bounds), none for the model's composites and no land types, over the series' single-year 2017 (not CAPRI's 2017 results): 4,003 cells with a level at 2030 took the per-activity median of the EU's regions, the land stayed at 2017 and the crops were rescaled to it | fixed 8 December 2026 (the project lead: "ok proceed", "they have to agree"): from CAPTRD's p_result in the raw set, the 2030 series over CAPTRD's base mean BASM, which is CAPRI's 2017 results (94.5% of the levels, 90.5% of the yields equal to 1e-6; the rest CAPMOD's aggregate rows, K271), so factor x the model's 2017 = the trend's level as CAPRI's simulation year takes it (DATA(Y) = DATA(TRD)); the factor function of CAPRI's 2030 reference (no band, CAPRI's zeros, the composites, the land types from CAPRI's land aggregates); no cell without its factor at 2030 (the projection stops on one, as with the reference); the trend's levels taken as they are (no land rescaling) |
| [K269](#k269) | Stand-ins for missing country or regional values (the project lead, 8 December 2026: "the median fallback is a proxy ... unless capri does the same"): CAPRI has none of them (its prices and costs are its member states' and regions'; a product a member state does not produce has no price) | removed (8 December 2026): the price ratios' EU median, the variable costs' EU mean, Turkey's young-animal median, the grass dry matter median, the 2030 reference trajectory's per-activity median (7 heifer yield cells, 1.026 for CAPRI's 1.0) and the herd table's COWS total at 2017; a cell of CAPRI's reference without its factor stops the projection; the accounts' bought feed already CAPRI's (the EU cereal mix cancels); the trend trajectory's medians: K270 |
| [K268](#k268) | The purchased feed bulk FENE's 2030 price in the rations of Norway, Turkey and the United Kingdom at CAPRI's reported UVAG, where CAPRI's supply models hold its expected unit value UvagE (= the supply balance's dual): the United Kingdom 364.73 against 144.39 EUR per t, Norway 191.48 against 146.71, Turkey 204.31 against 173.06 (register DEP-14's area); every other bulk and member state the same in both | closed (10 December 2026): in job t's full-EU Green Deal run (99de0014, ckpt20: activities 0.2 point and prices 0.3 point from CAPRI's step) |
| [K267](#k267) | The supply models' young animals at CAPRI's reported 2030 unit value (UVAG, its accounts' EAAG / GROF), where CAPRI's supply models value them at its producer price PPRI (the supply balance's dual; Austria's young cows 1418 against 1206 EUR per head, Portugal's 2204 against 2703): the market's young-animal price changes reached them by x % of the wrong value (Austria x 0.85, Portugal x 1.23); the lambs without a 2030 factor (their base year's value) | closed (10 December 2026): job t's full-EU run and measurement (99de0014): the young animals' own-price elasticities 245 of 245 within 1% of CAPRI's |
| [K265](#k265) | The supply models' cereals, pulses and potatoes responded more to their own price than CAPRI's do with the same PMP terms (CAPRI's 2030 p_elasSupp, 35 member states: 71% of 301 arable pairs above +5%; Austria 1.02 at the median, Portugal 1.34, Malta 1.98): the margins valued the whole production where CAPRI's LINEAR_ values SUPBAL_'s net put, production x (1 - p_onFarmShare) | closed (10 December 2026): job t's full-EU measurement (99de0014), 98.2% of the 35 member states' own-price elasticities within 1% of CAPRI's; the rest K266 |
| [K264](#k264) | The market supply Hessian's price experiments let the yields respond to the shocked price (and the area to the yield's extra revenue); CAPRI's hold the yields and add p_yieldElas x netput to the diagonal: Austria's point elasticities of the cereals, oilseeds and potatoes 8-37% above CAPRI's 2030 ones | ported 6 December 2026 (local, market.hessian_yields "capri"): Austria 24 of 28 within 5% (17 before); the six-unit Green Deal pair unchanged (within 9e-4, 21 iterations both); the full EU before dev |
| [K263](#k263) | The PMP recipe's 2030 calibration point was CAPRI's 2030 reference results, not its calibration of the supply models (fodder and young animals' prices not the calibration's); fallow took one technology everywhere | fixed for the data, the young animals, fallow, the arable rent and the energy crops (6 December 2026): 97.8% of CAPRI's 2030 terms within 5% (89.1%), 2040 98.2%, 2050 98.6%, 2017 99.7%; grassland open |
| [K262](#k262) | The PMP recipe (supply.pmp_source "recipe") rebuilt without CAPRI's PELA estimates on 4 December 2026: the builder read none from a missing dump without a word; 872 member-state terms took CAPRI's assumed elasticities | fixed (6 December 2026): PELA read from the raw set (the project lead's upload of dat/estnlp/results.gdx), the recipe's tables back to their values before 4 December (within 5e-15); no model input had changed (the model-form files take the regional units' terms) |
| [K260](#k260) | DEP-51's T1 - T2 switch (supply.greendeal_plap_mix_capri_step) added CAPRI's step's 0.8 x PLAP cost to the mix columns as if CAPRI's calibration had no T1 - T2 plant-protection cost, but CAPRI's calibration (5_aggregates) applies the pesticide aggregates at 1.25 and 0.75 times the mean (techf.gms l. 92-93; its pmppar_21730 p_pestPar), a T1 - T2 cost of 0.5 x Plantp_cost its technology terms absorbed: the model's shift towards T2 25-35% above CAPRI's in the EU since ckpt10 (soft wheat dS -0.223 against -0.167), the N-surplus dual 0.92 of CAPRI's (0.996 at ckpt9) | fixed (local, 5 December 2026): the switch less that cost (plantp_cost_t1_t2_eur_ha of plant_protection_capri_step_2030.csv) |
| [K261](#k261) | The options on applied manure (the inhibitor, fertiliser timing) weighted by CAPRI's 2030 animals where CAPRI's ghgMiti.gms l. 557-565 weights by the base year's: N2OAPP and NOXAPP up to 0.034 off CAPRI's othImpact | fixed (local, 5 December 2026): the base year's weights, CAPRI's othImpact to 1e-15 in all 234 regions |
| [K259](#k259) | The entitlement row (sumEntl_/overShotEntl_) was left out of the model's calibration, its multiplier at the base 0 in every region, where CAPRI's calibration model holds it and its PMP constants carry the multiplier its solve took at the kink (eligible area = limit): its reference reports the cut in 13 regions and part of it in 2 (LV, DK, ES42, ES43, FR21, FR22, FR72, PL11, PL31, PL41, BG01, EL12, HU32, RO05, SE02); in the Green Deal (overshoot, multiplier = cut) the model's crops there lost the cut at the margin, CAPRI's nothing | fixed (local, 5 December 2026): supply.entitlement_cal_dual "capri" keeps the row in the calibration at CAPRI's multiplier (cap14_entitlement_dual_2030.csv, its reference's D_sumEntl); "zero" the former |
| [K258](#k258) | The Green Deal's landscape floor (pol_input/greendeal/landscape.gms: lndscpTarg/10 x p_setAsideTarget x UAAR + SETF) and the fallow's bound under it were sized on the region's land data (land_availability.csv's four land types, projected to 2030) where CAPRI takes its baseline's UAAR (p_baselineDataout): 3-4% lower in BG010000 and AT120000, so the floor bound below CAPRI's in the regions where it binds (the set-aside and idled histosols 38 kha below CAPRI's floors in 59 regions, ckpt15r) | fixed (local, 5 December 2026): the floor's UAAR is the land types without slack at the land market's base (CAPRI's UAAR at the calibration point, within 1e-11 kha in all 236 regions at 2030), else the crops' base areas |
| [K257](#k257) | A region's environmental indicators failed where its reported solve had no cattle member herds (a projected year's first solve, whose split columns wait for its duals): the manure CH4's member factors looked up the animal itself in the members' profile (KeyError 'DCOW'), and the region was left out of the environmental table (IT200000 and ES410000 in one-loop 2030 test runs) | fixed (local, 5 December 2026): the members' factors only where the solution has the members' herds; an animal reported as itself keeps its own factor |
| [K256](#k256) | Three builders did not reproduce their committed files (the builder audit of 4 December 2026): winter_cover_share.csv lacked the 250 NECR rows of build_cover_crops, pmp_capri_2030.csv and pmp_recipe_2030.csv the 119 NECR rows of build_pmp_capri_2030, and the recipe tables recipe_2017/2030_quad_techn differed from build_pmp_recipe's output in 872 cells | fixed (local, 4 December 2026): the five files rebuilt with their builders (the common rows of the PMP tables within 8.8e-11; pmp_recipe_2017.csv unchanged); the effect on the 20-unit Green Deal pair: the Green Deal within 8.5e-7 relative, the baseline within 8.7e-6 but two feed cells (PT180000's poultry FENE 8.8%, AT330000's FROO dual 1.2e-4) |
| [K255](#k255) | The market supply elasticities named 1717 (CAPRI's copy of its last baseline calibration, the 2050 one on the project lead's installation) were read by the 2030 runs, where CAPRI's 2030 simulation reads elas_2_1730 | fixed (local, 4 December 2026): each run reads the elasticities of its year (sim_name): capri_supply_elas_market_<year>.csv, supply_elas_eu_<year>.csv, supply_elas_region_<year>.csv; the 2030 ones built from elas_2_1730defaulta on the raw set, the 2017 ones first byte-identical under the year's name, then (the project lead's choice (b), 22:22) from the 2030 calibration too (K253); the EU medians of 2030 differ from 2017's by 0.23% at the median, 3.3% at most (milk); the effect on the 20-unit Green Deal pair: the Green Deal within 8.5e-7 relative, the baseline within 8.7e-6 but two feed cells (PT180000's poultry FENE 8.8%, AT330000's FROO dual 1.2e-4) |
| [K254](#k254) | The feed rations' share rules weighed the regions' rations by the herds looked up under the model's animal codes in CAPRI's herd table: the heifers, the laying hens and the poultry for fattening counted 0 in the fodder energy shares and the member states' dry matter | fixed (local, 4 December 2026): the herds of the supply base (loaders.load_regional_animal_numbers, through HERD_ALIASES); the effect on the 20-unit Green Deal pair: the Green Deal within 8.5e-7 relative, the baseline within 8.7e-6 but two feed cells (PT180000's poultry FENE 8.8%, AT330000's FROO dual 1.2e-4) |
| [K252](#k252) | A run of the base year's data set (CAPRIModel.run without the projection, 2017) takes 41 inputs of the simulation year (2030): the market's EU split and balances, the fertiliser and NPK blocks, the manure pool, the catch-crop share, the CAP ceilings and premium splits, most environmental accounts | fixed (local, 4 December 2026): (a) the run's log says so; (c) a base-year run at projection.sim_year 2017 takes the base year's own 41 inputs (CAPRI's ex-post mode), checked before the run; the default stays 2030, whose six-unit Green Deal pair is unchanged at rtol 0; K253 still open |
| [K29](#k29) | NL11 and NL13 meet the tiered N target only at corner solutions (Farm-to-Fork) | closed (4 December 2026): CAPRI's own mechanism on star 3.0 (NL11, NL13 set-aside as CAPRI's Green Deal step, ckpt12) |
| [K66](#k66) | Farmland expands under the per-hectare N target more than in CAPRI | closed (4 December 2026): EU UAA +1.2% against CAPRI's +1.26% in its star 3.0 Green Deal step (ckpt12) |
| [K78](#k78) | Histosol fallowing under Farm-to-Fork far above JRC121368's figure | closed (4 December 2026): histosols idled 1,849 against CAPRI's 1,819 thousand ha in its star 3.0 Green Deal step (ckpt12) |
| [K189](#k189) | The equation refactor's findings for the main line: CAPRI rows of the Green Deal step not in the model (rice CH4, NOx, the LULUCF block, the histosols' CO2 and CH4) and about 25 porting differences; sorted 20 November 2026: most are in the accounts only or have no effect in the step; ARTIF held fixed had one (small for the EU, a few thousand ha in some Spanish and French units) | closed 3 December 2026: every porting difference checked item by item (the knowledge base's plans/k189/K189_AUDIT_2026-12-03.md), done, equivalent or without effect; fixed that day: N2OREGIO's residue use, the catch crops' BioFix in the input shares, the idled histosols' liming, NO3RUN_ as CAPRI's row and CAPRI's v_NO3Emis in the accounts, the manure losses of the baseline and a scenario as CAPRI's (environment.manure_loss_base); before: ARTIF, the milk for feeding and the yield factors of the crops' N and P terms ported 20 November 2026 (as CAPRI's); the animals' per-head terms ported 21 November 2026 (the members' INPO difference under the Green Deal's input change); fertned's two items left closed 23 November 2026 (the price-driven O_HP needs no port; the residues' variant factor at the moved MANN ported); the LULUCF block's inputs, per-hectare coefficients and supply-model rows ported 28 November 2026 (calc_lulucf_carbon.gms checked against the market regions' values in sim_ini_21730; the rows and the report call at CAPRI's 2030 reference against its reported items: the report's within 1e-12); in the run's results since 28 November 2026 (block lulucf), without CARBERO_; CAPRI's carbon balance and CO2SEQ (reports/calc_cbalance.gms) ported 28 November 2026, at CAPRI's 2030 reference every regional unit's items within 2.4e-13, in the run's results the same day (block carbon; lulucf's CO2SEQ); the histosols' CO2 and CH4 in the accounts with the LULUCF block; the land-use change estimation in the regional NLP under a GLUC price 29 November 2026 (K223); rice CH4 (GWPCH4RIC_) and NOx (NOXMAN_, NOXAPP_, NOXGRA_, NOXTOT_, the mineral N's as CAPRI's NOXSYN) in the accounts 29 November 2026; CARBERO_ unused by CAPRI's runs. Left (2 December 2026): the differences sorted as in the accounts only or without effect in the step (the section's list); those with an effect are ported (ARTIF and e_artoBal 20 November, the milk for feeding, the yield factors), the GWP rows under a tax by DEP-11 |
| [K198](#k198) | The assignments refactor's findings for the main line (its inventory of the CAPRI statements the model ports or cites, blocks A0-A6): porting differences in the market supply Hessian, the price transmission, the stop rule, the welfare, the premiums, the Green Deal's regional rules and the accounts, sorted by where they act, not measured; A0's 14 wrong line citations corrected; from the phase's runs, a measured and a cached Hessian moving a run's last digits (1e-5 after the scenario; diagnosed and fixed: the manure value left by the last shock), the thread oversubscription (fixed) and the Hessian step's log (done) | closed 3 December 2026: every item ported or checked; the last, CAPRI's abort on a positive own effect of the feed bulks' netput elasticities (calibrate_supply.gms), has no counterpart (the model's feed columns are the feed products, measured as their own price effects), not ported; before: open (2 December 2026: one item left, CAPRI's check of the feed bulks' own effects, no counterpart to port as it is) |
| [K230](#k230) | CAPRI's per-loop fixings of its supply regions' small production cells (simu_calibration_to_supply.gms l. 356-357, 374-379, 403-410) are not in the model: they need DATA(RMSSUP, "Prod", XX, "TRD"), which none of the CAPRI material at hand carries | fixed 3 December 2026: CAPRI's DATA(RMSSUP, "Prod", XX, "TRD") found in its Green Deal step's market data (p_dataCopy of chk_market_data_greendeal_greendeal_scenarios), the rules ported under market.capri_small_cells; before: open (30 November 2026): waiting for CAPRI's production at the trend |
| [K241](#k241) | The standalone inner fertiliser model's need weights (InnerFertDist.base_need_weight) take each crop group's need as its prior per ha x the group's area: wrong for a group whose composition moves (OAFC with the fallow); CAPRI's NUTNED_ sums the group's crops' own needs | fixed 3 December 2026: the group need from each crop's own need (InnerFertDist.crop_need_weight); before: open, no effect in the 2030 runs (the regional NLP and the accounts take each crop's own need); a trap for standalone checks |
| [K211](#k211) | The model had no straw balance: CAPRI's is slack at its 2030 reference but binds in about 25 regions of its Green Deal step (PSHW(STRA) up to 38.6 EUR per t) | fixed 3 December 2026: CAPRI's balance in the 2030 runs (supply.straw_balance), the straw at its dual in the rations and the income; at CAPRI's Green Deal prices the dual within 10% of CAPRI's in IR020000, FR630000, ES130000 |
| [K251](#k251) | The manure trade column of a direction a region does not trade at CAPRI's calibration point carried CAPRI's reduced cost MAX(10, P - v) - (P - v) as its cost, and the regional NLP's rows add the manure value v again: the first t of exports cost the dual twice (DE210000 933 against CAPRI's 470 EUR per t in the model's money; ES410000 opened at a fall of its value of 604 against CAPRI's 307) | fixed 3 December 2026: the column carries CAPRI's constant less the pool price at calibration (MAX(10, P - v) - P), its reduced cost at calibration CAPRI's; Green Deal runs pending (cloud) |
| [K250](#k250) | The regions' manure value (CAPRI's PSHW, ManureNPK_.M), the pool market's calibration point, was the dual of the fertilisation block's EXCR pool row alone: it missed the N-surplus rows (the trade columns enter them directly) and NUTNED_'s rows through the endogenous availability factor (DE210000 at the 2030 base 577 against CAPRI's 463; in the Green Deal +174 in DK000000 where CAPRI's is negative), so the pool market with CAPRI's trade constants stalled (ckpt11_gd_mconst: 99 loops, 7.3 points from CAPRI) | fixed 3 December 2026: the export column's first-order value but its own cost (CAPRI's identity P - cs0 - cs1 e + rc); with CAPRI's constants the pool test is CAPRI's stop rule; runs pending (cloud) |
| [K249](#k249) | The Space's Green Deal N balance summed every unit but Norway's into its EU27 row (the UK, Turkey and the Western Balkans against CAPRI's EU27yr19: MINFER -26.4% against -33.9%) and compared the manure kept on the region's land (n_organic_input) with CAPRI's EXCRET | fixed 2 December 2026: the EU's units only; the accounts report EXCRET and MTRADE (n_manure_excretion, n_manure_net_export); on ckpt10 EU27 MINFER -34.4 / -33.9%, EXCRET -11.9 / -12.2%, SURTOT -28.8 / -28.6% |
| [K248](#k248) | The manure pool market left out CAPRI's calibration wedges v_mPoolPriceCal (e_mPoolBenefits' fixed term), so the links' cost against the pools' prices was not shifted (IT to FR 1,262 instead of 414 EUR per t of N, BL, DE, NL to FR not 0) and the calibration's flows could not shrink: in the Green Deal France's net manure imports +9.3 kt N against CAPRI's +62.7, Italy's net exports +55.6 against +73.8, France's herds 1.7-3.8 points above CAPRI's, Italy's below | closed (10 December 2026): on ckpt20 the regions' manure trade changes correlate with CAPRI's at 0.995 (211 regions); France's net imports +62.97 kt N against CAPRI's +62.68, Italy's net exports +77.0 against +73.9 |
| [K246](#k246) | The cattle's 2030 manure CH4 per head from the ported feed chain's start (the default ration source) 0.960-1.001 of CAPRI's solved reference at the 2030 base, one value per region for all its cattle (FR520000 0.960, IR010000 0.975); the reference's factors give CAPRI's totals exactly | closed (10 December 2026): in every full-EU run since; IR010000 1.009 of CAPRI's at the median (within 1%) not traced |
| [K245](#k245) | The cattle's enteric CH4 took the model's own gross energy table, not CAPRI's p_emisFeed: on CAPRI's own 2030 rations the calves' CH4ENT +2 to +7% (+17 to +33% in NL220000) | fixed 2 December 2026 (options-per-member, local): CAPRI's own 2030 GE per region, activity and feed for 2030 runs (enteric_feed_factors_2030.csv), the base year's table kept; the six-region 2030 base's CH4ENT within 6e-6 of CAPRI's in all 66 cattle activity cells (0.974-1.325 before); CAPRI's FMIL value a question for its team |
| [K244](#k244) | The 2030 per-head factors of the bulls' and heifers' rations were per animal produced while their heads are stall places (the 2030 feed totals 0.971-1.019 of CAPRI's for BULF, 0.983-1.019 for HFRS); the members' option tables converted CAPRI's per-level numbers with CAPREG's 2017 herd per level | fixed 2 December 2026 (options-per-member, local): the factors per model head (CAPRI's total growth over the model's herd growth) and the members' 2030 heads per CAPRI level; the six-region 2030 base's feed totals CAPRI's within 5e-4 for every animal (3e-6 for the cattle), the options' value per head CAPRI's costsaving0 within 1.1% (10% before) |
| [K243](#k243) | The feed rations' energy and protein values (the shadow prices that calibrate each feed's PMP constant) were the model's non-negative least squares fit, not CAPRI's calibration duals: the dairy cows' energy 0.23-0.97 and protein 1.02-1.74 times CAPRI's (DCOL, six regions) | fixed 2 December 2026 (options-per-member, local): CAPRI's rule (supply/prep_cal.gms l. 195-243: the two free feeds FCER and FPRO priced at cost), within 4.2e-5 of CAPRI's 2030 duals in all 2,723 rations; results unchanged (the simulation absorbs the split), the animal options' values now CAPRI's within 10% |
| [K196](#k196) | The Green Deal's N-surplus dual against CAPRI's (CAPRI's recovered from its own results): below it until 28-30 November (0.951 at ddcad70's full EU, 0.969 at CAPRI's prices); on the full-EU checkpoints 1.012 (ckpt8, f330abd) and 0.996 (ckpt9, e718437) at the median over 214 units, interquartile range 0.951-1.039 | resolved (2 December 2026, measured on ckpt8 and ckpt9; the work since 28 November, not attributed item by item); reopened 5 December 2026: 0.917 at ckpt10 and 0.922 at ckpt15r (median), the technology shift since DEP-51's switches, K260 |
| [K240](#k240) | An IPOPT library with OpenMP (supply.nlp_ipopt_library) left the starting process on one thread in its first regional pass and in the market's solves: the library was loaded after the thread check | fixed 1 December 2026 (options-per-member, local): the regional pass loads it first; the market's solves set the threads by the configured workers (ipopt_library.for_market) |
| [K239](#k239) | The 2030 projection counted the year's young animals sold twice: the young-animal tables' change (c x v0 x f - c0 x v0) in the output value per head, then the yield factor on the whole of it (DK000000's calves' young bulls and heifers 11.9% above CAPRI's 2030 value, their TOOU +7.8%) | fixed 1 December 2026 (options-per-member 2a7686c, local): the yield factor scales the output value and revenue per head less the young animals sold, (v - y) F + y |
| [K238](#k238) | Register FIX-2 was a misreading: LEACHN_'s v_ammoAppLeaAgg stands inside the manure bracket (- v_nmanInputSh x (... + agg)), so CAPRI's code raises leaching with low-emission application as its data say; the model's "capri" form was not CAPRI's and its default took the effect unweighted | fixed 30 November 2026 (options-per-member, local): CAPRI's form the default; baseline identical, the carbon tax's leaching share -1.5% in DE110000 |
| [K237](#k237) | The carbon-tax checkpoint (ckpt6) ran out of memory: GWPN2OLEA_'s products of sums gave the regional NLP a dense Hessian (DE210000: 31,669 nonzeros, 896,003 instructions against 7,491 and 131,657 without the row) | fixed 30 November 2026 (options-per-member, local): the row's sums and the leaching share as auxiliary variables (7,592 and 140,141), the same solution |
| [K234](#k234) | The legume share's p_fertCostGains against CAPRI's 2030 reference: UKN00000 +22.6 %, FI130000 and FI200000 +0.5 % | fixed 30 November 2026 (options-per-member, local): the regions' own FLEG share, 0 where CAPRI's DATA has none; 185 of 185 regions within 1e-8 |
| [K232](#k232) | The accounts' leaching share took the balance's manure applied without the N the manure options keep, and the record of the kept N after the solve the cascade without the options on applied manure and the buffer strips: DK's leaching share 3% below the NLP's row at EUR 50 with timing on manure adopted | fixed 30 November 2026 (dep11-rows, local) |
| [K229](#k229) | The fertiliser options' EmiCalmin took CAPRI's literature effects, not its othImpact with the option's N saving taken out (NL410000's inhibitor 0.0049 against CAPRI's 0.0020) | fixed 30 November 2026 (dep11-rows, local) |
| [K228](#k228) | CAPRI's fertiliser timing on applied manure (FERTTIME, target N2OMAN) was not in the model, the option that moves most in CAPRI's 2030 reference (13 EU regions, NL410000 0.89 at its bound) | fixed 30 November 2026 (dep11-rows, local): supply.fert_timing_manure; run pending |
| [K227](#k227) | CAPRI's bounds on the Armington prices (set_start_val.gms, widen_bounds.gms) read another commodity's calibration price: the lifted system's PA block is in the bilateral systems' order, the bounds took the layout's | fixed 30 November 2026 (market-capri-bounds-state, local) |
| [K226](#k226) | The accounts' housing runoff N2O was CAPRI's 2017 result, not the solution's loss cascade | fixed 30 November 2026 (dep11-rows) |
| [K225](#k225) | The cattle split columns were free variables in the calibration's least-squares fit wherever an animal had no member rations (every unit in the form without the members' rations; Finland's calves in the default), so they set the fodders' multipliers at the base (DE110000 grass 12.6 EUR/t against its base value 11.2; FI180000 5.62 against 3.59) | resolved 29 November 2026: calibrated as CAPRI's member activities in both forms; the base fodder duals at their base values, the base activities unchanged (1e-6) |
| [K224](#k224) | NECR's income carried no input cost: CAPRI's 2030 reference charges its fertilisers' need (TOIN = FERT, Denmark 74.69 EUR per ha in 2030 money; the EU's 14.5 EUR million in 2017 money) | resolved 29 November 2026: crop_toin_y gives a crop without base-year data CAPRI's TOIN at "Y", its NPK need's value; CAPRI's TOIN in all 119 units with NECR within 1e-3 EUR per ha |
| [K223](#k223) | The EU's land-use change estimation solved the unweighted posterior, not CAPRI's first-order system (its prior, CAPRI's 2030 solution, equivalent in results but for 84 tiny spike transitions) | resolved 29 November 2026: CAPRI's e_FocLUC system with CAPRI's simulation priors (prep_sim_luc.gms; tools/build/build_luc_priors_2030.py from the raw set); CAPRI's 2030 transitions reproduced in all 250 units within 3.6e-10 |
| [K138](#k138) | CAPRI's new energy crops (NECR, 251 kha of the EU's 2030 crop area) are not a model activity | resolved 27 November 2026: NECR a fixed model crop (7ca9288); its 2030 premium K216 |
| [K222](#k222) | The market's land-use-change Newton (luc_market) stalled on its objective's round-off in some regions, its transitions left within the acceptance tolerance (up to 5e-4 thousand ha) | resolved 29 November 2026: the full step where the objective's decrease is below its round-off and the step lowers the balances' residual (capri_mod/market/luc.py solve_region); without a price 1,300 of 8,092 transitions at four price sets moved by at most 4e-7 of themselves, the rents and land unchanged |
| [K220](#k220) | The pesticide module skipped grain maize, wine and CAPRI's single-technology crops (FLOW, NURS, OCRO, OIND, OOIL, GRAE, GRAI) | resolved 29 November 2026: the data's CAPRI codes taken as the model's, the mean technology T in the spec, PLAP out of every crop's income under the module |
| [K221](#k221) | With biochar on, the scenario's carbon balance failed silently (KeyError 'region') and GLUC lost its CO2SEQ | resolved 29 November 2026: the two shapes of biochar_option.csv cached under their own keys; the accounts' warnings name the failing line and the run tool shows them |
| [K127](#k127) | Under CAPRI's market calibration an emission tax left N manure trade at zero in a four-unit Belgian run where the former form traded 360 t | resolved 28 November 2026: bisected to K164's two directions of trade per region (29ce061); with the market supply function on the trade was zero before it, 802 t at it, 911 t at 10d3870; the test's xfail removed |
| [K129](#k129) | BG020000 under the Green Deal: the coupled iteration settled on one of two branches of the region's response (maize 169 or 16 thousand ha between two runs) | resolved 28 November 2026: at ddcad70's full-EU Green Deal the region is on CAPRI's branch (fallow 14.3 -> 60.6 kha, CAPRI 61.6; crop-mix gap 3.0% of its area, median 2.6%); the regions farthest from CAPRI's are K219 |
| [K93](#k93) | CAPRI mitigation options not built; documents disagree on which are in | resolved 28 November 2026: tillage, the urea substitution and the legume share built (21 November 2026); the buffer strips, the landscape features for biodiversity, rotational grazing and biochar built behind CAPRI's switches (ghgTechBuff, ghgTechBiod, ghgTechGraz, ghgTechBioChar), off as in the Green Deal group (28 November 2026, register DEP-8); none needed for Farm-to-Fork and the Green Deal |
| [K217](#k217) | histosol.csv's organic-soil shares of Albania (0.00049) and Bosnia and Herzegovina (0.00143) were not those of CAPMOD's run (0.0006 for both, p_peatsh_def / 100): the builder used FAO's peat share, which CAPMOD's supply call does not have (calc_lulucf_carbon.gms kills p_peatsh after the market's call) | fixed (28 November 2026): the builder follows CAPMOD's sequence; all 250 units equal CAPMOD's |
| [K218](#k218) | The fertiliser priors' slack in CAPRI's Green Deal group (v_fertDistPartialSlack) 1000 times CAPRI's size: the settings read CAPRI's 5e-3 and 0.1 as 1000 t, where priMode and v_fertDist are in t; behind DEP-10 items 3 and 11 (ES51's widened duals, IT31's exempted sugar-beet cap) | fixed (28 November 2026): CAPRI's 0.005 and 0.1 t; the ES51 + IT31 pair needs no relaxation |
| [K216](#k216) | NECR had no 2030 premium: CAPRI's 2030 reference pays it in 119 units (51.7 EUR million in 2017 money), the model's 2030 premiums took the columns of the 2017 table, which has no NECR | fixed (28 November 2026): NECR's column at 2030, CAPRI's values; its scheme shares |
| [K215](#k215) | The 2017 young-animal tables' base net exports counted the suckler cows' and the heifers' heads as 0 (the herd table read by the model's names where it holds CAPRI's) | fixed (28 November 2026): read by the herd table's columns; no model code reads the field |
| [K214](#k214) | The builders' EU-wide fallbacks (medians, averages) were taken over the units of the setting run.supply_countries_outside_eu, so the default's 250 units of 24 November 2026 would have moved them on a rebuild while the data files kept those of the 221 units (CAPRI's reference trajectory: 136 of 143 EU growth factors) | fixed (27 November 2026): a fixed list, the EU's units and Norway's |
| [K213](#k213) | The fodder activities' income was above CAPRI's at the 2030 reference (mini-EU baseline: 1,684 EUR million, 4.4% of the income): the margin carries the fodder crops' output at the base year's price, CAPRI's simulations at PSHW x (1 - p_onFarmShare) | fixed (26 November 2026): the output at CAPRI's UVAG(FODDO), FODDMARKUP 0 as CAPRI's runs (the markups a question for Bonn); the 20 units' MGVA 38,386 against CAPRI's 38,358 |
| [K212](#k212) | The crops' residue nutrients (MANN, MANP, MANK) were not in their output value: CAPRI's crop TOOU values them at UVAG (its secondary revenue SREV, first read as the straw's) | fixed (26 November 2026): the residues at the solve's yields at the member state's unit value in the crops' TOOU, as CAPRI |
| [K210](#k210) | Croatia's and Sweden's animals and Greece's sheep and goats for fattening had no 2030 premium: CAPRI's 2017 data pay them none, and the model's 2030 animal premiums were the 2017 ones x CAPRI's 2030/2017 ratio | fixed (26 November 2026): CAPRI's 2030 premium per model head where the 2017 coefficient is empty |
| [K209](#k209) | The Green Deal's yield changes (the pesticide loss, the organic yield gap) entered the crops' margins at the data's producer price, the rest of the revenue at the solve's price | fixed (26 November 2026): at the solve's price, as CAPRI |
| [K207](#k207) | CAPRI's other animals (OANI) had no level in the model, so their income was missing (1,305 of the 1,704 EUR million by which the mini-EU baseline's income was below CAPRI's) | fixed (26 November 2026): OANI at CAPRI's level, as CAPRI (the straw: K211; the crops' residue nutrients: K212) |
| [K208](#k208) | The income at the solution took the regional model's net revenues after the solve had restored them to their state before it: the solve's prices and its changes of the margins were missing from a scenario's income | fixed (26 November 2026, before income I1 reached dev): the solve's own net revenues (res.nr_solve) |
| [K47](#k47) | The cattle chain's equilibrium is sensitive to changes outside it | closed (17 November 2026): CAPRI's stop rule settles it (young-animal imbalance 0.0004); a 1e-05 price change leaves the beef price unchanged |
| [K65](#k65) | Cattle member splits and per-sex young-animal markets do not converge yet | fixed (17 November 2026): they converge on the full EU (14 iterations) and are on by default |
| [K120](#k120) | CAPRI's market calibration ("capri"): the market supply Hessian measured after the first supply solve had lost most of its response; the baseline calibration's stall rule stopped it uncorrected | fixed: 20 and 37 units, full EU Farm-to-Fork and Green Deal (7 November 2026); open with CAPRI's market calibration: the baseline calibration's first-round drift (9 November 2026: not the ecological set-aside row; the baseline's prices move up to 1.3% from CAPRI's calibration point; at the baseline's end the crop levels are within a median 0.22% of CAPRI's 2030 levels, 7 region pairs above 5%; 9 November 2026, night: most of the remaining gap was the projection rescaling CAPRI's own 2030 levels to the 2017 crop-to-land ratio, fixed) |
| [K121](#k121) | CAPRI's split activities, other fodder: split into CAPRI's OFAR and ROOF; the fodder roots' feed (FROO) tied to their land for the first time | done on mini-EU (7 November 2026); the full runs and the suite to come |
| [K122](#k122) | CAPRI's split activities, set-aside: split into CAPRI's VSET and FALL; the winter-cover option's potential counted set-aside CAPRI fills | done on mini-EU (7 November 2026); the full runs and the suite to come |
| [K123](#k123) | CAPRI's split activities, grassland: split into CAPRI's GRAE and GRAI, the split column z and its late calibration removed; fodder roots' 2030 fodder trajectory was missing since 1a | done (8 November 2026): suite, mini-EU, full-EU Farm-to-Fork and Green Deal |
| [K124](#k124) | CAPRI's two crop technologies T1 and T2 as one mix column per crop; five approximations registered | done (8 November 2026): mini-EU, full-EU Farm-to-Fork and Green Deal; CAPRI's setting the default |
| [K125](#k125) | CAPRI's market calibration, the model's only form: the "supply" form and its setting removed; ten tests written for the old form adapted | done (9 November 2026); the scenario-shifter layer (MARKET_DEMAND_CALIBRATION.md step 5) still to build |
| [K126](#k126) | The CasADi trade system left out the quota price offsets of a commodity with global quotas only (casein), in the optional exact-Jacobian and Newton-Krylov solves | fixed (9 November 2026); the default solve unaffected |
| [K130](#k130) | Catch crops' cost per ha is CAPRI's reported TOIN of CATC, not its cost coefficients; where CAPRI's Green Deal baseline has no catch crops (160 of 250 units), the calibration run's TOIN | closed (17 November 2026): the cost is CAPRI's rule (define_greening_limits.gms), the same numbers to 1e-14 |
| [K131](#k131) | Given CAPRI's own Green Deal supply, the market's EU prices follow CAPRI's within 0.3 points on average, but the dairy protein products rise 2-5 points more and butter 1 point less | closed (16 November 2026): an error of the check (FMIL bulk not passed); with it every dairy price within 0.35 points |
| [K139](#k139) | PL340000 converts all its forest to farmland in the Green Deal 2030 run (crop area +45% against CAPRI's -2%) | fixed by K156 (closed 16 November 2026) |
| [K143](#k143) | A regional premium factor on animals compounded at every solve (livestock_premium_coef not restored) | fixed (13 November 2026) |
| [K144](#k144) | CAPRI bug: Norway's output payments (DPNOR6, DPNOR7) pay nothing in the simulation year (policy.gms l. 97 reads the yields at the year's column) | closed (13 November 2026): a CAPRI bug, kept as CAPRI computes it |
| [K145](#k145) | The 2030 premium of wine (WINE) was never set from CAPRI's 2030 TWIN: the model kept the 2017 premium in 2030 | fixed (13 November 2026) |
| [K146](#k146) | Switzerland's market supply responded to its market prices as if its producer prices carried no support per tonne (CAPRI's PPri_ adds PSEd): its price terms too large by PPRI0 / (PPRI0 - PSEd), soya 1.83 times | fixed (13 November 2026) |
| [K148](#k148) | The young-animal markets and the member states' raw milk were cleared in at most 4 alternating rounds inside each market evaluation (CAPRI: one system): up to 8.0e-7 of net supply left | fixed (14 November 2026) |
| [K149](#k149) | Norway's raw milk row took the young-animal prices of a clearing without the milk price change, its other rows those of a second clearing with it (CAPRI: one set) | fixed (14 November 2026) |
| [K150](#k150) | The non-EU regions' raw milk at the market's base is FAO_agg's production, not CAPRI's market data (milk delivered to the dairies): Turkey 20,173 kt against CAPRI's 13,145 | fixed (14 November 2026), validated (15 November 2026, the full Green Deal pair) |
| [K151](#k151) | Test A showed EU cheese and casein production and use 407 kt (EU West cheese) below CAPRI's: a reporting difference, not a gap (the dairy blocks report the market supply net of their processing, ProcNQ_, and the use without it; CAPRI reports gross output and processing as a use) | resolved: not a gap (14 November 2026) |
| [K152](#k152) | The animals' ammonia options were choices of the regional model under an N incentive; CAPRI's capmod runs hold them at IniShare (ghgTechAmmEndog 0) | fixed (14 November 2026), validated (15 November 2026, the full Green Deal pair) |
| [K153](#k153) | NUTNED_'s mineral N efficiency fixed at the base; in CAPRI the mineral N's loss share is a variable that the nitrification inhibitor and winter cover move (Bulgaria's and Romania's Green Deal collapse, K129) | fixed (14 November 2026), validated (15 November 2026, the full Green Deal pair) |
| [K154](#k154) | The 2030 base mineral N per crop was CAPRI's 2017 NMIN on the 2030 levels (Romania 32% below CAPRI's 2030 reference, France 24% above) | fixed (14 November 2026), validated (15 November 2026, the full Green Deal pair) |
| [K155](#k155) | The crops' technology mix columns could not move to CAPRI's low-yield technology T2: the regional NLP's default lower bound 0 held z >= 0 | fixed (15 November 2026), validated (15 November 2026, the full Green Deal pair) |
| [K156](#k156) | CAPRI's bounds on forest and other land (prep_sim_luc.gms, Trustee_land) were missing: under the Green Deal's landscape floor the EU lost 5.4 Mha of forest (CAPRI 1.1 Mha, no region below 0.99 x base), loosening the surplus target per hectare | fixed (15 November 2026) |
| [K157](#k157) | CAPRI's permanent-grassland rule counts the idled histosol grassland (GRSACT includes IHISGR); the model's counted GRAE + GRAI alone, so the productive grass stayed at its base and the idled area took new land | fixed (15 November 2026) |
| [K158](#k158) | The idled histosol area was bounded by the base land; CAPRI's idleHisto_ takes the current land (GRSLND x landshare(GRAS), CROP), so under the landscape floor new grassland brings idled histosol (Ireland's IR02 turns arable land into grassland) | fixed (15 November 2026), validated (the full Green Deal pair) |
| [K159](#k159) | NL22's Farm-to-Fork solve ends at a non-optimal point in a two-region, one-iteration run since K158 (first the inner fertilisation model's first-order condition at a flow's bound, DEP-49 for it; then the K balance of one crop group at the point IPOPT reaches) | open; not reproduced since 16 November 2026, to confirm in the full Farm-to-Fork run |
| [K160](#k160) | The grassland need lacked CAPRI's split SQRT(1 +/- 0.2) between intensive and extensive grassland (NUTNED_) | fixed (16 November 2026); withdrawn 20 November 2026 (K190): the data's need already carried the split, the factor counted it twice |
| [K161](#k161) | The 2030 base value of the fodders was the highest 2017 ration price of the region's animals times the member state's 2030/2017 ratio, not CAPRI's own regional 2030 unit value (UVAG) | fixed (16 November 2026); no effect on quantities |
| [K162](#k162) | The permanent groups' own residues in NUTNED_ were the group's total spread by area (GRAE and GRAI the same per ha), not CAPRI's per-crop DATA(crop, MANN/MANP/MANK) | fixed (16 November 2026) |
| [K163](#k163) | The gross N balance spread each region's crop residues by NCRD (residues and deposition), not CAPRI's per-crop e_CRESID coefficient DATA(crop, MANN), and NUTNED_'s residue pool the same: the same regional totals, another crop mix | fixed (16 November 2026) |
| [K164](#k164) | The regions' manure trade had one change of net trade each way, on one curve: CAPRI's two directions with their own costs (an importer can export once its manure value falls past its calibrated constant), its slopes and the deflator were missing | fixed (17 November 2026) |
| [K165](#k165) | Raw milk cleared in a world pool (one ratio, a world balance, a non-EU use factor bounded to [0.2, 5]) although every region already cleared it in its own dairy block; the pool's ratio reached the EU market supply of other vegetable oils | fixed (17 November 2026) |
| [K166](#k166) | A run with no EU unit (the Norway-only test): the EU dairy block starts off its base, the units outside the run delivering their model base milk against CAPRI's marketed milk (EU -4.6%); full-EU and mini-EU runs within 0.05% | open, low priority |
| [K167](#k167) | The base manure trade moved with the herds and the crop area (exporters kept 1 - export share of each animal's manure, importers received manure per ha of crops): CAPRI's trade is a level of the region | fixed (17 November 2026) |
| [K168](#k168) | Durum wheat took all of the wheat market's relative price change; CAPRI's takes half | fixed (17 November 2026) |
| [K169](#k169) | Outputs' unit values moved by the market's relative price change; CAPRI's by its absolute change (UVAG + PPRI change): soft wheat in Italy and Greece, raw milk, sheep and goat milk, olives, paddy rice | fixed |
| [K170](#k170) | The Green Deal's catch-crop requirement was on UAAR less the crops under winter cover by the filled shares (CAPRI: by the shares as given, in practice the whole UAAR), and the group's fixed winter cover share was not ported: catch crops 1.9 against CAPRI's 4.2 million ha in Spain and Poland | fixed (18 November 2026) |
| [K171](#k171) | The results pages' baseline check compared unlike quantities: market prices with CAPRI's EU27yr19 producer unit value after a median deflator, a 2017-2030 growth over all 250 units, calves and fattened sheep and goats in heads | fixed (18 November 2026) |
| [K172](#k172) | The 2030 base heifers grew as CAPRI's fattening heifers (HEIF) although the model's HFRS holds the replacement heifers too (+4.8% in CAPRI's units, EU); the 2017 bulls in CAPRI's units 10.4% below CAPREG's | heifers fixed (18 November 2026); the 2017 bulls explained (CAPRI's 2017 regional rows do not add up to its national ones; 18 November 2026) |
| [K173](#k173) | The bulls' and heifers' herd PMP terms were converted to model heads with a ratio taken on CAPRI's database activities (BULF; HEIF + HEIR), whose levels are not the sum of the activities carrying the terms: curvature 0.61 and 0.87 of CAPRI's | fixed (18 November 2026) |
| [K174](#k174) | The entitlement cut (K136) was in CAPRI's money of 2030 in an objective in 2017 money: a hectare beyond the trend area lost 1.28 times its area payment | fixed (18 November 2026) |
| [K175](#k175) | The fertiliser options' cost in the NLP form was charged on the N purchases, not on CAPRI's base, the purchases x (1 + sum (NMIN + EmiCalMin) x share): 10-17% too cheap at the Green Deal's shares | fixed (18 November 2026) |
| [K176](#k176) | Since K167 the land columns of the N-surplus row took the row's right-hand side per ha as the target per ha, which holds the region's base manure trade (a level of the region): importers' land earned too little, exporters' too much | fixed (18 November 2026) |
| [K177](#k177) | The NLP calibration put minus the entitlement cut into the overshoot column's linear term where the QP's start held the base's rounding above the trend area: the overshoot was free in BG01, HU32, LV, PL11, PL31, PL41 and RO05 (about 199,000 thousand ha, a zero dual) | fixed (18 November 2026) |
| [K178](#k178) | The 2030 runs took the young-animal coefficients of 2017 (calves per cow, replacements, piglets per sow): CAPRI's INPANI_ takes the simulation year's, DATA(.., "Y"); Spain's suckler cows 0.83 calves per head against CAPRI's 2030 0.90, the EU's piglet balance 6.6% short at the 2030 base | fixed (18 November 2026) |
| [K179](#k179) | The 2030 runs took the 2017 manure N, P2O5 and K2O per head (dairy cows' N raised with the milk yield): CAPRI computes them from the simulation year's herd data (its requirement functions) before it solves; the EU's N excretion at the 2030 base 5.4% above CAPRI's 2030 EXCRET (dairy cows +13%) | fixed (18 November 2026) |
| [K190](#k190) | The grassland need took CAPRI's SQRT(1 +/- 0.2) split twice: the data's need per ha (CAPRI's reported 2030 need per crop) already carries it, and K160 applied it again; ES41's base manure K on grassland 53.6 against CAPRI's 42.0 kt | fixed (20 November 2026); the intensive grassland's weaker Green Deal response that followed traced to K191 (the grassland's removal and fixation in the N-surplus row) |
| [K186](#k186) | The catch crops' winter cover option scales with the fixed base crop area; CAPRI's catcMiti_ and GHG_Mit_Cost_ scale it with the current land (landTypesNoSlak, uaaEqu). Not active in CAPRI's Green Deal step (its winter cover share fixed at 1e-6, CATC a free activity) | fixed (21 November 2026): the option's catch crops and cost on the current land, as CAPRI |
| [K48](#k48) | Young-animal prices against CAPRI's own market run | closed (21 November 2026), explained: the young-animal block is CAPRI's (values, coefficients, premiums' response, clearing); the female calves' gap is the suckler cows' smaller Green Deal fall, which follows the N-surplus dual below CAPRI's (K196) |
| [K204](#k204) | The catch crops' biological N fixation counted only the area above the base share in the runs where it is on (the Green Deal group, an emission tax), where CAPRI's e_BIOFIX and fertDistCres_ count the whole catch-crop area: the base's 2.0 Mha (about 61 kt N in the EU) left out of the Green Deal's N inputs, residue pool and N2OCRO; the reported fixation not split, so CAPRI's per-crop dataOut BIOFIX (without the catch crops) looked 28 points apart | fixed (24 November 2026): the count; the regional allocation open (the value of the residue N per region) |
| [K203](#k203) | The low-N feeding option's manure N effect took CAPRI's 2017 manure N and N in products (sim_ini_21730's MANN at BAS and CRPR_EXPT at Y, both 2017 values), where CAPRI's low_n_feed.gms runs on the values its simulation has just recomputed for 2030 (req_or_man_fnc.gms in its manure mode) | fixed (24 November 2026): the 2030 reference's MANN and calc_nexport.gms's CRPR_EXPT on its 2030 items |
| [K202](#k202) | The N in livestock products (the report item n_animal_products) at 2030 was the 2017 value per head x the yield factor, where CAPRI's simulation recomputes it with calc_nexport.gms on its 2030 items; and the 2017 value of the bulls and the fattening heifers came from CAPRI's aggregates BULF and HEIF, whose CRPR_EXPT in res_17 does not add up (LEVL x CRPR_EXPT 0.606 and 0.617 of their members' sum at the median) | fixed (24 November 2026): calc_nexport.gms on CAPRI's 2030 items at 2030; the elementary activities in 2017 |
| [K201](#k201) | The 2030 rations of the bulls and heifers were not CAPRI's 2030: the 2030 ration builder takes the 2017 aggregates BULF and HEIF, which have no DAYS in CAPRI's 2030 reference, so the bulls got no 2030 factor (their requirements and feeds 2017 x the yield factor f; their energy requirement's 2030/2017 factor 5.8% above CAPRI's at the median) and the heifers' 2030 total is the replacement heifers' (HEIR) alone | fixed (24 November 2026): the factors from CAPRI's elementary activities in both years (BULL, BULH; HEIL, HEIH, HEIR) |
| [K200](#k200) | The milk sheep and goats' (SHGM) output per head at 2030 was not the sum of its products: the projection scaled it by the value-weighted mix of its milk and meat factors (right for its revenue, not for a quantity), and the market bridge splits an animal's output at its products' shares, so SHGM's milk and meat passed to the market were 0.979 of their projected sum in the EU at the 2030 base (Spain 0.937; the member states 0.872-1.178) | fixed (24 November 2026): the output is the sum of its products, as SUPBAL_'s |
| [K199](#k199) | The feed bulks of the non-EU countries with supply models did not respond within the market solve (CAPRI's feedBlk_ is defined for every RMSSUP): with CAPRI's non-EU supply models (D2) a cobweb on the Western Balkans' FENI and the UK's energy-rich feed, their FENE rows changing by 18-26% between Green Deal iterations | fixed (24 November 2026), as CAPRI (register DEP-54) |
| [K197](#k197) | The purchased feed bulks' prices were not CAPRI's: the 2030 baseline took a CES of the products' 2030 prices (FENE and FMIL at 1), where CAPRI's 2030 bulk prices are its 2017 ones; a scenario took the market's feedBlkPrice_ CES, where CAPRI's supply models read set_prices.gms's Laspeyres | fixed (23 November 2026), as CAPRI (the project lead's decision; our view of CAPRI's 2030 level in DEPARTURES_FROM_CAPRI.md) |
| [K195](#k195) | The comparison switch's CAPRI step valued each crop's plant protection at dataOut's regional UVAG(PLAP); CAPRI's p_linObjeCont takes the member state's UVAP of the simulation year | fixed (21 November 2026), as CAPRI |
| [K194](#k194) | The low-N feeding option was built on CAPREG's 2017 requirement correction (and res_17's MANN, CRPR_EXPT and levels), where CAPRI's 2030 simulation uses the 2030 requirements sim_ini_21730 holds | fixed (21 November 2026), as CAPRI |
| [K193](#k193) | The emission tax runs stopped at the writing of their results table: the run's abatement block (the tax) was not declared in results_items.csv | fixed (21 November 2026) |
| [K192](#k192) | The scenario's endogenous-technology switches did not reach the regional models: the run sets them before its first solve builds the models, which then took the global settings' values; the Farm-to-Fork run (JRC121368's ghgTechAmmEndog 1) held every ammonia option at its initial share | fixed (21 November 2026); measured in the full Farm-to-Fork run: ammonia -19.5 -> -42.6% (JRC121368 -33.0), mean deviation 7.06 -> 6.45 |
| [K191](#k191) | The crops' N removal and fixation in the gross N balance (the Green Deal's N-surplus row) were CAPRI's reported NITF plus its reported fixation, not its simulation data (fert/fertned.gms, fert/fertpar.gms): for grassland the reported NITF carries NUTNED_'s SQRT(1 +/- 0.2) split and the report gives extensive grassland intensive grassland's fixation, so intensive grassland's relative credit in the row was almost twice CAPRI's (DE21 -79.8 against -45.6 kg N/ha); the set-aside aggregate SETA counted twice in the scaling | fixed (20 November 2026): fertned's rebuild and fertpar's rates ported; the six units at CAPRI's prices: the N-surplus dual and the grassland split close to CAPRI's (ES41 at CAPRI's), crops' gap 17.7 -> 12.1 points, herds' 2.40 -> 1.33 |
| [K188](#k188) | The catch crops were the winter cover option (CAPRI's cost curve, BioFix N in the residue pool) in the calibration and the baseline; CAPRI's 2030 reference has no mitigation options (CATC an activity at its input cost, which sets the ecological set-aside rule's dual), so the model's fallow and set-aside carried no support from the rule and had none to lose in the Green Deal (Alentejo's fallow +13 thousand ha against CAPRI's -2) | fixed (20 November 2026) |
| [K187](#k187) | CAPRI's July 2026 release lists ecoSetAside_ and cropDivGreening_ only with %envConst% on, which its Green Deal step does not set; CAPRI star 3.0, the code of the project lead's runs, lists both without a condition, and the runs report their marginals | closed (19 November 2026; corrected 20 November): not a gap; supply.env_const = true as CAPRI star 3.0 |
| [K185](#k185) | Fallow and set-aside carried a nutrient need; CAPRI's fertned.gms leaves a crop without a main-output yield (FALL, VSET) without one, so NUTNED_ has none for them | fixed (19 November 2026) |
| [K184](#k184) | The idled histosols lost their deposition; CAPRI's iHisCr and iHisGr carry MANN = the region's deposition, in the residue pool (fertDistCres_) and the N surplus (e_ATMOSD, e_CRESID) | fixed (19 November 2026) |
| [K183](#k183) | The inhibitor on manure was charged on the excreted manure N; CAPRI's GHG_Mit_Cost_ charges its manure options on ManureNPK x (1 + incEmiAppl) x (1 + NMAN x share), the manure N at the tail (FR52: 13-38% less) | fixed (19 November 2026) |
| [K182](#k182) | The fert_dist report's mineral caps (mine_cap_kg_ha) came from another allocation than the NLP's (the cap spec's inner model at the accounts' base totals): FR52 other cereals 72.3 kg/ha reported against the NLP's 80.5 | fixed (19 November 2026; reporting only) |
| [K181](#k181) | NUTNED_'s residue pool and the permanent crops' own residues had no technology factor on the mix columns (CAPRI: DATA(MANN) x (1 + p_technFact(MANN, A)), +-0.2), so under the Green Deal the model's crops kept the residue N, P2O5 and K2O CAPRI's lose with the shift to T2 | fixed (18 November 2026) |
| [K180](#k180) | The model's bulls and heifers were CAPRI's census herds of one of their activities (bulls: the low-intensity BULL, a third of CAPRI's BULF; heifers: the fattening heifers HEIF, 15% of HEIF + HEIR) while their coefficients carry all of them; Slovakia, with replacement heifers but no fattening heifers, had none | fixed (18 November 2026) |
| [K141](#k141) | CAPRI bug: CAPRI's BPS convergence takes the overshoot left after the 30% rule off the low units in million EUR per thousand ha, without the factor 1000 (implement_bps.gms l. 309) | closed (13 November 2026): a CAPRI bug, kept as CAPRI computes it (the project lead's decision) |
| [K136](#k136) | CAPRI's endogenous entitlement limit (def_endCut.gms: no area payment beyond the trend area) was not in the model; ported with CAPRI's 2030 ceilings computed from its CAP 2014-2020 tables | fixed (13 November 2026) |
| [K137](#k137) | The reported UAA left out the idled histosols (CAPRI's IHISGR, IHISCR stay in GRAS, ARAC and UAAR): the Green Deal's surplus per ha looked short of its target where the row met it | fixed (13 November 2026) |
| [K135](#k135) | The Green Deal targets reached the regions by their country, not through CAPRI's geo_to_ms maps: Portugal, which CAPRI maps to no target, took its GDX values; Luxembourg its own instead of Belgium's | fixed (13 November 2026) |
| [K134](#k134) | The activity bounds of one technology for crops with CAPRI's two (T1, T2) | fixed (13 November 2026) |
| [K133](#k133) | Fallow held under 10 x its level when the landscape floor needs more (CAPRI: 0.5 x UAAR per technology) | fixed (13 November 2026) |
| [K132](#k132) | The voluntary set-aside exempt from the absent-activity rule everywhere; it grew from zero where CAPRI's data have none | fixed (13 November 2026) |
| [K108](#k108) | Inputs from CAPRI's 2030 results in 2030 money in a model working in 2017 money | fixed (gate 11, 31 October 2026) |
| [K77](#k77) | CAPRI's fertiliser-option curvature (the supply audit's finding S5) leaves the baseline's base shares | switched to CAPRI's form (30 November 2026): supply.fert_option_cal "capri" and fert_slope_with_saving true; the differences left are K233 |
| [K107](#k107) | The regional model's tax on mineral N took IPCC's factors, the accounts CAPRI's MITERRA fractions | fixed (31 October 2026) |
| [K10](#k10) | Sub-sets of regions do not converge | resolved by K83 (31 October 2026) |
| [K83](#k83) | A one-region Farm-to-Fork run's market diverges in its second step | fixed (31 October 2026; gate pending) |
| [K80](#k80) | The same run repeated from a warm start differs by up to 3e-5 relative in small cereal activities | fixed (30 October 2026; gate pending) |
| [K89](#k89) | Failing regional solves take most of IPOPT's time | fixed (measured 30 October 2026) |
| [K74](#k74) | Supply: differences from CAPRI that no register listed | fixed (batch 8 gate) |
| [K105](#k105) | Numbers in the model's code to check, register or move to the settings | fixed (batch 8 gate) |
| [K106](#k106) | The market's base supply of crushed and biofuel products was not CAPRI's production of the market year | fixed |
| [K103](#k103) | Data files without a known origin or read by no code (data declarations) | fixed: removed, or given a builder |
| [K104](#k104) | The payments report's area left fallow out of CAPRI's UAAR | fixed |
| [K73](#k73) | Market: differences from CAPRI that no register listed | fixed (batch 6 gate) |
| [K101](#k101) | Model inputs without a builder (census of a run's reads) | fixed (batch 6 gate) |
| [K1](#k1) | Ammonia loss cascade linearised without its value | fixed |
| [K2](#k2) | Quadratic cost of ammonia options w times too small | fixed |
| [K3](#k3) | Silent fallback when the conic solve fails | fixed |
| [K4](#k4) | Clarabel cannot always finish a regional solve | fixed |
| [K5](#k5) | N-price fixed-point search alternates in IE05 | removed in the prototype; 9t.1 open |
| [K6](#k6) | Land-supply test too strict | fixed |
| [K7](#k7) | Expected warning flooded the test summary | fixed |
| [K8](#k8) | Emission-tax term of ammonia options | fixed |
| [K9](#k9) | Fertiliser allocation over crop groups had no solution in manure-saturated regions | fixed (floor) |
| [K11](#k11) | Three Romanian regions fell back under the emission tax | fixed |
| [K12](#k12) | 2030 livestock output per head stayed at 2017 | fixed |
| [K14](#k14) | Clarabel declares infeasibility that is not there | fixed |
| [K15](#k15) | Ill-conditioned regional problems | fixed |
| [K16](#k16) | Solver noise taken as EU supply | fixed |
| [K17](#k17) | Reported world raw milk price was the EU's | fixed |
| [K18](#k18) | Inhibitor relief missing on the mineral fertiliser cap row | fixed |
| [K19](#k19) | Grassland split counted with the wrong mineral N on the crop-need row | fixed |
| [K20](#k20) | The crop-need row's mineral N and the balance's differ slightly | no longer applies |
| [K21](#k21) | The manure spread over the crop groups missed CAPRI's housing and storage losses | fixed |
| [K22](#k22) | NL12's regional model has no solution at JRC121368's tiered N target; the warning said the wrong thing | fixed |
| [K23](#k23) | Vineyards were not carried between projection periods | fixed |
| [K24](#k24) | Food demand elasticities of the cereals were not CAPRI's | fixed |
| [K25](#k25) | EU import protection on rye, as measured from CAPRI, is 33.8% | explained (october 2026), no change |
| [K26](#k26) | Sheep and goat milk value counted twice in the 2030 price projection | fixed |
| [K27](#k27) | Activities could leave their calibration range entirely; Dutch N-target regions forced the least N-intensive grazer up (Farm-to-Fork) | fixed |
| [K28](#k28) | Three trajectory files were not reproduced by their builders | fixed |
| [K30](#k30) | Supply elasticities of permanent crops, vegetables, tobacco, textile crops and table olives were one EU-wide value per crop, while CAPRI's per-country values were in the data unused | fixed |
| [K31](#k31) | crop_cost_shares.csv: the plant-protection share did not follow its stated method for every crop, and the file had no builder | fixed |
| [K32](#k32) | Arable crops in many regions and the 14 Mha of other fodder were on literature elasticities although CAPRI's are in the data | fixed |
| [K33](#k33) | The legacy nitrate-limit instrument reads unsourced per-head N coefficients | retired |
| [K34](#k34) | The EU-wide crop producer prices (fallback) were of unrecorded source and far from CAPRI's | fixed |
| [K35](#k35) | Splitting CAPRI's textile crops by country left gaps | fixed |
| [K36](#k36) | Where the projected herds' fodder use was below the projected fodder output, the baseline missed the projected crop levels, and the difference fell on the most elastic crops | fixed |
| [K37](#k37) | Green Deal does not converge with CAPRI's GL food demand: the young-animal markets hit capri-mod's price bound | fixed |
| [K38](#k38) | The Green Deal runs used end-point targets in 2030 and a pesticide yield loss star 3.0 does not have | fixed (settings) |
| [K39](#k39) | CAPRI's processing functions divided by the wrong price of the non-agricultural good | fixed |
| [K40](#k40) | CAPRI's minimum mineral share (NUTMIN_) on together with the inner fertiliser distribution model | fixed |
| [K41](#k41) | The base check of CAPRI's crop-group allocation ran under the scenario's mineral fertiliser caps | fixed |
| [K42](#k42) | An EU ration was still chosen outside the supply models every iteration although feeding is inside them | fixed |
| [K43](#k43) | Non-EU feed demand: other vintage than the other use blocks, and no feed function for ROW, Korea, Morocco, New Zealand | fixed |
| [K44](#k44) | An inert income term and invented fallbacks in the market | fixed |
| [K46](#k46) | The fodder balance's right-hand side moved with the rations | fixed |
| [K49](#k49) | Diagnosis of the regions where CAPRI's crop-group allocation fails (20 October 2026): not the solver | resolved (NLP port) |
| [K50](#k50) | The regional supply model in CAPRI's own NLP form | default |
| [K51](#k51) | CAPRI's N loss cascade and the storage options of endoLeach | fixed |
| [K52](#k52) | Interface audit for the README rewrite | fixed |
| [K53](#k53) | NLP calibration carried across technology settings | fixed |
| [K54](#k54) | Market-side findings of the documentation review | fixed |
| [K55](#k55) | Supply-side findings of the documentation review | fixed |
| [K56](#k56) | Norway in the EU's market and totals | fixed |
| [K57](#k57) | Three Dutch regions not in CAPRI's form under Farm-to-Fork | fixed |
| [K58](#k58) | NLP form: degenerate multipliers in the calibration made the problem badly scaled and its solutions path-dependent | fixed |
| [K59](#k59) | Histosol fallowing never happened | fixed |
| [K60](#k60) | The grassland land row was not an equality | fixed |
| [K61](#k61) | PMP cross terms: structure not CAPRI's, and CAPRI's group curvature not at its size | structure fixed |
| [K62](#k62) | Member states' milk price step: CAPRI's step weights tried and not kept | superseded |
| [K63](#k63) | Ammonia options: costs per model head instead of per animal place, and poultry's costs per animal instead of per 1000 animals | fixed |
| [K64](#k64) | Market reported 'not converged' at a residual of about 1e-6 | fixed |
| [K67](#k67) | Breeding options without CAPRI's maximum share | fixed |
| [K68](#k68) | A bare SupplyModule.run did not reproduce the base | fixed |
| [K69](#k69) | Activities with no base level entered freely, and the Farm-to-Fork 2030 runs stopped converging | fixed |
| [K70](#k70) | Data files that no builder reproduces as they are | fixed |
| [K71](#k71) | More regions needed the Green Deal mineral-fertiliser caps relaxed | fixed |
| [K75](#k75) | The Farm-to-Fork runs with CAPRI's Green Deal input changes (the supply audit's findings S3 and S4) did not converge: a warm-started NLP stuck at a worse point | fixed |
| [K76](#k76) | The market supply Hessian's measurement left the baseline's regional models in another state | fixed |
| [K81](#k81) | A plain regional solve after a shocked one kept the old price shock in the split and genetics columns | fixed |
| [K82](#k82) | The market supply Hessian read from its cache differed from the measured one by an ulp | fixed |
| [K84](#k84) | The landscape floor's fit ends on its last step | fixed (capri's form) |
| [K85](#k85) | Input costs of animals a region does not have were NaN in its net revenues | fixed |
| [K86](#k86) | Ammonia housing and storage options without their farm-size cost curves in Denmark, Lithuania and Croatia | fixed |
| [K87](#k87) | Builder outputs that do not follow from their builders (reproduction audit) | fixed |
| [K88](#k88) | Builders that still round the values they write | fixed |
| [K45](#k45) | Egypt's oilseed rows | fixed |
| [K94](#k94) | reconcile_base.py orphan; README's re-basing note points at a removed concordance | fixed |
| [K95](#k95) | The "12/12 against PMRK" market-price validation is a solver-consistency check | fixed |
| [K96](#k96) | Documents and one constant still describe removed mechanisms | fixed |
| [K91](#k91) | CAPRI's trend projection (captrd_2030.json) had no builder | fixed |
| [K90](#k90) | The wheat market's world price was CAPRI's soft-wheat price, not its wheat product's | fixed |
| [K72](#k72) | Inputs without a builder (armington_params.csv and the livestock producer prices removed) | fixed |
| [K97](#k97) | NaN in the crop-diversification row during Green Deal solves | fixed |
| [K98](#k98) | CAPRI's supply Hessian read as stored: half of the cross terms missed | fixed |
| [K99](#k99) | A feed table without builder (feed_requirements.csv) as the fallback of the feed costs and bulks | fixed |
| [K100](#k100) | A national nutrient table without builder (nutrient_coefs.csv) filled three crops' coefficients and fallow's mineral N | fixed |
| [K102](#k102) | Data files that no run and no builder reads (census) | fixed |
| [K110](#k110) | The market's Newton-Krylov solve did not converge on a real shock; its test had passed without one | fixed; the solve itself removed 3 December 2026 (the project lead's decision, register BEYOND-4) |
| [K111](#k111) | The set-aside report booked part of a set-aside increase as VSET where CAPRI has none | fixed; the split itself removed with K122 |
| [K112](#k112) | Histosols: regions without a JRC record took their country's share; Greek grassland had no N2O | fixed |
| [K113](#k113) | Croatia had no AD option: CAPRI's fallback_Balkan fills its VSER and housing share | fixed |
| [K114](#k114) | Norway lacked CAPRI's mirrored MITERRA data and Sweden's AD data: no housed liquid manure, no AD | fixed |
| [K115](#k115) | The 2030 set-aside followed CAPRI's VSET alone, not FALL + VSET: up to half or double CAPRI's per region | fixed |
| [K116](#k116) | The CAPRI-reference trajectory kept the trend projection's [0.2, 5] band, 1.0 threshold and missing zeros; OFOD grew as OFAR alone | fixed |
| [K117](#k117) | The full-EU market did not converge in Farm-to-Fork: the EU's sugar quotas switched on and off at every step | fixed |
| [K118](#k118) | The market supply Hessian's cache key did not cover the supply data: a data change could reuse a stale Hessian | fixed |
| [K119](#k119) | The CAPTRD trajectory took CAPRI's "Pigs total" aggregate for the model's PIGS (CAPRI's SOWS) since K116 | fixed |
| [K205](#k205) | A scenario's reported income valued the activities at their base unit margins: the solved ration and the mitigation options' cost and revenue were not in it | fixed (26 November 2026, income I1): the region's income at the solution in CAPRI's form; the rest in register DEP-54 and income I2 |

## Details

<a id="k1"></a>
### K1: Ammonia loss cascade linearised without its value

The N saved by housing / storage / spreading options entered the conic model as slope x (share − base share), slope at the previous solve's shares. CAPRI's cascade is bilinear in the manure-management and spreading shares (HOUSN_ → STORN_ → APPLN_), so the cross term was lost and the N saved overstated: at a converged Farm-to-Fork point CAPRI's exact N balance was violated by 8–365 t N (BE21, NL22, FRH0, IE05, DE94).

- **Effect:** DE94 pigs −2.2%, broilers −2.1%, N price 56.4 → 57.3 EUR/kg at CAPRI's exact optimum; EU indicators ≤ 0.3 points
- **In 9t:** yes
- **Status:** **fixed**: tangent at the previous solve's shares (value + slope), exact at a converged point; NLP check: violation → 0

<a id="k2"></a>
### K2: Quadratic cost of ammonia options w times too small

The cone giving the cost 0.5 slope M² / (w x) per place lacked the sub-activity weight w (U x / XM instead of U w x / XM), so in split activities (dairy DCOL/DCOH, pigs, poultry, w 0.05–0.8) adoption was too cheap.

- **Effect:** adoption of ammonia options too high where w < 1; NLP check: objective gap 1e-5–2e-4 to CAPRI's form, disappears with the fix
- **In 9t:** yes
- **Status:** **fixed** (feed_conic: U priced with 1 / w, see K11)

<a id="k3"></a>
### K3: Silent fallback when the conic solve fails

If Clarabel returns no solution, the region is solved again WITHOUT feeding inside and without technologies (a different model), with no warning and no count in the run's metadata.

- **Effect:** the region's result jumps between two models; found only through IE05 (K4)
- **In 9t:** yes
- **Status:** **fixed**: RuntimeWarning (region, status, iterations; shown in run logs, the runner silenced all warnings), `result.conic_failed`, and the run's `meta['conic_fallbacks']` lists the regions; Farm-to-Fork and Green Deal: none Superseded 26 October 2026: the conic form and its fallbacks were removed; where IPOPT still fails after the relaxations, the region's last IPOPT point is kept and recorded (`result.nlp_nonoptimal`, `metadata["nlp_fallback"]`, the run's `nlp_nonoptimal`), as CAPRI keeps a non-optimal solve (supply/simu_supply.gms, p_INFES).

<a id="k4"></a>
### K4: Clarabel cannot always finish a regional solve

to its tolerances: it stalls (InsufficientProgress) or stops at AlmostSolved, e.g. IE05 under Farm-to-Fork with the inhibitor on manure at its maximum and an N price ~330 EUR/kg. AlmostSolved points were up to 1.6e-3 (objective) short of the optimum in IE05, 1e-5–1e-4 in BE33, NL34, NL23, NL32, CY00 - enough to move IE05's herds ~0.5%.

- **Effect:** regional accuracy in a handful of manure-heavy regions with a binding N target; via K3, before, non-convergence
- **In 9t:** possible
- **Status:** **fixed**: (1) a stall is re-solved with more static regularisation; (2) prototype: what Clarabel still leaves unfinished is completed by IPOPT (CasADi) on the same convex problem from Clarabel's point, kept only if feasible and at least as good (`feed_conic._ipopt_polish`). Farm-to-Fork: 63 calls, 41 kept; EU indicators unchanged (< 0.05 points); run 349 → ~480 s. Green Deal: 9 calls, 7 kept. `CAPRI_POLISH_LOG=1` logs each call Superseded 26 October 2026: the conic form (Clarabel) was removed; Clarabel is used only for the manure-market pools.

<a id="k5"></a>
### K5: N-price fixed-point search alternates in IE05

between ~0 and ~335 EUR/kg N (two branches).

- **Effect:** Farm-to-Fork unconverged at 8 inner steps; raised to 16
- **In 9t:** yes
- **Status:** prototype: **removed** (the inhibitor is inside the model, no N-price search; docs/dev/archive/PROTOTYPE_NI_INSIDE.md). 9t.1: still present (16 inner steps)

<a id="k6"></a>
### K6: Land-supply test too strict

`test_land_supply_converges_resets_and_is_inert_at_base` required successive runs to differ by < 1e-4, the land loop's own stopping tolerance; in one process after the whole suite SK01 alternates 0.06606 / 0.06618 (identical in 9t). 9t's "92 passing" came from the suite split in two parallel parts.

- **Effect:** test failure only
- **In 9t:** yes
- **Status:** **fixed** (5 x LAND_TOL; the swings it guards against were 0.045 / 0.09)

<a id="k7"></a>
### K7: Expected warning flooded the test summary

: 21 of 21 warnings were the model's "outer loop did NOT converge" from tests that run 1–2 market iterations on purpose.

- **Effect:** real warnings would have been hidden
- **In 9t:** yes
- **Status:** **fixed**: filtered for that message only (pyproject.toml)

<a id="k8"></a>
### K8: Emission-tax term of ammonia options

: the tax on the N they keep (indirect N2O of the NH3, soil N2O of the mineral N displaced) was priced as ret x (share − base share), K1's error.

- **Effect:** carbon-tax runs (the Green Deal has no emission tax)
- **In 9t:** yes
- **Status:** **fixed**: priced on the cascade's tangent, as the N row. NLP check under a 50 EUR/t tax (BE21, DE94, FRH0, NL22): conic = CAPRI's exact form within 1e-6. REGISTERED (not a bug): the options' manure N2O slope is taken at the base shares, like every emission coefficient of the tax (ghg_tax.ghg_coefficients)

<a id="k9"></a>
### K9: Fertiliser allocation over crop groups had no solution in manure-saturated regions

(8 in Farm-to-Fork). Cause found (October 2026): under the N target the regional model cut MINERAL N to zero and kept the manure - CAPRI forbids it: NUTMIN_ holds mineral N at p_minShareMinFert x each crop group's need (fert/fertpar.gms: 0.4; vegetables and perennials 0.5; maize 0.3; fodder maize 0.2; grass, other fodder 0.05; pulses 0; organic land 0), with a calibrated correction v_minShareMinFertCorr fixed in simulation. Since manure can be placed freely over the groups, the per-group floors add up to one regional condition on the crop-need row. Also found on the way: the row missed what else displaces mineral N inside the conic model (the ammonia options' N kept, the inhibitor's relief, the fertiliser technologies' mineral N, the nitrate additive's manure) and K19.

- **Effect:** herds (the N target now cuts more stock: sheep -10.3% vs -4.9%, CAPRI -9.5%), the fertiliser-distribution report
- **In 9t:** yes
- **Status:** **fixed (floor)**: CAPRI's floor on the crop-need row (capri_data/2017/environment/min_share_mineral_fert.csv), correction from the base alone (REGISTERED: one per region, CAPRI's is per crop group); every term that changes mineral N on the row. Allocation failures 8 -> 3. **Then (option 3, 16 October 2026): CAPRI's inner fertiliser distribution model inside the regional model** - where its crop-group allocation does not exist at the conic solution, the region is solved in CAPRI's coupled form (flows per group and source, NUTNED_, fertDistExcr_ and the inner model's first-order conditions e_focFertDist with CAPRI's gamma priors on the current group areas; capri_mod/supply/capri_nlp.py) with IPOPT, warm started from its previous coupled solution; elsewhere the conic solution already is CAPRI's optimum. Farm-to-Fork: FRI2 and IE05 solved in the coupled form, failures 3 -> 1. RO22 failed at its calibrated BASE - not a data mismatch, as first labelled, but K21. **Fixed (16 October 2026, later): CAPRI's priors.** FRI2's coupled form failed at every Green Deal iteration (Green Deal 30 min): the prior modes followed the CURRENT group areas, so groups shrinking to a few hectares (pulses, rapeseed) took their modes to zero and their first-order conditions became singular. CAPRI sets the modes once before the simulation (prep_sim.gms -> set_fert_priors.gms: prior per ha x the group's area at the starting point, fixed with UPDATE_FERTMAX_IN_STEPS off, the default) and bounds every flow within 0.001 and 1000 x its mode; now the same, in the coupled form, the existence check and the report. The regulations (beta densities) stay per ha of the current area (priModePerHa on, as CAPRI) Superseded 26 October 2026: the floor (NUTMIN_) and the conic form's crop-group check were removed with the conic form; the NLP form carries CAPRI's inner fertiliser model (K50), with NUTMIN_ off as in star 3.0 with that model.

<a id="k10"></a>
### K10: Sub-sets of regions do not converge

(young-animal markets thin with a handful of regions).

- **Effect:** diagnostic runs only
- **In 9t:** yes
- **Status:** **resolved by K83** (31 October 2026): a run on a subset now has the EU's other units in its market,
  supplied through their member states' market supply functions, so its markets clear: DE110000 alone converges
  (market in 15 and 8 steps, young-animal imbalance 0.0013), the mini-EU Farm-to-Fork run in 5 iterations. A subset run
  still simulates the policy in its own units only (as CAPRI with countries switched off), so its EU figures are not
  a full run's; tools/check/compare_runs.py says so for a subset run (K83)

<a id="k11"></a>
### K11: Three Romanian regions fell back under the emission tax

(RO12, RO22, RO42; carbon-tax scenario), found by K3's report: Clarabel declared their problem PrimalInfeasible after one iteration in every iteration of the scenario. Cause: K2's fix written as U w x / XM ≥ M² in the cone; the same problem with the weight on the cost (U priced with 1 / w) solves.

- **Effect:** those regions solved without feeding inside and technologies
- **In 9t:** no (K2's fix)
- **Status:** **fixed**: weight on the cost; same optimum as the cone form elsewhere (objective within 1e-8; FRH0, NL22, DE94)

<a id="k12"></a>
### K12: 2030 livestock output per head stayed at 2017

(found against the EU agricultural outlook 2020-2030). Since the projection layer at CAPRI's reference the projection follows CAPRI's 2030 reference (capri_ref_2030.json), which reports dairy cows, heifers, bulls and calves per region only as intensity variants (DCOL/DCOH, HEIL/HEIH, BULL/BULH, CAMF/CAFF) and sheep and goats as milk (SHGM) and fattening (SHGF) activities: the model's DCOW, HFRS, BULL, CALV, SHGP got no yield factor, and suckler cows, heifers, laying hens, broilers, calves and sheep/goats no herd factor. 2030 dairy cows gave 2017 milk: 6.97 t/cow (CAPRI 7.79, outlook 8.30), EU cow milk 139.6 Mt (CAPRI 154.3, outlook 159.6); every run since 13 October. The baseline check compared herds, not output per head.

- **Effect:** baseline milk −10% against CAPRI; poultry −4.7%; Farm-to-Fork milk price +30.7 → +32.3 (CAPRI +1.5) once fixed
- **In 9t:** yes (and 9t.1)
- **Status:** **fixed** (prototype): yield factors from CAPRI's components, level-weighted, the same components in both years (dairy cows always: CAPRI's own DCOW YILD is beef per cow); sheep and goats' milk and meat each follow their own CAPRI yield (SHGP_MILK, SHGP_MEAT); herd aliases for the model's animal names. 2030 baseline: cow milk 157.2 Mt (CAPRI +1.9%), poultry +1.3%, eggs +2.0%, suckler cows +1.0%, sheep and goat meat +4.6% against CAPRI. Test: every livestock yield has a 2030 factor

<a id="k13"></a>
### K13: Farm-to-Fork milk price

+32% against CAPRI's +1.5% (JRC121368 Figure 7, raw milk supply -10%). Diagnosed (October 2026): the dairy block is CAPRI's - DairyNQ_, ProcMargM_, FatsProtBal_ per member state with the raw milk row active (YYY = the products solved), and p_hessNQDairy reproduces p_ElasDair element by element (DE, FR, IE, NL); food demand p_ElasDem, Armington rho1/rho2 and the extra-EU trade are CAPRI's. The market's derived demand for raw milk (tools/check/milk_shock_check.py: milk delivered -5% / -10%, all else at the baseline) is about -0.2: milk price +26% / +55%, butter +32%, whey +24%, cheese +17% at -10%. With CAPRI's own parameters a -10% milk supply cannot clear at +1.5%; the same holds in reverse for JRC121368's dairy net trade (+5% there, -36% here). No bug found in the block or the market; what differs in CAPRI's Farm-to-Fork run cannot be seen without its market results for dairy products (prices, balances). The CAPRI runs at hand (refpol endotech ini/max) were solved with the market fixed (identical dairy trade) and cannot show it. Also found: K17.

- **Measured 11 November 2026 on CAPRI star 3.0's own Green Deal 2030 run** (the project lead's, against its reference; full-EU greendeal2030, damped manure pool prices; not the Farm-to-Fork of JRC121368): milk price +8.0% against CAPRI's +11.2% (an under-response, the opposite of the Farm-to-Fork overshoot).
- **Effect:** Farm-to-Fork milk and dairy prices; the largest single gap to JRC121368
- **In 9t:** yes
- **Measured 4 December 2026 on ckpt13** (the cloud's full-EU Green Deal 2030 at e35a405, tools/check/compare_capri_gd.py against CAPRI star 3.0's own Green Deal step): raw milk price +10.9% against CAPRI's +11.2%.
- **Status:** **narrowed** (4 December 2026, the project lead's decision, 4 December 2026, 17:52: "close f2f issues"): against CAPRI star 3.0's own Green Deal step the milk price is CAPRI's within 0.4 points; the Farm-to-Fork gap to JRC121368 (another CAPRI version on another baseline) is left, to compare only if CAPRI's own Farm-to-Fork results on star 3.0 come. Before: open, waiting for CAPRI's scenario results (the project lead's decision, 29 October 2026: kept open with its reference). Needed then: CAPRI's Farm-to-Fork 2030 market results for the dairy chain: per member state and EU the raw milk delivery and price, the fat and protein values, production, processing, food use, trade and Arm1 prices of butter, SMP, cheese, WMP, fresh milk products and whey (DATA rows PROD, PROC, HCON, IMPT, EXPT, PPRI, ARM1P of the CAPMOD result file); to be exported with tools/gams/export_capmod_results.gms (run on a CAPRI installation where the scenario was solved); the project lead's installation has none of them so far. Before: open: needs CAPRI's Farm-to-Fork dairy market results; model unchanged (no calibration to the figure). 18 October 2026: with CAPRI's GL food demand and processing functions +40.3% (r19). 22 October 2026: tools/gams/export_capmod_results.gms dumps every CAPMOD 2030 result file of a CAPRI installation (except the reference already in hand) for the project lead to run, if the Farm-to-Fork or Green Deal scenarios were run there

<a id="k14"></a>
### K14: Clarabel declares infeasibility that is not there

FI1C under the Green Deal (after K12): DualInfeasible after 5 iterations in every iteration of the scenario, so the region fell back to the model without technologies and the Green Deal run did not converge in 60 iterations. The same problem solves to a finite optimum with tighter infeasibility tolerances (1e-12), and IPOPT finds the same objective (−2.924756e8). K11's Romanian case solves the same way.

- **Effect:** non-convergence; one region on the fallback model
- **In 9t:** possible
- **Status:** **fixed**: a declared infeasibility is re-checked with tol_infeas 1e-12 before the fallback

<a id="k15"></a>
### K15: Ill-conditioned regional problems

(why Clarabel left solves AlmostSolved and IPOPT had to finish them, K4). Two causes found: (1) a placeholder nitrate row (999999 kg N/ha x UAA, right-hand side ~2e9 against ~3e5 at base) in every regional problem without a nitrate limit; (2) activities absent from the region at base (citrus, wine, maize ... in IE05) held at zero by PMP curvatures up to ~2e8 against a median ~1e3.

- **Effect:** IPOPT completion calls per Farm-to-Fork run 63 -> 30-39; run 525 -> ~420-440 s; results unchanged (indicators within 0.05)
- **In 9t:** yes (1); (2) not CAPRI's form
- **Status:** **fixed**: the nitrate row only with a nitrate limit; absent activities fixed at zero, as CAPRI's regional model has none (their levels were ~1e-6). Tried and dropped: objective scaling (worse), curvature-capped variable scaling (no gain). Remaining AlmostSolved solves are fewer and about half need nothing (IPOPT finds no better point)

<a id="k16"></a>
### K16: Solver noise taken as EU supply

`MarketModule.supply_response` replaced the EU's base supply of a product with the supply module's output whenever it was > 0. In a run on a subset of regions, a product none of them grows comes back as solver noise (~1e-15 kt after K15, ~1e-6 before) and wiped out the EU's supply: the market did not clear in 60 steps, EU prices ran to 1e7 and the next supply solve swung (emission-tax test, IE04: dairy cows 184 -> 715, suckler cows and sheep to zero). Found by the test suite after K15.

- **Effect:** subset runs (tests, regional studies); full-EU runs not affected
- **In 9t:** yes (same rule)
- **Status:** **fixed**: supply below 1 kg (1e-6 kt) counts as none

<a id="k17"></a>
### K17: Reported world raw milk price was the EU's

The world index of a product without bilateral trade is the first region's price ratio, and EU27 is the first region; the EU raw milk ratio was replaced by the dairy block's before the index was taken, so the reported world MILK price moved with the EU's (+32% in Farm-to-Fork). Reporting only: the price signal to farmers is premium x world = the dairy block's price either way.

- **Effect:** reported world MILK price
- **In 9t:** yes
- **Status:** **fixed**: world index taken before the EU's raw milk price is set

<a id="k18"></a>
### K18: Inhibitor relief missing on the mineral fertiliser cap row

The inhibitor on manure (NITR_INH) raises manure N's availability and so displaces mineral N (CAPRI NUTNED_: manure x (1 + share x NMAN)); in the conic model its relief was on the N balance row only, not on CAPRI's mineral fertiliser cap (mineRedu, Green Deal).

- **Effect:** Green Deal mineral N cap
- **In 9t:** no (prototype only: the inhibitor is inside the model since the prototype)
- **Status:** **fixed**

<a id="k19"></a>
### K19: Grassland split counted with the wrong mineral N on the crop-need row

Moving grassland from GRAI to GRAE changes the unit balance's mineral N by -39.9 t per 1000 ha in AT32 (the quantity every crop carries on the row and the accounts apply), the row took the plain fertiliser rate (-3.65). Under Farm-to-Fork AT32 moved 53 kha: the model saw mineral N at 805 t, the accounts -461 t (also PT30 -45, BE34 0).

- **Effect:** crop-need row, mineral N in manure-heavy grassland regions
- **In 9t:** yes
- **Status:** **fixed**

<a id="k20"></a>
### K20: The crop-need row's mineral N and the balance's differ slightly

DE11 under the Green Deal mineral reduction: mineral N read off the regional model's crop-need row (floor x areas - row) is 24,327 t, the reported balance's 24,322 t (+0.02%). Found when the coupled crop-group allocation (K9, option 3) first reported the allocation at the row's totals. Some adjustment the balance applies after the solve (manure-equivalent animal splits, relief, cover crops) enters the row with a slightly different coefficient - not yet traced.

- **Effect:** the crop-group allocation's existence check (made at the row's totals); not the reported indicators
- **In 9t:** yes (small)
- **Status:** **no longer applies** (checked 27 October 2026): in every EU solve the regional NLP drops the crop-need row and solves CAPRI's fertilisation block (NUTNED_, CapriRegionalNLP._fert_block; supply_module `drop = ["crop_need"]` wherever the region has CAPRI's EU fertilisation data), and the conic form with its crop-group allocation check was removed (26 October 2026); mineral N is reported from that block. The row remains only where CAPRI's fertilisation data are missing (outside the EU data), where no allocation is made

<a id="k21"></a>
### K21: The manure spread over the crop groups missed CAPRI's housing and storage losses

CAPRI's fertDistExcr_ distributes v_ManureNPK, the manure N left after the losses in housing and storage and net exports: EXCRET - MTRADE - GASANI - RUNANI, exact in all 268 regions of CAPRI's 2030 reference. The model took excreted N after trade (right for the gross balance, wrong here): 49% too much in the median region; RO22 14.7 kt against CAPRI's 0.44 kt (it exports two thirds and loses most of the rest), DE11 +54%, FRI2 +79%. Hence RO22's allocation failing at its base and, under the Farm-to-Fork N cut, the allocation not existing in FRI2 and IE05.

- **Effect:** crop-group allocation (existence, coupled form, report), the Green Deal mineral cap by crop group (set from the baseline allocation); not the balance
- **In 9t:** yes
- **Status:** **fixed**: n_manure_applied = excreted after trade - CAPRI's loss share per region and animal ((GASANI + RUNANI) / MANN, capri_data/2017/environment/manure_housing_losses_2030.csv, tools/build/build_manure_losses.py, which checks CAPRI's identity) x excretion, plus the N the ammonia options keep (per head at the last recorded solution). RO22 at base: 0.28 kt (CAPRI 0.53 kt at our areas); DE11, FRI2, IE05 within -13 to +14% of CAPRI's priors (our 2030 herds, not CAPRI's). REGISTERED: manure-equivalent animal shifts and endogenous manure trade change the manure spread without the loss share; the nitrate additive's extra excretion likewise **RO22 without manure trade (16-17 October 2026): fixed.** CAPRI's posterior comes from a run where RO22 exports two thirds of its manure and gives manure priors to 7 crop groups; the Farm-to-Fork run trades none (as JRC121368), so no allocation existed at its base. CAPRI recalibrates its priors at its baseline (fert/ferttrm_years.gms: blanket priors of a third of each group's need per source, at least 10% from manure and mineral for the permanent groups, half of grassland's mineral prior moved to manure, accuracy 2, residues 5; the posterior at the baseline's totals is the simulation prior, prep_sim.gms). The model now does the same where CAPRI's posterior has no allocation at the run's own base (InnerFertDist.calibrate; crop need per ha from CAPREG NITF; constants in model_parameters.csv), per manure-trade setting; RO22 then spreads manure on all 17 groups and its allocation exists in baseline and scenario. With manure trade CAPRI's posterior holds unchanged

<a id="k22"></a>
### K22: NL12's regional model has no solution at JRC121368's tiered N target; the warning said the wrong thing

Under Farm-to-Fork the full regional model (feeding, technologies, land rules) cannot reach NL12's tiered surplus target: removing the N row, or lifting any cap on the technology variables, makes it feasible - the target is beyond what every option at its maximum delivers with all land farmed. JRC121368 (sect. 4.3.4) set such regions' cut to the EU average, 36%, and the model does: the target is relaxed and the FULL model solved (shortfall 109 kg N/ha). But the tiered target was tried again at every iteration (about 12 failed solves per run since at least x13), each time warning 'region solved without feeding inside and technologies' - which was not what happened.

- **Effect:** run time, log
- **In 9t:** no (results were right)
- **Status:** **fixed**: once relaxed in a scenario (same target), the region starts from the relaxed target; the warning says what follows (relaxation or, failing it, the reduced model) and the run records which (n_target_relaxed, conic_failed). One warning per run instead of ~12

<a id="k23"></a>
### K23: Vineyards were not carried between projection periods

The projection layer's perennial list used CAPRI's vineyard code TWIN; the model's is WINE.

- **Effect:** multi-year projections only (vineyard area re-optimised each period); no single-year run
- **In 9t:** no
- **Status:** **fixed**: the list is the supply model's PERMANENT_LAND_CROPS; test test_projection_carries_permanent_crops

<a id="k24"></a>
### K24: Food demand elasticities of the cereals were not CAPRI's

The `eta` column of armington_params.csv (non-EU regions, and the EU row where no other source applied) was -0.2 for OCER, CORN, PARI, RYEM, OATS, -0.205 for BARL and -0.039 for SWHE, of unrecorded source; CAPRI's calibrated p_ElasDem (elas_2_1717defaulta) is about -0.5 for these cereals (wheat about -0.2 in the EU, -0.36 elsewhere).

- **Effect:** food part of cereal use responded less to price than in CAPRI; feed use (most of EU cereal use) goes through CAPRI's feed bulks and was not affected
- **In 9t:** yes
- **Status:** **fixed**: tools/build/build_demand_elas_capri.py writes CAPRI's p_ElasDem medians (EU member states for the EU row, the method of the existing oil and cake entries, reproduced as a check; CAPRI's non-EU regions for the others). Farm-to-Fork cereal price index +6.5 -> +6.2% (CAPRI +8), gap 4.50 -> 4.49; Green Deal within 0.2 points  Superseded 24 October 2026: the eta column and the EU override file are gone; demand follows CAPRI's Armington balance (K72, audit M2)

<a id="k25"></a>
### K25: EU import protection on rye, as measured from CAPRI, is 33.8%

The EU row of tariffs.csv is CAPRI's total ad-valorem equivalent ImportP / (Fob + TCost) - 1 (EU27yr19 <- NONEU, 2017). For rye CAPRI reports no applied tariff (TaAppl and TsAppl ~0) but an import price 34% above fob + transport; for oats 1.4%; for OCER 0. Kept as computed, with the same formula as every other EU row.

- **Effect:** EU base price level of rye 210 EUR/t (world 156.9 x 1.338); responses use price ratios, so the level acts through value weights and the EU Armington premium only. CAPRI's own 2030 EU rye market price is 104.9 EUR/t
- **In 9t:** n/a (new market)
- **Status:** **explained (October 2026), no change**: the aggregates' TsAppl is 0, but CAPRI's bilateral rows carry the EU's specific duty on rye, 94 EUR/t (TsAppl, the EU's MFN rye duty is 93 EUR/t), on Russia (320 kt; import price 53 EUR/t above fob plus transport) and other origins, while Ukraine (97 kt) enters at no wedge (preferential access). The 33.8% is that protection averaged over origins, not a calibration term. The model's bilateral flows carry it pair by pair in the per-tonne margin over fob (rye from Russia 58.9 EUR/t: transport 5.5 plus the duty's wedge 53.3); the EU row of tariffs.csv is the aggregate

<a id="k26"></a>
### K26: Sheep and goat milk value counted twice in the 2030 price projection

projection/prices.py moved each livestock product's value by its CAPRI price ratio per market column (sheep milk SHGP.MILK at the cow-milk ratio COMI), then added sheep milk again at the SGMI ratio (a term written before the market column existed).

- **Effect:** 2030 baseline output value of sheep and goats only (median change -2.8 EUR/head)
- **In 9t:** yes
- **Status:** **fixed** with the sheep and goat split: the market column SHGM.MILK takes the SGMI ratio, the second term is removed

<a id="k27"></a>
### K27: Activities could leave their calibration range entirely; Dutch N-target regions forced the least N-intensive grazer up (Farm-to-Fork)

In NL11, NL12, NL13, NL32 the tiered N target is near-infeasible; with CAPRI's fodder equality the grass still has to be eaten, so dairy cows were cut and the grazer with the least N per tonne of grass expanded far beyond its calibration: SHGP before the sheep split (NL32 71 -> 756 thousand head), SHGF after it (NL12 10 -> 2,923, dairy cows to 0; NL32 8 -> 889), about 260 kt more sheep meat, EU sheep meat price -16.6%. Cause: CAPRI bounds every endogenous activity at 0.1 to max(10 x, + 100) its simulation data level (supply/set_supply_bounds.gms, applied by prep_sim.gms); the model had no such bounds (923 region-activities fell below 0.1 x and 13 rose above the upper bound in that run).

- **Effect:** Farm-to-Fork: sheep and goat meat market, milk price, gap 4.53 -> 4.82; Green Deal less affected
- **In 9t:** yes
- **Status:** **fixed**: CAPRI's bounds in every regional model (RegionalSupplyModel.use_capri_activity_bounds; set-aside and fixed activities exempt as in CAPRI; the additive 100 converted from CAPRI's LEVL units to the model's herd units per region and animal, capri_level_ratio.csv: poultry, fattening sheep, bulls, heifers, calves and fattening pigs are counted differently in the two). NL12 and NL32 now prove infeasible at the tiered target and take JRC121368's relaxation (36%); NL12 keeps 268 of 300 thousand dairy cows. Second missing link found with it: CAPRI's lambs (YLAM from SHGM, ILAM into SHGF and SHGM's replacement), now a young-animal balance (tools/build/build_young_animals.py), so fattening sheep need lambs from breeding flocks. Farm-to-Fork: gap 4.82 -> 4.54, sheep and goats -9.5% (CAPRI -9.5%), EU sheep meat +2% and price -1.7% (before: +26%, -16.6%); Green Deal: gap 21.46 -> 21.90, sheep and goats -38.4%, meat prices 2-3 points higher. The remaining corner solutions in NL11, NL13 and IE05 are K29

<a id="k28"></a>
### K28: Three trajectory files were not reproduced by their builders

(1) tools/build/build_trajectory_capri_ref.py re-extracting its source dropped CAPRI's calves aggregate CACR (not in its keep list), so the calves' 2030 yield factor fell back to the components (77 regional entries); (2) capri_cap_premium_2030.csv was an older output of tools/build/build_price_trajectory_2030.py (192 regions, CAPRI's crop codes only), so 56 regions and the model's WINE, COTT, OFIB, OFOD, SETA kept their 2017 premiums in the 2030 baseline; (3) capri_ref_fodder_2030.csv: reported as differing, but the builder reproduces it exactly on a clean rerun (the earlier comparison was made while files were being rewritten).

- **Effect:** (1) none while the stored extract was kept; (2) 2030 baseline premiums of 56 regions and five crops (scenario changes moved by less than 0.05 points)
- **In 9t:** yes
- **Status:** **fixed**: CACR added to the keep list (the rebuilt extract and capri_ref_2030.json equal the stored ones exactly); the CAP premium file rebuilt (identical on every cell the old one had; 1,515 more premium cells applied)

<a id="k29"></a>
### K29: NL11 and NL13 meet the tiered N target only at corner solutions (Farm-to-Fork)

Both are feasible at JRC121368's tiered target (a 69-70% cut of CAPRI's baseline surplus, applied as a percentage to the model's own), so they are not relaxed, but only with N shadow prices of 0.2-2 million EUR per t N (elsewhere 10-50): in NL11 dairy cows, wheat, potatoes, sugar beet, pigs and poultry sit at CAPRI's lower bound (0.1 x), 113 of 163 thousand ha go to set-aside, bulls and fattening sheep at the upper bound; in NL13 milk sheep at the upper bound (x10), potatoes x5. IE05 (N price about 3,000) has its milk sheep at the lower bound and fattening sheep x8.2. JRC121368 relaxed the target "in a limited number of regions where the model is infeasible"; whether CAPRI found these two feasible, and how, cannot be checked without CAPRI's regional Farm-to-Fork results.

- **Measured 11 November 2026 on CAPRI star 3.0's own Green Deal 2030 run** (the project lead's, against its reference; full-EU greendeal2030, damped manure pool prices; not the Farm-to-Fork of JRC121368): NL110000 and NL130000: voluntary set-aside +3.9% and -7.1% against CAPRI's -98% and -100%, sugar beet -17.0% and -6.7% against -2.0% and +1.9%.
- **Effect:** Farm-to-Fork: Dutch and Irish livestock and crop mix; EU aggregates little (NL11 and NL13 hold 0.2% of EU farmland, with IE05 1.6%)
- **In 9t:** yes
- **Measured 3 December 2026 on ckpt12** (the cloud's full-EU Green Deal 2030 at 45edca4, against CAPRI star 3.0's own Green Deal step): NL110000 and NL130000 voluntary set-aside -97.1% and -100% against CAPRI's -98.1% and -100%.
- **Status:** **closed** (4 December 2026, the project lead's decision, 4 December 2026, 17:52: "close f2f issues"): the corners are CAPRI's own mechanism on star 3.0 (its Green Deal step sets the Dutch units' set-aside as the model does); the Farm-to-Fork of JRC121368 is another CAPRI version. Before: open, waiting for CAPRI's scenario results (the project lead's decision, 29 October 2026: kept open with its reference). Needed then: CAPRI's Farm-to-Fork 2030 regional results for NL11, NL13 and IE05: activity levels, the N surplus (SURTOT) and whether CAPRI's solve there was optimal (p_INFES); to be exported with tools/gams/export_capmod_results.gms (run on a CAPRI installation where the scenario was solved); the project lead's installation has none of them so far. Before: **open**: options (a) CAPRI's regional Farm-to-Fork results for NL11, NL13, IE05 to compare; (b) treat a region whose solution needs activities at CAPRI's bounds as infeasible and relax it (a departure: CAPRI's criterion is the solver's infeasibility)

<a id="k30"></a>
### K30: Supply elasticities of permanent crops, vegetables, tobacco, textile crops and table olives were one EU-wide value per crop, while CAPRI's per-country values were in the data unused

utils.calibrate_supply_elasticities held APPL 0.218, OFRU 0.189, CITR 0.184, TAGR 0.216, WINE 0.176, TOMA 0.668, OVEG 0.663 (CAPRI's calibrated values for Spain and Italy, per its comments), TOBA 0.213, OLIV 0.197; these crops are absent from both regional CAPRI sources the PMP reads. capri_own_price_elasticities.csv (CAPRI's calibrated p_ElasSupp per member state, 26 country groups) was loaded but read by no module. The hand-entered values match CAPRI except tobacco (CAPRI 0.44 in every member state).

- **Effect:** supply response of these crops; tobacco half CAPRI's
- **In 9t:** yes (tobacco)
- **Status:** **fixed**: capri_pmp.build_elasticity_table takes the member state's value (provenance CAPRI_COUNTRY) for activities neither regional source covers anywhere: 1,803 region-crop cells (tomatoes, other vegetables, apples, other fruit 241 regions each, textile crops 193, wine 183, tobacco 165, table grapes 145, citrus 88, table olives 65). Olives for oil stay at 0.197: CAPRI's matrix has no olives for oil (calibrate_supply.gms disables OLIV -> OLIO). Norway has no CAPRI elasticities in any source and keeps the defaults

<a id="k31"></a>
### K31: crop_cost_shares.csv: the plant-protection share did not follow its stated method for every crop, and the file had no builder

The method in supply_module (CAPRI's PLAP x UVAG.PLAP over TOIN, area-weighted over the member states) gives olives for oil 0.422 against the file's 0.249, citrus 0.126 against 0.112, grass 0 (CAPRI books no plant protection on grass) against 0.031.

- **Effect:** fallback only: the pesticide and organic instruments use CAPRI's regional PLAP, INPO and FERT per ha (plant_protection_cost.csv); the shares serve 264 region-crops (1,087 kha: Norway's crops, 943 kha, outside the EU instruments' cost file, and other fibre crops, 144 kha, which have no share row)
- **In 9t:** small
- **Status:** **fixed**: tools/build/build_crop_cost_shares.py writes the file from CAPRI's 2017 results (levels as weights, CAPRI's TOIN); other-input and fertiliser shares of every crop reproduce within 0.003 (cotton's row, now textile crops TEXT, is CAPRI's TEXT over all member states and reproduces too), plant protection within 0.01 except olives for oil, citrus, pulses (0.281 -> 0.271) and grass; flowers, nurseries, other marketable and other industrial crops gain CAPRI values (before the supply module's default)

<a id="k32"></a>
### K32: Arable crops in many regions and the 14 Mha of other fodder were on literature elasticities although CAPRI's are in the data

The PMP elasticity source (pmp_own_price_elasticities.csv, CAPRI codes) was mapped to model regions through nuts_crosswalk.json alone, which reaches 140 of 248 regions; the regional PELA file covers 173. Regions in neither (Denmark, Berlin, Saxony, Poland's renamed regions, Finland's, Croatia, Slovenia, the Baltic and island states, among others) or a crop missing from both for a region stayed on the literature defaults: 14.1 Mha of grown arable crops (soft wheat 3.7 Mha, barley 2.0 Mha, grain maize 1.2 Mha). And CAPRI's code for fodder on arable land, OFAR, was not aliased to the model's OFOD, so other fodder stayed at 0.12 everywhere (CAPRI median 1.05).

- **Effect:** arable and fodder supply response in those regions
- **In 9t:** yes
- **Status:** **fixed**: the PMP source maps through the shared region map (region_capri_map.csv: correspondence, fixes, splits and merges), then the member state's national row; OFAR -> OFOD aliased. Grown area on literature defaults: 95.8 -> 69.6 Mha (arable crops 14.1 -> 1.1 Mha), of which grass 51.6 Mha (no CAPRI grass elasticity in either source), set-aside 8.1 Mha (0 by construction), olives for oil 4.7 Mha, minor crops CAPRI has no elasticity for (other marketable and industrial crops, other oilseeds, nurseries, flowers, rice) and Norway

<a id="k33"></a>
### K33: The legacy nitrate-limit instrument reads unsourced per-head N coefficients

SupplyModule.base_n_intensity (the anchor of `nitrate_limit` and `nitrate_limit_delta`, used by the example scenarios in capri_mod/scenarios, not by the Farm-to-Fork or Green Deal runs, which use CAPRI's N-balance target) sums nutrient_coefs.csv's N over all activities, animals included (dairy cows 85, pigs 22 kg per head: no source recorded). The file also held a row for the retired SHGP and a row whose name was garbled (OANI with stray bytes).

- **Effect:** only scenarios using nitrate_limit
- **In 9t:** yes (same rows), not for the CAPRI scenarios
- **Status:** **retired** (27 October 2026, the project lead's decision): the instrument (`nitrate_limit`, `nitrate_limit_delta`, PolicyScenario.nitrate_limit_change), its N_limit row, the Mitscherlich intensity margin it drove (capri_mod/supply/intensity.py, SupplyModel._apply_intensity_margin, base_n_intensity) and the livestock intensity bounds only it read (livestock_intensity_bounds.csv and its builder) removed; nitrogen limits are CAPRI's N-balance target. nutrient_coefs.csv keeps its crop rows (other readers); its animal rows removed (they also entered the supply result's reported nutrient_balance)

<a id="k34"></a>
### K34: The EU-wide crop producer prices (fallback) were of unrecorded source and far from CAPRI's

producer_prices.csv: other vegetables 30.8 EUR/t (CAPRI EU 509), tomatoes 33.5 (394), other fruit 24.4 (889), tobacco 43.8 (3,003), wine 95.5 (1,430), olives 49.5.

- **Effect:** only where a member state has no CAPRI price for a crop (regions use CAPRI's regional or national MPRI); base anchors unchanged by the fix
- **In 9t:** yes
- **Status:** **fixed**: tools/build/build_eu_producer_prices.py, CAPRI's production-weighted EU price

<a id="k35"></a>
### K35: Splitting CAPRI's textile crops by country left gaps

The model's cotton (COTT) and other fibre (OFIB), both CAPRI's TEXT: other fibre crops had no plant-protection cost row (the builder took cotton only; 144 kha on the EU-wide share) and cotton found no fertiliser-distribution prior (the priors were filed under OFIB).

- **Effect:** other fibre crops' pesticide and organic instruments; cotton's crop-group fertiliser allocation (Greece, Spain, Bulgaria)
- **In 9t:** yes
- **Status:** **fixed**: one activity TEXT as CAPRI (tools/build_text_merge.py)

<a id="k36"></a>
### K36: Where the projected herds' fodder use was below the projected fodder output, the baseline missed the projected crop levels, and the difference fell on the most elastic crops

The fodder balance row (CAPRI's SUPBAL_, an equality kept as a narrow band) was made exact at base only when use exceeded output (rhs = max(0, use - output)); with use below output the band forced the fodder area down to the use, and the no-idle-land rule put the freed land on cereals: FI1D other fodder 228 against a projected 258 kha, barley 43 against 33, oats 61 against 48. The baseline calibration then stalled after one round, and its global stop rule (worst drift not falling by 5%) ended the calibration for every region. 43 region-activities ended more than 5% off their projected level (excluding fodder). Made more uneven by K32.

- **Effect:** 2030 baseline of the regions concerned (FI1D, ITF4, ITF5, ITG1, ITI1, LU00 ...); scenario changes are measured from the model's own baseline
- **In 9t:** yes
- **Status:** **fixed**: the fodder row is exact at base in both directions (the projected gap is carried as a constant, as CAPRI's baseline holds its balances); the calibration stops per region, not globally. FI1D, ITF5, ITG1, LU00: every cereal within 0.3% of its projected level after 4 rounds (barley 33.19 against 33.23). Full EU baseline: region-activities more than 5% off their projected level 61 -> 1, more than 1.5% 218 -> 4

<a id="k37"></a>
### K37: Green Deal does not converge with CAPRI's GL food demand: the young-animal markets hit capri-mod's price bound

With the GL (step 2 of docs/dev/archive/MARKET_STRUCTURE_PLAN.md) EU meat prices rise further (beef +82%, pork +112%); the calf and lamb price ratios reach the bound of 5 x base in `_update_young_animal_prices` (capri-mod's guard, not CAPRI's: CAPRI clears young animals inside its market model, yaniMarket_ per trade block) and 16.5% of the young-animal balance stays open, so the outer loop stops at 60 iterations with every other criterion met from iteration ~45.

- **Effect:** Green Deal run unconverged (r15, r16); Farm-to-Fork converges (17 iterations)
- **In 9t:** no (no GL in 9t; the bound is in 9t, not binding there)
- **Status:** **fixed** (19 October 2026): CAPRI bounds young-animal prices at +-10 x (|level| + 10) and allows negative prices (arm/set_start_val.gms, widen_bounds.gms): the bounds 0.2 and 5 x base became a numeric guard of +-50 x base; the Newton step is limited to 30% of the current or the base price, whichever is larger; young animals clear per market as CAPRI's yaniMarket_ (the EU, or each trade block). Green Deal converges: one EU region 30 iterations (997 s; lambs 6.1 x base, calves 5.3 x), two blocks 42 iterations (1,325 s; the East block's calves -0.64 x base, its surplus cannot leave the block). Results within 1 point of the unconverged run except pork price -7.9, poultry -3.9, milk -3.4 points

<a id="k38"></a>
### K38: The Green Deal runs used end-point targets in 2030 and a pesticide yield loss star 3.0 does not have

`--scenario greendeal` ran lnds10 org25 pest50 surp50 (mine00) in 2030; CAPRI's production batch phases the targets (2030: lnds8 org18 pest20 mine13crp surp30; pestRedu reaches 32 only from 2040). And the pesticide cut carried JRC121368's yield loss (10% at a 50% cut), while star 3.0's pesticides.gms calls conventional_io.gms with yield 'off' (PLAP -pestRedu%, INPO +pestRedu%, cover crops pestRedu/2; pestDisaggStage none, so no yield loss and the organic yield gap unscaled). Found when Witzke's batch and the star 3.0 code were read against the runs (19 October 2026).

- **Effect:** Green Deal results: pork price +104.4% (r22) -> +62.8% with star 3.0's pesticide rule (r23_gd_star3pest, 27 iterations) -> +6.2% with CAPRI's 2030 settings (r23_gd2030, 11 iterations, 1,127 s); milk +81.6 -> +64.8 -> +10.9; beef +81.6 -> +66.2 -> +7.9; cereals production -14.2 -> -6.2 -> -5.7; EU N surplus -46.2 -> -46.5 -> -27.9; GHG -32.2 -> -29.6 -> -12.2
- **In 9t:** yes (same settings)
- **Status:** **fixed (settings)**: `PolicyScenario.pesticide_rule` (`star3` for the Green Deal group, `jrc121368` for Farm-to-Fork as the report); `greendeal_2030_scenario()` / `--scenario greendeal2030`; `--scenario greendeal` kept as end-point targets in 2030. Still no CAPRI Green Deal result to validate against (the run at hand, scen_greendeal_2030, is the maximum-mitigation run; capri_data/validation/greendeal_2030/ holds that run despite its name). r23_gd2030: ITC4, AT22, RO41 kept the conic solution where the coupled fertiliser NLP hit its iteration limit

<a id="k39"></a>
### K39: CAPRI's processing functions divided by the wrong price of the non-agricultural good

ProcNQ_ divides its Hessian by DATA(RMS,"PPri","Inpe","CUR"), which CAPRI's market sets to the inflation factor before a simulation (arm/market1.gms: p_infl^(Y-BAS) = 1.019^13 = 1.2772 in 2030); the calibration file stores 1, and tools/build/build_processing_nq.py took that 1 (the dairy and biofuel blocks used 1.2772 from the market dump). With 1.2772 the implied crushing elasticities equal CAPRI's p_ElasProc exactly (DE rapeseed 0.39, soybeans 0.81; FR rapeseed 0.49). The audit's "oil processing does not reproduce p_ElasProc (rapeseed oil -1.9 against -0.72)" was a false alarm: -0.72 is p_ElasDem; p_ElasProc of rapeseed oil is -1.88, what the Hessian gives at the calibration prices (CAPRI calibrates the oils on undeflated PPRI and simulates with INPE: -1.47 in its own simulation, as here)

- **Effect:** crushing and processing responses 1.277 x too strong
- **In 9t:** no (ProcNQ_ came later)
- **Status:** **fixed** (19 October 2026): INPE from CAPRI's 2030 market dump (processing_nq_base.csv), applied to every Hessian term; test_processing_inpe_and_nonEU_feed_are_capris_2030

<a id="k40"></a>
### K40: CAPRI's minimum mineral share (NUTMIN_) on together with the inner fertiliser distribution model

- a combination star 3.0 does not allow: NUTMIN_ enters the regional model only with the inner model off (supply_model_e_list_linear.gms), and prep_sim.gms aborts if the minimum shares are combined with it. The inner model is star 3.0's default (GUI true; Witzke's Green Deal production batch on). K9 had put the floor in with the inner model (option 3) added later

- **Effect:** Farm-to-Fork (all other fixes in, r27): pork price +38.2 -> +33.1%, poultry +28.3 -> +25.3%, sheep and goats -10.8 -> -6.8%, cereal price +7.9 -> +9.8%; gap 4.39 -> 4.38. Green Deal 2030: CAPRI's coupled form needed in more regions (K41)
- **In 9t:** yes (K9)
- **Status:** **fixed**: `RegionalSupplyModel.use_min_mineral_share = None` = as CAPRI (on only with `fert_dist_inside` off); `run_f2f.py --nutmin on/off` forces it; the baseline cache and the run metadata carry the setting Superseded 26 October 2026: `use_min_mineral_share`, `fert_dist_inside` and `--nutmin` were removed with the conic form, the only form where they acted; NUTMIN_ is off, as in star 3.0 with the inner fertiliser model.

<a id="k41"></a>
### K41: The base check of CAPRI's crop-group allocation ran under the scenario's mineral fertiliser caps

Where the allocation does not exist at a scenario solution, the region's base is checked (and its priors calibrated, K21) before CAPRI's coupled form is solved; that check applied the Green Deal's mineral caps by crop group (mineRedu 13crp, set from the baseline allocation at 87% of it), under which the base's own mineral N cannot be placed, and the region was reported "base allocation infeasible (data)" (11 regions in Green Deal 2030 once K40 was fixed: DE91, RO12, RO22, RO42, SE12, SE21-23, SK02, SK04, PT30). Found with SE12: allocation at the base totals exists without the caps, not with them

- **Effect:** those regions kept the conic solution with no CAPRI allocation
- **In 9t:** no (mineRedu is the prototype's)
- **Status:** **fixed**: the base check without the scenario's caps, as CAPRI calibrates at its baseline. Then the coupled NLP solves in ES12, RO12, SE12; IPOPT reaches its iteration limit in PT30, RO42, SE22, SE23, SK02 (conic solution stands, reported). RUN TIME (measured alone on the 2 cores, per-call IPOPT log `CAPRI_FD_LOG`): the coupled solves took ~70% of Green Deal 2030 (r28: 2,539 s; 119 calls, 3,540 s of worker time, half of it in calls that failed after 4-6 tries of 1,000 iterations). Changes: a region whose coupled form failed twice in a row is retried every fourth iteration only; the tries start with what solved the region last time, else the warm start with the adaptive barrier (18-50 iterations where the monotone one ran its 1,000), then the inner model's iterate (every cold success), the generic start last. r32: 1,692 s (-33%), 103 calls; coupled form solved in PT30, RO12, RO22, RO42, SE12; open: ES12, SE22, SE23, SK02 (r28: open PT30, SE12, SE22, SE23); EU indicators within 0.15 points of r28. Tried and dropped: two tries only after a failure (1,623 s, but ES12, RO22, SK02 left open). The failing calls are most of what remains (1,617 of 1,994 s)

<a id="k42"></a>
### K42: An EU ration was still chosen outside the supply models every iteration although feeding is inside them

`_update_rations` solved the external ration QP per region and animal at current feed prices (damped), and its result reached the regional models through the fodder rows (K46)

- **Effect:** see K46
- **In 9t:** yes
- **Status:** **fixed**: with `use_feed_in_supply` (default) no outside choice; the ration state is the last regional solution's feed per head (base ration before the first); `use_ration` still supplies the rations' data; test_rations_are_chosen_only_inside_the_supply_models

<a id="k43"></a>
### K43: Non-EU feed demand: other vintage than the other use blocks, and no feed function for ROW, Korea, Morocco, New Zealand

feed_demand_nonEU.json took FAO_agg 2017 FEDM/DOMM shares and elas_2_1717, only for trade regions identical to one CAPRI region, while GL food demand, processing and biofuels use CAPRI's 2030 calibration; ROW's feed (96% of its soybean cake use) fell on the generic own-price response (armington eta, of partly unrecorded source)

- **Effect:** 7.0% of world use (biofuels and raw milk aside) on that response; EU indicators within 0.3 points (r26_dec_feed)
- **In 9t:** yes
- **Status:** **fixed**: tools/build/build_feed_demand_nonEU.py from data_market_1730defaulta CAL (feed share = FEED / (HCON+FEED+PROC+BIOF)) and elas_2_1730 p_ElasFeed, aggregated from CAPRI's 80 behavioural regions to every trade region, every product with a CAPRI feed function (494 entries, 23 regions): 1.3% left. REGISTERED: Turkey (a CAPRI supply-model region, no p_ElasFeed), Egypt, Algeria, Iran, Saudi Arabia (not CAPRI behavioural regions, K45) keep the generic response (corrected 29 October 2026, K45: EGY and ALG are CAPRI behavioural regions, mapped into ROW with their p_ElasFeed; the four model regions had no data and were removed)

<a id="k44"></a>
### K44: An inert income term and invented fallbacks in the market

Engel elasticities 0.1 / 0.5 / 0.3 multiplied demand by a GDP index nothing ever set (no effect); world price 200 EUR/t, base use 100 kt and demand elasticity -0.25 filled missing data (never hit with CAPRI's data)

- **Effect:** none on results
- **In 9t:** yes
- **Status:** **fixed**: income term removed; missing world prices or elasticities raise an error; a missing base use is zero. REGISTERED: armington eta for products other than the cereals and DDGS/FENI/FPRI is of unrecorded source; it acts on 1.3% of world use (K43)

<a id="k45"></a>
### K45: Egypt's oilseed rows

The market has rows for Egypt (EGY) only for SOYC, SOYO, SUNC, SUNO (1.7 Mt of soybean cake), from capri_oilseed_products_baseline.json, while CAPRI's Egypt is in ROW in every builder of CAPRI's 2030 market (tools/build/recalibrate_trade_2017.py REGION_MAP); DZA, IRN, SAU have no use at all

- **Effect:** possible double count of Egypt's oilseed products; not checked
- **In 9t:** ?
- **Status:** **fixed** (29 October 2026). No double count: every market file maps CAPRI's behavioural region EGY (and
  ALG, both in CAPRI's market region MED) into the model's ROW (food demand, processing, crushing, dairy, biofuels,
  supply elasticities, welfare base); the EGY rows left in capri_oilseed_products_baseline.json are read by nothing
  (its one reader, SupplyModule._cake_index, takes the EU27's cake feed use). Found instead: the model declared EGY,
  DZA, SAU and IRN as trade regions (definitions.TRADE_REGIONS) without any data (no bilateral flows, no use, supply
  or processing; tariff rows of zeros), carried through the market as empty regions; Saudi Arabia and Iran are not
  behavioural regions of CAPRI's (capri_data/shared/rms.csv). Removed with their zero tariff rows: 26 trade regions (27
  with CAPRI's EU blocks); the documents' counts corrected. Results unchanged (to be confirmed by the batch's runs)

<a id="k46"></a>
### K46: The fodder balance's right-hand side moved with the rations

`_fodder_rows` holds the base gap (fodder use - output at the base levels, K36) as a constant, but computed it with the CURRENT ration state: before K42 with the ration chosen outside the models at current prices, after K42 with the models' last feeding. CAPRI's balance (SUPBAL_) carries its baseline. Found by decomposing the Farm-to-Fork change of this batch (K42 alone: beef price +22.9 -> +27.9%, beef animals -17.8 -> -22.2%)

- **Effect:** cattle chain in every livestock scenario
- **In 9t:** yes
- **Status:** **fixed**: the gap from the base ration x base herds. Farm-to-Fork (floor on, r25 -> r27_nutmin): beef price +27.9 -> +21.7%, beef animals -22.2 -> -17.5%, milk +45.0 -> +39.4%, gap 5.47 -> 4.39. Green Deal end-point targets (r24 -> r27): beef price +64.4 -> +41.7%, beef animals -43.6 -> -32.2%, milk +61.4 -> +46.7%

<a id="k47"></a>
### K47: The cattle chain's equilibrium is sensitive to changes outside it

Farm-to-Fork runs that differ only in this batch's processing change (K39) give beef price +21.6 / +27.9% and calves x2.26 / x2.72 (r26_dec_inpe, r25_f2f_nutmin); the beef price follows the calf price. The outer loop stops at the first point within its tolerances (young animals 0.5% of production)

- **Effect:** beef price, herds and milk price in livestock scenarios uncertain by several points
- **In 9t:** ?
- **Status:** **closed** 17 November 2026, as far as measured: (1) the outer loop no longer stops at the first point
  within the young-animal tolerance: CAPRI's stop rule (outer_loop.stop_rule "capri", K79, 28 October 2026) goes on
  until prices and quantities settle; the full-EU Farm-to-Fork run with the cattle splits (k65_cross_full_run, 70b07ae)
  ended at a young-animal imbalance of 0.0004 against the tolerance 0.005, in 14 iterations; (2) the lagged fodder band
  that made the suckler cows drift between iterations was removed on 26 October 2026 (K75, r139); (3) two mini-EU
  Farm-to-Fork runs that differ by a change of the baseline's prices of about 1e-05 (K165's before/after) give the
  same beef price (+3.0%) and EU prices within 2.4e-04 relative; one region switched branch (NL220000, K129's kind)
  without moving the cattle chain. Not tested: a full-EU run from another starting point; the regions with two
  branches stay under K129 (plan item 5)

<a id="k48"></a>
### K48: Young-animal prices against CAPRI's own market run

Check against CAPRI's cap_after_2014 run without voluntary coupled support (tools/run/run_vcs_2030.py). First check (before K46, and with K143's compounding animal premium factors, which overstated the animals' response): calves +15.0% (CAPRI +26.3%), young cattle +3.6 (+4.0), replacement cows -14.5 (-0.2), piglets -0.1 (-0.05), lambs +17.0 (+10.7), beef price +0.4 (+2.2). Re-run 19 November 2026 at 640a4e5 (K143 fixed; cattle member splits with per-sex young-animal markets; converged in 14 iterations, 3,987 s): male calves +18.2% (CAPRI +21.2%), female calves +24.3 (+31.9), young bulls +3.2 (+3.5), young heifers +3.6 (+4.6), replacement cows -0.5 (-0.2), piglets -0.05 (-0.05), lambs +13.2 (+10.7), beef price +2.1 (+2.2). The male calves' price moves 8.7 times the beef price (CAPRI 9.6), the female calves' 11.6 times (CAPRI 14.5): large young-animal price changes (Farm-to-Fork calves x2.2-2.7, Green Deal x5) are CAPRI's behaviour in kind, not a model artefact by themselves. Which of the changes since the first check closed the replacement cows' gap is not separated

- **Effect:** young-animal prices: the calves' price rises less than CAPRI's (male -3.0 points, female -7.6), the lambs' more (+2.4). The test's other indicators: 29, mean absolute deviation 0.49 points, correlation +0.97 (first check: 28, 1.24, +0.85); the largest gaps sugar beet area -2.1% (CAPRI -5.1), soya price +0.6 (+3.3), heifers -1.7 (-0.5). The model's durum and sugar beet prices are not compared: they follow the wheat and sugar markets (K168) and are not in the market's price table the runner reads
- **In 9t:** yes
- **Traced (19 November 2026):** the whole EU's supply models at CAPRI's Green Deal product prices (manure trade held at CAPRI's change; the young-animal markets cleared by the model's own update over the whole EU): the young-animal markets clear close to CAPRI's prices, EU_WEST male calves x2.02 (full run x1.86, CAPRI x2.07), female calves x2.19 (x1.99, x2.33), young bulls x1.28 (x1.23, x1.30), young heifers x1.30 (x1.25, x1.35), replacement cows x1.28 (x1.23, x1.33); EU_EAST male calves x1.33 (x1.27, x1.37), female calves x1.31 (x1.25, x1.50); the EU herds within about 1 point of CAPRI's (suckler cows -28.0% against -28.8). So most of the Green Deal run's gap in the calves' prices comes with its product prices (beef +17.7% against +20.0); the female calves' chain keeps a part of its own (EU_WEST 41% of the gap, EU_EAST 76%)
- **Probed (21 November 2026, dev ec2b1ec):** the whole EU's supply models at CAPRI's Green Deal product prices and,
  this time, its young-animal prices as well (CAPRI's PMRK ratios of A_EU_WEST and A_EU_EAST, held: female calves
  2.338 and 1.499, male calves 2.074 and 1.373, young heifers 1.349 and 1.170, young bulls 1.299 and 1.124, cows 1.324
  and 1.208); capri_comparison.toml; 12 iterations, the outer loop not converged (an indication). Checked first: the
  young animals' values per head are CAPRI's 2030 unit values (UVAG 2030 over the deflator, capri_price_ratios_2030.csv),
  and the calves' base production and use by region are CAPRI's GROF within 0.1 thousand head (seven units). At
  CAPRI's prices EU_WEST has 129.6 thousand female calves more than its reference balance (1.4% of production; male
  calves +183.1, 2.0%), so its market would clear below CAPRI's price, as the full runs do. The surplus comes with the
  herds: EU_WEST's suckler cows -23.7% against CAPRI's -28.0% (416 thousand head fewer lost; France 236, Spain 113: FR72,
  FR51, FR26, FR63, FR62, ES43, ES41 25-33 thousand each), dairy cows -1.3 against -1.7, the calves raised -10.1
  against -12.0, the heifers -9.3 against -11.0 (CAPRI's % changes on its levels; EU_EAST's suckler cows -30.3 against
  -31.8). So the female calves' gap of its own (K48's "chain") is the suckler cows' smaller fall at CAPRI's prices, a
  herd response of the Green Deal step, not the young-animal markets' values, coefficients or clearing. Not traced
  further here: the suckler cows' margin terms in FR72 and ES43 against CAPRI's dataOut breakdown (D_ terms).
  A seven-unit run of the same probe (the units with CAPRI's largest female-calf changes) is not representative: its
  manure pool has seven units, and ES41's suckler cows fell -44.3% there (whole EU -17.3%, CAPRI -22.4%).
- **Concluded (21 November 2026, dev 8859b15):** the same probe on the whole EU with the regional NLP's first-order
  conditions written out for nine units (runs/k48_eu_dec.pkl; capri_comparison.toml, 12 iterations; scratchpad
  k48_dec_probe.py, k48_scow_cmp.py, dual_eu.py), set against CAPRI's own breakdown of its suckler cows (dataOut D_*
  of SCOW, which sum to zero as D_O + D_PREM + D_NUT + D_YANI + D_FEED + D_OBJC + D_PMPL + D_PMPF - D_PROV, D_PROV the
  rows margcr.gms does not report). Per suckler cow, Green Deal less reference, EUR per head in the model's money, model
  against CAPRI (FR72, FR51, FR26, ES43, ES41, ES42, DE21, PT18, IR01):
  - market and premiums +54 to +142 against +60 to +151, 6-20 lower in every unit; in France and Spain 3-5 EUR of it
    is the probe's replacement cows at the block's PMRK ratio (1.324) where CAPRI's suckler cows pay its regional UVAG
    (1.316 and 1.304), the rest, by elimination, the feed (not traced); the premium cut's response is CAPRI's (the
    suckler cows' factor in France 1.104-1.108 against CAPRI's PRME 194.02 / 176.05 = 1.102, in Spain 1.009 against
    1.009);
  - the manure's nutrient value (NUTNED_) +17 to +217 against +22 to +250, 4-35 lower (it follows the N duals);
  - the rows CAPRI's report leaves out (D_PROV; in the model the N-surplus row): -254 to -484 against -310 to -592,
    26-108 EUR less costly in the model. The row's coefficient is CAPRI's (MANN per head, FR72 77.37 kg N); its dual
    is lower. CAPRI's surplus dual is recovered from its own results as the D_PROV change over MANN: the same for its
    twelve animal activities within 1.7% at the median over 238 units (p90 9.2%), so D_PROV is that row. Model /
    CAPRI (EUR per kg N, model money): FR72 3.26 / 4.01, FR51 6.13 / 7.92, FR26 4.90 / 6.19, ES43 4.85 / 6.33, ES41
    4.99 / 5.75, ES42 5.27 / 6.17, DE21 4.74 / 6.25, PT18 3.80 / 4.23, IR01 3.47 / 4.07.
  Over the EU (214 units with a binding target) the dual is 0.83 of CAPRI's at the median, and the suckler cows' gap
  follows it: herd-weighted correlation -0.72 between a unit's dual ratio and its suckler-cow gap (163 units); by member
  state France 0.78 (-21.9% against -28.5%), Germany 0.75 (-15.2 / -20.4), Spain 0.82 (-13.1 / -19.3), Poland 0.77
  (-26.4 / -33.2); Italy 1.00 (-36.7 / -36.4), Finland 0.98 (-17.9 / -19.0).
  Caveat on the probes at CAPRI's prices (this one and that of the morning): after 12 iterations the manure pools
  are out of balance, the EU units' export changes above their import changes by 192 kt N (the
  morning probe 204 kt; the converged full Green Deal run at bb3b592 29 kt), which lowers the duals; the probes'
  herd-weighted suckler-cow gap of 4.8 points is partly that. In the converged full run (bb3b592, the model's prices)
  the dual is 0.89 of CAPRI's at the median, the suckler cows' herd-weighted gap 0.4 points (the beef price's smaller
  rise, +18.6% against +20.0%, works the other way), the correlation -0.66; France -25.1% against -28.5% at a dual
  of 0.82.
- **Status:** **closed** (21 November 2026), explained: the young-animal values, coefficients, the premiums' response
  and the markets' clearing are CAPRI's; the female calves' remaining gap is the herds' response to the N-surplus dual
  below CAPRI's, registered as [K196](#k196). The replacement cows' gap closed in the re-run (19 November 2026)

<a id="k49"></a>
### K49: Diagnosis of the regions where CAPRI's crop-group allocation fails (20 October 2026): not the solver

tools/check/diagnose_fert_dist.py (exact linear feasibility test of CAPRI's inner fertiliser model at the region's solution; dumps with env CAPRI_FD_DUMP) shows that at the conic solution NO allocation exists under CAPRI's constraints, so any solver fails: (1) Green Deal 2030, 7 of 8 failures (SE23, PL41, SK02, ITH5, BG33, BG32, DED5): the conic model's mineral N exceeds the sum of the Green Deal's mineral caps per crop group at the current areas by 0.0-4.1% - the conic model carries only the regional cap; (2) PT30 (Farm-to-Fork base, Green Deal 2030): mineral N <= 0 (-127 t at the Farm-to-Fork base) - the conic crop-need row lets mineral N go negative where manure exceeds need, CAPRI keeps purchases >= 0 (v_netPutQuant <= 0) and each group's mineral flow >= 0.001 x its prior mode; its NUTNED_ is an equality per crop group and nutrient with the over-fertilisation factor fixed at the base, so manure beyond the need is not free in a simulation (corrected 20 October 2026, docs/SUPPLY_MODEL_MAP.md). Both are departures of the conic form from CAPRI's equations

- **Effect:** the regions IPOPT 'fails' in (K41)
- **In 9t:** yes
- **Status:** **resolved by the NLP port**: the regional supply model is CAPRI's own NLP (supply_model.gms) with its fertilisation block inside (NUTNED_ per crop group, purchases >= 0, the over-fertilisation factor fixed), solved by IPOPT; the conic form was removed on 26 October 2026, so the allocation is no longer made after a solve that did not contain it. r164 (Farm-to-Fork, 27 October 2026): no regional solve non-optimal (NL320000 at JRC121368's relaxed target, as the report)

<a id="k50"></a>
### K50: The regional supply model in CAPRI's own NLP form (20 October 2026; docs/dev/NLP_PORT_DESIGN.md)

`CAPRIModel.supply_form = "nlp"` (the default since 20 October 2026, see Status): feeding (REQSE_ equalities, FEDUSE_, QUADRF_), fodder balances as equalities, NUTNED_ for N, P2O5 and K2O per crop group with the inner fertiliser model's FOCs inside, mineral purchases priced at CAPRI's unit values, endogenous manure availability, CAP greening (permGras, ecoSetAside 5%, cropDiv Shannon), the N-surplus target with the purchases, the mineral caps and the organic area target as CAPRI's regulations, ammonia/fertiliser/inhibitor options with CAPRI's loss cascade, the emission tax; LUC transitions after each solve. Calibrated so the base is a first-order point. REGISTERED departures: (1) need multiplier per region and nutrient, on need net of the permanent crops' own residues (model base levels with CAPRI's 2030 coefficients; since 31 October 2026 only where CAPRI's form, the multiplier on the need alone, leaves a permanent group no need of its own: 5 Romanian N cases with manure trade, 10 without, STRUCTURAL_GAPS_PLAN S3); (2) CAPRI's fertiliser calibration (blanket priors, posterior at the model's base) where CAPRI's 2030 posterior admits no allocation at the model's base (RO21, RO22, RO31, RO41, RO42, ES62, HU11 in the 2017 baseline); (3) inner-model dual bound +-1000 instead of +-10 where a tiny crop group needs more (HU11; CAPRI's own workaround is v_fertDistPartialSlack); (4) P and K manure trade follows N trade in the region's proportions (removed 31 October 2026: CAPRI's MANP and MANK markets of their own, STRUCTURAL_GAPS_PLAN S4); (5) one need multiplier per region instead of per technology; (6) Shannon term + 1e-6 kha instead of 1e-10 (IPOPT's bound relaxation); (7) the ecological set-aside rule held at the base where the model's base data do not meet it; (8) LUC solved after the regional model (identical without a LULUCF price; its priors centred on CAPRI's 2030 solution, not CAPRI's observed transitions: STRUCTURAL_GAPS_PLAN S6 item 6, 9 November 2026, to be fixed with the LULUCF carbon port, STRUCTURAL_GAPS_PLAN S13); (9) the conic form's manure-application limit and mineral-N allocation column dropped (not CAPRI's); (10) the group's organic conversion for CAPRI's organic caps is capri-mod's per member state and crop class (the shares of the organic I/O change), weighted by base area; (11) where the Green Deal's mineral caps leave a group's need unmet (IPOPT infeasible), the inner model's duals are widened to +-1000; if that is not enough, the groups concerned are exempted one at a time, those whose need is out of reach under their cap first, with their cap at the baseline mineral N per ha (CAPRI's p_checkSmallMine in minfert_redu_by_crop.gms; CAPRI lists its exempted region x group pairs by hand, capri-mod finds them by solving; K71); recorded as nlp_relaxed ("caps:PERM"); (12) the split columns' manure (dairy, cattle, genetics) reaches ManureNPK_ in the proportion of their manure per head to their animal's (since 9 November 2026 N, P2O5 and K2O at CAPRI's 2030 terms for the dairy and cattle splits, N for genetics: STRUCTURAL_GAPS_PLAN S6 item 6)

- **Effect:** baseline reproduces the base exactly (drift 0.0015 as the conic form). Farm-to-Fork (r38, NLP form): converged in 12 iterations, 1,346 s; mean absolute deviation from JRC121368 5.6 (conic r37: 4.4); pork price +40 (conic +33, CAPRI +43), milk +31 (+38, 1.5), poultry +35 (+25, 18), pigs -22 (-19, -14.5), dairy cows -5 (-7, -10), cereals production -12 (-15, -15), N surplus -29 (-33, -33.5), fertiliser N2O -34 (-40, -40). Green Deal 2030 (r39, NLP form): stopped after 25 iterations, 57 min: Finland's manure pool stays 3.7% out of balance from iteration 6 (conic r32: 16 iterations, 1,692 s); with the pools priced at IPOPT's reduced costs (r40) the pools cleared but the run switched between states for 21 iterations (95 min): BG32/33/42 and HU21-23 alternated between the relaxed and the strict problem from one outer iteration to the next; with a relaxation kept for the rest of the scenario once needed (CAPRI sets its exemptions once, before its solves) r41 converged in 10 iterations, 1,395 s (pork price +9.5 against conic +5.6, milk +11.9 / +10.4, poultry +10.6 / +5.8, pork production -8.5 / -5.3, cereals -3.9 / -6.0, mineral N -29.8 / -33.6, N surplus -26.6 / -28.3, GHG -12.9 / -12.0, NH3 -34.3 / -33.7). Found and fixed on the way (r35, r36: deviation 15.4): the crops' N need was their group's need spread by area (fallow 86 kg N/ha instead of CAPRI's 3.7; GRAE and GRAI alike), the grassland split column had no effect on NUTNED_, and the split columns entering after the first solve were left uncalibrated
- **In 9t:** yes (conic)
- **Status:** **default** (20 October 2026, the user's decision: CAPRI's own form; conic kept as `--supply-form conic`, a cross-check): the NLP form converges for Farm-to-Fork and the Green Deal; it is further from JRC121368's Farm-to-Fork (5.6 against conic 4.4), whose CAPRI version is older than star 3.0, and Farm-to-Fork takes 33 min against the 30-minute budget; (13) a relaxation once needed is kept for the scenario; (14) a warm start is cut at 200 IPOPT iterations and followed by a cold start from the same point. N loss cascade: K51. AD and winter cover in the cascade: K51. Not yet in CAPRI's form: legume share, tillage, urea substitution, 3-NOP, linseed, SupplementPerc_. Under the emission tax the NLP form adopts no nitrate supplement for IE04's dairy cows (conic: 29 kheads): REQSE_ holds crude protein as an equality (CAPRI's simulation model), so nitrate's lower protein requirement pushes grass out of a grass-based ration (the requirement row's dual +200 EUR per unit against the tax gain) 26 October 2026: the conic form was removed (no run had used it since r110; the user's decision); `supply_form` and `--supply-form` are gone.
- **The registered departures measured (23 November 2026, bd00c3a; register DEP-10, item by item):** at the 2030 base (all 221 EU and Norwegian units, base solve) items (1), (2), (3) and (7) act in no unit; (5) makes no difference (CAPRI's multiplier is the same for its technologies); (4) and (9) are removed. The need multiplier kappa is not CAPRI's v_cropNutNeedMultFact: the need per ha is CAPRI's reported need of NUTNED_, which holds CAPRI's multiplicative and additive factors at the base, and kappa closes the model's base flows against it (0.988-1.005, 1.000 at the median). In the Green Deal (9867411) items (3) and (11) act in ES51 and IT31.
- **Item (1b), NUTNED_'s additive need factor (23 November 2026; register DEP-10):** the yields now move only the part of the need that follows DATA(crop, FNUT), (1 - s) r + s with s the additive factor's share at CAPRI's 2030 solution (npk_crop_coefs_2030.csv add_share, median N 0.033, P 0.057, K 0.049; equations/supply_model/nutrients.py NUTNED_needYieldFactor), as CAPRI's fixed v_cropNutNeedAddFact; before, the whole need moved. The decomposition of CAPRI's report reproduces its need per crop (factor left DEFR x 1.015038, grassland DEFR x 1, exact for P and K). In a six-unit Green Deal probe the effect is below 0.1% (mineral N +0.02%, P2O5 +0.06%); ES51's potato cap then needs item (11)'s exemption.

<a id="k51"></a>
### K51: CAPRI's N loss cascade and the storage options of endoLeach (20 October 2026; docs/dev/N_CASCADE_SPEC.md)

capri-mod's ammonia options worked with an NH3-only cascade in which the manure-management options mixed as alternative systems, and the option set had been built for endoLeach off, which capmod has on (capmod/set_global_variables.gms l. 55): the concrete basin (ManStorCon), the low cover on concrete (CovStorLowCon) and the pigs' AirPurCovLowC were missing, and LowEmHous and CovStorHigh lacked the basin's cost. Now: CAPRI's cascade (GRAZN_ ... GASRUNTOTNETF_, capri_mod/supply/n_cascade.py) with its p_Nemidat built from the MITERRA CSVs (tools/build/build_n_cascade.py) drives the options in both forms: the N they keep (GasRunTot) enters the manure applied, the NH3 part the ammonia accounts, the N2O by stage the manure N2O; the endoLeach options with CAPRI's costs, initial shares and maxima. REGISTERED: the initial covered-storage shares not raised to the Nitrates Directive minimum (CAPRI's code does it, its 'ini' reference run does not show it); the Nitrates Directive minimum shares (p_envConst CovStorLow, AmmAppLE/HE) built from CAPRI's nvz.gdx and not applied, as CAPRI's Green Deal settings have NDtech off (below); tillage, buffer strips, biodiversity options and biochar not in capri-mod (their LEACHN_ terms held at CAPRI's reference); the fertiliser techniques' N2OMAN/N2OSYN terms of APPLN_ and GASTOTNETF_ applied outside the cascade; leaching (LEACHN_) and the indirect N2O of leached and run-off N in the accounts, the purchases' part under the tax at the reference leaching share; DEPARTURE (the user's decision): CAPRI's '+ v_ammoAppLeaAgg' in LEACHN_ lowers leaching when low-emission application is adopted, against its own data (p_reducGains LNA Leach -0.24) and its runoff equation; capri-mod subtracts it (n_leaching.AMMAPP_SIGN = "consistent"; "capri" reproduces CAPRI; docs/dev/N_CASCADE_SPEC.md 'Leaching')

- **Effect:** per-head losses of CAPRI's Green Deal reference run with endogenous technologies reproduced to 1e-6 with CAPRI's shares (712 values, DE11 NL22 PL22 DK; test_n_cascade_reproduces_capri); 528 of 532 initial shares of the options within 2e-4 of that run (the other 4: DK dairy, CAPRI's group scaling, applied in build_ammonia_tech_model.py). Farm-to-Fork conic r46 / NLP r45: deviation from JRC121368 4.38 / 5.57 (unchanged), covered storage 9.1 -> 28.5 / 10.5 -> 30.9 % (CAPRI 14 -> 34; before 15 -> 41), ammonia -40.5 / -40.0 (before -42.3 / -41.3; CAPRI -33.0). Green Deal 2030 conic r44 / NLP r43: NH3 -31.5 / -32.6 (before -33.7 / -34.3), other indicators within 0.5 points. With AD and winter cover (NLP, r47 Green Deal 2030 / r48 Farm-to-Fork, against r43 / r45): AD 1.0 -> 2.2 / 3.8% (share weighted by excreted N of the animals with ammonia options); manure CH4 -5.9 -> -7.4 / -13.6 -> -17.0% (CAPRI's Farm-to-Fork -12.2); GHG -13.0 -> -13.2 / -17.1 -> -17.5 (CAPRI -14.8); deviation from JRC121368 5.57 -> 5.76, most of it manure CH4; other indicators within 0.5 points except the Green Deal's sunflower (price +5.4 -> +3.0, production -3.5 -> -2.1); r47 15 iterations, 2,218 s; r48 12 iterations, 2,110 s
- **In 9t:** yes
- **Status:** **fixed** (cascade and storage options; leaching added 20 October, docs/dev/N_CASCADE_SPEC.md 'Leaching'); open: tillage, buffer strips, biodiversity options, biochar. Added later on 20 October: anaerobic digestion (tools/build/build_ad_option.py: CAPRI's cost curve, initial and maximum shares, calibration, CH4 factor QE_AD/QE_NOC; shares as CAPRI reports them, v L(1-G); initial and maximum shares of the four regions and the pigs' cost exactly as CAPRI's run, test_ad_option_reproduces_capri; cattle volatile solids from CAPRI's table, REGISTERED until the run's p_VSER is in hand, cattle costs then -20 to +23% off) with its N effects through the cascade and its CH4 effect in the accounts, applied to dairy cows too (CAPRI as coded has none for them, ad_data_and_cali.gms l. 588: switch `EnvironmentalModule.ad_dairy_ch4 = "capri"`); winter cover in the cascade (CAPRI's v_Miti(CATC, WinterCov) = the catch-crop share, base and under the requirement: 0.35 x share off the runoff from the surface, so it keeps manure N); the Nitrates Directive minimum shares built from nvz.gdx (tools/build/build_nitrates_directive.py, nitrates_directive_min_shares.csv) and not applied, as in CAPRI's Green Deal runs: the minima (p_envConst CovStorLow, AmmAppLE/HE, ManStorCon; ammo_tech.gms l. 2396-2740) and their constraints (ND_ManStor_, ND_ManCov_, ND_AmmAppLE_, ND_AmmAppHE_, supply_model.gms l. 4300-4325) exist only with %NDtech% on, and CAPRI's settings for those runs set it off (pol_input/cap_after_2023/refpol_endotech_all_sup.gms l. 401, refpol_endotech_all.gms l. 402); with ghgTechCali=ini they are zeroed as well. An NDtech switch for other settings is not implemented (the user's decision); winter cover chosen by the regional model in the NLP form (20 October 2026): CAPRI's v_Miti(CATC, WinterCov) with its cost curve (cover_crops.gms l. 336-700: MaxShare from p_coverMax, relSubs case 1, pmpParSqr, pmpParLin; tools/build/build_winter_cover_option.py), the winterCover_ row, the Farm-to-Fork requirement as its lower bound, its BioFix N in the arable residue pool (fertDistCres_) and in the N-surplus row (e_BIOFIX), its share in the cascade's runoff, its crop-residue N2O under the tax (N2OCRO; CO2SEQ is not in CAPRI's taxed GGWP); calibrated so the base share is a first-order point; REGISTERED: the purchases' leaching under the tax stays at the reference leaching share (the share's effect on it is not priced), the winterCover_ row's right-hand side at least the base point's; the conic form keeps the requirement

<a id="k52"></a>
### K52: Interface audit for the README rewrite (20 October 2026)

: things the code does differently from what its names, docstrings or the old README said. (a) Registry scenarios (`run(scenario=NAME)`, capri_mod/scenarios/scenarios.py): `FARM_TO_FORK` is a payment-rate proxy, not CAPRI's Farm-to-Fork (that is `policy.greendeal.farm_to_fork_scenario()`); `FLAT_RATE_BPS` sets nothing different from the baseline; `UKRAINE_SHOCK` applies no price shock (`WORLD_PRICE_SHOCKS` is never read by `run()`). (b) `PolicyScenario.trq_volume_changes` has no effect on results (it changes a handler whose tariffs are not used; the bilateral market's quotas are untouched) and accumulates across runs. (c) A `world_price_shock` run under `scenario="BASELINE"` becomes the cached baseline. (d) `surplus_cut=0` and `biofuel_mandate=0` are read as 0.5 and 1.0 (`x or default`). (e) `pesticide_rule`'s docstring claims a 0.45 factor on the organic yield gap the code does not apply. (f) `CAPRIModel(base_year=...)` does not switch every file (a default bound at definition time; files read from capri_data/2017 directly). (g) `ProjectionResult.increment` was always empty: **fixed** (scenario against baseline of the flat outputs). (h) `flatten_outputs` skipped production and the environmental accounts: **fixed** (EU production and prices, EU environmental totals). (i) `tools/run/run_tests.py` failed on `pytest.mark` and lacked `monkeypatch`/`tmp_path`: **fixed**. (j) `run_all_regions` printed an undefined name on a failed region (verbose): **fixed**. (k) N balance columns are t N, not kt as the dataclass comment and the run summary said: **fixed** (comment, summary). (l) P columns and `organic_area` of the environmental table are never filled. (m) the trajectory's `demand` block is accepted but not applied.

- **Effect:** (a)-(f), (l), (m): interface
- **In 9t:** –
- **Status:** **fixed** 20 October 2026 (the user's decisions): (a) FARM_TO_FORK, FLAT_RATE_BPS, UKRAINE_SHOCK and the unused WORLD_PRICE_SHOCKS removed (CAPRI's Farm-to-Fork: `policy.greendeal.farm_to_fork_scenario()`); (b) `trq_volume_changes` acts on CAPRI's EU tariff-rate quotas in the bilateral market (1000 t per commodity, spread over the exporters' quotas by base volume, base fill kept at the base quotas; `MarketModule._apply_trq_volumes`), a commodity without a CAPRI quota raises an error; the TRQHandler with its hand-entered quotas removed; (c) a shocked run is a scenario against the unshocked baseline; (d) 0 read as given; (e) docstring corrected (the organic yield gap applies in full; CAPRI's 0.45 only with pest_disagg on); (f) a base year other than 2017 raises an error; 2 November 2026 (the project lead's decision): the base year is a parameter of the run, every reader of the model takes it from the run's inputs (folders and file names, the market year's default, the loader's file map), a base year without a data folder stops naming the years with data (capri_mod/tests/test_base_year.py: the 2017 data under the name 2018 load the same); the builders (tools/build) keep 2017; (g)-(k) fixed before; (l) CAPRI's gross phosphate balance (calc_nbalance.gms with PHOF, in P2O5) fills the P columns, and `organic_area` is the area the organic target converts (docs/P_BALANCE.md); (m) a trajectory `demand` factor other than 1 raises an error: the market's demand of a target year is CAPRI's market data of that year, and a demand factor alone has no consistent closure in the calibrated bilateral market (flows and supply fixed)

<a id="k53"></a>
### K53: NLP calibration carried across technology settings

The NLP form calibrates each region once (the base a first-order point) and again only when new columns appear. After a run at other mitigation settings (`endotech`, e.g. ghgTechMYld 0.2, which adds the genet_yld columns) the default baseline kept the other settings' calibration: IE04's baseline adopted genet_eff for the whole herd (found by `test_genetics_not_adopted_at_base` failing only after the emission-tax and endotech tests).

- **Effect:** runs in one process that switch `endotech` settings (tests, batch runs); not the 2030 runs of tools/run/run_f2f.py (one setting per model)
- **In 9t:** –
- **Status:** **fixed** 20 October 2026: the calibration is kept per settings and restored with them (`SupplyModule.set_genetics_effects`)

<a id="k54"></a>
### K54: Market-side findings of the documentation review (20 October 2026)

: (1) `run(market_max_iter=...)` has no effect with the bilateral market (fixed 60 Newton rounds in `_solve_bilateral`); (2) the old premium market structure (`market_structure = "premium"`: SciPy root, tatonnement fallback, EU Armington premium) is still in the code, reached by no run path; stale docstrings (MarketModule, solve(), _dairy_params, DAIRY_TRADED) describe it or older states; (3) every non-EU region's supply uses one own-price elasticity per product (CAPRI's EU median p_elasSupp, else the Armington eps), not region-specific; (4) the crushing margin is evaluated at Armington price ratios for seed, oil and cake, where CAPRI's ProcMargO_ (market_model.gms l. 1118) uses producer prices for oil and cake; (5) Norway's feed bulk prices stay at base (the bulk table covers EU member states only); (6) `fao_market_baseline.json` still read as a fallback for EU self-sufficiency (inert for the traded products); (7) dead code in `_bridge_supply_to_market` (oil yields computed, unused).

- **Effect:** (3)-(5): results; (1), (2), (6), (7): interface and maintenance
- **In 9t:** –
- **Status:** **fixed** 20 October 2026 (the user's decisions): (1) `market_max_iter` is the bilateral solve's Newton rounds (default 60, unchanged behaviour); (2) the premium structure removed (`solve()` is bilateral only; eu_armington_premium, compute_trade_flows, _calibrate_demand_to_supply, _exempt_eu_from_world_calibration, eu_gross_trade removed; eu_gross_trade_supplement.csv archived); (3) each non-EU trade region's own-price elasticity is CAPRI's p_elasSupp ('CAL', elas_2_1717) of its CAPRI regions, weighted by CAPRI's 2017 production (tools/build/build_supply_elas_nonEU.py, supply_elas_region.csv: 772 region-commodity pairs; processed products keep the product value); REGISTERED: own-price terms only (CAPRI's non-EU supply has cross-price terms, p_hessNQSupp) - replaced 29 October 2026 by CAPRI's market supply functions with the cross-price terms (market.noneu_supply_nq, build_noneu_market_supply_nq.py; K98); (4) the crushing margin with the seed at its Armington price and oil and cake at their producer prices (ProcMargO_); biofuel feedstock prices unchanged; (5) Norway's supply models get feed bulk price indices from CAPRI's Norwegian bulks (FEED, ARM1P of NO000000; feed_bulks_no.csv), at the price signal they see; Norway's feed is not in the EU's feed demand; (6) the FAO fallback removed (CAPRI's EU balance covered every commodity it had); (7) the unused oil-yield code removed, fao_processing_splits.json archived

<a id="k55"></a>
### K55: Supply-side findings of the documentation review (20 October 2026)

: (1) when the NLP solve of a region fails, the region falls back to the regional QP without the feeding block (supply_module.py, after `_capri_nlp_solve` returns None), warned and recorded only as `SupplyResult.conic_failed = "nlp:..."`; `metadata["nlp_fallback"]` is always empty (`_nlp_blocks_missing` returns []); (2) `RegionalSupplyModel.fert_dist_inside` and `use_min_mineral_share` (NUTMIN_) act only in the conic form (the NLP form always has the inner model); (3) winter cover is not a choice variable: its share is CAPRI's 2030 catch-crop share or the requirement; (4) the manure pools are cleared as a primal spatial equilibrium (docstring says the dual); (5) stale docstrings (capri_regional_nlp module, capri_nlp.py, model.py qp_solver comment, ammonia_techs REGISTERED note, capri_pmp provenance name, feed/ration NOT YET note); (6) fixed: the manure-trade columns' emission-tax term now carries the indirect N2O of runoff and leaching in the conic form too, so the NLP form takes out exactly what was added (it had left a spurious credit on exports with a tax and manure trade).

- **Effect:** (1): results of regions where IPOPT fails (none in the r47/r48 runs); others: interface
- **In 9t:** –
- **Status:** **fixed** 20 October 2026: (1) where IPOPT fails from every start (warm, previous, cold) the region's solve is done in the conic form (feeding inside) and recorded per region in `metadata["nlp_fallback"]`; only if the conic form fails too does the existing chain follow (JRC121368's N-target relaxation, then the QP without feeding), recorded the same way; (2) a warning when these switches are set in the NLP form; (3) winter cover is chosen in the NLP form (below, K51); (4), (5) docstrings corrected; (6) fixed before 26 October 2026, (1) changed with the conic form's removal: where IPOPT fails from every start and the relaxations (JRC121368's N target, the landscape floor) do not help, IPOPT's last point is kept, warned about and recorded, as CAPRI keeps a non-optimal solve (the user's decision; test_nlp_failure_keeps_ipopts_last_point_as_capri); where the NLP cannot be built at all, the run stops.

<a id="k56"></a>
### K56: Norway in the EU's market and totals (found 20 October 2026)

Norway's seven supply regions (NO01-NO07) were solved with the EU's price signal, and their output was summed into the EU27 market supply (one EU market region: `MarketModule.supply_response` summed every supply-model country) and into the EU totals of the accounts (`env_EU_*`). CAPRI's bilateral data put Norway (NO000000) in the model's ROW, so Norway's base production was in both EU27 and ROW. Size at the 2030 baseline (r52): 0.6% of the model's UAA, 1.0% of GHG, 0.8% of the N surplus. In CAPRI, Norway is its own supply region (msNoEU: no EU policies, no mitigation options) with its own market region

- **Effect:** EU totals and EU market by about 1%; Norway's prices
- **In 9t:** –
- **Status:** **fixed** 21 October 2026 (the user's decision: as CAPRI): Norway is the 30th trade region NOR (CAPRI's market region NO000000, aggregation/defaultA.agg l. 48, 89; RMSSUP = NUTS0, global/fromimpact/sets.gms l. 4355), every per-region market file rebuilt with its builder (ROW loses Norway: ROW before = ROW + NOR now, to the files' rounding); the EU's dairy block and balances hold the EU member states only. Market (CAPRI's RMSSUP treatment): NOR's supply is its supply models' output (fixed within a market solve, anticipated against the prices they saw with CAPRI's p_elasSupp of NO000000, or CAPRI's market supply function with its own Hessian under `market_supply_nq`; ProdNQ_, market_model.gms l. 1529), the base calibrated at it (`_align_sup_base`); its raw milk to its own dairy block, delivered by its supply models (ProdNQ_ note 2, l. 1552); its feed from its bulks following its herds (feedBlkPrice_ l. 951, feedShareEqu_ l. 999; FeedBal_ l. 1018 is for non-RMSSUP only); its young animals in its own market (yaniMarket_ l. 1579). Its supply models see Norway's prices (`price_dev_ms["NO000000"]`, its feed bulk prices, its young-animal prices): a price level of their own relaxed toward Norway's market price with its own adaptive step (as the member states' milk prices; a departure from the EU signal, the first form, dragged Norway's prices with every move of the EU signal and kept full Farm-to-Fork runs from converging, r54-r60), in the outer loop's convergence test with CAPRI's filters (capmod/price_forecast.gms: only products above 10 x p_minAbsProdIterChg = 5 kt; Norway's changes zeroed from the 15th iteration, CAPRI's comment: "Norway reacts very sensitive and seems to jump around"); its last gap is reported (`metadata["nor_price_gap"]`). Norway is out of the EU's market rows and of `env_EU_*` (reported as `prod_NOR_*`, `price_NOR_*`, `env_NO_*`); tools/run/run_f2f.py and tools/check/compare_runs.py sum the EU27 without it. Norway's soya crushing (CAPRI's 405 kt, p_ElasProc 0.582) added 21 October 2026 (tools/build_crushing_nor.py; its rapeseed crushing, 7.6 kt with oil and cake at 1.43 t per t of seed in CAPRI's data, left out); the anticipation elasticity is CAPRI's p_elasSupp of NO000000, as CAPRI's RMSSUP treatment. Norway's pigs fixed 21 October 2026 (evening; tools/build/build_norway_pigs.py): Norway's regions had no pigs because the herd source item is missing, not the data - CAPRI's Norwegian data (res_17NO) have no census total 'PIGS'.'HERD', only SOWS and PIGF HERD, so the EU rule (PIGF = census total - sows, tools/build_pig_split.py) gave zero. Now PIGS := CAPRI's SOWS HERD, PIGF := CAPRI's PIGF HERD (49.8 and 451.4 thousand head, NO000000's totals), through tools/build/build_capri_base.py's region spec (NO01, NO03, NO04, NO05: Eurostat cattle shares of NO08 + NO09 + NO0A, a proxy for pigs, as for all their other items). Norway's PIGF head is therefore CAPRI's fattening place, the EU rows' the census stock of non-sow pigs (DE11: 953.6 census against CAPRI's PIGF HERD 604.1); the per-head coefficients are CAPRI's regional totals over the model's heads, so Norway's base totals are CAPRI's (pork 139.76 kt = GROF PORK of NO000000; manure N 9.18 kt; feed, costs, revenue, premiums, CH4, manure P and K, piglets) and its per-head values are not comparable with the EU's. Every per-head file rebuilt by its builder; EU rows unchanged (tools/build/build_manure_n2o.py would add 29 EU pig rows that manure_n2o_tech.csv does not hold: that file keeps its rows, Norway's unchanged). The market needs no change: per product, NOR's supply is its supply models' output where they produce it (`supply_response`, `_align_sup_base`), so pork switched from CAPRI's market supply function to the supply models by itself; piglets clear in Norway's young-animal market (yaniMarket_ per RM); its feed bulks follow its herds with the pigs. The ammonia options' cost basis found on the way is K63 (fixed the same day). Norway's pig census (22 October 2026, afternoon; the project lead's request, with SSB's 2020 county file of pig places): NO01, NO03, NO04, NO05 now share NO08 + NO09 + NO0A's sows and fattening pigs by Statistics Norway's county census of 1 January 2017 (capri_data/sources/ssb/ssb_pigs_county_2017.csv, from SSB's own file ssb_husdyr_fylke_2017_original.csv downloaded by the project lead - tables 03710 / 03791 - by tools/build/build_ssb_pigs.py: breeding pigs, fattening pigs; county sums = SSB's national totals; the earlier transcription from ssb.no matched it in every cell) instead of Eurostat's cattle shares (NO05 0.36 of the pool's pigs against SSB's 0.09-0.10, NO04 0.42 against 0.54-0.56); the 2020 file (places by 2020 county) agrees (NO04 0.537, NO05 0.091, NO01 + NO03 0.372) but cannot separate NO01 from NO03, so the 2017 table is the source and the 2020 one the check. Per-head coefficients are per territory group, so only the four regions' herds and piglet net exports changed (the rebuild checked file by file); test_norway_pig_split_follows_statistics_norway. Without Norway's regions in a run NOR is an ordinary region at CAPRI's base. Tests: capri_mod/tests/test_norway_market.py

<a id="k57"></a>
### K57: Three Dutch regions not in CAPRI's form under Farm-to-Fork (found 21 October 2026)

NL11, NL13 and NL32 (ranked 11th-14th by CAPRI's baseline N surplus, just below JRC121368's nine capped regions) get the full tiered N target (NL13: 65.5 kg N/ha against 141.7 at the 36% cut). IPOPT finds no point of CAPRI's form at it (Infeasible_Problem_Detected or Maximum_Iterations_Exceeded at 3,000 iterations, from every start) in every scenario iteration, and the conic form (a convex approximation, which meets the target) stood in. Present since the NLP form became the default: the pre-merge version (r52) fails on NL13 the same way but did not record it (warning only); the fallback log (K55) made it visible (r54-r63: 12-25 fallbacks per region per run). Each failed attempt also cost up to 3 x 3,000 IPOPT iterations per iteration.

- **Effect:** three regions' results in the conic form; run time
- **In 9t:** –
- **Status:** **fixed** 21 October 2026: in the NLP form, where CAPRI's form fails at the tiered target, JRC121368's rule for regions whose target "generated infeasibilities in the model" (sect. 4.3.4: the EU-average cut, 36%), which the model already applied when the conic form failed, is tried in CAPRI's form first; kept for the scenario (sticky, as before); recorded in `metadata["nlp_fallback"]` ("... -> CAPRI's form at JRC121368's relaxed target"); if CAPRI's form fails at the relaxed target too, the conic form at the tiered target as before. REGISTERED: IPOPT's infeasibility is local, not a proof; these regions now get a looser target than the conic form reaches. Test: test_nlp_form_takes_jrc121368_relaxation_where_the_tiered_n_target_fails until 15 November 2026: since K157 NL32 meets the tiered target in CAPRI's form and no Dutch region run alone needs the relaxation (K157); the path stays, without a test case

<a id="k58"></a>
### K58: NLP form: degenerate multipliers in the calibration made the problem badly scaled and its solutions path-dependent (found 21 October 2026)

The calibration (`CapriRegionalNLP.calibrate`) fits the multipliers of the rows and bounds active at base by least squares and puts what remains in the activities' linear terms. Where a row and a bound are active on the same variable with opposite signs (grassland_lo: land_GRAS - GRAS <= 0, with land_GRAS at its lower bound) any pair (lam, -lam) fits; the unregularised fit returned 6e13 for IE04, and grass's linear term took it (GRAS 5e10 EUR/ha in IE04, 8e16 in NL13 in the pre-merge version): an objective gradient of 1e14, IPOPT's scaled tolerances meaningless, and solutions that depended on the path. Found when a mathematically equivalent rewrite of the loss cascade changed IE04's carbon-tax response (suckler cows 370 against 315 kha).

- **Effect:** every NLP-form run before the fix (how much each region moved depends on the path; Farm-to-Fork r65 -> r67 in CHANGELOG)
- **In 9t:** –
- **Status:** **fixed** 21 October 2026, in two steps: CAPRI's land rents fixed as the land balances' multipliers at the 2030 market year (docs/dev/LAND_RENT_CALIBRATION_PLAN.md: D_AREA of CAPRI's 2030 reference, land_rents_2030.csv), as CAPRI's calibration takes them (cal_land_nests.gms, prep_cal.gms), and for any other undetermined pair a ridge term (CAL_RIDGE 1e-10 on the scaled multipliers) picks the least-norm multipliers where the fit leaves them undetermined; the fit's residual is unchanged (IE04 7e-10), GRAS's term 604 EUR/ha, both cascade forms give the same solution (315 kha), IPOPT 61 iterations instead of 174. DEPARTURE (stated to the user): CAPRI takes the duals of its calibration solve, unique at the solver's basis; the least-norm choice stands in for that where the fit is degenerate. Test: test_emission_tax_in_supply_follows_capri

<a id="k59"></a>
### K59: Histosol fallowing never happened (found 21 October 2026)

The fallowed area F was on the upper land row only (crops + F <= land) while the mirrored lower row (land <= crops) left it out, so F <= 0 wherever the pair is tight - the arable and permanent rows always. CAPRI's Farm-to-Fork run fallows 2 -> 9% of the histosol area; capri-mod 0.

- **Effect:** Farm-to-Fork and Green Deal: histosol N2O and CO2, land use
- **In 9t:** yes
- **Status:** **fixed** 21 October 2026: F on both rows (crops + F = land; `_histosol_columns`). Same test as K60

<a id="k60"></a>
### K60: The grassland land row was not an equality (found 21 October 2026)

Under CAPRI's LandBalNoSlak_ the arable and permanent rows hold activities - land at the base use on both sides; the grassland row's upper side kept the land data's headroom (IE04 173 kha, NL13 6.5 kha): grass could grow onto it at no land cost, the base had no grass land rent (its upper row slack, the lower binding), and the calibration's multipliers were degenerate there (K58).

- **Effect:** grass and cattle responses in regions with headroom
- **In 9t:** –
- **Status:** **fixed** 21 October 2026: the upper row at the base use too (`_land_augment`). Test: test_land_rows_are_equalities_and_histosol_fallow_keeps_its_land

<a id="k61"></a>
### K61: PMP cross terms: structure not CAPRI's, and CAPRI's group curvature not at its size (found 21 October 2026)

CAPRI's QUADRA_ (with GRPLEVL_) has cross terms only through the crop groups' levels (CERE, CER2, OILS, OARA, FARA); permanent crops, vegetables, grass and animals have diagonal terms only. capri-mod's PMPCalibrator gave every other pair a uniform term (0.05 / (n - 1) x sqrt(Q_ii Q_jj)) and used PELA cross terms outside the groups (all 312 permanent-crop pairs in ES61).

- **Effect:** substitution between crop groups and the other activities
- **In 9t:** –
- **Status:** **structure fixed** 21 October 2026 (`PMPCalibrator.CROSS_TERMS = "capri"`): cross terms only between two crops of CAPRI's groups (OFOD mapped to FARA as CAPRI's OFAR), linear terms recalibrated so the base calibrates. tools/check/pmp_cross_term_check.py (CAPRI's decomposition experiment): six regions at +20% on the cereal prices, every group's response within 0.06 points across CAPRI's structure, the previous one and the diagonal only - with capri-mod's caps (|term| <= 0.05 sqrt(Q_ii Q_jj), rows at most half their diagonal) the cross terms are too small to matter. **CAPRI's own 2030 terms in hand** (21 October 2026, exported by the project lead: tools/gams/export_pmp_2030.gms, tools/build/build_pmp_2030.py, tools/build/build_pmp_capri_2030.py; docs/PMP_CAPRI_2030.md): `SupplyModule.pmp_source = "capri2030"` (run script `--pmp capri2030`) puts CAPRI's crop matrix (technology terms collapsed per crop, group terms on the groups' levels, at full size) into every region at the 2030 market year; the default since 22 October 2026 (the project lead's decision); capri-mod's own calibration with CAPRI's recipe as `--pmp recipe` (tools/build/build_pmp_recipe.py; Farm-to-Fork deviation 4.75 against 4.62 with CAPRI's terms and 5.30 with the elasticity calibration). Austria's crop supply elasticities with CAPRI's terms are close to CAPRI's own simulated ones (rapeseed 9.7 against 12.4, barley 3.0 against 3.4; elasticity calibration 2.6 and 0.9). Animals' herd terms, feed slopes and the land market's 2030 terms covered (21-22 October 2026, night), the intensity splits' curvature at 2030 too (22 October 2026, afternoon: tools/build/build_intensity_q_2030.py). The recipe (22 October 2026, afternoon) carries CAPRI's land-nest adjustment (p_landNestElasContrib, posterior land-type elasticities recomputed from CAPRI's land matrices) and 14 years of inflation at 2017 (inferred from CAPRI's CAPREG terms): within 5% of CAPRI's terms 80.5% at 2030 and 89.6% at 2017 (76.8% and 87.1% before); remaining differences in docs/PMP_CAPRI_2030.md

<a id="k62"></a>
### K62: Member states' milk price step: CAPRI's step weights tried and not kept (21 October 2026)

CAPRI's price forecast passes the weighted average of the last iterations' prices to the supply models (define_stepWeights.gms: 0.55 / 0.30 / 0.15). Applied to the member states' raw milk prices (option `milk_ms_step = "capri"`) in a full Green Deal 2030 run (r73), Spain's milk signal swung between +0.32 and -0.21 and its gap was still 0.34 at the 9th iteration (0.03 at the 6th with the adaptive step, r71): the weights average market prices that themselves swing with the herd, a cobweb they do not damp; the adaptive step halves its weight on every reversal. **Departure from CAPRI, kept**: the adaptive step (default `milk_ms_step = "adaptive"`). The remaining two-cycle of Portugal's milk price (r71, gap 0.005 / 0.03 alternating) is reported, not fixed

- **Effect:** iterations of the Green Deal run
- **In 9t:** –
- **Status:** **superseded**: since the K75 fix CAPRI's price forecast is the default for every price, member-state milk included (outer_loop.price_update "capri", 26 October 2026; r140, r142 converge); the separate milk option `milk_ms_step` was removed on 27 October 2026 (the adaptive step stays with price_update "adaptive")

<a id="k63"></a>
### K63: Ammonia options: costs per model head instead of per animal place, and poultry's costs per animal instead of per 1000 animals (found 21 October 2026, while adding Norway's pigs)

(1) CAPRI prices its ammonia options per place, places = activity level x DAYS / 365 in CAPRI's units (GHG_Mit_Cost_); `stock_factor` in ammonia_tech_model.csv is DAYS / 365 per CAPRI level unit. The model applied it per model head, while the N an option saves is per model head (manure N per head): where the model's heads differ from CAPRI's level units (capri_level_ratio: fattening pigs ~0.5, bulls ~0.4, heifers ~0.2, fattening sheep ~0.5, poultry 250-1000) the options cost ratio x CAPRI's per unit of N saved (DE11 fattening pigs: 294 thousand places from the model's heads against CAPRI's 604). (2) CAPRI's unit for hens and other poultry is 1000 animals; ammo_tech.gms multiplies the per-animal investment of housing and air purification (l. 153-157) and every extra input demand (l. 640-643) by 1000 for them; tools/build/build_ammonia_cost_curves.py did not, so poultry's housing and air-purification costs were 1000 times too low per CAPRI unit. For poultry the two errors largely cancelled (their options stayed at CAPRI's initial shares); for cattle other than cows and pigs (1) did not: at the 2030 baseline bulls' and heifers' shares were up to 0.37 off CAPRI's initial shares (DE94 bulls' covered storage 0 against 0.37)

- **Effect:** adoption of the ammonia options at base and under N targets (Farm-to-Fork, Green Deal)
- **In 9t:** yes
- **Status:** **fixed** 21 October 2026: `RegionalSupplyModel._manure_techs` divides stock_factor by the animal's capri_level_ratio (one place for the conic and NLP forms); the builder applies CAPRI's x 1000 (ammonia_technologies.csv and ammonia_tech_model.csv rebuilt: only HENS / POUF and LAYS / BROI rows change). At the 2030 baseline (FRH0, DE94, NL22, ITC4) every non-poultry share is within 0.04 of CAPRI's initial share (before: 0.37), poultry housing and air purification at theirs. Poultry's storage covers and spreading options left their initial shares at the baseline (up to 0.43, ITC4 broilers' covered storage, CAPRI 0). **Cause found and fixed** 22 October 2026 (afternoon): not the costs. CAPRI's simulation adds costsavings0 to each option's linear cost term (ammo_tech.gms l. 3366-3379: the marginal v_Miti.m of its calibration run with the shares held at the initial ones, set_miti_bounds.gms l. 160-176), so each option's marginal net cost at its initial share equals its marginal benefit there, and CONOPT, starting at the calibrated point, stays. capri-mod's NLP calibration nets the same residuals (CapriRegionalNLP.calibrate, dabat; checked: ITC4 residual 1.4e-9), but with the poultry options' small slopes against the N they keep, the base is a saddle along the options' joint direction (storage cover x spreading through the N reaching the field), and IPOPT's interior start left it. Now, as the conic form does (techs left out without an N row, re-solved without them when the row is slack): `RegionalSupplyModel.amm_fix_without_policy` holds the options at their base shares in a regional NLP solve without a policy incentive on N (no N-surplus row, no mineral cap, no emission tax) and re-solves with them held where the N-surplus row is slack. At the 2030 baseline every option in ITC4, DE94, FRH0, NL22 at its initial share (before: poultry up to 0.43 off, others up to 0.04). Under a policy incentive the options move as before. Tests: `test_ammonia_option_cost_is_per_place_of_the_models_heads`

<a id="k64"></a>
### K64: Market reported 'not converged' at a residual of about 1e-6 (21 October 2026)

The bilateral market stops at a largest relative excess-demand residual of 1e-7 (`_solve_bilateral`, tol); in the Farm-to-Fork and Green Deal scenarios its last rounds stay at 1e-6 to 3.5e-6 (TOBA, SUNF: tobacco and sunflower seed, thin markets) after 100 rounds (raised from 60), so the run summary says 'MARKET NOT CONVERGED: [scenario]' while the outer loop converges (prices and quantities move by less than its tolerance). A residual of 3.5e-6 of a market's volume does not change any reported figure at the precision reported

- **Effect:** the flag in the run summary
- **In 9t:** –
- **Status:** **fixed** 22 October 2026 (afternoon): not a thin market's slowness. Traced in a Farm-to-Fork run (tools: the bilateral trace by region): the whole residual sat in Norway's tobacco row - Norway's supply models returned 6.4e-6 kt of tobacco (the solver's interior on an activity without a base level), and Norway has no base production, so no trade flow could take it (S - flows = 6.4e-6 for ever). CAPRI has no variable for an activity without a level at the calibration point (v_actLevl only where p_technFact is set); `RegionalSupplyModel.absent_output_cleared` reports the solver's residue on such activities (|level| <= 1e-4) as zero. A bound row holding them at zero was tried first and dropped: it degenerated the fertiliser block of the NLP form (EL62 fell back to the conic form, eleven regions relaxed their mineral caps, the run took 82 minutes). Farm-to-Fork r86: the market converged in every scenario solve, no flag; 12 iterations, 32 minutes

<a id="k65"></a>
### K65: Cattle member splits and per-sex young-animal markets do not converge yet (22 October 2026)

CAPRI optimises its replacement heifers (HEIR) and its calf activities (CAMF, CAFF, CAMR, CAFR) on their own, and clears young animals per sex (INPANI_: male and female calves, young bulls and heifers). Both were built (split columns per CAPRI activity with bound rows and PMP block E' diag(q) E; per-sex balances; tools/build/build_cattle_intensity.py, build_young_animals.py, build_animal_pmp_capri_2030.py --splits), but in the Farm-to-Fork 2030 run the young-animal markets did not reach their tolerance (0.005) in 25 outer iterations: r89 diverged (male calves x 8, female -1); with the splits' response added to the price update (r90) the imbalance fell only from 0.052 to 0.033 in 6 iterations, the male-calf price creeping up 4% an iteration; a Broyden update of the price Jacobian (r91) made every good oscillate; an own-response scaling (r92) left the imbalance at 0.035-0.05. Cause: the price update predicts the supply response from the PMP terms alone (Q^-1), which ignores the constraints that bind (feed, land, N, the split members' bounds)

- **Effect:** (until 17 November 2026) the model's default left them off (`RegionalSupplyModel.use_cattle_member_splits = False`; pooled young-animal markets and the animals' herd terms of the intensity pairs, the validated state of r86 / r87); with them on, results are not usable
- **In 9t:** –
- **Status:** **open**, narrowed 23 October 2026 (night). The price update now takes each region's response from its solved NLP (`CapriRegionalNLP.response`: the implicit-function theorem on the KKT conditions, in the active rows' null space; `RegionalSupplyModel._yani_response`), on by default with the member splits. Checked: against finite differences on FRH0 the cattle goods' own responses agree within 1% (piglets within 20%); a price change reaches the regional objective as predicted. On 12 regions the markets reached 0.005 in 8 iterations (PMP terms: 0.016 after 8). The full Farm-to-Fork run (r96) still did not converge: the male calves' price rose to 6.1 x base and the female calves' fell below zero (-0.37) before the imbalance swung back up (0.03 -> 0.21). Under Farm-to-Fork the EU is short of male calves (fewer dairy births, fattening barely lower) and the calf activities hit their zero bounds, so the response nearly vanishes and the sexes' prices run apart. Next: compare the per-sex calf use and its flexibility with CAPRI (the calf activities' own PMP terms, CAPRI's per-sex young-animal prices in its Farm-to-Fork results, tools/gams/export_capmod_results.gms) before judging whether such prices are CAPRI's equilibrium or a defect here. Off by default. **Deferred, 23 October 2026**: CAPRI's own per-sex Farm-to-Fork results, needed to judge the prices, do not exist on the project lead's installation; it stays a DEPARTURE from CAPRI's setting (docs/dev/DEPARTURES_FROM_CAPRI.md) until the divergence is understood from the model itself (the calf activities at their zero bounds). **13 November 2026**: the project lead agrees to bring the replacement heifers, the calves and the per-sex young-animal markets to CAPRI's setting where possible; scheduled after the premium module's port. Retried the same evening on CAPRI's own path, which did not exist when r89-r96 ran (22-23 October): since K75 (24 October) the young-animal markets clear inside the market model (yaniMarket_ with the market supply Hessian's young-animal rows, measured per good: the per-sex table holds CAPRI's seven goods YCAM, YCAF, YBUL, YHEI, YCOW, YPIG, YLAM), the outer loop passing the prices on as the products'. Mini-EU Farm-to-Fork with supply.use_cattle_member_splits (mini_k65_splits): converged in 14 iterations (7 with the pooled goods), young-animal imbalance 0.0033 (tolerance 0.005); EU_WEST female calves 1.55 x base, male 1.19 (pooled 1.34), young heifers 1.10, bulls 1.03; the Farm-to-Fork indicators within 0.4 point of the pooled run. Full-EU Farm-to-Fork (full_f2f_k65, 13 November 2026, evening; not saved): the market supply Hessian measured in 2,157 s (1,882 without the splits); CAPRI's stop rule on prices and quantities met from iteration 15 (largest change then 0.002%), the market balances within 5e-9, but the young-animal imbalance fell by a near-constant 2.9% per iteration (0.111 at the first scenario iteration, 0.022 at the 6th, 0.0096 at the 28th, 0.0051 at the 49th) and the run reached its 7,180 s limit in iteration 50, just above the tolerance. So the splits converge on the full EU, but about 35 iterations after the prices and quantities have settled (14 iterations without them). Next: which good and market lag (the young-animal detail per iteration on the mini-EU run), and why the market's clearing corrects only 3% of the imbalance per step (a price at its bound, or the market's young-animal response far above the supply models'). The default stays off.
Diagnosis on the mini-EU Farm-to-Fork with the splits (14 November 2026, night; the young-animal markets' state written per iteration, scratchpad k65_diag.py): converged in 14 iterations; the first scenario iteration opens gaps of 20-31% (EU_WEST male and female calves, the young heifers and bulls), closed to under 2% by the fifth; then the EU_EAST young bulls and heifers hold a gap of 1.3-3.1% for five iterations (young bulls -2.0, -2.4, -1.8, -1.6, -1.4%) while the market clears them at almost the prices the supply models saw (young bulls 0.9743 against 0.9747): at the seen young-animal prices the market's clearing (yaniMarket_ with the measured Hessian, recalibrated to the supply models' latest net supply) attributes the gap to the product prices' change through the Hessian's cross terms, and the supply models' response to those prices does not close it. To test next: the cross terms of the young-animal rows against the supply models' response between iterations, and a re-measured Hessian at a scenario iteration (market.hessian_scenario_iter; CAPRI's practice is a question for CAPRI's developers in Bonn). Tried 14 November 2026 (morning; the same mini-EU run with market.hessian_scenario_iter = 2): worse. The EU markets follow the first run to the third scenario iteration (calves 25.3% then 19.1% instead of 10.2%), then Norway's young-animal market, with its Hessian measured again at the scenario's state, moves away (the largest gap Norway's at every iteration from the fifth: young animals -93%, -272%, -236%, -196%, calves -176% to -180%); not converged after 14 iterations, stopped by the run's time limit at 4,800 s (the first run: 14 iterations, 656 s). So a scenario-state Hessian is not the way to close the EU_EAST gap; the cross terms remain to test.
Measured again 17 November 2026 at 70b07ae (after K155-K164), with a recorder that changes nothing in the model
(scratchpad k65_cross.py: per outer iteration the supply models' young-animal response from their solved NLPs,
res.yani_dnet, against the market's H_YY; the products' cross term H_YP dP; the cleared and the forwarded prices).
Mini-EU Farm-to-Fork with the splits: converged in 7 iterations (14 on 14 November); the market's own response H_YY
and the supply models' differ by 1-7% on the diagonal (EU_WEST female calves 422 against 392-394, young bulls 2,462
against 2,456; EU_EAST 73.4 against 73.2), the cross term is small, 60-90% of the cleared price change is forwarded,
and the imbalance falls by a factor of 2-3 per iteration. So the hypothesis that the market's young-animal response
is far above the supply models' does not hold at this code. **Full-EU Farm-to-Fork with the splits
(k65_cross_full_run): converged in 14 iterations, 4,634 s** (13 November: not converged in 50), every regional solve
optimal; the young-animal imbalance 0.156, 0.060, 0.036, 0.024, 0.014, 0.009, 0.006, 0.0037 (below the tolerance at
the 8th scenario iteration), 0.0004 at the 14th, which CAPRI's stop rule on prices and quantities set. Final price
ratios: EU_WEST female calves 2.75, male 2.54, young heifers 1.45, bulls 1.41, cows 1.54; EU_EAST 1.32, 1.34, 1.12,
1.11, 1.21 (the sexes' prices no longer run apart, as in r96). Which change since 13 November removed the slow mode
is not isolated. Next: the same run without the splits at the same commit (full_f2f_pooled_70b07ae), to measure the
splits' own effect on the Farm-to-Fork results before the default (DEP-4) is reconsidered.
**Fixed, 17 November 2026** (the project lead's decision): `supply.use_cattle_member_splits = true` by default,
register DEP-4 closed. The splits' own effect, measured on the mini-EU Farm-to-Fork at the same commit (70b07ae;
mini_before without, k65_cross_run with them, both 7 iterations): every compare_runs.py indicator within 0.1 point
(beef animals -25.9 against -25.8%, dairy cows -8.3 both, beef price +3.0 both); young-animal prices EU-wide calves
x1.34 (female) and x1.25 (male) against x1.36 pooled, young heifers x1.06 and bulls x1.04 against young cattle x1.07.
The full-EU run without the splits planned for the comparison was not made (the project lead, 17 November: the
mini-EU pair is enough; the full-EU effect shows in the next Green Deal run).

<a id="k66"></a>
### K66: Farmland expands under the per-hectare N target more than in CAPRI (found 23 October 2026)

The Farm-to-Fork N target is per hectare of current farmland, as CAPRI's e_SURTOTHa (supply_model.gms l. 1463-1475 with e_MINFERT l. 1289: the surplus items divided by the land types ARAC, FRUN, GRAS), so an extra hectare dilutes the surplus and the land market supplies it. EU UAA +5.3% (r94) against CAPRI's +3% (JRC121368 sect. 5.1.1: set-aside 1.5, nutrients 0.8); in regions where the target binds at a very high price the expansion takes all forest and other land (BE33 +71%, N dual 2235 EUR/kg; BE32 dual 4.6e5, NL23 6.6e5). FRH0's set-aside 5 -> 708 kha is this: +243 kha of land, all set aside. JRC121368 capped nine regions at the EU average cut where its model was infeasible; the model caps the nine highest baseline surpluses and relaxes any region where its NLP fails, but BE32, BE33, BE35, NL23 are feasible here only through land conversion

- **Effect:** land use, regional N surplus and herds in the regions concerned; EU UAA
- **In 9t:** –
- **Measured 3 December 2026 on ckpt12** (the cloud's full-EU Green Deal 2030 at 45edca4, against CAPRI star 3.0's own Green Deal step): EU UAA +1.2% against CAPRI's +1.26%.
- **Status:** **closed** (4 December 2026, the project lead's decision, 4 December 2026, 17:52: "close f2f issues"): the land expansion under the per-hectare N target is CAPRI's own on star 3.0; the Farm-to-Fork of JRC121368 is another CAPRI version. Before: open, waiting for CAPRI's scenario results (the project lead's decision, 29 October 2026: kept open with its reference). Needed then: CAPRI's Farm-to-Fork 2030 regional results for land use: per NUTS2 unit the land types (ARAC, GRAS, FORE, OLND, the land market's p_aLU / v_landTypes levels) and the land rents; to be exported with tools/gams/export_capmod_results.gms (run on a CAPRI installation where the scenario was solved); the project lead's installation has none of them so far. Before: **open**. CAPRI's regional Farm-to-Fork results do not exist on the project lead's installation (23 October 2026), so the comparison planned here cannot be made. Checked instead (r97): the expansion is broad, not from the capped or extreme regions (regions with N prices of 1-10 EUR/kg give +3.1 of the +6.0 points of the land types' farmland, regions above 100 EUR/kg 0.7); forest falls 16.7 Mha (about 10 to farmland, 7 to other land, through the cross terms of CAPRI's own 2030 land-type matrix); the land market is CAPRI's Trustee_land form with ARTIF fixed and the total-land row an inequality (both would make it expand less). Next: the share of the landscape-feature floor and of the N target, by runs without each (tools/run/run_f2f.py --targets lndscpTarg=0 / surpRedu=0)

<a id="k67"></a>
### K67: Breeding options without CAPRI's maximum share (found 23 October 2026)

CAPRI caps every breeding option (GENET_YLD, GENET_EFF, GENET_REP) at MaxShare 0.002 unless %fixGenet_eff_to_iniValues% is off (envind/breeding.gms l. 65-77; only CAPRI's agora policy files set it off) and lowers it to the max calibration run's level where smaller (l. 375-379; that run holds 0.001999 for GENET_EFF everywhere). tools/build/build_genetics_effects.py used MaxShare 1, so under Farm-to-Fork higher ruminant efficiency covered 79% of non-dairy ruminants (JRC121368 Table 17: 9%)

- **Effect:** adoption of genet_eff and genet_yld
- **In 9t:** –
- **Status:** **fixed** 23 October 2026: column max_share in genetics_effects.csv, applied by the endotech setting fixGenetToIni (1 in star 3.0's and the JRC121368-era reference files, as CAPRI's default). Effect (r97, Farm-to-Fork 2030): higher ruminant efficiency 0.2% (was 78.7%), higher milk yield 0.0% (was 15.5%, Table 17 15%); mean deviation from JRC121368 4.97 (was 4.62), mostly the milk price (+25.2 against +20.9; CAPRI +1.5) and enteric methane (-10.6 against -11.9; CAPRI -14.6). JRC121368 Table 17's genomics shares came from an earlier CAPRI version without the cap; with the setting off (fixGenetToIni 0, as CAPRI's agora files) the earlier results return. Also found on the way: the builder read the cattle file's member-split rows for the heifers' eligible share (0.97 instead of 0.13); it now reads the intensity pair's row only (the delivered file was built before those rows existed, so no run was affected). Sub-items fixed 23 October 2026 (late): (F2) the options' PMP slope nets CAPRI's cost-saving drop between its ini and max calibration runs, max[floor c, c (relSubs1 - relSubs0) - (costsaving0 - costsaving1)] (breeding.gms l. 447-458, low_n_feed.gms l. 265-272, line_nitr.gms), the drop from CAPRI's runs per model head (column dsav of genetics_, lownfeed_ and supplement_effects.csv; tools/lib/_capri_costsavings.py; `RegionalSupplyModel.use_option_costsaving_drop`); the former registered deviation had its reasoning reversed (leaving the drop out counts the model's own curvature on top of the planned slope); (F3) CAPRI's cost floors (2 and 20 EUR) are per animal place, now converted per model head (stock factor / capri_level_ratio, as the ammonia options, K63); (F4) adoption of the animal options reported as share of the eligible herd in livestock units (CAPRI's LEVW; livestock_units.csv), baseline from the baseline run, the MaxShare ceiling shown (results['adoption_lu'], tools/check/compare_runs.py). Effect: see CHANGELOG 23 October 2026 (late), runs r99 / r100

<a id="k68"></a>
### K68: A bare SupplyModule.run did not reproduce the base (found and fixed 23 October 2026)

In DE11 it gave 71.3 kha of wheat against a base of 91.2. Cause: the land market charged CAPRI's calibration rents on the land columns (the land rows' dual at the base is the rent), but the activities' linear terms were calibrated without that rent. Until the proxy removals, a 1% shadow-price stand-in and recovered duals had hidden this. The NLP form recalibrates its linear terms at the base and absorbed the difference, so model runs reproduced the base; the plain path, without rations, did not. Fix: the activities' linear terms carry rent x land use, as in CAPRI's first-order conditions at the calibration point (prep_cal.gms, cal_land_nests.gms; RegionalSupplyModel._land_augment). The bare solve now reproduces the base: DE11, DE14, FRH0 and ITC4 are within 0.01 kha on every crop

- **Effect:** –
- **In 9t:** –
- **Status:** **fixed**. The NLP form's calibrated linear terms are pinned by the base, so model results should not change; the next reference run checks this

<a id="k69"></a>
### K69: Activities with no base level entered freely, and the Farm-to-Fork 2030 runs stopped converging (found and fixed 23 October 2026)

r103 and r105 stopped at 25 iterations, with the EU sugar price cycling with period three. The traced run r107 showed Estonia's sugar beet (no level in CAPRI or the base; an unsourced 500 t/ha yield) jumping from 0 to 171 kha. In r105, 88 zero-level activities entered, against 19 in r101. Cause: once the literature elasticities were removed, a zero-level activity without a CAPRI elasticity had only the inert curvature 1 and, with absent_activities_fixed = false, no bounds. Fix, CAPRI's rule that an activity without a level has no variable: absent_activities_fixed = true is now the default. Two inconsistencies that had made the NLP fail with it were fixed: (a) the crop-diversification index took the logarithm of fixed columns (NaN in 24 regions); (b) the permanent-grassland rule applied to a grassland of 3.5e-11 kha (EL62-64 infeasible); both now use the same threshold, ABSENT_LEVEL. The EE00 SUGB yield was set to 0. Reference run r110 (default settings): converged in 11 iterations (27 min), no conic fallbacks. Against r101, every EU aggregate is within 0.8 points

- **Effect:** Farm-to-Fork 2030
- **In 9t:** –
- **Status:** **fixed** (see K71 for the mineral caps)

<a id="k70"></a>
### K70: Data files that no builder reproduces as they are (found in the tools inventory, 23 October 2026; fixed 24 October)

Four cases: (1) `supply_elasticities_regional.csv`: it is CAPRI's PELA 2005 own-price slice (`sources/intermediate/estnlp/pela_own_price.csv`) with CAPRI's upper-bound rule, cell for cell; new builder `tools/build/build_supply_elasticities_regional.py` (`--check`: reproduced). (2) The files patched in place by several builders: new driver `tools/build/build_patched_inputs.py` runs build_crop_economics_2017, build_eu_producer_prices, build_animal_yields, build_dairy_trade_params, build_demand_elas_capri, build_feed_byproducts, build_feed_demand_nonEU in that order (feed_demand_nonEU must follow feed_byproducts, which resets FENI/FPRI); `--check` on a copy reproduces yields.csv, producer_prices.csv, armington_params.csv and every other file the steps write (values within 1e-9). (3) `manure_n2o_tech.csv` rebuilt with build_manure_n2o: the old file lacked 29 AirPurCovHigh rows for pigs in 15 EU regions (BE10, CZ01, DE30, DE50, DE60, DK01-05, ES63, ES64, FI20, LT01, LT02) that ammonia_tech_model.csv offers; every other row equal; the Norway guard in build_norway_pigs is now empty. (4) `compare_qp_solvers.py` wrote to the repository root (fixed: capri_data/validation/). Not covered by any builder (see K72): 146 of armington_params.csv's 248 cells and the livestock rows of producer_prices.csv

- **Effect:** reproducibility of these inputs
- **In 9t:** –
- **Status:** **fixed** (the rest under K72)

<a id="k71"></a>
### K71: More regions needed the Green Deal mineral-fertiliser caps relaxed (found 23 October 2026; fixed 24 October)

r110 relaxed every cap to 1.1 x base in FI19, FI1C, BG32, BG33, BG34, BG41, BG42, HR03, HR04, LT01 and widened the duals in NL12. Cause, traced in BG33: the organic area target. CAPRI's organic_minfert_redu.gms caps each crop group's mineral N at baseline x (1 - the group's conversion); Bulgaria's permanent-crop target is 79.5 points (CAPRI's organic_targets.gdx, PECR), so PERM's cap falls from 10.4 to 2.1 kg N/ha, while its need net of own residues is about 7 kg/ha effective N and its manure prior is near zero (0.002 kg/ha, so the manure flow's bound, 1000 x the mode as CAPRI's prep_sim.gms, allows about 2 kg/ha). The group's need is out of reach whatever the duals. Relaxing PERM alone makes BG33 solve; no other group does. The same holds in CAPRI's own structure (same priors, bounds and targets); CAPRI's runs handle such cases with hand-listed exemptions (minfert_redu_by_crop.gms, p_checkSmallMine, PERM among them in IT31, EL24, PT18). Why r101 did not need it: with absent activities free (absent_activities_fixed false), zero-level permanent crops in the PERM group (CITR, OLIV, TABO in BG33) could enter with no need and enlarge the group's capped area. Fix: the blanket 1.1 x relaxation is gone (caps_relax_factor removed); after the widened duals, groups are exempted one at a time, those whose need is out of reach first (_nlp_cap_shortfall), at their baseline (fertiliser.exempt_cap_factor = 1.0, CAPRI's no-backsliding level), with CAPRI's duals first, and the set pruned to the smallest that solves. Single-region Farm-to-Fork tests: PERM in all BG and FI regions; PERM+ROOF in HR04 and LT01; PERM+PULS+ROOF in HR03 (before pruning); NL12 none

- **Effect:** mineral N on the exempted groups
- **In 9t:** –
- **Status:** **fixed**; full-run result: r111 (CHANGELOG 24 October)

<a id="k72"></a>
### K72: armington_params.csv: cells without a builder (found 24 October 2026, K70 check)

With every cell blanked, the builders refilled 102 of 248. The eta column (a generic demand elasticity, round numbers of unrecorded source for about 30 products) was removed on 24 October 2026 with the files that only it needed (eu_demand_elas_overrides.json, fao_demand_own_elas_eu.json, tools/build/build_demand_elas_capri.py): the market's demand is CAPRI's Armington balance (HCON + FEED + PROC + BIOF, each with CAPRI's function or fixed), so no generic elasticity is left (audit M2). The sigma and rho2 columns were removed the same day: the market reads CAPRI's p_rhoArm1/2 from armington_rho.csv, so they were unused. The file now holds eps only (EU market supply where CAPRI's EU p_elasSupp file has no value, PROXY_AUDIT S176 note); eps of about 30 products has no builder; also without a builder: the livestock rows of producer_prices.csv

- **Effect:** EU market supply (eps) where used
- **In 9t:** –
- **Status:** **fixed** 29 October 2026 (batch 5): the last inputs without a builder, the ten livestock rows of
  `producer_prices.csv` (DCOW 869.4, BCOW 844.05, BULL 1400, HFRS 900, CALV 300, PIGS 905, PIGF 844.72, LAYS 688.2, BROI
  748, OANI 8; origin not recorded), removed: no model code reads an animal's EU producer price (the supply models'
  livestock revenue is CAPRI's output value per head, `livestock_output_value_coef.csv`, and replaces price x yield
  for every animal; the other readers take crops only), to be confirmed by the batch's gate runs. ("The last inputs without a
  builder" held for the cells of armington_params.csv and producer_prices.csv only: a census of every file a run reads,
  K101, found 17 more.) Earlier steps: eta,
  sigma, rho2 removed 24 October 2026; eps and the file removed 29 October 2026. eps acted
  on no result: it was read only for the EU rows of the 28 products without CAPRI's EU p_elasSupp, and every one of
  them has its EU supply set afterwards in the same market step (PARI, SUGR, WINE, OLIV by CAPRI's market supply
  function, the measured Hessian; oils and cakes by crushing; the dairy products by the dairy block; BIOE, BIOD, DDGS
  by the biofuel block; FENI, FPRI by MaprFeed_) or has no EU production (PLMO, COFF, TEAS, COCO); a mini-EU run with
  eps doubled equals the run without, to the last digit, in every regional activity and price. Those products now get
  no own-price anticipation in the EU rows (MarketModule.supply_response); armington_params.csv, its loader and
  build_dairy_trade_params (which wrote only eps, for the regions without a dairy block, the four empty regions of
  K45) removed, build_feed_byproducts writes no eps. Left: the livestock rows of producer_prices.csv without a builder

<a id="k73"></a>
### K73: Market: differences from CAPRI that no register listed (CAPRI-claim audit, 24 October 2026)

Ten findings M1-M10 in docs/dev/ARCHITECTURE_REFACTOR.md section 5.1 (table docs/dev/audit/market_claims.csv). Largest likely: M1, consumer, processing and crushing-margin price changes formed on dom0 (world price x (1 + AVE)) instead of CAPRI's Arm1P0 / PPRI0 (Cpri_, ProcNQ_, ProcMargO_); M2, EU-average FAO_agg own-price elasticities replacing the non-EU p_ElasDem in every region; M3, non-EU feed demand without CAPRI's FeedNQ_ and energy balance. Smaller: EU feed bulks and raw milk fixed within a market solve (path only), Norway's feed rho above CAPRI's cap of 2.0, welfare reported in EUR million labelled billion, the crushing floor called ProcFudge_, dairy processing fixed, tariff changes on the exporter price only

- **Effect:** market prices and quantities in scenarios (M1-M3, M6, M9, M10); reporting (M7)
- **In 9t:** –
- **Status:** **fixed** (29 October 2026, batch 6 gate: every finding M1-M11 fixed and run). History: Fixed 24 October 2026: M1 and M8 (run r112), M2 (r113, the Armington balance), M11 raw milk cleared per region (r115, added to the audit), M6 (r117). Fixed 24 October 2026 (evening): M10 (tariff on price + transport per importer region), M7 label and base price; M5 implemented (raw milk per member state inside the market), run pending. M7's welfare report ported 27 October 2026 (docs/WELFARE.md; reporting only). M9 (dairy processing as CAPRI's ProcNQ_) fixed 28 October 2026 and accepted with the gate of batches 2 and 3 (r181). M3 ported 29 October 2026 (the project lead's decision of that day: arm/feed_conv.gms ported; CAPRI's FeedNQ_ and FeedBal_ in the market, market.noneu_feed_nq; batch 6), run pending. M4 (path only). M4 implemented 29 October 2026 (batch 6: CAPRI's feedBlk_ in the market, market.feed_bulk_in_market; the elasticities from the market supply Hessian's FEEDBLK rows), run pending
  Gate of batch 6 (29 October 2026): M3 and M4 run in Farm-to-Fork 2030 (r188: converged in 10 iterations; prices up to +0.9 points from r186, quantities within 0.3) and Green Deal 2030 (r189: converged under CAPRI's rule in 21 iterations; prices up to +0.4 points from r187, mean absolute deviation from JRC121368 8.63 against 8.65). Closed
  Batch 8: step F (Norway's raw milk inside the market, market.sup_milk_in_market; the baseline demand recalibration
  registered) and the claims table's 17 unsourced rows resolved (four removed as dead code, the rest registered as
  fallbacks, guards or numerical devices); step F's results with the batch-8 gate runs

<a id="k74"></a>
### K74: Supply: differences from CAPRI that no register listed (CAPRI-claim audit, 24 October 2026)

13 findings S1-S13 in docs/dev/ARCHITECTURE_REFACTOR.md section 5.1b (table docs/dev/audit/supply_claims.csv). Largest likely: S1, the animals' feed-cost change counted twice with feeding inside (net revenue and the NLP's feed purchases); S2, organic and mineral caps merged by min() where CAPRI's crop-specific mineral reduction overrides the small groups; S3-S4, the organic and pesticide other-input cost rules; S5, the fertiliser and inhibitor options' cost base and slopes

- **Effect:** livestock in every scenario (S1); Green Deal crop and fertiliser results (S2-S12)
- **In 9t:** –
- **Status:** **fixed** (closed with the batch-8 gate, 30 October 2026). History: fixed 24 October 2026: S1 (run r114). Implemented, not yet accepted (runs r116, r117 do not converge in 25 iterations, see K75): S3-S4 and the plant-protection / other-input part of S11 (CAPRI's regional input changes on every activity, the organic crops' fuel top-up, CAPRI's organic crop set; two CAPRI code errors corrected with parity switches, DEPARTURES_FROM_CAPRI; the other-input cost per ha was about 20% low, without its unit value). Fixed 24 October 2026 (evening; run pending): S5 (the options' cost on the N purchases, CAPRI's curvature with the saving term), S6 (need follows yield as fertned.gms, not sqrt), S7 (yield-dependent inputs, define_inputs.gms), S8 (the grassland rule's calibration dual), S9 (catch crops on the ecological set-aside row), S10 (idled histosols on the landscape floor; the diversification limit lowered under the floor). Fixed 27 October 2026 (branch supply-audit, run pending): S12 (the mineral N tax and soil N2O on CAPRI's MITERRA loss fractions). S13 (the elasticity calibration path) removed 28 October 2026; S12 and S13 accepted with batch 1 (runs r177, r178). Fixed 28 October 2026 (batch 2): S2 (CAPRI's small groups keep the mineral reduction's cap, replacing the organic one). The claims table brought up to date with S1-S13 (28 October 2026). S5's last part (28 October 2026): the inhibitor on manure's saving term added behind supply.fert_slope_with_saving, off as the mineral options' (K77 departure); its maximum share found in CAPRI (ghgMiti.gms l. 115-119). The PMP calibrator's elasticity cap and share term reach only 14 cells (set-aside below 50 m2 in Belgian and Dutch regions). Open: the pesticide yield-loss crop list (S11, jrc121368 rule only) **29 October 2026 (batch 8, K74 review):** S11 fixed: the pesticide yield loss on CAPRI's pesticideCrops (every crop activity but the idled histosols, conventional_io.gms l. 51-53) instead of an unsourced 23-crop list, the fodder crops and set-aside not reached (registered); the claims table's 19 remaining unsourced or unverifiable rows resolved: three fallbacks no unit reached removed (over-fertilisation factor, active technologies, the applied manure P/K ratio: now errors), the winter cover bound CAPRI's MaxShare (equal in every unit), the PESETA and yield-gap maps verified (CAPRI's own CEN fallback), the crop-diversity groups verified (OFOD = OFAR + ROOF one group, registered), the rest registered as guards, solver devices or reconciliations with their reasons. Closed with the batch-8 gate (30 October 2026: Farm-to-Fork r190 converged in 13 iterations, Green Deal r191 in 22; no non-optimal regional solve kept)

<a id="k75"></a>
### K75: The Farm-to-Fork runs with CAPRI's Green Deal input changes (the supply audit's findings S3 and S4) did not converge: a warm-started NLP stuck at a worse point (24 October 2026)

Runs r116 (audit findings S3/S4) and r117 (S3/S4 + M6) stop at 25 iterations with Portugal's member-state milk gap at 0.0055 (tolerance 0.005). The trace (r117t) and a per-solve dump of Brittany (r117e, CAPRI_NLP_TRACE=FRH0) show the cause. At the 10th scenario iteration the warm start (IPOPT from the previous primal-dual point, small barrier) ended at a worse stationary point of Brittany's non-convex problem (per-head feeding): pigs, broilers and hens at their lower bounds, dairy cows 473 against 691 thousand, objective 9% worse, reported Solve_Succeeded. Every later warm start stayed there. A cold start solves each of those problems to the other optimum (final iteration: dairy cows 705, objective -6.394e7 against -5.858e7 kept); from ten starts the final problem has one optimum. The French and Portuguese milk loops restarted from the jump and Portugal's then drifted with the beef price. The S3/S4 input changes made the jump happen but are not its cause

- **Effect:** r116, r117 not usable as results
- **In 9t:** –
- **Status:** **open, narrowed (24 October 2026).** Done: CAPRI's structure, market.market_supply_nq = true and young_animals.in_market = true (the young-animal markets cleared inside the market with the products, through the market supply functions with young-animal rows and columns, measured once per baseline: 50 shocks, 49 min, cached). Found on the way: raw milk's ratio in the trade system is the pooled world ratio, not the dairy price the supply models see; through the Hessian's milk column it held the young-animal markets off balance (now taken at the models' price, MarketModule.NQ_PRICE_AS_SEEN). Run r123: the young-animal imbalance falls to 0.0004 by the 15th iteration (r119: stuck at 0.001-0.002 with the calf price rising every iteration) and the beef signal reaches 0.191 there (fixed point about 0.197-0.199); at the 25th iteration the results equal r119's within 0.1 point. Still not converged: Portugal's member-state milk gap stays at 0.0053-0.0068 (its signal and target falling together by about 0.003 an iteration), and from the 15th iteration the calf price creeps again (+0.001 to +0.006 an iteration, imbalance 0.0004 -> 0.0026) while a few regions move every iteration (BE32 calves, BE33 suckler cows, EL51). Diagnosed further (24 October 2026, evening): r124 (shocks at the final state) - Portugal's milk response is normal (+ dairy cows) and the EU calf response 5554 against the Hessian's 6169, so the market supply functions are accurate; r125 (regional herds in the history) - suckler cows fall linearly in FRK1, FRD1, IE04 and FRG0 (2-3 thousand head an iteration) at constant grassland; r126 (price_relaxation 1.0) - 'converged' in 13 iterations while still drifting (beef 18.8 against 19.8 at r123's 25th): a stopping rule on per-iteration changes, not a fix; r127 (the four drifting regions plus BE33, PT20, PT11 re-solved six times at the final prices) - identical to 3 decimals (PT11 suckler cows 42.220 -> 42.218): no solver creep. The drift is the outer loop's own slow mode (the anticipated responses against the young-animal and member-state milk prices), not the regional solves; next: the outer loop's update of those prices (M5's raw milk in the market solve is a candidate for Portugal's loop). 25 October 2026 (runs r129, r130; M5 on, the Hessian measured from the baseline's state, K76): the convergence tests are now recorded per iteration (outer_history[...]['conv']). From the 9th iteration every test passes except the member states' milk gap, 0.0052-0.0055 against 0.005, held by Portugal alone: each iteration its dairy-block price comes out 0.0053 below the price its models saw, the signal falls 0.0026, and the next block price again 0.0053 below. Portugal's delivered milk rises (0.905 -> 0.920 of base, iterations 9-25) while its milk price falls (1.434 -> 1.392): the Azores (PT20) add dairy cows (63.5 -> 68.6 thousand) against the falling milk price, the other Portuguese regions shed a few. With the EU's suckler cows falling about 12 thousand per iteration and the young-animal imbalance held at 0.0015-0.0017, this looks like the cattle sector's slow mode (calves scarce, dairy cows the calf supply) seen in Portugal's small dairy block, not a milk-price loop of its own. The mechanism, measured in r130 (iterations 14-25): the EU calf market stays short by 24-38 kt (net - reference, of about 22,500 kt), and the market raises the calf price by about 0.005 of base each iteration; the supply models' calf net balance then moves by -1 to +11 kt, where the Hessian's own response (6,168 kt per unit of price ratio, measured at the baseline) predicts about 30 kt. The realised response is 0-10% of the measured one (young cattle and replacement cows likewise), so each iteration the market clears a gap that the models do not close, and the calf price creeps with no end in 25 iterations; the imbalance itself (0.0015-0.0017) is inside its tolerance. CAPRI clears the same way with a fixed p_hessNQSupp, so a gain mismatch of this kind would show there too (not checked). Options, for the user's decision: (a) a secant correction of the young animals' own response from the observed responses (beyond CAPRI); (b) the Hessian measured again at the scenario's state (CAPRI measures it once per baseline); (c) accept, with Portugal's milk test (0.0052-0.0055) reported. 25 October 2026, option (b) tested (run r132, market.hessian_scenario_iter = 8; r131 discarded, the Hessian was not built, see CHANGELOG): the Hessian measured again at iteration 8 (62 min) changes the calves' own response by -10% (6,232 -> 5,626, as r124) and calves x beef from -1,278 to -3,040; the run is r130 again within 0.003 of the calf ratio (1.5903 against 1.5897 at the 25th iteration), the calf price creeps +0.004-0.005 an iteration from the 13th, Portugal's milk gap 0.0052-0.0053: not converged. (b) does not fix K75: the market's supply function is close to the models' response to a calf price shock, the realised response inside the loop is not. Lead, seen again in r132 (iterations 12-25): the EU's suckler cows (BCOW) fall 8,571 -> 8,417 thousand, about 12 thousand an iteration, and calf fattening (CALV) 18,958 -> 18,881 from the 15th, while the calf price rises 1.542 -> 1.590 and beef 0.1375 -> 0.1435: the cow that sells calves shrinks as calves become dearer; cause not yet known (a wrong-sign response or another term moving each iteration). Remaining choices for the user: (a), (c), or a diagnosis of the suckler-cow response first. 26 October 2026: (b) back off (market.hessian_scenario_iter = 0, CAPRI's); the user chose the diagnosis first (run r135 traces FRD1, FRK1, IE04), the comparison of CAPRI's price averaging (r136, r138) and CAPRI's stop rule recorded every iteration; a secant/Anderson update of the supply-market fixed point was tried after the fix (r143) and removed: no iterations saved (docs/dev/ARCHITECTURE_REFACTOR.md 6.0b). Diagnosis (r135, 26 October 2026; FRD1's NLP problems of iterations 12 and 25 from the trace, re-solved with one part of the problem from iteration 12 at a time): prices, limits and the nutrient data move FRD1's suckler cows by less than 1 thousand head; the constraint matrix moves them by 36.3 of the 35.8 thousand head lost, through the fodder band rows alone (FGRA +23.4, FMAI +10.1, FOFA +2.4). In the NLP form CAPRI's fodder balance SUPBAL_ is the equality with the feed columns (FEDUSE_); the conic form's other side, the '_band' row, stayed in the problem with the animals' fodder per head from the ration state, i.e. the previous solve's feeding (heifers' maize 21.93 -> 22.22 t per head over iterations 12-25, rising every iteration). It binds (slack 0), so each iteration's feeding tightens the next iteration's fodder constraint: a lagged constraint that CAPRI does not have, and a slow mode of the loop of its own. Fix: supply.nlp_fodder_band_dropped = true (the band rows dropped in the NLP form; false restores them); the base is reproduced exactly either way (5-region check). The market supply Hessian's cache key carries the setting. Full Farm-to-Fork run with the fix (r139, 26 October 2026): **converged in 12 iterations** (r135: not in 25), the EU's suckler cows stable at the end (-0.2 to -0.6 thousand head per iteration, before -12 to -38), Portugal's milk gap 0.0018, one Dutch region at JRC121368's relaxed target (before five); mean deviation from JRC121368 over 20 indicators 4.44 (r135: 4.83), with beef price +20.6% (CAPRI +24), beef animals -20.5% (-18), beef production -14.8% (-14), sheep and goats -10.7% (-9.5), cereal production -15.5% (-15), UAA +3.1% (+3); further from CAPRI: pork price +18.0% (+43, was +23.5), poultry -12.0% (-16.5). CAPRI's own stop rule would still go on at the 12th iteration (14 rows above 0.05%: Irish potatoes 2.7%, Latvian oats 1.3%, French olives swinging at some iterations): open as K79. **Fixed** (r139); the price-step comparison on the fixed code is under way (r140 onward)

<a id="k76"></a>
### K76: The market supply Hessian's measurement left the baseline's regional models in another state (found and fixed 24 October 2026)

The price shocks of `_market_supply_hessian` warm-started each regional NLP from the previous shock's solution, and so did the final base re-solve that was to leave the models as they came. In DE11 it ended at another stationary point of the non-convex problem (12 kt off; the next baseline 2% less wheat); the measured terms came from drifted points too

- **Effect:** a scenario run right after a measured Hessian (a run with a cached Hessian re-runs no shocks: r122-r127 not affected in their scenario's start; the Hessian they read was measured with the chained warm starts)
- **In 9t:** yes
- **Status:** **fixed** 24 October 2026: the regional NLPs' state (_nlp_*) and the N-price loop's state restored before every shock and after the base re-solve (DE11 re-solve 0.0035 kt off, the next baseline the calibrated base); the cache key carries the measurement, so every Hessian is measured again. Found by test_mineral_fertiliser_cap_binds / test_cap_support_not_double_counted, which failed when the Hessian was measured inside an earlier test's run

<a id="k77"></a>
### K77: CAPRI's fertiliser-option curvature (the supply audit's finding S5) leaves the baseline's base shares (found 25 October 2026)

With CAPRI's pmpParSqr including the fertiliser-saving term (ghgMiti.gms l. 1016-1035; negative in 96 region-options, mostly precision farming with NMIN about 0.5) together with the options' cost on the N purchases (GHG_Mit_Cost_), the 2030 baseline leaves the initial shares: FR10 precision farming 0.44 (run r128: EU 9.6% at the baseline, 0 before). Either part alone keeps the base (FR10, DE11, PT11). In CAPRI's derivation the total cost (PMP term + the convex saving N0/(1+nmE m)) is stationary at both shares with a positive curvature at the initial share; in the NLP the saving runs through the fertilisation block (mineral, manure and residue flows), so the curvature there is not CAPRI's N0/(1+nmE m) and the base becomes a saddle

- **Effect:** Green Deal / Farm-to-Fork adoption of the fertiliser options
- **In 9t:** –
- **Status:** **open**: supply.fert_slope_with_saving off by default (the curvature without the saving term, as before); the cost on the purchases kept. Run r128 with both on: nitrification inhibitors 4.5% (r123 16.3%; JRC121368 Table 17 18%), precision farming 9.6 -> 25.0%
  **CAPRI's own 2030 reference checked, 31 October 2026** (res_2_1730greendeal_refpol_endotech_all_ini, dataOut SHARE
  of the fertiliser options; code reading). CAPRI's reference run is a ghgTechCali = ini run
  (pol_input/greendeal/refpol_endotech_all_ini.gms l. 29), and that setting fixes the ammonia, breeding, histosol,
  winter-cover and tillage options at their initial shares (supply/set_miti_bounds.gms l. 60-74, 101-115, 158-201,
  213-229, 236-253) but not the fertiliser options, which keep only their upper bound MaxShare (l. 41-42): in CAPRI's
  reference the fertiliser options are endogenous, as in the model's baseline. Their shares there:
  - precision farming at most 0.3% (PT200000; IT12, IT13 0.2%; every other region 0): CAPRI's base stays where the
    model's stays with fert_slope_with_saving off, and far from the model's with it on (r128: FR10 0.44, EU 9.6%);
  - fertiliser timing up to 85% (NL410000 0.855; RO020000 0.61, RO060000 0.58, ES130000 0.30, RO010000 0.23, RO070000
    0.20, ES120000 0.14; Montenegro and Albania too) and nitrification inhibitors up to 34% in the EU (PT300000 0.335,
    NL410000 0.109, IT330000 0.072, PT110000 0.062; Montenegro 0.52): CAPRI's reference leaves the initial share in a
    handful of regions, which the model's baseline does not (0 everywhere, the gate runs' adoption tables).
  So neither setting reproduces CAPRI's reference: with the saving term the base moves where CAPRI's does not (precision
  farming), without it the base stays where CAPRI's moves (timing and inhibitors in about ten EU regions). Next step:
  per option and region, CAPRI's reference share against the model's baseline with each setting, and CAPRI's own
  first-order condition at its reference (which of its terms makes timing move in NL41 and not precision farming in
  FR10).
  **Why the two differ (code reading, 31 October 2026).** CAPRI calibrates an option's linear term beta so that its
  first-order condition is zero at the initial share with the fertiliser saving valued by a notional formula, the
  member state's NITF price times nmE on N0 / (1 + nmE m) (envind/ghgMiti.gms l. 1016-1035 and the beta derivation
  above it); in its simulation the saving runs through its fertilisation block, so where the block's marginal value of N
  differs from that notional value the option can move off its initial share, the likely reason for CAPRI's reference
  moves (fertiliser timing in NL41, Romania; inhibitors in PT30; not verified on CAPRI's numbers). The model calibrates on the solved NLP's own reduced cost instead (CapriRegionalNLP
  calibration: an option's residual at its base share goes into its linear cost, dabat("fert", option); an option at
  zero with a positive reduced cost is left alone), which makes every base share exactly stationary: the baseline
  cannot move where CAPRI's does. Two ways to CAPRI's reference, for the project lead's decision: (a) CAPRI's beta
  with its notional saving (the baseline then moves as CAPRI's, by the model's own block, not CAPRI's); (b) CAPRI's
  2030 reference shares (dataOut SHARE of the ini run) as the model's base shares, calibrated stationary there as now,
  the same treatment as the other base data the 2030 baseline takes from that run. (b) reproduces CAPRI's reference
  state by construction; (a) reproduces CAPRI's mechanism with the model's fertilisation block.
  **Decision of the project lead, 31 October 2026:** the model's calibration is kept and registered as a deliberate
  departure up to CAPRI (CAPRI_DEPARTURES_REGISTER DEP-30). It meets the condition CAPRI's derivation states
  (envind/ghgMiti.gms l. 731: each initial share optimal) exactly, with the model's own value of N, where CAPRI's
  notional saving misses it in some regions; neither (a) CAPRI's notional formula, which carries that miss into the
  model's own regions, nor (b) CAPRI's reference shares as the base, which would tie the baseline to CAPRI's reference
  run. The saving term in the curvature stays off (DEP-2). The structural differences that move the regional value of N
  (activities and technologies, the fertilisation block's scaling, manure P and K trade, the open departures) are to be
  assessed and reduced for their own sake (plan to follow)
  **Corrected 21 November 2026 (K196):** the form above made the first-order condition zero at an option's initial
  share of 0, so the option sat exactly at the point of adoption; CAPRI's condition (l. 731, with l. 900-906's
  "some subsidy (20%) is needed to get a few early adopters to consider adoption") leaves relSubs0 x costParLin there.
  The model now leaves that term, with its own value of N as decided (equations/ghgmiti.py pmpParlin_fertTech_DEP30;
  the setting `supply.fert_option_cal_relsubs0`, whose `false` kept the form above, retired on 23 November 2026). The claim above that the form met CAPRI's
  condition exactly held for no option at zero with a positive cost. Measured in K196.
  **Switched to CAPRI's form, 30 November 2026 (the project lead's decision):** supply.fert_option_cal "capri" and
  supply.fert_slope_with_saving true, CAPRI's linear term and curvature (register DEP-2 and DEP-30's fertiliser options,
  section 5). The reasons for (a) above did not hold once the model's EmiCalmin took CAPRI's othImpact (K229) and the
  option the reference moves most, fertiliser timing on applied manure, was ported (K228): with CAPRI's form the 2030
  baseline reproduces CAPRI's reference shares in the probed regions (plans/dep30 in the knowledge base); the
  differences left are K233.


<a id="k78"></a>
### K78: Histosol fallowing under Farm-to-Fork far above JRC121368's figure (25 October 2026)

Run r129: 52.7% of the histosol area fallowed (r123: 21.7%; JRC121368 Table 17: 2% -> 9%). Since the fix of the supply audit's finding S10, idled histosols count towards the landscape floor (CAPRI star 3.0's setaFallow includes iHisCr, iHisGr). The floor's dual is high: one-iteration landscape-only solves give 240-6,300 EUR/ha (DE94 239, NL13 490, FRK1 682, IE04 3,148, DE12 6,318), from CAPRI's own 2030 curvature of FALL + VSET (DE12: g 6,936 over a base of 10.8 kha, so about 640 EUR/ha per thousand ha more), against fallowing's CAPRI curvature of about 300-440 EUR/ha per unit share. Not a defect found yet: JRC121368 ran an earlier CAPRI version (whether its setaFallow held the idled histosols is not checked), and CAPRI's own Farm-to-Fork results with star 3.0 are not in hand. To check: the landscape floor (p_setAsideTarget x UAAR + SETF) and CAPRI's land-use options under it (prep_sim_luc.gms l. 599-607: forest's lower bound at 0.99 of its level when the floor is set)

- **28 October 2026, checked:** CAPRI star 3.0 counts the idled histosols in the floor (sets.gms l. 2265 setaFallow;
  supply_model.gms e_setaLandscape), with no histosol rule of their own in the Green Deal files (histomax is the AFOLU
  scenarios' switch only), so the model's rule is CAPRI's. The floor is CAPRI's formula (landscape.gms l. 54-57) on
  CAPRI's targets (landscape_targets.csv, same values). The histosol data reproduce CAPRI's: in CAPRI's maximum-mitigation
  run (scen_greendeal_2030, refpol_endotech_all_max; not a Green Deal targets run, it has no landscape floor) EU27 idles
  3,517 kha, against the model's maximum (MaxShare x histosol area on Green Deal 2030 land, r176) 3,532 kha, per member
  state within about 2% where CAPRI is at its maximum (DE 1,031 / 1,018, PL 950 / 970, NL 299 / 296, IE 296 / 296). The
  reference run idles none (res_2_1730greendeal_refdefaulta), as the model's calibration (IniShare 0). Still missing: a
  CAPRI star 3.0 run with the landscape floor (lndscpTarg > 0) to compare the share fallowed under it.
- **Measured 11 November 2026 on CAPRI star 3.0's own Green Deal 2030 run** (the project lead's, against its reference; full-EU greendeal2030, damped manure pool prices; not the Farm-to-Fork of JRC121368): histosols idled 1,647 thousand ha against CAPRI's 1,819 (IHISCR 481, IHISGR 1,339): no excess against star 3.0.
- **Effect:** Farm-to-Fork land use, histosol N2O and CO2, set-aside premiums
- **In 9t:** –
- **Measured 3 December 2026 on ckpt12** (the cloud's full-EU Green Deal 2030 at 45edca4, against CAPRI star 3.0's own Green Deal step): histosols idled 1,849 against CAPRI's 1,819 thousand ha.
- **Status:** **closed** (4 December 2026, the project lead's decision, 4 December 2026, 17:52: "close f2f issues"): the histosol fallowing under the Green Deal's floor is CAPRI's on star 3.0 within 2%; the Farm-to-Fork of JRC121368 is another CAPRI version. Before: open, waiting for CAPRI's scenario results (the project lead's decision, 29 October 2026: kept open with its reference). Needed then: CAPRI's Farm-to-Fork or Green Deal 2030 regional results with the landscape floor: per NUTS2 unit the histosol fallowing (the FALLOW technology's v_Miti levels) and the set-aside land; to be exported with tools/gams/export_capmod_results.gms (run on a CAPRI installation where the scenario was solved); the project lead's installation has none of them so far. Before: **open** (needs CAPRI's Green Deal or Farm-to-Fork result with the floor)

<a id="k79"></a>
### K79: Member-state production that keeps moving between iterations (26 October 2026)

CAPRI's stop rule, recorded every iteration since r135, flags rows that move by more than 0.05% between iterations in converged runs: Irish potatoes 1.2-2.7%, Dutch maize 1.5-2% (before the K75 fix), Latvian oats 1.3%, and French olives and table grapes jumping by 35-110% at some iterations. The model's own tests pass (they are on EU prices, quantities and price gaps), so these swings are invisible to them

- **Effect:** member-state production of a few crops; whether CAPRI-mod's runs would pass CAPRI's stop rule
- **In 9t:** –
- **Status:** **open**. Diagnosis of r161 (27 October 2026): (1) the rows still moving at the last iteration (Latvian 28 October 2026 (batch 1, r177): with the jump check (supply.nlp_jump_check 0.1) and the supply audit's finding S13 (the Swedish tomato cells held), Green Deal 2030 stops by CAPRI's rule after 18 iterations (r171: 30; the supply-audit run r174 without the jump check: not in 60). The recurring moves of r171 (Bulgarian maize and rapeseed, Hungarian pulses, 30% every few iterations; Swedish tomatoes up to 76%) do not appear; one single move left (Bulgarian oats, 85% at iteration 13). Which of the two removed which moves is not separated (the run did not record the jump check's action; recorded from batch 2: metadata nlp_jump_check, outer_history[...]["jump_check"]).
- **Multistart check (31 October 2026; F2F run r200 with CAPRI_NLP_DUMP, tools/check/regional_multistart.py):** each region's last regional problem solved from its own start and from the levels gates 9, 10 and 11 ended at. FR820000: every start reaches the same optimum (objectives equal to 5e-5): on one problem there is one optimum, so its wine switching between runs comes from the runs' different problems (prices, iterations), not from two optima. BG020000: the same optimum from three starts; from gate 9's levels IPOPT stops at its iteration limit (a failed start, not another optimum). LT000000: two local optima: from gate 10's levels the objective is lower by 11,353 (0.07%), with other fodder 56.6 -> 166.7, maize fodder 72.2 -> 57.0 and cereals lower (oats 140 -> 99, barley 145 -> 114); r200 and gate 11 ended at the higher one. So in at least one region the run's regional solution is not the best local optimum of its own problem. CAPRI's CONOPT is a local solver as well; whether CAPRI has the same two optima is not known. Possible remedies, each a departure: a second start from the previous iteration's or the base point's levels when a solve moves far, keeping the lower objective (beyond CAPRI); or none, recorded as a property of the non-convex regional problem.
  oats 10.3, 5.1, 2.6, 1.1% at iterations 6-9; Portuguese potatoes, Romanian pulses) follow prices that converge
  geometrically under CAPRI's price forecast (the EU oats signal's steps 0.0036, 0.0020, 0.0010, 0.0004, 0.0002):
  slow convergence of the supply-market loop, not solver creep. The model's stop rule (prices within 0.5%) ends the
  loop before CAPRI's (production per member state within 0.05%; at r161's iteration 9, 14 rows above it, max 1.1%).
  (2) French olives and table grapes moved by 66% and 35% at iterations 4 and 5 only, back at iteration 6, and not in
  r160 (the same scenario): the four French olive regions' and two table grape regions' models respond smoothly to
  their price (sweep of +-0.6% in 0.05-point steps at base settings: largest step 0.01%), so not a kink of the regional
  model; cause not found (the region-solve warning added since r161 will show a failed solve if it recurs). CAPRI's stop
  rule made the default (the project lead's decision, 27 October 2026), with the model's inner balances settled as well;
  the next reference runs measure the iterations it needs. r163 (the same scenario and rule as r161, the Hessian skip
  and the K82 ammonia rebuild): the French jumps did not recur (largest change at iteration 4: 14.7%, r161 66%).
  r164 (Farm-to-Fork, CAPRI's rule): stopped by it after 12 iterations (two rows left, PT potatoes 0.93%, tomatoes
  0.36%). r165 (Green Deal 2030, CAPRI's rule): no stop by iteration 20 of the scenario (28 rows above 0.05%, the
  largest about 50%), stopped by hand before its two-hour limit. Default set back to the model's rule (the project
  lead's decision, 27 October 2026, DEPARTURES_FROM_CAPRI); r166 (the same scenario, the model's rule) prints CAPRI's
  verdict and its largest row at every iteration for the diagnosis. r168 (28 October 2026: Green Deal 2030, CAPRI's
  rule, its Hessian measured in the run (38 min), every region's levels recorded per iteration, tools/check/outer_iteration_trace.py):
  **converged under CAPRI's rule after 30 iterations** (0 rows above 0.05% at the last; 5,761 s with the Hessian, the
  scenario's 30 iterations about 53 min). r165 was stopped by hand at iteration 20, before its two-hour limit, not by a
  divergence: r168 too had 14 rows above 0.05% at iteration 20. EU indicators within 0.4 points of
  r166 (the model's rule, 9 iterations): oilseed price +7.1 (+6.8), fertiliser N2O -32.5 (-32.8), sheep and goats -7.7
  (-8.0). The large swings are single regions jumping between two states: BG010000 (maize -115, +128, -115 ... +131 kha,
  rapeseed +-55, broilers +-4,000 thousand head, iterations 3-10), HU230000 and HU330000 (other fodder +-45 to 70 kha,
  maize +-25 to 114, barley +-24, iterations 4-16), then Swedish tomatoes (39-76% at iterations 17-20), then a geometric
  tail. The mineral-cap exemptions (K71: kept for the rest of the scenario once needed) differ from r166's: more groups in
  BG020000, BG060000 (SOYA), DEF00000 (PERM), RO050000 (ROOF): the exemption set depends on the path. Default switched to
  CAPRI's rule (28 October 2026, the project lead's decision). Open: the two-state jumps (candidates: two local optima of
  the non-convex regional problem, as K75's FRH0, or an exemption switching), which cost iterations
  29 October 2026 (batch 2 and 3; the jump record of model._nlp_jump in outer_history[...]["jump_check"]): Green Deal
  2030 (r181) converged under CAPRI's rule in 37 iterations (r177, batch 1: 18), the EU indicators as r177's (largest
  price difference 0.17 points, tobacco). 1,655 regional checks in the scenario; 961 kept another start's solution,
  but only 23 lowered the objective by more than 1e-5 relative (the other 938: the same optimum within that, so the
  record's "switched" overstates how often the check acts). The 23 are almost all Hungary: HU230000 (gain about 5e-3,
  at iterations 2, 4, 6, 7, 32, 34: the warm start returns to the worse optimum and the check corrects it each time),
  HU210000 (1.7e-3), HU330000 (2e-4); EL210000 and RO070000 once or twice. The iteration-30 jump (HU pulses 52% in
  CAPRI's rows): HU230000 moved by 34 (relative); the standard start gave no lower objective, so the jump stayed; gone
  by iteration 32. Farm-to-Fork (r180): 12 iterations (r178: 13), 492 checks, none with a gain above 1e-5. Next, for
  the project lead's decision: switch (and count) only above a gain tolerance (a behaviour change: its own runs);
  compare HU230000's two optima (activities, feeding) to see what makes its warm start leave the better one
  29 October 2026, the project lead's decision: the check switches only where the other start gains more than
  supply.nlp_jump_gain = 1e-6 (relative; r181's gains: 938 at 1e-9 or less, one at 1.4e-7, 23 at 1.7e-5 and more), so
  the record's "switched" counts real switches; HU230000's two optima still to compare
  Gate of batch 4 (r183, Green Deal 2030 with the tolerance): converged under CAPRI's rule in 21 iterations (r181: 37);
  13 switches in the scenario, all with real gains (HU230000 at iterations 4, 7, 9, 10). At iteration 17 HU230000's
  solve from the previous point ended at its worse optimum (objective -5.0043e6 against -5.0301e6 at iteration 12,
  5e-3 relative), the standard start found no better one, and the loop stopped at iteration 21 with the region there:
  its maize 37 kha against r181's 148 (base 199), EU maize area -1.1% and the maize price +0.48 points against r181
  (other cereals +0.24, rye +0.18, soya +0.17); the aggregated EU indicators within 0.2 points. r181 ended at the better optimum because its iteration-34 check
  corrected it. So the end state still depends on the path where a region has two optima. Options for the project
  lead: keep, per region, the best objective found at (nearly) the same prices as a further start of the check; or
  compare HU230000's two optima first (still open)
  29 October 2026, HU230000's two optima compared (the project lead's option (b); every solve of the region traced in a
  repeat of r183, r184, which follows r183's path exactly): at the final prices the two optima differ by 5.1e-3 in
  the objective; the better one feeds the cattle concentrates and grows maize grain (168 kha) and sunflower, the worse
  one feeds no concentrates (cereals, protein feed 0) and twice the other fodder, with maize grain at 37 kha and more
  other fodder (54 -> 135 kha), rapeseed (25 -> 102) and soft wheat (113 -> 164); the non-convexity is the per-head
  feeding (herd x ration), CAPRI's own form. Why the run loses the better one: the warm start is built from the last
  solution moved by `inside_regulations` (the fertiliser flows above 0.95 of their regulation maximum pulled back to
  it: 44 values in HU230000) and started with the last solution's multipliers, an inconsistent primal-dual point; in 5
  of the 19 traced scenario solves it stopped at the 200-iteration cap (objective -3.3e6 instead of -5.03e6), and the cold
  restart from the same moved point (`prev`) ended at the worse optimum at iteration 17 (-5.0043e6 against -5.0300e6),
  where every later warm start stayed. Replayed from the recorded data, the warm start from the last solution itself
  (bounds clipped only) converged in all five (10-22 iterations), at iteration 17 to the better optimum (-5.02997e6);
  in two of the replays it ended at a slightly worse point than the run kept (iteration 4: -4.9974e6 against the
  standard start's -5.0202e6; iteration 8: 2e-4 relative). Proposed fix (for the project lead): the warm start from
  the last solution as it is, as CAPRI's CONOPT restarts from its last solution, the regulated flows moved only where
  they lie outside the support (not to 0.95 of it); `inside_regulations` kept for the cold starts
  29 October 2026, the project lead's decision: fix implemented (batch 5): the warm start from the last solution as it
  is (`inside_regulations(..., only_outside=True)`), the cold starts unchanged; replayed on HU230000's five failed warm
  starts, the fixed start moves no value and converges in 10-22 iterations (test
  `test_warm_start_from_the_last_solution_as_it_is`); the market supply Hessian's key changes with it. Results: the
  batch's gate runs
  Gate of batch 6 (r189, Green Deal 2030 with the warm-start fix of batch 5): converged under CAPRI's rule in 21
  iterations (r187: 17); after the first scenario iteration the check kept another start's solution 6 times (r187: 9),
  HU230000 once (iteration 4, the standard start). HU230000 ended at an objective 0.07% below r187's (-5.0317e6 against
  -5.0284e6, at slightly different prices) with another crop mix: rapeseed 97 kha against 24, soft wheat 154 against
  114, sunflower 51 against 115, maize 148 against 167. So the region still has near-equal optima and the end state
  depends on the path; the EU indicators of the two runs are within 0.4 points. Open

  **Gate 10 (31 October 2026, r196 Farm-to-Fork, r197 Green Deal against gate 9's r194, r195):** EU indicators within
  0.2 points; a few regions at another local optimum of their non-convex regional problem, the path changed by K80's
  tolerance (1e-10): Farm-to-Fork FR820000 wine 16.5 -> 50.7 kha (base 52.4; gate 8 and 9 had the 16.5 state), olives
  0.9 -> 16.7 (base 8.9), FR810000 olives 14.9 -> 5.4 (the jump check acted on FR810000 at iteration 2); Green Deal
  BG020000 oats 1.5 -> 23.1, other cereals 19.0 -> 52.9, sunflower 24.9 -> 46.9 (a region with mineral caps relaxed).
  Which state has the lower objective at the final prices is not measured (both runs' solves are optimal and the jump
  check did not act on FR820000 or BG020000)
  **Gate 11 (31 October 2026, r198 against r196):** FR820000 back in the gate-8/9 state (wine 15.0 kha, olives 0.9),
  LT000000's other fodder 56.6 kha (gate 10 166.9, base 232.8): the regions with two states switch with the PMP terms'
  change (K108). The diagnostic of the two states' objectives (tools/check/regional_multistart, draft) is the next step
  (STRUCTURAL_GAPS_PLAN S12)
  **Gate 12 (31 October 2026, r201 against r198; Farm-to-Fork only):** converged under CAPRI's rule in 23 iterations
  (r198: 12); the EU indicators within 1 point of r198 (beef price +0.9, beef animals -0.8, the rest within 0.5; mean
  deviation from JRC121368 over 20 indicators 4.15, r198 4.19). The extra iterations are a two-step cycle of FR820000's
  jump check: at every even iteration from 2 to 20 the region's solve ended at objective -4.63e6 (moves 0.14-0.17 against
  the last iteration's levels), the standard start found -6.21e6 and was kept; at the odd iterations the check did not
  act. CAPRI's row OLIV FR000000 moved by about 102% at every iteration from 3 to 21; the cycle ended at iteration 21,
  where CAPRI's late price-averaging weights start (capri_step_weights_late_from = 20). Which region carries the olive
  swing is not known (per-iteration crop levels are not recorded): FR820000's olives are 0.89 kha at the end in both
  gates, FR810000's 5.5 (r198 14.9). End states differ from r198 in FR820000 (suckler cows 2.7 thousand head, r198 19.9;
  cereals) and LT000000 (other fodder 161.5 kha, r198 56.6; the check moved it to the standard start's lower objective
  at iteration 1). Why the solve from the better point returns to the worse one every other iteration is not known; a
  traced run of FR820000 and FR810000 (CAPRI_NLP_TRACE) would show it
  31 October 2026, the project lead's decision: the next gate's Farm-to-Fork run is traced (diagnostics only, the
  results unchanged): CAPRI_NLP_DUMP=DIR CAPRI_NLP_TRACE=FR820000,FR810000 (every solve of the two regions: the
  previous point, the starts tried, the point kept) and diagnostics.record_regional_levels = true (every region's levels
  per iteration, tools/check/outer_iteration_trace.py, to find the region behind CAPRI's olive row); the K79 remedy is decided on
  what it shows
  **Gate 13 (1 November 2026, r202 Farm-to-Fork traced, against r201):** converged under CAPRI's rule in 28 iterations
  (r201: 23); EU indicators equal to r201 to 0.1 point (mean deviation from JRC121368 over 20 indicators 4.15 in both).
  The trace (CAPRI_NLP_TRACE=FR820000,FR810000; 66 solves per region) answers gate 12's question. In the scenario
  FR820000 alternates between two points of its regional problem (levels as a ratio to base):
  A: olives 0.10, wine 0.29, table grapes 0.13, paddy rice 0.82; objective about -4.63e6 (IPOPT: Solved_To_Acceptable
  from a warm start);
  B: olives 2.79, wine 0.915, table grapes 0.94, paddy rice 0.79; objective about -6.21e6 (Solve_Succeeded from the
  standard start), i.e. the better point of the same problem by about 1.58e6.
  At every odd scenario solve the warm start from A stays at A, the jump check's standard start finds B and B is kept. At
  every even solve the warm start from B stays at B (-6.206e6, Solve_Succeeded), and then the ammonia-fixed re-solve
  (capri_mod/supply/nlp.py, the "amm-fixed" block: the ammonia options fixed at base shares when the N-balance row is
  slack, started from the solution clipped to its bounds, kept whenever IPOPT reports success, with no comparison of
  objectives) walks from B back to A. The cycle ends at solve 63 (iteration 26), where the ammonia-fixed re-solve after
  the standard start also lands on A; from there the warm start stays at A and the jump check does not act, so the run
  stops with FR820000 at A, the worse point (olives 0.9 kha, wine 15.4 kha; base 8.9 and 52.4). Gates 8, 9, 11, 12
  ended near the same state (wine 15.0-16.5 kha, olives 0.9); gate 10's (wine 50.7, olives 16.7) was near B. FR810000 has no such switch: it moves by small
  alternating steps (paddy rice 1.4553 / 1.4554, wine 0.9984 / 0.9990) following FR820000.
  Not yet measured: the ammonia-fixed problem's own objective at B (with the options at base shares), i.e. whether B is
  feasible and better in the fixed problem too, or whether fixing the options really moves the optimum to A.
  Green Deal (r203 against gate 10's r197; gates 11 and 12 had no Green Deal run): converged under CAPRI's rule in 21
  iterations (r197: 17), no non-optimal solve kept; EU indicators within 1.6 points (ammonia -29.4% against -31.0%,
  milk price +7.5 against +8.9, manure N2O -10.8 against -12.1, beef price +11.2 against +12.4, the rest within 1
  point). Farm-to-Fork moved the same way over the same gates (r202 against r196: milk price -2.3 points, pork -1.3,
  poultry -1.1), in line with gate 11's K108 fix (smaller price rises), not checked further. The N-surplus row was
  slack at the end in two regions (BG020000, RO020000; r197: three)
  1 November 2026, the project lead's decision: option (c), CAPRI's way. The re-solve with the ammonia options at
  their base shares where the N-surplus row is slack is removed (no switch kept: gate 13's r202 is the reference run
  with it): CAPRI solves the regional model once, from the calibrated point. The options stay held at their base shares where
  there is no policy incentive on N at all (K63). To check at the next gate: FR820000's end state, and the ammonia
  options' adoption in the regions where the N-surplus row is slack (K63's saddle along the options' joint direction
  could let IPOPT move them off their base shares there). In r202's final state 213 regions had an N-surplus row
  (none a mineral cap) and it was slack (|dual| <= 1e-9) in four: FR100000, FR240000, FR810000, FR820000, the only
  regions where the re-solve could act at the end of that run; in the Green Deal's r203, two (BG020000, RO020000)
  **Gate 14 (2 November 2026; the first batch of the refactor of the supply's state, with the K79 branch: the ammonia-fixed re-solve removed, the
  Western Balkans' food demand in WBA):** Farm-to-Fork r204 (regional levels recorded, against gate 13's r202):
  converged under CAPRI's rule in 12 iterations (r202: 28), no non-optimal solve kept; EU indicators within 0.4 points
  of r202 (largest: fertiliser N2O -39.7% against -40.0, N surplus -32.2 against -32.5, beef price +23.7 against
  +24.0; mean deviation from JRC121368 over 20 indicators 4.18 against 4.15), adoption rates within 0.4 points (catch
  crops 40.9% against 41.3). Regional activities moved by more than 10% of base (and more than 1 kha or thousand head)
  in FR810000 and FR820000 only. FR820000 ends near gate 13's point B, the better local optimum: olives 24.7 kha, wine
  47.9, table grapes 1.2, paddy rice 7.4 (base 8.9, 52.4, 1.3, 9.3; r202 0.9, 16.0, 0.2, 9.0), its suckler cows and
  calves near base (20.0 and 104.3 thousand; r202 2.7 and 85.4). FR810000 moves with it: olives 30.2 kha (base 5.3,
  r202 5.5), wine 129.2 (145.9, 145.8), suckler cows 94.9 thousand (87.9, 56.2). Not checked against CAPRI's own
  regional results (none at hand): olives at 2.8 and 5.7 times base in eight years are large for a permanent crop.
  The N-surplus row is slack at the end in five regions (FR100000, FR240000, FR810000, FR820000 as in r202, and
  RO020000, where it bound in r202). The ammonia options move off their base shares in four of them (not FR100000): up
  in FR240000, FR820000 and RO020000 (broilers' and layers' covered storage and low-emission spreading, shares from
  about 0 to 0.1-0.55), down in FR810000 (pigs' and broilers' low-emission spreading to 0). Whether these moves are the
  options' value through the mineral N they save or K63's saddle along the options' joint direction is not determined
  (it needs the regional objective along that direction); the EU adoption rates of the ammonia options move by 0.1
  point at most.
  Green Deal r205 (against r203): baselines equal (largest regional difference 0); converged under CAPRI's rule in 18
  iterations (r203: 21), no non-optimal solve kept; EU indicators within 0.1 point of r203; N-surplus row slack at the
  end in BG020000 and RO020000 as in r203, their ammonia options as in r203 (no share moved by more than 0.05);
  FR820000 as in r203 (olives 8.6 kha, wine 52.1). One region ends at a different point: HU230000 (one of the regions
  with relaxed mineral caps, ROOF and duals, in both runs), rapeseed 24.6 kha against 97.6 (base 64.2), sunflower 115.1
  against 52.8 (78.6), barley 82.2 against 51.9 (35.4), soft wheat 108.6 against 145.5 (164.8); Hungary's rapeseed 250
  kha against 317 (base 344), the EU's within 0.1%. Which of the two points is the better one in HU230000's problem is
  not known (no trace); RO050000 and BG010000 move by less (other fodder, oats, soya and other cereals, 1.6-8.4 kha)
  **28 November 2026, the full-EU checkpoint at ddcad70 (the cloud's runs ckpt2_gd, ckpt2_f2f, ckpt2_ctax; CAPRI's
  stop rule, the jump check):** the Green Deal stopped after 31 scenario iterations, Farm-to-Fork after 16, the carbon
  tax (EUR 50 on GGWP) after 12, every regional solve optimal. October's two-state jumps (BG010000, HU230000,
  FR820000) did not recur. The Green Deal's largest row was RO000000 soya at iterations 3-11, its sign alternating and
  its size falling (41.2, -17.2, 11.4, -8.1, 7.9, -4.3, 2.9, -1.7, 1.5%), then Spanish grain maize, one way, falling
  from -0.73% (iteration 12) to -0.21% (iteration 31). Farm-to-Fork's: Latvian other cereals at iterations 5-10, one
  way (-32.1% to -15.2%), then Latvian oats from 1.5% (iteration 11) to 0.19%, and Hungarian barley 0.054% at the last.
  In the carbon tax one region kept oscillating to the end: CAPRI's row SOYA RO000000 moved by 55.8, 50.0, 27.3,
  20.5, 19.9, 18.7, 15.3, 12.9, 11.2, 10.2 and 1.6% at iterations 2-12, the sign alternating at every iteration
  (-55.8, +50.0, -27.3, ... +10.2, -1.6), while the EU_EAST soya price signal alternated between -1.03% and -1.12% (iterations 6-11). The jump check
  acted on RO050000 at every scenario iteration from 2 to 11 (the largest relative move of a column 0.30-0.85 from
  iteration 6), solved it from the previous point and the standard start, and found no lower objective (the warm start
  kept): one optimum that moves a lot with a small price change, not a second optimum. CAPRI's rule goes on only while
  more than two rows exceed 0.05% (capri_mod/utils/capri_stop.py, CAPRI's capmod l. 366-371, 1369), so it stopped at
  iteration 12 with two rows counted above it, the largest SOYA RO000000 at 1.6%: as CAPRI's rule allows, with a damped
  oscillation of one region not finished. RO050000 ends at soya 34.9 thousand ha (base 29.0). Not known: whether
  CAPRI's own carbon-tax run swings the same way (none in hand). Also seen: the step report prints "CAPRI's stop rule
  met" from CAPRI's verdict alone, and the run then warns "the stop rule was not met" where an inner balance (the
  manure pools, the N-balance price, the young animals, the calibration) has not settled (K127's four-unit probe at
  10d3870, iteration 4): two messages that read as a contradiction. Since 28 November 2026 the step report adds
  "the run's other stop tests not met yet" with the inner balances' last updates (capri_mod/runlog.py step_report;
  test_runlog.py)
  ckpt8's carbon tax (f330abd, full EU, read 2 December 2026, ckpt8_ctax_iterchg.csv): the same picture, RO000000's
  soya production changes -53.2, +48.4, -27.0, +20.1, -19.2, +18.1, -14.9, +12.6, -10.9, +9.9, -1.6% over iterations
  2-12 (with HU, SK and HR soya and RO's sunflower opposite, below 3.3%), CAPRI's rule stopping at 12 with two rows
  above 0.05%. CAPRI's own mechanism for such products is p_stepWgtSpecial (define_stepWeights.gms l. 41-50,
  market.capri_step_special), which neither its Green Deal nor its tax scenario files set; choosing entries ourselves
  would steer by the result, so left as CAPRI's. Waiting for CAPRI's own carbon-tax run (Bonn data request) to see
  whether CAPRI's soya swings there too.
  3 December 2026 (the project lead, 18:29: "fix ... K79"): Romania's soya is as elastic in the model as in CAPRI.
  tools/check/pmp_supply_elas_check.py --ms RO at the 2030 baseline (each price +-5%, all other prices fixed, no market
  feedback; scratchpad k79/elas_ro.out; the check replaced on 6 December 2026 by supply_point_elas_check.py, CAPRI's
  procedure) against CAPRI's own experiment (supply_elas_2_1720ROdefaulta, its 2020
  calibration, a guide to magnitudes): soya 7.64 (CAPRI 8.28), sunflower 6.32 (5.06), grain maize 3.26 (2.05),
  rapeseed 3.11 (2.51). So the swing of RO050000's soya with a small change of the soya signal is the supply response
  CAPRI's own PMP terms give (capri2030), under CAPRI's iteration scheme and stop rule; CAPRI's remedy for such
  products (p_stepWgtSpecial) is set by neither its Green Deal nor its tax file. Nothing to fix in the model: setting
  p_stepWgtSpecial for soya ourselves would depart from CAPRI's scenario files (registered as an option, not taken).
  What is left is a comparison only: CAPRI's own carbon-tax run (Bonn data request).


<a id="k80"></a>
### K80: The same run repeated from a warm start differs by up to 3e-5 relative in small cereal activities (26 October 2026)

The 8-region baseline of test_pesticide_reduction_binds_and_is_a_noop_at_zero run twice in one model (the second solve warm-started from the first): DE23 rye 5.43015 vs 5.43000 kha (2.7e-5), DE23 durum wheat and DE21 rye 2-3e-5, oats 1.6-1.8e-5; the zero pesticide shock moves them by as much (up to 5.8e-5, DE11 rye). The test's comment recorded 1e-7 (DWHE +- 9e-7) at an earlier state; the cause of the increase is not diagnosed (the K75 fix, which removed the binding fodder band rows, is one candidate: rye, oats and durum wheat are small, nearly substitutable activities). Runs from the same start (the reference r145 rule) are not affected

- **Effect:** repeated solves and no-op checks at 1e-6; test tolerance set to 1e-4
- **In 9t:** –
- **Status:** **fixed** (30 October 2026, the project lead's decision; the gate's runs pending). Diagnosed with the
  8-region German baseline run twice in one model (every regional solve's IPOPT status recorded): all 16 solves were
  cold starts ending Solve_Succeeded (not IPOPT's acceptable stop, not the warm start), the two runs' objectives equal
  to 3e-11 to 1e-10 in every region, the levels up to 3.1e-5 apart (DE240000 rye). The problem is the same; its optimum
  is flat along the small, nearly substitutable crops, and IPOPT's stop at tol 1e-8 lands anywhere along it. With the
  acceptable tolerance at 1e-8 the same 3.1e-5; at tol 1e-10, 1.1e-6, with 5% more iterations. Mini-EU Farm-to-Fork
  run at 1e-10 against 1e-8: converged in 7 iterations both, no non-optimal solve, the same fallbacks, supply-model time
  152 s against 154 s, EU prices within 0.05 points. outer_loop.nlp_tol_final set to 1e-10; the organic and pesticide
  no-op tests back to 1e-5

<a id="k81"></a>
### K81: A plain regional solve after a shocked one kept the old price shock in the split and genetics columns (found 26 October 2026)

`_price_shock_now` is set by `_compute_net_revenues`, which runs only when a solve has a price or policy shock; a solve without one kept the previous solve's shock, and the cattle-split, dairy and genetics columns valued their products at it. Found by test_land_is_fixed_without_the_land_market once the stand-alone supply module ran CAPRI's form (FRB0, base after a +20% shock: up to 0.005 off, cold starts). In a run every solve after the first has a price signal; the first solve of a run (no signal) kept the last run's shock

- **Effect:** the first solve of each run after another run (cattle and genetics columns), stand-alone use
- **In 9t:** –
- **Status:** **fixed**: reset at every solve (`solve()`, with the other per-solve state); its own reference run checks the effect

<a id="k82"></a>
### K82: The market supply Hessian read from its cache differed from the measured one by an ulp (found 27 October 2026)

pandas' default CSV float parser returns 64% of the cached Hessian's terms one unit in the last place off (relative 1e-12). Through the outer loop a run reading the cache (r152) ended 1e-4 from the run that measured it (r150) and stopped one iteration earlier (9 against 10); r152 equalled r149 (also from the cache) to the last digit. The outer loop amplifies a 1e-12 perturbation to 1e-4: the stopping tests sit close to their tolerances (as K80's warm-start noise)

- **Effect:** results of runs reading a cached Hessian (1e-4), the iteration count
- **In 9t:** –
- **Status:** **fixed**: the cache is read with float_precision="round_trip" (e26234c); r154 (Green Deal 2030) and r155 (Farm-to-Fork) from the cache equal r151 and r150 to the last digit. All CSV inputs to be read exactly with one reader helper, and Parquet for model caches (planned, before the regional units)

<a id="k83"></a>
### K83: A one-region Farm-to-Fork run's market diverges in its second step (found 27 October 2026, test timing)

`model.run(regions=["DE11"], custom_scenario=farm_to_fork_scenario(), max_outer_iter=2)`: the market of the run, where DE11 alone stands for the EU, did not converge in either scenario step (100 steps each, largest relative residual 1.35e8 and 7.66e9, dairy products), ~550 s. The first scenario market solve started at 0.099 (POTA) and grew from the first step. With `max_outer_iter=1` the same solve converged in 27 steps. What differs between the two (both at the first scenario market solve, the baseline run inside the scenario has as many steps as the scenario): DE11's Farm-to-Fork supply at base prices (POTA 11.8 against 106.9 kt, base 133; OATS 15.4 against 25.2) and the market's own-price supply responses, measured once per calibration (EU row POTA, OATS, CORN at the 5.0 clip against 0.24-0.36). Full-EU runs not affected (the F2F and Green Deal references converge). Not yet known: why DE11's first scenario supply depends on the number of baseline steps (the CAPRI columns calibrated from the base duals enter from the second base solve on, a candidate). CAPRI solves its market simultaneously (CONOPT), where a steep response is not a fixed-point divergence.

- **Effect:** one-region scenario runs (tests, regional studies); the winter-cover test took 590 s
- **In 9t:** no
- **Status:** **open**, cause found and fix decided (30-31 October 2026). Reproduced (DE110000, Farm-to-Fork, two
  outer steps, 193 s): the market did not converge in either step (100 steps; largest relative residual 6.45 and
  1.76, potatoes), its log showing why: the EU market keeps the whole EU's demand while its supply is the solved
  units' alone (soya cake: EU production 16.8 kt against consumption 14,543 kt). For products the EU hardly trades no
  price within the market's bounds closes that gap: not a solver fault, a market the subset cannot balance (as K10).
  CAPRI switches whole countries off (%CountriesXX%) and keeps them in the market: a country off leaves RMSSUP
  (capmod/create_sim_ini_gdx.gms l. 73) and is supplied by CAPRI's market supply functions (ProdNQ_), as a non-EU
  region. Decision of the project lead (31 October 2026): CAPRI's rule, the units not in a run supplying the EU
  market through their member state's market supply function (their share of it, the model's departure where a
  subset cuts through a member state); the solved units supply their models' output
  The plan (31 October 2026, read in CAPRI's code and data): a country off in CAPRI gets both ProdNQ_ and FeedNQ_
  (arm/market_model.gms l. 1033: FeedNQ_ only for NOT RMSSUP). CAPRI's export elas_2_1730defaulta.csv has every EU
  member state's p_hessNQSupp at CAL (DE000000: 37 products, MILK and the young animals included) but no
  p_hessNQFeed or p_ElasFeed for them (in CAPRI's reference run every member state is RMSSUP, so their feed functions
  are never calibrated). So: the excluded share's supply through its member state's ProdNQ_; its feed demand at its
  base quantity (the model's departure: CAPRI would calibrate FeedNQ_ in its own run with the country off; no terms
  invented). The excluded share of a member state per product: its units outside the run over all its units, from the
  units' base output (0 in a full run, which therefore does not change). Steps: (1) a builder of the member states'
  ProdNQ_ terms for all products in model codes, with CAPRI's Data_CAL production; (2) the shares; (3) the market's
  EU supply (solved output + the excluded share's ProdNQ_), replacing the K16 fallback; (4) the base calibration and
  crushing base; (5) raw milk per member state; (6) feed bulks; (7) young animals; (8) the outer loop's member-state
  milk test. Checks: a full run unchanged exactly; a one-region run converging; the mini-EU run's prices nearer the
  full run's
  31 October 2026, steps 2, 3 and part of 5 built (the excluded units' base output through the bridge, their
  member states' ProdNQ_ in the market's supply after the measured Hessian, the base calibration and the dairy
  block's raw milk with them; the K16 refill of the whole EU's base production off where they are). DE110000 alone
  (two outer steps): the market converges in 19 and 16 steps (before: not in 100), Germany's milk gap 0.0002, the
  young-animal ratios 0.85-1.31, world prices within 0.3%; 63 s. tools/run/run_f2f.py --regions now solves the
  subset on the whole data set (the model was built on the subset's data alone, so the projection had no data for
  the units outside it). Mini-EU Farm-to-Fork: converged in 5 iterations, 224 s (461 s). A correction to the plan's
  expectation: its EU prices moved further from the full run's, not nearer (cereals -0.9% against the full run's
  +11.2%, the mini run before +4.0%; milk +3.7 against +22.4, before +11.8): as in CAPRI, a policy applied in the
  supply models does not reach the countries switched off, so a subset run now simulates the policy in its own
  units only, the rest of the EU supplying through its market supply functions. A subset run is market-consistent
  but cannot stand in for the full run's prices under an EU-wide policy (nor could it before). Remaining: the
  excluded units' raw milk response (MILK's ProdNQ_), feed bulks, the outer loop's member-state milk test
  31 October 2026, **fixed** (the gate's runs pending): the excluded units' raw milk responds as their member state's
  ProdNQ_ of MILK inside the dairy block's clearing; their feed enters the member states' bulks at its base; the
  member-state milk test runs over the member states with units in the run. DE110000 alone, two outer steps: the
  market converges in 15 and 8 steps, the milk gap 0.0000, world prices within 0.03%, 68 s. Full test suite: 249
  passed; the 3 failures were two Norway tests written for the old rule (updated) and schema.json; updating them found
  the EU's raw milk counted twice with no EU unit in the run (fixed). tools/check/compare_runs.py notes a subset
  run's two coverages (prices and beef production: the EU market; herds, crops, environment: the run's units). The
  mini-EU regression run changes with it: its dev reference is to be renewed at the gate. Registered differences
  from CAPRI: a subset can cut through a member state (the part outside: its units' own base output); the excluded
  share's feed demand held at its base (no FeedNQ_ terms for EU member states in CAPRI's export); the member states'
  ProdNQ_ terms are CAPRI's 2030 reference calibration's (CAPRI may recalibrate them in a run with a country off, not
  verified)

<a id="k84"></a>
### K84: The landscape floor's fit ends on its last step (found 27 October 2026, test timing)

Where the set-aside floor cannot be held (land market off), `_fit_row` sets the row to the least value a linear program over the problem's linear rows reaches plus a margin, and widens the margin in steps (1e-3, 1e-2, 0.05, 0.1, 0.25, 0.5 of that value), each tried from two starts. In EL65 and ITH1 every step failed but the last (11 failed IPOPT solves, 60 and 106 s; shortfall 44.5 and 9.5 kha); FRM0's failed solves run to IPOPT's 3000 iterations (~580 s). The recorded shortfall is then mostly the last margin, not the least relaxation CAPRI's form can hold: the linear program leaves out the rows of CAPRI's form (feeding, fertilisation) that bind. Not seen in the reference runs (land market on).

- **Effect:** the landscape shortfall where the floor is fitted; run time
- **In 9t:** no
- **Status:** **fixed (CAPRI's form)**: the floor is no longer relaxed; as CAPRI (supply_model.gms e_setaLandscape is never widened by widen_bounds.gms), an unreachable floor keeps the solver's last point, recorded in nlp_fallback with the note that CAPRI's Green Deal runs have the land market on. EL250000 test 80 s -> 16 s (the project lead's decision, 27 October 2026)

<a id="k85"></a>
### K85: Input costs of animals a region does not have were NaN in its net revenues (found 27 October 2026, the first Farm-to-Fork run on CAPRI's units, r160)

The per-head animal columns of variable_costs.csv held values of unknown origin (written by no builder) and were emptied with the move to the units: an animal without CAPRI input cost in a region read NaN, the NaN reached the NLP's objective (for an activity fixed at 0, CAPRI keeps it out of the model), and IPOPT stopped with Invalid_Number_Detected in 16 regions, whose last point was kept.

- **Effect:** r160 (not used); no other run
- **In 9t:** no
- **Status:** **fixed**: an activity without CAPRI input cost and without base level costs 0 (its level is fixed at 0); one with a base level raises an error; the regional NLP refuses a non-finite matrix or vector. r161: all regional solves optimal

<a id="k89"></a>
### K89: Failing regional solves take most of IPOPT's time (found 29 October 2026)

The linear-solver benchmark (tools/check/linear_solver_bench.py: the mini-EU Farm-to-Fork run, every regional IPOPT
solve repeated with MA27; branch hsl-option) recorded 908 solves: the 860 that both solvers finished took 63.5 s of
IPOPT time with MUMPS, the 48 that failed with either solver took 260.9 s, 80% of the IPOPT time (45 failed with
both: MUMPS ended 34 as Infeasible_Problem_Detected and 11 at its iteration limit; 3 failed with MA27 only).
They are probably the tries of the fallbacks (JRC121368's relaxed N target, the mineral-cap exemptions of BG020000 and
HR000000, K71); which solves they are is not recorded.

- **Effect:** run time only
- **In 9t:** –
- **Status:** **fixed** (measured 30 October 2026, below); diagnosed 29 October 2026 (the project lead's decision: the cause first;
  tools/check/regional_failure_trace.py, the mini-EU Farm-to-Fork run in one process: 905 solves, 345 s of IPOPT, 43 failed, 254 s).
  210 s are one episode in NL320000 at the scenario's first iteration: its solve at the tiered N target fails (warm
  start 3,000 iterations, cold start infeasible), then the mineral-cap exemption search (written for the Green Deal's
  caps, supply_module._capri_nlp_solve) exempts its crop groups one at a time, twice each: 30 cold solves, all
  infeasible or at the iteration limit; JRC121368's relaxed target (K57) then solves in 59 iterations and is kept, so
  every later solve of NL320000 succeeds. The caps are not what makes NL320000 infeasible, the N target is. The rest:
  the cap searches of BG020000 and HR000000 (the exemptions they need, found: PERM, ROOF; about 30 s) and a few failed
  starts of the jump check. In a full run of 221 units the NL320000 episode is the same single event, so its share of
  the run time is a few percent, not the mini run's 74% of IPOPT time (an estimate). Options: try JRC121368's relaxed
  target before the cap search where a tiered N target is in force (identical results where the cap search fails, as
  in NL320000); or a solve without the N-surplus row first to see which constraint makes the problem infeasible
  Left as it is for now (the project lead's decision, 29 October 2026), to be taken up again later
  29 October 2026 (commit acda673): on a failed solve under a tiered N target the problem is solved once without
  the N-surplus row; feasible there, the N target is the cause, and JRC121368's relaxed target is tried before any
  cap exemption (its own solve still searches exemptions where caps bind). Measured 30 October 2026 with
  tools/check/regional_failure_trace.py on the same mini-EU Farm-to-Fork run with the code of that day (this fix and the others
  since the diagnosis, the warm start of batch 5 among them; converged in 7 iterations): 261 regional solves, 135 s of
  IPOPT (345 s in the diagnosis), 14 failed, 60 s (254 s); NL320000's episode 8.6 s (210 s), the part this fix
  addresses. The rest are
  the first mineral-cap exemption searches of BG020000 and HR000000 (43 s; their exemptions PERM and ROOF are needed
  and kept for the scenario, K71) and one or two failed starts of FI190000 and AT330000. **Fixed.**

## NLP check (tools/nlp_check), what it showed

- The check reproduces the conic model when given its own relations (objective within 1e-8 once K2 is accounted for).
- Fertiliser technologies: one regional share per technology (CAPRI) and one share per crop (the conic model's
  registered departure) give the same optimum in all five regions (1e-10): the departure costs nothing there.
- No multiple local optima: every start that converged found the same optimum (spread ≤ 1e-8).
- CAPRI's literal per-head feeding (bilinear) is hard for IPOPT: FRH0 and IE05 found no feasible point from any of five
  starts, not even from the conic solution; the total-feed form (same feasible set, convex) solves everywhere.
- After K1 and K2 the conic solution is CAPRI's exact optimum: objective within 1e-8–6e-7 of IPOPT on CAPRI's form
  (IE05 1e-5, Clarabel AlmostSolved), N prices equal to 0.01 EUR/kg, CAPRI's N balance met (violation ≤ 0.03 t N).
- Effect of K1 + K2 on the full runs: Farm-to-Fork gap 4.29 → 4.28, ammonia options' adoption toward CAPRI's (housing
  19.9 → 19.5%, CAPRI 12; covered storage 41.9 → 41.3%, CAPRI 34); Green Deal within 0.5 points; no other EU indicator
  moves more than 0.2 points. Regionally larger (DE94 pigs and broilers ~2%).
- Test suite: 92 passed, no warnings (K7).

<a id="k86"></a>
### K86: Ammonia housing and storage options without their farm-size cost curves in Denmark, Lithuania and Croatia (found 27 October 2026, builder reproduction audit)

tools/build/build_ammonia_cost_curves.py fits CAPRI's farm-size cost curves (ammo_tech.gms m_CostAmm) for the regions of
its manure data, keeping a member-state code only for a fixed list (MT, CY, LU, EE, LV, SI): the member states without
regional detail of an older CAPRI. DK000000, LT000000 and HR000000, regional units of CAPRI star 3.0 with all the inputs
(60 manure rows, 6 farm-size head rows, prices), get no curve, and build_ammonia_technologies.py then takes the curve's
terms as 0: e.g. air purification for fattening pigs and sows costs 0 in DK and LT (7.9 EUR in DE110000, 2.6 in
EE000000), low-emission housing for dairy cows 28.9 and 10.5 (112.2 in EE000000), and every curvature term (CostParSqr)
is 0 there. CAPRI computes the curves over all its regional units (ammo_tech.gms, rs). CZ010000 (Prague) also has no
curve, for another reason: the holdings per farm-size class (CAPRI's p_holdLSU, the heads per holding's denominator)
are missing for it and for CZ000000 in the exported data, so no farm-size class has a cost; its heads fall back to
the national ones (the builder's registered fallback). Whether CAPRI has holdings for CZ010000 in its own data: to check.

- **Effect:** the cost and curvature of the ammonia housing, storage and air-purification options in DK000000,
  LT000000, HR000000 (and CZ010000); every run with the ammonia options
- **In 9t:** not checked
- **Status:** **fixed** (27 October 2026, in dev since; Prague checked 29 October 2026): fixed in the builders (branch data-fixes): the cost curves, the AD option
  (build_ad_option.py, which had LU000000, not a unit, and missed HR000000) and the Nitrates Directive tables
  (build_nitrates_directive.py, the same list) take the regional units; the ammonia chain to be rebuilt
  (build_ammonia_cost_curves -> build_ammonia_technologies -> build_ad_option -> build_ammonia_tech_model ->
  build_manure_n2o, build_n_cascade) and rebuilt: DK000000, LT000000, HR000000 now have their curves (e.g. air
  purification for fattening pigs 7.62, 2.61, 2.93 EUR; curvature terms no longer 0). The AD option and the Nitrates
  Directive tables come out unchanged: Croatia is absent from CAPRI's AD base data (p_VSER) and from those tables'
  sources, so CAPRI has no AD option there either. The builder now lists the units left without a curve: CZ010000 and
  Norway's six (no ammonia options built for Norway, registered). Prague (29 October 2026): CAPRI's own holdings data
  (dat/scen/ghgtech/holdingsLSU.gdx, as exported to p_holdLSU.csv) has one row for CZ010000 (poultry, the largest class),
  so in CAPRI as well no heads per holding exist for its other animals (ammo_tech.gms l. 1355-1362, defined only where
  p_holdLSU is), m_CostAmm has no shares for them and v_alpha, v_beta stay 0: the option's own farm-size terms are 0
  and its CostParLin is the manure-storage term added on (l. 2120-2121; e.g. low-emission housing for dairy cows (DCOL) 5.36,
  the storage term). The model's file has the same values, so this is CAPRI's result, not a gap

<a id="k87"></a>
### K87: Builder outputs that do not follow from their builders (reproduction audit, 27 October 2026)

tools/check/reproduce_builders.py runs every builder on the committed inputs and compares what it writes with the
committed files. 117 invocations; most reproduce their files exactly. Found:

- `2017/supply/crop_cost_shares.csv` (the supply module's fertiliser cost share where CAPRI has no regional
  coefficient): rounded to 3 decimals (up to 2.9% relative for small shares); its builder also leaves out the eight
  member states that are one regional unit each (the old test "code does not end in 000000").
- `validation/greendeal_2030/capri_unit_values_max_2030.csv` (without the 34 TABO rows its extractor wrote): removed 30
  October 2026 with the max invocation, read by no code.
- Files written before the full-precision decision of 27 October and not rebuilt since: the market builders' outputs
  (bilateral flows, regions and quotas, biofuel, dairy, feed bulks, GL demand, processing, sugar, use components,
  EU member-state balance, fertiliser distribution priors, land-use change, CAP greening, cost savings) differ from
  their builders' output by 3e-10 to 5e-8 relative, five of them by up to 5e-6 (feed and biofuel use shares, dairy
  demand elasticities, feed by-product weights): the committed files' rounding.
- `recalibrate_trade_2017.py` writes a backup copy
  (`trade_flows_2021.csv.superseded_by_2017`) wherever it is absent, so in every clean checkout.
- Files several builders write in turn (`yields.csv`, `variable_costs.csv`, `capreg_producer_prices.csv`): a builder
  alone differs from the committed file where a later one overwrites its columns; to be checked as a chain
  (`--chain`), not done yet.

- **Effect:** crop_cost_shares: the fertiliser cost of crops without CAPRI's regional coefficient; the rest no model
  effect beyond the last digits
- **In 9t:** –
- **Status:** **fixed** (27 October 2026, branch data-fixes, with the reference runs of that push): the two builder
  fixes (crop cost shares over every unit; the two stray outputs dropped), every listed file rebuilt; the files
  downstream of the full-precision cost savings rebuilt too (genetics, low-N feed and supplement effects: dsav up to
  2e-4 relative, a difference of two calibration runs' savings; histosols 2e-6). Re-audit: every rebuilt builder
  reproduces its files exactly; the chain extract_all_from_data2 -> build_capri_base -> build_crop_economics_2017 ->
  build_shg_split -> build_animal_yields -> build_eu_producer_prices reproduces yields.csv, variable_costs.csv and
  capreg_producer_prices.csv. Not re-checked: the recipe PMP files (2e-9, used only with pmp_source = recipe)

<a id="k88"></a>
### K88: Builders that still round the values they write (found 27 October 2026)

The exact-I/O decision of 27 October (K82) has every CSV read parse floats exactly and every builder write full
precision. Reads are exact everywhere (capri_mod/tests/test_exact_io.py checks it statically; the last three inexact
reads, in build_nuts2024_reporting.py and compare_baseline_capri.py, fixed). But 20 builders still round values before
they write them: 72 calls, e.g. build_ammonia_technologies.py (costs and shares to 6 decimals), build_ad_option.py
(6-9), build_tariffs_2017.py, build_feed_byproducts.py, build_n_cascade.py, build_enteric_feed_factors.py (4-5),
build_biofuel_market.py and build_dairy_world_markets.py (3). The reproduction audit cannot see them (a builder that
rounds reproduces its own rounded file). Some may round keys or comparisons rather than outputs: to sort out per call.

- **Effect:** the last digits of these files (1e-6 and smaller relative for 6 decimals; up to 1e-3 for 3 decimals of
  small values)
- **In 9t:** –
- **Status:** **fixed** (28 October 2026). The roundings removed in the builders (every one rounded a written value,
  none a key or a comparison; the roundings of printed summaries moved into the prints); ROUNDING_ALLOWED empty. Every
  builder run in order on the committed sources (reproduce_builders.py --chain --keep; pushed with batch 1, reference
  runs r177, r178). Census on dev afterwards (each builder alone on the committed inputs, 314 outputs): 305
  byte-identical; 7 written by several builders in turn, reproduced by their last writer; 2 not reproduced because the
  build list ran a reader before its input's builder (ammonia_tech_model.csv read ad_option.csv, which read
  n_cascade_factors.csv, each built later in the list than its reader): the technology model's initial shares off by up to 1.6e-4
  relative, the AD option by 2.6e-11. The ammonia chain now runs in dependency order and was rebuilt (batch 2).

<a id="k90"></a>
### K90: The wheat market's world price is CAPRI's soft-wheat price, not its wheat product's (found 29 October 2026, making build_world_prices.py)

The model's wheat market SWHE is CAPRI's market product WHEA (capri_data/codes/model_commodities.csv, from
build_feed_bulks.COMMODITY), but its world price in world_prices.csv is FAO_agg's 'World'.'PMRK'.'SWHE'.'BAS', 171.93
EUR/t, as the file has held it since the earlier writer, not 'WHEA', 196.60. FAO_agg's WHEA price lies above both
its soft and durum wheat prices (171.93, 173.00), so it is not their average; which one CAPRI's market model starts
from for WHEA is not checked yet (arm/ data preparation).

- **Effect:** the level of the wheat market's base world price (`world_prices.csv`); the outer loop's price signal is
  its ratio to the base, so the level cancels there; where else the level enters the bilateral market is not traced.
  For comparison: CAPRI's 2017 market solution (market_base_1717) has a World PMRK of WHEA of 157.7 EUR/t, but its
  World rows are far from FAO_agg's for other products too (soya 102.7 against 325.7), so it is no check
- **In 9t:** not checked
- **Status:** **fixed** 29 October 2026 (batch 5; the project lead's "fix everything"): the wheat market takes CAPRI's
  WHEA world price (196.60 EUR/t), the price of the market product it is in CAPRI (no market of CAPRI's carries
  'SWHE'); effect measured in the batch's gate runs

<a id="k91"></a>
### K91: CAPRI's trend projection (captrd_2030.json) has no extractor (found 29 October 2026, the data pipeline)

capri_data/trajectories/captrd_2030.json, the alternative baseline trajectory (`--trajectory captrd`; the default is
CAPRI's 2030 reference, capri_ref_2030.json), holds CAPRI's CAPTRD trend factors extracted from a series slice
(its `_provenance`: "/tmp/series_slice.csv", per-activity medians of per-region cumulative ratios, band 0.2-5).
Corrected 29 October 2026 (registry migration): the extractor is in the repository, capri_mod/projection/captrd_import.py
`extract_trajectory` (it writes exactly the file's `_provenance` keys); missing are its input (the series slice of the
project lead's CAPTRD p_result export, not kept) and a builder that calls it. tools/build/build_trajectory_model_keys.py adds the model's activity and region
keys to the file in place (idempotent: rerun on its output, it writes the same file), so the file cannot be built from
blank; it was taken out of the pipeline's builder list (tools/check/reproduce_builders.py NOT_AUDITED). Beyond the
missing script, the step overwrites a BULL growth entry with BULF's, so whether the slice had a BULL factor of its own
cannot be told from the file.

- **Effect:** the `captrd` trajectory only (not the default runs)
- **In 9t:** not checked
- **Status:** **fixed** 29 October 2026 (batch 5): tools/build/build_captrd_trajectory.py builds the file from blank
  from CAPTRD's results of the base-2017 run (capri_reference/captrd_results/1770/series.csv.gz) with
  `extract_trajectory` and `build_trajectory_model_keys.add_model_keys`; it reproduces the earlier file's growth
  factors and all 442 entries keyed by the model's regions exactly (so the same source run); only CAPRI-keyed regional
  entries differ, where the NUTS-2016 model's keys step had overwritten them. captrd_import.py's docstring corrected

<a id="k92"></a>
### K92: Farm-to-Fork changes furthest from JRC121368, besides the milk price (K13) (found 29 October 2026, registry migration)

In the last Farm-to-Fork 2030 run whose indicators are tabulated (r145, README section 8 table; r161 in
`FITNESS_FOR_USE.json` within about 0.5 points), against JRC121368 (Figures 5 and 7, Table 15): pork price +18.0% (CAPRI
+43) while pigs fall as in CAPRI (-13.9%, -14.5); poultry price +15.1% (+18); oilseed price +14.4% (+11); cereal price
+10.6% (+8); vegetables and permanent crops +11.7% (+15); dairy cows -3.4% (-10); poultry -11.9% (-16.5); manure N2O
-18.2% (-3.2); ammonia -37.4% (-33); non-CO2 GHG -18.8% (-14.8). Close to CAPRI: beef animals, cereal, oilseed and
vegetable production. The comparison is not like for like (JRC121368 ran the 2020 CAPRI, base 2012; the model is star
3.0). The registry's earlier diagnoses (pork: EU exports absorb the supply cut at CAPRI's rho2; dairy: cows expanding
where the N target barely binds) were made on structures since replaced and are not re-checked.

- **Measured 11 November 2026 on CAPRI star 3.0's own Green Deal 2030 run** (the project lead's, against its reference; full-EU greendeal2030, damped manure pool prices; not the Farm-to-Fork of JRC121368): pork +7.9% against +12.9, poultry +8.8 against +13.5, cereals (soft wheat) +5.5 against +8.9, oilseeds (rape) +6.2 against +8.2; fattening pigs -6.1% against -9.2, broilers -5.9 against -8.1, dairy cows -1.2 against -1.6.
- **Effect:** Farm-to-Fork meat and crop price levels, the dairy herd, poultry, manure N2O (README "Not sound for")
- **In 9t:** –
- **Measured 4 December 2026 on ckpt13** (the cloud's full-EU Green Deal 2030 at e35a405, tools/check/compare_capri_gd.py against CAPRI star 3.0's own Green Deal step): pork +12.8% against +12.7, poultry +13.6 against +13.3, soft wheat +9.5 against +8.8, rape +8.0 against +8.4; fattening pigs -9.3% against -9.2, broilers -7.9 against -8.1, dairy cows -1.6 against -1.6.
- **Status:** **narrowed** (4 December 2026, the project lead's decision, 4 December 2026, 17:52: "close f2f issues"): against CAPRI star 3.0's own Green Deal step these indicators are within 0.7 points; the Farm-to-Fork gap to JRC121368 (another CAPRI version) is left, to compare only if CAPRI's own Farm-to-Fork results on star 3.0 come. Before: open, waiting for CAPRI's scenario results (the project lead's decision, 29 October 2026: kept open with its reference). Needed then: CAPRI's Farm-to-Fork 2030 market and supply results behind the indicators: per member state and EU the prices (PPRI, ARM1P) of pork, poultry, cereals, oilseeds, vegetables and permanent crops, the herds (dairy cows, poultry), net trade of pork and poultry, and manure N2O and ammonia by source; to be exported with tools/gams/export_capmod_results.gms (run on a CAPRI installation where the scenario was solved); the project lead's installation has none of them so far. Before: **open**. The current reference run r182 (29 October 2026; tools/check/compare_runs.py --capri) gives
  the same picture: pork price +18.7% (CAPRI +43), milk +21.7% (+1.5, K13), poultry price +15.7% (+18), cereal +10.7%
  (+8), oilseed +14.4% (+11), vegetables and permanent crops +12.4% (+15); dairy cows -3.5% (-10), poultry -12.2%
  (-16.5); manure N2O -18.3% (-3.2), ammonia -37.7% (-33), GHG -18.9% (-14.8); mean absolute deviation over the 24
  indicators 4.44. Next, per indicator: pork through the EU pork trade response of the bilateral market, dairy
  through the regional N shadow prices against the change in cows; CAPRI's own Farm-to-Fork results would be the
  reference (K13)

<a id="k93"></a>
### K93: CAPRI mitigation options not built, and the documents disagree on which are in (found 29 October 2026, registry migration)

Not in the regional model: 3-NOP (built 29 October 2026), legume share (LegSh), tillage (ConsTill, NoTill), urea substitution (UreaSubst),
buffer strips, biodiversity options and biochar (`docs/MITIGATION_IN_SUPPLY.md`: "not built; their LEACHN_/RUNSURFN_
terms held at CAPRI's reference"); CAPRI's constraint on total ration fat (SupplementPerc_) is not carried. These are
recorded only inside the status texts of K50 and K51 (resolved table) and README's "Future (not scheduled)", not in
`docs/dev/DEPARTURES_FROM_CAPRI.md`. On linseed the documents disagree: MITIGATION_IN_SUPPLY.md says it is in
(`build_supplement_effects.py`), README and `capri_regional_nlp.py`'s header list it as not yet in CAPRI's form.

- **Effect:** runs with an emission tax (3-NOP acts on enteric CH4); leaching and runoff where tillage or buffer strips
  would act (held at CAPRI's reference); size in the model not measured
- **In 9t:** –
- **Status:** **resolved 28 November 2026**: every option of CAPRI's star 3.0 supply model built, the last ones (buffer
  strips, landscape features, rotational grazing, biochar) behind CAPRI's switches, off as in the Green Deal group;
  their departures in the register (DEP-8). Before: **open**: registered as a departure (docs/dev/DEPARTURES_FROM_CAPRI.md, 29 October 2026) and the linseed
  statements made to agree with the code (linseed and nitrate are in: columns of the regional model from
  `supplement_effects.csv`); building the options remains. Scoped 29 October 2026: CAPRI's Green Deal technology
  file (refpol_endotech_all_sup.gms, active_technologies.csv) switches on 3NOP, LegSh, ConsTill, NoTill and UreaSubst
  among those not built. 3NOP (envind/line_nitr.gms l. 58-61, 83-86, 124-143, 217-221): dairy cows in stables for
  305 of 365 days, 0.09% of dry matter, CH4ENT cut by 32.36 + 0.282 (dose - 70.5) - 0.915 (NDF - 32.9) - 3.08 (fat -
  4.2) %, the ration's NDF and fat shares from CAPRI's digestibility table p_digestPar (envind/def_digestibility.gms:
  NRC 2001 and INRA 2002 values written in CAPRI's code, then cleaned per region in digestibility.gms) over the
  activity's base ration; cost 175 EUR per kg of active substance; no cost saving. Without an emission price its
  share stays 0 (CAPRI's calibration), so it acts in the carbon-tax runs only. Needs p_digestPar as data (a CSV built
  from CAPRI's code) and the rations' dry matter. **3-NOP built 29 October 2026** (tools/build/build_digestibility_table.py: CAPRI's table to
  CSV; tools/lib/_capri_digest.py: digestibility.gms's steps; build_supplement_effects.py: 3NOP_Tot rows, CH4ENT -25%
  to -57% (median -35%), about EUR 95 per dairy cow and year; the accounts' combination of the supplements corrected so linseed and
  nitrate keep their overlap term with 3-NOP present); acts in the carbon-tax runs only. Remaining: LegSh, ConsTill,
  NoTill, UreaSubst, buffer strips, biodiversity options, biochar. **Where the rest would act** (checked 29 October 2026 in CAPRI's own Green Deal 2030 result,
  scen_greendeal_2030.txt): LegSh is adopted on 0.002% of the EU's other fodder (NL12 1.8%, every other region 0), 3-NOP
  at its 1e-6 floor, and UreaSubst, the tillage options, buffer strips and the biodiversity options carry no level at
  all (not active in that run); so none of them moves CAPRI's Green Deal or Farm-to-Fork result, and their port matters
  for the emission-tax runs (and scenarios that switch them on)

  **UreaSubst, scoped 29 October 2026 (port started):** CAPRI's form (envind/ammo_tech.gms l. 2353-2372, 3041-3107; supply/supply_model.gms GASTOTNETF_ l. 3366-3377, GWPCO2UREA_ l. 3966-3972, GHG_Mit_Cost_ l. 5062): one share m per region of the mineral N bought, 0 <= m <= MaxShare = p_fracUseFert(MS, Ureum) (LitRev_inputs), IniShare 0; cost per t N bought costParLin = (UVAG(NITF) - 289 x 60/28 x 1.019^(BAS - 2007) x (share urea + other)) / share other, case 3 calibration (relSubs0 0.2, relSubs1 1.2, pmpParSqr = (Subs1 - Subs0) / MaxShare, pmpParLin = Subs0 - costParLin); effects: the mineral N's NH3 loss x (1 - m x (EF_NH3 urea - EF_NH3 other)) (the model's cascade n_cascade.netf already takes these arguments) and CO2UREA = N bought x (IniShare - m) x 44/28 in the tax. Data: FracUseFert.csv written again by build_ammonia_tech_inputs.py (batch 8). Found on the way: the accounts' urea share (crop_co2_coef.csv, implied by CAPRI's 2017 CO2UREA / NMIN) differs from LitRev's p_fracUseFert, which CAPRI's simulation loads (ammoLitRev on; envind/ammo.gms l. 285-290): Czechia 0.116 against 0.016, Austria 0.032 against 0.014, Germany and Spain equal; which one CAPRI's 2030 runs use for CO2UREA is to be settled from its 2030 results (the Green Deal reference reports CO2UREA under 'UreaSubst' and 'CARB', meaning not yet established) before the port
  **Urea share settled 29 October 2026** from CAPRI's own Green Deal 2030 result (res_2_1730greendeal_refpol_endotech_all_ini,
  dataOut): for every country listed (EU27, UK, Turkey, the Balkans; Norway has no entry) CO2UREA booked under
  UreaSubst equals the mineral N bought (MINFER.NITF) x LitRev's p_fracUseFert(Ureum) (FracUseFert.csv) x 44/28 to
  six digits (CZ 7.306 kt = 290.57 x 0.016 x 44/28). CAPRI's simulation therefore uses LitRev's share, as
  envind/ammo.gms l. 285-290 loads it; the accounts' share (crop_co2_coef.csv, from CAPRI's 2017 CO2UREA / NMIN) is
  CAPREG's [corrected 9 December 2026, K275: that entry is the part the option avoids at full adoption; the
  emission takes the year's FracUseFert of sim_ini less the share switched]. The GROF.CO2UREA and CARB entries of the same result are another quantity (GROF = CARB x 44/12 in every
  country: carbon and its CO2), not the urea term. Consequence: the model's reported CO2_UREA (environmental_module,
  crop_co2_coef's urea_share) is CAPREG's base-year share, not CAPRI's 2030 simulation's (CZ 0.116 against 0.016);
  switched to FracUseFert the same day (tools/build/build_ghg_coefs_2017.py; reporting only: CO2 from urea is
  outside CAPRI's GGWP tax base; Norway stays at 0, its p_NO_FracUseFert not in hand). EU CO2 from urea changes
  with the next runs (e.g. Romania 0.342 -> 0.050, Croatia 0.337 -> 0.050, Poland 0.249 -> 0.345)
  **UreaSubst's incentives measured 31 October 2026** (before building it; scratchpad script, CAPRI's rules): CAPRI's
  calibration (case 3, or case 4 where the mineral N price is below the urea price, Bulgaria and Czechia) leaves a
  marginal cost at a zero share of Subs0 per t of N bought, 6.9 (Hungary) to 342 EUR (Italy), median about 58. The
  option's gains per unit share and t of N bought: the N it saves (the mineral N's NH3 loss falls, so more of the N
  bought reaches the crops: GASTOTNETF_ in fertDist, supply_model.gms l. 1143) worth 1.2 (Sweden) to 19 EUR (Italy) at
  the 2017 N price, below Subs0 in every member state (closest Hungary 4.0 against 6.9, Slovakia 4.1 against 17.2);
  CAPRI's GGWP tax gives none: with CAPRI's MITERRA fractions the N kept from volatilising raises the direct N2O (1.11%
  of the N left) by more than it cuts the indirect N2O of the NH3 (EF4 1%), so at 100 EUR/t CO2-eq the tax adds 0.05
  to 0.55 EUR per unit share; CO2 from urea is outside the GGWP (GWPCO2_ is CO2LIM only, GWPTOT_ l. 3980). So the
  option stays at 0 in the model's scenarios at base prices; it would move where the N bought is worth much more than
  its price (a binding mineral N cap: Hungary roughly from 560 EUR/t N above the price), under an NH3 price, or with a
  tax on CO2UREA (157 EUR per unit share and t N at 100 EUR/t CO2). Building it touches the fertilisation block's
  first-order conditions (the mineral N's efficiency becomes a function of the share)
  **UreaSubst parked 31 October 2026** (the project lead's decision): not built until a scenario with an NH3 price, a
  tax on CO2UREA or a binding mineral N cap where it could move is planned; CAPRI's form and this analysis are the
  starting point
  **The remaining options scoped, 31 October 2026** (code reading; CAPRI's 2030 reference res_2_1730greendeal_refpol_endotech_all_ini
  and its maximum-mitigation run scen_greendeal_2030.txt). Correction first: the statement above that LegSh, UreaSubst,
  the tillage options, buffer strips and the biodiversity options "carry no level" in CAPRI's Green Deal 2030 result,
  and so "none of them moves CAPRI's Green Deal or Farm-to-Fork result", was read from scen_greendeal_2030.txt, which
  is CAPRI's maximum-mitigation run (refpol_endotech_all_max, K38), not a Green Deal or Farm-to-Fork scenario; it is not
  evidence about those scenarios, and it is not even right for that run: conservation tillage carries SHARE 1 there in
  most regions (3,258 regional entries, median 1; ConsTill's initial shares in the 2030 reference are e.g. Denmark 0.107,
  NoTill 0.013). What the code says instead:
  - buffer strips, the biodiversity options and biochar are not in CAPRI's Green Deal technology lists
    (pol_input/greendeal/refpol_endotech_all_ini.gms l. 216: ghgTechActiveCarb LegSh, WinterCov, ConsTill, NoTill;
    biochar and rotGraz commented out; the landscape options off): nothing to port for the Farm-to-Fork and Green Deal
    runs;
  - conservation tillage (ConsTill): no yield effect (p_tillYldFrac 1 in every zone, envind/tillage.gms l. 454-456), a
    cost saving (costParLin 46 - 60 - 7 = -21 EUR/ha, l. 403) calibrated away at the initial share, its soil carbon
    (CO2SEQ) outside the GGWP tax base and its runoff effect commented out (l. 561-566): without a soil-carbon price it
    stays at its initial share, which the 2030 reference's yields and costs already contain;
  - no-till (NoTill): yield 0.9 of the regional mix in CAPRI's North and Center zones, 1 in the South (l. 450-453;
    applied directly or through the T1/T2 split, %NoYieldEffect%, l. 486-535, the Green Deal file's setting not
    checked), leaching of mineral and manure N up 24% and 38% (l. 562-563, active), N2O of mineral N up 12% (8% South,
    l. 580-583); so its share would respond to crop prices and to the GGWP tax (both against it) from small initial
    shares (Denmark 0.013); the effect on production and emissions is that small share's change times those factors,
    not measured;
  - legume share in temporary grassland (LegSh): MaxShare 1, its scenario response not measured (in the
    maximum-mitigation run 1.9e-5 of the EU's area);
  - urea substitution: the incentive analysis above does not depend on CAPRI's result files and stands; the sentence
    "CAPRI's own Green Deal result shows no adoption either" in the 31 October discussion came from the same
    maximum-mitigation run and is withdrawn.
  Status of the remaining options: buffer strips, biodiversity options and biochar need nothing for CAPRI's Green Deal
  and Farm-to-Fork runs; conservation tillage none without a soil-carbon price; no-till and LegSh are the two whose
  scenario response could be non-zero, small by the code's terms, unmeasured.
  **Tillage and the urea substitution built, 21 November 2026** (the project lead's request "build even these"; the
  parking of 31 October above is lifted: the Green Deal's N-surplus row is the binding N cap under which the urea
  substitution can move, and CAPRI's Green Deal has it at 0.017 in DE21, 0.025 in ES41). The correction of 31 October
  on the yield also holds the other way: the Green Deal files set NoYieldEffect 1 (refpol_endotech_all_sup.gms l. 202,
  the same in _ini and _max), which resets cropyld to 1 (tillage.gms l. 504-526): no yield effect of no-till in these
  runs.
  - ConsTill and NoTill (tools/build/build_tillage_options.py, tillage_options.csv; equations/tillage.py): the shares
    of the tillage area (the levels of CAPRI's CFACTOR_ARAB crops, 24 of the model's), initial shares from the SAPM
    survey (tillageCover.gdx, the project lead's gdxdump), costParLin -44 and -21 EUR/ha, CAPRI's calibration cases
    (2 in 441 of 452 rows, 4 in 11), TotMit_ (their sum at most 1), the cost on the tillage area (GHG_Mit_Cost_,
    supply_model.gms l. 5077-5080); NoTill's effects: the N2O of mineral N in GASTOTNETF_ (othImpact -0.12 North and
    Center, -0.08 South, that is +12% / +8% at share 1) and the leaching of soil and manure N in LEACHN_ (-0.24 / -0.38
    x the tillage share of the crop area). EU only (%TillInAllRmssup% off, tillage.gms l. 586-587). The calibration
    takes DEP-30's rule (the model's own marginal value of the share in place of CAPRI's costsaving0); the N2O term
    moves from the initial shares on CAPRI's reference efficiency (DEP-52, 0.2% of that N2O at the median). Erosion carbon
    (CO2ERO, CARBERO_) is in the table but not in the model (no carbon price in these runs).
  - UreaSubst (tools/build/build_urea_subst_option.py, urea_subst_option.csv; equations/ammo_tech.py): the share of the
    mineral N bought switched from urea, 0 to the member state's urea share, its NH3 effect in GASTOTNETF_, case 3
    (case 4 where the cost is negative, 6 of the 32 countries with data, EU and neighbours), the cost on the N purchases (l. 5063); the accounts'
    NH3 of mineral N and CO2 from urea take the share. CAPRI does not inflate its cost to the simulation year (KEPT-9),
    reproduced.
  - **Measured** (21 November 2026): the baseline keeps both tillage options at their initial shares and the urea
    substitution at 0 (test_capri.py::test_tillage_and_urea_substitution_keep_the_base_in_the_baseline, DE21). In a
    six-unit Green Deal probe at CAPRI's prices (FR52, ES51, NL22, IT20, DE21, ES41; 12 iterations,
    capri_comparison.toml) against CAPRI's Green Deal step: ConsTill at its initial share in all six (CAPRI's too);
    NoTill 0 in FR52, NL22, IT20 and DE21 (CAPRI 0 in all four; initial shares 0.080, 0.008, 0.019, 0.009), ES51 0.182
    -> 0.120 (CAPRI 0.115), ES41 0.083 -> 0.032 (0.031): its extra N2O loss of mineral N, valued at the N-surplus
    dual, against its flat cost curve; the urea substitution 0 in FR52, NL22, IT20 (CAPRI 0), DE21 0.019 (0.017), ES51
    0.016 (0.017), ES41 0.025 (0.025). The N-surplus dual unchanged (median 0.966 of CAPRI's, as without the options).
    ES51's regional model needed the inner model's duals widened once in the scenario (the registered relaxation,
    DEP-10), which the probes without the options did not; its dual within 0.001 of theirs.
  - LegSh (tools/build/build_legsh_option.py, legsh_option.csv; equations/leg_share.py), built the same day: the share v
    of other arable fodder (OFAR) whose temporary grassland part (1 - the fodder legume share) has its legume share
    raised, 0 <= v <= 1 (MaxShare), IniShare 0; OFAR's fixation x (1 + othImpact v) (othImpact the member state's,
    leg_share.gms l. 33-47: 0 where its grassland rate is at least 0.15, so no rows for EE, EL, HU, IT) in NUTNED_
    (the share of OFAR's need removed, D b o k / (D (1 - b) k + a), with v_cropNutNeedAddFact from sim_ini_21730,
    added to the reference export), in the N-surplus row (e_BIOFIX, the technology mix column's factor included)
    and in the accounts' fixation; the cost per ha of OFAR (miti_data_jul15's member state parameters on the temporary
    grassland part, l. 40-42), calibrated with DEP-30's rule in place of p_fertCostGains (l. 53-73). Not in the model:
    its soil carbon (CO2SEQ into GLUC) and its fixation's N2O (DEP-8). 185 regions of 23 member states.
    **Measured** (21 November 2026): the baseline keeps it at 0 (DE21, in the baseline test above). Six units at CAPRI's
    Green Deal prices (ES62, CY, PL52, DE21, FR52, ES41; 12 iterations, capri_comparison.toml) against CAPRI's step:
    CY 0.121 (CAPRI 0.095), DE21, FR52, ES41 0 (0), PL52 0 (0.011), ES62 0 (0.927). ES62's first-order condition
    written out: per unit of the share the N need it removes is worth 28.74 kEUR (its group's NUTNED_ multiplier 13.86
    EUR/kg) and the fixation it adds costs 28.69 in the N-surplus row (dual 13.99), so the option does not pay its
    Subs0 (OFAR's level 0.071 thousand ha, CAPRI 0.071). In CAPRI's step the need is worth more than the surplus row
    charges: D_NUTNED / NITF of OFAR 19.48 EUR/kg in CAPRI's money, 15.25 in the model's, against its surplus dual 13.10
    (1.16 times; the model 0.99). The option is CAPRI's; the value of N need relative to the surplus dual in ES62 is
    the N block's, with K196 (the model's need multiplier there is about its surplus dual; why CAPRI's is 16% above
    its own is not traced).
  **The ration-fat limit SupplementPerc_ built** (21 November 2026; supply/supply_model.gms l. 608-633, its slack's
    penalty in GHG_Mit_Cost_ l. 5103-5112, the bounds set_miti_bounds.gms l. 471-476): per cattle animal with the
    linseed column, the ration's fat over the dry-matter intake D equals a percentage of at most 5% plus a slack, the
    slack penalised by 999999 x share^2 x herd x D / 1000 (CapriRegionalNLP._supplement_fat_block; equations/
    supply_model/feeding.py SupplementPerc_ in the total form, the row times X / X0, so the share z / X enters as the
    heads z; mitigation.py GHG_Mit_Cost_supplementSlack). The feed bulks' fat per kg as fed (supplement_fat.csv,
    tools/build/build_supplement_fat.py) is CAPRI's p_emisFeed TotFAT (line_nitr.gms l. 175-176) from the ether
    extract of digestibility.gms (l. 31-60, 200-232; its statements: equations/digestibility.py, shared with 3-NOP's
    fibre and fat in tools/lib/_capri_digest.py) at the simulation's data (capmod.gms runs it with "Y", sim_ini_21730's
    2030 point: the member state's FEDM, INTF none, the DRMA contents, the unit's FLEG). D is CAPRI's 2030 intake,
    365 x its p_animReq(DRMA) (sim_ini_21730) of the animal's activities weighted by their places, also the basis of
    the supplements' dosage and cost (supplement_effects.csv dm_intake; since 23 November 2026, before breeding.gms's
    estimate at the run's requirements); departures: register DEP-53. The model's base fat share over D: median 2.3-3.8% by animal (DCOW 3.6%, BULL 3.75%), above 5%
    in 93 of the 1,074 region-animals (BULL 35, DCOW 28), where the feeds alone exceed CAPRI's limit and any linseed
    takes the penalised slack unless the ration's fat falls (CAPRI's maximum shares carry its own fat correction,
    l. 242-267, from its fat shares, not the model's). Check against CAPRI's ini run (v_SupplementPerc +
    v_supplementSlack of costsavings_ini_21730_jul15, the project lead's export; the mean over the model animal's
    activities): the model's share over CAPRI's has a median of 1.04 (quartiles 0.97 and 1.11; DCOW 1.06, BULL 1.11,
    HFRS 0.92), correlation 0.36-0.76 by animal; NL22 is 1.17-1.22 times CAPRI's for the cows and bulls; CAPRI has 19
    activities above 5% at ini. Not traced: the comparison takes the model's 2017 rations (CAPRI's are its 2030
    calibration point's) and D the estimate. With CAPRI's 2030 intake (23 November 2026; the 2017 rations): median
    1.015 of CAPRI's (quartiles 0.95 and 1.07; DCOW 1.00, BULL 1.07, HFRS 0.91), above 5% in 82 of the 1,074 (93 with
    the estimate on the same rations).
    **Measured** (21-22 November 2026; DE21, ES51, FR52, IR01, IT20, NL22; the row on and off, the off case with
    abatement._supp_fat_spec emptied): the baseline is unchanged (no linseed, so no penalty; the split between the
    percentage and the slack is then free, in CAPRI too). At an emission tax of 100 (two iterations) linseed takes
    3-22% of the herds and the fat share stays below 5% in all but NL22's bulls (5.02% from the feeds at base): there
    the share is at 5.00%, linseed 5.2% of the herd against 6.3% without the row, the feeds' fat 4.74%; elsewhere the
    shares move by less than 5e-5. At a tax of 300 at the same prices (one iteration) the row binds for FR52's dairy cows
    (linseed 27.2% against 29.5%; FR52's GHG total 0.5% higher) and NL22's cows and bulls (the same linseed share, the
    ration's fat lower); the other animals stay below the limit, many at their maximum shares.

<a id="k94"></a>
### K94: `capri_mod/data/reconcile_base.py` is an orphan, and README's re-basing note points at a removed concordance (found 29 October 2026, registry migration)

The module is imported only by its own test (`test_capri.py`, `null_check`); no builder or model path calls it.
README's re-basing paragraph says the concordance and the reconciliation "are now in hand" and names
`capri_data/shared/capri_regio_concordance.json`, removed on 27 October 2026 with the move to CAPRI's units. The
registry entry `base_reconciliation` records that its own test ran on share-allocated data, so turning raw regional
statistics into CAPRI's base was never tested.

- **Effect:** none on results; the documentation claims a capability the code does not use
- **In 9t:** –
- **Status:** **fixed** 29 October 2026 (batch 5): the module and its test removed (git history keeps them); README
  says re-basing is not available yet and is planned through the data pipeline (docs/dev/CAPTRD_MOD.md)

<a id="k95"></a>
### K95: The "12/12 against CAPRI's PMRK" market-price validation is a solver-consistency check (found 29 October 2026, registry migration)

`test_market_module_reproduces_its_own_prices` compares the market's base solution with `world_prices.csv` itself; its
docstring says "Solver consistency, NOT price validation". The CHANGELOG validation table ("Market prices | CAPRI PMRK
| 12/12 within 15%"), README (section 8 and the world-production paragraph) and `FITNESS_FOR_USE.json`
(`market.prices`: validated) still present it as a validation against CAPRI. The test's comment speaks of soya
"corrected to 102.7"; since 29 October `world_prices.csv` holds FAO_agg's 325.67 (K90 on CAPRI's market rows).

- **Effect:** documentation only (an overstated validation claim)
- **In 9t:** –
- **Status:** **fixed** 29 October 2026 (batch 5): the claims reworded as solver consistency (CHANGELOG validation table,
  README sections 7 and 8, FITNESS `market.prices`), the test's comment corrected

<a id="k96"></a>
### K96: Documents and one constant still describe removed mechanisms (found 29 October 2026, registry migration)

- `capri_data/FITNESS_FOR_USE.json` (served by `capri_mod/fitness.py`, "other entries as of 2026-09-29"):
  `abatement_capri`, `abatement` describe post-solve modules retired in the retirement of the post-solve modules; `market.prices` relies on the
  Armington premium removed on 20 October (K54) and the PMRK claim (K95); `market.eu_balance` on FAO's
  self-sufficiency (removed); `market.PARI` calls the EU base share-allocated (PARI is in CAPRI's bilateral data);
  `supply.gross_margin` names MREV where margins use TOOU.
- README: Saxony and Croatia regional detail from p_REGIO splits (removed on 27 October: DED00000 and HR000000 are
  single units); Iran's and Saudi Arabia's allocated shares (removed, K45); the feed check on IPCC Eq. 10.6 and
  calibrated monogastric targets (not in the code: the NLP's requirements are the base ration's supply); "no physical
  grass yield for Ireland" (CAPRI's GRAS output is taken for every unit; whether Ireland's units have their own rows or
  the national fallback is to be checked before the caveat is dropped).
- `docs/MITIGATION_IN_SUPPLY.md`: "columns of the regional QP" (removed 26 October); winter cover "not a choice" (the
  NLP chooses it, K51).
- Code: `supply_module.py` `UNVERIFIED_OUTPUT_UNITS`, read by nothing (one comment names it).
- The environmental module's HNV farmland indicator: hand-set weight 0.5 on legumes, and grass counted twice (the
  GRASSLAND land and GRAS among the "legumes"); reporting only (docs/dev/PROXY_AUDIT.md).

- **Effect:** none on results; the fitness file is the machine-readable source of caveats, so stale entries mislead
- **In 9t:** –
- **Status:** **fixed** 29 October 2026 (batch 5): FITNESS entries brought up to date (the three abatement entries
  replaced by `mitigation` and `mitigation.at_carbon_price` with r182's adoption against JRC121368; market prices, EU
  balance, rice and gross margin rewritten; the Irish entry removed: Ireland's units carry their own CAPRI grass output,
  37.7 and 46.9 t fresh matter per ha, res_17IR GRAS.GRAS, while CAPRI's YILD item of grass equals MREV there); the
  README passages corrected (regional detail, world production, feed, the Irish item of "Not sound for");
  MITIGATION_IN_SUPPLY.md corrected (no QP; winter cover a choice); the dead constant removed; the HNV proxy removed
  (no CAPRI source; reporting only)

<a id="k97"></a>
### K97: NaN in the crop-diversification row during Green Deal solves (found 29 October 2026)

Every Green Deal 2030 run logs CasADi's "nlp_g failed: NaN detected for output g, at (row 66, col 0)": 168,690 times
in r183, 112,335 in r181, from the scenario's fourth iteration; Farm-to-Fork runs (r180, r182) log none. Row 66 is the
crop-diversification row (Shannon index of the annual crop groups, `cropDivGreening_`) in a region with all twelve
animals (HU230000's structure: 42 linear rows, 24 requirement rows, the permanent-grassland and ecological set-aside
rows); it takes the log of each group's area plus 1e-6 kha. IPOPT evaluates trial points within its bound relaxation
(1e-8 of the scaled variables), where a group sum can fall below -1e-6 kha and the log is undefined (a likely cause,
not confirmed); IPOPT then shortens the step. HU230000's traced solves replay without it, so the regions are not yet
identified. K69 removed the fixed-zero columns from the groups for the same symptom in the baseline.

- **Effect:** solver effort in the Green Deal: the solves that hit it were the jump check's cold starts, which ran to
  IPOPT's 3000 iterations or ended infeasible and were discarded (the warm solution kept), so the kept results were
  not affected
- **In 9t:** –
- **Status:** **fixed** 29 October 2026. Found with tools/check/regional_nan_rows.py on the Green Deal run r185 (the
  CasADi warnings per regional solve): LV000000, a cold start, 47,966 NaN warnings, 3000 iterations. A one-region
  Green Deal run of LV000000 caught the failing solve: the row is the crop-diversification row (cap_rows cropDiv), and
  at IPOPT's last point a one-column group (a column of base level about 166 kha, lower bound 0) sat at -6e-9 in the
  scaled column, within IPOPT's bound relaxation (1e-8), i.e. -1e-6 kha: the group plus the 1e-6 floor was zero and
  0 log 0 NaN. The floor under each group's log is now 1e-6 + 1e-7 x the sum of the group's column scales (max(|base
  level|, 1)), the relaxation over the group's columns x 10, the same in the base index H0 (supply_module, the
  spec's floors; capri_regional_nlp). The fixed columns as constants (as GAMS hands .fx variables to CONOPT) were
  tried first and did not remove it. LV000000's two-iteration Green Deal run: 41,636 NaN warnings before, none after;
  its supply-model time in the second iteration 10 s before, 3 s after; the indicators equal to 0.1 point. Test

<a id="k98"></a>
### K98: CAPRI's supply Hessian read as stored: half of the cross terms missed (found 29 October 2026)

CAPRI's calibration export (elas_2_1730defaulta.csv) stores each cross term of p_hessNQSupp once, under one of the two
products (USA: MAIZ's row carries WHEA, WHEA's row does not carry MAIZ); CAPRI's market model completes the matrix on
loading (arm/market1.gms l. 539-574: tiny terms deleted, products without ProdNQ_ deleted, missing terms from the
transpose). tools/build/build_eu_market_supply_nq.py (the EU's other vegetable oils and fish, market step D, 28
October 2026) read the products' stored rows only: 133 of the 817 terms CAPRI uses. The own terms were complete, so
CAPRI's own-price elasticities were reproduced and the builder's check passed; the cross terms of other oils to the
crops were missing (EU sum -10.7 kt per unit of price ratio against CAPRI's -116.4; fish: none of size). Found while
porting the non-EU market supply functions (K54-3), which need the full matrix.

- **Effect:** the EU's supply of other vegetable oils (about 2,490 kt per unit own term) in scenarios that move the
  crop prices; small
- **In 9t:** –
- **Status:** **fixed** 29 October 2026: tools/lib/_capri_nq.py completes the Hessian as CAPRI's market1.gms; both
  builders (the EU's other oils and fish, the non-EU market supply functions) use it; eu_market_supply_nq.csv rebuilt
  (817 terms; the 133 before unchanged); the non-EU builder checks the stored terms against CAPRI's p_elasSupp
  (23,647 terms, largest relative deviation 1e-14); run pending (batch-5 gate)

<a id="k99"></a>
### K99: A feed table without builder (feed_requirements.csv) as the fallback of the feed costs and bulks (found 29 October 2026, data declarations)

`capri_data/2017/feed/feed_requirements.csv` (9 animals x 11 feeds, one row per animal for every region) had no
builder; its records disagreed (DATA_SOURCING_REGISTRY "REAL_CAPRI ... fully real", MANIFEST "pigs/poultry synthetic",
a tools/gams note "one of the fully synthetic inputs"). It was read in two places, as the fallback where an animal has
no feed coefficient (livestock_feed_coef.csv, CAPRI's 2017 feed totals over the model's herds): the feed cost change of
the animals without a ration in the supply models (supply_module.py), and the feed bulks passed to the market
(model._set_feed_demand). The 24 cells without a coefficient are all region-animal pairs with no base herd (7 BROI, 9
LAYS, 4 HFRS, 3 PIGS, 1 BULL), so the fallback acted on herds of zero; with BROILER_BIRDS_PER_PLACE (4.35, read only
there).

- **Effect:** none expected in results (zero herds); an input of unrecorded origin kept as a required file
- **In 9t:** –
- **Status:** **fixed** 29 October 2026 (batch 6): the file, its loader and both fallbacks removed (no coefficient: no
  herd at base in CAPRI, so no feed); livestock_feed_coef.csv is now a required input; BROILER_BIRDS_PER_PLACE removed
  from model_parameters.csv; tests and run pending (batch-6 gate)

<a id="k100"></a>
### K100: A national nutrient table without builder (nutrient_coefs.csv) filled three crops' coefficients and fallow's mineral N (found 29 October 2026, data declarations)

`capri_data/2017/environment/nutrient_coefs.csv` holds one N, P2O5, K2O value per crop (no region; SWHE 125.9 kg N/ha)
and has no builder (MANIFEST's vintage summary still calls it synthetic; DATA_SOURCING_REGISTRY records it as replaced
by the regional CAPRI values). It is the base the regional values override:

1. supply models (`_region_nutrients`): CAPRI's regional NITF / PHOF / POTF (sources/capreg/capreg_nutrient_coefs.csv)
   cover every crop with area except OFOD (14.4 Mha, all 221 regions), SETA (7.5 Mha, 208 regions) and WINE (3.0 Mha,
   155 regions), which keep the national values: the extract is keyed by CAPRI's activities (OFAR, ROOF, FALL, TWIN),
   not mapped to the model's. The supply result's nutrient balance and the fertiliser instruments that scale the N
   column read them.
2. environmental accounts (`_base_mineral_rate`, the soil N2O pre-balance loop): CAPRI's regional mineral N (NMIN,
   nutrients_regional.csv) covers every crop but SETA, which takes the national 4.8 kg N/ha: about 38.7 kt of mineral
   N on 8.07 Mha of fallow and set-aside in the EU. CAPRI's 2017 results have no NMIN row for FALL, VSET or SETA (they
   have NITF, a requirement of about 4.3-4.8 kg/ha), so CAPRI spreads no mineral N there.

- **Effect:** mineral N on fallow about +39 kt (of about 9.5 Mt) in the N balance and the emissions; OFOD, SETA, WINE's
  nutrient coefficients national rather than regional in the supply models' nutrient balance
- **In 9t:** –
- **Status:** **fixed** 29 October 2026 (batch 6): tools/build/build_nutrient_coefs_regional.py writes CAPRI's NITF,
  PHOF, POTF on the model's crops (2017/supply/nutrient_coefs_regional.csv: level-weighted over the crop's CAPRI
  activities, the member state's for a crop the region does not grow; 6,517 rows), read by the supply models in place
  of the national table under the extract; the cells that change are exactly the three crops' (area-weighted N: OFOD
  70 -> 158, SETA 4.8 -> 0.47, WINE 70 -> 25 kg/ha; reported in the supply result's nutrient balance, which no result
  table reads). The environmental accounts take no mineral N where CAPRI has no NMIN (fallow, set-aside): EU mineral N
  about -39 kt. nutrient_coefs.csv and its loader removed. Tests and run pending (batch-6 gate)

<a id="k101"></a>
### K101: Model inputs without a builder (census of a run's reads, found 29 October 2026)

K72 closed the inputs without a builder it had found. A census of every file a Green Deal run reads (the run manifest
of a one-region run, lv_gd4, 164 files) against the outputs of the pipeline's builders (tools/pipeline/builders.json)
found 17 read files that no builder writes (settings/defaults.toml aside). Two were of unrecorded origin and are removed
(K99 feed_requirements.csv, K100 nutrient_coefs.csv); the others had a recorded CAPRI source but no code that turns it
into the file.

| File | Source | Status |
|---|---|---|
| policy/landscape_targets_ms.csv, organic_targets_ms.csv | CAPRI's pol_input/greendeal GDX (p_landscapeTargets, p_organicTargetMS, p_organicTargetUAA) | built: build_greendeal_targets.py (tools/lib/_gdx.py), same values (largest relative difference 4e-15: the files held 15 significant digits) |
| shared/eu_market_blocks.csv | CAPRI's aggregation/defaultA.agg section 4 (Norway's former capri-mod row removed 30 October 2026: Norway is its own market region since K56) | built: build_eu_market_blocks.py, byte-identical |
| policy/organic_yield_gap.csv | CAPRI's dat/pesticides/yield_effects_ppp.xlsx, sheet yld_gap | built: build_organic_yield_gap.py (the file held 3 decimals; at most 0.0005 points) |
| supply/yield_price_elasticity.csv | CAPRI's supply/yield_elas.gms with sets.gms CERE_COLS, OILS_COLS | built: build_yield_price_elasticity.py, byte-identical |
| supply/mineral_n_price.csv | CAPRI's res_17 national UVAG of NITF | built: build_mineral_n_price.py (the file held 2 decimals) |
| supply/pmp_own_price_elasticities.csv | CAPRI's PELA (estnlp results.gdx), latest year up to 2005 | built: build_pmp_own_price_elasticities.py, same values (1e-14); the year rule is the committed file's (116 pairs from before 2005; CAPRI's slope forecast reads 2004) |
| market/capri_oilseed_products_baseline.json | CAPRI's FAO_agg p_dataMarket | replaced: only the EU's three cake feed uses were read (the cake index's weights): market/eu_cake_feed_bas.csv, build_eu_cake_feed.py, same values; the JSON removed |
| supply/capri_own_price_elasticities.csv | CAPRI's p_ElasSupp 'CAL' of its 2020 supply-model calibration per member state (supply_elas_2_1720<MS>defaulta.txt and the REMAINI_NG zip) | built: build_capri_own_price_elasticities.py, same values (columns in the files' order of appearance); read by the elasticity-calibrated PMP only |
| 2017/supply/capri_supply_elas_market_1717.csv, supply_elas_eu_all.json | CAPRI's elas1717defaulta.gdx p_elasSupp (gdxdump p_elasSupp.txt) | built: build_capri_supply_elas_market.py, both byte-identical as committed; then, at the project lead's decision (29 October 2026), the JSON replaced by 2017/market/supply_elas_eu.csv: the median over the model's 27 member states (was CAPRI's EU28, the UK included), every market commodity under the model's code (OLIV, PARI, SUGR, WINE now found; INPE dropped), full precision. Changes the EU rows' own-price anticipation: run pending (batch-6 gate) |
| sources/intermediate/capreg/capreg_national_prices.csv | CAPRI's res_17 national MPRI | built: build_capreg_national_prices.py, same values; adds MAIZ, OAR1 and the model's CORN (the 17 regions without a regional maize price grow none), drops COTT and OFIB (copies of TEXT under old codes, read by nothing) |
| shared/model_parameters.csv | each row with its CAPRI or literature source | kept as the declared parameter table (the scalars CAPRI sets in its code); five rows checked against CAPRI's code, all as stated: p_OverFertMarkUp 0.1 and p_fertEffCor 1.1 (envind/ghgMiti.gms), p_trqSigmoidSlope 200 (arm/market_model.gms l. 339, the simulation's; trim_trqs.gms's 50 and 10 are the calibration's), p_elasHigh 4.5 (impose_upper_bound_on_elasticity.gms), p_rhoFeed FMIL 0.5 (arm/market1.gms l. 90) |
| shared/capri_member_state_codes.csv | CAPRI's sets.gms NUTS0 codes and the NUTS prefixes' aliases (BE, LU -> BL; IE -> IR; GR -> EL; GB -> UK) | kept as a declared code map, each row with its source: the aliases are a convention between NUTS and CAPRI, not in CAPRI's sets |

- **Effect:** reproducibility (no result changes from the builders added: the values are the files'; small rounding
  gains); K100's fallow mineral N
- **In 9t:** –
- **Status:** **fixed** (29 October 2026, batch 6 gate). Batch 6: eleven files built, one replaced, the member-state code map
  and the parameter table kept as declared; the EU supply elasticities rebuilt on the model's EU27 (the project lead's
  decision). Left: the census to be repeated on the gate runs' manifests (a full EU run
  reads files a one-region run may not)
  Census repeated on the gate runs' manifests (Farm-to-Fork r188, 162 files read; Green Deal r189, 167): every file
  read is written by a builder of tools/pipeline/builders.json but the two declared tables (the member-state code map,
  the parameter table) and settings/defaults.toml. Closed

<a id="k102"></a>
### K102: Data files that no run and no builder reads (census, found 29 October 2026)

The run manifests of a full Farm-to-Fork run (r186) and a one-region Green Deal run (lv_gd4) list every file the
model's main process reads; the pipeline's trace (tools/pipeline/builders.json) every file a builder reads. Under
capri_data/2017 and shared/, 46 files are in neither. By kind:

- read only under a setting that is off by default (kept): the EU trade blocks' market files (*_eu2.csv,
  market.eu_blocks), the cattle member splits' PMP files and per-sex young animals (K65), the 2017 tariff-rate quotas
  (the 2017 market year), the water module's irrigation, the NUTS 2024 reporting units, the 2017 trade flows;
- written in batch 6 and not yet run (the M3 files, the regional nutrient coefficients, the EU supply elasticities and
  cake weights): read by the batch-6 gate;
- read by nothing and written by no builder: crop_nutrient_export.csv, eu_mfn_tariffs.csv (listed in the loaders'
  file map only), min_share_mineral_fert.csv (K9's floor, superseded by the inner fertiliser distribution),
  nvz_p_soilTypes.csv: **removed 29 October 2026** (batch 6), with their register entries;
- written by an extractor and read by nothing: 17 symbols of CAPRI's ammonia data (tools/build/build_ammonia_tech_inputs.py
  writes every symbol of CAPRI's MITERRA and holdings files: ControlStrat_TS, CorrND, FracNVZNuts2(_full),
  FracToepHouse, FracToepStorage, FracUseFert, PercPeat, ScalarArray, costs/scalars, rCorrND, rLFManureBasis,
  rLFManureND, reducBio, the Nitrates Directive's min shares and obligations) and three of the mitigation inputs
  (p_ccEfa, p_tillageCover, p_winterCoverShare0; build_mitigation_inputs.py): CAPRI's data for parts not ported
  (the Nitrates Directive's NDtech is off in CAPRI's Green Deal runs; tillage, K93) or not needed;
- fao_market_baseline.json: read by a coverage test only (the market reads CAPRI's balances): to be settled with that
  test.

- **Effect:** none on results
- **In 9t:** –
- **Status:** **fixed** 29 October 2026 (batch 6): four orphans removed; the extractors write only what the model or a builder of its
  inputs reads (the project lead's decision, 29 October 2026): 13 ammonia symbols, the cost tables' scalars, three
  mitigation inputs and build_nitrates_directive with its inputs (nvz_p_nvzArea, nvz_p_slopeTypes) and outputs removed;
  p_holdLSU.csv and p_nvzShare_lu.csv given their builder (build_ammonia_tech_inputs with CAPRI's holdingsLSU and
  nvzShare_LU dumps, byte-identical). fao_market_baseline.json and the extended FAO_agg SUA (read only by a coverage
  test of an older market base) removed, the test now on CAPRI's FAO_agg balances (world_market_baseline.json).
  capri_data/sources: of 180 files no run or traced builder reads, 128 are named by no code at all and were removed
  (the project lead's decision, option 2, 29 October 2026: old parameter extractions of CAPRI's GAMS code, FAO 2021 /
  FAO_agg JSON / COCO extracts of the former market base, CAPRI data copies of parts not ported or handled otherwise:
  Norway's MITERRA mirror, anaerobic digestion base data, cost-saving runs, soil carbon, land-use transition, water,
  the IFS maps); kept as reference: the JRC121368 report text and published results, the NUTS correspondences; the
  others are named by a builder or extractor (their own outputs, or read in an untraced invocation). capri_data/archive/,
  DATA_CATALOG.json, SYMBOL_EXTRACTION_MAP.json and the unread extracts and reports listed under K103: removed 30
  October 2026, the project lead's decision, read by no code.
  **Removed 30 October 2026** at the project lead's request, read by no code: the JRC121368 report text, published
  results and scenario specification (jrc121368/), capri_trade_regions_2017.json, the NUTS workbooks
  NUTS_2010_-_NUTS_2013.xls, NUTS2013-NUTS2016__1_.xlsx, NUTS2021-NUTS2024.xlsx and NUTS2024-NUTS2027.xlsx (the NUTS
  tables remain in the project lead's uploads; the CSVs taken from them that code reads, nuts2013_2016.csv,
  nuts2021_2024.csv and nuts2024.csv, stay, written by tools/build/convert_sources_to_csv.py from git history), and the stand-alone
  extract_variable_costs.py with its notes (capri_star/capreg_extracts/; variable_costs.csv is written by
  build_crop_economics_2017.py). NUTS2021.xlsx is converted (nuts2016_2021.csv, read by build_nuts2024_reporting.py).
  The converter writes only what code reads: the miti_data_jul15 dump's four sets, three of the biofuel file's
  parameters (p_secgConv, p_oilEqu, p_density) and the NUTS 2021 classification and change sheets are not written; the
  unread second LitRevFertTech dump (sources/raw/capri/dat/scen/ghgtech, see K103) was removed with them.

<a id="k103"></a>
### K103: Data files without a known origin or read by no code (data declarations, found 29 October 2026)

With every CSV declared and given its provenance (capri_data/schema/01_provenance.sql) the rule "every data file has
a known origin" finds nine files under capri_data/validation that no builder writes and no source folder or checked
note explains:

- read by no code (the static scan of schema.json and a grep): baseline_reproduction_2030.csv,
  capri_mitigation_shares_2030.csv, capri_pela_own_elasticities.csv, capri_ref_2030_levels.csv,
  elasticity_comparison.csv, greendeal_2030/capri_greendeal_effect.csv, price_structure_vs_capri_scenario.csv (this
  one is not a well-formed CSV: comment lines after the data; the validator reports it);
- read by checks and a test: capri_eu27_levels_2017_capreg.csv (tools/check/compare_baseline_capri.py),
  capri_eu27_levels_2030_ref.csv (the same, tools/check/compare_outlook_2030.py and test_capri.py); both arrived in
  the repository's first commit, without builder.

The check of the registry's notes (02_provenance_notes.sql) found three source extracts read by no code:
sources/capreg/capreg_nutrient_coefs.csv (build_nutrient_coefs_regional reads CAPRI's dumps directly),
capreg_manure_nutrients.csv and sources/raw/capri/capmod/capmod_world_prices_2017.csv (the world-price checks read
capmod_world_reference_2017.csv). sources/raw/capri/dat/scen/ghgtech/LitRevFertTech_p_litRevFertTechs.csv is a second, fuller
dump of the table that sources/raw/capri/dat/scen/ghgtech/LitRevFertTech_p_litRevFertTechs.csv holds (the one build_fert_side_effects
reads); no code names the first.

- **Effect:** none on results
- **In 9t:** –
- **Status:** **fixed** 29 October 2026 (the project lead's decision): the seven unread validation files and the
  three unread extracts removed (extract_all_from_data2, extract_remaining_nine and ingest_capmod_market no longer
  write them); the two reference files given a builder, tools/build/build_capri_eu27_levels.py (2030: dataOut EU27yr19
  LEVL of markmarket_greendeal_1730et_base_1717, reproduced exactly; 2017: the 26 CAPREG dumps summed, equal to the
  old file's four decimals, now at full precision). sources/raw/capri/dat/scen/ghgtech/LitRevFertTech_p_litRevFertTechs.csv
  (unread second dump) removed 30 October 2026 (K102); further builder outputs that no code reads remain to be settled (see the census in
  capri_data/schema/schema.json, read_by).
  **Removed 30 October 2026, the project lead's decision, read by no code** (an audit of the files read neither by the
  runs r190/r191 nor by a builder; each grepped again across code, tests, docs, schema and the pipeline trace), their
  writers stopped: sources/intermediate/baseline_pmp/pmp_cnst_2030.csv and pmp_cnst_landtypes_2030.csv (build_pmp_2030),
  sources/intermediate/baseline_pmp/simini_21730_data.csv (no writer; its reader build_pmp_recipe.calibration_point_2030, never
  called, removed too), sources/raw/capri/capmod/capmod_trade_flows_2017.csv.xz (ingest_capmod_market, which now writes only its
  uncommitted summary JSON), sources/capreg/capreg_cost_components.csv.xz (extract_all_from_data2),
  capreg_feed_use.csv, capreg_herds.csv, capreg_land.csv (extract_remaining_nine), sources/intermediate/estnlp/gtap_armington.csv
  (ingest_pela_gtap, its GTAP part removed), validation/greendeal_2030/capri_marginal_terms_max_2030.csv.xz and
  capri_unit_values_max_2030.csv (extract_capri_marginal_terms: the max invocation removed from the pipeline trace
  and reproduce_builders), sources/world_price_provenance.csv (build_world_prices; its content summarised in the
  origin note of world_prices.csv, 02_provenance_notes.sql); the metadata DATA_CATALOG.json, SYMBOL_EXTRACTION_MAP.json,
  trajectories/TEMPLATE.json, validation/VALIDATION_SUMMARY.json, capreg_merge_report.json,
  capreg_yield_validation.json, coco_yield_merge_report.json, livestock_merge_report.json, documentation_answers.json,
  schema_coverage.json (tools/check/verify_schema.py --json writes it only where asked), greendeal_2030/summary.json
  and validation_result.json; and capri_data/archive/ (seven superseded files and its README). Kept:
  pipeline/captrd/sets/fixyield.csv (CAPTRD's FixYield, read once CAPTRD's Steps 2-3 are ported).

<a id="k104"></a>
### K104: The payments report's area left fallow out of CAPRI's UAAR (found 29 October 2026, data declarations)

cap_payments.csv's BPS is CAPRI's premiums per ha of UAAR (UAAR PRME; tools/build/build_crop_economics_2017.py), and
CAPRI's UAAR holds the fallow land (SETA, FALL; base_areas' SETA column). The DirectPaymentsEngine
(capri_mod/policy/policy_module.py, compute_payments_by_region) multiplied it by arable + permanent + grassland only,
without FALLOW: AT110000 175.9 kha against CAPRI's 190.3. The EU total of the baseline payments was 46.9 bn EUR
(regression anchor 54.0 +- 6), 49.1 bn EUR with fallow.

- **Effect:** the policy report's payment totals only (the crop premiums in the margins come from crop_premium.csv
  and livestock_premium_coef.csv)
- **In 9t:** yes
- **Status:** **fixed** 29 October 2026: the area is the four land columns, CAPRI's UAAR

<a id="k105"></a>
### K105: Numbers in the model's code to check, register or move to the settings (found 29 October 2026)

The census of the numbers held in the model's code (capri_data/schema/03_code_data.sql, classified in
04_code_data_status.sql; docs/dev/PROXY_AUDIT.md) left five with an action; the project lead's decisions (29
October 2026):

- the manure-application limit (SupplyModule._manure_limit: 170 kg N/ha, or 1.001 x the base rate where higher): it
  built the manure_application row of the N-surplus scenarios (manure N <= limit x crop land), capri-mod's own, and
  the function returned None on any error (the manure terms then silently absent). The classification first said the
  limit was read nowhere; it was read. CAPRI's default runs have no such row: manure is tied to land by the crop
  nutrient balance (NUTNED_, fertDistExcr_, ManureNPK_, supply_model.gms l. 870-947 and 1095-1212) with manure trade,
  which the NLP form ports; the Nitrates Directive's cap is NDman (envind/envConstraints.gms l. 2876-2933), whose
  switch the Green Deal policy file sets only after an $exit. **Done** ("as CAPRI", the project lead's decision): the
  row, the limit and MANURE_LIMIT removed (the NLP form already dropped the row); _manure_per_head gives the manure
  per head and lets an error stop the solve. Found with it: the split columns (dairy, cattle, genetics) took their
  manure factor for NUTNED_ from the manure or N row, which exist only with an N target, so without one their manure
  did not reach the nutrient balance; the factor now comes from the tables (dmann_rel, d_mann_rel) in every run, which
  can move results of runs without an N target;
- capri_mod/data/validate_data.py _check_margins capped specialty-crop costs at 2 x the median, a cap the loader had
  dropped: **removed** (the check sees the model's costs; 12 pass, 0 warn);
- BilateralCommodity's export cap at 0.98 of the model's base supply (PROXY_AUDIT S192): a consequence of step F (the
  market calibrated to the supply models' baseline, where a region's base production can fall below CAPRI's recorded
  exports): **removed** with K106 (the market's base made CAPRI's production of the market year; exports scaled only
  where they exceed the base supply, which no cell does after the 30 October rebuild: 0 of 1,228 cells off by more than
  1e-4);
- PMPCalibrator.calibrate's 0.05 cap on PELA / p_pmpQuadPact cross terms of crops without CAPRI's terms (S065):
  **removed** with the path, its two inputs' loading and sources/intermediate/estnlp/pela_cross_by_region.json (no longer written);
  such crops have diagonal rows, as in CAPRI's QUADRA_; default runs unchanged (with CAPRI's terms the path was
  skipped). Found with it: supply.pmp_cross_terms = "none" did not act on CAPRI's terms (the default ones); it does now;
- CAPRIModel._run_scenario's adaptive price step for Norway (1.25, 0.5, 0.1) now reads outer_loop.relax_step_up,
  relax_step_down and relax_floor (the same values): **done**.

- **Effect:** none on default results from the checks, the settings with equal values and the path the default skips;
  the split columns' manure in runs without an N target is a correction that can move results
- **In 9t:** yes
- **Status:** fixed (all five done 29-30 October 2026; the export cap with K106)

<a id="k106"></a>
### K106: The market's base supply of crushed and biofuel products was not CAPRI's production of the market year (found 29 October 2026)

The market keeps CAPRI's bilateral flows of the market year and calibrates each region's domestic sales as its base
supply S0 minus those exports; an export cap at 0.98 of S0 (PROXY_AUDIT S192, not CAPRI's) bound in 42 commodity x region
cells at the 2017 base. In 34 of them CAPRI's own data were consistent (a region exporting 98-100% of its production,
Indonesia's coffee 99.99%) and only the cap changed CAPRI's flows; in 8, CAPRI's exports exceeded S0. In CAPRI's market
data all 8 are consistent: S0 did not come from them. 110 of 1,135 non-EU cells had S0 differing from CAPRI's production
(prod_kt of bilateral_regions_<year>.csv) by more than 1e-4, all from two blocks:

- crushing: crush and yields from FAO_agg's base period (p_dataMarket 'BAS', the raw data before CAPRI's market
  calibration), where CAPRI's calibration sets PRCY = Prod / Proc (clamped outside RMSSUP) and Prod = Proc x PRCY
  (arm/calibrate_market_data.gms l. 72-82, 1123-1130): Australia's soybean oil yield 0.1776 against CAPRI's 0.1937;
- biofuels and DDGS: the files held only CAPRI's 2030 reference (the builder hard-coded the year), so a 2017 market ran
  with 2030 output (Argentina's biodiesel 1,862 kt against 2,819 in 2017; New Zealand's DDGS 4.45 against 6.73), the EU
  rows included.

- **Effect:** the market's calibration at the 2017 base (oils, cakes, biofuels, DDGS; the 2017 market year's runs) and
  at 2030 (29 crushing cells above 5%); results move
- **In 9t:** yes
- **Status:** **fixed** 30 October 2026: crushing_parameters_<year>.csv from CAPRI's market data of the year (PROC,
  PRCY; p_ElasProc of the year's calibration); biofuel_feedstock/market/use_share_<year>.csv per market year
  (build_biofuel_market.py --year; CAPRI's "RW" aggregate of the 2017 data excluded; a non-positive feedstock cost is
  an error, no group dropped); the market reads the files of its market year (MarketModule._market_year). At the 2017
  base the cells with a gap above 1e-4 fell from 110 to 15, all from the UK: the new files map it to GBR, the bilateral
  market files still to ROW (the batch-7 rebuild on 32 regions). The 0.98 cap is removed: exports are scaled only where
  they exceed S0, which CAPRI's data no longer cause outside the rows set by the supply models (step F); such hits are
  logged in the run metadata and warned.

<a id="k107"></a>
### K107: The regional model's emission tax on mineral N took IPCC's factors while the accounts take CAPRI's MITERRA fractions (found 31 October 2026, UreaSubst scoping)

CAPRI taxes the soil N2O of the mineral N bought through its loss fractions: N2OSYN = N bought x emiLoss(NETF, N2O,
GasTot) and the mineral part of N2OAMM = N bought x (emiLoss(NETF, NH3) + emiLoss(NETF, NOx)) x EF4
(supply/supply_model.gms l. 3708, 3793). The accounts and the manure-trade terms moved to these fractions on 27
October 2026 (K74, the supply audit's finding S12 (ARCHITECTURE_REFACTOR.md section 5.2), `_ef_mineral_n2o`), but the regional model's tax on the purchases (`AbatementBlock._nlp_tax_terms`,
the d and v terms) kept IPCC's EF1 (1%) and 10% x EF4. In DE11 the direct part is 1.067% against 1% and the indirect
0.039% against 0.1%; the sum differs by under 1% (1.107% against 1.1%); the nitrification inhibitor's side effects (N2OSYN, NH3SYN)
apply to the two parts separately, so its tax value takes the split as well (not measured).

- **Effect:** emission-tax runs only (the term is built only with a tax); the Farm-to-Fork and Green Deal runs have none
- **In 9t:** –
- **Status:** **fixed** 31 October 2026: `FertilisationBlock._mineral_n2o_parts` returns the two parts (MITERRA, IPCC's
  factors where CAPRI's fractions are missing, as before), used by `_ef_mineral_n2o` and by the tax terms; test
  `test_tax_on_mineral_n_takes_the_accounts_miterra_factors`

<a id="k108"></a>
### K108: Inputs from CAPRI's 2030 results in 2030 money in a model that works in 2017 money (found 31 October 2026, anaerobic digestion check)

The 2030 runs work in 2017 money: CAPRI's 2030 prices and premiums divided by CAPRI's general inflation 1.019^13 =
1.2772 (tools/build/build_price_trajectory_2030.py, capri_price_ratios_2030.csv), input costs at 2017 values. CAPRI's
own 2030 calibration and results are in its 2030 money: it inflates costs and mitigation parameters by p_infl^(2030 -
2017) (e.g. envind/ammo_tech.gms l. 3355-3358) and its PMP terms are calibrated on its 2030 prices (the recipe matches
CAPRI's terms only with p_infl since 2004, docs/PMP_CAPRI_2030.md). Found so far without deflation:

- CAPRI's crop PMP matrix (pmp_capri_2030.csv, the default pmp_source "capri2030"; supply_module.py capri_g, Q_ij = g_ij
  / sqrt(x_i x_j)) and the other 2030 terms of that source (animals' herd terms, intensity splits);
- anaerobic digestion: every money term x 1.019^13 (tools/build/build_ad_option.py INFL);
- the catch crops' cost (cover_crops.csv catc_cost_eur_ha = CATC TOIN of CAPRI's 2030 reference) and the winter-cover
  option built on it;
- the 2030 land rents (land_rents_2030.csv, D_AREA of CAPRI's 2030 reference);
- possibly the 2030 CAP ceilings (cap_ceilings_2030.csv) beside premiums in 2017 money (to check).

**Audit of the builders, 31 October 2026** (read-only; defaults pmp_source "capri2030", pmp_capri_parts crops, animals,
feed, land). In 2030 money and used by the 2030 runs, ranked by expected effect on the responses:
1. crop PMP matrix (build_pmp_capri_2030.py, supply_module.py capri_g);
2. animals' herd terms (build_animal_pmp_capri_2030.py; loaders put them into capri_g);
3. fertiliser prices of the fertilisation block (npk_region_2030.csv uvag_eur_t, CAPRI's 2030 UVAG: Austria's N
   1,110.5 EUR/t against 869.5 in 2017, ratio 1.2772; read by the NLP objective and the fertiliser options' NITF
   price), while the fertiliser allocation reads mineral_n_price.csv in 2017 money;
4. land market: the land types' quadratic terms (land_market_2030.csv, p_pmpQuadLandTypes) and the 2030 land rents
   (land_rents_2030.csv), also in the greening dual;
5. intensity splits' 2030 terms (q_*_capri2030 of the dairy, cattle and grass intensity files);
6. feed PMP slopes (feed_ration capri_slope_2030);
7. catch crops' cost and the winter-cover option's curve (CATC TOIN 2030);
8. anaerobic digestion (inflated on purpose, unlike the other ammonia options of the same file);
9. CAPRI's cost savings (capri_costsavings_2030.csv, dsav) in the genetics, low-N feed and supplement options, and
   genetic improvement's cost per unit (2030 UVAG of COMI).
Report-only: CAP budget ceilings (budget use) and the set-aside premiums of the labour table. In 2017 money (fine):
prices and premiums, histosols, 3-NOP cost, the ammonia options other than AD, the fertiliser options (miti_data_jul15
before CAPRI's inflation; their saving slope takes the 2030 NITF price, item 3), feed ration prices, young animals,
plant protection, mineral_n_price. Unsettled: welfare_base (market data of 2030 with INPE 1.2772; cancels in run
differences). The deflator for all items is 1.019^13 (CAPRI's 2030 terms carry p_infl since 2004, the model's prices
13 years from 2017).

Deflated already: histosol fallowing, the feed supplements (3-NOP), premiums and prices. The ammonia technologies are
in 2017 money (CAPRI inflates them; the model takes them before that step), consistent.

- **Effect (expected, not measured):** with curvature in 2030 money against prices in 2017 money, the crops' (and
  animals', where CAPRI's terms are used) price responses are 1/1.2772 of CAPRI's, about 22% weaker; an earlier check
  fits it (Austria's rapeseed elasticity 9.7 against CAPRI's 12.4, K61; 12.4 / 1.2772 = 9.7). The Farm-to-Fork and
  Green Deal results move
- **In 9t:** ?
- **Status:** **fixed, gate 11 pending** (31 October 2026, branch money-year): tools/lib/_money.deflator(year) (the
  deflator of capri_price_ratios_<year>.csv, one value, 1.019^13 to 4e-16) divides every item of the audit's list in its
  builder (genetics: also CAPRI's floors of 20 and 2 EUR, in its simulation year's money; anaerobic digestion: CAPRI's
  inflation taken back out; the per-CAPRI-region land rents stay in CAPRI's money, the recipe's input); data rebuilt in
  the pipeline's order, every changed term exactly 1/1.277216 of before; tests 253 passed. Mini-EU Farm-to-Fork (20
  units) against the gate-10 reference: oilseed production -22.4% (-20.6), cereals -16.9 (-16.0), veg+perm -16.1
  (-15.5), ammonia -38.7 (-39.6), manure N2O -21.8 (-23.0), prices within 0.2 points (a subset run: its EU prices move
  little). Not changed: genet_eff's feed cost from the 2017 ration prices where CAPRI takes the simulation year's
  (a price-year question); the market's welfare base (to settle). The full Farm-to-Fork and Green Deal runs wait for the
  project lead's go (gate 11)
  **Gate 11, 31 October 2026** (r198 Farm-to-Fork, r199 Green Deal 2030 against gate 10's r196, r197): baselines equal
  (largest regional difference 0.006); supply responds more to prices, so the scenarios' price rises are smaller and the
  herds fall less: Farm-to-Fork milk +20.0% (+22.4), pork +19.5 (+20.9), poultry +16.3 (+17.4), cereals +10.7 (+11.2),
  pigs -12.8% (-13.5), ammonia -36.7 (-37.7), manure N2O -17.2 (-18.1), production totals within 0.1 points; Green
  Deal milk +8.0 (+8.9), cereals +5.7 (+6.4), ammonia -29.7 (-31.0), the rest within 0.3 points. Both converged (12 and
  20 iterations); the scenario iterations take about 1.5 times as long (a first Green Deal run stopped at its
  iteration 6, restarted with the Hessian from the cache)

<a id="k109"></a>
### K109: The market base of the EU's two market regions: processed products split differently, dairy below CAPRI's (found 3 November 2026, the market's move onto CAPRI's regions; recorded 4 November 2026)

tools/check/check_market_base.py (the market alone at CAPRI's 2030 calibrated state, the EU's and the supply-model
regions' supply held at base): every price and every one of the 20,705 bilateral flows is CAPRI's (largest relative
gap 5e-12), and so is the production of every non-EU region (largest 6e-6, Canada's DDGS). Production differs in
the EU's two market regions only (A_EU_WEST, A_EU_EAST):

- crushing (oils and cakes of rape, sunflower, soya): the EU total is CAPRI's, the split between the two regions is
  not (EU_EAST rape cake -122.8 kt, EU_WEST +122.8; sunflower oil -22.9 / +22.9): the crush of the member states is
  allocated to the two regions differently from CAPRI's market data;
- dairy: cheese -407 kt in EU_WEST (-4.6%) and -19 kt in EU_EAST (-3.9% for the EU), butter -0.4% and -0.5%, casein
  -31% in EU_EAST (6.1 against 8.9 kt; 2.8 kt) and -1.3% in EU_WEST: the dairy block's base output per member state,
  summed, is not CAPRI's market data of the two regions.

Not yet traced to the member-state data. Next: compare the member states' crush and dairy output of the base with
CAPRI's DATA per member state (sim_ini_21730), region by region.

- **12 November 2026:** the check now passes the EU's supply per member state, as a run does
  (MarketModule.capri_base_supply_rows); until then its two block rows gave the dairy block no member state's milk and
  Norway the base table's FAO milk. Prices (largest relative gap 9.4e-8) and flows (5.3e-7) are now CAPRI's in every
  region, Norway's dairy included (before: up to 17% and 2x). The production gaps above are unchanged (cheese -407 kt
  in EU_WEST, rape cake +-122.8 kt, casein -31% in EU_EAST): they do not come from the check's rows.

<a id="k110"></a>
### K110: The market's Newton-Krylov solve did not converge on a real shock; its test had passed without one (found 4 November 2026, the ports block's full test suite)

test_market_nk.py (a 10% cut of EU beef and 5% of EU soft wheat, the Newton-Krylov solve against the default one)
stopped at its time limit in the full suite of the ports block. What was found:

- From 3 November 2026 (the market's move onto CAPRI's regions, dae33d3) to 1cfcc2c the test had no shock: the EU supply rows named after an
  EU block were dropped, so the cut never reached the market (residual at the first step 3e-5) and the test passed in
  two steps. 1cfcc2c restored the rows; from there the Newton-Krylov solve crawled (residual 6.8e-2 to 1.4e-3 in 13
  steps and 231 evaluations, the Krylov solve never within its tolerance, the Newton step rejected by the line search
  and replaced by half the default step), with or without the land market and before the quotas (stages
  4-5): the same path at 1cfcc2c and at 78f3ed4.
- Cause: the market evaluation reads state the previous evaluation left (MarketEvalState: the dairy blocks' raw milk
  price that FeedBal_, the land markets and Norway's milk row use, and the other per-evaluation carriers). The default
  solve takes it lagged by one step, which settles with the prices; the Newton-Krylov solve's finite differences
  (steps of 1e-6) saw each evaluation start from a different state, so they were not derivatives of one function.
- Fix (capri_mod/market/market_nk.py): every evaluation of one Newton step starts from the same copy of that state;
  the state moves to the accepted point's between steps, as the quotas' rates do; where the prices already clear the
  markets and only the quotas' rates move, the next step is theirs (one evaluation), not a Newton step. The equations
  and the stopping rule are unchanged. On the test's shock: the Newton steps bring the residual below 1e-7 in 5 steps
  (51 evaluations); the whole solve stops after 17 steps and 234 evaluations (397 s) because the quotas' rates settle
  slowly, in the default solve as well (40 iterations, 100 evaluations, 295 s): the quota fixed point (bilateral.py
  trq_solve, updated between steps), not either solve, sets the length near the tolerance.

- The two solves then stop at the same prices to 6e-7 relative or better, except Switzerland's casein (9,344.64
  against 9,344.56 EUR/t, 8.4e-6): a market of about 1.8 kt (0.28 kt own sales, 1.08 kt imports, 0.20 kt exports),
  where the stopping rule (residual below 1e-7 of S0 + D0) leaves room for that gap. The test's bound became 1e-5 for
  every price and 1e-6 for all but five (it was 1e-6 for all, more than the stopping rule guarantees).

Status: fixed. Open, as a possible improvement: solving the quotas' sigmas inside each evaluation (CAPRI solves
trqSigmoidFunc_ with the rest of the market) would make the end of both solves shorter; not done. Decided on 4 November 2026
(docs/dev/MARKET_IPOPT_DESIGN.md section 7.1): the Newton-Krylov solve stays optional with no further work; the
quotas and the raw milk price go inside the evaluation after the Farm-to-Fork and Green Deal runs, then the whole-market system.

5 November 2026: the default solve now takes the quotas' sigmas with the prices (market.trq_joint, K117); the Newton-
Krylov solve keeps them one step behind. Switzerland's casein then differs by 1.37e-5 between the two stops (the test's
bound 1e-5 failed in the suite; the next largest gap 1.1e-6, Swiss butter). Rerun at market.tol = 1e-9: the default
solve converged in 116 s; the Newton-Krylov solve reached its 300-step cap without converging (1,787 s); the casein gap
fell to 4.8e-6 and every other price was within 4e-7. So a stop-point gap in this thin market, not two equilibria; the
test's bound became 3e-5 for every price, 1e-6 for all but five as before. The Newton-Krylov solve is left as it is
(optional, no further work, as decided on 4 November).

<a id="k111"></a>
### K111: The set-aside report books part of a set-aside increase as VSET where CAPRI has none (found 4 November 2026)

capri_mod/model.py _set_aside_table splits the model's SETA into CAPRI's VSET and FALL: VSET = s X0 + w (X - X0), s
CAPRI's VSET share at the calibration year, w the share of a common change CAPRI's PMP terms give VSET
(tools/build/build_labour_setaside.py). Where the unit has no PMP terms of its own for the two, w is its country's median,
else the EU median (0.655 in 2017). 60 of the 226 EU and UK units have no VSET in CAPRI in either year (the Bulgarian,
Cypriot and Czech units among them; share 0 in 2017 and 2030), yet w 0.645-0.662: a scenario that raises set-aside books
about two thirds of the increase as VSET, an activity these units do not have in CAPRI (an activity without a base level
stays at zero there). Reporting only (the set-aside's premiums and labour; the supply models solve SETA as one activity).
The units of Norway, Turkey and the Western Balkans, given a set-aside split on 4 November 2026 (they have FALL only),
follow the same rule.

CAPRI (checked 4 November 2026): supply/prep_cal.gms l. 103 sets p_technFact(region, activity, "LEVL") to 0 where the
activity's level is 0 at the calibration point, which takes it out of the region's model (aggreg.gms l. 25 sets its
level to 0); set_supply_bounds.gms l. 42-43 bound VSET only where its base level exceeds 1e-6. So VSET stays 0 there and
a set-aside change is FALL's. What counts is the level at the run's calibration point (the 2030 baseline in a 2030 run),
not "in either year" as first proposed.

Status: fixed (the project lead, 4 November 2026): _set_aside_table takes w = 0 where the VSET share at the run's
calibration year is 0. Reporting only (the set-aside split, its premiums and labour); supply results unchanged.

<a id="k112"></a>
### K112: Histosols: regions without a JRC record took their country's share; Greek grassland had no N2O (found 4 November 2026)

tools/build/build_histosol.py compared with CAPRI's regional results (Green Deal 2030 ini run, N2OHIS of ARAB and GRAS,
kg N2O per ha; res_2_1730greendeal_refpol_endotech_all_inidefaulta): 145 of the 215 regions matched to 2e-6, 70 did not.
- 65 regions without a record in the JRC organic-soil table (p_OrgSoilOri) took their member state's shares (41 of them
  non-zero: DE72, DEB1-2, 16 Italian, BL22/24/31, FR61/62/82/83, PT20/30, RO05/07/08, AT21/22). CAPRI treats a missing
  record as zero for every NUTS 0 but the Western Balkans and Turkey (p_OrgSoilNoGap, envind/prep_lulucf_carbon.gms
  l. 250-266); its results are zero for all 65.
- Greece's 13 regions have a JRC cropland share and no grassland one. CAPRI's gases.gms (l. 676-686) gives every crop
  activity, GRAE and GRAI included (MCACT holds GRSACT), the cropland N2OHIS, overwritten by the grassland one only where
  that is non-zero: Greek grassland emits the cropland N2O per ha. The model had 0. CO2HIS and CH4HIS are per class in
  CAPRI (calc_lulucf_carbon.gms), and the grassland fallowing's MaxShare is the grassland share: both unchanged.

A reproduction error of capri-mod, not a registered departure. The fallowing terms are unchanged (the 65 regions have no
FALLOW calibration in CAPRI's cost savings).

- **Effect:** histosol N2O, CO2 and CH4 (emission reports; the GHG price terms where a tax is on)
- **Status:** **fixed** 4 November 2026: the region's JRC record only, a missing one zero; grassland without a share
  takes the cropland N2O per ha. After the fix every region matches CAPRI to 2e-6 (the three Greek regions without
  grassland in CAPRI's 2030 have no GRAS row there). Test: test_histosol_n2o_per_ha_as_capris_regional_results.
  Mini-EU Farm-to-Fork run (91f621c against 202acf5): supply and market identical; only EL140000's histosol N2O
  changes (baseline 16.7 -> 31.0, scenario 0.4 -> 14.7 kt CO2-eq), the one mini region concerned.

<a id="k113"></a>
### K113: Croatia had no AD option: CAPRI's fallback_Balkan fills its VSER and housing share (found 4 November 2026)

tools/build/build_ad_option.py skipped a region without CAPRI's AD_basedata p_VSER. Croatia has none (nor p_HousShar,
p_MitiShar0), so it had no AD option. CAPRI fills p_VSER, p_HousShar and p_SharLiq of every region of fallback_Balkan's
first list, Croatia included, with the unweighted average over Romania, Bulgaria, Croatia and their NUTS 2 units having
a value (ad_data_and_cali.gms l. 353-365; sets.gms l. 8111-8119), and its Green Deal 2030 results report AD_AnCh for
HR000000 (about 5e-7, no initial share). Found while porting the same fallback for the Western Balkans and Turkey
(SUPPLY_NONEU step 6). A reproduction error of capri-mod.

- **Effect:** Croatia's AD option (manure CH4, its cost) in the scenarios; the baseline keeps the share at zero
- **Status:** **fixed** 4 November 2026: the fallback ported (fallback_balkan in build_ad_option.py; gams_text.set_pairs
  reads CAPRI's (a, b).(c, d) notation). Croatia and the six Western Balkan countries now have the option; Turkey's
  units not yet (their manure-system shares in n_cascade_factors give no housed liquid manure: to check against CAPRI).
  Test: test_ad_option_of_croatia_and_the_balkans_as_capri. Mini-EU Farm-to-Fork run (d80d7fd against 4cd6518):
  Croatia's results unchanged (the option stays at zero without an incentive on manure CH4).

<a id="k114"></a>
### K114: Norway lacked CAPRI's mirrored MITERRA data and Sweden's AD data: no housed liquid manure, no AD (found 4 November 2026)

CAPRI loads Norway's MITERRA data from dat/miterra/mirror_non_changeable_parameters_norway.gdx and
mirror_miterra_inputs_norway.gdx and copies them to NO000000 (envind/ammo.gms l. 252-343: RCEmissions, ControlStrategies,
ReducControlStrategies, FracEmGrazing, ReducEmhouse, ReducEmStorage, FracEmHouse, FracEmStorage, FracEmAppl, EmFracFert,
FracUseFert, NN_CorrFertFactDeviation, bNumAniRAINS among them), and gives Norway Sweden's AD data (p_SharLiq,
p_HousShar, p_MitiShar0, p_VSER; ad_data_and_cali.gms l. 257-261). The model's ammonia inputs (converted from the base
files' dumps) had no Norwegian records but a few base-file ones, so Norway's units had no housed liquid manure (tsl 0,
tsg 1 in n_cascade_factors: every housing, storage and application factor 0), no AD option, and housing and storage
reductions from the base files where CAPRI uses the mirror. Norway is in every default run. Found while porting the AD
option outside the EU (SUPPLY_NONEU step 6). A reproduction error of capri-mod.

- **Effect:** Norway's manure N cascade (NH3, N2O, NOx, N2, run-off), its ammonia technologies and AD option, its urea
  share; EU, UK, Western Balkan and Turkish rows unchanged (checked file by file)
- **Status:** **fixed** 4 November 2026: the mirror symbols extracted (tools/build/extract_capri_dat.py) and applied by
  build_ammonia_tech_inputs (norway_mirror; the pairs read from ammo.gms), Sweden's AD data by build_ad_option (mirror).
  Norway's AD initial shares are CAPRI's 2030 AD_AnCh to 0.3% (DCOL 0.000209, BULL 0.000077, PIGF 0.000333 in all six
  units). The regional mirrors (rLFrest, rLFmanureBasis, rLFmanureND, rCorrND) hold the former NUTS 3 codes, none of the
  units, so CAPRI's assignment gives the units nothing, as here. Test: test_norway_miterra_mirror_and_ad_option_as_capri.
  Mini-EU Farm-to-Fork run (d80d7fd, with the winter cover outside the EU, against 4cd6518): NO080000's soil N2O
  106.9 -> 97.2 kt CO2-eq, P run-off 68.6 -> 156.3 t, urea CO2 0 -> 0.03 kt; supply, market and every other region
  unchanged to the solves' tolerance; the mean deviation from CAPRI (20 indicators) 7.81 as before.

<a id="k115"></a>
### K115: The 2030 set-aside followed CAPRI's VSET alone, not FALL + VSET (found 4 November 2026)

The model's SETA is CAPRI's fallow FALL plus its voluntary set-aside VSET (CAPRI_TO_MODEL_ACTIVITY maps FALL to SETA;
the set-aside split, K111). tools/build/build_trajectory_capri_ref.py gave it the growth of CAPRI's own SETA row, which
is VSET alone (CAPREG 2017: IT400000 SETA = VSET = 10.70, FALL 7.22), and the EU median where a region has no VSET.
Against CAPRI's 2030 reference (res_2_1730greendeal_refpol_endotech_all_ini, FALL + VSET as
capri_data/validation/greendeal_2030/capri_marginal_terms_ini_2030.csv has them) the mini run's 2030 baseline had
PL12 55.6 kha against 103.9, IT40 9.7 against 19.9, PT18 43.8 against 25.9, BG02 28.6 against 18.3, HR 41.0 against
25.0, RO04 67.2 against 51.3, ES61 430.3 against 373.3. The EU-level check (BASELINE_REPRODUCTION) did not show it: the regions offset each other. Found
while preparing SUPPLY_NONEU step 9's comparison per region. A reproduction error of capri-mod.

- **Effect:** the 2030 baseline's set-aside and fallow per region, and through land use the other crops a little; the
  Green Deal landscape floor and the set-aside split rest on it
- **Status:** **fixed** 4 November 2026: SETA's levels in the trajectory are FALL + VSET in both years (as SHGT and CACR
  are sums); VSET is read and not written. 434 regional SETA factors change (191 regions had none and took the EU
  median). Test: test_set_aside_trajectory_is_fallow_plus_voluntary_set_aside.
  Mini-EU Farm-to-Fork run (02dcf2b against 0c80e21): the 2030 baseline's SETA against CAPRI's reference (kha) PL12
  55.6 -> 104.5 (CAPRI 103.9), IT40 9.7 -> 20.0 (19.9), RO04 67.2 -> 51.2 (51.3), HR 41.0 -> 25.6 (25.0), ES61
  430.3 -> 375.5 (373.3), EL14 7.1 -> 10.9 (10.9), PT18 43.8 -> 26.1 (25.9), BG02 28.6 -> 18.3 (18.3), IR01 8.1
  (8.1), FR24 80.0 (80.3); FI19, DED, NO08 and DE11 within 1%. 132 baseline activity levels move by more than 1% (the
  land the set-aside frees or takes); the mean deviation from CAPRI's 20 indicators 7.81 as before.
  Correction (4 November 2026, late): the first version of this entry listed EL14, PT18, BG02, IR01 and FR24 as still
  apart (CAPRI 7.2, 20.7, 14.3, 4.4, 85.7). Those CAPRI values came from another CAPRI file,
  markmarket_greendeal_1730et_base_1717.txt, not from the reference's ini levels that the trajectory and the
  validation file use; against the latter the ten regions are within 0.8%, HR 2.4%.
  Not changed: the CAPTRD trajectory (scenarios/captrd_2030, not the default) takes CAPTRD's own SETA row as it is
  (capri_mod/projection/captrd_import.py, no aggregation); whether CAPTRD's SETA is VSET too is to check before that
  trajectory is used.

<a id="k116"></a>
### K116: The CAPRI-reference trajectory did not reproduce CAPRI's 2030 levels (found 4 November 2026)

tools/build/build_trajectory_capri_ref.py writes the 2030 baseline's growth from CAPRI's own reference
(res_2_1730greendeal_refpol_endotech_all_ini over CAPRI's 2017 results), but it kept three rules of the trend
projection captrd_2030: every factor held in [0.2, 5], regional factors only where the 2017 level is >= 1.0, and a 2030
level the reference does not list treated as missing (the national or EU factor, about 1) where GAMS lists no zero.
And the model's OFOD (CAPRI's OFAR + ROOF) took OFAR's growth alone. The model's 2017 levels being CAPRI's, the
projection then missed CAPRI's 2030 reference in 96 of the EU's 3,587 crop cells with a regional factor by more than 1%
(139 kha in all): France's pulses at 0.2 against CAPRI's 0.112 (FR24 9.7 kha against 0.8), IT20 rape 13.5 against 22.7,
UK grain maize 5.6 kha against none. Outside the EU 247 crop cells (UK 123, Norway 58, Turkey 25, the Western
Balkans 41). Found from SUPPLY_NONEU step 9's UK maize (about 1 kha per region against 0). A
reproduction error of capri-mod.

- **Effect:** the 2030 baseline's levels of those cells, and through land the other crops a little; livestock factors
  outside the band too (SK suckler cows 0.083 against 0.2)
- **Status:** **fixed** in the data, 4 November 2026 (branch fix-open): level factors are CAPRI's ratio as it is, for any
  2017 level > 0; a level the reference does not list is 0 where it lists the region and the activity elsewhere (20
  cells of 2017 level >= 1: DE, ES and IE other oilseeds, PT durum wheat, DK and NL pulses, UK grain maize, FR tobacco, NL
  fallow); OFOD = OFAR + ROOF (levels, and the level-weighted yield). The EU fallback medians stay over the cells of
  2017 level >= 1.0 (3 change, by the zeros). The schema allows a zero level factor. 7,870 regional factors added, 193
  changed. Test: test_capri_reference_trajectory_reproduces_its_crop_levels (every crop cell of the trajectory equals
  CAPRI's 2030 reference level: the EU's 6,047, the 30 non-EU units' too).
- **Effect measured** 5 November 2026. Full Farm-to-Fork run full_k116c against r213 (the same code without K116):
  converged in 12 iterations (r213: 13); the baseline against CAPRI's 2030 reference (compare_baseline_capri.py): median
  deviation of activities 0.2% (0.4%), production 0.2% (0.5%), domestic use 0.4% (0.6%), relative prices 12.1% as before;
  mean absolute deviation from JRC121368 over 20 indicators 4.56 (4.59), every indicator within 0.4 points of r213; the
  scenario's voluntary set-aside 5,379 kha (5,757). Mini-EU: 6 iterations, deviation 7.82 (7.81).
- Yields likewise: the band held 18 regional yield factors, all above 5 (Poland's other crops OCRO: CAPRI's yield 11.6
  in 2017, 206.5 in 2030, 14 to 21-fold per region; Bosnia's apples 5.7-fold), now CAPRI's ratio as it is.
- **Not changed:** the trajectory's own check on the solved baseline (the PMP and the land reconciliation can still
  move levels) comes with the run.

<a id="k117"></a>
### K117: The full-EU market did not converge in Farm-to-Fork, the EU's sugar quotas switching (found 5 November 2026)

The Farm-to-Fork gate run of 4 November (r212, commit 02dcf2b) converged its baseline, but every scenario market solve
ran its 100 steps without converging, the largest residual on sugar (SUGR, 1.2-1.9%), 411-535 s per solve against 15-38
s in gate 16; the run could not finish within its time limit and was stopped after 3 iterations. A replay of the
first scenario solve from its saved state: the residual alternating between about 1.5% and 66% at every step, three of
the EU's sugar quotas (from AFR_REST 844 kt, India 10 kt, South Africa 274 kt) switching between sigma 0 and 1 in turn.
trq_solve set each quota's sigma to its fixed point at the flows of the step (a bisection on the sigmoid at fixed
market prices); with the out-of-quota tariff of 661 EUR/t, above the sugar price, the market's prices then moved so far
that the next step's fixed point was on the other side. CAPRI solves the quotas with the prices in one system
(trqSigmoidFunc_, TRQImports_ in m_globMarket) and has no such loop. Came in with the market move's quota stage (stages
4-5, 4 November), which gate 16 did not include; the mini-EU runs converged, more slowly (market time 50 s before stage
4, 120-330 s after).

- **Effect:** the full-EU scenario market did not converge; the runs could not finish
- **Status:** **fixed** 5 November 2026 (branch trq-relax): trq_solve takes the full step only until a quota's gap
  g = Sigmoid(fill) - sigma changes sign, then the regula falsi point of the bracket (Illinois variant), an end not
  revisited in 4 steps dropped (the prices move on with the market's steps); trq_gap, max |g| (CAPRI's trqSigmoidFunc_
  residual), counts in the solve's convergence test with the move. The equations are unchanged. Replay of the stuck solve:
  residual 1e-9 and quota gap 2e-7 at step 100 (tolerance 1e-7 for both). Mini-EU F2F against the same code without it
  (mini_k115): the same 6 iterations, market time 680 s against 1011 s, 77 values apart by more than 1e-6 relative
  (welfare TRQ rents, dairy block z, at most about 5e-6), the deviation from CAPRI 7.81 as before. Test:
  test_trq_fill_converges_when_the_market_responds_more_than_the_flow (full steps keep swinging, the search converges
  to 1e-10). Confirmed by the full Farm-to-Fork run r213 (5 November 2026): converged in 13 iterations, deviation from
  JRC121368 4.59 (gate 16: 4.18; the beef and poultry prices not yet attributed).
- **Market time:** most solves had still run to the 100-step cap because the quotas' sigmas settled one step behind
  the prices (diagnosed 5 November 2026: the residual meets the tolerance by step 70, the quota moves by step 100). The
  quota bracketing's cost per step was cut first by computing each trial on the quota's own cells (commit 3818bc5,
  identical results, market time about halved in the full run). **Then the sigmas solved with the prices** (5 November
  2026, `market.trq_joint = true`, the default; MARKET_IPOPT_DESIGN §7.1 step 2 for the quotas): inside each
  commodity's trade solve the active quotas' sigmoid arguments are unknowns beside the prices, and one Newton system
  meets the market balances and CAPRI's trqSigmoidFunc_ for every active bilateral and global quota
  (`BilateralSolveMixin._bilateral_inner_trq`; `BilateralCommodity.trq_arguments`, `trq_equation_gap`). The
  commodities are still linked by the outer fixed point (the whole-market system solves the whole market as one system). Replay of the
  full-EU scenario solve that ran to the cap: 33 steps, 116 s, converged (quota gap 3.4e-8), against 100 steps, 228 s,
  not converged; prices equal within 4.3e-9 in log. Mini-EU Farm-to-Fork against mini_k116 (the same code with the
  lagged sigmas): the same 6 iterations with the same rows above 0.05% at each, data values apart by at most 5e-5
  relative (a Croatian grassland dual; DDGS net exports and the CASE price about 1e-5), deviation from JRC121368 7.82 in
  both; scenario market time 287 s against 712 s. Full Farm-to-Fork against full_k116c: the same 12 iterations and rows,
  prices within 6.4e-7 in log, deviation 4.56 in both; scenario market time 576 s against 2,421 s, the run 45 minutes
  against 89 (part of the difference is the machine's speed on the day). `market.trq_joint = false` kept the lagged
  sigmas (trq_solve's bracketing) until the setting was retired on 23 November 2026; the Newton-Krylov solve keeps
  them. Tests: test_joint_trade_solve_meets_the_market_and_the_quota_equations,
  test_import_prices_at_trial_sigmas_equal_the_stored_offsets.

<a id="k118"></a>
### K118: The market supply Hessian's cache key did not cover the supply data (found 5 November 2026, with DEP-22)

The market supply Hessian is measured once per baseline and cached on disk (.cache/market_supply_hessian). Its key held the
supply code's fingerprint (since 30 October 2026), the baseline's totals and the supply settings, but not the data files. DEP-22
changes the 2030 feed slopes, i.e. the supply models' price response, without moving the baseline's totals: a run after it would
have taken the Hessian measured on the old slopes from the cache. Not seen in a run (the DEP-22 runs were the first with the
new data and measured anew); found while preparing them.

- **Effect:** none observed; a stale Hessian after any data change that leaves the baseline's totals unchanged was possible
- **Status:** **fixed** 5 November 2026: `capri_mod/coupling/hessian.py` supply_data_fingerprint, a hash of every CSV under the
  run's data folder but the market's, the validation references' and the schema's (path and content), is part of the key.
  Any change of those files means one new measurement (full EU about 45 minutes).

<a id="k119"></a>
### K119: The CAPTRD trajectory took CAPRI's "Pigs total" aggregate for the model's PIGS (found 6 November 2026)

`tools/check/reproduce_builders.py` (the data-layout move's rebuild check) found
`capri_data/scenarios/captrd_2030/regional.csv` different from what `tools/build/build_captrd_trajectory.py` wrote:
468 rows of PIGS (246 yields, 222 herds; e.g. AT21 yields 1.0117 committed against 1.1544 rebuilt, herds 0.9983
against 0.8482), deterministic and the same on dev before the move.

- **Cause:** K116 (9d7d251, 4 November 2026) changed the shared `tools/build/build_trajectory_model_keys.py` so that a
  factor under the model's own name is kept instead of its alias's (for the CAPRI-reference trajectory, OFOD = OFAR +
  ROOF), with BULL excepted. CAPTRD's series hold a PIGS key, and it is another item: CAPRI's "Pigs total" aggregate,
  (PIGF,SOWS).PIGS (reports/aggreg_sets.gms l. 101, 132), which CAPTRD computes after its estimation as LEVL = PIGF +
  SOWS + piglets produced and YILD = (pork in 1000 t + piglets in 1000 heads) / LEVL x 1000, units mixed
  (captrd/aggreg_and_report.gms l. 262-283; AT21 2017: LEVL 361.06, PROD 175.66, YILD 486.5). The model's PIGS is
  CAPRI's SOWS (codes/model_activities.csv: piglets per sow in yields.csv, sows in animal_numbers.csv). The aggregate's
  factor follows the herd mix, not the output per animal (AT21: +15% against +1-5% for SOWS and PIGF). An older part of
  the same error, not from K116: where SOWS had no factor, the region already took the aggregate's (yields DEA2, DEB1,
  FI20, SK03; herds 15 regions), and the EU fallback factors were the aggregate's (yields 1.006 against SOWS 1.0794,
  herds 0.9079 against 0.8367).
- **Effect:** runs on the CAPTRD trajectory (`--trajectory captrd`; `tools/run/run_vcs_2030.py`); the Farm-to-Fork and
  Green Deal runs on `capri_ref_2030` were not affected (that trajectory holds no PIGS key under CAPRI's name; rebuilt
  unchanged).
- **Status:** **fixed** 6 November 2026 (the project lead's decision: PIGS keyed to SOWS, as CAPRI): PIGS joins BULL as
  a model name that is CAPRI's name for another item (`CAPRI_OTHER` in the key builder): the alias replaces it in the
  regional and EU blocks, and where the alias has no factor the model name gets none (the region falls back to the EU
  factor, itself SOWS's). Rebuilt: the 468 rows equal the committed file; the EU PIGS factors now SOWS's; 19 regional
  entries that had the aggregate's factor dropped (4 yields, 15 herds). The VCS pair to be rerun on it.

<a id="k120"></a>
### K120: The market supply Hessian measured after the baseline's first supply solve had lost most of its response (found 6 November 2026; CAPRI's market calibration)

In CAPRI's coupling form (market.demand_calibration = "capri") the market supply Hessian was moved from the baseline's
end to the calibration point, measured right after the baseline's first supply solve (an uncommitted step of CAPRI's market calibration, 6 November
2026, to stop the full-EU baseline's oscillation). With it the baseline converged in 3 iterations (37 units), but the
Farm-to-Fork scenario diverged from its second iteration in the 37- and the 20-unit runs (young-animal imbalance
0.10 -> 52 -> 117; Norway's whey and skimmed-milk-powder markets unsolved: 189,000 kt and 34,000 kt of supply against
92 kt and 56 kt of use). The same 20 units had converged in 6 iterations with the Hessian measured after the baseline.

- **Cause:** a regional model's calibration is complete only at its second solve. The dairy, cattle and genetics
  split columns (supply/nlp.py, the "_late" columns grass_z, dairy_z, cattle_z_, genet_z_, hist_) enter after the
  region's first solve, and a solve that finds them recalibrates the region at the prices it is given. The Hessian's
  price shocks each start from the state the first solve left (restored before every shock), so each shock's solve
  recalibrated its regions at the shocked price and cancelled the response. Measured: Dresden (DED00000) recalibrated
  in 46 of its shock solves; the 20 units' Hessian had a response for 19 of 35 prices, none for milk, meat, eggs, fruit,
  wine, olives or the young animals, and Germany's wheat 626 against 6,004 measured after the baseline. In the
  baseline, whose prices hardly move, the missing response mattered little; under the Farm-to-Fork shock the market
  saw almost no supply response for those products.
- **Effect:** the uncommitted runs of CAPRI's market calibration of 6 November 2026 (37 and 20 units); no committed run.
- **Status:** **fixed** (checked on 20 and 37 units and the full EU, below): in "capri", the baseline's regional models are solved once more
  at the reference prices before the measurement, so the measurement starts from calibrated models (CAPRI measures on
  its calibrated supply models, supply/calibrate_supply.gms). Dresden: no recalibration during the measurement, 30
  prices with a response, wheat 4,702 against 4,967 after the baseline; 20 units: all 35 prices respond (Germany's wheat
  5,683, milk 715). The loop goes on with the first iteration's own supply results. 20 units, Farm-to-Fork: converged in 6 iterations
  (540 s), the indicators within 0.2 points of the run with the Hessian measured after the baseline (mini_s7c1).
- **Found with it: the baseline calibration's stall rule.** SupplyModule.calibrate_to_base leaves a region whose
  drift a round does not reduce by 5% (projection.base_cal_stall_ratio). With the Hessian measured on calibrated models,
  the baseline's first round finds every region at its target (drift 0) and the next round sees the drift of the prices
  moved since (Dresden's pulses 4.2%, Ile-de-France's sugar beet 1.6%): read as a failed correction, every region was
  left and the baseline stopped uncorrected (20 units: baseline activities up to 1.5% from the earlier run). Fixed: a
  drift above projection.base_cal_tol after a round within it is corrected, not left (Dresden and Ile-de-France: 4.2%,
  0.6%, 0.3% over the rounds). A region whose drift stays below the tolerance stalls as before, so the supply mode's
  runs are unchanged where that case did not arise (checked: the mini-EU Farm-to-Fork run in the
  supply mode is identical to 962a907's, rtol 0). The residual drift after the four rounds (20 units): Hungary's
  set-aside 2.8% (25.3 against 26.0 kha; set-aside is held by its rules, the correction overshoots and stalls), Norway's
  bulls 1.6%, all others below 0.9%; the largest at the first round, Norway's bulls 12.3% (3.82 against 3.40 thousand
  heads), Italy's set-aside 7.7%. Before, the recalibration at the second solve absorbed these drifts.

- **Full-EU check (7 November 2026, commit b2b7422, local):** Farm-to-Fork converged in 12 iterations (baseline 8,
  3,932 s); its baseline prices are within a median 0.08% of the supply-mode run's (full_d22), none above 5%, and the
  indicators within 0.5 points (milk price +21.2% against +20.7%). Green Deal converged in 34 iterations (6,260 s; the
  supply-mode Green Deal runs took 18-21), on the same baseline as the Farm-to-Fork run (prices, production and use
  within 1e-5 relative). Its indicators are within 0.5 points of the supply-mode Green Deal run r211_gd_gate16 except
  the beef price (+13.5% against +11.2%) and the poultry price (+8.6% against +7.3%); that run is at an older commit
  (65cd4d8, 122 inputs differing), so the gap is not attributable to the coupling alone. The Green Deal's long tail is
  CAPRI's stop rule (rows above 0.05%), not the prices: the EU prices are unchanged to 0.01 points from iteration 16,
  while member-state minor and feed cereals (OATS, OCER, RYEM, FCER in Bulgaria, Hungary, Greece, Slovakia) move by
  0.1-2.9% between iterations, the pattern of [K79](#k79). Still open with CAPRI's market calibration: the baseline calibration's first-round drift
  (94% in the full EU, then 11.8% and 2.5%); located below (7 November 2026), not yet resolved.
- **The same-commit pair (7 November 2026):** Green Deal in "supply" at 803c4cf (b2b7422 and a documentation change;
  inputs identical, full_sup_gd): converged in 21 iterations (3,545 s, the Hessian from the cache), against 34 in
  "capri". The EU indicators agree within 0.3 points (beef price +13.4% against +13.5%, poultry +8.5% against +8.6%,
  cereals production -6.2% against -6.5%): the beef and poultry gaps against r211 come from the 125 commits between,
  not from the coupling form. The rows that keep CAPRI's stop rule going in the tail are the same in both forms
  (Bulgaria's other cereals, Greece's maize and feed bulks, Ireland's feed cereals in "supply"), so they are the
  model's under the Green Deal, not the new form's; "capri" takes 13 more iterations to bring them under 0.05%. Why it
  damps them more slowly is not measured (one candidate: its market supply Hessian is measured at the calibration point,
  "supply"'s at the baseline's solution). Subsets do not show the tail: 20 units 14 iterations, 47 units (every unit of
  BG, HU, EL, SK and the mini-EU's) 15, in "capri".
- **Farm-to-Fork, the same-commit pair (7 November 2026):** "supply" at 803c4cf (full_sup_f2f): scenario 12 iterations,
  baseline 2 (3,355 s); "capri" (full_s7): scenario 12, baseline 8 (3,932 s). The 24 indicators within 0.5 points (milk
  price +21.2% against +20.7%, cereal price +10.5% against +10.8%, beef +30.1% against +30.3%); the deviation from
  JRC121368 over 20 indicators 4.54 against 4.55; set-aside and labour equal to 0.1%.
- **The manure pools' price, CAPRI's (7 November 2026):** CAPRI sends its regional models the weighted average of the
  pools' clearing prices of the last steps (manuremarket/simu_manure_market.gms l. 214-226); capri-mod sent a damped step
  towards the new clearing prices. outer_loop.manure_pool_price_update: "capri" the default since 7 November 2026 (the
  project lead's decision), "damped" capri-mod's own. Mini-EU Green Deal 2030 in "capri": 23 iterations with CAPRI's
  price against 14 damped, indicators equal to 0.1 point, final pool gap 0.03% against 0.6%; "damped" reproduces the
  earlier run exactly (rtol 0). Full-EU Green Deal 2030 in "capri" (results store f802d7469075, commit 9598b3e):
  converged in 47 iterations, 6568 s, against 34 iterations, 6260 s, damped (9fce879f41b2, commit b2b7422; the two
  runs had different package versions, pandas 2.3.3 against 3.0.5, so the times are not a clean pair); the 24
  indicators of compare_runs.py within 0.2 point. With CAPRI's price the pools' gap stays between 1% and 12% after
  iteration 20 (damped: below 2.3% from iteration 14); the iterations where it rises (34, 39, 44) are those where the
  rows above CAPRI's 0.05% rise again (to 20, 17, 13). The rows most often among the five largest after iteration 14
  are Bulgaria's cereals (OCER, FCER, OATS), Greece's feed (FPRO, FCER) and Ireland's cereals with CAPRI's price;
  Hungary's cereals (OCER, BARL), Greece's maize and feed and Bulgaria's OCER damped. Whether the pools' price drives
  the relapses or only moves with them is not established.
- **The baseline calibration's first-round drift, located (7 November 2026):** a full-EU baseline with CAPRI_CAL_DEBUG
  (Green Deal settings, commit 9598b3e, stopped after the baseline's 8 iterations; the same calibration trace as the
  Green Deal run, 0.21%, 93.9%, 11.8%, 2.5%). Round 0 finds every region within 0.21% of its targets. Round 1, after
  the first market solve, has 37 regions above 5%: 19 of them at set-aside (SETA) and 12 at pulses (PULS), the two
  crops that count towards the greening ecological set-aside row (ecoSetAside: SETA at FALL's weight, PULS at its own;
  supply/policy.py). The largest: Aquitaine (FR610000) SETA 2.26 against 1.16 thousand ha (93.9%), Extremadura
  (ES430000) PULS 10.10 against 5.78 (74.9%), Mazowieckie (PL220000) SETA 6.06 against 5.06 (19.9%). The rounds do not
  settle them: at the fourth and last round ES430000 PULS 6.56 (13.6% above its target, after 5.40, 6.6% below, at the
  third) and FR610000 SETA 1.31 (13.0%); after it the rounds are used up and the remaining drift is not measured. My
  reading, not checked: where the ecological set-aside row binds, SETA and PULS substitute for each other along a
  linear row, so a small price change moves them far and the linear shift's correction overshoots. To check: the row's
  dual and activity in those regions at round 1. The gaps are small in area (the largest 4.3 thousand ha, ES430000 PULS), so the effect on the
  EU indicators is likely small (not measured). An earlier guess, Luxembourg's set-aside (the largest move in the
  [nlp] trace), was wrong: its level is below the 1-thousand-ha threshold of the drift measure.
- **Checked on 9 November 2026 (CAPRI's market calibration and split activities in place, the full-EU Green Deal at 1b97161, its baseline ref_star3):**
  - **Not the ecological set-aside row.** I read CAPRI's equation (supply_model.gms l. 1937-1964): it has the same
    form as the model's row.
    - In CAPRI's own 2030 Green Deal levels (capri_marginal_terms_ini_2030), the row binds in Mazowieckie
      (PL220000): slack 0.
    - The row is slack in Aquitaine (FR610000), 24 thousand ha, and in Extremadura (ES430000), 162 thousand ha.
    - In the model's base the row is also slack there (base gap -58.6 and -160.8 thousand ha, catch crops
      included). So the 7 November reading (SETA and PULS substituting along a binding row) does not hold for
      the two largest cases.
    - Mazowieckie's base does not meet the rule by 0.59 thousand ha. There the rule is held at the base's value
      (REGISTERED).
  - **What moves the regions.** The baseline's market moves the EU prices from CAPRI's calibration point by up to
    1.3%:
    - beef -1.3%, sugar -0.9%, other cereals -0.6%, pulses +0.6% at the last iteration;
    - the EU's beef production is +1.2% and sugar +0.9% against CAPRI's (compare_baseline_capri.py).
    - A few regions answer that strongly. In Extremadura, a stand-alone probe (the model built outside the 2030
      projection, so its levels are not the run's) moves pulses 7.7 to 10.9 thousand ha (+41%) for the first
      iteration's price signal. With the pulses signal alone (+0.49%) the move is +15%. With the signal reversed
      it is -4%. The response is asymmetric, so some kink is involved; not identified.
    - CAPRI's own PMP term for Extremadura's pulses is flat: g = 65 EUR/ha per 100% change, CAPRI's H about
      11 per thousand ha (pmp_capri_2030).
  - **What is left at the baseline's end** (crop levels per region against CAPRI's 2030 Green Deal levels,
    activities of at least 1 thousand ha, 3,177 pairs):
    - median 0.22%; 95% within 1.5%; 7 pairs above 5%, 7 thousand ha in all;
    - the largest: Extremadura's pulses +25.7% (7.27 against 5.78 thousand ha), CZ040000 other fodder +18.5%
      (fodder is held by its balance and not shifted), IT910000 voluntary set-aside -12.5%.
    - The effect on the EU indicators is small. The open question is why the baseline's EU beef and sugar supply
      sit about 1% above CAPRI's at the calibration point. Not analysed further.

- **The baseline against CAPRI's Green Deal baseline (9 November 2026, night):** with the base point moved to CAPRI's
  Green Deal baseline res_2_1730greendeal_refdefaulta (the project lead's decision; docs/BASELINE_REPRODUCTION.md), the
  mini-EU baseline's crop levels were 228 thousand ha (of 25,505) from CAPRI's, almost all in a few regions and the
  same factor for every crop of a region: Denmark +4.1%, Croatia +2.3%, Portugal's PT18 +1.2%, Spain's ES61 +0.7%,
  Poland's PL12 +0.5%. Not a calibration drift: the projected data themselves were off by those factors. The
  projection's land reconciliation (capri_mod/projection/reconcile.py) rescaled each region's crop areas to its 2017
  ratio of cropped area to land, carried to the projected land; with CAPRI's own 2030 levels, which are one consistent
  solution, that moved them by the change of the ratio between 2017 and 2030, and the baseline calibration then
  reproduced the rescaled levels. Fixed: a trajectory of CAPRI's own results (capri_ref_*) is not rescaled (CAPRI
  simulates from CAPMOD's results as they are); a trend projection (CAPTRD) still is. The projected 2030 crop areas of
  the 20 units are then CAPRI's to round-off (before: 214 thousand ha off, 0.24% mean adjustment over 221 regions,
  4.4% the largest).

<a id="k121"></a>
### K121: Other fodder split into CAPRI's OFAR and ROOF (7 November 2026)

Until 7 November 2026 the model had one other-fodder activity, OFOD = CAPRI's OFAR (other fodder on arable land) +
ROOF (fodder root crops), one crop-diversification group (DEP-42) and one fodder balance (FOFA); CAPRI's fodder root
crops' feed FROO was in the rations but tied to no land. The split (docs/dev/CROP_TECHNOLOGIES_AND_SPLIT_ACTIVITIES.md, the project
lead's decisions of 1 and 7 November 2026) makes OFAR and ROOF the model's own activities, as CAPRI's:
- codes/model_activities.csv and model_activity_classes.csv (two crop-diversification groups, CAPRI's
  cropDivGrps_mCact; both in FODCRP, landTypes_to_pact ARAC and EPRD_TO_GRP FARA), definitions.CROPS;
- the fodder balances as CAPRI's SUPBAL_ of FODF: FOFA from OFAR and FROO from ROOF (tools/build/build_fodder_balance.py);
- the ecological set-aside row: OFAR at CAPRI's weight times the member state's legume share, ROOF not counted
  (supply/policy.py; before, OFOD at that weight scaled by OFAR's share of OFOD);
- the builders' mappings (base areas, fertiliser groups, N and P balances, irrigation, prices, trajectories: no OFOD
  composite left); the data rebuilt by the pipeline (doit) on the restored CAPRI sources: every changed file is
  identical outside OFOD/OFAR/ROOF (FOFA/FROO) rows and columns to 1e-9, and OFAR + ROOF equals the former OFOD to
  6e-14 (EU: OFAR 17,173, ROOF 174 thousand ha).
- ROOF has no CAPRI elasticity estimate in the sources (supply_elas, PELA, the PMP elasticities carry OFAR only), so its
  provenance is NO_CAPRI_VALUE in all 192 regions that grow it; it is not held at its level, because CAPRI's 2030 PMP
  terms cover it (pmp_capri_2030.csv), as in CAPRI. OFAR's curvature is unchanged (Q of OFAR = Q of the former OFOD,
  median ratio 1.0000001 over the mini-EU's units).

Mini-EU Farm-to-Fork (CAPRI's market calibration, 20 units; commit after f10a8dd, local): converged in 6 iterations, baseline 5, as the dev
run (mini_f2f_store_v2, commit d113d69, same environment); the 24 indicators within 0.9 point. The largest changes:
cereal production -17.7% against -16.8% (CAPRI -15.0), oilseed production -22.5% against -22.1%, fertiliser N2O
-38.5% against -38.2%; other fodder falls less (OFAR + ROOF -13.6% against OFOD -17.0%) and the cereal area more (-4.9%
against -4.0%). Why other fodder falls less is not measured: one candidate, not checked, is the feeding (FROO now costs
ROOF's land, so the rations may move from FROO to FOFA, which OFAR supplies).

Found with it, not caused by it: build_farm_size_noneu does not reproduce farm_size_noneu.csv after the container's
package change of 7 November 2026 (casadi 3.8.1 to 3.8.2): cells near zero of an estimate that is not unique (Turkey's
TR800000 sheep holdings 15-20 head 5e-50 against 845); the committed file kept, the builder's output not used.

<a id="k122"></a>
### K122: Set-aside split into CAPRI's VSET and FALL (7 November 2026)

Until 7 November 2026 the model had one set-aside activity, SETA = CAPRI's VSET (voluntary set-aside) + FALL (fallow),
with VSET's exemption from the calibration bounds, and the report split a SETA level into VSET and FALL by CAPRI's VSET
share at base and the share of a change CAPRI's PMP terms give VSET (K111). The split makes VSET and FALL the model's
own activities, as CAPRI's:
- codes/model_activities.csv and model_activity_classes.csv (both CAPRI's crop-diversification group OSET,
  landTypes_to_pact ARAC), definitions.CROPS;
- the landscape floor on both (CAPRI's e_setaLandscape over setaFallow, supply_model.gms l. 2315-2321; its SETF the base
  VSET + FALL), the ecological set-aside row with each at its own weight (1 and 1);
- the calibration bounds: VSET exempt (set_supply_bounds.gms l. 42-43), FALL under the rule (0.1 to 10 times its level,
  at least + 100), as CAPRI; before, SETA was exempt as a whole;
- the BISS adder and the EU price rows (0) on both; the set-aside and labour reports from the two levels directly
  (set_aside_split.csv keeps CAPRI's premiums per ha only; its split columns and the PMP weights' helper removed);
- the builders' mappings (no SETA composite left; CAPRI's ISET, GSET and TSET, which have no area in its 2017 and 2030
  data, no longer mapped); the data rebuilt: every changed file identical outside the set-aside rows and columns to 1e-9,
  except the winter-cover option (below).

Found with it: the winter-cover option's maximal share (build_winter_cover_option.py) counted the set-aside area as open
to catch crops, because CAPRI's wintercovershare.gms gives VSET a filled share of 1 and the builder looked the share up
under the model's SETA, which CAPRI's file does not have (so 0). With VSET's own share the maximal share falls where
there is voluntary set-aside (AT110000 0.529 to 0.473); 660 cells of winter_cover_option.csv change.

Mini-EU Farm-to-Fork (20 units, against step 1a): converged in 6 iterations, baseline 5; the 24 indicators within 0.6
point (poultry -18.4% against -17.8%, manure N2O -22.3% against -21.9%). Set-aside and fallow 2,405 thousand ha against
2,418; VSET 1,032 against the reported split's 698, FALL 1,373 against 1,720 (now the models' choice under FALL's bounds);
labour -7.9% against -7.0% (VSET's and FALL's own labour coefficients). CAPRI's own split under Farm-to-Fork is not at
hand to compare.

<a id="k123"></a>
### K123: Grassland split into CAPRI's GRAE and GRAI (8 November 2026)

Until 8 November 2026 the model had one grassland activity, GRAS (CAPRI's GRAE + GRAI), and CAPRI's two activities
through a split column z (area moved from GRAI to GRAE, Sprint 7a: livestock._grass_intensity_column): z's N balance,
fodder and mineral-N coefficients the differences of the two activities (nitrogen.grass_intensity_delta, with GRAE's
and GRAI's mineral N taken as GRAS's in proportion to their need), PMP (q_GRAE + q_GRAI) z^2 / 2 from
grass_intensity.csv, and a linear term fitted to the duals of the region's first solve (a "late" column: part of the
mechanism behind K120's first-round drift). The split makes GRAE and GRAI the model's own activities, as CAPRI's:
- codes/model_activities.csv and model_activity_classes.csv (land type GRAS; fodder through CAPRI's FEDACT_TO_FODDI,
  as FODCRP names their product GRAS; tools/build/build_code_lists.py checks it so), definitions.CROPS;
- each with CAPREG's own data: grass output (the GRAS item of each activity; DE110000 19.3 and 45.1 t fresh matter per
  ha, their mean the former GRAS's 32.2), costs, premiums, labour, mineral N (nutrients_regional: DE940000 GRAE below
  GRAI), N and P coefficients, CAPRI's own 2030 PMP terms and trajectories;
- the grassland row and the permGras rule over both; the grass fodder balance FGRA shared by their production (u per
  ha in proportion to each one's grass output, the sum exact at base; fodder_balance_2017.csv one row per producing
  activity); the histosol and luc accounts over both;
- removed: the split column, its state, its calibration from the duals, nitrogen.grass_intensity_delta and the
  grass_override machinery, the GHG tax's and the P accounts' z terms, build_grass_intensity.py and grass_intensity.csv,
  and intensity_q_2030's rows and file that only the grass and set-aside splits read (GRAE, GRAI, VSET, FALL, ROOF,
  OFAR; intensity_q_recipe2017.csv).
The data rebuilt: every changed file identical outside the grassland rows and columns to 1e-9; GRAE + GRAI equals the
former GRAS to 1e-11 (EU 40,426 thousand ha each, CAPREG's base split being 50:50).

Found with it, from step 1a: build_ration_trajectory_2030.py's 2017 pattern did not list ROOF, so the fodder roots had
no 2030 fodder trajectory (capri_ref_fodder_2030.csv without ROOF rows; their use per ha stayed at 2017 in the 1a and 1b
runs); fixed here.

Mini-EU Farm-to-Fork (20 units, against step 1b): converged in 6 iterations, baseline 5; the 24 indicators within 0.3
point (beef animals -21.0% against -21.3%). Grassland 8,059 thousand ha against 8,057; under Farm-to-Fork GRAE 4,022 to
5,232 (+30%), GRAI 4,033 to 2,827 (-30%). The baseline calibration's drift (K120) is the same as in 1b (0.02%,
25.8%, 2.0%, 0.65%, 0 against 0.02%, 25.9%, 2.1%, 0.65%, 0): removing the late grass column did not move it, consistent
with K120's finding that the drift is in set-aside and pulses. Against dev (0.05%, 12.3%, 3.6%, 2.8%, 0) the second round
is larger and the third and fourth smaller; 1a's trace equals dev's, so the change comes with 1b, the set-aside split
(VSET and FALL measured separately, FALL now under the bounds; not analysed further).

Full EU (the split activities' branch at 22dac48 against dev, 8 November 2026):
- Farm-to-Fork (run f3e741eaa428 against dev 9b026803124f): converged in 12 iterations, baseline 8, 1814 s; the 24
  indicators within 0.2 point; mean absolute deviation from JRC121368 4.53 against 4.56.
- Green Deal 2030, CAPRI's averaged manure pool price (full_gd_s2.pkl against dev f802d7469075): converged in 21
  iterations against 47, 5401 s against 6568; the indicators within 0.3 point except manure N2O (-11.6% against -10.8%);
  mean absolute deviation from CAPRI's figures 8.77 against 8.84. Set-aside under the landscape target: VSET 2,505 to
  6,702 thousand ha against 2,502 to 4,549, FALL 5,403 to 8,967 against 5,403 to 10,765 (the 1b split: VSET outside the
  bounds, FALL within them). Low nitrogen feed 59.3% of eligible LU against 54.3%. Not analysed further.
- Baseline levels against CAPRI's 2030 (compare_baseline_capri.py): GRAE +0.2%, GRAI +0.1%, OFAR -0.8%, ROOF +1.0%,
  FALL +0.6%, VSET -1.9%.
- Reporting error found with the Green Deal run: run_f2f.py's histosol area (the denominator of "fallowing
  histosols") still summed a GRAS activity, so from 1c the grassland histosols were left out (1,823 thousand ha against
  3,665) and the share showed 84.7%; the idled area itself is unchanged (1,545 thousand ha against dev's 1,524), the
  share 42.1% against 42.8%. Fixed after the run, with the other scripts still on the old codes (run_vcs_2030.py,
  compare_baseline_capri.py, pmp_cross_term_check.py: GRAS, OFOD, SETA). The stored full_gd_s2.pkl keeps the wrong
  denominator.

<a id="k124"></a>
### K124: CAPRI's crop technologies T1 and T2 as mix columns (8 November 2026)

Until 8 November 2026 the model had CAPRI's two technologies per crop (intens/techf.gms: T1 high yield, T2 low yield,
50-50 at the calibration point) only through the curvature of the optimal split: pmp_capri_2030.csv's crop term is the
Schur complement of CAPRI's 2x2 technology block (DEP-9). The area response followed CAPRI's terms; the change in average
yield, inputs and nutrient need from shifting between the technologies was not represented. The mix columns (docs/dev/
CROP_TECHNOLOGY_MIX_COLUMNS.md, capri_mod/supply/techn_mix.py) adds one column z per crop with both technologies, x_T1 = X/2 + z,
x_T2 = X/2 - z, -X/2 <= z <= X/2:
- PMP CAPRI's block in (X, z), exact (Q_XX, Q_Xz, Q_zz from p_pmpQuadTechn; X's curvature with z optimised out equals
  the collapsed term on all 5,417 blocks to 1.4e-13): pmp_capri_2030_mix.csv;
- per unit z, the differences T1 - T2 of CAPRI's technology factors (techn_mix_2030.csv): output and the fodder rows
  +0.4 x yield, the factored inputs (SEED, REPM, REPB, ELEC, EGAS, EFUL, ELUB +-0.25; INPO +-0.25 and PLAP +-0.4 on
  their current cost, with the Green Deal changes), the nutrient need (NUTNED_'s SQRT(1 + y)(1 + y): +0.590 x the
  crop's), the N balance and mineral N rows (the environmental accounts' unit balance at each technology's yield), the
  rural-development premiums by scheme (AE -0.5/+0.5, N2K -1/+1, SeExte; zero where the scheme pays nothing);
- z's linear term calibrated with the activities (not a free column), so the base is a first-order point at z = 0.
Columns in 4,626 region-crop pairs (FALL only where CAPRI has T2, 24 regions; the decision of 7 November 2026).
Setting supply.crop_technologies, CAPRI's (on) the default since 8 November 2026; off reproduces the collapsed form.

Checks:
- Off: the mini-EU run identical to the split activities' run except the histosol reporting fix of K123.
- Baseline, on: z at EU level 3.1 thousand ha of 102,162 (OFAR 1.5), none at a bound; EU activities within 1e-4 of off.
- Mini-EU Farm-to-Fork, on: converged in 6 iterations; the indicators within 0.2 point of off.
- Full EU, on, against the split activities' run (the market supply Hessian measured again: 1,466 s Farm-to-Fork, 1,524 s Green Deal):
  - Farm-to-Fork (run 7a797932c3b2 against f3e741eaa428): converged in 13 iterations against 12, 3,267 s; the indicators
    within 0.4 point; mean absolute deviation from JRC121368 4.46 against 4.49. z moves 671 thousand ha to T1 (of 97,463):
    SWHE 1.39% of its area (average yield +0.55%), BARL 1.33%, MAIF 0.76%, OATS 0.68%; 21 pairs at a bound.
  - Green Deal 2030 (run b7b38df49dae against full_gd_s2.pkl): converged in 28 iterations against 21, 4,209 s; the
    indicators within 0.1 point; mean absolute deviation from CAPRI's figures 8.78 against 8.77. z moves 78 thousand ha
    to T1 (SWHE 0.15%, SUNF 0.27%); 2 pairs at a bound. The histosol share 42.1% against 84.7% is K123's reporting fix
    (full_gd_s2.pkl keeps the wrong denominator), not the mix columns.
  Why Farm-to-Fork moves more toward T1 than the Green Deal, and why the Green Deal needs 7 more iterations, is not
  analysed. The technology shares are not compared with CAPRI's scenario results (not in hand, as K13).
  **Correction (15 November 2026, K155):** these runs had z >= 0 by the regional NLP's default lower bound, so z could
  only move land to T1; the pairs "at a bound" were at z = 0. The checks above hold for the baseline only.

Registered approximations (not closed):
1. No emission-tax term on z (supply/ghg_tax.py's finite differences have no key per z); matters only in the GHG-tax
   scenario.
2. The yield-dependent input costs (_apply_yield_input_costs) are not differentiated by technology; z's input costs
   are CAPREG 2017's coefficients x the factors.
3. The fertiliser options (inhibitors, precision farming, timing) do not see z's need; z enters the need and the N rows.
4. The premium split uses CAPRI's 2030 reference shares by scheme (dataOut PRME) on the solve's premium.
5. Sugar beet's VCOF factor (sugar/techf.gms l. 103) is not carried (taken as without effect since the quotas ended;
   to be confirmed).
Open with it: whether CAPRI's endogenous yields act on the technologies' mean yield as here (CROP_TECHNOLOGY_MIX_COLUMNS.md
section 6).

<a id="k125"></a>
### K125: CAPRI's market calibration, the model's only form (9 November 2026)

The port (docs/dev/MARKET_DEMAND_CALIBRATION.md) built CAPRI's calibration of the market (once per run at CAPRI's own 2030
market data; the baseline a market solution; only the supply side following the supply models each iteration, at
CAPRI's marketed over gross production, grofNEprod) as market.demand_calibration = "capri", beside the former form
"supply" (DEP-5: the demand recalibrated to the supply models' output in every baseline iteration, the baseline at the
reference prices). The agreed condition for removing "supply" (the full Farm-to-Fork run validating "capri") was met
on 7 November 2026 (K120: full-EU Farm-to-Fork and Green Deal converged; baseline prices within a median 0.08% of the
"supply" run's, none above 5%), and every validation run since used "capri", but the switch was not made until
8 November 2026 (an omission). Removed: the setting, the EU's and Norway's base alignment to the supply models
(_align_eu_base_balance, _align_sup_base, base_net_exports_eu), the baseline's return at the reference prices, the
Hessian "pending" after a baseline (sv.hessian_pending) and seen.eu_base_supply; DEP-5's main part to the register's
history, its raw milk world pool kept (DEP-5, to close with the non-EU dairy blocks; closed 17 November 2026, K165).

Consequence: a baseline measures the market supply Hessian at its start (on calibrated models at the reference prices,
K120), because its own market uses it; the decision of 28 October 2026 (a baseline alone does not measure it, the
scenario on it does) belonged to the "supply" form, whose baseline did not solve the market. A full-EU baseline alone
now takes the measurement (about 25 minutes) unless the cache holds it.

The suite with "capri" the default: 10 failures, all tests written for the old form (the bridge's output unchanged by
the marketed share; the baseline's last round at the base; the base reproduced at the models' own supply; the Hessian
not measured by a baseline; Norway's market supply its run units' alone on a subset run), adapted to CAPRI's form; one
real defect found with them (K126). The tests' helper that fed one country per EU block its whole raw milk now gives
each member state CAPRI's marketed milk (the dairy blocks are per member state).

Open: the scenario-shifter layer (MARKET_DEMAND_CALIBRATION.md step 5: CAPRI's DATA ChangeFactor / PercentageChange of prep_market.gms and the
supply side's shifters), which the course scenario ladder needs; not built.

<a id="k126"></a>
### K126: The CasADi trade system without the global quotas' price offsets (found 9 November 2026)

capri_mod/market/trade_ad.import_price_matrices (p = A r + B, the CasADi trade system's import prices) added the
quotas' price offsets only for a commodity with bilateral tariff-rate quotas; BilateralCommodity.import_prices adds
them for bilateral or global quotas. Casein (CASE) has global quotas only, so its offset (up to 278 EUR/t at CAPRI's
calibration point, where the quota binds) was left out of the system. test_casadi_trade_residual_and_jacobian_match
passed until 8 November 2026, so the offset was presumably zero at the "supply" form's base (not checked). Effect: only the optional
solves that use the CasADi system, market.exact_jacobian (off by default) and market.solver = "newton_krylov" (not the
default); the default solve, which every run with the default settings uses, takes BilateralCommodity's own residual. Fixed: the same condition as
import_prices.

<a id="k127"></a>
### K127: No N manure trade under the emission tax in a four-unit Belgian run, under CAPRI's market calibration (found 9 November 2026)

test_manure_p_and_k_have_markets_of_their_own (BL210000-BL240000, manure trade on, baseline 3 iterations, then CAPRI's
emission tax at 100 EUR/t CO2-eq, 4 iterations) expected N trade to move under the tax. With CAPRI's market calibration the only form it does
not: every unit's N exports and imports stay below 1e-6 t, in the baseline and under the tax, and the N, P and K pools
clear at every iteration (gaps 0.0000). On dev (the former "supply" form, 608ea0b) the same sequence trades 360 t
(BL210000 exports 174 t, BL220000 and BL240000 import 109 and 77 t). The regional models' response to the tax is
nearly the same in both forms (suckler cows -27%, maize, barley and grassland +-16-39%). The N pool's price at the end
of the tax run: -0.181 against -0.212 (the units of the pool price not checked here); the units' N export column costs -0.020 to -0.111 against
-0.051 to -0.142.

Possible reading, not established: a pool with trade costs also clears at zero trade when every unit's marginal value
of manure N lies within the cost band around the pool price, and the product prices differ between the forms
(CAPRI's baseline is a market solution away from the reference prices), so the tax run can end in the no-trade
equilibrium. To check: the units' marginal N values against the band, and the pools' price history (CAPRI's averaged
price, outer_loop.manure_pool_price_update = "capri") in both forms.

The test's tax part is test_manure_n_trade_moves_under_the_emission_tax, an expected failure until this is settled; its
base part passes (the base a first-order point at the calibration point's prices, P and K trade below 0.1 t).

**Resolved 28 November 2026 (bisected; the test's sequence re-run at older commits, each with the settings it had).**
The test passed unexpectedly in every suite run since 19 November at the latest; that alone did not show a fix, as it
runs with market.market_supply_nq off (its marker no_market_hessian, added later), and the zero trade had come with
the function on (the default then and now). N trade moved under the tax (sum of |export - import| over the four
units, t):

| Commit | market_supply_nq on (the default) | off |
|---|---:|---:|
| 8ff5946 (12 November, before CAPRI's pool market) | 0.0000 | - |
| 1baa050 (12 November, CAPRI's pool market) | 0.0000 | 360.2 |
| a8c0b7a, b5de831 (12 November) | - | 360.2 |
| 3f51ca3 (17 November, before K164) | 0.0000 | 271.3 |
| 29ce061 (17 November, K164: CAPRI's two directions of trade per region) | 801.5 | 800.0 |
| baa25ac (18 November) | - | 810.2 |
| 10d3870 (28 November) | 911.0 | 909.0 |

(The 360 t "of the former form" in the first paragraph are the trade with the function off.)

So the fix is 29ce061 (K164): each region's columns are the changes of its gross exports and imports, bounded below
by its base flows and each with CAPRI's calibrated cost (supply/define_manure_trade_costs.gms), and the direction a
region does not trade opens at CAPRI's calibrated constant; with the single net-trade curve before it, the four
units' marginal manure values stayed within the no-trade band under the tax when the market supply function was on.
At 10d3870 BL210000 exports 454 t more, BL220000 turns its base exports of 130 t into imports of 130 t, BL230000 and
BL240000 import 85 and 111 t (the function on); P and K trade 0.05 t together; the pools clear (N 3.9e-5). The xfail mark is removed
(test_capri.py).

<a id="k128"></a>
### K128: Farm-to-Fork's meat prices against JRC121368 (checked 9 November 2026)

The full-EU Farm-to-Fork at 1b97161 against JRC121368's combined scenario (EU27, % change from the 2030 baseline):
beef price +29.5 against +24.0, poultry price +20.4 against +18.0, pork price +20.5 against +43.0, with EU beef
production -13.7 against -14.0, the beef herd -19.2 against -18.0, poultry production -9.9 against -16.5. In the
model's EU market (both EU blocks): beef production -13.7%, human consumption -5.6%, net exports 667 -> 134 kt; poultry
-9.6%, -1.5%, 2,822 -> 1,676 kt; pork -13.4%, -1.8%, 3,845 -> 1,302 kt. With production close to CAPRI's the beef gap is
in the market's price formation, not in the supply. The Green Deal's beef and poultry prices moved from r211 (gate 16,
+11.2 and +7.3) to +13.4 and +8.8 (1b97161) with the market's ports to CAPRI's form of 4 November (quotas, entry prices
and levies, the non-EU land block) and CAPRI's market calibration, crop technologies and split activities, DEP-22; r211 is not reproducible (its commit 65cd4d8 is not in the
re-rooted history; the earliest commit, a715747, carries K117's quota failure and was stopped after 4 scenario
iterations).

Checked against CAPRI's own inputs (no departure found):
- The market alone at CAPRI's 2030 calibration point (tools/check/check_market_base.py): beef, pork, poultry and sheep
  meat production within 0.16%, prices within 0.21%, bilateral flows within 1.5% (median 2e-5), so every quota's fill
  at the base is CAPRI's.
- The GL food demand: the own-price elasticities at the calibration prices (finite differences on gl_demand_*.csv)
  against CAPRI's p_ElasDem "CAL" (elas_2_1730defaulta): beef, pork, sheep meat, cheese and poultry meat (POUM) in
  every behavioural region (80 for poultry) within 7e-5.
- The Armington substitution elasticities: armington_rho.csv equals CAPRI's p_rhoArm1 and p_rhoArm2 in sim_ini_21730
  (beef 3.5 and 7.1, pork 6.7 and 13.4, poultry 3.7 and 7.3, sheep meat 3.2 and 6.4).
- DEP-12 (no commitment terms in the second Armington nest) has no effect with CAPRI's default: p_arm2Commit is set only
  with modArmington = commitment (arm/modArmington.gms l. 436; default off, capmod/set_global_variables.gms l. 95).

- **Measured 4 December 2026 on ckpt13** (the cloud's full-EU Green Deal 2030 at e35a405, tools/check/compare_capri_gd.py against CAPRI star 3.0's own Green Deal step): beef +19.9% against +20.0, pork +12.8 against +12.7, poultry +13.6 against +13.3.
- **Status:** **narrowed** (4 December 2026, the project lead's decision, 4 December 2026, 17:52: "close f2f issues"): the meat prices are CAPRI star 3.0's within 0.3 points; what is left is the gap to JRC121368, below.

Not settled: JRC121368 is another CAPRI version on another baseline, and its meat consumption and trade changes are not
in hand (the report's tables were not readable from its PDF here), so the gap cannot be split between the version and
the model. Next: CAPRI's own Farm-to-Fork or a market-only shock run on the same version (the course's release or
Bonn, VALIDATION_PLAN §1.3).

<a id="k129"></a>
### K129: BG020000 under the Green Deal: the run settles on one of two branches of the region's response (found 9 November 2026)

The mini-EU Green Deal 2030 at 65f8c65 (mini_gd_s6c) and with CAPRI's fertiliser priors' slack (s6d, mini_gd_s6d; the
slack does not act in BG020000, outside CAPRI's list) end BG020000 at very different crop mixes - maize 169 against 16
thousand ha, barley 14 against 84, other arable crops 80 against 16, pulses 7 against 37, voluntary set-aside 55
against 97. The full-EU Green Deal's response there is large as well (soft wheat -54%, maize -73%, sunflower -62%,
set-aside and fallow 18 -> 193 thousand ha); in the last iteration 13 of 221 EU regions end at IPOPT's acceptable
level, not optimal.

Investigation (9-10 November 2026, the region's solves traced with CAPRI_NLP_DUMP / CAPRI_NLP_TRACE and re-solved alone):
- the region's problem can have two local optima at some prices: in mini_gd_s6c's 19th scenario iteration the warm
  start ended at -1,861,922 and the restart from the previous point (the jump check, K79) at -1,906,423 on the same
  problem, and the run continued on that branch;
- but at most iterations the starts agree: in the mini-EU Green Deal at 1fc8088 with an extra check (10 November
  2026; every solve kept at the acceptable level also solved from the previous point, the standard start and the
  region's last optimal solution), the three starts reached the same objective in each of the last 16 scenario
  iterations (or failed), and the last problem re-solved from the last six iterates at a tight tolerance gives one
  solution, -1,859,343 (maize 15, barley 87, set-aside 99 thousand ha); the run's indicators were identical to one
  decimal without the check, which cost about 30% more time. The check was dropped;
- so the branch a run ends on follows the coupled iteration's path (the prices the market feeds back), not a solve
  that misses a better optimum of its own problem; the objectives of two runs' problems are not comparable (the
  first reading of 9 November, "a worse optimum kept, 2.4% from the best", compared two different problems).
CAPRI solves the same kind of problem with CONOPT, a local solver whose result also depends on its start; which
branch CAPRI's own Green Deal solution takes for the region is to be read from the project lead's CAPRI Green Deal
run, when its results are stored.

- **Measured 11 November 2026 on CAPRI star 3.0's own Green Deal 2030 run** (the project lead's, against its reference; full-EU greendeal2030, damped manure pool prices; not the Farm-to-Fork of JRC121368): beef +13.4% against +20.1, pork +7.9 against +12.9, poultry +8.8 against +13.5.
- **Effect:** the mini-EU Green Deal's cereal production -9.6% against -8.6% between the two runs, most of it this
  region; any run's BG020000 result, and comparisons between runs where the region changes branch
- **Status:** **open**: to compare with CAPRI's Green Deal result for the region; until then a run-to-run difference
  concentrated in such a region is not attributed to the change under test. Another region of the same kind (17 November 2026, K165's check): NL220000 in the mini-EU Farm-to-Fork takes one of two arable mixes from the first scenario solve (grain maize -14% or -47% at that solve) when the baseline's prices differ by about 1e-05
- **Resolved 28 November 2026, against CAPRI's own Green Deal result for the region** (capri_data/validation/
  greendeal_2030/capri_gd_effect.csv, LEVL; the full-EU Green Deal 2030 at ddcad70, the cloud's checkpoint ckpt2_gd:
  CAPRI's stop rule after 31 scenario iterations, every regional solve optimal). BG020000 ends on CAPRI's branch, in
  thousand ha (the base equal to CAPRI's to 0.01): fallow 14.3 -> 60.6 (CAPRI 14.3 -> 61.6); soft wheat -4.4% (CAPRI
  -1.2%), barley -11.0% (-18.4%), grain maize -1.0% (-4.1%), sunflower -6.4% (-5.5%), other cereals -31.6% (-21.8%),
  other arable fodder -59.4% (-90.0%), extensive grassland +9.1% (+10.6%), intensive grassland -11.3% (-12.8%); the
  crop area 830.5 -> 840.5 (CAPRI 830.5 -> 842.3). The region's crop-mix gap to CAPRI (K219's measure) is 3.0% of its
  crop area, against a median of 2.6% over the 215 EU regions compared; NL220000's is 2.7% in the same Green Deal
  (its Farm-to-Fork is not comparable: CAPRI's own Farm-to-Fork run is not in hand). The regional problems can still
  have more than one local optimum (K79); the regions farthest from CAPRI's Green Deal are K219.

<a id="k130"></a>
### K130: Catch crops' cost per ha from CAPRI's reported TOIN (found 9 November 2026)

The winter-cover (catch crop) option's linear cost (tools/build/build_cover_crops.py, catc_cost_eur_ha; the cost curve
of tools/build/build_winter_cover_option.py scales with it) is CATC's input cost TOIN per ha as CAPRI reports it in its
2030 results, not CAPRI's cost coefficients of the winter-cover technology. CAPRI reports TOIN only where CATC has a
level. With the base point at CAPRI's Green Deal baseline (res_2_1730greendeal_refdefaulta), whose catch crops are far
fewer than its calibration run's (EU national rows 2.35 against 9.2 million ha), 160 of the 250 units have no catch
crop and so no TOIN in the baseline: they take the region's own TOIN in the calibration run
(res_2_1730greendeal_refpol_endotech_all_inidefaulta; column cost_source = calibration). Where both runs report it,
the two TOIN per ha differ by up to 25% (input mix at another adoption level).

- **Effect:** the Green Deal's and Farm-to-Fork's catch-crop requirement (e_minCoverCrops) in those units costs the
  calibration run's input bill per ha; mini-EU indicators within 0.4 point of the runs with the calibration run's base
- **Status:** **closed** 17 November 2026, no change of numbers. CAPRI has no data on CATC: its cost is its input
  coefficients (envind/cover_crops.gms l. 410: costParLin = -p_linObjeCont(rs, "catc", "T"), capmod/define_objc.gms),
  which policy/define_greening_limits.gms l. 77-84 builds for every unit as 25% (SEED 50%) of the average of the
  cheapest cereal's (the lowest non-zero coefficient over CERE) and OFAR's base-year coefficient, for each of CATC's
  inputs (PACT_TO_I: SEED, REPM, REPB, EFUL, ELUB, IRRO, INPO), projected as a crop without yield growth (x TF_I,
  capmod/define_inputs.gms) and valued at the member state's 2030 unit value. The rule reproduces CAPRI's 2030 CATC
  coefficients exactly in the 90 units whose catch crops CAPRI reports, and its TOIN (DE000000: 172.78 EUR per ha). It
  does not depend on the catch-crop level, so the baseline's and the calibration run's TOIN per ha are the same in every
  NUTS2 unit; they differ (up to 15%, not 25%) only in the member states' rows, level-weighted averages over another
  regional pattern, which the model does not use. tools/build/build_cover_crops.py computes the cost by the rule for every
  region (from CAPRI's 2017 results res_17<MS>.txt and the 2030 unit values, cost_source "rule"); the 250 regions'
  costs are those of before to 1e-14. Test: test_capri.py::test_catch_crops_cost_is_capris_rule (the rule gives CAPRI's
  2030 TOIN of CATC in every unit it reports, and the table holds it for every region).

<a id="k131"></a>
### K131: Given CAPRI's Green Deal supply, the market's dairy protein products rise more than CAPRI's (found 12 November 2026)

tools/check/check_market_gd.py solves the market alone with CAPRI's own Green Deal 2030 supply-model results as its
supply side (member states' production and raw milk, feed bulks, the prices the supply models saw;
capri_data/validation/greendeal_2030/capri_gd_market_2030.csv). The EU's prices follow CAPRI's within 0.3 points of
price change on average (correlation 0.99; cereals, oilseeds, meats, eggs within about 0.4, beef -0.6); the other
producing regions within 0.17 on average. The dairy products do not: raw milk +12.4 / +11.4% in EU_WEST / EU_EAST
against CAPRI's producer price +11.3 / +10.6; skimmed milk powder +5.0 / +4.9 against +2.5 / +2.6, whey +6.1 / +5.2
against +1.5 / +2.6, casein, concentrated milk and whole milk powder 1-2 points above; butter 1 point below
(+7.3 / +9.7 against +8.3 / +10.8). Protein products above, fat products below: the dairy block's valuation of milk
protein against fat, or the feed use of whey and SMP (CAPRI's FEDM of whey -111 kt, SMP -30 kt in A_EU_WEST), not yet
traced.

Also seen in that check, not an issue of results: in the 534 cells of non-EU regions without production of a product
the market reports the region's base price (none moves), CAPRI's PMRK moves in 364 of them (Pakistan's rye +14.7%).
Whether those regions' consumer prices differ was not checked.

- **Effect:** EU dairy product prices in scenario runs
- **In 9t:** –
- **Status:** **closed** 16 November 2026: an error of the check, not of the market. tools/check/check_market_gd.py passed CAPRI's feed change per member state for four feed bulks (FCER, FPRO, FENE, FOTH) and calves' milk only as the EU's FMIL index; the market's EU dairy feed follows the FMIL bulk of the feed-bulk system where it covers the product (market/demand.py), which a run sets from the supply models (coupling/feed.py) and the check left at its base: the dairy products' feed stayed at the reference (EU_WEST whey use 1,078 kt against CAPRI's 971, its feed -111 kt). With FMIL passed as a bulk: every dairy price within 0.35 points of CAPRI's (EU_WEST / EU_EAST: skimmed milk powder +2.25 / +2.36 against +2.53 / +2.59, whey +1.15 / +2.26 against +1.45 / +2.59, butter +8.24 / +10.42 against +8.34 / +10.77, raw milk +11.04 / +10.34 against +11.33 / +10.63); the EU's 116 prices within 0.10 points of price change on average (median 0.04, 90th percentile 0.28; correlation 1.000). The model's own runs were not affected.


<a id="k132"></a>
### K132: The voluntary set-aside exempt from the absent-activity rule everywhere (found 13 November 2026)

CAPRI bounds VSET at 1e-6 .. 1e5 (1000 ha) only `$ (p_technFact x DATA VSET LEVL > 1e-6)` (set_supply_bounds.gms
l. 42-43); without a data level the activity has no variable. The model skipped VSET in the bounds loop in every
region, so where CAPRI's 2030 data have fallow only (PL, CZ, RO, SK, CY, MT) VSET could grow from zero: 0.013 kha in
the baseline, 363 kha in PL, 484 in RO, 255 in CZ and 112 in SK in the Green Deal 2030 run (runs/full_gd_buf.pkl),
where EU VSET rose +163% against CAPRI's +80% and FALL +65% against +91%. Fixed: CAPRI's condition
(`RegionalSupplyModel.VSET_DATA_MIN`); with a data level CAPRI's bounds, without one the absent rule.

- **Effect:** set-aside and fallow under area targets (Green Deal landscape features), the per-ha N constraints
- **In 9t:** –
- **Status:** fixed (13 November 2026); the Green Deal run with the fix to be compared again

<a id="k133"></a>
### K133: Fallow held under 10 x its level when a landscape floor needs more (found 13 November 2026)

With a landscape floor CAPRI lifts the fallow's upper bound to half the UAA per technology
(set_supply_bounds.gms l. 159-160, after the general 0.1x .. 10x rule; FALL has T1 and T2 at a LEVL factor of 0.5 in
all 236 regions of sim_ini_21730 that have fallow). The model kept the general rule, which K132's free VSET had
hidden. Once VSET followed CAPRI's rule, RO010000 (12 kha of fallow and no set-aside in CAPRI's 2030 data, a floor of
about 122 kha under the Green Deal's 8% target, more than 10 x its fallow) became infeasible in every scenario solve;
IPOPT's last point was kept, and Romania's market went on moving by up to 197% between steps until the run was
stopped. Fixed: `RegionalSupplyModel.FALL_FLOOR_UP_SHARE` x FALL's technologies (K134) x the UAA the floor is sized on.

- **Effect:** feasibility under the Green Deal landscape target where the data have little fallow and no set-aside
- **In 9t:** –
- **Status:** fixed (13 November 2026); the Green Deal 2030 run with K132 and K133 (runs/full_gd_fall.pkl) converged
  in 19 iterations with every regional solve optimal (RO010000 included); EU VSET +79.1% against CAPRI's +79.5% (before
  +162.8%), FALL +101% against +91%; the prices' and herds' gaps to CAPRI are unchanged

<a id="k134"></a>
### K134: The activity bounds of one technology for crops with two (found 13 November 2026)

CAPRI bounds each technology's level (set_supply_bounds.gms l. 26-27, 42-43, 159-160): every crop but grassland, OOIL,
OIND, NURS, FLOW and OCRO has T1 and T2 at half its level (p_technFact LEVL, the same in all regions of sim_ini_21730;
intens/techf.gms l. 64-75), so its level may reach max(10 x level, level + 200), not level + 100. The model applied
one technology's bounds to the crop: a crop below 22 kha could grow by 100 kha (BARL in PL340000 ended at that bound,
15 -> 155 kha, in the Green Deal 2030 run runs/full_gd_buf.pkl). Fixed: model_activity_classes.csv carries CAPRI's
number of technologies (checked by build_code_lists against p_technFact); the bounds are their sums. The mix columns'
per-technology bounds (T1 and T2 each within its own range) are not rows of the model (CROP_TECHNOLOGY_MIX_COLUMNS.md).

- **Effect:** small crops' upper bound under large shocks
- **In 9t:** –
- **Status:** fixed (13 November 2026); in the run with K132 and K133 only (runs/full_gd_fall.pkl) BARL in PL340000 still
  ended at 10 x its level (155 kha), whose bound is now 215.5 kha

<a id="k135"></a>
### K135: The Green Deal targets of Portugal and Luxembourg not CAPRI's (found 13 November 2026)

CAPRI maps the target files' Eurostat codes to its member states with two sets, geo_to_ms_landscape
(pol_input/greendeal/load_landscape_targets.gms) and geo_to_ms (load_organic_targets.gms), and a region takes the sum
over the codes mapped to its member state (p_setAsideTarget(ms), p_organicAreaTarget(ms), p_organicAreaTargetCrops(ms,
ngrp)), then the member state's value by map_rr. Neither set maps LU or PT, although landscape_targets.gdx,
organic_targets.gdx and organic_targets_uaa.gdx hold values for both. So in CAPRI Luxembourg (BL400000) takes
Belgium's targets (BE -> BL000000), Portugal has neither a landscape nor an organic target, and neither do the regions
outside the EU. The model looked the targets up by the region's NUTS-0 country: Portugal took 3.08 landscape points
(PT200000's fallow 0.01 -> 2.94 kha, CAPRI 0.01 -> 0.01; CAPRI's Portuguese fallow and set-aside fall 22% and 21%) and
19.2 organic points of UAA, and Luxembourg its own values (the regions outside the EU take none of the Green Deal's
instruments in the model, SupplyModule.EU_POLICY_KEYS, so their lookup had no effect). An empty cell of a mapped code (Ireland's permanent crops, Malta's grassland) fell back
to the member state's UAA target, where CAPRI's sum gives 0. Fixed: CAPRI's two sets are data
(capri_data/scenarios/greendeal_group/greendeal_geo_to_ms.csv, parsed by build_greendeal_targets.py from the GMS
files) and `_capri_ms_targets` sums the codes mapped to the region's member state. That CAPRI leaves out Portugal and
Luxembourg looks like an omission in its sets rather than a choice (the GDX files carry their targets); the model
follows CAPRI's code.

- **Effect:** the Green Deal in Portugal and Luxembourg; Ireland's permanent crops and Malta's grassland under the
  organic target
- **In 9t:** –
- **Status:** fixed (13 November 2026)

<a id="k136"></a>
### K136: CAPRI's endogenous entitlement limit was not in the model (found 13 November 2026)

CAPRI's policy/def_endCut.gms (through scen/base_scenarios/CAP_2014_2020.gms, in the Green Deal reference and in the
scenario's base refpol_endotech_all_sup.gms alike) gives each region entitlements for the area payments (dp_bps,
Dpbps_SAPS, DpYOUNG, DpFIRHA, DpNATCO where the member state has a 2030 ceiling): Limit = the crops' trend levels
(DATA "trd"), Cut = the member state's ceiling CEILVAL x 1000 / its regions' Limit (EUR/ha). The supply model's
sumEntl_ and overShotEntl_ (supply_model.gms l. 1885-1892) and the objective's - overshoot x Cut (l. 4768) take the
payment away from every eligible hectare beyond the limit; entitlement trade (prem_entl_trade.gms) is off
(%entl_trade%, capmod/set_global_variables.gms l. 194). The dual's contribution D_sumEntl in CAPRI's dataOut is nonzero
in 85 regions and aggregates of the 2030 reference and in all 248 EU regions and aggregates of the Green Deal 2030
step, at about the payment per ha (NL -273, BL -231, DE -223, IR020000 -186.5 EUR/ha). The model pays every hectare
(fixed PRME per activity): its UAA grows +3.4% in the Green Deal (with the idled histosols, K137) against CAPRI's
+1.3%, which also eases the per-ha N-surplus target.

Ported (the project lead's choice, 13 November 2026: CAPRI's chain, not its results). tools/build/
build_cap14_entitlements.py takes CAPRI's tables (Annex II, the shares, the transfers, the coupled ceilings) from its
GAMS files and the trend levels from sim_ini_21730; capri_mod/supply/entitlements.py computes the 2030 ceilings as the
chain does, and the regional model has one overshoot column at the member state's cut and one row (the crop columns and
the idled histosols - overshoot <= the trend area). What the chain does, read in the code and confirmed by the
numbers:
  - no transfer from pillar 2 to pillar 1: its base, the pillar-2 ceilings of the years before the simulation year, is
    deleted by policy/del_policy.gms before the transfer file runs (CAP_2014_2020.gms l. 52 before l. 147);
  - 2030 is after the BPS years (2000-2029): def_policy.gms gives each scheme its last value, BPS from 2029 and the
    young-farmer, redistributive and natural-constraint payments from 2020, the last year of their tables. So in 2030
    the BPS ceiling is not reduced by those payments (France: cut 193.5 EUR/ha, 139.7 with the deduction);
  - the coupled ceilings are carried forward only from the base year 2017 (Poland's flax VCS of 2015 is not).
Checks (CAPRI's results, used as checks only): the 2030 ceilings of all 27 member states and 6 schemes equal the
reference dataOut's CEILVAL to 1e-12 million EUR; the cut equals the Green Deal step's D_sumEntl in 25 member states (EE
and UK, where CAPRI's area sits at the limit, have smaller duals). In a four-region Green Deal run the row binds with the
dual at the cut: IR020000 overshoot 83 kha, dual 186.55 (CAPRI -186.55); NL120000 52 kha, 272.64 (-272.64); PL340000
671 kha, 139.77 (-139.77, K139); FR210000 at the limit (dual 79.5; CAPRI's FR21 overshoots, -193.47).
The model keeps CAPRI's fixed premiums per activity otherwise (PRME): CAPRI's ceiling cuts of prmcut.gms (premiums scaled
down where a scheme's payments exceed its ceiling) are the premium module's (MODEL_CONTENT_PLAN.md section 12a). NECR, which the model does not have (K138), is held at its
trend level.

- **Effect:** land expansion and the land market under shocks that raise land's value (the Green Deal); the base
  regions where the limit binds
- **In 9t:** –
- **Status:** fixed (13 November 2026). The full EU Green Deal run (runs/full_gd_k136.pkl, 19 iterations, every
  regional solve optimal): EU UAA +1.90% (K135 +3.36%, CAPRI +1.3%); the 35 activities' mean absolute gap to CAPRI's
  Green Deal step 3.6 points (K135 4.3), the producer prices' 2.7 (3.8). PL340000 (K139) unchanged. Since 13
  November (the premium module's port) only CAPRI's VCS and cotton schemes are taken out of the BPS ceiling (the CNDP are national money).
  The full EU Farm-to-Fork run with it (dev f5da6c7, 13 November 2026): converged in 14 iterations, 4,051 s, every
  regional solve optimal; the mean absolute deviation from JRC121368's 20 indicators 4.77 points (UAA +3.2%,
  JRC121368 +3%). Both runs are in the results store (ebc377a04811, 3c1dee09f16b)
  The cut was handed to the 2030 objective in CAPRI's money, not the model's 2017 money: K174 (18 November 2026).
  In seven units the NLP calibration took the overshoot's cost away (the base's rounding above the trend area): K177
  (18 November 2026).

<a id="k137"></a>
### K137: The reported UAA left out the idled histosols (found 13 November 2026)

The environmental table's arable land, grassland and uaa_total summed the crop activities only. The histosols the
regional model idles (CAPRI's IHISGR, IHISCR; capri-mod's histosol fallow columns) stay in their land type: in the
model's land rows (crops + idled area = the land type, CAPRI's LandBalNoSlak_) and in CAPRI's reporting (dataOut's
GRAS includes IHISGR, ARAC IHISCR, UAAR both; e_SURTOTHa divides by the land types). So the surplus per ha computed
from the table looked short of the Green Deal's -30% in 28 manure-heavy regions (IR020000 -26.8%, NL120000 -16.2%)
while the N-surplus row met it exactly: in IR020000 the row is surplus <= 0.7 x 176.36 kg N/ha x the land columns
(2674.8 kha), 330.2 kt N, the reported surplus, with 115 kha of idled histosol grassland in the land and not in the
table (checked by recording the row at the solution). The EU UAA of the Green Deal 2030 run grows +3.36% with the idled
histosols (1,721 kha; CAPRI 1,819 kha) against +2.30% without; CAPRI +1.3% (K136). Fixed: the idled area is counted in
the land type it belongs to (EnvironmentalModule, from the supply result's histosol_fallow).

- **Effect:** reporting: arable land, grassland and UAA, and every per-ha figure taken from them, wherever histosols
  are idled (the Green Deal, an emission tax)
- **In 9t:** –
- **Status:** fixed (13 November 2026)

<a id="k138"></a>
### K138: CAPRI's new energy crops (NECR) are not a model activity (found 13 November 2026)

CAPRI's crop activities (MCACT) include NECR, new energy crops (perennial biomass for energy). Its 2030 trend level is
251 kha in 108 EU regions (415 kha in 128 regions with the UK and the other regions outside the EU; sim_ini_21730
DATA "LEVL" "TRD"). The model has no NECR column, so that area does not
respond to prices or to the Green Deal. In the entitlement limit (K136) NECR is held at its trend level, which is the
same as leaving it out of both sides of sumEntl_.

- **Effect:** 251 kha of the EU's 2030 crop area (0.15% of the sum of CAPRI's EU crop activities) without a response
- **In 9t:** –
- **Found (27 November 2026):** the area sat in the model's land data as idle permanent-crop land (FRUN: Denmark's
  108.7 kha against 9.1 kha of the model's activities, the gap CAPRI's NECR, 99.6 kha), held by the land balance at
  the base use, so no land decision depended on it; it was missing from the UAA (Denmark 2,559.9 against CAPRI's
  UAAR 2,659.5 kha), from the targets the Green Deal sets as shares of the UAA, from the N and P balances and from the
  accounts' other crops (OCRO: Denmark's gross production 103.7 against CAPRI's 128.6).
- **Status:** fixed 27 November 2026 (register DEP-9): NECR a fixed crop of the model on permanent land (CAPRI's
  MFCACT, sets.gms l. 131-143), with no base-year level as in CAPREG, its level and output OCRO at the simulation year
  CAPRI's (sim_ini_21730's "Y", the trend projection's: tools/build/build_necr_2030.py -> necr_2030.csv,
  projection_module.DATA_NECR_Y), valued at OCRO's unit value (PACT_TO_Y NECR.OCRO; region_build.UVAG_PACT_TO_Y),
  its nutrient coefficients CAPRI's 2030 reference's (already in the 2030 environment data). Denmark's 2030 baseline:
  the activities unchanged (2e-7), the UAA CAPRI's 2,659.48 kha, OCRO's gross production CAPRI's 128.58 kt, the EAA's
  gross output +35.2 EUR million (2017 money). Seven units' Green Deal pair: the baseline's activities within 1.6e-6;
  the Green Deal step's within 0.15% and its prices within 1.1% (the targets on the larger UAA; Denmark's organic
  area +10.1 kha). Test: test_necr.py (3).

<a id="k139"></a>
### K139: PL340000 converts all its forest to farmland in the Green Deal 2030 run (found 13 November 2026)

In the Green Deal 2030 runs PL340000's crop area grows +44.7% (full_gd_k135: 1,076 -> 1,557 kha), the largest
expansion of any region; CAPRI's falls 2% (1,075 -> 1,052 kha). In a four-region run with the entitlement limit (K136)
it still grows to 1,546 kha (overshoot 671 kha at the cut of 139.77 EUR/ha): the land market takes the whole forest
(FORE 614 -> 0 kha) into arable land (649 -> 790) and grassland (410 -> 939), and the land balances' duals are zero at
the solution. GRAE (205 -> 703 kha), BARL (16 -> 212) and FALL (24 -> 197) take the land; in CAPRI they barely move. (The land
market's quadratic is not unusual there: smallest eigenvalue 1.5e-4, the median of the 250 regions 1.4e-4, land_market_2030_regions.csv.)

- **Effect:** PL340000's land use and supply in the Green Deal; part of the EU's UAA gap (K136)
- **In 9t:** –
- **Status:** fixed by K156 (CAPRI's bounds on forest and other land, 15 November 2026): in the K158 Green Deal pair
  (15 November 2026) PL340000's forest -1.0%, arable land +0.9%, grassland unchanged (CAPRI: crop area -2%). Closed
  16 November 2026

<a id="k140"></a>
### K140: the rural development port's open differences from CAPRI's 2030 reference (found 13 November 2026)

capri_mod/policy/rd.py ports extend_rd_baseline.gms and rd_logic.gms. At the trend levels its 2030 RD
declarations equal sim_ini's (all 2,607 ceilings and 3,658 rates), its declared premiums CAPRI's 2030 reference PRMD at
21,673 of 21,733 unit x activity x scheme records, and, with the cut and the entitlement weights killed as
CAP_2014_2020.gms l. 77 does, the effective premiums PRME at 19,812 of 20,098 records within 1e-4. The 286 others:

- **Praha (CZ010000), 60 records:** in CAPRI's simulation Praha takes the Czech rates of the agri-environment schemes
  (PRMD 49.889 for AE1, the member state's), while rd_logic at the trend levels gives it its own (398.7, as sim_ini
  has them): consistent with Praha's levels being zero in DATA "Y" when the simulation's chain runs; not established.
- **Ile-de-France (FR100000), 26 records:** its LFA ceiling is negative in the data (-0.00015 million EUR), so it has no
  cut of its own; CAPRI pays it the member state's cut, 0.634. Fixed 28 November 2026: prmcut.gms l. 203-219 give a
  region without a ceiling above EPS no cut of its own (CEILCUT stays at its reset 0, which p_premPaym does not take),
  so its units take the level above's (l. 226-250); the port gave such a region a cut of 1
  (capri_mod/policy/equations/prmcut.py p_premData_CEILCUT now returns none). France's 0.634 is prmcut's cut of the
  same call (the units' uncut payments 750.4 million EUR against the ceiling 475.7); the 0.984 CAPRI reports as
  France's CEILCUT is reports/aggreg_pp.gms l. 61-63's, from the effective payments (policy/aggreg_ppepay.gms l.
  120), not prmcut's (the
  earlier note here, a cut persisting across prmcut's calls, was wrong). With the fix Ile-de-France's 26 records and
  Midi-Pyrenees' FR230000 (LFA ceiling -0.00012, 2 records: NUTS 1 FR200000's cut 0.5925) equal CAPRI's within 1.1e-8;
  no other premium of the ported schemes moves (all EU units at the trend levels, 50,044 records). In the model's 2030
  premiums (capri_cap_premium_2030.csv): Ile-de-France's crops 3% lower (soft wheat 191.95 -> 186.28 EUR per ha in
  2017 money).
- **Sweden's DPRD_SeExte, 184 records:** its technology factors (T2 +1/3, T1 -1/3) enter the cut through the
  technology shares (prmcut's p_technFactMod), which the check at the trend levels leaves at 50/50 (CAPRI's
  calibration point; its reference's shares are its solution's). At the trend levels 3e-4 (SE040000) to 1.6e-2
  (SE080000) from CAPRI's reference; the other RD schemes with technology factors (Natura 2000, agri-environment) within
  1.1e-4 (BG030000's AE6 the largest, below). To port: the solve's technology split (SupplyResult.technology_mix, the mix columns' z) into the premium
  response's cut (premium_response.py), with rd_logic.gms's factors (l. 237-244, 330-334, 392-393); CAPRI also moves
  the per-technology premium difference with the cut (prmcut.gms l. 300-316), which the model holds at its 2030
  value (techn_mix_2030.csv prem_diff_share).
  **Ported 3 December 2026** (fixes-dec3; the project lead: "Port it now"): rd_logic.gms's factors
  (policy/equations/rd_logic.py p_technFact_DPRD_N2K, p_technFact_psdpay_ae, p_technFact_DPRD_SeExte; rd.py
  rd_techn_factors, equal to sim_ini_21730's p_technFact at 1,732 records of five units, none missing or extra),
  prmcut.gms's p_technFactMod and its NUTS 1 and member state averages (l. 92-117) and the per-technology premium
  (l. 303-316, p_technFact_PRME) in policy/equations/prmcut.py. During the scenario's steps the premium response
  (premium_response.py) cuts with the last solution's technology shares (the model crop's split x_T1 = X/2 + z on its
  CAPRI activities, CAPRI's v_actLevl.L) and moves the mix columns' premium term (prem_diff_share) by the premium of
  T1 less T2 at the step over the baseline's (premium_mix_factor_regional; the income report and the EAA take it).
  Active with supply.premium_response "capri" and supply.crop_technologies (the defaults). Probe (Green Deal at
  CAPRI's prices, the eight Swedish units, tools/check/check_supply_gd.py; the knowledge base's
  plans/k140/K140_SWEDEN_TECHN_SHARES_2026-12-03.md): the model's split moves to T2 (the cereals' T1 share 0.2 to 0.3
  at step 10), and DPRD_SeExte's PRME is within 1.25% (median; max 5.1%) of CAPRI's Green Deal over 131 records,
  against 3.7% (max 6.7%) at the shares 1/2; DPRD_SeVall 1.25% against 13.5%. SE010000's SeExte: base 36.25, Green
  Deal 33.98 EUR per ha (36.37 at 1/2); CAPRI 36.71 -> 35.08. The base gap stays (the model's baseline at its
  baseline split, CAPRI's reference at its solution's shares: median 0.32%, max 1.6%). The same run without the
  mechanism (the premium response without the technology factors; converged in 16 iterations too): the baseline
  identical; the Green Deal's crop levels move by 0.09% (median; at most 7.9%, SE090000's grain maize), and the
  Swedish crops end slightly farther from CAPRI's Green Deal levels with it (153 crops: 52 closer, 76 farther; the sum
  of absolute differences 125.0 against 115.4 thousand ha): with it fallow and set-aside rise a little more (53.6
  against 52.7 thousand ha; CAPRI 51.0), rape more (253.2 against 251.6; CAPRI 235.1) and other arable crops fall more
  (958.3 against 964.9; CAPRI 987.6). The mechanism is CAPRI's, so it stays (CAPRI's results check, they do not
  steer). A likely reason, not checked: the model's split moves further to T2 than CAPRI's (its SeExte cut is 1.4
  times CAPRI's change; CAPRI's technology levels are not in its results).
- **Praha (CZ010000), traced further 28 November 2026:** CAPRI's reference keeps Praha's own AE1 ceiling (CEILVAL
  1.881 million EUR, sim_ini's 2014-2020 value), cut 1 (CEILACV 0.353), and pays the Czech rate (49.889 EUR, CZ000000's
  PGGRCU in sim_ini): Praha's own rate is absent at the year's policy.gms, so the member state's is broken down to it
  (policy.gms l. 180-275). That is what rd_logic.gms gives when Praha's eligible levels are 0 at its call (the scaling
  p_scaleRdPpePay stays 0, l. 309-319, and the rates become 0, the ceiling kept). In CAPMOD the chain runs from the
  policy file (CAP_2014_2020.gms l. 38, pol_input/mtr_RD.gms l. 42, define_second_pillar_baseline.gms) after
  load_sim_ini_gdx.gms, and sim_ini's DATA "Y" holds Praha's levels (SWHE 2.93 kha); Praha is solved in the
  reference (p_INFES). Why its levels are 0 at the call is not found.
- 16 records just above 1e-4 (BG030000's AE6: 4.2292 against 4.2296).

- **Effect:** since 13 November 2026 ( tools/build/build_price_trajectory_2030.py: the 2030 premiums from
  the ports in place of CAPRI's reference rows) these points are in the model's 2030 premiums: Praha's crop premiums
  2 to 18 times CAPRI's (11.7 of Czechia's 3,893 thousand ha), Ile-de-France's about 3% above (until 28 November
  2026), Sweden's fallow 4-9% above; elsewhere the ported premiums are CAPRI's within 1% (crops) and 1.5% (the livestock ratios)
- **In 9t:** –
- **Status:** open: Praha; Sweden's base gap (CAPRI's reference shares are its solution's, not in the data). The
  technology shares in the scenario's cut ported 3 December 2026. Ile-de-France fixed 28 November 2026. Praha asked of Bonn (28 November 2026, with K142's three points): what DATA
  holds for CZ010000 when define_second_pillar_baseline.gms runs rd_logic.gms in CAPRI's 2030 chain.

<a id="k142"></a>
### K142: The BPS key: three points left in the MTR port (found 13 November 2026)

capri_mod/policy/mtr.py ports CAPRI's 2004-2013 regime as CAP_2014_2020.gms evaluates it for the BPS key
(mtr_until2013.gms executed on sim_ini_21730's time series, calc_mtr_top.gms, calc_mtr.gms, the policyIUV pass). With
it the BPS rates of 2030 (bps.py) are CAPRI's reference at every unit of Belgium, Greece, Spain, Italy, Portugal and
Ireland (within 3e-5), and of the flat-rate member states (2e-8). Three points are open:

1. Croatia: no unit has MTR payments in the port (no declaration of an MTR scheme; DPMTR's 40 million EUR of 2013 has
   no payments to scale), so implement_bps.gms would give it no BPS ceiling; CAPRI's reference has one. Where CAPRI's
   key for Croatia comes from was not found. bps.py takes the entitlements as the key of a member state none of whose
   units has one (a uniform IUV): for Croatia, one unit, CAPRI's rate whatever the key (exact). A departure where it
   acts, flagged.
2. NA: agenda.gms l. 1225 writes the sheep premium of 2002 as NA in every EU region ("treated as a missing value",
   policy.gms l. 25), and sim_ini_21730 holds those records. Reading them as GAMS records (def_policy.gms carries NA
   to 2030; policy.gms drops it; the member states take EU015000's 16.8 EUR) puts Spain, Italy, Portugal and Greece
   1-5% off CAPRI's reference, correlated with the units' sheep payments; taking them as absent (each member state's
   last rate before them: 26.98 EUR in Spain, 26 in France and Italy, 23 in Portugal, 20 in Greece) gives the
   reference exactly. The port takes them as absent; how CAPRI's run loses them is not traced. CAPRI's results used
   to choose between two readings of its data, not to fit a value.
3. France: the mainland units within 0.6% of the reference, Corsica (FR830000, its own BPS region, so its rate is its
   key share of the French ceiling) 5% low: its key short by about 1 million EUR of 19.6. Not found: the coupling
   degree of 2030 is nil in CAPRI's chain (the loop stops at %endofMTR%; with 2020's degrees all member states move
   further off), the modification factors do not change a unit's total, the 2030 cut of DPFRMS improves the match.

- **Effect:** the BPS rates of Croatia (CAPRI's), of France's units (Corsica 5% low, the others within 0.6%)
- **In 9t:** -
- **Status:** open; the three points asked of Bonn (28 November 2026, with K140's Praha)

<a id="k141"></a>
### K141: CAPRI bug: CAPRI's BPS convergence takes the leftover overshoot off in the wrong unit (found 13 November 2026)

implement_bps.gms l. 309 recomputes the BPS region's overshoot after the 30% rule (million EUR: entitlements in 1000
ha x EUR/ha / 1000) and takes it off the units below target as p_bps_envelopeOvershoot / sum of their entitlements,
1000 ha: an EUR/ha change 1000 times too small. Where the 30% rule binds (BL, EL, France's rbps2, IT, PT, SI) the
envelope stays overshot by what the rule kept; the year's prmcut then cuts every unit's BPS to the member state's
ceiling by the same factor, so the total is right but the low units keep a larger share than the rule intends.
capri_mod/policy/bps.py keeps CAPRI's arithmetic (CAPRI's 2030 reference is computed with it); a test
(test_bps.py) fixes it.

- **Effect:** the BPS distribution within those member states' BPS regions, as in CAPRI
- **In 9t:** -
- **Status:** closed (13 November 2026): a CAPRI bug, kept as CAPRI computes it by the project lead's decision ("keep
  capri but sign it as capri bug"); correcting it (x 1000) would be a departure, not offered as a setting

<a id="k143"></a>
### K143: A regional premium factor on animals compounded at every solve (found and fixed 13 November 2026)

The supply model applies premium_factor_regional {region: {activity: factor}} for a solve: crops on cap_premium,
animals on livestock_premium_coef. The solve restores what it changed in its data (RegionalSupplyModel._solve_once,
_RESTORABLE) but not livestock_premium_coef, so an animal's premium was multiplied by its factor again at every later
solve of the same regional model. Found with the premium module's response (capri_mod/policy/premium_response.py): factors of
1.5-1.7 on Denmark's and Italy's pigs, poultry and calves (a livestock-unit scheme's fixed budget over fewer heads)
grew geometrically and the mini-EU Farm-to-Fork run diverged (step changes above 100% at step 20). Fixed:
livestock_premium_coef restored with the others; test_capri.py::test_regional_premium_factors_do_not_compound (fails
without the fix)

- **Effect:** every run with an animal premium factor different from 1 before 13 November 2026: the premium response's
  first runs (13 November, not kept), tools/run/run_vcs_2030.py's coupled-support experiment (the animals' coupled
  support removed by a factor below 1, compounded towards 0 over the outer iterations: the animals' response was
  overstated; "test done: MAD 1.23 points" in COUPLING_SPRINTS, redone 19 November 2026: K48), and scenarios with Pillar II budget
  changes (none of the shipped scenarios has them). Farm-to-Fork and Green Deal runs without the premium response
  had no factor and are not affected
- **In 9t:** -
- **Status:** fixed

<a id="k144"></a>
### K144: CAPRI bug: Norway's output payments pay nothing in the simulation year (found 13 November 2026)

policy/norw_pol.gms declares Norway's price support per t of output (DPNOR6, amber box, and DPNOR7, blue box; APPTYPE
noPriceSup). policy.gms pays it per activity unit as the yield x 0.001 x the rate, with the yields of
p_dataCopy(rsNorw, pppact, o, %1), which l. 97 copies from DATA(rsNorw, pppact, o, %1): the year's own column
("2030"), while CAPMOD's DATA holds the simulation year at "Y" (l. 92-94 copy the EU's yields from "Y"). So the
weight is 0 and the output payments are not in the premiums: CAPRI's 2030 reference PRME of every Norwegian unit and
production activity equals the direct payments (DPNOR1-DPNOR5) alone (capri_mod/policy/norway.py, test_norway.py: 108
cells exact). With the yields at "Y" Norway's dairy cows would get about 40% more (NO020000: 1,798-2,032 against
1,277 EUR per head), bulls 2.5-3.3 times as much, fattening pigs 3.8 times.

- **Effect:** Norway's premiums per activity in the simulation year, as in CAPRI
- **In 9t:** -
- **Status:** closed (13 November 2026): a CAPRI bug, kept as CAPRI computes it by the project lead's decision ("for
  the moment keep capri and sign the fact, like you did with k141"); reading the yields at "Y" would be a departure,
  not offered as a setting

<a id="k145"></a>
### K145: The 2030 premium of wine was left at 2017 (found and fixed 13 November 2026)

tools/build/build_price_trajectory_2030.py writes the 2030 premiums per model region from CAPRI's 2030 PRME by
activity; the model's crops that carry another CAPRI code took it from a map that held only CORN -> MAIZ. The model's
wine activity (WINE, CAPRI's TWIN) therefore had no 2030 value in capri_cap_premium_2030.csv, and
capri_mod/projection/prices.py, which keeps the 2017 premium where 2030 has none, left the 2017 premium in the 2030
baseline at the 155 model regions where CAPRI's 2030 reference has one (Anatoliki Makedonia, EL110000: 637.7 EUR/ha kept against CAPRI's 2030 536.4,
419.95 in 2017 money). The map is now read from codes/model_activities.csv (the crops with a single CAPRI code:
CORN -> MAIZ, WINE -> TWIN).

- **Effect:** the 2030 wine premium falls to CAPRI's (in 2017 money); wine's 2030 levels and the regions' premium
  totals move with it
- **In 9t:** -
- **Status:** fixed (13 November 2026)

<a id="k146"></a>
### K146: Switzerland's supply terms without its support per tonne (found and fixed 13 November 2026)

CAPRI's producer price is the market price times the producer price margin plus the support per tonne (PPri_,
arm/market_model.gms l. 3046-3060: PSEi + PSEd + AREP x (1 - DECP), fixed in a simulation), so a market price change
moves the producer price by (PPRI0 - support) x (ratio - 1), not PPRI0 x (ratio - 1). CAPRI's 2030 market data
(data_market_1730defaulta.csv, Data_CAL) carry support only for Switzerland: PSEd on 25 items (soya 234 EUR/t of a
516 producer price, pulses 160 of 614, sugar 113 of 573, beef 1,056 of 9,822; land 1,116 EUR/ha).
tools/build/build_noneu_market_supply_nq.py stated that none of the non-EU regions had any and wrote every term as
h x PPRI0 / INPE, so Switzerland's supply terms in 22 product prices (528 terms) were too large by PPRI0 /
(PPRI0 - PSEd): soya x1.83, pulses x1.35, sugar x1.25, sunflower and rape x1.17, beef x1.12, sheep and goat meat
x1.11, cereals x1.05-1.11. The rents (rent = producer price + PSEd: the change form drops it), raw milk (the dairy
block's own price; "for MILK there is no PPRI_ equ", l. 1094) and FEDE were right. Found in the equation inventory's
refresh of 13 November 2026 (docs/dev/MARKET_EQUATIONS_INVENTORY.md). The builder now writes support_y and h_ratio = h x (PPRI0 - support) /
INPE; CAPRI's p_elasSupp is still reproduced at the producer price (1.35e-14).

- **Effect:** Switzerland's market supply responds less to its product prices, as in CAPRI
- **In 9t:** -
- **Status:** fixed (13 November 2026); test_market_layers.py
  test_switzerlands_supply_terms_take_its_support_per_tonne_off_the_producer_price


<a id="k147"></a>
### K147: The market solve's convergence test does not control the raw milk lag of the non-EU land and FEDE blocks (found 14 November 2026)

Each evaluation of the bilateral market solve (bilateral_solve.py `_bilateral_eval`) solves the non-EU land markets
and the feed energy balances (FeedBal_) with each region's raw milk price of the PREVIOUS evaluation: the dairy blocks
are solved later, inside the supply response (docs/dev/MARKET_EQUATIONS_INVENTORY.md, the default solve's lags). The solve
stops when the balances of the evaluation are below market.tol; the lag is not part of that test. On the market solved
at CAPRI's base supply rows (capri_mod/tests/test_supply_system_ad.py): 9.0e-8 at the solve's own last evaluation,
1.3e-7 evaluated again at the same prices, 1.4e-7 a third time. At the captured solves of a mini-EU Farm-to-Fork the
lag is spent (the rents move by at most 5.4e-7 EUR/ha, FEDE by 5.3e-10: tools/check/market_system_land_fede_residuals.py).

- **Effect:** the balances of a solve can be up to about 1.4 x market.tol instead of below it; no indicator moves
- **In 9t:** -
- **Status:** open, accepted (the project lead, 14 November 2026: left in the default solve, which the whole-market system replaces; that
  system has no lag, docs/dev/MARKET_SYSTEM.md). The fallback if the whole-market system is delayed: the land and FEDE blocks once more
  after the dairy blocks, or the milk price change in the convergence test.
- **Measured again 5 December 2026 with the whole-market system** (the project lead: "we have it"; scratchpad
  k231/k147_k231_chain.py, the balances' largest scaled residual |bal| / max(S0 + D0, 1) as the test above, at the
  solve's own state and evaluated again twice at the same prices): the fixed point at CAPRI's base supply rows 5.17e-8,
  5.28e-8, 5.30e-8; at wheat +5% 2.62e-9 three times. So the lag is now 1.3e-9 at the base, below market.tol (the
  9.0e-8 -> 1.4e-7 of 14 November is not reproduced: the fixes since, K148's rounds and K165's raw milk in the dairy
  blocks among them, took most of it). The market system (market_chain.py: Newton from the fixed point's equilibrium,
  converged in 1 step at a scaled residual of 1.9e-12, then apply(), which settles the evaluation's lagged state): the
  same three evaluations 1.25e-7 three times at the base and 6.58e-9 at wheat +5%, so no lag, the prices within 1.4e-7
  (log) of the fixed point's. Found on the way: at the base the chain's solution evaluated through the fixed point's
  path is 1.25e-7, above the fixed point's own 5.2e-8 and above market.tol, so a solve with market.solver "chain" goes on
  with the fixed point from it (apply() carries the prices and the quotas' sigmas; the young-animal prices, the dairy
  blocks' unknowns, FEDE and the rents are solved again by the evaluation at their own tolerances); not traced further.

<a id="k148"></a>
### K148: The young-animal / raw milk rounds stopped at 4 (found and fixed 14 November 2026)

CAPRI solves the young-animal markets (yaniMarket_) and the member states' raw milk (DairyNQ_ with ProdNQ_ MILK) in
one system. The default solve clears them in alternating rounds inside each evaluation
(`SupplyMixin._milk_and_yani_clear_all`): the young animals at the previous round's milk prices, then the dairy
blocks at the new young-animal prices; it stopped when the milk prices changed by less than 1e-10 or after 4 rounds.
At the captured solves of a mini-EU Farm-to-Fork the young-animal markets kept up to 8.0e-7 of net supply at the first
scenario solve (1.7e-9 at the last; tools/check/market_system_supply_residuals.py). Now market.yani_milk_rounds (50) and
market.yani_milk_tol (1e-10), with a message when the rounds stop first. On the mini-EU Farm-to-Fork with 50 rounds:
7 iterations as before, every indicator of compare_runs.py the same to the first decimal.

- **Effect:** the young-animal markets clear with the raw milk, as CAPRI's
- **In 9t:** -
- **Status:** fixed (14 November 2026; the project lead's decision); validated with the full pair (CHANGELOG)

<a id="k149"></a>
### K149: Norway's raw milk row and its young-animal prices (found and fixed 14 November 2026)

Norway's supply-model rows with its raw milk inside the market (supply_response, CAPRI simu_calibration_to_supply.gms
l. 423-427): the MILK row without its own milk price term (that term is in Norway's dairy block), every other row with
the milk price change. The default solve cleared Norway's young-animal market twice, without and with the milk price
change, and took the MILK row from the first clearing: two sets of young-animal prices in one evaluation, where CAPRI
has one. Now the young-animal market is cleared once, with the milk price change, and the MILK row takes those prices.
Found while writing the market system's supply side (capri_mod/market/supply_system_ad.py, which now has the same form).

- **Effect:** Norway's raw milk supply responds to the same young-animal prices as its other products
- **In 9t:** -
- **Status:** fixed (14 November 2026; the project lead's decision); validated with the full pair (CHANGELOG)

<a id="k150"></a>
### K150: The non-EU regions' raw milk at the market's base (found 14 November 2026)

Test A (tools/check/check_capri_market_dump.py, the market at CAPRI's calibration point against CAPRI's dump
chk_market_data_greendeal_greendeal_scenarios): the non-EU regions' raw milk production is above CAPRI's v_prodQuant
MILK: Turkey 20,173 kt against 13,145, Ukraine 9,289 against 6,583, South Korea 2,236 against 1,390, the Western Balkans
5,449 against 2,008 (CAPRI's six member regions summed). Raw milk is not a bilateral commodity, so its base production
outside the EU comes from CAPRI's FAO_agg balances (market/calibration.py: world_market_baseline.csv,
dairy_world_baseline.csv); CAPRI's market takes DATA(RM, "PROD", "MILK", "CAL") of its 2030 market data, the milk
delivered to the dairies (Turkey 13,145.48 = PRCM; cow and sheep and goat milk produced 26,859.78), which the model
already holds (capri_data/baselines/capri_greendeal_ref/1730/market/market_prod_grof_2030.csv).

- **Effect:** the non-EU regions' raw milk base and the pooled raw milk balance; prices, flows and Armington prices at
  the calibration point are within 1e-3 of CAPRI's (Test A), so the dairy blocks' own terms are not affected there
- **In 9t:** -
- **Status:** fixed 14 November 2026 (capri_mod/market/calibration.py): outside the EU, where a region has a dairy
  block, its raw milk base is CAPRI's delivery to the dairies (DATA(RM, "PROD", "MILK", "CAL"), the block's own Q0,
  dairy_world_processing.csv) as supply and use alike; Norway's stays its supply models'. Validated 15 November 2026 on the full Green Deal pair (run res_2_1730greendeal2030_gdk155: 17 iterations, every regional solve optimal; EU27 activity gap to CAPRI 3.5 points, 89% the same sign, member states 9.3 points; CHANGELOG, 15 November 2026)

<a id="k151"></a>
### K151: Cheese and casein processing at CAPRI's calibration point (found and resolved 14 November 2026)

Test A (tools/check/check_capri_market_dump.py) compared the market's equilibrium with CAPRI's dump: EU West cheese
production 8,470.8 kt against CAPRI's v_prodQuant 8,877.9 and use 7,369.8 against v_arm1Quant 7,776.9, both 407.1 kt
below, CAPRI's v_procQuant CHES there; EU East casein production 6.12 against 8.93 and use 23.8 against 26.6, 2.81 kt
below (its v_procQuant). Not a gap: the model processes the dairy products as CAPRI (ProcNQ_ and ProcFudge_ inside the
dairy blocks, market/dairy.py, audit M9) and reports each product's market supply net of that processing and its use
without it (demand.py: the dairy products' use has no processing part); CAPRI reports the dairies' gross output and the
processing as a use. CAPRI's values net of its processing equal the model's (8,877.9 - 407.1 = 8,470.8; 8.93 - 2.81 =
6.12). The comparison tool now nets CAPRI's processing out for the dairy products. Casein's Armington price in EU East
(7,019 against 7,176, 2.2%) is not explained by this and stays to be looked at.

- **Effect:** none on the model
- **In 9t:** -
- **Status:** resolved: not a gap (14 November 2026)

<a id="k152"></a>
### K152: The ammonia options of the animals were choices under an N incentive; CAPRI holds them at IniShare (found 14 November 2026)

In the project lead's CAPRI Green Deal runs (res_greendeal_lnds8_org18_pest20_mine13crp_surp30_diet00_oth00_21730 and
the reference) every ammonia option of the animals (ManStorCon, AmmAppLE/HE, the storage covers, LowEmHous, air
purification, acidification, cooling) has v_Miti.lo = .up = .l = IniShare; in res_greendeal_refpol_endotech_all_max_21730
they are free. The cause is in CAPRI's code: capmod/set_global_variables.gms l. 229 sets ghgTechAmmEndog to 0 and capmod
includes it (capmod.gms l. 98) before the policy file (l. 701); refpol_endotech_all_sup.gms, which greendeal_scenarios.gms
includes, sets it to 1 only "if not SETGLOBAL" (l. 97), so it stays 0, and supply/set_miti_bounds.gms l. 209-211 fixes
the options at IniShare. Only the _ini and _max calibration files set it to 1 unconditionally. The model had them as
choices whenever the solve had an N incentive (N-surplus row, mineral cap, emission tax; K63's rule otherwise): EU
low-emission spreading 41.5% -> 85.9% in the Green Deal against CAPRI's 42.6%, NH3 -31% against -12.8%.

- **Effect:** the Green Deal's ammonia and the manure N reaching the crops; every scenario with an N incentive
- **In 9t:** -
- **Status:** fixed 14 November 2026: CAPRI's switch as an endogenous-technology setting, endotech.ghgTechAmmEndog,
  default 0 (CAPRI's effective value; the options at their initial shares in every solve; capri_mod/supply/abatement.py
  _amm_incentive); 1 gives CAPRI's _ini/_max behaviour and is the setting of the JRC121368 reference, whose report
  shows the options adopted (Table 17; capri-mod follows the report there, docs/MITIGATION_IN_SUPPLY.md; a scenario's value reached the regional models only from 21 November 2026, K192). The model's initial shares equal CAPRI's IniShare of the Green Deal run in 98.5% of the
  option cells. Validated 15 November 2026 on the full Green Deal pair (run res_2_1730greendeal2030_gdk155: 17 iterations, every regional solve optimal; EU27 activity gap to CAPRI 3.5 points, 89% the same sign, member states 9.3 points; CHANGELOG, 15 November 2026)

<a id="k153"></a>
### K153: NUTNED_'s mineral N efficiency was fixed at the base (found 14 November 2026)

CAPRI's NUTNED_ (supply_model.gms l. 1143) multiplies the mineral N distributed by (1 - v_emiLoss(NETF, N, GasRunTot)),
a variable: GASTOTNETF_, RUNTOTNETF_ and GASRUNTOTNETF_ (l. 3335-3394) cut the NH3, NOx and N2O losses and the surface
runoff of mineral N with the fertiliser options' shares (othImpact NH3SYN, NOXSYN, N2OSYN, NO3SRUN = 1 - (1 - lit)(1 +
NMIN), ghgMiti.gms l. 552-563) and winter cover; the residues' availability carries (1 - v_emiLoss(NETF, N2O, GasTot))
(l. 1196, 1211). The model kept the base efficiency. In CAPRI's Green Deal run BG02's mineral N loss falls from 0.1789
to 0.1583 (the inhibitor on 37% of the mineral N); with the Green Deal's mineral caps by crop (13%) and the residue
limits, maize and wheat meet their need with a margin of a few kg N per ha, which this decides: the model's BG02
traced problem had maize 16 and wheat 109 thousand ha (CAPRI 124 and 225), a NUTNED_ dual of 835 EUR per kg N on maize.

- **Effect:** the Green Deal's crop mix wherever the per-crop caps bind (K129: BG02, RO05, and in the full run BG01)
- **In 9t:** -
- **Status:** fixed 14 November 2026: capri_mod/supply/capri_regional_nlp.py _netf_eff writes CAPRI's three equations
  with the options' shares and winter cover, as the base efficiencies plus the change from the base point (the base
  stays CAPRI's reported one exactly); data: n_cascade_region.csv and fert_side_effects.csv (NOXSYN added from the
  full LitRevFertTech dump). The inner model's first-order conditions keep the base loss, as CAPRI's p_emiLoss
  (l. 1629-1633); the residues' factor there is taken as CAPRI writes it, with the mineral N's total loss. BG02's traced
  problem recalibrated with it: wheat 211, maize 124, sunflower 159, fallow 62 thousand ha, the inhibitor on 25% and
  precision farming on 13.6% of the mineral N (CAPRI 225, 124, 169, 62; 37% and 13.5%). RO05 improves less (wheat 20 ->
  52 against CAPRI's 174; K154). Validated 15 November 2026 on the full Green Deal pair (run res_2_1730greendeal2030_gdk155: 17 iterations, every regional solve optimal; EU27 activity gap to CAPRI 3.5 points, 89% the same sign, member states 9.3 points; CHANGELOG, 15 November 2026)

<a id="k154"></a>
### K154: The 2030 base mineral N per crop was CAPRI's 2017 NMIN (found 14 November 2026)

The environmental accounts' and the supply models' base mineral N per ha (_base_mineral_rate; the fertilisation
block's base purchases M0 and so its need multiplier) read CAPRI's 2017 NMIN (2017/supply/nutrients_regional.csv) on
the 2030 levels, while the other N coefficients of the accounts are CAPRI's 2030 reference (capri_crop_n_coefs_2030).
Against CAPRI's 2030 reference purchases: Romania 386 kt against 570 (-32%), Albania -37%, France 2,195 against 1,770
(+24%), Czechia +25%, Germany +18%; RO05 61 against 79 kt, so its crops' need was scaled down by 13.5% and its Green
Deal caps by crop sat below CAPRI's (wheat 123.5 against 143.5 kg N per ha).

- **Effect:** the base mineral N, its emissions and the N balance by member state; the Green Deal's caps by crop
- **In 9t:** -
- **Status:** fixed 14 November 2026: environment.base_mineral_n, default "capri2030": CAPRI's 2030 reference flow of
  mineral N per crop (fertDist_mine, npk_crop_coefs_2030.csv), which sums to CAPRI's purchases by region; "capri2017"
  kept the 2017 NMIN (the setting retired on 23 November 2026, the 2030 reference the only form). Validated 15 November 2026 on the full Green Deal pair (run res_2_1730greendeal2030_gdk155: 17 iterations, every regional solve optimal; EU27 activity gap to CAPRI 3.5 points, 89% the same sign, member states 9.3 points; CHANGELOG, 15 November 2026)

<a id="k155"></a>
### K155: The technology mix columns could not move to the low-yield technology (found 15 November 2026)

A crop with both of CAPRI's technologies has one column z in the regional model, x_T1 = X/2 + z and x_T2 = X/2 - z,
bounded by two rows, -X/2 <= z <= X/2 (techn_mix.py, docs/dev/CROP_TECHNOLOGY_MIX_COLUMNS.md, K124). CapriRegionalNLP
gives every column a lower bound 0 unless a single-entry row sets another, and z's rows have two entries, so z could
not go below 0: since 8 November 2026 every scenario could move land to the high-yield technology T1 but not to T2.
T2 is the Green Deal's main lever on the crops' N need in CAPRI: in Castilla-La Mancha (ES42) CAPRI's NUTNED_ need per
ha falls 42% for grass, 25% for other fodder on arable, 23% for rape and 11% for maize, the model's by under 1%. Found
through ES42 in the Green Deal pair of 14 November: barley -51%, sunflower and pulses -90% (their 0.1 x base floor),
rape +446% against CAPRI's -1%, +15%, +24% and -46%. There a 2 ha group (fodder root crops) met its N need under the
Green Deal's caps only by raising the region's mineral N efficiency (the inhibitor on 65% of the region's mineral N),
once that efficiency was CAPRI's variable (K153); with T2 available it is not on that edge.

- **Effect:** every scenario since 8 November 2026: the crops' intensity response (yields, N need, inputs) one-sided;
  the Green Deal's N rows tighter than CAPRI's
- **In 9t:** -
- **Status:** fixed 15 November 2026: the mix columns' lower bound is minus infinity, their two rows bound them
  (capri_regional_nlp.py). ES42's recorded Green Deal problem (first loop's prices): barley 829, sunflower 195, pulses
  166, fallow 733 thousand ha against CAPRI's 845, 215, 200, 737 (before: 354, 19, 16, 727); the same optimum from the
  base point and from the recorded one. Test: test_techn_mix.py::test_mix_columns_move_to_the_low_yield_technology.
  Validated 15 November 2026 on the full Green Deal pair (run res_2_1730greendeal2030_gdk155: 17 iterations, every regional solve optimal; EU27 activity gap to CAPRI 3.5 points, 89% the same sign, member states 9.3 points; CHANGELOG, 15 November 2026)

<a id="k156"></a>
### K156: The forest and other land had none of CAPRI's bounds (found 15 November 2026)

CAPRI bounds its land types forest, other land and artificial land in every simulation (supply/prep_sim_luc.gms
l. 589-595): L0 - min(0.9 x L0, 0.35 x ARTO) <= L <= L0 + min(9 x L0, 0.35 x ARTO), ARTO the region's total area
(Corsica 0.98 and 0.75); with Trustee_land on and a landscape floor (DATA(FALL, FLOOR)) the forest has a floor of
0.99 x its base, artificial land 0.997 (l. 597-612: "usually only a 1% decline is considered plausible"). The model's
land market (land.py) had the land types as variables with CAPRI's quadratic costs, the total area conserved and the
grassland floor, but none of these bounds. In the Green Deal pair of 15 November 2026 (res_2_1730greendeal2030_gdk155)
the EU's forest fell 5.4 Mha (3.0%) against CAPRI's 1.1 Mha (0.6%); 114 regions fell below 0.99 x base, none of
CAPRI's 221; Attiki (EL30), Peloponnisos (EL43) and BL25 lost all of it, Weser-Ems (DE94) 40%. Most of the forest
went to other land (EU +3.0 Mha against CAPRI's -0.9 Mha). Through CAPRI's surplus target per hectare of current land
(e_SURTOTHa) farmland gained from forest loosens the target; whether this explains the run's livestock gap is what the
validation run shows. That gap: the surplus cuts were CAPRI's (-26 to -29% in both), but the crops' N export fell
less (Ireland IR01 -11% against CAPRI's -24%), and with it the herds (EU N excretion -9.2% against CAPRI's -12.1%)
and the move from intensive to extensive grassland (EU GRAI -37% against -55%). In IR01 the 150 thousand ha of rewetted histosol grassland came on top of the productive
grass (grassland land type +151, forest -50, other land -75 thousand ha) where CAPRI's came out of it (+13, -4, -25).

Found while checking the herd gap against the fertiliser options: their model-level shares are CAPRI's (PRECFARM
0.244 against 0.272, VRT_SRUC 0.153 against 0.130, the mineral inhibitor 0.356 against 0.311 over the EU's regions;
CAPRI's per-crop and per-UAAR shares are a reporting allocation of v_Miti, recovered by its scaling and, for the
inhibitor, a least-squares split of its mineral and manure parts, rms 0.007), so they do not explain it.

- **Effect:** every scenario with a landscape floor (Farm-to-Fork, Green Deal) since the land market's land types
  became variables; the general bounds bind only for large conversions
- **In 9t:** -
- **Status:** fixed 15 November 2026: land.py _land_type_bounds, rows forest_lo, forest_up, other_land_lo,
  other_land_up and, under the landscape floor, forest_floor (a scenario row, kept out of the calibration as the
  floor's); parameters LUC_* in model_parameters.csv; ARTO from luc_2030.csv; ARTIF was then not a column of the model's
  land market (held at its base; a column with CAPRI's bounds since 20 November 2026, K189). Test: test_capri.py::test_forest_and_other_land_keep_capris_bounds.
- **Validation** (full Green Deal pair with K157, res_2_1730greendeal2030_gdk157, converged in 18 iterations, no
  non-optimal regional solve): EU forest -0.4% (CAPRI -0.6%; before -3.1%), no region below 0.99 x base (min 0.990);
  other land -1.0% (CAPRI -2.4%; before +7.8%). The livestock gap narrowed only a little (EU N excretion -9.9%
  against CAPRI's -12.1%; before -9.2%; GRAI -39.7% against -54.8%, before -37.0%), so the forest loss was not its
  main cause.

<a id="k157"></a>
### K157: The permanent-grassland rule left out the idled histosol grassland (found 15 November 2026)

CAPRI's greening rule permGrasGreening_ (supply/supply_model.gms l. 1902-1904) sums GRSACT, which is GRAE, GRAI,
IHISGR and FALLGR (sets.gms l. 2958), against the base GRAE + GRAI (policy/define_greening_limits.gms l. 139-140).
The idled histosol grassland therefore counts: in CAPRI's Green Deal run GRAE + GRAI + IHISGR equals the base
grass in every region (Denmark 171.6 + 47.4 = 219.0, Weser-Ems 194.6 + 93.2 = 287.8, Ireland's IR01 1611.1 + 152.3
= 1763.4). The model's rule (policy._cap_rules_spec) counted GRAE and GRAI alone, so in the Green Deal pair of 15
November 2026 the productive grass stayed at its base in every region and the idled area took new land: IR01's
grassland land type +151 thousand ha from other land and arable land (with K156's bounds: arable -67, other land -79,
against CAPRI's +18 and -25). Grass output, fodder and the herds did not fall as CAPRI's.

- **Effect:** every scenario in which histosol grassland is idled (Green Deal; Farm-to-Fork; the emission tax)
- **In 9t:** -
- **Status:** fixed 15 November 2026: the grass histosol column (abatement._histosol_columns) enters the rule's row
  with GRAE and GRAI; FALLGR has no column in the model (no level in CAPRI's 2030 reference and Green Deal runs).
  Test: test_capri.py::test_permanent_grassland_rule_counts_the_idled_histosol_grassland.
- **Farm-to-Fork, NL32 alone (the K57 test):** NL32 now meets the tiered N target in CAPRI's form; before, IPOPT found
  no point there and JRC121368's relaxed target (K57) was taken. It idles all of its histosol grassland, 30.8 thousand
  ha, CAPRI's bound (48.6% of its 63.4 thousand ha of grassland; maxshare 1), and 4.5 of histosol cropland; GRAE + GRAI
  63.4 -> 32.6 thousand ha (before 63.4, unchanged), dairy cows 94.2 -> 23.6 thousand (before 71.3). With K156 alone
  (K157 reverted) NL32 still takes the relaxation, so K157 is the cause. None of the other uncapped Dutch regions (NL11,
  NL12, NL13, NL23, NL33, NL34) needs the relaxation alone, nor NL41 or NL22 taken off the capped list. The relaxation
  path (K57) stays for a region whose target fails in a full run but has no test case left. Not checked against
  CAPRI: we hold no Farm-to-Fork result of CAPRI for NL32. Test (renamed from
  test_nlp_form_takes_jrc121368_relaxation_where_the_tiered_n_target_fails):
  test_capri.py::test_nl32_meets_the_tiered_n_target_in_capris_form_by_idling_its_histosol_grassland.
- **Validation** (the same full pair as K156): GRAE + GRAI now fall where histosol grassland is idled, as in CAPRI (by less in some regions): IR01 1598.8
  thousand ha (CAPRI 1611.0; before 1750.5), Denmark 171.6 (171.6), Weser-Ems DE94 236.7 (194.6); IR01's grassland
  land type 1750.5 (CAPRI 1763.4; before 1901.3). EU grassland land type +0.1% (CAPRI +1.2%; before +1.6%): CAPRI's
  gain is mostly Ireland's IR02 (+469 thousand ha, its arable land 632 -> 238 thousand ha, other fodder on arable land
  OFAR -69%), which the model does not reproduce (arable land unchanged, OFAR -12%); closed by K158 (the idled area on the current land); the GRAI/GRAE shift stays open.

<a id="k158"></a>
### K158: The idled histosol area was bounded by the base land, not the current land (found 15 November 2026)

CAPRI's idleHisto_ (supply/supply_model.gms l. 2284-2295) sets the idled area to v_Miti x the histosol share x the
current land of the class: v_actLevl(GRSLND) x v_landshare(GRAS), the productive grassland, for iHisGr, and
v_actLevl(CROP) (CROP = ARAB = ARAC + FRUN in CAPRI's results) for iHisCr, with v_Miti <= MaxShare
(set_miti_bounds.gms). The model bounded F by MaxShare x share x the base area. In CAPRI's Green Deal run Ireland's IR02
idles 143.6 thousand ha of histosol grassland, which is its share 0.0608 x its scenario grassland 2,361.5: under the
landscape floor (dual about 35,000 EUR/ha on set-aside in CAPRI's dual report, D_PMPL and D_PROV of SETA) each
hectare turned to grassland brings 0.06 ha of idled histosol for the floor. CAPRI's IR02 turns arable land into
grassland (arable 632 -> 238, grassland 1,892 -> 2,362 thousand ha; its land rents: arable 379 -> 807, grass 474 -> 62
EUR/ha); the model's IR02 kept its arable land, met the floor with set-aside (VSET 71.3 against CAPRI's 43.3) at a
floor dual of 47,786 EUR/ha.

- **Effect:** Green Deal (the landscape floor), Farm-to-Fork; any scenario that idles histosols where land types move
- **In 9t:** -
- **Status:** fixed 15 November 2026: with the land market the bound is the row F - MaxShare x share x L <= 0 on the
  land types' columns (GRAS for grass, ARAC + FRUN for crops; supply_module.HISTOSOL_LAND); without it, the base area as
  before. REGISTERED: the curvature 0.5 pmpParSqr F^2 / H keeps the base area H (CAPRI's cost is on the share v_Miti
  of the current area). Test: test_capri.py::test_idled_histosol_area_is_bounded_by_the_current_land.
- **Validation** (full Green Deal pair res_2_1730greendeal2030_gdk158; 18 iterations, 4,751 s, no non-optimal regional
  solve): IR02 now follows CAPRI's land change: arable land 233.1 thousand ha (CAPRI 237.7; before 647.6), grassland
  2,344.9 (2,361.5; before 1,892.4), OFAR 107.0 (108.9; 308.6), soft wheat 4.3 (4.3; 45.1), barley 11.5 (11.5; 106.7),
  GRAE 1,570.8 (1,618.6), GRAI 631.6 (599.3), VSET 43.8 (43.3); floor dual 28,034 EUR/ha, land rents arable 722
  (CAPRI 807) and grass 92 (62). EU grassland land type +1.1% (CAPRI +1.2%; before +0.1%); EU idled histosols 1,789
  thousand ha (CAPRI 1,819; before 1,757). EU activity gap 3.4 points (3.3 before, rounding: soft wheat -4.6% against
  CAPRI's -1.9%, pulses -12.2% against -0.8%), OFAR -21.0% (CAPRI -28.9%; before -19.3%), GRAE +35.8% (+51.8%), GRAI
  -38.8% (-54.8%); price median ratio 0.83 (0.82). IR01 unchanged (no land-type move there in CAPRI either: grassland
  +0.7%); its GRAI gap (-30% against -56%) is the open herd/GRAI shift.
- **A point for the project lead (stated 15 November 2026):** CAPRI's form makes histosol area out of land-use change:
  a hectare turned from cropland into grassland takes the grassland's histosol share (IR02: 6.1%, cropland 0%), which can
  then be idled for the floor. A physical alternative would carry the histosol area with the land transitions. The
  model follows CAPRI; the alternative would be a stated departure, the project lead's decision.
- **Farm-to-Fork, DE11 + NL22 (the P accounts test):** NL22's solve ends at a non-optimal point (K159); the test
  now runs on DE11 and Weser-Ems DE94 (the project lead's decision, 15 November 2026).

<a id="k159"></a>
### K159: NL22's Farm-to-Fork solve fails in a two-region, one-iteration run since K158 (found 15 November 2026)

In test_p_accounts_from_the_nlp_solution (DE11 and NL22 alone, one market iteration, no market supply Hessian), NL22's
Farm-to-Fork solve with the landscape floor ends at IPOPT's last point (Infeasible_Problem_Detected, "converged to a
point of local infeasibility"), so the P accounts the test checks do not close (MINFER 0 against a purchase of 2.1 t).
With K157's code the solve is optimal; with K158's grassland bound alone (cropland on its base area) too: the trigger
is the cropland half of CAPRI's idleHisto_. NL22 is one of JRC121368's capped regions, with almost no base set-aside
(VSET 0.38, FALL 0.1 thousand ha), so the landscape floor is costly there and the cropland bound gives arable land a
histosol value under it. IPOPT's path goes to a corner (most activities at their 10% floors, other land at its K156
lower bound, arable land 100.6 -> 111.4 thousand ha), where the inner fertilisation model has no solution: the
K-manure flow on grain maize sits at CAPRI's lower bound 0.001 x its prior mode, where CAPRI's e_focFertDist (an
equality, supply_model.gms l. 1605-1641) cannot hold. Restarted from K157's solution (violation 0.016 in the
fertilisation rows) IPOPT ends locally infeasible too. Not shown: whether the problem has a feasible point at the K158
bound (K157's solution is not one, by 0.016). The model's fertilisation block is CAPRI's (same first-order conditions,
same bounds). The full Green Deal pair with K158 had no non-optimal solve; the full Farm-to-Fork run is still to do.
Separately, the calibration warning 'fertilisation block at base: P Infeasible' for NL22 (and DE94) comes from the
recalibration at the base under the scenario's rules when the histosol columns enter (supply/nlp.py, _late); it is
there with K157 too, and the calibration falls back as before.

- **Effect:** NL22 under Farm-to-Fork in small test runs; in a full run, unknown until the Farm-to-Fork run
- **In 9t:** -
- **Status:** open. Step 1 done (15 November 2026, the project lead's decision): the inner model's first-order condition
  with the flows' lower-bound multiplier (DEP-49, fertiliser.foc_lower_bound_complementarity; CAPRI's form inside the
  bounds, test_fertiliser_first_order_condition_with_the_bound_multiplier_is_capris_inside_the_bounds). With it NL22's
  first-order conditions hold at IPOPT's last point and its accounts close (P purchase 21.0 t = NUTNED_'s), but the
  solve still ends locally infeasible: at that activity point the K balance of the grain-maize group (NUTNED_ MAIZ, 0.07
  in scaled units) has no solution even for the fertilisation block solved alone (fert_at), so the remaining cause is
  the activity mix IPOPT's path reaches, not the condition's form. The P accounts test runs on DE11 and DE94.
  16 November 2026: always on, the complementarity rows kept IPOPT from a feasible point in ES41 alone under the
  Green Deal (Green Deal loops 1 and 4, 3000 iterations, constraint violation 12.6 on the rows of many N and K flows;
  with CAPRI's equality the same run converged in 20 iterations, no non-optimal solve; a smoothing of 1e-6 in place
  of 1e-12 did not help). DEP-49 is now the retry of a solve that fails with CAPRI's equality (the project lead's
  decision; fertiliser.foc_lower_bound_complementarity = "fallback"; test_the_complementarity_form_is_the_retry_of_a_failed_solve).
  Not reproduced at 58d7def (16 November 2026): DE11 + NL22, Farm-to-Fork, one market iteration, NL22's solve is
  optimal with CAPRI's equality (no retry, no relaxation, no last point kept). Which change since K158 removed the
  trigger is not bisected (the batch's K160 changes the fertilisation block's grassland need). Kept open until the
  full Farm-to-Fork run (plan step 7).

<a id="k160"></a>
### K160: The grassland need lacked CAPRI's split between intensive and extensive grassland (found 16 November 2026)

CAPRI's NUTNED_ (supply/supply_model.gms l. 1131-1135) multiplies each crop's need by SQRT(1 + p_technFact(Yield, A)
+ 0.2 $ GRAI - 0.2 $ GRAE), for every nutrient the crop has a need of: at the standard technology the intensive
grassland's need x SQRT(1.2) = 1.095, the extensive grassland's x SQRT(0.8) = 0.894. The model's need per ha
(npk_crop_coefs_2030.csv, tools/build/build_npk_balance_2030.py) is the crop's own NITF/PHOF/POTF, and the build's
check compares the groups' totals only (GRAE and GRAI are in one group, GRAS), so the split was missed;
capri_mod/fert/npk.py's need_yield_factor read the square root as the technology variants' only. Found tracing the
Green Deal's GRAI gap (EU -38.8% against CAPRI's -54.8%): in ES41 CAPRI's NUTNED_ multipliers per kg of NITF are
0.76 (GRAE) and 0.99 (GRAI) at the reference, 3.18 and 4.59 under the Green Deal, the model's the same for both.

- **Effect:** the N, P and K need of GRAE and GRAI in every region and scenario; the region's need multiplier
  recalibrates the total at the base
- **In 9t:** -
- **Status:** fixed 16 November 2026 (fert/npk.py grass_need_factor, parameter GRASS_NEED_YIELD_SHIFT 0.2; applied in
  the fertilisation block's need and the P accounts' NUTNED_). Test: test_capri.py::test_the_grassland_need_carries_capris_split.
  **Withdrawn 20 November 2026 (K190):** the data's need per ha (npk_crop_coefs_2030.csv, CAPRI's reported 2030 need per
  crop) already carries the split, so the factor applied it a second time; the factor and its parameter are removed and
  the test now checks that the data carry CAPRI's split.
  A first check (16 November 2026), ES41 alone under the Green Deal step, was run on the 2017 data without the
  2030 projection (a plain CAPRIModel; the projection runs only in the run scripts): its figures (GRAI -26.3%, the
  grass's value per ha 1.67 x CAPRI's D_O) are not the 2030 run's and are withdrawn; the 2030 run's base value of
  grass is 0.87 x CAPRI's 2030 UVAG (median over regions; K161). Full runs with the batch.

<a id="k161"></a>
### K161: The fodders' 2030 base value was not CAPRI's own regional unit value (found 16 November 2026)

The fodder balance's base dual (the value the PMP calibration makes optimal, supply_module: f = f - row x lambda0) was
the 2017 value of fodder_balance_2017.csv (the highest 2017 ration price of the region's animals,
tools/build/build_fodder_balance.py) times the member state's CAPRI 2030/2017 ratio (capri_mod/projection/prices.py).
CAPRI's 2030 baseline reports each region's unit value of the fed fodder, dataOut(R, '', 'UVAG', fodder, '2030'): the
dual of SUPBAL_ per t fed (EAAG = UVAG x FEDM; ES41 grass 14.41 x 9924 kt = MPRI 6.94 x PROD 20592 kt). The old
value against it, in 2017 money: median 0.87 (grass), 0.96 (silage maize), 0.89 (other fodder), 0.93 (fodder roots);
ES41 grass 9.70 against 11.28 EUR/t.

A first version (MPRI x YILD per ha over the model's fodder per ha) was not kept: it used the 2017 fodder per ha,
and where most of a crop is not fed it puts the crop's whole value on the fed tonnes (DE91's silage maize, 712 kt
produced and 0.03 kt fed: 77,560 EUR/t). With the projected fodder per ha it gives UVAG where all is fed.

- **Effect:** the fodder balances' base dual in every region with CAPRI's UVAG (761 of the 848 pairs the projection
  values; the rest keep the projected 2017 value). No effect on quantities: the balance is an equality and its base
  value enters the objective as f - A' lambda0, a constant (lambda0 x b) on the feasible set; ES41 alone under the
  Green Deal gives the same levels to the last digit with and without it (16 November 2026). So the fodder value is
  not a lever on the GRAI gap; it matters for the dual and the accounts that use it, and where a balance is not binding.
  Correction the same day: in the NLP form the base dual is set by the rations' fodder price (the feed calibration's
  expected dual), which the projection left at the 2017 value (ES41 grass 20.15 EUR/t; the dual at the 2030 base 20.8,
  1.8 x CAPRI's UVAG); fodder_value_2030 alone did not reach it, the regional calibration absorbed it. The rations now
  take the balance's projected value (projection/prices.py ration_fodder_price, feed/ration.py): ES41's grass dual
  at the 2030 base 11.9 (CAPRI 11.28), the quantities again identical to the last digit (a uniform change of the base
  value shifts the animals' and the crops' calibrated terms by the same amount, a constant on the equality balance)
- **In 9t:** -
- **Status:** fixed 16 November 2026 (the project lead's decision: CAPRI's 2030 value): tools/build/build_fodder_value_2030.py
  -> capri_data/baselines/capri_greendeal_ref/1730/feed/fodder_value_2030.csv, read by projection/prices.py.
  Validation with the batch's full Green Deal pair.

<a id="k162"></a>
### K162: The permanent crops' own residues were the group's total spread by area (found 16 November 2026)

CAPRI's NUTNED_ adds, for the permanent groups (PERM_NGRP: grassland, orchards, olives, vines), the own residues of
each crop: levl x DATA(R, crop, FOUT, "Y") x (techFact + 1) x v_nutAvailFactCres, with FOUT = MANN, MANP, MANK
(supply_model.gms, the PERM_NGRP term of NUTNED_; FOUT_T_N, global/fromimpact/sets.gms l. 2529). The model's own
residues per crop (npk_crop_coefs_2030.csv own_kg_ha, tools/build/build_npk_balance_2030.py) came from the dump's
perm_cres per crop, which is the group's total spread by area: GRAE and GRAI had the same value. ES41's grassland:
29.94 kg K/ha each, against CAPRI's MANK 18.03 (GRAE) and 41.85 (GRAI). Under the Green Deal, as the grassland moves to
GRAE, CAPRI's own residues fall with the mix (the group's 20.26 kg K/ha, = the crops' MANK level-weighted), the
model's stayed at 29.94: the group's K need net of its own residues went to about zero, both K flows of the grassland
to their lower bound (manure K 0.03 kg/ha against CAPRI's 11.2), and the K need's multiplier to -12.1, which rewarded
GRAI over GRAE by about 360 EUR/ha. Found through the exact first-order-condition decomposition of ES41's grassland.

- **Effect:** the permanent crops' own residues in every region (3,813 of 23,511 rows: GRAE, GRAI, APPL, CITR, OLIV,
  TABO, TAGR, WINE); the groups' totals at the base unchanged (the per-crop values add up to CAPRI's perm_cres to
  8e-15 in every region and nutrient)
- **In 9t:** -
- **Status:** fixed 16 November 2026 (the builder takes CAPRI's MANN/MANP/MANK per crop). Test:
  test_capri.py::test_the_permanent_crops_own_residues_are_capris_per_crop.
- **Effect (single-region Green Deal runs, ES41 and DE21 alone, so the market is the one-region market of K83 and not
  comparable one-to-one with a full-EU run; thousand ha, 2030 scenario level; CAPRI from
  res_2_1730greendeal_lnds8_..._oth00defaultA, for checking only):**

  | Region | Activity | Before K162 | With K162 | CAPRI |
  |---|---|---:|---:|---:|
  | ES41 | GRAE | 1,341.1 | 1,914.7 | 1,966.8 |
  | ES41 | GRAI | 819.6 | 246.1 | 203.3 |
  | DE21 | SWHE | 107.4 | 112.5 | 118.7 |
  | DE21 | OCER | 8.3 | 11.0 | 14.3 |
  | DE21 | PULS | 8.2 | 9.1 | 6.7 |
  | DE21 | RAPE | 24.3 | 24.3 | 29.3 |
  | DE21 | OFAR | 42.7 | 42.7 | 25.4 |

  In ES41 the K need's term on GRAI goes from -222.7 to -76.4 EUR/ha (GRAE +136.0 to +9.8). In DE21 the arable crops'
  K need terms change sign (SWHE -40.1 to +24.3 EUR/ha) as the grassland no longer takes the region's K. OFAR (the
  fodder balance's dual, -535 EUR/ha) and RAPE are not moved by this fix; open.
- **Full EU** (full_gd_k162, with K159-K161 and DEP-50's market chain since the K158 run, so not K162 alone): EU27 GRAI -48.1% (K158 run -38.8, CAPRI -54.8), GRAE +44.5 (+35.8, +51.8); activities' mean gap to CAPRI 2.5 points (3.4).

<a id="k164"></a>
### K164: The regions' manure trade: one change of net trade each way, not CAPRI's two directions (found 17 November 2026)

CAPRI's supply model trades manure with two columns per region and FOUT, exports and imports, each with its own cost
(supply_model.gms e_costMTrade; supply/define_manure_trade_costs.gms). FINALIZE calibrates the constant of a direction the
region trades to its trade and sets the other's to MAX(10, P - v) (exports) or MAX(10, v - P) (imports), P the pool
price at calibration (0.5 EUR per t), v the calibration dual: an importer starts to export once its manure value has
fallen past that constant, while its imports fall along their own curve, and an exporter's imports respond from the
calibration point on. With both directions open a region's net trade responds with slope 1 / (1/cs1 + 1/cb1), half
the slope of one direction where the slopes are equal. In CAPRI's Green Deal run Castilla-León (ES410000) imports
145.5 -> 117.5 kt N and exports 0 -> 18.4 at once (the first-order conditions hold with its constants: import v - P =
-4370.4 + 32.07 x 117.5 = -602 EUR per t, export P - v = 10 + 32.07 x 18.4 = 600).

The model's two columns were one change of net trade each way from zero at the same slope, so an importer's cut in
imports and its new exports were on one curve, without the opening cost; and the slope was 0.05 / (the model's manure /
100) in CAPRI's 2030 money (no deflator to the model's 2017 money; the model's manure, not CAPRI's GROF). Found from the
Green Deal herds of Spain and Poland, cut much more than CAPRI's at CAPRI's prices (claude/gd_supply_response_check.md):
under the N surplus cap the model moved about half to three quarters of CAPRI's manure between regions (K163 full EU:
ES410000 relief 24.7 kt N against CAPRI's 46.4), and the importing regions cut more herds instead. CAPRI's manure trade
check file of the reference (chk_manure_trade_1730userScens_ladder_0_ref.gdx, the project lead's installation) confirms
the constants: ES410000 sell constant 10, buy constant -4370.4, slopes 32.07.

- **In 9t:** -
- **Status:** fixed 17 November 2026 (supply.manure_trade_form "capri", the default; "net" the former form):
  tools/build/build_manure_pool_market.py adds CAPRI's gross trade at calibration, its slopes and the opening costs of
  the direction not traded, from the constants CAPRI stores in priFertDist (manure_pool_market_2030.csv base_export_kt,
  base_import_kt, sell_slope, buy_slope, open_export, open_import); the regional NLP's columns are the changes of gross
  exports and imports, each bounded below by minus that trade (supply/land.py ev.pool_lb), at CAPRI's slopes, the
  direction not traded carrying its opening cost, the constant of the direction traded from the model's own base
  calibration (CAPRI's FINALIZE); the pool market takes the same bounds (coupling/manure.py). Docs:
  docs/dev/MANURE_POOL_PORT.md. Test: test_capri.py::test_manure_trade_opens_at_capris_calibrated_constants (the opening
  costs are CAPRI's rule for all 750 region-nutrient rows), test_manure_p_and_k_have_markets_of_their_own (the columns'
  costs, slopes and bounds).
- **Measured** (the 33 Spanish and Polish units at CAPRI's Green Deal prices, the market's prices replaced by CAPRI's
  after each solve, young animals cleared between solves; "net" against "capri", same regions; CAPRI for checking):

  | | net | capri | CAPRI |
  |---|---:|---:|---:|
  | manure N moved between regions, sum of the changes of net exports (kt) | 184 | 260 | 282 |
  | mean gap to CAPRI per region (kt N) | 3.6 | 2.0 | |
  | herds' mean gap to CAPRI (points) | 4.9 | 3.8 | |
  | herds' same sign as CAPRI | 81% | 89% | |

  ES410000: net exports +26.3 -> +35.1 kt (imports -27.0, exports +8.1; CAPRI +46.4: -28.0 and +18.4); suckler cows
  -44.0 -> -35.5% (CAPRI -22.4), fattening pigs -16.8 -> -13.8 (-14.7), broilers -14.4 -> -11.3 (-11.8). PL120000:
  +15.7 -> +19.9 kt (CAPRI +21.0). Open: Cataluña (ES510000) moves the other way (+12.0 against CAPRI's -8.9 kt) and its
  herds fall less than CAPRI's (suckler cows +3.6 against -17.9%); ES410000's suckler cows stay 13 points below CAPRI's.

<a id="k165"></a>
### K165: Raw milk in a world pool that no longer priced any region (found 17 November 2026)

CAPRI does not trade raw milk: each market region's supply (ProdNQ_ MILK, or the supply models' delivery in RMSSUP)
meets its dairies' use in its own dairy block (arm/market_model.gms DairyNQ_ l. 1069, ProcMargM_ l. 1089,
FatsProtBal_ l. 1103), and m_globMarket has no world balance for it. capri-mod had cleared each region's raw milk in
its block since audit M11 (24 October 2026), at CAPRI's 2030 delivery outside the EU since K150, and every region's
raw milk price was overwritten by its block's; but the market still carried a pooled world ratio for raw milk with its
world balance, a non-EU use factor bounded to [0.2, 5] in the calibration (PROXY_AUDIT S185), the pooled branches of
the Newton-Krylov solve and of the whole-market system, and a reported world raw milk price (K17). Measured at 70b07ae
(mini-EU Farm-to-Fork): the factor was 1.0000000000000002 and its bounds were never hit. The pool's ratio still
reached one function: the EU market supply of other vegetable oils (OTHO), whose CAPRI ProdNQ_ has a raw milk term
(eu_market_supply_nq.csv, 24 member states, -0.002 to -6.1 kt per unit of the price ratio), took the region's column
of the price frame, i.e. the pool's ratio.

- **Effect:** the EU's OTHO supply (0.014% in the mini-EU Farm-to-Fork); otherwise none beyond the solver's tolerance
- **In 9t:** -
- **Status:** fixed 17 November 2026: the pool, its factor and guard, the pooled residual (supply_ad.
  pooled_residual_function) and the pooled branches removed (market/bilateral_solve.py, market_nk.py,
  market_system_ad.py, which now returns each region's raw milk supply less use, `milk_bal`, as a check); the demand
  factor `par.demand_cal` removed with them (1 for every other product), the run's calibration marked by
  `par.market_calibrated`; a product without bilateral trade other than raw milk now stops the calibration. OTHO's raw
  milk term per member state at its own dairy-block price (SupplyMixin._eu_market_supply_milk_terms,
  _ms_milk_ratio_now; the K83 units outside a subset run the same; supply_system_ad.py on the member states' raw milk
  unknowns). No world raw milk price is reported (definitions.NO_WORLD_PRICE; the project lead's decision, 17 November
  2026); the regions' raw milk prices stay in the results. Register DEP-5 and DEP-31 closed. Checked on the mini-EU
  Farm-to-Fork (before at 70b07ae, after with the change): 7 iterations each, raw milk supply equal to use in every
  region; EU prices within 1.7e-05 (baseline) and 2.4e-04 (scenario) relative, EU production within 2.3e-05 and
  2.3e-04, regional activities within 6.4e-05 in the baseline. In the scenario NL220000 takes another branch of its
  arable mix from the first scenario solve (grain maize -14% against -47% at that solve; at the end 3.2 against 0.4
  thousand ha, other cereals 1.0 against 1.8, broilers -0.6%), and HU220000 needed CAPRI's relaxed-duals retry in the
  after run; NL220000's supply model is unchanged, so this is its sensitivity to a 1e-05 change of the prices it saw
  (K129's kind), recorded there. Also 17 November 2026: the EU market supply of EU_MARKET_SUPPLY and the K83 units' supply are now computed
  after the EU dairy block within each market evaluation (SupplyMixin.supply_response), so their raw milk terms take
  the member states' prices of the same evaluation, as CAPRI's simultaneous market and the whole-market system
  (test_the_supply_system_equals_supply_response_at_its_block_solutions); no other step reads or writes those rows in
  between. test_norway_run_on_its_own_supply_models now expects the K83 units' supply moved by those raw milk terms;
  its case showed K166

<a id="k166"></a>
### K166: In a run with no EU unit the EU dairy block starts off its base (found 17 November 2026)

With K165's check (test_norway_run_on_its_own_supply_models: a Norway-only baseline, one outer iteration, no EU unit in
the run), the EU dairy block solves at raw milk deliveries far from its base: the units outside the run deliver their
model base milk (seen.eu_excluded_base, MILK 139,981 kt) where the block's base is CAPRI's marketed milk
(par.dairy_S0_ms, market_prod_grof_2030.csv PROD, 146,728 kt): Estonia 483 against 670 kt (0.72), Cyprus 0.84, Austria
0.95, France 0.98, Germany 1.003, Bulgaria 1.07; the member states' raw milk prices then come out at 1.11 to 1.90 of
base at the reference product prices. The delivered milk enters the block against CAPRI's level
(DairyMixin.dairy_block via _milk_by_ms / dairy_S0_ms), where CAPRI's market takes the supply models' milk in proportion
to their calibration point (arm/simu_calibration_to_supply.gms l. 240-243). Before K165 the raw milk ratio in the
market supply functions was the pool's, which hid it in this test.

- **Effect:** none in the runs made: only a run with no EU unit at all (the Norway-only test) hands the dairy block
  the units' base milk alone. Checked 17 November 2026 on runs at hand: the EU's base raw milk is CAPRI's PROD within
  0.05% in the full-EU run (146,665 against 146,728 kt, k65_cross_full_run) and in the mini-EU runs (146,707;
  mini_before, k65_cross_run)
- **In 9t:** -
- **Status:** **open, low priority**: CAPRI's proportional form for the units outside the run (their milk relative to
  their own base) would make the no-EU-unit case consistent too
<a id="k167"></a>
### K167: The base manure trade moved with the herds and the crop area; CAPRI's trade is a level of the region (found 17 November 2026)

CAPRI's manure applied in a region is its manure net of losses less exports plus imports, the trade being variables
of the region (supply_model.gms ManureNPK_ l. 927-948 with manExportOrAppl_; v_manureExports, v_manureImports at their
calibration levels in the reference), and its N surplus counts the same terms (SURTOT_REST_, e_SURTOTHa). An animal's
manure enters both in full, whatever the region exports; a hectare of crops brings no manure of its own. The model
carried CAPRI's 2030 reference trade (manure_trade_2030.csv) as shares: an exporting region kept 1 - export share of
each animal's manure, an importing region received its imports per ha of crops (environmental/nitrogen.py). At the
base point the totals are the same; at the margin they are not. Cataluña's (ES510000, export share 0.45) pigs counted
55% of their manure in the N-surplus row and in ManureNPK_, so cutting a pig relieved the cap by little more than half
of what it does in CAPRI, and a smaller herd took its share of the base exports with it without any trade decision.
An importer's crops carried its imports per ha (ES410000 26.4 kg N/ha, ES420000 13.7).

Found from the Green Deal at CAPRI's prices (claude/gd_supply_response_check.md, update 5). Cataluña's herds fell far
less than CAPRI's (fattening pigs -4% against -11%, suckler cows +3 against -18) while it exported more manure where
CAPRI's exports fell. Held at CAPRI's trade change, its herds fell (-15%, -30%). The trade's first-order conditions
(v - P against CAPRI's) matched CAPRI's across Spain except in the high-export regions: ES510000 54 against 468 EUR
per t N, ES620000 1,747 against 2,044, ES240000 214 against 345.

- **Effect:** the herds' and the trade's response under the N-surplus cap in the regions with base manure trade (113
  exporters, 111 importers when built); none at the base point
- **In 9t:** -
- **Status:** fixed 17 November 2026 (supply.manure_base_trade "capri", the default; "shares" the former form):
  - the accounts' unit balances carry no trade (EnvironmentalModule.compute_nitrogen_balance(unit=True)), a region's
    totals carry the base trade as constants (base_manure_trade: export share x excretion at the base herds, imports per
    ha x the base crop area; nitrogen_balance_constants);
  - the N-surplus row's right-hand side takes the constants, the NLP form's without their mineral part (nlp.py);
  - ManureNPK_ takes its constant (the fertilisation block's E_const: N, and P and K from CAPRI's applied shares);
  - the export cap is base exports + change <= manure (land.py, coupling/manure.py), and the pool's measure of a
    region's supply is unchanged.
  Test: test_capri.py::test_base_manure_trade_is_a_level_of_the_region_as_capris (base totals equal in both forms;
  away from the base, totals = units + constants).
- **Measured** (the 33 Spanish and Polish units at CAPRI's Green Deal prices, the probe of K164; "shares" against
  "capri" on the same code, both converged, 29 and 21 iterations, no non-optimal solves; CAPRI for checking):

  | | shares | capri | CAPRI |
  |---|---:|---:|---:|
  | manure N moved, sum of the changes of net exports (kt) | 260 | 268 | 282 |
  | mean gap to CAPRI per region (kt N) | 2.04 | 1.06 | |
  | correlation with CAPRI's changes | 0.932 | 0.991 | |
  | herds' mean gap to CAPRI (points) | 3.81 | 3.50 | |

  ES510000: net exports +12.0 -> -2.3 kt (CAPRI -8.9). Herds:
  - suckler cows +3.3 -> -6.8% (CAPRI -17.9);
  - fattening pigs -4.2 -> -7.1 (-11.3);
  - sows -3.8 -> -7.1 (-11.0);
  - broilers -0.8 -> -3.6 (-7.8).
  ES620000: suckler cows -9.4 -> -19.2 (-34.7), fattening pigs -8.8 -> -9.9 (-17.6). ES410000: net exports +35.1 ->
  +43.5 (+46.4), suckler cows -35.7 -> -29.7 (-22.4), fattening pigs -13.8 -> -11.7 (-14.7). ES420000: suckler cows
  -27.8 -> -20.7 (-28.7). The per-head manure terms of the NLP's first-order conditions are now of CAPRI's size
  (ES510000 fattening pig: N-surplus term less manure value 48 EUR per head against about 32 rebuilt from CAPRI's
  D_PROV and D_NUT; suckler cow 166 against about 164). Crops' mean gap 24.6 -> 25.5 points (inflated by large % changes
  of small areas). Cataluña's herds now fall in CAPRI's direction, by 38-65% of CAPRI's changes; the rest is not yet
  traced.

<a id="k168"></a>
### K168: Durum wheat took all of the wheat market's price change; CAPRI's takes half (found 17 November 2026)

CAPRI's durum wheat has no market of its own: its output maps to the wheat market WHEA (arm/arm_sets.gms CAP_TO_TRD
(SWHE, DWHE).WHEA), and its producer price takes half of the wheat price's relative change (arm/set_prices.gms
l. 57-61, "only 50% of price change in wheat aggregate taken over to durum wheat": UVAG(DWHE) x (1 + 0.5 x
(v_prodPrice(WHEA) / PPRI(WHEA) - 1))). CAPRI's Green Deal run shows it in every member state: wheat +9.28%, durum
+4.64% (ES, IT, FR, DE, EL; HU and RO 7.65 and 3.8). The model's durum price followed the wheat market in full
(capri_data/codes/model_price_follows.csv), so at CAPRI's Green Deal prices its durum price rose 4.6 points more than
CAPRI's. Found in ES420000's first-order conditions at CAPRI's Green Deal prices (durum +64% against CAPRI's +14%;
the model's net revenue per ha of durum rose where CAPRI's fell, claude/gd_supply_response_check.md update 5).

- **Effect:** the durum area wherever wheat prices move (Green Deal full EU before the fix: durum -7.8% against CAPRI's
  -15.3%, Italy -12.7 against -18.9)
- **In 9t:** -
- **Status:** fixed 17 November 2026: model_price_follows.csv carries CAPRI's share of the followed price's relative
  change (durum 0.5, beet 1, Norway's raw milk 1), applied at every site that sets a follower's price signal
  (model.py, coupling/hessian.py; definitions.PRICE_FOLLOWS_SHARE). Test:
  test_capri.py::test_durum_wheat_takes_half_of_the_wheat_price_change_as_capri

<a id="k169"></a>
### K169: Outputs' unit values moved by the market's relative price change; CAPRI's by its absolute change (found 17 November 2026)

CAPRI moves an output's unit value by the absolute change of its market's producer price (arm/set_prices.gms l. 43-46:
UVAG(MARR) + v_prodPrice(XX) - PPRI(XX)), and its regional supply models are paid the member state's unit value
(supply_model.gms l. 4701). Raw milk COMI and sheep and goat milk SGMI follow MILK's producer price plus its PSEI
(l. 63-75; PSEI is 0 in 2030), olives follow olive oil (l. 85-89), paddy rice follows milled rice x MAPR(RICE) /
GROF(PARI) (l. 79-83), all absolute; durum (K168) and sugar beet keep relative rules. Where the unit value equals the
producer price the relative changes agree; where not, the unit value's relative change is PPRI0 / UVAG0 times the
market's. The model moved every output by the market's relative change. CAPRI's 2030 Green Deal baseline
(res_2_1730greendeal_refdefaulta), factors PPRI0 / UVAG0 other than 1 by more than 5% (71 of 92):
soft wheat Italy 1.19 and Greece 1.20 (the wheat market's price includes much durum: CAPRI's Green Deal run, wheat
+9.28%, Italian and Greek soft wheat +11.1%); raw milk 1.05 to 1.17 in nine member states, Greece 1.61; sheep and goat
milk 0.15 to 0.91 in every member state with it (its unit value well above the milk market's price); olives 0.89 to
6.2; paddy rice 0.36 to 1.50; maize, oats, rye, soya and sunflower 0.05 to 0.30 only in member states with almost none
of the crop (unit values far above the market price).

- **Effect:** the producer price change the supply models see for these outputs: Italian and Greek soft wheat 1.8
  points above the market's change at CAPRI's Green Deal prices, Greek raw milk 1.6 times the milk market's change,
  sheep and goat milk well below it; the areas and herds follow. Not yet measured on a run
- **In 9t:** -
- **Status:** fixed 17 November 2026 (`supply.price_transmission = "capri"`, "relative" the former form): the factor per
  member state and output (capri_data/baselines/capri_greendeal_ref/1730/supply/price_transmission_2030.csv,
  tools/build/build_price_transmission_2030.py) multiplies the market's relative change in the crops' revenues and
  yield response and in the animals' output value (supply_module.py _pt, _transmit_crops; livestock.py), at the 2030
  market year (the factors are CAPRI's 2030 reference's). The feed costs are not part of this rule (CAPRI moves the
  feed blocks' unit values by a Laspeyres index of their ingredients' prices, relative, set_prices.gms l. 388-418).
  Not measured on its own: in the full-EU Green Deal run of 18 November 2026 together with K167-K173
  (runs/full_gd_k173.pkl; K173). Test: test_capri.py::test_unit_values_move_by_the_market_price_absolute_change_as_capri

<a id="k170"></a>
### K170: The Green Deal's catch-crop requirement on the wrong area; the group's fixed winter cover share (found 18 November 2026)

CAPRI's Green Deal and Farm-to-Fork targets require a minimum catch-crop area (e_minCoverCrops, supply_model.gms
l. 2352): the share of the organic target (organic_io.gms, 50%) and of the pesticide cut (conventional_io.gms, half the
cut on the remaining target) times UAAR less the crops under winter cover by p_winterCoverShare0, the shares as given,
plus the baseline catch crops. p_winterCoverShare0 has NUTS2 entries only for Austria and a few German units, so
elsewhere the requirement is on the whole UAAR: in CAPRI's Green Deal run (lnds8_org18_pest20) the catch crops rise by
9.5-10.5% of UAAR in 182 of 207 EU units (ES42: 0 -> 429 thousand ha, 10% of its 4,292). The model subtracted the
crops under winter cover by the filled shares (NUTS2 <- member state <- EU), a departure registered in October against
CAPRI's Farm-to-Fork targets, which exceed the land CAPRI's own winterCover_ row leaves in about 100 units. Found from
ES42's pulses: at CAPRI's Green Deal prices the model's N need dual stays 14-20% below CAPRI's in ES41, ES42 and ES51
(CAPRI's D_NUTNED at the mean technology: x3.8-4.1 against the model's x3.2-3.5, equal at the base within 1%), and the
fixation in the N balance rose by 0.5 kt N per unit against CAPRI's 2.5 (CAPRI's catch crops' BioFix enters the
surplus, e_BIOFIX).

Also not ported: CAPRI's Green Deal group fixes the winter cover option's share (pol_input/greendeal/
greendeal_scenarios.gms l. 86-105, FixMiti with every technology free but wintercov; supply/set_miti_bounds.gms
l. 556-566: v_Miti(CATC, WinterCov) = p_fixMiti = 1e-6; its Green Deal run reports SHARE CATC WinterCov 1e-6 in every
unit), so its catch crops are the CATC activity at its input cost, held by the requirement and winterCover_, without
the option's cost curve, and they do not change the loss cascade (runoff, leaching). The model chose the share with
the option's cost curve and put it in the cascade.

- **Effect** (33 Spanish and Polish units at CAPRI's Green Deal prices, the requirement's area alone, against K168):
  catch crops 1,862 -> 4,151 thousand ha (CAPRI 4,192); fixation +0.49 -> +2.33 kt N per unit (CAPRI +2.48); mineral N
  -47.4 -> -50.5% (CAPRI -49.5); ES42's N need dual 5.92 -> 6.30 EUR/kg (CAPRI about 7.3), its N-surplus dual 4.88 ->
  5.27; herds' mean gap to CAPRI 3.50 -> 3.11 points, same sign 89% -> 93%; crops' mean gap 25.3 -> 23.4, same sign
  84% -> 86%; manure trade's mean gap 1.07 -> 0.79 kt N; durum ES41 -8.3 -> +26.3% (CAPRI +42.2), grassland GRAE ES41
  +58.6 -> +67.8 (+82.0); ES42's pulses unchanged (-27.3%; CAPRI +23.6). The fixed share not yet measured
- **In 9t:** -
- **Status:** fixed 18 November 2026: the requirement on CAPRI's area (`supply.cover_crop_requirement_area = "capri"`,
  "filled" the former form), capped at the land the winterCover_ row leaves at the base point where it exceeds it
  (REGISTERED: needed for CAPRI's Farm-to-Fork targets); in the Green Deal group's scenarios the catch crops as CAPRI's
  CATC activity with the option's share fixed (`supply.greendeal_winter_cover = "capri"`, "option" the former form:
  nlp.py, capri_regional_nlp.py, abatement.py _wc_fixed, nitrogen.py _winter_cover_now). The rest of the N need dual's
  gap is open. Tests: test_capri.py::test_cover_crop_requirement_and_winter_cover_row,
  test_capri.py::test_winter_cover_is_chosen_in_the_nlp_form

<a id="k171"></a>
### K171: The results pages' baseline check compared unlike quantities (found 18 November 2026)

The results pages' "Baseline vs CAPRI" (capri_gradio results_data.baseline_vs_capri) runs
tools/check/compare_baseline_capri.py. Three of its blocks compared unlike quantities, so the pages showed large gaps
the model's baseline does not have:
- prices against CAPRI's EU27yr19 producer unit value UVAP after a median deflator ("relative price", median 12% off).
  The model's market prices are CAPRI's member states' market prices PMRK (market_module._reference_prices), in
  CAPRI's 2030 money, and its EU27 row weights its two blocks by production. UVAP is another price (tomatoes: PMRK 820,
  UVAP 465 EUR/t in CAPRI's reference) and CAPRI's EU27yr19 aggregate is not the member states' average (maize PMRK
  163 EUR/t, every member state 214-220);
- a 2017-2030 growth of bulls, heifers, fattened pigs and broilers (model 64, 75, 86, 80 against CAPRI 83, 94, 91, 106):
  the model's 2030 EU level over its 2017 herd of all 250 units, the UK, Turkey and the Western Balkans included;
- calves and fattened sheep and goats in heads against CAPRI's levels (-15%, -48%).
The Green Deal check (tools/check/compare_capri_gd.py, the pages' Green Deal tab) compared the model's market price
changes with CAPRI's EU27yr19 UVAP changes too; for most products within a point of CAPRI's market price changes, not
for pulses (PMRK +3.1% against UVAP +0.1%), soya (+10.4 against +7.0) and maize (+13.2 against +11.7).

- **Effect:** the checks and the results pages only. The full-EU Green Deal run of 17 November (K163), corrected: market
  prices within a median 0.6% of CAPRI's member states' (50 of 51 within 10%; sunflower cake -11.5%, apples -9.9%,
  casein +6.5%, citrus +5.5%), animals in CAPRI's units within 0.3% except heifers (+4.8%, K172)
- **In 9t:** -
- **Status:** fixed 18 November 2026: market prices against CAPRI's member states' PMRK weighted by production (by use
  where the EU produces none; capri_data/validation/capri_ms_market_prices_2030_ref.csv,
  tools/build/build_capri_ms_market_prices_2030.py); the animals in CAPRI's units (each EU unit's heads over
  capri_level_ratio.csv), and the model's 2017 herds the same way against CAPREG's 2017 levels. The Green Deal check's
  prices likewise against the member states' PMRK weighted by each year's GROF (raw milk against UVAP: CAPRI's PMRK of
  MILK is a constant; capri_gd_effect.csv now holds PMRK and GROF, tools/build/extract_capri_gd_pair.py): the 17
  November run's price gap 1.4 points on average (it read 1.8 against UVAP). The pages show it after the next
  deployment. Tests: test_compare_baseline_capri.py::test_prices_against_capris_member_state_market_prices,
  ::test_green_deal_prices_against_capris_member_state_market_prices

<a id="k172"></a>
### K172: The 2030 base heifers grow as CAPRI's fattening heifers; the 2017 bulls short in CAPRI's units (found 18 November 2026)

The model's HFRS holds CAPRI's fattening heifers and its replacement heifers (HEIL, HEIH, HEIR;
codes/model_activities.csv), but the 2030 trajectory gives it the growth of CAPRI's fattening heifers HEIF alone
(tools/build/build_trajectory_model_keys.py, herds alias HFRS -> HEIF). In CAPRI's units (each unit's heads over
capri_level_ratio.csv) the 2030 base heifers are 4.8% above CAPRI's HEIF + HEIR in the EU (unit by unit a median
+9.5%, 5th-95th percentile -22% to +54%). Separately, the model's 2017 bulls in CAPRI's units are 10.4% below CAPREG's
2017 BULF (heifers -0.8%, fattened pigs, broilers and sows equal), although capri_level_ratio.csv is defined as the
model's herd over CAPRI's 2017 level; not yet traced (the herds as the ratio's builder loads them against
animal_numbers.csv). The 2030 bulls match CAPRI's within 0.3%.

- **Effect:** the 2030 base heifer herd, the replacement heifers' feed and manure; the dairy and cattle chain of item 1
- **In 9t:** -
- **Status:** the heifers fixed 18 November 2026: HFRS takes the growth of CAPRI's HEIF + HEIR (tools/build/
  build_trajectory_capri_ref.py, the composite HEIT; capri_data/scenarios/capri_ref_2030: the EU fallback 0.990 ->
  0.933, regional factors in 520 regions against 243 before). The 2017 bulls **explained** 18 November 2026, not a
  model error: in CAPRI's 2017 results (res_17<MS>) the bulls' regional rows do not add up to the member state's
  (BULF LEVL, thousand head: FR national 1,177.4, its NUTS1 rows 992.7, its NUTS2 rows 934.4; PL 806.0 / 759.8 / 642.1;
  IR 1,036.9 against its two NUTS2 rows 979.6; IT 269.2 / 263.1 / 179.6), while every single-unit member state (DK,
  LV, LT, EE, SI, HR, CY, MT) matches to the head and the other animals' rows add up (heifers -0.8%). The model's bulls
  in CAPRI's units are CAPRI's regional rows of its units (capri_level_ratio.csv, per territory group), 4,972.8
  thousand head in the EU against the member states' 5,552.0: the 10.4%. The 2030 bulls match CAPRI's 2030 levels
  within 0.3%, so the 2030 runs are not affected; a 2017 comparison of bulls takes CAPRI's regional rows.

<a id="k185"></a>
### K185: Fallow and set-aside carried a nutrient need (found 19 November 2026)

CAPRI's fert/fertned.gms, which the simulation runs for the crops before each solve (capmod/def_fert_and_requirements.gms
l. 134), sets every crop's need DATA(RS, crop, FNUT, "Y") to zero (l. 98), leaves it zero for a crop without a
main-output yield O_HP (l. 99), rebuilds it for the others from their main outputs (PACT_TO_Y, l. 180-192) and sets
FALL's to zero at the end (l. 233). Fallow FALL and voluntary set-aside VSET have no main output (they are not in
PACT_TO_Y, sets.gms l. 5377-5456), so in CAPRI's NUTNED_ (supply/supply_model.gms l. 1095-1212) they add nothing to
their group's need. CAPRI's margins agree: at the 2030 base their first-order condition holds without a need term
(reports/margcr.gms: D_AREA + D_PMPL + D_PREM + D_NUT = 0, D_PROV = 0) in every interior case checked (351 without and
41 with an NITF in sim_ini's DATA, DE B3 among them, 4.66 kg N/ha), while their group OAFC carries positive duals
(TEXT, TOBA: D_NUTNED -219 to -860 EUR/ha). The model took the need per ha from CAPRI's reported 2030 DATA
(npk_crop_coefs_2030.csv, need_kg_ha: FI19 fallow 4.33 kg N/ha), which fertned.gms overwrites in the simulation, so its
fallow and set-aside paid their group's N need dual. A first reading (NUTNED_'s $ DATA condition) did not hold: in DE B3
sim_ini's DATA has the need and the margins still show none.

- **Effect:** measured at CAPRI's Green Deal prices on five units (FI18, FI19, ES41, LT, DE80; the surplus cut 30%; runs
  s11_base_surp30 against s11_k185_surp30, the defaults otherwise): the 2030 base unchanged (the calibration takes the
  need's cost into the linear terms); in the scenario fallow (thousand ha, change; CAPRI) FI18 +9.8 -> +16.1 (+52.3),
  FI19 +43.2 -> +52.0 (+85.6), LT +149.7 -> +153.1 (+153.1), DE80 +1.5 -> +1.8 (+2.0); set-aside FI18 +4.4 -> +7.9
  (+25.7), FI19 +3.7 -> +4.9 (+9.6); barley FI18 +8.6 -> +5.6 (-23.3), FI19 +20.3 -> +17.4 (-9.8); the sum of the
  absolute area gaps to CAPRI over the five units 844 -> 769 thousand ha, smaller in each; the N-surplus dual 2-4%
  lower (FI19 3.63 -> 3.49 EUR/kg, DE80 4.29 -> 4.13). Finland's idling stays well below CAPRI's (FIX-5 and FIX-6
  explain most of the rest, docs/dev/CAPRI_DEPARTURES_REGISTER.md)
- **In 9t:** -
- **Status:** fixed 19 November 2026 as CAPRI: capri_mod/supply/equations/fertned.py, DATA_FNUT (CAPRI's GAMS text at
  the top), the need zero for a crop without a main-output yield, in NUTNED_'s need (fertilisation.py _npk_spec) and in
  the P accounts' NUTNED_ (phosphorus.py, the mineral P without the NLP's block; the suite's
  test_p_accounts_from_the_nlp_solution found it missing there); the need multiplier (kappa) recalibrates without the
  fallow need, as CAPRI's v_cropNutNeedMultFact. In the model's data
  FALL (247 regions) and VSET (166) have area without a main-output yield, no other crop. Test:
  test_capri.py::test_fallow_and_set_aside_have_no_nutrient_need

<a id="k196"></a>
### K196: The Green Deal's N-surplus dual is below CAPRI's (found 18 November 2026, registered 21 November 2026)

CAPRI's dual of its N-surplus row (SURTOT_REST_) is recovered from its own Green Deal results as the change of an
animal's D_PROV (the rows margcr.gms does not report) over its MANN per head: the same for its twelve animal
activities within 1.7% at the median over 238 units (p90 9.2%), and the line through its crops gives the same within a
few % (claude/n_surplus_dual_diagnosis.md). The model's dual (the NLP's N_balance row) is lower: in the converged full
Green Deal run at bb3b592 (capri_comparison.toml) 0.889 of CAPRI's at the median over the 214 units with a binding
target (IQR 0.835-0.973; by member state, weighted by the suckler cows, France 0.82, Germany 0.86, Netherlands 0.85,
Spain 0.87; Italy, Lithuania, Finland, Croatia about 1); at CAPRI's prices (the probes of K48, 12 iterations, pools out
of balance by 192-204 kt N) 0.83-0.87. In the standing check at b30fa20 (the same file, now with DEP-51's T1 - T2
switch, K194, K189's per-head terms and K195; converged in 29 iterations, pools 29 kt apart) 0.849 (IQR 0.779-0.933):
the changes are not separated; the T1 - T2 switch, CAPRI's own step representation, lowered the dual in the probe of
19 November (DE21 5.09 -> 4.80 at CAPRI's prices) and is the likeliest part, so with CAPRI's representation the gap
looks wider; the grassland split moved away with it (intensive grassland -49.7% against CAPRI's -54.8%; -51.9 at
bb3b592). In the standing check at 9867411 (23 November 2026, the same file; since b30fa20 DEP-14, DEP-53 and the
options of K93) 0.856 (IQR 0.783-0.941; FR52 4.90 against CAPRI's 6.20, PL52 2.03 against 2.89); the inhibitor on
manure still 0.862 in FR52.

- **Effect:** the herds' Green Deal response (the suckler cows' gap follows the dual ratio, correlation -0.66 in the
  full run; K48), the manure's nutrient value, the crops' technology shift and mineral N (the N terms dominate the mix
  columns; the shift at CAPRI's prices 0.94 of CAPRI's in ES41 and ES42 with DEP-51's comparison switches on).
- **What is CAPRI's:** the cut and its make-up (EU surplus -29.1% against -28.6%, mineral N -34.2 against -33.9,
  claude/n_surplus_dual_diagnosis.md step 2), the row's coefficients (MANN per head, the crops' removal, residues and
  fixation since K191), the per-crop mineral caps (step 6).
- **Leads:** (1) the inhibitor on manure: adopted by the model where CAPRI's Green Deal has none (FR52 0.86, ES51
  0.80 after K183) or less (ES41, ES42); switching it off in FR52 moved its dual 5.82 -> 6.05 (19 November 2026, a
  diagnostic). The parameters asked of the project lead for France are in sim_ini_21730 itself (p_ghgMiti, 12,458
  records; NITR_INH at the member states, cropMiti N2OSYN; the manure entries are derived in the simulation,
  envind/ghgMiti.gms l. 115-117 and 301-302); the options' calibration is a registered departure (DEP-30, K77).
  (2) Ireland's grassland extensifies less (GRAI -36% against -56.5% in a six-unit probe, whose pool has one Irish
  unit). (3) The pool imbalance of the 12-iteration probes at CAPRI's prices (above) lowers their duals; a converged
  probe is needed before a unit-by-unit comparison at CAPRI's prices.
- **Port check of the dual's terms (21 November 2026, the project lead's question whether everything it needs is
  ported and coupled).** The N-surplus row itself is CAPRI's (above). In the options that act on it two parts were
  not CAPRI's form, both corrected:
  (1) the fertiliser options' calibration (DEP-30, K77): the model made an option's first-order condition zero at its
  initial share of 0, so the option sat at the point of adoption; CAPRI leaves relSubs0 x costParLin there (the early
  adopters' subsidy, envind/ghgMiti.gms l. 731, 900-906). The model now does, with its own value of N as the project
  lead decided (equations/ghgmiti.py pmpParlin_fertTech_DEP30; its setting retired 23 November 2026);
  (2) the inhibitor on manure: the over-fertilisation restriction (restMitFert, l. 531-543) and the value of the
  manure N saved (p_manureShadVal, l. 870-877) take CAPRI's availability of excreted manure N
  (v_nutAvailFactExcr; equations/ghgmiti.py othImpact_NMAN_restMitFert, p_manureShadVal); the model took its own
  marginal manure substitution in the restriction. With CAPRI's availability the restriction binds in no region
  (x + 0.1 is at least 1.1, above the availability everywhere); FR52's and ES51's manure shares in the probe below
  with the setting off (0.862, 0.796) are those of the full run at bb3b592 (0.86, 0.80; different set-ups).
  Not built among the options on the N terms: LegSh (BioFix of other arable fodder in the need and the surplus row)
  and the ration-fat limit SupplementPerc_; tillage and urea substitution built the same day (K93).
  **Measured** in two six-unit Green Deal probes at CAPRI's prices (FR52, ES51, NL22, IT20, DE21, ES41; 12
  iterations, capri_comparison.toml, the same code, the setting on and off): the dual does not move (FR52 5.101 /
  5.104 against CAPRI's 6.195; median ratio 0.966 both); the inhibitor on mineral N moves towards CAPRI's in four
  units (ES51 0.257 -> 0.141, CAPRI 0.039; NL22 0.536 -> 0.459, 0.292; ES41 0.242 -> 0.132, 0.078; IT20 0.072 -> 0,
  0), away in FR52 (0.575 -> 0.482, 0.575; its dual 0.82 of CAPRI's), DE21 at 0.608 both (0.600); the inhibitor on
  manure falls in ES51 (0.796 -> 0.729) and NL22 (0.664 -> 0.525) but stays where CAPRI has none (FR52 0.862, IT20
  0.965); precision farming within 0.02 either way. So the calibration is not the dual's gap; the inhibitor on manure
  where CAPRI's Green Deal has none (FR52, NL22, IT20, ES51; CAPRI's code gives no reason found yet) stays the first
  lead.
  The probe of the legume share (ES62, CY, PL52, DE21, FR52, ES41, the same settings; K93) adds two observations:
  PL52's dual 0.99 against CAPRI's 2.89 (0.34; not in the six units above), and in ES62 the N need's multiplier about
  the surplus dual (13.86 / 13.99) where CAPRI's other arable fodder carries 1.16 times its surplus dual.
- **The manure inhibitor lead closed (23 November 2026).** The option's first-order condition in the regional NLP, decomposed at the model's Green Deal point (six units, 12 iterations at CAPRI's prices, capri_comparison.toml; the decomposition closes to 1e-11): the value of the manure N it saves comes through NUTNED_, mostly the fodder maize group where the manure goes (FR52 13.3 of 21.0 M EUR per unit share, IT20 14.5 of 19.5), against its cost 16.9 and 16.4; FR52, IT20 and DE21 sit at their upper bound. The same condition at a share of 0 with CAPRI's own numbers (its reported outer N need multipliers -D_NUTNED / NITF, reports/margcr.gms l. 99-100; its manure flows fertDist_excr; v_nutAvailFactExcr; NMAN 0.0892 as ghgMiti.gms l. 108-113, 509-512 derive it; the cost costParLin x relSubs0 = 17.2 per t on 1.3 x the manure applied, an upper guess for the tail): the marginal value is 18 times the marginal cost in FR52, 17 in IT20, 6.7 in NL22, 8.2 in ES51, and above 1 in 84 of the 95 units where CAPRI's Green Deal reports no manure N saved (MANFER, reports/miti_report.gms l. 357-365); in no adopting unit is it below 1. No bound in set_miti_bounds.gms or ghgMiti.gms found that holds the share at 0 there. So CAPRI's zero is not reproducible from CAPRI's own first-order condition (the project lead's run solves CAPRI's supply models with IPOPT, modelstat 2), and the model, which follows CAPRI's equations, is not to be steered towards it. The dual's gap is therefore not this option's; the lead left is the dairy cows' low-N feeding (CAPRI's 2030 requirement correction, register DEP-13).
- **Effect on the land use and the LULUCF accounts (28 November 2026):** in the 20-unit Green Deal pair (d76b263)
  the arable land expands less than in CAPRI's step in about half the units (kha, model / CAPRI: DK 39.7 / 73.2, AT33
  14.7 / 42.9, HR 14.7 / 27.4, RO04 0.4 / 17.3, IR01 2.4 / 16.3, BG02 0.2 / 14.8, HU22 0.9 / 9.4; within 2 kha in nine
  others), the other land supplying the difference; the land-use change estimation follows (at the reference its
  transitions are CAPRI's; in the Green Deal DK's grassland-to-cropland transition +4.2 against +9.6 kha a year), and
  so do the soil carbon accounts (DK CO2SOI 568.6 against 1,265.6 kt CO2). The land market's first-order condition in
  DK: the arable rent (197.7 EUR/ha, model money) plus the N-surplus row's credit per ha of land (e_SURTOTHa: 3.37
  EUR/kg x about 113 kg N/ha) gives the 577 EUR/ha the land change needs. CAPRI's arable rent rises in the Green Deal
  in DK (357 EUR/ha in model money, from 305), the model's falls; CAPRI's DK dual from its dairy cows, suckler cows and
  sows is 4.07, 4.18 and 3.91 EUR/kg (model money; D_PROV over MANN per head), 1.2 times the model's. At CAPRI's rent
  and dual DK's land would be worth about 820 EUR/ha, 1.9 times the model's rise over the base (CAPRI's arable
  expansion is 1.8 times the model's): about a third of the gap from this dual, two thirds from the crops' rent.
- **Measured 28 November 2026 at ddcad70** (the cloud's full-EU Green Deal checkpoint ckpt2_gd, converged under
  CAPRI's rule in 31 iterations; the default settings, not capri_comparison.toml's four plant-protection and organic
  switches; the standing check's script, CAPRI's dual recovered from its dataOut as above): median ratio 0.951 over
  214 units with a binding target (IQR 0.899-1.018; at 9867411 0.856, with capri_comparison.toml). By member state,
  weighted by the suckler cows: France 0.874, Spain 0.894, Netherlands 0.916, Germany 0.925, Italy 1.037, Romania
  1.097; FR51 6.72 against CAPRI's 7.92, DE21 5.56 against 6.25, ES41 5.42 against 5.75. The suckler cows' change by
  member state now near CAPRI's in most: France -25.6% (CAPRI -28.5), Germany -22.0 (-20.4), Spain -21.9 (-19.3),
  Poland -32.4 (-33.2); farther in Greece -62.9 (-50.1) and Slovakia -34.8 (-24.5). Not separated: the commits since
  9867411 and the settings' difference. Next: the members-on checkpoint (test/cattle-dep8) with the same script; one
  full-EU run with capri_comparison.toml at the same commit if the settings' share is needed.
- **In 9t:** -
- **Measured 29 November 2026 at 2921300** (the cloud's full-EU Green Deal checkpoint ckpt3_gd, default settings; the
  same script): median ratio 0.949 over 214 units (IQR 0.901-1.018). The N balance is CAPRI's at the base (mineral
  N, fixation, crop uptake and the surplus equal to CAPRI's 2030 reference in at least 95% of the units; the
  model's manure item is not the same quantity as CAPRI's EXCRET: equal at the median, 0.53 of it at the 5th
  percentile) and so is the Green Deal's cut at the median unit
  (surplus -29.3% against -29.1, mineral N -35.2 against -35.2, crop uptake -12.4 against -13.1, fixation +11.3
  against +12.1). Across units the ratio goes with the crops' response: correlation -0.49 with the uptake's gap to
  CAPRI's change (points), -0.44 with mineral N's (where the crops keep more of their uptake and mineral N than in
  CAPRI's step, the dual is lower); -0.11 with the manure N's, -0.15 with fixation's.
  Three leads tested and excluded:
  (1) The inhibitor on manure at full EU: correlation +0.19 between the ratio and the model's excess share; the units
  that adopt more than CAPRI's by over 0.1 have a median ratio of 0.975, those within 0.1 0.937.
  (2) The manure trade (DEP-17: the model clears the Green Deal's trade as deviations from CAPRI's base trade, 509.7
  kt N of net exports from 0; CAPRI's own trade goes 929.7 -> 890.2 kt): correlation -0.098 between the ratio and the
  model's extra net exports per unit of base surplus; exporters (median 0.946) and importers (0.951) both below the
  units within 2% (0.975). A diagnostic pair on 12 units with low ratios at 2921300 (FR42, FR41, FR23, FR30, ES12,
  ES21, DEA3, NL23, NL41, FR51, DE21, ES41; their full-EU ratios 0.72-0.94; dev-next 59da8e1, both runs converged,
  27 and 6 iterations): with the trade off (the Green Deal's deviations, 13.7 kt N exported and 9.8 kt imported among
  the 12, and the base trade's shares in the manure substitution) the dual falls in 10 of the 12 units (median ratio
  0.53 against 0.64; FR42 0.20 against 0.41; up in NL41 and FR51). So the trade's response does not hold the dual
  below CAPRI's; the lead is closed. (The trade switch also removes the base trade, so the pair is indicative.)
  (3) The options' calibration (DEP-30, measured 21 November, above).
  Found on the way: the dual depends strongly on the market's price feedback. In the 12-unit runs, where the other
  units keep their baseline, the EU's price changes are +0.2 to +1.5% (full EU: +7 to +19%), and the same units'
  median ratio is 0.64 against 0.83 in the full run. At 2921300 the model's EU price rises (the blocks' market
  prices, production-weighted) are 0.916 of CAPRI's at the median over 44 commodities with a CAPRI change above 1%
  (soft wheat +7.9% against +8.7, barley +9.1 against +10.9, maize +10.9 against +12.0, rapeseed +7.0 against +8.3,
  beef +19.4 against +20.2, pork +12.3 against +12.9). The prices and the dual are determined together (a lower dual
  cuts less and raises the prices less), so this run does not separate them. So a subset run does not measure the
  full-EU ratio, and comparisons of the dual are made on full-EU runs.
  Measured 30 November 2026, the full-EU Green Deal at CAPRI's Green Deal prices (tools/check/check_supply_gd.py at
  1a95e61 on the cloud: the market's price feedback taken out, CAPRI's prices set for the supply models after each
  market solve; converged in 30 iterations, no non-optimal solve kept): over the 214 units with a binding target the
  dual ratio's median is 0.969 (IQR 0.919-1.028; mean 0.992), against 0.949 (0.901-1.018) in ckpt5's Green Deal at the
  model's own prices (49d63e1). So CAPRI's prices close about two fifths of the median gap; the rest is the regional
  models'. By member state (weighted by the suckler cows, at CAPRI's prices): FR 0.892, ES 0.925, NL 0.928, DE 0.944
  the lowest; RO 1.140, LT 1.084, SK 1.078 the highest. At CAPRI's prices the EU activities differ from CAPRI's Green
  Deal step most in potatoes (+7.9 points of change), barley (+4.8), pulses (-4.2) and rye (+4.0) (the run's
  compare_capri_gd.py). Left: the regional models' part, where the crops' N response is the lead (the observation of
  ES62 above: CAPRI's other arable fodder carries 1.16 times its surplus dual in its N need multiplier, the model's
  about 1). DEP-30 with DEP-2 are in CAPRI's form since 30 November 2026 (the project lead's decision, before K196 is
  closed).
- **Status:** **resolved** (2 December 2026). Before: open (21 November 2026; narrowed 28 November 2026: median 0.951 at
  ddcad70, default settings; narrowed 29 November 2026: 0.949 at 2921300, the manure trade and the inhibitor on manure
  excluded, the price feedback found to matter; 30 November 2026: 0.969 at CAPRI's prices, the rest the regional
  models').

2 December 2026, on the full-EU Green Deal checkpoints (the same measure, scratchpad k196c/dual_excl.py, the cloud's
pickles read with the restricted unpickler): the median ratio over the 214 units with a binding target 1.012 at ckpt8
(f330abd) and 0.996 at ckpt9 (e718437; mean 1.002, interquartile range 0.951-1.039; without the 14 winter-cover units
0.996 over 201). By member state (weighted by the suckler cows) from 0.869 (MT, one unit) and 0.901 (FR, 22 units) to
1.080 (RO) and 1.083 (SK). The gap closed with the work since 28 November (the fertiliser options, the legume share and
the urea substitution in CAPRI's form, K229, K238, DEP-11's rows, the cattle members' terms, FIX-5 and FIX-6 as CAPRI
codes them); the contributions were not measured one by one. The suckler cows' change by member state still differs
in places (DE -24.5% against CAPRI's -20.4%, EL -63.9% against -50.1%, SK -33.2% against -24.5%; EU -29.1% against
-28.8%).

5 December 2026 (reopened; KB plans/validation/GD_GAP_INVESTIGATION_2026-12-05.md section 14, the stores' long results
with the same measure, nsur_dual_ratio2.py): median 1.012 at ckpt8, 0.996 at ckpt9, 0.917 at ckpt10, 0.905 at ckpt11,
0.902 at ckpt12, 0.922 at ckpt13, 0.918 at ckpt14, 0.922 at ckpt15r (10th / 90th percentiles 0.834 / 0.974). The fall
at ckpt10 is largest in the cereal regions of central and eastern Europe (LV -0.175, LT -0.172, PL -0.151, CZ -0.144,
RO -0.125) and comes with a technology shift 25-35% above CAPRI's: DEP-51's T1 - T2 switch, on since ckpt10, omitted the
T1 - T2 pesticide cost of CAPRI's calibration (K260, fixed the same day). The N balance's quantities are CAPRI's at
ckpt15r (EU surplus -2818.6 against -2850.3 kt N, removal -2584.9 against -2587.1). A one-region probe at CAPRI's
prices trades no manure (its own pool), so its dual is not comparable where CAPRI's step trades (LV imports 13.35 kt N
there; the probe's dual 1.38 against the full run's 1.60 and CAPRI's 1.97).

2 December 2026: the units where CAPRI's own Green Deal solution does not hold its winter cover row (K219; 14 units)
are not the cause: without them the median ratio at CAPRI's prices is 0.968 over 201 units (0.969 over 214 with them;
the run of 30 November, scratchpad k196c/dual_excl.py).

<a id="k197"></a>
### K197: The purchased feed bulks' prices as CAPRI's (found 23 November 2026, fixed the same day; register DEP-14)

Found while looking for the FENE and FMIL unit values DEP-14 lacked.

- **CAPRI.** The supply models price the five bulks (FCER, FPRO, FENE, FMIL, FOTH) at the member state's unit value
  (sets.gms OM_OBJE l. 5135-5136; supply_model.gms LINEAR_ l. 4641-4643). The trend has no bulk prices, so the 2030
  baseline keeps the base year's (capmod/load_base_data_and_trends.gms l. 693). CAPRI's 2030 Green Deal reference
  (dataOut UVAG, 2030 against BAS) and its baseline price store (p_uvagStore, data_uvag1730defaulta) hold every EU
  member state's five bulk prices at their 2017 values (ratio 1.0000; Norway 1.0-1.4, its trend has them). In a
  simulation, arm/set_prices.gms (l. 376-412, the Laspeyres version, called with 'TRD') moves the price by the
  Laspeyres index of the bulk's market ingredients' Armington prices (trend-point values as weights), times
  MIN(1, FOOD / GROF), the share of the bulk's feed they cover. The market keeps its own bulk price, feedBlkPrice_.
- **The model before.** The 2030 baseline took a CES of the products' 2030 member-state unit values over the deflator,
  1 for a product without one (all of FENE and FMIL, 28% of FPRO's value): median 0.99-1.06 by bulk. A scenario took
  the market's feedBlkPrice_ CES of the block's prices.
- **Fix (as CAPRI).** The 2030 baseline: CAPRI's 2030 unit value of the bulk over its 2017 one over the deflator
  (capri_unit_values_ref_2030.csv now with the bulks, extract_capri_marginal_terms.py; capri_price_ratios_2030.csv;
  projection/prices.py ration_bulk_price_index): 0.783 in every EU member state. A scenario: set_prices.gms's
  statement (market/equations/set_prices.py DATA_UVAG_FEED_TRD_Y; MarketModule.feed_bulk_uvag_ratio; CAPRI's GROF at
  TRD of each bulk from sim_ini_21730, feed_bulks_grof.csv, tools/build/build_feed_bulk_grof.py). FENI covers 72% of
  Germany's FENE (MOLA has no market), the market's products 87% of its FOTH (OOIL is not a market row, set_prices.gms
  l. 374); FPRO and FMIL are covered in full, FCER at 99.4% or more.
- **Check against CAPRI (its own prices).** The statement applied to CAPRI's Green Deal step's Armington prices and
  its reference's feed reproduces the step's bulk prices against the reference in the 26 EU member states: FCER,
  FOTH and FMIL to the fourth digit (median +10.0%, +4.4%, +2.3%; CY's FMIL, under the 0.1 kt threshold, unchanged as
  CAPRI's), FPRO within 0.9% (median -1.2%). FENE: CAPRI's results report it moving with FCER (reports/sol_simy.gms
  l. 764-768, a statement after the solve); the supply models solved with set_prices.gms's (median -1.1%).
- **Effect** (the six-unit Green Deal probe at CAPRI's prices, ES62, CY, PL52, DE21, FR52, ES41, 12 iterations, before
  at 432cac4 and after): the 2030 baseline unchanged (0.002% at most: the calibration absorbs the prices); the
  scenario's changes move by 0.26 points on average (suckler cows -31.4 -> -30.8%, CAPRI -22.9; pulses +37.7 ->
  +39.5%, CAPRI +32.7; fodder maize +27.3 -> +25.1%, CAPRI +25.3); the mean gap to CAPRI over 17 activity totals 2.36
  -> 2.39 points; the N-surplus duals 0.3-4% higher (PL52 0.99 -> 1.03).
- **Our view.** CAPRI's 2030 level is in our reading an artefact of its trend step: the ingredients' prices rise, the
  bulks' do not (docs/dev/DEPARTURES_FROM_CAPRI.md). Followed as CAPRI's form.
- **Not checked.** CAPRI's envind files read the feeds' UVAG before the simulation's iterations (the options' feed
  costs: low_n_feed.gms l. 132, breeding.gms l. 337); the model's options take their own base ration's costs (K194).
- **In 9t:** -
- **Status:** fixed (23 November 2026).

<a id="k198"></a>
### K198: The assignments refactor's findings for the main line (found 23 November 2026)

Found by the inventory of the refactor's third phase (block A0, branch refactor/assignments at 22ff3d3,
docs/dev/assignments_inventory.csv and docs/dev/ASSIGNMENTS_REFACTOR_HANDOFF.md section 5): every citation of a CAPRI
GAMS file in the model's code (860 in 85 modules) resolved against star 3.0 and reviewed. The refactor fixes nothing;
the main line measures and ranks. Where each acts, from the code (no runs):

- **In the market and its coupling, with a possible effect on prices:** the market supply Hessian is measured per
  unit of price ratio (CAPRI per EUR/t of UVAG), without the inflation factor and without the yield elasticity's
  diagonal term, its feed columns at the products' prices (CAPRI the feed bulks'); CAPRI's two abort checks and the
  raw milk column of the feed bulk elasticities not ported. The price transmission (arm/set_prices.gms) moves UVAG
  only, not UVAP nor the chicks' and young animals' input prices. The start bounds without CAPRI's fixing of
  processing cells of 0.1 kt or less and of the biofuel and DDGS processing, and without the milk products' negative
  price floor (set_start_val.gms l. 533). The elasticity dampening on the elasticities (CAPRI inflates the PMP term).
- **In the stop rule:** without step 1's comparison with the trend, the filter on production above 10 x the feed
  threshold, and the GWPA, manure trade and land class items (capmod/price_forecast.gms).
- **In the premiums:** a member state without an MTR key takes its entitlements as key (K142, Croatia); the
  set_from_year rule and the DCOW ceiling set the simulation year only (CAPRI every year of its range); DPCN,
  DPADDSHGM, DPENERCRP, DPNONCAP not ported, DPSILA missing from mtr_declarations.csv; the non-CAP payments and
  greening shares, the farm types, the Agenda 2000 set-aside (SETR, OSET) and prmcut.gms's per-technology premiums not
  ported.
- **In the regional models (the main line's files):** the pesticide crops without fodder and set-aside (CAPRI every
  main crop but the idled histosols; registered) and the pesticide yield loss linear in the conventional share
  (CAPRI's step runs with the yield shock off); the young-animal price bounds a fixed guard never widened; the
  baseline mineral N per ha the model's calibration point (CAPRI's p_baselineDataout); p_mitiEffFac not applied;
  p_fertCostGains replaced by the model's value of N (DEP-30); the catch crops at CAPRI's 2030 share with the rule
  held at the base.
- **In the accounts and reports only:** the volatilised mineral part added to GWPN2OSYN_; the residues' N2O without
  CAPRI's (1 - CRBU - CRFU - CRFE) factor at the citing code (gases.gms l. 545-548); the linseed-nitrate overlap as a
  product; the income's MGVA without FEED for animals and without the unassigned outputs and inputs; the welfare's
  consumer price floored, the processing and feed profits as a one-step integral, RENT as the land duals times the
  areas, the non-agricultural ProfitLandUse not ported.
- **Wrong line citations (comments; 14):** runlog.py (capmod.gms, report_supply_model.gms, simu_market.gms),
  coupling/reporting.py and market/welfare.py (reports/welfare.gms), policy/mtr.py (aggreg_ppepay.gms),
  supply/policy.py (sets.gms GRSACT l. 2940, policy_sets.gms l. 2045), coupling/young_animals.py and market/supply.py
  (simu_calibration_to_supply.gms: the grofNEprod-off branch cited, the on branch holds the same statements),
  supply/ghg_tax.py (GWPCH4ENT_ is supply_model.gms l. 3074). The refactor corrects those in the files it moves; the
  main line those in its own.
- **The blocks A1-A6** (24 November 2026; the handoff's sections 6-10, each function's "Departures from CAPRI"): 302
  inventory rows moved into named functions (A1+A3 14, A2 120, A4 34, A5 92, A6 42: policy/rd_logic.gms, which A0
  had left unscheduled), none left to move, the 1,159 rows all reviewed. The results stayed identical: each block's
  five-unit Green Deal run at `--rtol 0`; A2's whole premium chain for the 215 EU units and A6's RD declarations at
  eight years, value by value and key order by key order; the full-EU Green Deal run after A5 (with the Hessian from
  the same source in both runs, below). Found in the moves, besides A0's list:
  - *In the market and its coupling:* the stop rule's change as 200 a / b (CAPRI's 2 (a / b) x 100), the absolute
    value for quantities too, an aggregate's price over the members with a price and production in both sums, the
    price forecast divided by the weights available (price_forecast.gms l. 376-383); the special step weights'
    normalisation on the weighted average; the young animals' net supply summed unit by unit without CAPRI's EPS; the
    start bounds per market region's cell, the price bounds in ratios, the PMrk_ cells' 1e-3 floor; the biofuel CES
    share as q / X (mu_x / mu_b)^rho; a negative elasticity's root at 0 in the dampening; the manure market's
    fall-back value from the region's price history (CAPRI's step number and lagged UVAG); the prices to the supply
    models as relative changes with the trend point's factor (set_prices.gms; the chickens' and young animals'
    inputs not covered).
  - *In the premiums:* prmcut.gms's CEILACV with x 0.001 on each term, CEILACL and CEILACV for every region with a
    ceiling (CAPRI's above EPS), a unit's cut from the nearest level with one; a member state's PRME its units'
    level-weighted average directly; the BPS key summed over the schemes at once; the decoupled budget without the
    greening share's factor; the RD rest to NUTS 2 in the NUTS 1 order; the area schemes' type where the ceiling is
    above 0 (CAPRI's nonzero); the transfers filled from their table's first year, the transfer from pillar 2 left
    out; the end-cut schemes' ceilings summed before the division; the Nordic aid's type on a ceiling's presence;
    the RD declarations (rd_logic.gms): a member state without levels takes its NUTS 2 regions' sum, the farm
    types' agri-environment euros summed (one type per scheme in the data), the scaling factor 0 where the payment
    is not above 0.
  - *In the regional models:* the Green Deal's input changes as closed forms of the shares, the yield loss scaled
    with the cut without CAPRI's remainingTarget factor, the organic top-up valued at the fuel cost (CAPRI-ERROR-FIX
    organic_topup_at_fuel_cost), the organic area's gap without the 0.45 factor (pest_disagg off), VEGE always the
    UAA target; the landscape floors and the mineral N and surplus limits on the model's own base and calibration
    point (kg per ha, no 2090 relaxations); PLAP's cost at the mean technology; the fertiliser priors' gamma beta as
    (m + sqrt) / (2 var); ghgMiti's pmpParsqr terms each divided by (m1 - m0), the inhibitor's side effect as the
    accounts' multiplier, EmiCalmin with the cascade's losses; the breeding options per eligible head, their
    curvature floor without abs; the greening dual's multiplier fixed in the calibration's fit; prep_sim_luc.gms's
    land class bounds (l. 578-584) not ported; the manure supply net of the base trade; the feeds' PMP slope over
    the feeding itself; NEM of a fixed 600 kg cow (CAPRI's p_meanLiveWgt); the milk's N export added as 0.0054 x the
    yield change; the loss shares clipped at the solution.
  - *In the accounts and reports only:* RUNANI without CAPRI's p_emiLoss fallback; ProfitAgr without the outputs and
    inputs no activity is assigned; AComLN as a product on the two options' overlap; the welfare's consumer price the
    GL demand's own, G without x 1e-6, the processing and feed profits as straight-path integrals; the TRQ rent from
    the flows' rates under the sigmoid regime, NaN rates as 0; the land rent per land type with its own dual, the
    non-agricultural part not computed.
- **Found by the phase's runs and checks (pre-existing; for the main line):**
  - *The market supply Hessian's source moves a run's last digits:* a run that measures the Hessian ends its
    baseline about 1e-12 away from a run that reads the same Hessian (byte-identical) from the cache; the Green Deal
    scenario amplifies it to about 1e-5 (78,105 values of the full-EU pickle, e.g. OFAR 208,393.57 against
    208,395.31). The restore after the measurement (K76) leaves a trace. The cache key holds the supply code's hash,
    so a change of that code measures it again (1,909 s on the full EU). Diagnosed and fixed on 24 November 2026: a
    probe of the model's state just before and just after the measurement (five units, 1.24 million leaves; floats
    exact, arrays and tables by hash) found 78 values changed; read against their readers, one mattered: the
    regional models' manure value (res.manure_value, up to 8.9e-6 relative), left from the last price shock and read
    by the baseline's manure pool market from the models (coupling/manure.py), not from the solve's result. The
    restore's lists held the state a solve leaves for the next solve, not the outputs the coupling reads.
    RegionalSupplyModel.COUPLING_READS now lists them (the manure value and the manure pools' columns, bounds and
    vectors), restored with SOLVE_STATE; none is an input of a solve, so the shocks are as before. Five-unit Green
    Deal runs (NO06, FI13, FR72, PL51, DE21): before the fix, measured against cached 1,172 values apart (the last
    digits); with it, measured equals cached and equals the old code's cached run at `--rtol 0` but for the metadata,
    and the Hessian equals the old one. A run that measures its Hessian now ends where one that reads it ends (its
    last digits move with the fix; a cached run's do not); two runs compare exactly whatever their Hessian's source.
  - *Threads:* OpenBLAS and OpenMP start one thread per core in each worker process; only OMP_NUM_THREADS is set
    (capri_regional_nlp.py, after NumPy's import, too late for OpenBLAS). On a 4-core machine the workers ran 7-10
    threads each; with OPENBLAS_NUM_THREADS, OMP_NUM_THREADS and MKL_NUM_THREADS at 1 before the run, the first
    supply solve took 38 s instead of 123 s (the run reached the Hessian after 82 s instead of 257 s) and the Hessian
    1,351 s instead of 2,518 s. Fixed on 24 November 2026: capri_mod/__init__.py sets the three to 1 on import (a
    value the environment sets is kept; where the regional solves fork, a warning when NumPy came first), tools/run/'s model scripts before their
    imports, the tests' conftest imports capri_mod first, the run manifest records them
    (tests/test_thread_limits.py: one thread in a forked worker, 7 before). The results do not depend on it: the
    five-unit Green Deal run (NO06, FI13, FR72, PL51, DE21) without the limits (8e6a5dc3) and with them (2d8d0fcd)
    equal at `--rtol 0` but for the run's metadata, both converged in 21 iterations, each measuring its Hessian (the
    workers 4-7 threads against 1; 1,226 s against 1,121 s with both runs sharing the 4 cores).
  - *The Hessian step's log:* the full-EU run's longest step (22-42 minutes) wrote two lines at the default level;
    its progress line needed the "detailed" level. Done on 24 November 2026 (coupling/hessian.py, the log only): at
    the default level the step now writes the cache hit (the file, the prices, the columns with a response) or what
    it measures (the cache key, the price shocks by kind, the regional models, the thread limits), the base re-solve's
    time and deviation, every diagnostics.hessian_progress_every shocks the shocks done, the last one, the time and
    an estimated end with the regional solves skipped, and at its end the columns with a response, the entries kept,
    the base's deviation, the skipped and verified solves and the cache file written.
  - *Tests:* test_capri.py::test_capri_land_rents_at_the_2030_calibration_point (the calibration NLP's residual
    4.7279502897182036e-4, the test wants 1e-6; fixed on 24 November 2026, below) and test_exact_io.py::test_csv_float_reads_are_exact
    (tools/build/build_feed_bulk_grof.py:45, DEP-14) fail at the phase's start 259edec too. The second fixed on 24
    November 2026: the builder read feed_bulks_*.csv with pandas' default float parser for their (ms, bulk) code
    pairs only; it reads them with the exact parser now (float_precision="round_trip": dev's fix of the same day,
    taken at the merge; the refactor had read them as text; the same 166 pairs either way, so the same
    feed_bulks_grof.csv). The first fixed the same day: IR01's residual was the
    ration-fat limit's (SupplementPerc_, the supp_fat block of capri_regional_nlp.py: the fat share p, interior at
    the base, and its slack s, at 0, in one equality row with -1 on each), BULL's slack 4.728e-4. With p's and s's
    gradients 0 at the base (no linseed), the row's exact multiplier is 0; the calibration fitted it by least squares
    with the rest, and the fit, whose cost the feeds' residuals dominate (they go into CNST), stopped at its
    tolerance with multipliers of about 1e-4. The row's multiplier now comes from the interior fat share's own
    condition (-grad / J), as the fertilisation block's do, and the slack at its bound takes the rest with its
    sign; the test passes, test_supplement_fat.py and the calibration tests of test_capri.py too. Results change
    in the regions with the fat block (the member states with the linseed option): the five-unit Green Deal run
    (NO06, FI13, FR72, PL51, DE21) against the same code before, prices at most 8e-6 apart (relative), FI13's root
    fodder dual 44.99 -> 39.29 EUR/t, the nitrate and linseed options' base shares in the fourth digit. A full suite and a
    full-EU run do not fit in a container's memory together (a pytest worker killed; the test passed alone).
  - *Exactness:* Python 3.12's sum() of floats is compensated, so it differs from a += loop in the last digit; the
    refactor kept each caller's form. tools/check/compare_pickles_exact.py reports a DataFrame with NaN cells as
    different from itself.
  - *An error path* (rd_logic.gms l. 166-172; not reached by the data): the hectares' share is now divided inside
    the regions' loop; a member state with hectares only in its "Total" farm type raised a division by zero before
    even without a ceiling, now only with one.
- **The wrong line citations:** A0's 14 rows are all corrected: runlog.py's (with four more of the same drift and
  one in model.py, 24 November 2026), coupling/reporting.py's and market/welfare.py's (A4), policy/mtr.py's (A2),
  supply/policy.py's (the main line). More were corrected in the moved code (A1: line_nitr.gms, fertned.gms,
  breeding.gms; A6: rd.py's technology factors, l. 237-244, 330-334, 392-393). The three A0 described besides its
  rows, corrected on 24 November 2026: young_animals.py, market/supply.py (and test_norway_market.py) and A4's
  DATA_Prod_OMYANI cited or quoted simu_calibration_to_supply.gms's grofNEprod-off branch (l. 166-175, 198-201); star
  3.0 runs with grofNEprod on (capmod/set_global_variables.gms l. 148), whose branch assigns the same values (l.
  208-217 and 254-255 for the young animals, l. 240-243 and 248 for the raw milk); supply/ghg_tax.py and
  environmental/ghg.py named GWPCH4ENT_ with envind/gases.gms: the feed-based coefficient is gases.gms's p_emisFeed
  CH4ENT (l. 367-376), the equation supply_model.gms's standard form l. 3051-3069 (debugCO2Equ off in star 3.0;
  l. 3074 is CAPRI's checking form, which phase 1's supply/equations/supply_model/methane.py quotes for the per-head
  split it ports). No wrong citation of A0's list is left.
- **The market's and the coupling's items read again (28 November 2026; from the code, no runs):**
  - *The market supply Hessian's yield term is in the measurement:* every shock's regional solve takes the shocked
    prices through SupplyModule.run and RegionalSupplyModel.solve, which applies CAPRI's yield response to the
    crop's own price (capri_mod/supply/regional_supply/solve.py l. 250-255; yield x (price ratio) ** p_yieldElas,
    supply/policy.py), so the derivative measured holds what CAPRI adds as p_yieldElas x netput / UVAG on the diagonal
    (supply/calibrate_supply.gms l. 446-455, 469: CAPRI's price scenarios hold the yields, the model's solves do
    not). The units: CAPRI's entries are per EUR/t of the year's UVAG times p_inflationFactor, the model's per unit of
    price ratio, and the market moves the supply models' prices by the same ratios: a scale, not a missing term. The
    feed columns: the model shocks the products' prices and the feed bulks' prices follow through the measurement's
    bulk ratios (coupling/hessian.py), CAPRI's columns are the bulks' prices; the same to first order where the
    market's bulk prices are the same function of the products' prices (to check).
  - *The price transmission:* the UVAP rows set_prices.gms moves (l. 53-55, 76-77) are those of the market
    products (MARR), and the inputs CAPRI's supply objective prices at UVAP are IobjCont's (capmod/define_objc.gms
    l. 40-44), inputs only (no row of CAP_TO_TRD is in I: capri_data/codes/capri), so the UVAP update reaches CAPRI's
    reports, not its supply models. The chicks' price rule (l. 101-106: ICHI with half the poultry meat's and half
    the eggs' price change, YCHI with ICHI) has no counterpart: chickens' young animals are not among the model's
    young-animal goods (calves, cows, young cattle, piglets, lambs; supply_module.young_animal_table), and the 2030
    input costs (livestock_input_cost_2030.csv) hold no young-animal item; where the model's poultry carry the
    chicks' cost is to check. The other young animals' input prices are the model's young-animal markets'.
  - *Not changed:* the start bounds' fixing of the processing cells at or below 0.1 kt (left by decision, 15
    November 2026); the milk products' negative price floor (set_start_val.gms l. 533: market regions with a market
    price but neither production nor direct sales, whose price PMrk_ sets and which act on no balance; the model
    floors those cells' price ratio at 1e-3, bilateral.py pmrk_ratios); the abort checks, the stop rule's items and
    the elasticity dampening.
- **In 9t:** -
- **Status:** open (23 November 2026; updated 24 November 2026 with the blocks A1-A6, the phase not merged yet;
  28 November 2026 the market's Hessian and price transmission items read again, above). 29 November 2026, the premium
  items checked against CAPRI's 2030 results: DPCN, DPADDSHGM, DPENERCRP and DPSILA pay nothing in CAPRI's 2030
  reference or its Green Deal step; DPNONCAP pays only outside the EU (the Western Balkans, Turkey), where the
  model's 2030 premiums (trajectories/capri_cap_premium_2030.csv) equal CAPRI's PRME in all 1,575 cells of the UK,
  Turkey and the Western Balkans within 7e-15: no effect, nothing to port. The market and stop rule items are the
  next work (plans/OPEN_DEPS_AND_ISSUES_2026-11-29.md, group B).
  29 November 2026, the market and stop rule items (the knowledge base's plans/k198/K198_MARKET_ITEMS_2026-11-29.md):
  the Hessian's units and inflation factor are CAPRI's (the model's Danish diagonal against CAPRI's Green Deal
  market's p_hessNQSupp x PPRI / INPE within 1e-4 where no yield elasticity or feed link acts); at a converged fixed
  point the slope does not enter the solution (ProdNQ_'s constant re-anchored), so the yield elasticity's diagonal
  and the feed columns act on the iteration's path only. Ported: the stop rule's three steps with %ghgAbatement% on
  (capmod/price_forecast.gms l. 374; PolicyScenario.ghg_abatement, set for the Green Deal group and the carbon tax as
  their CAPRI files set it; coupling/equations/price_forecast.py p_iterChg_TOT_MAX_CUR_ghgAbatement); CAPRI's abort on
  negative own-price effects (supply/calibrate_supply.gms l. 482-497; coupling/hessian.py p_hessNQSupp_NEG_abort) on
  the rows CAPRI's matrix has: the measured Hessians have negative "own-price" entries only on the dairy products'
  rows, which the measurement derives from the milk delivered at fixed product shares (NL's WHEY row 0.010024 x MILK's
  in every column), so those entries are milk's response to the product's price times the share (NL -0.028 kt of milk
  per unit of the WHEY price ratio; CAPRI's supply models produce no dairy products), and they are left out of the
  check; the market's dairy block replaces those rows' supply (bridge.py). The small cells: of the market-region
  production cells of 0.1 kt or less in ckpt5's reference (548 of 2,668) one moves by more than 1e-6 kt in its Green
  Deal (ETH's FPRI, -0.0013 kt), where CAPRI fixes them (set_start_val.gms l. 140-141). Left: the processing cells of
  0.1 kt or less (not in the results store; a market dump), the positive feed bulk own effect (CAPRI's check is on
  the feed bulks' netput elasticities, which the model's feed columns, the feed products, do not have one to one).
  30 November 2026: the dairy rows do not reach the market: a two-unit carbon-tax run with them set to 0 (723
  entries) equals the run without the change in every value of the results store within 1e-7.
  2 December 2026: the processing cells of 0.1 kt or less are fixed as CAPRI's (set_start_val.gms; market/equations/
  set_start_val.py v_procQuant_fixed, their Hessian rows left out; on dev since 5ce06ad, 30 November 2026), and the
  welfare's land rows and land owners are CAPRI's (register DEP-43, 2 December 2026). Left: CAPRI's check of the feed
  bulks' own effects (calibrate_supply.gms), which acts on its feed bulks' netput elasticities; the model's feed columns
  are the feed products, not CAPRI's bulks one to one, so the check has no counterpart to port as it is.
  **Closed 3 December 2026** (the project lead: "go on with the fixes"): every other item ported or checked; that check
  is not ported (no counterpart); CAPRI's abort on the products' own effects is (coupling/hessian.py p_hessNQSupp_NEG_abort).

<a id="k199"></a>
### K199: The non-EU supply countries' feed bulks within the market solve (found 24 November 2026, fixed the same day; register DEP-54)

Found when the full Green Deal run with CAPRI's non-EU supply models (register DEP-7, plan item D2: the UK, Turkey and
the Western Balkans besides Norway) did not converge.

- **CAPRI.** feedBlk_ (arm/market_model.gms l. 972) is defined for every RMSSUP, the EU's member states and the
  non-EU countries with supply models alike: within the market solve each bulk moves with the prices of its market
  ingredients through p_feedBlkElas, measured from the supply models.
- **The model before.** The market measured these responses for the member states only (market/feed.py
  `_feed_bulk_elas` skipped every country with a non-EU market region), and `sup_feed_use` had no response term: the
  non-EU countries' bulks stayed at their supply models' within a solve and moved only between supply-market
  iterations. With Norway alone the loop still converged.
- **What it did with D2.** On a thin feed market the market's price and the supply models' bulks answered each
  other one iteration late, a cobweb. Serbia's energy-rich feed is all FENI (148.5 kt), and 147.9 of the Western
  Balkans' 150 kt FENI use are their own. The UK's and Serbia's FENE rows changed by 18-26% between Green Deal
  iterations (CAPRI's stop-rule measure, iterations 10-12) without settling, and the run was stopped by hand at its
  12th Green Deal iteration. CAPRI's Green Deal step moves the Western
  Balkans' FENI feed by +0.9% (150.1 -> 151.5 kt) at a market price +4.8%.
- **Fix (as CAPRI).** The non-EU countries' bulks respond within the solve as the member states': their measured
  responses (the market supply Hessian's FEEDBLK rows, per country), at their market region's prices against those
  their supply models saw (`feed_bulk_market_factor(..., region)` with `seen.sup_price_seen`), as `sup_feed_use`'s
  bulk factor; market/use_ad.py the same in CasADi (docs/FEED_MARKETS.md). Test: test_feed_ad.py
  `test_feed_bulks_of_the_noneu_supply_countries_respond_inside_the_market` (Norway).
- **Check.** With D2: the baseline converges in 7 loops without swings; the full Green Deal run, capped at 24
  iterations for the 2-hour limit here, follows the step reports of the run without D2 (9867411) to the 24th (Spain's
  maize 0.291% in both); every regional solve optimal. With the default (Norway only), a Green Deal probe of six EU
  units (FR52, IT20, NL22, ES51, DE21, ES41) and Norway's six, 30 iterations, with and without the fix on the same
  code: the EU units' levels within 0.005% in both the baseline and the Green Deal, and Norway's within 0.07% at the
  same baseline loop. With the fix the baseline meets CAPRI's stop rule one loop earlier (two rows still above 0.05%,
  Norway's beef 0.64% and barley 0.15%; without it five, among them Norway's protein-rich feed bulk at 0.28%), so
  Norway's final baseline levels differ by up to 0.7% (bulls) and its Green Deal levels by up to 0.9% (suckler cows in
  NO08). Neither probe met the stop rule in the Green Deal (Spain's maize still moving by 0.60% at the 30th iteration,
  in both).
- **Status:** fixed (24 November 2026).

<a id="k206"></a>
### K206: The ported baseline feed calibration at a slightly worse local optimum in five countries (found 25 November 2026)

The port of CAPRI's baseline feed calibration (m_hpdFeed and its driver, capri_mod/feed/equations/fedtrm_mod_pw.py,
fedtrm_cal_pw.py) was checked on CAPRI's 34 member states and non-EU countries with a calibration file
(tools/check/check_fedtrm_cal_2030.py, against sim_ini_21730's v_feedInpCoeff). Every feed input coefficient is within
1% of CAPRI's; within 1e-4 are at least 95% of the cells in 29 of them, and 69% in Portugal, 76% in Turkey, 83% in
Bulgaria, 91% in Spain and 95% in the Czech Republic (the largest deviation 0.85%, a Greek unit).

The estimation is not convex. Portugal from two starts:
- from the priors (CAPRI's start without a restart point, fedtrm_cal_pw.gms l. 398-420): objectives PT000000 -5.21868,
  PT100000 -5.78628;
- from CAPRI's own solution (as CAPRI's restart from an earlier baseline would start, l. 635-636): -5.21824 and
  -5.78565, higher, with 77% of the cells within 1e-4 of CAPRI's.
So the start from the priors ends at a slightly worse local optimum, and CAPRI's point is not exactly a stationary point
of the port either (IPOPT moves from it). Whether CAPRI's own baseline started from a restart point (a mefed file of an
earlier baseline, p_fedtrmHasIniPoint) is not known; the material has none.

- **Effect:** the 2030 rations once the projection builds them from the port (not yet), by at most about 1% per
  coefficient
- **In 9t:** -
- **Status:** **narrowed** (10 December 2026). Since test/fixes-dec8 33b33645 an aggregate's repeat solves start from
  the previous solve's point (fedtrm_mod_pw.WARM_RESOLVE_OPTIONS; the project lead's OK, 10 December) and a solve IPOPT
  ends short of feasibility continues from its point (WARM_RESTART, as CONOPT does): the share of cells within 1e-4 of
  CAPRI's BG 82.7% to 99.5%, PT 68.5% to 80.7%, ES 90.5% to 93.9%, IT 98.1% to 97.9%; CZ (95.0%), TUR (75.8%) and the
  others unchanged; every cell still within 1% (tools/check/check_fedtrm_cal_2030.py on every member state). Left: PT,
  ES, CZ and TUR. Not a porting error found; IPOPT's local optimum against CONOPT's on a non-convex estimation (the
  module's departure). A second start keeping the better objective was tried on CAPREG's base-year feed (10 December):
  it moved the results further from CAPRI's (better optima than CAPRI's start reaches), so it is not used.

<a id="k207"></a>
### K207: CAPRI's other animals (OANI) are not in the model's income (found and fixed 26 November 2026)

Found by tracing income I1's level check per activity (the mini-EU baseline of 65e1e97, SupplyResult.income's MGVA per
unit x level, against CAPRI's 2030 reference at its solution: dataOut with the empty second key, MGVA x LEVL per
activity, deflated by 1.019^13 to 2017 money; a check only). dataOut's "CUR" key is the yield decomposition's
(reports/yield_change_decomp.gms l. 162-165, 274-280), not the solution's income. Of the 20 units' 1,704 EUR million
below CAPRI's EAAG MGVA (36,654 against 38,358):

- 1,305: CAPRI's other animals (OANI), in Denmark 555, IR01 121, FI19 117, IT40 107, PT18 77, NL22 77. CAPRI keeps
  OANI fixed at its data level (sets.gms l. 2317-2320 FACT = MFCACT + OANI; supply/prep_sim.gms l. 250-251
  v_actLevl.FX = DATA(FACT, "LEVL", "Y")), with no feed (feed/req_or_man_fnc.gms l. 1472: DATA(RS, "OANI", FOUT) = 0)
  and few inputs: in Denmark at 2030 a level of 0.883 (an index), per unit TOOU 812,161, TOIN 9,865 (all RESTI) and
  MGVA 802,296 EUR. The model lists OANI among CAPRI's fixed activities and holds its yields, costs and prices per unit
  (yields.csv, variable_costs.csv, producer_prices_regional.csv), but no level: animal_numbers.csv has no OANI column,
  so it is at 0 in every region.
- 311: the mitigation options' net cost the model books at the base shares (mitiI - mitiO); CAPRI's reference has
  ghgAbatement off, so it has none (claude/income_i1_progress_2026-11-25.md).
- 53: CAPRI's EAAG MGVA above the sum of its activities' MGVA x LEVL (Denmark 51, Croatia 12).
- 35: the rest, the activities' net. Within it the crops' margins are lower (soft wheat -200, barley -126, maize -116,
  rape -69; FR24 soft wheat 440 EUR per ha against CAPRI's 527) and the fodder crops' (other fodder +335, fodder maize
  +104) and animals' higher (dairy cows +136, fattening pigs +79, calves +59). The crops' gap is about CAPRI's
  secondary product revenue (SREV = TOOU - MREV, reports/aggreg_res_data.gms l. 281-282): over the 20 units soft wheat
  192, maize 113, barley 110, rape 72 EUR million. It was first read here as the straw's value; it is the crop
  residues' nutrients (MANN, MANP, MANK at their unit values: K212), CAPRI's straw being worth zero at its 2030
  reference (K211). So the split by activity differs from CAPRI's, the region's total much less. The items behind the
  split are income I2's.

With OANI and the options' cost the 20 units' income would be 0.998 of CAPRI's (38,270 against 38,358).

Two forms of the fix:
- (a) CAPRI's: OANI in the supply model at its data level (CAPREG's 2017 LEVL for the base year, sim_ini_21730's 2030
  LEVL for the 2030 runs), with its revenue and input cost per unit, a constant in the objective; the animal code paths
  that CAPRI does not apply to OANI (feed, manure, emissions, livestock units, the herd totals) skip it.
- (b) The income report adds OANI's MGVA x LEVL from CAPRI's data at the simulation start, outside the supply model.
  For the solution the two are the same (a fixed column adds a constant to the objective); (b) is a departure in form,
  to be registered. A scenario moves OANI's income in CAPRI only through its input prices (its level is fixed); not
  checked on a CAPRI scenario run.

**Fixed** with (a) (the project lead, 26 November 2026: "as capri"): OANI's level in the herd table (animal_numbers.csv,
CAPRI's 2017 LEVL from CAPREG's dumps, tools/build/build_capri_base.py; the 2030 runs move it by the trajectory's
herds factor, CAPRI's 2030 over 2017 LEVL, Denmark 0.883); the supply model holds it fixed (the fixed rows of
FIXED_ACTIVITIES, as before at zero) with its revenue per unit as YILD x UVAG (SupplyModule.OTHER_ANIMALS: CAPRI's
OANI has one output; no TOOU or MREV table), its input cost and premium per unit from the crop-style tables, no feed,
manure or emissions (none of those tables has OANI), its output in gross_output (level x YILD). The producer surplus
keeps the fixed activities' columns out of PMPLevl (CAPRI has no PMP terms for FACT; register DEP-55). The straw is
K211, the crops' residue nutrients K212.

Measured on the mini-EU Green Deal pair (20 units, EUR million, 2017 money; the run of the fix against 3e5eced's):
OANI's income 1,304.4 at the baseline (Denmark 555.1, IR01 121.0, FI19 116.6, IT40 107.4, PT18 77.4, NL22 76.7),
1,303.7 in the scenario; the baseline's MGVA 37,958 (36,654 before; CAPRI's 38,358), its other activities' levels
unchanged. The baseline's PMPLevl +1,291 (54,491 to 55,782) and agProdSurplus +2,595: the other fixed activities'
columns' terms (OCRO, OIND, NURS, FLOW, OOIL) now kept apart in obj_fixed, whose 2,595 are those 1,291 and OANI's
margin. The Green Deal's changes: MGVA -1,524.4 (-1,519.7: K209 and OANI's -0.7), PMPLevl -41,207 (-41,215),
agProdSurplus -42,707 (-42,710); the account by item's MGVA within 0.026 of the activity-based (0.010 at most per
unit).

- **Effect:** the reported income's level (3.4% of the mini-EU baseline's), the welfare table's MGVA and ProfitAgr; not
  the model's solution
- **In 9t:** -
- **Status:** **fixed** (the straw: K211; the crops' residue nutrients: K212)

<a id="k220"></a>
### K220: The pesticide module skipped grain maize, wine and CAPRI's single-technology crops (found and fixed 29 November 2026)

Found by the income's check of the module (Denmark's Green Deal with supply.pest_disagg "agg5", 28 November 2026: the
accounts' PLAP was left on CORN, OCRO, NURS, FLOW and OOIL). Two causes in the regional model's pesticide spec
(capri_mod/supply/pesticides.py) and its data adapter:

- pesticide_par_2030.csv and pesticide_margins_2030.csv hold CAPRI's activity codes (tools/build/
  build_pesticide_calibration_2030.py), and the spec matched them against the model's: CAPRI's MAIZ (grain maize) and
  TWIN (wine) are the model's CORN and WINE (capri_data/codes/model_activities.csv), so the module left both out in
  every region. The loader now takes the model's codes (data/loaders.py _pesticide_tables, CAPRI_TO_MODEL_ACTIVITY).
- the spec took the technologies T1 and T2 only; the crops without CAPRI's split carry its mean technology T
  (capmod.gms l. 247-250: FLOW, NURS, OCRO, OIND, OOIL, GRAE, GRAI in the data), and CAPRI's pestiUse_ and yldPestFac_
  run over every (MCACT, A) with a level (supply_model.gms l. 4354-4398). The spec now takes T where a crop has no
  split, with its whole level (share 1, no mix column).

So under the Green Deal's cut of the applications (pest_change_factor_greendeal on every cell) these crops had neither
the cost saving nor the yield factor's damage; their PLAP stayed in the margin (register DEP-62), as before for every
crop. The income now takes PLAP out of every crop under the module, CAPRI's PACT_TO_I without PLAP (sets.gms l.
5365-5368): a crop without pesticide data keeps no plant protection input, as CAPRI's (capri_mod/income/
pesticide_items.py).

Tests: capri_mod/tests/test_pesti_supply.py (the loader's codes; the mean technology in the spec),
capri_mod/tests/test_pesticide_income.py (PLAP out of a crop without module terms).

<a id="k259"></a>
### K259: the entitlement row's multiplier at the calibration point (found and fixed 5 December 2026)

Found in the Green Deal check of Latvia's soft wheat (KB plans/validation/GD_GAP_INVESTIGATION_2026-12-05.md section 13;
LV000000 at CAPRI's Green Deal prices: soft wheat -12.9% against CAPRI's -4.5%). In the 2030 reference the eligible area
of every region equals its entitlement limit (226 of 226: the limit is the crops' trend level, CAPRI's calibration
level), a kink where the row's multiplier can be anything in [0, cut]. The model left the row out of its calibration
(capri_mod/supply/nlp.py, "the row's multiplier zero, as in CAPRI's PMP terms, prep_sim_pmp_terms.gms l. 166"; that line
is the objective's start value, not the calibration), so its multiplier at the base was 0 everywhere. CAPRI's
calibration model holds the row,

    MODEL m_capMod
    /
$   include 'supply/supply_model_e_list_linear.gms'
                 /;

(supply/supply_model.gms l. 5447-5450; sumEntl_ and overShotEntl_ in that list, supply_model_e_list_linear.gms
l. 80-81; solved in supply/calibrate_supply.gms l. 135, def_endCut.gms included by the CAP base scenario files), and its
PMP constants are the activities' marginals of that solve (supply/define_const_pmp_param.gms l. 61-62): the multiplier its
solve took at the kink is in them, and its reference, which reproduces the calibration point, reports it (D_sumEntl):
the cut in 13 regions (BG010000, DK000000, EL120000, ES420000, ES430000, FR210000, FR720000, HU320000, LV000000,
PL110000, PL310000, PL410000, RO050000), part of it in FR220000 (149.47 of 151.48 EUR/ha in the model's money) and
SE020000 (3.46 of 101.98), about 0 in the others.

- **Effect:** in the Green Deal both models pass the limit (overshoot > 0, the multiplier the cut); in those 15 regions
  the model's crops lost the cut at the margin (LV 54.8, DK 167.2, ES420000 92.4 EUR/ha), CAPRI's nothing. At CAPRI's
  prices (LV000000, DK000000, ES420000) the fix gives the summed absolute activity gaps against CAPRI's changes LV
  114.5 -> 120.7 kha (SWHE -46.1 -> -32.6, OATS 18.2 -> 26.3), DK 49.8 -> 38.4, ES420000 131.6 -> 135.7 (BARL -36.2 ->
  -16.0, PULS 31.3 -> 46.8): the entitlement term moves as CAPRI's, the three regions' total about unchanged (295.9 ->
  294.8); the rest of their gaps is the N block (section 13).
- **Fix (5 December 2026, local):** tools/build/build_entitlement_dual.py writes CAPRI's multiplier at its 2030
  calibration point (its reference's D_sumEntl over the 2030 deflator, as the land rents at the same point,
  build_land_rents.py) to baselines/capri_greendeal_ref/1730/policy/cap14_entitlement_dual_2030.csv;
  capri_mod/supply/entitlements.py cal_dual reads it; policy._entitlement_columns sets ev.entl_cal_dual (at most the cut);
  nlp.py keeps the row in the calibration where it is given, and regional_nlp/calibration.py fixes its multiplier at it
  (the eligible crops' linear terms carry it, the overshoot's bound takes cut - multiplier). Setting
  supply.entitlement_cal_dual: "capri" (default), "zero" (until 5 December 2026). Departure kept: CAPRI's value is read
  from its reference's results (its calibration's degenerate choice, which no rule of its code gives). Test:
  test_the_entitlement_row_keeps_capris_calibration_multiplier (PL110000: the row's dual at the base the cut, the base
  reproduced).
- **Status:** fixed (local, 5 December 2026); the EU effect to be measured in the next cloud run.

<a id="k258"></a>
### K258: the landscape floor sized on the region's land data, not on the baseline's UAAR (found and fixed 5 December 2026)

Found in the Green Deal land check (KB plans/validation/GD_GAP_INVESTIGATION_2026-12-05.md section 12): in ckpt15r the
set-aside (VSET, FALL) and the idled histosols add up to less than CAPRI's FALL.FLOOR in 59 of the 213 EU regions, by
38.3 kha in all, all of them where the model's floor binds (BG010000 99.0 kha against CAPRI's 101.5, AT120000 98.2 against 100.1,
FR530000 155.9 against 157.1). A probe of the floor's inputs (check_supply_gd.py with a hook on _build_constraints,
BG010000 and AT120000) gave the cause: CAPRI sizes the floor on its baseline run's UAAR,

    data(ru,"FALL","FLOOR","%simy%") $ p_baselineDataout(ru,"","UAAR","LEVL","%simy%")
      = %lndscpTarg%/10*p_setAsideTarget(ru) * p_baselineDataout(ru,"","UAAR","LEVL","%simy%")
        + p_baselineDataout(ru,"","SETF","LEVL","%simy%");

(pol_input/greendeal/landscape.gms l. 54-57; p_baselineDataout is the baseline's DATAOUT, greendeal_scenarios.gms
l. 120-123), the model on the region's land data: ARABLE + PERMANENT + GRASSLAND + FALLOW of land_availability.csv,
which at the base year equal CAPRI's 2017 UAAR but at 2030 are projected by the reference's trajectory factors (capri_mod/
projection/projection_module.py) and no longer match CAPRI's 2030 UAAR: BG010000 1030.8 against 1072.8 kha, AT120000
837.3 against 866.1. The member states' missing shares (p_setAsideTarget) and SETF were CAPRI's.

- **Effect:** a floor lower than CAPRI's where the land data fall below the UAAR (higher where above), in the Green Deal
  runs; with the floor binding, less fallow and idled histosol (EU in ckpt15r: VSET -88, FALL -70 kha against CAPRI;
  not all of it from this). The fallow's upper bound under the floor (0.5 x UAAR per technology) was on the same land
  data (generous, not binding).
- **Fix (5 December 2026, local):** capri_mod/supply/equations/greendeal/landscape.py p_baselineDataout_UAAR: the land
  types without slack (ARAC, GRAS, FRUN, whose sum is CAPRI's UAAR) at the land market's base areas, the calibration
  point the baseline reproduces (equal to CAPRI's 2030 UAAR within 1e-11 kha in all 236 regions; the model's own 2030
  baseline reproduces them but in NL410000, 5.2 kha, and four Turkish regions, 1.1-1.6 kha); a region without
  land-market data takes its crops' base areas. The floor and the fallow's bound use it (constraints.py). Departure kept:
  the base for the baseline's result; CAPRI's fallow bound takes the solve's current UAAR. Test:
  test_landscape_floor_is_sized_on_the_baselines_uaar.
- **Check:** BG010000 and AT120000 at CAPRI's Green Deal prices (tools/check/check_supply_gd.py): the floors 101.538
  and 100.103 kha, CAPRI's; FALL 93.39 -> 95.79 kha (CAPRI 95.93) and 57.12 -> 58.77 (CAPRI 58.76).
- **Status:** fixed (local, 5 December 2026); its effect on the Green Deal pair to be measured in the next cloud run.

<a id="k257"></a>
### K257: a region's environmental indicators failed where its solve had no member herds (found and fixed 5 December 2026)

Found in the K253 tests (test_capri.py: test_ammonia_options_stay_at_their_base_shares_in_the_2030_baseline and
test_milk_for_feeding_is_capris_balance warned "environmental indicators failed for IT200000 / ES410000:
KeyError('DCOW') - region left out of the table"; the same warning in a run of 4 December 2026, so older than K253).
In a projected year (the cattle members' profiles, data["ration_members"], are the projection's) a regional model's
first solve has no dairy, bull and heifer split columns: they wait for that solve's duals
(capri_mod/supply/livestock.py _dairy_calibrate_from_duals), so the solve has no member herds
(SupplyResult.member_levels None) and the environmental accounts report the animal as itself (member_emissions.py
_activity_heads: {"DCOW": heads}). The manure CH4's member factors were then looked up for the member "DCOW" in the
profile (DCOL, DCOH): KeyError, caught by run_all_regions, which left the region out of the environmental table.

- **Effect:** only a run whose reported solve is a region's first one: a one-loop run (the tests), or a region solved
  once. A run of several loops reports a later solve, with the member herds (the six-unit Green Deal pair of 5
  December 2026 has no such warning in its logs).
- **Fix (5 December 2026, local):** capri_mod/environmental/member_emissions.py takes the members' own manure CH4
  factors only where the solution's heads are the profile's members; an animal reported as itself keeps its own factor
  (the members' at their base shares, as the split columns' z = 0 at the calibration). The test above checks that
  IT200000 is in the environmental table.
- **Status:** fixed (local, 5 December 2026)

<a id="k256"></a>
### K256: three builders' committed files are not their builders' output (found 4 December 2026)

Found by the builder audit of the renames (tools/check/reproduce_builders.py on all 187 invocations; KB
plans/dep9/renames/RENAMES_S2_S3_2026-12-04.md); the same result at 904c057, before the renames (--only on these
builders), so not caused by them:

- 2017/supply/winter_cover_share.csv: build_cover_crops writes 250 more rows, NECR in every region (share 1.0, share0
  0.0); the committed file has none (NECR a model crop since 27 November 2026).
- baselines/capri_greendeal_ref/1730/supply/pmp_capri_2030.csv and pmp_recipe_2030.csv: build_pmp_capri_2030 writes
  119 more rows, NECR's diagonal term in 119 regions; the common rows equal within 3.5e-12.
- sources/intermediate/baseline_pmp/recipe_2017_quad_techn and recipe_2030_quad_techn: build_pmp_recipe's output
  differs in 872 of 30,379 cells (up to 97%; national rows such as AT000000's cereals): an input or the builder
  changed after the tables were written; not traced.

- **Effect:** not measured. NECR is a fixed crop (K138), so its PMP term may not act; its winter cover share enters
  winterCover_'s crop set; the recipe PMP is an alternative PMP source (whether a default run reads it: to check).
- **Fix (4 December 2026, local):** the five files rebuilt with their builders: winter_cover_share.csv +250 NECR rows
  (share 1.0, share0 0.0); pmp_capri_2030.csv and pmp_recipe_2030.csv +119 NECR rows each, the common rows within
  8.8e-11 of the committed ones; recipe_2017_quad_techn and recipe_2030_quad_techn rewritten (pmp_recipe_2017.csv,
  built from them, unchanged). Which change of input or builder made the 872 cells differ is not traced: the inputs
  are older than the tables' commit, build_pmp_recipe.py changed on 11 November 2026. The recipe tables feed
  supply.pmp_source "recipe" only; a default run reads CAPRI's terms (pmp_capri_<year>).
- **Effect (the three fixes together, K254-K256):** the 20-unit Green Deal pair of 97dbe31 against the renames' run (24 iterations both): the Green Deal's activities, production and prices within 1.2e-8, 1.3e-8 and 6.3e-7 relative, the regional activities, feed and environmental items within 3.4e-7, 8.4e-7 and 1.6e-7; the baseline's activities and production within 4.0e-8, the regional activities 1.6e-6, the environmental items 4.4e-6, the feed 8.7e-6 except two cells: PT180000's poultry FENE (0.00121 -> 0.00110 t per head, 8.8%) and AT330000's fodder dual of FROO (26.5006 -> 26.4975, 1.2e-4) (scratchpad fix254/effect.py; KB plans/year2040/k253/K253_PLAN_2026-12-04.md section 11). The full EU in the next cloud job's run.
- **Status:** fixed (local, 4 December 2026)

<a id="k255"></a>
### K255: the elasticities named 1717 are CAPRI's copy of its last baseline calibration (found 4 December 2026)

CAPRI's baseline calibration writes its results twice, under the simulation year and under the base year:
arm/trim_elas.gms l. 2184-2185 (elas_2_%BAS%%SIM% and elas_2_%BAS%%BAS%, the same symbols) and arm/define_land_params.gms
l. 1424, 1442 (data_market_%bas%%sim% and data_market_%bas%%bas%). The files named 1717 of an installation are
therefore the copies of its last calibration; CAPRI's ex-post simulation (SIM = BAS) reads them and recalibrates the
constant terms and the GL commitments at the base data (KB plans/year2040/k253/K253_PLAN_2026-12-04.md sections 7-8).
On the project lead's installation the last calibration is the 2050 one: the project lead's data_market_1717defaulta.gdx
(4 December 2026) has the bytes of data_market_1750defaulta.gdx, and elas_2_1717defaulta (7 November 2026) the META
of a calibration for 2050 and elas_2_1750's GL terms.

- **Effect:** tools/build/build_capri_supply_elas_market.py reads that file's p_elasSupp (p_elasSupp.txt, described as
  CAPRI's 2017 calibration) into 2017/supply/capri_supply_elas_market_1717.csv (the livestock elasticities of
  capri_mod/supply/capri_pmp.py's elasticity table) and 2017/market/supply_elas_eu.csv (the EU rows' own-price
  anticipation in capri_mod/market/supply.py), which the 2030 runs read; CAPRI's 2030 simulation reads elas_2_1730's.
  The EU member states' 714 own-price entries: 0.24% apart at the median, 2.4% at the 90th percentile, 11.5% at most.
  The base-year inputs built from the same file (K252: the welfare terms' Hessians, the biofuel processing Hessian of
  2017; the crushing elasticities of 2017) took what CAPRI's ex-post simulation reads on that installation; by the
  project lead's choice (b) (below) they take CAPRI's 2030 calibration's since 4 December 2026 22:22.
- **Fix (4 December 2026, local):** each run reads the elasticities of its year (capri_mod.data.inputs.sim_name), listed
  with the year's inputs (sim_year_inputs.py SIM_YEAR_INPUTS and BASE_RUN_INPUTS, so a run without them stops naming
  them): supply/capri_supply_elas_market_<year>.csv (capri_pmp.LIVESTOCK_ELAS_FILE: the livestock elasticities, which
  act on the animals CAPRI's PMP terms do not cover; 3 region-animal pairs with a herd in a default run by the 2017
  herds), market/supply_elas_eu_<year>.csv (market/supply.py, supply_system_ad.py) and market/supply_elas_region_
  <year>.csv (build_supply_elas_nonEU.py --year, weighted with the year's CAPRI production). The 2030 ones from
  elas_2_1730defaulta's p_elasSupp on the raw set (tools/build/build_capri_supply_elas_market.py --year 2030; the
  extract kept in sources/raw/capri/results/elas_2_1730defaulta/supply_elas_2030.parquet), the 2017 ones byte-identical
  under the year's name (capri_supply_elas_market_1717.csv, supply_elas_eu.csv, supply_elas_region.csv until then).
  The EU medians of 2030 against 2017's: 0.23% apart at the median of the 34 commodities, 3.3% at most (MILK 0.574
  against 0.556), EGGS +2.2%, PORK -1.7%. The young animals' elasticities (capri_supply_elas_young_1720.csv, CAPRI's
  2020 member-state files) are unchanged: elas_2_1730 has none.
- **The base year's (the project lead's choice (b), 4 December 2026 22:22; K253):** the 2017 files from CAPRI's 2030
  calibration's p_elasSupp too (tools/lib/_calibration.py), not from the "1717" copy, whose year depends on the
  installation's last calibration (2050's on the project lead's): capri_supply_elas_market_2017.csv and
  supply_elas_eu_2017.csv now equal the 2030 ones, supply_elas_region_2017.csv is the 2030 calibration's weighted with
  CAPRI's 2017 production. p_elasSupp.txt is no longer read.
- **Effect (the three fixes together, K254-K256):** the 20-unit Green Deal pair of 97dbe31 against the renames' run (24 iterations both): the Green Deal's activities, production and prices within 1.2e-8, 1.3e-8 and 6.3e-7 relative, the regional activities, feed and environmental items within 3.4e-7, 8.4e-7 and 1.6e-7; the baseline's activities and production within 4.0e-8, the regional activities 1.6e-6, the environmental items 4.4e-6, the feed 8.7e-6 except two cells: PT180000's poultry FENE (0.00121 -> 0.00110 t per head, 8.8%) and AT330000's fodder dual of FROO (26.5006 -> 26.4975, 1.2e-4) (scratchpad fix254/effect.py; KB plans/year2040/k253/K253_PLAN_2026-12-04.md section 11). The full EU in the next cloud job's run.
- **Status:** fixed (local, 4 December 2026)

<a id="k254"></a>
### K254: the feed rations' share rules look the herds up under the model's codes in CAPRI's herd table (found 4 December 2026)

Found in the renames of 4 December 2026 (register DEP-9, the sets plan's S2-S3). capri_mod/feed/ration.py
RationModel._contexts computes CAPRI's data-driven share rules' inputs (the regions' fodder energy shares, fibre_share;
the member states' dry-matter share of other feeds, foth_max) from the base rations weighted by the 2017 herds, read from
2017/supply/animal_numbers.csv, which keeps CAPRI's herd codes (DCOW, SCOW, BULF, HEIF, CALV, PIGS = the sows, PIGF, HENS,
POUL = all poultry, SHGM, SHGF), by the model's animal code. The heifers (the model's HFRS), the laying hens and the
poultry for fattening (the model's LAYS and BROI until the renames) found no column and counted 0; the sows found
CAPRI's PIGS by their former name.

- **Effect:** the heifers' rations are left out of the regions' fodder energy shares and of the member states' dry
  matter, and the hens' and broilers' rations out of the member states' dry matter, so the fibre-rich minimum shares and the other-feeds maximum
  differ from those of the full herds. Not measured yet.
- **Until the fix:** the renames kept the lookup as it was (ration._HERD_COL_AS_BEFORE: the sows under PIGS, the hens
  and the poultry for fattening under their former codes, which name no column), so the renames changed no number.
- **Fix (4 December 2026, local):** RationModel._contexts reads the herds of the supply base,
  capri_mod/data/loaders.load_regional_animal_numbers (CAPRI's herd table under the model's codes through
  HERD_ALIASES, as tools/build/build_fodder_balance.py does; poultry in 1000 head); _HERD_COL_AS_BEFORE removed. The
  same family as K215 (the young animals' base net exports, fixed 28 November 2026).
- **Effect (the three fixes together, K254-K256):** the 20-unit Green Deal pair of 97dbe31 against the renames' run (24 iterations both): the Green Deal's activities, production and prices within 1.2e-8, 1.3e-8 and 6.3e-7 relative, the regional activities, feed and environmental items within 3.4e-7, 8.4e-7 and 1.6e-7; the baseline's activities and production within 4.0e-8, the regional activities 1.6e-6, the environmental items 4.4e-6, the feed 8.7e-6 except two cells: PT180000's poultry FENE (0.00121 -> 0.00110 t per head, 8.8%) and AT330000's fodder dual of FROO (26.5006 -> 26.4975, 1.2e-4) (scratchpad fix254/effect.py; KB plans/year2040/k253/K253_PLAN_2026-12-04.md section 11). The full EU in the next cloud job's run.
- **Status:** fixed (local, 4 December 2026)

<a id="k253"></a>
### K253: files of the base year's folder carry CAPRI's 2030 values (found 4 December 2026)

Found tracing K252 (c) (KB plans/year2040/K252C_BASE_YEAR_INPUTS_PLAN_2026-12-04.md, section 4c). The inputs named with
the simulation year are listed and checked (capri_mod/data/sim_year_inputs.py, K252), but the base year's folder
capri_data/2017 has files whose builders read CAPRI's 2030 run: by the pipeline's trace 83 files of 44 builders (KB
plans/year2040/k252c/base_folder_2030_sources.csv; an upper bound: the trace lists a builder's sources, not each
output's, and build_bilateral_market's 2017 files come from CAPRI's 2017 market). A one-unit base-year run (DK000000,
strace of the files opened) opens 82 of them. Among them: the market's GL demand system at CAPRI's 2030 calibration point
(gl_demand_goods.csv, gl_demand_b.csv, gl_demand_regions.csv: data_market_1730 and elas_2_1730 at CAL), the NQ
Hessians of processing, dairy and the non-EU supply and feed (elas_2_1730), the feed bulks (CAPRI's 2030 market
solution), and the mitigation options' costs (CAPRI's 2030 prices and cost savings).

- **Effect:** a base-year run takes these with the base year's data (with K252); a run at another simulation year
  (2040) would take them silently, since they are not named with the year and the check of the year's inputs does
  not see them. A 2030 run takes them at their year.
- **To do:** classify each file (of the year or not; read by which runs), then name the year's ones with it and add
  them to the year's inputs (Y2 for 2040, K252 (c) for the base year).
- **Classified (4 December 2026, 17:43-18:25; KB plans/year2040/k253/K253_PLAN_2026-12-04.md and
  K253_CLASSIFICATION.csv):** 77 files of 43 builders at b287424 (the K252 files named _2017 left out). Which runs read
  them: a tripwire (every capri_data file opened, by the load or the run, and the data keys read; KB
  plans/year2040/k253/tripwire.py) on a one-unit base-year run (projection.sim_year 2017) and a one-unit 2030 Green
  Deal: both open 76 of the 77 (feed_cal_content.csv is a builder's intermediate). By content: 65 hold CAPRI's 2030
  run with no year in their name or columns (the market's terms at CAPRI's 2030 calibration point 38, the mitigation
  options' and the N cascade's terms at CAPRI's 2030 levels, prices and ini runs 22, the NH3 factors, N deposition and
  histosols 4, plant protection's yield growth to 2030 1), cover_crops.csv mixed (the catch-crop share by year, its
  cost at CAPRI's 2030 unit values), 4 by year (base-year and _2030 columns: cattle and dairy intensity, labour,
  set-aside), 7 of no year or of the base year (the manure P and K coefficients are CAPREG's 2017, not 2030's as the
  trace suggested) or to check (armington_rho, winter_cover_share).
- **Done (4 December 2026, local):** the 66 (65 + cover_crops.csv) declared as the base folder's files of CAPRI's 2030
  run (capri_mod/data/sim_year_inputs.py BASE_FOLDER_OF_THE_YEAR, BASE_FOLDER_YEAR 2030): a projection to another year
  stops naming them with its missing inputs (check_sim_year_inputs, base_folder_of_another_year), and a base-year run
  says in its log that it takes them. Every result unchanged (nothing is read differently); test_sim_year.py
  test_the_base_folders_files_of_capri_s_2030_run_stop_another_year. Not moved: each file moves to its year's folder,
  named with the year, when its counterpart of another year is built (KB plan section 2: about 750 references by
  name, done once per file with its counterpart).
- **The GL food demand (4 December 2026, local; KB plans/year2040/k253/K253_PLAN_2026-12-04.md sections 7-12):** the
  first of the market's 38. CAPRI's ex-post simulation keeps its elasticity file's GL b terms and re-fits the
  commitments at its point, DATA_CAL "BAS" (arm/load_cal.gms l. 170-245; arm/prep_market.gms l. 749,
  recalibrate_commitments.gms, m_trimGLCommits), which the model's DemandMixin._gl_refit ports. So
  tools/build/build_gl_demand.py --year 2017 writes gl_demand_{goods,b,regions}_2017.csv in capri_data/2017/market,
  and the 2030 files moved to baselines/capri_greendeal_ref/1730/market as gl_demand_*_2030.csv (byte-identical);
  the market reads the run's year (sim_name), listed with the year's inputs. Which elasticity file: CAPRI's ex-post
  reads the "1717" copy of the installation's last calibration, 2050's on the project lead's (K255); its b terms at
  the 2017 point gave own-price elasticities of median -1.03 after the re-fit (5-95%: -3.29 to -0.24), the 2030
  calibration's -0.65 (-1.88 to -0.21), the 2030 terms at their own point -0.50. The project lead's choice (b), 22:22:
  the base year's market terms from CAPRI's 2030 calibration (tools/lib/_calibration.py), as CAPRI's ex-post gives
  them on an installation whose last calibration was 2030; applied to every base-year input taken from an elasticity
  file: the GL demand, the welfare base's NQ Hessians (welfare_base_2017.csv), the biofuel processing Hessian
  (biofuel_market_2017.csv), the crushing elasticities (crushing_parameters_2017.csv) and the supply elasticities
  (capri_supply_elas_market_2017.csv, supply_elas_eu_2017.csv, supply_elas_region_2017.csv; K255). Checked
  (glchk.py, MarketModule at projection.sim_year 2017): the re-fit reproduces CAPRI's human consumption at the point
  within 1.8e-11 in the 80 behavioural regions, the supernumerary income stays positive, the commitments' largest
  relative move per region median 5.95. The 2030 runs are unchanged.
- **Also at the base year's point (4 December 2026, local):** use_components and processing_seeds (Data_CAL "BAS" in
  place of "CAL"; the 2030 files moved under the year's name, byte-identical but for use_components' row order, the
  renamed codes sorted). 61 files left in BASE_FOLDER_OF_THE_YEAR.
- **The processing demand functions (5 December 2026, local):** processing_nq_hessian and processing_nq_base by year:
  the base year's with the Hessian of the 2030 calibration (choice (b)), the Armington prices, processing and use at
  Data_CAL "BAS", P_INPE at the base year (DATA "BAS" x p_inflationFactor = p_infl**0, arm/market1.gms l. 254,
  capmod.gms l. 680: 1); the 2030 files moved under the year's name, byte-identical. 59 files left.
- **The dairy blocks (5 December 2026, local):** the EU member states' (dairy_processing, dairy_hessian,
  dairy_eu_balance, dairy_eu_demand_elas) and the non-EU regions' (dairy_world_processing, _hessian, _demand_elas) by
  year: the base year's from CAPRI's ex-post market solution (market_base_1717, the 2017 calibration run's dataOut:
  quantities, contents, prices at Data_CAL "BAS") with the 2030 calibration's p_hessNQDairy, p_ElasDem and
  p_hessNQSupp(MILK); the fat and protein balances close (worst 9.7e-8 outside the EU). 52 files left.
- **Sugar processing, the processing yields and the EU market supply functions (5 December 2026, local):**
  sugar_processing and processing_yields by year, the base year's at sim_ini_21730's DATA "BAS" (CAPRI's ex-post
  market solution market_base_1717 has no GROF of sugar beet, olives and paddy rice; the kept extracts
  sim_ini_21730/sugar_processing_bas.parquet and processing_yields_bas.parquet); eu_market_supply_nq and
  eu_market_supply_base by year, the base year's with the 2030 calibration's p_hessNQSupp (choice (b)), the member
  states' producer prices and production at Data_CAL "BAS" and INPE of market_base_1717 (2017: 1). The 2030 files moved
  under the year's name, byte-identical but eu_market_supply_base_2030.csv's row order (the file predated the codes'
  renames of 4 December, sorted now by the new codes; content identical). The base year's EU production has 1,201
  member state x product values against 2030's 1,202 (biodiesel in Cyprus and Slovenia at "BAS" only; Estonia's
  biodiesel, Slovenia's DDGS and sunflower at "CAL" only). 48 files left.
- **The non-EU feed energy balance and feed functions (5 December 2026, local):** noneu_feed_energy and noneu_feed_conv
  (build_feed_energy.py) and noneu_feed_nq, noneu_feed_base, noneu_feed_totals (build_noneu_feed_nq.py) by year. The
  base year's feed conversion factors are fitted at Data_CAL "BAS", as CAPRI's market data calibration fits them there
  too (arm/calibrate_market_data.gms l. 1112: feed_conv.gms BAS; l. 1752 CUR): within 5.8e-7 of CAPRI's own
  pv_feedConv "BAS" (the 2030 fit within 1.1e-3 of pv_feedConv "CUR", Paraguay's sheep and goat meat the worst, 4 kt of
  output); the feed functions with the 2030 calibration's p_hessNQFeed (choice (b)) on the feed, Arm1 and FEDE prices at
  "BAS" and INPE 1 (p_infl ** 0, arm/market1.gms l. 254): their elasticities at the base point are 1.11 times the 2030
  calibration's p_ElasFeed at the median (5-95%: 0.47 to 2.60). The 2030 files moved under the year's name,
  byte-identical but noneu_feed_totals_2030.csv's row order (re-sorted by the renamed codes; content identical; the
  same for noneu_market_supply_nq.csv, retraced for its input's new name). 43 files left.
- **The non-EU market supply functions and land block (5 December 2026, local):** noneu_market_supply_nq,
  noneu_market_prod, noneu_land_market and noneu_land_mnl by year (build_noneu_market_supply_nq.py --year). The base
  year's supply functions with the 2030 calibration's p_hessNQSupp (choice (b)) on the producer prices, support and
  FEDE at Data_CAL "BAS", INPE 1 of market_base_1717: their elasticities at the base point are 0.99 times the 2030
  calibration's p_elasSupp at the median (5-95%: 0.50 to 1.75). The land block at CAPRI's ex-post market solution
  (market_base_1717: each land type's LEVL and rent D_AREA at 2017, ARTO and INLW), which matches Data_CAL "BAS" (the
  agricultural land against PROD exactly, the free rents against PPRI + PSEd within 3.9e-15, the six types summing to
  ARTO - INLW within 4.2e-15), with the 2030 calibration's p_bLu. **The model's choice:** the MNL constants p_aLU
  re-fitted at that point in CAPRI's own form (arm/trim_elas.gms l. 432: log share - sum p_bLu x rent), since CAPRI's
  ex-post constants (its sim_ini at the base year) are in no file in hand: CAPRI's market1.gms copies p_aLU "CAL" to
  "CUR" only outside the ex-post branch (l. 663-686), and the 2030 constants would not give the 2017 land at the
  2017 rents (they differ from the re-fitted ones by 0.69 at the median of each region's largest difference). The 2030
  files moved under the year's name, byte-identical. 39 files left. **Found:** noneu_land_elas.csv (p_elasLU and
  INPE at CAPRI's 2030 calibration point, tools/build/build_noneu_land_welfare.py, which reads the raw set and is not
  in the pipeline, so the trace of 4 December did not list it) holds CAPRI's 2030 run too; done the same day:
  build_noneu_land_welfare.py --year 2017 writes noneu_land_elas_2017.csv (the 2030 p_elasLU, choice (b); PPri Inpe
  at "BAS", 1), the 2030 file moved under the year's name, byte-identical.
- **The feed bulks (5 December 2026, local):** feed_bulks_eu, feed_bulks_noneu, feed_bulks_eu_share
  (build_feed_bulks.py), feed_bulks_grof (build_feed_bulk_grof.py) and feed_byproducts (build_feed_byproducts.py) by
  year. The base year's FEED and ARM1P from CAPRI's ex-post market solution (market_base_1717 at 2017); the use items
  (the EU's feed share of use, the other supply-model countries' use) from CAPRI's base data, sim_ini_21730's DATA at
  "BAS": the ex-post solution's EU27yr19 rows carry no balance items and its member states' rows lack INDM (Germany's
  barley: 3,147 kt of INDM at "BAS", none in the solution; with the solution's items barley's feed share came out 0.91
  against 2030's 0.69, with the base data's 0.69); the bulks' GROF at "BAS" (CAPRI's ex-post trend point is its base
  data); the residual feeds' EU production from CAPRI's 2017 bilateral market. The 2030 files moved under the year's
  name, byte-identical; feed_cereal_mix stays 2030's only (the projection's input). 34 files left.
- **The non-EU feed demand elasticities (5 December 2026, local):** feed_demand_nonEU and its two companions by year
  (build_feed_demand_nonEU.py --year; the companions named after the year, feed_demand_nonEU_<year>_elasticities.csv,
  as land_market_2030_regions.csv, since nested_tables.py finds a companion by suffixing the stem): the base year's feed
  shares at Data_CAL "BAS", the elasticities CAPRI's 2030 calibration's p_ElasFeed (choice (b), as the base year's
  supply elasticities) weighted with the base year's feed. The 2030 files moved, byte-identical. 31 files left.
- **The NH3 factors (5 December 2026, local):** nh3_factors_capri and its regional companion by year
  (build_nh3_factors.py --year; the companion named nh3_factors_capri_<year>_regions.csv). The base year's from
  CAPREG's 2017 results (res_17<CC>/DATA2 of the raw set, "Y"), the same ratios (GNH3 / MANN weighted by excreted N,
  NH3MIN / MINFER), the regional totals from CAPREG's "Impact" column (its "NITF" holds them per ha of UAAR, where the
  2030 dataOut's "NITF" holds the totals: Denmark's NH3TOT 40.5 kg N per ha, 109.0 kt; 2030: 76.1 kt). Against 2030's
  factors, the median ratio per animal: cattle, sheep and goats 1.00, pigs 1.07, laying hens 1.35, poultry for meat
  1.59 (CAPRI's 2030 reference abates poultry and pig ammonia); the mineral shares equal. A base-year run took the 2030
  factors until now: its ammonia (and the ammonia technologies' valuation in supply/abatement.py) were too low for pigs
  and poultry. The 2030 files moved under the year's name, byte-identical. 29 files left.
- **The N deposition (5 December 2026, local):** n_deposition_regional by year (build_n_deposition_substitution.py
  --year 2017 writes it beside the base year's substitution terms, from capri_gnb_components_2017.csv: CAPREG's 2017
  ATMOSD, the same per ha as 2030's, e.g. Denmark 18 kg N). The 2030 file moved, byte-identical; the 2030 builders
  that read it (the crop N coefficients, the technology mix, the pesticide calibration) and two tests read the 2030
  file. 28 files left.
- **The crops' input costs (5 December 2026, local):** plant_protection_cost by year (build_plant_protection_cost.py
  --year). Its costs per ha are CAPREG's 2017 in both; its yield-dependent parts (yd_rest, yd_plap, yd_inpo: f x cost x
  G) and yield_growth carried CAPRI's yield growth 2017 -> 2030 (median 1.07), which a base-year run took where CAPRI's
  define_inputs.gms sets G = 1 at %BAS% = %SIM% (l. 56-60). The base year's file has G = 1 (the yd parts 0.94 of 2030's at
  the median); the 2030 file moved, byte-identical; the supply reads the run's year (input_costs_ha, the fallback of the
  2030 coefficients and a base-year run's costs). 27 files left.
- **Checked (5 December 2026, 03:20):** the six-unit Green Deal pair at 133d553 against 86c6d3e (the market's moves)
  identical at rtol 0 (55 differences, all metadata: the inputs' new names, the commit, the market supply Hessian's
  cache key); the two-unit base-year run at projection.sim_year 2017 (DK000000, IR010000) now reproduces the base
  areas within 0.003% (Denmark's pulses; median 0.0001%) and converges in one loop, against 1.62% (Denmark's pulses)
  and two loops with the 2030 market terms of 4 December (K252's check).
- **The options, the N cascade, the histosols and the market's land use change (5 December 2026, local; KB
  plans/year2040/k253/K253_PLAN_2026-12-04.md section 14):** the base folder's last 27 files by year, each builder with
  --year 2030 | 2017, the 2030 files moved under the year's name to capri_data/baselines/capri_greendeal_ref/1730 and
  rebuilt byte for byte (supplement_fat_2030.csv's row order re-sorted by the renamed codes, content identical;
  winter_cover_option_2030.csv kept as committed, its rebuild differing in the last digits, below). The base year's
  inputs follow two rules (my choice of design, to tell the project lead): (1) what is data of the base point and in
  hand is CAPREG's 2017 (res_17<CC>/DATA2 at "Y", kept as capri_data/sources/raw/capri/results/capreg/
  capreg_y_2017.parquet, tools/lib/_year_io.capreg_y) or CAPRI's base data (sim_ini_21730 DATA at "BAS", priFertDist at
  "BAS"), CAPRI's inflation p_infl ** 0 = 1 and no technology factor: the animals' LEVL, MANN and DAYS of the ammonia
  options, the N cascade and the anaerobic digestion (capri_mann_days_2017.csv; eight CAPRI activities have a 2017 level
  and none at 2030, so the cascade has their factors now), the non-EU farm structure, the leaching share LEACHI / SURSOI
  and EXPPRD / IMPORT of CAPREG's 2017 balance, the manure N2O technology weights (manure_n2o_tech, found by the
  builders' trace: built from ammonia_tech_model.csv, so of the year too), the tillage area and share, the legume share's
  crop N data and need factors, the winter cover option's levels, its initial share 0 and the catch crops' cost at
  CAPREG's 2017 unit values without input-saving progress (cover_crops.csv catc_cost_eur_ha_2017; the 2030 column
  renamed catc_cost_eur_ha_2030), the feed bulks' fat at "BAS" (with INTF, which the 2030 point lacks); (2) what comes
  from CAPRI's simulation-year calibration has no base-year counterpart in any file in hand (CAPRI's ex-post sim_ini,
  its ini and max calibration runs at 2017): the base year takes the 2030 calibration's terms, as the market's terms
  under the project lead's choice (b), applied here by analogy: the animal options' requirements, cost-saving drops,
  maximum shares and member heads per level (genetics, low-N feed, supplements), the histosols' fallowing terms; and
  CAPRI's ini-run costsaving0 is left empty, so the regional model takes its own marginal value at the initial share
  (DEP-30's rule, which the code applies to a member or a tillage option without CAPRI's record; the tillage options'
  "capri" form falls back to it since today, capri_mod/tests/test_till_option_cal.py). The market's land use change at
  the base year takes the supply side's one-year step (K252): annual factor 1, CAPRI's base data's transitions as the
  start, the initial land the base land less their net change of the year, the shares p_shFstInSecMrk by CAPRI's
  formulas at the base point (define_land_params.gms l. 767-806, ported: at CAL they reproduce sim_ini's shares within
  1e-9), the 2030 calibration's gamma priors (choice (b)). urea_subst_option.csv is of no year since FIX-17 (CAPRI's
  base-year cost, 1 December 2026): out of the list. fert_side_effects.csv: the model weighted its manure options by
  CAPRI's 2030 animals where CAPRI's ghgMiti.gms l. 557-565 weights them by the base year's (data(..., "bas")): K261,
  fixed the same day, the file of no year since. Found: winter_cover_option.csv's committed costs were built from cover_crops.csv before a last-digit change of
  the deflator (69.73775922264166 against 69.73775922264171 EUR per ha in AT110000): kept for the rtol-0 check, rebuilt
  after it.
- **Checked (5 December 2026, scratchpad k253/gate2):** the six-unit Green Deal pair 3407f40 against 9df74d9 identical
  at rtol 0 but the metadata (85 differences: the inputs' new names in the run manifest, the commit, times); the two-unit
  base-year run at projection.sim_year 2017 (DK000000, IR010000) reproduces the base areas within 9.5e-5 (IR010000's
  pulses; DK000000 within 5.7e-6, 3.1e-5 before), but IR010000's fallow (1.23 relative, 1.65 before: the ecological
  set-aside rule held at the base, which misses it by 8.7 kha, a warning of its own), in two loops as before.
- **Found (5 December 2026):** the options of DEP-8 (buffer_strip_options.csv, landscape_options.csv,
  landscape_buffer_maxshare.csv, rotgraz_option.csv, biochar_option.csv) are built on CAPRI's 2030 levels and animals
  (sim_ini_21730 DATA at "Y", capri_mann_days_2030.csv) by builders outside the pipeline's trace (as
  build_noneu_land_welfare.py was), so the classification of 4 December missed them: declared in
  BASE_FOLDER_OF_THE_YEAR. They are off in CAPRI's Green Deal group (ghgTechBuff, ghgTechBiod, ghgTechGraz,
  ghgTechBioChar 0), so no default run reads them.
- **The five files of DEP-8 ported (5 December 2026, the project lead's "finish the porting of the files"):**
  build_buffer_strip_options.py, build_grazing_biochar_options.py and build_landscape_options.py take --year 2030 | 2017
  and are in the pipeline's trace (six tasks after the tillage options'). 2030: the files moved under the year's name
  (biochar_option_2030.csv, buffer_strip_options_2030.csv, landscape_buffer_maxshare_2030.csv,
  landscape_options_2030.csv, rotgraz_option_2030.csv in the baseline's 1730 folder), rebuilt byte for byte. 2017: the
  levels DATA(ru, UAAR | arbAct | GRSACT, LEVL) and GROF's NMIN and NMAN at CAPREG's 2017 results (capreg_y_2017.parquet,
  GROF's two rows added: CAPRI's 2030 sim_ini holds them at their base values, equal in all 542 cells), the animals'
  LEVL x MANN of capri_mann_days_2017.csv, p_Nemidat's 2017 TypeShare, the year's tillage, buffer strip and biochar
  tables, the soil carbon terms over max(20, years) = 20 years at both years, the money the same, costsaving0 0 as at
  2030 (the options are in no CAPRI calibration run's model). Against 2030 (median relative difference, largest): the
  UAA 2.1% (25%), the arable area 2.8% (38%), the strips' initial shares unchanged in 1,920 of 2,000 cells, the
  rotational grazing's MaxShare 1.6% (40%), the ruminants' grazing manure per ha 11% (63%), the features' initial
  shares unchanged in 2,709 of 3,000 cells. The model's readers take the run's year; BASE_FOLDER_OF_THE_YEAR is empty
  (the check stays for a file that would come back). Checked: tools/check/check_buffer_strips.py and
  check_landscape.py on the 2030 tables (to 1.9e-16), test_buffer_strips.py, test_landscape.py, test_sim_year.py.
- **Left:** the 2040 counterparts with Y2; for the animal options' and the histosols' own base-year terms, CAPRI's
  ex-post calibration at 2017 (its sim_ini at the base year, its ini and max runs at 2017) would be needed (KB
  plans/BONN_REQUESTS.md).
- **Status:** the base year's counterparts built for every file of the classification and the five of DEP-8 (5
  December 2026, local); no file of the base folder holds CAPRI's 2030 run without its year.

<a id="k252"></a>
### K252: a base-year run takes the simulation year's inputs (found 4 December 2026)

Found making the year a parameter (KB plans/year2040/Y1_YEAR_AS_PARAMETER_2026-12-04.md, section 4). Two probes on
CAPRIModel.run("BASELINE") for DK000000 and IR010000 at 2017: with projection.sim_year 2040, where no file of the year
exists, the run stops at the model's construction (the market's calibration splits its EU blocks by CAPRI's 2030
member-state balance, eu_ms_balance_2030.csv); with the 2030 files, every reader logged: the run takes 41 inputs of the
simulation year.

| Block | Inputs of the simulation year a base-year run takes |
|---|---|
| Market (construction and run) | eu_ms_balance, market_prod_grof, welfare_base, rmssup_prod_trd |
| Supply | catc_share_<SIMY> of cover_crops.csv, crop_nut_need_mult_fact, manure_pool_market, fertiliser_substitution, fert_dist_priors, fert_dist_crop_groups, npk_crop_coefs, npk_region, fert_dist_priors_npk, capri_crop_fertned_parts, manure_npk_applied_share |
| Coupling | manure_pool_market, manure_pool_calibration |
| Environmental accounts | capri_gnb_components, capri_crop_n_coefs, npk_crop_coefs, manure_trade, manure_housing_losses, manure_gas_shares_ref, crop_residue_use, fertiliser_substitution, crop_residues, carbon_dm_energy, manure_n_shares, carbon_animals, wintercov_inishare, luc, luc_priors, the 8 lulucf_* files, p_balance_crop_coefs |
| Policy and income | cap_ceilings, premium_scheme_shares, premium_output_shares |

The model's runs (tools/run/run_f2f.py, the cloud checkpoints) are at the simulation year, where every one of these is
the right year's; the base-year run serves the tests and the null trajectory's identity check. The project lead's
choice (4 December 2026, 12:17): "(a) now and (c) later with stage 4 ... This a bad bug, to be fixed soon": (a) the
base-year run's log says which blocks take the simulation year's inputs (capri_mod/model.py, CAPRIModel.run); (c) the
base year's own counterparts, built from CAPREG's 2017 results where CAPRI has them (res_17<CC>, fert_out_17, ...),
with independence stage 4.

LUC at the base year, a choice (the project lead, 4 December 2026, 13:50: "Ok, seems good"): CAPRI's ex-post run
(%BAS% = %SIM%) without an initial land-use file would weigh the land-use changes by a step of CUR - BAS = 0 years,
which leaves them without weight; luc_2017.csv and luc_priors_2017.csv take CAPREG's own base-year estimation instead
(supply/prep_sim_luc.gms l. 177, 207-208: "ini" = BAS - 1, p_lucAnnualFac_sup = 1, a one-year step;
tools/build/build_luc_2030.py --year 2017, tools/build/build_luc_priors_2030.py --year 2017).

(c) done (4 December 2026, fixes-dec3 local commits 7aa99b5 .. 1e6d2f6; KB plans/year2040/
K252C_BASE_YEAR_INPUTS_PLAN_2026-12-04.md 4b-4f). A base-year run is a run with projection.sim_year = the base year
(CAPRI's ex-post mode, %BAS% = %SIM%; capri_mod.data.inputs.base_year_run): the year's names resolve in the base
year's folder, at_sim_year is false (the model's own calibration of the base data), and the 41 inputs are checked
before the run (capri_mod/data/sim_year_inputs.py BASE_RUN_INPUTS, BASE_RUN_COLUMNS; a missing one stops the run, no
input of another year is taken). Each is what CAPRI's ex-post mode reads or computes, built by the 2030 file's builder
with --year 2017 (each builder's 2030 file rebuilt byte for byte): the market's four from DATA_CAL at "BAS"; the
fertiliser and NPK blocks from priFertDist_<CC>1730defaulta at "BAS" (CAPRI's fertDistPriorYear "bas") with CAPREG's
2017 data; the environmental accounts from CAPREG's 2017 results (res_17<CC>, fert_out) by the builders' ports; the
catch-crop share CAPRI's eps at "BAS"; the CAP ceilings and premium splits from the model's premium chain at 2017
(CAPMOD's policy.gms + prmcut.gms); the manure pool from priFertDist at "BAS" with the calibration value of manure from
the model's own base-year calibration (tools/run/base_year_manure_values.py, a fixed point: CAPRI's ex-post dual is in
no available file). Two differences to CAPRI's ex-post, recorded: the LUC step (above) and the premiums the supply
model reads (CAPREG's DATA PRME of the base data, where CAPRI's ex-post prmcut would write the chain's sum of schemes,
prmcut.gms l. 297-298: EU 45.1 against 47.2 bn EUR, a regime difference of CAPREG's pre-2014 schemes). The default
stays projection.sim_year 2030: a base-year run at the default keeps (a)'s hybrid and log line. K253 (the base
folder's files built from CAPRI's 2030 run) is still open.

- **Check:** the six-unit Green Deal pair (CY, MT, EE, SI, DK, SK01; tools/run/run_f2f.py) at 1e6d2f6 against d5f44b8, before K252 (c): every result identical at rtol 0 (61 differences, all metadata: the commit, times, the Hessian cache file, and the run manifest's list of files opened, which now names the 2017 files the loaders read; the 2030 run does not use them). Tests: capri_mod/tests/test_sim_year.py (test_a_base_year_run_takes_the_base_years_own_inputs: none missing), test_base_year.py, the builders' 2030 files rebuilt byte for byte.
- **Status:** fixed (local).

<a id="k251"></a>
### K251: the opening cost of an untraded manure trade direction counted the manure value twice (found 3 December 2026)

Found tracing K250. CAPRI's FINALIZE (supply/define_manure_trade_costs.gms l. 160-206) sets the constant of a direction
a region does not trade at its calibration point to MAX(10, P - v) (exports; MAX(10, v - P) imports), P the pool price
at calibration (p_manurePoolPrice, 0.5 EUR per t), v its calibration dual; CAPRI's supply model has P e - e (cs0 + cs1 e
/ 2) in its objective and the export enters ManureNPK_, so the export's reduced cost at calibration is v + cs0 - P =
MAX(10, P - v) - (P - v) (ES410000, N: 307 EUR per t). tools/build/build_manure_pool_market.py stored that reduced cost
as the column's opening cost (open_export = cs0 - (P - v)) and the regional NLP's rows add the region's manure value
v to the column's first-order condition (fertDistExcr_, NUTNED_, the N rows; K250), so the first t of exports cost v
twice: at the 2030 base DE210000's export reduced cost 933.6 against CAPRI's 470.2 (model money), AT120000 1,504 against
756, DK000000 235 against 121. In the Green Deal DE210000, AT120000 and FR210000 did not export where CAPRI's Farm-to-Fork
attempt has them exporting 9.6, 9.7 and 7.1 kt N at its first step. The import side was right in effect: a column
interior at base took the residual into its linear term (the NLP calibration), which is the same cost.

- **Fix:** the column carries CAPRI's constant less the pool price the export earns, MAX(10, P - v) - P (imports:
  MAX(10, v - P) + P), the value coming from the rows: the reduced cost at calibration is CAPRI's (DE210000 470.8, the
  0.7 above CAPRI's being its dual's own gap, K250). manure_pool_market_2030.csv rebuilt (open_export, open_import only;
  424 of 750 rows' open_export, the rest's open_import). Tests: test_capri.py::
  test_manure_trade_opens_at_capris_calibrated_constants (the costs), test_manure_value.py::
  test_the_manure_value_is_capris_manurenpk_m_and_the_export_opens_at_capris_reduced_cost (the reduced cost at the
  2030 calibration point).
- **Effect:** the regions that do not export at base open their exports at CAPRI's threshold, so the default Green
  Deal run changes; its full-EU run is the next cloud job.
- **Status:** fixed (local), runs pending.

<a id="k250"></a>
### K250: the manure value the pool market reads was not CAPRI's ManureNPK_.M (found 3 December 2026)

Found tracing ckpt11_gd_mconst (DEP-17's CAPRI trade constants, cloud job f: not converged in 99 loops, the pool test
stuck at 0.331, 7.3 points from CAPRI's Green Deal step against 0.6 for the default). CAPRI's pool market calibrates
each region's excess supply at its PSHW, ManureNPK_.M (simu_manure_market.gms l. 60-89; capmod/report_supply_model.gms
l. 261). The region's export enters ManureNPK_ alone among CAPRI's rows (e_MTRADEHa's v_manureNetExportHa enters
e_EXCRET and e_SURTOTHa with opposite signs), so ManureNPK_.M = P - cs0 - cs1 e + rc, the export's first-order value:
CAPRI's dumps (chk_manure_trade_1730*.gdx, local) hold it to 0.1 EUR per t in DK000000, PL410000, IT320000, ES410000 and
DE210000 at every step. With a surplus row binding it goes strongly negative (the project lead's Farm-to-Fork attempt
in CAPRI: DK000000 -1,646 to -7,191 EUR per t over its 9 steps), the pool prices follow it down and the supply models'
exports fall step by step; CAPRI's own gap between the supply models' net trade and the market's (TOP losf) stays at
2.0-3.1 Mt N there, untested (its stop rule is on changes).

The model took the dual of the fertilisation block's EXCR pool row alone (fertDistExcr_). The trade columns also enter
the N rows (the surplus rows, written with the net exports) and, through the pool's level, NUTNED_'s rows (CAPRI's
endogenous availability factor) and the options' cost on the manure applied. So at the 2030 base the value was CAPRI's
in DK000000 only (DE210000 577 against CAPRI's 463, AT120000 788 against 748, IT320000 620 against 547 in the model's
money), and in the Green Deal it stayed positive (DK000000 +174) where CAPRI's equivalent is about -460: with CAPRI's
fixed constants the market read the regions as far from their export optimum, planned no trade while the regions kept
exporting (DK000000 49 kt N), and stalled; the regions met the surplus target by exporting manure no one took (pigs
-1.9% against CAPRI's -9.2%). With the model's own constants ("solution", the default) the value cancels from the
market problem, so the default runs are not affected by this part.

- **Fix:** the value is the export column's first-order value but its own cost (the regional QP's linear and quadratic
  terms) and its cap row's: the rows' duals times their derivatives and the blocks' objective terms
  (capri_mod/supply/regional_nlp/response.py manure_values, its export columns from land.py's pool columns); the
  column's reduced cost is then its own cost plus the value, CAPRI's identity (residual 0 in the checks). At the 2030
  base the value is CAPRI's calibration dual within 0.15% (seven units: DE210000 463.4 against 462.7, the others
  within 0.04%). With CAPRI's constants the pool test is CAPRI's stop rule alone (coupling/manure.py pool_test), the
  EU's unaccounted share kept as pool_eu_unaccounted. Tests: test_manure_value.py.
- **Seven units, CAPRI's constants (the probe in the knowledge base's plans/dep17/):** the value falls with the pool
  price as CAPRI's (DK000000 -556, -1,045, ... -2,433 over 12 loops), the pool prices drift down, DK000000's exports
  fall from 40 to 4 kt N: CAPRI's dynamics, which in CAPRI's Farm-to-Fork attempt did not settle in 9 steps.
- **Status:** fixed (local), full-EU runs pending.

<a id="k249"></a>
### K249: the Space's Green Deal N balance: non-EU units in its EU27 row, the manure kept on the land against CAPRI's excretion (found 2 December 2026)

Found checking the project lead's report of big differences in manure excretion in the Green Deal (the Space's Green
Deal tab on ckpt10_gd, 9a544bd). capri_gradio/results_data.py gd_n_balance summed every regional unit but Norway's into
its EU27 row, so the UK's, Turkey's and the Western Balkans' N stood against CAPRI's EU27yr19 (ckpt10: MINFER -26.4%
against CAPRI's -33.9%, SURTOT -20.7% against -28.6%; on the EU's units -34.4% and -28.8%; the member-state rows were
right), and its manure row compared the model's n_organic_input with CAPRI's EXCRET. n_organic_input is the manure the
region keeps on its own land (the excretion less the base exports, the base imports in a separate entry, plus the
change of the trade columns), so the row mixed the manure trade's response into the excretion's: regional gaps of -45
to +158 points (ES410000 -46.8% against CAPRI's EXCRET -16%: its excretion -17%, its imports -46.6 kt against CAPRI's
-46.4 kt).

- **Fix:** the EU's units only (definitions.is_eu); the N accounts report CAPRI's EXCRET and MTRADE
  (environmental/nitrogen.py and environmental_module.py: n_manure_excretion, the herds x their manure N per head with
  the split columns' and the nitrate feed's change; n_manure_net_export, the base trade's levels plus the trade columns'
  change; n_organic_input + the base imports = EXCRET - MTRADE), compared as excretion (EXCRET), net exports (MTRADE, by
  the change in 1000 t) and manure applied (EXCRET - MTRADE); runs stored before 2 December 2026 take the excretion from
  their emissions per CAPRI activity (activity_emissions MANN) and show no trade items. Tests:
  test_results_browser.py::test_the_n_balance_compares_capris_items_over_the_eu_units_only,
  test_capri.py::test_the_n_balance_reports_capris_excret_and_mtrade.
- **ckpt10 (EU27, model / CAPRI):** MINFER -34.4 / -33.9%, EXCRET -11.9 / -12.2%, BIOFIX +4.4 / +3.6%, ATMOSD +1.5 /
  +1.5%, EXPPRD -14.1 / -14.3%, SURTOT -28.8 / -28.6%; the member states' excretion within 2 points (FR +1.9, LV +1.9).
  The excretion per CAPRI activity at the 2030 base is CAPRI's (EU 1.0001); in the Green Deal the regions' median gap
  0.44 points, AT330000 the largest (-0.9% against -11.1%: its grassland, K219).
- **MTRADE as CAPRI reports it (2 December 2026, evening):** CAPRI's DATA(R, "MTRADE", NITF) is v_manureExports.L -
  v_manureImports.L read after its manure market's solve (reports/calc_nbalance.gms l. 175), the market's plan: its EU
  sum is the third-country exports, 5.0 kt, exactly. On ckpt10 the model's sum of the regions' own trade left 25.6 kt N
  (the pool market converged to 1.25% by the run's end). The accounts now report the N market's plan of its last
  clearing per region (coupling/manure.py _attach_pool_plan, SupplyResult.manure_trade_plan) as n_manure_net_export, the
  regions' own trade where a run has no plan; n_organic_input keeps the regions' own trade, so EXCRET - MTRADE is CAPRI's
  item and n_organic_input + the base imports equals it at the regions' own trade. Test:
  test_capri.py::test_capris_mtrade_is_the_pool_markets_plan.
- **Status:** fixed.

<a id="k248"></a>
### K248: the manure pool market without CAPRI's calibration wedges (found 2 December 2026)

Found tracing the manure differences of the Green Deal (K249). The regions' manure trade change follows CAPRI's
(ckpt10_gd: correlation 0.986 over the 185 regions with a change, 98% the same sign), but by member state France's net
imports rise 9.3 kt N against CAPRI's 62.7 (dataOut MTRADE), Italy's net exports 55.6 against 73.8, Germany's net
imports 36.0 against 26.2; France's herds fall 1.7-3.8 points less than CAPRI's (pigs -12.5% against -15.1%, suckler
cows -24.8% against -28.5%), Italy's 0.4-2.8 points more, and France's N-surplus dual is 0.81 of CAPRI's (median over
its regions; CAPRI's recovered from dataOut D_PROV as in K196). In the model's step Italy's pool fee exceeded France's
by 0.98 EUR 1000 per t (2017 money), the whole IT to FR trade cost, so that link barely opened.

CAPRI's pool market keeps the price wedges of its calibration (m_mPoolMarketCal, manuremarket/declare_manure_market.gms
l. 168-211, solved l. 300-395; v_mPoolPriceCal fixed, l. 395) in its objective: e_mPoolBenefits (l. 153-158) subtracts
the pools' excess supply times the wedges, so the prices the supply models receive (PMRK, the dual of
e_mPoolExcessSupply, l. 217) and the clearing prices of the links differ by the wedge (the comment of l. 145-151;
l. 649-651), and a link's cost against PMRK is c - (Cal_l - Cal_k): zero on the links CAPRI's calibration uses (BL, DE
and NL to France), Italy to France 1,262 - 848 = 414 EUR per t of N (CAPRI's 2030 money) instead of 1,262. The port
left the term out ("no calibration wedge: at the model's base an equilibrium", true at the base but not for the
response), and its links' trade changes started at zero, so the calibration's own flows could not shrink (CAPRI's
Farm-to-Fork attempt of 12 November, the step dump in hand: DE and NL to France fall to zero, Italy to France 77.9 kt).

- **Fix:** tools/build/build_manure_pool_calibration.py solves CAPRI's calibration model on CAPRI's data (the pools'
  base net exports p_priorMTrade, the regions' exports to third countries p_manureExportsToThirdCountries at Y,
  BL230000 2 and BL250000 3 kt of N and of P2O5, the start price p_manurePoolPrice BAS 0.5, CAPRI's 2030 trade costs
  from the pools' distances) with CAPRI's penalty loop (p_mu 1, x3 up to ten passes, then the gaps fixed at 0; the rows
  in capri_mod/market/equations/manuremarket/declare_manure_market.py): the wedges BL 509.29, DE -734.91, FR 847.79,
  NL -622.18 EUR per t for N and for P, none for K, equal to CAPRI's v_mPoolPriceCal in the dumps of three of its runs
  on this baseline (chk_manure_trade_1730*.gdx) within 7.4e-7 EUR per t; the base flows BL, DE, NL to France 16.62,
  10.75 and 1.05 kt N (13.74, 4.94, 0.17 kt P2O5). The pool market (capri_mod/coupling/manure.py) takes the wedges in
  v_mPoolBenefits, bounds each link's trade change below by minus its base flow, and uses CAPRI's 2030 trade costs (its
  loading cost of 1 EUR per t of fresh manure is not inflated, so 1 / deflator(2030) in the model's money; the 2017 file
  manure_pool_costs.csv keeps 1 EUR): outer_loop.manure_pool_calibration "capri" (S600, the default), "none" the former
  form. Tests: test_manure_pool_calibration.py (CAPRI's wedges; the calibration point a spatial price equilibrium),
  test_manure_pool_nlp.py (the QP cross-check under "none"; the links' first-order conditions under "capri": the pools
  CAPRI's calibration links clear at one price).
- **Also found:** CAPRI's dumped p_mPoolTradeCost carries no autarky buffer on any of its 930 links (the code adds
  p_mTradeAddCost, l. 425-437: 10 EUR per t on the links unused at calibration, 50,000 for the isolated pools in the
  Green Deal group), and its endotech reference run trades Turkey to Bulgaria 12.3 and Kosovo to Bulgaria 1.4 kt N,
  which a buffer of 50,000 would block: in the runs the buffers did not act. The model keeps them as coded (their
  effect on the full-EU Green Deal was within 0.4 points, 12 November 2026); a question for the CAPRI team
  (claude/to_be_sent_soon_to_bonn.md A15).
- **Status:** closed (10 December 2026): measured on job t's full-EU Green Deal run (ckpt20 at 99de0014; the regions'
  pool trade (exports, imports) at the base and the step against CAPRI's dataOut MTRADE NITF, net exports): the
  regions' changes correlate at 0.995 over 211 regions, the sum of their absolute changes 1,020.1 kt N against CAPRI's
  1,022.6; by member state France's net imports rise 62.97 kt N against CAPRI's 62.68 (9.3 before the fix), Italy's net
  exports 77.0 against 73.9 (55.6), Germany's net imports 22.5 against 26.2, Greece's exports 26.1 against 30.6,
  Romania's imports 27.4 against 34.1; Spain's net exports +8.3 where CAPRI's are 0.

<a id="k247"></a>
### K247: CAPRI's milk feeds have a gross energy of 0.0007-4.31 Mcal per kg DM: three dairy products without a composition (found 2 December 2026)

Found tracing CAPRI's FMIL gross energy (K245; the project lead: "Cannot we find a fix?"). CAPRI's feed bulk's GE is
its products' GE weighted by the member state's feed use times dry matter (envind/digestibility.gms l. 197-218).
Under %MLK_DISAGG% YES (sets.gms) FMIL's products are SMIP, WMIO, CASE, WHEP, BUTT, CREM, COCM, CHES and FRMI;
WMIO, WHEP and CASE are the parts of whole milk powder (WMIP_ROWS), which def_digestibility.gms's table has no row
for and DEF_PRD (l. 43-55) gives no default product (it lists WMIP, which the disaggregation replaced). Their GE,
DE and ash are 0, and they weigh in by their feed use: whey powder is 98% of France's milk feed use (FMIL 0.0721), 97%
of the UK's (0.0007), 89% of the Netherlands' (0.357); Poland's is 98% skimmed milk powder (4.31). The recomputation
with CAPRI's statements (tools/build/build_enteric_feed_factors_2030.py fmil_ge: tools/lib/_capri_digest.py
row_comp and bulk_values on sim_ini_21730's data at Y) gives CAPRI's p_emisFeed value in all 242 regions (within
1e-9), so the cause is certain.

- **Fix (register FIX-19):** the three products take a default product as DEF_PRD gives the others
  (capri_data/codes/model_default_products.csv: WMIO WMIP's composition, the product it was split from; WHEP the
  table's whey row, FRMI's, commented "whey" in CAPRI's table; CASE skimmed milk powder's): FMIL 3.99-5.53 Mcal per kg
  DM. The 2030 GE table carries it beside CAPRI's (ge_similar_products_mcal_per_kg_dm); environment.milk_products_ge
  "similar_products" takes it for the accounts, the members' emissions and the GWP rows (capri_mod/tests/
  test_milk_products_ge.py). Effect on CAPRI's 2030 reference rations (scratchpad k247/effect.py): the calves' enteric
  CH4 +1-2% at the median (CAFR +1.9%, CAMR +1.9%, CAFF +1.0%, CAMF +1.1%), up to +27%; the cattle's +0.3% over all
  regions, the Netherlands +2.0%, France +0.4%; the other cattle feed no milk. Not covered: the methane per head of
  the ration factors (FMIL's DE and ash in the calves' VSER, through the chain's port).
- **Status:** the default stays CAPRI's form ("capri") by the project lead's rule (1 December 2026: a fix that takes
  the results away from CAPRI's is not the default); the fix moves the enteric CH4 away from CAPRI's by construction.
  Our view: the fix is the physically right value and CAPRI's a data gap left by the dairy disaggregation; the
  default is the project lead's decision. A question for CAPRI's team (knowledge base claude/to_be_sent_soon_to_bonn.md).

<a id="k246"></a>
### K246: the cattle's 2030 manure CH4 per head from the ported feed chain's start, 0.960-1.001 of CAPRI's reference (found 2 December 2026)

Found closing K244 (knowledge base plans/k243/K244_K245_FIXES_2026-12-02.md). At the 2030 base of the six-region Green
Deal pair (after K244 and K245) every cattle activity's level, manure N and enteric CH4 are CAPRI's reference values,
but its manure CH4 is 0.953-1.001 of CAPRI's, one value per region for all its cattle activities (FR520000
0.953-0.964, IR010000 0.971-0.982, NL220000 0.976-0.985, DK000000 0.983-0.996, DE210000 0.998-1.001, PL220000
0.999); pigs, sheep and goats 1.000. The inputs alone show where (no run: the 2017 per-head coefficient
livestock_ch4man_coef.csv x the ration file's ghg_CH4MAN factor x the 2030 herd, against CAPRI's 2030 reference LEVL x
CH4MAN): with capri_ref_ration_2030.csv's factors the totals are CAPRI's exactly (1.000 in all 54 region-animal
cells), with chain_ration_2030.csv's (projection.ration_source "chain", the default since 25 November 2026) the
cattle's 0.960-1.001. Over all regions the chain's CH4MAN factor over the reference's: median 0.995, SE 0.886, PT 0.965,
FI 0.972, NL 0.972, IR 0.971. The chain's methane per head is capri_mod/environmental/methane_per_head.py (gascoeff,
digestibility and gases, %ghgAbatement% off, MITERRA's scenario year of the simulation year) at CAPRI's 2030 start;
CAPRI's reference reports its solution. Not verified: which of the solution's terms moves CH4MAN by region (the manure
management shares, the abatement options' shares such as anaerobic digestion, MITERRA's year); and whether the model's
own manure options, adopted at the base on top of the per-head coefficient, already add what the reference carries
(then the chain's value, without them, would be the right base, and the reference's would count them twice).

- **Effect:** the cattle's manure CH4 at the 2030 base (up to 4.7% low), the regions' manure CH4 and GHG totals by the
  cattle's share of them; under an emission tax the manure CH4 terms (per head, linear in the herds).
- **Trace (2 December 2026, the project lead's "ok fix them"; scratchpad k246/):** ruled out, each by a recomputation
  with the port (capri_mod/environmental/methane_per_head.py) on the chain's 2030 start: the rations (CAPRI's
  reference feed per head in place of the start's coefficients: CH4MAN unchanged to four digits in all 264 French
  cattle cells; the two rations agree); the feed bulks' weights (the reference solution's member-state feed use per
  product, FEDM and INTF at 2030, in place of the start's: within 0.3%); MITERRA's shares (the chain's 2020 type
  shares equal CAPRI's ini-run p_NemiDAT); the %ghgAbatement% switch (gases.gms l. 437-443: no effect on the cattle,
  whose CH4 losses of the ammonia techniques are 0); MCFMS (equal to CAPRI's ini run in both of its calls). The gap is
  VSER (gases.gms l. 405-408): against CAPRI's own 2030 call of its calibration run (the raw set's EMISCALC of
  res_greendeal_refpol_endotech_all_ini_21730, within 0.5% of the reference's CH4MAN) the chain's ration digestibility
  is 0.4-1.0% higher, its ash 3-4% lower and its gross energy intake 0.4-1.3% lower (the net energy parts within 0.3%),
  which together give the 1.4-3.5% (FR520000). The port does not reproduce CAPRI's call at Y of that run either (DK:
  ash +2%, CH4MAN +1.6%), so an input of the start differs from CAPRI's (a bulk's ash or dry matter content, the
  intake discount of the digestibility), which the files in hand cannot show: CAPRI's reference run has no EMISCALC in
  its results.
- **Checked 3 December 2026** (scratchpad k246/dl2, CAPRI's ini run res_greendeal_refpol_endotech_all_ini_21730:
  p_ghgMiti, v_Miti, v_SupplementPerc): the ammonia options' side effect on manure CH4 (GWPCH4MANaact_'s factor 1 -
  sum othImpact(CH4MAN) x v_Miti: CovStorLow -0.10, LowEmHous 0.1-0.9, ManAcid 0.86) is 1.0000 for every cattle
  activity of FR520000, IR010000, NL220000, DK000000, DE210000, PL220000, SE020000, SE040000, SE080000, PT110000 and
  FI180000 (pigs 0.915-0.997), so not the cattle's gap. The run's ration fat (v_SupplementPerc LINE_Tot) is 0.02-0.05
  of the ration in every cattle activity (DK at its 0.05 cap); whether CAPRI's EMISCALC of the ration takes the
  linseed's composition is a candidate for the GE and ash difference, not checked.
- **Checked 5 December 2026:** the linseed is not the candidate: CAPRI's EMISCALC (envind/digestibility.gms l. 241-253,
  recomputed in the report at %SIMY% by reports/gases_thread.gms l. 129-130 from the step's DATA) averages DE, ASH and
  GE over the feed bulks DATA(RU, CATACT, FEED) only, not over the supplements.
- **Found and fixed 5 December 2026** (the project lead's "do k235, k246"; scratchpad k246/fleg.py, nut.py, bulk.py,
  noflg.py): the ini run's p_emisFeed (in the raw set beside its EMISCALC) gives CAPRI's GE per feed bulk; the port's
  equals it (1.0000) for every bulk in all 176 French cattle cells but FOFA, other arable fodder (+0.72% for the dairy
  cows, +1.26% for the other cattle). CAPRI's FOFA GE, 4.1154, is exactly that of def_digestibility.gms's table row
  EU.DCOL.OFAR (l. 117, the legume silage's values: CP 21.9, ASH 10.8), not the mix of grass and legumes by FLEG of
  digestibility.gms l. 56-58: the report calls digestibility.gms at '%SIMY%' (reports/gases_thread.gms l. 129-130), the
  mix is conditioned on DATA(RU, "FLEG", "LEVL", %1), and CAPRI's data carry FLEG at "Y" and "BAS" only (sim_ini_21730;
  no FLEG in the reference's dataOut; reports/margcr.gms l. 397 reads it at "Y"). So CAPRI's reported 2030 methane
  takes OFAR as the table's row; the port mixed it (the chain's FLEG and nutrient data are CAPRI's: FLEG 0.5404 in every
  French unit, CRPR, FIDI and DRMA equal in all 1,381 French cells). Against CAPRI's 2030 EMISCALC of the ini run
  (cattle "T", FR, DK, NL, IR, DE, PL, 1,030 cells), the port on the report rations, median (min-max): CH4MAN 0.9977
  (0.930-1.008) with FLEG, 1.0003 (0.989-1.024) without; ASH 0.980 (0.898-1.003) -> 1.0004 (0.991-1.022); DE 1.0010 ->
  0.9999; GE 1.0007 -> 1.0000; CH4ENT 0.9984 (0.968-1.003) -> 1.0002 (0.996-1.010); CH4MAN by member state FR 0.974 ->
  0.999, NL 0.973 -> 1.000, DK 0.986 -> 1.001, IR 0.981 -> 1.009, DE 0.999 -> 1.000, PL 0.998 -> 1.000. Fix:
  tools/lib/methane_inputs.with_report_rations (the report's data at the simulation year) drops FLEG, as CAPRI's data at
  '%SIMY%' have none (fleg_at_simy=True keeps the mix, CAPRI's own call at "Y" in capmod.gms l. 1106);
  chain_ration_2030.csv rebuilt (build_ration_trajectory_2030.py --source chain). My view, stated for the project lead:
  CAPRI's report taking OFAR as legume silage is an artefact of FLEG not being carried to the simulation year's column,
  not a modelling choice; followed as CAPRI's (its reported methane is what the model's 2030 base reproduces).
- **Status:** closed (10 December 2026): fixed 5 December 2026 and in every full-EU run since (job t's ckpt20 at
  99de0014 the last). Left: IR010000 1.009 at the median (within 1%; the other member states within 0.1%), not traced. The capri_ref factors give CAPRI's totals but are CAPRI's results (not used to steer).

<a id="k245"></a>
### K245: the cattle's enteric CH4 took the model's own gross energy table, not CAPRI's p_emisFeed; the calves' 2030 CH4ENT up to 33% above CAPRI's (found and fixed 2 December 2026)

Found tracing the calves' enteric methane at the 2030 base (the six-region probe's base against CAPRI's 2030
reference; knowledge base plans/k243/CALVES_CH4ENT_2026-12-02.md). CAPRI's CH4ENT of a cattle activity is
sum_f DATA(r, act, f) x p_emisFeed(r, act, "T", f, "CH4ENT") (envind/gases.gms l. 853-855), p_emisFeed = Ym / 55.65 x GE x
4.1868 x DM content (l. 367-376), GE the feed group's p_digestPar(r, CATACT, f, "GE") (envind/digestibility.gms l.
217-218: its feedstuffs' GE weighted by the member state's feed use, l. 202-214; DEF_PRD filling missing compositions, l. 38). CAPRI's own
2030 p_emisFeed (the raw set's results/permits/res_greendeal_refpol_endotech_all_ini_21730/p_emisFeed.parquet) on its
reference rations gives its reference's CH4ENT exactly in all 72 activity cells of the six regions. The model's
accounts, its members' emissions and the GWP rows take instead capri_data/2017/environment/enteric_feed_factors.csv
(tools/build/build_enteric_feed_factors.py: GE re-derived from def_digestibility.gms's compositions with 2017
national weights, one row set per country and cattle type) and the feeds the table lacks (FCOM, FROO, FSGM) at the
table's mean. On CAPRI's own 2030 rations this gives the model's CH4ENT exactly (the gap is the factors, not the
rations): dairy cows, bulls, heifers and suckler cows within 1%, the calves +2 to +7% (DK, IR, DE, FR) and +17 to
+33% in NL220000. The feeds: GE within 1-2% of CAPRI's for FCER, FGRA, FMAI, FOFA, FSTR, FENE; FPRO up to +8.7%, FOTH
-6 to +4%; FCOM (CAPRI 3.993 Mcal/kg DM) and FROO (3.840) at the mean; FMIL 4.57-5.41 in the table against CAPRI's
0.001-4.31, one value per member state (FR 0.072, NL 0.357, ES 0.095, UK 0.001, PL 4.31): the calves' milk
replacer, 13-22% of the Dutch calves' dry matter. CAPRI's FMIL value is low for milk products (about 5 Mcal per kg DM
physically); its member-state pattern suggests the group's weights or compositions, a question for CAPRI's team.
CAPRI's p_emisFeed of its Green Deal step differs from the ini run's by up to 3.2% (the step recomputes the groups'
GE with its own feed use).

- **Effect:** the cattle's enteric CH4 in the accounts and, under an emission tax, in the GWP rows (the calves';
  others within 1%); the methane per head of the 2030 ration factors (methane_per_head.py) is a separate path.
- **Status:** fixed 2 December 2026 (options-per-member, local; the project lead's go-ahead). CAPRI's own 2030 GE per
  region, model animal and CAPRI activity (tools/build/build_enteric_feed_factors_2030.py ->
  capri_data/baselines/capri_greendeal_ref/1730/environment/enteric_feed_factors_2030.csv, from p_emisFeed of the ini
  run; Ym CAPRI's EMISCALC0 0.065, checked against p_emisFeed within 1e-6) for 2030 runs: the accounts
  (environmental/ghg.py _enteric_factors by the run's market year, enteric_ge, enteric_ge_member), the members'
  emissions and the GWP rows (supply/ghg_tax.py, regional_nlp/gwp_rows.py: a member's feeding unit at its activity's
  GE); a feed without CAPRI's GE counts no CH4, as in CAPRI. The base year keeps enteric_feed_factors.csv. Found
  while building it: CAPRI's p_emisFeed has the bulls' and heifers' elementary activities (BULL, BULH, HEIL, HEIH,
  HEIR), not the aggregates BULF and HEIF of the 2017 ration builder's map; the table takes them as the ration
  factors do (build_ration_trajectory_2030.capri_activities, K201), every cattle herd covered
  (capri_mod/tests/test_enteric_2030.py, three tests). Gate (the six-region Green Deal pair, tools/run/run_f2f.py,
  converged in 21 iterations as before): at the 2030 base the CH4ENT of all 66 cattle activity cells within 6e-6 of
  CAPRI's reference (0.974-1.325 before: the calves +0.2 to +33%, the bulls 0.974-1.017, the heifers 0.983-1.021,
  the dairy cows 0.997-1.010), the regions'
  enteric CH4 -0.4 to -1.1% (NL220000 -3.9%, PL220000 +0.02%), GHG totals -0.0 to -1.9%; the Green Deal's change of
  the GHG total within 0.09 points of the run before. CAPRI's FMIL value stays as CAPRI computes it (the physically
  plausible table value would be our correction of CAPRI, which the project lead's rule keeps out where it moves
  results away from CAPRI's), with the question to the CAPRI team (knowledge base claude/to_be_sent_soon_to_bonn.md,
  after the project lead's look).

<a id="k244"></a>
### K244: the 2030 per-head factors of the bulls' and heifers' rations were per animal produced, their heads stall places; the members' option data per head took CAPREG's 2017 herd per level (found and fixed 2 December 2026)

Found tracing why the cattle members' option values differ from CAPRI's costsaving0 after K243 (knowledge base
plans/k243/MEMBERS_PER_HEAD_2026-12-02.md; scratchpad memreq/). Six regions (DK000000, IR010000, NL220000, DE210000,
FR520000, PL220000), the 2030 base of the six-region Green Deal probe against CAPRI's 2030 reference
(res_2_1730greendeal_refdefaulta, whose rations supply p_animReq x days exactly). The members' split within an animal
is CAPRI's (the profile's per-stall ratios, stall shares and stall-years equal CAPRI's own); the gaps are two factors,
each up to about 10%:

1. The ration and requirement factors on 2017 (tools/build/build_ration_trajectory_2030.py totals(): LEVL-weighted
   items per animal produced, 2030 over 2017) are applied to the model's 2017 ration per head, a stall place (CAPRI's
   HERD, K180). Per stall the 2030 ration is then the 2030 item per animal produced over the 2017 stall-years per
   animal produced (phi = sum L D / 365 / sum L) where it should be over 2030's: the model's 2030 supply per stall over
   CAPRI's equals phi_2030 / phi_2017 in all 24 region-animal cases to four decimals (BULF 0.965-1.019, HFRS
   0.971-1.047, CALV 0.978-1.065; DCOW exact, D = 365). Where the herd factor is a stall ratio (the bulls' and heifers'
   aggregate activities BULF and HEIT) the 2030 feed totals are off by the same factor (BULF 0.971-1.019, HFRS
   0.983-1.019 of CAPRI's; with them the enteric methane, BULF 0.974-1.017); the calves' herd factor is the level
   ratio of CACR, so their totals are CAPRI's (feed, methane per head aside) and their heads off CAPRI's 2030 stall
   places by the inverse (0.939-1.023). Every other animal's 2030 feed total is CAPRI's (1.000).
2. The members' option tables (build_supplement_effects.py, build_lownfeed_effects.py, build_genetics_effects.py)
   turn CAPRI's per-level numbers (the cost-saving drop dsav, tools/lib/_capri_costsavings.py
   costsaving_drop_members) into per model head with CAPREG's 2017 HERD / LEVL (herd_per_levl), where a 2030 run's
   member heads are its own 2030 herds: herd_per_levl over CAPRI's 2030 stall-years per animal produced 0.915-1.097
   (FR520000 BULL 0.921, HEIH 0.917; NL220000 BULL 1.097). The model's code does not read herd_per_levl itself.

Together they give the options' value against CAPRI's costsaving0 at the base (V / cs0 against the members' supply
per model head over CAPRI's requirement per model head by herd_per_levl: correlation 0.99-0.997, median difference
0.001-0.003 per option; the 16 cells of K243). Also seen, not traced: the calves' enteric methane at the 2030 base
above CAPRI's (DK +2 to +5%, NL +17 to +33%), the manure methane 1-5% below for most cattle.

- **Effect:** the bulls' and heifers' feed and enteric methane at the 2030 base (up to 3.5%), the members' option
  curvature per head (dsav, up to 10%); the 2017 base not concerned (both years' bases equal there).
- **Status:** fixed 2 December 2026 (options-per-member, local; the project lead's go-ahead). (1) The ration factors per
  model head (tools/build/build_ration_trajectory_2030.py per_head_factor: the growth of CAPRI's total of the item,
  sum L x item, over the model's herd growth, capri_ref_2030's herd factor on the model's own herds weighted by the
  group's 2017 herds), so the model's 2030 totals are CAPRI's for any head definition: chain_ration_2030.csv and
  capri_ref_ration_2030.csv rebuilt, BULF 0.81-1.19 and HFRS 0.94-1.29 of the old factors, every other animal within
  1e-3. (2) The members' heads per CAPRI level at 2030 (tools/lib/_member_heads.py member_heads_per_levl_2030: stall
  share x the 2030 herd over CAPRI's 2030 level, share 1 for the animals of one activity) in the three option
  builders: the member tables keep their rows, the animal tables are unchanged; the one-activity animals' value equals
  capri_level_ratio.csv within 0.08%, where CAPREG's census herd per level was not the model's head for the pigs and
  the poultry (PIGF 1.46 times, the poultry 1,000 times: thousand against CAPRI's million head; the model reads the
  member tables only for the cattle). Two faults of the first build were found by the rows and the factors (the raw
  herds' HEIF against the model's HFRS, the one-activity animals without a profile) and fixed before the gate. Tests:
  capri_mod/tests/test_ration_factor_per_head.py, test_member_heads_2030.py (two), test_ration_2030.py's bull factor
  per head. Gate (the six-region Green Deal pair): the 2030 base's feed totals CAPRI's for every animal within 5e-4
  (the cattle within 3e-6; BULF 0.971-1.019 and HFRS 0.983-1.019 before), the options' marginal value at share 0
  against CAPRI's costsaving0 per member within 1.1% (median -0.1 to -0.3%, 211 cells; the 3-NOP cells have no CAPRI
  record), the Green Deal's level changes within 0.022 points of the run before (feed per head within 1.5 points).
  Left: the ration factors are built for capri_ref_2030's herd growth, the default trajectory; a run on another one
  (--trajectory captrd) scales the herds by other factors and its 2030 totals would differ from CAPRI's by the ratio
  of the two herd growths (a run-time form, the run dividing by its own herd growth, would remove that). The manure
  CH4 1-5% below CAPRI's for the cattle is the chain's methane per head at CAPRI's 2030 start against the solved
  reference's (the capri_ref factors give CAPRI's CH4MAN totals exactly; the chain's 0.960-1.001, one value per region
  for its cattle), not the rations: to trace.

<a id="k243"></a>
### K243: the feed rations' energy and protein values were the model's fit, not CAPRI's calibration duals (found and fixed 2 December 2026)

Found while measuring DEP-30's animal options against CAPRI's ini-run costsaving0 (knowledge base
plans/dep30/ANIMAL_OPTIONS_MARGINAL_2026-12-02.md): the model valued the dairy cows' supplements 4-74% above CAPRI, and
the options' value per head is the requirement changes times the requirements' duals. The rations' calibration
(capri_mod/feed/ration.py Ration) took the energy and protein values from a non-negative least squares fit of all
flexible feeds' prices on their contents, registered in docs/FEED_RATION.md as a stand-in for the duals of CAPRI's
calibration step. Against CAPRI's own 2030 requirement duals per unit (res_2_1730greendeal_refdefaulta, dataOut
D_ENNE and D_CRPR, reports/margcr.gms l. 36-48, over p_animReq x p_animProdDays) the fit put the dairy cows' value on
protein: energy 0.23-0.97 and protein 1.02-1.74 times CAPRI's (DCOL in DE210000, DK000000, FR520000, IR010000,
NL220000, PL220000; Poland close).

CAPRI's duals are not a fit. They are the same for every animal of a member state and solve the two conditions
UVAG/1000 = lamE ENNE + lamP CRPR of FCER and FPRO at its unit values: at the reference run's own UVAG 5,192 of the
5,452 rows (regions, animals, members) within 4.4e-5, the other 260 without that run's UVAG under the member-state
code; at sim_ini_21730's 2030 UVAG the EU and the other countries within 4.5e-5 but Norway and the United Kingdom,
whose reference run's feed prices are not sim_ini's (the United Kingdom's FCER 442.8 against 184.9 EUR per t). The reason is supply/prep_cal.gms l. 195-243: the calibration step fixes every feed coefficient at the base
ration but the first two marketable feeds in FEED's order (p_ordFeed), so the requirement rows' duals price these two
at cost; the feed PMP constants then follow from v_feedInpCoeff.M (pmp_terms/define_const_pmp_param.gms l. 126-138).

Fixed: the rule is ported (capri_mod/supply/equations/prep_cal.py p_ordFeed, REQSE_M) and Ration uses it with
supply.feed_ration_duals "capri" (the default; "nnls" the fit). No CAPRI result is read by the model: CAPRI's duals are
a validation file (capri_data/validation/greendeal_2030/capri_ref_req_duals_2030.csv,
tools/build/build_feed_req_duals_2030.py), the check. On the model's own 2030 prices the rule gives them within 4.2e-5
in all 2,723 rations CAPRI has (capri_mod/tests/test_feed_ration_duals.py, four tests). FCER and FPRO are the free
feeds of all 2,726 rations; both have a positive base amount everywhere.

Effect on the runs: none beyond the solver's noise. The six-region Green Deal pair (DK000000, IR010000, NL220000,
DE210000, FR520000, PL220000; both converged in 21 iterations) with the rule against the fit: every activity within
2.4e-6 relative at the base and 6.1e-8 in the scenario, every animal's level and feed per head the same to 1e-4
points. This is as it should be: a change of the nutrient values moves each feed's CNST by the change times its
contents; in a simulation the requirement rows' own duals (equalities) absorb it, the herd's linear term compensates
the base ration's cost (CNST x0), and the options' linear terms, calibrated on the model's own marginal value at 0
(DEP-30), absorb the change of their value. The values matter where CAPRI's numbers meet the model's: the animal
options' value at the base against CAPRI's costsaving0 is now 0.993-0.998 of it at the median (it was 1.2-1.6; with
CAPRI's costsaving0 in the linear term 16 of 211 cells would leave their share 0 at the baseline, 148 with the fit),
and the requirement values the model reports per nutrient. The 16 cells (FR520000's bulls and heifers among them,
V 7-10% below CAPRI's) follow the members' requirement per head, which differs from CAPRI's 2030 by -10% to +6.5% for
the bulls, heifers and calves (the dairy cows exactly): the members' rations are the animal's normalised to the
model's own base member shares (member_rations). CAPRI's ini run (refpol_endotech_all_ini, the source of
costsaving0) has the same duals as its reference within 1.2% (cattle) and exactly (pigs) in the six regions, so the
ini run's duals are not the cause (corrects the knowledge base note of 17:18).

- **Status:** fixed (wt_bnd, local): the method is CAPRI's; no result changes under the current defaults.

<a id="k242"></a>
### K242: the farms' profit per product of the non-EU regions reproduces CAPRI's reference run, not its Green Deal step (found 2 December 2026)

Since 2 December 2026 the market's welfare report attributes the farms' profit of the market regions without supply
models to CAPRI's netputs (p_welfareRes(RMS, "ProfitAgr", XX1), reports/welfare.gms l. 289-339: the prices shifted
one after the other in CAPRI's label order, capri_data/2017/market/noneu_supply_order.csv; capri_mod/market/welfare.py
_welfare_agr_xx1; MarketEquilibrium.welfare_products, added to the run's welfare_products table; register DEP-43).
On the model's tables (the market supply Hessian of noneu_market_supply_nq.csv, the constants by arm/cal_cnst_terms.gms,
the calibration point's production, land and rents) and CAPRI's prices it gives CAPRI's 2030 reference run of the
Green Deal group (res_2_1730greendeal_refdefaulta) in all 45 regions without a supply model in CAPRI: 1,582 product
and land-type cells, the largest relative difference 4.6e-6, the median 9e-9
(capri_mod/tests/test_noneu_land_welfare.py, two tests: the equations and the run's report). CAPRI's Green Deal step
(res_2_1730greendeal_lnds8_org18_pest20_mine13crp_surp30_diet00_oth00defaultA) is not reproduced the same way: the
products' values are off by a median 0.27% and up to 8.7% (AFR_LDC sugar; pork in several regions), its land rows
exactly. The prices at TRD are CAPRI's calibration prices in both runs (the land rows carry the cross terms with
every product after them; the market data file's copy of DATA at TRD, chk_market_data_greendeal_greendeal_scenarios,
uploaded 10 November, equals CAL). What differs in the step is not in the material held: its production at TRD as the
report read it (saved before the simulation loop, capmod.gms l. 1340 and 1557) or the prices its report used against
its dataOut. Knowledge base: plans/dep43/PRODUCTS_ATTRIBUTION_2026-12-02.md, gate_agr_diff.py.

Not covered: CAPRI's regions with supply models (Norway, the UK, Turkey, the Western Balkans), whose profit CAPRI takes
from their supply models (welfare.gms l. 360-380; the model has their market functions only, registered); FEDE, the
last of the order, whose row's own diagonal is not in the model's tables (its term is ProfitFeed's in the model,
registered); Switzerland's raw milk (2.1%): CAPRI's PS_CAL adds the milk's support (PSEd + PSEi + AREP (1 - DECP)),
which noneu_market_supply_nq.csv does not carry.

- **Effect:** the report per product only; the model's total ProfitAgr is unchanged (its own integrals and the land
  rows, DEP-43).
- **Status:** open. Would settle it: the Green Deal step's toWelfare.gdx (CAPRI's scratch folder, output\temp\1 in
  the project lead's runs, written at the reporting stage) or a rerun of the step.

<a id="k241"></a>
### K241: the standalone inner fertiliser model weights a crop group's need by its prior per hectare (found 2 December 2026)

Found while checking AT330000's residue pool in the Green Deal step (K219; scratchpad fdgd/check.py, knowledge base
plans/k219/K219_2026-12-01.md). capri_mod/fert/inner_fert_dist.py InnerFertDist.base_need_weight gives each crop group
(NGRP) the need e_M x mine + e_E x excr + e_C x cres per hectare of the group's prior (CAPRI's base allocation) times
the group's area and a need factor. CAPRI's need side is NUTNED_ (supply/supply_model.gms l. 1095), the sum over the
group's crops (CACT_TO_NGRP) of each crop's level times its own need, so a group's need per hectare moves with its
composition. The two agree at the reference composition; they part when a group's crops move against each other (OAFC
with the fallow in a Green Deal step: the fallow's low need is weighted at the group's prior per hectare).

Effect: none in the 2030 runs. The regional NLP solves the allocation with each crop's own need (the coupled
fertiliser distribution, supply_result.fert_dist_model), and the accounts take it from there; the standalone path runs
only where the NLP gives no allocation (capri_mod/environmental/environmental_module.py l. 544-563) and for the caps'
base, at the reference composition. It is a trap for a standalone check at a scenario point: such a check should give
the groups CAPRI's own need (nutNed_rhs of reports/fert_dist_results.gms l. 117) rather than base_need_weight's.
Left as it is on 2 December 2026 (a change moves no run's result). **Fixed 3 December 2026** (the project lead: "go on
with the fixes"): InnerFertDist.crop_need_weight takes NUTNED_'s sum over the group's crops of each crop's level x its
own need (DATA(crop, NITF), 0 without a main-output yield) x its need factor, scaled to the group's distributed need
at the priors' composition, so the group's need follows its crops and the base point is unchanged; the accounts'
standalone path passes each crop's need (environmental/nitrogen.py fert_distribution). The caps' base (at the
reference composition) keeps base_need_weight, which equals it there. Tests: test_inner_need_weight.py.

<a id="k240"></a>
### K240: An IPOPT library with OpenMP left the starting process on one thread in its first regional pass and in the market's solves (found and fixed 1 December 2026)

Found by the market benchmark of 1 December 2026 (the project lead: the whole market by IPOPT, "compare with the same
processes and threads"; tools/check/bench_ipopt_linear_solvers.py "spral-2", knowledge base
plans/cloud/CLOUD_HEAVY_JOBS_2026-12-01d.md): the market's IPOPT with our SPRAL in OpenMP and supply.nlp_omp_threads 2
ran at 100% CPU with no OpenMP thread (the process's light-weight processes 2), 244.9 s against 257.2 s at one thread.
Cause: capri_mod/utils/ipopt_library.py sets the starting process's threads (for_parent) only once the library is in
the process (active()), and the library was loaded by solver_options.linear_solver_options inside the first region's
solve, after that check, with one thread (ensure_loaded); the market's IPOPT loaded it the same way (market_chain) and
set no threads at all. So a run without workers (run.n_workers 1) solved its first pass and its market on one thread
until its second pass, and a market-only tool (the solver battery) never had more. Runs with workers were not
affected beyond that: the workers set their threads after the fork (for_worker), the library being loaded in the
parent by the first region's solve before the fork. Fixed: the regional pass calls linear_solver_options before the
check (region_loop._solve_regions), and the market's options call ipopt_library.for_market after loading: for_parent's
rule with the run's configured workers (run.n_workers; 0 the machine's cores), so supply.nlp_omp_threads only where the
process will not fork. Measured after the fix: "spral-2" with OpenMP threads present (CPU up to 200% at moments),
259.4 s, no faster than one thread (MUMPS with two BLAS threads 184.8 s against 292.9 s). No effect on results (the
same solves, the threads of the linear solver only). Tests: capri_mod/tests/test_ipopt_library.py
(test_the_regional_pass_loads_the_library_before_it_sets_the_threads,
test_the_market_solve_sets_the_threads_by_the_configured_workers).

<a id="k239"></a>
### K239: the young animals sold counted twice in the 2030 output value per head (found and fixed 1 December 2026)

Found by DEP-9's E4 (the results per CAPRI activity, plans/dep9/E4_MEMBER_RESULTS_PLAN.md in the knowledge base):
DK000000's four calves' members had a 2030 base TOOU 7.8% above CAPRI's 2030 reference per animal, all four alike
(IR010000's +0.7%). At 2017 the model's CALV output value is CAPRI's (743.83 EUR x 492.39 thousand heads = 366.25 EUR
million = CAPRI's sum of TOOU x LEVL of CAMF, CAMR, CAFF, CAFR in res_17DK). At the 2030 base the veal and the manure
together equal CAPRI's (93.13 + 16.16 = 109.29 EUR million in 2017 money), the young animals sold are CAPRI's heads
(YBUL 118.03 = CAMR's LEVL, YHEI 212.48 = CAFR's), and their value was 232.61 against CAPRI's 207.95 (YBUL 922.19 and
YHEI 737.73 EUR in 2030 money over the deflator 1.27722): 11.9% above for both. Cause: project_data first adds the year's
young animals to the total output per head (projection/prices.py apply_capri_prices_2030: c x v0 x f - c0 x v0 from
the young-animal tables, c the year's coefficient, v0 the base value, f CAPRI's real price ratio), then
_project_livestock scales the whole output value (and the market revenue) per head by the animal's yield factor, CAPRI's
2030/2017 yield of the reference trajectory (CALV: 1.108 in DK, 1.006 in IR), so the young animals' change was taken
twice. The young animals bought were not affected (livestock_cost_coef is not scaled; since 17f117d they are CAPRI's
2030 YANI). Fixed: apply_capri_prices_2030 records the young animals sold per head (data["young_output_value"]: the
year's c x v0 x f in the output value, the base year's c0 x v0 in the revenue, which takes no d_yo), and
_project_livestock scales the rest: (v - y) x F + y. Every producer in a young-animal category with CAPRI's prices
(YOUNG_PRODUCTS: calves, young cattle, cows, piglets) is corrected with it: the dairy and suckler cows' calves, the
heifers' replacement cows, the sows' piglets. Left: the pooled categories' value (v0 the base year's mix of the two
sexes, f the mean of their ratios) puts DK's young animals sold about 3% above CAPRI's 2030 value. Tests:
capri_mod/tests/test_young_output_value.py. Gate (the Green Deal pair IR010000 + DK000000, 2a7686c against 7413106): the solution the same (activities 8e-15, prices 4e-11); MGVA lower by the young animals' double count and PMPLevl higher by the same, agProdSurplus unchanged (DK -57.75 EUR million, of which calves -22.5, sows -29.4, dairy cows -7.1; IR -17.0); every animal's 2030 base TOOU within 1.1% of CAPRI's 2030 reference (before: calves +7.8% in DK, sows +3.8% and +5.0%).

<a id="k238"></a>
### K238: FIX-2 was a misreading: LEACHN_'s low-emission application term stands inside the manure bracket (found and fixed 30 November 2026)

Found while re-reading every cited line for the Bonn questions (knowledge base plans/to_be_sent_soon_to_bonn.md).
Register FIX-2 (20 October 2026) read supply/supply_model.gms LEACHN_ as adding v_ammoAppLeaAgg to the leaching
factor outside its brackets (`... + v_ammoAppLeaAgg(RUNR)))`, l. 3413), so that low-emission application would lower
the leaching share against CAPRI's literature table (prep_data_LitRev.gms p_reducGains: LNA_low liquid Leach -0.24,
positive = less loss; copied unchanged to no3mlea, ammo_tech.gms l. 2293). Counted bracket by bracket (l. 3401-3413),
the term closes the bracket opened by `- v_nmanInputSh(RUNR) * (`: LEACHN_'s first factor is

    1 - no3lea(WinterCov) wc - nminSh x sum_fert (shares) NO3SLEA - nmanSh x (sum_fert (shares) NO3MLEA + agg)

so with agg = v_ammoAppLeaAgg < 0 (AMMOAGG_, l. 3427-3440) adoption raises the leaching share by nmanSh x the options'
effect, as CAPRI's data say. CAPRI's code is consistent; the error was ours. The model's form "capri" (+ agg outside)
was not CAPRI's, and its default "consistent" (- agg) took the effect unweighted by the manure share of the N input.
The model's docstring of LEACHN_ quoted the statement correctly; the reading of it was wrong.

Fix (options-per-member, local): n_flow.LEACHN_B1 as CAPRI writes it (environment.ammapp_sign "capri", the default;
"consistent" kept to reproduce the runs of 20 October - 30 November 2026); the initial factor B1_ini (L = leach_ini x
B1 / B1_ini) with the current input shares, as B2's (REGISTERED), in the accounts (environmental/nitrogen.py) and the
regional NLP's GWPN2OLEA_ row (regional_nlp/gwp_rows.py). Register FIX-2 withdrawn (section 5); README's table of
corrections and DEPARTURES_FROM_CAPRI.md updated. Tests: test_n_leaching_follows_capri (CAPRI's form against the
earlier one on B1), test_gwp_rows (the rows equal the accounts at a tax solution; the auxiliary variables) passed.

Measured 30 November 2026 (DK000000 + DE110000, the 2030 carbon tax at EUR 50, scratchpad k238/; the same code with
"consistent" against "capri"): the baseline identical (the accounts within 8e-11: at the initial shares B1 = B1_ini in
both forms); under the tax the leaching share 0.0890 -> 0.0877 in DE110000 (-1.5%) and -0.05% in DK000000, the leaching
N2O -0.8% and -0.05%, GGWP -6e-5 and -9e-6 relative, the activities within 1.7e-5 (DE110000's winter cover +0.7%, its
inhibitor on mineral N +0.2%). The ammonia options are held at their initial shares by default (K152), so agg moves
only with endotech.ghgTechAmmEndog 1; the term's weight nmanSh changes the factor's base, through which the fertiliser
options' and the winter cover's effects act.

- **Status:** fixed 30 November 2026 (options-per-member, local).

<a id="k237"></a>
### K237: The carbon-tax checkpoint ran out of memory: GWPN2OLEA_'s dense Hessian in the regional NLP (found and fixed 30 November 2026)

ckpt6 (test/market-bounds-fert-options at 09e90e0, the cloud's report of 30 November 2026): the Green Deal run
converged (33 iterations, 1:44:22); in the carbon-tax run the supply side of the first scenario loop took 916 s
(ckpt3: 64 s) and the second loop was killed by the out-of-memory killer (a regional-solve worker at about 7 GB, the
container's 15 GB). Measured here on DE210000's problem of a tax solve (EUR 50): GWPN2OLEA_, in the regional NLP since
957ea9c (supply.ghg_tax_form "capri_rows", the default since 09e90e0), writes its terms as products of sums over many
variables (the crops' sums times the leaching share L, itself a ratio of the purchases, the manure applied, every
crop's residues and the manure cascade's sums), whose Hessian is dense over the union of their variables: the
Lagrangian's Hessian 31,669 nonzeros and 896,003 instructions, against 7,491 and 131,657 without the row (GWPCH4ENT_
and the manure N rows add about 1,000 nonzeros); its derivative functions took 2.0 s to build per new solver against
0.2 s, and a worker keeps up to 64 solvers (run.nlp_cache_size), two per region (the cold and the warm start's).

Fix (options-per-member, local): the row's sums (the crops' F, mann, dep, res and fix; the manure cascade's sums;
AMMOAGG_'s sums), the manure applied, the mineral N's cascade terms, the options on applied manure's NO3MLEA sum and the
leaching share itself as auxiliary variables with their defining rows (capri_mod/supply/regional_nlp/aux_vars.py; CAPRI
keeps v_nitrBalance(Leach) and v_emiLoss as variables with their equations): 18 variables and rows in DE210000, the
Hessian 7,592 nonzeros and 140,141 instructions, its build 0.27 s; and the derivative functions shared by the solvers
of one graph (solver_options._DERIVS). The solution is the same: DE210000's tax problem solved both ways, the objective
equal to 16 digits and the rows within 1e-13; the two-region carbon-tax run (FR520000, DE210000) against the
written-out form: the activities within 3e-14, the GWP rows and the accounts equal at the printed precision; the tax
loops' supply side 4-7 s against 16-26 s. Test: capri_mod/tests/test_gwp_rows.py
test_the_leaching_rows_auxiliary_variables_leave_the_solution (IR010000, the objective within 1e-9, the rows within
1e-7, the smaller Hessian).

- **Status:** fixed 30 November 2026 (local); the next checkpoint's full-EU carbon-tax run confirms it.

<a id="k236"></a>
### K236: The legume share at the 2030 baseline against CAPRI's ini-run reference: PT300000; the urea substitution not comparable with that run (found 30 November 2026)

With CAPRI's form for both options (supply.fert_option_cal "capri", 30 November 2026), the 2030 baseline (the Green
Deal reference's technology settings; the 15 regions of the fertiliser options' second probe, K233; scratchpad
legurea/probe3.json) keeps both at 0 in all 15. CAPRI's reference at hand (res_greendeal_refpol_endotech_all_ini_21730.gdx:
pol_input/greendeal/refpol_endotech_all_ini.gms, %ghgTechCali% ini, CAPRI's ini calibration run) has:
- the legume share at 1 in PT300000 and 0 in every other EU region. The option's terms in that file are those the
  model takes (pmpParLin with p_fertCostGains, K234), so PT300000 is a difference, in the region of K233's inhibitor on
  mineral N (CAPRI's at its bound, the model's at 0): the model's value of N there is below what CAPRI's solution
  implies.
- the urea substitution at its MaxShare in 230 of the 236 regions with the option: not a difference. In its ini and
  max calibration runs CAPRI sets the regions' costParLin of every ammonia option to 1e-10 (envind/ammo_tech.gms
  l. 2825-2832) and computes the options' calibration terms only with %ghgTechCali% off (l. 2839-3360), so the run's urea
  option costs nothing: the file has costParLin 1e-10 for all 230 NUTS 2 regions and no pmpParLin, pmpParSqr or Subs0.
  The model takes the simulation's terms (Subs0 at 0, Subs1 = 1.2 costParLin at MaxShare, per t of N bought;
  l. 3041-3047, 3100-3107). With them, at the member state's mineral N price the NH3 N the option avoids is worth
  othImpact x UVAG (PT300000: 0.1187 x 1544 = 183 EUR per t of N bought, the model's money) against Subs0 141, so even at
  that price the share would stop near 0.007 there; the model's own value of the N kept leaves it at 0.

PT300000's legume share with K233's trace (30 November 2026): in CAPRI's ini run PT300000's inhibitor on mineral N sits at
its MaxShare with a value of the N saved at least 1.6 times the model's, so CAPRI's value of N there is well above the
notional value at the member state's mineral N price that p_fertCostGains carries; the legume share at 1 follows from
the same value of N in CAPRI's solution (its linear term at 0 is Subs0 at that notional value). Not traceable further
without the ini run's duals of the N balance rows (K233).

Checked 3 December 2026 against CAPRI's Green Deal step, a simulation run (%ghgTechCali% off; dataOut's SHARE and
MaxShare of UreaSubst per crop, res_2_1730greendeal_lnds8_..., read with the GDX library): CAPRI adopts the urea
substitution in 99 NUTS 2 regions (median share 0.017, largest ES120000's 0.233 of its MaxShare 0.258; Germany 29
regions, Spain 17, Poland 14, Turkey 12) and the legume share in ES620000 (0.927), CY000000 (0.095) and PL520000
(0.011). The model at CAPRI's Green Deal prices (the five-unit run of K189 item 7): DE210000 0.0123 (CAPRI 0.0171),
ES120000 0.0048 (CAPRI 0.233), NL220000, FR520000, PL510000 0 (CAPRI 0). ES120000's gap goes with its mineral N: CAPRI's
falls by 97.7% under the cap (mine13crp), the model's by 59.9% at the same prices, so CAPRI's value of the N the
option keeps there is far above the model's (the regional response, K219's kind).

- **Status:** open: PT300000's legume share explained as far as K233's PT30 trace goes (CAPRI's value of N there); the
  urea substitution compared with CAPRI's Green Deal step (3 December 2026, above): close in DE210000, far below in
  ES120000 with that unit's mineral N response; the full EU's comparison with the next checkpoint run.

<a id="k235"></a>
### K235: The options calibrated with the model's own marginal value at the initial share: CAPRI's ini-run numbers to be ported (recorded 30 November 2026)

DEP-30's rule calibrates the linear term of several options at their initial share with the regional model's own
marginal value of the share, where CAPRI's calibration reads that marginal from its ini calibration run
(costsavings_ini_*.gdx, v_Miti's marginals with the shares held at the initial ones; capmod.gms l. 1649-1651): the
tillage options (envind/tillage.gms l. 656-660), the buffer strips (bufferStrips.gms l. 2347) and the landscape
features (landscape.gms l. 558-567); CAPRI's ammonia options (ammo_tech.gms l. 3366-3379), cover crops
(cover_crops.gms) and RedFert's limits read the same file. The project lead's decision (30 November 2026): keep the
model's own marginal for now, and port CAPRI's numbers later. CAPRI's marginals at hand: capri_data/sources/
intermediate/ghgtech/capri_costsavings_2030.parquet (ConsTill, NoTill, WinterCov, the animal options, LegSh, FALLOW),
capri_costsavings_buffer_2030.parquet and capri_costsavings_landscape_2030.parquet (the jul15 ini run holds the strips
at 0 with marginal EPS and the features fixed at 0: neither was in that run's model, register DEP-8 (a)).

Measured 30 November 2026 for the tillage options (the dumped regional problems of a 2030 run, CAPRI_NLP_DUMP): the
increment DEP-30's rule adds to CAPRI's pmpParLin (tillage_options.csv pmp_lin, built with CAPRI's costsaving0) is at
most 0.0037 EUR per ha of tillage area (FR520000 NoTill; DE210000 -0.0003, ES410000 -0.0002, HU320000 -0.0001,
PL220000 0.0005, RO010000 -0.0002; ConsTill 0 everywhere, its costsaving0 0), against NoTill's costsaving0 of -0.10 to
-0.35 EUR per ha and costs of 21 and 44 EUR per ha: the regional model's own marginal value at the initial share
reproduces CAPRI's ini-run marginal in those regions. CAPRI's form ported as a setting, supply.till_option_cal "capri"
(S577: no increment; test_till_option_cal.py), the default "model" by the project lead's decision. Not ported: the
buffer strips and the landscape features (CAPRI's jul15 ini run has neither, register DEP-8 (a)). Since 2 December 2026
CAPRI's form for both too: supply.buff_biod_option_cal "capri" (S593, the default): the tables' pmp_lin with CAPRI's
costsaving0, which is 0 for both in that run (EPS for the strips, the features fixed at 0), no increment; "model" keeps
DEP-30's increment; inert in the Green Deal group (test_buff_biod_option_cal.py).

Measured 30 November 2026 for the ammonia options (the same dumps: ES410000, FR520000, HU320000, PL220000, RO010000;
667 options, 227 at an interior initial share, 440 at 0; scratchpad k235amm/cmp.py) against CAPRI's costsavings0
(ammo_tech.gms l. 3366-3373: the jul15 ini run's v_Miti.m x 365 / (LEVL x DAYS), over the deflator 1.2772): the model's
own marginal value V0 of the share at its initial share is CAPRI's closely (interior options: the median difference
0.005 EUR per place, 1.8% relative; at 0, where the term is set, e.g. the dairy cows' AmmAppHE 4.180 against 4.183,
the pigs' AirPurCovHigh 4.601 against 4.607 EUR per place, the median by animal and option). Outliers: anaerobic
digestion (not in CAPRI's MitiTechAmm, sets.gms l. 9134, so CAPRI adds no costsavings0 to it), PL220000's poultry
application pair (the group's shares sum to 1; the fit gives the common part to the group row's multiplier), PL220000's
CovStorHigh (+4.7 against -4.1), the bulls' application options (median 2.05 against 1.19). The form differs at a share
of 0: the calibration (calibration.py, the ammonia block) leaves the option's linear term at max(Subs0, V0), where
CAPRI's is Subs0 + costsavings0 (l. 3128-3138 and 3366-3373), so 292 of the 440 options at 0 sit exactly at the point of
adoption where CAPRI's need a gain of Subs0 to start: K196's correction of the fertiliser options (21 November 2026)
never reached the ammonia block. And the ammonia shares are free variables in the multiplier fit, where CAPRI's ini run
holds them fixed (its duals carry no option's first-order condition). Both act only with endotech.ghgTechAmmEndog 1:
CAPRI's runs and the model's default hold the options at IniShare (K152).

CAPRI's form for the ammonia options (30 November 2026, options-per-member, local; supply.amm_option_cal "capri", S578):
the linear term at every initial share Subs0 + V0 (calibration.py: pmpParlin_fertTech_DEP30(Subs0, r / den), r the
residual before the share's bound), with the model's own V0 for CAPRI's costsavings0. Checked on DK000000 + DE110000
under the carbon tax at EUR 50 with the options free (endotech jrc121368; scratchpad k235amm/runs, the regions' last
NLP builds dumped): the 22 and 17 options at 0 that sat at the point of adoption have their term raised by Subs0
exactly (to 1.6e-15), the 42 and 39 others at 0 get Subs0 + V0, the interior options' terms are unchanged (0
difference); the outcome: air purification 1.2% -> 0.1% of the places, covered storage 47.8% -> 47.1%, NH3 +68.1% ->
+68.6% against the baseline, the activities and prices within 0.05 points. The same setting takes the shares out of
the calibration's multiplier fit, as CAPRI's ini run holds them at their initial shares (supply/set_miti_bounds.gms
l. 158-174), so its marginals, costsavings0, carry none of their first-order conditions. Checked on DK000000 + DE110000
in the Green Deal (default settings, the options fixed in the solves): the activities' linear terms within 1.2e-7
relative, the activities within 4.6e-8. The options' own terms change where a group's row bound at the base: DK000000's
poultry application pair -1.38 / +1.38 -> 6.77 / 9.54 EUR per place, the common part the row's multiplier had taken,
as K235's PL220000 case against CAPRI's costsavings0. Seen in
the same runs, not from this change: under the tax the options on applied manure move to the group's bound (fertiliser
timing on manure 0.80 in DK000000, 0.65 in DE110000; the inhibitor on manure 0.20 and 0.35), and since timing raises
the application NH3 by CAPRI's othImpact (K228), the livestock NH3 rises (DK000000 84.1 -> 110.9 kt with the ammonia
options fixed, the default): CAPRI's own data and mechanism, to look at in ckpt7's full-EU carbon tax. The tillage
options in CAPRI's form by default since 30 November 2026 (supply.till_option_cal "capri", the project lead).

Measured 1 December 2026 for the winter cover (the same six-region dumps of 30 November; scratchpad
k235amm/cmp_catc.py): CAPRI's costsaving0 (cover_crops.gms l. 737-739, the jul15 ini run's v_Miti.m(catc, WinterCov,
CO2SEQ) / UAAR, over the deflator 1.2772) against the model's calibration term (dabat catc, per ha of UAA): PL220000
63.97 against 64.19 EUR per ha, but ES410000 15.86 against 12.49, FR520000 31.31 against 104.32, HU320000 10.77 against
5.01, RO010000 14.40 against 8.80. The two are not at the same point: CAPRI's ini run has the catch crops' share at
0.040 (ES41), 0.217 (FR52), 0.019 (HU32), 0.040 (PL22), 0.019 (RO01), the model's base at 0 (ES41, HU32, RO01: the share
held at 0), 0.054 (FR52) and 0.032 (PL22). So porting CAPRI's number needs CAPRI's ini-run share as the initial share
with it, which is K188's question (the winter cover's reference form at the CATC activity's input cost); not a
number swap.

- **The winter cover in CAPRI's form ported as a setting (5 December 2026, the project lead's "do k235"):** the
  difference measured on 1 December is the initial share itself. CAPRI's IniShare is max(p_catchCropShSAPM, p_ccEfa)
  (cover_crops.gms l. 349: SAPM 2016's cover-crop share of the crops other than grassland and the EFA 2015 catch-crop
  area, over UAAR at Y), the share CAPRI's ini run holds (its v_Miti levels are that value within 2e-6 in all 250
  regions: the carbon balance's port, wintercov_inishare_2030.csv); the model's table took CAPRI's 2030 reference CATC /
  UAAR, the base share of the model's calibration (K188), different in 227 of 250 regions (ES410000 0 against 0.040,
  FR520000 0.053 against 0.217, DE210000 0 against 0.104). winter_cover_option_<year>.csv now carries CAPRI's form beside
  the model's (columns *_capri: IniShare, MaxShare at least it, the curve of l. 550-700 there, costsaving0 = the jul15 ini
  run's v_Miti.m / UAAR over the deflator, pmpParLin with it, l. 732-744; the model's columns byte-identical), and
  supply.catc_option_cal (S609) chooses: "model" (the default) the curve at the base share with DEP-30's term; "capri"
  CAPRI's curve and term with no increment, the base share kept as the start (so the option is not at its optimum at
  the base: a run that frees it moves the share toward CAPRI's calibrated one before any tax effect). Both act only where
  a run frees the option (an emission tax without FixMiti; the Green Deal group and every run without a tax hold it,
  K170, K188); at 2017 no ini run (costsaving0 empty) and both read "model". CAPRI's costsaving0 ranges -43 to 57,377 EUR
  per ha (median 29; PT200000 57,377, EL220000 2,434, IT130000 1,764: CAPRI's own ini-run marginals). Tests:
  test_catc_option_cal.py (the columns are CAPRI's statements; CAPRI's first-order condition at its IniShare),
  test_capri.py (the spec under both settings). Not measured: a tax run with "capri"; "capri" the default since 21:16 (the
  project lead), so a tax run starts from a share the model's base does not hold, as CAPRI's ini-run point.
- **Status:** the tillage options in CAPRI's form (the default) and the ammonia options' form ported (30 November 2026);
  the buffer strips and the landscape features in CAPRI's form (CAPRI's costsaving0 0, the default; 2 December 2026);
  the winter cover's CAPRI form as supply.catc_option_cal "capri" (5 December 2026), the default since 21:16 (the project
  lead: "ok"; the emission-tax tests pass under it); open: CAPRI's numbers (costsavings0) in place of the model's own marginal for the ammonia options (the
  project lead's "port later"; the model's own value within 1.8% of CAPRI's at the median) and RedFert's limits (off in
  CAPRI's Green Deal group).

<a id="k234"></a>
### K234: The legume share's p_fertCostGains against CAPRI's 2030 reference: UKN00000, FI130000 and FI200000 differ (found 30 November 2026)

With CAPRI's form for the legume share (supply.fert_option_cal "capri", 30 November 2026), the option's linear term
adds CAPRI's p_fertCostGains (envind/leg_share.gms l. 53-73; capri_mod/supply/equations/leg_share.py
p_fertCostGains; legsh_option.csv fert_cost_gains, tools/build/build_legsh_option.py). Against CAPRI's 2030 reference
(res_greendeal_refpol_endotech_all_ini_21730.gdx p_ghgMiti(r, OFAR, LegSh, BioFix, pmpParLin) less the table's
pmp_lin, in one money): 182 of the 185 regions within 5e-9 relative (AT110000 5.971008 EUR/ha in the model's money);
UKN00000 +22.6 % (23.39 against 19.07), FI130000 +0.52 %, FI200000 +0.50 %. In the three, 1 - p_emiLoss(r, NETF, N,
GasRunTot) is CAPRI's (UKN00000 0.930004, the reference's p_emiLoss 0.069996), the member state's othImpact BioFix
is CAPRI's (UK 1.677928, FI 1.990372; CAPRI's formula takes the member state's, sum(R_RAGG(RU, MS), 1 + o) - 1) and
the unit value of NITF is the member state's; the difference is in the product DATA(r, OFAR, NITF, Y) x
p_nitrFact(r, OFAR, BioFix) x v_cropNutNeedMultFact(r, NITF, T) x DEFR at the point leg_share.gms runs in CAPRI's ini
run, which the reference file does not carry. The same D, b and k enter the option's need_share
(NUTNED_LegSh_needShare), so its N effect in the three regions may differ as well (not checked). FI's two regions are
among those with a need multiplier above 1 (1.097, 1.163); UKN00000's is 1, and its DATA(OFAR, NITF) from fertned.gms's
rerun is 227.10 kg N/ha (sim_ini_21730's DATA at Y 234.33).

Traced 30 November 2026: CAPRI's DATA(r, FLEG, LEVL, BAS) has no entry for UKN00000, FI130000 and FI200000
(sim_ini_21730's DATA: none of their FLEG rows; CAPRI's own costParLin of the three, 85.147742 in 2030 money, is the
member state's input cost unscaled, i.e. 1 - FLEG = 1), so CAPRI takes 0 for them in fertpar.gms l. 305-306
(p_nitrFact(RS, OFAR, BioFix) = the grassland rate x (1 - FLEG) + the FLEG rate x FLEG) and in leg_share.gms l. 40-43
(the cost terms x (1 - FLEG)). The builders took the member state's share where the region had none
(build_legsh_option.py and build_capri_crop_n_coefs.py: fleg.get(region, fleg.get(ms))): UKN00000's b 0.058844
against CAPRI's 0.05 (the gain's ratio 0.8497: 23.39 x 0.8497 = 19.87, CAPRI's implied gain with its own pre-gain
pmpParLin) and its costs scaled by 1 - 0.0126. Fixed: the region's own share, 0 where CAPRI's DATA has none. The
legume table against CAPRI's reference: costParLin and pmpParSqr 185 of 185 within 5e-9, the gains within 1e-8 (UKN00000
9.98e-9; pmpParLin 181 within 5e-9, NL110000, NL130000, NL340000 and NL420000 within 4e-8 from the gains' rounding).
The crops' N coefficients change in the three regions' OFAR only (biofix_rate 0.05: capri_crop_n_coefs_2030.csv; the
fertned parts unchanged), so their 2030 N balances move slightly.

- **Status:** fixed 30 November 2026 (options-per-member, local).

<a id="k233"></a>
### K233: The fertiliser options' baseline shares in CAPRI's form, the differences from CAPRI's reference (found 30 November 2026)

With CAPRI's calibration of the fertiliser options as the default (supply.fert_option_cal "capri",
supply.fert_slope_with_saving true, 30 November 2026), the 2030 baseline's shares against CAPRI's own 2030 reference
(res_greendeal_refpol_endotech_all_ini_21730.gdx v_Miti; the second probe, 15 regions, scratchpad dep30/probe2_*.json,
plans/dep30/PROBE2_SHARES_2026-11-30.md in the knowledge base). They match within 0.01 in IT33, PT11, NL23, RO01 and
RO06 (the inhibitor on mineral N) and NL41, RO02, RO06 and ES13 (timing on applied manure, within 0.02), and the
controls stay at 0. Left:
- PT30: the inhibitor on mineral N stays at 0; CAPRI's is at its bound, 0.588. The first-order condition at 0 with
  CAPRI's beta was +6.0 EUR per t of N need in the first probe (dep30 check, section 6), so the model's own value of
  the N saved is below what CAPRI's solution implies there.
- NL41: the inhibitor on manure stays at 0 (CAPRI 0.107); ES13's moves to 0.027 (CAPRI 0). Both share TotMit_ with
  timing on manure, which is near its bound in NL41 (0.899, CAPRI 0.893).
- Timing on manure above CAPRI's in BG02 (0.521 against 0.393), ES12 (0.291 against 0.242) and RO01 (0.296 against
  0.228).
Each follows from the regional model's own value of N (manure N for the options on applied manure) at the solution,
which the options' first-order conditions compare with CAPRI's notional prices; the regional N balances differ from
CAPRI's for the reasons in K196 (the activities, the fertilisation block). The 15 regions are a sample: the full EU's
baseline in CAPRI's form is checked in the cloud run before dev.

Traced for PT30, 30 November 2026. CAPRI's ini-run terms for PT300000's inhibitor on mineral N
(res_greendeal_refpol_endotech_all_ini_21730.gdx p_ghgMiti, v_Miti):
- costParLin 271.41 (the region's), pmpParLin -87.87 (PT300000's record equals PT000000's to the last digit), pmpParSqr
  161.98;
- the share at its MaxShare, 0.588475, with v_Miti.m +0.106;
- the linear term at 0 is 183.5 EUR per t of N need in 2030 money, 143.7 in the model's: the model's relSubs0 c + beta,
  the same.
At CAPRI's bound the marginal cost is 183.5 + 162.0 x 0.5885 = 278.8 (218.3 in the model's money), so CAPRI's own value
of the N saved there is at least 218 per t of N need: 1.6 times the model's V0 at a share of 0 (137.7), and the saving per
unit of share falls as the share rises. PT300000 is a small unit with much manure and little mineral N (CAPRI's 2030 max
run, res_2_1730greendeal_refpol_endotech_all_maxdefaulta dataOut: MINFER 0.16 kt N, EXCRET 2.12 kt, 1.35 kt of manure N
exported). CAPRI's value of mineral N comes from its fertilisation block's per-crop duals, which its result files do not
carry: the max run's D_NUTNED per crop do not resolve into one value per nutrient (a least-squares fit on the crops' N, P
and K needs leaves 37% of the largest crop's value unexplained in PT300000, 7.5% in IT330000). Not traceable further with
the files in hand.

- **Since K276's fix (10 December 2026):** the baseline holds these options at their initial share (CAPRI's 2030
  reference has no mitigation technologies), so the shares above are no longer the baseline's; they are what the
  options take where they are choices (the Green Deal, the carbon tax), against CAPRI's run with endogenous
  technologies (refpol_endotech_all_ini). The comparison stays open for those runs.
- **Status:** open: PT30 traced as far as the files allow (CAPRI's value of N there at least 1.6 times the model's); the
  rest needs the ini run's duals of the N balance rows or of the fertilisation block (a data request); NL41 not traced.

<a id="k232"></a>
### K232: The accounts' leaching share without the N the manure options keep (found and fixed 30 November 2026)

Found with DEP-11's term-by-term check of GWPN2OLEA_'s row against the accounts (plans/dep11/DEP11_ROWS_DESIGN in the
knowledge base; DK000000 + DE110000, carbon tax EUR 50, supply.ghg_tax_form "capri_rows"), after the port of
fertiliser timing on applied manure (K228), which DK adopts at 0.80 at that tax. The leaching share L of the accounts
was 0.20445 against the row's 0.21048 (3%; 0.3% before the port). Three causes, in the accounts only:
- environmental/nitrogen.py leaching took the manure applied of the N balance (n_manure_applied: excreted, less the
  housing and storage losses at the reference), without the N the options keep through the cascade (ev.n_kept_last,
  which the accounts' mineral N already took, nitrogen.py l. 704-708), while the row's nmanInputSh_ takes the NLP's
  manure pool (ManureNPK_ with ManureNPK_ammKept);
- the record of that kept N after the solve (supply/abatement.py _amm_record) took the cascade without the options on
  applied manure and without the buffer strips' factor, which the NLP's manExportOrAppl_ has (the inhibitor on manure
  and timing since K228, the buffer strips since DEP-8);
- the leaching took the herds, not the manure-equivalent heads of the split and genetics columns (_acts_k) that the
  balance and the manure N2O take.

- **Fix:** the record takes the options' cascade terms and the buffer factor at the solution
  (regional_nlp/abatement.py abatement_outputs man_fert, buff_man); the leaching's manure applied adds the kept N;
  n_manure_applied takes the manure-equivalent heads' change with the balance's other items; the leaching runs on
  those heads. Checks (like for like, scratchpad r3/rowsf, rowsh): L 0.21063 (DK) and 0.09061 (DE11) against the row's
  0.21048 and 0.09025; terms b and d now differ from the row by CAPRI's factor F alone (and DE11's d by CAPRI's MTRADE
  at "Y", 0), both registered (Bonn question 10). The baseline's results identical (146,115 values); at EUR 50 the
  solution within the solver's tolerance, DK's leaching N2O +1.9%, its GGWP +0.04%. Tests: test_capri -k "leach or
  cascade or n2o or nh3 or manure or emission_tax or ammonia", test_emission_tax, test_env_coupling_state: 23 passed.
- **Status:** fixed (dep11-rows, local).

<a id="k231"></a>
### K231: The market's fixed point stops at milk -90%: the quotas' inner Newton raises a LinAlgError (found 30 November 2026)

Found with the item 1(e) checker (scratchpad e1/check_subst.py, run2) on the battery's shock "milk-90"
(tools/check/market_solver_battery.py: the EU's raw milk supply at 10% of the base), with market.bounds "none" (the
fixed point alone): the solve stops with numpy's LinAlgError "SVD did not converge in Linear Least Squares" in
BilateralSolveMixin._bilateral_inner_trq (capri_mod/market/bilateral_solve.py), the Newton on a commodity's log prices
and its quotas' sigmoid arguments: np.linalg.solve failed on the finite-difference Jacobian and the least-squares
fallback's SVD did not converge (with LAPACK usually a sign of non-finite entries; not yet checked). Which commodity and which
entries were not recorded. The shock is extreme (CAPRI's market would face the same supply cut through its supply
models, not as an exogenous cut), but the solve should end with a status, not an exception.

Reproduced 30 November 2026 on options-per-member (scratchpad k231/repro.py: the battery's base solve, then milk-90
with market.bounds "none", the inner Newton's least-squares step instrumented): the LinAlgError did not recur; the solve
stopped one step on, in the land markets' and feed energy balances' loop (bilateral_solve.py, before the supply
response): without a GLUC price the loop tests the rents' change at 1e-10 EUR per ha and the feed energy ratios' at
1e-13, and at this shock the ratios settled at 1.8e-12 (the rents 1.5e-11), their round-off floor, so the loop ran its
50 rounds and raised. Guards (bd35eaf): the inner Newton keeps its last finite point with a warning on a non-finite
Jacobian, a least-squares step whose SVD fails or a non-finite residual (_trq_warn); the loop, where it would raise,
accepts the rents and ratios at their round-off floors within the tests it takes under a GLUC price (the rents relative
to the rent at market.lulucf_tol, the ratios at market.lulucf_fede_tol), with a warning. With them the shock's solve went
past both stops (six floors accepted, the rents at 3e-13 to 3e-12 of the rent, the ratios at 2e-13 to 4e-12) and had not
ended after 50 minutes (the run's limit).

- **Status:** guarded (30 November 2026, options-per-member, local): both stops end with a warning. Open: the fixed
  point's convergence at this extreme shock (an exogenous 90% cut of the EU's raw milk, which CAPRI's market never
  faces: its supply models carry any cut), low priority; after Bonn (the project lead, 1 December 2026, 23:38): a run
  without a time limit, recording whether the fixed point oscillates or drifts and in which commodity.
- **Traced 3 December 2026** (fixes-dec3, local; scratchpad k231/diag.py with market.bounds "none", diag_default.py with
  the default bounds, every fixed-point iteration logged: the largest relative residual, the worst commodity and region
  with its residual, supply and use, the damping): the fixed point **diverges** in the dairy block, with both bound
  settings alike (the first 6 iterations within 0.5% of each other, then both run off). At iteration 1 EU_EAST's whey
  (supply 0, use 210 kt), then Norway's and the Western Balkans' dairy products; from iteration 7 the supply of
  EU_WEST's dairy products grows by about 5 times every 3 iterations while its use stays near the base (skimmed milk
  powder: supply 2.4e6 kt at iteration 7 and 8.9e10 kt at 26, use about 700 kt; fresh milk products 2.6e11 kt at 27,
  bounds "none"); the step damping (0.25 to 0.375) does not stop it; at iteration 25 (bounds "none") barley's residual
  in URUPAR jumps too. The default-bounds run was stopped at iteration 39 (largest relative residual 1e9, the products'
  supply up to 4e12 kt). So the solve does not end because the dairy products' supply runs off, not because of a stop. A
  likely cause, not established: the dairy block is linear in the price ratios (dairy.py _dairy_algebra, Q = Q0 + G z)
  without the nonnegativity CAPRI gives its dairy products' production (market_model.gms DairyNQ_ l. 1069-1083 takes
  v_prodQuantNeg where the lower bound is at most 0, and ProdFudge_ l. 2420-2432 maps it through ncpcm to production >=
  0), so with raw milk at 10% the fat and protein balances can be met with some products' production far below 0 and
  others' far above. Not fixed: checking it needs the block's state at the step where it runs off (a run of about 15
  minutes per test), left with the status above.
- **The floor ported 3 December 2026** (the project lead, 17:11: "so now you are able to fix k231?"; 17:33: "ok,
  proceed with 1 and2"). Confirmed first (scratchpad k231/diag_neg.py, every block solve logged): at iteration 1 97 of
  505 product cells of the dairy blocks below 0, 191 at iteration 6 (Greek skimmed milk powder -13,800 kt against a base
  of 0.19 at iteration 13, Italian skimmed milk powder +3.2 million kt against 18.8 at 14). Port: CAPRI's ProdFudge_ on every
  product's output per region of a block (market/equations/market_model/dairy.py ProdFudge_, ProdFudge_smooth;
  dairy_ad.py), FatsProtBal_ on the floored output, the block's Newton damped with a guard against singular Jacobians
  (an output deep under the floor has a derivative that underflows). The floor is written as ProdFudge_ less its value
  at the calibration point plus Q0, so an output above about 34 z (z = 0.01 min(1000, Q0)) is the linear output to the
  last digit; CAPRI applies ProdFudge_ only after arm/widen_bounds.gms has lowered the bound to 0 or below, at 1e-11 kt
  above 0 (the model at 0). Ordinary shocks (scratchpad k231/floor_ab.py, the market at CAPRI's base supply rows, the
  floor on against off): the base and wheat +5%, beef -10%, pork -15%, cereals -10% within 4e-14; milk +10% and the
  F2F-like cut move, because without the floor an output went below 0 there (k231/low_cells.py: Albania's casein
  -0.021 kt against a base of 0.20 at milk +10%; Greece's casein -0.047 kt against 0.25 in the F2F-like cut): the
  prices within 1.3e-3 (WBA's whey) and 8.4e-5 (Switzerland's casein). So the model had small negative dairy outputs in
  ordinary shocks before; with the floor they are CAPRI's 0.
- With the floor the milk -90% shock gets past the old break (no output below -4e-9 kt, round-off), but the fixed point still
  diverges, now upward in non-EU dairy blocks whose raw milk supply responds to the milk price (Norway's casein 548 kt
  at iteration 5 against a base of 2.1, 523,000 kt at 10; the Western Balkans' whole milk powder 5,483 kt against 4.0):
  the fixed point's price updates for the traded dairy products, not the block.
- **The market system's methods on the shock** (3 December 2026, scratchpad k231/battery_m90.py: market_chain.py's
  methods from the solved base, the floor in the blocks' equations, the fixed point not run): Newton stalled at a
  residual of 27 in 8 steps (16 s), the continuation at 9.7 at slope 25 (13 s), IPOPT (MUMPS) stopped at its 200
  iterations, infeasible with no bound to widen (2,232 s); the default chain not run to its end. The project lead
  (18:29): the rest of K231 goes with the whole-market joint solve after Bonn.
- **The market system along the shock (5 December 2026; the project lead, 20:00: the joint solve is there; scratchpad
  k231/k147_k231_chain.py, norway.py):** the shock reached by a continuation in its size (the supply rows' raw milk times
  f, each step solved by Newton, then the continuation on the quotas' slope, from the last step's solution, the step
  halved where it fails). Note the shock's reach: capri_base_supply_rows() holds the raw milk of every region with a
  supply model (CAPRI's RMSSUP: the member states, Norway, the UK, Turkey, the Western Balkans), so all their raw milk is
  cut, not the EU's only. Results: x0.90 solved (Newton stalled at 8.1e-2, the continuation converged; 98 s): Norway's
  dairy prices +5% to +64% (cream), the EU market regions' butter +45% to +54%; x0.85 solved: Norway's cream x2.1, cheese
  x1.93, butter in the EU regions x1.75-1.92, Norway's dairy outputs and uses plausible (cheese 75 kt of 94, fresh milk
  products 344 of 370); x0.80 solved (residual 7.3e-12) but on a branch that is not credible: Norway's cheese output 1.1
  kt (94 at the base) at a price x17.8, fresh milk products 36 kt (370) at x14.4, cream 0 at x10.8, while butter rises to
  48 kt (19) at a price x0.156 and casein to 46 kt (2.3) at x0.34 (the block's fat and protein go to butter and casein
  as cheese and fresh milk products sit at the ProdFudge_ floor; the direct step from x0.90 to x0.80 had failed, the
  solved point came from x0.85); x0.7875 and below fail (Newton stalls at 32 in 8 steps; the largest residuals Norway's
  fresh milk products balance, EU_WEST's cheese and EU_EAST's casein supply definitions, Turkey's fresh milk products).
  The products' Hessians of every dairy block are positive definite (the smallest eigenvalue of Norway's 1.4e-4), so not
  a curvature error. So with the whole-market system the shock solves to about -15%; at -20% the dairy blocks have a
  second, perverse solution where products sit at the floor, and beyond no solution is found. CAPRI never meets this
  case (its supply models carry any change of raw milk; an exogenous cut of the supply-model regions' raw milk is the
  battery's construction).
- **Status (5 December 2026):** not a solver failure: the market system follows the shock to -15% with plausible
  dairy prices; -20% reaches a perverse branch of the dairy blocks at the floor, -21% and beyond no solution. Proposed
  (the project lead's call, 21:16: "yes", done): the battery's milk shock at -10% and -15% in place of -90%
  (tools/check/market_solver_battery.py SHOCKS "milk-10", "milk-15"); the dairy blocks' second branch
  at the floor recorded as a property of the ported blocks under exogenous raw milk; CAPRI's market pre-steps
  (arm/simu_prestep.gms: the market solved per product group with the other prices fixed before the full solve, not
  ported; found 5 December 2026) as the missing piece for hard shocks, to port if a credible shock needs it.
- **CAPRI's market pre-steps ported (the project lead, 21:16: "3 port"; 5-6 December 2026, night):**
  capri_mod/market/market_prestep.py, before every market system solve from a start (market.solver "chain" / "ipopt",
  the solver battery; not after the fixed point, whose equilibrium is the start there): CAPRI's groups (XXGRP_XX,
  capri_data/codes/capri/), its order of single products, intermediate and top groups, XLAND and XFEDE
  (simu_prestep.gms l. 73-125, 455-554, statement by statement), each group's sub-model solved by the chain's Newton
  with every other unknown held (CAPRI's .FX with HOLDFIXED), the fat and protein prices held as
  set_prestep_bounds.gms l. 26-29. market.prestep "capri" (default; "off" the form before), market.prestep_max 15
  (%maxPreSteps%). Departure: CAPRI's "needs another round" is a CONOPT time (7.5 s at its reference speed); here more
  than market.prestep_steps (3) Newton steps, or no convergence for CAPRI's infeasible case (70). The default market
  solver (the fixed point) is not affected.
- **What the pre-steps change (scratchpad prestep/cmp.py; each shock in one step from the base's solution, Newton,
  then the continuation in the quotas' slope where Newton stalls; times with the system's build, 30 s):**

  | shock | off | with the pre-steps | the two solutions |
  |---|---|---|---|
  | wheat +5% | ok, 84 s (Newton stalls, continuation) | ok, 59 s (Newton 3 steps) | within 5.8e-11 |
  | milk x0.90 | ok, 113 s (Newton stalls, continuation) | ok, 79 s (Newton 3) | within 2.7e-11 |
  | milk x0.85 | ok, 58 s (Newton 14) | ok, 87 s (Newton 3) | within 6.9e-11 |
  | milk x0.80 | fails (residual 0.36) | ok, 73 s (Newton 3) | - |
  | milk x0.75 | ok, 63 s (Newton 16) | ok, 80 s (Newton 3) | within 6.2e-12 |
  | milk x0.70 | ok, 48 s (Newton 15) | ok, 75 s (Newton 5) | within 1.0e-11 |
  | milk x0.60 | ok, 90 s (Newton stalls, continuation) | fails (residual 0.38) | - |
  | milk x0.50 to x0.10 | fail (residuals 4.4 to 17) | fail (0.5 to 16) | - |

  Where both solve, the same solution. The pre-steps solve x0.80, which no form solved from the base before, and fail
  x0.60, which the continuation solves without them: they change the start, and a start can be better or worse for
  the full Newton (CAPRI's own pre-steps are a heuristic, "a kind of mimicking the search behaviour of an NLP solver").
  Groups left unconverged in the pre-steps (kept at their last iterate, flagged 70 and solved again, as CAPRI keeps an
  infeasible pre-solve's levels): WHEA and XCERE at wheat +5% (the quotas' slope, where the full Newton stalls too),
  BUTT and FRMI at the larger milk cuts.
- **K231's branch corrected:** the solutions from the base form one smooth branch, Norway's dairy prices (x base) for
  cheese 1.53 (x0.90), 1.93 (x0.85), 2.42 (x0.80), 3.04 (x0.75), 3.79 (x0.70), 5.84 (x0.60), butter 1.41 to 3.97.
  The perverse point at x0.80 (cheese x17.8, butter x0.156) is a second solution of the system, reached by the size
  continuation from x0.85; "beyond -20% no solution" was that path's, not the system's: the system solves to -40% at
  least (x0.60). At x0.50 and below no form converges (not shown: a solution or none). The -90% shock stays out of
  the battery (the project lead's -10% and -15%).
- **Beyond CAPRI: the retry without the pre-steps (market.prestep_retry, S613; the project lead's "ok", 5 December
  2026 23:12):** where the solve after the pre-steps fails, the same method again from the start without them
  (market_prestep.solve_after_prestep); only after CAPRI's way failed, so no solution it finds is replaced. Checked
  (scratchpad prestep/cmp4.out, the continuation): milk x0.60 now solves on the retry (the same solution as without
  the pre-steps: Norway's cheese x5.84); x0.80 solves after the pre-steps, no retry. x0.50 still fails both ways.

<a id="k230"></a>
### K230: CAPRI's per-loop fixings of its supply regions' small production cells are not in the model (found 30 November 2026)

Found while porting CAPRI's fixings of small cells in the market (market.capri_small_cells, the project lead's "ok port
them and go on", 30 November 2026). Before every market solve, arm/simu_calibration_to_supply.gms re-calibrates the
market supply functions of CAPRI's regions with supply models (RMSSUP: the member states and Norway, the UK, Turkey and
the Western Balkans) and, for them:
- l. 356-357: sets to 0 the row and the column of p_hessNQSupp of a product whose production at the trend,
  DATA(RMSSUP, "Prod", XX, "TRD"), is at most 0.10 kt (the young animals aside);
- l. 375-379: starts a product at 0.26 kt where its current production is at most 0.25 kt and its trend above 0.25 kt;
- l. 395-399: re-bounds the supply-model products (XX_SUPPLY) around the supply models' new output, which undoes the
  one-time fixing of set_start_val.gms l. 140-141 for them;
- l. 403-404: fixes a supply-model product at its current production where that is at most 0.25 kt;
- l. 409-410: fixes it at the trend where the trend is at most 0.

The model has no DATA(RMSSUP, "Prod", XX, "TRD"). CAPRI's sim_ini_21730 DATA holds PROD at BAS, CAL and CUR and GROF at
TRD (capri_sources/reference/simini/simini_21730/DATA.csv.gz; the extract
capri_data/sources/raw/capri/results/sim_ini_21730/data_prod_grof_rmssup.parquet), and the market exports
(data_market_1730defaulta.csv, elas_2_1730defaulta.csv, markmarket_greendeal_1730et_base_1717.txt) carry no TRD. In
CAPRI's baseline the supply regions' production at TRD is their production at Y (arm/shift_quantities.gms l. 223);
taking PROD at CAL or GROF at TRD in its place would be a proxy, so the rules are not ported.

Where it acts: at CAPRI's calibration point 32 cells of the supply regions' supply-model products are at or below
0.25 kt (most of them CAPRI's placeholders of +-1e-8; above that AL000000's TEXT 0.231, BA000000's CITR 0.100,
CY000000's OATS 0.237, KO000000's OCER 0.228 and SUNF 0.183, LV000000's TEXT 0.238 kt). For the member states the
model's market supply is the supply models' through the market supply Hessian measured per member state
(capri_mod/coupling/hessian.py), so such a cell responds as the supply models make it. The UK, Turkey and the Western
Balkans keep CAPRI's calibration-point functions in the model (no supply models there, registered): their four small
supply-model cells above (AL000000 TEXT, BA000000 CITR, KO000000 OCER and SUNF) stay in the market supply functions,
where CAPRI would fix those at or below 0.25 kt whose trend is at most 0.25 kt. The carried bounds
(capri_mod/market/market_bounds.py carried_bounds) port l. 395-399 and leave the fixings out, as registered there.

- **Status:** fixed 3 December 2026 (the project lead: "Maybe some issues we are waiting for data, now can be solved").
  CAPRI's DATA(RMSSUP, "Prod", XX, "TRD") is in its 2030 Green Deal step's market data: p_dataCopy of
  chk_market_data_greendeal_greendeal_scenarios (on the raw set since 10 November; arm/unload_market_data_for_debugging.gms
  copies DATA for cal, CUR, TRD, Y and the simulation year from prep_market.gms l. 1211, before the step's loop): 1,999
  records over CAPRI's 35 supply regions, 237 at or below 0.25 kt (the young animals among them). I had missed it on
  30 November: the market exports I looked at carry no TRD, this file was not among them. In that run CAPRI's trend
  production equals its PROD at CAL in all 823 cells sim_ini_21730's extract has (so the rules' inputs are CAPRI's
  calibration point there). Ported (tools/build/build_rmssup_prod_trd_2030.py, rmssup_prod_trd_2030.csv; the equations
  p_hessNQSupp_trd_zero and V_prodQuant_fx in capri_mod/market/equations/simu_calibration_to_supply.py; applied by
  capri_mod/market/supply_fixings.py, under market.capri_small_cells): l. 356-357 sets each CAPRI supply region's market
  supply Hessian row of a product with at most 0.10 kt at the trend (0 without a record, as GAMS reads it) to 0 in the
  market products' prices (XX and YY are aliases: both statements set rows; FEDE, the land rents and the feed bulks'
  prices are not XX and stay), before the countries' Hessians are summed per market region (coupling/hessian.py
  _split_hessian_ms); l. 374-379 and 403-410 hold a supply-model product (XX_SUPPLY, not a young animal) of a supply
  region at its level where it is at most 0.25 kt and its trend at most 0.25 kt (the start 0.26 frees the others), at
  its trend where that is at most 0, in every market evaluation (the region's Hessian rows less the fixed countries';
  hess_fix_adjust). BE and LU share BL000000's trend (CAPRI's one region). No produced cell of CAPRI's 2030 base (1,113
  above 0.25 kt) lacks a trend record.
  The six-unit Green Deal at 0309871 (CY000000, MT000000, EE000000, SI000000, DK000000, SK010000; the rules against the
  rules off): the rules zeroed 1 row and held about 30 cells (nearly all without production), the only level change
  Denmark's PULS trend of -1e-8 kt; the baseline equal within 8e-11, the scenario's regional levels within 1.3e-7,
  every headline the same to 0.1 point; 21 iterations both. Tests: test_rmssup_trend_rules.py (5).
  Correction to the text above: since 24 November 2026 (DEP-7, run.supply_countries_outside_eu) the UK, Turkey and the
  Western Balkans have supply models in the model as in CAPRI, so their supply-model products are on the measured
  Hessian too, and the rules apply to them as to the member states and Norway.

<a id="k229"></a>
### K229: The fertiliser options' EmiCalmin took the literature effects, not CAPRI's othImpact (found and fixed 30 November 2026)

Found with CAPRI's 2030 reference (res_greendeal_refpol_endotech_all_ini_21730.gdx, p_ghgMiti) while checking DEP-30's
calibration terms (the knowledge base's plans/dep30/DEP30_CAPRI_REFERENCE_CHECK_2026-11-30.md). CAPRI's EmiCalmin
(envind/ghgMiti.gms l. 936-944) multiplies the base mineral N losses by the option's othImpact NH3SYN, NOXSYN, N2OSYN,
NO3SRUN, computed before it (l. 552-555) as 1 - (1 - lit)(1 + NMIN). The model's (supply/regional_supply/region_build.py
_emi_cal_min) took the literature effect lit itself: NL410000's nitrification inhibitor 0.0048 against CAPRI's
0.0019566, so nmE = NMIN + EmiCalmin 0.0940 against 0.0912 (the options' cost base, GHG_Mit_Cost_'s factor, CAPRI's
beta and the saving term of the curvature take it).

- **Fix:** _emi_cal_min takes the option's NMIN and the othImpact; NL410000's inhibitor 0.00195662585102417, CAPRI's
  value to the last digits; the inhibitor's EmiCalmin of all 234 regions of CAPRI's reference within 1.3e-16 (with
  CAPRI's NMIN). Test: test_fert_option_cost.py test_emicalmin_takes_capris_othimpact.
- **Effect:** the inhibitor's cost base and, under supply.fert_option_cal "capri", its beta lower: NL41 142.3 -> 138.0,
  IT33 186.7 -> 170.3 EUR per t (CAPRI's 170.27). With the model's own value of the saving at the 2030 baseline (DEP-30's
  probe), the beta of before kept the inhibitor at 0 in IT33, NL23, RO01, RO06 under "capri"; with CAPRI's its first-order
  condition at 0 turns negative there (-8.2, -5.5, -3.4, -1.1 EUR per t), the regions where CAPRI's reference moves it,
  and stays positive in the six control regions; not measured in a run yet.
- **Status:** fixed (dep11-rows, local).

<a id="k228"></a>
### K228: CAPRI's fertiliser timing on applied manure was not in the model (found and fixed 30 November 2026)

Found with CAPRI's 2030 reference (res_greendeal_refpol_endotech_all_ini_21730.gdx, v_Miti and mitiTech_map; the
knowledge base's plans/dep30/). The options that leave their initial share in CAPRI's reference are mostly fertiliser
timing on applied manure (FERTTIME, target N2OMAN, envind/ghgMiti.gms l. 126-141): 13 EU regions, four at their bound
(NL410000 0.893, RO020000 0.606, RO060000 0.581, ES130000 0.467); the inhibitor on mineral N moves in 10, on manure in
one (NL410000 0.107), precision farming in 3 (at most 0.0033). Fertiliser timing on mineral N is mapped nowhere (the
restFert maximum share is 0 wherever x + 0.1 lies between 1 and 1.451). DEP-30's and K77's "fertiliser timing NL410000
0.855, RO020000 0.61" were this option, which the model did not have (tools/build/build_fert_side_effects.py: "the model
has no such option"). Timing on manure has no N-use effect (NMAN 0) and costs CAPRI's timing costs; its effects are
the literature review's on the application gases (NH3 +65% in NL41) and the manure's runoff (-80%) and leaching. In
NL41 the manure then loses more N (GasRunTot +0.08 of the excreted N for cattle, +0.14 for pigs), which pays where the
manure N's value is negative.

- **Fix:** supply/manure_timing.py, CAPRI's form.
  - The data: fert_side_effects.csv FERTTIME_MAN, CAPRI's weighting (l. 557-565).
  - The calibration: relSubs 1.2 / 0.2, pmpParSqr, beta with NMAN 0.
  - The regional NLP (regional_nlp/abatement.py):
    - its share beside the inhibitor on manure's, under TotMit_(N2OMAN) <= 1 and its MaxShare;
    - GHG_Mit_Cost_ on the joint targFertMan base;
    - both options' othImpact in the loss cascade (RUNSURFN_'s and APPLN_'s runoff term, APPLN_'s gases), so in the
      manure N kept (manExportOrAppl_), in the GWP rows and LEACHN_.
  - The accounts' cascade (nox.py manure_option_terms) and the income items over both options.
  - The emission tax's per-unit value (manure_timing.py _manure_timing_tax_value).
  - The inhibitor on manure moved onto CAPRI's route with it:
    - othImpact with NMAN in place of the literature effect;
    - its runoff in APPLN_'s factor too;
    - its N2OAPP, NH3APP and NOXAPP in APPLN_ in place of the accounts' factor and the separate extra NH3;
    - its weights CAPRI's in place of the plain mean.
  - Setting supply.fert_timing_manure (S575), true.
  - Tests: test_manure_timing.py (5).
- **Effect:** not measured in a run yet (the probe of CAPRI's moved regions is the next step).
- **Status:** fixed (dep11-rows, local); run pending. REGISTERED: the side effects' weights from CAPRI's 2030 MANN x
  LEVL in place of "bas" (N2OAPP and NOXAPP a median 0.0009 from CAPRI's, at most 0.034); timing only in the cascade
  form of the accounts (environment.manure_n_form "cascade", the default); the tax value without the leaching part.

<a id="k227"></a>
### K227: CAPRI's bounds on the Armington prices read another commodity's calibration price (found and fixed 30 November 2026)

Found with the carried bounds (market.bounds_state "carried"): the lifted market system orders its Armington prices'
block PA by the bilateral systems (market_system_ad.market_system: `bcols = [ci[c] for c in sysd]`, mm.par.bilat's
order), while market_bounds.capri_start_bounds, market_bounds.widen and tools/check/check_capri_market_bounds.py took
the block in the layout's commodity order (`[c for c in cols if c in sysd]`). The two orders differ for 55 of the 57
bilateral commodities, so a PA cell's bounds used another commodity's calibration price PA0: the upper bound
max(1000, PA) x 10 (set_start_val.gms l. 754-755) and widen_bounds.gms's PA rules (l. 350-360) in ratio terms were
scaled by the wrong PA0; the lower bound 0.1 x level and the cells fixed for want of demand (read from D, in the
layout's order) were right. It acts only where an Armington price's ratio reaches its upper bound (about 10 x 1000 /
PA0) or a PA bound is widened: in none of the bounded solves recorded (pork -90%: the widened cells were processing
cells; soft wheat +5%: no bound binds).

- **Fix:** market_bounds._pa_cols, the PA block in the systems' order, in capri_start_bounds, widen, start_levels_x and
  the check tool. At soft wheat +5%, the first evaluation's Armington prices now equal the lifted block within 9e-14
  (3% apart before, on the misplaced blocks).
- **Status:** fixed (market-capri-bounds-state, local).

<a id="k226"></a>
### K226: The accounts' housing runoff N2O was CAPRI's 2017 result, not the solution's loss cascade (found and fixed 30 November 2026)

Found with DEP-11's leaching row (GWPN2OLEA_ in the regional NLP; the knowledge base's plans/dep11/
DEP11_ROWS_DESIGN_2026-11-29.md, "F and the housing runoff measured"). CAPRI's gases.gms (l. 751-752) allocates the
indirect N2O of the housing runoff to the animals as DATA(MAACT, "MANN") x v_emiLoss.l(MAACT, "N", "RunHous") x EF5 x
44/28, at the solution's loss cascade. The accounts (capri_mod/environmental/environmental_module.py, the cascade form
of environment.manure_n_form, and ghg.py's N2O_MAN) take f_lea of capri_data/2017/environment/manure_n2o_factors.csv
instead (tools/build/build_manure_n2o.py: CAPRI's 2017 results' N2OLEA per animal over MANN), fixed. Against the 2030
cascade at CAPRI's 2030 option shares, as share of the manure N (f_lea / EF5, EF5 0.0075): DK000000 other cattle 1.01%
against 3.74%, dairy 0.87% against 0.36-0.39%, pigs 0.51% against 1.62%, laying hens 2.24% against 4.67%; DE110000
other cattle 1.11% against 3.92%, dairy 0.61% against 1.10-1.13%, pigs 0.37% against 0.75%. At a carbon tax of EUR 50
the accounts' housing runoff is 2.46 kt N in DK000000 and 0.20 in DE110000, the cascade's at the solution (with
GWPN2OLEA_'s p_share_NMAN factor) 5.31 and 0.46. The NLP's coefficient form of the tax (supply/abatement.py) takes the
same f_lea. The fix that follows CAPRI: the housing runoff from the cascade at the solution, MANN x RunHous x EF5, as
the accounts' other manure N2O stages already are; it changes the default results' N2O_MAN.

- **Fix:** in the cascade form (environment.manure_n_form "cascade", the default) the housing runoff's indirect N2O is
  MANN x RunHous at the solution's option shares x EF5 (nox.manure_cascade_shares returns the cascade's ("N",
  "RunHous"); environmental_module.py). The other forms keep f_lea.
- **Effect:** at a EUR 50 carbon tax, DK000000 and DE110000, 2030: the accounts' housing runoff 5.52 and 0.48 kt N, the
  leaching row's (GWPN2OLEA_ (b)) F x that exactly (F 0.961, 0.945). Reported manure N2O at the baseline +0.35% (DK,
  3459.6 -> 3471.6 kt CO2-eq) and +0.47% (DE11), GGWP +0.09% and +0.08%; at EUR 50 +0.42% and +0.56%. The solution
  without a tax and in supply.ghg_tax_form "capri_rows" unchanged (activities within 3e-11); in the default coefficient
  form a tax's coefficients take the new accounts (not measured).
- **Status:** fixed (dep11-rows); tests test_capri -k "cascade or n2o or nh3 or manure or leach" (13), test_emission_tax,
  test_rice_nox, test_env_coupling_state (12) passed.

<a id="k225"></a>
### K225: The cattle split columns set the fodders' base multipliers in the calibration's fit (found and fixed 29 November 2026)

Found on 28 November 2026 with the cattle members (plans/dep9/D93_CATTLE_MEMBERS_PLAN.md finding 2) and left to the
project lead; on 29 November 2026 classed as the model's own calibration, fixable (the project lead, 17:12: "fix what is
clearly fixable"). The regional NLP's calibration (capri_mod/supply/regional_nlp/calibration.py) fits the rows'
multipliers by least squares over the columns' first-order conditions, the activities' residuals going into their
linear terms. With the members' rations (supply.cattle_member_terms, the default since 28 November 2026) the dairy and
cattle split columns are held as activities; without them, and in the default wherever an animal has split columns but
no member rations (Finland's five units: the calves' member profile lacks CAMF, so it does not match their split rows),
the split columns were free variables in the fit, and through the fodder balances they set the fodders' multipliers at
the base: DE110000 grass 12.62 EUR/t against its base value 11.22, maize 20.88 against 18.80, other fodder 28.48 against
26.37; IR010000 grass 7.74 against 4.65 (without the members' rations); FI180000 grass 5.62 against 3.59 and FI190000
4.51 against 3.38 (the default). CAPRI calibrates its member activities as activities (p_pmpCnst per activity).

Fixed: the split columns (spec split_cols, the dairy split's and the cattle splits') are calibrated as activities in
both forms, their residual their linear term. Checks (two-unit and five-unit Green Deal runs, before and after, the
scratchpad's members/fix_before, fix_after, fi_before, fi_after): the base fodder duals equal their base values (DE110000
11.22, 18.80, 26.37; IR010000 4.65, 22.74, 11.29, 23.92; FI130000 3.56, FI180000 3.59, FI190000 3.38, FI1A0000 7.06,
FI200000 4.80 against 4.79), the base activities unchanged within 3.3e-6 (IPOPT's tolerance), all runs converged (16 and
14 iterations, as before); in the Green Deal step the activities move by up to 0.4% without the members' rations
(DE110000 other fodder +0.4%) and by up to 0.1% in Finland with them (FI180000 suckler cows), the fodders now valued at
their base values.

<a id="k224"></a>
### K224: NECR's income without its input cost (found and fixed 29 November 2026)

Found on the income's check against CAPRI's 2030 reference (res_2_1730greendeal_refdefaulta dataOut, a check only):
Denmark's NECR MGVA was 587.73 EUR per ha in the model's 2017 money against CAPRI's (GVAP 377.18 + PRME 298.79) /
1.27722 = 529.25 (the model's money deflator); the gap of 58.48 is CAPRI's TOIN, 74.69 / 1.27722. CAPRI's TOIN of NECR is its FERT alone (NITF,
PHOF, POTF, CAOF at UVAG x 0.001, reports/aggreg_res_data.gms l. 302-303, rep_sets.gms C_T_I) in all 119 units with
NECR: its DATA at "Y" holds no other input (sim_ini_21730: OCRO, LEVL, LEVL_1, LEVL_2), and the fertilisers' rows are
the crop's need (reports/fert_dist_results.gms l. 197-208: Denmark N 20.97, P 16.58, K 18.04 kg per ha). The model's
NPK data already held that need (npk_crop_coefs_2030.csv), but the income's crop_toin_y skipped NECR, which has no
column in variable_costs.csv (CAPREG has no NECR, K216) and no row in input_coefs_2030.csv (no base-year level), so
its margin's revenue went into MGVA with no cost. The NLP was not affected: it buys NECR's mineral share in the
fertilisation block like any crop's, and NECR is fixed.

Fixed: capri_mod/income/income_module.py crop_toin_y gives a crop with neither a base cost nor a year row, at a
simulation year, a base cost of 0 and CAPRI's TOIN at "Y" of DATA_TOIN_Y with no yield-dependent inputs, its NPK
need's value. Denmark 58.48 EUR per ha (74.69 in CAPRI's 2030 money); over the 119 units with NECR the median is 49.38
and the range 31.08-105.81; the EU's NECR area (251.5 thousand ha) carries 14.47 EUR million (2017 money) more input
cost, the UK's 22.5 thousand ha 1.18. MGVA and agProdSurplus move by these amounts; the producer surplus's
PMP and LINEAR_ parts do not (NECR's term in LINEAR_ is its margin without the fertilisers either way, and it sits in
obj_fixed). Tests: capri_mod/tests/test_necr.py::test_necr_inputs_at_the_year_are_its_fertilisers_need (the rule)
and ::test_necr_fertilisers_give_capris_2030_toin (CAPRI's TOIN = FERT and the model's value, all 119 units, within
1e-3 EUR per ha; skipped without the raw dataset).

<a id="k223"></a>
### K223: The EU's land-use change estimation solved the unweighted posterior, not CAPRI's first-order system; its prior was CAPRI's 2030 solution (found and fixed 29 November 2026)

Found while porting CAPRI's land-use change estimation into the regional NLP under a GLUC price (register DEP-8;
docs/dev/plans/lulucf/EU_LUC_IN_NLP_PLAN.md). The estimation after the regional solve (capri_mod/environmental/luc.py):

- **The first-order system (a difference in results).** It solved the unweighted posterior mode (IPOPT on
  - sum (alpha - 1) log T - beta T under the balances), whose stationarity carries the annual factor on the duals;
  CAPRI's e_FocLUC carries them without it, which is the posterior weighted by the annual factor (the market's
  estimation, capri_mod/market/luc.py, already had CAPRI's form). At the reference both give CAPRI's transitions (the
  modes hold the balances, the duals are 0); in a scenario they do not: in the 12-unit Green Deal run of 29 November
  2026 the yearly off-diagonal transitions moved by up to 0.03 thousand ha (NL230000 GRSCRP 0.741 -> 0.771, about 4%;
  elsewhere below 0.01).
- **The prior (equivalent in results, but for the spike transitions).** Its prior modes were CAPRI's 2030 solution
  itself (environment/luc_2030.csv), where CAPRI's simulation builds them in prep_sim_luc.gms (l. 226-412: CAPREG's
  base-year matrix over the annual factor's horizon weighted 0.9 with the EU default matrix at 0.1, times the initial
  land use, scaled to ARTO; ten rounds that make the smallest transitions below 1e-4 thousand ha spikes, fixed at
  their mode; gamma with relative standard error 1). With every gamma prior at relative standard error 1, alpha - 1 is
  the same for all transitions and the first-order conditions give 1/x = 1/m - (mu_t + lambda_f) / (alpha - 1): CAPRI's
  2030 solution is the posterior of CAPRI's priors at CAPRI's 2030 classes, so its 1/x differs from CAPRI's 1/m by a
  term of the duals' form, and the two priors give the same posterior at any final classes (Denmark's carbon-tax run:
  the same transitions to 4 decimals, the LULUCF report identical). They differ in the 84 spike transitions with a
  positive mode (68 units, each below 1e-4 thousand ha), which CAPRI fixes and the old form left free. CAPRI's prior
  is nonetheless the form needed for another simulation year or the model's own baseline, where no CAPRI solution of
  the year can serve as the mode.

- **Effect:** the EU units' transitions and LULUCF report in every scenario, by the weighting (the regional solution
  is unaffected without a GLUC price); under a GLUC price the land's response (the regional NLP's block takes the same
  equations).
- **Fix:** environmental/luc.py solves CAPRI's system (market/luc.py solve_region; the spike densities' transitions at
  their modes out of the balances) with CAPRI's priors, built by tools/build/build_luc_priors_2030.py
  (luc_priors_2030.csv: mode and density per unit and transition) from the raw set nuvolaTeam/capri-mod-raw
  (sim_ini_21730's DATA; the EU default matrix dat/envind/transition_matrix_EU28, the project lead's file of 29 November
  2026); settings environment.luc_tol (1e-12) and luc_max_iter, luc_ipopt_tol and luc_bound_relax_factor retired.
- **Check:** with CAPRI's priors CAPRI's first-order system at CAPRI's 2030 classes gives CAPRI's 2030 transitions in
  all 250 units within 3.6e-10 (capri_mod/tests/test_capri.py test_luc_model_reproduces_capris_2030_transitions).
  Without the spike rounds the worst unit is at 1.7e-6; with the spikes fixed at 0 rather than at their modes, 68 units
  are off by up to 6.9e-4.
- **Status:** resolved (29 November 2026).

<a id="k222"></a>
### K222: The market's land-use-change Newton stalled on its objective's round-off (found and fixed 29 November 2026)

Found by the marginal form of the market regions' GLUC cost (register BEYOND-14), whose differences of the regions'
GLUC jumped: at some land the Newton of luc_market (capri_mod/market/luc.py solve_region, on the duals of the
balances) ran to its iteration limit with the balances at up to 1e-2 thousand ha (AFR_LDC at its calibration land and near its EUR 10
solution; ISR, TUN, ZAF at random price sets), within the acceptance tolerance (market.luc_accept_tol, 1e-6 of the
largest class), so the result was kept. The cause: near the solution the decrease of the objective Phi along the
Newton step (about 3e-13) is below Phi's round-off, and the backtracking line search accepted steps of round-off
size (2e-10) without progress.

Fixed: where that decrease is below 1e-10 of Phi the full step is taken if it keeps the transitions positive and
lowers the balances' residual, else the Newton stops. Without a price the rents and the land are unchanged and 1,300
of 8,092 transitions at four random price sets move, by at most 5.2e-4 thousand ha (4e-7 of themselves); the AFR_LDC
case converges in 7 iterations. Test: capri_mod/tests/test_luc_market.py.

<a id="k221"></a>
### K221: With biochar on, the scenario's carbon balance failed silently (found and fixed 29 November 2026)

Found by the soil-carbon test runs of 28 November 2026 (Denmark, carbon tax EUR 50 and EUR 50 on GLUC, the four
options of DEP-8 on): the scenario's carbon balance and so the CO2SEQ of its GLUC were missing, in all three runs;
the run tool filters warnings, so the accounts' warning was not shown. The cause: the nitrogen accounts cache
biochar_option.csv indexed by region (environmental/nitrogen.py biochar_leaching) under the key the carbon report uses
for the table as read (environmental/carbon_report.py _option_rows), and they run first; with biochar on (its share in
the result) the report read the indexed table and stopped (KeyError 'region'). Biochar is off (ghgTechBioChar 0) in
every CAPRI star 3.0 scenario file, so the Green Deal and carbon-tax runs with the defaults did not meet it.

Fixed: the indexed copy has its own key; the accounts' warnings name the failing line (coupling/result_tables.py);
tools/run/run_f2f.py shows the warnings of the carbon balance, the LULUCF accounts and the emission-tax report.
Test: capri_mod/tests/test_co2seq_option.py (the two shapes after one another).

<a id="k219"></a>
### K219: The Green Deal's regional crop mix against CAPRI's own run: 10 of 215 EU regions more than 10% of their crop area away (found 28 November 2026)

Measured on the full-EU Green Deal 2030 at ddcad70 (the cloud's checkpoint ckpt2_gd: CAPRI's stop rule after 31
scenario iterations, every regional solve optimal) against CAPRI star 3.0's own Green Deal run
(capri_data/validation/greendeal_2030/capri_gd_effect.csv, LEVL). The measure, per region: the sum over 26 crop
activities (the cereals, oilseeds, pulses, potatoes, sugar beet, the vegetables and industrial crops of the list,
fodder maize, other arable fodder, both grassland types, fallow and set-aside) of |the model's change - CAPRI's change|
in thousand ha, over CAPRI's base area of the same activities. The base levels are CAPRI's (the calibration point).
Median 2.6%; 30 regions above 5%, 10 above 10%. The ten, with the largest gaps (thousand ha, the model's change
against CAPRI's):

| Region | Gap | Largest differences |
|---|---|---|
| AT340000 | 42.9% | intensive grassland -14.5 (CAPRI +11.3), extensive +16.5 (+21.5), each 36.9 at base; CAPRI's UAA rises 78.4 -> 116.1 (other land -36.9) |
| EL430000 | 28.3% | extensive grassland +37.5 (+3.7), intensive -37.5 (-3.7) |
| FI130000 | 20.6% | set-aside +12.2 (+37.1), fallow +11.0 (-0.7), other arable fodder -18.9 (-27.2) |
| EL410000 | 17.6% | intensive grassland (the largest single gap 4.9) |
| IT310000 | 17.4% | extensive grassland +65.0 (+51.5), intensive -65.0 (-51.5) |
| FI180000 | 17.0% | fallow +19.6 (+52.3), set-aside +10.1 (+25.7), barley 0.0 (-23.3), rapeseed -2.2 (-17.8), soft wheat +8.9 (-0.7) |
| EL210000 | 15.5% | fodder maize +5.6 (+26.8), set-aside +8.0 (+20.9), fallow +18.1 (+9.7) |
| AT330000 | 15.2% | other arable fodder -2.0 (+15.1), other vegetables +0.5 (+11.9) |
| FI190000 | 13.6% | fallow +54.4 (+85.6), barley +12.7 (-9.8), oats -5.7 (-19.1), rapeseed +1.8 (-11.6) |
| FI1A0000 | 10.2% | oats (the largest single gap 6.6) |

Patterns, not explained yet: in Finland the model takes less land out of production than CAPRI (fallow and
set-aside) and cuts fewer cereals and less rapeseed; in Greece, Italy and Austria the shift between intensive and
extensive grassland differs; in AT340000 CAPRI's land supply adds 37.7 thousand ha of UAA (from other land), the
model's listed area changes by about +2. BG020000 (K129) is at 3.0%,
NL220000 at 2.7%.

- **Effect:** these regions' Green Deal results; the EU's indicators (K92, K196) only through them
- **Candidates, not checked:** the Green Deal's non-productive land rule (lnds8 in the scenario's name; with the
  landscape features off in CAPRI's Green Deal group, fallow and set-aside carry it), the grassland rules, and, for
  AT340000, the land supply's response
- **Next:** per region, the binding Green Deal rows and their duals against CAPRI's (recovered from its results, as
  K196), first FI180000 and FI190000, then EL430000 and IT310000; AT340000's land supply against CAPRI's
- **9 December 2026, ckpt18 (job r, 3001603b): AT330000's grassland and its cattle.** The model's grassland GRAE +
  GRAI grows 261.1 -> 380.0 thousand ha (+45.5%: extensive +73.6%, intensive +17.0%; the model's land types at the
  solution: other land 212.3, arable 34.3, against CAPRI's reference 346.1 and 13.7) where CAPRI's stays at 261.1
  (+0.0%; its arable land 13.7 -> 56.6, other land -10.8%). With that grass the unit's cattle fall little: bulls -1.5% (CAPRI -12.9%), heifers -2.3% (-24.0% for HEIF,
  -17.3% HEIR), calves -2.9% (-8.1% to -27.4% by member), suckler cows -1.8% (-33.4%), dairy cows +1.1% (-3.5%); of the
  six units of the switch's gate, the others' cattle are within about 1 point of CAPRI's (the mean absolute gap of the
  six units' 30 cattle cells 3.0 points, AT330000's five 17.6). Across the EU, CAPRI keeps a region's total grassland
  GRAS unchanged in 202 of 225 regions (the largest increases AT340000 +46.8%, IR020000 +24.8%, IR000000 +13.2%), the
  model in 98 of 241 (AT330000 +45.3%, AT340000 +32.6%, IR020000 +17.0%, PT160000 +7.6%). What holds CAPRI's grassland
  in AT330000 is the open point of 2 December (its arable land's value twice the model's, the residue pool).
- **Measured again, 1 December 2026** (the full-EU Green Deal runs ckpt7 at a584eef and ckpt8 at f330abd, two probes
  on Finland's five units; the knowledge base's plans/k219/K219_2026-12-01.md): unchanged by the cattle members' work
  (median 2.45%, 26 regions above 5%, 10 above 10%, the same ten within 0.4 points). In Finland the gap is the regional
  supply's response, not the market's prices nor the N-surplus row: at CAPRI's Green Deal prices
  (tools/check/check_supply_gd.py) the Finnish units' land use is the full-EU run's (FI180000 barley +5.1 thousand ha
  against +0.3 in the full EU and CAPRI's -23.3; fallow +18.5 against +19.4 and CAPRI's +52.3), with an N_balance dual
  above CAPRI's (FI180000 3.25 against 2.69 EUR per kg N in 2017 money). The yields: with Finland alone (the EU's prices
  about unchanged) they fall about as CAPRI's (FI180000 barley -6.5% against CAPRI's -6.2%, soft wheat -6.4% against
  -5.9%); at CAPRI's prices less (barley -2.1%), with more of the area in CAPRI's first technology (barley's T1 share
  0.426 against 0.391 alone, 0.5 at base). CAPRI's step also shifts the yields before its solve (cereals -2.3%, soft
  wheat and potatoes -2.9%, rapeseed -3.0%: its "Start" against the reference), the model does not (the whole fall in
  the solve). Next: CAPRI's per-ha first-order terms of FI180000's crops (dataOut D_O, D_NUTNED, D_PMPL, D_PROV,
  D_AREA, D_PREM; barley's D_NUTNED -407 -> -641, D_PMPL 670 -> 567) against the model's at CAPRI's prices.
- **Measured again, 1 December 2026, evening** (the knowledge base's plans/k219/K219_2026-12-01.md): at CAPRI's prices
  the first-order terms per ha of FI180000's barley against CAPRI's D_* items, after two corrections of the reading
  (CAPRI's reference holds the plant-protection cost in D_PROV, its Green Deal step in D_OBJC; dataOut's input items are
  coefficients at base-year prices, its cost rows values at the year's UVAP): the non-fertiliser costs per ha rise by
  19.0 EUR in the model and 52.6 in CAPRI, of which other inputs 47.2 against 97.7, the gap FIX-5 and FIX-6
  (CAPRI_DEPARTURES_REGISTER.md). With both as CAPRI codes them (a probe of the five units at CAPRI's prices) FI180000's
  barley -12.7% (CAPRI -16.3%, before +3.5%), rapeseed -26.7% (-29.6%, before -1.1%), fallow +391% (+424%, before
  +150%); the land left idle (fallow and set-aside) within 2% of CAPRI's in all five units (FI180000 122.0 against
  124.4 thousand ha, FI190000 134.5 against 136.7). By the project lead's rule of that day ("if we did a fix to correct
  capri and this one worse the results, then use capri") both fixes are now CAPRI's code by default
  (supply.greendeal_inputs_keep_tech_change and supply.organic_topup_at_fuel_cost false). Left: FI130000 idles CAPRI's
  land but in fallow (13.6 thousand ha against 0.1) rather than set-aside (40.1 against 53.5), its barley and oats
  falling more than CAPRI's; the full-EU check of the switch (the next checkpoint); the grassland splits of EL430000,
  IT310000, AT340000 and AT340000's land supply.
- **DEP-51 measured, 1 December 2026, 23:19** (13 units at CAPRI's Green Deal prices, the knowledge base's
  plans/k219/K219_2026-12-01.md): with both plant-protection switches on (CAPRI's step) the crops' level changes come
  closer to CAPRI's in 49 of 75 crops above 2 thousand ha (further in 26), the median gap 4.71 -> 3.74 points; this
  issue's measure over the 13 units, median 9.2% -> 7.1% (DE800000 5.4 -> 2.9%, CY000000 9.2 -> 5.6%, FR520000 1.5 ->
  2.3%). By the project lead's rule both switches are CAPRI's form by default since then. The grassland splits and
  AT340000 do not move with it. The manure trade checked (ckpt8 against CAPRI's dataOut MTRADE, the Green Deal's
  change): it follows CAPRI's (correlation 0.986 over 219 regions, the sum of |changes| 980.5 against 996.4 kt N); by
  member state Greece +23.9 against +30.6, Italy +54.7 against +73.8, France -8.8 against -62.7. EL430000 exports 4.15
  kt N more against CAPRI's 9.39, and its N-surplus row binds in the model (dual 2.64 EUR per kg at CAPRI's prices) where
  CAPRI's does not (its surplus -42% with the other instruments): part of its grassland shift, not the whole.
- **Measured again, 3 December 2026** (the project lead, 18:29: "fix ... K219"; scratchpad k219g, EL430000, IT310000,
  AT340000 and AT330000 at CAPRI's Green Deal prices, tools/check/check_supply_gd.py on fixes-dec3 (K243-K251, the
  winter cover shares, DEP-6, K211); converged in 18 iterations, no non-optimal regional solve; wcs/cmp.py against
  the 2 December probe): AT340000 13.2% (13.2), IT310000 2.9% (2.4), AT330000 58.3% (58.4), EL430000 36.1% (22.3). EL430000
  moved away: extensive grassland 172.7 thousand ha (2 December 153.1, CAPRI 127.8), intensive 75.6 (95.2; CAPRI 120.4),
  with its N_balance dual 5.25 EUR per kg (2.62; CAPRI's row slack) and its manure exports 1.69 kt N (5.09; CAPRI's
  Green Deal MTRADE NITF 12.96): since 2 December the manure trade's changes (K248's pool wedges, K250's first-order
  value, K251's opening cost) cut EL430000's exports, so its surplus row binds harder; its catch crops are CAPRI's
  (80.6 thousand ha). Next for EL430000: its export column's terms against CAPRI's (the pool price 4.44 EUR per t, CAPRI's
  Green Deal step's manure market files asked of Bonn, DEP-17); AT330000 needs CAPRI's supply-model dump
  (plans/k219/capri_dump_at330000.gms).
- **Measured again, 10 December 2026, on ckpt20** (job t, 99de0014; the 24 land activities of
  tools/check/compare_capri_gd.LAND_ACTIVITIES, the measure above otherwise; 215 EU regions): median 0.67% (ckpt9
  2.04%), 7 regions above 5% (18), 5 above 10% (8): AT330000 58.2% (grassland: extensive +96.0 thousand ha against
  CAPRI's +32.8, intensive +22.3 against -33.2; other arable fodder -2.6 against +15.1), AT340000 20.3% (intensive
  grassland -0.4 against +11.3), EL430000 16.9% (extensive +34.8 against +3.7, intensive the mirror), EL210000 12.0%
  (fodder maize +14.2 against +26.8, set-aside +12.2 against +20.9, fallow +16.9 against +9.7), EL410000 11.9%
  (the grassland split, 10.4 against 6.3). Finland's units all below 5% (FI130000 4.3%). Left: the grassland splits of
  AT330000, AT340000, EL430000, EL410000 and EL210000's arable land use.
- **Status:** **narrowed** (10 December 2026, ckpt20: median 0.67%, 5 regions above 10%, the list above); before:
  **open** (28 November 2026); 2 December 2026, on ckpt9 (e718437, FIX-5 and FIX-6 as CAPRI codes them): median 2.04% (ckpt8
  2.45%), 18 regions above 5% (26), 8 above 10% (10): AT340000 42.9%, EL430000 28.0%, FI130000 21.9%, IT310000 19.8%,
  EL410000 17.2%, AT330000 15.2%, EL210000 14.5%, AT320000 10.3%; FI180000, FI190000 and FI1A0000 below 10% now; the winter cover shares as CAPRI's runs have them (2 December 2026, below): measured at CAPRI's prices
  on the ten units (scratchpad wcs)

2 December 2026 (scratchpad k219at2, AT340000 alone at CAPRI's Green Deal prices, the decomposition with the unlabelled
rows named): the model's grassland pays 2,194 EUR per ha to winterCover_ (supply_model.gms l. 1979-1992; grassland's
winter cover share 1), the catch crops being at their Green Deal minimum (e_minCoverCrops); every ha of grassland
takes a ha of their room. CAPRI's own step does not hold the same row in 14 of 250 units (the knowledge base's
plans/k219/check_wintercover_capri.py: its levels, its FALL FLOOR, DATA(UAAR, Y) of sim_ini_21730, the shares filled as
define_greening_limits.gms): AT340000 by 35.6 thousand ha (grassland 108.4 on a UAA of 78.4 at Y), AT330000 29.1,
IT310000 15.8, EL210000 14.1, and FR83, ES12, ES13, IT12, UKH0, four Bulgarian units and PT16. Four of K219's ten units
are among them: there CAPRI's reported point is presumably an infeasible solve's (its dataOut carries no solve status),
the model's a feasible one. Kept CAPRI's form; a question for the CAPRI team (the Bonn list's A12).

2 December 2026, 13:40 (corrected): that finding was a misreading, withdrawn with register FIX-18 and the Bonn question
A12. CAPRI's step is not infeasible there (raw set p_INFES of res_2_1730greendeal_lnds8_..._defaultA: every supply
solve locally optimal, modelstat 2), and the check had filled the winter cover shares. CAPRI fills them
(define_greening_limits.gms l. 38-67, under activeGreeningMeasures("ecoSetAside") or, with ghgAbatement,
p_ghgTechWinterCov, which the Green Deal reference meets: refpol_endotech_all_sup.gms l. 36, 162-163), but with
%ghgTechWinterCov% 1 the carbon balance (reports/calc_cbalance.gms l. 601-605, capmod.gms l. 1123) includes
envind/cover_crops.gms, which re-reads dat/policy/wintercovershare.gms (l. 19; its guard at l. 18 commented out), and
that file ends with p_wintercovershare = p_wintercovershare0: the simulation takes the data as given (corrected 2
December 2026, 14:41; at 13:40 the fill's condition was written as not met). The step's own p_winterCoverShare
(results/permits/res_greendeal_lnds8_..._21730)
equals p_winterCoverShare0 in all 160 records (no grassland share; AT340000 only SWHE, RYEM, BARL), and with it the
step's solution holds winterCover_ in all 271 units, binding in none (the smallest slack 3.3 thousand ha). The model's
row took the filled shares (winter_cover_share.csv share), so in AT340000 its grassland paid 2,194 EUR per ha to a row
that does not bind in CAPRI. Fixed: supply.winter_cover_share "capri" (S596, the given shares, winter_cover_share.csv
share0) in the row, the NLP form's row and the catch-crop requirement's cap (K170); "filled" the earlier reading.
FIX-18's option supply.winter_cover_uaa removed.

<a id="k218"></a>
### K218: The fertiliser priors' slack in CAPRI's Green Deal group 1000 times CAPRI's size (found and fixed 28 November 2026)

Found by the trace of DEP-10 item 11 (IT310000's sugar-beet cap exempted by solving in the Green Deal). CAPRI frees
the slack of the fertiliser priors' partial derivative (v_fertDistPartialSlack, e_fertDistPartial) in the 28 NUTS 2
regions of its Green Deal group (curNuts2): for a flow whose prior mode is below 5e-3, within +-its mode; for the
flows of the 30 listed (region, group) pairs, within +-(mode + 0.1) (supply/set_fert_priors.gms l. 773-782). The port
of 9 November 2026 took these as 1000 t: the settings fertiliser.partial_slack_tiny_t = 5 and
partial_slack_listed_add_t = 100 (t). They are t:

- v_fertDist is in t: fertDistMine_ sums the mineral flows to - v_netPutQuant x 1000 (supply_model.gms l.
  1085-1091), and reports/fert_dist_results.gms l. 389 rescales v_fertDist "from tons to 1000t" for dataOut;
- priMode = priModePerHa (kg/ha) x the group's level (1000 ha) (set_fert_priors.gms l. 211-219);
- sim_ini_21730's p_priFertDist(IT310000, "priMode", EXCR, NITF, BARL, "Y") is 0.2188, the model's mode of that flow
  (13.71 kg/ha x 0.01596 kha = 0.2188 t).

So the model freed the slack of every flow below 5 t (in IT31 20 N, 25 P and 24 K flows, where CAPRI's rule gives 5
each: the listed BARL and PERM groups' flows), and gave the listed pairs +-(mode + 100 t) (IT31's barley mineral N:
+-101.8 t on a mode of 1.77 t, CAPRI's +-1.87 t). A free slack takes the prior's pull off its flow, and with the
inverse written out (a1 / (u + sigma), where CAPRI writes the product (partial + beta)(x + slack) = alpha - 1) the
box reached far past the pole u + sigma = 0.

**Effect on IT31 (the trace, 28 November 2026):** the scenario's first solve (cold start from the base columns) ended
Infeasible_Problem_Detected after 2728 iterations; the model then exempted the sugar beet's cap (DEP-10 item 11). The
same solve rebuilt offline with CAPRI's sizes solves in 227 iterations, no exemption (sugar beet mineral N 29.5 kg/ha,
its cap 67.4). Tried and not the cause: CAPRI's slack variable for the regulations' support (v_fertDistReguSlack with
its lower bound, set_fert_priors.gms l. 570-580) in place of the model's distance; the start (the exempted solution's
columns).

**Effect on the pair ES510000 + IT310000 (the Green Deal, the market on, at 611e52a):** with the model's sizes the run
converged in 21 iterations with two relaxations, ES51's inner duals widened (DEP-10 item 3) and IT31's sugar-beet cap
exempted (DEP-10 item 11); with CAPRI's sizes also in 21 iterations, with none, and no non-optimal solve kept. The
baseline is the same (the slack belongs to the Green Deal group's scenarios). In the scenario the market prices agree
within 6.1e-6 (relative) and the activity totals within 0.3%, except IT31's sugar beet (8.2 -> 5.8 ha; CAPRI's step
4.4 ha). The fertiliser allocation moves in the small groups: IT31's barley mineral N 0.14 -> 96.2 kg/ha and manure N
151.8 -> 4.7 (CAPRI's Green Deal step, a check: 96.3 and 1.5; the model's earlier shift of this barley from mineral N
to manure came from this error); the other flows of ES51's potatoes, sugar beet, soya and root crops and of IT31's
sugar beet, maize and other arable crops by up to 22 kg/ha (each group below 0.4 kha); the groups above 1 kha within
1.9 kg/ha.

**Effect on the 20-unit Green Deal pair (10898e7 against d76b263):** prices within 6.0e-7, activity totals within
1.9e-4; the allocation moves in the three units of CAPRI's group: PT18's sugar beet (listed: mineral N 24.2 -> 75.5
kg/ha, manure 240.0 -> 23.5; CAPRI's step 90.8 and 0.05), NL22's maize (listed: mineral 97.1 -> 63.1, manure 14.3 ->
35.9; CAPRI's 94.6 and 2.6) and HU22's small groups (root crops mineral 43.5 -> 54.4, CAPRI's 53.7). In that run NL22
needed the inner duals widened once (DEP-10 item 3); the run at 8dca08e (the next commit, equal to it within 3e-12 in
activities and prices) did not, and its NL22 maize took 7.3 kg/ha of mineral N against 63.1: NL22's split between its
groups is not unique (noted 28 November for its maize with the earlier sizes too), so the relaxation followed the
solve's path, not the slack.

Fixed: the settings at CAPRI's 0.005 and 0.1 (t); set_fert_priors.v_fertDistPartialSlack_bound takes CAPRI's whole
condition (tiny or listed, and a prior mode) and the caller uses it. The other regions of the group (ES13, HU23 among
them, whose caps the full Green Deal run exempted by solving) are to be measured in the final full-EU pair.
Tests: test_capri.py::test_fert_partial_slack_sizes_in_t_as_capris (new), test_assignments_a5.py (the bound's cases).

<a id="k217"></a>
### K217: The histosol shares of Albania and Bosnia and Herzegovina (found and fixed 28 November 2026)

Found by the LULUCF port's supply call (capri_mod/environmental/lulucf.py supply_call, CAPMOD's inputs of
lulucf_parameter_sup.gdx): its histosol gases per ha (p_BioHisBur CO2HIS, CH4HIS, N2OHIS of CROP and GRSLND) equal
capri_data/2017/environment/histosol.csv (tools/build/build_histosol.py) within 1e-12 in 248 of the 250 units. In
Albania and Bosnia and Herzegovina the organic-soil share differs: the builder takes FAO's peat share of the country's
FAO region (0.00049, 0.00143; envind/prep_lulucf_carbon.gms l. 270-271 as written), CAPMOD's run has 0.0006 for both
(p_peatsh_def / 100, the next fallback, l. 273-274), so in that run the FAO step gave nothing for the two; why is not
determined (the run's listing would show it). The model's N2OHIS of the two units takes the builder's share (Albania's 18% below CAPMOD's, Bosnia's
2.4 times it; both shares are below 0.15%).

The cause (28 November 2026): CAPMOD runs prep_lulucf_carbon.gms and calc_lulucf_carbon.gms twice before the
simulation, first for the market model's regions (capmod.gms l. 587-588, %lulucf_market% on, as in the Green Deal
step: lulucf_parameter_mrk.gdx exists), then for the supply model's units (l. 787-794). p_peatsh, FAO's peat share,
is loaded once with the declarations (lulucf_carbon_decl.gms l. 697) and killed at the end of each call of
calc_lulucf_carbon.gms (l. 851, unconditionally). So in the supply call the FAO step of prep_lulucf_carbon.gms l.
255-256 sums an empty parameter, and the countries that fill their gaps (the Western Balkans, Turkey) take
p_peatsh_def / 100 (l. 258-259): 0.0006 for Albania and Bosnia, as CAPMOD's file shows. The comment at l. 249-251
calls FAO the fallback, so CAPRI may not intend this effect of the call order; the model follows CAPRI's run.
CAPRI's runs differ by it: its Green Deal reference (res_2_1730greendeal_refdefaulta, dataOut) has N2OHIS 0.0122571 kg
N2O per ha of ARAB in Albania and Bosnia (the default share x 13 kg N2O-N x 44/28), its mitigation options'
calibration run (res_2_1730greendeal_refpol_endotech_all_ini, supply only, no market call) FAO's 0.0100178 and 0.0292567.
The model reproduces the reference and the Green Deal step, so it takes the default; test_capri.py's histosol test,
anchored on the calibration run until now, is anchored on the reference (its other anchors agree within 2e-6). The
fallowing's cost terms come from the calibration runs' marginals, which CAPRI's simulation divides by the current
run's share x area (envind/no_histosols.gms l. 86-109), as the builder does.

Fixed: build_histosol.py's national_crop_share leaves out the FAO step, with this reason; histosol.csv rebuilt (only
AL000000 and BA000000 change: their shares, emissions per ha and the fallowing's calibration per ha of histosol). Its
CO2HIS, CH4HIS and N2OHIS per ha now equal the port's supply call (capri_mod/environmental/lulucf.py) in all 250 units
(largest relative difference 6.8e-13; N2OHIS of grassland without a share apart, which takes the cropland's as
gases.gms l. 676-686 does). fao_peatland_P.parquet is read by no builder now (CAPRI uses it only for the market
regions, whose shares come from CAPMOD's file). Test: test_lulucf_parameters.py::test_histosol_shares_are_capmods. The
N2OHIS of agriculture keeps reading histosol.csv: with the shares fixed it equals CAPRI's p_BioHisBur, so no change
of the source is needed.

<a id="k216"></a>
### K216: NECR without its 2030 premium (found and fixed 28 November 2026)

Found by the builders' rerun after the NECR port (7ca9288; KNOWN_ISSUES K138): build_cap_ceilings_2030.py wrote NECR's
scheme shares (CAPRI's reference has NECR's premium), but the model's 2030 premium per crop
(trajectories/capri_cap_premium_2030.csv, build_price_trajectory_2030.py, and the projection's premium step,
capri_mod/projection/prices.py) took the columns of the 2017 table (cap_premium_activity.csv), which has no NECR
(CAPREG has none), so NECR's premium was 0. CAPRI's 2030 reference (res_2_1730greendeal_refdefaulta) pays NECR in 119
units: the EU's NECR area x premium 66.0 EUR million in 2030 money, 51.69 in 2017 money; Denmark 298.79 EUR per ha (2030
money) on 99.6 kha. Pillar one, with national payments in the Czech units (DPNAT 3%).

Fixed: the builder gives the model's crops without a 2017 column a column of their own (NECR's 2030 premium from the
ported premium module, as the other crops': Denmark 233.94 EUR per ha in 2017 money, CAPRI's 298.79 / 1.2772), the
projection's premium step adds it; the premium shares' NECR rows (premium_scheme_shares_2030.csv,
premium_output_shares_2030.csv: 119 rows each) rebuilt. NECR is a fixed crop, so its premium changes no solution, only
its income and the premium accounts. The NECR port left out three more rebuilds, done here too: the 2017 tables
(nutrients_regional, crop_premium, variable_costs, yields) and labour_coef leave NECR out, as CAPREG and CAPRI's 2030
reference have no data of it there (no LABT), and their builders now say so (they had written empty NECR columns on a
rebuild).

<a id="k215"></a>
### K215: The 2017 young-animal tables' base net exports without suckler cows and heifers (found and fixed 28 November 2026)

Found by the builders' rerun of the cattle codes' rename (register DEP-9): tools/build/build_young_animals.py computes
each region's base net export of the young-animal balances (young_animals_2017.csv, young_animals_by_sex_2017.csv:
base_net_export, the produced minus the used heads at the base) from the raw herd table, animal_numbers.csv, which
carries CAPRI's names (SCOW, HEIF), but looked its heads up by the model's (BCOW, HFRS), so both counted 0: the calves
produced by the suckler cows and the replacement cows used by them, and the young heifers used and the cows produced
by the heifers, were left out. The coefficients per head were right (they take the heads by the table's columns,
HCOL). The 2030 tables (build_young_animals_2030.py) took the columns already.

Fixed: the base net exports by HCOL as the coefficients; 750 of the 1,245 rows and 1,000 of the 1,744 rows change (the
calves' base net exports now about 0, as CAPRI's calves balance within the region: AL000000 -0.92 -> -3e-10 thousand
head). No model code reads the field (capri_mod/data/nested_tables.py only stores it), so no run changes.

<a id="k214"></a>
### K214: The builders' fallback units followed a setting (found and fixed 27 November 2026)

Found while rebuilding CAPRI's reference trajectory (capri_data/scenarios/capri_ref_2030) for the cattle codes' rename
(register DEP-9): rebuilt at 459ef20, its regional factors were the file's, but 136 of its 143 EU growth factors (the
fallback for an activity without a regional factor) differed, the bulls' herd BULF 0.947 against 0.920, barley's
0.871 against 0.861.

The cause: the EU-wide fallbacks, medians and averages of five builders (build_trajectory_capri_ref.py,
build_cattle_intensity.py, build_eu_producer_prices.py, build_welfare_base.py, build_nuts2024_reporting.py) are taken
over tools/lib/_model_regions.FALLBACK_UNITS, which was to hold the units the model had before CAPRI's other 29 were
listed (4 November 2026: the EU's and Norway's). It was read from the default of run.supply_countries_outside_eu, so
when that default took CAPRI's list (Norway, the UK, Turkey, the Western Balkans; 24 November 2026, e95681c) the
fallbacks would have been taken over 250 units on a rebuild. No data file had been rebuilt since, so the model's data
held the 221 units' fallbacks throughout: no run changed.

Fixed: FALLBACK_UNITS a fixed list (the EU's member states and Norway), no longer read from the setting. With it the
five builders rebuild their files unchanged (checked 27 November 2026).

<a id="k213"></a>
### K213: The fodder activities' income above CAPRI's (found and fixed 26 November 2026)

Found by K212's check of the income by activity against CAPRI's 2030 reference (dataOut with the empty second key, MGVA
x LEVL, deflated by 1.019^13; a check only), on the mini-EU baseline: over the 20 units other fodder 444.6 EUR million
against CAPRI's -208.3, intensive grassland 273.0 against -310.4, extensive grassland 473.6 against 218.7, fodder maize
161.4 against -31.3, 1,684 together; with the crops' residues in both (K212). In Denmark per ha (2017 money): other
fodder 426.5 against -417.4 (CAPRI's TOOU 707.6, TOIN 1,359.9), intensive grassland -46.6 against -603.8 (578.2,
1,419.7), extensive -52.1 against -292.8 (245.1, 775.6), fodder maize -22.7 against -497.8 (1,053.4, 1,796.2).

The cause is the fodder output's unit value. CAPRI's simulation report values a fodder crop's output at the solution at
UVAG(FODDO) = PSHW x (1 - p_onFarmShare) + FODDMARKUP (reports/sol_simy.gms l. 753): PSHW the dual of the fodder's
balance per t fed, p_onFarmShare the member state's seed and losses over its production at the year (supply/pmp.gms
l. 41-49). The model's margin carries the fodder crop's output at its producer price (producer_prices_regional.csv,
the base year's unit value per t produced), which the projection does not move. At the base year CAPRI's form gives the
margin's output in the median region and fodder crop (0.89 to 1.09 of it over 1,196 pairs); at 2030 it does not:
Denmark's other fodder in CAPRI's reference at 49.69 x (1 - 0.6239) = 18.69 EUR/t produced (14.63 in 2017 money; its
p_onFarmShare sim_ini_21730's LOSF / GROF, no seed in CAPRI's data of the fodders), in the model's margin at 38.91;
per ha 34.93 t x 14.63 = 511.2 (CAPRI's MREV 511.2) against 1,359.0: 847.8 of the per-ha gap of 843.9.

CAPRI's FODDMARKUP. CAPRI's baseline run computes it so that the baseline's UVAG(FODDO) is its data's (l. 747: the
data's UVAG less PSHW x (1 - p_onFarmShare); Denmark's other fodder 31.0 = 49.69 x 0.6239) and stores one file per
country (l. 748, FODDMARKUP_%NTSLVL%%BAS%%SIM%%countries_fst2%%reg_agg%...); the simulation loads a file named without
the country code (capmod/create_sim_ini_gdx.gms l. 519), so its runs go without the markups: the 2030 reference's and
the Green Deal step's UVAG(FODDO) are PSHW x (1 - p_onFarmShare) exactly (dataOut, a check only: Denmark's other fodder
18.69 = 49.69 x 0.3761 in the reference and 19.93 = 52.99 x 0.3761 in the Green Deal step, FR24's other fodder 17.38
= 37.55 x (1 - 0.5371) in the Green Deal step; DE11's other fodder and fodder maize in the same form). With the markups the baseline's output would be the data's value, the model's
margin before this fix; CAPRI's comment at l. 750 ("The following should always be done - adding the baseline 'markup'
to the dual values of fodder") says that was the intent.

**Fixed** as CAPRI's simulations (the project lead, 26 November 2026: "do as capri does"; FODDMARKUP 0): a fodder
crop's output in the income is YILD x UVAG(FODDO) (coupling/equations/sol_simy.py DATA_UVAG_FODDO; YILD the margin's
yield in CAPRI's unit, fresh matter, the grassland's over CAPRI's dry-matter content of grass; PSHW the fodder
balance's value per t fed, at 2030 CAPRI's 2030 reference value, fodder_value_2030.csv; IncomeDistributionModule.
crop_fodder_output) in place of the output the margin carries (calc_inc_indic.py DATA_MGVA TOOU_FODDO, REV_lin_FODDO),
the technology mix's output difference the same way, and the account by item's fodder output items at that value
(income/eaa.py). p_onFarmShare from sim_ini_21730's DATA at "Y" for 2030 and "BAS" for the base year
(capri_mod/supply/equations/pmp.py; tools/build/build_fodder_onfarm_share.py -> capri_data/baselines/capri_greendeal_ref/
1730/feed/fodder_onfarm_share_2030.csv, capri_data/2017/feed/fodder_onfarm_share_2017.csv; the kept extract
capri_data/sources/raw/capri/results/sim_ini_21730/fodder_onfarm_items.parquet). Not in the solution: the supply model
values the fodder through its balance's dual, as CAPRI's. PSHW is the fodder balance's dual at the solution, in the
baseline and in a scenario, as CAPRI's (since 26 November 2026 evening, the project lead: "switch it to CAPRI's form";
before, the balance's base value): the fodder crops' output, the fed fodder (UVAG(FODDI, SIM) = PSHW with FODDMARKUP 0,
sol_simy.gms l. 756-757) and the milk for feeding the animals produce (COMF, SGMF, FODDO) at the dual, so the region's
total moves only by the balance's slack. Tests: test_water_income.py (2, and the income's sums with the
fodder term).
Measured on the mini-EU Green Deal pair (the run of the fix against K212's; EUR million, 2017 money): the solution identical (21
iterations, every level as before). At the baseline the fodder activities' income falls by 1,648.3 (other fodder
-658.6, intensive grassland -555.7, extensive -236.4, fodder maize -193.6, root crops for fodder -4.0); against CAPRI's
2030 reference by activity (MGVA x LEVL, a check only) other fodder -214.0 against -208.3, intensive grassland -282.7
against -310.4, extensive 237.3 against 218.7, fodder maize -32.3 against -31.3 (together -291.7 against -331.3, 1,684
above it before); in Denmark per ha other fodder -421.4 against -417.4, intensive grassland -583.1 against -603.8,
extensive -279.1 against -292.8, fodder maize -500.8 against -497.8. The account by item's fodder outputs are CAPRI's
EAAG of the 20 units (fodder maize 559.6, other fodder 486.2, grass 673.3, root crops 10.6; 753 and 1,145 for the first
two before). The baseline's MGVA 38,386 against CAPRI's 38,358 (1.0007; 40,034 before); by unit from -121.8 (Denmark)
to +60.0 (ES61), the activities' sum per unit 0.990 to 1.053 of CAPRI's. The account by item equals the activity-based
income within 0.026 (0.010 per unit at most). The Green Deal's change of MGVA -1,559 (-1,852 before): the fodder
activities' income falls by 293 less in the scenario.

- **Effect:** the income by activity and the region's income level, not the solution
- **In 9t:** not checked
- **Status:** **fixed** as CAPRI's runs; the markups are not implemented, a question for Bonn (the project lead, 26
  November 17:52: whether the file name is a bug; the 35 files of CAPRI's baseline run are in hand)

<a id="k211"></a>
### K211: The straw: no straw balance in the model (found 26 November 2026; split from K207; narrowed the same day; fixed 3 December 2026)

CAPRI values the straw at the solution both ways, in its activities' income and in its accounts: a crop's straw output
(DATA(RU, crop, "STRA"), kg per ha) at UVAG(STRA) and the herds' fed straw (FSTR) at UVAG(FSTR) = UVAG(STRA) / (1 -
p_onFarmShare) (reports/sol_simy.gms l. 753-757; reports/calc_inc_indic.gms TOOU and TOIN), with
- UVAG(STRA) at the solution = PSHW(STRA) x (1 - p_onFarmShare) + FODDMARKUP (l. 753): PSHW the dual of the
  supply model's straw balance (supply_model.gms SUPBAL_ with the straw fed and the loss variable v_lossQuant,
  FEDUSE_ l. 800), FODDMARKUP the baseline run's UVAG less its PSHW x (1 - p_onFarmShare), stored by CAPRI's baseline
  run (l. 747-748, results/BASELINE/FODDMARKUP_*.gdx);
- p_onFarmShare(RS, STRA) = 0.9 x LOSF / GROF of the straw at the simulation year's data (supply/pmp.gms l. 41-49).

CAPRI's 2030 data, a check only (its baseline run's FODDMARKUP_21730<CC>defaulta.gdx, 35 countries, 250 regions, with
the DATA unloaded beside FODDMARKUP at l. 748; the project lead's upload of 26 November 2026): the straw balance's
dual PSHW(STRA, "2030") is 0 in every region and FODDMARKUP(STRA) at most 1.6e-4 EUR/t, so UVAG(STRA, "2030") is at
most 2e-4 EUR/t and UVAG(FSTR) at most 0.003 EUR/t (Denmark: 7,226 thousand t of straw, 1,048 fed); the 2030
reference's export has no UVAG row of straw (zero). So CAPRI's straw is worth nothing at its 2030 reference, as in the
model (the rations' FSTR at a report price of 0, no straw output value). The crops' secondary revenue, first read as
the straw's (K207's trace), is their residues' nutrients (K212). The other fodders' markups are not zero (median
GRAS 7.2, MAIF 4.4, OFAR 15.8, ROOF 15.7 EUR/t).

What remained: the model had no straw balance (the crops' straw against the fed straw and the loss quantity).
Checked on 3 December 2026 against CAPRI's Green Deal step (the raw set's res_2_1730greendeal_lnds8_org18_pest20_
mine13crp_surp30_diet00_oth00defaultA, dataOut, a check only): the balance binds there in about 25 regions, PSHW(STRA)
from 0.4 to 38.6 EUR per t (IR020000 38.6, FR630000 24.1, ES130000 24.0, IT330000 21.0, AT330000 20.9, EL420000 18.9),
where cereal area falls and the ruminants keep their straw; so the premise above ("only a scenario in which the straw
becomes scarce") held at the reference only, and the Green Deal is such a scenario.

Fixed 3 December 2026 (the project lead, 14:54: "can we try to fix ... K211"; KB plans/k211/K211_STRAW_BALANCE_
2026-12-03.md): CAPRI's balance in the 2030 runs (supply.straw_balance, S605, true by default):
- data: tools/build/build_straw_balance_2030.py, from sim_ini_21730's DATA at "Y" (the raw set; extract kept):
  straw_balance_2030.csv, the six cereals' straw per ha and the region's p_onFarmShare(STRA) = 0.9 LOSF / GROF;
- the balance: a fodder balance FSTR (projection/prices.py, as the milk for feeding): the straw fed by the animals
  whose base ration feeds straw (livestock.py _fodder_rows) at most the cereals' straw x (1 - p_onFarmShare), the
  right-hand side CAPRI's 0 (no exogenous straw demand; SUPBAL_straw_rhs, the base gap only where the base rations
  would feed more than the usable straw, a guard), the mix columns' straw through their yield difference (CAPRI's
  p_technFact(STRA) is the main output's), the pesticide yield factor as for the other fodders; the balance's value at
  the base 0 (CAPRI's dual at its reference), so the rations' straw price is 0 (it was 3e-7 EUR per kg);
- the income: the cereals' straw at UVAG(STRA) = PSHW (1 - p_onFarmShare) (IncomeDistributionModule.crop_straw_output,
  DATA_MGVA's TOOU_STRA, the EAA's item STRA), the fed straw at the dual (feed_by_animal, as before for the fodders);
  crop_fodder_output leaves the straw out.
Check (eight units at CAPRI's Green Deal prices, tools/check/check_supply_gd.py; scratchpad k211/p1): the dual 0 at the
2030 base in all eight (the balance slack: FR630000 feeds 27.7 of 38.8 thousand t usable); in the Green Deal, in the
model's 2017 money against CAPRI's PSHW / 1.2772: IR020000 30.09 against 30.21, FR630000 20.59 against 18.86,
ES130000 20.73 against 18.80, EL420000 11.44 against 14.83, IT330000 8.01 against 16.47, AT330000 0 against 16.40 (its
crop mix is K219's), DK000000 and DE210000 0 as CAPRI's.

- **Effect:** none at the 2030 base; in the Green Deal the straw's value where it binds (the rations' straw, the
  cereals' income)
- **In 9t:** not checked
- **Status:** **fixed** (3 December 2026); the run without it: supply.straw_balance false

<a id="k212"></a>
### K212: The crops' residue nutrients not in their output value (found and fixed 26 November 2026)

Found with the straw's 2030 data (K211). CAPRI's crops list among their outputs the nutrients of their residues
(global/fromimpact/sets.gms PACT_TO_O l. 2253ff: SWHE.(SWHE, STRA, MANN, MANP, MANK), and RAPE.(RAPE, MANN, MANP,
MANK) without straw), and an activity's TOOU values each output at its UVAG (reports/calc_inc_indic.gms l. 30-31); the
secondary revenue SREV = TOOU - MREV (reports/aggreg_res_data.gms l. 281-282) is, for the crops, the residues'
nutrients: at the 2030 reference FR24's soft wheat 41.14 kg N x 631.55 + 16.56 kg P x 1,353.57 + 99.35 kg K x 570.25
EUR/t = 105.05 EUR per ha, its SREV 105.05; Denmark's 105.14, its SREV 105.14; FR24's rape 103.6. CAPRI's crops'
fertiliser inputs hold about the whole need (FR24's soft wheat NITF 167.7 kg against the model's need of 171.8, of
which 41.1 the residues; npk_crop_coefs_2030.csv), as the model's TOIN at the market year (the NPK need at the mineral
unit value, DATA_TOIN_Y). The model does not book the residues as an output, so the crops' income is below CAPRI's by
about their SREV (K207's trace: soft wheat 192, maize 113, barley 110, rape 72 EUR million over the 20 units). The
animals' revenue per head is CAPRI's TOOU per head (SupplyModule._output_items), whose outputs hold their manure's
nutrients (PACT_TO_O DCOL.(COMI, COMF, BEEF, YCAM, YCAF, MANN, MANP, MANK)).

CAPRI's unit values of the nutrients' outputs: MANN, MANP and MANK are not in the market part (NOT IOE), so at the
simulation year their UVAG is the member state's base year value x p_inflationFactor (capmod/inflation_and_trend_
interpolation.gms l. 22-23, 67-72): FR24's MANN 631.55 EUR/t at 2030 is France's sim_ini_21730 DATA(FR000000,
"UVAG", "MANN", "BAS") 494.48 x 1.019^13, Denmark's 487.20 its 381.46 x 1.019^13. (The fertiliser distribution
module, fert/ferttrm_cor.gms l. 1775-1780, values them at the mineral fertiliser's price of the nutrient used over the
output; the simulation's report, reports/sol_simy.gms l. 2090-2092, has that statement commented out.)

**Fixed** (the project lead, 26 November 2026: "do as capri does"): the crop's residues' nutrients per ha at the
solution, the deliveries DATA(crop, MANN | MANP | MANK) the regional model's nutrient balance takes at the solve's
yields (supply/fertilisation.py _npk_spec: the residue pool's per ha, unscaled, or a permanent crop's own; recorded in
RegionalResults.last_fout, the technology mix column's T1 - T2 in last_fout_mix), at the member state's unit value
(npk_region_2030.csv fout_uvag_eur_t, written by tools/build/build_npk_balance_2030.py from sim_ini_21730's base year
values, kept in capri_data/sources/raw/capri/results/sim_ini_21730/fout_uvag_bas.parquet; coupling/equations/
inflation_and_trend_interpolation.py DATA_UVAG_IO_SIMY), are outputs of the crop's TOOU in the income
(coupling/equations/calc_inc_indic.py DATA_TOOU_FOUT in DATA_MGVA; IncomeDistributionModule.crop_residue_nutrients)
and the items MANN, MANP, MANK of the account by item (income/eaa.py). Not in the solution: CAPRI's supply objective
sells none of them (OM_OBJE, global/fromimpact/sets.gms l. 2197-2210). Tests: test_eaa.py (2), test_water_income.py
(1, slow).
Measured on the mini-EU Green Deal pair (the run of the fix against K210's; EUR million, 2017 money): the solution
identical; the residues' value 2,051.5 at the baseline (MANN 833.2, MANP 587.2, MANK 631.2) and 1,726.4 in the scenario;
at the baseline soft wheat 192.3, maize 113.1, barley 109.7 and rape 71.6 (K207's trace of CAPRI's SREV: 192, 113, 110,
72), grassland 863.5 (intensive 601.9, extensive 261.6), other fodder 318.1, fodder maize 89.1. Against CAPRI's 2030
reference by activity (MGVA x LEVL, a check only) the market crops are now CAPRI's within 5% (soft wheat 1,313.6 against
1,321.6, barley 347.6 against 364.0, maize 699.7 against 702.2, rape 569.5 against 566.7). The baseline's MGVA 40,034
against CAPRI's 38,358 (1.044; 37,983 before): the fodder activities are above CAPRI's by 1,684 (K213, found by this
check). The account by item equals the activity-based income within 0.026 (0.010 per unit at most). The Green Deal's
change of MGVA -1,852 (-1,527 before): the residues fall by 325 with the scenario's yields and the move from intensive
to extensive grassland.

- **Effect:** the income by crop and the region's income level, not the solution
- **In 9t:** not checked
- **Status:** **fixed**

<a id="k210"></a>
### K210: Croatia's animals without premiums (found and fixed 26 November 2026)

Found by income I4's check of the premium outlays per product against CAPRI's 2030 reference (dataOut FEOP, a check
only). For Croatia, one unit in the mini-EU, the crops' outlays are CAPRI's within 0.05% (but other crops: K138), the
animals' are missing: CAPRI's 2030 reference pays cow milk 12.0, suckler calves (YCAM) 5.0, beef 2.8, sheep and goat
milk 1.5, sheep and goat meat 1.3 and young cows 0.6, 23.3 EUR million in 2017 money (CAPRI's / 1.019^13), of Croatia's
249.1 (the model's 221.2; other crops' 4.7 are K138's). The model's animal premiums per
head are CAPRI's 2017 PRME per model head (livestock_premium_coef.csv) moved by the projection's factors
(projection/prices.py); Croatia's 2017 row is empty (no animal premium in CAPRI's 2017 data), so its 2030 animal premiums
are zero; the crops take CAPRI's 2030 premiums at the 2030 market year. Croatia is the only unit with an empty row of
the mini-EU.

**Fixed** (the project lead, 26 November 2026: "OK"): the trajectory builder writes CAPRI's 2030 premium per model head
itself (capri_livestock_premium_2030.csv: the members' LEVL 2017 x PRME 2030 over the model's 2017 heads, 2017 money;
tools/build/build_price_trajectory_2030.py, its other outputs byte-identical), and the projection takes it where the
2017 coefficient is empty or zero (projection/prices.py; test_premium_baseline_2030.py). Where both exist it equals the
2017 coefficient x the ratio within 0.31% (Finland's calves, whose 2017 coefficient comes from the res_17 dumps;
elsewhere within 1e-12). The table found the same case beyond Croatia, 48 cells of the 250 regions: Sweden's cattle
(its 2017 rows empty too; CAPRI's 2030 pays its dairy and suckler cows 65.6 EUR per head, its bulls 134 to 232) and
Greece's sheep and goats for fattening (SHGF, 2.84 EUR per head in its 13 units).
Measured on the mini-EU Green Deal pair (the run of the fix against K207's, EUR million, 2017 money): at the baseline
Croatia's premiums +23.2 (its PRME 244.4) and EL14's +1.2 (its SHGF), the levels unchanged (the regional models are
calibrated at the baseline); Croatia's premium outlays 244.4 against CAPRI's 249.1 (221.2 before): cow milk 11.99 and
suckler calves 5.04 as CAPRI's, beef 2.79 against 2.81, young cows 0.59 against 0.60, the rest other crops (K138); in
the scenario Croatia's suckler cows +1.6%, its sheep and goats +0.5%, its income +21.1. Sweden is not in the mini-EU.

- **Effect:** the animal margins, supply and income at 2030 of Croatia, Sweden and Greece's SHGF (Croatia's PRME 9%
  below CAPRI's by the animals); the premium outlays
- **In 9t:** not checked
- **Status:** **fixed**

<a id="k209"></a>
### K209: The Green Deal's yield changes valued at the data's price in the margins (found and fixed 26 November 2026)

Found while itemising the margins for income I2 (SupplyModule._nr_item). A crop's revenue per ha is formed at the
solve's price (supply_module._compute_net_revenues: the producer price x (1 + the transmitted price change) x the
yield), and so is the yield's price response (policy.apply_yield_price_response). The organic yield gap
(policy.apply_organic_area_target) and the pesticide yield loss (policy.apply_pesticide_reduction) change the margin
by the data's producer price (data.producer_prices) x the yield change. CAPRI values the yield, its changes included,
at the solution's price (its LINEAR_ takes the price times the yield coefficient of the solve). The margin's error is
the price change x the yield change, a second-order term: for a crop whose price rises by 10% under a yield change of
-5%, 0.5% of its revenue per ha.

**Fixed** (the project lead, 26 November 2026: "as capri"): the two changes at the solve's price, the price the
revenue takes (SupplyModule._solve_prices; test_capri.py test_the_green_deal_yield_changes_at_the_solves_price).
Measured on the mini-EU Green Deal pair (the run of the fix, with K207's): the baseline unchanged (the yield changes
are the scenario's); in the scenario 601 cells of the activity levels moved, the largest IR01's potatoes by -1.2%, the
others within 0.34%; the market's price changes by at most 0.7% of their size (sunflower seed's +0.9% by 0.006
points); the Green Deal's change of MGVA -4.1 EUR million (of -1,524.4).

- **Effect:** the crops' margins in a scenario with the organic or pesticide target and price changes, so the supply
  solution and the income; second order
- **In 9t:** not checked
- **Status:** **fixed**

<a id="k208"></a>
### K208: The income at the solution took the net revenues restored after the solve (found and fixed 26 November 2026)

The regional model's solve restores net_revenues to their state before it (SupplyModule.solve's finally block: a solve
leaves no state behind), and the region's income (IncomeDistributionModule.income_parts, income I1) was computed after
the solve from net_revenues. So a scenario's income lacked the solve's own margins: the prices of the solve (its price
shock), the Green Deal's input changes, the organic and pesticide yield changes, the yields' price response, the
yield-dependent inputs' update and the young animals' prices; at the base nothing (the solve changes nothing). Found
on the mini-EU Green Deal pair by income I2's account by item, whose outputs are the solve's: its MGVA was above the
activity-based by 39.9 EUR million over the 20 units, by region from -49.8 to +46.0 (Denmark's dairy cows +116,
Spain's olives +43), on DE110000 a soft wheat price +20% left the income's margin at the base's 451.2 EUR/ha with a
revenue of 1,000.5. The producer surplus (income I3) took the same net revenues for its PMP terms' re-expression, and
under an emission tax the income added the tax back to net revenues that held none.

**Fixed:** the solve keeps its own net revenues before the restore (res.nr_solve); the income and the producer surplus
take them (IncomeDistributionModule.untaxed_net_revenues). The figures of income I1 and I3 measured on the Green Deal
pair before (K205's Green Deal change -1,578, the I3 changes) are replaced by the remeasured pair's (the solution identical): the baseline's income unchanged at 36,654 EUR million (its solves change the margins little), the Green Deal's change -1,520 (was -1,578), PMPLevl's -41,215 (was -41,157); agProdSurplus's change unchanged at -42,710, the re-expression's terms cancelling in it. Income I1 had not
reached dev (test branches only).

- **Effect:** a scenario's reported income, its producer surplus and the welfare table's MGVA, ProfitAgr and
  agProdSurplus, on the test branches of income I1 and I3; not the model's solution
- **In 9t:** no (income I1 is later)
- **Status:** **fixed**

<a id="k205"></a>
### K205: A scenario's income at the base unit margins (found 24 November 2026; fixed 26 November 2026)

The model's reported income had the same form in all three places: SupplyResult.gross_margin (supply_module.py,
net_revenues @ x), income_module._income_parts, and so the welfare table's MGVA and ProfitAgr. Each was the sum over
activities of r_a x level_a, with r_a = LINEAR_netRevenue(revenue, cost, premium) per unit, from the base data
(supply_module._compute_net_revenues). At the base point this is CAPRI's activity-based MGVA. In a scenario it missed
what CAPRI's calc_inc_indic.gms values at the solution:

- the solved ration (reports/sol_simy.gms l. 255-257), where the herds' r_a keeps the feed it carries (the regional
  NLP charges the solved ration through QUADRF_);
- the mitigation options' accounting cost as an input (mitiI), their revenue as an output (mitiO) and their subsidy in
  PRME (sol_simy.gms l. 1049-1146, 1427-1473).

**Fixed (26 November 2026, income I1):** each regional solve sets the region's income in CAPRI's form
(SupplyResult.income, IncomeDistributionModule.income_parts; gross_margin is its MGVA), and the welfare table and the
income module take it. Measured on the mini-EU Green Deal pair (20 units; EUR million; the solution identical to the
gate's): the baseline's income 33,068 in the margins' form, 36,305 in CAPRI's, the herds' solved rations at their report
prices 9,255 against the 12,803 their margins carried (Denmark's dairy cows 1,162 EUR per head against 1,829: CAPRI's
2030 rations at its 2030 unit values deflated give about 1,165, the margins carried CAPREG's 2017 ration at 2017 unit
values), the options' cost 340 and revenue 28; the Green Deal's change of the income -861 (-2.6%) in the margins' form,
-1,623 (-4.5%) in CAPRI's (the solved feed falls by 388 less than the margins' feed, the options' net cost rises by
375). The crops' inputs at CAPRI's simulation-year coefficients (CAPRI's TOIN at "Y": TF_I x the directly
yield-dependent inputs at define_inputs.gms's coefficients at UVAG(2030), plus the 2030 NPK need at its unit value;
coupling/equations/calc_inc_indic.py DATA_TOIN_Y) in place of the margins' CAPREG 2017 TOIN: the baseline's income
36,654 (+349), the Green Deal's change -1,578 (-4.3%). Per crop they reproduce CAPRI's 2030 TOIN at its solution
(dataOut, a check only) within about 2% (PT18 intensive grass 494.6 EUR/ha against 493.3, the margin 393.0; NL32 flowers
32,917 against 32,944, the margin 29,420). Against CAPRI's 2030 reference income of the 20 units (EAAG MGVA, 38,358 in
2017 money, a check only) the baseline's income is 0.862 of it in the margins' form, 0.946 with the solved feed and the
options, 0.956 with the crops' inputs. What stays in the model's form is in register DEP-54: the activities' outputs and
inputs are not kept item by item (TOOU, TOIN and GVAP not apart), the options' items are booked at the region. (Until 26 November 2026 the fodder also kept the reference's value in a
scenario on both sides of its internal flow; since then it is at the solution's dual, CAPRI's UVAG(FODDO, SIM),
sol_simy.gms l. 737-757: K213.)

Corrected on 26 November 2026: this entry said the solved fertiliser purchases belonged to the welfare table's total
through CAPRI's product-based account. They do not. CAPRI's EAAG values GROF, which for the fertilisers is the
activities' coefficients times their levels (sol_simy.gms l. 377-384, 685-687), as the activity-based income does; the
purchases (NETF = -v_netPutQuant, l. 309) enter the account at producer prices, EAAP (l. 2547), which is not in the
welfare table (welfare.gms l. 841-846 takes EAAG MGVA). They belong to income I2.

- **Effect:** the reported income of the 2030 runs until 26 November 2026, the baseline's too (its herds' feed at
  CAPREG's 2017 ration and unit values); not the model's solution
- **In 9t:** -
- **Status:** **fixed** (26 November 2026); the rest is register DEP-54 and income I2

<a id="k204"></a>
### K204: The catch crops' BioFix N on the area above the base share (found 24 November 2026)

Found from the project lead's comparison of the full-EU Green Deal run of 23 November (runs/full_gd_9867411.pkl, and
the same in runs/full_gd_d2fix24.pkl) with CAPRI: the EU's N fixation -0.1% in the model against -28.5% in CAPRI's
dataOut. CAPRI's per-crop rows DATA(crop, "BIOFIX") (GRAE, GRAI, OFAR, PULS, SOYA) times their levels give 1,653,746 t N
in its 2030 reference and 1,183,146 t in the Green Deal (res_2_1730greendeal_refdefaulta,
res_2_1730greendeal_lnds8_org18_pest20_mine13crp_surp30_diet00_oth00defaultA); the model's crops give the same at the
base (1,653,853 t) and its areas move as CAPRI's (GRAE +47.5%, CAPRI +51.8%; GRAI -50.7%, -54.8%; OFAR -29.2%,
-28.9%; at CAPRI's reference rates per ha its Green Deal areas give -25.8%). The rest is the catch crops: CAPRI's
e_BIOFIX has their term,

```gams
       + (p_ghgMiti(RUNR,"CATC","WinterCov","othImpact","BioFix") * v_actLevl(RUNR,"catc","T")) $ SAMEAS(FNUT,"NITF")
                                                                        (supply/supply_model.gms l. 1442, e_BIOFIX)
```

with %ghgAbatement% on (the Green Deal; not CAPRI's reference, K188, which reports no WinterCov and no N2OCRO for
CATC), and the catch crops rise tenfold in both (CAPRI 1,997 -> 20,461 thousand ha, the model 1,996 -> 19,834). With
the catch crops at the model's BioFix per ha (cover_crops.csv biofix_t_n_ha, CAPRI's p_ghgMiti) CAPRI's fixation is
1,714,404 -> 1,713,043 t N (-0.1%), the model's 1,653,853 -> 1,651,501 (-0.1%). Two differences remained:

1. **The base's catch crops.** The model counted the BioFix N of the catch crops above the base share only
   (nutrients.py fertDistCres_catcBioFix: CATC - CATC0, "the base's catch crops are in the residue pool's data"), in the
   residue pool, the N-surplus row, the reported fixation and N2OCRO. CAPRI's 2030 reference has no catch crops' BioFix
   in its residue pool (K188), so a run that switches it on counts the base's catch crops too: about 61 kt N in the EU
   (PL41 5.7 kt, IR02 2.1) the Green Deal's N balance left out.
2. **Their regions.** The EU totals are close, the regions are not: from the reported fixation, the model's Green Deal
   catch crops are about 630 thousand ha in PL41 (CAPRI 318), 700 in RO04 (160), 450 in BG03 (621), 170 in IR02 (310);
   the results held the EU totals only.

- **Effect:** the Green Deal's N inputs and residue pool (the base's catch crops' BioFix in its N-surplus row and in the
  crops' N supply), the reported fixation and the catch crops' N2OCRO. The baseline does not change (no catch crops'
  BioFix in CAPRI's reference form). Measured on a probe of 24 November 2026 (CAPRI's Green Deal 2030 step,
  capri_comparison.toml, PL41, RO04, BG03, ES41 and IR02 as the EU, 12 outer iterations, not converged: a five-region
  market, so the levels are indicative), the two forms side by side:

  | Unit | base catch crops | requirement | area "capri" | area "increment" | CAPRI's Green Deal | BioFix N "capri" / "increment", t | mineral N "capri" / "increment", t |
  |---|---|---|---|---|---|---|---|
  | PL41 | 147.6 | 316.6 | 494.1 | 641.7 | 318.1 | 18,866 / 18,866 | 67,116 / 67,116 |
  | RO04 | 0 | 160.0 | 680.4 | 680.4 | 160.0 | 13,185 / 13,185 | 20,033 / 20,034 |
  | BG03 | 15.7 | 106.1 | 470.6 | 470.6 | 621.4 | 9,410 / 9,096 | 71,932 / 72,231 |
  | ES41 | 0 | 545.5 | 545.5 | 545.5 | 545.5 | 11,583 / 11,583 | 112,729 / 112,726 |
  | IR02 | 57.8 | 209.2 | 209.2 | 209.2 | 310.2 | 7,522 / 5,443 | 100,698 / 102,666 |

  (thousand ha; t N.) Where the catch crops stay at the requirement (IR02) the base's catch crops add their BioFix N
  (IR02 +2,079 t) and the crops take about as much less mineral N (-1,968 t). Where the model takes catch crops above
  the requirement, PL41 stops at the same BioFix N in both forms (18,866 t: 494 thousand ha counted whole, 642 counted
  above the base), so counting the base's catch crops lowers its area (642 -> 494, CAPRI 318); RO04 and BG03 stop at
  the same area in both forms, 42.5% and 52.0% of their UAAR, which looks like the land the winterCover_ row leaves
  (to confirm). The requirement itself is CAPRI's in all five (PL41 316.6 against CAPRI's level 318.1, RO04 and ES41
  equal).
- **The regions (item 2), traced so far:** the requirement is not the cause. CAPRI keeps PL41, RO04 and ES41 at the
  requirement and takes more than it in BG03 (621 against 106) and IR02 (310 against 209); the model takes more in
  PL41, RO04 and BG03 and keeps IR02 and ES41 at it. Above the requirement a catch crop's value is its BioFix N in the
  residue pool against its input cost (the Green Deal group fixes the winter cover option, so no cost curve: K170; the
  reported mitiPMP of CATC is the fixed option's cost, reports/sol_simy.gms l. 1314-1319, not a term on CATC). In
  PL41 the area stops where more residue N is no longer worth its cost; in RO04 and BG03 the model takes about all the
  land it can, where CAPRI keeps RO04 at the requirement. So the gap is in the value of the residue pool's N per region
  (the N-surplus row's dual and the residues' availability against CAPRI's), to trace on the full-EU Green Deal run.
- **In 9t:** -
- **Status:** fixed 24 November 2026: `supply.catch_crop_biofix_area = "capri"` (BioFix x the whole catch-crop area
  wherever it is on, CAPRI's term; "increment" the former form): capri_regional_nlp.py's catc_n, nlp.py's cover_solved
  (biofix_n, the N the regional model counts), environmental_module.py's fixation from it (and n_fixation_catch_crops,
  the catch crops' part of n_fixation); the runs' results hold the regional catch crops (cover_crops_regional: the
  base's and the run's area, the BioFix N, UAAR and the requirement's share). The regional allocation (item 2) is
  open: the value of the residue N per region, to trace on the next full-EU Green Deal run. The requirement's form (abatement.py _cover_n_increment, the conic form's
  rows) keeps the area above the base share.

<a id="k203"></a>
### K203: The low-N feeding option's manure N effect at 2030 (found and fixed 24 November 2026; KNOWN_ISSUES K194, K202)

Found with K202.

- **CAPRI.** low_n_feed.gms sets the option's manure N effect p_ghgMiti(RU, MAACT, "lowNFeed", "othImpact", "MANN") =
  its crude protein effect x (DATA(MANN, "Y") + DATA(CRPR_EXPT, "Y")) / DATA(MANN, "Y") (l. 117-120). capmod.gms
  includes it after feed/req_or_man_fnc.gms in its manure mode (l. 1090 and after: "low protein feeding presuppose[s]
  that req_or_man_fnc.gms has been called before"), which has just recomputed both for "Y": MANN from the 2030 rations,
  CRPR_EXPT by calc_nexport.gms on the 2030 items (K202).
- **The model before.** tools/build/build_lownfeed_effects.py (K194) took sim_ini_21730's MANN at BAS and CRPR_EXPT at
  Y: both CAPRI's 2017 values (sim_ini's "Y" values of these are its 2017 ones; DE21's low-yield dairy cows 104.7 kg
  manure N per head against 101.9 in the 2030 reference, FR52's 126.4 against 107.6). Its docstring said the 2017 MANN
  equals CAPRI's 2030 one; K179 had shown it does not.
- **Fix (as CAPRI).** build_lownfeed_effects.mann_crpr_expt_2030: the 2030 reference's MANN per activity unit (dataOut,
  as the 2030 manure coefficients of K179) and CRPR_EXPT by build_livestock_n_export_2030.calc_nexport_CRPR_EXPT on
  its 2030 items. The cut, the cost, the shares and the calibration are unchanged.
- **Effect.** d_mann_rel, the option's relative change of manure N per head adopting: the dairy cows' 2.8% larger
  at the median, the other animals' within 1%; the largest change 0.0049 (0.5 points of manure N per head adopting).
  In the six-unit Green Deal probe at CAPRI's prices (FR52, DE21, IR01, NL22, ES41, PL52; 12 iterations), with K202,
  against 08330ab: the baseline unchanged; the Green Deal changes 0.03 points on average for the animals, 0.04 for the
  crops; the N-surplus dual 0.882 -> 0.880 of CAPRI's at the median; the manure N of the heads adopting low-N feeding +0.7%.
- **Status:** fixed (24 November 2026).

<a id="k202"></a>
### K202: The N in livestock products at 2030 and the bulls' and heifers' in 2017 (found and fixed 24 November 2026; register DEP-13)

Found by the DEP-13 check of the N in products (plan item 1). The report item only: the N in products enters no row
of the regional model (the gross N balance's outputs are the crops' removals; the manure N is CAPRI's MANN, K179).

- **CAPRI.** Its simulation recomputes each animal activity's N in products at the simulation year before it solves:
  capmod.gms l. 1090 includes feed/req_or_man_fnc.gms in its manure mode, which runs fert/calc_nexport.gms for "Y"
  (l. 1814-1817) and takes DATA(r, act, "CRPR_EXPT", "Y") off the crude protein intake for MANN (l. 1824-1825).
  sim_ini_21730 still holds the 2017 values at "Y" (equal to "BAS" in all 4,836 cells); the 2030 reference does not
  report CRPR_EXPT. (On 24 November a question to the project lead first said CAPRI's simulation does not recompute
  it; corrected in the same session, before any change.)
- **The model before.** At 2030 the 2017 value per head x the projected yield factor (the dairy cows' + 0.0054 kg N
  per kg of extra milk; ProjectionModule._project_livestock). In 2017 the bulls' and fattening heifers' from CAPRI's
  aggregates BULF and HEIF (tools/build/build_livestock_output_coef.CAPRI_TO_MODEL): in res_17 an aggregate's
  CRPR_EXPT is the LEVL-weighted mean of its members' per unit while its LEVL is not their sum, so its LEVL x
  CRPR_EXPT is 0.606 (BULF) and 0.617 (HEIF) of the members' sum at the median; their BEEF, MANN, MANP, ENNE, feed,
  TOIN, TOOU and PRME add up.
- **Fix (as CAPRI).** tools/build/build_livestock_n_export_2030.py: calc_nexport_CRPR_EXPT (the statement, quoted) on
  each activity's 2030 items of the reference's dataOut, LEVL x CRPR_EXPT over the model's 2030 base heads
  (livestock_n_export_coef_2030.csv), read at 2030 with CAPRI's reference as the trajectory
  (ProjectionModule.req_or_man_fnc_CRPR_EXPT_Y). The function gives sim_ini_21730's 2017 CRPR_EXPT from its 2017 items
  in all 4,232 regional cells (to 1e-14). tools/build/build_livestock_n_export_coef.py: the bulls and heifers on
  CAPRI's elementary activities (BULL, BULH; HEIL, HEIH, HEIR); the other animals unchanged. Tests:
  capri_mod/tests/test_livestock_n_export_2030.py.
- **Effect (EU, kt N).** 2017: 2,598 -> 2,628 (bulls 41.0 -> 62.6, heifers 53.4 -> 62.5). 2030 base: 2,650 (CAPRI's
  2030 values) against 2,626 before (2017 x the yield factor) and 2,495 with the 2017 values per head; the dairy
  cows 864 (+13.7% over the 2017 values per head at the 2030 herds).
- **Status:** fixed (24 November 2026).

<a id="k201"></a>
### K201: The bulls' and heifers' 2030 rations and requirements (found and fixed 24 November 2026; register DEP-13)

Found by the DEP-13 check of the ration model's 2030 requirements against CAPRI's.

- **CAPRI.** The simulation's requirement rows REQSN_ and REQSE_ (supply/supply_model.gms l. 521-590) take
  p_animReq x p_animProdDays of each elementary activity (BULL, BULH, HEIL, HEIH, HEIR, ...), which sim_ini_21730 holds
  for the simulation year. The 2030 reference's dataOut reports the same requirements per day: its ENNE, CRPR, DRMN
  and DRMX of every regional activity equal sim_ini_21730's p_animReq(T) (16,828 cells, ratio 1 to the last digit).
- **The model.** tools/build/build_ration_trajectory_2030.py takes, per region group and model animal, CAPRI's
  LEVL-weighted feeds and requirements x DAYS of 2030 over 2017, with the CAPRI activities of the 2017 ration builder
  (build_feed_ration.CAPRI_TO_MODEL: BULF for the bulls, HEIF and HEIR for the heifers). In the 2030 reference the
  aggregates BULF and HEIF have no DAYS (DE21: BULL 203 and BULH 305 days, BULF none), and the builder skips an
  activity without DAYS. So:
  - the bulls have no 2030 factor in any of the 249 region x animal pairs; their 2030 requirements and ration are the
    2017 ones x the yield factor f (ProjectionModule._project_livestock, median 1.013). With CAPRI's elementary
    activities in both years CAPRI's energy factor is 0.957 at the median (10-90%: 0.874-1.028), so the model's
    2030/2017 energy factor is 5.8% above CAPRI's at the median (10-90%: -0.2% to +13.9%); CAPRI's 2030 bull ration
    has less cereal (FCER 0.887 at the median), energy-rich feed (FENE 0.757) and other feed (FOTH 0.773) and more
    protein-rich feed (FPRO 1.117) than its 2017 one, where the model scales the 2017 mix uniformly; the bulls' methane
    per head stays at 2017 (CAPRI's factors: CH4ENT 0.968, CH4MAN 1.048 at the median).
  - the heifers' 2030 total is HEIR's alone against HEIF + HEIR in 2017: the energy and protein factors are close to
    the consistent ones (1.002 at the median), the dry-matter bounds' not (DMIN 0.938, DMAX 0.960 of the current at
    the median; DMIN 0.848-1.001 over 10-90%).
- **Fix (as CAPRI).** The 2030 factors from CAPRI's elementary bull and heifer activities in both years (BULL, BULH;
  HEIL, HEIH, HEIR), whose DAYS both years have (build_ration_trajectory_2030.ELEMENTARY, capri_activities); the other
  animals' factors unchanged to the last digit, the fodder factors unchanged. The bulls now have CAPRI's 2030 factors
  in all their rations (3,697 rows: feeds, requirements, methane), the heifers' 3,509 rows change. Tests:
  capri_mod/tests/test_ration_2030.py (every 2017 ration has CAPRI's 2030 requirement factors; DE21's bulls' energy
  factor from CAPRI's BULL and BULH numbers).
- **Check.** The EU's 2030 base feed use of the bulls (heads x the ration model's base ration): cereals -15%,
  energy-rich feed -27%, other feed -35%, protein-rich feed -6.5%, silage maize +12.5%, grass -1.4%; their energy
  requirement -3.5%. The heifers' within 2.5% per feed. In the six-unit Green Deal probe at CAPRI's prices (FR52, DE21,
  IR01, NL22, ES41, PL52; 12 iterations) against 27ff806: the baseline's levels unchanged (to 1e-6), the Green Deal
  changes 0.03 points on average (the bulls IR01 -14.5 -> -14.4%, CAPRI -15.5; PL52 -1.9 -> -2.0, CAPRI -4.9), the
  N-surplus dual 0.881 -> 0.882 of CAPRI's at the median. The probe fixes the prices, so the feed markets' response
  to the bulls' new rations is not in it.
- **Status:** fixed (24 November 2026).

<a id="k200"></a>
### K200: The milk sheep and goats' output per head at 2030 against the sum of its products (found and fixed 24 November 2026; register DEP-13)

Found by a test of DEP-13 step 2 (each animal's projected output per head against the sum of its products per head).

- **CAPRI.** SUPBAL_'s total output sums v_actLevl x DATA(r, act, OMS, "Y") over the activity's final products OMS
  (supply/supply_model.gms l. 4585-4595): an activity's output is the sum of its products.
- **The model before.** ProjectionModule._project_livestock scales SHGM's milk (SGMI) by SHGM's yield factor and its
  meat (SGMT) by SHGF's (K12), and SHGM's totals by the two factors' mix weighted by the products' values. That mix
  is right for the value totals (revenue, product value), not for the quantity, livestock_output_coef. The market
  bridge (coupling/bridge.py) splits each animal's gross output, its level x livestock_output_coef, at its products'
  shares, so SHGM's milk and meat passed to the market were the sum of its products x the ratio of the value-weighted
  factor to the quantity-weighted one: at the 2030 base 0.979 of the sum in the EU, Spain 0.937, France 0.973, the
  member states 0.872-1.178 (df7a08c, CAPRI's 2030 reference as the trajectory). Every other animal's output was the
  sum of its products (to 6e-16 relative).
- **Fix (as CAPRI).** ProjectionModule.SUPBAL_animalOutputSum: an animal's output per head is the sum of its products
  per head, after the projection's scaling (SHGM) and after DEP-13 step 2's 2030 outputs (each animal they change).
  Test: test_livestock_output_2030.py `test_the_projection_to_capris_2030_reference_takes_its_outputs_per_head`.
- **Status:** fixed (24 November 2026), with DEP-13 step 2.

<a id="k195"></a>
### K195: CAPRI's Green Deal step's plant protection at the member state's UVAP (found and fixed 21 November 2026)

The comparison switch supply.greendeal_plap_crop_level_capri_step (DEP-51) values CAPRI's Green Deal step's plant
protection per crop from plant_protection_capri_step_2030.csv, which took the PLAP coefficient times dataOut's regional
UVAG(PLAP) of 2030. CAPRI's step puts PLAP into p_linObjeCont at the member state's UVAP (capmod/define_objc.gms
l. 40-44, p_dataCopy(regions, "UVAP") = sum over RU_MS of DATA(MS, "UVAP")), which its simulation sets to the base
year's times p_inflationFactor = p_infl^(Y - BAS) (capmod/inflation_and_trend_interpolation.gms l. 23, 69-73; PLAP is
not in IOE). Found while porting the switch's T1 - T2 part: UVAP(Y) over the regional UVAG runs from 0.72 to 1.37 over
the table's rows (DE21 1.011, AT11 0.900, PT20 1.372), 4.7% on average by CAPRI's crop area; DE80 barley 120.7 ->
117.8 EUR/ha in CAPRI's 2030 money.

- **Fix (21 November 2026, as CAPRI):** tools/build/build_plant_protection_capri_step_2030.py takes sim_ini_21730's
  DATA(MS, "UVAP", "PLAP", "BAS") and p_infl (added to the reference export) with the statements as named functions
  (p_inflationFactor, UVAP_Y, linObjeCont_PLAP); the column is plap_uvap_eur_ha. sim_ini_21730 has no UVAP of PLAP
  for Turkey's regions: their 12 units are no longer in the table, so neither switch acts there (how CAPRI's step
  values PLAP there is not checked; the Green Deal's targets act in the EU).
- **Tests:** test_capri.py::test_greendeal_plap_mix_capri_step_adds_capris_t1_t2_cost (DE21 soft wheat at UVAP),
  test_greendeal_plap_crop_level_capri_step_moves_the_mean_cost_to_capris_step.
- **In 9t:** -
- **Status:** fixed 21 November 2026; the measurements of 19 and 20 November with the crop-level switch were at UVAG.
  Measured only together with the other changes of the day, in the Green Deal standing check at b30fa20 (K196,
  CHANGELOG).

<a id="k194"></a>
### K194: The low-N feeding option on CAPRI's 2030 requirements (found 19 November 2026, fixed 21 November 2026)

envind/low_n_feed.gms sizes the option from the ration's protein excess over the requirement functions,
p_animReq / p_animReqLit - 1 (crude protein, and energy in the denominator), its manure effect from DATA MANN and
CRPR_EXPT, and its cost from p_animExcrProtCorrFact. In CAPRI's 2030 simulation these are the simulation year's:
capmod.gms leaves its own requirement block deactivated in a simulation (l. 1054-1076,
"$iftheni.alwaysDeactivated %baseline%==offtext") and loads p_animReq, p_animReqLit and p_animExcrProtCorrFact from
the sim_ini file (capmod/load_sim_ini_gdx.gms l. 100-111), where create_sim_ini_gdx.gms (l. 423-427) wrote them after
the 2030 baseline's feed calibration (baseline/adjust.gms, the fedtrm files). tools/build/build_lownfeed_effects.py
took CAPREG's 2017 correction factors (reqrel, p_animReqCorrFac1, animReq_SK.zip) as the excess, the trend 0.998^13 on
the excretion factor, and res_17's 2017 MANN, CRPR_EXPT and levels. Found in the N-surplus diagnosis (step 8,
claude/n_surplus_dual_diagnosis.md): DE21's dairy option took about 1.1 kt N off the excretion against about 0.3 kt in
CAPRI. That step read capmod.gms as rerunning the requirement block with the fedtrm files and asked for them; the
project lead sent them (fedtrm_21730<country>defaulta.gdx, 34 countries, stored outside git), and the code shows the
simulation reads the result from sim_ini_21730 instead, which already holds it.

- **Fix (21 November 2026, as CAPRI):** the builder takes sim_ini_21730's p_animReq, p_animReqLit (CRPR, ENNE) and
  p_animExcrProtCorrFact, and its DATA MANN (at BAS, which CAPRI's 2030 MANN equals, K179), CRPR_EXPT and LEVL (Y);
  the statements as named functions with CAPRI's text (lowNFeed_cut, lowNFeed_MANN, lowNFeed_costParLin_factor).
  sim_ini's symbols added to the reference export (tools/build/simini_reference_symbols.csv). Removed:
  anim_req_corr_2017.parquet (only this builder used it). The 2030 excess, sim_ini: DE21 low-yield dairy cows +10.1%
  protein (cut 1.43%), high-yield +0.06% (none, as CAPRI's Green Deal, which adopts the option on DCOL only);
  FR52 DCOL +13.9%, DCOH +32.1%. lownfeed_effects.csv: DE21's dairy cows -0.93% manure N per adopting head (2017
  basis -3.26%), FR52's -4.00% (-8.10%); CAPRI's Green Deal per adopting head: DE21 DCOL -1.91%, DCOH none; FR52 DCOL
  -2.67%, DCOH -5.83%. 1,915 region-animals (1,896 before; 19 with a 2030 excess and none in 2017).
- **Not changed (a difference kept):** the cost's feed cost per place is the model's own base ration (as the
  genetics' builder), not CAPRI's 2030 DATA feed x UVAG; build_supplement_effects.py still weights CAPRI's activities
  by res_17's 2017 levels.
- **Tests:** capri_mod/tests/test_lownfeed_2030.py.
- **In 9t:** -
- **Status:** fixed 21 November 2026; its effect on the N-surplus dual to be measured.

<a id="k193"></a>
### K193: The emission tax runs stopped at the writing of their results table (found 21 November 2026)

CAPRIModel.run returns an "abatement" block, {"carbon_tax": the run's tax}, when the run has an emission tax
(capri_mod/model.py). The long results table (capri_mod/io_results.py with_capri_codes) raises on an item that
capri_data/codes/results_items.csv does not declare, and ("abatement", "carbon_tax") was not declared, so
tools/run/run_f2f.py saved the run's pickle and then stopped before its table (found in the three-unit carbon tax
probes of K186).

- **Fix (21 November 2026):** the item declared (EUR per t CO2-eq; CAPRI's p_carbonTax(ru, GGWP), a scenario setting
  of pol_input/ecampa/carbtax50_endotech_set12.gms l. 224-226, not a dataOut item). Test:
  test_results_long.py::test_an_emission_tax_runs_table_is_written.
- **In 9t:** -
- **Status:** fixed 21 November 2026.

<a id="k192"></a>
### K192: The scenario's endogenous-technology switches did not reach the regional models (found 21 November 2026)

CAPRIModel._apply_endotech sets a run's endogenous-technology settings (the scenario's endotech over the run's
settings, capri_mod/policy/endotech.py effective) before the run's first solve, and SupplyModule.set_mitigation_scope
pushed three of them onto the regional models: %fallowInAllRmssup%, %winterCovInAllRmssup% and %ghgTechAmmEndog%
(seen.fallow_in_all_rmssup, seen.wintercov_in_all_rmssup, seen.amm_endog). It pushed them onto the models that
existed. In a run's first call none exists yet (they are built at the first solve, _get_or_build_model), and the
models built afterwards had none of the three, so supply/abatement.py fell back on the global [endotech] settings
(star 3.0's values). The later scenario call returned early (the same endotech key). So a scenario whose endotech
differs from the global settings did not get its own values in its regional models.

Found from the full-EU Farm-to-Fork run of 21 November 2026 (runs/full_f2f_bb3b592.pkl): JRC121368's endotech has
ghgTechAmmEndog 1 (K152: the options as choices, as the report's Table 17 shows them adopted), but every one of the
19,303 ammonia option cells (region, animal, option) was at its initial share (within 2e-16). Against JRC121368, the
run's ammonia fell 19.5% (JRC121368 -33.0%) and the median N-surplus dual over the 221 units was 6.59 EUR per kg N
(the 14 November run, with the options as choices under K63's rule before K152, 2.90). The Green Deal runs are not
affected: their endotech's ghgTechAmmEndog is 0, the global value. The other two switches are 1 in both the global
settings and the scenarios run so far.

- **Fix (21 November 2026):** set_mitigation_scope keeps the switches (SupplyModule.par.mitigation_scope) and
  _get_or_build_model sets them on each model it builds (_set_mitigation_scope_of). Test:
  test_capri.py::test_the_runs_endotech_switches_reach_the_models_built_later.
- **Effect** (three-unit Farm-to-Fork probe, DE21, FR52 and NL22, 4 iterations, not converged: an indication only;
  runs/k192_probe.pkl in suitecopy): the options move from their initial shares. DE21 pig fattening's high-efficiency
  spreading 0.151 -> 0.798. The N-surplus dual DE21 7.95 -> 3.84 EUR per kg N, FR52 21.95 -> 14.49, NL22 16.97 -> 9.86
  (the full run's duals against the probe's). The full-EU effect is to be measured in the next Farm-to-Fork run.
- **Measured (21 November 2026):** the full-EU Farm-to-Fork run at 6eff275 with capri_comparison.toml
  (runs/full_f2f_6eff275.pkl, converged in 16 iterations), against the run at bb3b592: covered manure storage 8.6 ->
  30.0% (JRC121368 Table 17: 34), air purification 0 -> 10.0 (10), low-emission spreading 42.2 -> 89.3; EU ammonia
  -19.5 -> -42.6% (JRC121368 -33.0, now beyond it by 9.6 points), manure N2O -28.6 -> -22.3 (-3.2); the N-surplus dual
  6.63 -> 5.48 EUR per kg N at the median over the 214 units with a binding target; beef price +44.5 -> +38.5 (+24.1),
  milk +29.9 -> +26.6 (+1.1), beef animals -23.4 -> -21.1 (-17.7). Mean absolute deviation from JRC121368 (20
  indicators) 7.06 -> 6.45. The ammonia overshoot is open (the options' response under JRC121368's settings).
- **In 9t:** -
- **Status:** fixed 21 November 2026.

<a id="k191"></a>
### K191: The crops' N removal and fixation were CAPRI's reported values, not its simulation data (found 20 November 2026)

The gross N balance's crop terms (e_EXPPRD's removal and e_BIOFIX's fixation, supply/supply_model.gms l. 1417-1461;
the N-surplus row of the Green Deal step, SURTOT_REST_) take CAPRI's DATA(crop, NITF, "Y"), the crop's N per ha, and
p_nitrFact(crop, BioFix). CAPRI's simulation rebuilds that DATA in the simulation year: fert/fertned.gms (run by
capmod/def_fert_and_requirements.gms l. 134) sets it to the year's yield x the output's N content plus its residues'
(for the fodder crops half the residues' N, envind/def_gascoeff.gms Resid), with the floor of 15 kg and the caps
(l. 180-193), and fert/fertpar.gms sets the fixation rates (the member states' grassland rates p_nfixRate_gras, DE 0.08,
ES and FR 0.07, not the RALL 0.05; other arable fodder's mix with the fodder legumes; l. 259, 295-308). The model took
the removal from CAPRI's reported 2030 NITF plus the reported fixation per ha (capri_crop_n_coefs_2030.csv,
environmental/nitrogen.py _capri_crop_n), assuming the reported NITF is the removal net of fixation. For most crops
the two agree within a few per cent, but not for grassland: the reported NITF of the two grasslands carries NUTNED_'s
SQRT(1 +/- 0.2) split (DE21 extensive 118.1, intensive 327.6 kg N/ha, against CAPRI's simulation data 146.5 and 337.0,
which are proportional to the yields), and the report's fixation (fert_dist_results' nutNed_biofix) gives extensive
grassland intensive grassland's value (DE21 19.3 kg N/ha each, against 0.08 x DATA: 11.7 and 27.0). So the intensive
grassland's coefficient in the N-surplus row less the extensive grassland's (residues + fixation - removal) was -79.8
kg N/ha in DE21 against CAPRI's -45.6 (ES41 -15.2 against -7.9, ES42 -18.6 with CAPRI's data). A second, smaller error
in the same scaling: the reported columns included SETA, CAPRI's aggregate "Set aside total" (sets.gms l. 246, 3088),
so the regions' crop land counted the set-aside twice and the removal and residues were scaled up by its share (DE21
1.6%, ES41 6.6%).

Found from the grassland's Green Deal response (K190): CAPRI's unreported terms of its crops (margcr's D_PROV, the
N-surplus row's cost) lie on one line in the crops' surplus coefficients built from CAPRI's simulation data (R² 0.98 to
0.998 in DE21, ES41, ES42 and FR52, slope 5.1-5.75 EUR per kg N in the model's money: CAPRI's surplus dual), and its
grassland lies on the same line (intensive less extensive grassland 264 EUR/ha in DE21 against 262 from the line, 45
against 44 in ES41); with the reported values it did not.

- **Fix (20 November 2026, as CAPRI):** fertned.gms's rebuild and fertpar.gms's fixation rates ported as named functions
  (capri_mod/supply/equations/fertned.py: O_HP, p_residRel, p_cropNeed, DATA_FNUT_yield, p_residRel_LOSF, DATA_FOUT_dep,
  DATA_FOUT_resid, DATA_FOUT_straw; fertpar.py p_nitrFact_BioFix; def_gascoeff.py Resid), computed by
  tools/build/build_capri_crop_n_coefs.py on CAPRI's 2030 simulation data (sim_ini_21730's DATA at "Y") with CAPRI's
  tables read from its GAMS files (fertpar.gms, def_gascoeff.gms, sets.gms): new columns data_nitf, biofix_rate and
  data_mann (a check). _capri_crop_n takes the removal data_nitf and the fixation data_nitf x biofix_rate, the residues
  as before (MANN less deposition, K163); SETA left out. Check: every unit's removal sum(levl x data_nitf) is CAPRI's
  EXPPRD within 0.1% (the scaling to EXPPRD is now 1); the rebuilt MANN is CAPRI's reported MANN within 0.5% in 4,691 of
  5,041 crop rows. The others (corrected 20 November 2026, evening; this entry first named rice and tobacco, from a
  scratch rebuild that treated rice as a non-cereal: with CAPRI's set CERE they agree): fallow in 160 rows, where the
  reported MANN is 1.2 x the deposition (the rule not found in fertned.gms or def_fert_and_requirements.gms), and the
  cereals in 190 rows, within 1-5% (the straw left on the field); the model keeps the reported MANN as the residues'
  base, so neither enters it. Test:
  test_capri.py::test_the_crops_removal_and_fixation_are_capris_simulation_data.
- **Effect** (six-unit Green Deal probe at CAPRI's Green Deal prices, DE21, ES41, ES42, ES51, ES62, FR52, manure trade
  at CAPRI's change, as the probes of claude/n_surplus_dual_diagnosis.md; runs s24_k190_surp30 / s25_k191_surp30): the
  2030 base unchanged (levels identical); the N-surplus dual DE21 7.98 -> 5.49 EUR per kg N, ES41 6.37 -> 5.77, ES42
  6.32 -> 6.13 (CAPRI's, from its crops' line above: 5.75, 5.53, 5.70; before K190, with its double count, 5.09, 5.17,
  5.34); the grassland split DE21 extensive -2.7 -> +24.5%, intensive -23.2 -> -48.5% (CAPRI +31.7, -54.8), ES41 +52.4 ->
  +81.8, -51.5 -> -81.1 (+82.0, -81.2), FR52 +51.4 -> +89.9, -51.6 -> -90.0 (+89.9, -90.0, at CAPRI's bound), ES42 at
  CAPRI's levels; in ES41 every grassland term is now CAPRI's within 1-2 EUR/ha. Mean absolute gap to CAPRI's % changes
  over the six units: crops 17.7 -> 12.1 points (grassland 22.9 -> 1.2, maize 17.0 -> 8.2, other cereals 9.1 -> 1.5,
  other arable fodder 11.7 -> 6.5; further from CAPRI: rapeseed 8.5 -> 11.4, set-aside 5.9 -> 11.3), herds 2.40 -> 1.33
  (DE21 suckler cows -41.4 -> -27.7%, CAPRI -27.9; DE21 heifers -23.9 -> -17.6, -15.7; pigs -11.4 -> -5.5, -6.1).
- **In 9t:** -
- **Status:** fixed 20 November 2026; K190's open question (why CAPRI's intensive grassland falls more) answered by it.
- **Not changed:** the crops' need (NUTNED_) is CAPRI's own reported need per crop (npk_crop_coefs_2030.csv), which
  K190 checked against CAPRI's formula. The P accounts' removal (PRET, phosphorus.py), checked 20 November 2026: it is
  fertned's DATA(PHOF) (the rebuild on the same data within 0.1% in 7,327 of 7,410 crop rows), so no such error there.
  The yield factors of removal, residues and fixation: K189.

<a id="k190"></a>
### K190: The grassland need took CAPRI's split twice (found 20 November 2026)

CAPRI's NUTNED_ need per ha is (DATA(crop, FNUT) x v_cropNutNeedMultFact + v_cropNutNeedAddFact) x DEFR x SQRT(1 +
p_technFact(Yield, A) + 0.2 $ GRAI - 0.2 $ GRAE) x (1 + p_technFact(FNUT, A)) (supply/supply_model.gms l. 1105-1135).
The model's need per ha (npk_crop_coefs_2030.csv, tools/build/build_npk_balance_2030.py) is CAPRI's reported 2030
need per crop, which already carries that formula: in ES41, with CAPRI's 2030 calibration (sim_ini_21730: DATA BAS,
the multipliers 0.954 for P and 0.579 for K, the additive terms 2.217 and 3.905), the grassland's need with the square
root is GRAE P 14.78 and GRAI K 41.31 kg/ha against the data's 14.78 and 41.25 (without it 16.52 and 37.71); over the
245 regions and three nutrients the data's GRAI / GRAE ratio is CAPRI's ratio with the square root (median 0.986;
without it about 0.82 would be expected). K160 (16 November 2026) multiplied the data's need by the square root again,
so the grassland's need was split twice. Found from ES41's base K (the decision plan, 20 November 2026): the model's
grassland took 53.6 kt K2O of manure at the 2030 base against CAPRI's 42.0 (its K need 64.2 kt against CAPRI's 62.4,
the own residues 55.3 kt in both, so the need left for manure and mineral K 8.9 against 7.1 kt); the N allocation was
CAPRI's (grass 8.20 against 8.14 kg N/ha of manure), its mineral N taking up the difference.

- **Effect** (five-unit Green Deal probe with the comparison settings, ES41, ES42, DE21, FR52, IR01; runs
  s21_k190_before / s21_k190_after, 32 and 36 iterations): the 2030 base unchanged (activities within 1e-4 thousand
  ha), the grassland total unchanged; the split between extensive and intensive grassland responds less: GRAI in the
  Green Deal DE21 79.7 -> 110.3 thousand ha (CAPRI 71.6), ES41 193.6 -> 331.3 (203.3), FR52 10.2 -> 32.0 (6.5), IR01
  569.4 -> 534.8 (380.8), ES42 19.4 both (19.4); the herds move too: suckler cows DE21 9.2 -> 7.2 thousand head,
  ES42 59.1 -> 51.6, IR01 289.6 -> 272.9, ES41 297.5 -> 308.9; dairy cows within about 2% (DE21 320.0 -> 313.4,
  CAPRI 324.0). The five units' summed absolute gap to CAPRI's changes (the crops and grassland listed by the probe's
  comparison and the herds CAPRI reports under the same code) 1,097 -> 1,424 thousand ha and head: the double count
  had stood in for something else that makes CAPRI's intensive grassland fall more. K160's evidence (CAPRI's NUTNED_ multipliers
  per kg of NITF 0.76 for GRAE and 0.99 for GRAI in ES41, the model's the same for both) set CAPRI's duals per kg of
  its DATA, without the square root, against the model's per kg of its data, with it.
- **In 9t:** -
- **Status:** fixed 20 November 2026 (fertilisation.py and phosphorus.py take the data's need as it is; fert/npk.py
  grass_need_factor and the parameter GRASS_NEED_YIELD_SHIFT removed). Test:
  test_capri.py::test_the_grassland_need_carries_capris_split (the data carry CAPRI's split, and no factor of the
  model's). Open with it: why CAPRI's intensive grassland falls more in the Green Deal (EU -54.8%). The first lead,
  the grassland's technologies, is ruled out (20 November 2026): CAPRI's grassland has the standard technology only,
  in its 2030 calibration (sim_ini_21730 p_technFact: GRAE and GRAI LEVL of T alone) and in its Green Deal step
  (results/permits v_actLevl: T alone in every region), so the square root has no technology term for grass. The
  second lead, a lower N-surplus dual than CAPRI's, does not hold either: with K190 the dual rose (the probe's N_balance
  duals before / after, EUR per kg N: DE21 4.29 / 7.18, ES41 6.59 / 7.33, ES42 6.90 / 7.64, FR52 4.57 / 5.16, IR01
  2.97 / 3.81), above CAPRI's implied 5.9-6.2 in DE21, ES41 and ES42 (claude/n_surplus_dual_diagnosis.md; the probe
  clears its own five-unit markets, so its prices are not CAPRI's), while intensive grassland still falls less. The
  third lead, the two intensities' coefficients in the N-surplus row, does not hold either (five-unit probe
  s23_grass_dec, 20 November 2026, the grassland's first-order terms written out for DE21 and ES41 against CAPRI's D_*
  terms of dataOut; GRAI less GRAE, Green Deal less the 2030 base, EUR per ha in the model's money): the coefficients'
  difference is close to CAPRI's (DE21 -82.3 kg N/ha against -69.4 to -79.8, ES41 -15.2 against -14.1 to -16.3:
  CAPRI's e_SURTOTHa terms with its data, MANN less the removal net of fixation, p_nitrFact BioFix 0.05 for grass, the
  range from reading dataOut's NITF as gross or as net of fixation). What differs is the row's credit to the
  intensive grassland: DE21 +590 against CAPRI's +268 (CAPRI: its unreported rest, -D_PROV), ES41 +112 against +47,
  while the N need's term costs more in the model (DE21 -693 against -562, ES41 -191 against -149). Net of the two
  the N terms push against GRAI by 103 EUR/ha in DE21 (CAPRI 294) and 79 in ES41 (CAPRI 102); the model's GRAI
  158.5 -> 110.3 thousand ha in DE21 (CAPRI 71.6), 1,080.3 -> 334.9 in ES41 (203.3). CAPRI's grassland rest over its
  coefficients gives 3.4-3.9 EUR per kg N in DE21 and 2.9-3.3 in ES41, the model's dual 7.18 and 7.33, CAPRI's crops
  5.9-6.2 (claude/n_surplus_dual_diagnosis.md): CAPRI's grassland rest may hold another term than the surplus row.
  A difference the other way: CAPRI's grass value (D_O) rises 28-29% in both units, the model's fodder term 1.6% in
  DE21 and 3.5% in ES41, so in CAPRI it favours GRAI more (+58 EUR/ha in DE21, +12 in ES41; the model +4 and +1.5).
  Next: which of CAPRI's rows margcr leaves out for GRAE and GRAI; the grass value's rise.
  Answered the same evening by K191: the grass value's slow rise was the probe's own prices (at CAPRI's prices the
  model's grass value rises 21-26% against CAPRI's 28-29%, and the fodder terms are CAPRI's); CAPRI's dual from its crops
  is 5.1-5.75 EUR/kg (a line through its crops' unreported terms against their surplus coefficients from CAPRI's
  simulation data, R² 0.98-0.998), not the 5.9-6.2 above (step 3's estimate overstated it); and the grassland's
  coefficients in the N-surplus row were not CAPRI's (the removal and fixation from CAPRI's reported values): with
  CAPRI's simulation data CAPRI's grassland lies on its crops' line, and the model's grassland response is CAPRI's within a
  few points (K191).

<a id="k189"></a>
### K189: The equation refactor's findings for the main line (found 19-20 November 2026)

Found by the refactor of the supply side into CAPRI's named functions (branch refactor/supply-equations, blocks N1-N15,
merged into dev on 20 November 2026), which gave each of the 162 equations of CAPRI star 3.0's 2030 Green Deal step a
status (docs/dev/supply_equations_inventory.csv, the evidence in each row's notes; the list in
docs/dev/EQUATION_REFACTOR_HANDOFF.md section 8). The refactor fixed none of them: it kept the results identical.

- **Not in the model** (CAPRI's rows are non-empty in the step, the model has no counterpart): CH4 from rice
  (GWPCH4RIC_; the model has rice, PARI); NOx (NOXMAN_, NOXAPP_, NOXGRA_, NOXTOT_; the loss cascade's NOx shares only
  move the N losses and the mineral N's indirect N2O); the LULUCF block (17 rows: GWPCO2SOI_, GWPCO2BIO_ and their
  lucpos rows, GWPN2OSOI_, GWPLUC_, the burning rows, GWPCO2SEQ_, CARBERO_, LANDSHARE_, bioMassPerHa_, socGrslnd_,
  SOCFactor_) and the histosols' CO2 and CH4 (GWPCO2HIS_, GWPCH4HIS_; histosol.csv carries their factors, no code reads
  them). Without a price on these emissions the step's solution does not depend on them; they are missing from the
  model's emission accounts.
  28 November 2026: the block's inputs (CAPMOD's lulucf_parameter_sup.gdx and _mrk.gdx, environment/lulucf_*_2030.csv) and
  the per-hectare coefficients CAPMOD derives from them (envind/calc_lulucf_carbon.gms:
  capri_mod/environmental/equations/calc_lulucf_carbon.py; tools/check/check_calc_lulucf_carbon.py: the 45 market
  regions' values in sim_ini_21730, every record within 6.4e-16) are in the model; and the rows (capri_mod/supply/
  equations/supply_model/lulucf.py, evaluated per unit by environmental/lulucf.py unit_accounts): at CAPRI's 2030
  reference transitions they give CAPRI's reported CO2HIS, CH4HIS, burning, N2OSOI and CO2SOI (with CAPRI's CO2SEQ) in
  all 26 member states within 1e-12, CO2BIO within 0.94% (CAPRI reports from calc_lulucf_carbon's report call, whose
  cropland and grassland biomass takes other climate weights than the row bioMassPerHa_). Not yet in the run's
  accounts; CO2SEQ (reports/calc_cbalance.gms, supply_model.gms GWPCO2SEQ_) and CARBERO_ not yet. CAPRI's report call
  (calc_lulucf_carbon_report.py, lulucf.py report_call) gives CAPRI's reported CO2BIO, CO2BIOfrom, CO2BIOto, CO2SOI,
  N2OSOI, the burning, CO2HIS, CH4HIS and GLUC at the reference in all 26 member states within 1e-12 (with CAPRI's
  CO2SEQ for CO2SOI and GLUC).
  28 November 2026: CAPRI's carbon balance and its soil carbon sequestration (reports/calc_cbalance.gms, approach B:
  capri_mod/environmental/equations/calc_cbalance.py, the crop residues of envind/cropresidues.gms in
  equations/cropresidues.py, environmental/carbon_balance.py region_balance; the data by tools/build/
  build_carbon_balance.py from sim_ini_21730 and CAPREG's res_17<CC>.gdx). At CAPRI's 2030 reference solution (its
  levels, rations, young animals, manure methane and N, the member states' feed use, straw and manure trade) the
  port gives CAPRI's reported carbon per head of every animal, EXCRET, MTRADE, CH4MAN, CO2MAN, RUNANI, INPGRA,
  INPAPP, CRESID, CO2SEQ per crop, GROF CO2SEQ and CRPCRP's and GRSGRS's CO2SOI in all 250 regional units within
  2.4e-13 (tools/check/check_calc_cbalance.py). In the run's results since 28 November 2026 (block carbon,
  capri_mod/environmental/carbon_report.py; the lulucf block's CO2SEQ, CO2SOI and GLUC with it) at the model's
  solution: the cattle's members (DEP-9) split from the model's five cattle animals by their levels at "Y", each with
  its model animal's ration and manure N per head; the straw per ha the year's at "Y". The winter cover's initial share
  with CAPRI's EFA catch-crop areas (dat/envind/ccEfa.gdx, received 28 November 2026): the winter cover term at CAPRI's
  Green Deal step within 1.1e-6 in all 220 units. The 20-unit Green Deal pair: results
  otherwise unchanged (rtol 0); GROF CO2SEQ's change in the step has CAPRI's sign in 17 of 19 EU units (opposite in
  RO040000 and IR010000), the units' sum +1,800 against CAPRI's +1,596 thousand t CO2 (check only). Two statements look like errors in CAPRI's code, ported
  as written: cropresidues.gms l. 183 adds IPCC's intercept (t DM per ha) to a yield in kg (the above-ground
  residues lack IPCC's intercept, 0 to 2.46 t DM per ha by crop); calc_cbalance.gms l. 75 (and l. 256, 317) weights
  a dry-matter carbon content with the water share, not the dry matter share (CO2SEQ takes the change against
  CAPREG's base, computed with the same statements; the effect of either is not measured).
  29 November 2026: rice CH4 and NOx in the accounts. GWPCH4RIC_ (supply/equations/supply_model/methane.py, with
  MC_GHG_Miti_Factor) at CAPRI's IPCC default of 200 kg CH4 per ha (envind/gases.gms l. 451-453; EF_CH4_RICE), in GCH4
  and GGWP (results item ghg_rice_ch4, CAPRI's ImpactGwp CH4RIC); NOXMAN_, NOXAPP_, NOXGRA_ and NOXTOT_
  (supply_model/air_water.py; environmental/nox.py, the animals' pass through the loss cascade shared with the
  leaching) with the mineral N's as CAPRI's NOXSYN (results items nox_manure, nox_application, nox_grazing,
  nox_mineral, nox_total). Checks against CAPRI's results (capri_mod/tests/test_rice_nox.py): the rice row from CAPRI's
  PARI level gives its GROF CH4RIC in every regional unit with rice of the 2030 reference and the Green Deal step
  within 1e-12 (neither adopts the rice option); the NOx rows from CAPRI's per-head values give its GROF items within
  1e-9. A 2030 run of DK000000 and IT110000 (tools/run/run_f2f.py, Green Deal): the baseline's rice CH4 in
  IT110000 is 366.98 kt CO2-eq, CAPRI's reference PARI (73.395 kha) x 5 t; the baseline's NOx in DK000000 is 5.355,
  1.106, 0.081 and 0.678 kt N (manure, application, grazing, mineral), CAPRI's reference with endogenous technologies
  (refpol_endotech_all_ini, the source of the cascade's per-head losses) 5.375, 1.112, 0.081, and CAPRI's
  greendeal_ref (ghgAbatement off, so other per-head losses) 4.870, 1.071, 0.081, 0.678; at the Green Deal 4.651,
  0.971, 0.073, 0.426 against CAPRI's step 4.365, 0.929, 0.072, 0.470 (the difference not decomposed). The NOx take
  the cascade's losses at the solution's option shares (CAPRI's form with ghgAbatement on); the NH3 accounts take the
  2030 reference's per-head shares with the options applied afterwards (the porting differences below), so the two
  accounts start from different CAPRI runs.
- **Porting differences** (the inventory's notes; K186 for catcMiti_ and winterCover_): catcMiti_ on the base UAA,
  winterCover_'s max() (inert since 2 December 2026 with CAPRI's winter cover shares, supply.winter_cover_share
  "capri": the base point holds the row in every EU unit, the smallest slack 3.6 thousand ha; register DEP-25); the land rows' max(), the land market's regularisation and base-use equalities, e_artoBal's
  total, ARTIF held at its level; e_setaLandscape written at a zero floor, permGrasGreening_'s tolerance and its
  duplicate; the yield factors on removal, residues and fixation, e_GASRUNANI's share without the options, the catch
  crops' BioFix missing in the leaching's input shares; the fixed feeds outside FEED_ELAS, FEDUSE_ without the straw and
  COMF losses, QUADRF_'s coefficient with the feed price and the tax, the fodder balance's base gap, genet_rep missing;
  the animals' revenue, cost and premium per head from regional totals; the manure N2O and NH3 stages on CAPRI's 2017
  and 2030 shares with the options applied afterwards and without the feed options' MANN factors, NH3 only in
  GWPN2OAMM_'s manure term, the residues of GWPN2OCRO_, one liming coefficient, a fixed urea share, NO3 by source, the
  manure CH4 without the covers' effect, the LUC spike priors at the smallest transitions kept gamma.
- **A test-order failure:** test_supply_system_ad.py's assembled-market test fails after test_import_prices_ad.py's 2030
  test in the same process (the full suite runs the files one by one, so it does not show there). Checked 29 November 2026
  at dev fffac3b: the two files in one process, 14 passed; it no longer fails.
- **Comments to correct:** "NNcrp" is said to use nMax_ (supply_module.py, policy_module.py), while CAPRI zeroes
  p_nMaxPerHa in the step (pol_input/greendeal/greendeal_scenarios.gms l. 200-204; policy_module.py's comment corrected
  29 November 2026, supply_module.py no longer has it); compute_ghg's own soil N2O and
  CO2UREA (on the crops' base mineral rates) are replaced in compute_indicators, dead code in the indicators' path.
- **Effect** (sorted 20 November 2026, from the code and the data, no model runs; CAPRI's results used only to
  size the differences):
  - *In the reported accounts only*, not in the regional models, so without an emission price the step's solution
    does not depend on them: the rows not in the model; e_GASRUNANI's share, nminInputSh_ and nmanInputSh_'s BioFix,
    the GWP rows' stages, shares and coefficients, e_FocLUC's priors.
  - *In the regional models, with no effect in the Green Deal step:* the land rows' max() and base gap (the 2030 base
    land, land_market_2030.csv, equals CAPRI's 2030 reference land types in all 250 regions to 0.0 thousand ha, and
    with the land market the rows hold at the base use, i.e. CAPRI's equality; that the model's base crop areas add up
    to them region by region is not checked here); genet_rep's factor in INPANI_ (CAPRI's step has no genet_rep
    option: its v_Miti holds GENET_EFF only, fixed at 0.002 at most); REQSE_'s fixed feeds (the rations hold
    CAPRI's 12 feeds, feed_ration_2017.csv, all of them flexible in feed/ration.py, so the fixed term is empty);
    QUADRF_'s linear coefficient (the same objective terms written in another place: the tradable feed's price, and an
    emission tax that is zero in the step); LandMarket_'s 1e-9 regularisation, permGrasGreening_'s 1e-9 tolerance and
    e_setaLandscape at a zero floor (FALL >= 0 holds anyway).
  - *In the regional models, with an effect:* ARTIF held at its level, and with it e_artoBal over the other five land
    types. CAPRI's land market moves ARTIF (supply/cal_land_nests.gms l. 60, 720-723: FORE, OLND and ARTIF with their
    own constants): in its Green Deal step ARTIF changes by 84 thousand ha summed in absolute value over the model's
    218 EU regions (net -15), against 2,122 thousand ha for the agricultural land (ARAC + GRAS + FRUN, net +2,086); locally
    more: ES12 +8.7 thousand ha (agricultural land +11.9), ES11 +2.7 (+65.1), FR61 +2.4 (+14.6), ES24 +2.1 (+23.8).
    Small for the EU, not negligible in a few Spanish and French units. CAPRI's identity ARTO - INLW = the six land
    types holds in its reference and step (to 0.0), so the model's total of five types with ARTIF fixed is CAPRI's
    row with ARTIF fixed.
  - *The fodder balances:* the model writes them for grass, fodder maize, other arable fodder and root crops; straw
    (FSTR) and milk for feeding (FCOM) have no balance, so FEDUSE_'s losses have no row to enter (CAPRI's straw and
    COMF losses are free between 0 and infinity, supply/prep_sim.gms l. 217-223). Straw: no effect, CAPRI's straw
    losses (dataOut LOSF STRA) are positive in all 250 regions in its 2030 reference (208 Mt in all) and its Green
    Deal step (191 Mt), so its straw balance is slack. Milk for feeding: in CAPRI the calves' use equals the cows'
    output in every region (GROF = FEDM of COMF, 11.0 Mt at the reference, 9.3 Mt in the step; COMF is a non-tradable
    output, FODDO, with SUPBAL_ and losses between 0 and infinity), and the milk has a value, the balance's dual:
    UVAG of COMF 153-169 EUR/t (CAPRI's 2030 money) at the reference in ES41, DE21, FR52 and IR01, 3-5% higher in the
    step, where the calves' milk per head falls with the suckler cows (ES41's female fattening calves, CAFF, 494 -> 425 kg, its
    suckler cows giving 487 kg each). The model writes no such balance: its rations price FCOM (and FSGM) at 0 in
    every region (feed_ration_2017.csv, and the 2030 projection prices only the fodders with a balance,
    projection/prices.py), the calves' milk per head is free within the ration's bounds (feed/ration.py: CALV 10-100%),
    and the cows' COMF output is not an output of theirs. Ported 20 November 2026: COMF and SGMF as non-tradable
    fodder balances in the 2030 runs, the producing animals' output per head on the output side (CAPRI's 2030 DCOW,
    SCOW and SHGM per head), the users read from the base rations, CAPRI's losses (use <= output; an inequality in the
    NLP form), CAPRI's 2030 UVAG as the base dual and the rations' price (tools/build/build_milk_for_feeding_2030.py,
    projection/prices.py, livestock.py _fodder_rows, docs/FODDER_BALANCE.md). At ES41's 2030 base the calves' milk is
    the cows' output (271.56 thousand t, CAPRI's GROF = FEDM) and the dual CAPRI's value (120.4 against 119.8 EUR/t).
    Effect (five-unit Green Deal probe, ES41, ES42, DE21, FR52, IR01; s21_k190_after against s22_comf): the base
    unchanged (0.02 thousand); herds and areas within 0.4 thousand (calves ES41 417.3 -> 416.9 thousand head); the
    young-animal prices of EU_WEST unchanged to the third digit (female calves x1.671 -> x1.669, male x1.832 ->
    x1.831). So not a cause of K48's calves' prices. Usable fodder per ha and the
    base gap: K36 and K46.
  - *The yield factors of removal, residues and fixation (ported 20 November 2026, as CAPRI):* CAPRI moves its crops'
    nutrient data with its yields by rerunning fert/fertned.gms, after the scenario's yield shifts (capmod.gms
    l. 757, 772, 1084) and after each price-driven yield update (supply/endog_yields.gms l. 139, 148, with
    capmod/define_inputs.gms l. 80-92 for O_HP): DATA(crop, NITF | PHOF | POTF) = min(MAXF, max(15, O_HP x need per t +
    STRA x the straw's content)), the straw moved by the scenario's shifts only, and DATA(crop, MANN) = min(deposition
    + DATA(NITF) x residue share, 0.95 DATA(NITF)) + the straw left. That DATA is NUTNED_'s need, e_EXPPRD's removal
    and e_BIOFIX's base; e_CRESID takes the MANN. Only CAPRI's in-solve yield factors (v_yldMit, v_yldPestFac) and its
    technology variants multiply the rows by the factor, and then only on the part of MANN that is not deposition
    (fertned.gms l. 324-335). The model moved removal, residues and fixation by y / y0, the residue pool and the
    permanent crops' own residues of the fertilisation block (fertDistCres_, NUTNED_) not at all, and took the need's
    factor (need_yield_factor) as linear shares of CAPRI's reported need with the floor and caps fixed at the base;
    for N those shares put pulses and most sugar beet at a bound (no response) and fruit, olives and textile crops,
    which are at fertned's floor, as moving (1,616 of 6,849 unit rows differ by more than 0.01 in the main share; the
    cereals' main share 0.86 against 0.82 in soft wheat). Ported: fertned's arguments per region, crop and nutrient from CAPRI's 2030 simulation data
    (capri_crop_fertned_parts_2030.csv, tools/build/build_capri_crop_n_coefs.py; the rebuild reproduces data_nitf and
    data_mann to 1e-13, and PRET within 0.1% in 7,327 of 7,410 rows), fertned_at_yields and O_HP_yieldGrowth
    (capri_mod/supply/equations/fertned.py), need_yield_factor and fout_yield_change (capri_mod/fert/npk.py) on them;
    the accounts and the N-surplus row (environmental/nitrogen.py _crop_n_at_yields: removal and fixation by the need's
    factor, the residues by fertned's MANN), the P accounts (phosphorus.py, p_balance.nutned_mineral), the
    fertilisation block's pool and own residues (fertilisation.py); the mix columns' N terms with CAPRI's variant
    factors on top at the current yields (techn_mix.py _mix_n_terms: removal, residues, fixation x (1 +- 0.2), the
    need x NUTNED_'s SQRT(1 + y)(1 + y) over its mean, 1 +- need_diff / 2, instead of the balance at y (1 +- 0.2));
    and mann_diff of techn_mix_2030.csv as fertned sets p_technFact(MANN, A) (p_technFact_MANN: 0.4 x (MANN -
    deposition) / MANN, cereals about 0.25; it was sim_ini's 0.4, the factor before fertned runs, K181's port). The
    need multiplier is still calibrated on the base coefficients. The two items left on 20 November 2026, closed on
    23 November 2026: (1) CAPRI's price-driven O_HP is the base period's O_HP x the yield growth (define_inputs.gms
    l. 80-92): no change, as in sim_ini_21730's DATA at "BAS" O_HP equals the main output's yield exactly in all
    7,312 region x crop rows of the fertned parts with a base level (the "within 0.3%" written here before was over
    every activity, the rows off 1 being animals'); the other 128 rows, NECR without a base level, have no
    price-driven yield in CAPRI (supply/yield_elas.gms l. 30-37) nor in the model, so O_HP = y is CAPRI's;
    (2) the residues' variant factor at the moved MANN (ported): fertned.gms runs l. 324-335 in the simulation year
    after each yield change, so p_technFact(MANN, A) = tf (M - d) / M at the crop's new DATA(MANN); the mix columns'
    residue coefficients in the pool and in the permanent crops' own residues took the base mann_diff at every yield
    and now take the statement at the solve's MANN (fertilisation.py FertilisationBlock._mix_res_diff with
    npk.fout_at_yields; the table's mann_diff at the base yields, 5,228 rows within 5e-16; P2O5 and K2O keep the
    yield factor). Test: test_techn_mix.py::test_the_residues_n_factor_is_fertneds_at_the_moved_mann. Effect (the
    six-unit Green Deal probe at CAPRI's prices, ES62, CY, PL52, DE21, FR52, ES41, 12 iterations; p_dep14_after against
    p_k189): the base unchanged (2e-8); every activity total within 0.03 points, the N-surplus duals within 0.03%: in the
    Green Deal step the yields move by the price-driven updates, which leave the straw, so MANN hardly moves. Removed with it: npk_crop_coefs_2030.csv's main_share and straw_share, and the three converted CAPRI
    statements only they used (gascoeff.gms's straw content, fertpar.gms's MAXF and doubleMaxf; convert_sources.py).
    Tests: test_need_yield.py, test_capri.py::test_the_crops_n_terms_move_with_the_yields_as_capris_data,
    test_techn_mix.py.
    Effect (six units at CAPRI's Green Deal prices, the comparison of claude/n_surplus_dual_diagnosis.md; runs
    s26_k191_crops / s28_k189_yield): the 2030 base unchanged (0.004 thousand at most); the N-surplus dual DE21 5.49 ->
    5.32 EUR per kg N, ES41 5.77 -> 5.69, ES42 6.13 -> 6.08, FR52 5.81 -> 5.41 (CAPRI's 5.75, 5.53, 5.70, 5.12), ES51
    4.71 -> 4.68, ES62 11.69 -> 11.76; the crops' mean gap to CAPRI 12.06 -> 11.79 points (maize 8.2 -> 3.3, rye 15.8
    -> 14.4; further: durum wheat 10.9 -> 13.7, other cereals 1.5 -> 4.5, FR52's grassland off CAPRI's bound, +84.0 /
    -84.2% against +89.9 / -90.0); the technology shift's share of CAPRI's 0.72 -> 0.79 (mean gap 1.85 -> 1.46 points,
    three units); herds 1.38 -> 1.44 points (FR52's herds fall less with its lower dual).
  - *The animals' revenue, cost and premium per head (measured 20 November 2026, not changed):* where a model animal
    holds several of CAPRI's activities (DCOW: DCOL, DCOH; BULL: BULL, BULH; HFRS: HEIL, HEIH, HEIR; CALV: CAMF, CAMR,
    CAFF, CAFR) its revenue, cost and premium per head are the members' totals over its heads, and the split columns
    (livestock.py _cattle_columns, the dairy column) carry the members' differences in manure, feed, beef and milk
    revenue and the young animals bought and sold, on linear terms calibrated to the base duals; they do not carry the
    members' differences in the other changes per head. CAPRI's Green Deal step against its 2030 reference (dataOut
    per head, DE21, ES41, ES42, FR52; 24 member pairs): the premiums per head change alike in every pair (difference at
    most 0.04 EUR); the other inputs (INPO) by one factor per region for all members (DE21 x1.234, ES x1.202, FR52
    x1.174), so a pair differs by its base cost difference times the change, -4.1 to +1.7 EUR per head; the other
    costs in RESTI by member-specific factors (DE21 x1.06-1.20), -6.3 to +2.7 EUR per head; the mitigation options'
    costs (mitiCost) are the options' own (the model's option columns). Against the pairs' difference in output value
    per head (TOOU, -248 to +220 EUR) that is 1% at the median, 12% at most. **Ported 21 November 2026 (the project
    lead's decision, as CAPRI):** a closer look at CAPRI's items shows one mechanism only: RESTI's change is
    mitiCost plus Other_in_RESTI, and Other_in_RESTI's (= NonSpec_cost's) change is the INPO quantity's change times
    INPO's unit value (DE21: 8.05 and 6.30 x 1.724 = 13.88 and 10.86 EUR for DCOH and DCOL; the bulls and heifers
    alike), every member's INPO changing by the region's one percentage (DE21 +23.4%); the "member-specific factors"
    above were RESTI's composition. So the missing piece is the members' INPO difference: dairy_intensity.csv and
    cattle_intensity.csv carry dinpo_rel (and dinpo_rel_2030), the members' INPO per head (per stall for the cattle
    splits) low - high over the animal's average, from res_17 and CAPRI's 2030 reference (DE21 dairy -0.2437 =
    (26.90 - 34.36) / 30.63), and each split column's linear term carries the animal's INPO cost change per head
    (policy.py, ev.greendeal_animal_inpo) times it (livestock.py _split_inpo_change). Nothing changes outside the
    Green Deal's input change. Test: test_split_inpo.py. Measured only together with the other changes of the day, in
    the Green Deal standing check at b30fa20 (herds within 0.3 points of the run at bb3b592; CHANGELOG).
- **In 9t:** -
- **ARTIF ported (20 November 2026):** ARTIF is a column of the land market (capri_data/codes/model_land_types.csv),
  with CAPRI's bounds of foreOlndArtif and, under the landscape floor, its 0.997 floor (supply/prep_sim_luc.gms
  l. 586-612; land.py _land_type_bounds, parameter LUC_ARTIF_FLOOR), e_artoBal over the six land types, and the LUC
  accounts' artificial class (e_landTypes_to_LUclass). Five-unit Green Deal probe with the comparison settings
  (ES11, ES12, ES24, ES41, FR61; runs s20_artif_before / s20_artif_after, 46 and 45 iterations): the 2030 base
  unchanged (activities within 0.001 thousand ha); ARTIF +2.90 thousand ha in ES11 (CAPRI +2.69), +1.96 in ES24
  (+2.11), +2.13 in ES41 (+1.73), +2.48 in FR61 (+2.41); the land types' changes closer to CAPRI's (sum of the
  absolute gaps over the five units 148 -> 99 thousand ha: forest in ES41 and FR61 now at CAPRI's change, other land
  in ES11), the activities hardly (730 -> 726). ES12 is not closed: its land hardly moves in the model (arable
  +0.05 thousand ha, CAPRI +8.2; ARTIF +0.04, CAPRI +8.7), a gap of its own, not traced.
- **Checked item by item, 3 December 2026** (the project lead, 18:29: "fix ... The rest of K189"; the knowledge base's
  plans/k189/K189_AUDIT_2026-12-03.md): of the porting differences above, done since: catcMiti_ (K186), ARTIF, the
  yield factors, the milk for feeding, the straw (K211), the animals' INPO, the urea substitution in the accounts
  (K93), the manure stages in CAPRI's loss cascade at the solution (environment.manure_n_form "cascade", the default
  since 30 November 2026), NH3 + NOx in the GWP rows' GWPN2OAMM_, the LUC spike priors; equivalent: the liming
  coefficient (CAPRI's EMISCALC(CO2LIM) is the region's UAAR value for every crop in its Green Deal step: DE210000
  116.749 kg per ha for all 33 activities); no effect: winterCover_'s max(), the land rows' max() and regularisation,
  e_setaLandscape's floor, permGrasGreening_'s tolerance, the fixed feeds, QUADRF_'s coefficient, genet_rep, and the
  covers' and low-emission housing's manure CH4 while the ammonia options are at their base shares (DEP-15; their
  factor 1.0000 for every cattle activity in CAPRI's ini run). Fixed 3 December 2026: (1) GWPN2OCRO_'s residue use:
  CAPRI's (1 - N2OREGIO(CRBU) - CRFU - CRFE) per member state (supply_model/n2o.py N2OREGIO_factor;
  tools/build/build_crop_residue_use_2030.py from the raw set's sim_ini_21730 N2OREGIO): the accounts' residue N2O at
  CAPRI's 2030 reference was CAPRI's reported N2OCRO in IR020000, FR630000, DK000000, DE210000 and 11% above it in
  ES130000, IT330000, EL420000 (CAPRI's CRBU 0.10; AT 0.0074); the factor gives CAPRI's value (ES130000 0.2304 x 0.9 =
  0.2074 against 0.207 kt N2O; arithmetic on the base accounts, not a new run);
  (2) the catch crops' BioFix in the N input shares' denominator (nminInputSh_, nmanInputSh_ l. 1815-1817,
  1847-1849), in the accounts' leaching and the GWP rows; (3) compute_ghg's own soil N2O and urea CO2, which
  compute_indicators replaced, removed (no result changes); (4) the liming CO2 of the idled histosols (CAPRI's
  GWPCO2LIM_ sums every MCACT with a level, IHISCR and IHISGR among them, at the region's per-ha value: the accounts
  summed the crops only, the idled area left out; test_idled_histosols_keep_their_deposition); (5) e_GASRUNANI's
  starting point in a scenario (item 7 of the audit): the manure pool (the accounts' n_manure_applied and the regional
  models' ManureNPK_ through the unit balances) started from CAPRI's 2030 reference losses ((GASANI + RUNANI) / MANN,
  manure_housing_losses_2030.csv) plus the cascade's change from CAPRI's initial shares to the solution (the N kept).
  CAPRI's reference has ghgAbatement off (its losses envind/ammo.gms's p_emiLoss), its scenario runs have it on and
  report the cascade's v_emiLoss.l (reports/calc_nbalance.gms l. 69-71), so the step's level includes the cascade's
  own level at the initial shares, which the model left out. CAPRI's runs (dataOut, all countries, EU and others, kt N lost before
  application / share of the excreted N): the reference 3,764 / 0.3138, its endogenous-technology ini run (the
  reference policy, the technologies at their initial shares; excreted N within 0.03% of the reference's) 3,820 /
  0.3184, the Green Deal step 3,513 / 0.3211 (the Netherlands 0.2413, 0.2818, 0.2662; Germany 0.3040, 0.3090,
  0.3218; France 0.3293, 0.3325, 0.3412): about three fifths of the step's change in the share is this level. Fixed:
  in a scenario the pool starts from the cascade at CAPRI's initial shares (environmental/ghg.py
  _manure_loss_shares_ini; within 0.0015 of CAPRI's ini run for the dairy cows, pigs and poultry of DE110000,
  NL220000, PL220000; the reference's up to 0.024 away), the baseline from the reference's
  (environment.manure_loss_base "capri"; "reference" the form until now); the need factor (CAPRI's
  v_cropNutNeedMultFact) and the mineral N caps' base allocation stay at the reference's losses (at_reference).
  Measured (five units at CAPRI's Green Deal prices, tools/check/check_supply_gd.py, NL220000, DE210000, FR520000,
  PL510000, ES120000; "capri" 27 iterations, "reference" 26; the baselines equal): mineral N's change -41.10 / -40.78%
  (NL22; CAPRI's MINFER -38.1%), -45.62 / -46.16% (DE21; -34.9%), -14.56 / -15.23% (FR52; -11.2%), -32.33 / -32.27%
  (PL51; -28.8%), -59.90 / -59.98% (ES12; -97.7%); the activities' mean gap to CAPRI's % changes 2.879 / 2.811
  (NL22), 3.470 / 3.299 (DE21), 2.141 / 2.052 (FR52), 1.692 / 1.677 (PL51), 10.901 / 10.949 points (ES12): mineral N
  closer in two units, the activities 0.02-0.17 points farther in four. Kept as CAPRI's form.
  (6) The same for the accounts' manure gases (the project lead, 3 December 2026, 20:14: "(b) as capri"): with
  manure_n_form "cascade" the baseline's manure N2O, NH3, NOx and runoff came from the cascade at CAPRI's initial
  shares (CAPRI's endogenous-technology ini run: DK's N2OMAN 1.95 x the reference's, DE11 1.13, NL22 1.19), so the
  reported baseline-to-scenario change left out the level CAPRI's reported change holds. Now the accounts' baseline
  takes CAPRI's 2030 reference's per-head losses by gas and stage (manure_gas_shares_ref_2030.csv, tools/build/
  build_manure_gas_shares_ref_2030.py from the raw set's dataOut; gas_tot + run_tot = manure_housing_losses_2030.csv's
  share within 3e-15 in all 2,746 rows), a scenario the cascade (nox.py _cascade_animals, ghg.py
  _gases_at_reference); the supply side's module keeps the cascade (it prices nothing at the baseline). Reporting only:
  no solution changes. Tests: test_manure_loss_base.py (7). Not yet measured in a run. Checked and in place: the low-N feed's factor on MANN
  in the accounts (its per-head effect is in the genetics table, lownfeed_effects.csv; the accounts' manure-equivalent
  heads take genetics_shift x d_mann_rel, which the column's tie to the members makes the members' effect,
  supply/supplement_members.py w_m = d_m mrel_m / d_a); GWPN2OAMM_'s NOx in the accounts (the cascade form: NH3 and
  NOx of every stage, as CAPRI's report's N2OAMM, envind/gases.gms l. 640-643). NO3 by source (item 20): the
  accounts' runoff to the crops is CAPRI's report's (the surface runoff, envind/gases.gms l. 696-707, now its own
  function environmental/equations/gases.py EMISCALC_N2OLEA_run; the housing runoff the animals', l. 751-752, in the
  manure N2O), but the function carrying it was named NO3RUN_, whose CAPRI row takes the whole runoff (RunTot,
  supply_model.gms l. 3600-3609): NO3RUN_ is now CAPRI's row, and the accounts report CAPRI's v_NO3Emis as n_no3_run
  (the housing runoff included) and n_no3_lea (the leaching by source); no change to any N2O item (test_no3_rows.py).
  The fodder balance's base gap: in the 2030 baseline (five units, a probe of
  livestock.py _fodder_rows, scratchpad k189/fodder) the rows' constant, use at the base rations x the base herds less
  the output at the base levels, is within 1e-4 of the output in every build after the first for IR010000, DE210000,
  IT330000, ES410000 (grass, fodder maize, other arable fodder, root crops; ES410000's root crops -2.5%), as CAPRI's
  SUPBAL_ at its baseline; each region's first build, before the rations are set to their 2030 base, carries the
  projection's gap (up to 29%); FI1A0000 the same (its first build grass -15.8%, other fodder +2.0%, the later
  builds within 1e-6 of the output; a second probe logging per process);
  ES12's land: at CAPRI's Green Deal prices (the run above)
  ES120000's land moves as CAPRI's in sign, about two thirds of its size (arable +5.56 thousand ha against CAPRI's
  +8.24, ARTIF +5.48 against +8.71, permanent crops +2.00 against +3.68, other land -7.32 against -14.91, forest at
  its -1% bound as CAPRI's); the 20 November five-unit run's near-zero response was at the subset's own prices.
  Tests: test_crop_residue_use.py, test_n_input_shares.py.
- **Status:** open (registered 20 November 2026; sorted, ARTIF, the milk for feeding and the yield factors ported 20
  November 2026, the animals' per-head terms ported 21 November 2026, above). The rows not in the model, done: the
  LULUCF block, the histosols' CO2 and CH4 and CO2SEQ (28 November 2026), the land-use change estimation in the
  regional NLP under a GLUC price (29 November 2026, K223); rice CH4 and NOx in the accounts (29 November 2026):
  GWPCH4RIC_ at CAPRI's IPCC default (200 kg CH4 per ha, envind/gases.gms l. 453; the parameter EF_CH4_RICE) with the
  rice option's factor (MC_GHG_Miti_Factor; COMB2_RICE is not a column, so 1, as CAPRI's reference and Green Deal step
  have it in every unit) in GCH4, GGWP and so the emission tax's coefficient of PARI; NOXMAN_, NOXAPP_, NOXGRA_ on the
  loss cascade's NOx shares at the solution's option shares (environmental/nox.py compute_nox, the cascade's pass
  shared with the leaching), the mineral N's at GASTOTNETF_'s NOx share with the inhibitor's NOXSYN effect, NOXTOT_
  their sum (results items nox_manure, nox_application, nox_grazing, nox_mineral, nox_total, kt N). Tests:
  capri_mod/tests/test_rice_nox.py (CAPRI's GROF CH4RIC in every unit of both runs within 1e-12; the NOx rows' sums
  against CAPRI's per-head items in three units within 1e-9). CARBERO_ is not ported: no CAPRI star 3.0 run uses it.
  **Closed 3 December 2026:** every porting difference of the list checked item by item (the knowledge base's
  plans/k189/K189_AUDIT_2026-12-03.md): done, equivalent or without effect in the model's runs (above); to watch on
  the next full-EU run (cloud job i, ckpt13): the manure N pool's and the baseline gases' change (items 7, 15),
  ES120000's land at the full EU's prices (item 24).

<a id="k188"></a>
### K188: The catch crops in CAPRI's reference form at the calibration point (found 20 November 2026)

Found from Alentejo's fallow in the Bonn comparison run (the breakdowns of runs/full_gd_bonn_dec.pkl against CAPRI's
dataOut D_* terms). CAPRI's 2030 reference holds PT18's fallow and set-aside with the ecological set-aside rule
(D_ecoSetAside FALL and VSET +156.4 EUR/ha, PULS +106.9, the cereals -8.7: the rule's dual 165 EUR/ha). The dual is
the catch crops': CATC 29.6 thousand ha at its input cost 49.53 EUR/ha (TOIN; D_OBJC -49.53) = 0.3 x 165, and the same
identity, D_OBJC = -D_ecoSetAside for CATC, holds in each of the 82 EU units with catch crops in CAPRI's reference (to
1.5e-7). CAPRI's reference runs without mitigation options: %ghgAbatement% is off by default
(capmod/set_global_variables.gms l. 215) and set on only by the endogenous- and exogenous-technology policy files
(pol_input/greendeal/refpol_endotech_all_sup.gms l. 36, pol_input/ecampa/carbtax50_endotech_set12.gms l. 66,
pol_input/cap_after_2023/refpol_*.gms); its reference results report no WinterCov entry for CATC. So CATC is an
activity at its input cost, sized by the calibration to fill the rule (supply/prep_cal.gms l. 68-99), and its BioFix N
is not in the residue pool:

```gams
$iftheni.covC1 %ghgAbatement%==on                                    (supply/supply_model.gms l. 1073-1079, fertDistCres_)
         + [(p_ghgMiti(RUNR,"CATC","WinterCov","othImpact","BioFix") * v_actLevl(RUNR,"CATC","T") * 1000) $ sameas(FNUT,"NITF")]
$endif.covC1
```

The model calibrated and ran its baseline with the catch crops as the winter cover option at CAPRI's cost curve, whose
marginal cost at the initial share is zero (PT18: 38.78 - 40.85 + 146.8 x 0.01411), with their BioFix N in the residue
pool: the calibration's fit left the rule's multiplier at zero (no ecoSetAside term in the breakdowns of ES41, ES42 and
PT18, base or Green Deal). Fallow and set-aside thus had no support from the rule in their calibrated terms, and none
to lose when the Green Deal's catch crops make the rule slack (CAPRI's PT18 catch crops 29.6 -> 239.6 thousand ha): in
the Bonn run PT18's FALL + VSET went 20.7 -> 46.0 thousand ha, CAPRI's 20.7 -> 14.9 plus 5.8 of idled histosols, at its
landscape floor (Portugal has no landscape target, so the floor is the base SETF, pol_input/greendeal/landscape.gms).

- **Effect:** in the Bonn run, FALL + VSET in the 65 units where CAPRI's rule binds at its reference +2,493 thousand ha
  against CAPRI's +2,365 (the other 156 units +4,541 against +4,543); the largest gaps PT18 +31, IT32 +21, PL61 +20,
  PL51 +10. Measured at CAPRI's Green Deal prices on five units (scratchpad fixed_price_probe_yupd2.py with
  capri_comparison.toml; runs s16_k188opt, the former form, against s18_k188), thousand ha in the Green Deal (CAPRI):
  PT18 fallow 18.2 -> 3.1 (3.3), set-aside 20.6 -> 11.7 (11.6), other arable fodder 176.1 -> 192.0 (200.1); IT32
  set-aside 62.9 -> 36.8 (34.5), fallow 6.5 -> 3.7 (3.6); PL61 fallow 60.1 -> 40.8 (40.1), pulses 27.3 -> 22.2 (20.2);
  PL51 fallow 60.2 -> 51.4 (50.5); DE21 (no catch crops) unchanged. The sum of the absolute area-change gaps over the
  five units 528 -> 399 thousand ha. The full-EU Green Deal run with capri_comparison.toml (20 November 2026,
  runs/full_gd_k188_cmp.pkl at 5f51c71, 27 iterations, no non-optimal regional solve kept; against full_gd_bonn_cmp,
  the same settings before K188): FALL + VSET in the 65 units where CAPRI's rule binds +2,493 -> +2,356 thousand ha
  (CAPRI +2,365), in the other 156 +4,541 -> +4,547 (+4,543); PT18 fallow 22.6 -> 3.0 (3.3), set-aside 23.4 -> 11.8
  (11.6); IT32 set-aside 53.9 -> 35.3 (34.5); PL61 fallow 60.3 -> 41.5 (40.1); PL51 60.3 -> 51.6 (50.5); PL41 98.9 ->
  69.9 (70.6). EU (% change, CAPRI): fallow +93.1 -> +91.3 (+90.9), set-aside +79.9 -> +78.5 (+79.5), pulses +0.8 ->
  -0.9 (-0.8), oats -1.2 -> -0.7 (-0.9), rye -9.9 -> -9.1 (-11.9), other cereals -6.6 -> -6.0 (-7.3); activities'
  mean gap 1.1 -> 1.0 points (same sign 89 -> 91%); member states' median gaps 1.47 -> 1.33 on average (Portugal
  2.9 -> 2.0, Poland 1.9 -> 1.4, France 1.6 -> 1.2, the Netherlands 1.8 -> 1.2; Germany 1.1 -> 1.2, Spain 1.4 -> 1.5);
  producer prices' mean gap 1.2 -> 1.3 (median ratio 0.89 -> 0.87: the cereals' price changes 0.1-0.3 points lower,
  pulses -0.1 -> +0.7, CAPRI +2.1).
- **In 9t:** -
- **Status:** fixed 20 November 2026 (`supply.reference_winter_cover = "capri"`; "option" the former form). In the
  calibration and in every run without an emission tax the catch crops are the CATC activity at its input cost,
  without their BioFix N in the residue pool, the loss cascade at the base share (supply/abatement.py `_wc_reference`,
  supply/nlp.py, supply/capri_regional_nlp.py). Where the base's catch crops fill the rule (the requirement above the
  other EFA activities, supply/policy.py `catc_fill`) the rule is held at the base's own value, so its multiplier at
  the base is the input cost over 0.3 (PT18, IT32, PL61: the reference form needs no calibration term); where the other
  activities meet it (a base other than CAPRI's 2030, e.g. 2017's PT18) the catch crops are held at the base share, as
  CAPRI's calibration would leave CATC at zero. The Green Deal group keeps K170's form (CATC at its input cost with its
  BioFix N), now with the reference form's calibration term. With an emission tax (CAPRI's carbon-tax file:
  ghgAbatement on, no FixMiti) the option is chosen with its cost curve and its BioFix N, its linear term from the same
  base (the residual before the share's bound, plus the BioFix N's term in the residue pool's row). Test:
  test_capri.py::test_catch_crops_take_capris_reference_form

<a id="k187"></a>
### K187: The greening rows ecoSetAside_ and cropDivGreening_ against CAPRI's envConst switch (found 19 November 2026; corrected 20 November 2026)

Found by the equation refactor's classification (branch refactor/supply-equations, block N7), which read CAPRI's July
2026 release (a copy whose supply_model.gms has 5,631 lines). There CAPRI's supply model lists the two rows only with
%envConst% on:

```gams
$ifi %envConst%==on  ecoSetAside_            (July 2026 release: supply/supply_model_e_list_linear.gms l. 235-236)
$ifi %envConst%==on  cropDivGreening_
```

and the Green Deal reference policy pol_input/greendeal/refpol_endotech_all_sup.gms (refScenMain of
greendeal_scenarios.gms l. 58) has an active `$exit` at l. 398, before its `$setglobal envConst on` at l. 408, so read
alone that code solves CAPRI's 2030 Green Deal reference and step without both rows.

CAPRI's runs carry both rows' marginals, written by the reports from the solved
equations (reports/margcr.gms l. 321-326: D_cropDivGreening = cropDivGreening_.M; reports/greening.gms: ecoSetAside_.M):
in the Green Deal step D_cropDivGreening is non-zero in 5,114 entries, D_ecoSetAside in 354 (D_permGrasGreening 1,530);
in the reference 2,738 and 3,705. In ES41 the Green Deal step's values are barley -8.9, soft wheat -16.1, oats +14.8,
rye +21.6 EUR/ha, zero in the reference: the row slack at the base and binding in the scenario, as in the model. The
values differ between the runs, so they come from each run's own solves.

Corrected 20 November 2026: the runs were made with CAPRI star 3.0 (the copy allgms/gams, gams.zip of
17 June 2026; the project lead's installation archive gams__3_.zip differs from it only by the CONOPT -> IPOPT edits,
claude/capri_release_comparison.md), and star 3.0 lists both rows without a condition:

```gams
                 winterCover_                (star 3.0: supply/supply_model_e_list_linear.gms l. 230-232)
                 ecoSetAside_
                 cropDivGreening_
```

So both rows are in star 3.0's reference and Green Deal step whatever envConst is, and the marginals in the results
follow. envConst itself is not set in the step: star 3.0's capmod/set_global_variables.gms has no default for it (the
July release's sets it off at l. 244) and the `$exit` keeps the policy file from setting it, so `$ifi %envConst%==on`
is false and the eight rows star 3.0 lists under it (NH3Target_, IED_AmmRest_, ND_buffRest_, GAEC_coverCrops_,
ND_ManStor_, ND_AmmAppLE_, ND_AmmAppHE_, ND_ManCov_; l. 185-192) are not in the step. The first reading of 19 November
("every copy at hand has it") held for the `$exit`, not for the rows' condition, which only the newer copies have.

- **Effect:** measured as a switch (supply.env_const false: without both rows; five units at CAPRI's Green Deal prices,
  runs s11_k185_surp30 against s14_k187_surp30): the rows slack at the 2030 base; without them the model specialises
  (ES41 barley +111 -> +326 thousand ha, CAPRI +61; oats +52 -> -34, +40; rye +57 -> -18, +8; DE80 soft wheat -3 -> +29,
  -3), the five units' absolute area gap to CAPRI 786 -> 1,133 thousand ha. Consistent with the rows being active in
  CAPRI's runs.
- **In 9t:** -
- **Status:** closed 19 November 2026: not a gap. supply.env_const (capri_mod/settings/defaults.toml) true, as CAPRI
  star 3.0 (the setting's name comes from the release's condition); false leaves both rows out (supply/policy.py
  `_cap_rules_spec`). The question of 19 November, how envConst came to be on in CAPRI's runs, is void since the
  correction: star 3.0 does not tie the two rows to envConst. Test: test_greening_rows_follow_capris_envconst

<a id="k186"></a>
### K186: The winter cover option scales with the base crop area, CAPRI's with the current land (found 19 November 2026)

Found by the equation refactor's block N5 (branch refactor/supply-equations). CAPRI ties the catch crops to the
winter cover option's share with the current land and charges the option per ha of the current land:

```gams
    catcMiti_(runr) ..                                              (supply/supply_model.gms l. 2005-2010)
      v_actlevl(runr,"CATC","T") =e= v_miti(runr,"CATC","winterCov","co2seq")* sum(landTypesNoSlak, v_actLevl(RUNR,landTypesNoSlak,"T"));
    GHG_Mit_Cost_ ... (costParLin x v_Miti + .5 costParSqr x sqr(v_Miti)) x ( ... + v_actLevl(RUNR,"uaaEqu","T") $ sameas(PACT,"CATC") ... )
                                                                    (l. 4984-5116; uaaEqu = sum(landTypesNoSlak), e_UaaNoSlak l. 2412-2415)
```

The model writes the option as a share m of the region's base crop area (supply/abatement.py `_catc_spec`, uaa): the
catch crops m x uaa, the cost uaa x (k1 + lin + dl) m + 1/2 sqr uaa m^2, the ecological set-aside's catch-crop term and
the catch crops' BioFix N all on the fixed area (capri_regional_nlp.py `_abatement_block`). winterCover_ uses
DATA(UAAR) in both. The model's winter-cover row also has a right-hand side of at least the base point's (max(UAAR +
fallow floor, base cover + m0 x UAAR); REGISTERED in `_catc_spec`), which CAPRI's has not.

- **Effect:** none in CAPRI's 2030 Green Deal step: its Green Deal group fixes the winter cover share at 1e-6
  (pol_input/greendeal/greendeal_scenarios.gms l. 89-104, FixMiti; supply/set_miti_bounds.gms l. 556-566) while its
  CATC is a level of its own (DE21 75.8 thousand ha, the share 1e-6 in dataOut), so there CATC is a free activity
  bounded by winterCover_ and e_minCoverCrops, as the model's fixed-share form (K170). The difference acts only where
  the option is a choice (runs without the Green Deal group, with the land market moving the land); not measured yet.
  Since K188 (20 November 2026) the option is a choice only in runs with an emission tax.
- **In 9t:** -
- **Fix (21 November 2026, as CAPRI):** with the option a choice (the emission tax runs) the NLP's catch crop area is
  catcMiti_'s, the share times the current land, and GHG_Mit_Cost_ charges the option on that land; the land is the
  fertilisation block's land columns (the land market's ARAC, GRAS and FRUN; the crops without a land market), written
  U + (L - L0) with L0 their base sum, so that the base is the calibration's. U and L0 agree: DE21 within 7.4e-5 of U,
  FR52 and PT18 within 2e-15. winterCover_, the ecoSetAside_ term and the BioFix N in fertDistCres_ take that area
  (fertDistCres_catcBioFix now on the CATC level). With the share held (the Green Deal group's FixMiti, CAPRI's
  reference form) nothing changes: CATC is CAPRI's free activity, m its level over U. The land columns' first-order
  conditions at the base gain -0.5 pmpParSqr m0^2 per ha (the share times the option's average less its marginal
  cost at the calibrated share: at most 1.97 EUR per ha, BL31, median 0, from winter_cover_option.csv), not calibrated
  away: the calibration point is the reference form (K188), and whether CAPRI's emission tax runs start from a
  calibration with the options is not checked. capri_regional_nlp.py _abatement_block, catc_area; nlp.py's cover
  result; premiums.py, mitigation.py, nutrients.py. Test: the carbon tax run of
  test_capri.py::test_manure_market_and_ammonia_options_in_every_eu_solve (the catch crops are the share times U plus
  the land market's change).
- **Measured** (three units at CAPRI's carbon tax of 50 EUR per t CO2-eq, DE21, FR52, PT18, 4 iterations): the base
  identical; the catch crops 57.910 -> 57.888 thousand ha, activities within 0.006 thousand (FR52's set-aside), the
  land types within 0.004 thousand ha: the land market hardly moves under the tax.
- **Status:** fixed 21 November 2026. The regions where the winter-cover row's max() guard binds are not counted yet.

<a id="k184"></a>
### K184: The idled histosols lost their deposition from the residue pool and the N surplus (found 19 November 2026)

CAPRI's idled histosols, iHisCr and iHisGr, are crop activities of MCACT (sets.gms l. 2175-2177, 2234-2238) in a crop
group of their own without fertiliser use, idlHis (supply/define_ngrp_sets.gms l. 93-94). Their DATA(MANN), the N
from residues and deposition per ha, is the region's deposition p_nitrBalance(AtmDep): in CAPRI's Green Deal run within
0.15 kg N/ha of ATMOSD / UAAR in all 143 units with idled histosols (DE21 12.52 kg/ha). So an idled hectare keeps its
deposition in the residue pool distributed over the crop groups (fertDistCres_, supply_model.gms l. 1041-1080: CAPRI's
DE21 pool without the catch crops, 27.74 kt, is the sum of level x MANN over the annual crops including idlHis' 0.54
kt) and in the N surplus (e_SURTOTHa: e_ATMOSD sums the deposition over MCACT, l. 1381-1389; e_CRESID makes residues
plus deposition the sum of level x MANN, l. 1393-1414): CAPRI's DE21 ATMOSD rises with its UAAR under the Green Deal,
+0.22 kt. The model's histosol columns (supply.abatement._histosol_columns) took the land from the crops without
either term, so the idled area lost its deposition: DE21 -0.30 kt.

- **Effect:** the idled area's deposition is kept; on the surplus it nearly offsets (the pool's N displaces mineral N).
  Measured at CAPRI's Green Deal prices (DE21, ES41, ES42, ES51, ES62, FR52 alone, the surplus cut 30%; runs
  s7_k184_surp30 against s6_k183_surp30): DE21, 43.0 thousand ha idled (39.4 grassland), deposition 9.20 -> 9.74 kt
  (CAPRI 9.72), mineral N -14.24 -> -14.76 kt (CAPRI -15.60), the surplus unchanged (-15.5), the N-surplus dual
  5.06 -> 5.09 EUR/kg (CAPRI's 5.85 from its crops, 6.22 from its animals); FR52, 0.75 thousand ha idled, deposition
  +0.02 kt, the dual unchanged; the Spanish units idle none
- **In 9t:** -
- **Status:** fixed 19 November 2026: CAPRI's terms as functions of their own (capri_mod/supply/equations/
  supply_model/nutrients.py: MANN_idlHis, fertDistCres_idlHis; supply_model/n_surplus.py: SURTOT_idlHis; until
  19 November 2026 in equations/idled_histosols.py), on the histosol columns' N-surplus row
  (abatement.py) and the N residue pool (fertilisation.py), and in the accounts (deposition and surplus with the idled
  area; the residue pool of the fertiliser distribution report). The deposition per ha is the accounts' own source,
  n_deposition_regional.csv (RegionData.n_deposition_kg_ha). N only: CAPRI's MANP and MANK of the idled histosols are
  zero. Test: test_capri.py::test_idled_histosols_keep_their_deposition

<a id="k183"></a>
### K183: The inhibitor on manure's cost was charged on the excreted manure N (found 18 November 2026)

CAPRI's GHG_Mit_Cost_ (supply/supply_model.gms l. 4984-5086, its standard version) charges the fertiliser options
aimed at applied manure (targFertMan: NITR_INH with the target N2OMAN) on v_ManureNPK(NITF) x (1 + v_incEmiAppl) x
(1 + sum (NMAN + EmiCalMan) x v_Miti) (l. 5144-5149). InclEmiAppl_ (l. 975-1022) makes ManureNPK x (1 + incEmiAppl)
the manure N at the tail (excreted less the housing and storage losses and the housing runoff), net of the trade;
EmiCalMan is 0 (CAPRI computes it inside $ontext, envind/ghgMiti.gms l. 945-962). The regional NLP charged the option
on the excreted manure N (capri_regional_nlp.py `_abatement_block`), without the factor. In FR52 the tail is 0.76 of the
excretion for dairy cows, 0.87 for bulls and heifers, 0.62 for sows (the model's N cascade, CAPRI's p_Nemidat), so the
cost base was 13-38% above CAPRI's (the factor 1 + NMAN x share is about 1.05 at the Green Deal's shares).

- **Effect:** the inhibitor on manure is cheaper, its share higher where it was below its upper bound. Measured at
  CAPRI's Green Deal prices (DE21, ES41, ES42, ES51, ES62, FR52 alone, the surplus cut 30%): the share ES51 0.047 ->
  0.796, FR52 0.724 -> 0.862 (CAPRI's 0 in both); unchanged in DE21 (0.917), ES41 (0.571), ES42 (0.681) and ES62
  (0.680), at their upper bound; the N-surplus dual FR52 5.82 -> 5.78, ES51 4.57 -> 4.53, the others within 0.02 EUR/kg;
  ES51's mineral N -30.5 -> -31.3% (CAPRI -31.4). So the cost base does not explain why CAPRI's Green Deal uses no
  inhibitor on manure in FR52 and ES51: open, to be found in CAPRI's restriction of NMAN (restMitFert) or the option's
  availability there
- **In 9t:** -
- **Status:** fixed 19 November 2026: CAPRI's term as its own function, `GHG_Mit_Cost_targFertMan`
  (capri_mod/supply/equations/supply_model/mitigation.py, until 19 November 2026 equations/ghg_mit_cost.py; the first of the equation style: CAPRI's names, source and lines, the
  equation, its departures), on the fertilisation block's manure N pool (fertDistExcr_'s right-hand side: the manure N
  applied, at the tail, with the N the ammonia options keep and the manure trade; the trade at the tail is its
  departure). The emission tax's value per t treated stays on the excreted N (the accounts' factors). The price-search
  path without feed rations (`_apply_manure_inhibitor`, not used by default) keeps the excreted base.
  Test: test_fert_option_cost.py::test_manure_inhibitor_cost_on_capris_base

<a id="k182"></a>
### K182: The report's mineral caps were not the ones the NLP solved with (found 19 November 2026)

With the crop-specific mineral reduction (mine13crp) the regional NLP takes each crop group's cap from its own base
allocation, nlp_base_alloc x (1 - r) with CAPRI's exemptions (fertilisation.py `_npk_mineral_cap`: CAPRI's
p_minfertBaseline x (1 - reduction), minfert_redu_by_crop.gms). The accounts' report (fert_dist, mine_cap_kg_ha;
environmental_module.py) read the caps of the cap spec instead (supply_module.py `_mineral_cap_spec`: the inner model
allocated at the accounts' base totals), a different allocation: in FR52 other cereals 72.3 kg/ha reported against the
NLP's 80.5, wheat 79.4 against 73.1, barley 59.8 / 62.6, maize 72.0 / 67.8 (probe at CAPRI's Green Deal prices,
claude/n_surplus_dual_diagnosis.md step 6), so the report showed mineral N above caps the NLP did not have. The NLP's
caps are CAPRI's (its base allocation within about 1% of CAPRI's baseline per ha); the solution was not affected.

- **Effect:** the report's mine_cap_kg_ha column only. With the organic area target the column now also shows the
  organic target's caps (its "f2f" regulations), which the NLP solves with.
- **In 9t:** -
- **Status:** fixed 19 November 2026: the regional model's solved allocation (fd_model) carries the mineral caps per ha
  of the NLP's regulations, relaxations included (nlp.py), and the report takes them. The comment of the setting
  fertiliser.support_margin corrected: 0.999 is CAPRI's own bound (v_fertDistReguSlack.lo = 0.001 x priMaxPerHa,
  set_fert_priors.gms l. 578), not a departure from an open support.
  Test: test_techn_mix.py::test_fert_dist_report_shows_the_nlp_caps

<a id="k181"></a>
### K181: The crops' residue pool did not follow the technology mix (found 18 November 2026)

CAPRI's residue pool (fertDistCres_, supply/supply_model.gms l. 1041-1077) distributes the residues of every crop
and technology, v_actLevl(c, A) x DATA(c, MANN) x (1 + p_technFact(c, MANN, A)), and NUTNED_ credits a permanent
crop's own residues the same way (l. 1206-1220); p_technFact of MANN, MANP and MANK is +0.2 for T1 and -0.2 for T2,
as the yield's (sim_ini_21730; 0 where CAPRI gives the crop none). The model's mix columns (S1,
docs/dev/CROP_TECHNOLOGY_MIX_COLUMNS.md) carried the technologies' need (need_diff) into NUTNED_ and the residues and
removal into the N-surplus row (the accounts' balance follows the yield), but not the residues into NUTNED_'s pool
or the own residues (capri_mod/supply/fertilisation.py, "C" and "own" on the crops' columns alone), although the
design note lists them. Under the Green Deal the crops shift to T2 (z < 0), so the model's crops kept residues
CAPRI's lose and met their need with less mineral N: a cheaper abatement margin, which kept the N-surplus dual low.
Found in the N-surplus diagnosis (claude/n_surplus_dual_diagnosis.md, step 5): at CAPRI's Green Deal prices the
model's residue pool (without catch crops) was above CAPRI's by 1.0 (DE21), 2.1 (ES41), 3.2 (ES42), 1.4 (ES51), 0.1
(ES62) and 5.2 kt N (FR52); with the term it is CAPRI's within 0.6 kt in the first five.

- **Effect:** the technology shift of any scenario: the crops' residue N, P2O5, K2O in NUTNED_, hence the mineral
  purchases and the N need and N-surplus duals. None at the base (z = 0 at the calibration point).
- **In 9t:** -
- **Status:** fixed 18 November 2026: techn_mix_2030.csv carries CAPRI's factors T1 - T2 of MANN, MANP, MANK
  (mann_diff, manp_diff, mank_diff; tools/build/build_techn_mix_2030.py; mann_diff corrected 20 November 2026 to the
  factor fertned.gms sets in the simulation year, 0.4 x (MANN - deposition) / MANN, not sim_ini's 0.4: K189), and a crop's mix column z enters the
  residue pool with res_diff x the crop's residues per ha, a permanent crop's own residues likewise. Measured on the
  six units of the diagnosis at CAPRI's Green Deal prices (surp30, runs/s5_k181_surp30.pkl against s4_surp30.pkl),
  the N-surplus dual against CAPRI's implied (from its crops / its animals): DE21 4.39 -> 5.06 (5.85 / 6.22), ES42
  4.69 -> 5.32 (6.17 / 6.15), FR52 4.52 -> 5.82 (6.26 / 6.13), ES62 10.63 -> 11.04 (12.75 / 13.06), ES51 4.46 -> 4.57
  (4.85 / 4.84), ES41 5.14 -> 5.16 (6.15 / 5.72); the mean gap of the changes to CAPRI's (points): suckler cows 5.0 ->
  1.9, sows and fattening pigs 2.9 -> 1.4, dairy cows 0.9 -> 0.4, the grassland intensities 8.7 -> 3.1, durum 22.4
  -> 13.8; maize 5.2 -> 9.6 (FR52 +12.4 -> -3.6%, CAPRI +10.5). Test:
  test_techn_mix.py::test_residue_pool_follows_the_technology_mix (and the table test's factors)

<a id="k180"></a>
### K180: The bulls' and heifers' heads were one of their CAPRI activities' herds (found 18 November 2026)

The model's herd table (animal_numbers.csv, tools/build/build_capri_base.py HERD_MAP) took each animal's census herd
from CAPRI's HERD item of one CAPRI activity: the bulls from BULL, CAPRI's low-intensity bull fattening, not BULF =
BULL + BULH; the heifers (HFRS) from HEIF, the fattening heifers HEIL + HEIH, without the replacement heifers HEIR.
The heifers' and bulls' coefficients (output, costs, feed, manure, young animals, PMP terms) carry the totals of all
their activities (HEIF and HEIR; BULF), divided by those heads, so the totals were CAPRI's but a model head stood for
3.0 bulls and 6.7 heifers on average (FR52: bulls 20.1 of 67.0 thousand head, heifers 46.4 of 461.2), and where CAPRI
has replacement heifers but no fattening heifers the model had no heifers: Slovakia (SK02 18.7 thousand head; in the
data also Albania, Bosnia and Herzegovina, Montenegro, not yet supply regions). Found with K179: Slovakia's 2030 base
excretion 1.8 kt N short of CAPRI's (4.4%). Over all the data's regions the bulls were 2,590 thousand against
CAPRI's 7,774, the heifers 3,007 against 20,279.

- **Effect:** Slovakia's heifers (their manure, feed, young heifers, replacement cows); elsewhere the unit of a bull
  and heifer head only: every per-head coefficient divided totals by the heads, so the totals and the solution are
  unchanged (checked, see the status)
- **In 9t:** -
- **Status:** fixed 18 November 2026: HERD_MAP sums the census herds of every activity the model's animal holds
  (bulls BULL + BULH, heifers HEIL + HEIH + HEIR; CAPRI's aggregate herds equal the sums in all 314 of its regions);
  the 45 tables downstream rebuilt (tools/pipeline/builders.json). Audit: every per-head table keeps heads x
  coefficient per region (manure N, P, K and methane per head, output, revenue, costs, feed, labour, livestock units,
  premiums, the mitigation options' costs and savings, the young-animal balances; per head x0.32 bulls, x0.12
  heifers); the PMP terms scale as the head unit requires (g x h0/h1 as Q = g / x; the cattle splits' q x (h0/h1)^2).
  Solved at the 2017 base with the old and the new tables, DE21 and ES41 agree within 5e-7 (relative), FR52 within
  2e-6 but for its fallow (4e-6 kha, 5e-5 relative); SK02 moves by up to 0.07% (its heifers). With it the 2030 base excretion (K179) is CAPRI's EXCRET in every member
  state, Slovakia's too (N, P2O5, K2O to rounding). Test: test_capri.py::test_cattle_heads_are_capris_herds_of_every_activity_they_hold

<a id="k179"></a>
### K179: The 2030 runs took the 2017 manure per head (found 18 November 2026)

In a simulation CAPRI computes each animal activity's manure N (MANN), P2O5 (MANP) and K2O (MANK) per head from the
simulation year's herd data before it solves (capmod.gms l. 1090, $BATINCLUDE 'feed\req_or_man_fnc.gms' man '"Y"'
when not in baseline mode: MANN from the literature crude-protein requirement at the year's yields, times
p_animExcrProtCorrFact over 6, less the N in products; MANP and MANK from the milk yield, the days and the live weights
with CAPRI's fixed manure contents; not from the rations: until 24 November 2026 this entry said "from the rations");
e_EXCRET and ManureNPK_ multiply them by the level
(ManureNPK_ with manExportOrAppl_ and InclEmiAppl_, supply_model.gms l. 927-1036; e_EXCRET, l. 1305-1338; with the mitigation options' factors). Its 2030 Green Deal baseline reports
them (dataOut MANN, MANP, MANK of every animal activity at 2030; LEVL x MANN over a region's activities is its
EXCRET); sim_ini_21730 still holds the 2017 values at "Y". The model's 2030 runs took the 2017 coefficients
(livestock_manure_{n,p,k}_coef.csv), the dairy cows' manure N raised by 0.0086 kg per kg of extra milk (breeding.gms's
rate, ProjectionModule._project_livestock). CAPRI's 2030 coefficients per head are lower for cattle: FR52's dairy cows
144.8 kg N (DCOL 107.6, DCOH 182.0) against 169.3 in 2017, its suckler cows 65.2 against 68.6. Over the EU at the
model's 2030 base heads (herd-weighted, CAPRI's 2030 / 2017 per head): N dairy cows 0.94, suckler cows 0.92, bulls
0.93, heifers 0.95, calves 0.98, sows and pigs 1.00-1.01, hens 1.06; P2O5 dairy cows 1.06, fattening pigs 1.08; K2O
dairy cows 1.03, fattening pigs 1.08. The EU's excretion at the 2030 base: N 9,471 kt with the 2017 coefficients and
the milk rule (dairy cows 2,799, CAPRI's 2,475), against CAPRI's EXCRET 8,986 (+5.4%); P2O5 -2.9%, K2O -1.7%. Found
in the diagnosis of the N-surplus row's cost (claude/gd_supply_response_check.md, update 16): with CAPRI's 2030
manure N per head the duals implied by CAPRI's animals were consistent across animals, with the 2017 ones not.

- **Effect:** the N, P and K balances' manure at the 2030 base and in every scenario (the N-surplus target of the
  Green Deal is the base surplus less 30%); the manure market's base; the manure-borne emissions. Measured on the
  full-EU Green Deal run with K178's correction and K179 together (18 November 2026, runs/full_gd_k179.pkl, 21
  iterations, against runs/full_gd_k178.pkl): the EU's base N surplus 11,332 -> 10,883 kt (CAPRI's reference SURTOT
  11,059: +2.5% -> -1.6%), its organic input 8,498 -> 8,049 kt; herds: suckler cows -24.8 -> -23.9% (CAPRI -28.8),
  heifers -12.1 -> -10.2 (-10.3), bulls -7.5 -> -7.0 (-7.9), calves -8.8 -> -8.4 (-11.1), dairy cows -1.4 -> -1.3
  (-1.6); activities' mean gap 2.0 -> 2.1 points, prices' 1.6 (unchanged; beef +15.8 -> +15.1%, CAPRI +20.0; milk
  +9.7 -> +8.8, +11.2). The model's N-surplus dual hardly moves (DE21 4.11 -> 4.09, ES41 4.50 -> 4.54, FR52 4.02 ->
  3.97). With CAPRI's 2030 manure per head in the row, the duals implied by CAPRI's animals agree across dairy cows,
  suckler cows and sows in each checked unit (within 0.04) and are 1.25-1.56 times the model's (ES41 1.25-1.27, ES42
  1.32-1.33, ES51 1.42-1.44, ES62 1.50-1.52, DE21 1.52-1.53, FR52 1.52-1.56): the N-surplus row's lower cost remains,
  now on CAPRI's coefficients (claude/gd_supply_response_check.md, update 17). CAPRI's rule, so it stays.
- **In 9t:** -
- **Status:** fixed 18 November 2026 (as CAPRI): tools/build/build_livestock_manure_2030.py writes CAPRI's 2030
  coefficients (livestock_manure_n_coef_2030.csv, _p_, _k_) into the baseline's folder (capri_data/baselines/
  capri_greendeal_ref/1730/environment): the 2030 baseline's LEVL x MANN/MANP/MANK over its activities (MAACT) per
  territory group over the model's 2030 base heads, as the 2017 coefficients are built (build_livestock_output_coef.
  per_head) and with the 2030 heads of K178 (build_young_animals_2030.herds_2030); at the model's 2030 base the
  excretion is CAPRI's EXCRET in every member state (to rounding; until K180, the same day, all but four: EU within 0.04%). The projection puts the
  year's N table into data["livestock_manure_n_coef"] (ProjectionModule.project_data; the milk rule and its parameter
  REQ_N_KG_MILK removed); the P2O5 and K2O tables follow the run's market year (capri_mod/fert/npk.manure_coef_table,
  NPKData.manure_per_head). A year without its tables is an error. Limits: the dataOut coefficients are those at the
  baseline's solution, mitigation factors included; dataOut does not report the options' adoption, so a reference
  adoption of low-nitrogen feeding or breeding, if any, cannot be told apart (the model's options start from no
  adoption at its 2030 base). With a trajectory other than CAPRI's (captrd_2030) the manure per head is CAPRI's 2030
  one while the milk yields are the trajectory's: the port of req_or_man_fnc.gms gives such a baseline its own. The
  port exists since 24 November 2026 (capri_mod/feed/equations/req_or_man_fnc.py, 'man' mode, one function per CAPRI
  statement block; its literal tables capri_data/2017/feed/req_or_man_params.csv, tools/build/
  build_req_or_man_params.py): on the reference run's start (sim_ini_21730 at "Y", CRPR_EXPT by the calc_nexport
  port) it gives CAPRI's 2030 MANN, MANP and MANK in every unit but the member states' sum rows, for all 18 animal
  activities, at relative differences below 3e-14 (tools/check/check_manure_output_2030.py; the fattened pigs with
  CAPRI's dat/feed/porkreq.gms, the project lead's file of 24 November 2026); on CAPREG's 2017 data
  (capri_sources/reference/capreg_base/17) the 2017 MANP and MANK of the NUTS 2 units to 3e-7. The correction factor
  p_animExcrProtCorrFact at a simulation year is CAPREG's 2017 crude-protein correction plus 1 (capmod/
  def_requirements.gms l. 55; CAPREG's reqrel_17<CC>, p_animReqCorrFac1, in the raw set since 24 November 2026; it
  differs by region and animal, 0.42-3.09) times 0.998 a year and the baseline feed calibration's crude-protein
  correction (baseline/adjust.gms l. 31-32): ported with the requirement functions on the same day
  (capri_mod/feed/equations/req_or_man_fnc_req.py, def_requirements.py, adjust.py, create_sim_ini_gdx.py) and equal to
  sim_ini_21730's factor in 249 of the 250 units (tools/check/check_sim_ini_requirements_2030.py, the calibration's
  corrections read from CAPRI's fedtrm_21730<CC>defaulta; AL has no such file). The corrections follow from the
  calibration's solution by CAPRI's statements after its solve (feed/fedtrm_cal_pw.gms l. 762-812, baseline/
  fedtrm_fin.gms l. 47-52; fedtrm_cal_pw.py, fedtrm_fin.py): with CAPRI's calibrated feed input coefficients they are
  CAPRI's in 249 of the 250 units (tools/check/check_fedtrm_after_solve_2030.py). Open: the calibration's solution
  itself (m_hpdFeed and its priors, baseline/fedtrm_prep.gms, feed/fedtrm_prior_pw.gms, fedtrm_mod_pw.gms), which a
  baseline other than CAPRI's needs (claude/feed_calibration_port_plan_2026-11-24.md, S3b); not yet called by the
  projection (S4). Tests: test_capri.py::
  test_manure_per_head_takes_capris_2030_coefficients_at_the_2030_market_year, test_req_or_man_fnc.py,
  test_req_or_man_fnc_req.py, test_def_requirements.py

<a id="k178"></a>
### K178: The 2030 runs took the 2017 young-animal coefficients (found 18 November 2026)

CAPRI's young-animal balance (supply_model.gms INPANI_, l. 839-856) multiplies each activity's level by the coefficient
of the simulation year, %data%(r, act, young animal, "Y"); its 2030 calibration file (sim_ini_21730) holds the 2030
coefficient at "Y" next to the 2017 one at "BAS". The model's young-animal table (supply_module.young_animal_table) read
the base year's files (young_animals_by_sex_2017.csv, tools/build/build_young_animals.py) at every market year, so the
2030 runs used the 2017 coefficients: ES41's suckler cows 422.8 male calves per 1000 cows (CAPRI's 2030: 457.0), FR52's
397.7 (372.8). Over the EU, herd-weighted, CAPRI's 2030 / 2017 ratio is 0.987 (male calves per suckler cow), 1.003
(female), 0.993 (replacements), 0.976 (dairy cows' replacements), 1.072 (piglets per sow); p10-p90 by region 0.93-1.08
for the suckler cows' calves (Spain about 0.92 of CAPRI's 2030, France 1.03-1.07). At the model's 2030 base heads the
2017 coefficients leave the EU's balances open where CAPRI's close: male calves +121 thousand head (CAPRI's 2030: 0),
young heifers -86 (+90), cows +210 (+301), piglets -15,730 (-6.6% of the use; +570) (the EU's units at
the projected heads, recomputed with the correction below). The young-animal markets
hold each market's baseline balance, so the structural gap was carried into every scenario. Found from the suckler cows'
first-order condition (claude/gd_supply_response_check.md, update 10).

The product yields per head (beef, pork, eggs, milk) are not affected: the projection scales them by CAPRI's 2030
yields (ProjectionModule._project_livestock).

- **Effect:** in the full-EU Green Deal run with K177 the Spanish suckler cow's calves earn 152 EUR per head more
  than at the base against CAPRI's 228; 58 of the 76 EUR are the young-animal prices (male calves +81% against CAPRI's
  +107%, female +93% against +134%), 18 the calves per cow (0.83 against 0.90). Measured on the full-EU Green Deal
  run with K178 (18 November 2026, runs/full_gd_k178.pkl, 21 iterations, against K177): the Spanish suckler cows
  move toward CAPRI's (ES41 -37.0 -> -35.0%, CAPRI -22.4; ES42 -33.4 -> -31.2, -28.7; ES51 -19.5 -> -17.4, -17.9), the
  regions that cut less than CAPRI's further from it (ES62 -31.4 -> -29.3, -34.7; FR52 -19.1 -> -18.5, -25.1; DE21
  -23.2 -> -21.9, -27.9); EU suckler cows -25.5 -> -24.8% (CAPRI -28.8), heifers -10.7 -> -12.1 (-10.3), sows -7.8 ->
  -7.3 (-9.2); the suckler cows' mean gap per unit 5.17 -> 5.68 points; activities' mean gap 2.0 (unchanged), prices'
  1.5 -> 1.6 (beef +16.1 -> +15.8, CAPRI +20.0); young-animal prices in EU_WEST: male calves 1.81 -> 1.78 (CAPRI 2.07),
  cows 1.21 -> 1.18 (1.30). CAPRI's rule, so it stays (not undone to get closer, which would steer by CAPRI's results);
  what it uncovers is the N-surplus row's cost: per suckler cow 0.68-0.72 of CAPRI's in FR52, DE21 and ES62
  (claude/gd_supply_response_check.md, update 14).
- **In 9t:** -
- **Status:** fixed 18 November 2026 (as CAPRI): tools/build/build_young_animals_2030.py writes the 2030 tables
  (young_animals_2030.csv, young_animals_by_sex_2030.csv and their _coef files) into the baseline's folder
  (capri_data/baselines/capri_greendeal_ref/1730/supply): CAPRI's 2030 levels and coefficients (sim_ini_21730's DATA at
  "Y", INPANI_'s activities) over the model's 2030 base heads (the 2017 heads x the 2030 reference trajectory's herd
  factor, as the projection), so the model's 2030 base flows are CAPRI's; the values per head stay the 2017 ones (the
  projection applies CAPRI's 2030 / 2017 ratio). young_animal_table reads the data set's calibration year
  (RunInputs.market_year, set by SupplyModule from its data); a year without its tables is an error. The projection's
  young-animal value change per head (capri_mod/projection/prices.py) takes the year's coefficients at the year's value
  less the base year's at the base value. Test: test_capri.py::test_young_animals_take_capris_2030_coefficients_at_the_2030_market_year
  Corrected 18 November 2026, before its commit: the builder projected the raw herd table's HEIF column with the
  trajectory's factor of CAPRI's fattening heifers (HEIF), not the model's HFRS column with the factor the projection
  applies since K172 (HEIF + HEIR, the composite HEIT): the heifers' coefficients were per a herd 5.5% larger over all
  regions (a unit's 0.1 to 3.2 times its projected heifers), so at the projected 2030 base the EU's cows balance stood
  108 thousand head above CAPRI's 2030 flows and the young heifers' 30 above. herds_2030 now projects the model's
  table (load_regional_animal_numbers) as ProjectionModule.project_data does; the test checks the young-cattle
  balances at the projected heads. The measured effect above was taken before the correction; K179's run
  includes it.

<a id="k177"></a>
### K177: The entitlement overshoot calibrated to no cost in seven units (found 18 November 2026)

K136's overshoot column o (CAPRI's overShotEntl, at the cut in the objective) is not part of CAPRI's calibration: at
the calibration point the crops are at their trend levels, the overshoot is zero, and its cost is the cut. The NLP form
drops the entitlement row from its calibration (capri_mod/supply/nlp.py, with the scenario's policy rows) and takes the
column's base value from the QP's start, max(0, crop area - trend area) (capri_mod/supply/policy.py). Where the base
crop area exceeds the trend area by rounding (PL110000: 4.3e-5 thousand ha, 0.04 ha), the column sat above the
calibration's bound tolerance (supply.nlp_cal_tol, 1e-6), counted as interior, and CapriRegionalNLP.calibrate put its
residual, the cut, into its linear term with the opposite sign: the overshoot cost nothing and IPOPT left it at about
199,000 thousand ha, with a zero dual on the row, at the base and in the scenario. Full-EU Green Deal run of 18
November (K167-K173): BG010000, HU320000, LV000000, PL110000, PL310000, PL410000, RO050000 (in both runs); the other 208
units with a cut were not affected. Found from the 33-unit probes of K174-K176 (PL11, PL31, PL41).

- **Effect:** in those seven units the entitlement limit had no effect: land beyond the trend area kept its area
  payment, in every 2030 run since K136. The units' results tables do not use the overshoot (only the run's pickle
  holds it, premium_lost about 21.7 million thousand EUR per unit). Measured on the full-EU Green Deal run with K174-K177
  (18 November 2026, runs/full_gd_k177.pkl, against K173; UAAR = ARAC + GRAS + FRUN against CAPRI's reference UAAR):
  the seven units' UAAR change BG01 +2.92 -> +1.07% (CAPRI +3.19), HU32 +1.02 -> +0.66 (+1.10), LV +1.90 -> +0.02
  (+1.61), PL11 +1.77 -> +0.95 (+1.78), PL31 +0.97 -> 0.00 (+0.92), PL41 +2.66 -> +1.55 (+2.77), RO05 +1.98 -> +0.23
  (+1.58): with the limit in force they expand less than CAPRI's, as most units. EU (K174-K177 together): UAAR +1,294
  -> +1,476 thousand ha (CAPRI +2,046), mean change +0.93 -> +1.05% (+1.64), mean gap 0.76 -> 0.63 points, correlation
  0.69 -> 0.70, units unchanged 49 -> 22 (CAPRI 24).
- **In 9t:** -
- **Status:** fixed 18 November 2026: the calibration point's overshoot is zero (nlp.py, before calibrate), so the
  column sits at its bound and keeps the cut; PL110000's overshoot at the 2030 base -1e-8, its row dual 0.015 EUR/ha.
  Test: test_capri.py::test_the_entitlement_overshoot_keeps_its_cut_in_the_nlp_calibration (fails without the fix:
  overshoot 198,611)

<a id="k176"></a>
### K176: The land's surplus credit took the base manure trade with it (found 18 November 2026)

CAPRI's N-surplus target is per ha of current land (SURTOT_REST_: v_nutSurTot <= MAXS, e_SURTOTHa every term per ha of
the land), so a hectare added earns MAXS, the target per ha. capri_mod/supply/land.py writes it as the land columns'
coefficient -t in the N row (land market on), with t = the row's right-hand side over the base crop area. Since K167
that right-hand side is target x area minus the region's base manure trade's part of the surplus (a level of the
region, v_manureExports / v_manureImports, which does not grow with the land), so t was not the target: below it for
an importer, above it for an exporter. In the probe at CAPRI's Green Deal prices of 18 November (33 Spanish and Polish
units): the land's credit (t x the row's dual) ES41 23.4 kg N per ha, ES42 20.2, ES51 (Cataluña, exports 89.5 kt N)
155.0, ES62 38.9, against the regions' targets per ha of 43.3, 29.5, 93.1 and 37.1 (0.7 x CAPRI's reference surplus per ha:
about 43.9, 30.5, 95.8, 38.2). Found from the exact decomposition of the land columns (K174).

- **Effect:** the land's value under a per-ha surplus target, in every region with a base manure trade. Measured at
  CAPRI's Green Deal prices (33 Spanish and Polish units, 18 November 2026, with K174 and K175, against them alone):
  UAAR's mean gap to CAPRI 0.37 -> 0.28 points, correlation 0.85 -> 0.90 (ES41 +0.29 -> +1.11%, CAPRI +1.12; ES42 0.00
  -> +0.39, CAPRI +1.24; ES51 +2.63 -> +1.94, CAPRI +2.21); ES41 durum +23.4 -> +30.7% (CAPRI +42.2), ES42 +37.4 ->
  +33.3 (+13.8); herds' mean gap 2.92 unchanged, crops' 22.97 -> 22.91; the manure trade's mean gap 0.81 -> 0.92 kt N
- **In 9t:** -
- **Status:** fixed 18 November 2026: t = the target per ha (surplus_row[1]); the base trade stays on the right-hand
  side. The JRC121368 relaxation scales the same coefficient (nrow_land). Test:
  test_capri.py::test_land_earns_the_surplus_target_per_ha_with_the_base_trade_a_level

<a id="k175"></a>
### K175: The fertiliser options' cost base without CAPRI's factor (found 18 November 2026)

CAPRI's GHG_Mit_Cost_ (supply/supply_model.gms l. 5062-5068) charges the mineral-fertiliser options (cropMiti, the
GAINS fertiliser technologies, target N2OSYN) per t of crop N need met by mineral N: the option's cost per t (costParLin,
pmpParLin, pmpParSqr) x (- v_netPutQuant(NITF)) x (1 + sum over the options of (NMIN + EmiCalMin) x v_Miti). The
regional NLP form (capri_mod/supply/capri_regional_nlp.py) charged the cost on the purchases alone, although
docs/MITIGATION_IN_SUPPLY.md and the registry (KNOWN_ISSUES_REGISTRY_LOG fert_cost_basis) state CAPRI's base; the
external rule of the non-NLP path (fertilisation.py) has it. Found from the N need dual of the Green Deal (ES41, ES42 14-20%
below CAPRI's at CAPRI's prices): the model's precision-farming share is 1.5 times CAPRI's (full-EU Green Deal of 18
November: mean 0.241 against 0.160, median 0.227 against 0.138; ES42 0.232 against 0.176), and ES42's options reached
CAPRI's cap Tot_MitFert_ (E = 0.147, cap 0.146), which CAPRI's shares do not.

- **Effect:** none at the base (every IniShare of fert_options_jul15.csv is 0, so the cost and the factor's
  derivative are 0 there and the calibration is unchanged); in a scenario with an incentive on N the options were
  10-17% too cheap at the Green Deal's shares (factor ES42 1.147, ES51 1.174, DE21 1.113) and their marginal cost
  lacked cost x (NMIN + EmiCalMin): ES42's precision farming about 24% at the same shares. Measured with K174 at CAPRI's
  Green Deal prices (33 Spanish and Polish units, 18 November 2026, against the code before both): the shares hardly
  move (ES42 inhibitors 0.242 -> 0.231, precision farming 0.232 -> 0.234; ES51 inhibitors 0.273 -> 0.243), because the
  cap Tot_MitFert_ binds in the model (ES42's cap's multiplier about 2.5 times the options' marginal cost there) and
  CAPRI's shares stay below it (ES42 0.188 and 0.176). The N need dual unchanged within 1%. The options' remaining
  gap is in their calibration (the model's own linear terms at the base, DEP-30 / K77), still open.
- **Correction (18 November 2026, later the same day):** the CAPRI shares quoted above (mean 0.160, median 0.138;
  ES42 0.188 and 0.176) were dataOut's per-crop SHARE rows, which mix each option's share on mineral N and on manure N
  (reports/sol_simy.gms l. 990-1000: a crop's share is (s_syn x NMIN + s_man x NMAN) / (NMIN + NMAN), s_syn the
  targets N2OSYN + N2OSYN2, s_man N2OMAN + N2OMAN2). Recovered per region by least squares over the region's crops
  (exact for precision farming in all 212 units with it, for the inhibitors in 165 of 190), CAPRI's Green Deal shares
  on mineral N, crop-area weighted over the EU's 215 units: inhibitors 0.251, precision farming 0.213, VRT_SRUC
  0.018, FERTTIME 0.0005; the model's in the full-EU run of K173: 0.346, 0.191, 0.043, 0. ES42: CAPRI's inhibitors
  0.013, precision farming 0.270, so E = 0.146: CAPRI's options are at the cap Tot_MitFert_ too, as the model's
  (0.231, 0.234). So the model's precision farming is not above CAPRI's, and "CAPRI's shares stay below the cap" is
  wrong for ES42; the difference is the options' mix under the cap (the model's inhibitors above CAPRI's; CAPRI's
  reported inhibitor share also holds N2OSYN2, the second inhibitor option without the N-use effect, so its N-use
  part is at most that). The fix stands: it is CAPRI's equation.
- **In 9t:** -
- **Status:** fixed 18 November 2026: the regional model gets each option's EmiCalMin (supply_module, seen.
  fert_techs_emical; envind/ghgMiti.gms l. 936-944, SupplyModule._emi_cal_min) and the NLP form charges cost x (1 + sum
  (NMIN + EmiCalMin) x share) on the purchases. Test:
  test_fert_option_cost.py::test_option_cost_on_the_purchases_times_capris_need_factor

<a id="k174"></a>
### K174: The entitlement cut in CAPRI's money in an objective in 2017 money (found 18 November 2026)

K136 ported CAPRI's endogenous entitlement limit (policy/def_endCut.gms): Cut = the member state's ceilings of the cut
schemes x 1000 / its regions' trend area, EUR per ha, in CAPRI's money of the simulation year (the ceilings are the
regulation's nominal amounts, which CAPRI's objective takes as they are, beside its premiums PRME in the same money).
The model's 2030 objective is in 2017 money (K108): its premiums are CAPRI's over the deflator 1.2772 (ES420000 soft
wheat: CAPRI's PRME 182.93 EUR/ha, the model's 143.23), but capri_mod/supply/entitlements.py handed the cut over
undeflated (Spain 118.06, Ireland 186.55, the Netherlands 272.64 EUR/ha). A hectare beyond the trend area therefore
lost 1.28 times its area payment (Spain 25.6 EUR/ha more, the Netherlands 59). K136's check compared the cut with
CAPRI's D_sumEntl, both in CAPRI's money, so it did not show. Found from the land use of the Green Deal (full-EU run of
18 November): EU UAAR +1,301 thousand ha against CAPRI's +2,050; Castilla-León and Castilla-La Mancha unchanged
(CAPRI +1.1% and +1.2%), their crops at the trend area with the entitlement row's dual below the cut (ES41 113.0, ES42
63.8 against 118.06); CAPRI's Green Deal overshoots in 211 units, the model's in 161.

- **Effect:** the cost of land beyond the trend area, in every scenario where land expands (the Green Deal: the per-ha
  surplus target makes land worth more). Measured with K175 at CAPRI's Green Deal prices (33 Spanish and Polish units,
  18 November 2026, against the code before both): UAAR's mean change +0.82 -> +1.01% (CAPRI +1.21), mean gap to CAPRI
  0.46 -> 0.37 points, correlation 0.84 -> 0.85; ES41's overshoot 5.3 -> 15.6 thousand ha; ES42 still at the limit
  (dual 77.9 against the cut 92.4) until K176. Activities: herds' mean gap 2.82 -> 2.92 points, crops' 23.45 -> 22.97
- **In 9t:** -
- **Status:** fixed 18 November 2026: region_limit gives the cut over the simulation year's money deflator
  (capri_mod/data/inputs.py money_deflator: the deflator of the baseline's capri_price_ratios_<year>.csv, the number
  tools/lib/_money.deflator gives the builders; 1 in the base year); ms_cuts stays in CAPRI's money (the check against
  CAPRI's D_sumEntl). Tests: test_entitlement_money.py::test_the_cut_is_capris_over_the_years_money_deflator,
  test_capri.py::test_entitlement_limit_in_the_2030_regional_model (the cut in the model's money)

<a id="k173"></a>
### K173: The bulls' and heifers' herd PMP terms in the wrong unit (found 18 November 2026)

CAPRI's PMP terms of the cattle sit on its model activities (p_pmpQuadTechn of BULL, BULH; HEIL, HEIH, HEIR), and
tools/build/build_animal_pmp_capri_2030.py wrote the model's term per head as g = h X / r, X the members' 2030 level,
r = capri_level_ratio.csv, the model's heads per unit of CAPRI's level. But that ratio is taken on CAPRI's database
activities (tools/build/build_capri_level_ratio.py: BULF for the bulls, HEIF + HEIR for the heifers; DACT_TO_PACT
BULF.(BULL, BULH), HEIF.(HEIL, HEIH)), whose levels are not the members' sum: in CAPRI's 2030 reference BULF 4,630
against BULL + BULH 7,571 thousand (the same beef: 536 against 328 kg each), HEIF + HEIR 8,689 against HEIL + HEIH +
HEIR 9,998. The model's base herd is r times the database level, so its curvature per head was f = (database level) /
(members' level) of CAPRI's: about 0.61 for the bulls and 0.87 for the heifers, and both herds responded too strongly
(the full-EU Green Deal run of 17 November: bulls -10.2% against CAPRI's BULF -8.7%). Dairy cows (DCOW = DCOL + DCOH),
calves, pigs, poultry, sheep and goats were not affected: their ratio is taken on the same activities. Found from
the results pages' check of the animals in CAPRI's units (K171).

- **Effect:** the bulls' and heifers' herd response; the corrected terms per head are the former x 1/f: bulls a
  median x 1.65 (0.55 to 5.1 by unit), heifers x 1.12 (0.89 to 2.6). Full-EU Green Deal run with K167-K173 (18
  November 2026, runs/full_gd_k173.pkl, against the 17 November run with K163): EU bulls -10.2 -> -7.6% (CAPRI's BULL +
  BULH -7.9), heifers -11.2 -> -10.8 (-10.3); ES41 bulls -24.0 -> -6.9 (-6.3), ES42 -22.5 -> -5.0 (-4.4), DE21 -12.7 ->
  -7.8 (-8.8)
- **In 9t:** -
- **Status:** fixed 18 November 2026: g = h X / (r f) (BASIS in the builder; all six files of the builder rebuilt:
  pmp_capri_2030_animals(_members).csv, pmp_recipe_2017_animals(_members).csv, pmp_recipe_2030_animals(_members).csv).
  The cattle splits' own terms (cattle_intensity.csv q_z) already convert with the model's heads per CAPRI stall.
  Test: test_animal_pmp_units.py::test_bull_and_heifer_terms_convert_with_the_ratios_own_capri_level

<a id="k163"></a>
### K163: The N balance's crop residues spread by NCRD, not CAPRI's per-crop MANN (found 16 November 2026)

CAPRI's gross N balance (supply_model.gms e_SURTOTHa, the Green Deal's surplus target SURTOT_REST_) counts each crop's
residues and deposition through e_CRESID, (v_Cresid + v_atmosd) x UAA = sum levl x DATA(crop, MANN) x (techFact + 1)
(MANN: FOUT_T_N's output for NITF, global/fromimpact/sets.gms), and the deposition through e_ATMOSD, the same per ha of
every crop: a crop's own residues are its MANN less the deposition. The model's balance (environmental/nitrogen.py,
_capri_crop_n; the surplus row of the supply models takes its per-crop coefficients from it) took NCRD, CAPRI's "N from
crop residues and atmospheric deposition": in every region the same level-weighted total as MANN (within 2.4%; CRESID +
ATMOSD), but spread differently over the crops. EU, level-weighted kg N/ha, NCRD against MANN: rapeseed 111.8 / 72.8,
sugar beet 260.9 / 210.8, sunflower 77.6 / 50.0, grain maize 115.3 / 101.0, other arable fodder 98.6 / 135.0, soya 35.4
/ 99.1, fodder maize 39.2 / 59.5, fallow and set-aside 0 / about 10. DE21: rapeseed 137.8 / 69.7, other arable fodder
68.5 / 195.3. Found from the open DE21 gaps (rapeseed and other arable fodder against CAPRI's Green Deal run), which the
difference fits in sign: the surplus row charged rapeseed too much residue N and other arable fodder too little.

- **Effect:** each crop's coefficient in the surplus row and in the reported N balance; the regions' residue totals
  unchanged (still scaled to CAPRI's CRESID). Single-region Green Deal runs (each region alone: the one-region market
  of K83, not comparable one-to-one with a full-EU run; thousand ha, scenario level; CAPRI for checking only):

  | Region | Activity | Before | With K163 | CAPRI |
  |---|---|---:|---:|---:|
  | DE21 | SWHE | 112.5 | 113.5 | 118.7 |
  | DE21 | RAPE | 24.3 | 26.3 | 29.3 |
  | DE21 | OCER | 11.0 | 13.9 | 14.3 |
  | DE21 | PULS | 9.1 | 8.8 | 6.7 |
  | DE21 | OFAR | 42.7 | 34.6 | 25.4 |
  | ES42 | PULS | 133.9 | 232.0 | 200.1 |
  | ES42 | OATS | 286.2 | 205.9 | 199.5 |
  | ES42 | RYEM | 92.0 | 79.5 | 58.7 |
  | ES42 | SUNF | 188.0 | 212.5 | 214.9 |
  | ES42 | BARL | - | 791.4 | 845.1 |

  (DE21's "before" is the K162 run; ES42's is the run before K162, so its column carries both.) In DE21 the N-surplus
  row's term on rapeseed goes from +4.0 to -263.9 EUR/ha and on other arable fodder from -308.2 to +150.9 (a cost).
- **Full EU** (full_gd_k163 against full_gd_k162, which differ by K163 only; converged in 20 iterations, 4,690 s;
  % change from the reference, EU27, CAPRI for checking only): activities' mean gap to CAPRI 2.1 points (2.5), same
  sign 91% (91%); prices' mean gap 1.8 points (1.8), model / CAPRI median ratio 0.84 (0.86).

  | Activity | K162 | K163 | CAPRI |
  |---|---:|---:|---:|
  | PULS | -12.0 | -2.5 | -0.8 |
  | DWHE | -18.6 | -7.8 | -15.3 |
  | SWHE | -3.9 | -3.3 | -1.9 |
  | OATS | -3.0 | -4.1 | -0.9 |
  | RAPE | -3.7 | -2.9 | -3.4 |
  | GRAE | +44.5 | +41.8 | +51.8 |
  | GRAI | -48.1 | -45.5 | -54.8 |
  | FALL | +85.4 | +87.0 | +90.9 |
  | VSET | +69.0 | +71.0 | +79.5 |

  Durum is Italy's (IT -33.1 -> -12.7%, CAPRI -18.9): it moved past CAPRI's change. The shift from intensive to
  extensive grassland is smaller: PL (GRAI -56.6 -> -46.9, CAPRI -44.3) and AT (-44.2 -> -32.3, CAPRI -33.1) now close to
  CAPRI's, FR (-48.5 -> -44.2, CAPRI -63.2) and DE (-41.4 -> -37.8, CAPRI -48.1) further from it. Prices: pulses +3.7 ->
  +1.8 (CAPRI +0.1), soft wheat +8.3 -> +7.4 (+8.9), rapeseed +8.6 -> +7.1 (+8.2), beef +18.1 -> +17.8 (+20.1), milk
  +10.5 -> +10.4 (+11.2). The regions relaxed on the mineral caps' duals: DEA1, IT31, IT93 (K162 run: ES51, IT31).
- **In 9t:** -
- **Status:** fixed 16 November 2026 (tools/build/build_capri_crop_n_coefs.py extracts MANN; _capri_crop_n uses MANN less
  the deposition). The same item in NUTNED_'s arable residue pool: CAPRI's fertDistCres_ distributes sum levl x DATA(crop,
  MANN/MANP/MANK) of the non-permanent crops; the model's per-crop contribution (npk_crop_coefs_2030.csv pool_kg_ha,
  tools/build/build_npk_balance_2030.py) took NCRD/PCRD/KCRD, now MANN/MANP/MANK (18,625 rows; the pools' totals and
  scale unchanged). Test: test_capri.py::test_the_crops_residues_in_the_n_balance_are_capris_mann.

<a id="k260"></a>
### K260: DEP-51's T1 - T2 switch and the pesticide aggregates' technology factors at CAPRI's calibration (found and fixed 5 December 2026)

Found in the Green Deal check of the N-surplus dual (KB plans/validation/GD_GAP_INVESTIGATION_2026-12-05.md section 14).
K196's measure on the stores' long results (the model's N_balance shadow price against CAPRI's animals' D_PROV change
over MANN, median over 214 units) went from 0.996 at ckpt9 (e718437) to 0.917 at ckpt10 (9a544bd) and has stayed there
(ckpt15r 0.922), the fall largest in the cereal regions of central and eastern Europe (LV -0.175, LT -0.172, PL -0.151,
CZ -0.144). At the same step the crops' technology shift (dS = T1's share less T2's; CAPRI's from its premium per ha,
sol_simy.gms l. 386-390) went from slightly below CAPRI's to 25-35% above it (EU, area-weighted: soft wheat -0.133 ->
-0.223 against CAPRI's -0.167, barley -0.197 -> -0.304 against -0.243): a larger T2 share cuts the yields and the N
need, so the target is met at a lower dual. ckpt10 switched on DEP-51's switches (CAPRI's step's plant-protection
valuation).

The T1 - T2 switch's derivation (supply/policy.py _plap_mix_capri_step) took CAPRI's calibration to have no T1 - T2
plant-protection cost: PLAP is out of its objective under 5_aggregates and "no pesticide item has a technology factor in
sim_ini_21730". But sim_ini_21730 was created without the module (its p_technFact has PLAP +-0.4 and INPO +-0.25, no
pesticide item); CAPRI's calibration with the module has the aggregates in PACT_TO_I (sets.gms l. 5365-5368,
PACT_TO_I(PACT, pesModDis) = PACT_TO_I(PACT, "PLAP")), so intens/techf.gms gives them the general inputs' factor,

    p_technFact(RS,TACT,I,"T1")      $ (PACT_TO_I(TACT,I) and (NOT FNUT(I))) = +0.25;
    p_technFact(RS,TACT,I,"T2")      $ (PACT_TO_I(TACT,I) and (NOT FNUT(I))) = -0.25;

(l. 92-93), and its calibration applies them per technology (supply/cal_pesti.gms l. 32-34):

    p_pestPar(runr,mCACT,pesModDis,A,"ApplPerHa")
       = Data(runr,mCACT,PESMODDIS,"y")*.001*(1+p_technFact(runr,MCACT,pesModDis,A))
       $ (p_technFact(runr,MCACT,"LEVL",A)*Data(runr,mCACT,"LEVL","y"))     ;

CAPRI's own calibration files show it (pmppar_21730LVdefaulta.gdx, LV000000 soft wheat PESTOF 0.3799 T1 against 0.2280
T2, every aggregate 1.25 / 0.75 times the mean), and the model's pesticide port reproduces them within 1e-9
(test_cal_pesti.py test_the_2030_calibration_inputs_and_terms_are_capris). So CAPRI's calibrated technology terms
absorbed a T1 - T2 pesticide cost D_cal = sum_i UVAG_i (ApplPerHa_i,T1 - ApplPerHa_i,T2) = 0.5 x Plantp_cost (within
1e-5 in all 4,913 region x crop cells with both technologies; LV000000 soft wheat 45.04 EUR/ha in CAPRI's 2030 money,
35.3 in the model's), which its Green Deal step (module off) no longer charges. The switch's calibration condition is
k' = k + plap_diff x P_b - D_cal, so its term in the step is plap_diff x (P_s - d_p) - D_cal; it was plap_diff x (P_s -
d_p), a push towards T2 of D_cal too much per unit of the mix column.

- **Effect:** the Green Deal's technology shift and, through the N need, the N-surplus dual (above); LV000000's soft
  wheat at CAPRI's prices (one unit): see the measurement below. Runs without the Green Deal group (the switch acts only
  in its solves) are not affected.
- **Fix (5 December 2026, local):** tools/build/build_plant_protection_capri_step_2030.py writes D_cal per region and
  model crop (plantp_cost_t1_t2_eur_ha, from pesticide_par_2030.csv's applications and unit values, level-weighted
  over CAPRI's activities); capri_mod/data/loaders.py loads it; policy._plap_cal_t1_t2 reads it and
  _plap_mix_capri_step subtracts it. A table without the column gives 0 (the former term). Test:
  test_greendeal_plap_mix_capri_step_adds_capris_t1_t2_cost (DE21 soft wheat: D_cal = 0.5 x Plantp_cost; the term
  with and without it). The DEP-51 row of the register corrected.
- **Status:** fixed (local, 5 December 2026); the EU effect (technology shift, the dual ratio) in the next cloud run.
- **Measured on the full EU (ckpt17, job q at 60e9b656, reported 6 December 2026):** the technology shift dS (T1's share
  less T2's, the model's 2 z / X against CAPRI's from its premium per ha; KB plans/validation/mix_ds_cmp.py, 2102
  region-crop cells) at CAPRI's: median -0.130 against -0.130, mean gap -0.017 (ckpt15r -0.062); soft wheat -0.168
  against -0.167 (ckpt15r -0.223), barley -0.245 against -0.242 (-0.304), grain maize -0.195 / -0.199, durum -0.452 /
  -0.413 (-0.504). K196's dual ratio (nsur_dual_ratio2.py, 214 units) 10% / 50% / 90%: 0.907 / 0.962 / 0.992 (ckpt15r
  0.834 / 0.922 / 0.974). The Green Deal against CAPRI's step (compare_capri_gd.py): the EU activities' mean gap 0.59
  -> 0.46 points, the EU area gap 1.93% -> 1.40%; 36 outer iterations (ckpt16 32).

<a id="k276"></a>
### K276: NL410000's 2030 baseline off CAPRI's calibration point (found 10 December 2026)

Found tracing K266's Dutch elasticities. In job t's full-EU run (ckpt20 at 99de0014, CAPRI's PMP terms) the 2030
baseline's activity levels equal CAPRI's 2030 reference levels (capri_data/validation/greendeal_2030/
capri_gd_effect.csv, ref) within 1% in 4,348 of the 4,355 crop cells above 0.5 thousand ha (the cattle's BULF rows
aside: CAPRI's BULF row is a herd in stock, K271). The seven others are all NL410000 (Noord-Brabant): fodder maize
43.36 against 44.89 thousand ha (-3.4%), other arable fodder 54.99 against 55.86 (-1.6%), sugar beet 11.50 against
12.32 (-6.6%), soft wheat 11.12 against 11.82 (-5.9%), potatoes 25.19 against 25.81 (-2.4%), grain maize 3.73 against
4.34 (-14.1%), barley 1.99 against 1.94 (+2.6%); also other cereals 0.31 against 0.36 (-15.3%) and set-aside -12.5%
below the 0.5 threshold. Its animals are about 1% above CAPRI's (fattening pigs 10,768 against 10,649 thousand head,
sows +1.2%, poultry +1.2%, suckler cows +2.6%). The region's crops lose about 5.3 thousand ha in all.

- **Effect:** NL410000's base point, and what responds from it: it holds 19% of the Netherlands' other cereals and 28%
  of its grain maize, so a part of K266's Dutch gaps (OCER 0.786, MAIZ 1.060) may come from here; the Green Deal's
  changes in the region
- **The first candidate, withdrawn:** the arable land rent at CAPRI's PMP step above the reported rent in NL41 (+32%,
  the PMP recipe's work of 9 December). With the land types held at the base, the crops' own arable dual is 565.17
  EUR/ha against the land market's 564.43, and the permanent crops' 17,420.78 against 17,420.82: the crop side and the
  land market agree at the base. Also not the cause: the manure trade's linear term (any value leaves the crops below the
  base), the entitlement row, the crop diversification rule, the land-use-change block (none at the baseline).
- **The cause (10 December 2026):** CAPRI's fertiliser timing on applied manure (FERTTIME, target N2OMAN; the model's
  option "mto", K228). At the calibration point its share is 0. With the project lead's calibration form
  (supply.fert_option_cal "capri", 30 November 2026) its linear term is CAPRI's beta, which carries no N saving
  (NMAN 0, envind/ghgMiti.gms l. 126-141), while in the model the option keeps manure N through the loss cascade. So
  at 0 its marginal value exceeds its marginal cost and the baseline takes it to its bound, 0.899 (CAPRI's own run with
  endogenous technologies, res_2_1730greendeal_refpol_endotech_all_ini, 0.893; K233). The region follows: mineral N
  bought 14.5 instead of 18.8 thousand t, manure N exported 1.1 instead of 8.6 thousand t, arable land 4.8 thousand ha
  to forest and other land, the crops lower, the pigs about 1% higher. Measured on the dumped NL410000 problem (scratchpad
  k276): with the option held at its calibration share the solution is CAPRI's 2030 point in every column (largest
  change 1e-3 thousand ha; mineral N 18,787 t); through the model's own path, with supply.fert_timing_manure false,
  NL410000's crops are all within 0.5% of CAPRI's 2030 levels.
- **CAPRI's own run moves the same way.** NL410000 in CAPRI's endogenous-technology run against its reference
  (res_2_1730greendeal_refdefaulta, which has no mitigation technologies in NL410000's data), and the model's baseline
  against the same reference:

  | % against the reference | SWHE | MAIZ | SUGB | MAIF | POTA | BARL | OCER | arable land | PIGF | SOWS |
  |---|---|---|---|---|---|---|---|---|---|---|
  | CAPRI, endotech_all_ini | -5.7 | -9.5 | -4.0 | -0.9 | -1.7 | +15.2 | +43.4 | -1.7 | +1.3 | +1.4 |
  | model, baseline (ckpt20's problem) | -5.4 | -12.8 | -6.1 | -3.1 | -2.3 | +2.3 | -14.2 | -2.5 | +1.1 | +1.2 |

  The direction and size agree for the main crops and the animals; barley and other cereals do not (both small in the
  region: 1.9 and 0.4 thousand ha). Elsewhere CAPRI's endogenous-technology run departs from its reference in 614 crop
  cells by more than 1% (Ireland's other arable fodder -22%), where the model's baseline stays at the reference: the
  model's baseline holds most options at their initial shares (the ammonia options without an incentive, K63), and
  moves the fertiliser options where the model's value of N is above CAPRI's price (the lead's form of 30 November).
- **Why it matters:** CAPRI's Green Deal pair (capri_gd_effect.csv) is its reference, without technologies, against a
  scenario with them active (NL410000's dataOut has the mitigation rows in the scenario, not in the reference). The
  model's baseline already holds the option's adoption in NL410000, so its Green Deal effect there leaves it out. And
  CAPRI's supply elasticities (p_elasSupp) are its calibration's, at the reference point: K266's four Dutch gaps are this
  issue (with supply.fert_timing_manure false, NL's 25 own-price pairs: 24 within 1%, rape 0.9885).
- **Decision for the project lead:** whether the 2030 baseline holds the fertiliser options (timing on manure, the
  inhibitors, the legume share, precision farming) at their initial shares, free in the scenarios, as CAPRI's reference
  has no technologies and its Green Deal scenario has them (and as K63 holds the ammonia options); or keeps them free
  in the baseline (the form of 30 November, reproducing the endogenous-technology run's shares, K233).
- **The decision (the project lead, 10 December 2026, 13:47):** "AS CAPRI": in a solve whose scenario has no
  %ghgAbatement% (the baseline's) the fertiliser options, the inhibitor on manure, timing on applied manure and the
  legume share stay at their initial share, 0 (CAPRI's 2030 reference has none); with %ghgAbatement% (the Green Deal and
  the carbon tax) they are choices, as before. New setting supply.fert_options_without_ghg_abatement (S616), "initial"
  by default, "free" the form of 30 November (capri_mod/supply/abatement._options_at_ini; applied on the simulation's
  problem only, so the calibration is the same either way).
- **Checks (10 December 2026, base-year-feed c5748359):**
  - NL410000's and NL420000's baselines through the model's path: every crop within 0.5% of CAPRI's 2030 levels.
  - The six-unit Green Deal pair with NL410000 (PT18, AT33, DE11, FR24, IR01, DK, NL41), held against free: the six
    other units' medians of |model - CAPRI| over their activities unchanged (within 0.02 points); NL410000's 5.31
    points against 6.23, its baseline at CAPRI's levels (largest crop gap 0.01%) against up to -18.5%; its Green Deal
    changes against CAPRI's: soft wheat +8.77% (CAPRI +8.84%; free +17.40%), sugar beet +5.86% (+2.29%; free +15.47%),
    grain maize +23.8% (+12.9%; free +50.4%), fodder maize +19.3% (+40.5%; free +24.6%).
  - The Dutch supply elasticities (supply_point_elas_check --ms NL --feed-bulks capri): all 25 own-price pairs within
    1% of CAPRI's (the largest gap 0.08%, other cereals).
  - Tests: test_manure_timing (the hold rule and the options' bounds), the fertiliser option and legume share tests.
- **Status:** **fixed** (10 December 2026).

<a id="k275"></a>
### K275: the urea share and the liming CO2 per hectare at the base year's literature values, not the run's year (found and fixed 9 December 2026)

Found checking K274's urea share against CAPRI. CAPRI's CO2 from urea is EMISCALC(RU, MCACT, A, "CO2UREA") =
NMIN x max(FracUseFert(MS, "ureum") - v_Miti(UreaSubst), 0) x 44/28 (envind/gases.gms l. 833), with FracUseFert the
run's year's share (envind/ammo.gms l. 535: TransCorrFertFactDeviation of the scenario year). The model's
crop_co2_coef.csv held the literature review's static share (dat/miterra/LitRev_inputs FracUseFert, which CAPRI's
urea substitution takes as its MaxShare, p_fracUseFert, envind/ammo_tech.gms l. 1874, l. 2354: right there) at every
year, and so did the urea substitution's correction of the CO2 (environmental_module: max(f - v, 0) / f with f the
literature's), so at full adoption the model's CO2 from urea fell to 0 where CAPRI's keeps the year's share less the
literature's (CAPRI's Green Deal run with endogenous technologies, res_2_1730greendeal_refpol_endotech_all_ini, soft
wheat's CO2UREA / NMIN / (44/28): CZ 0.1244 = 0.1404 - 0.016, AT 0.0619 = 0.0759 - 0.014, TUR 0.1833 = 0.2333 - 0.05,
DE 0 = 0.158 - 0.158). K93's reading of 29 October 2026 (the same run's CO2UREA booked under UreaSubst equals MINFER x
the literature's share x 44/28) took the part the option avoids at full adoption for the emission.

CAPRI's shares, from its own inputs: 2017 CAPREG's time series (results/capreg/Capreg_tseries/<CC>_17/FracUseFert,
equal to CAPREG's CO2UREA / NMIN / (44/28) in all 33 member states with a share: TUR 0.2632, FR 0.1005, CZ 0.1156), 2030
the simulation start sim_ini_21730's FracUseFert (equal to the 2030 reference's CO2UREA / NMIN / (44/28) in all 33:
TUR and the Western Balkans 0.2333, AT 0.0759, CZ 0.1404, NL 0.0258, RO 0.25, FR 0.0974). Against the literature table:
AT 5.4, CZ 8.8, NL 8.6, RO 5.0, the non-EU 4.7 times; DE, DK, ES, SI equal; SE, LT, MT and Norway 0 in CAPRI's data
(the literature table 0.001 for SE and Norway). The liming CO2 per ha of UAAR (DATA(RU, "UAAR", "CO2LIM"), gases.gms
l. 816) was also the base year's at 2030: CAPRI's 2030 reference has PL11 36.1 against 39.1 kg per ha, TR20 1.63
against 2.10, DE11 116.7 against 115.6.

- **Effect:** the reported CO2 from urea and liming (capri_mod/environmental: ghg._co2_coefs, GWPCO2UREA_,
  GWPCO2LIM_, EMISCALC_CO2UREA) at every year; not the urea substitution's bounds (right: CAPRI's p_fracUseFert); no
  effect on the solution without a tax on emissions.
- **Fixed (9 December 2026; capri-mod test/fixes-dec8):** tools/build/build_crop_co2_coef.py --year 2017 | 2030
  writes environment/crop_co2_coef_<year>.csv (SIM_YEAR_INPUTS and BASE_RUN_INPUTS): the urea share and the liming
  CO2 per ha from CAPRI's run of the year (above; --check compares the shares with CAPRI's CO2UREA / NMIN: none
  differs); the urea substitution's correction on the year's share (environmental_module, gases.py). The 2017 liming
  equals the old table within 3e-16. build_ghg_coefs_2017.py writes the methane tables only. A year without the file
  (2040, 2050) stops naming it, as its other inputs (the builder has no 2040 or 2050 sources yet).

<a id="k274"></a>
### K274: Turkey's national row TUR missed by two builders (found and fixed 9 December 2026)

Job r's Part C and the evening's measurement left Turkey's animal products off CAPRI's p_elasSupp: EGGS 0.63, POUM
1.24, SGMT 1.44, PORK 1.16, BEEF 0.97 of CAPRI's. EGGS and POUM are exactly 1 / CAPRI's real 2030/2017 unit value
ratio of Turkey (1.598 and 0.805, capri_price_ratios_2030.csv). The cause: livestock_product_value_by_market_coef.csv
had no value for any Turkish region (the only regions without), because tools/build/build_livestock_output_coef.py took
the member states' unit values from the '<MS>000000' rows of the CAPREG dumps and Turkey's is 'TUR' (sets.gms RMSSUP).
Without it _market_revenue_change (capri_mod/supply/regional_supply/regional_model.py) falls back to the base year's
MREV x the activity's own price change, so a Turkish animal's price response stayed at 2017 prices (and the projection
did not move Turkey's product values to 2030, capri_mod/projection/prices.py). The poultry unit ratios (model head per
CAPRI level: HENS 1000, POUF about 219) are every region's and not the cause.

The same row was missing in the PMP recipe's 2017 data (tools/build/build_pmp_recipe.py levels_2017, the region
pattern of eight letters): Turkey's crops had no member state unit values, took TOOU as revenue without costs and
without the technologies' yield factors, and 37 of the 52 terms outside 1% of CAPREG's were Turkey's (MAIF 0.88, OFAR
0.85, TR90's cereals).

- **Fixed (9 December 2026; capri-mod test/fixes-dec8):** both builders read TUR. livestock_product_value_by_market_coef.csv
  rebuilt: Turkey's rows filled (TR20 HENS.EGGS 13.59 EUR per head), every other region within 1e-12 of the committed
  file (the columns now in the builder's order; livestock_output_by_product_coef.csv and price_transmission_2030.csv
  rebuild within 1e-12 and were kept). Turkey's own-price elasticities (supply_point_elas_check.py --ms TU
  --feed-bulks capri, 12 regions, 601 s): all 32 within 1% of CAPRI's (EGGS 0.7856 / 0.7856, POUM 0.9401 / 0.9401,
  SGMT 0.4804 / 0.4804, PORK 0.9085 / 0.9086, BEEF 0.6585 / 0.6585; largest gap 0.08%, PULS), the 208 cross pairs
  correlated 1.00. The recipe's 2017 terms: only Turkey's changed, all 528 within 1% (largest 0.18%); 2017 99.9% of the
  12,200 pairs within 1% (before 99.6%), 2030 unchanged. capri_mod/tests/test_price_ratios.py
  test_every_sold_animal_product_has_its_value_per_market.
- **The urea share (9 December 2026, same cause):** tools/build/build_ghg_coefs_2017.py read the urea share of the
  member states' '<MS>000000' rows of FracUseFert.csv only, so Turkey's was 0 (its row TUR 0.05); it reads TUR now
  (crop_co2_coef.csv: only Turkey's urea share changed; the methane tables rebuild within 1e-12 and were kept). That
  table is itself not the share CAPRI's runs use for CO2UREA: K275.
- **The total product value per head (same cause):** livestock_product_value_coef.csv (the same function) had no
  Turkish value either; rebuilt alone (only Turkey's rows beyond 1e-12; read by the projection's price update and by
  capri_pmp's elasticity weights, not by the regional models' objective).
- **Searched for more (9 December 2026):** every region-indexed table of capri_data with a column empty in all twelve
  Turkish regions while more than 80% of the other regions have it (93 columns): besides the above, the crops Turkey
  does not grow in CAPREG's data (OCRO, OIND, NURS, FLOW, ROOF), the premiums of crops without PRME in Turkey, and
  options and terms CAPRI's own data hold no Turkish rows for (the soil carbon p_socData of rotational grazing and
  biochar; LEACHI of the 2030 reference, as for Norway; the winter cover's initial shares, EU only).
- **Left at 2017 (not Turkey):** nine paid-fallow terms 1/1.2 of CAPREG's (NL11, FI1A, IT33 exactly; capped terms of
  tiny levels). Giving paid fallow's single T1 CAPRI's +20% output factor (intens/techf.gms l. 84; capmod.gms l. 264
  puts fallow in TACT) closes them but moves seven 2030 fallow terms that match CAPMOD's exactly (ratios 1.04-1.20),
  so CAPREG and CAPMOD treat it differently; the code reason is not found yet and the factor is not applied.

<a id="k272"></a>
### K272: the milk sheep without milk saw no sheep meat price (found and fixed 9 December 2026)

Job r's Part C (the supply point elasticities of every region at 3001603b, plans/supply_elas/jobr in the knowledge base)
left the sheep and goat meat SGMT of six member states below CAPRI's p_elasSupp: NL 0.62, DK 0.82, IR 0.91, FI 0.91, SE
0.92, UK 0.96 of CAPRI's; in each the largest gap was the lambs' response to the SGMT price (NL -0.414 against CAPRI's
-0.168). Taken apart on NL (the regions' activity changes in the measurement's SGMT experiment, +1%): the sheep for
fattening SHGF +0.685%, the sheep and goats for milk SHGM 0.000% (+0.044% in the lambs' experiment).

The cause: _compute_net_revenues (capri_mod/supply/regional_supply/net_revenues.py) moved an animal's market products
by their price changes (_market_revenue_change, product by product from livestock_product_value_by_market_coef.csv) only
where CAPRI's market revenue MREV per head is > 0. CAPRI books no MREV for SHGM where they give no milk: in exactly
DK, FI, IR, NL, SE and UK (2017: the only activity and member states with a market product's value per head but no
MREV); their meat (SHGM.SGMT, NL110000 36.4 EUR per head) stayed at its base value. CAPRI values every output's net put
at its price, whatever MREV (supply/supply_model.gms l. 4635-4642, LINEAR_: v_netPutQuant(RUNR,OM_OBJE) x
DATA(MSACT,"UVAG",OM_OBJE,"Y")).

- **Fixed (9 December 2026; capri-mod test/fixes-dec8):** the market products' price change applies wherever the
  animal has them (_compute_net_revenues; _market_revenue_change keeps its fallback, MREV x the own price, where it has
  none, which is 0 with MREV 0); the accounts by item (_output_items) the same. Measured (the six member states,
  supply_point_elas_check.py --feed-bulks capri, 39 regions, 784 s): SGMT's own-price elasticity NL 0.5340 against
  CAPRI's 0.5346, DK 0.5476 / 0.5476, IR 0.6034 / 0.6034, FI 0.5324 / 0.5324, SE 0.5976 / 0.5977, UK 0.6196 / 0.6197;
  the lambs' cross elasticity NL -0.1679 / -0.1682, UK -0.4013 / -0.4011; the cross pairs with SGMT closer (UK's oats
  -0.0219 / -0.0217, before -0.0116). The six member states' own-price pairs 97.2% within 1% (141 of 145; before 93.1%, 135); the
  four left are NL's crops (OCER 0.79, BARL 0.95, POTA 1.03, MAIZ 1.06), another cause.

<a id="k271"></a>
### K271: CAPRI's aggregate rows BULF, HEIF, CACR against their split activities (found 8 December 2026)

Found comparing CAPTRD's base mean with CAPRI's 2017 results (K270): CAPRI's res_17 and its 2030 reference
(res_2_1730greendeal_refdefaulta) hold rows BULF, HEIF and CACR whose LEVL is not the sum of the activities CAPRI splits
them into (SplitActs: BULL/BULH, HEIL/HEIH; the calves CAMF, CAFF, CAMR, CAFR): Spain's ES42 BULF 27.36 (2017), 28.11
(2030) against BULL + BULH 138.3 and 142.2; Austria's AT12 HEIF 14.69 and 16.96 against HEIL + HEIH 23.83 and 25.18 (the
factors 1.155 against 1.057). CAPTRD's rows are the sums (its BASM BULF 138.29, HEIF 23.83), DCOW is DCOL + DCOH in both.
The model ties its heifers' and bulls' heads to CAPRI's rows (capri_level_ratio.csv: model heads over HEIF + HEIR, BULF;
the 2030 reference trajectory's HFRS factor HEIF + HEIR, K172), while codes/model_activities.csv names HFRS = HEIL + HEIH +
HEIR and BULF = BULL + BULH summed; so the reference's and the trend's heifer, bull and calf factors differ by more than
1% in about 140 (heifers) to 225 (calves' yields) regions. Open: which quantity CAPRI's rows are (CAPREG's herd in stock
against the activities' levels?) and which the model's heads follow; then one definition in both trajectories and in
model_activities.csv.

Traced so far (8 December 2026, the project lead: "where does it enter the coco?"): COCO knows the aggregates only
(DACT: DCOW, BULF, HEIF, GRAS; sets.gms l. 2279, DACT_TO_PACT l. 3084). Their national levels enter in COCO1,
coco/coco1_anim.gms l. 532-552: HEIF.LEVL = GROF.IHEI (the heifers produced) where COCO has no level, between the
heifers slaughtered SLGH.IHEI minus live imports and plus live exports; BULF the same with IBUL; HEIF.LEVL + HEIR.LEVL
then set GROF.IHEI (l. 573-588). The split is CAPREG's, capreg/split_acts_o.gms l. 32-64 (capreg.gms l. 1146): BEEF of
the high and low activities 1.2 and 0.8 times the aggregate's, and H.LEVL = F.LEVL x (F.BEEF - L.BEEF) / (H.BEEF -
L.BEEF) = F.LEVL / 2, L.LEVL = F.LEVL - H.LEVL; so at the split HEIL + HEIH = HEIF and BULL + BULH = BULF (DCOL, DCOH
halves of DCOW, l. 106-107). The departure of CAPRI's 2017 rows from the sums therefore arises after the split, in a
later CAPREG step (not found yet); CAPTRD's base mean keeps the sums.

What the rows are (measured 8 December 2026 on CAPREG's 2017 results of the 35 countries, the raw set's
capri/results/capreg/res_17<CC>/DATA2, and the 2030 reference's dataOut): a herd in stock. The rows' HERD equals the
split activities' HERD sum (sum of LEVL x DAYS / 365) in every region in 2017; their LEVL is about 0.768 x HERD for the
heifers (0.751-0.787 by region) and 0.906 x HERD for the bulls (0.871-0.977), in 2017 and 2030 alike, so the rows' LEVL
grows with the herd: within 1% of the members' herd growth in all 262 heifer regions and 96.3% of 269 bull regions,
against 12.6% and 16.4% within 1% of the members' level sums' growth (Austria's AT12 heifers: row 1.155, herd 1.157,
levels 1.057; HEIL's days 189.9 -> 214.9, HEIH's 396.2 -> 426.7). In CAPREG's code as in this repository's source tree
(capreg/def_eaa.gms l. 108, calc_aver.gms l. 390-391) the aggregate's LEVL would be the sum of the members' (LEVL is in
noCoefRows); the results do not show that, and the step that makes the rows herd-type is not found. CAPTRD's rows are the
level sums; CAPTRD holds no DAYS (so no herd growth of its own).

The model: its heifers' and bulls' heads are CAPRI's HERD (AT12 heifers 75.27 = HEIF HERD 19.13 + HEIR HERD 56.14; bulls
49.91 = BULF HERD), its level ratio (capri_level_ratio.csv) heads over the rows' LEVL (HEIF + HEIR; BULF). The 2030
reference trajectory's factors against CAPRI's own growth of the members: the heifers (HEIF row + HEIR LEVL) within 1% of
the herd growth in 22.6% of 270 regions (median 2.2%, at most 8.3%) and of the level sums' in 43.3% (median 1.25%, at most
23%); the bulls (BULF row) 96.3% of the herd's and 16.4% of the levels' (median 4.0%, at most 23.5%); the calves (the four
activities' level sum) 50% of the herd's (median 1.0%, at most 27.6%, MK). So the trajectory mixes the two quantities:
the heifers' factor adds a herd-type row and a level. For the project lead: one definition for the model's animals,
CAPRI's activity levels (its supply model's variable; the members summed, as model_activities.csv and CAPTRD have them;
the level ratio over the members' levels) or its herds in stock (the members' LEVL x DAYS; DAYS of the year from CAPRI's
reference, for a trend year from CAPMOD's days functions).

Decided (8 December 2026, 22:08, the project lead: "ok proceed" on the herd): the model's animals are CAPRI's stall
places (K180), so their factor is CAPRI's herd growth, sum over the animal's CAPRI activities of LEVL x DAYS, target over
base (captrd_import.DATA_HERD, trajectory_factors' days), in both trajectories, and the yield per head the yield x the
levels over the herd (the output per stall place). The days: CAPRI fixes them at the simulation start; sim_ini_21730's
DATA(RS, MAACT, "DAYS", "BAS") equals CAPREG's 2017 results in all 4,818 cells and its "Y" the 2030 reference's days in
all 4,810 (to 2.3e-7), so one extract serves both trajectories (tools/build/build_animal_days.py ->
capri_data/sources/raw/capri/results/simini/sim_ini_21730/animal_days.parquet); a year without CAPRI's simulation start
takes them from the port of create_sim_ini_gdx.gms (INDEPENDENCE_PLAN 1.4b). Where the days change (every animal but the
dairy and suckler cows, sows, laying hens and milk sheep, 365 days) the level and herd growth differ by more than 1% in
50-84% of the regions (bulls 84%, heifers 82%, broilers 77%, fattening pigs 69%, fattening sheep 60%, calves 50%; at
most 35%, the heifers' yield per head).

Built, not yet the default (8 December 2026): the trajectory builders' --herd-days (build_trajectory_capri_ref.py, also
year-general since, --sim; build_captrd_trajectory.py); without it they rebuild today's files byte for byte, with it the
2030 reference trajectory's animal factors move (median: heifers 2.2%, fattening pigs 2.2%, fattening sheep 1.7%,
broilers 1.4%, calves 1.0%, bulls 0.1%; yields per head bulls 3.6%, heifers 2.8%) and nothing else. The default waits
for the 2030 tables that divide by the trajectory's herd growth, which must be rebuilt in the same step or the 2030
totals leave CAPRI's: the ration factors per head (build_ration_trajectory_2030.py, both sources, K244), the young
animals of 2030 (build_young_animals_2030.py), the manure members (build_livestock_manure_2030.py) and the options'
member tables (build_supplement_effects.py, build_genetics_effects.py, build_lownfeed_effects.py,
build_supplement_fat.py); they read CAPRI's material kept outside the repository (capri_sources: the reference exports,
sim_ini's converted reference, CAPREG's base), not in the cloud session's reach. Then the pipeline's tasks take
--herd-days and the six-unit Green Deal pair and the 35 member states' elasticities measure it.

<a id="k270"></a>
### K270: the trend trajectory's per-activity medians and base (found and fixed 8 December 2026)

captrd_2030 (tools/build/build_captrd_trajectory.py, capri_mod/projection/captrd_import.extract_trajectory) is the model's
alternative 2030 trajectory from CAPRI's trend projection (CAPTRD results_1770, p_result, "series"). Its regional factors
are the model's rules, not CAPRI's: a region's own factor only where its 2017 value is at least 1.0 (MIN_BASE) and its
ratio within projection.captrd_factor_bounds [0.2, 5]; a 2030 value CAPTRD does not list (GAMS stores no zero) gives no
factor instead of 0; the model's composite activities have none (its heifers HFRS take CAPRI's HEIF alone, without HEIR;
the dairy cows' milk yield is not CAPRI's DCOW YILD). Everywhere else the per-activity median of the EU's regions. CAPRI's
CAPTRD projects every region (its regional trends, consistent with the member states'), so the median is a stand-in.

Measured at 2030 (8 December 2026, the projection's count, scratchpad k269feed/k270_size.py): 4,003 cells with a level at
the year: 3,028 crop areas (1,259 kha of 231,933), 491 herd cells (the heifers 2,765 of 21,174 thousand heads, 13%; the
laying hens 39,925 of 704,844, 5.7%), 484 yield cells; by crop, the pulses' area 9.9%, other oilseeds 13%, industrial crops
15%, nurseries 28%, flowers 32%, fodder roots 32%.

- **Rebuilt (8 December 2026; the project lead: "ok proceed"):** tools/build/build_captrd_trajectory.py extracts
  p_result from the raw set (capri/results/baseline/results_1770; kept as
  capri_data/sources/raw/capri/results/baseline/results_1770/captrd_series_levl_yild.parquet: LEVL and YILD, the series
  of 2030, 2040, 2050 and the base mean BASM) and builds the factors with the function of CAPRI's 2030 reference
  (capri_mod/projection/captrd_import.trajectory_factors, moved there from build_trajectory_capri_ref.py; capri_ref_2030
  rebuilt through it identical): every region's factor where the base is > 0, as it is; CAPRI's zeros; the model's
  composites (the heifers HFRS = HEIF + HEIR: before HEIF alone; the calves CALV = CAMF + CAFF + CAMR + CAFR, the
  model's members: before CAPTRD's own CACR row, another aggregate, Austria's AT12 365 against 228 thousand); the land
  types from CAPRI's land aggregates, ARAC and FRUN the sums of their crops (envind/calc_lulucf_carbon.gms l. 65-68,
  captrd_import.DATA_landUseAgg_LEVL; before, no land block). The band setting projection.captrd_factor_bounds removed.
- **The base (the project lead, 21:02, on the two 2017s differing: "ok, they have to agree"):** the first rebuild took the
  series' 2017, CAPTRD's single-year data (P_Data), of which only 57% of the levels were within 5% of CAPRI's 2017
  results, and left 232 cells without a factor. CAPTRD's base mean BASM (the same in every simulation year) is CAPRI's
  2017 results: equal to 1e-6 in 94.5% of 14,529 levels and 90.5% of 14,038 yields (Austria's AT12 soft wheat 179.194,
  Spain's ES42 dairy cows 25.153; ARAC as the sum of its crops 714.910 in both); the rest are the aggregate rows of K271
  (BULF, HEIF, CACR; DCOW's and GRAS's yields, which the model's composites do not take). And the series at 2030 is
  CAPRI's 2030 reference's level where CAPMOD takes it from the trend (AT12 soft wheat 161.700 in both). So the factor
  series 2030 / BASM on the model's 2017 data gives the trend's level, CAPRI's simulation-year rule
  (capmod/load_base_data_and_trends.gms l. 598-599: DATA(Y) = DATA(TRD) $ FROM_CAPTRD): the two forms agree. With it no
  cell is without its factor at 2030, so the projection stops on one as with the reference (the median fallback gone),
  and the trend's levels are taken as they are (projection_module: no land rescaling where the trajectory carries the
  land types; with them the rescaling would have moved the crops by 0.25% on average, at most 4.4%). Against CAPRI's
  2030 reference trajectory: 95% of the herd factors, 96% of the yield factors and all but one land factor within 1%;
  72%, 94% and 87% equal to 1e-6; the rest mostly the aggregates of K271. Guards:
  capri_mod/tests/test_trajectory_own_factor.py.

<a id="k269"></a>
### K269: stand-ins for missing country or regional values (found 8 December 2026)

The project lead (8 December 2026, 19:58-20:03): "why i read about proxy?", "what capri does?", "The median fallback is a
proxy. keep attention high", "unless capri does the same". CAPRI's prices are its member states' (DATA(MS, "UVAG",
product, "Y")) and its costs its regions'; a product a member state does not produce has no price and nothing needs one;
a price its market does not set is the base year's times inflation (capmod/inflation_and_trend_interpolation.gms
l. 69-72); its accounts cost bought feed at the feed inputs' own unit values (reports/calc_inc_indic.gms l. 33-37). It
fills nothing with a median or a mean across countries. The model's code searched for such fallbacks (medians, EU means):

- **The 2030 price ratios' EU median** (projection/prices.py: a member state's product without CAPRI's ratio took the
  EU member states' median): 278 member state x product pairs, none grown or sold at the 2030 baseline (in CAPRI's
  reference neither); removed: a missing ratio is none, and a caller keeping the 2017 value in the model's money follows
  CAPRI's rule above; the EU-wide producer prices stay at 2017 (the default of fallow and set-aside only, price 0).
  Guard: capri_mod/tests/test_price_ratios.py (every grown crop and sold animal product with its member state's ratio
  and its own regional price, or its main output's: NECR's OCRO).
- **The regional variable costs' EU mean** (supply/regional_supply/region_build.py _region_costs): no grown crop used
  it (the animals' cells, empty, are replaced by CAPRI's TOIN per model head, livestock_cost_coef); removed: the
  region's row only, a region without one stops, an activity with a base level and no cost stops (net_revenues).
- **Turkey's young-animal values per head**: the median of the other countries (K267's note); fixed.
- **The grass yields' dry matter share** (data/loaders.py): the regions' median for a region without its own; none
  without; removed (a missing share stops).
- **The trajectory's per-activity median growth factor** (trajectory.py factor: a region without its own factor took the median of the EU's regions; tools/build/build_trajectory_capri_ref.py builds each region's factor where CAPRI's 2017 value is > 0): first recorded as latent at the 2030 baseline, which was wrong for seven cells (the project lead told, 8 December 2026 20:40): the heifers' yield HFRS of Albania, Bosnia and Herzegovina, Montenegro and Slovakia's four regions took the median of CAPRI's fattening heifers' factors, 1.026. Those regions have CAPRI's replacement heifers HEIR alone (no HEIF, HEIL, HEIH in 2017 or 2030), so the model's heifers' yield there is HEIR's (tools/build/build_animal_yields.py, level-weighted over the members) and its factor HEIR's own, 1.0 (YILD 1000 in both years): the builder now writes it (15 rows of regional.csv added, nothing else changed). The herd table's COWS (dairy plus suckler cows, tools/build/build_capri_base.py) had no factor anywhere and stood at 2017 (factor 1.0; no model code reads it): it is the sum of the projected DCOW and SCOW since. With the project lead's "ok" (20:19: CAPRI's own regional factor everywhere, no threshold; stop where a grown cell lacks it) the projection with CAPRI's results of the year (capri_ref_*) stops on any cell with a level at the year and no factor of its region (projection_module.project_data, _check_no_factor, TrajectoryError; 119 NECR cells without a factor take CAPRI's 2030 yield, DATA_NECR_Y, so are not cells to grow): none at 2030. The trend trajectory keeps its median, counted: K270. Guards: capri_mod/tests/test_trajectory_own_factor.py; test_price_ratios.py's fixture (the 2030 projection) runs the check.
- **The bought feed's price change at 2030 in the cost tables** (projection/prices.py d_feed): the model's own construct,
  an EU cereal mix at each member state's cereal price ratios (until 8 December 2026 the EU median where the member state
  grows the cereal not: maize in CY, EE, FI, IR, LV, MT, NO; since, no change there) and an oilcake index, added to TOIN
  per head (livestock_cost_coef) and to the input cost table's FEED alike. In the default form (supply.animal_cost_form
  "capri") it cancels: the regional NLP takes the herd's FEED out of its linear term (regional_nlp/problem.py, feed_lin)
  and charges the ration (QUADRF_), and the income and the accounts put each fed herd's solved ration at the bulks' and
  the fodders' prices in place of the feed its margin carries (income_module.feed_by_animal, eaa.py), which is CAPRI's
  TOIN of the feed inputs at their unit values (calc_inc_indic.gms l. 33-37). Every held animal with purchased feed has
  a ration (2,726); so the construct reaches nothing in the default; it acts in the form "toin" only. (Recorded first,
  8 December 2026 20:10, as an open difference of the accounts: corrected the same evening after tracing it.)
- **Status:** resolved (8 December 2026, fixes-dec8): the stand-ins removed; the trend trajectory's medians K270.

<a id="k268"></a>
### K268: the feed energy bulk's 2030 price in Norway, Turkey and the United Kingdom (found 8 December 2026)

- **Found** by checking K267's kind of error on every price CAPRI's supply models hold (8 December 2026, 19:40; the
  project lead had asked whether register DEP-14 needs a fix): in CAPRI's 2030 Green Deal reference (dataOut, national
  rows) the supply balance's dual PSHW, the value the supply models held, equals the reported UVAG for every marketed
  crop and animal product within 0.5%; it differs for the young animals (K267), the fodders (by design, K213) and the
  purchased feed bulk FENE in Norway, Turkey and the United Kingdom. CAPRI's supply models price a bulk at DATA(MS,
  "UVAG", bulk, "Y") (LINEAR_, supply/supply_model.gms l. 4640-4643), started from the expected unit value UvagE
  (capmod/inflation_and_trend_interpolation.gms l. 54, 65) and moved by the Laspeyres index of its ingredients in a
  scenario (arm/set_prices.gms l. 376-412, DEP-14); UvagE = PSHW for every bulk and member state (within 1.5e-6). The
  model's rations took the reported UVAG (capri_price_ratios_2030.csv, projection/prices.py ration_bulk_price_index):
  FENE in the United Kingdom 364.73 against 144.39 EUR per t (x 2.53), Norway 191.48 against 146.71 (x 1.31), Turkey
  204.31 against 173.06 (x 1.18). (The United Kingdom's reported FENE UVAG grows from 2017 as its FCER's, x 2.3955
  both: a reporting value, not the supply models'.) The other four bulks and every EU member state: the same.
- **Fix (8 December 2026, fixes-dec8):** tools/build/build_feed_bulk_prices_2030.py writes
  trajectories/capri_feed_bulk_prices_2030.csv from the raw set's reference dataOut (kept extract
  sources/raw/capri/results/res_2_1730greendeal_refdefaulta/feed_bulk_prices.parquet; it stops where UvagE is not
  PSHW or the reported UVAG not capri_price_ratios'); ration_bulk_price_index takes ratio_uvage = UvagE 2030 / UVAG
  2017 / deflator (load_feed_bulk_prices). Tests: test_bulk_prices.py, test_feed_ration_duals.py (the rations' duals
  still CAPRI's within 4.2e-5: their rule takes FCER and FPRO).
- **Status:** closed (10 December 2026): in job t's full-EU Green Deal run (99de0014, ckpt20: activities 0.2 point and
  prices 0.3 point from CAPRI's step).

<a id="k267"></a>
### K267: the supply models' young animals at CAPRI's accounts' unit value, not its producer price (found 8 December 2026)

- **Found** taking K266's young-animal gaps apart. CAPRI's supply models value a young animal at DATA(MS, "UVAG",
  OMYANI, "Y") (LINEAR_, supply/supply_model.gms l. 4640-4643), which the simulation year starts from the trend's
  expected unit value (capmod/inflation_and_trend_interpolation.gms l. 54, 65: UVAGE) and moves with the market's
  producer price, additively (arm/set_prices.gms l. 49-51: + v_prodPrice - PPri), the producer price a relative
  margin on the market price (arm/market_model.gms PPri_, l. 3046-3058). In CAPRI's 2030 Green Deal reference that
  value is PPRI, equal to the supply balance's dual PSHW and to UvagE for every young animal and member state (PSHW
  within 1.2e-5; UvagE within 0.33%, the lambs). Its reported UVAG is another item, the accounts' unit value (EAAG /
  GROF): Austria's young cows PPRI 1418.04, UVAG 1206.31 EUR per head; Portugal's 2204.47 and 2702.69; Slovakia's
  3147.5 and 5959.8.
- **The model** took CAPRI's reported UVAG (capri_price_ratios_2030.csv, the factor to 2030 of the young-animal values,
  capri_mod/projection/prices.py apply_capri_prices) for the supply models too, and the lambs had no factor (YLAM was
  not in that file, so the base year's value at 2030). A market price change of x % moved the supply models' young
  animals by x % of UVAG instead of PPRI: Austria's young cows x 0.85, Portugal's x 1.23, the lambs by the base year's
  value. The response per euro was CAPRI's (the members' PMP terms, K266: the elasticities at CAPRI's unit values equal
  to 1e-4).
- **Fix (8 December 2026, fixes-dec8):** tools/build/build_young_animal_prices_2030.py writes
  trajectories/capri_young_animal_prices_2030.csv from the raw set's reference dataOut (kept extract
  sources/raw/capri/results/res_2_1730greendeal_refdefaulta/young_animal_prices.parquet): per member state and young
  animal the base year's UVAG, the 2030 UVAG and PPRI, ratio_ppri = PPRI / UVAG BAS / deflator (the supply models'
  factor, young_animal_value_factor) and ratio_uvag (the accounts': the young animals sold and bought in TOOU and TOIN,
  CAPRI's accounts at UVAG; equal to capri_price_ratios' real_ratio, checked by the builder). YOUNG_PRODUCTS gains the
  lambs. Tests: capri_mod/tests/test_young_animal_prices.py; supply_point_elas_check.py compares the experiment's unit
  value with the model's (PPRI).
- **Turkey's values per head (found with it, fixed 8 December 2026):** the young-animal tables' values per head are
  the country's base year UVAG (tools/build/build_young_animals.py), read from CAPRI's 2017 dumps by a pattern of
  8-letter regions, which missed Turkey's national row TUR: Turkey's regions held the median of the other countries
  (piglets 25.4 against CAPRI's 40.6 EUR per head, young cows 1314 against 1770, lambs 11.2 against 13.3). The builder
  reads TUR now; its --national-values step set the values without the dumps (not in the project's sources since the
  container's reset) from CAPRI's 2030 reference's base year UVAG (the K267 extract), stopping unless every other
  country keeps its value (all did); tools/build/build_young_animals_2030.py rerun on the raw set's sim_ini_21730 DATA
  reproduced every other row of the 2030 tables. Test: test_young_animal_prices.py (every region's value its country's).
- **Measured (8 December 2026):** Portugal, Austria and Malta in CAPRI's form (supply_point_elas_check.py --feed-bulks
  capri): all 77 own-price pairs within 1% of CAPRI's p_elasSupp (84.4% before), the 21 young animals' to 1e-3 (Austria's
  young cows 1.007, CAPRI 1.007; Portugal's 1.212, 1.212; the lambs 0.074, 0.130, 0.035 as CAPRI's); cross-price same
  sign 100%, correlation 1.00 (KB plans/supply_elas/k267/). The six-unit Green Deal pair (PT18, AT33, DE11, FR24, IR01,
  DK00; 077856b9 against K265's run): both converged in 21 loops, no relaxed regional NLP; the activity levels at the
  base identical, the base MGVA within 0.05% (the lambs in the accounts at CAPRI's 2030 UVAG); compare_runs.py's
  indicators within 0.05 point; the cattle's scenario changes within 1.4 points (AT33 suckler cows +12.1% against
  +13.6%, PT18 calves -13.1% against -12.1%, bulls -13.9% against -14.7%); the EU young-animal price ratios lambs 1.731
  against 1.694, young bulls 1.132 against 1.123, young cows 1.132 against 1.127, female calves 1.830 against 1.836
  (KB plans/supply_elas/k265/gd_pair/cmp_k267.out). The full EU in the next cloud job.
- **Status:** closed (10 December 2026): in job t's full-EU run and measurement (99de0014): the young animals'
  own-price elasticities 245 of 245 within 1% of CAPRI's; ckpt20 0.2 point from CAPRI's Green Deal step on the
  activities.

<a id="k266"></a>
### K266: supply point elasticities outside the agreed tolerance after K265 (found 8 December 2026)

The tolerance (the project lead, 8 December 2026, "ok" to: "1% for the pairs where the model and CAPRI use the same
terms, with each remaining gap explained in KNOWN_ISSUES"): |model / CAPRI - 1| < 1% on CAPRI's 2030 p_elasSupp
(tools/check/supply_point_elas_check.py, TOL; the 5% and 25% shares it prints are reporting bands chosen on 6
December 2026, not a tolerance). After K265's fix (fixes-dec8 11dacc1), Portugal, Austria and Malta: 61 of 77 own-price
pairs within 1% (79.2%); outside it:

| member state | product | CAPRI | model | ratio |
|---|---|---|---|---|
| AT | YCOW | 1.007 | 0.856 | 0.851 |
| AT | MAIZ | 1.286 | 1.216 | 0.945 |
| MT | YCOW | 0.922 | 0.879 | 0.954 |
| AT | YBUL | 1.485 | 1.427 | 0.961 |
| MT | BARL | 0.863 | 0.830 | 0.961 |
| MT | YLAM | 0.035 | 0.034 | 0.966 |
| PT | MAIZ | 7.605 | 7.397 | 0.973 |
| AT | YHEI | 1.394 | 1.372 | 0.984 |
| AT | BARL | 2.817 | 2.787 | 0.990 |
| MT | YBUL | 1.565 | 1.596 | 1.020 |
| AT | YLAM | 0.074 | 0.077 | 1.049 |
| PT | YLAM | 0.130 | 0.136 | 1.050 |
| MT | YHEI | 1.478 | 1.578 | 1.068 |
| PT | YHEI | 1.461 | 1.624 | 1.112 |
| PT | YBUL | 1.645 | 1.963 | 1.193 |
| PT | YCOW | 1.212 | 1.486 | 1.226 |

- **Known before K265:** Austria's maize was 4% below CAPRI's (1.231 against 1.286) and its young cows 15% below with
  the yields held (K264); the young animals' elasticity is CAPRI's (net supply + 2 use) / 2 form (hessian.p_netPutElas).
- **The crops (8 December 2026): the experiment's form.** Lower Austria's maize experiment taken apart (scratchpad
  k265 decomp.py): the animals fell with the maize price (poultry, hens, pigs), as the measurement moved the supply
  models' feed bulk prices with the product (CAPRI's set_prices.gms average), where CAPRI's experiment changes the
  product's price alone (calibrate_supply.gms l. 193-198) and measures each bulk in an experiment of its own (l.
  474-478). Measured in CAPRI's form (market.hessian_feed_bulks "capri", supply_point_elas_check.py --feed-bulks capri;
  the default stays the model's form, registered DEP-65): every crop of PT, AT, MT within 1% of CAPRI's (maize AT 1.286
  / 1.286, PT 7.60 / 7.61; barley AT 2.817 / 2.817, MT 0.86 / 0.86); 65 of 77 own-price pairs within 1% (84.4%),
  cross-price same sign 100% (KB plans/supply_elas/k265/capri_form_PT_AT_MT_a0c7615.out).
- **The young animals** (12 pairs, model / CAPRI): YCOW AT 0.856 / 1.007, MT 0.879 / 0.922, PT 1.486 / 1.212; YBUL AT
  1.427 / 1.485, MT 1.596 / 1.565, PT 1.963 / 1.645; YHEI AT 1.372 / 1.394, MT 1.578 / 1.478, PT 1.624 / 1.461; YLAM
  within 5% on values of 0.03-0.14. Both signs by member state; the base balances equal CAPRI's (Austria's young cows
  -18.92 thousand head net, 187.12 used).
- **The young cattle (8 December 2026, 17:40): CAPRI's experiment at other unit values** (read on: the cause is the
  model's, K267). Taken apart on Austria (scratchpad
  k266 decomp_yani.py, show_yani.py: the model's herds, cattle split columns and young-animal balances per region; the
  model's elasticities reproduced to the third digit): the model's young cattle respond as CAPRI's PMP terms imply at
  CAPRI's 2030 unit values (yani_pmp_only.py: the members' terms of pmp_capri_2030_cattle_members.csv, no constraint, dx
  = dm / q: AT YCOW 0.858, YHEI 1.374, YBUL 1.429; PT 1.504, 1.626, 1.966; the model 0.856, 1.372, 1.427; 1.486, 1.624,
  1.963). CAPRI's own experiment held other unit values: its p_hessNqSupp divides the net put's change by DATA(MS,"UVAG",
  j,"Y") (calibrate_supply.gms l. 443-452) and its p_elasSupp by the mean of supply and use (reporting.gms l. 97-100),
  so the two parameters of the same experiment give the DATA unit value it held (p_inflationFactor 1.2772 from the
  beef, calves' and other columns, as the model's 2030 deflator). AT YCOW 1418.0 EUR per head against the 2030 UVAG of
  CAPRI's calibration run (dataOut) 1206.3 (x 1.1755), YHEI x 1.0159, YBUL x 1.0403; PT x 0.8157, 0.8995, 0.8380; MT
  x 1.0480, 0.9365, 0.9808; the calves, piglets: x 1.0000. The model's elasticity at the experiment's unit value (the
  model's x the ratio; the supply models' response is linear in the price change) equals CAPRI's in all 9 young-cattle
  pairs to 1e-4 (and the cross-price pairs in those columns, e.g. YHEI's row at the YCOW price AT -0.449 x 1.1755 =
  -0.528, CAPRI -0.528). The model's calibration point holds CAPRI's 2030 UVAG, the values CAPRI's Green Deal reference
  run reports (res_2_1730greendeal_ref: AT YCOW 1206.31) and its supply models start from (arm/set_prices.gms l. 49-51:
  UVAG moves with the market's young-animal price from there); where CAPRI's calibration took its 1418.0 from is not
  traced. supply_point_elas_check.py prints both unit values and the model's elasticity at the experiment's one
  (capri_yani_price_points; test_yani_price_point.py); with it 74 of 77 own-price pairs of PT, AT, MT within 1%.
- **The cause (8 December 2026, 18:20): the model's young-animal value, K267.** The experiment's unit value is CAPRI's
  expected unit value UvagE, the value its supply models hold: in the 2030 Green Deal reference PPRI = PSHW (SUPBAL_'s
  dual) = UvagE, 1418.04 for Austria's young cows, while the reported UVAG (1206.31) is the accounts' (EAAG / GROF). So
  the model's supply models valued the young animals at the wrong item of CAPRI's, and the market's young-animal price
  changes reached them by x % of it (CAPRI: x % of PPRI, arm/set_prices.gms l. 49-51). Corrected by K267; the "not
  traced" above is answered (inflation_and_trend_interpolation.gms l. 54, 65).
- **The lambs** (YLAM, 3 pairs): the model's lambs carried no 2030 factor (YLAM was not in the price ratios), so their
  base year's value at 2030 (Austria 9.01 EUR per head against CAPRI's 8.58 in 2017 money); at the model's own value
  the lambs' elasticity is CAPRI's (AT 0.0771 x 8.587 / 9.010 = 0.0735, CAPRI 0.0735). (A first reading here, the
  model's sheep above CAPRI's PMP terms, took the fattening sheep's term per CAPRI head as g / x without the level
  ratio, build_animal_pmp_capri_2030.py g = h X / (r f): withdrawn.) Fixed by K267.
- **Status:** narrowed (10 December 2026): job t's measurement of the 35 member states (99de0014, Part C): 98.2% of
  the own-price pairs within 1% of CAPRI's, 17 outside: Turkey 5 (fixed since by K274, its 32 pairs within 1% locally),
  the Netherlands 4, Montenegro 5, Germany 3, not yet traced; measured again locally on test/fixes-dec8 (10 December,
  supply_point_elas_check --ms NL,MO,DE --feed-bulks capri): the same 12 values (NL OCER 0.786, BARL 0.950, POTA
  1.034, MAIZ 1.060; MO's five cereals 0.954-0.983; DE MAIZ 1.017, OCER 1.049, RAPE 1.057), the young animals all
  within 1%. The Dutch base point is not CAPRI's in one region: NL410000's 2030 levels are off CAPRI's (K276: other
  cereals -15.3%, grain maize -14.1%; the only region of 4,355 crop cells), so a part of the Dutch gaps may come from
  there. Traced (10 December 2026): the four Dutch gaps are K276, the baseline's adoption of fertiliser timing on applied
  manure in NL410000. Measured again with supply.fert_timing_manure false (supply_point_elas_check --ms NL --feed-bulks
  capri): BARL 0.9992, MAIZ 1.0000, OCER 0.9987, POTA 1.0001; 24 of NL's 25 own-price pairs within 1%, rape 0.9885 (1.0825
  against 1.0952; 0.9995 with the option). With K276's fix (the options held outside %ghgAbatement%, the default since
  10 December): all 25 within 1% (the largest gap 0.08%). Montenegro's five and Germany's three not yet traced. Before:
  the crops by DEP-65 (a measurement choice), the
  young animals fixed by K267; in CAPRI's form all 77 own-price pairs of PT, AT, MT within 1% (K267).

<a id="k265"></a>
### K265: the arable crops respond more to their own price than CAPRI's supply models (found 6 December 2026)

Found by the independence plan's supply point elasticities (K264's measurement in CAPRI's form; KB
plans/SUPPLY_POINT_ELASTICITIES_PLAN_2026-12-06.md, plans/supply_elas/). The model's point elasticities of its 2030
baseline (CAPRI's own PMP terms, supply.pmp_source "capri") against CAPRI's 2030 p_elasSupp (the raw set's 35
supply_elas_2_1730<CC>defaulta files): 959 own-price pairs, 69.0% within 5%, 93.8% within 25%; cross-price same sign
98.4%. The fruit, vegetables, wine, meats, eggs and most young animals at CAPRI's; the arable crops above it: 71% of
301 pairs above +5%, 1% below -5% (median ratios: oats 1.16, other cereals 1.17, pulses 1.12, barley 1.11, potatoes
1.11, rye 1.10, maize 1.06, soya 1.06, rapeseed and sunflower 1.01). The cereals', pulses' and potatoes' median ratio
by member state: AT 1.02, IR 1.03, BL 1.06, DE 1.07, FR 1.07 ... IT 1.20, EL 1.23, PT 1.34, CY 1.42, MT 1.98; the
oilseeds at 1.00-1.02 but SI (1.35) and LT (1.13).

- **Ruled out first:** the yields (held in the experiments, K264); the feed bulks' prices (Portugal with the bulks
  held: unchanged); the calibration point; the price transmission (K169); the model's data for Alentejo's crops
  (yields, levels, prices equal CAPRI's 2030 reference); the PMP terms (the model's NLP reproduces the response CAPRI's
  own terms imply with the land fixed, barley 5.58 against 5.78 analytically, CAPRI reporting 3.80).
- **Cause (8 December 2026):** CAPRI's SUPBAL_ sells an output's production less the seed and losses its farms keep
  "in constant proportion", production x (1 - p_onFarmShare) (supply/supply_model.gms l. 4606-4609), p_onFarmShare =
  (SEDF + SEDM + LOSF) / GROF of the member state at "CUR" (supply/pmp.gms l. 41-49, def_start_value_and_data.gms l.
  27-35); LINEAR_ values that net put at UVAG (l. 4642). The model's margins valued yield x price, so a price change
  moved a crop's margin by 1 / (1 - p_onFarmShare) times CAPRI's. On the 35 member states' pairs: log(model / CAPRI)
  against log 1 / (1 - s), correlation 0.991; the model's elasticities x (1 - s): within 5% of CAPRI's 23.9% -> 95.8% of
  285 crop pairs with a share, within 25% 86.3% -> 100% (Portugal's barley, s 0.325: 5.60 x 0.675 = 3.78, CAPRI 3.80;
  Malta's, s 0.546: 1.87 x 0.454 = 0.85, CAPRI 0.86).
- **Fix (fixes-dec8 11dacc1):** CAPRI's p_onFarmShare of every output per member state at the run's year
  (tools/build/build_onfarm_share.py; supply/onfarm_share_<year>.csv), on every output value in the objective
  (RegionalSupplyModel._netput_share and _onfarm_value: the crops' revenue, the yields' price response, the pesticide
  loss, the organic yield gap, the technology mix, the animals' market products, the dairy and cattle splits, the
  genetics' milk; equations/supply_model/markets.py SUPBAL_netPutShare); CAPRI's NEG_OUTPUT (a share above 1: the crop
  fixed, prep_sim.gms l. 338-349; only Slovenia's sunflower at the base year); the market supply Hessian's yield term on
  the net put (calibrate_supply.gms l. 446-455's v_netPutQuant). The income keeps CAPRI's TOOU, the whole production
  (DATA_MGVA's TOOU_ONFARM; the accounts' items and the pesticide module's output change at their whole value). The
  market's quantities were the net put already (CAPRI's PROD / GROF at the calibration point, bridge._marketed_supply).
- **Measured after the fix** (tools/check/supply_point_elas_check.py --ms PT,AT,MT; KB plans/supply_elas/k265/): 77
  own-price pairs, within 5% of CAPRI's 90.9% (75.0% before), within 25% 100% (92.1%), median ratio 1.00; barley PT
  3.76 (3.80), AT 2.79 (2.82), MT 0.83 (0.86); cross-price same sign 99.6%. Left: maize 3-5% below CAPRI's (PT 7.40 /
  7.61, AT 1.22 / 1.29) and the young cattle in Portugal (YCOW 1.49 / 1.21, YBUL 1.96 / 1.65): not this issue.
- **What it changes:** the regional supply models' response to every price change of a crop with seed and losses
  (cereals, pulses, potatoes; milk and sheep and goat milk through their losses); the market supply Hessian.
- **The six-unit Green Deal pair** (PT18, AT33, DE11, FR24, IR01, DK00; the fix 11dacc1 against f4278a7, 8 December
  2026): both converged in 21 loops without a relaxed regional NLP; the baselines' activity levels and MGVA identical
  (the calibration; the income adds the on-farm use back as CAPRI's TOOU); compare_runs.py's indicators within 0.1 point;
  the prices' scenario changes within 0.02 point; the crops' scenario changes within 1.8 points, the largest in
  Portugal (other cereals +178.3% against +176.5%, potatoes -45.3% against -44.0%, barley +3.3% against +4.1%). The
  Green Deal moves these crops mostly through its policies' shocks, the prices within +-1.3% (KB
  plans/supply_elas/k265/gd_pair/).
- **Status:** closed (10 December 2026): job t (99de0014) measured the 35 member states' point elasticities with
  CAPRI's terms (Part C): 98.2% of the own-price pairs within 1% of CAPRI's p_elasSupp (57.9% on 6 December); its Green
  Deal run ckpt20 0.2 point from CAPRI's step on the activities, 0.3 on the prices. The pairs still outside 1%: K266.

<a id="k264"></a>
### K264: the market supply Hessian's price experiments let the yields respond (found 6 December 2026)

Found by the independence plan's supply point elasticities (KB plans/SUPPLY_POINT_ELASTICITIES_PLAN_2026-12-06.md).
CAPRI's price experiments on its calibrated supply models change the products' prices alone (supply/calibrate_supply.gms
l. 193-198, p_uvagScens); its endogenous yields (supply/endog_yields.gms) act between a simulation's iterations, not in
the experiments; it adds the yields' response to the Hessian's diagonal as p_yieldElas x v_netPutQuant / UVAG (l.
446-455), and its point elasticities p_elasSupp are without it. The model's measurement (coupling/hessian.py,
_market_supply_hessian) re-solves the regional models at the shocked price, and each regional solve applies the yield
response to its price (supply/policy.py apply_yield_price_response, regional_supply/solve.py): the experiments took the
yields' response and the area's response to the yields' extra revenue.

- **Effect (Austria, the 2030 baseline, CAPRI's own PMP terms; tools/check/supply_point_elas_check.py against CAPRI's
  2030 p_elasSupp, the raw set's supply_elas_2_1730ATdefaulta):** own-price point elasticities within 5% of CAPRI's in
  17 of 28 products; the cereals, oilseeds and potatoes 8-37% above CAPRI's (barley 3.65 against 2.82, maize 1.73
  against 1.29, potatoes 2.67 against 1.95); the cross-price elasticities within 10% in 93 of 204 pairs (46%). The
  Hessian's diagonal for these crops 7-17% above CAPRI's form (soft wheat 2,007 against 1,776 kt per unit of the price
  ratio; other cereals 7%, oats 17%; rye 1% below), the largest cross terms among them 14-16% larger in size; the
  other rows unchanged.
- **Fix (6 December 2026, local):** market.hessian_yields "capri" (settings S614, the default): the yields held in the
  measurement's base re-solve and experiments (RegionalSupplyModel.hess_fixed_yields), CAPRI's yield term added to the
  diagonal (hessian.p_hessNqSupp_yieldElas: p_yieldElas x the share of the row's price change x the crop's own
  production; durum in wheat's row with half), the point elasticities stored beside the cached Hessian without it
  (hessian.p_netPutElas, <key>.elas.parquet, res.market_supply_elas). "endogenous" keeps the measurement of before. Austria:
  24 of 28 within 5%, all within 25%; the cross-price elasticities within 10% in 149 of 204 pairs (73%). The
  experiment with the yields patched away (scratchpad elas/fixed_yields.py) and the setting give the same
  elasticities.
- **Left (Austria):** pulses +12% (no yield elasticity in CAPRI's either), potatoes +10%, soya +6%; the young cows'
  net balance -15% (0.86 against 1.01), young bulls -4%; the maize price's cross effects on the meats (beef x maize
  -0.063 against -0.004): the model's experiments move the feed bulks' prices with the products' (the bulk price as
  CAPRI's Laspeyres index of the market prices, DEP-14), CAPRI's hold them (its bulks have their own columns, l.
  474-478). The 35 member states on the cloud.
- **What it changes in a run:** the market's anticipation of the crops' supply response (6-14% lower on the
  diagonal for Austria's crops, 11% at the median). CAPRI's market supply functions are recalibrated to the supply models in each iteration
  (simu_calibration_to_supply.gms), so the Hessian acts on the path; whether the converged point moves beyond the stop
  rule's tolerance is for the Green Deal run to show, before dev.
- **The six-unit Green Deal pair (6 December 2026, 817ae12, scratchpad k264gate: CY, MT, EE, SI, DK, SK01; the
  same commit with market.hessian_yields "endogenous" and "capri"):** 21 iterations both (811 s, 819 s); every result
  within 9e-4 relative among values above 1e-2 (the largest Cyprus's manure trade 141.34 against 141.22 and its
  MTRADE; production, activities and prices within 3e-5). Six small units weigh little in the EU market, so the
  full EU's path is still to see (the next cloud job before a dev merge).
- **Status:** ported (local, 6 December 2026); no change on six units; the full EU in the next cloud job.

<a id="k263"></a>
### K263: the PMP recipe on CAPRI's 2030 reference results, not on its calibration point (found 6 December 2026)

Found in the PMP check (KB plans/PMP_CHECK_2026-12-06.md). tools/build/build_pmp_recipe.py computed the 2030 terms
on CAPRI's 2030 Green Deal reference results (the only 2030 point in hand until then). CAPRI computes them on its
baseline calibration of the supply models (supply/calibrate_supply.gms, prep_cal.gms: DATA(..., "Y")), whose unit
values differ from the reference's simulated ones: the fodder (Italy: grass 14.8 against 5.8 EUR/t) and the young
animals, which CAPRI's calibration takes from the market model's calibrated point (p_uvagStore of
baseline/data_uvag17<SIM>defaulta, set by capreg/price_yani.gms in the market's calibration; capmod/
inflation_and_trend_interpolation.gms l. 40-54). Fallow took the premium-eligible technology T1 alone everywhere, where
CAPRI splits it as the other activities outside the regions where premiums pay it (policy/calc_mtr.gms l. 765-793:
Norway, Turkey and the Western Balkans in CAPRI's 2030 and 2040 terms).

- **Effect:** supply.pmp_source "recipe" only (the default reads CAPRI's terms). The recipe's 2030 terms within 5% of
  CAPRI's in 89.1% of 11,918 region x activity pairs.
- **Status:** fixed for the calibration point, the young animals and fallow (6 December 2026, CAPRI's 2030 calibration
  runs as they come with the star-3.0 distribution, uploaded by the project lead, now on the raw set):
  build_pmp_recipe.calibration_point reads the calibration runs
  (res_2_1730cap_after_2014_cal<CC>defaulta), the cells they do not report (the land types' levels) from the reference,
  the young animals' unit values from p_uvagStore, the rents by build_land_rents.rents on that point; fallow's
  technologies by its premiums at the point. The recipe's terms within 5% of CAPRI's: 2030 96.2%, 2017 99.7% (and with
  the check's script on CAPRI's 2040 and 2050 points 96.5% and 97.0%). The model-form files rebuilt
  (pmp_recipe_2017/2030.csv, the animal files, the recipe columns of the cattle and dairy intensity). The 2030 table of
  CAPRI-region rents (land_rents_capri_2030.parquet), read by nothing since, removed.
- **Then (6 December 2026, 00:40-01:30):** the arable rent CAPRI's PMP terms see, DATA(r, "ARAB", "d_area", "Y"):
  the ARAC and FRUN rents weighted by their levels (supply/cal_land_nests.gms l. 238-243, Trustee land), left at 99% by
  the land supply calibration's 1% experiment (l. 977: data(r, "arab", "d_area", "y") = 0.99 x its "cal" value; only
  the market land types are restored, l. 1011; cal_land_nests runs inside prep_cal.gms, l. 32, before the PMP terms,
  l. 185). It enters the crops' fallback margin and the missing group diagonals: set-aside (VSET 92% -> 98% within 5%)
  and the crops of the Netherlands are exact with it, the group diagonals 97.7% -> 99.5%. Energy crops (NECR) take
  FRUN's rent (cropC_to_landAgg, sets.gms l. 2951-2958): 5% -> 100%. Grass's linear term carries the greening dual of
  permanent grassland, |d_area(ARAB) - d_area(GRAS)| (prep_cal.gms l. 116-131): the median of GRAE's ratio 1.09 ->
  1.00. Both rules at the simulation year only (CAPMOD's calibration; at 2017 the recipe meets CAPREG's terms without
  them: 99.7%, 97.6% with them). Within 5%: 2030 97.8%, 2040 98.2%, 2050 98.6% (the check's script), 2017 99.7%.
  CAPRI's own code note: the arable rent left at 99% by an experiment that is not undone looks unintended in CAPRI;
  the recipe follows it, as the terms it checks against carry it.
- **Open:** grassland (2030: GRAE 34%, GRAI 71% within 5%): the median right, the spread by country (the greening
  dual fits Belgium and France, not Ireland or Slovakia). CAPRI's own linear terms and revenues at the PMP step
  (p_linObjeCont, p_revenues, p_dualGreening of prep_cal.gms) are in no file in hand.

<a id="k262"></a>
### K262: the PMP recipe rebuilt without CAPRI's PELA estimates (found 6 December 2026)

Found in the PMP check of the independence plan (KB plans/PMP_CHECK_2026-12-06.md). tools/build/build_pmp_recipe.py
takes the fallback slope's elasticity from CAPRI's estimates PELA(r, a, a, 2004) (dat/estnlp/results.gdx; p_pelaEst of
define_pmp_terms.gms) where an activity has no estimated slope, read from a gdxdump under capri_sources (pmp2030/
estnlp_results_PELA.txt). The dump was a link into a scratch folder since cleaned; pela_2004() returned nothing where
the file was missing, and the rebuild of K256 (4 December 2026, 97dbe31) wrote recipe_2017/2030_quad_techn with CAPRI's
assumed elasticities in place of the estimates: 872 terms of the 2030 table changed, all on member-state rows, up to
x5.4 (IR000000 RAPE, BG000000 OFAR, DE000000 SUNF, IR000000 POTA).

- **Effect:** the source tables recipe_2017/2030_quad_techn only. The model's inputs did not change: rebuilt from
  either table, pmp_recipe_2017/2030.csv, their animal files and the intensity splits are the same (the transfer tools
  take the regional units' terms, the changed ones were member-state rows); the default "capri" reads CAPRI's terms.
- **Status:** fixed (6 December 2026). The project lead uploaded CAPRI's dat/estnlp/results.gdx; converted
  (tools/build/convert_capri_gdx.py) and published on the raw set (capri/dat/estnlp/results: VA, VB, VD, PELA,
  PELAGRP; its VD equals the repository's estnlp_vd within 4e-12, its PELA at 2005 the 2017 elasticity file within
  1e-13). build_pmp_recipe.pela_2004 reads PELA there and stops where it finds none. Rebuilt, the recipe's tables equal
  those of before 4 December within 5e-15 (2017 and 2030), so the change of 4 December was the lost PELA alone.
  The pipeline's trace does not list the raw-set file (read through the Hugging Face cache, outside the repository).
- **The check's other results (the same KB note):** the recipe reproduces CAPREG's base-year terms (99.5% of 12,200
  pairs within 5%); on CAPRI's own calibration points (its supply calibration runs on the raw set, 2030's uploaded by
  the project lead on 6 December) 93.2% at 2030, 93.8% at 2040, 94.9% at 2050; at 2030 89.1% on the 2030 reference's
  results (its fodder prices are not the calibration's). Left: young-animal raising, grassland, fallow outside the EU (CAPRI's two technologies there), energy
  crops, set-aside.

<a id="k261"></a>
### K261: the options on applied manure weighted by CAPRI's 2030 animals where CAPRI weights by the base year's (found and fixed 5 December 2026)

Found porting K253 (the base year's counterparts): tools/build/build_fert_side_effects.py weighted the literature
effects of the inhibitor on manure and of fertiliser timing on manure (NITR_INH_MAN, FERTTIME_MAN: N2OAPP, NOXAPP,
NH3APP, NO3MRUN, NO3MLEA) over the region's animals by MANN x LEVL of CAPRI's 2030 run ("Y"), where CAPRI's
envind/ghgMiti.gms l. 557-565 weights by the base year's, data(rs, maact, "mann", "bas") x data(rs, maact, "levl",
"bas"). The builder's docstring recorded it as a departure (against CAPRI's reference, N2OAPP and NOXAPP a median 0.0009
apart, at most 0.034; NO3MLEA at most 0.011).

- **Fix:** the weights of the base year, CAPREG's 2017 LEVL and MANN (capri_mann_days_2017.csv, K253; CAPRI's DATA at
  "BAS" equals them within 4e-15). Against CAPRI's p_ghgMiti othImpact of its ini reference
  (res_greendeal_refpol_endotech_all_ini_21730.gdx; FERTTIME's othImpact is the weighted effect, NITR_INH's
  [(1 - X)(1 + NMAN) - 1](-1)) in all 234 regions: FERTTIME_MAN's five items now within 8.9e-16 (N2OAPP and NOXAPP were up
  to 0.034, NO3MLEA 0.011), NITR_INH_MAN's within 6.7e-16 (were up to 0.008). The file is of no year (CAPRI weights by
  the base year's animals in every simulation year): out of BASE_FOLDER_OF_THE_YEAR. Test:
  test_manure_timing.py::test_the_side_effects_of_timing_on_manure_are_capris_weighting (NL410000's N2OAPP CAPRI's to
  1e-6, 0.002 before).
- **Effect:** the options on applied manure's N2O, NOx and leaching effects in every run with them (the Green Deal's
  timing on manure and the inhibitor), by at most 0.034 of the effect. The six-unit Green Deal pair (9df74d9 against
  7d10fca, scratchpad k261/gate): the activities, prices and options within 1e-6; the accounts' manure N2O of the
  technologies by at most 1.2e-3 relative (CY000000 -0.4510 -> -0.4516 t), the regions' manure N2O, NOx of application
  and leaching within 5e-5; Cyprus's fertiliser distribution of other arable fodder crops moves (OAFC: mineral N 3.0 ->
  1.3 kg per ha, crop residues 3.2 -> 6.8; OFAR within 2%), not traced.
- **Status:** fixed (local, 5 December 2026).
