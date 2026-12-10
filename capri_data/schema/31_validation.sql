-- The comparison files under capri_data/validation (CAPRI's results and the model's against them), 29 October 2026. Structure from the files; units open.

-- file: capri_data/validation/capri_eu27_levels_2017_capreg.csv
CREATE TABLE val_capri_eu27_levels_2017_capreg (
    act VARCHAR NOT NULL,
    val DOUBLE NOT NULL,
    PRIMARY KEY (act)
);
COMMENT ON TABLE val_capri_eu27_levels_2017_capreg IS 'EU27 level per animal activity (BULF, HEIF, HEIR, PIGF, POUF, SOWS, HENS; 7 rows): the sum over the member states of CAPREG''s 2017 LEVL (tools/build/build_capri_eu27_levels.py), read by tools/check/compare_baseline_capri.py for the model''s 2017 herds in CAPRI''s units (the growth 2017-2030 until 18 November 2026, KNOWN_ISSUES K171).';
INSERT INTO value_units VALUES
  ('val_capri_eu27_levels_2017_capreg', 'val', NULL, 'open', 'capri_eu27_levels_2017_capreg.val: unit to be established');

-- file: capri_data/validation/capri_eu27_levels_2030_ref.csv
CREATE TABLE val_capri_eu27_levels_2030_ref (
    act VARCHAR NOT NULL,
    val DOUBLE NOT NULL,
    PRIMARY KEY (act)
);
COMMENT ON TABLE val_capri_eu27_levels_2030_ref IS 'CAPRI''s EU27 activity levels in 2030 (act, val; 1000 ha or 1000 heads); no builder: its reader tools/check/compare_baseline_capri.py describes it as EU27yr19 LEVL extracted from markmarket_greendeal_1730et_base_1717.';
INSERT INTO value_units VALUES
  ('val_capri_eu27_levels_2030_ref', 'val', NULL, 'open', 'capri_eu27_levels_2030_ref.val: unit to be established');

-- file: capri_data/validation/capri_ms_market_prices_2030_ref.csv
CREATE TABLE val_capri_ms_market_prices_2030_ref (
    ms VARCHAR NOT NULL REFERENCES capri_rall (code),
    product VARCHAR NOT NULL,
    pmrk_eur_t DOUBLE NOT NULL CHECK (pmrk_eur_t > 0),
    grof_kt DOUBLE NOT NULL,
    domm_kt DOUBLE NOT NULL,
    PRIMARY KEY (ms, product)
);
COMMENT ON TABLE val_capri_ms_market_prices_2030_ref IS 'CAPRI''s 2030 market prices PMRK of the EU member states with their gross production GROF and market use DOMM, CAPRI''s Green Deal baseline (res_2_1730greendeal_refdefaulta), for the baseline check''s market prices (tools/check/compare_baseline_capri.py; tools/build/build_capri_ms_market_prices_2030.py; KNOWN_ISSUES K171)';
INSERT INTO value_units VALUES
  ('val_capri_ms_market_prices_2030_ref', 'pmrk_eur_t', 'U_EuPerTon', 'capri', 'PMRK, member state, 2030, CAPRI''s 2030 money'),
  ('val_capri_ms_market_prices_2030_ref', 'grof_kt', 'U_Ton', 'capri', 'GROF, member state, 2030, 1000 t'),
  ('val_capri_ms_market_prices_2030_ref', 'domm_kt', 'U_Ton', 'capri', 'DOMM, member state, 2030, 1000 t');

-- file: capri_data/validation/eu_outlook_2020_2030.csv
CREATE TABLE val_eu_outlook_2020_2030 (
    "table" DOUBLE NOT NULL,
    title VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    "2016" VARCHAR NOT NULL,
    "2017" VARCHAR NOT NULL,
    "2018" VARCHAR NOT NULL,
    "2019" VARCHAR NOT NULL,
    "2020" VARCHAR NOT NULL,
    "2021" VARCHAR NOT NULL,
    "2022" VARCHAR NOT NULL,
    "2023" VARCHAR NOT NULL,
    "2024" VARCHAR NOT NULL,
    "2025" VARCHAR NOT NULL,
    "2026" VARCHAR NOT NULL,
    "2027" VARCHAR NOT NULL,
    "2028" VARCHAR NOT NULL,
    "2029" VARCHAR NOT NULL,
    "2030" VARCHAR NOT NULL,
    PRIMARY KEY (title, "item", "2016", "2017", "2018", "2019", "2020", "2021", "2022", "2023", "2024", "2025", "2026", "2027", "2028", "2029", "2030")
);
COMMENT ON TABLE val_eu_outlook_2020_2030 IS 'DG AGRI''s EU agricultural outlook 2020-2030 (December 2020), annex tables 8.8-8.44: per table, title and item one value per year 2016-2030, extracted from the PDF (tools/build/build_eu_outlook_2030.py, not in the pipeline trace).';
INSERT INTO value_units VALUES
  ('val_eu_outlook_2020_2030', 'table', NULL, 'open', 'eu_outlook_2020_2030.table: unit to be established');

