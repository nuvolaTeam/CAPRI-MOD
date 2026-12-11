-- The extracts under capri_data/sources (CAPRI's files and outside sources the builders read), 29 October 2026. Structure (types, NOT NULL, keys) from the files; each table's origin in provenance (01_provenance.sql); units open where no builder or CAPRI file states them.

-- file: capri_data/sources/intermediate/baseline_pmp/estnlp_vb.parquet
CREATE TABLE src_estnlp_vb (
    region VARCHAR NOT NULL,
    group1 VARCHAR NOT NULL,
    group2 VARCHAR NOT NULL,
    "level" DOUBLE NOT NULL,
    PRIMARY KEY (region, group1, group2)
);
COMMENT ON TABLE src_estnlp_vb IS 'CAPRI''s econometric estimate VB.L(region, group1, group2) from dat/estnlp/results.gdx (around 2004), the crop-group terms CAPRI derives its PMP terms from; kept for the record and for checks (tools/build/build_pmp_2030.py).';
INSERT INTO value_units VALUES
  ('src_estnlp_vb', 'level', NULL, 'open', 'estnlp_vb.level: unit to be established');

-- file: capri_data/sources/intermediate/baseline_pmp/estnlp_vd.parquet
CREATE TABLE src_estnlp_vd (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    "level" DOUBLE NOT NULL,
    PRIMARY KEY (region, activity)
);
COMMENT ON TABLE src_estnlp_vd IS 'CAPRI''s econometric estimate VD.L(region, activity) from dat/estnlp/results.gdx (around 2004), the activity slopes CAPRI derives its PMP terms from; kept for the record and for checks (tools/build/build_pmp_2030.py).';
INSERT INTO value_units VALUES
  ('src_estnlp_vd', 'level', NULL, 'open', 'estnlp_vd.level: unit to be established');

-- file: capri_data/sources/intermediate/baseline_pmp/intensity_q_capri2030.parquet
CREATE TABLE src_intensity_q_capri2030 (
    model_region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (model_region, activity)
);
COMMENT ON TABLE src_intensity_q_capri2030 IS 'Per model region (a CAPRI regional unit) and activity of the intensity splits (DCOL/DCOH, BULL/BULH, HEIL/HEIH, GRAE/GRAI, ...): the curvature on the activity level, its technology block of CAPRI''s exported 2030 p_pmpQuadTechn collapsed, c = 1/(1'' Q^-1 1) (tools/build/build_intensity_q_2030.py).';
INSERT INTO value_units VALUES
  ('src_intensity_q_capri2030', 'value', NULL, 'open', 'intensity_q_capri2030.value: unit to be established');

-- file: capri_data/sources/intermediate/baseline_pmp/intensity_q_recipe2030.parquet
CREATE TABLE src_intensity_q_recipe2030 (
    model_region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (model_region, activity)
);
COMMENT ON TABLE src_intensity_q_recipe2030 IS 'Per model region (a CAPRI regional unit) and activity of the intensity splits: the curvature on the activity level, c = 1/(1'' Q^-1 1), from capri-mod''s own 2030 terms by CAPRI''s recipe (recipe_2030_quad_techn.parquet) (tools/build/build_intensity_q_2030.py).';
INSERT INTO value_units VALUES
  ('src_intensity_q_recipe2030', 'value', NULL, 'open', 'intensity_q_recipe2030.value: unit to be established');

-- file: capri_data/sources/intermediate/baseline_pmp/pmp_feed_inp_coeff_2030.parquet
CREATE TABLE src_pmp_feed_inp_coeff_2030 (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    tech VARCHAR NOT NULL,
    feed VARCHAR NOT NULL,
    coef VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, activity, tech, feed, coef)
);
COMMENT ON TABLE src_pmp_feed_inp_coeff_2030 IS 'CAPRI''s feed input coefficients of its 2030 baseline calibration per region, animal activity, tech and feed, with coef CNST or SLOP, from pmppar_21730<CC>defaulta.gdx; CAPRI codes, unchanged (tools/build/build_pmp_2030.py).';
INSERT INTO value_units VALUES
  ('src_pmp_feed_inp_coeff_2030', 'value', NULL, 'open', 'pmp_feed_inp_coeff_2030.value: unit to be established');

-- file: capri_data/sources/intermediate/baseline_pmp/pmp_quad_landtypes_2030.parquet
CREATE TABLE src_pmp_quad_landtypes_2030 (
    region VARCHAR NOT NULL,
    landtype1 VARCHAR NOT NULL,
    landtype2 VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, landtype1, landtype2)
);
COMMENT ON TABLE src_pmp_quad_landtypes_2030 IS 'CAPRI''s quadratic land-supply terms p_pmpQuadLandTypes(region, landtype1, landtype2) of its 2030 baseline calibration (land market, Trustee_land), from pmppar_21730<CC>defaulta.gdx (tools/build/build_pmp_2030.py).';
INSERT INTO value_units VALUES
  ('src_pmp_quad_landtypes_2030', 'value', NULL, 'open', 'pmp_quad_landtypes_2030.value: unit to be established');

-- file: capri_data/sources/intermediate/baseline_pmp/pmp_quad_pact_2030.parquet
CREATE TABLE src_pmp_quad_pact_2030 (
    region VARCHAR NOT NULL,
    group1 VARCHAR NOT NULL,
    group2 VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, group1, group2)
);
COMMENT ON TABLE src_pmp_quad_pact_2030 IS 'CAPRI''s quadratic PMP terms on crop-group levels p_pmpQuadPact(region, group1, group2) (CERE, CER2, OILS, OARA, FARA; stored for group1 <= group2 in CAPRI''s order) of its 2030 baseline calibration, from pmppar_21730<CC>defaulta.gdx (tools/build/build_pmp_2030.py).';
INSERT INTO value_units VALUES
  ('src_pmp_quad_pact_2030', 'value', NULL, 'open', 'pmp_quad_pact_2030.value: unit to be established');

-- file: capri_data/sources/intermediate/baseline_pmp/pmp_quad_techn_2030.parquet
CREATE TABLE src_pmp_quad_techn_2030 (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    tech1 VARCHAR NOT NULL,
    tech2 VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, activity, tech1, tech2)
);
COMMENT ON TABLE src_pmp_quad_techn_2030 IS 'CAPRI''s quadratic PMP terms p_pmpQuadTechn(region, activity, tech1, tech2) of its 2030 baseline calibration (crops T1/T2, animals T), from the project lead''s gdxdump of pmppar_21730<CC>defaulta.gdx (tools/build/build_pmp_2030.py).';
INSERT INTO value_units VALUES
  ('src_pmp_quad_techn_2030', 'value', NULL, 'open', 'pmp_quad_techn_2030.value: unit to be established');

-- file: capri_data/sources/intermediate/baseline_pmp/pmp_cnst_techn_2030.parquet
CREATE TABLE src_pmp_cnst_techn_2030 (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    tech VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, activity, tech)
);
COMMENT ON TABLE src_pmp_cnst_techn_2030 IS 'CAPRI''s linear PMP terms p_pmpCnst(region, activity, tech) of its 2030 baseline calibration (crops T1/T2, others T), from the sim_ini_21730 restart file, which loads them from pmppar_21730<CC> (capmod/create_sim_ini_gdx.gms l. 491-492); CAPRI''s 2030 money (tools/build/build_techn_2030.py).';
INSERT INTO value_units VALUES
  ('src_pmp_cnst_techn_2030', 'value', NULL, 'open', 'pmp_cnst_techn_2030.value: CAPRI''s 2030 money per unit of activity level; unit to be established');

-- file: capri_data/sources/intermediate/technology/techn_fact_2030.parquet
CREATE TABLE src_techn_fact_2030 (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    "row" VARCHAR NOT NULL,
    tech VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, activity, "row", tech)
);
COMMENT ON TABLE src_techn_fact_2030 IS 'CAPRI''s technology factors p_technFact(region, activity, row, tech) at its 2030 simulation start (intens/techf.gms, fert/fertned.gms, sugar/techf.gms, policy/rd_logic.gms): row LEVL the technology''s share of the activity at the calibration point, the other rows the relative change of the coefficient against the mean; from the sim_ini_21730 restart file (tools/build/build_techn_2030.py).';
INSERT INTO value_units VALUES
  ('src_techn_fact_2030', 'value', 'U_ratio', 'capri', 'LEVL: share of the activity level; other rows: relative change of the coefficient (0.2 = +20%), intens/techf.gms');

-- file: capri_data/sources/intermediate/baseline_pmp/recipe_2017_quad_pact.parquet
CREATE TABLE src_recipe_2017_quad_pact (
    region VARCHAR NOT NULL,
    group1 VARCHAR NOT NULL,
    group2 VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, group1, group2)
);
COMMENT ON TABLE src_recipe_2017_quad_pact IS 'capri-mod''s own crop-group PMP terms for 2017 (region, group1, group2, value; the format of p_pmpQuadPact), computed with CAPRI''s recipe (supply/define_pmp_terms.gms, supply/pmp_terms/*) per CAPRI region (tools/build/build_pmp_recipe.py --year 2017).';
INSERT INTO value_units VALUES
  ('src_recipe_2017_quad_pact', 'value', NULL, 'open', 'recipe_2017_quad_pact.value: unit to be established');

-- file: capri_data/sources/intermediate/baseline_pmp/recipe_2017_quad_techn.parquet
CREATE TABLE src_recipe_2017_quad_techn (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    tech1 VARCHAR NOT NULL,
    tech2 VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, activity, tech1, tech2)
);
COMMENT ON TABLE src_recipe_2017_quad_techn IS 'capri-mod''s own activity PMP terms for 2017 (region, activity, tech1, tech2, value; the format of p_pmpQuadTechn), computed with CAPRI''s recipe (supply/define_pmp_terms.gms, supply/pmp_terms/*) per CAPRI region (tools/build/build_pmp_recipe.py --year 2017).';
INSERT INTO value_units VALUES
  ('src_recipe_2017_quad_techn', 'value', NULL, 'open', 'recipe_2017_quad_techn.value: unit to be established');

-- file: capri_data/sources/intermediate/baseline_pmp/recipe_2030_quad_pact.parquet
CREATE TABLE src_recipe_2030_quad_pact (
    region VARCHAR NOT NULL,
    group1 VARCHAR NOT NULL,
    group2 VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, group1, group2)
);
COMMENT ON TABLE src_recipe_2030_quad_pact IS 'capri-mod''s own crop-group PMP terms for 2030 (region, group1, group2, value; the format of p_pmpQuadPact), computed with CAPRI''s recipe (supply/define_pmp_terms.gms, supply/pmp_terms/*) per CAPRI region (tools/build/build_pmp_recipe.py --year 2030).';
INSERT INTO value_units VALUES
  ('src_recipe_2030_quad_pact', 'value', NULL, 'open', 'recipe_2030_quad_pact.value: unit to be established');

-- file: capri_data/sources/intermediate/baseline_pmp/recipe_2030_quad_techn.parquet
CREATE TABLE src_recipe_2030_quad_techn (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    tech1 VARCHAR NOT NULL,
    tech2 VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, activity, tech1, tech2)
);
COMMENT ON TABLE src_recipe_2030_quad_techn IS 'capri-mod''s own activity PMP terms for 2030 (region, activity, tech1, tech2, value; the format of p_pmpQuadTechn), computed with CAPRI''s recipe (supply/define_pmp_terms.gms, supply/pmp_terms/*) per CAPRI region (tools/build/build_pmp_recipe.py --year 2030).';
INSERT INTO value_units VALUES
  ('src_recipe_2030_quad_techn', 'value', NULL, 'open', 'recipe_2030_quad_techn.value: unit to be established');

-- file: capri_data/sources/intermediate/baseline_pmp/recipe_2030_land_posterior_ela.parquet
CREATE TABLE src_recipe_2030_land_posterior_ela (
    region VARCHAR NOT NULL,
    landtype1 VARCHAR NOT NULL CHECK (landtype1 IN ('GRAS', 'ARAC', 'FRUN', 'FORE', 'ARTIF', 'OLND')),
    landtype2 VARCHAR NOT NULL CHECK (landtype2 IN ('GRAS', 'ARAC', 'FRUN', 'FORE', 'ARTIF', 'OLND')),
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, landtype1, landtype2)
);
COMMENT ON TABLE src_recipe_2030_land_posterior_ela IS 'capri-mod''s own posterior elasticities of the market land types'' levels (landtype1, the land types with land) with respect to their rents (landtype2) at 2030 per CAPRI region, the format of CAPRI''s v_posterior_elasticity: the port of CAPRI''s land supply estimation with the Trustee land market (supply/cal_land_nests.gms l. 286-757, declare_calibration_models_for_land_supply.gms; tools/build/build_land_supply_recipe.py). The own elasticities enter the crops'' PMP terms through p_landNestElasContrib (build_pmp_recipe.py).';
INSERT INTO value_units VALUES
  ('src_recipe_2030_land_posterior_ela', 'value', 'U_ratio', 'builder', 'percent change of landtype1''s level per percent change of landtype2''s rent');

-- file: capri_data/sources/intermediate/market_calibration/trim_demand_2030.parquet
CREATE TABLE src_trim_demand_2030 (
    region VARCHAR NOT NULL,
    parameter VARCHAR NOT NULL CHECK (parameter IN ('p_pdGL', 'p_pbGL', 'p_elasDem')),
    i VARCHAR NOT NULL,
    j VARCHAR,
    "value" DOUBLE NOT NULL,
    UNIQUE (region, parameter, i, j)
);
COMMENT ON TABLE src_trim_demand_2030 IS 'capri-mod''s own calibration of CAPRI''s GL demand system of human consumption at the 2030 calibration point (the port of arm/trim_elas.gms l. 540-843 with trimdem_decl.gms and trimdem_ini.gms, block M1): per region the commitments p_pdGL (i), the b terms p_pbGL (i, j, CAPRI''s order of XX1) and the elasticities p_elasDem (j a product, INPE or INCE)';
INSERT INTO value_units VALUES
  ('src_trim_demand_2030', 'value', NULL, 'open', 'trim_demand_2030.value: p_pdGL kg per head, p_pbGL and p_elasDem without unit; unit to be established per parameter');

-- file: capri_data/sources/intermediate/market_calibration/trim_demand_2030_solves.parquet
CREATE TABLE src_trim_demand_2030_solves (
    region VARCHAR PRIMARY KEY,
    status VARCHAR NOT NULL,
    objective DOUBLE NOT NULL,
    max_violation DOUBLE NOT NULL,
    p_nTries BIGINT NOT NULL,
    p_nInfesTrimPar BIGINT NOT NULL,
    F_moved DOUBLE
);
COMMENT ON TABLE src_trim_demand_2030_solves IS 'the GL demand calibration''s solves per region: IPOPT''s status, the objective (FitElas_), the largest row violation, CAPRI''s p_nTries and p_nInfesTrimPar, and the commitments'' total F where the step after the solve moved it to its lower bound (empty elsewhere; KNOWN_ISSUES K280)';
INSERT INTO value_units VALUES
  ('src_trim_demand_2030_solves', 'objective', NULL, 'open', 'trim_demand_2030_solves.objective: FitElas_, unit to be established'),
  ('src_trim_demand_2030_solves', 'max_violation', NULL, 'open', 'trim_demand_2030_solves.max_violation: unit to be established'),
  ('src_trim_demand_2030_solves', 'p_nTries', 'U_1unit', 'builder', 'CAPRI p_nTries: the solve''s tries'),
  ('src_trim_demand_2030_solves', 'p_nInfesTrimPar', 'U_1unit', 'builder', 'CAPRI p_nInfesTrimPar: the infeasible tries'),
  ('src_trim_demand_2030_solves', 'F_moved', NULL, 'open', 'trim_demand_2030_solves.F_moved: the commitments'' total, in the unit of the region''s value sum (CAPRI''s INCE / INHA), unit to be established');

-- file: capri_data/sources/intermediate/baseline_pmp/recipe_2030_quad_landtypes.parquet
CREATE TABLE src_recipe_2030_quad_landtypes (
    region VARCHAR NOT NULL,
    landtype1 VARCHAR NOT NULL CHECK (landtype1 IN ('GRAS', 'ARAC', 'FRUN', 'FORE', 'ARTIF', 'OLND')),
    landtype2 VARCHAR NOT NULL CHECK (landtype2 IN ('GRAS', 'ARAC', 'FRUN', 'FORE', 'ARTIF', 'OLND')),
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, landtype1, landtype2)
);
COMMENT ON TABLE src_recipe_2030_quad_landtypes IS 'capri-mod''s own quadratic terms of the land owner''s cost function at 2030 per CAPRI region (the format of p_pmpQuadLandTypes: the land types with land, as CAPRI stores them), estimated with CAPRI''s land supply estimation (tools/build/build_land_supply_recipe.py); checked against CAPRI''s terms (pmp_quad_landtypes_2030.parquet). Not read by the model yet.';
INSERT INTO value_units VALUES
  ('src_recipe_2030_quad_landtypes', 'value', NULL, 'open', 'recipe_2030_quad_landtypes.value: CAPRI''s p_pmpQuadLandTypes, unit to be established');

-- file: capri_data/sources/raw/capri/capmod/capmod_world_reference_2017.parquet
CREATE TABLE src_capmod_world_reference_2017 (
    commodity VARCHAR NOT NULL,
    Fob DOUBLE NOT NULL,
    ImportP DOUBLE NOT NULL,
    ImportQ DOUBLE NOT NULL,
    PRIMARY KEY (commodity)
);
COMMENT ON TABLE src_capmod_world_reference_2017 IS 'Per CAPRI market commodity: Fob, ImportP and ImportQ (71 rows); no builder. Read by tools/check/validate_world_prices.py and report_world_price_divergence.py; the latter describes it as the (World, World) cell of capmod''s 2017 base result; how it was extracted is not documented.';
INSERT INTO value_units VALUES
  ('src_capmod_world_reference_2017', 'Fob', NULL, 'open', 'capmod_world_reference_2017.Fob: unit to be established'),
  ('src_capmod_world_reference_2017', 'ImportP', NULL, 'open', 'capmod_world_reference_2017.ImportP: unit to be established'),
  ('src_capmod_world_reference_2017', 'ImportQ', NULL, 'open', 'capmod_world_reference_2017.ImportQ: unit to be established');

