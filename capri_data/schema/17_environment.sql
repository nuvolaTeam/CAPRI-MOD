-- The environmental accounts' inputs (capri_data/2017/environment): CAPRI's emission factors, N and P coefficients and
-- the regional environmental data. Generated structure (types, NOT NULL, keys) from the files on 29 October 2026;
-- units open where no builder or CAPRI file states them (value_units).

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/capri_crop_n_coefs_2030.csv
CREATE TABLE env_capri_crop_n_coefs_2030 (
    capri_region VARCHAR NOT NULL,
    crop VARCHAR NOT NULL,
    levl DOUBLE NOT NULL,
    yild DOUBLE,
    nitf DOUBLE NOT NULL,
    ncrd DOUBLE,
    mann DOUBLE,
    biofix_t DOUBLE,
    data_nitf DOUBLE,
    biofix_rate DOUBLE,
    data_mann DOUBLE,
    PRIMARY KEY (capri_region, crop)
);
COMMENT ON TABLE env_capri_crop_n_coefs_2030 IS 'CAPRI''s per-crop nitrogen coefficients per region, 2030: the reported values of its 2030 reference and its simulation data (fert/fertned.gms, fert/fertpar.gms), the removal and fixation of the gross N balance (KNOWN_ISSUES K191). (tools/build/build_capri_crop_n_coefs.py)';
INSERT INTO value_units VALUES
  ('env_capri_crop_n_coefs_2030', 'levl', NULL, 'open', 'capri_crop_n_coefs_2030.levl: unit to be established'),
  ('env_capri_crop_n_coefs_2030', 'yild', NULL, 'open', 'capri_crop_n_coefs_2030.yild: unit to be established'),
  ('env_capri_crop_n_coefs_2030', 'nitf', NULL, 'open', 'capri_crop_n_coefs_2030.nitf: unit to be established'),
  ('env_capri_crop_n_coefs_2030', 'ncrd', NULL, 'open', 'capri_crop_n_coefs_2030.ncrd: unit to be established'),
  ('env_capri_crop_n_coefs_2030', 'mann', 'U_kgperha', 'capri', 'CAPRI DATA(crop, MANN), e_CRESID coefficient (supply_model.gms)'),
  ('env_capri_crop_n_coefs_2030', 'biofix_t', NULL, 'open', 'capri_crop_n_coefs_2030.biofix_t: unit to be established'),
  ('env_capri_crop_n_coefs_2030', 'data_nitf', 'U_kgperha', 'capri', 'CAPRI DATA(crop, NITF, "Y") of the simulation year, fert/fertned.gms l. 180-193 (e_EXPPRD removal)'),
  ('env_capri_crop_n_coefs_2030', 'biofix_rate', 'U_ratio', 'capri', 'CAPRI p_nitrFact(crop, BioFix), fert/fertpar.gms l. 259, 295-308: fixed N per unit of DATA(crop, NITF) (share)'),
  ('env_capri_crop_n_coefs_2030', 'data_mann', 'U_kgperha', 'capri', 'CAPRI DATA(crop, MANN, "Y") of the simulation year, fert/fertned.gms l. 242-286 (a check on mann)');

-- file: capri_data/2017/environment/capri_crop_n_coefs_2017.csv
CREATE TABLE env_capri_crop_n_coefs_2017 (
    capri_region VARCHAR NOT NULL,
    crop VARCHAR NOT NULL,
    levl DOUBLE NOT NULL,
    yild DOUBLE,
    nitf DOUBLE NOT NULL,
    ncrd DOUBLE,
    mann DOUBLE,
    biofix_t DOUBLE,
    data_nitf DOUBLE,
    biofix_rate DOUBLE,
    data_mann DOUBLE,
    PRIMARY KEY (capri_region, crop)
);
COMMENT ON TABLE env_capri_crop_n_coefs_2017 IS 'CAPRI''s per-crop N coefficients at the base year: CAPREG''s 2017 DATA2 at Y (LEVL, YILD, NITF, NCRD, MANN) and fertned.gms on it (data_nitf, data_mann), fertpar.gms''s fixation rates; biofix_t empty (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_capri_crop_n_coefs.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_capri_crop_n_coefs_2017', 'levl', NULL, 'open', 'capri_crop_n_coefs_2017.levl: unit to be established'),
  ('env_capri_crop_n_coefs_2017', 'yild', NULL, 'open', 'capri_crop_n_coefs_2017.yild: unit to be established'),
  ('env_capri_crop_n_coefs_2017', 'nitf', NULL, 'open', 'capri_crop_n_coefs_2017.nitf: unit to be established'),
  ('env_capri_crop_n_coefs_2017', 'ncrd', NULL, 'open', 'capri_crop_n_coefs_2017.ncrd: unit to be established'),
  ('env_capri_crop_n_coefs_2017', 'mann', 'U_kgperha', 'capri', 'CAPRI DATA(crop, MANN), e_CRESID coefficient (supply_model.gms)'),
  ('env_capri_crop_n_coefs_2017', 'biofix_t', NULL, 'open', 'capri_crop_n_coefs_2017.biofix_t: unit to be established'),
  ('env_capri_crop_n_coefs_2017', 'data_nitf', 'U_kgperha', 'capri', 'CAPRI DATA(crop, NITF, "Y") of the simulation year, fert/fertned.gms l. 180-193 (e_EXPPRD removal)'),
  ('env_capri_crop_n_coefs_2017', 'biofix_rate', 'U_ratio', 'capri', 'CAPRI p_nitrFact(crop, BioFix), fert/fertpar.gms l. 259, 295-308: fixed N per unit of DATA(crop, NITF) (share)'),
  ('env_capri_crop_n_coefs_2017', 'data_mann', 'U_kgperha', 'capri', 'CAPRI DATA(crop, MANN, "Y") of the simulation year, fert/fertned.gms l. 242-286 (a check on mann)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/capri_crop_fertned_parts_2030.csv
CREATE TABLE env_capri_crop_fertned_parts_2030 (
    capri_region VARCHAR NOT NULL,
    crop VARCHAR NOT NULL,
    nutrient VARCHAR NOT NULL CHECK (nutrient IN ('NITF', 'PHOF', 'POTF')),
    o_hp DOUBLE NOT NULL,
    stra DOUBLE NOT NULL,
    need_main DOUBLE NOT NULL,
    need_stra DOUBLE NOT NULL,
    maxf DOUBLE NOT NULL,
    double_maxf BIGINT NOT NULL CHECK (double_maxf IN (0, 1)),
    resid_rel DOUBLE NOT NULL,
    resid_pact BIGINT NOT NULL CHECK (resid_pact IN (0, 1)),
    losf_stra DOUBLE NOT NULL,
    grof_stra DOUBLE NOT NULL,
    PRIMARY KEY (capri_region, crop, nutrient)
);
COMMENT ON TABLE env_capri_crop_fertned_parts_2030 IS 'fert/fertned.gms''s arguments per region, crop and nutrient in CAPRI''s 2030 simulation data (sim_ini_21730''s DATA at "Y", fertpar.gms, def_gascoeff.gms), with which the model reruns fertned at its current yields (capri_mod/supply/equations/fertned.py fertned_at_yields: the need, removal and fixation, DATA(crop, FNUT), and the deliveries MANN; KNOWN_ISSUES K189). (tools/build/build_capri_crop_n_coefs.py)';
INSERT INTO value_units VALUES
  ('env_capri_crop_fertned_parts_2030', 'o_hp', 'U_kgperha', 'capri', 'CAPRI DATA(crop, "O_HP", "Y"), the main output''s yield fertned uses (fert/fertned.gms l. 82-96: the year''s yield)'),
  ('env_capri_crop_fertned_parts_2030', 'stra', 'U_kgperha', 'capri', 'CAPRI DATA(crop, "STRA", "Y"), the crop''s straw'),
  ('env_capri_crop_fertned_parts_2030', 'need_main', NULL, 'open', 'CAPRI p_cropNeed of the main output (fert/fertned.gms l. 150-151), kg of nutrient per t of output; no unit code for it'),
  ('env_capri_crop_fertned_parts_2030', 'need_stra', NULL, 'open', 'CAPRI p_cropNeed of straw, its nutrient content (DATA(nutrient, "STRA", "Y")), kg per t of straw; no unit code for it'),
  ('env_capri_crop_fertned_parts_2030', 'maxf', 'U_kgperha', 'capri', 'CAPRI MAXF(FNUT) (fert/fertpar.gms l. 384-391), the cap on DATA(crop, FNUT) in kg per ha (fert/fertned.gms l. 180-193)'),
  ('env_capri_crop_fertned_parts_2030', 'double_maxf', NULL, 'open', 'a 0/1 flag: the crop is in CAPRI''s doubleMaxf (fert/fertpar.gms l. 393)'),
  ('env_capri_crop_fertned_parts_2030', 'resid_rel', 'U_ratio', 'capri', 'CAPRI p_residRel of the main output (fert/fertned.gms l. 130-140, the fodder''s with LOSF / GROF, l. 228)'),
  ('env_capri_crop_fertned_parts_2030', 'resid_pact', NULL, 'open', 'a 0/1 flag: the crop is in CAPRI''s residFnutPact (fert/fertned.gms l. 159)'),
  ('env_capri_crop_fertned_parts_2030', 'losf_stra', 'U_1000t', 'capri', 'CAPRI DATA(region, "LOSF", "STRA", "Y"), the region''s straw losses'),
  ('env_capri_crop_fertned_parts_2030', 'grof_stra', 'U_1000t', 'capri', 'CAPRI DATA(region, "GROF", "STRA", "Y"), the region''s straw production');

-- file: capri_data/2017/environment/capri_crop_fertned_parts_2017.csv
CREATE TABLE env_capri_crop_fertned_parts_2017 (
    capri_region VARCHAR NOT NULL,
    crop VARCHAR NOT NULL,
    nutrient VARCHAR NOT NULL CHECK (nutrient IN ('NITF', 'PHOF', 'POTF')),
    o_hp DOUBLE NOT NULL,
    stra DOUBLE NOT NULL,
    need_main DOUBLE NOT NULL,
    need_stra DOUBLE NOT NULL,
    maxf DOUBLE NOT NULL,
    double_maxf BIGINT NOT NULL CHECK (double_maxf IN (0, 1)),
    resid_rel DOUBLE NOT NULL,
    resid_pact BIGINT NOT NULL CHECK (resid_pact IN (0, 1)),
    losf_stra DOUBLE NOT NULL,
    grof_stra DOUBLE NOT NULL,
    PRIMARY KEY (capri_region, crop, nutrient)
);
COMMENT ON TABLE env_capri_crop_fertned_parts_2017 IS 'fertned.gms''s arguments per region, crop and nutrient at the base year (CAPREG''s 2017 DATA2) (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_capri_crop_n_coefs.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_capri_crop_fertned_parts_2017', 'o_hp', 'U_kgperha', 'capri', 'CAPRI DATA(crop, "O_HP", "Y"), the main output''s yield fertned uses (fert/fertned.gms l. 82-96: the year''s yield)'),
  ('env_capri_crop_fertned_parts_2017', 'stra', 'U_kgperha', 'capri', 'CAPRI DATA(crop, "STRA", "Y"), the crop''s straw'),
  ('env_capri_crop_fertned_parts_2017', 'need_main', NULL, 'open', 'CAPRI p_cropNeed of the main output (fert/fertned.gms l. 150-151), kg of nutrient per t of output; no unit code for it'),
  ('env_capri_crop_fertned_parts_2017', 'need_stra', NULL, 'open', 'CAPRI p_cropNeed of straw, its nutrient content (DATA(nutrient, "STRA", "Y")), kg per t of straw; no unit code for it'),
  ('env_capri_crop_fertned_parts_2017', 'maxf', 'U_kgperha', 'capri', 'CAPRI MAXF(FNUT) (fert/fertpar.gms l. 384-391), the cap on DATA(crop, FNUT) in kg per ha (fert/fertned.gms l. 180-193)'),
  ('env_capri_crop_fertned_parts_2017', 'double_maxf', NULL, 'open', 'a 0/1 flag: the crop is in CAPRI''s doubleMaxf (fert/fertpar.gms l. 393)'),
  ('env_capri_crop_fertned_parts_2017', 'resid_rel', 'U_ratio', 'capri', 'CAPRI p_residRel of the main output (fert/fertned.gms l. 130-140, the fodder''s with LOSF / GROF, l. 228)'),
  ('env_capri_crop_fertned_parts_2017', 'resid_pact', NULL, 'open', 'a 0/1 flag: the crop is in CAPRI''s residFnutPact (fert/fertned.gms l. 159)'),
  ('env_capri_crop_fertned_parts_2017', 'losf_stra', 'U_1000t', 'capri', 'CAPRI DATA(region, "LOSF", "STRA", "Y"), the region''s straw losses'),
  ('env_capri_crop_fertned_parts_2017', 'grof_stra', 'U_1000t', 'capri', 'CAPRI DATA(region, "GROF", "STRA", "Y"), the region''s straw production');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/capri_gnb_components_2030.csv
CREATE TABLE env_capri_gnb_components_2030 (
    capri_region VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    kg_n_per_ha DOUBLE NOT NULL,
    PRIMARY KEY (capri_region, "item")
);
COMMENT ON TABLE env_capri_gnb_components_2030 IS 'CAPRI''s regional gross nitrogen balance components, 2030 reference (kg N per ha). (tools/build/build_capri_gnb_components.py)';
INSERT INTO value_units VALUES
  ('env_capri_gnb_components_2030', 'kg_n_per_ha', NULL, 'open', 'capri_gnb_components_2030.kg_n_per_ha: unit to be established');

-- file: capri_data/2017/environment/capri_gnb_components_2017.csv
CREATE TABLE env_capri_gnb_components_2017 (
    capri_region VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    kg_n_per_ha DOUBLE NOT NULL,
    PRIMARY KEY (capri_region, "item")
);
COMMENT ON TABLE env_capri_gnb_components_2017 IS 'CAPRI''s gross N balance components at the base year (kg N per ha of CAPREG''s 2017 UAAR): CAPREG''s 2017 balance items, MTRADE from p_priorMTrade BAS, the fertiliser report''s items from priFertDist at BAS (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_capri_gnb_components.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_capri_gnb_components_2017', 'kg_n_per_ha', NULL, 'open', 'capri_gnb_components_2017.kg_n_per_ha: unit to be established');