-- file: capri_data/validation/supply_calibration/capri_p_elasSupp_2030.csv
CREATE TABLE val_capri_p_elassupp_2030 (
    ms VARCHAR NOT NULL,
    x VARCHAR NOT NULL,
    y VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (ms, x, y)
);
COMMENT ON TABLE val_capri_p_elassupp_2030 IS 'CAPRI''s supply calibration''s point elasticities p_elasSupp per member state at 2030 (= p_netPutElas: the net put''s change per 1% of a product''s price of the supply models'' objective, the young animals relative to the mean of supply and use; supply/calibrate_supply.gms l. 175-222, 508-509; pricescen/reporting.gms l. 82-113), x the quantity''s product, y the price''s; from the star-3.0 distribution''s results/arm/supply_elas_2_1730<CC>defaulta (the raw set nuvolaTeam/capri-mod-raw; tools/build/extract_capri_supply_calibration.py). Kept to check the model''s (tools/check/supply_point_elas_check.py; KNOWN_ISSUES K265-K267).';
INSERT INTO value_units VALUES
  ('val_capri_p_elassupp_2030', 'value', 'U_ratio', 'builder', 'an elasticity: % change of the net put per % change of the price');

-- file: capri_data/validation/supply_calibration/capri_p_hessNQSupp_2030.csv
CREATE TABLE val_capri_p_hessnqsupp_2030 (
    ms VARCHAR NOT NULL,
    x VARCHAR NOT NULL,
    y VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (ms, x, y)
);
COMMENT ON TABLE val_capri_p_hessnqsupp_2030 IS 'CAPRI''s market supply Hessian p_hessNqSupp per member state at 2030 (supply/calibrate_supply.gms l. 437-479: the net put''s change over DATA(MS, "UVAG", y, "Y") x the shock, x p_inflationFactor, with the yields'' term on the diagonal; the feed bulks'' columns from p_netPutElas; the column NEG for negative own-price entries), x the quantity''s product, y the price''s; from the star-3.0 distribution''s results/arm/supply_elas_2_1730<CC>defaulta (the raw set nuvolaTeam/capri-mod-raw; tools/build/extract_capri_supply_calibration.py). Kept to check the model''s market supply Hessian (KNOWN_ISSUES K264-K267).';
INSERT INTO value_units VALUES
  ('val_capri_p_hessnqsupp_2030', 'value', 'U_1000tPerEuPerTonOverINPE', 'builder', '1000 t (young animals 1000 head) per EUR per t (per head) of the price deflated by p_inflationFactor (calibrate_supply.gms l. 443-452)');

-- file: capri_data/validation/supply_calibration/capri_p_elasSupp_2040.csv
CREATE TABLE val_capri_p_elassupp_2040 (
    ms VARCHAR NOT NULL,
    x VARCHAR NOT NULL,
    y VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (ms, x, y)
);
COMMENT ON TABLE val_capri_p_elassupp_2040 IS 'CAPRI''s supply calibration''s point elasticities p_elasSupp per member state at 2040 (= p_netPutElas: the net put''s change per 1% of a product''s price of the supply models'' objective, the young animals relative to the mean of supply and use; supply/calibrate_supply.gms l. 175-222, 508-509; pricescen/reporting.gms l. 82-113), x the quantity''s product, y the price''s; from the star-3.0 distribution''s results/arm/supply_elas_2_1740<CC>defaulta (the raw set nuvolaTeam/capri-mod-raw; tools/build/extract_capri_supply_calibration.py). Kept to check the model''s (tools/check/supply_point_elas_check.py; KNOWN_ISSUES K265-K267).';
INSERT INTO value_units VALUES
  ('val_capri_p_elassupp_2040', 'value', 'U_ratio', 'builder', 'an elasticity: % change of the net put per % change of the price');