-- file: capri_data/sources/intermediate/capreg/capreg_activity_levels.parquet
-- OCER, PULS, SHGF, SHGM: empty where CAPRI's data have no record, as this file's other columns (the units of the UK,
-- Turkey and the Western Balkans, 4 November 2026)
CREATE TABLE src_capreg_activity_levels (
    model_region VARCHAR NOT NULL,
    AGGT DOUBLE NOT NULL,
    ANNC DOUBLE NOT NULL,
    APPL DOUBLE NOT NULL,
    ARAC DOUBLE NOT NULL,
    ARTART DOUBLE NOT NULL,
    ARTCRP DOUBLE NOT NULL,
    ARTFOR DOUBLE NOT NULL,
    ARTGRS DOUBLE NOT NULL,
    ARTIF DOUBLE NOT NULL,
    ARTO DOUBLE NOT NULL,
    ARTRES DOUBLE NOT NULL,
    ARTWET DOUBLE NOT NULL,
    BARL DOUBLE NOT NULL,
    BEFM DOUBLE NOT NULL,
    BULF DOUBLE,
    BULH DOUBLE,
    BULL DOUBLE,
    CACR DOUBLE NOT NULL,
    CAFF DOUBLE NOT NULL,
    CAFR DOUBLE NOT NULL,
    CAMF DOUBLE,
    CAMR DOUBLE NOT NULL,
    CAT1 DOUBLE,
    CAT2 DOUBLE,
    CATA DOUBLE NOT NULL,
    CER2 DOUBLE NOT NULL,
    CERE DOUBLE NOT NULL,
    CITR DOUBLE,
    CROP DOUBLE NOT NULL,
    CRPART DOUBLE NOT NULL,
    CRPCRP DOUBLE NOT NULL,
    CRPFOR DOUBLE NOT NULL,
    CRPGRS DOUBLE NOT NULL,
    CRPRES DOUBLE NOT NULL,
    CRPWET DOUBLE NOT NULL,
    DCOH DOUBLE NOT NULL,
    DCOL DOUBLE NOT NULL,
    DCOW DOUBLE NOT NULL,
    DWHE DOUBLE,
    EAAB DOUBLE,
    EAAP DOUBLE,
    EXPD DOUBLE,
    FARA DOUBLE NOT NULL,
    FATS DOUBLE,
    FLEG DOUBLE,
    FLOW DOUBLE,
    FODD DOUBLE NOT NULL,
    FORART DOUBLE NOT NULL,
    FORCRP DOUBLE NOT NULL,
    FORE DOUBLE NOT NULL,
    FORFOR DOUBLE NOT NULL,
    FORGRS DOUBLE NOT NULL,
    FORRES DOUBLE NOT NULL,
    FORWET DOUBLE NOT NULL,
    FPEG DOUBLE,
    FRUI DOUBLE,
    FRUN DOUBLE NOT NULL,
    GRAS DOUBLE,
    GRSART DOUBLE NOT NULL,
    GRSCRP DOUBLE NOT NULL,
    GRSFOR DOUBLE NOT NULL,
    GRSGRS DOUBLE NOT NULL,
    GRSLND DOUBLE NOT NULL,
    GRSRES DOUBLE NOT NULL,
    GRSWET DOUBLE NOT NULL,
    HEIF DOUBLE,
    HEIH DOUBLE,
    HEIL DOUBLE,
    HEIR DOUBLE NOT NULL,
    HENS DOUBLE,
    INDU DOUBLE,
    INHA DOUBLE,
    INLW DOUBLE NOT NULL,
    MAIF DOUBLE,
    MAIZ DOUBLE,
    NURS DOUBLE,
    OANI DOUBLE,
    OAR1 DOUBLE NOT NULL,
    OARA DOUBLE NOT NULL,
    OATS DOUBLE,
    OCER DOUBLE,
    OCRO DOUBLE,
    OFAR DOUBLE NOT NULL,
    OFRU DOUBLE NOT NULL,
    OILS DOUBLE,
    OIND DOUBLE,
    OLIV DOUBLE,
    OOIL DOUBLE,
    OVEG DOUBLE NOT NULL,
    PARI DOUBLE,
    PERM DOUBLE NOT NULL,
    PIGF DOUBLE NOT NULL,
    PKPL DOUBLE NOT NULL,
    POTA DOUBLE,
    POUF DOUBLE,
    PROT DOUBLE,
    PULS DOUBLE,
    RAPE DOUBLE,
    RESART DOUBLE NOT NULL,
    RESCRP DOUBLE NOT NULL,
    RESFOR DOUBLE NOT NULL,
    RESGRS DOUBLE NOT NULL,
    RESLND DOUBLE NOT NULL,
    RESRES DOUBLE NOT NULL,
    RESWET DOUBLE NOT NULL,
    ROOF DOUBLE,
    RUMI DOUBLE NOT NULL,
    RYEM DOUBLE,
    SCOW DOUBLE NOT NULL,
    SETF DOUBLE NOT NULL,
    SHGF DOUBLE,
    SHGM DOUBLE,
    SOWS DOUBLE,
    SOYA DOUBLE,
    SUGB DOUBLE,
    SUNF DOUBLE,
    SWHE DOUBLE,
    TABO DOUBLE,
    TAGR DOUBLE,
    TEXT DOUBLE,
    TOBA DOUBLE,
    TOMA DOUBLE NOT NULL,
    TWIN DOUBLE,
    VEGE DOUBLE,
    VINY DOUBLE,
    VSET DOUBLE,
    WETART DOUBLE NOT NULL,
    WETCRP DOUBLE NOT NULL,
    WETFOR DOUBLE NOT NULL,
    WETGRS DOUBLE NOT NULL,
    WETLND DOUBLE NOT NULL,
    WETRES DOUBLE NOT NULL,
    WETWET DOUBLE NOT NULL,
    PRIMARY KEY (model_region)
);
COMMENT ON TABLE src_capreg_activity_levels IS 'CAPRI''s activity levels LEVL per regional unit (rows) and activity (columns), land categories excluded, from the CAPREG DATA2_<CC>.txt dumps, year column Y; MAIZ under CAPRI''s code since 4 December 2026, renamed CORN before (tools/build/extract_remaining_nine.py).';
INSERT INTO value_units VALUES
  ('src_capreg_activity_levels', 'AGGT', NULL, 'open', 'capreg_activity_levels.AGGT: unit to be established'),
  ('src_capreg_activity_levels', 'ANNC', NULL, 'open', 'capreg_activity_levels.ANNC: unit to be established'),
  ('src_capreg_activity_levels', 'APPL', NULL, 'open', 'capreg_activity_levels.APPL: unit to be established'),
  ('src_capreg_activity_levels', 'ARAC', NULL, 'open', 'capreg_activity_levels.ARAC: unit to be established'),
  ('src_capreg_activity_levels', 'ARTART', NULL, 'open', 'capreg_activity_levels.ARTART: unit to be established'),
  ('src_capreg_activity_levels', 'ARTCRP', NULL, 'open', 'capreg_activity_levels.ARTCRP: unit to be established'),
  ('src_capreg_activity_levels', 'ARTFOR', NULL, 'open', 'capreg_activity_levels.ARTFOR: unit to be established'),
  ('src_capreg_activity_levels', 'ARTGRS', NULL, 'open', 'capreg_activity_levels.ARTGRS: unit to be established'),
  ('src_capreg_activity_levels', 'ARTIF', NULL, 'open', 'capreg_activity_levels.ARTIF: unit to be established'),
  ('src_capreg_activity_levels', 'ARTO', NULL, 'open', 'capreg_activity_levels.ARTO: unit to be established'),
  ('src_capreg_activity_levels', 'ARTRES', NULL, 'open', 'capreg_activity_levels.ARTRES: unit to be established'),
  ('src_capreg_activity_levels', 'ARTWET', NULL, 'open', 'capreg_activity_levels.ARTWET: unit to be established'),
  ('src_capreg_activity_levels', 'BARL', NULL, 'open', 'capreg_activity_levels.BARL: unit to be established'),
  ('src_capreg_activity_levels', 'BEFM', NULL, 'open', 'capreg_activity_levels.BEFM: unit to be established'),
  ('src_capreg_activity_levels', 'BULF', NULL, 'open', 'capreg_activity_levels.BULF: unit to be established'),
  ('src_capreg_activity_levels', 'BULH', NULL, 'open', 'capreg_activity_levels.BULH: unit to be established'),
  ('src_capreg_activity_levels', 'BULL', NULL, 'open', 'capreg_activity_levels.BULL: unit to be established'),
  ('src_capreg_activity_levels', 'CACR', NULL, 'open', 'capreg_activity_levels.CACR: unit to be established'),
  ('src_capreg_activity_levels', 'CAFF', NULL, 'open', 'capreg_activity_levels.CAFF: unit to be established'),
  ('src_capreg_activity_levels', 'CAFR', NULL, 'open', 'capreg_activity_levels.CAFR: unit to be established'),
  ('src_capreg_activity_levels', 'CAMF', NULL, 'open', 'capreg_activity_levels.CAMF: unit to be established'),
  ('src_capreg_activity_levels', 'CAMR', NULL, 'open', 'capreg_activity_levels.CAMR: unit to be established'),
  ('src_capreg_activity_levels', 'CAT1', NULL, 'open', 'capreg_activity_levels.CAT1: unit to be established'),
  ('src_capreg_activity_levels', 'CAT2', NULL, 'open', 'capreg_activity_levels.CAT2: unit to be established'),
  ('src_capreg_activity_levels', 'CATA', NULL, 'open', 'capreg_activity_levels.CATA: unit to be established'),
  ('src_capreg_activity_levels', 'CER2', NULL, 'open', 'capreg_activity_levels.CER2: unit to be established'),
  ('src_capreg_activity_levels', 'CERE', NULL, 'open', 'capreg_activity_levels.CERE: unit to be established'),
  ('src_capreg_activity_levels', 'CITR', NULL, 'open', 'capreg_activity_levels.CITR: unit to be established'),
  ('src_capreg_activity_levels', 'CROP', NULL, 'open', 'capreg_activity_levels.CROP: unit to be established'),
  ('src_capreg_activity_levels', 'CRPART', NULL, 'open', 'capreg_activity_levels.CRPART: unit to be established'),
  ('src_capreg_activity_levels', 'CRPCRP', NULL, 'open', 'capreg_activity_levels.CRPCRP: unit to be established'),
  ('src_capreg_activity_levels', 'CRPFOR', NULL, 'open', 'capreg_activity_levels.CRPFOR: unit to be established'),
  ('src_capreg_activity_levels', 'CRPGRS', NULL, 'open', 'capreg_activity_levels.CRPGRS: unit to be established'),
  ('src_capreg_activity_levels', 'CRPRES', NULL, 'open', 'capreg_activity_levels.CRPRES: unit to be established'),
  ('src_capreg_activity_levels', 'CRPWET', NULL, 'open', 'capreg_activity_levels.CRPWET: unit to be established'),
  ('src_capreg_activity_levels', 'DCOH', NULL, 'open', 'capreg_activity_levels.DCOH: unit to be established'),
  ('src_capreg_activity_levels', 'DCOL', NULL, 'open', 'capreg_activity_levels.DCOL: unit to be established'),
  ('src_capreg_activity_levels', 'DCOW', NULL, 'open', 'capreg_activity_levels.DCOW: unit to be established'),
  ('src_capreg_activity_levels', 'DWHE', NULL, 'open', 'capreg_activity_levels.DWHE: unit to be established'),
  ('src_capreg_activity_levels', 'EAAB', NULL, 'open', 'capreg_activity_levels.EAAB: unit to be established'),
  ('src_capreg_activity_levels', 'EAAP', NULL, 'open', 'capreg_activity_levels.EAAP: unit to be established'),
  ('src_capreg_activity_levels', 'EXPD', NULL, 'open', 'capreg_activity_levels.EXPD: unit to be established'),
  ('src_capreg_activity_levels', 'FARA', NULL, 'open', 'capreg_activity_levels.FARA: unit to be established'),
  ('src_capreg_activity_levels', 'FATS', NULL, 'open', 'capreg_activity_levels.FATS: unit to be established'),
  ('src_capreg_activity_levels', 'FLEG', NULL, 'open', 'capreg_activity_levels.FLEG: unit to be established'),
  ('src_capreg_activity_levels', 'FLOW', NULL, 'open', 'capreg_activity_levels.FLOW: unit to be established'),
  ('src_capreg_activity_levels', 'FODD', NULL, 'open', 'capreg_activity_levels.FODD: unit to be established'),
  ('src_capreg_activity_levels', 'FORART', NULL, 'open', 'capreg_activity_levels.FORART: unit to be established'),
  ('src_capreg_activity_levels', 'FORCRP', NULL, 'open', 'capreg_activity_levels.FORCRP: unit to be established'),
  ('src_capreg_activity_levels', 'FORE', NULL, 'open', 'capreg_activity_levels.FORE: unit to be established'),
  ('src_capreg_activity_levels', 'FORFOR', NULL, 'open', 'capreg_activity_levels.FORFOR: unit to be established'),
  ('src_capreg_activity_levels', 'FORGRS', NULL, 'open', 'capreg_activity_levels.FORGRS: unit to be established'),
  ('src_capreg_activity_levels', 'FORRES', NULL, 'open', 'capreg_activity_levels.FORRES: unit to be established'),
  ('src_capreg_activity_levels', 'FORWET', NULL, 'open', 'capreg_activity_levels.FORWET: unit to be established'),
  ('src_capreg_activity_levels', 'FPEG', NULL, 'open', 'capreg_activity_levels.FPEG: unit to be established'),
  ('src_capreg_activity_levels', 'FRUI', NULL, 'open', 'capreg_activity_levels.FRUI: unit to be established'),
  ('src_capreg_activity_levels', 'FRUN', NULL, 'open', 'capreg_activity_levels.FRUN: unit to be established'),
  ('src_capreg_activity_levels', 'GRAS', NULL, 'open', 'capreg_activity_levels.GRAS: unit to be established'),
  ('src_capreg_activity_levels', 'GRSART', NULL, 'open', 'capreg_activity_levels.GRSART: unit to be established'),
  ('src_capreg_activity_levels', 'GRSCRP', NULL, 'open', 'capreg_activity_levels.GRSCRP: unit to be established'),
  ('src_capreg_activity_levels', 'GRSFOR', NULL, 'open', 'capreg_activity_levels.GRSFOR: unit to be established'),
  ('src_capreg_activity_levels', 'GRSGRS', NULL, 'open', 'capreg_activity_levels.GRSGRS: unit to be established'),
  ('src_capreg_activity_levels', 'GRSLND', NULL, 'open', 'capreg_activity_levels.GRSLND: unit to be established'),
  ('src_capreg_activity_levels', 'GRSRES', NULL, 'open', 'capreg_activity_levels.GRSRES: unit to be established'),
  ('src_capreg_activity_levels', 'GRSWET', NULL, 'open', 'capreg_activity_levels.GRSWET: unit to be established'),
  ('src_capreg_activity_levels', 'HEIF', NULL, 'open', 'capreg_activity_levels.HEIF: unit to be established'),
  ('src_capreg_activity_levels', 'HEIH', NULL, 'open', 'capreg_activity_levels.HEIH: unit to be established'),
  ('src_capreg_activity_levels', 'HEIL', NULL, 'open', 'capreg_activity_levels.HEIL: unit to be established'),
  ('src_capreg_activity_levels', 'HEIR', NULL, 'open', 'capreg_activity_levels.HEIR: unit to be established'),
  ('src_capreg_activity_levels', 'HENS', NULL, 'open', 'capreg_activity_levels.HENS: unit to be established'),
  ('src_capreg_activity_levels', 'INDU', NULL, 'open', 'capreg_activity_levels.INDU: unit to be established'),
  ('src_capreg_activity_levels', 'INHA', NULL, 'open', 'capreg_activity_levels.INHA: unit to be established'),
  ('src_capreg_activity_levels', 'INLW', NULL, 'open', 'capreg_activity_levels.INLW: unit to be established'),
  ('src_capreg_activity_levels', 'MAIF', NULL, 'open', 'capreg_activity_levels.MAIF: unit to be established'),
  ('src_capreg_activity_levels', 'MAIZ', NULL, 'open', 'capreg_activity_levels.MAIZ: unit to be established'),
  ('src_capreg_activity_levels', 'NURS', NULL, 'open', 'capreg_activity_levels.NURS: unit to be established'),
  ('src_capreg_activity_levels', 'OANI', NULL, 'open', 'capreg_activity_levels.OANI: unit to be established'),
  ('src_capreg_activity_levels', 'OAR1', NULL, 'open', 'capreg_activity_levels.OAR1: unit to be established'),
  ('src_capreg_activity_levels', 'OARA', NULL, 'open', 'capreg_activity_levels.OARA: unit to be established'),
  ('src_capreg_activity_levels', 'OATS', NULL, 'open', 'capreg_activity_levels.OATS: unit to be established'),
  ('src_capreg_activity_levels', 'OCER', NULL, 'open', 'capreg_activity_levels.OCER: unit to be established'),
  ('src_capreg_activity_levels', 'OCRO', NULL, 'open', 'capreg_activity_levels.OCRO: unit to be established'),
  ('src_capreg_activity_levels', 'OFAR', NULL, 'open', 'capreg_activity_levels.OFAR: unit to be established'),
  ('src_capreg_activity_levels', 'OFRU', NULL, 'open', 'capreg_activity_levels.OFRU: unit to be established'),
  ('src_capreg_activity_levels', 'OILS', NULL, 'open', 'capreg_activity_levels.OILS: unit to be established'),
  ('src_capreg_activity_levels', 'OIND', NULL, 'open', 'capreg_activity_levels.OIND: unit to be established'),
  ('src_capreg_activity_levels', 'OLIV', NULL, 'open', 'capreg_activity_levels.OLIV: unit to be established'),
  ('src_capreg_activity_levels', 'OOIL', NULL, 'open', 'capreg_activity_levels.OOIL: unit to be established'),
  ('src_capreg_activity_levels', 'OVEG', NULL, 'open', 'capreg_activity_levels.OVEG: unit to be established'),
  ('src_capreg_activity_levels', 'PARI', NULL, 'open', 'capreg_activity_levels.PARI: unit to be established'),
  ('src_capreg_activity_levels', 'PERM', NULL, 'open', 'capreg_activity_levels.PERM: unit to be established'),
  ('src_capreg_activity_levels', 'PIGF', NULL, 'open', 'capreg_activity_levels.PIGF: unit to be established'),
  ('src_capreg_activity_levels', 'PKPL', NULL, 'open', 'capreg_activity_levels.PKPL: unit to be established'),
  ('src_capreg_activity_levels', 'POTA', NULL, 'open', 'capreg_activity_levels.POTA: unit to be established'),
  ('src_capreg_activity_levels', 'POUF', NULL, 'open', 'capreg_activity_levels.POUF: unit to be established'),
  ('src_capreg_activity_levels', 'PROT', NULL, 'open', 'capreg_activity_levels.PROT: unit to be established'),
  ('src_capreg_activity_levels', 'PULS', NULL, 'open', 'capreg_activity_levels.PULS: unit to be established'),
  ('src_capreg_activity_levels', 'RAPE', NULL, 'open', 'capreg_activity_levels.RAPE: unit to be established'),
  ('src_capreg_activity_levels', 'RESART', NULL, 'open', 'capreg_activity_levels.RESART: unit to be established'),
  ('src_capreg_activity_levels', 'RESCRP', NULL, 'open', 'capreg_activity_levels.RESCRP: unit to be established'),
  ('src_capreg_activity_levels', 'RESFOR', NULL, 'open', 'capreg_activity_levels.RESFOR: unit to be established'),
  ('src_capreg_activity_levels', 'RESGRS', NULL, 'open', 'capreg_activity_levels.RESGRS: unit to be established'),
  ('src_capreg_activity_levels', 'RESLND', NULL, 'open', 'capreg_activity_levels.RESLND: unit to be established'),
  ('src_capreg_activity_levels', 'RESRES', NULL, 'open', 'capreg_activity_levels.RESRES: unit to be established'),
  ('src_capreg_activity_levels', 'RESWET', NULL, 'open', 'capreg_activity_levels.RESWET: unit to be established'),
  ('src_capreg_activity_levels', 'ROOF', NULL, 'open', 'capreg_activity_levels.ROOF: unit to be established'),
  ('src_capreg_activity_levels', 'RUMI', NULL, 'open', 'capreg_activity_levels.RUMI: unit to be established'),
  ('src_capreg_activity_levels', 'RYEM', NULL, 'open', 'capreg_activity_levels.RYEM: unit to be established'),
  ('src_capreg_activity_levels', 'SCOW', NULL, 'open', 'capreg_activity_levels.SCOW: unit to be established'),
  ('src_capreg_activity_levels', 'SETF', NULL, 'open', 'capreg_activity_levels.SETF: unit to be established'),
  ('src_capreg_activity_levels', 'SHGF', NULL, 'open', 'capreg_activity_levels.SHGF: unit to be established'),
  ('src_capreg_activity_levels', 'SHGM', NULL, 'open', 'capreg_activity_levels.SHGM: unit to be established'),
  ('src_capreg_activity_levels', 'SOWS', NULL, 'open', 'capreg_activity_levels.SOWS: unit to be established'),
  ('src_capreg_activity_levels', 'SOYA', NULL, 'open', 'capreg_activity_levels.SOYA: unit to be established'),
  ('src_capreg_activity_levels', 'SUGB', NULL, 'open', 'capreg_activity_levels.SUGB: unit to be established'),
  ('src_capreg_activity_levels', 'SUNF', NULL, 'open', 'capreg_activity_levels.SUNF: unit to be established'),
  ('src_capreg_activity_levels', 'SWHE', NULL, 'open', 'capreg_activity_levels.SWHE: unit to be established'),
  ('src_capreg_activity_levels', 'TABO', NULL, 'open', 'capreg_activity_levels.TABO: unit to be established'),
  ('src_capreg_activity_levels', 'TAGR', NULL, 'open', 'capreg_activity_levels.TAGR: unit to be established'),
  ('src_capreg_activity_levels', 'TEXT', NULL, 'open', 'capreg_activity_levels.TEXT: unit to be established'),
  ('src_capreg_activity_levels', 'TOBA', NULL, 'open', 'capreg_activity_levels.TOBA: unit to be established'),
  ('src_capreg_activity_levels', 'TOMA', NULL, 'open', 'capreg_activity_levels.TOMA: unit to be established'),
  ('src_capreg_activity_levels', 'TWIN', NULL, 'open', 'capreg_activity_levels.TWIN: unit to be established'),
  ('src_capreg_activity_levels', 'VEGE', NULL, 'open', 'capreg_activity_levels.VEGE: unit to be established'),
  ('src_capreg_activity_levels', 'VINY', NULL, 'open', 'capreg_activity_levels.VINY: unit to be established'),
  ('src_capreg_activity_levels', 'VSET', NULL, 'open', 'capreg_activity_levels.VSET: unit to be established'),
  ('src_capreg_activity_levels', 'WETART', NULL, 'open', 'capreg_activity_levels.WETART: unit to be established'),
  ('src_capreg_activity_levels', 'WETCRP', NULL, 'open', 'capreg_activity_levels.WETCRP: unit to be established'),
  ('src_capreg_activity_levels', 'WETFOR', NULL, 'open', 'capreg_activity_levels.WETFOR: unit to be established'),
  ('src_capreg_activity_levels', 'WETGRS', NULL, 'open', 'capreg_activity_levels.WETGRS: unit to be established'),
  ('src_capreg_activity_levels', 'WETLND', NULL, 'open', 'capreg_activity_levels.WETLND: unit to be established'),
  ('src_capreg_activity_levels', 'WETRES', NULL, 'open', 'capreg_activity_levels.WETRES: unit to be established'),
  ('src_capreg_activity_levels', 'WETWET', NULL, 'open', 'capreg_activity_levels.WETWET: unit to be established');

-- file: capri_data/sources/intermediate/capreg/capreg_cap_premium.parquet
CREATE TABLE src_capreg_cap_premium (
    model_region VARCHAR NOT NULL,
    AGGT DOUBLE NOT NULL,
    ANNC DOUBLE,
    APPL DOUBLE,
    ARAC DOUBLE,
    BARL DOUBLE,
    BEFM DOUBLE,
    BULF DOUBLE,
    BULH DOUBLE,
    BULL DOUBLE,
    CACR DOUBLE,
    CAFF DOUBLE,
    CAFR DOUBLE,
    CAMF DOUBLE,
    CAMR DOUBLE,
    CATA DOUBLE,
    CERE DOUBLE,
    CITR DOUBLE,
    DCOH DOUBLE,
    DCOL DOUBLE,
    DCOW DOUBLE,
    DWHE DOUBLE,
    EAAG DOUBLE NOT NULL,
    FLOW DOUBLE,
    FODD DOUBLE,
    FRUN DOUBLE,
    GRAS DOUBLE,
    HEIF DOUBLE,
    HEIH DOUBLE,
    HEIL DOUBLE,
    HEIR DOUBLE,
    HENS DOUBLE,
    LABT DOUBLE,
    MAIF DOUBLE,
    MAIZ DOUBLE,
    MODU DOUBLE,
    NURS DOUBLE,
    OANI DOUBLE,
    OAR1 DOUBLE,
    OATS DOUBLE,
    OCER DOUBLE,
    OCRO DOUBLE,
    OFAR DOUBLE,
    OFRU DOUBLE,
    OILS DOUBLE,
    OIND DOUBLE,
    OLIV DOUBLE,
    OOIL DOUBLE,
    OVEG DOUBLE,
    PARI DOUBLE,
    PERM DOUBLE,
    PIGF DOUBLE,
    PKPL DOUBLE,
    POTA DOUBLE,
    POUF DOUBLE,
    PULS DOUBLE,
    RAPE DOUBLE,
    ROOF DOUBLE,
    RUMI DOUBLE,
    RYEM DOUBLE,
    SCOW DOUBLE,
    SETF DOUBLE,
    SHGF DOUBLE,
    SHGM DOUBLE,
    SOWS DOUBLE,
    SOYA DOUBLE,
    SUGB DOUBLE,
    SUNF DOUBLE,
    SWHE DOUBLE,
    TABO DOUBLE,
    TAGR DOUBLE,
    TEXT DOUBLE,
    TOBA DOUBLE,
    TOMA DOUBLE,
    TWIN DOUBLE,
    VSET DOUBLE,
    PRIMARY KEY (model_region)
);
COMMENT ON TABLE src_capreg_cap_premium IS 'CAPRI''s premium PRME per regional unit (rows) and activity (columns), per ha or per head, from the CAPREG DATA2_<CC>.txt dumps, year column Y; MAIZ under CAPRI''s code since 4 December 2026, renamed CORN before (tools/build/extract_remaining_nine.py).';
INSERT INTO value_units VALUES
  ('src_capreg_cap_premium', 'AGGT', NULL, 'open', 'capreg_cap_premium.AGGT: unit to be established'),
  ('src_capreg_cap_premium', 'ANNC', NULL, 'open', 'capreg_cap_premium.ANNC: unit to be established'),
  ('src_capreg_cap_premium', 'APPL', NULL, 'open', 'capreg_cap_premium.APPL: unit to be established'),
  ('src_capreg_cap_premium', 'ARAC', NULL, 'open', 'capreg_cap_premium.ARAC: unit to be established'),
  ('src_capreg_cap_premium', 'BARL', NULL, 'open', 'capreg_cap_premium.BARL: unit to be established'),
  ('src_capreg_cap_premium', 'BEFM', NULL, 'open', 'capreg_cap_premium.BEFM: unit to be established'),
  ('src_capreg_cap_premium', 'BULF', NULL, 'open', 'capreg_cap_premium.BULF: unit to be established'),
  ('src_capreg_cap_premium', 'BULH', NULL, 'open', 'capreg_cap_premium.BULH: unit to be established'),
  ('src_capreg_cap_premium', 'BULL', NULL, 'open', 'capreg_cap_premium.BULL: unit to be established'),
  ('src_capreg_cap_premium', 'CACR', NULL, 'open', 'capreg_cap_premium.CACR: unit to be established'),
  ('src_capreg_cap_premium', 'CAFF', NULL, 'open', 'capreg_cap_premium.CAFF: unit to be established'),
  ('src_capreg_cap_premium', 'CAFR', NULL, 'open', 'capreg_cap_premium.CAFR: unit to be established'),
  ('src_capreg_cap_premium', 'CAMF', NULL, 'open', 'capreg_cap_premium.CAMF: unit to be established'),
  ('src_capreg_cap_premium', 'CAMR', NULL, 'open', 'capreg_cap_premium.CAMR: unit to be established'),
  ('src_capreg_cap_premium', 'CATA', NULL, 'open', 'capreg_cap_premium.CATA: unit to be established'),
  ('src_capreg_cap_premium', 'CERE', NULL, 'open', 'capreg_cap_premium.CERE: unit to be established'),
  ('src_capreg_cap_premium', 'CITR', NULL, 'open', 'capreg_cap_premium.CITR: unit to be established'),
  ('src_capreg_cap_premium', 'DCOH', NULL, 'open', 'capreg_cap_premium.DCOH: unit to be established'),
  ('src_capreg_cap_premium', 'DCOL', NULL, 'open', 'capreg_cap_premium.DCOL: unit to be established'),
  ('src_capreg_cap_premium', 'DCOW', NULL, 'open', 'capreg_cap_premium.DCOW: unit to be established'),
  ('src_capreg_cap_premium', 'DWHE', NULL, 'open', 'capreg_cap_premium.DWHE: unit to be established'),
  ('src_capreg_cap_premium', 'EAAG', NULL, 'open', 'capreg_cap_premium.EAAG: unit to be established'),
  ('src_capreg_cap_premium', 'FLOW', NULL, 'open', 'capreg_cap_premium.FLOW: unit to be established'),
  ('src_capreg_cap_premium', 'FODD', NULL, 'open', 'capreg_cap_premium.FODD: unit to be established'),
  ('src_capreg_cap_premium', 'FRUN', NULL, 'open', 'capreg_cap_premium.FRUN: unit to be established'),
  ('src_capreg_cap_premium', 'GRAS', NULL, 'open', 'capreg_cap_premium.GRAS: unit to be established'),
  ('src_capreg_cap_premium', 'HEIF', NULL, 'open', 'capreg_cap_premium.HEIF: unit to be established'),
  ('src_capreg_cap_premium', 'HEIH', NULL, 'open', 'capreg_cap_premium.HEIH: unit to be established'),
  ('src_capreg_cap_premium', 'HEIL', NULL, 'open', 'capreg_cap_premium.HEIL: unit to be established'),
  ('src_capreg_cap_premium', 'HEIR', NULL, 'open', 'capreg_cap_premium.HEIR: unit to be established'),
  ('src_capreg_cap_premium', 'HENS', NULL, 'open', 'capreg_cap_premium.HENS: unit to be established'),
  ('src_capreg_cap_premium', 'LABT', NULL, 'open', 'capreg_cap_premium.LABT: unit to be established'),
  ('src_capreg_cap_premium', 'MAIF', NULL, 'open', 'capreg_cap_premium.MAIF: unit to be established'),
  ('src_capreg_cap_premium', 'MAIZ', NULL, 'open', 'capreg_cap_premium.MAIZ: unit to be established'),
  ('src_capreg_cap_premium', 'MODU', NULL, 'open', 'capreg_cap_premium.MODU: unit to be established'),
  ('src_capreg_cap_premium', 'NURS', NULL, 'open', 'capreg_cap_premium.NURS: unit to be established'),
  ('src_capreg_cap_premium', 'OANI', NULL, 'open', 'capreg_cap_premium.OANI: unit to be established'),
  ('src_capreg_cap_premium', 'OAR1', NULL, 'open', 'capreg_cap_premium.OAR1: unit to be established'),
  ('src_capreg_cap_premium', 'OATS', NULL, 'open', 'capreg_cap_premium.OATS: unit to be established'),
  ('src_capreg_cap_premium', 'OCER', NULL, 'open', 'capreg_cap_premium.OCER: unit to be established'),
  ('src_capreg_cap_premium', 'OCRO', NULL, 'open', 'capreg_cap_premium.OCRO: unit to be established'),
  ('src_capreg_cap_premium', 'OFAR', NULL, 'open', 'capreg_cap_premium.OFAR: unit to be established'),
  ('src_capreg_cap_premium', 'OFRU', NULL, 'open', 'capreg_cap_premium.OFRU: unit to be established'),
  ('src_capreg_cap_premium', 'OILS', NULL, 'open', 'capreg_cap_premium.OILS: unit to be established'),
  ('src_capreg_cap_premium', 'OIND', NULL, 'open', 'capreg_cap_premium.OIND: unit to be established'),
  ('src_capreg_cap_premium', 'OLIV', NULL, 'open', 'capreg_cap_premium.OLIV: unit to be established'),
  ('src_capreg_cap_premium', 'OOIL', NULL, 'open', 'capreg_cap_premium.OOIL: unit to be established'),
  ('src_capreg_cap_premium', 'OVEG', NULL, 'open', 'capreg_cap_premium.OVEG: unit to be established'),
  ('src_capreg_cap_premium', 'PARI', NULL, 'open', 'capreg_cap_premium.PARI: unit to be established'),
  ('src_capreg_cap_premium', 'PERM', NULL, 'open', 'capreg_cap_premium.PERM: unit to be established'),
  ('src_capreg_cap_premium', 'PIGF', NULL, 'open', 'capreg_cap_premium.PIGF: unit to be established'),
  ('src_capreg_cap_premium', 'PKPL', NULL, 'open', 'capreg_cap_premium.PKPL: unit to be established'),
  ('src_capreg_cap_premium', 'POTA', NULL, 'open', 'capreg_cap_premium.POTA: unit to be established'),
  ('src_capreg_cap_premium', 'POUF', NULL, 'open', 'capreg_cap_premium.POUF: unit to be established'),
  ('src_capreg_cap_premium', 'PULS', NULL, 'open', 'capreg_cap_premium.PULS: unit to be established'),
  ('src_capreg_cap_premium', 'RAPE', NULL, 'open', 'capreg_cap_premium.RAPE: unit to be established'),
  ('src_capreg_cap_premium', 'ROOF', NULL, 'open', 'capreg_cap_premium.ROOF: unit to be established'),
  ('src_capreg_cap_premium', 'RUMI', NULL, 'open', 'capreg_cap_premium.RUMI: unit to be established'),
  ('src_capreg_cap_premium', 'RYEM', NULL, 'open', 'capreg_cap_premium.RYEM: unit to be established'),
  ('src_capreg_cap_premium', 'SCOW', NULL, 'open', 'capreg_cap_premium.SCOW: unit to be established'),
  ('src_capreg_cap_premium', 'SETF', NULL, 'open', 'capreg_cap_premium.SETF: unit to be established'),
  ('src_capreg_cap_premium', 'SHGF', NULL, 'open', 'capreg_cap_premium.SHGF: unit to be established'),
  ('src_capreg_cap_premium', 'SHGM', NULL, 'open', 'capreg_cap_premium.SHGM: unit to be established'),
  ('src_capreg_cap_premium', 'SOWS', NULL, 'open', 'capreg_cap_premium.SOWS: unit to be established'),
  ('src_capreg_cap_premium', 'SOYA', NULL, 'open', 'capreg_cap_premium.SOYA: unit to be established'),
  ('src_capreg_cap_premium', 'SUGB', NULL, 'open', 'capreg_cap_premium.SUGB: unit to be established'),
  ('src_capreg_cap_premium', 'SUNF', NULL, 'open', 'capreg_cap_premium.SUNF: unit to be established'),
  ('src_capreg_cap_premium', 'SWHE', NULL, 'open', 'capreg_cap_premium.SWHE: unit to be established'),
  ('src_capreg_cap_premium', 'TABO', NULL, 'open', 'capreg_cap_premium.TABO: unit to be established'),
  ('src_capreg_cap_premium', 'TAGR', NULL, 'open', 'capreg_cap_premium.TAGR: unit to be established'),
  ('src_capreg_cap_premium', 'TEXT', NULL, 'open', 'capreg_cap_premium.TEXT: unit to be established'),
  ('src_capreg_cap_premium', 'TOBA', NULL, 'open', 'capreg_cap_premium.TOBA: unit to be established'),
  ('src_capreg_cap_premium', 'TOMA', NULL, 'open', 'capreg_cap_premium.TOMA: unit to be established'),
  ('src_capreg_cap_premium', 'TWIN', NULL, 'open', 'capreg_cap_premium.TWIN: unit to be established'),
  ('src_capreg_cap_premium', 'VSET', NULL, 'open', 'capreg_cap_premium.VSET: unit to be established');