-- file: capri_data/2017/environment/climate_zones.csv
CREATE TABLE env_climate_zones (
    region VARCHAR NOT NULL,
    zone VARCHAR NOT NULL,
    pct BIGINT NOT NULL,
    PRIMARY KEY (region, zone)
);
COMMENT ON TABLE env_climate_zones IS 'climate_zones (no builder: a declared table)';
INSERT INTO value_units VALUES
  ('env_climate_zones', 'pct', NULL, 'open', 'climate_zones.pct: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/crop_co2_coef_2030.csv
CREATE TABLE env_crop_co2_coef_2030 (
    region VARCHAR NOT NULL,
    co2lim_kg_ha DOUBLE NOT NULL,
    urea_share DOUBLE NOT NULL,
    PRIMARY KEY (region)
);
COMMENT ON TABLE env_crop_co2_coef_2030 IS 'CAPRI''s CO2 from liming per ha of UAAR and the urea share of mineral N, per model region, 2030: CAPRI''s 2030 reference DATA(RU, UAAR, CO2LIM) and the simulation start''s FracUseFert (sim_ini_21730) (tools/build/build_crop_co2_coef.py; KNOWN_ISSUES K275)';
INSERT INTO value_units VALUES
  ('env_crop_co2_coef_2030', 'co2lim_kg_ha', NULL, 'open', 'crop_co2_coef_2030.co2lim_kg_ha: unit to be established'),
  ('env_crop_co2_coef_2030', 'urea_share', NULL, 'open', 'crop_co2_coef_2030.urea_share: unit to be established');

-- file: capri_data/2017/environment/crop_co2_coef_2017.csv
CREATE TABLE env_crop_co2_coef_2017 (
    region VARCHAR NOT NULL,
    co2lim_kg_ha DOUBLE NOT NULL,
    urea_share DOUBLE NOT NULL,
    PRIMARY KEY (region)
);
COMMENT ON TABLE env_crop_co2_coef_2017 IS 'CAPRI''s CO2 from liming per ha of UAAR and the urea share of mineral N, per model region, 2017: CAPREG''s 2017 DATA2 (UAAR''s CO2LIM) and its 2017 time series FracUseFert (Capreg_tseries) (tools/build/build_crop_co2_coef.py; KNOWN_ISSUES K275)';
INSERT INTO value_units VALUES
  ('env_crop_co2_coef_2017', 'co2lim_kg_ha', NULL, 'open', 'crop_co2_coef_2017.co2lim_kg_ha: unit to be established'),
  ('env_crop_co2_coef_2017', 'urea_share', NULL, 'open', 'crop_co2_coef_2017.urea_share: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/crop_nut_need_mult_fact_2030.csv
CREATE TABLE env_crop_nut_need_mult_fact_2030 (
    region VARCHAR NOT NULL,
    capri_region VARCHAR NOT NULL,
    x DOUBLE NOT NULL,
    PRIMARY KEY (region, capri_region)
);
COMMENT ON TABLE env_crop_nut_need_mult_fact_2030 IS 'CAPRI''s over-fertilisation factor per region (v_cropNutNeedMultFact, NITF, "T"). (tools/build/build_overfert_factors.py)';
INSERT INTO value_units VALUES
  ('env_crop_nut_need_mult_fact_2030', 'x', NULL, 'open', 'crop_nut_need_mult_fact_2030.x: unit to be established');

-- file: capri_data/2017/environment/crop_nut_need_mult_fact_2017.csv
CREATE TABLE env_crop_nut_need_mult_fact_2017 (
    region VARCHAR NOT NULL,
    capri_region VARCHAR NOT NULL,
    x DOUBLE NOT NULL,
    PRIMARY KEY (region, capri_region)
);
COMMENT ON TABLE env_crop_nut_need_mult_fact_2017 IS 'CAPRI''s over-fertilisation factor p_CropNutNeedMultFact(ru, NITF, T, BAS) of priFertDist_<MS>1730 (CAPRI''s ex-post fertDistPriorYear bas, capmod/load_fert_baseline.gms l. 140-141) (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_overfert_factors.py --year BAS)';
INSERT INTO value_units VALUES
  ('env_crop_nut_need_mult_fact_2017', 'x', NULL, 'open', 'crop_nut_need_mult_fact_2017.x: unit to be established');

-- file: capri_data/2017/environment/enteric_feed_factors.csv
CREATE TABLE env_enteric_feed_factors (
    country VARCHAR NOT NULL,
    animal VARCHAR NOT NULL,
    feed VARCHAR NOT NULL,
    ge_mcal_per_kg_dm DOUBLE NOT NULL,
    ym DOUBLE NOT NULL,
    grazing_share DOUBLE NOT NULL,
    PRIMARY KEY (country, animal, feed)
);
COMMENT ON TABLE env_enteric_feed_factors IS 'Inputs of CAPRI''s feed-based cattle enteric CH4 (GWPCH4ENT_, envind/gases.gms l. 365-376). (tools/build/build_enteric_feed_factors.py)';
INSERT INTO value_units VALUES
  ('env_enteric_feed_factors', 'ge_mcal_per_kg_dm', NULL, 'open', 'enteric_feed_factors.ge_mcal_per_kg_dm: unit to be established'),
  ('env_enteric_feed_factors', 'ym', NULL, 'open', 'enteric_feed_factors.ym: unit to be established'),
  ('env_enteric_feed_factors', 'grazing_share', NULL, 'open', 'enteric_feed_factors.grazing_share: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/fert_dist_crop_groups_2030.csv
CREATE TABLE env_fert_dist_crop_groups_2030 (
    capri_region VARCHAR NOT NULL,
    model_crop VARCHAR NOT NULL,
    ngrp VARCHAR NOT NULL,
    share DOUBLE NOT NULL,
    PRIMARY KEY (capri_region, model_crop, ngrp)
);
COMMENT ON TABLE env_fert_dist_crop_groups_2030 IS 'CAPRI''s priors for the inner fertiliser distribution model (supply/set_fert_priors.gms, simulation mode). (tools/build/build_fert_dist_priors.py)';
INSERT INTO value_units VALUES
  ('env_fert_dist_crop_groups_2030', 'share', NULL, 'open', 'fert_dist_crop_groups_2030.share: unit to be established');

-- file: capri_data/2017/environment/fert_dist_crop_groups_2017.csv
CREATE TABLE env_fert_dist_crop_groups_2017 (
    capri_region VARCHAR NOT NULL,
    model_crop VARCHAR NOT NULL,
    ngrp VARCHAR NOT NULL,
    share DOUBLE NOT NULL,
    PRIMARY KEY (capri_region, model_crop, ngrp)
);
COMMENT ON TABLE env_fert_dist_crop_groups_2017 IS 'model crop to CAPRI fertiliser group at the base year, CAPREG''s 2017 crop areas (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_fert_dist_priors.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_fert_dist_crop_groups_2017', 'share', NULL, 'open', 'fert_dist_crop_groups_2017.share: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/fert_dist_priors_2030.csv
CREATE TABLE env_fert_dist_priors_2030 (
    capri_region VARCHAR NOT NULL,
    "level" VARCHAR NOT NULL,
    ngrp VARCHAR NOT NULL,
    perm BIGINT NOT NULL,
    area_kha DOUBLE NOT NULL,
    mine_kg_ha DOUBLE NOT NULL,
    excr_kg_ha DOUBLE NOT NULL,
    cres_kg_ha DOUBLE NOT NULL,
    accuracy DOUBLE NOT NULL,
    mine_eff DOUBLE NOT NULL,
    excr_avail DOUBLE NOT NULL,
    PRIMARY KEY (capri_region, "level", ngrp)
);
COMMENT ON TABLE env_fert_dist_priors_2030 IS 'CAPRI''s priors for the inner fertiliser distribution model (supply/set_fert_priors.gms, simulation mode). (tools/build/build_fert_dist_priors.py)';
INSERT INTO value_units VALUES
  ('env_fert_dist_priors_2030', 'perm', NULL, 'open', 'fert_dist_priors_2030.perm: unit to be established'),
  ('env_fert_dist_priors_2030', 'area_kha', NULL, 'open', 'fert_dist_priors_2030.area_kha: unit to be established'),
  ('env_fert_dist_priors_2030', 'mine_kg_ha', NULL, 'open', 'fert_dist_priors_2030.mine_kg_ha: unit to be established'),
  ('env_fert_dist_priors_2030', 'excr_kg_ha', NULL, 'open', 'fert_dist_priors_2030.excr_kg_ha: unit to be established'),
  ('env_fert_dist_priors_2030', 'cres_kg_ha', NULL, 'open', 'fert_dist_priors_2030.cres_kg_ha: unit to be established'),
  ('env_fert_dist_priors_2030', 'accuracy', NULL, 'open', 'fert_dist_priors_2030.accuracy: unit to be established'),
  ('env_fert_dist_priors_2030', 'mine_eff', NULL, 'open', 'fert_dist_priors_2030.mine_eff: unit to be established'),
  ('env_fert_dist_priors_2030', 'excr_avail', NULL, 'open', 'fert_dist_priors_2030.excr_avail: unit to be established');

-- file: capri_data/2017/environment/fert_dist_priors_2017.csv
CREATE TABLE env_fert_dist_priors_2017 (
    capri_region VARCHAR NOT NULL,
    "level" VARCHAR NOT NULL,
    ngrp VARCHAR NOT NULL,
    perm BIGINT NOT NULL,
    area_kha DOUBLE NOT NULL,
    mine_kg_ha DOUBLE NOT NULL,
    excr_kg_ha DOUBLE NOT NULL,
    cres_kg_ha DOUBLE NOT NULL,
    accuracy DOUBLE NOT NULL,
    mine_eff DOUBLE NOT NULL,
    excr_avail DOUBLE NOT NULL,
    PRIMARY KEY (capri_region, "level", ngrp)
);
COMMENT ON TABLE env_fert_dist_priors_2017 IS 'CAPRI''s inner fertiliser model priors at the base year: p_priFertDist postModePerHa and accuracy at BAS, p_priNutAvailFact EXCR MANN at BAS (priFertDist_<CC>1730defaulta), CAPREG''s 2017 crop areas; mineral efficiency the 2030 extract''s (ScenYear 2020) (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_fert_dist_priors.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_fert_dist_priors_2017', 'perm', NULL, 'open', 'fert_dist_priors_2017.perm: unit to be established'),
  ('env_fert_dist_priors_2017', 'area_kha', NULL, 'open', 'fert_dist_priors_2017.area_kha: unit to be established'),
  ('env_fert_dist_priors_2017', 'mine_kg_ha', NULL, 'open', 'fert_dist_priors_2017.mine_kg_ha: unit to be established'),
  ('env_fert_dist_priors_2017', 'excr_kg_ha', NULL, 'open', 'fert_dist_priors_2017.excr_kg_ha: unit to be established'),
  ('env_fert_dist_priors_2017', 'cres_kg_ha', NULL, 'open', 'fert_dist_priors_2017.cres_kg_ha: unit to be established'),
  ('env_fert_dist_priors_2017', 'accuracy', NULL, 'open', 'fert_dist_priors_2017.accuracy: unit to be established'),
  ('env_fert_dist_priors_2017', 'mine_eff', NULL, 'open', 'fert_dist_priors_2017.mine_eff: unit to be established'),
  ('env_fert_dist_priors_2017', 'excr_avail', NULL, 'open', 'fert_dist_priors_2017.excr_avail: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/fert_dist_priors_npk_2030.csv
CREATE TABLE env_fert_dist_priors_npk_2030 (
    capri_region VARCHAR NOT NULL,
    "level" VARCHAR NOT NULL,
    nutrient VARCHAR NOT NULL,
    ngrp VARCHAR NOT NULL,
    perm BIGINT NOT NULL,
    area_kha DOUBLE NOT NULL,
    mine_kg_ha DOUBLE NOT NULL,
    excr_kg_ha DOUBLE NOT NULL,
    cres_kg_ha DOUBLE NOT NULL,
    accuracy DOUBLE NOT NULL,
    PRIMARY KEY (capri_region, "level", nutrient, ngrp)
);
COMMENT ON TABLE env_fert_dist_priors_npk_2030 IS 'CAPRI''s crop nutrient balance for N, P and K (supply/supply_model.gms NUTNED_, fertDistMine_, fertDistExcr_, (tools/build/build_npk_balance_2030.py)';
INSERT INTO value_units VALUES
  ('env_fert_dist_priors_npk_2030', 'perm', NULL, 'open', 'fert_dist_priors_npk_2030.perm: unit to be established'),
  ('env_fert_dist_priors_npk_2030', 'area_kha', NULL, 'open', 'fert_dist_priors_npk_2030.area_kha: unit to be established'),
  ('env_fert_dist_priors_npk_2030', 'mine_kg_ha', NULL, 'open', 'fert_dist_priors_npk_2030.mine_kg_ha: unit to be established'),
  ('env_fert_dist_priors_npk_2030', 'excr_kg_ha', NULL, 'open', 'fert_dist_priors_npk_2030.excr_kg_ha: unit to be established'),
  ('env_fert_dist_priors_npk_2030', 'cres_kg_ha', NULL, 'open', 'fert_dist_priors_npk_2030.cres_kg_ha: unit to be established'),
  ('env_fert_dist_priors_npk_2030', 'accuracy', NULL, 'open', 'fert_dist_priors_npk_2030.accuracy: unit to be established');

-- file: capri_data/2017/environment/fert_dist_priors_npk_2017.csv
CREATE TABLE env_fert_dist_priors_npk_2017 (
    capri_region VARCHAR NOT NULL,
    "level" VARCHAR NOT NULL,
    nutrient VARCHAR NOT NULL,
    ngrp VARCHAR NOT NULL,
    perm BIGINT NOT NULL,
    area_kha DOUBLE NOT NULL,
    mine_kg_ha DOUBLE NOT NULL,
    excr_kg_ha DOUBLE NOT NULL,
    cres_kg_ha DOUBLE NOT NULL,
    accuracy DOUBLE NOT NULL,
    PRIMARY KEY (capri_region, "level", nutrient, ngrp)
);
COMMENT ON TABLE env_fert_dist_priors_npk_2017 IS 'CAPRI''s report of its crop nutrient balance at the base year (KNOWN_ISSUES K252; CAPRI''s ex-post mode: the fertiliser calibration at bas, whose solution is the posterior of CAPRI''s base year estimation, p_priFertDist postMode BAS; with CAPREG''s 2017 data, fertned''s 2017 retention, the need factors at BAS and CAPREG''s mineral N losses NUTNED_ closes per group within 1.2e-4), the same columns as the 2030 file (tools/build/build_npk_balance_2030.py --year 2017): the posterior mode per ha of each crop group, source and nutrient (accuracy 1)';
INSERT INTO value_units VALUES
  ('env_fert_dist_priors_npk_2017', 'perm', NULL, 'open', 'fert_dist_priors_npk_2017.perm: unit to be established'),
  ('env_fert_dist_priors_npk_2017', 'area_kha', NULL, 'open', 'fert_dist_priors_npk_2017.area_kha: unit to be established'),
  ('env_fert_dist_priors_npk_2017', 'mine_kg_ha', NULL, 'open', 'fert_dist_priors_npk_2017.mine_kg_ha: unit to be established'),
  ('env_fert_dist_priors_npk_2017', 'excr_kg_ha', NULL, 'open', 'fert_dist_priors_npk_2017.excr_kg_ha: unit to be established'),
  ('env_fert_dist_priors_npk_2017', 'cres_kg_ha', NULL, 'open', 'fert_dist_priors_npk_2017.cres_kg_ha: unit to be established'),
  ('env_fert_dist_priors_npk_2017', 'accuracy', NULL, 'open', 'fert_dist_priors_npk_2017.accuracy: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/fertiliser_substitution_2030.csv
CREATE TABLE env_fertiliser_substitution_2030 (
    region VARCHAR NOT NULL,
    manure_availability DOUBLE NOT NULL,
    mineral_efficiency DOUBLE NOT NULL,
    source VARCHAR NOT NULL,
    PRIMARY KEY (region, source)
);
COMMENT ON TABLE env_fertiliser_substitution_2030 IS 'Atmospheric N deposition and the fertiliser substitution terms per model region, from CAPRI''s 2030 reference. (tools/build/build_n_deposition_substitution.py)';
INSERT INTO value_units VALUES
  ('env_fertiliser_substitution_2030', 'manure_availability', NULL, 'open', 'fertiliser_substitution_2030.manure_availability: unit to be established'),
  ('env_fertiliser_substitution_2030', 'mineral_efficiency', NULL, 'open', 'fertiliser_substitution_2030.mineral_efficiency: unit to be established');

-- file: capri_data/2017/environment/fertiliser_substitution_2017.csv
CREATE TABLE env_fertiliser_substitution_2017 (
    region VARCHAR NOT NULL,
    manure_availability DOUBLE NOT NULL,
    mineral_efficiency DOUBLE NOT NULL,
    source VARCHAR NOT NULL,
    PRIMARY KEY (region, source)
);
COMMENT ON TABLE env_fertiliser_substitution_2017 IS 'manure availability and mineral efficiency per model region at the base year, from capri_gnb_components_2017.csv (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_n_deposition_substitution.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_fertiliser_substitution_2017', 'manure_availability', NULL, 'open', 'fertiliser_substitution_2017.manure_availability: unit to be established'),
  ('env_fertiliser_substitution_2017', 'mineral_efficiency', NULL, 'open', 'fertiliser_substitution_2017.mineral_efficiency: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/histosol_2030.csv
CREATE TABLE env_histosol_2030 (
    region VARCHAR NOT NULL,
    capri_region VARCHAR NOT NULL,
    ef_n2o_crop DOUBLE NOT NULL,
    n2o_t_ha_crop DOUBLE NOT NULL,
    co2_t_ha_crop DOUBLE NOT NULL,
    ch4_t_ha_crop DOUBLE NOT NULL,
    share_crop DOUBLE NOT NULL,
    ef_n2o_grass DOUBLE NOT NULL,
    n2o_t_ha_grass DOUBLE NOT NULL,
    co2_t_ha_grass DOUBLE NOT NULL,
    ch4_t_ha_grass DOUBLE NOT NULL,
    share_grass DOUBLE NOT NULL,
    cs0_grass DOUBLE,
    cs1_grass DOUBLE,
    maxshare_grass DOUBLE,
    cost_lin_grass DOUBLE,
    pmp_lin_grass DOUBLE,
    pmp_sqr_grass DOUBLE,
    cs0_crop DOUBLE,
    cs1_crop DOUBLE,
    maxshare_crop DOUBLE,
    cost_lin_crop DOUBLE,
    pmp_lin_crop DOUBLE,
    pmp_sqr_crop DOUBLE,
    PRIMARY KEY (region, capri_region)
);
COMMENT ON TABLE env_histosol_2030 IS 'CAPRI''s histosols (drained organic soils) per model region: emission factors and the fallowing option. (tools/build/build_histosol.py) The 2030 run''s (capri_data/2017/environment/histosol.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('env_histosol_2030', 'ef_n2o_crop', NULL, 'open', 'histosol_2030.ef_n2o_crop: unit to be established'),
  ('env_histosol_2030', 'n2o_t_ha_crop', NULL, 'open', 'histosol_2030.n2o_t_ha_crop: unit to be established'),
  ('env_histosol_2030', 'co2_t_ha_crop', NULL, 'open', 'histosol_2030.co2_t_ha_crop: unit to be established'),
  ('env_histosol_2030', 'ch4_t_ha_crop', NULL, 'open', 'histosol_2030.ch4_t_ha_crop: unit to be established'),
  ('env_histosol_2030', 'share_crop', NULL, 'open', 'histosol_2030.share_crop: unit to be established'),
  ('env_histosol_2030', 'ef_n2o_grass', NULL, 'open', 'histosol_2030.ef_n2o_grass: unit to be established'),
  ('env_histosol_2030', 'n2o_t_ha_grass', NULL, 'open', 'histosol_2030.n2o_t_ha_grass: unit to be established'),
  ('env_histosol_2030', 'co2_t_ha_grass', NULL, 'open', 'histosol_2030.co2_t_ha_grass: unit to be established'),
  ('env_histosol_2030', 'ch4_t_ha_grass', NULL, 'open', 'histosol_2030.ch4_t_ha_grass: unit to be established'),
  ('env_histosol_2030', 'share_grass', NULL, 'open', 'histosol_2030.share_grass: unit to be established'),
  ('env_histosol_2030', 'cs0_grass', NULL, 'open', 'histosol_2030.cs0_grass: unit to be established'),
  ('env_histosol_2030', 'cs1_grass', NULL, 'open', 'histosol_2030.cs1_grass: unit to be established'),
  ('env_histosol_2030', 'maxshare_grass', NULL, 'open', 'histosol_2030.maxshare_grass: unit to be established'),
  ('env_histosol_2030', 'cost_lin_grass', NULL, 'open', 'histosol_2030.cost_lin_grass: unit to be established'),
  ('env_histosol_2030', 'pmp_lin_grass', NULL, 'open', 'histosol_2030.pmp_lin_grass: unit to be established'),
  ('env_histosol_2030', 'pmp_sqr_grass', NULL, 'open', 'histosol_2030.pmp_sqr_grass: unit to be established'),
  ('env_histosol_2030', 'cs0_crop', NULL, 'open', 'histosol_2030.cs0_crop: unit to be established'),
  ('env_histosol_2030', 'cs1_crop', NULL, 'open', 'histosol_2030.cs1_crop: unit to be established'),
  ('env_histosol_2030', 'maxshare_crop', NULL, 'open', 'histosol_2030.maxshare_crop: unit to be established'),
  ('env_histosol_2030', 'cost_lin_crop', NULL, 'open', 'histosol_2030.cost_lin_crop: unit to be established'),
  ('env_histosol_2030', 'pmp_lin_crop', NULL, 'open', 'histosol_2030.pmp_lin_crop: unit to be established'),
  ('env_histosol_2030', 'pmp_sqr_crop', NULL, 'open', 'histosol_2030.pmp_sqr_crop: unit to be established');

-- file: capri_data/2017/environment/histosol_2017.csv
CREATE TABLE env_histosol_2017 (
    region VARCHAR NOT NULL,
    capri_region VARCHAR NOT NULL,
    ef_n2o_crop DOUBLE NOT NULL,
    n2o_t_ha_crop DOUBLE NOT NULL,
    co2_t_ha_crop DOUBLE NOT NULL,
    ch4_t_ha_crop DOUBLE NOT NULL,
    share_crop DOUBLE NOT NULL,
    ef_n2o_grass DOUBLE NOT NULL,
    n2o_t_ha_grass DOUBLE NOT NULL,
    co2_t_ha_grass DOUBLE NOT NULL,
    ch4_t_ha_grass DOUBLE NOT NULL,
    share_grass DOUBLE NOT NULL,
    cs0_grass DOUBLE,
    cs1_grass DOUBLE,
    maxshare_grass DOUBLE,
    cost_lin_grass DOUBLE,
    pmp_lin_grass DOUBLE,
    pmp_sqr_grass DOUBLE,
    cs0_crop DOUBLE,
    cs1_crop DOUBLE,
    maxshare_crop DOUBLE,
    cost_lin_crop DOUBLE,
    pmp_lin_crop DOUBLE,
    pmp_sqr_crop DOUBLE,
    PRIMARY KEY (region, capri_region)
);
COMMENT ON TABLE env_histosol_2017 IS 'CAPRI''s histosols (drained organic soils) per model region: emission factors and the fallowing option. (tools/build/build_histosol.py) The base year''s (2017): the same emission factors; the fallowing''s calibration terms of CAPRI''s 2030 ini and max runs (choice (b) by analogy; KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('env_histosol_2017', 'ef_n2o_crop', NULL, 'open', 'histosol_2017.ef_n2o_crop: unit to be established'),
  ('env_histosol_2017', 'n2o_t_ha_crop', NULL, 'open', 'histosol_2017.n2o_t_ha_crop: unit to be established'),
  ('env_histosol_2017', 'co2_t_ha_crop', NULL, 'open', 'histosol_2017.co2_t_ha_crop: unit to be established'),
  ('env_histosol_2017', 'ch4_t_ha_crop', NULL, 'open', 'histosol_2017.ch4_t_ha_crop: unit to be established'),
  ('env_histosol_2017', 'share_crop', NULL, 'open', 'histosol_2017.share_crop: unit to be established'),
  ('env_histosol_2017', 'ef_n2o_grass', NULL, 'open', 'histosol_2017.ef_n2o_grass: unit to be established'),
  ('env_histosol_2017', 'n2o_t_ha_grass', NULL, 'open', 'histosol_2017.n2o_t_ha_grass: unit to be established'),
  ('env_histosol_2017', 'co2_t_ha_grass', NULL, 'open', 'histosol_2017.co2_t_ha_grass: unit to be established'),
  ('env_histosol_2017', 'ch4_t_ha_grass', NULL, 'open', 'histosol_2017.ch4_t_ha_grass: unit to be established'),
  ('env_histosol_2017', 'share_grass', NULL, 'open', 'histosol_2017.share_grass: unit to be established'),
  ('env_histosol_2017', 'cs0_grass', NULL, 'open', 'histosol_2017.cs0_grass: unit to be established'),
  ('env_histosol_2017', 'cs1_grass', NULL, 'open', 'histosol_2017.cs1_grass: unit to be established'),
  ('env_histosol_2017', 'maxshare_grass', NULL, 'open', 'histosol_2017.maxshare_grass: unit to be established'),
  ('env_histosol_2017', 'cost_lin_grass', NULL, 'open', 'histosol_2017.cost_lin_grass: unit to be established'),
  ('env_histosol_2017', 'pmp_lin_grass', NULL, 'open', 'histosol_2017.pmp_lin_grass: unit to be established'),
  ('env_histosol_2017', 'pmp_sqr_grass', NULL, 'open', 'histosol_2017.pmp_sqr_grass: unit to be established'),
  ('env_histosol_2017', 'cs0_crop', NULL, 'open', 'histosol_2017.cs0_crop: unit to be established'),
  ('env_histosol_2017', 'cs1_crop', NULL, 'open', 'histosol_2017.cs1_crop: unit to be established'),
  ('env_histosol_2017', 'maxshare_crop', NULL, 'open', 'histosol_2017.maxshare_crop: unit to be established'),
  ('env_histosol_2017', 'cost_lin_crop', NULL, 'open', 'histosol_2017.cost_lin_crop: unit to be established'),
  ('env_histosol_2017', 'pmp_lin_crop', NULL, 'open', 'histosol_2017.pmp_lin_crop: unit to be established'),
  ('env_histosol_2017', 'pmp_sqr_crop', NULL, 'open', 'histosol_2017.pmp_sqr_crop: unit to be established');

-- file: capri_data/2017/environment/irrigation_2017.csv
CREATE TABLE env_irrigation_2017 (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    irrigated_share DOUBLE NOT NULL,
    cnir_mm DOUBLE,
    irr2_share DOUBLE NOT NULL,
    irr2_year BIGINT NOT NULL,
    irr2_level VARCHAR NOT NULL,
    irrigated_share_uaa_total DOUBLE NOT NULL,
    irr2_share_uaa_total DOUBLE NOT NULL,
    PRIMARY KEY (region, activity, irr2_level)
);
COMMENT ON TABLE env_irrigation_2017 IS 'Irrigated shares and net irrigation requirements per regional unit and crop at CAPRI''s water database''s base year (the average of 2016-2018), for the irrigation water indicator (tools/build/build_irrigation_2017.py, capri_mod/water/equations/water_database.py); the *_uaa_total columns: the FAOSTAT regions'' shares keeping FAOSTAT''s irrigated area of the UAA (register FIX-20, water.fao_irrigated_area)';
INSERT INTO value_units VALUES
  ('env_irrigation_2017', 'irrigated_share', NULL, 'open', 'irrigation_2017.irrigated_share: unit to be established'),
  ('env_irrigation_2017', 'cnir_mm', NULL, 'open', 'irrigation_2017.cnir_mm: unit to be established'),
  ('env_irrigation_2017', 'irr2_share', NULL, 'open', 'irrigation_2017.irr2_share: unit to be established'),
  ('env_irrigation_2017', 'irr2_year', NULL, 'open', 'irrigation_2017.irr2_year: unit to be established'),
  ('env_irrigation_2017', 'irrigated_share_uaa_total', NULL, 'open', 'a share of the crop''s area (0-1), as irrigated_share'),
  ('env_irrigation_2017', 'irr2_share_uaa_total', NULL, 'open', 'a share of the UAA (0-1), as irr2_share');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/luc_2030.csv
CREATE TABLE env_luc_2030 (
    capri_region VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL
);
COMMENT ON TABLE env_luc_2030 IS 'CAPRI''s land-use change (LUC) transition model data (supply/supply_model.gms e_landTypes_to_LUclass, (tools/build/build_luc_2030.py)';
INSERT INTO value_units VALUES
  ('env_luc_2030', 'value', NULL, 'open', 'luc_2030.value: unit to be established');

-- file: capri_data/2017/environment/luc_2017.csv
CREATE TABLE env_luc_2017 (
    capri_region VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL
);
COMMENT ON TABLE env_luc_2017 IS 'CAPREG''s base-year LUC: land types, classes and transitions of res_17<CC> DATA2 at Y, one-year step, initial classes the transitions'' sums (prep_sim_luc.gms l. 177, 207-208) (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_luc_2030.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_luc_2017', 'value', NULL, 'open', 'luc_2017.value: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/enteric_feed_factors_2030.csv
CREATE TABLE env_enteric_feed_factors_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    member VARCHAR,                          -- empty: the model animal (its activities' level- and feed-weighted mean)
    feed VARCHAR NOT NULL,
    ge_mcal_per_kg_dm DOUBLE NOT NULL CHECK (ge_mcal_per_kg_dm > 0),
    ym DOUBLE NOT NULL CHECK (ym > 0 AND ym < 1),
    ge_similar_products_mcal_per_kg_dm DOUBLE NOT NULL CHECK (ge_similar_products_mcal_per_kg_dm > 0),   -- K247
    UNIQUE (region, animal, member, feed)
);
COMMENT ON TABLE env_enteric_feed_factors_2030 IS 'CAPRI''s own 2030 gross energy of the feeds of its cattle activities (p_emisFeed(r, act, "T", FEED, "GE") of its 2030 calibration run, the raw set''s results/permits/res_greendeal_refpol_endotech_all_ini_21730; envind/gases.gms l. 367-376, digestibility.gms l. 217-218) per model region, model animal and CAPRI activity, and Ym (0.065), for the cattle''s enteric CH4 in 2030 runs (capri_mod/environmental/ghg.py _enteric_factors; KNOWN_ISSUES K245; tools/build/build_enteric_feed_factors_2030.py)';
INSERT INTO value_units VALUES
  ('env_enteric_feed_factors_2030', 'ge_mcal_per_kg_dm', 'U_McalPerKgDM', 'capri', 'CAPRI p_emisFeed GE'),
  ('env_enteric_feed_factors_2030', 'ym', 'U_ratio', 'capri', 'CAPRI EMISCALC YM: the share of gross energy lost as methane'),
  ('env_enteric_feed_factors_2030', 'ge_similar_products_mcal_per_kg_dm', 'U_McalPerKgDM', 'builder', 'CAPRI p_emisFeed GE, FMIL recomputed with CAPRI''s statements and the model''s default products for WMIO, WHEP, CASE (KNOWN_ISSUES K247)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/leaching_row_share_nman_2030.csv
CREATE TABLE env_leaching_row_share_nman_2030 (
    capri_region VARCHAR NOT NULL REFERENCES regional_units (region),
    crop VARCHAR NOT NULL,
    share_nman DOUBLE NOT NULL CHECK (share_nman >= 0),
    PRIMARY KEY (capri_region, crop)
);
COMMENT ON TABLE env_leaching_row_share_nman_2030 IS 'CAPRI''s p_share_NMAN at "Y" (envind/gases.gms l. 48-52): per regional unit and crop, its manure N per ha over the unit''s manure N, the term of GWPN2OLEA_ (supply/supply_model.gms l. 3819-3866) in the regional NLP (tools/build/build_leaching_row_2030.py, from sim_ini_21730''s DATA on the raw set)';
INSERT INTO value_units VALUES
  ('env_leaching_row_share_nman_2030', 'share_nman', 'U_Per1000ha', 'builder', 'NMAN (kg N/ha) over the sum of NMAN x LEVL (kg N/ha x 1000 ha): per 1000 ha, so sum LEVL x share = 1');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/luc_priors_2030.csv
CREATE TABLE env_luc_priors_2030 (
    capri_region VARCHAR NOT NULL REFERENCES regional_units (region),
    lucpos VARCHAR NOT NULL,
    "mode" DOUBLE NOT NULL CHECK ("mode" >= 0),
    density VARCHAR NOT NULL CHECK (density IN ('gamma', 'spike')),
    PRIMARY KEY (capri_region, lucpos)
);
COMMENT ON TABLE env_luc_priors_2030 IS 'CAPRI''s simulation priors of the EU units'' land-use change (supply/prep_sim_luc.gms l. 226-412): CAPREG''s base-year matrix over the annual factor weighted 0.9 with the EU default matrix, times the initial land, scaled to ARTO; the density gamma (relative standard error 1) or a spike fixing the transition at its mode (tools/build/build_luc_priors_2030.py)';
INSERT INTO value_units VALUES
  ('env_luc_priors_2030', 'mode', 'U_1000ha', 'capri', 'CAPRI p_lucPrior mode: 1000 ha, per year for a change');

-- file: capri_data/2017/environment/luc_priors_2017.csv
CREATE TABLE env_luc_priors_2017 (
    capri_region VARCHAR NOT NULL REFERENCES regional_units (region),
    lucpos VARCHAR NOT NULL,
    "mode" DOUBLE NOT NULL CHECK ("mode" >= 0),
    density VARCHAR NOT NULL CHECK (density IN ('gamma', 'spike')),
    PRIMARY KEY (capri_region, lucpos)
);
COMMENT ON TABLE env_luc_priors_2017 IS 'CAPRI''s LUC simulation priors (prep_sim_luc.gms l. 226-412) on CAPREG''s 2017 data and luc_2017.csv''s step and initial classes (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_luc_priors_2030.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_luc_priors_2017', 'mode', 'U_1000ha', 'capri', 'CAPRI p_lucPrior mode: 1000 ha, per year for a change');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/crop_residue_use_2030.csv
CREATE TABLE env_crop_residue_use_2030 (
    ms VARCHAR NOT NULL PRIMARY KEY,
    crbu DOUBLE NOT NULL CHECK (crbu >= 0 AND crbu <= 1),
    crfu DOUBLE NOT NULL CHECK (crfu >= 0 AND crfu <= 1),
    crfe DOUBLE NOT NULL CHECK (crfe >= 0 AND crfe <= 1)
);
COMMENT ON TABLE env_crop_residue_use_2030 IS 'CAPRI''s shares of the crop residues burned (CRBU), used for fuel (CRFU) and fed (CRFE) per member state or region, N2OREGIO of sim_ini_21730 (envind/gascoeff.gms l. 321-343), 0 where N2OREGIO holds none; the residues'' N2O x (1 - CRBU - CRFU - CRFE) (GWPN2OCRO_; KNOWN_ISSUES K189; tools/build/build_crop_residue_use_2030.py)';
INSERT INTO value_units VALUES
  ('env_crop_residue_use_2030', 'crbu', NULL, 'open', 'a share (0-1) of the crop residues'),
  ('env_crop_residue_use_2030', 'crfu', NULL, 'open', 'a share (0-1) of the crop residues'),
  ('env_crop_residue_use_2030', 'crfe', NULL, 'open', 'a share (0-1) of the crop residues');

-- file: capri_data/2017/environment/crop_residue_use_2017.csv
CREATE TABLE env_crop_residue_use_2017 (
    ms VARCHAR NOT NULL PRIMARY KEY,
    crbu DOUBLE NOT NULL CHECK (crbu >= 0 AND crbu <= 1),
    crfu DOUBLE NOT NULL CHECK (crfu >= 0 AND crfu <= 1),
    crfe DOUBLE NOT NULL CHECK (crfe >= 0 AND crfe <= 1)
);
COMMENT ON TABLE env_crop_residue_use_2017 IS 'CAPRI''s shares of the crop residues burned, used for fuel and fed (N2OREGIO, envind/gascoeff.gms l. 321-343: no year) for a base-year run (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_crop_residue_use_2030.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_crop_residue_use_2017', 'crbu', NULL, 'open', 'a share (0-1) of the crop residues'),
  ('env_crop_residue_use_2017', 'crfu', NULL, 'open', 'a share (0-1) of the crop residues'),
  ('env_crop_residue_use_2017', 'crfe', NULL, 'open', 'a share (0-1) of the crop residues');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/manure_gas_shares_ref_2030.csv
CREATE TABLE env_manure_gas_shares_ref_2030 (
    region VARCHAR NOT NULL,
    animal VARCHAR NOT NULL,
    source VARCHAR NOT NULL CHECK (source IN ('regional', 'national')),
    n2o_hs DOUBLE NOT NULL CHECK (n2o_hs >= 0),
    n2o_appl DOUBLE NOT NULL CHECK (n2o_appl >= 0),
    n2o_graz DOUBLE NOT NULL CHECK (n2o_graz >= 0),
    n2o_lea DOUBLE NOT NULL CHECK (n2o_lea >= 0),
    nh3_hs DOUBLE NOT NULL CHECK (nh3_hs >= 0),
    nh3_appl DOUBLE NOT NULL CHECK (nh3_appl >= 0),
    nh3_graz DOUBLE NOT NULL CHECK (nh3_graz >= 0),
    nox_hs DOUBLE NOT NULL CHECK (nox_hs >= 0),
    nox_appl DOUBLE NOT NULL CHECK (nox_appl >= 0),
    nox_graz DOUBLE NOT NULL CHECK (nox_graz >= 0),
    gas_tot DOUBLE NOT NULL CHECK (gas_tot >= 0),
    run_tot DOUBLE NOT NULL CHECK (run_tot >= 0),
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE env_manure_gas_shares_ref_2030 IS 'CAPRI''s 2030 reference''s manure N lost by gas and stage per kg of N excreted, per model region and animal (dataOut of res_2_1730greendeal_refdefaulta, ghgAbatement off: p_emiLoss; reports/calc_nbalance.gms l. 69-90, envind/gases.gms l. 640-643, 751-752), the CAPRI activities aggregated with LEVL x MANN; the accounts'' baseline manure gases (environment.manure_loss_base "capri"; KNOWN_ISSUES K189; tools/build/build_manure_gas_shares_ref_2030.py)';
INSERT INTO value_units VALUES
  ('env_manure_gas_shares_ref_2030', 'n2o_hs', NULL, 'open', 'a share (0-1) of the manure N excreted: N2O-N in housing and storage (N2OMAN / MANN x 28/44)'),
  ('env_manure_gas_shares_ref_2030', 'n2o_appl', NULL, 'open', 'a share (0-1) of the manure N excreted: N2O-N at application (N2OAPP)'),
  ('env_manure_gas_shares_ref_2030', 'n2o_graz', NULL, 'open', 'a share (0-1) of the manure N excreted: N2O-N at grazing (N2OGRA)'),
  ('env_manure_gas_shares_ref_2030', 'n2o_lea', NULL, 'open', 'a share (0-1) of the manure N excreted: N2O-N of the housing runoff (N2OLEA)'),
  ('env_manure_gas_shares_ref_2030', 'nh3_hs', NULL, 'open', 'a share (0-1) of the manure N excreted: NH3-N in housing and storage (NH3MAN / MANN)'),
  ('env_manure_gas_shares_ref_2030', 'nh3_appl', NULL, 'open', 'a share (0-1) of the manure N excreted: NH3-N at application (NH3APP)'),
  ('env_manure_gas_shares_ref_2030', 'nh3_graz', NULL, 'open', 'a share (0-1) of the manure N excreted: NH3-N at grazing (NH3GRA)'),
  ('env_manure_gas_shares_ref_2030', 'nox_hs', NULL, 'open', 'a share (0-1) of the manure N excreted: NOx-N in housing and storage (NOXMAN)'),
  ('env_manure_gas_shares_ref_2030', 'nox_appl', NULL, 'open', 'a share (0-1) of the manure N excreted: NOx-N at application (NOXAPP)'),
  ('env_manure_gas_shares_ref_2030', 'nox_graz', NULL, 'open', 'a share (0-1) of the manure N excreted: NOx-N at grazing (NOXGRA)'),
  ('env_manure_gas_shares_ref_2030', 'gas_tot', NULL, 'open', 'a share (0-1) of the manure N excreted: N of every gas, N2 included, at every stage (GASANI / MANN)'),
  ('env_manure_gas_shares_ref_2030', 'run_tot', NULL, 'open', 'a share (0-1) of the manure N excreted: N run off (RUNANI / MANN)');

-- file: capri_data/2017/environment/manure_gas_shares_ref_2017.csv
CREATE TABLE env_manure_gas_shares_ref_2017 (
    region VARCHAR NOT NULL,
    animal VARCHAR NOT NULL,
    source VARCHAR NOT NULL CHECK (source IN ('regional', 'national')),
    n2o_hs DOUBLE NOT NULL CHECK (n2o_hs >= 0),
    n2o_appl DOUBLE NOT NULL CHECK (n2o_appl >= 0),
    n2o_graz DOUBLE NOT NULL CHECK (n2o_graz >= 0),
    n2o_lea DOUBLE NOT NULL CHECK (n2o_lea >= 0),
    nh3_hs DOUBLE NOT NULL CHECK (nh3_hs >= 0),
    nh3_appl DOUBLE NOT NULL CHECK (nh3_appl >= 0),
    nh3_graz DOUBLE NOT NULL CHECK (nh3_graz >= 0),
    nox_hs DOUBLE NOT NULL CHECK (nox_hs >= 0),
    nox_appl DOUBLE NOT NULL CHECK (nox_appl >= 0),
    nox_graz DOUBLE NOT NULL CHECK (nox_graz >= 0),
    gas_tot DOUBLE NOT NULL CHECK (gas_tot >= 0),
    run_tot DOUBLE NOT NULL CHECK (run_tot >= 0),
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE env_manure_gas_shares_ref_2017 IS 'CAPRI''s manure N losses by gas and stage per kg excreted for a base-year run: each CAPRI animal''s shares the reference''s (ScenYear 2020 factors), CAPREG''s 2017 LEVL x MANN as the weights (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_manure_gas_shares_ref_2030.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_manure_gas_shares_ref_2017', 'n2o_hs', NULL, 'open', 'a share (0-1) of the manure N excreted: N2O-N in housing and storage (N2OMAN / MANN x 28/44)'),
  ('env_manure_gas_shares_ref_2017', 'n2o_appl', NULL, 'open', 'a share (0-1) of the manure N excreted: N2O-N at application (N2OAPP)'),
  ('env_manure_gas_shares_ref_2017', 'n2o_graz', NULL, 'open', 'a share (0-1) of the manure N excreted: N2O-N at grazing (N2OGRA)'),
  ('env_manure_gas_shares_ref_2017', 'n2o_lea', NULL, 'open', 'a share (0-1) of the manure N excreted: N2O-N of the housing runoff (N2OLEA)'),
  ('env_manure_gas_shares_ref_2017', 'nh3_hs', NULL, 'open', 'a share (0-1) of the manure N excreted: NH3-N in housing and storage (NH3MAN / MANN)'),
  ('env_manure_gas_shares_ref_2017', 'nh3_appl', NULL, 'open', 'a share (0-1) of the manure N excreted: NH3-N at application (NH3APP)'),
  ('env_manure_gas_shares_ref_2017', 'nh3_graz', NULL, 'open', 'a share (0-1) of the manure N excreted: NH3-N at grazing (NH3GRA)'),
  ('env_manure_gas_shares_ref_2017', 'nox_hs', NULL, 'open', 'a share (0-1) of the manure N excreted: NOx-N in housing and storage (NOXMAN)'),
  ('env_manure_gas_shares_ref_2017', 'nox_appl', NULL, 'open', 'a share (0-1) of the manure N excreted: NOx-N at application (NOXAPP)'),
  ('env_manure_gas_shares_ref_2017', 'nox_graz', NULL, 'open', 'a share (0-1) of the manure N excreted: NOx-N at grazing (NOXGRA)'),
  ('env_manure_gas_shares_ref_2017', 'gas_tot', NULL, 'open', 'a share (0-1) of the manure N excreted: N of every gas, N2 included, at every stage (GASANI / MANN)'),
  ('env_manure_gas_shares_ref_2017', 'run_tot', NULL, 'open', 'a share (0-1) of the manure N excreted: N run off (RUNANI / MANN)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/manure_housing_losses_2030.csv
CREATE TABLE env_manure_housing_losses_2030 (
    region VARCHAR NOT NULL,
    animal VARCHAR NOT NULL,
    loss_share DOUBLE NOT NULL,
    source VARCHAR NOT NULL,
    PRIMARY KEY (region, animal, source)
);
COMMENT ON TABLE env_manure_housing_losses_2030 IS 'CAPRI''s manure N lost in housing and storage, per model region and animal (fertDistExcr_ input). (tools/build/build_manure_losses.py)';
INSERT INTO value_units VALUES
  ('env_manure_housing_losses_2030', 'loss_share', NULL, 'open', 'manure_housing_losses_2030.loss_share: unit to be established');

-- file: capri_data/2017/environment/manure_housing_losses_2017.csv
CREATE TABLE env_manure_housing_losses_2017 (
    region VARCHAR NOT NULL,
    animal VARCHAR NOT NULL,
    loss_share DOUBLE NOT NULL,
    source VARCHAR NOT NULL,
    PRIMARY KEY (region, animal, source)
);
COMMENT ON TABLE env_manure_housing_losses_2017 IS 'CAPRI''s manure N lost in housing and storage per kg excreted for a base-year run: each CAPRI animal''s share the reference''s (ScenYear 2020 factors at any year after 2010), CAPREG''s 2017 LEVL x MANN as the weights (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_manure_losses.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_manure_housing_losses_2017', 'loss_share', NULL, 'open', 'manure_housing_losses_2017.loss_share: unit to be established');

-- file: capri_data/2017/environment/manure_n2o_factors.csv
CREATE TABLE env_manure_n2o_factors (
    region VARCHAR NOT NULL,
    animal VARCHAR NOT NULL,
    capri_region VARCHAR NOT NULL,
    f_man DOUBLE NOT NULL,
    f_app DOUBLE NOT NULL,
    f_gra DOUBLE NOT NULL,
    f_lea DOUBLE NOT NULL,
    PRIMARY KEY (region, animal, capri_region)
);
COMMENT ON TABLE env_manure_n2o_factors IS 'CAPRI''s manure N2O by source, per model region and animal, and the ammonia technologies'' N2O effects. (tools/build/build_manure_n2o.py)';
INSERT INTO value_units VALUES
  ('env_manure_n2o_factors', 'f_man', NULL, 'open', 'manure_n2o_factors.f_man: unit to be established'),
  ('env_manure_n2o_factors', 'f_app', NULL, 'open', 'manure_n2o_factors.f_app: unit to be established'),
  ('env_manure_n2o_factors', 'f_gra', NULL, 'open', 'manure_n2o_factors.f_gra: unit to be established'),
  ('env_manure_n2o_factors', 'f_lea', NULL, 'open', 'manure_n2o_factors.f_lea: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/manure_n2o_tech_2030.csv
CREATE TABLE env_manure_n2o_tech_2030 (
    region VARCHAR NOT NULL,
    animal VARCHAR NOT NULL,
    technology VARCHAR NOT NULL,
    r_hou DOUBLE NOT NULL,
    r_app DOUBLE NOT NULL,
    PRIMARY KEY (region, animal, technology)
);
COMMENT ON TABLE env_manure_n2o_tech_2030 IS 'CAPRI''s manure N2O by source, per model region and animal, and the ammonia technologies'' N2O effects. (tools/build/build_manure_n2o.py) The 2030 run''s (capri_data/2017/environment/manure_n2o_tech.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('env_manure_n2o_tech_2030', 'r_hou', NULL, 'open', 'manure_n2o_tech_2030.r_hou: unit to be established'),
  ('env_manure_n2o_tech_2030', 'r_app', NULL, 'open', 'manure_n2o_tech_2030.r_app: unit to be established');

-- file: capri_data/2017/environment/manure_n2o_tech_2017.csv
CREATE TABLE env_manure_n2o_tech_2017 (
    region VARCHAR NOT NULL,
    animal VARCHAR NOT NULL,
    technology VARCHAR NOT NULL,
    r_hou DOUBLE NOT NULL,
    r_app DOUBLE NOT NULL,
    PRIMARY KEY (region, animal, technology)
);
COMMENT ON TABLE env_manure_n2o_tech_2017 IS 'CAPRI''s manure N2O by source, per model region and animal, and the ammonia technologies'' N2O effects. (tools/build/build_manure_n2o.py) The base year''s (2017): the sub-activities'' weights of CAPREG''''s 2017 animals (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('env_manure_n2o_tech_2017', 'r_hou', NULL, 'open', 'manure_n2o_tech_2017.r_hou: unit to be established'),
  ('env_manure_n2o_tech_2017', 'r_app', NULL, 'open', 'manure_n2o_tech_2017.r_app: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/manure_trade_2030.csv
CREATE TABLE env_manure_trade_2030 (
    region VARCHAR NOT NULL,
    export_share DOUBLE NOT NULL,
    import_kg_n_per_ha DOUBLE NOT NULL,
    source VARCHAR NOT NULL,
    PRIMARY KEY (region, source)
);
COMMENT ON TABLE env_manure_trade_2030 IS 'CAPRI''s 2030 manure trade per model region (manureTradeNew; Sprint 9j). (tools/build/build_manure_trade_base.py)';
INSERT INTO value_units VALUES
  ('env_manure_trade_2030', 'export_share', NULL, 'open', 'manure_trade_2030.export_share: unit to be established'),
  ('env_manure_trade_2030', 'import_kg_n_per_ha', NULL, 'open', 'manure_trade_2030.import_kg_n_per_ha: unit to be established');

-- file: capri_data/2017/environment/manure_trade_2017.csv
CREATE TABLE env_manure_trade_2017 (
    region VARCHAR NOT NULL,
    export_share DOUBLE NOT NULL,
    import_kg_n_per_ha DOUBLE NOT NULL,
    source VARCHAR NOT NULL,
    PRIMARY KEY (region, source)
);
COMMENT ON TABLE env_manure_trade_2017 IS 'CAPRI''s manure trade per model region at the base year: p_priorMTrade postMode MANN at BAS (priFertDist_<CC>1730defaulta) and CAPREG''s 2017 excretion (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_manure_trade_base.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_manure_trade_2017', 'export_share', NULL, 'open', 'manure_trade_2017.export_share: unit to be established'),
  ('env_manure_trade_2017', 'import_kg_n_per_ha', NULL, 'open', 'manure_trade_2017.import_kg_n_per_ha: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/manure_pool_market_2030.csv
CREATE TABLE env_manure_pool_market_2030 (
    region VARCHAR NOT NULL,
    fout VARCHAR NOT NULL,
    supply_t DOUBLE NOT NULL,
    dual_cal_eur_t DOUBLE NOT NULL,
    slope_capri DOUBLE NOT NULL,
    es_slope DOUBLE NOT NULL,
    dual_cal DOUBLE NOT NULL,
    base_net_export_kt DOUBLE NOT NULL,
    buffer DOUBLE NOT NULL,
    buffer_greendeal DOUBLE NOT NULL,
    base_export_kt DOUBLE NOT NULL,
    base_import_kt DOUBLE NOT NULL,
    sell_slope DOUBLE NOT NULL,
    buy_slope DOUBLE NOT NULL,
    open_export DOUBLE NOT NULL,
    open_import DOUBLE NOT NULL,
    PRIMARY KEY (region, fout)
);
COMMENT ON TABLE env_manure_pool_market_2030 IS 'CAPRI''s manure pool market terms per CAPRI region and manure nutrient (MANN, MANP, MANK): the manure distributed to crops, the calibration dual, CAPRI''s excess-supply slope p_mPoolSupSlope and its value in the model''s units (manuremarket/declare_manure_market.gms l. 466-505; outer_loop.manure_pool_form "capri"); the region''s gross trade at the calibration point, its trade cost slopes and the opening costs of the direction it does not trade (supply/define_manure_trade_costs.gms; supply.manure_trade_form "capri"). (tools/build/build_manure_pool_market.py)';
INSERT INTO value_units VALUES
  ('env_manure_pool_market_2030', 'supply_t', 'U_Ton', 'capri', 'sum of p_priFertDist postMode EXCR over the fertiliser groups (v_fertDist, t)'),
  ('env_manure_pool_market_2030', 'dual_cal_eur_t', 'U_EuPerTon', 'capri', 'p_dualValueManureCal (CAPRI''s 2030 money): ManureNPK_.M, the supply model objective in 1000 EUR over the balance in 1000 t'),
  ('env_manure_pool_market_2030', 'slope_capri', 'U_1000tPerEuPerTon', 'capri', 'p_mPoolSupSlope = 0.01 supply_t / dual_cal_eur_t, used with the excess supply in kt'),
  ('env_manure_pool_market_2030', 'es_slope', 'U_TonPer1000EuPerTon', 'builder', 'slope_capri x 1000 x 1000 x deflator(2030)'),
  ('env_manure_pool_market_2030', 'dual_cal', 'U_1000EuPerTon', 'builder', 'dual_cal_eur_t / 1000 / deflator(2030)'),
  ('env_manure_pool_market_2030', 'base_net_export_kt', 'U_1000t', 'capri', 'p_priorMTrade(r, "postMode", FOUT, 2030): net manure export at the calibration point, 1000 t of nutrient (v_manureExports, v_manureImports: 1000 t)'),
  ('env_manure_pool_market_2030', 'buffer', 'U_1000EuPerTon', 'builder', 'p_mTradeAutarkyBuffer 10 EUR per t / 1000 / deflator(2030)'),
  ('env_manure_pool_market_2030', 'buffer_greendeal', 'U_1000EuPerTon', 'builder', 'p_mTradeAutarkyBuffer in the Green Deal group (50,000 EUR per t for the isolated pools) / 1000 / deflator(2030)'),
  ('env_manure_pool_market_2030', 'base_export_kt', 'U_1000t', 'capri', 'p_manureExports(r, FOUT, 2030): gross manure exports at the calibration point, 1000 t of nutrient'),
  ('env_manure_pool_market_2030', 'base_import_kt', 'U_1000t', 'capri', 'p_manureImports(r, FOUT, 2030): gross manure imports at the calibration point, 1000 t of nutrient'),
  ('env_manure_pool_market_2030', 'sell_slope', 'U_1000EuPerTonPerTon', 'builder', 'p_manureSellCostSlope (EUR per t per 1000 t) / 1000 / 1000 / deflator(2030)'),
  ('env_manure_pool_market_2030', 'buy_slope', 'U_1000EuPerTonPerTon', 'builder', 'p_manureBuyCostSlope (EUR per t per 1000 t) / 1000 / 1000 / deflator(2030)'),
  ('env_manure_pool_market_2030', 'open_export', 'U_1000EuPerTon', 'builder', 'zero where the region exports at calibration, else p_manureSellCostConst - (p_manurePoolPrice - p_dualValueManureCal), / 1000 / deflator(2030)'),
  ('env_manure_pool_market_2030', 'open_import', 'U_1000EuPerTon', 'builder', 'zero where the region imports at calibration, else p_manureBuyCostConst + (p_manurePoolPrice - p_dualValueManureCal), / 1000 / deflator(2030)');

-- file: capri_data/2017/environment/manure_value_cal_2017.csv
CREATE TABLE env_manure_value_cal_2017 (
    region VARCHAR NOT NULL,
    fout VARCHAR NOT NULL CHECK (fout IN ('MANN', 'MANP', 'MANK')),
    dual_cal DOUBLE NOT NULL,
    source VARCHAR NOT NULL CHECK (source IN ('model', 'start')),
    PRIMARY KEY (region, fout)
);
COMMENT ON TABLE env_manure_value_cal_2017 IS 'The model''s calibration value of manure at the base year per CAPRI region and manure nutrient: CAPRI''s p_dualValueManureCal (ManureNPK_.M at the calibration point, supply/define_manure_trade_costs.gms l. 142-146) of its ex-post mode, whose files are not available (CAPRI''s are its baselines''); each region''s value of N, P2O5 and K2O at its solution of a base-year run''s first pass (projection.sim_year = 2017), a fixed point with the pool terms built from it (source model); start: CAPRI''s 2030 dual, kept where a region has no regional model (KNOWN_ISSUES K252). Written by tools/run/base_year_manure_values.py, read by tools/build/build_manure_pool_market.py --year 2017.';
INSERT INTO value_units VALUES
  ('env_manure_value_cal_2017', 'dual_cal', 'U_1000EuPerTon', 'builder', 'tools/run/base_year_manure_values.py: the regional model''s value of the nutrient at its calibration point (capri_mod/supply/regional_nlp/response.py manure_values), EUR 1000 of 2017 per t of nutrient');

-- file: capri_data/2017/environment/manure_pool_market_2017.csv
CREATE TABLE env_manure_pool_market_2017 (
    region VARCHAR NOT NULL,
    fout VARCHAR NOT NULL,
    supply_t DOUBLE NOT NULL,
    dual_cal_eur_t DOUBLE NOT NULL,
    slope_capri DOUBLE NOT NULL,
    es_slope DOUBLE NOT NULL,
    dual_cal DOUBLE NOT NULL,
    base_net_export_kt DOUBLE NOT NULL,
    buffer DOUBLE NOT NULL,
    buffer_greendeal DOUBLE NOT NULL,
    base_export_kt DOUBLE NOT NULL,
    base_import_kt DOUBLE NOT NULL,
    sell_slope DOUBLE NOT NULL,
    buy_slope DOUBLE NOT NULL,
    open_export DOUBLE NOT NULL,
    open_import DOUBLE NOT NULL,
    PRIMARY KEY (region, fout)
);
COMMENT ON TABLE env_manure_pool_market_2017 IS 'CAPRI''s manure pool market terms at the base year per CAPRI region and manure nutrient (MANN, MANP, MANK), for a base-year run (KNOWN_ISSUES K252): the manure distributed to crops (p_priFertDist postMode EXCR at BAS), the calibration value of manure (the model''s, manure_value_cal_2017.csv), CAPRI''s excess-supply slope p_mPoolSupSlope and its value in the model''s units (manuremarket/declare_manure_market.gms l. 466-505); the region''s gross trade at the calibration point (p_manureExports, p_manureImports at BAS), its trade cost slopes (from CAPREG''s 2017 excretion) and the opening costs of the direction it does not trade (supply/define_manure_trade_costs.gms, FINALIZE). (tools/build/build_manure_pool_market.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_manure_pool_market_2017', 'supply_t', 'U_Ton', 'capri', 'sum of p_priFertDist postMode EXCR at BAS over the fertiliser groups (v_fertDist, t)'),
  ('env_manure_pool_market_2017', 'dual_cal_eur_t', 'U_EuPerTon', 'capri', 'p_dualValueManureCal at the base year (EUR of 2017 per t): the model''s calibration value (manure_value_cal_2017.csv dual_cal x 1000), a zero taken as 1000 (l. 145-146)'),
  ('env_manure_pool_market_2017', 'slope_capri', 'U_1000tPerEuPerTon', 'capri', 'p_mPoolSupSlope = 0.01 supply_t / dual_cal_eur_t, used with the excess supply in kt'),
  ('env_manure_pool_market_2017', 'es_slope', 'U_TonPer1000EuPerTon', 'builder', 'slope_capri x 1000 x 1000 x deflator(2017)'),
  ('env_manure_pool_market_2017', 'dual_cal', 'U_1000EuPerTon', 'builder', 'dual_cal_eur_t / 1000 / deflator(2017)'),
  ('env_manure_pool_market_2017', 'base_net_export_kt', 'U_1000t', 'capri', 'p_priorMTrade(r, "postMode", FOUT, "BAS"): net manure export at the calibration point, 1000 t of nutrient (v_manureExports, v_manureImports: 1000 t)'),
  ('env_manure_pool_market_2017', 'buffer', 'U_1000EuPerTon', 'builder', 'p_mTradeAutarkyBuffer 10 EUR per t / 1000 / deflator(2017)'),
  ('env_manure_pool_market_2017', 'buffer_greendeal', 'U_1000EuPerTon', 'builder', 'p_mTradeAutarkyBuffer in the Green Deal group (50,000 EUR per t for the isolated pools) / 1000 / deflator(2017)'),
  ('env_manure_pool_market_2017', 'base_export_kt', 'U_1000t', 'capri', 'p_manureExports(r, FOUT, "BAS"): gross manure exports at the calibration point, 1000 t of nutrient'),
  ('env_manure_pool_market_2017', 'base_import_kt', 'U_1000t', 'capri', 'p_manureImports(r, FOUT, "BAS"): gross manure imports at the calibration point, 1000 t of nutrient'),
  ('env_manure_pool_market_2017', 'sell_slope', 'U_1000EuPerTonPerTon', 'builder', 'p_manureSellCostSlope (EUR per t per 1000 t; 50 / (GROF / 100), GROF from CAPREG''s 2017 EXCRET x UAAR) / 1000 / 1000 / deflator(2017)'),
  ('env_manure_pool_market_2017', 'buy_slope', 'U_1000EuPerTonPerTon', 'builder', 'p_manureBuyCostSlope (EUR per t per 1000 t; as the sell slope) / 1000 / 1000 / deflator(2017)'),
  ('env_manure_pool_market_2017', 'open_export', 'U_1000EuPerTon', 'builder', 'zero where the region exports at calibration, else p_manureSellCostConst - (p_manurePoolPrice - p_dualValueManureCal), / 1000 / deflator(2017)'),
  ('env_manure_pool_market_2017', 'open_import', 'U_1000EuPerTon', 'builder', 'zero where the region imports at calibration, else p_manureBuyCostConst + (p_manurePoolPrice - p_dualValueManureCal), / 1000 / deflator(2017)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/manure_pool_calibration_2030.csv
CREATE TABLE env_manure_pool_calibration_2030 (
    fout VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL CHECK ("item" IN ('price_cal_eur_t', 'price_cal', 'base_flow_kt', 'trade_cost')),
    pool VARCHAR NOT NULL,
    to_pool VARCHAR,                         -- empty: a pool's row (price_cal_eur_t, price_cal); else the link pool -> to_pool
    "value" DOUBLE NOT NULL,
    UNIQUE (fout, "item", pool, to_pool)
);
COMMENT ON TABLE env_manure_pool_calibration_2030 IS 'CAPRI''s calibration of its manure pool market (m_mPoolMarketCal, manuremarket/declare_manure_market.gms l. 168-211, 300-395) solved on CAPRI''s data per manure nutrient: the pools'' price wedges v_mPoolPriceCal (item price_cal_eur_t, CAPRI''s 2030 money; price_cal, the model''s units) the links'' trade at the calibration point (base_flow_kt, pool -> to_pool) and CAPRI''s 2030 trade costs of the links (trade_cost); read by the pool market with outer_loop.manure_pool_calibration "capri" (KNOWN_ISSUES K248). (tools/build/build_manure_pool_calibration.py)';
INSERT INTO value_units VALUES
  ('env_manure_pool_calibration_2030', 'value', NULL, 'open', 'manure_pool_calibration_2030.value: by item: price_cal_eur_t EUR per t (CAPRI''s 2030 money), price_cal EUR 1000 (2017 money) per t (/ 1000 / deflator(2030)), base_flow_kt 1000 t of nutrient, trade_cost EUR 1000 (2017 money) per t (CAPRI''s 2030 p_mPoolTradeCost / 1000 / deflator(2030))');

-- file: capri_data/2017/environment/manure_pool_calibration_2017.csv
CREATE TABLE env_manure_pool_calibration_2017 (
    fout VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL CHECK ("item" IN ('price_cal_eur_t', 'price_cal', 'base_flow_kt', 'trade_cost')),
    pool VARCHAR NOT NULL,
    to_pool VARCHAR,                         -- empty: a pool's row (price_cal_eur_t, price_cal); else the link pool -> to_pool
    "value" DOUBLE NOT NULL,
    UNIQUE (fout, "item", pool, to_pool)
);
COMMENT ON TABLE env_manure_pool_calibration_2017 IS 'CAPRI''s calibration of its manure pool market (m_mPoolMarketCal, manuremarket/declare_manure_market.gms l. 168-211, 300-395) at the base year, for a base-year run (KNOWN_ISSUES K252), solved on the base year''s records of CAPRI''s files (p_priorMTrade postMode, p_manureExportsToThirdCountries and p_manurePoolPrice at BAS, manure_pool_inputs_bas.parquet) with the haul cost of 2017, per manure nutrient: the pools'' price wedges v_mPoolPriceCal (price_cal_eur_t, EUR per t of 2017; price_cal, the model''s units), the links'' trade at the calibration point (base_flow_kt, pool -> to_pool) and the links'' trade costs (trade_cost). (tools/build/build_manure_pool_calibration.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_manure_pool_calibration_2017', 'value', NULL, 'open', 'manure_pool_calibration_2017.value: by item: price_cal_eur_t EUR per t (2017 money), price_cal EUR 1000 (2017 money) per t (/ 1000 / deflator(2017)), base_flow_kt 1000 t of nutrient, trade_cost EUR 1000 (2017 money) per t (p_mPoolTradeCost / 1000 / deflator(2017))');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/n_deposition_regional_2030.csv
CREATE TABLE env_n_deposition_regional_2030 (
    region VARCHAR NOT NULL,
    deposition_kg_n_per_ha DOUBLE NOT NULL,
    source VARCHAR NOT NULL,
    PRIMARY KEY (region, source)
);
COMMENT ON TABLE env_n_deposition_regional_2030 IS 'Atmospheric N deposition and the fertiliser substitution terms per model region, from CAPRI''s 2030 reference. (tools/build/build_n_deposition_substitution.py) The 2030 run''s (capri_data/2017/environment/n_deposition_regional.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('env_n_deposition_regional_2030', 'deposition_kg_n_per_ha', NULL, 'open', 'n_deposition_regional_2030.deposition_kg_n_per_ha: unit to be established');

-- file: capri_data/2017/environment/n_deposition_regional_2017.csv
CREATE TABLE env_n_deposition_regional_2017 (
    region VARCHAR NOT NULL,
    deposition_kg_n_per_ha DOUBLE NOT NULL,
    source VARCHAR NOT NULL,
    PRIMARY KEY (region, source)
);
COMMENT ON TABLE env_n_deposition_regional_2017 IS 'Atmospheric N deposition and the fertiliser substitution terms per model region, from CAPRI''s 2030 reference. (tools/build/build_n_deposition_substitution.py) The base year''s: CAPREG''s 2017 ATMOSD (capri_gnb_components_2017.csv; KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('env_n_deposition_regional_2017', 'deposition_kg_n_per_ha', NULL, 'open', 'n_deposition_regional_2017.deposition_kg_n_per_ha: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/npk_crop_coefs_2030.csv
CREATE TABLE env_npk_crop_coefs_2030 (
    capri_region VARCHAR NOT NULL,
    model_crop VARCHAR NOT NULL,
    nutrient VARCHAR NOT NULL,
    levl_kha DOUBLE NOT NULL,
    need_kg_ha DOUBLE NOT NULL,
    pool_kg_ha DOUBLE NOT NULL,
    own_kg_ha DOUBLE NOT NULL,
    mine_kg_ha DOUBLE NOT NULL,
    add_share DOUBLE NOT NULL,
    PRIMARY KEY (capri_region, model_crop, nutrient)
);
COMMENT ON TABLE env_npk_crop_coefs_2030 IS 'CAPRI''s crop nutrient balance for N, P and K (supply/supply_model.gms NUTNED_, fertDistMine_, fertDistExcr_, (tools/build/build_npk_balance_2030.py)';
INSERT INTO value_units VALUES
  ('env_npk_crop_coefs_2030', 'levl_kha', NULL, 'open', 'npk_crop_coefs_2030.levl_kha: unit to be established'),
  ('env_npk_crop_coefs_2030', 'need_kg_ha', NULL, 'open', 'npk_crop_coefs_2030.need_kg_ha: unit to be established'),
  ('env_npk_crop_coefs_2030', 'pool_kg_ha', NULL, 'open', 'npk_crop_coefs_2030.pool_kg_ha: unit to be established'),
  ('env_npk_crop_coefs_2030', 'own_kg_ha', NULL, 'open', 'npk_crop_coefs_2030.own_kg_ha: unit to be established'),
  ('env_npk_crop_coefs_2030', 'mine_kg_ha', NULL, 'open', 'npk_crop_coefs_2030.mine_kg_ha: unit to be established'),
  ('env_npk_crop_coefs_2030', 'add_share', 'U_ratio', 'capri', 'the additive need factor''s share of the crop''s NUTNED_ need at CAPRI''s 2030 solution: v_cropNutNeedAddFact x DEFR x SQRT(...) x (1 + p_technFact) / need_kg_ha (supply/supply_model.gms l. 1095-1125; sim_ini_21730, supply/prep_sim.gms l. 30-31), at most 1');

-- file: capri_data/2017/environment/npk_crop_coefs_2017.csv
CREATE TABLE env_npk_crop_coefs_2017 (
    capri_region VARCHAR NOT NULL,
    model_crop VARCHAR NOT NULL,
    nutrient VARCHAR NOT NULL,
    levl_kha DOUBLE NOT NULL,
    need_kg_ha DOUBLE NOT NULL,
    pool_kg_ha DOUBLE NOT NULL,
    own_kg_ha DOUBLE NOT NULL,
    mine_kg_ha DOUBLE NOT NULL,
    add_share DOUBLE NOT NULL,
    PRIMARY KEY (capri_region, model_crop, nutrient)
);
COMMENT ON TABLE env_npk_crop_coefs_2017 IS 'CAPRI''s report of its crop nutrient balance at the base year (KNOWN_ISSUES K252; CAPRI''s ex-post mode: the fertiliser calibration at bas, whose solution is the posterior of CAPRI''s base year estimation, p_priFertDist postMode BAS; with CAPREG''s 2017 data, fertned''s 2017 retention, the need factors at BAS and CAPREG''s mineral N losses NUTNED_ closes per group within 1.2e-4), the same columns as the 2030 file (tools/build/build_npk_balance_2030.py --year 2017): per CAPRI region, model crop and nutrient the managed need, the residue pool and own residues, the mineral flow, the additive need share';
INSERT INTO value_units VALUES
  ('env_npk_crop_coefs_2017', 'levl_kha', NULL, 'open', 'npk_crop_coefs_2017.levl_kha: unit to be established'),
  ('env_npk_crop_coefs_2017', 'need_kg_ha', NULL, 'open', 'npk_crop_coefs_2017.need_kg_ha: unit to be established'),
  ('env_npk_crop_coefs_2017', 'pool_kg_ha', NULL, 'open', 'npk_crop_coefs_2017.pool_kg_ha: unit to be established'),
  ('env_npk_crop_coefs_2017', 'own_kg_ha', NULL, 'open', 'npk_crop_coefs_2017.own_kg_ha: unit to be established'),
  ('env_npk_crop_coefs_2017', 'mine_kg_ha', NULL, 'open', 'npk_crop_coefs_2017.mine_kg_ha: unit to be established'),
  ('env_npk_crop_coefs_2017', 'add_share', 'U_ratio', 'capri', 'the additive need factor''s share of the crop''s NUTNED_ need at CAPRI''s 2030 solution: v_cropNutNeedAddFact x DEFR x SQRT(...) x (1 + p_technFact) / need_kg_ha (supply/supply_model.gms l. 1095-1125; sim_ini_21730, supply/prep_sim.gms l. 30-31), at most 1');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/npk_region_2030.csv
CREATE TABLE env_npk_region_2030 (
    capri_region VARCHAR NOT NULL,
    "level" VARCHAR NOT NULL,
    nutrient VARCHAR NOT NULL,
    mine_eff DOUBLE NOT NULL,
    excr_avail DOUBLE NOT NULL,
    cres_avail DOUBLE NOT NULL,
    uvag_eur_t DOUBLE NOT NULL,
    mine_kt DOUBLE NOT NULL,
    excr_kt DOUBLE NOT NULL,
    pool_kt DOUBLE NOT NULL,
    own_kt DOUBLE NOT NULL,
    need_kt DOUBLE NOT NULL,
    land_kha DOUBLE NOT NULL,
    pool_scale DOUBLE NOT NULL,
    fout_uvag_eur_t DOUBLE NOT NULL CHECK (fout_uvag_eur_t > 0),   -- the nutrient's output (MANN, MANP, MANK), K212
    PRIMARY KEY (capri_region, "level", nutrient)
);
COMMENT ON TABLE env_npk_region_2030 IS 'CAPRI''s crop nutrient balance for N, P and K (supply/supply_model.gms NUTNED_, fertDistMine_, fertDistExcr_, (tools/build/build_npk_balance_2030.py)';
INSERT INTO value_units VALUES
  ('env_npk_region_2030', 'mine_eff', NULL, 'open', 'npk_region_2030.mine_eff: unit to be established'),
  ('env_npk_region_2030', 'excr_avail', NULL, 'open', 'npk_region_2030.excr_avail: unit to be established'),
  ('env_npk_region_2030', 'cres_avail', NULL, 'open', 'npk_region_2030.cres_avail: unit to be established'),
  ('env_npk_region_2030', 'uvag_eur_t', NULL, 'open', 'npk_region_2030.uvag_eur_t: unit to be established'),
  ('env_npk_region_2030', 'mine_kt', NULL, 'open', 'npk_region_2030.mine_kt: unit to be established'),
  ('env_npk_region_2030', 'excr_kt', NULL, 'open', 'npk_region_2030.excr_kt: unit to be established'),
  ('env_npk_region_2030', 'pool_kt', NULL, 'open', 'npk_region_2030.pool_kt: unit to be established'),
  ('env_npk_region_2030', 'own_kt', NULL, 'open', 'npk_region_2030.own_kt: unit to be established'),
  ('env_npk_region_2030', 'need_kt', NULL, 'open', 'npk_region_2030.need_kt: unit to be established'),
  ('env_npk_region_2030', 'land_kha', NULL, 'open', 'npk_region_2030.land_kha: unit to be established'),
  ('env_npk_region_2030', 'pool_scale', NULL, 'open', 'npk_region_2030.pool_scale: unit to be established'),
  ('env_npk_region_2030', 'fout_uvag_eur_t', 'U_EuPerTon', 'capri', 'CAPRI''s UVAG of MANN, MANP, MANK at 2030 in 2017 money: the member state''s DATA(MS, "UVAG", FOUT, "BAS") of sim_ini_21730 x p_inflationFactor / the deflator (capmod/inflation_and_trend_interpolation.gms l. 67-72)');

-- file: capri_data/2017/environment/npk_region_2017.csv
CREATE TABLE env_npk_region_2017 (
    capri_region VARCHAR NOT NULL,
    "level" VARCHAR NOT NULL,
    nutrient VARCHAR NOT NULL,
    mine_eff DOUBLE NOT NULL,
    excr_avail DOUBLE NOT NULL,
    cres_avail DOUBLE NOT NULL,
    uvag_eur_t DOUBLE NOT NULL,
    mine_kt DOUBLE NOT NULL,
    excr_kt DOUBLE NOT NULL,
    pool_kt DOUBLE NOT NULL,
    own_kt DOUBLE NOT NULL,
    need_kt DOUBLE NOT NULL,
    land_kha DOUBLE NOT NULL,
    pool_scale DOUBLE NOT NULL,
    fout_uvag_eur_t DOUBLE NOT NULL CHECK (fout_uvag_eur_t > 0),   -- the nutrient's output (MANN, MANP, MANK), K212
    PRIMARY KEY (capri_region, "level", nutrient)
);
COMMENT ON TABLE env_npk_region_2017 IS 'CAPRI''s report of its crop nutrient balance at the base year (KNOWN_ISSUES K252; CAPRI''s ex-post mode: the fertiliser calibration at bas, whose solution is the posterior of CAPRI''s base year estimation, p_priFertDist postMode BAS; with CAPREG''s 2017 data, fertned''s 2017 retention, the need factors at BAS and CAPREG''s mineral N losses NUTNED_ closes per group within 1.2e-4), the same columns as the 2030 file (tools/build/build_npk_balance_2030.py --year 2017): per CAPRI region and nutrient the mineral efficiency, manure and residue availability, CAPREG''s 2017 unit values (the model''s 2017 money) and the flows';
INSERT INTO value_units VALUES
  ('env_npk_region_2017', 'mine_eff', NULL, 'open', 'npk_region_2017.mine_eff: unit to be established'),
  ('env_npk_region_2017', 'excr_avail', NULL, 'open', 'npk_region_2017.excr_avail: unit to be established'),
  ('env_npk_region_2017', 'cres_avail', NULL, 'open', 'npk_region_2017.cres_avail: unit to be established'),
  ('env_npk_region_2017', 'uvag_eur_t', NULL, 'open', 'npk_region_2017.uvag_eur_t: unit to be established'),
  ('env_npk_region_2017', 'mine_kt', NULL, 'open', 'npk_region_2017.mine_kt: unit to be established'),
  ('env_npk_region_2017', 'excr_kt', NULL, 'open', 'npk_region_2017.excr_kt: unit to be established'),
  ('env_npk_region_2017', 'pool_kt', NULL, 'open', 'npk_region_2017.pool_kt: unit to be established'),
  ('env_npk_region_2017', 'own_kt', NULL, 'open', 'npk_region_2017.own_kt: unit to be established'),
  ('env_npk_region_2017', 'need_kt', NULL, 'open', 'npk_region_2017.need_kt: unit to be established'),
  ('env_npk_region_2017', 'land_kha', NULL, 'open', 'npk_region_2017.land_kha: unit to be established'),
  ('env_npk_region_2017', 'pool_scale', NULL, 'open', 'npk_region_2017.pool_scale: unit to be established'),
  ('env_npk_region_2017', 'fout_uvag_eur_t', 'U_EuPerTon', 'capri', 'CAPRI''s UVAG of MANN, MANP, MANK at 2030 in 2017 money: the member state''s DATA(MS, "UVAG", FOUT, "BAS") of sim_ini_21730 x p_inflationFactor / the deflator (capmod/inflation_and_trend_interpolation.gms l. 67-72)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/manure_npk_applied_share_2030.csv
CREATE TABLE env_manure_npk_applied_share_2030 (
    capri_region VARCHAR NOT NULL,
    nutrient VARCHAR NOT NULL CHECK (nutrient IN ('N', 'P', 'K')),
    excret_kt DOUBLE NOT NULL CHECK (excret_kt > 0),
    mtrade_kt DOUBLE NOT NULL,                          -- net manure exports (negative: net imports)
    applied_share DOUBLE NOT NULL CHECK (applied_share >= 0),   -- above 1 for a net importer
    PRIMARY KEY (capri_region, nutrient)
);
COMMENT ON TABLE env_manure_npk_applied_share_2030 IS 'CAPRI''s 2030 manure applied in the region per unit excreted, 1 - MTRADE / EXCRET (supply_model.gms ManureNPK_, manExportOrAppl_), N P K, from its 2030 reference results (tools/build/build_npk_balance_2030.py); read by the fertilisation block and the P balance (capri_mod/fert/npk.manure_applied_share)';
INSERT INTO value_units VALUES
  ('env_manure_npk_applied_share_2030', 'excret_kt', 'U_1000t', 'capri', 'CAPRI DATA(R, "EXCRET", NITF/PHOF/POTF), 2030 reference: 1000 t of N, P2O5 or K2O'),
  ('env_manure_npk_applied_share_2030', 'mtrade_kt', 'U_1000t', 'capri', 'CAPRI DATA(R, "MTRADE", NITF/PHOF/POTF), 2030 reference: 1000 t of N, P2O5 or K2O'),
  ('env_manure_npk_applied_share_2030', 'applied_share', 'U_ratio', 'builder', '1 - mtrade_kt / excret_kt, at least 0 (t applied per t excreted)');

-- file: capri_data/2017/environment/manure_npk_applied_share_2017.csv
CREATE TABLE env_manure_npk_applied_share_2017 (
    capri_region VARCHAR NOT NULL,
    nutrient VARCHAR NOT NULL CHECK (nutrient IN ('N', 'P', 'K')),
    excret_kt DOUBLE NOT NULL CHECK (excret_kt > 0),
    mtrade_kt DOUBLE NOT NULL,                          -- net manure exports (negative: net imports)
    applied_share DOUBLE NOT NULL CHECK (applied_share >= 0),   -- above 1 for a net importer
    PRIMARY KEY (capri_region, nutrient)
);
COMMENT ON TABLE env_manure_npk_applied_share_2017 IS 'CAPREG''s 2017 manure applied in the region per unit excreted, 1 - MTRADE / EXCRET (supply_model.gms ManureNPK_, manExportOrAppl_), N P K, for a base-year run (KNOWN_ISSUES K252; tools/build/build_npk_balance_2030.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_manure_npk_applied_share_2017', 'excret_kt', 'U_1000t', 'capri', 'CAPRI DATA(R, "EXCRET", NITF/PHOF/POTF), 2030 reference: 1000 t of N, P2O5 or K2O'),
  ('env_manure_npk_applied_share_2017', 'mtrade_kt', 'U_1000t', 'capri', 'CAPRI DATA(R, "MTRADE", NITF/PHOF/POTF), 2030 reference: 1000 t of N, P2O5 or K2O'),
  ('env_manure_npk_applied_share_2017', 'applied_share', 'U_ratio', 'builder', '1 - mtrade_kt / excret_kt, at least 0 (t applied per t excreted)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/p_balance_crop_coefs_2030.csv
CREATE TABLE env_p_balance_crop_coefs_2030 (
    capri_region VARCHAR NOT NULL,
    model_crop VARCHAR NOT NULL,
    levl_kha DOUBLE NOT NULL,
    pret_kg_ha DOUBLE NOT NULL,
    pcrd_kg_ha DOUBLE NOT NULL,
    PRIMARY KEY (capri_region, model_crop)
);
COMMENT ON TABLE env_p_balance_crop_coefs_2030 IS 'CAPRI''s gross phosphate (P2O5) balance (reports/calc_nbalance.gms, FNUT = PHOF), the coefficients the environmental (tools/build/build_p_balance.py)';
INSERT INTO value_units VALUES
  ('env_p_balance_crop_coefs_2030', 'levl_kha', NULL, 'open', 'p_balance_crop_coefs_2030.levl_kha: unit to be established'),
  ('env_p_balance_crop_coefs_2030', 'pret_kg_ha', NULL, 'open', 'p_balance_crop_coefs_2030.pret_kg_ha: unit to be established'),
  ('env_p_balance_crop_coefs_2030', 'pcrd_kg_ha', NULL, 'open', 'p_balance_crop_coefs_2030.pcrd_kg_ha: unit to be established');

-- file: capri_data/2017/environment/p_balance_crop_coefs_2017.csv
CREATE TABLE env_p_balance_crop_coefs_2017 (
    capri_region VARCHAR NOT NULL,
    model_crop VARCHAR NOT NULL,
    levl_kha DOUBLE NOT NULL,
    pret_kg_ha DOUBLE NOT NULL,
    pcrd_kg_ha DOUBLE NOT NULL,
    PRIMARY KEY (capri_region, model_crop)
);
COMMENT ON TABLE env_p_balance_crop_coefs_2017 IS 'The P2O5 balance''s crop coefficients at the base year (KNOWN_ISSUES K252; CAPRI''s ex-post mode): per region and model crop, CAPREG''s 2017 area (1000 ha) and P2O5 retention and crop residue output per ha (kg P2O5/ha), pooled from CAPRI''s crops by area, from CAPREG''s 2017 DATA2 at Y (tools/build/build_p_balance.py --year 2017). CAPREG''s NUTS1 aggregates, which hold no P coefficients, are left out.';
INSERT INTO value_units VALUES
  ('env_p_balance_crop_coefs_2017', 'levl_kha', NULL, 'open', 'p_balance_crop_coefs_2017.levl_kha: unit to be established'),
  ('env_p_balance_crop_coefs_2017', 'pret_kg_ha', NULL, 'open', 'p_balance_crop_coefs_2017.pret_kg_ha: unit to be established'),
  ('env_p_balance_crop_coefs_2017', 'pcrd_kg_ha', NULL, 'open', 'p_balance_crop_coefs_2017.pcrd_kg_ha: unit to be established');

-- file: capri_data/2017/environment/livestock_ch4ent_coef.csv
-- layout: wide, unnamed
CREATE TABLE env_livestock_ch4ent_coef (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    value DOUBLE CHECK (value >= 0),        -- empty: the animal has no herd in the region
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE env_livestock_ch4ent_coef IS 'CAPRI''s enteric methane CH4ENT per model head (LEVL x item over the model''s heads, tools/build/build_ghg_coefs_2017.py)';
INSERT INTO value_units SELECT 'env_livestock_ch4ent_coef', code, 'U_kgperhd', 'builder', 'kg CH4 per head (the builder: CAPRI''s kg CH4 per unit over the model''s heads)' FROM model_activities WHERE kind = 'animal';

-- file: capri_data/2017/environment/livestock_ch4man_coef.csv
-- layout: wide, unnamed
CREATE TABLE env_livestock_ch4man_coef (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    value DOUBLE CHECK (value >= 0),        -- empty: the animal has no herd in the region
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE env_livestock_ch4man_coef IS 'CAPRI''s manure methane CH4MAN per model head (tools/build/build_ghg_coefs_2017.py)';
INSERT INTO value_units SELECT 'env_livestock_ch4man_coef', code, 'U_kgperhd', 'builder', 'kg CH4 per head' FROM model_activities WHERE kind = 'animal';

-- file: capri_data/2017/environment/fnut_unit_values_2017.csv
CREATE TABLE env_fnut_unit_values_2017 (
    ms VARCHAR NOT NULL,
    fnut VARCHAR NOT NULL CHECK (fnut IN ('NITF', 'PHOF', 'POTF')),
    uvap_eur_t DOUBLE NOT NULL CHECK (uvap_eur_t > 0),
    uvab_eur_t DOUBLE NOT NULL CHECK (uvab_eur_t > 0),
    PRIMARY KEY (ms, fnut)
);
COMMENT ON TABLE env_fnut_unit_values_2017 IS 'CAPRI''s base year unit values of the mineral fertilisers at producer and basic prices per member state, sim_ini_21730''s DATA(MS, "UVAP" | "UVAB", FNUT, "BAS"); the simulation year''s are these x the inflation (capmod/inflation_and_trend_interpolation.gms l. 69-70), the purchases'' account at producer and basic prices (income I2b, capri_mod/income/eaa.py eaap_eaab). (tools/build/build_fnut_unit_values.py)';
INSERT INTO value_units VALUES
  ('env_fnut_unit_values_2017', 'uvap_eur_t', 'U_EuPerTon', 'capri', 'CAPRI DATA(MS, "UVAP", FNUT, "BAS"): EUR per t of N, P2O5, K2O in the base year''s money'),
  ('env_fnut_unit_values_2017', 'uvab_eur_t', 'U_EuPerTon', 'capri', 'CAPRI DATA(MS, "UVAB", FNUT, "BAS"): EUR per t of N, P2O5, K2O in the base year''s money');

-- file: capri_data/2017/environment/livestock_manure_n_coef.csv
-- layout: wide, unnamed
CREATE TABLE env_livestock_manure_n_coef (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    value DOUBLE CHECK (value >= 0),        -- empty: the animal has no herd in the region
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE env_livestock_manure_n_coef IS 'CAPRI''s manure N (MANN) per model head (LEVL x item over the model''s heads, tools/build/build_livestock_output_coef.py)';
INSERT INTO value_units SELECT 'env_livestock_manure_n_coef', code, 'U_kgperhd', 'builder', 'kg N per head' FROM model_activities WHERE kind = 'animal';

-- file: capri_data/2017/environment/livestock_manure_p_coef.csv
-- layout: wide, unnamed
CREATE TABLE env_livestock_manure_p_coef (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    value DOUBLE CHECK (value >= 0),        -- empty: the animal has no herd in the region
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE env_livestock_manure_p_coef IS 'CAPRI''s manure P (MANP) per model head (the regional total over the model''s herd, tools/build/build_npk_balance_2030.py)';
INSERT INTO value_units SELECT 'env_livestock_manure_p_coef', code, 'U_kgperhd', 'builder', 'kg P2O5 per head (CAPRI''s P item in P2O5)' FROM model_activities WHERE kind = 'animal';

-- file: capri_data/2017/environment/livestock_manure_k_coef.csv
-- layout: wide, unnamed
CREATE TABLE env_livestock_manure_k_coef (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    value DOUBLE CHECK (value >= 0),        -- empty: the animal has no herd in the region
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE env_livestock_manure_k_coef IS 'CAPRI''s manure K (MANK) per model head (tools/build/build_npk_balance_2030.py)';
INSERT INTO value_units SELECT 'env_livestock_manure_k_coef', code, 'U_kgperhd', 'builder', 'kg K2O per head (CAPRI''s K item in K2O)' FROM model_activities WHERE kind = 'animal';

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/livestock_manure_n_coef_2030.csv
-- layout: wide, unnamed
CREATE TABLE env_livestock_manure_n_coef_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    value DOUBLE CHECK (value >= 0),        -- empty: the animal has no herd in the region
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE env_livestock_manure_n_coef_2030 IS 'CAPRI''s 2030 manure MANN per model head: its 2030 baseline''s LEVL x MANN (dataOut; CAPRI computes MANN from the 2030 rations before it solves, capmod.gms l. 1090) over the model''s 2030 base heads, read at the 2030 market year (KNOWN_ISSUES K179; tools/build/build_livestock_manure_2030.py)';
INSERT INTO value_units SELECT 'env_livestock_manure_n_coef_2030', code, 'U_kgperhd', 'builder', 'kg N per head' FROM model_activities WHERE kind = 'animal';

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/livestock_manure_p_coef_2030.csv
-- layout: wide, unnamed
CREATE TABLE env_livestock_manure_p_coef_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    value DOUBLE CHECK (value >= 0),        -- empty: the animal has no herd in the region
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE env_livestock_manure_p_coef_2030 IS 'CAPRI''s 2030 manure MANP per model head: its 2030 baseline''s LEVL x MANP (dataOut; CAPRI computes MANP from the 2030 rations before it solves, capmod.gms l. 1090) over the model''s 2030 base heads, read at the 2030 market year (KNOWN_ISSUES K179; tools/build/build_livestock_manure_2030.py)';
INSERT INTO value_units SELECT 'env_livestock_manure_p_coef_2030', code, 'U_kgperhd', 'builder', 'kg P2O5 per head (CAPRI''s P item in P2O5)' FROM model_activities WHERE kind = 'animal';

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/livestock_manure_k_coef_2030.csv
-- layout: wide, unnamed
CREATE TABLE env_livestock_manure_k_coef_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    value DOUBLE CHECK (value >= 0),        -- empty: the animal has no herd in the region
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE env_livestock_manure_k_coef_2030 IS 'CAPRI''s 2030 manure MANK per model head: its 2030 baseline''s LEVL x MANK (dataOut; CAPRI computes MANK from the 2030 rations before it solves, capmod.gms l. 1090) over the model''s 2030 base heads, read at the 2030 market year (KNOWN_ISSUES K179; tools/build/build_livestock_manure_2030.py)';
INSERT INTO value_units SELECT 'env_livestock_manure_k_coef_2030', code, 'U_kgperhd', 'builder', 'kg K2O per head (CAPRI''s K item in K2O)' FROM model_activities WHERE kind = 'animal';

-- file: capri_data/2017/environment/livestock_n_export_coef.csv
-- layout: wide, unnamed
CREATE TABLE env_livestock_n_export_coef (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    value DOUBLE CHECK (value >= 0),        -- empty: the animal has no herd in the region
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE env_livestock_n_export_coef IS 'CAPRI''s N exported in animal products CRPR_EXPT per model head (fert/calc_nexport.gms; tools/build/build_livestock_n_export_coef.py)';
INSERT INTO value_units SELECT 'env_livestock_n_export_coef', code, 'U_kgperhd', 'builder', 'kg N per head' FROM model_activities WHERE kind = 'animal';

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/livestock_n_export_coef_2030.csv
-- layout: wide, unnamed
CREATE TABLE env_livestock_n_export_coef_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    value DOUBLE CHECK (value >= 0),        -- empty: the animal has no herd in the region
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE env_livestock_n_export_coef_2030 IS 'CAPRI''s 2030 N exported in animal products per model head: fert/calc_nexport.gms on the 2030 reference''s items of each activity (CAPRI''s simulation recomputes CRPR_EXPT at "Y" before it solves, feed/req_or_man_fnc.gms l. 1814-1817), LEVL x CRPR_EXPT over the model''s 2030 base heads, read at the 2030 market year (KNOWN_ISSUES K202; tools/build/build_livestock_n_export_2030.py)';
INSERT INTO value_units SELECT 'env_livestock_n_export_coef_2030', code, 'U_kgperhd', 'builder', 'kg N per head' FROM model_activities WHERE kind = 'animal';

-- file: capri_data/2017/environment/manure_pool_centres.csv
CREATE TABLE env_manure_pool_centres (
    pool VARCHAR PRIMARY KEY,
    region VARCHAR NOT NULL
);
COMMENT ON TABLE env_manure_pool_centres IS 'the centre region of each country''s manure pool, CAPRI''s rManPool_centre (manuremarket/define_manure_market_structure.gms); with manure_pool_costs.csv, from manure_pool_costs.json until 31 October 2026 (tools/build/build_manure_pool_costs.py; capri_mod/data/nested_tables.py)';

-- file: capri_data/2017/environment/manure_pool_costs.csv
CREATE TABLE env_manure_pool_costs (
    "from" VARCHAR NOT NULL REFERENCES env_manure_pool_centres (pool),
    "to" VARCHAR NOT NULL REFERENCES env_manure_pool_centres (pool),
    km DOUBLE NOT NULL CHECK (km > 0),
    eur_per_t_n DOUBLE NOT NULL CHECK (eur_per_t_n > 0),
    PRIMARY KEY ("from", "to")
);
COMMENT ON TABLE env_manure_pool_costs IS 'CAPRI''s manure trade cost between two pools (p_mPoolTradeCost: 1 EUR loading + 0.18 EUR/t/km x the distance of the pools'' centres, nuts2_center_distance.gdx supplied by the project lead, per t of pure nutrient); one row per connected pair (tools/build/build_manure_pool_costs.py; manure_pool_costs.json until 31 October 2026)';
INSERT INTO value_units VALUES
  ('env_manure_pool_costs', 'km', NULL, 'open', 'manure_pool_costs.km: km between the pools'' centres (the builder; no unit code in the catalogue)'),
  ('env_manure_pool_costs', 'eur_per_t_n', NULL, 'open', 'manure_pool_costs.eur_per_t_n: EUR per t N (the builder; no unit code in the catalogue)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/nh3_factors_capri_2030.csv
CREATE TABLE env_nh3_factors_capri_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    manure_share DOUBLE NOT NULL,
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE env_nh3_factors_capri_2030 IS 'CAPRI''s share of each animal''s excreted N lost as NH3-N (GNH3 / MANN, weighted by excreted N; res_2_1730greendeal_refdefaulta dataOut; national rows where regional are missing), per model region and animal (tools/build/build_nh3_factors.py; nh3_factors_capri.json until 31 October 2026; capri_mod/data/nested_tables.py) The 2030 run''s (capri_data/2017/environment/nh3_factors_capri.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('env_nh3_factors_capri_2030', 'manure_share', NULL, 'open', 'nh3_factors_capri_2030.manure_share: kg NH3-N per kg N excreted (the builder)');

-- file: capri_data/2017/environment/nh3_factors_capri_2017.csv
CREATE TABLE env_nh3_factors_capri_2017 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    manure_share DOUBLE NOT NULL,
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE env_nh3_factors_capri_2017 IS 'CAPRI''s share of each animal''s excreted N lost as NH3-N (GNH3 / MANN, weighted by excreted N; CAPREG''s 2017 results res_17<CC> DATA2 at Y; national rows where regional are missing), per model region and animal (tools/build/build_nh3_factors.py; nh3_factors_capri.json until 31 October 2026; capri_mod/data/nested_tables.py) The base year''s: from CAPREG''s 2017 results (res_17<CC> DATA2 at Y; KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('env_nh3_factors_capri_2017', 'manure_share', NULL, 'open', 'nh3_factors_capri_2017.manure_share: kg NH3-N per kg N excreted (the builder)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/nh3_factors_capri_2030_regions.csv
CREATE TABLE env_nh3_factors_capri_regions_2030 (
    region VARCHAR PRIMARY KEY REFERENCES regional_units (region),
    mineral_share DOUBLE,
    source VARCHAR NOT NULL CHECK (source IN ('regional', 'national')),
    "capri_nh3_total_ktN" DOUBLE
);
COMMENT ON TABLE env_nh3_factors_capri_regions_2030 IS 'per model region: CAPRI''s share of mineral N lost as NH3-N (NH3MIN / MINFER), whether the factors are the region''s or its country''s, and CAPRI''s NH3 total (tools/build/build_nh3_factors.py; with nh3_factors_capri.csv, from nh3_factors_capri.json until 31 October 2026) The 2030 run''s (capri_data/2017/environment/nh3_factors_capri_regions.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('env_nh3_factors_capri_regions_2030', 'mineral_share', NULL, 'open', 'nh3_factors_capri_2030_regions.mineral_share: kg NH3-N per kg N applied as mineral fertiliser (the builder)'),
  ('env_nh3_factors_capri_regions_2030', 'capri_nh3_total_ktN', NULL, 'open', 'nh3_factors_capri_2030_regions.capri_nh3_total_ktN: kt N by its name (the builder: CAPRI''s NH3TOT, NITF)');

-- the LULUCF parameters CAPMOD prepares for its supply and market models (capmod.gms l. 592, 797:
-- lulucf_parameter_sup.gdx and lulucf_parameter_mrk.gdx; tools/build/build_lulucf_parameters.py; the LULUCF plan's L1)

-- file: capri_data/2017/environment/nh3_factors_capri_2017_regions.csv
CREATE TABLE env_nh3_factors_capri_regions_2017 (
    region VARCHAR PRIMARY KEY REFERENCES regional_units (region),
    mineral_share DOUBLE,
    source VARCHAR NOT NULL CHECK (source IN ('regional', 'national')),
    "capri_nh3_total_ktN" DOUBLE
);
COMMENT ON TABLE env_nh3_factors_capri_regions_2017 IS 'per model region: CAPRI''s share of mineral N lost as NH3-N (NH3MIN / MINFER), whether the factors are the region''s or its country''s, and CAPRI''s NH3 total (tools/build/build_nh3_factors.py; with nh3_factors_capri.csv, from nh3_factors_capri.json until 31 October 2026) The base year''s: from CAPREG''s 2017 results, the regional totals of its Impact column (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('env_nh3_factors_capri_regions_2017', 'mineral_share', NULL, 'open', 'nh3_factors_capri_2017_regions.mineral_share: kg NH3-N per kg N applied as mineral fertiliser (the builder)'),
  ('env_nh3_factors_capri_regions_2017', 'capri_nh3_total_ktN', NULL, 'open', 'nh3_factors_capri_2017_regions.capri_nh3_total_ktN: kt N by its name (the builder: CAPRI''s NH3TOT, NITF)');

-- the LULUCF parameters CAPMOD prepares for its supply and market models (capmod.gms l. 592, 797:
-- lulucf_parameter_sup.gdx and lulucf_parameter_mrk.gdx; tools/build/build_lulucf_parameters.py; the LULUCF plan's L1)
-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/lulucf_crf_data_2030.csv
CREATE TABLE env_lulucf_crf_data (
    region VARCHAR NOT NULL,
    cols VARCHAR NOT NULL,
    item VARCHAR NOT NULL,
    year VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, cols, item, year)
);
COMMENT ON TABLE env_lulucf_crf_data IS 'CAPRI''s p_dataCrf: UNFCCC CRF data as CAPRI adjusts them (crf data adjusted: regions RALL, LUC on an annual basis), per region, CRF column and item; from CAPMOD''s scratch files lulucf_parameter_sup.gdx and lulucf_parameter_mrk.gdx (the union, the same value where both hold a record), the inputs of envind/calc_lulucf_carbon.gms (tools/build/build_lulucf_parameters.py)';
INSERT INTO value_units VALUES
  ('env_lulucf_crf_data', 'value', NULL, 'open', 'lulucf_crf_data.value: CAPRI''s units per item (areas in 1000 ha, emissions in Gg, factors per ha) (CAPRI''s declaration)');

-- file: capri_data/2017/environment/lulucf_crf_data_2017.csv
CREATE TABLE env_lulucf_crf_data_2017 (
    region VARCHAR NOT NULL,
    cols VARCHAR NOT NULL,
    item VARCHAR NOT NULL,
    year VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, cols, item, year)
);
COMMENT ON TABLE env_lulucf_crf_data_2017 IS 'CAPMOD''s LULUCF parameter for a base-year run: the same records as lulucf_crf_data_2030.csv (no dependence on the simulation year: prep_lulucf_carbon.gms reads the tables without a year, p_dataCrf''s Y is the CRF years'' average at any SIMY, l. 198-200) (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_lulucf_parameters.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_lulucf_crf_data_2017', 'value', NULL, 'open', 'lulucf_crf_data.value: CAPRI''s units per item (areas in 1000 ha, emissions in Gg, factors per ha) (CAPRI''s declaration)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/lulucf_biomass_jrc_2030.csv
CREATE TABLE env_lulucf_biomass_jrc (
    region VARCHAR NOT NULL,
    lu_jrc VARCHAR NOT NULL,
    climzone VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, lu_jrc, climzone)
);
COMMENT ON TABLE env_lulucf_biomass_jrc IS 'CAPRI''s p_bioMassJRC: biomass and litter stock total by JRC land use class and climate zone; from CAPMOD''s scratch files lulucf_parameter_sup.gdx and lulucf_parameter_mrk.gdx (the union, the same value where both hold a record), the inputs of envind/calc_lulucf_carbon.gms (tools/build/build_lulucf_parameters.py)';
INSERT INTO value_units VALUES
  ('env_lulucf_biomass_jrc', 'value', NULL, 'open', 'lulucf_biomass_jrc.value: Mg C per ha (CAPRI''s declaration)');

-- file: capri_data/2017/environment/lulucf_biomass_jrc_2017.csv
CREATE TABLE env_lulucf_biomass_jrc_2017 (
    region VARCHAR NOT NULL,
    lu_jrc VARCHAR NOT NULL,
    climzone VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, lu_jrc, climzone)
);
COMMENT ON TABLE env_lulucf_biomass_jrc_2017 IS 'CAPMOD''s LULUCF parameter for a base-year run: the same records as lulucf_biomass_jrc_2030.csv (no dependence on the simulation year: prep_lulucf_carbon.gms reads the tables without a year, p_dataCrf''s Y is the CRF years'' average at any SIMY, l. 198-200) (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_lulucf_parameters.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_lulucf_biomass_jrc_2017', 'value', NULL, 'open', 'lulucf_biomass_jrc.value: Mg C per ha (CAPRI''s declaration)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/lulucf_soc_factor_jrc_2030.csv
CREATE TABLE env_lulucf_soc_factor_jrc (
    region VARCHAR NOT NULL,
    climzone VARCHAR NOT NULL,
    lu_jrc VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, climzone, lu_jrc)
);
COMMENT ON TABLE env_lulucf_soc_factor_jrc IS 'CAPRI''s p_SOCfactorJRC: relative stock change factors of soil organic carbon by climate zone and JRC land use class; from CAPMOD''s scratch files lulucf_parameter_sup.gdx and lulucf_parameter_mrk.gdx (the union, the same value where both hold a record), the inputs of envind/calc_lulucf_carbon.gms (tools/build/build_lulucf_parameters.py)';
INSERT INTO value_units VALUES
  ('env_lulucf_soc_factor_jrc', 'value', NULL, 'open', 'lulucf_soc_factor_jrc.value: factor (dimensionless) (CAPRI''s declaration)');

-- file: capri_data/2017/environment/lulucf_soc_factor_jrc_2017.csv
CREATE TABLE env_lulucf_soc_factor_jrc_2017 (
    region VARCHAR NOT NULL,
    climzone VARCHAR NOT NULL,
    lu_jrc VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, climzone, lu_jrc)
);
COMMENT ON TABLE env_lulucf_soc_factor_jrc_2017 IS 'CAPMOD''s LULUCF parameter for a base-year run: the same records as lulucf_soc_factor_jrc_2030.csv (no dependence on the simulation year: prep_lulucf_carbon.gms reads the tables without a year, p_dataCrf''s Y is the CRF years'' average at any SIMY, l. 198-200) (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_lulucf_parameters.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_lulucf_soc_factor_jrc_2017', 'value', NULL, 'open', 'lulucf_soc_factor_jrc.value: factor (dimensionless) (CAPRI''s declaration)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/lulucf_soil_carbon_orig_2030.csv
CREATE TABLE env_lulucf_soil_carbon_orig (
    region VARCHAR NOT NULL,
    climzone VARCHAR NOT NULL,
    lu_jrc VARCHAR NOT NULL,
    soil_item VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, climzone, lu_jrc, soil_item)
);
COMMENT ON TABLE env_lulucf_soil_carbon_orig IS 'CAPRI''s p_soilCarbonOrig: soil organic carbon stock, 0-30 cm, mineral soils (soil_item SOC), and the area (soil_item area; minimum vegetation cover 70%); from CAPMOD''s scratch files lulucf_parameter_sup.gdx and lulucf_parameter_mrk.gdx (the union, the same value where both hold a record), the inputs of envind/calc_lulucf_carbon.gms (tools/build/build_lulucf_parameters.py)';
INSERT INTO value_units VALUES
  ('env_lulucf_soil_carbon_orig', 'value', NULL, 'open', 'lulucf_soil_carbon_orig.value: SOC: Mg C per ha; area: as CAPRI''s (ha) (CAPRI''s declaration)');

-- file: capri_data/2017/environment/lulucf_soil_carbon_orig_2017.csv
CREATE TABLE env_lulucf_soil_carbon_orig_2017 (
    region VARCHAR NOT NULL,
    climzone VARCHAR NOT NULL,
    lu_jrc VARCHAR NOT NULL,
    soil_item VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, climzone, lu_jrc, soil_item)
);
COMMENT ON TABLE env_lulucf_soil_carbon_orig_2017 IS 'CAPMOD''s LULUCF parameter for a base-year run: the same records as lulucf_soil_carbon_orig_2030.csv (no dependence on the simulation year: prep_lulucf_carbon.gms reads the tables without a year, p_dataCrf''s Y is the CRF years'' average at any SIMY, l. 198-200) (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_lulucf_parameters.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_lulucf_soil_carbon_orig_2017', 'value', NULL, 'open', 'lulucf_soil_carbon_orig.value: SOC: Mg C per ha; area: as CAPRI''s (ha) (CAPRI''s declaration)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/lulucf_cn_ratio_2030.csv
CREATE TABLE env_lulucf_cn_ratio (
    region VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region)
);
COMMENT ON TABLE env_lulucf_cn_ratio IS 'CAPRI''s p_CN: C:N ratio of the soil, to derive the N2O of the soil carbon lost (GWPN2OSOI_); from CAPMOD''s scratch files lulucf_parameter_sup.gdx and lulucf_parameter_mrk.gdx (the union, the same value where both hold a record), the inputs of envind/calc_lulucf_carbon.gms (tools/build/build_lulucf_parameters.py)';
INSERT INTO value_units VALUES
  ('env_lulucf_cn_ratio', 'value', NULL, 'open', 'lulucf_cn_ratio.value: ratio (CAPRI''s declaration)');

-- file: capri_data/2017/environment/lulucf_cn_ratio_2017.csv
CREATE TABLE env_lulucf_cn_ratio_2017 (
    region VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region)
);
COMMENT ON TABLE env_lulucf_cn_ratio_2017 IS 'CAPMOD''s LULUCF parameter for a base-year run: the same records as lulucf_cn_ratio_2030.csv (no dependence on the simulation year: prep_lulucf_carbon.gms reads the tables without a year, p_dataCrf''s Y is the CRF years'' average at any SIMY, l. 198-200) (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_lulucf_parameters.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_lulucf_cn_ratio_2017', 'value', NULL, 'open', 'lulucf_cn_ratio.value: ratio (CAPRI''s declaration)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/lulucf_organic_soil_share_2030.csv
CREATE TABLE env_lulucf_organic_soil_share (
    region VARCHAR NOT NULL,
    cols VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, cols)
);
COMMENT ON TABLE env_lulucf_organic_soil_share IS 'CAPRI''s p_shareOrganicSoil: share of organic soil in the land use class (CROP, GRSLND); from CAPMOD''s scratch files lulucf_parameter_sup.gdx and lulucf_parameter_mrk.gdx (the union, the same value where both hold a record), the inputs of envind/calc_lulucf_carbon.gms (tools/build/build_lulucf_parameters.py)';
INSERT INTO value_units VALUES
  ('env_lulucf_organic_soil_share', 'value', NULL, 'open', 'lulucf_organic_soil_share.value: share (CAPRI''s declaration)');

-- file: capri_data/2017/environment/lulucf_organic_soil_share_2017.csv
CREATE TABLE env_lulucf_organic_soil_share_2017 (
    region VARCHAR NOT NULL,
    cols VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, cols)
);
COMMENT ON TABLE env_lulucf_organic_soil_share_2017 IS 'CAPMOD''s LULUCF parameter for a base-year run: the same records as lulucf_organic_soil_share_2030.csv (no dependence on the simulation year: prep_lulucf_carbon.gms reads the tables without a year, p_dataCrf''s Y is the CRF years'' average at any SIMY, l. 198-200) (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_lulucf_parameters.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_lulucf_organic_soil_share_2017', 'value', NULL, 'open', 'lulucf_organic_soil_share.value: share (CAPRI''s declaration)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/lulucf_organic_soil_ef_2030.csv
CREATE TABLE env_lulucf_organic_soil_ef (
    lu_class VARCHAR NOT NULL,
    climzone VARCHAR NOT NULL,
    ipcc_emi_coef VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (lu_class, climzone, ipcc_emi_coef)
);
COMMENT ON TABLE env_lulucf_organic_soil_ef IS 'CAPRI''s p_emifacOrganicSoil: emission factors of drained organic soils by land use class, climate zone and gas; from CAPMOD''s scratch files lulucf_parameter_sup.gdx and lulucf_parameter_mrk.gdx (the union, the same value where both hold a record), the inputs of envind/calc_lulucf_carbon.gms (tools/build/build_lulucf_parameters.py)';
INSERT INTO value_units VALUES
  ('env_lulucf_organic_soil_ef', 'value', NULL, 'open', 'lulucf_organic_soil_ef.value: kg per ha (CAPRI''s IPCC coefficients) (CAPRI''s declaration)');

-- file: capri_data/2017/environment/lulucf_organic_soil_ef_2017.csv
CREATE TABLE env_lulucf_organic_soil_ef_2017 (
    lu_class VARCHAR NOT NULL,
    climzone VARCHAR NOT NULL,
    ipcc_emi_coef VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (lu_class, climzone, ipcc_emi_coef)
);
COMMENT ON TABLE env_lulucf_organic_soil_ef_2017 IS 'CAPMOD''s LULUCF parameter for a base-year run: the same records as lulucf_organic_soil_ef_2030.csv (no dependence on the simulation year: prep_lulucf_carbon.gms reads the tables without a year, p_dataCrf''s Y is the CRF years'' average at any SIMY, l. 198-200) (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_lulucf_parameters.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_lulucf_organic_soil_ef_2017', 'value', NULL, 'open', 'lulucf_organic_soil_ef.value: kg per ha (CAPRI''s IPCC coefficients) (CAPRI''s declaration)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/lulucf_land_climzone_jrc_2030.csv
CREATE TABLE env_lulucf_land_climzone_jrc (
    region VARCHAR NOT NULL,
    climzone VARCHAR NOT NULL,
    lu_jrc VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, climzone, lu_jrc)
);
COMMENT ON TABLE env_lulucf_land_climzone_jrc IS 'CAPRI''s p_levlClimLuJRC: land by country (FAO codes) or CAPRI region, climate zone and JRC land use class, year 2000; from CAPMOD''s scratch files lulucf_parameter_sup.gdx and lulucf_parameter_mrk.gdx (the union, the same value where both hold a record), the inputs of envind/calc_lulucf_carbon.gms (tools/build/build_lulucf_parameters.py)';
INSERT INTO value_units VALUES
  ('env_lulucf_land_climzone_jrc', 'value', NULL, 'open', 'lulucf_land_climzone_jrc.value: CAPRI''s original unit (ha) (CAPRI''s declaration)');
-- file: capri_data/2017/environment/lulucf_corf_coco2.csv
CREATE TABLE env_lulucf_corf_coco2 (
    region VARCHAR NOT NULL,
    "row" VARCHAR NOT NULL,
    year VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, "row", year)
);
COMMENT ON TABLE env_lulucf_corf_coco2 IS 'CAPRI''s correction factors of the biomass CO2 of the transitions from and to forest (CORF CO2BIOfrom, CO2BIOto) by member state and CRF year: COCO2''s DATA2(MSact, "COCO2", "CORF", row, crfYrs), as CAPMOD loads them (envind/prep_lulucf_carbon.gms l. 58-66); the value at the simulation year is CAPRI''s average over crfLst (l. 204-205, capri_mod/environmental/equations/calc_lulucf_carbon.py data_CORF_t) (tools/build/build_lulucf_corf.py)';
INSERT INTO value_units VALUES
  ('env_lulucf_corf_coco2', 'value', NULL, 'open', 'lulucf_corf_coco2.value: factor (dimensionless) (CAPRI''s data)');

-- file: capri_data/2017/environment/lulucf_land_climzone_jrc_2017.csv
CREATE TABLE env_lulucf_land_climzone_jrc_2017 (
    region VARCHAR NOT NULL,
    climzone VARCHAR NOT NULL,
    lu_jrc VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, climzone, lu_jrc)
);
COMMENT ON TABLE env_lulucf_land_climzone_jrc_2017 IS 'CAPMOD''s LULUCF parameter for a base-year run: the same records as lulucf_land_climzone_jrc_2030.csv (no dependence on the simulation year: prep_lulucf_carbon.gms reads the tables without a year, p_dataCrf''s Y is the CRF years'' average at any SIMY, l. 198-200) (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_lulucf_parameters.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_lulucf_land_climzone_jrc_2017', 'value', NULL, 'open', 'lulucf_land_climzone_jrc.value: CAPRI''s original unit (ha) (CAPRI''s declaration)');

-- the carbon balance (reports/calc_cbalance.gms, approach B; capri_mod/environmental/carbon_balance.py; tools/build/build_carbon_balance.py)
-- file: capri_data/2017/environment/carbon_product_shares.csv
CREATE TABLE env_carbon_product_shares (
    row VARCHAR NOT NULL,
    item VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (row, item)
);
COMMENT ON TABLE env_carbon_product_shares IS 'CAPRI''s p_shareCPFA: the products'' composition, the shares of NDF, crude protein, non-structural carbohydrates, ash and ether extract (CPFA1) and of crude protein, carbohydrates, fat and ash (CPFA2), each set summing to 1, water in percent (reports/calc_cbalance.gms l. 29-52; from def_cbalance.gms''s table and the feed digestibility table; reports/calc_cbalance.gms; tools/build/build_carbon_balance.py)';
INSERT INTO value_units VALUES
  ('env_carbon_product_shares', 'value', NULL, 'open', 'carbon_product_shares.value: fractions (CPFA1, CPFA2) and percent (WATER), CAPRI''s');

-- file: capri_data/2017/environment/carbon_product_contents.csv
CREATE TABLE env_carbon_product_contents (
    row VARCHAR NOT NULL,
    carbon DOUBLE NOT NULL,
    PRIMARY KEY (row)
);
COMMENT ON TABLE env_carbon_product_contents IS 'CAPRI''s p_carbonContProd: the products'' carbon per unit of dry matter (reports/calc_cbalance.gms l. 55-66; reports/calc_cbalance.gms; tools/build/build_carbon_balance.py)';
INSERT INTO value_units VALUES
  ('env_carbon_product_contents', 'carbon', NULL, 'open', 'carbon_product_contents.carbon: kg C per kg dry matter (CAPRI''s)');

-- file: capri_data/2017/environment/carbon_young_animals.csv
CREATE TABLE env_carbon_young_animals (
    ioyani VARCHAR NOT NULL,
    kg_c_head DOUBLE NOT NULL,
    PRIMARY KEY (ioyani)
);
COMMENT ON TABLE env_carbon_young_animals IS 'CAPRI''s p_carbonContProd(IOYANI): a young animal''s carbon, its weight x its meat''s carbon content x the meat''s water share (reports/calc_cbalance.gms l. 74-75; reports/calc_cbalance.gms; tools/build/build_carbon_balance.py)';
INSERT INTO value_units VALUES
  ('env_carbon_young_animals', 'kg_c_head', NULL, 'open', 'carbon_young_animals.kg_c_head: kg C per head');

-- file: capri_data/2017/environment/carbon_century_slopes.csv
CREATE TABLE env_carbon_century_slopes (
    region VARCHAR NOT NULL,
    item VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, item)
);
COMMENT ON TABLE env_carbon_century_slopes IS 'CAPRI''s p_cSeqSlope: the century model''s slopes of the soil carbon change on the change of the residues'' (cResSlope) and the manure''s (cManSlope) carbon input, per region (reports/def_cbalance.gms l. 950-1460; calc_cbalance.gms l. 696-705; reports/calc_cbalance.gms; tools/build/build_carbon_balance.py)';
INSERT INTO value_units VALUES
  ('env_carbon_century_slopes', 'value', NULL, 'open', 'carbon_century_slopes.value: t C sequestered over the period per t C of additional yearly input (CAPRI''s century model slopes)');

-- file: capri_data/2017/environment/carbon_century_options.csv
CREATE TABLE env_carbon_century_options (
    region VARCHAR NOT NULL,
    option VARCHAR NOT NULL,
    dsoc_t_c_ha DOUBLE NOT NULL,
    cinput_t_c_ha DOUBLE NOT NULL,
    PRIMARY KEY (region, option)
);
COMMENT ON TABLE env_carbon_century_options IS 'CAPRI''s p_dSOC and p_cInput: the century model''s soil carbon change and additional carbon input of winter cover and the tillage options, per region (reports/def_cbalance.gms l. 428-943; calc_cbalance.gms l. 414-424, 665, 684; reports/calc_cbalance.gms; tools/build/build_carbon_balance.py)';
INSERT INTO value_units VALUES
  ('env_carbon_century_options', 'dsoc_t_c_ha', NULL, 'open', 'carbon_century_options.dsoc_t_c_ha: t C per ha and year (CAPRI''s declaration)'),
  ('env_carbon_century_options', 'cinput_t_c_ha', NULL, 'open', 'carbon_century_options.cinput_t_c_ha: t C per ha and year (CAPRI''s declaration)');

-- file: capri_data/2017/environment/carbon_balance_capreg_2017.csv
CREATE TABLE env_carbon_balance_capreg (
    region VARCHAR NOT NULL,
    item VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, item)
);
COMMENT ON TABLE env_carbon_balance_capreg IS 'CAPREG''s 2017 carbon balance, DATA2 of res_17<CC>.gdx at Y: the residues'' (CRESID), grazing animals'' (INPGRA) and applied manure''s (INPAPP) carbon in 1000 t C and the UAA (UAAR, 1000 ha); the base p_carbSeqBas of reports/calc_cbalance.gms l. 215-234 (reports/calc_cbalance.gms; tools/build/build_carbon_balance.py)';
INSERT INTO value_units VALUES
  ('env_carbon_balance_capreg', 'value', NULL, 'open', 'carbon_balance_capreg_2017.value: 1000 t C (CRESID, INPGRA, INPAPP); 1000 ha (UAAR)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/crop_residues_2030.csv
CREATE TABLE env_crop_residues (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    crag_kg_dm_ha DOUBLE NOT NULL,
    crbg_kg_dm_ha DOUBLE NOT NULL,
    stra_kg_ha DOUBLE NOT NULL,
    PRIMARY KEY (region, activity)
);
COMMENT ON TABLE env_crop_residues IS 'CAPRI''s EMISCALC(RS, MCACT, T, CRag | CRbg, Y): the above-ground residues net of straw and the below-ground residues per ha at the simulation year''s yields, IPCC 2006 table 11.2 (envind/cropresidues.gms l. 72-202, fert/fertned.gms l. 104; capri_mod/environmental/equations/cropresidues.py; tools/build/build_carbon_balance.py)';
INSERT INTO value_units VALUES
  ('env_crop_residues', 'crag_kg_dm_ha', NULL, 'open', 'crop_residues_2030.crag_kg_dm_ha: kg dry matter per ha (CAPRI''s)'),
  ('env_crop_residues', 'crbg_kg_dm_ha', NULL, 'open', 'crop_residues_2030.crbg_kg_dm_ha: kg dry matter per ha (CAPRI''s)'),
  ('env_crop_residues', 'stra_kg_ha', NULL, 'open', 'crop_residues_2030.stra_kg_ha: kg straw per ha, DATA(region, activity, STRA, Y)');

-- file: capri_data/2017/environment/crop_residues_2017.csv
CREATE TABLE env_crop_residues_2017 (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    crag_kg_dm_ha DOUBLE NOT NULL,
    crbg_kg_dm_ha DOUBLE NOT NULL,
    stra_kg_ha DOUBLE NOT NULL,
    PRIMARY KEY (region, activity)
);
COMMENT ON TABLE env_crop_residues_2017 IS 'the carbon balance''s crop_residues at the base year: CAPREG''s 2017 DATA2 at Y (CAPRI''s ex-post data; MITERRA''s shares of ScenYear 2020, the same as the reference''s) (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_carbon_balance.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_crop_residues_2017', 'crag_kg_dm_ha', NULL, 'open', 'crop_residues_2017.crag_kg_dm_ha: kg dry matter per ha (CAPRI''s)'),
  ('env_crop_residues_2017', 'crbg_kg_dm_ha', NULL, 'open', 'crop_residues_2017.crbg_kg_dm_ha: kg dry matter per ha (CAPRI''s)'),
  ('env_crop_residues_2017', 'stra_kg_ha', NULL, 'open', 'crop_residues_2017.stra_kg_ha: kg straw per ha, DATA(region, activity, STRA, Y)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/carbon_dm_energy_2030.csv
CREATE TABLE env_carbon_dm_energy (
    region VARCHAR NOT NULL,
    row VARCHAR NOT NULL,
    drma DOUBLE NOT NULL,
    enne DOUBLE NOT NULL,
    PRIMARY KEY (region, row)
);
COMMENT ON TABLE env_carbon_dm_energy IS 'CAPRI''s DATA(region, DRMA | ENNE, row, Y) of sim_ini_21730: the dry matter and net energy contents the carbon balance reads (reports/calc_cbalance.gms l. 123-130; tools/build/build_carbon_balance.py)';
INSERT INTO value_units VALUES
  ('env_carbon_dm_energy', 'drma', NULL, 'open', 'carbon_dm_energy_2030.drma: fraction (CAPRI''s DRMA)'),
  ('env_carbon_dm_energy', 'enne', NULL, 'open', 'carbon_dm_energy_2030.enne: MJ net energy per kg (CAPRI''s ENNE)');

-- file: capri_data/2017/environment/carbon_dm_energy_2017.csv
CREATE TABLE env_carbon_dm_energy_2017 (
    region VARCHAR NOT NULL,
    row VARCHAR NOT NULL,
    drma DOUBLE NOT NULL,
    enne DOUBLE NOT NULL,
    PRIMARY KEY (region, row)
);
COMMENT ON TABLE env_carbon_dm_energy_2017 IS 'the carbon balance''s carbon_dm_energy at the base year: CAPREG''s 2017 DATA2 at Y (CAPRI''s ex-post data; MITERRA''s shares of ScenYear 2020, the same as the reference''s) (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_carbon_balance.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_carbon_dm_energy_2017', 'drma', NULL, 'open', 'carbon_dm_energy_2017.drma: fraction (CAPRI''s DRMA)'),
  ('env_carbon_dm_energy_2017', 'enne', NULL, 'open', 'carbon_dm_energy_2017.enne: MJ net energy per kg (CAPRI''s ENNE)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/manure_n_shares_2030.csv
CREATE TABLE env_manure_n_shares (
    region VARCHAR NOT NULL,
    maact VARCHAR NOT NULL,
    item VARCHAR NOT NULL,
    system VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, maact, item, system)
);
COMMENT ON TABLE env_manure_n_shares IS 'MITERRA''s manure shares and N runoff factors of CAPRI''s simulation year, p_NemiDAT(region, MAACT, N, TypeShare | Runoff, system) of sim_ini_21730 (envind/ammo.gms; the carbon balance''s INPGRA and RUNANI, reports/calc_cbalance.gms l. 337-357; tools/build/build_carbon_balance.py)';
INSERT INTO value_units VALUES
  ('env_manure_n_shares', 'value', NULL, 'open', 'manure_n_shares_2030.value: share or runoff factor (fraction)');

-- file: capri_data/2017/environment/manure_n_shares_2017.csv
CREATE TABLE env_manure_n_shares_2017 (
    region VARCHAR NOT NULL,
    maact VARCHAR NOT NULL,
    item VARCHAR NOT NULL,
    system VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, maact, item, system)
);
COMMENT ON TABLE env_manure_n_shares_2017 IS 'the carbon balance''s manure_n_shares at the base year: CAPREG''s 2017 DATA2 at Y (CAPRI''s ex-post data; MITERRA''s shares of ScenYear 2020, the same as the reference''s) (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_carbon_balance.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_manure_n_shares_2017', 'value', NULL, 'open', 'manure_n_shares_2017.value: share or runoff factor (fraction)');


-- file: capri_data/2017/environment/crop_residue_ipcc.csv
CREATE TABLE env_crop_residue_ipcc (
    activity VARCHAR NOT NULL,
    par VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (activity, par)
);
COMMENT ON TABLE env_crop_residue_ipcc IS 'CAPRI''s p_ipcc11_2: IPCC 2006 table 11.2 as envind/cropresidues.gms fills, maps to the crop activities (PACT_TO_Y) and adjusts it (l. 72-128); the run''s crop residues at its yields (capri_mod/environmental/carbon_report.py; tools/build/build_carbon_balance.py)';
INSERT INTO value_units VALUES
  ('env_crop_residue_ipcc', 'value', NULL, 'open', 'crop_residue_ipcc.value: as IPCC''s table: fractions, slopes; CRAG_IC in t DM per ha (CAPRI adds it to kg, cropresidues.py)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/carbon_animals_2030.csv
CREATE TABLE env_carbon_animals (
    region VARCHAR NOT NULL,
    maact VARCHAR NOT NULL,
    item VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, maact, item)
);
COMMENT ON TABLE env_carbon_animals IS 'CAPRI''s DATA(region, MAACT, LEVL | IYANI, Y) of sim_ini_21730: the animal activities'' levels and the young animals bought per 1000 head at the simulation year, the members'' weights within the model''s animals and their young animals'' carbon (capri_mod/environmental/carbon_report.py; tools/build/build_carbon_balance.py)';
INSERT INTO value_units VALUES
  ('env_carbon_animals', 'value', NULL, 'open', 'carbon_animals_2030.value: 1000 head (LEVL); head per 1000 head (the young animals, CAPRI''s)');

-- file: capri_data/2017/environment/carbon_animals_2017.csv
CREATE TABLE env_carbon_animals_2017 (
    region VARCHAR NOT NULL,
    maact VARCHAR NOT NULL,
    item VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, maact, item)
);
COMMENT ON TABLE env_carbon_animals_2017 IS 'the carbon balance''s carbon_animals at the base year: CAPREG''s 2017 DATA2 at Y (CAPRI''s ex-post data; MITERRA''s shares of ScenYear 2020, the same as the reference''s) (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_carbon_balance.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_carbon_animals_2017', 'value', NULL, 'open', 'carbon_animals_2017.value: 1000 head (LEVL); head per 1000 head (the young animals, CAPRI''s)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/environment/wintercov_inishare_2030.csv
CREATE TABLE env_wintercov_inishare (
    region VARCHAR NOT NULL,
    sapm_share DOUBLE NOT NULL,
    ccefa_share DOUBLE NOT NULL,
    ini_share DOUBLE NOT NULL,
    PRIMARY KEY (region)
);
COMMENT ON TABLE env_wintercov_inishare IS 'CAPRI''s winter cover option''s initial share p_ghgMiti(rs, catc, winterCov, CO2SEQ, IniShare) (envind/cover_crops.gms l. 309-349): the larger of SAPM 2016''s cover-crop share per UAA at Y and the EFA 2015 catch-crop area (dat/envind/ccEfa.gdx) over the UAA at Y (capri_mod/supply/equations/cover_crops.py; tools/build/build_carbon_balance.py)';
INSERT INTO value_units VALUES
  ('env_wintercov_inishare', 'sapm_share', NULL, 'open', 'wintercov_inishare_2030.sapm_share: share of the UAA'),
  ('env_wintercov_inishare', 'ccefa_share', NULL, 'open', 'wintercov_inishare_2030.ccefa_share: share of the UAA'),
  ('env_wintercov_inishare', 'ini_share', NULL, 'open', 'wintercov_inishare_2030.ini_share: share of the UAA');

-- file: capri_data/2017/environment/wintercov_inishare_2017.csv
CREATE TABLE env_wintercov_inishare_2017 (
    region VARCHAR NOT NULL,
    sapm_share DOUBLE NOT NULL,
    ccefa_share DOUBLE NOT NULL,
    ini_share DOUBLE NOT NULL,
    PRIMARY KEY (region)
);
COMMENT ON TABLE env_wintercov_inishare_2017 IS 'the carbon balance''s wintercov_inishare at the base year: CAPREG''s 2017 DATA2 at Y (CAPRI''s ex-post data; MITERRA''s shares of ScenYear 2020, the same as the reference''s) (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_carbon_balance.py --year 2017)';
INSERT INTO value_units VALUES
  ('env_wintercov_inishare_2017', 'sapm_share', NULL, 'open', 'wintercov_inishare_2017.sapm_share: share of the UAA'),
  ('env_wintercov_inishare_2017', 'ccefa_share', NULL, 'open', 'wintercov_inishare_2017.ccefa_share: share of the UAA'),
  ('env_wintercov_inishare_2017', 'ini_share', NULL, 'open', 'wintercov_inishare_2017.ini_share: share of the UAA');

-- file: capri_data/2017/environment/soil_erosion_klsrp.csv
CREATE TABLE env_soil_erosion_klsrp (
    region VARCHAR NOT NULL,
    crop VARCHAR NOT NULL,
    klsr DOUBLE,
    klsrp DOUBLE,
    PRIMARY KEY (region, crop)
);
COMMENT ON TABLE env_soil_erosion_klsrp IS 'CAPRI''s RUSLE factors R x K x LS (klsr) and with the support practices P (klsrp) per NUTS 2 region and crop, p_klsrp of dat/envind/KLSRP_factors_NUTS2_crop.gdx (reports/def_cbalance.gms l. 1517; JRC''s 1 km grid averaged), with the idled grassland histosols IHISGR (the smaller of GRAI''s and GRAE''s, l. 1578; IHISCR is 0 in CAPRI, l. 1577: no record); tools/build/build_soil_erosion_factors.py; capri_mod/environmental/equations/soil_erosion.py';
INSERT INTO value_units VALUES
  ('env_soil_erosion_klsrp', 'klsr', 'U_TonPerHa', 'capri', 'def_cbalance.gms l. 1502: in tons per ha per year'),
  ('env_soil_erosion_klsrp', 'klsrp', 'U_TonPerHa', 'capri', 'def_cbalance.gms l. 1502: in tons per ha per year');

-- file: capri_data/2017/environment/soil_erosion_cc_factors.csv
CREATE TABLE env_soil_erosion_cc_factors (
    country VARCHAR NOT NULL,
    crop VARCHAR NOT NULL,
    cc DOUBLE NOT NULL,
    PRIMARY KEY (country, crop)
);
COMMENT ON TABLE env_soil_erosion_cc_factors IS 'CAPRI''s RUSLE crop cover factor per member state and crop, TABLE p_CcFactorsData (reports/def_cbalance.gms l. 1520-1566) with CAPRI''s corrections (l. 1570-1576: GRAE 0.05, MAIF 0.38, the idled histosols 0.05); tools/build/build_soil_erosion_factors.py';
INSERT INTO value_units VALUES
  ('env_soil_erosion_cc_factors', 'cc', 'U_ratio', 'builder', 'soil_erosion_cc_factors.cc: a factor of the soil loss (RUSLE C)');

-- file: capri_data/2017/environment/soil_erosion_cm_factors.csv
CREATE TABLE env_soil_erosion_cm_factors (
    region VARCHAR NOT NULL,
    ctillage DOUBLE,
    ccover DOUBLE,
    cresidues DOUBLE,
    csummercover DOUBLE,
    PRIMARY KEY (region)
);
COMMENT ON TABLE env_soil_erosion_cm_factors IS 'CAPRI''s RUSLE management factors per NUTS 2 region: tillage, cover and residues, TABLE p_CmFactorsData (Panagos et al. 2015; reports/def_cbalance.gms l. 1587-), and the fallows'' summer cover p_Cmsummercover (0.2, the dry regions'' own, l. 1820-); tools/build/build_soil_erosion_factors.py';
INSERT INTO value_units VALUES
  ('env_soil_erosion_cm_factors', 'ctillage', 'U_ratio', 'builder', 'a factor of the soil loss (RUSLE C management)'),
  ('env_soil_erosion_cm_factors', 'ccover', 'U_ratio', 'builder', 'a factor of the soil loss (RUSLE C management)'),
  ('env_soil_erosion_cm_factors', 'cresidues', 'U_ratio', 'builder', 'a factor of the soil loss (RUSLE C management)'),
  ('env_soil_erosion_cm_factors', 'csummercover', 'U_ratio', 'builder', 'a factor of the soil loss (RUSLE C management)');