-- file: capri_data/validation/supply_calibration/capri_p_hessNQSupp_2040.csv
CREATE TABLE val_capri_p_hessnqsupp_2040 (
    ms VARCHAR NOT NULL,
    x VARCHAR NOT NULL,
    y VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (ms, x, y)
);
COMMENT ON TABLE val_capri_p_hessnqsupp_2040 IS 'CAPRI''s market supply Hessian p_hessNqSupp per member state at 2040 (supply/calibrate_supply.gms l. 437-479: the net put''s change over DATA(MS, "UVAG", y, "Y") x the shock, x p_inflationFactor, with the yields'' term on the diagonal; the feed bulks'' columns from p_netPutElas; the column NEG for negative own-price entries), x the quantity''s product, y the price''s; from the star-3.0 distribution''s results/arm/supply_elas_2_1740<CC>defaulta (the raw set nuvolaTeam/capri-mod-raw; tools/build/extract_capri_supply_calibration.py). Kept to check the model''s market supply Hessian (KNOWN_ISSUES K264-K267).';
INSERT INTO value_units VALUES
  ('val_capri_p_hessnqsupp_2040', 'value', 'U_1000tPerEuPerTonOverINPE', 'builder', '1000 t (young animals 1000 head) per EUR per t (per head) of the price deflated by p_inflationFactor (calibrate_supply.gms l. 443-452)');

-- file: capri_data/validation/supply_calibration/capri_p_elasSupp_2050.csv
CREATE TABLE val_capri_p_elassupp_2050 (
    ms VARCHAR NOT NULL,
    x VARCHAR NOT NULL,
    y VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (ms, x, y)
);
COMMENT ON TABLE val_capri_p_elassupp_2050 IS 'CAPRI''s supply calibration''s point elasticities p_elasSupp per member state at 2050 (= p_netPutElas: the net put''s change per 1% of a product''s price of the supply models'' objective, the young animals relative to the mean of supply and use; supply/calibrate_supply.gms l. 175-222, 508-509; pricescen/reporting.gms l. 82-113), x the quantity''s product, y the price''s; from the star-3.0 distribution''s results/arm/supply_elas_2_1750<CC>defaulta (the raw set nuvolaTeam/capri-mod-raw; tools/build/extract_capri_supply_calibration.py). Kept to check the model''s (tools/check/supply_point_elas_check.py; KNOWN_ISSUES K265-K267).';
INSERT INTO value_units VALUES
  ('val_capri_p_elassupp_2050', 'value', 'U_ratio', 'builder', 'an elasticity: % change of the net put per % change of the price');

-- file: capri_data/validation/supply_calibration/capri_p_hessNQSupp_2050.csv
CREATE TABLE val_capri_p_hessnqsupp_2050 (
    ms VARCHAR NOT NULL,
    x VARCHAR NOT NULL,
    y VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (ms, x, y)
);
COMMENT ON TABLE val_capri_p_hessnqsupp_2050 IS 'CAPRI''s market supply Hessian p_hessNqSupp per member state at 2050 (supply/calibrate_supply.gms l. 437-479: the net put''s change over DATA(MS, "UVAG", y, "Y") x the shock, x p_inflationFactor, with the yields'' term on the diagonal; the feed bulks'' columns from p_netPutElas; the column NEG for negative own-price entries), x the quantity''s product, y the price''s; from the star-3.0 distribution''s results/arm/supply_elas_2_1750<CC>defaulta (the raw set nuvolaTeam/capri-mod-raw; tools/build/extract_capri_supply_calibration.py). Kept to check the model''s market supply Hessian (KNOWN_ISSUES K264-K267).';
INSERT INTO value_units VALUES
  ('val_capri_p_hessnqsupp_2050', 'value', 'U_1000tPerEuPerTonOverINPE', 'builder', '1000 t (young animals 1000 head) per EUR per t (per head) of the price deflated by p_inflationFactor (calibrate_supply.gms l. 443-452)');

-- file: capri_data/validation/greendeal_2030/capri_unit_values_ref_2030.csv
CREATE TABLE val_capri_unit_values_ref_2030 (
    region VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    uvag DOUBLE NOT NULL,
    PRIMARY KEY (region, product)
);
COMMENT ON TABLE val_capri_unit_values_ref_2030 IS 'CAPRI''s 2030 unit values UVAG per region and product from the dataOut of res_2_1730greendeal_refdefaulta (CAPRI''s 2030 Green Deal baseline) (tools/build/extract_capri_marginal_terms.py, tag ini).';
INSERT INTO value_units VALUES
  ('val_capri_unit_values_ref_2030', 'uvag', NULL, 'open', 'capri_unit_values_ref_2030.uvag: unit to be established');