-- file: capri_data/sources/intermediate/capreg/capreg_national_prices.parquet
-- OCER, OCRO: empty where CAPRI's data have no record, as this file's other columns (the units of the UK,
-- Turkey and the Western Balkans, 4 November 2026)
CREATE TABLE src_capreg_national_prices (
    capri_country VARCHAR NOT NULL,
    AGGT DOUBLE NOT NULL,
    APPL DOUBLE NOT NULL,
    ARAB DOUBLE NOT NULL,
    BARL DOUBLE NOT NULL,
    BEFM DOUBLE NOT NULL,
    BULF DOUBLE NOT NULL,
    BULH DOUBLE NOT NULL,
    BULL DOUBLE NOT NULL,
    CACR DOUBLE NOT NULL,
    CAFF DOUBLE NOT NULL,
    CAFR DOUBLE NOT NULL,
    CAMF DOUBLE NOT NULL,
    CAMR DOUBLE NOT NULL,
    CATA DOUBLE NOT NULL,
    CERE DOUBLE NOT NULL,
    CITR DOUBLE,
    DCOH DOUBLE NOT NULL,
    DCOL DOUBLE NOT NULL,
    DCOW DOUBLE NOT NULL,
    DWHE DOUBLE,
    FLOW DOUBLE,
    FODD DOUBLE NOT NULL,
    GRAE DOUBLE,
    GRAI DOUBLE,
    GRAS DOUBLE,
    HEIF DOUBLE,
    HEIH DOUBLE,
    HEIL DOUBLE,
    HEIR DOUBLE NOT NULL,
    HENS DOUBLE NOT NULL,
    MAIF DOUBLE,
    MAIZ DOUBLE,
    NURS DOUBLE,
    OANI DOUBLE,
    OAR1 DOUBLE NOT NULL,
    OATS DOUBLE,
    OCER DOUBLE,
    OCRO DOUBLE,
    OFAR DOUBLE NOT NULL,
    OFRU DOUBLE NOT NULL,
    OILS DOUBLE,
    OIND DOUBLE,
    OLIV DOUBLE,
    OOIL DOUBLE,
    OVEG DOUBLE NOT NULL,
    PARI DOUBLE,
    PERM DOUBLE NOT NULL,
    PIGF DOUBLE NOT NULL,
    PKPL DOUBLE NOT NULL,
    POTA DOUBLE NOT NULL,
    POUF DOUBLE NOT NULL,
    PULS DOUBLE NOT NULL,
    RAPE DOUBLE,
    ROOF DOUBLE,
    RUMI DOUBLE NOT NULL,
    RYEM DOUBLE,
    SCOW DOUBLE NOT NULL,
    SHGF DOUBLE NOT NULL,
    SHGM DOUBLE,
    SOWS DOUBLE NOT NULL,
    SOYA DOUBLE,
    SUGB DOUBLE,
    SUNF DOUBLE,
    SWHE DOUBLE,
    TABO DOUBLE,
    TAGR DOUBLE,
    TEXT DOUBLE,
    TOBA DOUBLE,
    TOMA DOUBLE NOT NULL,
    TWIN DOUBLE,
    UAAR DOUBLE NOT NULL,
    PRIMARY KEY (capri_country)
);
COMMENT ON TABLE src_capreg_national_prices IS 'CAPRI''s producer price MPRI of the national row <MS>000000 per country (two-letter code) and activity, from the 2017 dumps res_17<MS>.txt, column Y, under CAPRI''s code and also the model''s where it differs (none since 4 December 2026, when the model took CAPRI''s MAIZ and TWIN; CORN = MAIZ and WINE = TWIN before) (tools/build/build_capreg_national_prices.py).';
INSERT INTO value_units VALUES
  ('src_capreg_national_prices', 'AGGT', NULL, 'open', 'capreg_national_prices.AGGT: unit to be established'),
  ('src_capreg_national_prices', 'APPL', NULL, 'open', 'capreg_national_prices.APPL: unit to be established'),
  ('src_capreg_national_prices', 'ARAB', NULL, 'open', 'capreg_national_prices.ARAB: unit to be established'),
  ('src_capreg_national_prices', 'BARL', NULL, 'open', 'capreg_national_prices.BARL: unit to be established'),
  ('src_capreg_national_prices', 'BEFM', NULL, 'open', 'capreg_national_prices.BEFM: unit to be established'),
  ('src_capreg_national_prices', 'BULF', NULL, 'open', 'capreg_national_prices.BULF: unit to be established'),
  ('src_capreg_national_prices', 'BULH', NULL, 'open', 'capreg_national_prices.BULH: unit to be established'),
  ('src_capreg_national_prices', 'BULL', NULL, 'open', 'capreg_national_prices.BULL: unit to be established'),
  ('src_capreg_national_prices', 'CACR', NULL, 'open', 'capreg_national_prices.CACR: unit to be established'),
  ('src_capreg_national_prices', 'CAFF', NULL, 'open', 'capreg_national_prices.CAFF: unit to be established'),
  ('src_capreg_national_prices', 'CAFR', NULL, 'open', 'capreg_national_prices.CAFR: unit to be established'),
  ('src_capreg_national_prices', 'CAMF', NULL, 'open', 'capreg_national_prices.CAMF: unit to be established'),
  ('src_capreg_national_prices', 'CAMR', NULL, 'open', 'capreg_national_prices.CAMR: unit to be established'),
  ('src_capreg_national_prices', 'CATA', NULL, 'open', 'capreg_national_prices.CATA: unit to be established'),
  ('src_capreg_national_prices', 'CERE', NULL, 'open', 'capreg_national_prices.CERE: unit to be established'),
  ('src_capreg_national_prices', 'CITR', NULL, 'open', 'capreg_national_prices.CITR: unit to be established'),
  ('src_capreg_national_prices', 'DCOH', NULL, 'open', 'capreg_national_prices.DCOH: unit to be established'),
  ('src_capreg_national_prices', 'DCOL', NULL, 'open', 'capreg_national_prices.DCOL: unit to be established'),
  ('src_capreg_national_prices', 'DCOW', NULL, 'open', 'capreg_national_prices.DCOW: unit to be established'),
  ('src_capreg_national_prices', 'DWHE', NULL, 'open', 'capreg_national_prices.DWHE: unit to be established'),
  ('src_capreg_national_prices', 'FLOW', NULL, 'open', 'capreg_national_prices.FLOW: unit to be established'),
  ('src_capreg_national_prices', 'FODD', NULL, 'open', 'capreg_national_prices.FODD: unit to be established'),
  ('src_capreg_national_prices', 'GRAE', NULL, 'open', 'capreg_national_prices.GRAE: unit to be established'),
  ('src_capreg_national_prices', 'GRAI', NULL, 'open', 'capreg_national_prices.GRAI: unit to be established'),
  ('src_capreg_national_prices', 'GRAS', NULL, 'open', 'capreg_national_prices.GRAS: unit to be established'),
  ('src_capreg_national_prices', 'HEIF', NULL, 'open', 'capreg_national_prices.HEIF: unit to be established'),
  ('src_capreg_national_prices', 'HEIH', NULL, 'open', 'capreg_national_prices.HEIH: unit to be established'),
  ('src_capreg_national_prices', 'HEIL', NULL, 'open', 'capreg_national_prices.HEIL: unit to be established'),
  ('src_capreg_national_prices', 'HEIR', NULL, 'open', 'capreg_national_prices.HEIR: unit to be established'),
  ('src_capreg_national_prices', 'HENS', NULL, 'open', 'capreg_national_prices.HENS: unit to be established'),
  ('src_capreg_national_prices', 'MAIF', NULL, 'open', 'capreg_national_prices.MAIF: unit to be established'),
  ('src_capreg_national_prices', 'MAIZ', NULL, 'open', 'capreg_national_prices.MAIZ: unit to be established'),
  ('src_capreg_national_prices', 'NURS', NULL, 'open', 'capreg_national_prices.NURS: unit to be established'),
  ('src_capreg_national_prices', 'OANI', NULL, 'open', 'capreg_national_prices.OANI: unit to be established'),
  ('src_capreg_national_prices', 'OAR1', NULL, 'open', 'capreg_national_prices.OAR1: unit to be established'),
  ('src_capreg_national_prices', 'OATS', NULL, 'open', 'capreg_national_prices.OATS: unit to be established'),
  ('src_capreg_national_prices', 'OCER', NULL, 'open', 'capreg_national_prices.OCER: unit to be established'),
  ('src_capreg_national_prices', 'OCRO', NULL, 'open', 'capreg_national_prices.OCRO: unit to be established'),
  ('src_capreg_national_prices', 'OFAR', NULL, 'open', 'capreg_national_prices.OFAR: unit to be established'),
  ('src_capreg_national_prices', 'OFRU', NULL, 'open', 'capreg_national_prices.OFRU: unit to be established'),
  ('src_capreg_national_prices', 'OILS', NULL, 'open', 'capreg_national_prices.OILS: unit to be established'),
  ('src_capreg_national_prices', 'OIND', NULL, 'open', 'capreg_national_prices.OIND: unit to be established'),
  ('src_capreg_national_prices', 'OLIV', NULL, 'open', 'capreg_national_prices.OLIV: unit to be established'),
  ('src_capreg_national_prices', 'OOIL', NULL, 'open', 'capreg_national_prices.OOIL: unit to be established'),
  ('src_capreg_national_prices', 'OVEG', NULL, 'open', 'capreg_national_prices.OVEG: unit to be established'),
  ('src_capreg_national_prices', 'PARI', NULL, 'open', 'capreg_national_prices.PARI: unit to be established'),
  ('src_capreg_national_prices', 'PERM', NULL, 'open', 'capreg_national_prices.PERM: unit to be established'),
  ('src_capreg_national_prices', 'PIGF', NULL, 'open', 'capreg_national_prices.PIGF: unit to be established'),
  ('src_capreg_national_prices', 'PKPL', NULL, 'open', 'capreg_national_prices.PKPL: unit to be established'),
  ('src_capreg_national_prices', 'POTA', NULL, 'open', 'capreg_national_prices.POTA: unit to be established'),
  ('src_capreg_national_prices', 'POUF', NULL, 'open', 'capreg_national_prices.POUF: unit to be established'),
  ('src_capreg_national_prices', 'PULS', NULL, 'open', 'capreg_national_prices.PULS: unit to be established'),
  ('src_capreg_national_prices', 'RAPE', NULL, 'open', 'capreg_national_prices.RAPE: unit to be established'),
  ('src_capreg_national_prices', 'ROOF', NULL, 'open', 'capreg_national_prices.ROOF: unit to be established'),
  ('src_capreg_national_prices', 'RUMI', NULL, 'open', 'capreg_national_prices.RUMI: unit to be established'),
  ('src_capreg_national_prices', 'RYEM', NULL, 'open', 'capreg_national_prices.RYEM: unit to be established'),
  ('src_capreg_national_prices', 'SCOW', NULL, 'open', 'capreg_national_prices.SCOW: unit to be established'),
  ('src_capreg_national_prices', 'SHGF', NULL, 'open', 'capreg_national_prices.SHGF: unit to be established'),
  ('src_capreg_national_prices', 'SHGM', NULL, 'open', 'capreg_national_prices.SHGM: unit to be established'),
  ('src_capreg_national_prices', 'SOWS', NULL, 'open', 'capreg_national_prices.SOWS: unit to be established'),
  ('src_capreg_national_prices', 'SOYA', NULL, 'open', 'capreg_national_prices.SOYA: unit to be established'),
  ('src_capreg_national_prices', 'SUGB', NULL, 'open', 'capreg_national_prices.SUGB: unit to be established'),
  ('src_capreg_national_prices', 'SUNF', NULL, 'open', 'capreg_national_prices.SUNF: unit to be established'),
  ('src_capreg_national_prices', 'SWHE', NULL, 'open', 'capreg_national_prices.SWHE: unit to be established'),
  ('src_capreg_national_prices', 'TABO', NULL, 'open', 'capreg_national_prices.TABO: unit to be established'),
  ('src_capreg_national_prices', 'TAGR', NULL, 'open', 'capreg_national_prices.TAGR: unit to be established'),
  ('src_capreg_national_prices', 'TEXT', NULL, 'open', 'capreg_national_prices.TEXT: unit to be established'),
  ('src_capreg_national_prices', 'TOBA', NULL, 'open', 'capreg_national_prices.TOBA: unit to be established'),
  ('src_capreg_national_prices', 'TOMA', NULL, 'open', 'capreg_national_prices.TOMA: unit to be established'),
  ('src_capreg_national_prices', 'TWIN', NULL, 'open', 'capreg_national_prices.TWIN: unit to be established'),
  ('src_capreg_national_prices', 'UAAR', NULL, 'open', 'capreg_national_prices.UAAR: unit to be established');

-- file: capri_data/sources/intermediate/capreg/capreg_producer_prices.parquet
-- OCER, OCRO, POTA, PULS, SHGF: empty where CAPRI's data have no record, as this file's other columns (the units of the UK,
-- Turkey and the Western Balkans, 4 November 2026)
CREATE TABLE src_capreg_producer_prices (
    model_region VARCHAR NOT NULL,
    AGGT DOUBLE NOT NULL,
    APPL DOUBLE NOT NULL,
    ARAB DOUBLE NOT NULL,
    BARL DOUBLE NOT NULL,
    BEFM DOUBLE NOT NULL,
    BULF DOUBLE,
    BULH DOUBLE,
    BULL DOUBLE,
    CACR DOUBLE NOT NULL,
    CAFF DOUBLE NOT NULL,
    CAFR DOUBLE NOT NULL,
    CAMF DOUBLE,
    CAMR DOUBLE NOT NULL,
    CATA DOUBLE NOT NULL,
    CERE DOUBLE NOT NULL,
    CITR DOUBLE,
    DCOH DOUBLE NOT NULL,
    DCOL DOUBLE NOT NULL,
    DCOW DOUBLE NOT NULL,
    DWHE DOUBLE,
    FLOW DOUBLE,
    FODD DOUBLE NOT NULL,
    GRAE DOUBLE,
    GRAI DOUBLE,
    GRAS DOUBLE,
    HEIF DOUBLE,
    HEIH DOUBLE,
    HEIL DOUBLE,
    HEIR DOUBLE NOT NULL,
    HENS DOUBLE,
    MAIF DOUBLE,
    MAIZ DOUBLE,
    NURS DOUBLE,
    OANI DOUBLE,
    OAR1 DOUBLE NOT NULL,
    OATS DOUBLE,
    OCER DOUBLE,
    OCRO DOUBLE,
    OFAR DOUBLE NOT NULL,
    OFRU DOUBLE NOT NULL,
    OILS DOUBLE,
    OIND DOUBLE,
    OLIV DOUBLE,
    OOIL DOUBLE,
    OVEG DOUBLE NOT NULL,
    PARI DOUBLE,
    PERM DOUBLE NOT NULL,
    PIGF DOUBLE NOT NULL,
    PKPL DOUBLE NOT NULL,
    POTA DOUBLE,
    POUF DOUBLE,
    PULS DOUBLE,
    RAPE DOUBLE,
    ROOF DOUBLE,
    RUMI DOUBLE NOT NULL,
    RYEM DOUBLE,
    SCOW DOUBLE NOT NULL,
    SHGF DOUBLE,
    SHGM DOUBLE,
    SOWS DOUBLE,
    SOYA DOUBLE,
    SUGB DOUBLE,
    SUNF DOUBLE,
    SWHE DOUBLE,
    TABO DOUBLE,
    TAGR DOUBLE,
    TEXT DOUBLE,
    TOBA DOUBLE,
    TOMA DOUBLE NOT NULL,
    TWIN DOUBLE,
    UAAR DOUBLE NOT NULL,
    PRIMARY KEY (model_region)
);
COMMENT ON TABLE src_capreg_producer_prices IS 'Producer prices (EUR/t) per regional unit and activity: CAPRI''s MPRI extract (capreg_producer_prices_extract.parquet) with the model-coded crop columns written for all regions and the animal columns DCOW, BULL, PIGF, OANI (MPRI) from CAPRI''s 2017 dumps (tools/build/build_crop_economics_2017.py).';
INSERT INTO value_units VALUES
  ('src_capreg_producer_prices', 'AGGT', NULL, 'open', 'capreg_producer_prices.AGGT: unit to be established'),
  ('src_capreg_producer_prices', 'APPL', NULL, 'open', 'capreg_producer_prices.APPL: unit to be established'),
  ('src_capreg_producer_prices', 'ARAB', NULL, 'open', 'capreg_producer_prices.ARAB: unit to be established'),
  ('src_capreg_producer_prices', 'BARL', NULL, 'open', 'capreg_producer_prices.BARL: unit to be established'),
  ('src_capreg_producer_prices', 'BEFM', NULL, 'open', 'capreg_producer_prices.BEFM: unit to be established'),
  ('src_capreg_producer_prices', 'BULF', NULL, 'open', 'capreg_producer_prices.BULF: unit to be established'),
  ('src_capreg_producer_prices', 'BULH', NULL, 'open', 'capreg_producer_prices.BULH: unit to be established'),
  ('src_capreg_producer_prices', 'BULL', NULL, 'open', 'capreg_producer_prices.BULL: unit to be established'),
  ('src_capreg_producer_prices', 'CACR', NULL, 'open', 'capreg_producer_prices.CACR: unit to be established'),
  ('src_capreg_producer_prices', 'CAFF', NULL, 'open', 'capreg_producer_prices.CAFF: unit to be established'),
  ('src_capreg_producer_prices', 'CAFR', NULL, 'open', 'capreg_producer_prices.CAFR: unit to be established'),
  ('src_capreg_producer_prices', 'CAMF', NULL, 'open', 'capreg_producer_prices.CAMF: unit to be established'),
  ('src_capreg_producer_prices', 'CAMR', NULL, 'open', 'capreg_producer_prices.CAMR: unit to be established'),
  ('src_capreg_producer_prices', 'CATA', NULL, 'open', 'capreg_producer_prices.CATA: unit to be established'),
  ('src_capreg_producer_prices', 'CERE', NULL, 'open', 'capreg_producer_prices.CERE: unit to be established'),
  ('src_capreg_producer_prices', 'CITR', NULL, 'open', 'capreg_producer_prices.CITR: unit to be established'),
  ('src_capreg_producer_prices', 'DCOH', NULL, 'open', 'capreg_producer_prices.DCOH: unit to be established'),
  ('src_capreg_producer_prices', 'DCOL', NULL, 'open', 'capreg_producer_prices.DCOL: unit to be established'),
  ('src_capreg_producer_prices', 'DCOW', NULL, 'open', 'capreg_producer_prices.DCOW: unit to be established'),
  ('src_capreg_producer_prices', 'DWHE', NULL, 'open', 'capreg_producer_prices.DWHE: unit to be established'),
  ('src_capreg_producer_prices', 'FLOW', NULL, 'open', 'capreg_producer_prices.FLOW: unit to be established'),
  ('src_capreg_producer_prices', 'FODD', NULL, 'open', 'capreg_producer_prices.FODD: unit to be established'),
  ('src_capreg_producer_prices', 'GRAE', NULL, 'open', 'capreg_producer_prices.GRAE: unit to be established'),
  ('src_capreg_producer_prices', 'GRAI', NULL, 'open', 'capreg_producer_prices.GRAI: unit to be established'),
  ('src_capreg_producer_prices', 'GRAS', NULL, 'open', 'capreg_producer_prices.GRAS: unit to be established'),
  ('src_capreg_producer_prices', 'HEIF', NULL, 'open', 'capreg_producer_prices.HEIF: unit to be established'),
  ('src_capreg_producer_prices', 'HEIH', NULL, 'open', 'capreg_producer_prices.HEIH: unit to be established'),
  ('src_capreg_producer_prices', 'HEIL', NULL, 'open', 'capreg_producer_prices.HEIL: unit to be established'),
  ('src_capreg_producer_prices', 'HEIR', NULL, 'open', 'capreg_producer_prices.HEIR: unit to be established'),
  ('src_capreg_producer_prices', 'HENS', NULL, 'open', 'capreg_producer_prices.HENS: unit to be established'),
  ('src_capreg_producer_prices', 'MAIF', NULL, 'open', 'capreg_producer_prices.MAIF: unit to be established'),
  ('src_capreg_producer_prices', 'MAIZ', NULL, 'open', 'capreg_producer_prices.MAIZ: unit to be established'),
  ('src_capreg_producer_prices', 'NURS', NULL, 'open', 'capreg_producer_prices.NURS: unit to be established'),
  ('src_capreg_producer_prices', 'OANI', NULL, 'open', 'capreg_producer_prices.OANI: unit to be established'),
  ('src_capreg_producer_prices', 'OAR1', NULL, 'open', 'capreg_producer_prices.OAR1: unit to be established'),
  ('src_capreg_producer_prices', 'OATS', NULL, 'open', 'capreg_producer_prices.OATS: unit to be established'),
  ('src_capreg_producer_prices', 'OCER', NULL, 'open', 'capreg_producer_prices.OCER: unit to be established'),
  ('src_capreg_producer_prices', 'OCRO', NULL, 'open', 'capreg_producer_prices.OCRO: unit to be established'),
  ('src_capreg_producer_prices', 'OFAR', NULL, 'open', 'capreg_producer_prices.OFAR: unit to be established'),
  ('src_capreg_producer_prices', 'OFRU', NULL, 'open', 'capreg_producer_prices.OFRU: unit to be established'),
  ('src_capreg_producer_prices', 'OILS', NULL, 'open', 'capreg_producer_prices.OILS: unit to be established'),
  ('src_capreg_producer_prices', 'OIND', NULL, 'open', 'capreg_producer_prices.OIND: unit to be established'),
  ('src_capreg_producer_prices', 'OLIV', NULL, 'open', 'capreg_producer_prices.OLIV: unit to be established'),
  ('src_capreg_producer_prices', 'OOIL', NULL, 'open', 'capreg_producer_prices.OOIL: unit to be established'),
  ('src_capreg_producer_prices', 'OVEG', NULL, 'open', 'capreg_producer_prices.OVEG: unit to be established'),
  ('src_capreg_producer_prices', 'PARI', NULL, 'open', 'capreg_producer_prices.PARI: unit to be established'),
  ('src_capreg_producer_prices', 'PERM', NULL, 'open', 'capreg_producer_prices.PERM: unit to be established'),
  ('src_capreg_producer_prices', 'PIGF', NULL, 'open', 'capreg_producer_prices.PIGF: unit to be established'),
  ('src_capreg_producer_prices', 'PKPL', NULL, 'open', 'capreg_producer_prices.PKPL: unit to be established'),
  ('src_capreg_producer_prices', 'POTA', NULL, 'open', 'capreg_producer_prices.POTA: unit to be established'),
  ('src_capreg_producer_prices', 'POUF', NULL, 'open', 'capreg_producer_prices.POUF: unit to be established'),
  ('src_capreg_producer_prices', 'PULS', NULL, 'open', 'capreg_producer_prices.PULS: unit to be established'),
  ('src_capreg_producer_prices', 'RAPE', NULL, 'open', 'capreg_producer_prices.RAPE: unit to be established'),
  ('src_capreg_producer_prices', 'ROOF', NULL, 'open', 'capreg_producer_prices.ROOF: unit to be established'),
  ('src_capreg_producer_prices', 'RUMI', NULL, 'open', 'capreg_producer_prices.RUMI: unit to be established'),
  ('src_capreg_producer_prices', 'RYEM', NULL, 'open', 'capreg_producer_prices.RYEM: unit to be established'),
  ('src_capreg_producer_prices', 'SCOW', NULL, 'open', 'capreg_producer_prices.SCOW: unit to be established'),
  ('src_capreg_producer_prices', 'SHGF', NULL, 'open', 'capreg_producer_prices.SHGF: unit to be established'),
  ('src_capreg_producer_prices', 'SHGM', NULL, 'open', 'capreg_producer_prices.SHGM: unit to be established'),
  ('src_capreg_producer_prices', 'SOWS', NULL, 'open', 'capreg_producer_prices.SOWS: unit to be established'),
  ('src_capreg_producer_prices', 'SOYA', NULL, 'open', 'capreg_producer_prices.SOYA: unit to be established'),
  ('src_capreg_producer_prices', 'SUGB', NULL, 'open', 'capreg_producer_prices.SUGB: unit to be established'),
  ('src_capreg_producer_prices', 'SUNF', NULL, 'open', 'capreg_producer_prices.SUNF: unit to be established'),
  ('src_capreg_producer_prices', 'SWHE', NULL, 'open', 'capreg_producer_prices.SWHE: unit to be established'),
  ('src_capreg_producer_prices', 'TABO', NULL, 'open', 'capreg_producer_prices.TABO: unit to be established'),
  ('src_capreg_producer_prices', 'TAGR', NULL, 'open', 'capreg_producer_prices.TAGR: unit to be established'),
  ('src_capreg_producer_prices', 'TEXT', NULL, 'open', 'capreg_producer_prices.TEXT: unit to be established'),
  ('src_capreg_producer_prices', 'TOBA', NULL, 'open', 'capreg_producer_prices.TOBA: unit to be established'),
  ('src_capreg_producer_prices', 'TOMA', NULL, 'open', 'capreg_producer_prices.TOMA: unit to be established'),
  ('src_capreg_producer_prices', 'TWIN', NULL, 'open', 'capreg_producer_prices.TWIN: unit to be established'),
  ('src_capreg_producer_prices', 'UAAR', NULL, 'open', 'capreg_producer_prices.UAAR: unit to be established');

-- file: capri_data/sources/intermediate/capreg/capreg_producer_prices_extract.parquet
-- OCER, PULS, SHGF: empty where CAPRI's data have no record, as this file's other columns (the units of the UK,
-- Turkey and the Western Balkans, 4 November 2026)
CREATE TABLE src_capreg_producer_prices_extract (
    model_region VARCHAR NOT NULL,
    AGGT DOUBLE NOT NULL,
    APPL DOUBLE NOT NULL,
    ARAB DOUBLE NOT NULL,
    BARL DOUBLE NOT NULL,
    BEFM DOUBLE NOT NULL,
    BULF DOUBLE,
    BULH DOUBLE,
    BULL DOUBLE,
    CACR DOUBLE NOT NULL,
    CAFF DOUBLE NOT NULL,
    CAFR DOUBLE NOT NULL,
    CAMF DOUBLE,
    CAMR DOUBLE NOT NULL,
    CATA DOUBLE NOT NULL,
    CERE DOUBLE NOT NULL,
    CITR DOUBLE,
    DCOH DOUBLE NOT NULL,
    DCOL DOUBLE NOT NULL,
    DCOW DOUBLE NOT NULL,
    DWHE DOUBLE,
    FLOW DOUBLE,
    FODD DOUBLE NOT NULL,
    GRAE DOUBLE,
    GRAI DOUBLE,
    GRAS DOUBLE,
    HEIF DOUBLE,
    HEIH DOUBLE,
    HEIL DOUBLE,
    HEIR DOUBLE NOT NULL,
    HENS DOUBLE,
    MAIF DOUBLE,
    MAIZ DOUBLE,
    NURS DOUBLE,
    OANI DOUBLE,
    OAR1 DOUBLE NOT NULL,
    OATS DOUBLE,
    OCER DOUBLE,
    OCRO DOUBLE,
    OFAR DOUBLE NOT NULL,
    OFRU DOUBLE NOT NULL,
    OILS DOUBLE,
    OIND DOUBLE,
    OLIV DOUBLE,
    OOIL DOUBLE,
    OVEG DOUBLE NOT NULL,
    PARI DOUBLE,
    PERM DOUBLE NOT NULL,
    PIGF DOUBLE NOT NULL,
    PKPL DOUBLE NOT NULL,
    POTA DOUBLE,
    POUF DOUBLE,
    PULS DOUBLE,
    RAPE DOUBLE,
    ROOF DOUBLE,
    RUMI DOUBLE NOT NULL,
    RYEM DOUBLE,
    SCOW DOUBLE NOT NULL,
    SHGF DOUBLE,
    SHGM DOUBLE,
    SOWS DOUBLE,
    SOYA DOUBLE,
    SUGB DOUBLE,
    SUNF DOUBLE,
    SWHE DOUBLE,
    TABO DOUBLE,
    TAGR DOUBLE,
    TEXT DOUBLE,
    TOBA DOUBLE,
    TOMA DOUBLE NOT NULL,
    TWIN DOUBLE,
    UAAR DOUBLE NOT NULL,
    PRIMARY KEY (model_region)
);
COMMENT ON TABLE src_capreg_producer_prices_extract IS 'CAPRI''s regional producer price MPRI (EUR/t per the builder) per regional unit (rows) and activity (columns), from the CAPREG DATA2_<CC>.txt dumps; MAIZ under CAPRI''s code since 4 December 2026, renamed CORN before (tools/build/extract_all_from_data2.py).';
INSERT INTO value_units VALUES
  ('src_capreg_producer_prices_extract', 'AGGT', NULL, 'open', 'capreg_producer_prices_extract.AGGT: unit to be established'),
  ('src_capreg_producer_prices_extract', 'APPL', NULL, 'open', 'capreg_producer_prices_extract.APPL: unit to be established'),
  ('src_capreg_producer_prices_extract', 'ARAB', NULL, 'open', 'capreg_producer_prices_extract.ARAB: unit to be established'),
  ('src_capreg_producer_prices_extract', 'BARL', NULL, 'open', 'capreg_producer_prices_extract.BARL: unit to be established'),
  ('src_capreg_producer_prices_extract', 'BEFM', NULL, 'open', 'capreg_producer_prices_extract.BEFM: unit to be established'),
  ('src_capreg_producer_prices_extract', 'BULF', NULL, 'open', 'capreg_producer_prices_extract.BULF: unit to be established'),
  ('src_capreg_producer_prices_extract', 'BULH', NULL, 'open', 'capreg_producer_prices_extract.BULH: unit to be established'),
  ('src_capreg_producer_prices_extract', 'BULL', NULL, 'open', 'capreg_producer_prices_extract.BULL: unit to be established'),
  ('src_capreg_producer_prices_extract', 'CACR', NULL, 'open', 'capreg_producer_prices_extract.CACR: unit to be established'),
  ('src_capreg_producer_prices_extract', 'CAFF', NULL, 'open', 'capreg_producer_prices_extract.CAFF: unit to be established'),
  ('src_capreg_producer_prices_extract', 'CAFR', NULL, 'open', 'capreg_producer_prices_extract.CAFR: unit to be established'),
  ('src_capreg_producer_prices_extract', 'CAMF', NULL, 'open', 'capreg_producer_prices_extract.CAMF: unit to be established'),
  ('src_capreg_producer_prices_extract', 'CAMR', NULL, 'open', 'capreg_producer_prices_extract.CAMR: unit to be established'),
  ('src_capreg_producer_prices_extract', 'CATA', NULL, 'open', 'capreg_producer_prices_extract.CATA: unit to be established'),
  ('src_capreg_producer_prices_extract', 'CERE', NULL, 'open', 'capreg_producer_prices_extract.CERE: unit to be established'),
  ('src_capreg_producer_prices_extract', 'CITR', NULL, 'open', 'capreg_producer_prices_extract.CITR: unit to be established'),
  ('src_capreg_producer_prices_extract', 'DCOH', NULL, 'open', 'capreg_producer_prices_extract.DCOH: unit to be established'),
  ('src_capreg_producer_prices_extract', 'DCOL', NULL, 'open', 'capreg_producer_prices_extract.DCOL: unit to be established'),
  ('src_capreg_producer_prices_extract', 'DCOW', NULL, 'open', 'capreg_producer_prices_extract.DCOW: unit to be established'),
  ('src_capreg_producer_prices_extract', 'DWHE', NULL, 'open', 'capreg_producer_prices_extract.DWHE: unit to be established'),
  ('src_capreg_producer_prices_extract', 'FLOW', NULL, 'open', 'capreg_producer_prices_extract.FLOW: unit to be established'),
  ('src_capreg_producer_prices_extract', 'FODD', NULL, 'open', 'capreg_producer_prices_extract.FODD: unit to be established'),
  ('src_capreg_producer_prices_extract', 'GRAE', NULL, 'open', 'capreg_producer_prices_extract.GRAE: unit to be established'),
  ('src_capreg_producer_prices_extract', 'GRAI', NULL, 'open', 'capreg_producer_prices_extract.GRAI: unit to be established'),
  ('src_capreg_producer_prices_extract', 'GRAS', NULL, 'open', 'capreg_producer_prices_extract.GRAS: unit to be established'),
  ('src_capreg_producer_prices_extract', 'HEIF', NULL, 'open', 'capreg_producer_prices_extract.HEIF: unit to be established'),
  ('src_capreg_producer_prices_extract', 'HEIH', NULL, 'open', 'capreg_producer_prices_extract.HEIH: unit to be established'),
  ('src_capreg_producer_prices_extract', 'HEIL', NULL, 'open', 'capreg_producer_prices_extract.HEIL: unit to be established'),
  ('src_capreg_producer_prices_extract', 'HEIR', NULL, 'open', 'capreg_producer_prices_extract.HEIR: unit to be established'),
  ('src_capreg_producer_prices_extract', 'HENS', NULL, 'open', 'capreg_producer_prices_extract.HENS: unit to be established'),
  ('src_capreg_producer_prices_extract', 'MAIF', NULL, 'open', 'capreg_producer_prices_extract.MAIF: unit to be established'),
  ('src_capreg_producer_prices_extract', 'MAIZ', NULL, 'open', 'capreg_producer_prices_extract.MAIZ: unit to be established'),
  ('src_capreg_producer_prices_extract', 'NURS', NULL, 'open', 'capreg_producer_prices_extract.NURS: unit to be established'),
  ('src_capreg_producer_prices_extract', 'OANI', NULL, 'open', 'capreg_producer_prices_extract.OANI: unit to be established'),
  ('src_capreg_producer_prices_extract', 'OAR1', NULL, 'open', 'capreg_producer_prices_extract.OAR1: unit to be established'),
  ('src_capreg_producer_prices_extract', 'OATS', NULL, 'open', 'capreg_producer_prices_extract.OATS: unit to be established'),
  ('src_capreg_producer_prices_extract', 'OCER', NULL, 'open', 'capreg_producer_prices_extract.OCER: unit to be established'),
  ('src_capreg_producer_prices_extract', 'OCRO', NULL, 'open', 'capreg_producer_prices_extract.OCRO: unit to be established'),
  ('src_capreg_producer_prices_extract', 'OFAR', NULL, 'open', 'capreg_producer_prices_extract.OFAR: unit to be established'),
  ('src_capreg_producer_prices_extract', 'OFRU', NULL, 'open', 'capreg_producer_prices_extract.OFRU: unit to be established'),
  ('src_capreg_producer_prices_extract', 'OILS', NULL, 'open', 'capreg_producer_prices_extract.OILS: unit to be established'),
  ('src_capreg_producer_prices_extract', 'OIND', NULL, 'open', 'capreg_producer_prices_extract.OIND: unit to be established'),
  ('src_capreg_producer_prices_extract', 'OLIV', NULL, 'open', 'capreg_producer_prices_extract.OLIV: unit to be established'),
  ('src_capreg_producer_prices_extract', 'OOIL', NULL, 'open', 'capreg_producer_prices_extract.OOIL: unit to be established'),
  ('src_capreg_producer_prices_extract', 'OVEG', NULL, 'open', 'capreg_producer_prices_extract.OVEG: unit to be established'),
  ('src_capreg_producer_prices_extract', 'PARI', NULL, 'open', 'capreg_producer_prices_extract.PARI: unit to be established'),
  ('src_capreg_producer_prices_extract', 'PERM', NULL, 'open', 'capreg_producer_prices_extract.PERM: unit to be established'),
  ('src_capreg_producer_prices_extract', 'PIGF', NULL, 'open', 'capreg_producer_prices_extract.PIGF: unit to be established'),
  ('src_capreg_producer_prices_extract', 'PKPL', NULL, 'open', 'capreg_producer_prices_extract.PKPL: unit to be established'),
  ('src_capreg_producer_prices_extract', 'POTA', NULL, 'open', 'capreg_producer_prices_extract.POTA: unit to be established'),
  ('src_capreg_producer_prices_extract', 'POUF', NULL, 'open', 'capreg_producer_prices_extract.POUF: unit to be established'),
  ('src_capreg_producer_prices_extract', 'PULS', NULL, 'open', 'capreg_producer_prices_extract.PULS: unit to be established'),
  ('src_capreg_producer_prices_extract', 'RAPE', NULL, 'open', 'capreg_producer_prices_extract.RAPE: unit to be established'),
  ('src_capreg_producer_prices_extract', 'ROOF', NULL, 'open', 'capreg_producer_prices_extract.ROOF: unit to be established'),
  ('src_capreg_producer_prices_extract', 'RUMI', NULL, 'open', 'capreg_producer_prices_extract.RUMI: unit to be established'),
  ('src_capreg_producer_prices_extract', 'RYEM', NULL, 'open', 'capreg_producer_prices_extract.RYEM: unit to be established'),
  ('src_capreg_producer_prices_extract', 'SCOW', NULL, 'open', 'capreg_producer_prices_extract.SCOW: unit to be established'),
  ('src_capreg_producer_prices_extract', 'SHGF', NULL, 'open', 'capreg_producer_prices_extract.SHGF: unit to be established'),
  ('src_capreg_producer_prices_extract', 'SHGM', NULL, 'open', 'capreg_producer_prices_extract.SHGM: unit to be established'),
  ('src_capreg_producer_prices_extract', 'SOWS', NULL, 'open', 'capreg_producer_prices_extract.SOWS: unit to be established'),
  ('src_capreg_producer_prices_extract', 'SOYA', NULL, 'open', 'capreg_producer_prices_extract.SOYA: unit to be established'),
  ('src_capreg_producer_prices_extract', 'SUGB', NULL, 'open', 'capreg_producer_prices_extract.SUGB: unit to be established'),
  ('src_capreg_producer_prices_extract', 'SUNF', NULL, 'open', 'capreg_producer_prices_extract.SUNF: unit to be established'),
  ('src_capreg_producer_prices_extract', 'SWHE', NULL, 'open', 'capreg_producer_prices_extract.SWHE: unit to be established'),
  ('src_capreg_producer_prices_extract', 'TABO', NULL, 'open', 'capreg_producer_prices_extract.TABO: unit to be established'),
  ('src_capreg_producer_prices_extract', 'TAGR', NULL, 'open', 'capreg_producer_prices_extract.TAGR: unit to be established'),
  ('src_capreg_producer_prices_extract', 'TEXT', NULL, 'open', 'capreg_producer_prices_extract.TEXT: unit to be established'),
  ('src_capreg_producer_prices_extract', 'TOBA', NULL, 'open', 'capreg_producer_prices_extract.TOBA: unit to be established'),
  ('src_capreg_producer_prices_extract', 'TOMA', NULL, 'open', 'capreg_producer_prices_extract.TOMA: unit to be established'),
  ('src_capreg_producer_prices_extract', 'TWIN', NULL, 'open', 'capreg_producer_prices_extract.TWIN: unit to be established'),
  ('src_capreg_producer_prices_extract', 'UAAR', NULL, 'open', 'capreg_producer_prices_extract.UAAR: unit to be established');

-- file: capri_data/sources/raw/capri/capreg/pmp_quad_landtypes_2017.parquet
CREATE TABLE src_pmp_quad_landtypes_2017 (
    region VARCHAR NOT NULL,
    landtype1 VARCHAR NOT NULL,
    landtype2 VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, landtype1, landtype2)
);
COMMENT ON TABLE src_pmp_quad_landtypes_2017 IS 'CAPRI''s 2017 quadratic land-supply terms p_pmpQuadLandTypes(region, landtype1, landtype2), read by tools/build/build_pmp_recipe.py for its 2017 land-nest adjustment; no builder, the file it was taken from is not documented.';
INSERT INTO value_units VALUES
  ('src_pmp_quad_landtypes_2017', 'value', NULL, 'open', 'pmp_quad_landtypes_2017.value: unit to be established');

-- file: capri_data/sources/intermediate/capreg/pmp_quad_pact.parquet
CREATE TABLE src_pmp_quad_pact (
    model_region VARCHAR NOT NULL,
    group1 VARCHAR NOT NULL,
    group2 VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (model_region, group1, group2)
);
COMMENT ON TABLE src_pmp_quad_pact IS 'CAPRI''s 2017 crop-group PMP terms p_pmpQuadPact(region, group1, group2) per regional unit, from the quadPact_<CC>.txt dumps of pmppar_17*.gdx (tools/build/ingest_pmp_terms.py).';
INSERT INTO value_units VALUES
  ('src_pmp_quad_pact', 'value', NULL, 'open', 'pmp_quad_pact.value: unit to be established');

-- file: capri_data/sources/intermediate/capreg/pmp_quad_techn.parquet
CREATE TABLE src_pmp_quad_techn (
    model_region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (model_region, activity)
);
COMMENT ON TABLE src_pmp_quad_techn IS 'CAPRI''s 2017 own-activity PMP diagonal p_pmpQuadTechn(region, activity, T1, T1) (T.T for animals) per regional unit and activity, from the quadTechn_<CC>.txt dumps of pmppar_17*.gdx; MAIZ under CAPRI''s code since 4 December 2026, renamed CORN before (tools/build/ingest_pmp_terms.py).';
INSERT INTO value_units VALUES
  ('src_pmp_quad_techn', 'value', NULL, 'open', 'pmp_quad_techn.value: unit to be established');

-- file: capri_data/sources/raw/capri/capri_baseline/capri_market_prices_1730.parquet
CREATE TABLE src_capri_market_prices_1730 (
    region VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    point VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, "item", product, point)
);
COMMENT ON TABLE src_capri_market_prices_1730 IS 'CAPRI''s market prices PPRI and CPRI per region and product at the base point BAS (2017) and the 2030 calibration point CAL; no builder: per capri_data/DATA_DICTIONARY.md a gdxdump of results/baseline/data_market_1730defaulta.';
INSERT INTO value_units VALUES
  ('src_capri_market_prices_1730', 'value', NULL, 'open', 'capri_market_prices_1730.value: unit to be established');