-- file: capri_data/validation/n_cascade_capri_gd2030.csv
CREATE TABLE val_n_cascade_capri_gd2030 (
    region VARCHAR NOT NULL,
    "key" VARCHAR,
    col VARCHAR NOT NULL,
    row VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL
);
COMMENT ON TABLE val_n_cascade_capri_gd2030 IS 'CAPRI''s per-head N losses (MANN, NH3/NOX/N2O at grazing, housing, application, GASANI, RUNANI), option shares and regional mineral-fertiliser rows, per region, key, col, row, from res_2_1730greendeal_refpol_endotech_all_inidefaulta (tools/build/build_n_cascade_validation.py, not in the trace).';
INSERT INTO value_units VALUES
  ('val_n_cascade_capri_gd2030', 'value', NULL, 'open', 'n_cascade_capri_gd2030.value: unit to be established');


-- file: capri_data/validation/farm_to_fork_2030/jrc121368_eu27.csv
CREATE TABLE val_jrc121368_eu27 (
    indicator VARCHAR NOT NULL,
    value_pct DOUBLE NOT NULL,
    kind VARCHAR NOT NULL CHECK (kind IN ('table', 'text', 'figure')),
    source VARCHAR NOT NULL,
    PRIMARY KEY (indicator)
);
COMMENT ON TABLE val_jrc121368_eu27 IS 'JRC121368 (Barreiro-Hurle et al. 2021, EUR 30317 EN), the F2F and BDS targets and CAP 2014-2020 scenario: EU27 % changes from the 2030 baseline of the indicators tools/check/compare_runs.py computes, each with its table, page or text; "figure" marks a reading measured on the report''s chart (kept by hand, 13 November 2026)';
INSERT INTO value_units VALUES
  ('val_jrc121368_eu27', 'value_pct', 'U_percent', 'capri', 'JRC121368: % change from the baseline in 2030');

-- The four CAPRI comparison tables kept xz-compressed until 14 November 2026 (outside the declarations then), plain CSV
-- since (the project lead: the inputs are CSV).

-- file: capri_data/validation/greendeal_2030/capri_marginal_terms_ref_2030.csv
CREATE TABLE val_capri_marginal_terms_ref_2030 (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, activity, "item")
);
COMMENT ON TABLE val_capri_marginal_terms_ref_2030 IS 'CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta) per region and activity: the marginal terms D_* and the items LEVL, MREV, TOOU, TOIN, MANN, PRME, ... of its dataOut (tools/build/extract_capri_marginal_terms.py, tag ref); read by the 2030 builders as CAPRI''s 2030 levels and premiums and by the checks.';
INSERT INTO value_units VALUES
  ('val_capri_marginal_terms_ref_2030', 'value', NULL, 'open', 'capri_marginal_terms_ref_2030.value: the unit of the item (CAPRI''s units per item)');

-- file: capri_data/validation/greendeal_2030/capri_gd_effect.csv
CREATE TABLE val_capri_gd_effect (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    ref DOUBLE,
    scen DOUBLE,
    pct_change DOUBLE,
    PRIMARY KEY (region, activity, "item")
);
COMMENT ON TABLE val_capri_gd_effect IS 'CAPRI''s Green Deal 2030 step against its reference, per region, activity and item: the reference and scenario values and the % change (tools/build/extract_capri_gd_pair.py); empty where one of the runs has no record.';
INSERT INTO value_units VALUES
  ('val_capri_gd_effect', 'ref', NULL, 'open', 'capri_gd_effect.ref: the unit of the item'),
  ('val_capri_gd_effect', 'scen', NULL, 'open', 'capri_gd_effect.scen: the unit of the item'),
  ('val_capri_gd_effect', 'pct_change', 'U_percent', 'builder', '% change from the reference');

-- file: capri_data/validation/greendeal_2030/capri_gd_effect_outside_eu.csv
CREATE TABLE val_capri_gd_effect_outside_eu (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    ref DOUBLE,
    scen DOUBLE,
    pct_change DOUBLE,
    PRIMARY KEY (region, activity, "item")
);
COMMENT ON TABLE val_capri_gd_effect_outside_eu IS 'CAPRI''s Green Deal 2030 step against its reference for the regional units outside the EU and Norway (the UK, the Western Balkans, Turkey): the activity levels (LEVL) of the reference and the scenario and the % change (tools/build/extract_capri_gd_pair.py); apart from capri_gd_effect.csv, which holds the member states.';
INSERT INTO value_units VALUES
  ('val_capri_gd_effect_outside_eu', 'ref', NULL, 'open', 'capri_gd_effect_outside_eu.ref: the level of the activity, 1000 ha or 1000 heads'),
  ('val_capri_gd_effect_outside_eu', 'scen', NULL, 'open', 'capri_gd_effect_outside_eu.scen: the level of the activity, 1000 ha or 1000 heads'),
  ('val_capri_gd_effect_outside_eu', 'pct_change', 'U_percent', 'builder', '% change from the reference');