-- file: capri_data/sources/raw/capri/capri_baseline/capri_uvag_store_1730.parquet
CREATE TABLE src_capri_uvag_store_1730 (
    region VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    uvag_2030 DOUBLE NOT NULL,
    PRIMARY KEY (region, product)
);
COMMENT ON TABLE src_capri_uvag_store_1730 IS 'CAPRI''s calibrated 2030 unit values p_uvagStore per region and product (uvag_2030); no builder: per capri_data/DATA_DICTIONARY.md a gdxdump of results/baseline/data_uvag1730defaulta.';
INSERT INTO value_units VALUES
  ('src_capri_uvag_store_1730', 'uvag_2030', NULL, 'open', 'capri_uvag_store_1730.uvag_2030: unit to be established');

-- file: capri_data/sources/raw/capri/dat/scen/ghgtech/AD_basedata_p_B0.parquet
CREATE TABLE src_ad_basedata_p_b0 (
    dim1 VARCHAR NOT NULL,
    dim2 VARCHAR NOT NULL,
    "level" DOUBLE NOT NULL,
    marginal DOUBLE NOT NULL,
    PRIMARY KEY (dim1, dim2)
);
COMMENT ON TABLE src_ad_basedata_p_b0 IS 'CAPRI''s p_B0 (m3 CH4 per kg VS, per docs/dev/AD_SPEC.md) per region (EU000000) and animal group, level and marginal, from dat/scen/ghgtech/AD_basedata.gdx (loaded at envind/ad_data_and_cali.gms l. 239); no builder; read by tools/build/build_ad_option.py.';
INSERT INTO value_units VALUES
  ('src_ad_basedata_p_b0', 'level', NULL, 'open', 'AD_basedata_p_B0.level: unit to be established'),
  ('src_ad_basedata_p_b0', 'marginal', NULL, 'open', 'AD_basedata_p_B0.marginal: unit to be established');

-- file: capri_data/sources/raw/capri/dat/scen/ghgtech/AD_basedata_p_Heads.parquet
CREATE TABLE src_ad_basedata_p_heads (
    dim1 VARCHAR NOT NULL,
    dim2 VARCHAR NOT NULL,
    dim3 VARCHAR NOT NULL,
    "level" DOUBLE NOT NULL,
    marginal DOUBLE NOT NULL,
    PRIMARY KEY (dim1, dim2, dim3)
);
COMMENT ON TABLE src_ad_basedata_p_heads IS 'CAPRI''s p_Heads, heads per region, AD animal activity and farm-size class (dim1-dim3), level and marginal, from dat/scen/ghgtech/AD_basedata.gdx (loaded at envind/ad_data_and_cali.gms l. 239); no builder; read by tools/build/build_ad_option.py.';
INSERT INTO value_units VALUES
  ('src_ad_basedata_p_heads', 'level', NULL, 'open', 'AD_basedata_p_Heads.level: unit to be established'),
  ('src_ad_basedata_p_heads', 'marginal', NULL, 'open', 'AD_basedata_p_Heads.marginal: unit to be established');

-- file: capri_data/sources/raw/capri/dat/scen/ghgtech/AD_basedata_p_HousShar.parquet
CREATE TABLE src_ad_basedata_p_housshar (
    dim1 VARCHAR NOT NULL,
    dim2 VARCHAR NOT NULL,
    "level" DOUBLE NOT NULL,
    marginal DOUBLE NOT NULL,
    PRIMARY KEY (dim1, dim2)
);
COMMENT ON TABLE src_ad_basedata_p_housshar IS 'CAPRI''s p_HousShar, housing share per country and animal group (DAIRY, NDAIRY, ...), level and marginal, from dat/scen/ghgtech/AD_basedata.gdx (loaded at envind/ad_data_and_cali.gms l. 239); no builder; read by tools/build/build_ad_option.py.';
INSERT INTO value_units VALUES
  ('src_ad_basedata_p_housshar', 'level', NULL, 'open', 'AD_basedata_p_HousShar.level: unit to be established'),
  ('src_ad_basedata_p_housshar', 'marginal', NULL, 'open', 'AD_basedata_p_HousShar.marginal: unit to be established');

-- file: capri_data/sources/raw/capri/dat/scen/ghgtech/AD_basedata_p_MitiShar0.parquet
CREATE TABLE src_ad_basedata_p_mitishar0 (
    dim1 VARCHAR NOT NULL,
    dim2 VARCHAR NOT NULL,
    "level" DOUBLE NOT NULL,
    marginal DOUBLE NOT NULL,
    PRIMARY KEY (dim1, dim2)
);
COMMENT ON TABLE src_ad_basedata_p_mitishar0 IS 'CAPRI''s p_MitiShar0, initial anaerobic digestion share per country and animal group, level and marginal, from dat/scen/ghgtech/AD_basedata.gdx (loaded at envind/ad_data_and_cali.gms l. 239); no builder; read by tools/build/build_ad_option.py.';
INSERT INTO value_units VALUES
  ('src_ad_basedata_p_mitishar0', 'level', NULL, 'open', 'AD_basedata_p_MitiShar0.level: unit to be established'),
  ('src_ad_basedata_p_mitishar0', 'marginal', NULL, 'open', 'AD_basedata_p_MitiShar0.marginal: unit to be established');

-- file: capri_data/sources/raw/capri/dat/scen/ghgtech/AD_basedata_p_SharLiq.parquet
CREATE TABLE src_ad_basedata_p_sharliq (
    dim1 VARCHAR NOT NULL,
    dim2 VARCHAR NOT NULL,
    "level" DOUBLE NOT NULL,
    marginal DOUBLE NOT NULL,
    PRIMARY KEY (dim1, dim2)
);
COMMENT ON TABLE src_ad_basedata_p_sharliq IS 'CAPRI''s p_SharLiq, liquid manure share per country and animal group, level and marginal, from dat/scen/ghgtech/AD_basedata.gdx (loaded at envind/ad_data_and_cali.gms l. 239); no builder; read by tools/build/build_ad_option.py.';
INSERT INTO value_units VALUES
  ('src_ad_basedata_p_sharliq', 'level', NULL, 'open', 'AD_basedata_p_SharLiq.level: unit to be established'),
  ('src_ad_basedata_p_sharliq', 'marginal', NULL, 'open', 'AD_basedata_p_SharLiq.marginal: unit to be established');

-- file: capri_data/sources/raw/capri/dat/scen/ghgtech/AD_basedata_p_VSER.parquet
CREATE TABLE src_ad_basedata_p_vser (
    dim1 VARCHAR NOT NULL,
    dim2 VARCHAR NOT NULL,
    "level" DOUBLE NOT NULL,
    marginal DOUBLE NOT NULL,
    PRIMARY KEY (dim1, dim2)
);
COMMENT ON TABLE src_ad_basedata_p_vser IS 'CAPRI''s p_VSER (kg VS per head and day, per docs/dev/AD_SPEC.md) per country and AD animal activity, level and marginal, from dat/scen/ghgtech/AD_basedata.gdx (loaded at envind/ad_data_and_cali.gms l. 239); no builder; read by tools/build/build_ad_option.py.';
INSERT INTO value_units VALUES
  ('src_ad_basedata_p_vser', 'level', NULL, 'open', 'AD_basedata_p_VSER.level: unit to be established'),
  ('src_ad_basedata_p_vser', 'marginal', NULL, 'open', 'AD_basedata_p_VSER.marginal: unit to be established');

-- file: capri_data/sources/raw/capri/dat/scen/ghgtech/AD_basedata_p_sf.parquet
CREATE TABLE src_ad_basedata_p_sf (
    dim1 VARCHAR NOT NULL,
    dim2 VARCHAR NOT NULL,
    "level" DOUBLE NOT NULL,
    marginal DOUBLE NOT NULL,
    PRIMARY KEY (dim1, dim2)
);
COMMENT ON TABLE src_ad_basedata_p_sf IS 'CAPRI''s p_sf, farm size (LSU per farm, per docs/dev/AD_SPEC.md) per region and farm-size class, level and marginal, from dat/scen/ghgtech/AD_basedata.gdx (loaded at envind/ad_data_and_cali.gms l. 239); no builder; read by tools/build/build_ad_option.py.';
INSERT INTO value_units VALUES
  ('src_ad_basedata_p_sf', 'level', NULL, 'open', 'AD_basedata_p_sf.level: unit to be established'),
  ('src_ad_basedata_p_sf', 'marginal', NULL, 'open', 'AD_basedata_p_sf.marginal: unit to be established');

-- file: capri_data/sources/raw/capri/dat/scen/ghgtech/gains_ad_p_gainsdata.parquet
CREATE TABLE src_gains_ad_p_gainsdata (
    dim1 VARCHAR NOT NULL,
    dim2 VARCHAR NOT NULL,
    dim3 VARCHAR NOT NULL,
    "level" DOUBLE NOT NULL,
    marginal DOUBLE NOT NULL,
    PRIMARY KEY (dim1, dim2, dim3)
);
COMMENT ON TABLE src_gains_ad_p_gainsdata IS 'CAPRI''s p_gainsdata (dim1-dim3: GAINS country, sector, item; level, marginal) from dat/scen/ghgtech/gains_ad.gdx (loaded at envind/ad_data_and_cali.gms l. 265); no builder; tools/build/build_ad_option.py reads its energy prices (EUR/kWh, per docs/dev/AD_SPEC.md).';
INSERT INTO value_units VALUES
  ('src_gains_ad_p_gainsdata', 'level', NULL, 'open', 'gains_ad_p_gainsdata.level: unit to be established'),
  ('src_gains_ad_p_gainsdata', 'marginal', NULL, 'open', 'gains_ad_p_gainsdata.marginal: unit to be established');

-- file: capri_data/sources/intermediate/capri_land_rents/land_rents_capri_2017.parquet
CREATE TABLE src_land_rents_capri_2017 (
    capri_region VARCHAR NOT NULL,
    land_type VARCHAR NOT NULL,
    rent_eur_ha DOUBLE NOT NULL,
    levl_kha DOUBLE NOT NULL,
    PRIMARY KEY (capri_region, land_type)
);
COMMENT ON TABLE src_land_rents_capri_2017 IS 'Land rent (EUR/ha) and level (1000 ha) per CAPRI region and land type ARAC, FRUN, GRAS from CAPRI''s 2017 results (res_17<MS> dumps, D_AREA, column Y), non-positive rents replaced by CAPRI''s calibration rent (cal_land_nests.gms l. 204-226) (tools/build/build_land_rents.py --year 2017).';
INSERT INTO value_units VALUES
  ('src_land_rents_capri_2017', 'rent_eur_ha', NULL, 'open', 'land_rents_capri_2017.rent_eur_ha: unit to be established'),
  ('src_land_rents_capri_2017', 'levl_kha', NULL, 'open', 'land_rents_capri_2017.levl_kha: unit to be established');