-- file: capri_data/validation/greendeal_2030/capri_gd_market_2030.csv
CREATE TABLE val_capri_gd_market_2030 (
    region VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    ref DOUBLE,
    scen DOUBLE,
    PRIMARY KEY (region, "item", commodity)
);
COMMENT ON TABLE val_capri_gd_market_2030 IS 'CAPRI''s 2030 market of its Green Deal step and its reference, per market region, item and commodity (tools/build/extract_capri_gd_market.py).';
INSERT INTO value_units VALUES
  ('val_capri_gd_market_2030', 'ref', NULL, 'open', 'capri_gd_market_2030.ref: the unit of the item (kt, EUR/t)'),
  ('val_capri_gd_market_2030', 'scen', NULL, 'open', 'capri_gd_market_2030.scen: the unit of the item (kt, EUR/t)');

-- file: capri_data/validation/coupled_support_2030/capri_vcs_effect.csv
CREATE TABLE val_capri_vcs_effect (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    ref DOUBLE,
    novcs DOUBLE,
    pct_change DOUBLE,
    PRIMARY KEY (region, activity, "item")
);
COMMENT ON TABLE val_capri_vcs_effect IS 'CAPRI''s 2030 reference against its run without voluntary coupled support, per region, activity and item (tools/build/extract_capri_vcs_pair.py); empty where one of the runs has no record.';
INSERT INTO value_units VALUES
  ('val_capri_vcs_effect', 'ref', NULL, 'open', 'capri_vcs_effect.ref: the unit of the item'),
  ('val_capri_vcs_effect', 'novcs', NULL, 'open', 'capri_vcs_effect.novcs: the unit of the item'),
  ('val_capri_vcs_effect', 'pct_change', 'U_percent', 'builder', '% change from the reference');

-- file: capri_data/validation/lulucf_market_2030/capri_ref_lulucf_market.csv
CREATE TABLE val_capri_ref_lulucf_market (
    rms VARCHAR NOT NULL,
    cols VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (rms, cols, "item")
);
COMMENT ON TABLE val_capri_ref_lulucf_market IS 'CAPRI''s 2030 reference (res_2_1730greendeal_refdefaulta, dataOut of the raw set) for its 45 market regions without supply models: LEVL of the land classes, the land types GRAS, ARAC, FRUN and the 36 transitions, GROF of the LULUCF gases and GLUC (tools/build/build_lulucf_market_validation.py; the check of capri_mod/market/lulucf.py)';
INSERT INTO value_units VALUES
  ('val_capri_ref_lulucf_market', 'value', NULL, 'open', 'capri_ref_lulucf_market.value: 1000 ha for LEVL (annual off the diagonal of the transitions), kt for the gases, kt CO2-eq for GLUC');

-- file: capri_data/validation/greendeal_2030/noneu_landuse_welfare.csv
CREATE TABLE val_noneu_landuse_welfare (
    rms VARCHAR NOT NULL,
    lu VARCHAR NOT NULL CHECK (lu IN ('FORE', 'ARTIF', 'OLND', 'TCRP', 'FODFAL', 'FRUN')),
    d_area DOUBLE,
    profit_landuse DOUBLE,
    PRIMARY KEY (rms, lu)
);
COMMENT ON TABLE val_noneu_landuse_welfare IS 'CAPRI''s Green Deal 2030 step (res_2_1730greendeal_lnds8_org18_pest20_mine13crp_surp30_diet00_oth00defaultA dataOut on the raw set): the rent per ha (D_AREA) and the land owners'' surplus (ProfitLandUse) per non-EU market region and land type, the check of the welfare''s land owners (tools/build/build_noneu_land_welfare.py; capri_mod/tests/test_noneu_land_welfare.py)';
INSERT INTO value_units VALUES
  ('val_noneu_landuse_welfare', 'd_area', 'U_EuPerHa', 'capri', 'CAPRI dataOut D_AREA of the land type, 2030 money'),
  ('val_noneu_landuse_welfare', 'profit_landuse', 'U_MioEur', 'capri', 'CAPRI dataOut ProfitLandUse of the land type');