-- file: capri_data/sources/intermediate/capri_res/gd2030_endotech_ini_nbalance.parquet
CREATE TABLE src_gd2030_endotech_ini_nbalance (
    region VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, "item")
);
COMMENT ON TABLE src_gd2030_endotech_ini_nbalance IS 'CAPRI''s regional N balance items (dataOut '''' . item . NITF . 2030, 1000 t N: MINFER, EXCRET, SURSOI, ...) plus UAAR LEVL (1000 ha) and N2OLEA, per region, from res_2_1730greendeal_refpol_endotech_all_inidefaulta (tools/build/extract_gd2030_nbalance.py).';
INSERT INTO value_units VALUES
  ('src_gd2030_endotech_ini_nbalance', 'value', NULL, 'open', 'gd2030_endotech_ini_nbalance.value: unit to be established');

-- file: capri_data/sources/intermediate/capri_res/gd2030_endotech_ini_pbalance.parquet
CREATE TABLE src_gd2030_endotech_ini_pbalance (
    region VARCHAR NOT NULL,
    col VARCHAR NOT NULL,
    row VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, col, row)
);
COMMENT ON TABLE src_gd2030_endotech_ini_pbalance IS 'CAPRI''s P2O5 balance items (1000 t P2O5) per region, per-crop LEVL, PRET, PCRD and per-animal LEVL, MANP, MANN, RUNANI (kg per head), from res_2_1730greendeal_refpol_endotech_all_inidefaulta (region, col, row, value); validation only (tools/build/build_p_balance.py).';
INSERT INTO value_units VALUES
  ('src_gd2030_endotech_ini_pbalance', 'value', NULL, 'open', 'gd2030_endotech_ini_pbalance.value: unit to be established');

-- file: capri_data/sources/intermediate/capri_res/gd2030_ref_pbalance.parquet
CREATE TABLE src_gd2030_ref_pbalance (
    region VARCHAR NOT NULL,
    col VARCHAR NOT NULL,
    row VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, col, row)
);
COMMENT ON TABLE src_gd2030_ref_pbalance IS 'CAPRI''s P2O5 balance items (1000 t P2O5) per region, UAAR LEVL and per-crop LEVL, PRET, PCRD, from the Green Deal 2030 reference res_2_1730greendeal_refdefaulta (region, col, row, value) (tools/build/build_p_balance.py).';
INSERT INTO value_units VALUES
  ('src_gd2030_ref_pbalance', 'value', NULL, 'open', 'gd2030_ref_pbalance.value: unit to be established');

-- file: capri_data/sources/intermediate/capri_res/capreg2017_pbalance.parquet
CREATE TABLE src_capreg2017_pbalance (
    region VARCHAR NOT NULL,
    col VARCHAR NOT NULL,
    row VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, col, row)
);
COMMENT ON TABLE src_capreg2017_pbalance IS 'CAPREG''s 2017 P2O5 balance rows (DATA2 at Y of res_17<CC>, the raw set; the regional balance items in kg P2O5 per ha of UAAR, NETF, UAAR LEVL and the crops'' LEVL, PRET, PCRD) (region, col, row, value), kept by tools/build/build_p_balance.py --year 2017 --download (KNOWN_ISSUES K252).';
INSERT INTO value_units VALUES
  ('src_capreg2017_pbalance', 'value', NULL, 'open', 'capreg2017_pbalance.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/ref2030_welfare.parquet
CREATE TABLE src_ref2030_welfare (
    region VARCHAR NOT NULL,
    col VARCHAR NOT NULL,
    row VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, col, row)
);
COMMENT ON TABLE src_ref2030_welfare IS 'CAPRI''s welfare items of the 2030 reference (region, col: WELFARE, CSSP, PROFITAGR, TARIFFREV, ...; row: product; value); no builder and no reader; per docs/WELFARE.md taken from scen_ref_2030.txt.';
INSERT INTO value_units VALUES
  ('src_ref2030_welfare', 'value', NULL, 'open', 'ref2030_welfare.value: unit to be established');

-- file: capri_data/sources/intermediate/envind/capri_digest_default_prd.parquet
CREATE TABLE src_capri_digest_default_prd (
    "default" VARCHAR NOT NULL,
    feed VARCHAR NOT NULL,
    PRIMARY KEY ("default", feed)
);
COMMENT ON TABLE src_capri_digest_default_prd IS 'CAPRI''s set DEF_PRD: per row, a feed and the default product whose values fill the feed''s missing digestibility items, from envind/def_digestibility.gms (tools/build/build_digestibility_table.py).';

-- file: capri_data/sources/intermediate/envind/capri_emiscalc0.parquet
CREATE TABLE src_capri_emiscalc0 (
    region VARCHAR NOT NULL,
    act VARCHAR NOT NULL,
    tech VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, act, tech, "item")
);
COMMENT ON TABLE src_capri_emiscalc0 IS 'CAPRI''s raw methane coefficients EMISCALC0(Rall, COLS, A, emisParGdx): CH4AN, CH4EN, YM, DE, ASH, B0, NRET per animal (EU rows; IPCC 2006 Vol 4 Ch 10), from the table in envind/create_rawdat_gascoeff_gdx.gms l. 44-75 (tools/build/build_gascoeff_tables.py).';
INSERT INTO value_units VALUES
  ('src_capri_emiscalc0', 'value', NULL, 'open', 'capri_emiscalc0.value: CH4AN, CH4EN: kg CH4 per head and year; YM: share of the gross energy; DE, ASH: percent; B0: m3 CH4 per kg volatile solids; NRET: share');

-- file: capri_data/sources/intermediate/envind/capri_tier1_manure_ef.parquet
CREATE TABLE src_capri_tier1_manure_ef (
    region VARCHAR NOT NULL,
    act VARCHAR NOT NULL,
    tech VARCHAR NOT NULL,
    clim VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, act, tech, clim)
);
COMMENT ON TABLE src_capri_tier1_manure_ef IS 'CAPRI''s tier 1 manure management CH4 factors p_tier1EmFactManMgt0(emisRegGdx, COLS, A, CLIMALL) per EU group, climate zone and temperature cell (IPCC 2006 Tables 10.14, 10.15, 10A.9), from envind/create_rawdat_gascoeff_gdx.gms l. 77-122 (tools/build/build_gascoeff_tables.py).';
INSERT INTO value_units VALUES
  ('src_capri_tier1_manure_ef', 'value', 'U_kgperhd', 'capri', 'capri_tier1_manure_ef.value: kg CH4 per head and year (IPCC 2006 Tables 10.14, 10.15, 10A.9)');

-- file: capri_data/sources/intermediate/envind/capri_share_clim_zone.parquet
CREATE TABLE src_capri_share_clim_zone (
    region VARCHAR NOT NULL,
    clim VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, clim)
);
COMMENT ON TABLE src_capri_share_clim_zone IS 'CAPRI''s climate shares p_shareClimZone0(Rall, CLIMALL): the cool, temperate and warm shares per member state (l. 161-228) and the temperature cells 10-20 per regional unit (l. 231-354) of envind/create_rawdat_gascoeff_gdx.gms (tools/build/build_gascoeff_tables.py).';
INSERT INTO value_units VALUES
  ('src_capri_share_clim_zone', 'value', 'U_percent', 'capri', 'capri_share_clim_zone.value: percent of the region (create_rawdat_gascoeff_gdx.gms l. 161)');

-- file: capri_data/sources/intermediate/envind/capri_manure_mgt_share.parquet
CREATE TABLE src_capri_manure_mgt_share (
    region VARCHAR NOT NULL,
    act VARCHAR NOT NULL,
    tech VARCHAR NOT NULL,
    par VARCHAR NOT NULL,
    clim VARCHAR NOT NULL,
    mansys VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, act, tech, par, clim, mansys)
);
COMMENT ON TABLE src_capri_manure_mgt_share IS 'CAPRI''s manure management parameters p_manureMgtShare0(emisRegGdx, COLS, A, EMISPAR, CLIMALL, ManSys): the systems'' shares MANAG and their CH4 conversion factors CH4CONV by climate zone (l. 363-509) and temperature cell (l. 512-696) of envind/create_rawdat_gascoeff_gdx.gms (IPCC 2006 Tables 10.17, 10A.4-10A.8; tools/build/build_gascoeff_tables.py).';
INSERT INTO value_units VALUES
  ('src_capri_manure_mgt_share', 'value', NULL, 'open', 'capri_manure_mgt_share.value: MANAG: share of the manure in the system; CH4CONV: kg CH4 emitted per kg CH4 the manure can produce at most');

-- file: capri_data/sources/intermediate/envind/capri_digestpar.parquet
CREATE TABLE src_capri_digestpar (
    feed VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (feed, "item")
);
COMMENT ON TABLE src_capri_digestpar IS 'CAPRI''s feed composition p_digestPar(''EU'', ''DCOL'', feed, item) (items PAF, DM, CP, NDICP, ADICP, EE, NDF, ADF, LI, ASH, CAT), from the table in envind/def_digestibility.gms (tools/build/build_digestibility_table.py).';
INSERT INTO value_units VALUES
  ('src_capri_digestpar', 'value', NULL, 'open', 'capri_digestpar.value: unit to be established');

-- file: capri_data/sources/intermediate/envind/res17_mann_crpr_expt.parquet
CREATE TABLE src_res17_mann_crpr_expt (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, activity, "item")
);
COMMENT ON TABLE src_res17_mann_crpr_expt IS 'CAPRI''s LEVL, MANN and CRPR_EXPT per region and animal activity from the 2017 dumps res_17*.txt, column Y, used for the low-N feeding option (tools/build/build_lownfeed_effects.py).';
INSERT INTO value_units VALUES
  ('src_res17_mann_crpr_expt', 'value', NULL, 'open', 'res17_mann_crpr_expt.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/res_2_1730greendeal_refdefaulta/capri_manure_trade_2030.parquet
CREATE TABLE src_capri_manure_trade_2030 (
    capri_region VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    kt_n DOUBLE NOT NULL,
    PRIMARY KEY (capri_region, "item")
);
COMMENT ON TABLE src_capri_manure_trade_2030 IS 'CAPRI''s manure N excretion EXCRET and net manure trade MTRADE (kt N, positive = net export) per CAPRI region, item NITF, from res_2_1730greendeal_refdefaulta (CAPRI''s 2030 Green Deal baseline; its calibration run res_2_1730greendeal_refpol_endotech_all_inidefaulta until 9 November 2026) (tools/build/build_manure_trade_base.py).';
INSERT INTO value_units VALUES
  ('src_capri_manure_trade_2030', 'kt_n', NULL, 'open', 'capri_manure_trade_2030.kt_n: unit to be established');

-- file: capri_data/sources/raw/capri/results/fert/manure_pool_inputs_2030.parquet
CREATE TABLE src_manure_pool_inputs_2030 (
    capri_region VARCHAR NOT NULL,
    fout VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (capri_region, fout, "item")
);
COMMENT ON TABLE src_manure_pool_inputs_2030 IS 'CAPRI''s records of its 2030 Green Deal baseline fertiliser distribution (priFertDist_<MS>1730defaulta.gdx, results/fert; the raw dataset nuvolaTeam/capri-mod-raw, uploaded 11 November 2026) per CAPRI region and manure nutrient: supply_t (p_priFertDist postMode EXCR summed over the groups, t), dual_cal_eur_t (p_dualValueManureCal, EUR per t) and base_net_export_kt (p_priorMTrade postMode, kt), the gross trade, the trade cost terms, the pool price at Y (pool_price_cal) and BAS (pool_price_bas, the calibration''s start price) and the exports to third countries at Y (third_country_kt, p_manureExportsToThirdCountries, kt; since 2 December 2026) (tools/build/build_manure_pool_market.py, tools/build/build_manure_pool_calibration.py).';
INSERT INTO value_units VALUES
  ('src_manure_pool_inputs_2030', 'value', NULL, 'open', 'manure_pool_inputs_2030.value: by item, t (supply_t), EUR per t (dual_cal_eur_t) or kt (base_net_export_kt)');

-- file: capri_data/sources/raw/capri/results/fert/manure_pool_inputs_bas.parquet
CREATE TABLE src_manure_pool_inputs_2017 (
    capri_region VARCHAR NOT NULL,
    fout VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (capri_region, fout, "item")
);
COMMENT ON TABLE src_manure_pool_inputs_2017 IS 'Extract of CAPRI''s priFertDist_<CC>1730defaulta files at the base year (BAS, the base year''s own records): the manure distributed to crops (p_priFertDist postMode EXCR, t), the net and gross manure trade at the calibration point (p_priorMTrade postMode, p_manureExports, p_manureImports, kt), the pool price p_manurePoolPrice and the third countries'' trade, per region of CAPRI''s supply models and FOUT, kept by tools/build/build_manure_pool_market.py --year 2017 --download (KNOWN_ISSUES K252)';
INSERT INTO value_units VALUES
  ('src_manure_pool_inputs_2017', 'value', NULL, 'open', 'manure_pool_inputs_bas.value: by item, t (supply_t), EUR per t (dual_cal_eur_t) or kt (base_net_export_kt)');

-- file: capri_data/sources/intermediate/estnlp/pela_own_price.parquet
CREATE TABLE src_pela_own_price (
    model_region VARCHAR NOT NULL,
    BARL DOUBLE,
    DWHE DOUBLE,
    MAIF DOUBLE,
    MAIZ DOUBLE,
    OATS DOUBLE,
    OCER DOUBLE,
    OFAR DOUBLE,
    POTA DOUBLE,
    PULS DOUBLE,
    RAPE DOUBLE,
    RYEM DOUBLE,
    SOYA DOUBLE,
    SUGB DOUBLE,
    SUNF DOUBLE,
    SWHE DOUBLE,
    PRIMARY KEY (model_region)
);
COMMENT ON TABLE src_pela_own_price IS 'CAPRI''s estimated own-price supply elasticities PELA(region, crop, crop, ''2005'') from dat/estnlp/results.gdx, per regional unit (rows) and crop (columns); MAIZ under CAPRI''s code since 4 December 2026, renamed CORN before (tools/build/ingest_pela_gtap.py).';
INSERT INTO value_units VALUES
  ('src_pela_own_price', 'BARL', NULL, 'open', 'pela_own_price.BARL: unit to be established'),
  ('src_pela_own_price', 'DWHE', NULL, 'open', 'pela_own_price.DWHE: unit to be established'),
  ('src_pela_own_price', 'MAIF', NULL, 'open', 'pela_own_price.MAIF: unit to be established'),
  ('src_pela_own_price', 'MAIZ', NULL, 'open', 'pela_own_price.MAIZ: unit to be established'),
  ('src_pela_own_price', 'OATS', NULL, 'open', 'pela_own_price.OATS: unit to be established'),
  ('src_pela_own_price', 'OCER', NULL, 'open', 'pela_own_price.OCER: unit to be established'),
  ('src_pela_own_price', 'OFAR', NULL, 'open', 'pela_own_price.OFAR: unit to be established'),
  ('src_pela_own_price', 'POTA', NULL, 'open', 'pela_own_price.POTA: unit to be established'),
  ('src_pela_own_price', 'PULS', NULL, 'open', 'pela_own_price.PULS: unit to be established'),
  ('src_pela_own_price', 'RAPE', NULL, 'open', 'pela_own_price.RAPE: unit to be established'),
  ('src_pela_own_price', 'RYEM', NULL, 'open', 'pela_own_price.RYEM: unit to be established'),
  ('src_pela_own_price', 'SOYA', NULL, 'open', 'pela_own_price.SOYA: unit to be established'),
  ('src_pela_own_price', 'SUGB', NULL, 'open', 'pela_own_price.SUGB: unit to be established'),
  ('src_pela_own_price', 'SUNF', NULL, 'open', 'pela_own_price.SUNF: unit to be established'),
  ('src_pela_own_price', 'SWHE', NULL, 'open', 'pela_own_price.SWHE: unit to be established');

-- file: capri_data/sources/raw/eurostat/aei_pr_gnb_nitrogen.parquet
CREATE TABLE src_aei_pr_gnb_nitrogen (
    geo VARCHAR NOT NULL,
    indic_ag VARCHAR NOT NULL,
    "year" BIGINT NOT NULL,
    "value" DOUBLE NOT NULL,
    flag VARCHAR
);
COMMENT ON TABLE src_aei_pr_gnb_nitrogen IS 'Eurostat gross nitrogen balance aei_pr_gnb per country, indicator, year (1985-2023), value and flag (tonnes and kg/ha, per capri_data/DATA_DICTIONARY.md); supplied by the project lead, no builder; read by tools/check/validate_gnb_eurostat.py.';
INSERT INTO value_units VALUES
  ('src_aei_pr_gnb_nitrogen', 'value', NULL, 'open', 'aei_pr_gnb_nitrogen.value: unit to be established');

-- file: capri_data/sources/raw/eurostat/ef_lus_main_uaa_nuts2024.parquet
CREATE TABLE src_ef_lus_main_uaa_nuts2024 (
    nuts VARCHAR NOT NULL,
    uaa_ha DOUBLE NOT NULL,
    "year" BIGINT NOT NULL,
    source VARCHAR NOT NULL,
    PRIMARY KEY (nuts, source)
);
COMMENT ON TABLE src_ef_lus_main_uaa_nuts2024 IS 'Utilised agricultural area (ha) per NUTS-2 region from Eurostat ef_lus_main (2023; the 2020 census where 2023 has no NUTS-2 data), with year and source text; written by tools/build/build_nuts2024_reporting.py (with --download or when the file is missing), which reads it.';
INSERT INTO value_units VALUES
  ('src_ef_lus_main_uaa_nuts2024', 'uaa_ha', NULL, 'open', 'ef_lus_main_uaa_nuts2024.uaa_ha: unit to be established'),
  ('src_ef_lus_main_uaa_nuts2024', 'year', NULL, 'open', 'ef_lus_main_uaa_nuts2024.year: unit to be established');

-- file: capri_data/sources/raw/capri/results/fao_agg_17_datamarket/fao_agg_dairy_products_bas.parquet
CREATE TABLE src_fao_agg_dairy_products_bas (
    region VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    tonnes DOUBLE NOT NULL,
    PRIMARY KEY (region, "item", product)
);
COMMENT ON TABLE src_fao_agg_dairy_products_bas IS 'CAPRI''s FAO_agg base-period balances (p_dataMarket, year BAS: MAPR, DOMM, IMPT, EXPT; tonnes) of the dairy products per CAPRI region, from fao_agg_17_datamarket.txt (tools/build/build_dairy_world_markets.py).';
INSERT INTO value_units VALUES
  ('src_fao_agg_dairy_products_bas', 'tonnes', NULL, 'open', 'fao_agg_dairy_products_bas.tonnes: unit to be established');

-- file: capri_data/sources/raw/capri/results/fao_agg_17_datamarket/fao_agg_market_balances_bas.parquet
CREATE TABLE src_fao_agg_market_balances_bas (
    region VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    tonnes DOUBLE NOT NULL,
    PRIMARY KEY (region, "item", product)
);
COMMENT ON TABLE src_fao_agg_market_balances_bas IS 'CAPRI''s FAO_agg base-period balances (p_dataMarket, year BAS: MAPR, DOMM, IMPT, EXPT; tonnes) of the market products per CAPRI region, from fao_agg_17_datamarket.txt (tools/build/build_world_market_baseline.py).';
INSERT INTO value_units VALUES
  ('src_fao_agg_market_balances_bas', 'tonnes', NULL, 'open', 'fao_agg_market_balances_bas.tonnes: unit to be established');

-- file: capri_data/sources/raw/capri/dat/scen/ghgtech/LitRevFertTech_p_litRevFertTechs.parquet
CREATE TABLE src_litrevferttech_p_litrevferttechs (
    region VARCHAR NOT NULL,
    technology VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    system VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, technology, activity, system, "item")
);
COMMENT ON TABLE src_litrevferttech_p_litrevferttechs IS 'CAPRI''s p_litRevFertTechs(region, technology, activity, system, item): relative change in emissions of a fertiliser technology, the records used, from the gdxdump of dat/scen/ghgtech/LitRevFertTech.gdx (the full dump beside it, LitRevFertTech_p_litRevFertTechs_all.parquet); no builder; read by tools/build/build_fert_side_effects.py.';
INSERT INTO value_units VALUES
  ('src_litrevferttech_p_litrevferttechs', 'value', NULL, 'open', 'LitRevFertTech_p_litRevFertTechs.value: unit to be established');

-- file: capri_data/sources/intermediate/ghgtech/LitRevFertTech_p_litRevFertTechs_no3.parquet
CREATE TABLE src_litrevferttech_p_litrevferttechs_no3 (
    region VARCHAR NOT NULL,
    technology VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    system VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, technology, activity, system, "item")
);
COMMENT ON TABLE src_litrevferttech_p_litrevferttechs_no3 IS 'The nitrate leaching and runoff records (NO3...) of CAPRI''s p_litRevFertTechs(region, technology, activity, system, item), taken from the full dump LitRevFertTech_p_litRevFertTechs_all.parquet (the gdxdump text converted by tools/build/convert_sources.py) (tools/build/build_fert_side_effects.py).';
INSERT INTO value_units VALUES
  ('src_litrevferttech_p_litrevferttechs_no3', 'value', NULL, 'open', 'LitRevFertTech_p_litRevFertTechs_no3.value: unit to be established');

-- file: capri_data/sources/intermediate/ghgtech/capri_costsavings_buffer_2030.parquet
CREATE TABLE src_capri_costsavings_buffer_2030 (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    technology VARCHAR NOT NULL,
    target VARCHAR NOT NULL,
    run VARCHAR NOT NULL,
    "level" DOUBLE NOT NULL,
    marginal DOUBLE NOT NULL,
    PRIMARY KEY (region, activity, technology, target, run)
);
COMMENT ON TABLE src_capri_costsavings_buffer_2030 IS 'Level and marginal of CAPRI''s v_Miti of the buffer strips (Bufferbel1, Buffer1to5, Buffer5to10, Buffer10to30) per region and target in its ini calibration run (costsavings_ini_21730_jul15.gdx, read with the GDX library, EPS as 0): level 0 and marginal EPS in every unit, the options not being in that run''s model; written and read back by tools/build/build_buffer_strip_options.py';
INSERT INTO value_units VALUES
  ('src_capri_costsavings_buffer_2030', 'level', 'U_ratio', 'capri', 'the implementation share'),
  ('src_capri_costsavings_buffer_2030', 'marginal', NULL, 'open', 'v_Miti.m in the objective''s money per unit share (CAPRI''s 2030 money)');

-- file: capri_data/sources/intermediate/ghgtech/capri_costsavings_landscape_2030.parquet
CREATE TABLE src_capri_costsavings_landscape_2030 (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    technology VARCHAR NOT NULL,
    target VARCHAR NOT NULL,
    run VARCHAR NOT NULL,
    "level" DOUBLE NOT NULL,
    marginal DOUBLE NOT NULL,
    upper DOUBLE NOT NULL,
    PRIMARY KEY (region, activity, technology, target, run)
);
COMMENT ON TABLE src_capri_costsavings_landscape_2030 IS 'Level, marginal and upper bound of CAPRI''s v_Miti of the landscape features (mitiTechBiod, BioDiv) per region in its ini calibration run (costsavings_ini_21730_jul15.gdx, read with the GDX library, EPS as 0): level 0, marginal 0 and upper bound 0 in every unit, the features fixed at 0 in that run; written and read back by tools/build/build_landscape_options.py';
INSERT INTO value_units VALUES
  ('src_capri_costsavings_landscape_2030', 'level', 'U_ratio', 'capri', 'the implementation share'),
  ('src_capri_costsavings_landscape_2030', 'marginal', NULL, 'open', 'v_Miti.m in the objective''s money per unit share (CAPRI''s 2030 money)'),
  ('src_capri_costsavings_landscape_2030', 'upper', 'U_ratio', 'capri', 'v_Miti.up');

-- file: capri_data/sources/intermediate/ghgtech/capri_costsavings_2030.parquet
CREATE TABLE src_capri_costsavings_2030 (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    technology VARCHAR NOT NULL,
    target VARCHAR NOT NULL,
    run VARCHAR NOT NULL,
    "level" DOUBLE NOT NULL,
    marginal DOUBLE NOT NULL,
    PRIMARY KEY (region, activity, technology, target, run)
);
COMMENT ON TABLE src_capri_costsavings_2030 IS 'Level and marginal of CAPRI''s v_Miti per EU region, activity, mitigation technology and target, in the calibration runs ini and max (costsavings_ini/max_21730_jul15.gdx dumps, 2030); options other than NOC (tools/build/extract_capri_costsavings.py).';
INSERT INTO value_units VALUES
  ('src_capri_costsavings_2030', 'level', NULL, 'open', 'capri_costsavings_2030.level: unit to be established'),
  ('src_capri_costsavings_2030', 'marginal', NULL, 'open', 'capri_costsavings_2030.marginal: unit to be established');

-- file: capri_data/sources/raw/capri/results/market_base_1717/bilateral_trq_dataout_2017.parquet
CREATE TABLE src_bilateral_trq_dataout_2017 (
    importer VARCHAR NOT NULL,
    exporter VARCHAR,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL
);
COMMENT ON TABLE src_bilateral_trq_dataout_2017 IS 'CAPRI''s tariff-rate quota items (TRQNT, TAMFN, TAPREF, TSMFN, TSPREF, PREFTRIGPRICE) of every importer and exporter of the listing (policy blocks, market regions and reporting aggregates; exporter World: the global quotas), per product, from market_base_1717 dataOut, 2017 (tools/build/build_bilateral_market.py build_trq).';
INSERT INTO value_units VALUES
  ('src_bilateral_trq_dataout_2017', 'value', NULL, 'open', 'bilateral_trq_dataout_2017.value: the item''s unit (1000 t, %, EUR/t)');

-- file: capri_data/sources/raw/capri/results/markmarket_greendeal_1730et_base_1717/bilateral_trq_dataout_2030.parquet
CREATE TABLE src_bilateral_trq_dataout_2030 (
    importer VARCHAR NOT NULL,
    exporter VARCHAR,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL
);
COMMENT ON TABLE src_bilateral_trq_dataout_2030 IS 'CAPRI''s tariff-rate quota items (TRQNT, TAMFN, TAPREF, TSMFN, TSPREF, PREFTRIGPRICE) of every importer and exporter of the listing (policy blocks, market regions and reporting aggregates; exporter World: the global quotas), per product, from markmarket_greendeal_1730et_base_1717 dataOut, 2030 (tools/build/build_bilateral_market.py build_trq).';
INSERT INTO value_units VALUES
  ('src_bilateral_trq_dataout_2030', 'value', NULL, 'open', 'bilateral_trq_dataout_2030.value: the item''s unit (1000 t, %, EUR/t)');

-- file: capri_data/sources/raw/capri/results/elas_2_1730defaulta/biofuel_proc_hessian_2030.parquet
CREATE TABLE src_biofuel_proc_hessian_2030 (
    region VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    price_of VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, product, price_of)
);
COMMENT ON TABLE src_biofuel_proc_hessian_2030 IS 'CAPRI''s p_hessNQProc(region, product, price_of, ''CAL'') rows of the biofuels BIOE and BIOD, own and cross terms, per market region, from elas_2_1730defaulta (tools/build/build_biofuel_market.py).';
INSERT INTO value_units VALUES
  ('src_biofuel_proc_hessian_2030', 'value', NULL, 'open', 'biofuel_proc_hessian_2030.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/markmarket_greendeal_1730et_base_1717/dairy_dataout_2030.parquet
CREATE TABLE src_dairy_dataout_2030 (
    region VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, "item", product)
);
COMMENT ON TABLE src_dairy_dataout_2030 IS 'CAPRI''s dairy market items (PROD, PROC, GROF, HCOM, PPRI, FATS, PROT, ...) per member state and ''EU'' and dairy product, from markmarket_greendeal_1730et_base_1717 dataOut, 2030 (tools/build/build_dairy_processing.py).';
INSERT INTO value_units VALUES
  ('src_dairy_dataout_2030', 'value', NULL, 'open', 'dairy_dataout_2030.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/market_base_1717/dairy_dataout_2017.parquet
CREATE TABLE src_dairy_dataout_2017 (
    region VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, "item", product)
);
COMMENT ON TABLE src_dairy_dataout_2017 IS 'CAPRI''s dairy market items (PROD, PROC, GROF, HCOM, PPRI, FATS, PROT, ...) per member state and ''EU'' and dairy product, from market_base_1717 dataOut (CAPRI''s ex-post market solution at Data_CAL BAS), 2017 (tools/build/build_dairy_processing.py --year 2017; KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('src_dairy_dataout_2017', 'value', NULL, 'open', 'dairy_dataout_2017.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/elas_2_1730defaulta/supply_elas_2030.parquet
CREATE TABLE src_supply_elas_2030 (
    region VARCHAR NOT NULL,
    prod VARCHAR NOT NULL,
    wrt VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, prod, wrt)
);
COMMENT ON TABLE src_supply_elas_2030 IS 'CAPRI''s market supply elasticities p_elasSupp(region, product, product'', ''CAL'') of elas_2_1730defaulta (the raw set''s capri/results/arm/elas_2_1730defaulta/p_elasSupp.parquet), every CAL record in its order (tools/build/build_capri_supply_elas_market.py --year 2030; KNOWN_ISSUES K255).';
INSERT INTO value_units VALUES
  ('src_supply_elas_2030', 'value', 'U_Elasticity', 'capri', 'CAPRI''s p_elasSupp at CAL');

-- file: capri_data/sources/raw/capri/results/elas_2_1730defaulta/dairy_elasticities_2030.parquet
CREATE TABLE src_dairy_elasticities_2030 (
    param VARCHAR NOT NULL,
    ms VARCHAR NOT NULL,
    row VARCHAR NOT NULL,
    col VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (param, ms, row, col)
);
COMMENT ON TABLE src_dairy_elasticities_2030 IS 'CAPRI''s dairy parameters p_hessNQDairy, p_ElasDair and p_ElasDem (param, member state, row, col; CAL) between dairy products, from elas_2_1730defaulta (tools/build/build_dairy_processing.py).';
INSERT INTO value_units VALUES
  ('src_dairy_elasticities_2030', 'value', NULL, 'open', 'dairy_elasticities_2030.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/markmarket_greendeal_1730et_base_1717/dairy_world_dataout_2030.parquet
CREATE TABLE src_dairy_world_dataout_2030 (
    region VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, "item", product)
);
COMMENT ON TABLE src_dairy_world_dataout_2030 IS 'CAPRI''s dairy market items (PROD, PROC, FATS, PROT, PPRI, HCON, FEED, Imports_noIntra, Exports_noIntra) per market region and dairy product, from markmarket_greendeal_1730et_base_1717 dataOut, 2030 (tools/build/build_dairy_world_blocks.py).';
INSERT INTO value_units VALUES
  ('src_dairy_world_dataout_2030', 'value', NULL, 'open', 'dairy_world_dataout_2030.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/market_base_1717/dairy_world_dataout_2017.parquet
CREATE TABLE src_dairy_world_dataout_2017 (
    region VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, "item", product)
);
COMMENT ON TABLE src_dairy_world_dataout_2017 IS 'CAPRI''s dairy market items of the non-EU market regions, from market_base_1717 dataOut (CAPRI''s ex-post market solution at Data_CAL BAS), 2017 (tools/build/build_dairy_world_blocks.py --year 2017; KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('src_dairy_world_dataout_2017', 'value', NULL, 'open', 'dairy_world_dataout_2017.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/elas_2_1730defaulta/dairy_world_elasticities_2030.parquet
CREATE TABLE src_dairy_world_elasticities_2030 (
    param VARCHAR NOT NULL,
    rms VARCHAR NOT NULL,
    row VARCHAR NOT NULL,
    col VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (param, rms, row, col)
);
COMMENT ON TABLE src_dairy_world_elasticities_2030 IS 'CAPRI''s p_hessNQDairy, p_ElasDem (between dairy products) and p_hessNQSupp (MILK own term) per market region, CAL, from elas_2_1730defaulta (param, rms, row, col, value) (tools/build/build_dairy_world_blocks.py).';
INSERT INTO value_units VALUES
  ('src_dairy_world_elasticities_2030', 'value', NULL, 'open', 'dairy_world_elasticities_2030.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/markmarket_greendeal_1730et_base_1717/feed_bulks_dataout_2030.parquet
CREATE TABLE src_feed_bulks_dataout_2030 (
    region VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, "item", product)
);
COMMENT ON TABLE src_feed_bulks_dataout_2030 IS 'CAPRI''s FEED per EU member state and product, ARM1P of the EU trade block EU27yr19 and Norway, and Norway''s use items, from markmarket_greendeal_1730et_base_1717 dataOut, 2030 (tools/build/build_feed_bulks.py).';
INSERT INTO value_units VALUES
  ('src_feed_bulks_dataout_2030', 'value', NULL, 'open', 'feed_bulks_dataout_2030.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/market_base_1717/feed_bulks_dataout_2017.parquet
CREATE TABLE src_feed_bulks_dataout_2017 (
    region VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, "item", product)
);
COMMENT ON TABLE src_feed_bulks_dataout_2017 IS 'CAPRI''s FEED per EU member state and supply-model country outside the EU and product and ARM1P of the EU trade blocks and those countries at 2017, from CAPRI''s ex-post market solution market_base_1717 (tools/build/build_feed_bulks.py --year 2017; KNOWN_ISSUES K253)';
INSERT INTO value_units VALUES
  ('src_feed_bulks_dataout_2017', 'value', NULL, 'open', 'feed_bulks_dataout_2017.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/sim_ini_21730/feed_use_bas.parquet
CREATE TABLE src_feed_use_bas_2017 (
    region VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, "item", product)
);
COMMENT ON TABLE src_feed_use_bas_2017 IS 'CAPRI''s base data''s use items (HCOM, FEDM, INDM, BIOF, LOSM, PRCM) per EU member state and supply-model country outside the EU and product, sim_ini_21730''s DATA at BAS, for the base year''s feed shares of use (tools/build/build_feed_bulks.py --year 2017; KNOWN_ISSUES K253)';
INSERT INTO value_units VALUES
  ('src_feed_use_bas_2017', 'value', NULL, 'open', 'feed_use_bas.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/elas_2_1730defaulta/feed_demand_nonEU_elas_2030.parquet
CREATE TABLE src_feed_demand_noneu_elas_2030 (
    rms VARCHAR NOT NULL,
    feed VARCHAR NOT NULL,
    price_of VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (rms, feed, price_of)
);
COMMENT ON TABLE src_feed_demand_noneu_elas_2030 IS 'CAPRI''s feed demand elasticities p_ElasFeed(rms, feed, price_of, ''CAL'') per behavioural market region, for the products the model trades, from elas_2_1730defaulta (tools/build/build_feed_demand_nonEU.py).';
INSERT INTO value_units VALUES
  ('src_feed_demand_noneu_elas_2030', 'value', NULL, 'open', 'feed_demand_nonEU_elas_2030.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/data_market_1730defaulta/feed_demand_nonEU_use_2030.parquet
CREATE TABLE src_feed_demand_noneu_use_2030 (
    rms VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (rms, "item", product)
);
COMMENT ON TABLE src_feed_demand_noneu_use_2030 IS 'CAPRI''s uses HCON, FEED, PROC, BIOF per market region (EU member states included) and product at the 2030 calibration point CAL, from data_market_1730defaulta (tools/build/build_feed_demand_nonEU.py).';
INSERT INTO value_units VALUES
  ('src_feed_demand_noneu_use_2030', 'value', NULL, 'open', 'feed_demand_nonEU_use_2030.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/data_market_1730defaulta/feed_demand_nonEU_use_2017.parquet
CREATE TABLE src_feed_demand_noneu_use_2017 (
    rms VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (rms, "item", product)
);
COMMENT ON TABLE src_feed_demand_noneu_use_2017 IS 'CAPRI''s uses HCON, FEED, PROC, BIOF per market region and product at the base year''s point, Data_CAL BAS of data_market_1730defaulta (tools/build/build_feed_demand_nonEU.py --year 2017; KNOWN_ISSUES K253)';
INSERT INTO value_units VALUES
  ('src_feed_demand_noneu_use_2017', 'value', NULL, 'open', 'feed_demand_nonEU_use_2017.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/markmarket_greendeal_1730et_base_1717/processing_yields_dataout_2030.parquet
CREATE TABLE src_processing_yields_dataout_2030 (
    ms VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (ms, "item", product)
);
COMMENT ON TABLE src_processing_yields_dataout_2030 IS 'CAPRI''s GROF of olives and paddy (OLIV, PARI) and MAPR of olive oil and milled rice (OLIO, RICE) per member state, from markmarket_greendeal_1730et_base_1717 dataOut, 2030 (tools/build/build_processing_yields.py).';
INSERT INTO value_units VALUES
  ('src_processing_yields_dataout_2030', 'value', NULL, 'open', 'processing_yields_dataout_2030.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/sim_ini_21730/processing_yields_bas.parquet
CREATE TABLE src_processing_yields_dataout_2017 (
    ms VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (ms, "item", product)
);
COMMENT ON TABLE src_processing_yields_dataout_2017 IS 'CAPRI''s base-year olives and paddy harvested and olive oil and milled rice produced per member state (GROF, MAPR) from sim_ini_21730''s DATA at BAS (tools/build/build_processing_yields.py --year 2017; KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('src_processing_yields_dataout_2017', 'value', NULL, 'open', 'processing_yields_bas.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/markmarket_greendeal_1730et_base_1717/sugar_processing_dataout_2030.parquet
CREATE TABLE src_sugar_processing_dataout_2030 (
    ms VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (ms, "item", product)
);
COMMENT ON TABLE src_sugar_processing_dataout_2030 IS 'CAPRI''s sugar beet GROF and PRCM and white sugar MAPR and PRCY per member state, from markmarket_greendeal_1730et_base_1717 dataOut, 2030 (tools/build/build_sugar_processing.py).';
INSERT INTO value_units VALUES
  ('src_sugar_processing_dataout_2030', 'value', NULL, 'open', 'sugar_processing_dataout_2030.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/sim_ini_21730/sugar_processing_bas.parquet
CREATE TABLE src_sugar_processing_dataout_2017 (
    ms VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (ms, "item", product)
);
COMMENT ON TABLE src_sugar_processing_dataout_2017 IS 'CAPRI''s base-year sugar beet harvest and processing and white sugar per member state (GROF, PRCM, MAPR, PRCY of SUGB and SUGA) from sim_ini_21730''s DATA at BAS (tools/build/build_sugar_processing.py --year 2017; KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('src_sugar_processing_dataout_2017', 'value', NULL, 'open', 'sugar_processing_bas.value: unit to be established');

-- file: capri_data/sources/raw/nuts/nuts2013_2016.parquet
CREATE TABLE src_nuts2013_2016 (
    code_2013 VARCHAR,
    code_2016 VARCHAR,
    country VARCHAR,
    level1 VARCHAR,
    level2 VARCHAR,
    level3 VARCHAR,
    change VARCHAR
);
COMMENT ON TABLE src_nuts2013_2016 IS 'Correspondence NUTS 2013 to NUTS 2016 (codes, names by level, change), from Eurostat''s workbook NUTS2013-NUTS2016__1_.xlsx (removed 30 October 2026, read from git history; sheet ''NUTS2013-NUTS2016'', the rows with a code, columns B-H, text as written, CRLF line ends as committed before), written by tools/build/convert_sources.py; read by tools/build/build_nuts2024_reporting.py.';

-- file: capri_data/sources/raw/nuts/nuts2016_2021.parquet
CREATE TABLE src_nuts2016_2021 (
    code_2016 VARCHAR,
    code_2021 VARCHAR,
    country VARCHAR,
    level1 VARCHAR,
    level2 VARCHAR,
    level3 VARCHAR,
    change_codes DOUBLE,
    change_comments VARCHAR
);
COMMENT ON TABLE src_nuts2016_2021 IS 'Correspondence NUTS 2016 to NUTS 2021 (codes, names by level, changes), from Eurostat''s workbook NUTS2021.xlsx (sheet ''Changes detailed NUTS 2016-2021'', the rows with a code, columns A-H, the text stripped of surrounding white space as committed before), written by tools/build/convert_sources.py; read by tools/build/build_nuts2024_reporting.py.';
INSERT INTO value_units VALUES
  ('src_nuts2016_2021', 'change_codes', NULL, 'open', 'nuts2016_2021.change_codes: unit to be established');

-- file: capri_data/sources/raw/nuts/nuts2021_2024.parquet
CREATE TABLE src_nuts2021_2024 (
    country VARCHAR NOT NULL,
    code_2021 VARCHAR,
    code_2024 VARCHAR,
    level1 VARCHAR,
    level2 VARCHAR,
    level3 VARCHAR,
    change VARCHAR
);
COMMENT ON TABLE src_nuts2021_2024 IS 'Correspondence NUTS 2021 to NUTS 2024 (country, codes, names by level, change), from Eurostat''s workbook NUTS2021-NUTS2024.xlsx (removed 30 October 2026, read from git history; sheet ''NUTS2021- NUTS2024'', the rows with a code, columns B-H, the text stripped of surrounding white space as committed before), written by tools/build/convert_sources.py; read by tools/build/build_nuts2024_reporting.py.';

-- file: capri_data/sources/raw/nuts/nuts2024.parquet
CREATE TABLE src_nuts2024 (
    country VARCHAR NOT NULL,
    code VARCHAR NOT NULL,
    label VARCHAR NOT NULL,
    "level" BIGINT NOT NULL,
    PRIMARY KEY (country, code, label)
);
COMMENT ON TABLE src_nuts2024 IS 'NUTS 2024 codes with country, label and level, from Eurostat''s workbook NUTS2021-NUTS2024.xlsx (removed 30 October 2026, read from git history; sheet ''NUTS2024'', the rows with a code, columns A-D, as committed before), written by tools/build/convert_sources.py; read by capri_mod/tests/test_nuts_reporting.py.';
INSERT INTO value_units VALUES
  ('src_nuts2024', 'level', NULL, 'open', 'nuts2024.level: unit to be established');

-- file: capri_data/sources/raw/unsourced/producer_prices_no_builder.parquet
CREATE TABLE src_producer_prices_no_builder (
    activity VARCHAR NOT NULL,
    price DOUBLE NOT NULL,
    note VARCHAR NOT NULL,
    PRIMARY KEY (activity, note)
);
COMMENT ON TABLE src_producer_prices_no_builder IS 'EU producer price rows no builder computes (activity, price, note): one row, set-aside SETA at 0 by convention; hand-kept, read by tools/build/build_eu_producer_prices.py (KNOWN_ISSUES K72).';
INSERT INTO value_units VALUES
  ('src_producer_prices_no_builder', 'price', NULL, 'open', 'producer_prices_no_builder.price: unit to be established');

-- file: capri_data/sources/raw/capri/results/market_base_1717/raw_milk_prices_dataout_2017.parquet
CREATE TABLE src_raw_milk_prices_dataout_2017 (
    region VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL
);
COMMENT ON TABLE src_raw_milk_prices_dataout_2017 IS 'CAPRI''s DATA PMRK MILK of every region of the listing, from market_base_1717 dataOut, 2017 (tools/build/build_bilateral_market.py build_raw_milk_prices).';
INSERT INTO value_units VALUES
  ('src_raw_milk_prices_dataout_2017', 'value', 'U_EuPerTon', 'builder', 'CAPRI DATA PMRK MILK');

-- file: capri_data/sources/raw/capri/results/markmarket_greendeal_1730et_base_1717/raw_milk_prices_dataout_2030.parquet
CREATE TABLE src_raw_milk_prices_dataout_2030 (
    region VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL
);
COMMENT ON TABLE src_raw_milk_prices_dataout_2030 IS 'CAPRI''s DATA PMRK MILK of every region of the listing, from markmarket_greendeal_1730et_base_1717 dataOut, 2030 (tools/build/build_bilateral_market.py build_raw_milk_prices).';
INSERT INTO value_units VALUES
  ('src_raw_milk_prices_dataout_2030', 'value', 'U_EuPerTon', 'builder', 'CAPRI DATA PMRK MILK');

-- file: capri_data/sources/raw/capri/results/sim_ini_21730/data_prod_grof_rmssup.parquet
CREATE TABLE src_data_prod_grof_rmssup (
    capri_ms VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    "row" VARCHAR NOT NULL,
    col VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (capri_ms, "item", "row", col)
);
COMMENT ON TABLE src_data_prod_grof_rmssup IS 'CAPRI''s DATA(RMSSUP, "PROD", row, "CAL" and "BAS") and DATA(RMSSUP, "GROF", row, "TRD" and "BAS") of the market products of the supply models and their gross rows, from sim_ini_21730.gdx (tools/build/build_market_prod_grof_2030.py; BAS for a base-year run, KNOWN_ISSUES K252).';
INSERT INTO value_units VALUES
  ('src_data_prod_grof_rmssup', 'value', 'U_1000t', 'capri', 'CAPRI''s production (1000 t)');

-- file: capri_data/sources/raw/capri/results/sim_ini_21730/fout_uvag_bas.parquet
CREATE TABLE src_fout_uvag_bas (
    ms VARCHAR NOT NULL,
    fout VARCHAR NOT NULL CHECK (fout IN ('MANN', 'MANP', 'MANK')),
    uvag_bas DOUBLE NOT NULL CHECK (uvag_bas > 0),
    PRIMARY KEY (ms, fout)
);
COMMENT ON TABLE src_fout_uvag_bas IS 'CAPRI''s base year unit values of the nutrients'' outputs MANN, MANP, MANK per member state, sim_ini_21730''s DATA(MS, "UVAG", FOUT, "BAS") (the reference export), written and read back by tools/build/build_npk_balance_2030.py (npk_region_2030.csv fout_uvag_eur_t; KNOWN_ISSUES K212)';
INSERT INTO value_units VALUES
  ('src_fout_uvag_bas', 'uvag_bas', 'U_EuPerTon', 'capri', 'CAPRI DATA(MS, "UVAG", FOUT, "BAS"): EUR per t of N, P2O5, K2O in the base year''s money');

-- file: capri_data/sources/raw/capri/results/sim_ini_21730/ms_farm_balance_items.parquet
CREATE TABLE src_ms_farm_balance_items (
    ms VARCHAR NOT NULL,
    item VARCHAR NOT NULL CHECK (item IN ('GROF', 'SEDF', 'LOSF', 'UVAG', 'UVAP', 'UVAB')),
    product VARCHAR NOT NULL,
    year VARCHAR NOT NULL CHECK (year IN ('BAS', 'Y')),
    value DOUBLE NOT NULL,
    PRIMARY KEY (ms, item, product, year)
);
COMMENT ON TABLE src_ms_farm_balance_items IS 'CAPRI''s member states'' farm balance of its outputs at "BAS" and "Y" and the unit values of its items at "BAS", sim_ini_21730''s DATA(MS, GROF | SEDF | LOSF, O, BAS | Y) and DATA(MS, UVAG | UVAP | UVAB, IO, BAS) (the reference export), written and read back by tools/build/build_ms_farm_balance.py (ms_farm_balance_2017.csv, ms_farm_balance_2030.csv, ms_unit_values_2017.csv; income I2c)';
INSERT INTO value_units VALUES
  ('src_ms_farm_balance_items', 'value', NULL, 'open', 'CAPRI DATA(MS, item, product, year): 1000 t (GROF, SEDF, LOSF) or EUR per t (UVAG, UVAP, UVAB); no single unit code');

-- file: capri_data/sources/raw/capri/results/capreg/nh3_rows_2017.parquet
CREATE TABLE src_capreg_nh3_rows_2017 (
    region VARCHAR NOT NULL,
    item0 VARCHAR NOT NULL,                     -- the activity, or MINFER, NH3MIN, NH3TOT
    item1 VARCHAR NOT NULL CHECK (item1 IN ('GNH3', 'LEVL', 'MANN', 'NITF')),
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, item0, item1)
);
COMMENT ON TABLE src_capreg_nh3_rows_2017 IS 'CAPREG''s 2017 results (the raw set''s res_17<CC>/DATA2 at Y, CAPRI''s base data) used for the base year''s NH3 factors: the animals'' GNH3, LEVL and MANN per region, and the regional totals of MINFER, NH3MIN and NH3TOT (their Impact column, kt N) under NITF, the 2030 dataOut''s column of the totals (tools/build/build_nh3_factors.py --year 2017; KNOWN_ISSUES K253)';
INSERT INTO value_units VALUES
  ('src_capreg_nh3_rows_2017', 'value', NULL, 'open', 'per activity: GNH3 kg NH3-N per head, LEVL 1000 heads, MANN kg N per head; per region (NITF): kt N');

-- file: capri_data/sources/raw/capri/results/capreg/capreg_y_2017.parquet
CREATE TABLE src_capreg_y_2017 (
    region VARCHAR NOT NULL,                    -- CAPRI's regional units and member states
    activity VARCHAR NOT NULL,                  -- DATA2's d2: the activity, UVAG, LEACHI or SURSOI
    "item" VARCHAR NOT NULL,                    -- DATA2's d3: LEVL, MANN, DAYS, COMI, YILD, HERD; the item valued; NITF
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, activity, "item")
);
COMMENT ON TABLE src_capreg_y_2017 IS 'CAPREG''s 2017 results (the raw set''s res_17<CC>/DATA2 at Y, CAPRI''s base data) that the base year''s builders of KNOWN_ISSUES K253 read: the animals'' LEVL, MANN, DAYS, COMI, YILD and HERD, every LEVL (the crops, UAAR), the unit values UVAG, the N balance''s LEACHI and SURSOI (NITF column) and the grassland''s mineral and manure N (GROF''s NMIN and NMAN, the landscape features since 5 December 2026), on CAPRI''s regional units and member states (tools/lib/_year_io.capreg_y)';
INSERT INTO value_units VALUES
  ('src_capreg_y_2017', 'value', NULL, 'open', 'per item its CAPRI unit: LEVL 1000 ha or 1000 heads, MANN kg N per head, DAYS days, COMI and YILD kg per head, UVAG EUR per t, LEACHI and SURSOI kg N per ha of UAAR, GROF''s NMIN and NMAN as in CAPRI''s DATA (equal to the 2030 sim_ini''s, grof_n_inputs_simini.parquet)');

-- file: capri_data/sources/raw/capri/results/sim_ini_21730/fnut_uvap_uvab_bas.parquet
CREATE TABLE src_fnut_uvap_uvab_bas (
    ms VARCHAR NOT NULL,
    item VARCHAR NOT NULL CHECK (item IN ('UVAP', 'UVAB')),
    fnut VARCHAR NOT NULL CHECK (fnut IN ('NITF', 'PHOF', 'POTF')),
    value DOUBLE NOT NULL CHECK (value > 0),
    PRIMARY KEY (ms, item, fnut)
);
COMMENT ON TABLE src_fnut_uvap_uvab_bas IS 'CAPRI''s member states'' base year unit values of the mineral fertilisers at producer and basic prices, sim_ini_21730''s DATA(MS, UVAP | UVAB, NITF | PHOF | POTF, "BAS") (the reference export), written and read back by tools/build/build_fnut_unit_values.py (fnut_unit_values_2017.csv; income I2b)';
INSERT INTO value_units VALUES
  ('src_fnut_uvap_uvab_bas', 'value', 'U_EuPerTon', 'capri', 'CAPRI DATA(MS, item, FNUT, "BAS"): EUR per t of N, P2O5, K2O in the base year''s money');

-- file: capri_data/sources/raw/capri/results/sim_ini_21730/crop_nut_need_factors_2030.parquet
CREATE TABLE src_crop_nut_need_factors_2030 (
    region VARCHAR NOT NULL,
    fnut VARCHAR NOT NULL,
    mult DOUBLE NOT NULL,
    "add" DOUBLE NOT NULL,
    PRIMARY KEY (region, fnut)
);
COMMENT ON TABLE src_crop_nut_need_factors_2030 IS 'CAPRI''s NUTNED_ need factors, fixed in simulation (supply/prep_sim.gms l. 30-31): the levels of v_cropNutNeedMultFact(region, FNUT, "T") (the same for T1 and T2) and v_cropNutNeedAddFact(region, FNUT) in sim_ini_21730.gdx, for the 250 units (tools/build/build_npk_balance_2030.py need_factors).';
INSERT INTO value_units VALUES
  ('src_crop_nut_need_factors_2030', 'mult', 'U_ratio', 'capri', 'CAPRI v_cropNutNeedMultFact: the multiplier on DATA(crop, FNUT) x (1 - BioFix) in NUTNED_'),
  ('src_crop_nut_need_factors_2030', 'add', 'U_kgperha', 'capri', 'CAPRI v_cropNutNeedAddFact: the additive need per ha in NUTNED_');

-- file: capri_data/sources/intermediate/ammonia/ammonia_cost_curves.parquet
CREATE TABLE src_ammonia_cost_curves (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    manure_system VARCHAR NOT NULL,
    technology VARCHAR NOT NULL,
    alpha DOUBLE NOT NULL,
    beta DOUBLE NOT NULL,
    lower_bound DOUBLE NOT NULL,
    n_classes BIGINT NOT NULL,
    heads DOUBLE NOT NULL,
    PRIMARY KEY (region, activity, manure_system, technology)
);
COMMENT ON TABLE src_ammonia_cost_curves IS 'CAPRI''s ammonia abatement cost curves per region, activity, manure system and technology (ammo_tech.gms on the farm-size classes: alpha, beta, the lower bound, the number of size classes and the heads they cover), the intermediate tools/build/build_ammonia_cost_curves.py writes for build_ammonia_technologies.py (in capri_data/2017/abatement/ammonia until 8 November 2026).';
INSERT INTO value_units VALUES
  ('src_ammonia_cost_curves', 'alpha', NULL, 'open', 'ammonia_cost_curves.alpha: unit to be established'),
  ('src_ammonia_cost_curves', 'beta', NULL, 'open', 'ammonia_cost_curves.beta: unit to be established'),
  ('src_ammonia_cost_curves', 'lower_bound', NULL, 'open', 'ammonia_cost_curves.lower_bound: unit to be established'),
  ('src_ammonia_cost_curves', 'heads', NULL, 'open', 'ammonia_cost_curves.heads: unit to be established'),
  ('src_ammonia_cost_curves', 'n_classes', NULL, 'open', 'ammonia_cost_curves.n_classes: unit to be established');

-- file: capri_data/sources/intermediate/ammonia/ammonia_cost_curves_2017.parquet
CREATE TABLE src_ammonia_cost_curves_2017 (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    manure_system VARCHAR NOT NULL,
    technology VARCHAR NOT NULL,
    alpha DOUBLE NOT NULL,
    beta DOUBLE NOT NULL,
    lower_bound DOUBLE NOT NULL,
    n_classes BIGINT NOT NULL,
    heads DOUBLE NOT NULL,
    PRIMARY KEY (region, activity, manure_system, technology)
);
COMMENT ON TABLE src_ammonia_cost_curves_2017 IS 'CAPRI''s ammonia abatement cost curves per region, activity, manure system and technology (ammo_tech.gms on the farm-size classes: alpha, beta, the lower bound, the number of size classes and the heads they cover), the intermediate tools/build/build_ammonia_cost_curves.py writes for build_ammonia_technologies.py (in capri_data/2017/abatement/ammonia until 8 November 2026). The base year''s (2017): on CAPREG''s 2017 MANN and DAYS and the non-EU farm structure of 2017 (build_ammonia_cost_curves.py --year 2017; KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('src_ammonia_cost_curves_2017', 'alpha', NULL, 'open', 'ammonia_cost_curves.alpha: unit to be established'),
  ('src_ammonia_cost_curves_2017', 'beta', NULL, 'open', 'ammonia_cost_curves.beta: unit to be established'),
  ('src_ammonia_cost_curves_2017', 'lower_bound', NULL, 'open', 'ammonia_cost_curves.lower_bound: unit to be established'),
  ('src_ammonia_cost_curves_2017', 'heads', NULL, 'open', 'ammonia_cost_curves.heads: unit to be established'),
  ('src_ammonia_cost_curves_2017', 'n_classes', NULL, 'open', 'ammonia_cost_curves.n_classes: unit to be established');

-- file: capri_data/sources/intermediate/ammonia/ammonia_technology_effects.parquet
CREATE TABLE src_ammonia_technology_effects (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    technology VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    reduction DOUBLE NOT NULL,
    PRIMARY KEY (region, activity, technology, "item")
);
COMMENT ON TABLE src_ammonia_technology_effects IS 'CAPRI''s emission reduction per region, activity, ammonia technology and item (p_reducEm* and p_ghgMiti entries), the intermediate tools/build/build_ammonia_technologies.py writes for build_n_cascade.py, build_ammonia_tech_model.py and build_manure_n2o.py (in capri_data/2017/abatement/ammonia until 8 November 2026).';
INSERT INTO value_units VALUES
  ('src_ammonia_technology_effects', 'reduction', NULL, 'open', 'ammonia_technology_effects.reduction: unit to be established');

-- file: capri_data/sources/intermediate/ammonia/ammonia_technology_effects_2017.parquet
CREATE TABLE src_ammonia_technology_effects_2017 (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    technology VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    reduction DOUBLE NOT NULL,
    PRIMARY KEY (region, activity, technology, "item")
);
COMMENT ON TABLE src_ammonia_technology_effects_2017 IS 'CAPRI''s emission reduction per region, activity, ammonia technology and item (p_reducEm* and p_ghgMiti entries), the intermediate tools/build/build_ammonia_technologies.py writes for build_n_cascade.py, build_ammonia_tech_model.py and build_manure_n2o.py (in capri_data/2017/abatement/ammonia until 8 November 2026). The base year''s (2017): for CAPREG''s 2017 animals (build_ammonia_technologies.py --year 2017; KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('src_ammonia_technology_effects_2017', 'reduction', NULL, 'open', 'ammonia_technology_effects.reduction: unit to be established');

-- file: capri_data/sources/raw/capri/results/market_base_1717/bilateral_dataout_2017.parquet
CREATE TABLE src_bilateral_dataout_2017 (
    r1 VARCHAR NOT NULL,
    r2 VARCHAR,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    UNIQUE (r1, r2, "item", product)
);
COMMENT ON TABLE src_bilateral_dataout_2017 IS 'CAPRI''s 2017 market data per pair of market regions (r2 empty for a region''s own items) and product, the items the bilateral market is built from, extracted from market_base_1717 (tools/build/build_bilateral_market.py).';
INSERT INTO value_units VALUES
  ('src_bilateral_dataout_2017', 'value', NULL, 'open', 'bilateral_dataout_2017.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/market_base_1717/biofuel_dataout_2017.parquet
CREATE TABLE src_biofuel_dataout_2017 (
    region VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, "item", product)
);
COMMENT ON TABLE src_biofuel_dataout_2017 IS 'CAPRI''s 2017 biofuel market items per market region and product, extracted from market_base_1717 (tools/build/build_biofuel_market.py).';
INSERT INTO value_units VALUES
  ('src_biofuel_dataout_2017', 'value', NULL, 'open', 'biofuel_dataout_2017.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/markmarket_greendeal_1730et_base_1717/bilateral_dataout_2030.parquet
CREATE TABLE src_bilateral_dataout_2030 (
    r1 VARCHAR NOT NULL,
    r2 VARCHAR,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    UNIQUE (r1, r2, "item", product)
);
COMMENT ON TABLE src_bilateral_dataout_2030 IS 'CAPRI''s 2030 reference market data per pair of market regions (r2 empty for a region''s own items) and product, extracted from markmarket_greendeal_1730et_base_1717 (tools/build/build_bilateral_market.py).';
INSERT INTO value_units VALUES
  ('src_bilateral_dataout_2030', 'value', NULL, 'open', 'bilateral_dataout_2030.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/markmarket_greendeal_1730et_base_1717/biofuel_dataout_2030.parquet
CREATE TABLE src_biofuel_dataout_2030 (
    region VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, "item", product)
);
COMMENT ON TABLE src_biofuel_dataout_2030 IS 'CAPRI''s 2030 reference biofuel market items per market region and product, extracted from markmarket_greendeal_1730et_base_1717 (tools/build/build_biofuel_market.py).';
INSERT INTO value_units VALUES
  ('src_biofuel_dataout_2030', 'value', NULL, 'open', 'biofuel_dataout_2030.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/res_2_1730greendeal_refdefaulta/fert_dist_dataout_2030.parquet
CREATE TABLE src_fert_dist_dataout_2030 (
    region VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, "item", product)
);
COMMENT ON TABLE src_fert_dist_dataout_2030 IS 'CAPRI''s 2030 reference fertiliser distribution items per region, extracted from res_2_1730greendeal_refdefaulta (tools/build/build_fert_dist_priors.py).';
INSERT INTO value_units VALUES
  ('src_fert_dist_dataout_2030', 'value', NULL, 'open', 'fert_dist_dataout_2030.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/res_2_1730greendeal_refdefaulta/npk_dataout_2030.parquet
CREATE TABLE src_npk_dataout_2030 (
    region VARCHAR NOT NULL,
    "item" VARCHAR,
    "row" VARCHAR NOT NULL,
    "col" VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    UNIQUE (region, "item", "row", "col")
);
COMMENT ON TABLE src_npk_dataout_2030 IS 'CAPRI''s 2030 reference nutrient (N, P, K) balance items per region (item empty for the region''s balance rows), extracted from res_2_1730greendeal_refdefaulta (tools/build/build_npk_balance_2030.py).';
INSERT INTO value_units VALUES
  ('src_npk_dataout_2030', 'value', NULL, 'open', 'npk_dataout_2030.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/res_2_1730greendeal_refdefaulta/yild_2030_ref.parquet
CREATE TABLE src_yild_2030_ref (
    capri_region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    yild_kg_ha DOUBLE NOT NULL,
    PRIMARY KEY (capri_region, activity)
);
COMMENT ON TABLE src_yild_2030_ref IS 'CAPRI''s 2030 reference yields YILD per region and activity, kg per ha, extracted from res_2_1730greendeal_refdefaulta (tools/build/build_plant_protection_cost.py).';
INSERT INTO value_units VALUES
  ('src_yild_2030_ref', 'yild_kg_ha', NULL, 'open', 'yild_2030_ref.yild_kg_ha: unit to be established');

-- file: capri_data/sources/raw/capri/results/res_2_1730greendeal_refdefaulta/capri_ref_levl_yild_2030_2017.parquet
CREATE TABLE src_capri_ref_levl_yild_2030_2017 (
    capri_region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    "year" BIGINT NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (capri_region, activity, "item", "year")
);
COMMENT ON TABLE src_capri_ref_levl_yild_2030_2017 IS 'CAPRI''s levels and yields (LEVL, YILD) per region and activity in 2017 and 2030 of the 2030 reference, extracted from res_2_1730greendeal_refdefaulta (CAPRI''s 2030 Green Deal baseline; its calibration run res_2_1730greendeal_refpol_endotech_all_inidefaulta until 9 November 2026) (tools/build/build_trajectory_capri_ref.py).';
INSERT INTO value_units VALUES
  ('src_capri_ref_levl_yild_2030_2017', 'value', NULL, 'open', 'capri_ref_levl_yild_2030_2017.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/res_2_1730greendeal_refdefaulta/prme_schemes_2030.parquet
CREATE TABLE src_prme_schemes_2030 (
    capri_region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    scheme VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (capri_region, activity, scheme)
);
COMMENT ON TABLE src_prme_schemes_2030 IS 'CAPRI''s 2030 reference premiums PRME per region, activity and scheme (the technology-factored rural-development schemes and DPTOTAL), extracted from res_2_1730greendeal_refdefaulta (CAPRI''s 2030 Green Deal baseline; its calibration run res_2_1730greendeal_refpol_endotech_all_inidefaulta until 9 November 2026) (tools/build/build_techn_mix_2030.py).';
INSERT INTO value_units VALUES
  ('src_prme_schemes_2030', 'value', NULL, 'open', 'prme_schemes_2030.value: unit to be established');

-- file: capri_data/sources/raw/capri/results/capreg/pesticide_data.parquet
CREATE TABLE src_pesticide_data (
    region VARCHAR NOT NULL REFERENCES capri_rall (code),
    col VARCHAR NOT NULL,
    "row" VARCHAR NOT NULL REFERENCES capri_pestsagg (code),
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, col, "row")
);
COMMENT ON TABLE src_pesticide_data IS 'CAPREG''s 2017 DATA(region, col, PESTOF..PESTOO, "Y") of capreg/res_17<CC>.gdx (DATA2), every column with a value: the crops'' applications (g per ha), the unit values (UVAG, UVAB: EUR per kg) and CAPREG''s aggregates and accounts; written and read back by tools/build/build_pesticides_2017.py (a build without capri_sources)';
INSERT INTO value_units VALUES
  ('src_pesticide_data', 'value', NULL, 'open', 'per column: g per ha for a crop, EUR per kg for UVAG and UVAB, CAPREG''s own units for its aggregates and accounts');

-- file: capri_data/sources/raw/capri/results/capreg/pesticide_max_damage.parquet
CREATE TABLE src_pesticide_max_damage (
    region VARCHAR NOT NULL REFERENCES capri_rall (code),
    activity VARCHAR NOT NULL REFERENCES capri_pact (code),
    item VARCHAR NOT NULL REFERENCES capri_pestsagg (code),
    technology VARCHAR NOT NULL CHECK (technology IN ('T', 'T1', 'T2')),
    max_damage DOUBLE NOT NULL,
    PRIMARY KEY (region, activity, item, technology)
);
COMMENT ON TABLE src_pesticide_max_damage IS 'CAPREG''s p_pestPar(region, crop, aggregate, technology, "maxDamage") of capreg/pmppar_17<CC>.gdx, written and read back by tools/build/build_pesticides_2017.py';
INSERT INTO value_units VALUES
  ('src_pesticide_max_damage', 'max_damage', 'U_ratio', 'capri', 'p_pestPar(..., "maxDamage"), the share of the yield lost without the aggregate');

-- file: capri_data/sources/raw/capri/results/sim_ini_21730/pesticide_cal_items.parquet
CREATE TABLE src_pesticide_cal_items (
    region VARCHAR NOT NULL REFERENCES capri_rall (code),
    col VARCHAR NOT NULL,
    "row" VARCHAR NOT NULL,
    year VARCHAR NOT NULL CHECK (year IN ('BAS', 'CAL', 'TRD', 'Y')),
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, col, "row", year)
);
COMMENT ON TABLE src_pesticide_cal_items IS 'sim_ini_21730''s DATA items the 2030 pesticide calibration reads (the reference export): the crops'' rows (yields, nutrients) and the unit values UVAG at "BAS" and "Y", the producer prices PPRI at "BAS" and "CAL", the balance items GROF, LOSF, SEDF, SEDM at "TRD" (and GROF, LOSF, SEDF at "Y"); written and read back by tools/build/build_pesticide_calibration_2030.py';
INSERT INTO value_units VALUES
  ('src_pesticide_cal_items', 'value', NULL, 'open', 'per item, CAPRI''s DATA units (yields per ha, unit values EUR per t, balances 1000 t)');

-- file: capri_data/sources/raw/capri/results/sim_ini_21730/crop_nut_need_mult_fact_techn.parquet
CREATE TABLE src_crop_nut_need_mult_fact_techn (
    region VARCHAR NOT NULL REFERENCES capri_rall (code),
    fnut VARCHAR NOT NULL CHECK (fnut IN ('NITF', 'PHOF', 'POTF')),
    technology VARCHAR NOT NULL CHECK (technology IN ('T', 'T1', 'T2')),
    mult DOUBLE NOT NULL CHECK (mult > 0),
    PRIMARY KEY (region, fnut, technology)
);
COMMENT ON TABLE src_crop_nut_need_mult_fact_techn IS 'sim_ini_21730''s v_cropNutNeedMultFact(region, FNUT, technology), the fertiliser calibration''s need multipliers per technology (the reference export), written and read back by tools/build/build_pesticide_calibration_2030.py';
INSERT INTO value_units VALUES
  ('src_crop_nut_need_mult_fact_techn', 'mult', 'U_ratio', 'capri', 'v_cropNutNeedMultFact.L, a factor on the crops'' nutrient need');

-- file: capri_data/sources/raw/capri/results/sim_ini_21730/oms.parquet
CREATE TABLE src_oms (code VARCHAR PRIMARY KEY);
COMMENT ON TABLE src_oms IS 'sim_ini_21730''s set OMS(OM), "Goods with balances in the supply model" (sets.gms l. 5143), its elements, written and read back by tools/build/build_pesticide_calibration_2030.py';

-- file: capri_data/sources/raw/capri/results/sim_ini_21730/necr_items.parquet
CREATE TABLE src_necr_items (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    col VARCHAR NOT NULL CHECK (col IN ('LEVL', 'OCRO', 'LEVL_1', 'LEVL_2')),
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, col)
);
COMMENT ON TABLE src_necr_items IS 'sim_ini_21730''s DATA(RU, "NECR", col, "Y") of the regional units (the reference export): the level, the output OCRO per ha and the level''s split by use (LEVL_1 the area for fuel bioenergy, LEVL_2 the rest); written and read back by tools/build/build_necr_2030.py';
INSERT INTO value_units VALUES
  ('src_necr_items', 'value', NULL, 'open', 'per column: 1000 ha for LEVL, LEVL_1, LEVL_2; CAPRI''s value units per ha for OCRO');

-- file: capri_data/sources/raw/capri/results/sim_ini_21730/carbon_balance_simini.parquet
CREATE TABLE src_carbon_balance_simini (
    symbol VARCHAR NOT NULL,
    d0 VARCHAR NOT NULL,
    d1 VARCHAR,
    d2 VARCHAR,
    d3 VARCHAR,
    value DOUBLE NOT NULL
);
COMMENT ON TABLE src_carbon_balance_simini IS 'sim_ini_21730''s symbols the carbon balance reads (the reference export, labels upper case): CAPRI''s code tables after reports/def_cbalance.gms (p_shareCPFA1, p_shareAmmAcids, p_carbonContAA, p_sharFAEE, p_shareFattyAcids, p_carbonContFA, p_youngAnimWeight), the century model''s p_cSeqSlope, p_dSOC, p_cInput, IPCC 2006 table 11.2 (ipcc11_2), p_NemiDAT''s N TypeShare and Runoff (region, activity, item, system) and DATA at Y (region, col, row: DRMA, ENNE and the crops'' LEVL, STRA and main outputs); written and read back by tools/build/build_carbon_balance.py';
INSERT INTO value_units VALUES
  ('src_carbon_balance_simini', 'value', NULL, 'open', 'per symbol: CAPRI''s units (percent for the composition tables, t C per ha for the century options, kg per ha for the yields, 1000 ha for the levels)');

-- file: capri_data/sources/raw/capri/dat/envind/ccEfa.parquet
CREATE TABLE src_ccefa (
    region VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region)
);
COMMENT ON TABLE src_ccefa IS 'CAPRI''s p_ccEfa(rall) of dat/envind/ccEfa.gdx: the area declared as catch crops under the ecological focus areas of 2015 (envind/cover_crops.gms l. 325-329), every record of the project lead''s file of 28 November 2026 (134 records, read with the GDX library, values as stored); written and read back by tools/build/build_carbon_balance.py (the winter cover''s initial share)';
INSERT INTO value_units VALUES
  ('src_ccefa', 'value', NULL, 'open', '1000 ha (cover_crops.gms l. 325: in 1000 ha)');

-- file: capri_data/sources/raw/capri/results/capreg/carbon_balance_2017.parquet
CREATE TABLE src_carbon_balance_2017 (
    region VARCHAR NOT NULL,
    item VARCHAR NOT NULL CHECK (item IN ('CRESID', 'INPGRA', 'INPAPP', 'UAAR')),
    row VARCHAR NOT NULL CHECK (row IN ('CARB', 'LEVL')),
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, item)
);
COMMENT ON TABLE src_carbon_balance_2017 IS 'CAPREG''s DATA2(region, item, row, "Y") of res_17<CC>.gdx: the residues'', grazing animals'' and applied manure''s carbon (CARB, 1000 t C) and the UAA (LEVL, 1000 ha), the base of reports/calc_cbalance.gms l. 215-234; written and read back by tools/build/build_carbon_balance.py';
INSERT INTO value_units VALUES
  ('src_carbon_balance_2017', 'value', NULL, 'open', '1000 t C (CARB); 1000 ha (UAAR LEVL)');

-- file: capri_data/sources/raw/capri/dat/envind/nvz_area.parquet
CREATE TABLE src_nvz_area (
    region VARCHAR NOT NULL,
    nvz VARCHAR NOT NULL,
    landuse VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, nvz, landuse)
);
COMMENT ON TABLE src_nvz_area IS 'CAPRI''s p_nvzArea(RALL, nvzType, LUType) of dat/envind/nvz.gdx (envind/bufferStrips.gms l. 1584): the areas in and outside the nitrate vulnerable zones by land use, every record of the project lead''s file of 28 November 2026 (989 records, read with the GDX library, values as stored); written and read back by tools/build/build_buffer_strip_options.py';
INSERT INTO value_units VALUES
  ('src_nvz_area', 'value', 'U_1000ha', 'capri', 'the area of the land use in or outside the zones');

-- file: capri_data/sources/raw/capri/dat/envind/nvz_slope_types.parquet
CREATE TABLE src_nvz_slope_types (
    region VARCHAR NOT NULL,
    nvz VARCHAR NOT NULL,
    landuse VARCHAR NOT NULL,
    slope VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, nvz, landuse, slope)
);
COMMENT ON TABLE src_nvz_slope_types IS 'CAPRI''s p_slopeTypes(RALL, nvzType, LUType, slopeType) of dat/envind/nvz.gdx (envind/bufferStrips.gms l. 1584, read as p_slopeShares): the slope classes'' shares (below and above 12%), every record of the project lead''s file of 28 November 2026 (1,918 records); written and read back by tools/build/build_buffer_strip_options.py';
INSERT INTO value_units VALUES
  ('src_nvz_slope_types', 'value', 'U_ratio', 'capri', 'the slope class''s share of the land use''s area');

-- file: capri_data/sources/raw/capri/dat/envind/water_meters_per_ha.parquet
CREATE TABLE src_water_meters_per_ha (
    region VARCHAR NOT NULL,
    water VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, water)
);
COMMENT ON TABLE src_water_meters_per_ha IS 'CAPRI''s p_waterTMeters(rall, waterType) of dat/envind/waterMetersPerHa.gdx (envind/bufferStrips.gms l. 1594): the average metres of water course and of stagnant water per ha of UAA, every record of the project lead''s file of 28 November 2026 (458 records); written and read back by tools/build/build_buffer_strip_options.py';
INSERT INTO value_units VALUES
  ('src_water_meters_per_ha', 'value', 'U_mPerHa', 'capri', 'metres bordering the water type per ha of UAA');

-- file: capri_data/sources/raw/capri/dat/envind/soc_data.parquet
CREATE TABLE src_soc_data (
    region VARCHAR NOT NULL,
    cols VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, cols)
);
COMMENT ON TABLE src_soc_data IS 'CAPRI''s p_socData(rall, cols) of dat/envind/soc_data.gdx (envind/bufferStrips.gms l. 1879, landscape.gms, grassMiti.gms, biochar.gms): the soil organic carbon of the crop land, the grassland and the UAA, every record of the project lead''s file of 28 November 2026 (716 records); written and read back by tools/build/build_buffer_strip_options.py';
INSERT INTO value_units VALUES
  ('src_soc_data', 'value', 'U_TonPerHa', 'capri', 't C per ha (bufferStrips.gms l. 1878: "soil organic carbon in tons per ha")');

-- file: capri_data/sources/raw/capri/results/sim_ini_21730/mitigation_options_simini.parquet
CREATE TABLE src_mitigation_options_simini (
    region VARCHAR NOT NULL,
    cols VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, cols)
);
COMMENT ON TABLE src_mitigation_options_simini IS 'sim_ini_21730''s DATA(region, UAAR | arbAct | GRSACT, LEVL, Y) (the reference export, labels upper case): the UAA, the arable and the grassland activities'' levels the mitigation options'' statements read (envind/bufferStrips.gms l. 1919-1922, biochar.gms l. 32-47 with ARAB by policy/define_greening_limits.gms l. 105; grassMiti.gms l. 35-39); written and read back by tools/build/build_buffer_strip_options.py';
INSERT INTO value_units VALUES
  ('src_mitigation_options_simini', 'value', 'U_1000ha', 'capri', 'the level at Y');

-- file: capri_data/sources/raw/capri/results/sim_ini_21730/grof_n_inputs_simini.parquet
CREATE TABLE src_grof_n_inputs_simini (
    region VARCHAR NOT NULL,
    item VARCHAR NOT NULL CHECK (item IN ('NMIN', 'NMAN')),
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, item)
);
COMMENT ON TABLE src_grof_n_inputs_simini IS 'sim_ini_21730''s DATA(region, GROF, NMIN | NMAN, Y) (the reference export): the mineral and the manure N the landscape features'' statements weight the buffer strips'' effects with (envind/landscape.gms l. 251-279); written and read back by tools/build/build_landscape_options.py';
INSERT INTO value_units VALUES
  ('src_grof_n_inputs_simini', 'value', 'U_1000t', 'capri', 'the N at Y, 1000 t N');

-- file: capri_data/sources/raw/capri/dat/envind/landscape_nuts2.parquet
CREATE TABLE src_landscape_nuts2 (
    region VARCHAR NOT NULL,
    featchar VARCHAR NOT NULL CHECK (featchar IN ('woody', 'grassy', 'wet', 'stony')),
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, featchar)
);
COMMENT ON TABLE src_landscape_nuts2 IS 'CAPRI''s p_featCharShares0(rall, FeatChar) of dat/envind/landscape_nuts2.gdx (envind/landscape.gms l. 55-58): the shares of the UAA under woody, grassy, wet and stony landscape features per NUTS 2 region, every record of the project lead''s file of 28 November 2026 (734 records); written and read back by tools/build/build_landscape_options.py';
INSERT INTO value_units VALUES
  ('src_landscape_nuts2', 'value', 'U_percent', 'capri', '% of the UAA');

-- file: capri_data/sources/raw/capri/dat/envind/klsrp_factors_nuts2_crop.parquet
CREATE TABLE src_klsrp_factors_nuts2_crop (
    region VARCHAR NOT NULL,
    crop VARCHAR NOT NULL,
    dim VARCHAR NOT NULL,
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, crop, dim)
);
COMMENT ON TABLE src_klsrp_factors_nuts2_crop IS 'CAPRI''s p_KLSRP(RALL, COLS, klsrpdim) of dat/envind/KLSRP_factors_NUTS2_crop.gdx (reports/def_cbalance.gms l. 1517): KLSR, KLSRP and P per NUTS 2 region and crop, every record of the project lead''s file of 28 November 2026 (23,110 records, read with the GDX library, values as stored); written and read back by tools/build/build_soil_erosion_factors.py';
INSERT INTO value_units VALUES
  ('src_klsrp_factors_nuts2_crop', 'value', NULL, 'open', 'KLSR, KLSRP: t per ha and year (def_cbalance.gms l. 1502); P: a factor');

-- file: capri_data/sources/raw/capri/results/res_2_1730greendeal_refdefaulta/feed_bulk_prices.parquet
CREATE TABLE src_feed_bulk_prices (
    region VARCHAR NOT NULL,
    item VARCHAR NOT NULL CHECK (item IN ('UVAG', 'UvagE', 'PSHW')),
    product VARCHAR NOT NULL CHECK (product IN ('FCER', 'FPRO', 'FENE', 'FMIL', 'FOTH')),
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, item, product)
);
COMMENT ON TABLE src_feed_bulk_prices IS 'CAPRI''s 2030 Green Deal reference''s purchased feed bulk prices at 2030, national rows (region <MS>000000 and TUR) of dataOut(region, "", UVAG | UvagE | PSHW, bulk, 2030) (the raw set nuvolaTeam/capri-mod-raw, capri/results/capmod/res_2_1730greendeal_refdefaulta/dataOut), written and read back by tools/build/build_feed_bulk_prices_2030.py (capri_feed_bulk_prices_2030.csv; KNOWN_ISSUES K268)';
INSERT INTO value_units VALUES
  ('src_feed_bulk_prices', 'value', 'U_EuPerTon', 'capri', 'CAPRI dataOut(region, "", item, bulk, 2030): EUR per t');

-- file: capri_data/sources/raw/capri/results/baseline/results_1770/captrd_series_levl_yild.parquet
CREATE TABLE src_captrd_series_levl_yild (
    capri_region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    item VARCHAR NOT NULL CHECK (item IN ('LEVL', 'YILD')),
    position VARCHAR NOT NULL CHECK (position IN ('BASM', 'series')),
    year INTEGER NOT NULL CHECK (year IN (2017, 2030, 2040, 2050)),
    value DOUBLE NOT NULL,
    PRIMARY KEY (capri_region, activity, item, year)
);
COMMENT ON TABLE src_captrd_series_levl_yild IS 'CAPRI''s trend projection CAPTRD, results_1770 (base 2017): p_result(region, activity, LEVL | YILD, 2030 | 2040 | 2050, "series"), the final reconciled trend, and its base mean p_result(..., "BASM") as the base year''s (year 2017; the same in every simulation year; CAPRI''s 2017 results); CAPRI''s regions (eight characters) of the model''s countries, the activities the trajectories carry and the crops of CAPRI''s land aggregates (the raw set nuvolaTeam/capri-mod-raw, capri/results/baseline/results_1770/p_result), written and read back by tools/build/build_captrd_trajectory.py (capri_data/scenarios/captrd_2030; KNOWN_ISSUES K270)';
INSERT INTO value_units VALUES
  ('src_captrd_series_levl_yild', 'year', NULL, 'open', 'a calendar year, not a quantity'),
  ('src_captrd_series_levl_yild', 'value', NULL, 'open', 'CAPRI p_result series: LEVL in CAPRI''s activity units (1000 ha, 1000 heads), YILD in CAPRI''s yield units per activity');

-- file: capri_data/sources/raw/capri/results/res_2_1730greendeal_refdefaulta/activity_toou_2030.parquet
CREATE TABLE src_activity_toou_2030 (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    item VARCHAR NOT NULL CHECK (item IN ('LEVL', 'TOOU')),
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, activity, item)
);
COMMENT ON TABLE src_activity_toou_2030 IS 'CAPRI''s 2030 Green Deal reference''s levels and total output per animal activity, dataOut(region, "", activity, LEVL | TOOU, 2030) of the model''s regional units and CAPRI''s animal activities (the raw set nuvolaTeam/capri-mod-raw, capri/results/capmod/res_2_1730greendeal_refdefaulta/dataOut); written by tools/build/build_livestock_output_value_2030.py --download, read by it (KNOWN_ISSUES K273)';
INSERT INTO value_units VALUES
  ('src_activity_toou_2030', 'value', NULL, 'open', 'CAPRI dataOut(region, "", activity, item, 2030): LEVL in 1000 heads of the activity, TOOU in EUR per unit of level (2030 money)');

-- file: capri_data/sources/raw/capri/results/res_2_1730greendeal_refdefaulta/young_animal_prices.parquet
CREATE TABLE src_young_animal_prices (
    region VARCHAR NOT NULL,
    item VARCHAR NOT NULL CHECK (item IN ('UVAG', 'PPRI', 'PSHW', 'UvagE')),
    product VARCHAR NOT NULL,
    year VARCHAR NOT NULL CHECK (year IN ('BAS', '2030')),
    value DOUBLE NOT NULL,
    PRIMARY KEY (region, item, product, year)
);
COMMENT ON TABLE src_young_animal_prices IS 'CAPRI''s 2030 Green Deal reference''s young-animal prices, national rows (region <MS>000000 and TUR) of dataOut(region, "", UVAG | PPRI | PSHW | UvagE, xxOmYani, BAS | 2030) (the raw set nuvolaTeam/capri-mod-raw, capri/results/capmod/res_2_1730greendeal_refdefaulta/dataOut), written and read back by tools/build/build_young_animal_prices_2030.py (capri_young_animal_prices_2030.csv; KNOWN_ISSUES K267)';
INSERT INTO value_units VALUES
  ('src_young_animal_prices', 'value', 'U_EuPerHd', 'capri', 'CAPRI dataOut(region, "", item, young animal, year): EUR per head');

-- file: capri_data/sources/raw/capri/results/simini/sim_ini_21730/animal_days.parquet
CREATE TABLE src_animal_days (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    year VARCHAR NOT NULL CHECK (year IN ('BAS', '2030')),
    value DOUBLE NOT NULL CHECK (value > 0),
    PRIMARY KEY (region, activity, year)
);
COMMENT ON TABLE src_animal_days IS 'CAPRI''s production days of its animal activities at the base year and at the 2030 simulation start, sim_ini_21730''s DATA(region, MAACT, "DAYS", BAS | Y) (the raw set nuvolaTeam/capri-mod-raw, capri/results/simini/sim_ini_21730/DATA), CAPRI''s regions of the model''s countries; written by tools/build/build_animal_days.py (--download), which writes from it the model''s inputs of the years, supply/animal_days_2017.csv (BAS) and animal_days_2030.csv (Y), for the results'' herd LEVL x DAYS / 365 (capri_mod/supply/herd.py; KNOWN_ISSUES K271)';
INSERT INTO value_units VALUES
  ('src_animal_days', 'value', NULL, 'open', 'days per year an animal of the activity stands (CAPRI''s DAYS)');

-- file: capri_data/sources/raw/capri/results/sim_ini_21730/onfarm_items.parquet
CREATE TABLE src_onfarm_items (
    ms VARCHAR NOT NULL,
    item VARCHAR NOT NULL CHECK (item IN ('GROF', 'LOSF', 'SEDF', 'SEDM')),
    product VARCHAR NOT NULL,
    year VARCHAR NOT NULL CHECK (year IN ('BAS', 'TRD', 'Y')),
    value DOUBLE NOT NULL,
    PRIMARY KEY (ms, item, product, year)
);
COMMENT ON TABLE src_onfarm_items IS 'CAPRI''s member states'' gross production, losses and seed of its outputs (O but straw), sim_ini_21730''s DATA(MS, GROF | LOSF | SEDF | SEDM, O, BAS | TRD | Y) (the raw set nuvolaTeam/capri-mod-raw, capri/results/simini/sim_ini_21730/DATA), written and read back by tools/build/build_onfarm_share.py (onfarm_share_2017.csv, onfarm_share_2030.csv; KNOWN_ISSUES K213, K265)';
INSERT INTO value_units VALUES
  ('src_onfarm_items', 'value', 'U_1000t', 'capri', 'CAPRI DATA(MS, item, O, year): 1000 t');