-- file: capri_data/validation/greendeal_2030/capri_ref_req_duals_2030.csv
CREATE TABLE val_capri_ref_req_duals_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    member VARCHAR,                          -- empty: the model animal; else the CAPRI cattle activity (MAACT)
    lam_enne DOUBLE NOT NULL,
    lam_crpr DOUBLE NOT NULL,
    d_enne DOUBLE NOT NULL,
    d_crpr DOUBLE NOT NULL,
    req_enne DOUBLE NOT NULL CHECK (req_enne > 0),
    req_crpr DOUBLE NOT NULL CHECK (req_crpr > 0),
    levl DOUBLE NOT NULL CHECK (levl > 0),
    UNIQUE (region, animal, member)
);
COMMENT ON TABLE val_capri_ref_req_duals_2030 IS 'CAPRI''s 2030 requirement duals per unit of the nutrient (KNOWN_ISSUES K243): its reference run''s (res_2_1730greendeal_refdefaulta, dataOut) D_ENNE and D_CRPR per head (reports/margcr.gms l. 36-48: p_animReq x p_animProdDays x REQSE_.M / LEVL) over the requirement per head (sim_ini_21730 p_animReq "T" x p_animProdDays), per CAPRI cattle activity (member) and per model animal (LEVL-weighted over its activities), in the model''s 2017 money; the check of the feed rations'' calibration rule (capri_mod/feed/ration.py, supply/prep_cal.gms l. 195-243: the duals that price FCER and FPRO at cost; capri_mod/tests/test_feed_ration_duals.py), not a model input (tools/build/build_feed_req_duals_2030.py)';
INSERT INTO value_units VALUES
  ('val_capri_ref_req_duals_2030', 'lam_enne', 'U_EuPerEnne', 'builder', 'D_ENNE over p_animReq ENNE x p_animProdDays, over CAPRI''s inflation to 2030'),
  ('val_capri_ref_req_duals_2030', 'lam_crpr', 'U_EuPerKg', 'builder', 'D_CRPR over p_animReq CRPR x p_animProdDays (kg crude protein), over CAPRI''s inflation to 2030'),
  ('val_capri_ref_req_duals_2030', 'd_enne', 'U_EuPerHd', 'capri', 'CAPRI dataOut D_ENNE, 2030 money'),
  ('val_capri_ref_req_duals_2030', 'd_crpr', 'U_EuPerHd', 'capri', 'CAPRI dataOut D_CRPR, 2030 money'),
  ('val_capri_ref_req_duals_2030', 'req_enne', 'U_EnnePerHd', 'builder', 'p_animReq ENNE (per day) x p_animProdDays'),
  ('val_capri_ref_req_duals_2030', 'req_crpr', 'U_kgperhd', 'builder', 'p_animReq CRPR (kg per day) x p_animProdDays'),
  ('val_capri_ref_req_duals_2030', 'levl', 'U_1000hd', 'capri', 'CAPRI dataOut LEVL, 2030');

-- file: capri_data/validation/greendeal_2030/noneu_profitagr.csv
CREATE TABLE val_noneu_profitagr (
    run VARCHAR NOT NULL CHECK (run IN ('ref', 'gd')),
    rms VARCHAR NOT NULL,
    capri_x VARCHAR NOT NULL,
    ppri DOUBLE,
    profitagr DOUBLE,
    PRIMARY KEY (run, rms, capri_x)
);
COMMENT ON TABLE val_noneu_profitagr IS 'CAPRI''s 2030 reference of the Green Deal group (res_2_1730greendeal_refdefaulta, run ref) and its Green Deal step (res_2_1730greendeal_lnds8_org18_pest20_mine13crp_surp30_diet00_oth00defaultA, run gd), dataOut on the raw set: the producer price (the rent for the land types) and the farms'' profit per product, aggregate and land type of the non-EU market regions, the check of the welfare''s attribution (tools/build/build_noneu_land_welfare.py; capri_mod/tests/test_noneu_land_welfare.py)';
INSERT INTO value_units VALUES
  ('val_noneu_profitagr', 'ppri', 'U_EuPerTon', 'capri', 'CAPRI dataOut PPRI, 2030 money (EUR per ha for the land types)'),
  ('val_noneu_profitagr', 'profitagr', 'U_MioEur', 'capri', 'CAPRI dataOut PROFITAGR');
