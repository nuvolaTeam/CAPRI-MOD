-- The mitigation options of the regional models: CAPRI's active technologies, the fertiliser options and their side
-- effects, the animal options (genetics, low-N feed, feed supplements), the winter cover option, the feed nutrient
-- contents and CAPRI's milk yield trends. Units in value_units (99_rules.sql); 'open' where no builder or CAPRI file
-- states one.

-- file: capri_data/2017/abatement/active_technologies.csv
CREATE TABLE active_technologies (
    "group" VARCHAR NOT NULL CHECK ("group" IN ('Amm', 'Fert', 'Feed', 'Carb', 'Other')),
    technology VARCHAR PRIMARY KEY,
    source VARCHAR NOT NULL
);
COMMENT ON TABLE active_technologies IS 'CAPRI''s activeTech of its Green Deal reference (gams/pol_input/greendeal/refpol_endotech_all_sup.gms; tools/build/build_active_technologies.py)';

-- file: capri_data/2017/abatement/fert_options_jul15.csv
CREATE TABLE fert_options_jul15 (
    region VARCHAR NOT NULL REFERENCES capri_rall (code),     -- a member state, or a unit for VRT_SRUC and VRT_KTBL
    option VARCHAR NOT NULL CHECK (option IN ('FERTTIME', 'NITR_INH', 'PRECFARM', 'VARRTECH_X', 'VRT_H', 'VRT_KTBL',
                                              'VRT_L', 'VRT_M', 'VRT_SRUC')),
    costParLin DOUBLE CHECK (costParLin > 0),
    costParSqr DOUBLE,
    pmpParSqr DOUBLE,
    revenue DOUBLE,
    relSubs0 DOUBLE CHECK (relSubs0 >= 0),
    relSubs1 DOUBLE CHECK (relSubs1 >= relSubs0),
    IniShare DOUBLE CHECK (IniShare BETWEEN 0 AND 1),
    MaxShare DOUBLE NOT NULL CHECK (MaxShare > 0 AND MaxShare <= 1),
    QEmitt DOUBLE CHECK (QEmitt > 0),
    QEmitt_noc DOUBLE NOT NULL CHECK (QEmitt_noc > 0),
    PRIMARY KEY (region, option)
);
COMMENT ON TABLE fert_options_jul15 IS 'CAPRI''s fertiliser mitigation options p_ghgMiti (cropMiti) of its July 2015 calibration file, national and, for the farm-size cost curves, regional (envind/ghgMiti.gms; tools/build/build_fert_options_jul15.py)';
INSERT INTO value_units VALUES
  ('fert_options_jul15', 'costParLin', NULL, 'open', 'p_ghgMiti costParLin'),
  ('fert_options_jul15', 'costParSqr', NULL, 'open', 'p_ghgMiti costParSqr'),
  ('fert_options_jul15', 'pmpParSqr', NULL, 'open', 'p_ghgMiti pmpParSqr'),
  ('fert_options_jul15', 'revenue', NULL, 'open', 'p_ghgMiti revenue'),
  ('fert_options_jul15', 'relSubs0', 'U_ratio', 'builder', 'subsidy at the initial share relative to costParLin'),
  ('fert_options_jul15', 'relSubs1', 'U_ratio', 'builder', 'subsidy at the maximum share relative to costParLin'),
  ('fert_options_jul15', 'IniShare', 'U_ratio', 'capri', 'p_ghgMiti IniShare, share of the activity'),
  ('fert_options_jul15', 'MaxShare', 'U_ratio', 'capri', 'p_ghgMiti MaxShare, share of the activity'),
  ('fert_options_jul15', 'QEmitt', NULL, 'open', 'p_ghgMiti QEmitt, emission factor with the option'),
  ('fert_options_jul15', 'QEmitt_noc', NULL, 'open', 'p_ghgMiti QEmitt of NOC, the emission factor without option');

-- file: capri_data/2017/abatement/fert_side_effects.csv
CREATE TABLE fert_side_effects (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    technology VARCHAR NOT NULL CHECK (technology IN ('NITR_INH', 'NITR_INH_MAN', 'FERTTIME_MAN')),
    item VARCHAR NOT NULL CHECK (item IN ('N2OSYN', 'NH3SYN', 'NOXSYN', 'NH3APP', 'N2OAPP', 'NOXAPP', 'NO3SLEA',
                                          'NO3SRUN', 'NO3MLEA', 'NO3MRUN')),
    value DOUBLE NOT NULL CHECK (value > -1 AND value < 1),
    capri_region VARCHAR NOT NULL,   -- the CAPRI region the value is from, or '<country> median' (rule below)
    PRIMARY KEY (region, technology, item)
);
COMMENT ON TABLE fert_side_effects IS 'CAPRI''s literature-review side effects p_litRevFertTechs of the inhibitors and of fertiliser timing on applied manure (FERTTIME_MAN: FERTTIME on N2OMAN, envind/ghgMiti.gms l. 126-141), weighted as envind/ghgMiti.gms l. 552-565 (tools/build/build_fert_side_effects.py) The manure options weighted by the base year''s animals, data(rs, maact, MANN x LEVL, bas), as CAPRI''s (KNOWN_ISSUES K261; the 2030 run''s until 5 December 2026).';
INSERT INTO value_units VALUES ('fert_side_effects', 'value', 'U_ratio', 'builder', 'relative change of the emission factor per kg N with the option');

-- rule: a side effect's source is a CAPRI region, or the median over a country's CAPRI regions (the builder's
-- registered rule for units CAPRI's file does not carry: NUTS 2016 splits, Norway)
SELECT region, capri_region FROM fert_side_effects
WHERE capri_region NOT IN (SELECT code FROM capri_rall)
  AND NOT (capri_region LIKE '% median' AND length(capri_region) = 9 AND substr(capri_region, 1, 2) = substr(region, 1, 2));

-- file: capri_data/2017/abatement/mitigation/p_nutCont.csv
CREATE TABLE p_nutCont (
    feed VARCHAR NOT NULL,
    nutrient VARCHAR NOT NULL,
    value DOUBLE NOT NULL CHECK (value >= 0),
    PRIMARY KEY (feed, nutrient)
);
COMMENT ON TABLE p_nutCont IS 'CAPRI''s feed nutrient contents p_nutCont (tools/build/build_mitigation_inputs.py)';
INSERT INTO value_units VALUES ('p_nutCont', 'value', NULL, 'open', 'per nutrient its own unit (energy, protein, dry matter, amino acids)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/abatement/mitigation/trends_milk_yield_2030.csv
CREATE TABLE trends_milk_yield_2030 (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL REFERENCES capri_pact (code) CHECK (activity IN ('DCOL', 'DCOH')),
    milk_yield_kg DOUBLE NOT NULL CHECK (milk_yield_kg > 0),
    PRIMARY KEY (region, activity)
);
COMMENT ON TABLE trends_milk_yield_2030 IS 'CAPRI''s 2030 milk yields of its trend projection per CAPRI region and dairy activity (tools/build/build_mitigation_inputs.py). The 2030 run''s (capri_data/2017/abatement/mitigation/trends_milk_yield_1730.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES ('trends_milk_yield_2030', 'milk_yield_kg', 'U_kgperhd', 'builder', 'milk per cow and year');

-- file: capri_data/baselines/capri_greendeal_ref/1730/abatement/mitigation/winter_cover_option_2030.csv
CREATE TABLE winter_cover_option_2030 (
    region VARCHAR PRIMARY KEY REFERENCES regional_units (region),
    capri_region VARCHAR NOT NULL REFERENCES capri_rall (code),
    uaar_kha DOUBLE NOT NULL CHECK (uaar_kha > 0),
    ini_share DOUBLE NOT NULL CHECK (ini_share BETWEEN 0 AND 1),
    max_share DOUBLE NOT NULL CHECK (max_share >= ini_share AND max_share <= 1),
    cost_lin_eur_ha DOUBLE NOT NULL CHECK (cost_lin_eur_ha >= 0),
    subs0 DOUBLE NOT NULL,
    subs1 DOUBLE NOT NULL,
    pmp_sqr DOUBLE NOT NULL CHECK (pmp_sqr > 0),
    pmp_lin DOUBLE NOT NULL,
    "case" INTEGER NOT NULL CHECK ("case" IN (1, 2, 3)),
    ini_share_capri DOUBLE NOT NULL CHECK (ini_share_capri BETWEEN 0 AND 1),
    max_share_capri DOUBLE NOT NULL CHECK (max_share_capri >= ini_share_capri AND max_share_capri <= 1),
    subs0_capri DOUBLE NOT NULL,
    subs1_capri DOUBLE NOT NULL,
    pmp_sqr_capri DOUBLE NOT NULL CHECK (pmp_sqr_capri >= 0),
    costsaving0_eur_ha DOUBLE,
    pmp_lin_capri DOUBLE NOT NULL,
    case_capri VARCHAR NOT NULL CHECK (case_capri IN ('1', '2', '3', 'none'))
);
COMMENT ON TABLE winter_cover_option_2030 IS 'CAPRI''s winter cover option v_Miti(CATC, WinterCov, CO2SEQ) and its calibrated cost curve (cover_crops.gms l. 550-700; tools/build/build_winter_cover_option.py) The 2030 run''s (capri_data/2017/abatement/mitigation/winter_cover_option.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('winter_cover_option_2030', 'uaar_kha', 'U_1000ha', 'builder', 'CAPRI''s UAAR'),
  ('winter_cover_option_2030', 'ini_share', 'U_ratio', 'capri', 'IniShare, share of UAAR'),
  ('winter_cover_option_2030', 'max_share', 'U_ratio', 'capri', 'MaxShare, share of UAAR'),
  ('winter_cover_option_2030', 'cost_lin_eur_ha', 'U_EuPerHa', 'builder', 'costParLin per ha of UAAR'),
  ('winter_cover_option_2030', 'subs0', 'U_EuPerHa', 'builder', 'Subs0 = relSubs0 x costParLin'),
  ('winter_cover_option_2030', 'subs1', 'U_EuPerHa', 'builder', 'Subs1 = relSubs1 x costParLin'),
  ('winter_cover_option_2030', 'pmp_sqr', 'U_EuPerHa', 'builder', 'pmpParSqr per unit of the share squared, per ha of UAAR'),
  ('winter_cover_option_2030', 'pmp_lin', 'U_EuPerHa', 'builder', 'pmpParLin per unit of the share, per ha of UAAR'),
  ('winter_cover_option_2030', 'case', NULL, 'open', 'the calibration case of cover_crops.gms (a category, no unit)'),
  ('winter_cover_option_2030', 'ini_share_capri', 'U_ratio', 'capri', 'CAPRI''s IniShare max(p_catchCropShSAPM, p_ccEfa), share of UAAR (cover_crops.gms l. 349; supply.catc_option_cal capri, K235)'),
  ('winter_cover_option_2030', 'max_share_capri', 'U_ratio', 'capri', 'MaxShare at least CAPRI''s IniShare (l. 382-384)'),
  ('winter_cover_option_2030', 'subs0_capri', 'U_EuPerHa', 'builder', 'Subs0 at CAPRI''s IniShare'),
  ('winter_cover_option_2030', 'subs1_capri', 'U_EuPerHa', 'builder', 'Subs1 at CAPRI''s IniShare'),
  ('winter_cover_option_2030', 'pmp_sqr_capri', 'U_EuPerHa', 'builder', 'pmpParSqr at CAPRI''s IniShare'),
  ('winter_cover_option_2030', 'costsaving0_eur_ha', 'U_EuPerHa', 'capri', 'costsaving0: CAPRI''s jul15 ini run''s v_Miti.m(CATC, WinterCov, CO2SEQ) / UAAR over the deflator (l. 732-739)'),
  ('winter_cover_option_2030', 'pmp_lin_capri', 'U_EuPerHa', 'builder', 'pmpParLin at CAPRI''s IniShare plus costsaving0 (l. 740-744)'),
  ('winter_cover_option_2030', 'case_capri', NULL, 'open', 'the calibration case at CAPRI''s IniShare (none: no room above it)');

-- file: capri_data/2017/abatement/mitigation/winter_cover_option_2017.csv
CREATE TABLE winter_cover_option_2017 (
    region VARCHAR PRIMARY KEY REFERENCES regional_units (region),
    capri_region VARCHAR NOT NULL REFERENCES capri_rall (code),
    uaar_kha DOUBLE NOT NULL CHECK (uaar_kha > 0),
    ini_share DOUBLE NOT NULL CHECK (ini_share BETWEEN 0 AND 1),
    max_share DOUBLE NOT NULL CHECK (max_share >= ini_share AND max_share <= 1),
    cost_lin_eur_ha DOUBLE NOT NULL CHECK (cost_lin_eur_ha >= 0),
    subs0 DOUBLE NOT NULL,
    subs1 DOUBLE NOT NULL,
    pmp_sqr DOUBLE NOT NULL CHECK (pmp_sqr > 0),
    pmp_lin DOUBLE NOT NULL,
    "case" INTEGER NOT NULL CHECK ("case" IN (1, 2, 3)),
    ini_share_capri DOUBLE NOT NULL CHECK (ini_share_capri BETWEEN 0 AND 1),
    max_share_capri DOUBLE NOT NULL CHECK (max_share_capri >= ini_share_capri AND max_share_capri <= 1),
    subs0_capri DOUBLE NOT NULL,
    subs1_capri DOUBLE NOT NULL,
    pmp_sqr_capri DOUBLE NOT NULL CHECK (pmp_sqr_capri >= 0),
    costsaving0_eur_ha DOUBLE,
    pmp_lin_capri DOUBLE NOT NULL,
    case_capri VARCHAR NOT NULL CHECK (case_capri IN ('1', '2', '3', 'none'))
);
COMMENT ON TABLE winter_cover_option_2017 IS 'CAPRI''s winter cover option v_Miti(CATC, WinterCov, CO2SEQ) and its calibrated cost curve (cover_crops.gms l. 550-700; tools/build/build_winter_cover_option.py) The base year''s (2017): initial share 0 (CAPRI''''s eps at BAS), the base year''''s cost and CAPREG''''s 2017 levels (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('winter_cover_option_2017', 'uaar_kha', 'U_1000ha', 'builder', 'CAPRI''s UAAR'),
  ('winter_cover_option_2017', 'ini_share', 'U_ratio', 'capri', 'IniShare, share of UAAR'),
  ('winter_cover_option_2017', 'max_share', 'U_ratio', 'capri', 'MaxShare, share of UAAR'),
  ('winter_cover_option_2017', 'cost_lin_eur_ha', 'U_EuPerHa', 'builder', 'costParLin per ha of UAAR'),
  ('winter_cover_option_2017', 'subs0', 'U_EuPerHa', 'builder', 'Subs0 = relSubs0 x costParLin'),
  ('winter_cover_option_2017', 'subs1', 'U_EuPerHa', 'builder', 'Subs1 = relSubs1 x costParLin'),
  ('winter_cover_option_2017', 'pmp_sqr', 'U_EuPerHa', 'builder', 'pmpParSqr per unit of the share squared, per ha of UAAR'),
  ('winter_cover_option_2017', 'pmp_lin', 'U_EuPerHa', 'builder', 'pmpParLin per unit of the share, per ha of UAAR'),
  ('winter_cover_option_2017', 'case', NULL, 'open', 'the calibration case of cover_crops.gms (a category, no unit)'),
  ('winter_cover_option_2017', 'ini_share_capri', 'U_ratio', 'capri', 'CAPRI''s IniShare max(p_catchCropShSAPM, p_ccEfa), share of UAAR (cover_crops.gms l. 349; supply.catc_option_cal capri, K235)'),
  ('winter_cover_option_2017', 'max_share_capri', 'U_ratio', 'capri', 'MaxShare at least CAPRI''s IniShare (l. 382-384)'),
  ('winter_cover_option_2017', 'subs0_capri', 'U_EuPerHa', 'builder', 'Subs0 at CAPRI''s IniShare'),
  ('winter_cover_option_2017', 'subs1_capri', 'U_EuPerHa', 'builder', 'Subs1 at CAPRI''s IniShare'),
  ('winter_cover_option_2017', 'pmp_sqr_capri', 'U_EuPerHa', 'builder', 'pmpParSqr at CAPRI''s IniShare'),
  ('winter_cover_option_2017', 'costsaving0_eur_ha', 'U_EuPerHa', 'capri', 'costsaving0: empty (no CAPRI ini calibration run of the base year)'),
  ('winter_cover_option_2017', 'pmp_lin_capri', 'U_EuPerHa', 'builder', 'pmpParLin at CAPRI''s IniShare plus costsaving0 (l. 740-744)'),
  ('winter_cover_option_2017', 'case_capri', NULL, 'open', 'the calibration case at CAPRI''s IniShare (none: no room above it)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/abatement/mitigation/tillage_options_2030.csv
CREATE TABLE tillage_options_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    technology VARCHAR NOT NULL CHECK (technology IN ('ConsTill', 'NoTill')),
    till_region VARCHAR NOT NULL CHECK (till_region IN ('North', 'Center', 'South')),
    tillage_kha DOUBLE NOT NULL CHECK (tillage_kha > 0),
    tillset_share DOUBLE NOT NULL CHECK (tillset_share > 0 AND tillset_share <= 1),
    ini_share DOUBLE NOT NULL CHECK (ini_share BETWEEN 0 AND 1),
    max_share DOUBLE NOT NULL CHECK (max_share >= ini_share AND max_share <= 1),
    cost_lin_eur_ha DOUBLE NOT NULL,
    costsaving0_eur_ha DOUBLE NOT NULL,
    max_increase DOUBLE NOT NULL CHECK (max_increase > 0 AND max_increase <= 1),
    relsubs0 DOUBLE NOT NULL,
    relsubs1 DOUBLE NOT NULL,
    subs0 DOUBLE NOT NULL,
    subs1 DOUBLE NOT NULL,
    pmp_sqr DOUBLE NOT NULL CHECK (pmp_sqr > 0),
    pmp_lin DOUBLE NOT NULL,
    "case" INTEGER NOT NULL CHECK ("case" IN (1, 2, 3, 4)),
    n2osyn DOUBLE NOT NULL CHECK (n2osyn <= 0),
    no3slea DOUBLE NOT NULL CHECK (no3slea <= 0),
    no3mlea DOUBLE NOT NULL CHECK (no3mlea <= 0),
    co2ero DOUBLE NOT NULL,
    PRIMARY KEY (region, technology)
);
COMMENT ON TABLE tillage_options_2030 IS 'CAPRI''s conservation and no tillage options v_Miti(cropMiti, ConsTill|NoTill, N2OSYN) per model region: the tillage area, the initial share (SAPM survey), costParLin, costsaving0 from CAPRI''s ini run, the calibrated cost curve (case 1-4) and the effects on the N2O of mineral N, the leaching of soil and manure N and erosion (envind/tillage.gms l. 314-849; tools/build/build_tillage_options.py) The 2030 run''s (capri_data/2017/abatement/mitigation/tillage_options.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('tillage_options_2030', 'tillage_kha', 'U_1000ha', 'builder', 'the levels of the tillage crops (CFACTOR_ARAB) at CAPRI''s 2030 baseline'),
  ('tillage_options_2030', 'tillset_share', 'U_ratio', 'builder', 'DATA(ru, UAAR, TILLSET): the tillage area over the crop area'),
  ('tillage_options_2030', 'ini_share', 'U_ratio', 'capri', 'IniShare, share of the tillage area'),
  ('tillage_options_2030', 'max_share', 'U_ratio', 'capri', 'MaxShare, share of the tillage area'),
  ('tillage_options_2030', 'cost_lin_eur_ha', 'U_EuPerHa', 'capri', 'costParLin per ha of tillage area, the base year''s money (CAPRI''s inflation to 2030 and the model''s deflator cancel)'),
  ('tillage_options_2030', 'costsaving0_eur_ha', 'U_EuPerHa', 'builder', 'costsaving0: the ini run''s v_Miti.m per ha of tillage area, over the model''s deflator(2030)'),
  ('tillage_options_2030', 'max_increase', 'U_ratio', 'capri', 'MaxIncrease, share of the tillage area'),
  ('tillage_options_2030', 'relsubs0', 'U_ratio', 'capri', 'relSubs0, relative to costParLin'),
  ('tillage_options_2030', 'relsubs1', 'U_ratio', 'capri', 'relSubs1, relative to costParLin'),
  ('tillage_options_2030', 'subs0', 'U_EuPerHa', 'builder', 'Subs0 per ha of tillage area'),
  ('tillage_options_2030', 'subs1', 'U_EuPerHa', 'builder', 'Subs1 per ha of tillage area'),
  ('tillage_options_2030', 'pmp_sqr', 'U_EuPerHa', 'builder', 'pmpParSqr per unit of the share squared, per ha of tillage area'),
  ('tillage_options_2030', 'pmp_lin', 'U_EuPerHa', 'builder', 'pmpParLin per unit of the share, per ha of tillage area'),
  ('tillage_options_2030', 'case', NULL, 'open', 'the calibration case of tillage.gms (a category, no unit)'),
  ('tillage_options_2030', 'n2osyn', 'U_ratio', 'capri', 'othImpact N2OSYN: relative change of the N2O of mineral N at share 1'),
  ('tillage_options_2030', 'no3slea', 'U_ratio', 'capri', 'othImpact NO3SLEA x tillset_share: relative change of the leaching of soil N at share 1'),
  ('tillage_options_2030', 'no3mlea', 'U_ratio', 'capri', 'othImpact NO3MLEA x tillset_share: relative change of the leaching of manure N at share 1'),
  ('tillage_options_2030', 'co2ero', NULL, 'open', 'othImpact CO2ERO: the erosion factor tillage.gms sets (l. 547-549; no unit stated)');

-- file: capri_data/2017/abatement/mitigation/tillage_options_2017.csv
CREATE TABLE tillage_options_2017 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    technology VARCHAR NOT NULL CHECK (technology IN ('ConsTill', 'NoTill')),
    till_region VARCHAR NOT NULL CHECK (till_region IN ('North', 'Center', 'South')),
    tillage_kha DOUBLE NOT NULL CHECK (tillage_kha > 0),
    tillset_share DOUBLE NOT NULL CHECK (tillset_share > 0 AND tillset_share <= 1),
    ini_share DOUBLE NOT NULL CHECK (ini_share BETWEEN 0 AND 1),
    max_share DOUBLE NOT NULL CHECK (max_share >= ini_share AND max_share <= 1),
    cost_lin_eur_ha DOUBLE NOT NULL,
    costsaving0_eur_ha DOUBLE,   -- empty: no ini calibration run at the base year (K253)
    max_increase DOUBLE NOT NULL CHECK (max_increase > 0 AND max_increase <= 1),
    relsubs0 DOUBLE NOT NULL,
    relsubs1 DOUBLE NOT NULL,
    subs0 DOUBLE NOT NULL,
    subs1 DOUBLE NOT NULL,
    pmp_sqr DOUBLE NOT NULL CHECK (pmp_sqr > 0),
    pmp_lin DOUBLE NOT NULL,
    "case" INTEGER NOT NULL CHECK ("case" IN (1, 2, 3, 4)),
    n2osyn DOUBLE NOT NULL CHECK (n2osyn <= 0),
    no3slea DOUBLE NOT NULL CHECK (no3slea <= 0),
    no3mlea DOUBLE NOT NULL CHECK (no3mlea <= 0),
    co2ero DOUBLE NOT NULL,
    PRIMARY KEY (region, technology)
);
COMMENT ON TABLE tillage_options_2017 IS 'CAPRI''s conservation and no tillage options v_Miti(cropMiti, ConsTill|NoTill, N2OSYN) per model region: the tillage area, the initial share (SAPM survey), costParLin, costsaving0 from CAPRI''s ini run, the calibrated cost curve (case 1-4) and the effects on the N2O of mineral N, the leaching of soil and manure N and erosion (envind/tillage.gms l. 314-849; tools/build/build_tillage_options.py) The base year''s (2017): CAPREG''''s 2017 levels, no ini calibration run (costsaving0 empty: the model''''s own marginal value, DEP-30''''s rule; KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('tillage_options_2017', 'tillage_kha', 'U_1000ha', 'builder', 'the levels of the tillage crops (CFACTOR_ARAB) at CAPRI''s 2030 baseline'),
  ('tillage_options_2017', 'tillset_share', 'U_ratio', 'builder', 'DATA(ru, UAAR, TILLSET): the tillage area over the crop area'),
  ('tillage_options_2017', 'ini_share', 'U_ratio', 'capri', 'IniShare, share of the tillage area'),
  ('tillage_options_2017', 'max_share', 'U_ratio', 'capri', 'MaxShare, share of the tillage area'),
  ('tillage_options_2017', 'cost_lin_eur_ha', 'U_EuPerHa', 'capri', 'costParLin per ha of tillage area, the base year''s money (CAPRI''s inflation to 2030 and the model''s deflator cancel)'),
  ('tillage_options_2017', 'costsaving0_eur_ha', 'U_EuPerHa', 'builder', 'costsaving0: the ini run''s v_Miti.m per ha of tillage area, over the model''s deflator(2030)'),
  ('tillage_options_2017', 'max_increase', 'U_ratio', 'capri', 'MaxIncrease, share of the tillage area'),
  ('tillage_options_2017', 'relsubs0', 'U_ratio', 'capri', 'relSubs0, relative to costParLin'),
  ('tillage_options_2017', 'relsubs1', 'U_ratio', 'capri', 'relSubs1, relative to costParLin'),
  ('tillage_options_2017', 'subs0', 'U_EuPerHa', 'builder', 'Subs0 per ha of tillage area'),
  ('tillage_options_2017', 'subs1', 'U_EuPerHa', 'builder', 'Subs1 per ha of tillage area'),
  ('tillage_options_2017', 'pmp_sqr', 'U_EuPerHa', 'builder', 'pmpParSqr per unit of the share squared, per ha of tillage area'),
  ('tillage_options_2017', 'pmp_lin', 'U_EuPerHa', 'builder', 'pmpParLin per unit of the share, per ha of tillage area'),
  ('tillage_options_2017', 'case', NULL, 'open', 'the calibration case of tillage.gms (a category, no unit)'),
  ('tillage_options_2017', 'n2osyn', 'U_ratio', 'capri', 'othImpact N2OSYN: relative change of the N2O of mineral N at share 1'),
  ('tillage_options_2017', 'no3slea', 'U_ratio', 'capri', 'othImpact NO3SLEA x tillset_share: relative change of the leaching of soil N at share 1'),
  ('tillage_options_2017', 'no3mlea', 'U_ratio', 'capri', 'othImpact NO3MLEA x tillset_share: relative change of the leaching of manure N at share 1'),
  ('tillage_options_2017', 'co2ero', NULL, 'open', 'othImpact CO2ERO: the erosion factor tillage.gms sets (l. 547-549; no unit stated)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/abatement/mitigation/buffer_strip_options_2030.csv
CREATE TABLE buffer_strip_options_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    technology VARCHAR NOT NULL CHECK (technology IN ('Bufferbel1', 'Buffer1to5', 'Buffer5to10', 'Buffer10to30')),
    target VARCHAR NOT NULL CHECK (target IN ('NO3MAN', 'NO3SYN')),
    ini_share DOUBLE NOT NULL CHECK (ini_share BETWEEN 0 AND 1),
    max_share DOUBLE NOT NULL CHECK (max_share >= ini_share AND max_share <= 1),
    cost_lin_eur_ha DOUBLE NOT NULL CHECK (cost_lin_eur_ha >= 0),
    costsaving0_eur_ha DOUBLE NOT NULL,
    max_increase DOUBLE NOT NULL CHECK (max_increase > 0 AND max_increase <= 1),
    relsubs0 DOUBLE NOT NULL,
    relsubs1 DOUBLE NOT NULL,
    subs0 DOUBLE NOT NULL,
    subs1 DOUBLE NOT NULL,
    pmp_sqr DOUBLE NOT NULL CHECK (pmp_sqr >= 0),
    pmp_lin DOUBLE NOT NULL,
    "case" INTEGER NOT NULL CHECK ("case" IN (0, 1, 2, 3, 4)),
    cropyld DOUBLE NOT NULL CHECK (cropyld >= 0 AND cropyld < 1),
    no3mrun DOUBLE NOT NULL CHECK (no3mrun BETWEEN 0 AND 1),
    no3srun DOUBLE NOT NULL CHECK (no3srun BETWEEN 0 AND 1),
    co2ero DOUBLE NOT NULL CHECK (co2ero BETWEEN 0 AND 1),
    co2seq_t_ha DOUBLE NOT NULL CHECK (co2seq_t_ha <= 0),
    avmin_m DOUBLE NOT NULL CHECK (avmin_m >= 0),
    meters_per_ha DOUBLE NOT NULL CHECK (meters_per_ha >= 0),
    uaar_kha DOUBLE NOT NULL CHECK (uaar_kha > 0),
    arab_kha DOUBLE NOT NULL CHECK (arab_kha >= 0),
    PRIMARY KEY (region, technology, target)
);
COMMENT ON TABLE buffer_strip_options_2030 IS 'CAPRI''s buffer strips along water courses v_Miti(cropMiti, Buffer*, NO3MAN|NO3SYN) per regional unit (envind/bufferStrips.gms, the CAP after 2023 reference''s settings: premCapMitTech off, envConst on with NDtech off, endoLeach on): the four width classes'' initial shares from the national minimum widths (p_avMinBuffer), costParLin, costsaving0 from CAPRI''s ini run (EPS: 0), the calibrated cost curve, and the effects per unit share (runoff, erosion, the crop area taken, soil carbon); tools/build/build_buffer_strip_options.py, checked by tools/check/check_buffer_strips.py The 2030 run''s (capri_data/2017/abatement/mitigation/buffer_strip_options.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('buffer_strip_options_2030', 'ini_share', 'U_ratio', 'capri', 'IniShare: the share of the land with a strip as wide as the class''s upper limit'),
  ('buffer_strip_options_2030', 'max_share', 'U_ratio', 'capri', 'MaxShare (1, bufferStrips.gms l. 1926)'),
  ('buffer_strip_options_2030', 'cost_lin_eur_ha', 'U_EuPerHa', 'capri', 'costParLin per ha of UAA and unit share, the base year''s money (CAPRI''s inflation to 2030 and the model''s deflator cancel)'),
  ('buffer_strip_options_2030', 'costsaving0_eur_ha', 'U_EuPerHa', 'builder', 'costsaving0: the ini run''s v_Miti.m per ha of UAA (EPS in every unit: 0)'),
  ('buffer_strip_options_2030', 'max_increase', 'U_ratio', 'capri', 'MaxIncrease'),
  ('buffer_strip_options_2030', 'relsubs0', 'U_ratio', 'capri', 'relSubs0, relative to costParLin'),
  ('buffer_strip_options_2030', 'relsubs1', 'U_ratio', 'capri', 'relSubs1, relative to costParLin'),
  ('buffer_strip_options_2030', 'subs0', 'U_EuPerHa', 'builder', 'Subs0 per ha of UAA'),
  ('buffer_strip_options_2030', 'subs1', 'U_EuPerHa', 'builder', 'Subs1 per ha of UAA'),
  ('buffer_strip_options_2030', 'pmp_sqr', 'U_EuPerHa', 'builder', 'pmpParSqr per unit share squared, per ha of UAA'),
  ('buffer_strip_options_2030', 'pmp_lin', 'U_EuPerHa', 'builder', 'pmpParLin per unit share, per ha of UAA'),
  ('buffer_strip_options_2030', 'case', NULL, 'open', 'the calibration case of bufferStrips.gms l. 2139-2218 (a category, no unit)'),
  ('buffer_strip_options_2030', 'cropyld', 'U_ratio', 'capri', 'othImpact cropyld: the share of the crop area the class takes per unit share'),
  ('buffer_strip_options_2030', 'no3mrun', 'U_ratio', 'capri', 'othImpact no3mrun: the reduction of the manure''s surface runoff factor per unit share'),
  ('buffer_strip_options_2030', 'no3srun', 'U_ratio', 'capri', 'othImpact no3srun: the reduction of the mineral N''s runoff factor per unit share'),
  ('buffer_strip_options_2030', 'co2ero', 'U_ratio', 'capri', 'othImpact CO2ERO: the reduction of the erosion per unit share'),
  ('buffer_strip_options_2030', 'co2seq_t_ha', 'U_TonCO2PerHa', 'capri', 'othImpact CO2SEQ: the soil carbon gained per ha of UAA, unit share and year (negative)'),
  ('buffer_strip_options_2030', 'avmin_m', 'U_m', 'capri', 'p_avMinBuffer: the average minimum width for the target (NMIN for NO3SYN, MANN for NO3MAN)'),
  ('buffer_strip_options_2030', 'meters_per_ha', 'U_mPerHa', 'capri', 'the metres of water course and stagnant water per ha of UAA (with CAPRI''s defaults)'),
  ('buffer_strip_options_2030', 'uaar_kha', 'U_1000ha', 'capri', 'DATA(ru, UAAR, LEVL, Y) of sim_ini_21730'),
  ('buffer_strip_options_2030', 'arab_kha', 'U_1000ha', 'builder', 'DATA(ru, ARAB, LEVL, Y) as policy/define_greening_limits.gms l. 105 sets it: the levels of arbAct');

-- file: capri_data/2017/abatement/mitigation/buffer_strip_options_2017.csv
CREATE TABLE buffer_strip_options_2017 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    technology VARCHAR NOT NULL CHECK (technology IN ('Bufferbel1', 'Buffer1to5', 'Buffer5to10', 'Buffer10to30')),
    target VARCHAR NOT NULL CHECK (target IN ('NO3MAN', 'NO3SYN')),
    ini_share DOUBLE NOT NULL CHECK (ini_share BETWEEN 0 AND 1),
    max_share DOUBLE NOT NULL CHECK (max_share >= ini_share AND max_share <= 1),
    cost_lin_eur_ha DOUBLE NOT NULL CHECK (cost_lin_eur_ha >= 0),
    costsaving0_eur_ha DOUBLE NOT NULL,
    max_increase DOUBLE NOT NULL CHECK (max_increase > 0 AND max_increase <= 1),
    relsubs0 DOUBLE NOT NULL,
    relsubs1 DOUBLE NOT NULL,
    subs0 DOUBLE NOT NULL,
    subs1 DOUBLE NOT NULL,
    pmp_sqr DOUBLE NOT NULL CHECK (pmp_sqr >= 0),
    pmp_lin DOUBLE NOT NULL,
    "case" INTEGER NOT NULL CHECK ("case" IN (0, 1, 2, 3, 4)),
    cropyld DOUBLE NOT NULL CHECK (cropyld >= 0 AND cropyld < 1),
    no3mrun DOUBLE NOT NULL CHECK (no3mrun BETWEEN 0 AND 1),
    no3srun DOUBLE NOT NULL CHECK (no3srun BETWEEN 0 AND 1),
    co2ero DOUBLE NOT NULL CHECK (co2ero BETWEEN 0 AND 1),
    co2seq_t_ha DOUBLE NOT NULL CHECK (co2seq_t_ha <= 0),
    avmin_m DOUBLE NOT NULL CHECK (avmin_m >= 0),
    meters_per_ha DOUBLE NOT NULL CHECK (meters_per_ha >= 0),
    uaar_kha DOUBLE NOT NULL CHECK (uaar_kha > 0),
    arab_kha DOUBLE NOT NULL CHECK (arab_kha >= 0),
    PRIMARY KEY (region, technology, target)
);
COMMENT ON TABLE buffer_strip_options_2017 IS 'CAPRI''s buffer strips along water courses v_Miti(cropMiti, Buffer*, NO3MAN|NO3SYN) per regional unit (envind/bufferStrips.gms, the CAP after 2023 reference''s settings: premCapMitTech off, envConst on with NDtech off, endoLeach on): the four width classes'' initial shares from the national minimum widths (p_avMinBuffer), costParLin, costsaving0 from CAPRI''s ini run (EPS: 0), the calibrated cost curve, and the effects per unit share (runoff, erosion, the crop area taken, soil carbon); tools/build/build_buffer_strip_options.py, checked by tools/check/check_buffer_strips.py The base year''s (2017): CAPREG''s 2017 levels and animals, p_Nemidat''s 2017 TypeShare, costsaving0 0 as at 2030 (the options in no CAPRI calibration run''s model; KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('buffer_strip_options_2017', 'ini_share', 'U_ratio', 'capri', 'IniShare: the share of the land with a strip as wide as the class''s upper limit'),
  ('buffer_strip_options_2017', 'max_share', 'U_ratio', 'capri', 'MaxShare (1, bufferStrips.gms l. 1926)'),
  ('buffer_strip_options_2017', 'cost_lin_eur_ha', 'U_EuPerHa', 'capri', 'costParLin per ha of UAA and unit share, the base year''s money (CAPRI''s inflation to 2030 and the model''s deflator cancel)'),
  ('buffer_strip_options_2017', 'costsaving0_eur_ha', 'U_EuPerHa', 'builder', 'costsaving0: the ini run''s v_Miti.m per ha of UAA (EPS in every unit: 0)'),
  ('buffer_strip_options_2017', 'max_increase', 'U_ratio', 'capri', 'MaxIncrease'),
  ('buffer_strip_options_2017', 'relsubs0', 'U_ratio', 'capri', 'relSubs0, relative to costParLin'),
  ('buffer_strip_options_2017', 'relsubs1', 'U_ratio', 'capri', 'relSubs1, relative to costParLin'),
  ('buffer_strip_options_2017', 'subs0', 'U_EuPerHa', 'builder', 'Subs0 per ha of UAA'),
  ('buffer_strip_options_2017', 'subs1', 'U_EuPerHa', 'builder', 'Subs1 per ha of UAA'),
  ('buffer_strip_options_2017', 'pmp_sqr', 'U_EuPerHa', 'builder', 'pmpParSqr per unit share squared, per ha of UAA'),
  ('buffer_strip_options_2017', 'pmp_lin', 'U_EuPerHa', 'builder', 'pmpParLin per unit share, per ha of UAA'),
  ('buffer_strip_options_2017', 'case', NULL, 'open', 'the calibration case of bufferStrips.gms l. 2139-2218 (a category, no unit)'),
  ('buffer_strip_options_2017', 'cropyld', 'U_ratio', 'capri', 'othImpact cropyld: the share of the crop area the class takes per unit share'),
  ('buffer_strip_options_2017', 'no3mrun', 'U_ratio', 'capri', 'othImpact no3mrun: the reduction of the manure''s surface runoff factor per unit share'),
  ('buffer_strip_options_2017', 'no3srun', 'U_ratio', 'capri', 'othImpact no3srun: the reduction of the mineral N''s runoff factor per unit share'),
  ('buffer_strip_options_2017', 'co2ero', 'U_ratio', 'capri', 'othImpact CO2ERO: the reduction of the erosion per unit share'),
  ('buffer_strip_options_2017', 'co2seq_t_ha', 'U_TonCO2PerHa', 'capri', 'othImpact CO2SEQ: the soil carbon gained per ha of UAA, unit share and year (negative)'),
  ('buffer_strip_options_2017', 'avmin_m', 'U_m', 'capri', 'p_avMinBuffer: the average minimum width for the target (NMIN for NO3SYN, MANN for NO3MAN)'),
  ('buffer_strip_options_2017', 'meters_per_ha', 'U_mPerHa', 'capri', 'the metres of water course and stagnant water per ha of UAA (with CAPRI''s defaults)'),
  ('buffer_strip_options_2017', 'uaar_kha', 'U_1000ha', 'capri', 'DATA(ru, UAAR, LEVL, Y) of sim_ini_21730'),
  ('buffer_strip_options_2017', 'arab_kha', 'U_1000ha', 'builder', 'DATA(ru, ARAB, LEVL, Y) as policy/define_greening_limits.gms l. 105 sets it: the levels of arbAct');

-- file: capri_data/baselines/capri_greendeal_ref/1730/abatement/mitigation/rotgraz_option_2030.csv
CREATE TABLE rotgraz_option_2030 (
    region VARCHAR PRIMARY KEY REFERENCES regional_units (region),
    max_share DOUBLE NOT NULL CHECK (max_share >= 0 AND max_share <= 1),
    ini_share DOUBLE NOT NULL CHECK (ini_share >= 0 AND ini_share <= max_share),
    cost_lin_eur_ha DOUBLE NOT NULL CHECK (cost_lin_eur_ha > 0),
    max_increase DOUBLE NOT NULL CHECK (max_increase > 0 AND max_increase <= 1),
    relsubs0 DOUBLE NOT NULL,
    relsubs1 DOUBLE NOT NULL,
    subs0 DOUBLE NOT NULL,
    subs1 DOUBLE NOT NULL,
    pmp_sqr DOUBLE NOT NULL CHECK (pmp_sqr >= 0),
    pmp_lin DOUBLE NOT NULL,
    "case" INTEGER NOT NULL CHECK ("case" IN (0, 1, 2, 3, 4)),
    co2seq_t_ha DOUBLE NOT NULL CHECK (co2seq_t_ha <= 0),
    man_rum_tot_kg_ha DOUBLE NOT NULL CHECK (man_rum_tot_kg_ha >= 0 AND man_rum_tot_kg_ha <= 170),
    man_rum_graz_kg_ha DOUBLE NOT NULL CHECK (man_rum_graz_kg_ha >= 0 AND man_rum_graz_kg_ha <= 170)
);
COMMENT ON TABLE rotgraz_option_2030 IS 'CAPRI''s rotational grazing v_Miti(grasMiti, rotGraz, co2seq) per regional unit (envind/grassMiti.gms, ghgTechCali off): MaxShare from the ruminants'' grazing manure, the initial share a third of it, CAPRI''s place-holder cost and the calibrated cost curve, the soil carbon effect; tools/build/build_grazing_biochar_options.py The 2030 run''s (capri_data/2017/abatement/mitigation/rotgraz_option.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('rotgraz_option_2030', 'max_share', 'U_ratio', 'capri', 'MaxShare, share of the grassland'),
  ('rotgraz_option_2030', 'ini_share', 'U_ratio', 'capri', 'IniShare, share of the grassland'),
  ('rotgraz_option_2030', 'cost_lin_eur_ha', 'U_EuPerHa', 'capri', 'costParLin per ha of the grassland (CAPRIs place holder), the base years money'),
  ('rotgraz_option_2030', 'max_increase', 'U_ratio', 'capri', 'MaxIncrease'),
  ('rotgraz_option_2030', 'relsubs0', 'U_ratio', 'capri', 'relSubs0, relative to costParLin'),
  ('rotgraz_option_2030', 'relsubs1', 'U_ratio', 'capri', 'relSubs1, relative to costParLin'),
  ('rotgraz_option_2030', 'subs0', 'U_EuPerHa', 'builder', 'Subs0 per ha of the grassland'),
  ('rotgraz_option_2030', 'subs1', 'U_EuPerHa', 'builder', 'Subs1 per ha of the grassland'),
  ('rotgraz_option_2030', 'pmp_sqr', 'U_EuPerHa', 'builder', 'pmpParSqr per unit share squared, per ha of the grassland'),
  ('rotgraz_option_2030', 'pmp_lin', 'U_EuPerHa', 'builder', 'pmpParLin per unit share, per ha of the grassland'),
  ('rotgraz_option_2030', 'case', NULL, 'open', 'the calibration case (a category, no unit)'),
  ('rotgraz_option_2030', 'co2seq_t_ha', 'U_TonCO2PerHa', 'capri', 'othImpact CO2SEQ: the soil carbon gained per ha of grassland, unit share and year (negative)'),
  ('rotgraz_option_2030', 'man_rum_tot_kg_ha', 'U_kgperha', 'builder', 'p_manRumTot: the ruminants'' manure N per ha of grassland and other arable fodder, at most 170'),
  ('rotgraz_option_2030', 'man_rum_graz_kg_ha', 'U_kgperha', 'builder', 'p_manRumGraz: the grazing ruminants'' manure N per ha, at most 170');

-- file: capri_data/2017/abatement/mitigation/rotgraz_option_2017.csv
CREATE TABLE rotgraz_option_2017 (
    region VARCHAR PRIMARY KEY REFERENCES regional_units (region),
    max_share DOUBLE NOT NULL CHECK (max_share >= 0 AND max_share <= 1),
    ini_share DOUBLE NOT NULL CHECK (ini_share >= 0 AND ini_share <= max_share),
    cost_lin_eur_ha DOUBLE NOT NULL CHECK (cost_lin_eur_ha > 0),
    max_increase DOUBLE NOT NULL CHECK (max_increase > 0 AND max_increase <= 1),
    relsubs0 DOUBLE NOT NULL,
    relsubs1 DOUBLE NOT NULL,
    subs0 DOUBLE NOT NULL,
    subs1 DOUBLE NOT NULL,
    pmp_sqr DOUBLE NOT NULL CHECK (pmp_sqr >= 0),
    pmp_lin DOUBLE NOT NULL,
    "case" INTEGER NOT NULL CHECK ("case" IN (0, 1, 2, 3, 4)),
    co2seq_t_ha DOUBLE NOT NULL CHECK (co2seq_t_ha <= 0),
    man_rum_tot_kg_ha DOUBLE NOT NULL CHECK (man_rum_tot_kg_ha >= 0 AND man_rum_tot_kg_ha <= 170),
    man_rum_graz_kg_ha DOUBLE NOT NULL CHECK (man_rum_graz_kg_ha >= 0 AND man_rum_graz_kg_ha <= 170)
);
COMMENT ON TABLE rotgraz_option_2017 IS 'CAPRI''s rotational grazing v_Miti(grasMiti, rotGraz, co2seq) per regional unit (envind/grassMiti.gms, ghgTechCali off): MaxShare from the ruminants'' grazing manure, the initial share a third of it, CAPRI''s place-holder cost and the calibrated cost curve, the soil carbon effect; tools/build/build_grazing_biochar_options.py The base year''s (2017): CAPREG''s 2017 levels and ruminants, p_Nemidat''s 2017 TypeShare GRAZ (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('rotgraz_option_2017', 'max_share', 'U_ratio', 'capri', 'MaxShare, share of the grassland'),
  ('rotgraz_option_2017', 'ini_share', 'U_ratio', 'capri', 'IniShare, share of the grassland'),
  ('rotgraz_option_2017', 'cost_lin_eur_ha', 'U_EuPerHa', 'capri', 'costParLin per ha of the grassland (CAPRIs place holder), the base years money'),
  ('rotgraz_option_2017', 'max_increase', 'U_ratio', 'capri', 'MaxIncrease'),
  ('rotgraz_option_2017', 'relsubs0', 'U_ratio', 'capri', 'relSubs0, relative to costParLin'),
  ('rotgraz_option_2017', 'relsubs1', 'U_ratio', 'capri', 'relSubs1, relative to costParLin'),
  ('rotgraz_option_2017', 'subs0', 'U_EuPerHa', 'builder', 'Subs0 per ha of the grassland'),
  ('rotgraz_option_2017', 'subs1', 'U_EuPerHa', 'builder', 'Subs1 per ha of the grassland'),
  ('rotgraz_option_2017', 'pmp_sqr', 'U_EuPerHa', 'builder', 'pmpParSqr per unit share squared, per ha of the grassland'),
  ('rotgraz_option_2017', 'pmp_lin', 'U_EuPerHa', 'builder', 'pmpParLin per unit share, per ha of the grassland'),
  ('rotgraz_option_2017', 'case', NULL, 'open', 'the calibration case (a category, no unit)'),
  ('rotgraz_option_2017', 'co2seq_t_ha', 'U_TonCO2PerHa', 'capri', 'othImpact CO2SEQ: the soil carbon gained per ha of grassland, unit share and year (negative)'),
  ('rotgraz_option_2017', 'man_rum_tot_kg_ha', 'U_kgperha', 'builder', 'p_manRumTot: the ruminants'' manure N per ha of grassland and other arable fodder, at most 170'),
  ('rotgraz_option_2017', 'man_rum_graz_kg_ha', 'U_kgperha', 'builder', 'p_manRumGraz: the grazing ruminants'' manure N per ha, at most 170');

-- file: capri_data/baselines/capri_greendeal_ref/1730/abatement/mitigation/biochar_option_2030.csv
CREATE TABLE biochar_option_2030 (
    region VARCHAR PRIMARY KEY REFERENCES regional_units (region),
    max_share DOUBLE NOT NULL CHECK (max_share >= 0 AND max_share <= 1),
    ini_share DOUBLE NOT NULL CHECK (ini_share >= 0 AND ini_share <= max_share),
    cost_lin_eur_ha DOUBLE NOT NULL CHECK (cost_lin_eur_ha > 0),
    max_increase DOUBLE NOT NULL CHECK (max_increase > 0 AND max_increase <= 1),
    relsubs0 DOUBLE NOT NULL,
    relsubs1 DOUBLE NOT NULL,
    subs0 DOUBLE NOT NULL,
    subs1 DOUBLE NOT NULL,
    pmp_sqr DOUBLE NOT NULL CHECK (pmp_sqr >= 0),
    pmp_lin DOUBLE NOT NULL,
    "case" INTEGER NOT NULL CHECK ("case" IN (0, 1, 2, 3, 4)),
    n2osyn DOUBLE NOT NULL,
    n2ocro DOUBLE NOT NULL,
    n2oapp DOUBLE NOT NULL,
    nh3syn DOUBLE NOT NULL,
    nh3app DOUBLE NOT NULL,
    no3lea DOUBLE NOT NULL,
    co2seq_t_ha DOUBLE NOT NULL CHECK (co2seq_t_ha <= 0),
    uaar_kha DOUBLE NOT NULL CHECK (uaar_kha > 0),
    arab_kha DOUBLE NOT NULL CHECK (arab_kha >= 0)
);
COMMENT ON TABLE biochar_option_2030 IS 'CAPRI''s biochar v_Miti(uaarMiti, bioChar, co2seq) per regional unit (envind/biochar.gms, ghgTechCali off): MaxShare 1, initial share 0, CAPRI''s place-holder cost and the calibrated cost curve (case 3), the effects on N2O, NH3 and leaching times the arable share (of these CAPRI''s supply model reads only no3lea), the soil carbon effect; tools/build/build_grazing_biochar_options.py The 2030 run''s (capri_data/2017/abatement/mitigation/biochar_option.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('biochar_option_2030', 'max_share', 'U_ratio', 'capri', 'MaxShare, share of the crops other than grassland'),
  ('biochar_option_2030', 'ini_share', 'U_ratio', 'capri', 'IniShare, share of the crops other than grassland'),
  ('biochar_option_2030', 'cost_lin_eur_ha', 'U_EuPerHa', 'capri', 'costParLin per ha of the crops other than grassland (CAPRIs place holder), the base years money'),
  ('biochar_option_2030', 'max_increase', 'U_ratio', 'capri', 'MaxIncrease'),
  ('biochar_option_2030', 'relsubs0', 'U_ratio', 'capri', 'relSubs0, relative to costParLin'),
  ('biochar_option_2030', 'relsubs1', 'U_ratio', 'capri', 'relSubs1, relative to costParLin'),
  ('biochar_option_2030', 'subs0', 'U_EuPerHa', 'builder', 'Subs0 per ha of the crops other than grassland'),
  ('biochar_option_2030', 'subs1', 'U_EuPerHa', 'builder', 'Subs1 per ha of the crops other than grassland'),
  ('biochar_option_2030', 'pmp_sqr', 'U_EuPerHa', 'builder', 'pmpParSqr per unit share squared, per ha of the crops other than grassland'),
  ('biochar_option_2030', 'pmp_lin', 'U_EuPerHa', 'builder', 'pmpParLin per unit share, per ha of the crops other than grassland'),
  ('biochar_option_2030', 'case', NULL, 'open', 'the calibration case (a category, no unit)'),
  ('biochar_option_2030', 'n2osyn', 'U_ratio', 'capri', 'othImpact n2osyn: the relative change per unit share (x the arable share)'),
  ('biochar_option_2030', 'n2ocro', 'U_ratio', 'capri', 'othImpact n2ocro: the relative change per unit share (x the arable share)'),
  ('biochar_option_2030', 'n2oapp', 'U_ratio', 'capri', 'othImpact n2oapp: the relative change per unit share (x the arable share)'),
  ('biochar_option_2030', 'nh3syn', 'U_ratio', 'capri', 'othImpact nh3syn: the relative change per unit share (x the arable share)'),
  ('biochar_option_2030', 'nh3app', 'U_ratio', 'capri', 'othImpact nh3app: the relative change per unit share (x the arable share)'),
  ('biochar_option_2030', 'no3lea', 'U_ratio', 'capri', 'othImpact no3lea: the relative change per unit share (x the arable share)'),
  ('biochar_option_2030', 'co2seq_t_ha', 'U_TonCO2PerHa', 'capri', 'othImpact CO2SEQ: the soil carbon gained per ha, unit share and year (negative)'),
  ('biochar_option_2030', 'uaar_kha', 'U_1000ha', 'capri', 'DATA(ru, UAAR, LEVL, Y) of sim_ini_21730'),
  ('biochar_option_2030', 'arab_kha', 'U_1000ha', 'builder', 'DATA(ru, ARAB, LEVL, Y) as policy/define_greening_limits.gms l. 105 sets it: the levels of arbAct');

-- file: capri_data/2017/abatement/mitigation/biochar_option_2017.csv
CREATE TABLE biochar_option_2017 (
    region VARCHAR PRIMARY KEY REFERENCES regional_units (region),
    max_share DOUBLE NOT NULL CHECK (max_share >= 0 AND max_share <= 1),
    ini_share DOUBLE NOT NULL CHECK (ini_share >= 0 AND ini_share <= max_share),
    cost_lin_eur_ha DOUBLE NOT NULL CHECK (cost_lin_eur_ha > 0),
    max_increase DOUBLE NOT NULL CHECK (max_increase > 0 AND max_increase <= 1),
    relsubs0 DOUBLE NOT NULL,
    relsubs1 DOUBLE NOT NULL,
    subs0 DOUBLE NOT NULL,
    subs1 DOUBLE NOT NULL,
    pmp_sqr DOUBLE NOT NULL CHECK (pmp_sqr >= 0),
    pmp_lin DOUBLE NOT NULL,
    "case" INTEGER NOT NULL CHECK ("case" IN (0, 1, 2, 3, 4)),
    n2osyn DOUBLE NOT NULL,
    n2ocro DOUBLE NOT NULL,
    n2oapp DOUBLE NOT NULL,
    nh3syn DOUBLE NOT NULL,
    nh3app DOUBLE NOT NULL,
    no3lea DOUBLE NOT NULL,
    co2seq_t_ha DOUBLE NOT NULL CHECK (co2seq_t_ha <= 0),
    uaar_kha DOUBLE NOT NULL CHECK (uaar_kha > 0),
    arab_kha DOUBLE NOT NULL CHECK (arab_kha >= 0)
);
COMMENT ON TABLE biochar_option_2017 IS 'CAPRI''s biochar v_Miti(uaarMiti, bioChar, co2seq) per regional unit (envind/biochar.gms, ghgTechCali off): MaxShare 1, initial share 0, CAPRI''s place-holder cost and the calibrated cost curve (case 3), the effects on N2O, NH3 and leaching times the arable share (of these CAPRI''s supply model reads only no3lea), the soil carbon effect; tools/build/build_grazing_biochar_options.py The base year''s (2017): CAPREG''s 2017 levels (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('biochar_option_2017', 'max_share', 'U_ratio', 'capri', 'MaxShare, share of the crops other than grassland'),
  ('biochar_option_2017', 'ini_share', 'U_ratio', 'capri', 'IniShare, share of the crops other than grassland'),
  ('biochar_option_2017', 'cost_lin_eur_ha', 'U_EuPerHa', 'capri', 'costParLin per ha of the crops other than grassland (CAPRIs place holder), the base years money'),
  ('biochar_option_2017', 'max_increase', 'U_ratio', 'capri', 'MaxIncrease'),
  ('biochar_option_2017', 'relsubs0', 'U_ratio', 'capri', 'relSubs0, relative to costParLin'),
  ('biochar_option_2017', 'relsubs1', 'U_ratio', 'capri', 'relSubs1, relative to costParLin'),
  ('biochar_option_2017', 'subs0', 'U_EuPerHa', 'builder', 'Subs0 per ha of the crops other than grassland'),
  ('biochar_option_2017', 'subs1', 'U_EuPerHa', 'builder', 'Subs1 per ha of the crops other than grassland'),
  ('biochar_option_2017', 'pmp_sqr', 'U_EuPerHa', 'builder', 'pmpParSqr per unit share squared, per ha of the crops other than grassland'),
  ('biochar_option_2017', 'pmp_lin', 'U_EuPerHa', 'builder', 'pmpParLin per unit share, per ha of the crops other than grassland'),
  ('biochar_option_2017', 'case', NULL, 'open', 'the calibration case (a category, no unit)'),
  ('biochar_option_2017', 'n2osyn', 'U_ratio', 'capri', 'othImpact n2osyn: the relative change per unit share (x the arable share)'),
  ('biochar_option_2017', 'n2ocro', 'U_ratio', 'capri', 'othImpact n2ocro: the relative change per unit share (x the arable share)'),
  ('biochar_option_2017', 'n2oapp', 'U_ratio', 'capri', 'othImpact n2oapp: the relative change per unit share (x the arable share)'),
  ('biochar_option_2017', 'nh3syn', 'U_ratio', 'capri', 'othImpact nh3syn: the relative change per unit share (x the arable share)'),
  ('biochar_option_2017', 'nh3app', 'U_ratio', 'capri', 'othImpact nh3app: the relative change per unit share (x the arable share)'),
  ('biochar_option_2017', 'no3lea', 'U_ratio', 'capri', 'othImpact no3lea: the relative change per unit share (x the arable share)'),
  ('biochar_option_2017', 'co2seq_t_ha', 'U_TonCO2PerHa', 'capri', 'othImpact CO2SEQ: the soil carbon gained per ha, unit share and year (negative)'),
  ('biochar_option_2017', 'uaar_kha', 'U_1000ha', 'capri', 'DATA(ru, UAAR, LEVL, Y) of sim_ini_21730'),
  ('biochar_option_2017', 'arab_kha', 'U_1000ha', 'builder', 'DATA(ru, ARAB, LEVL, Y) as policy/define_greening_limits.gms l. 105 sets it: the levels of arbAct');

-- file: capri_data/baselines/capri_greendeal_ref/1730/abatement/mitigation/landscape_options_2030.csv
CREATE TABLE landscape_options_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    buff INTEGER NOT NULL CHECK (buff IN (0, 1)),
    technology VARCHAR NOT NULL CHECK (technology IN ('flowStrip', 'hedge', 'fieldMarg', 'smallWet', 'othWood', 'othGras')),
    ini_share DOUBLE NOT NULL CHECK (ini_share BETWEEN 0 AND 1),
    max_share DOUBLE NOT NULL CHECK (max_share >= ini_share AND max_share <= 1),
    cost_lin_eur_ha DOUBLE NOT NULL CHECK (cost_lin_eur_ha > 0),
    costsaving0_eur_ha DOUBLE NOT NULL,
    max_increase DOUBLE NOT NULL CHECK (max_increase > 0 AND max_increase <= 1),
    relsubs0 DOUBLE NOT NULL,
    relsubs1 DOUBLE NOT NULL,
    subs0 DOUBLE NOT NULL,
    subs1 DOUBLE NOT NULL,
    pmp_sqr DOUBLE NOT NULL CHECK (pmp_sqr >= 0),
    pmp_lin DOUBLE NOT NULL,
    "case" INTEGER NOT NULL CHECK ("case" IN (0, 1, 2, 3, 4)),
    no3lea DOUBLE NOT NULL CHECK (no3lea >= 0),
    no3run DOUBLE NOT NULL CHECK (no3run >= 0),
    co2ero DOUBLE NOT NULL CHECK (co2ero >= 0),
    co2seq_t_ha DOUBLE NOT NULL CHECK (co2seq_t_ha <= 0),
    noc_ini_share DOUBLE NOT NULL CHECK (noc_ini_share > 0 AND noc_ini_share <= 1),
    woody_pct DOUBLE NOT NULL CHECK (woody_pct >= 0),
    grassy_pct DOUBLE NOT NULL CHECK (grassy_pct >= 0),
    wet_pct DOUBLE NOT NULL CHECK (wet_pct >= 0),
    PRIMARY KEY (region, buff, technology)
);
COMMENT ON TABLE landscape_options_2030 IS 'CAPRI''s landscape features for biodiversity v_Miti(cropMiti, mitiTechBiod, BioDiv) per regional unit (envind/landscape.gms; premCapMitTech off, ghgTechCali off), for both cases of %ghgTechBuff% (buff): the initial shares from the LUCAS shares of woody, grassy and wet features (CAPRI''s table, the NUTS 2 data; net of the buffer strips'' initial area with them on), capped at 13% for the features with a runoff or leaching effect, MaxShare 6% or the initial share, the effects per unit share (leaching, runoff, erosion, soil carbon; scaled by the strips'' effects with them on), CAPRI''s place-holder cost, the calibrated cost curve, costsaving0 from CAPRI''s ini run (0); tools/build/build_landscape_options.py, checked by tools/check/check_landscape.py The 2030 run''s (capri_data/2017/abatement/mitigation/landscape_options.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('landscape_options_2030', 'buff', NULL, 'open', 'CAPRI''s %ghgTechBuff% of the row (0 or 1; a switch, no unit)'),
  ('landscape_options_2030', 'ini_share', 'U_ratio', 'capri', 'IniShare: the feature''s share of the UAA'),
  ('landscape_options_2030', 'max_share', 'U_ratio', 'capri', 'MaxShare: max(0.06, IniShare) (landscape.gms l. 180-183)'),
  ('landscape_options_2030', 'cost_lin_eur_ha', 'U_EuPerHa', 'capri', 'costParLin per ha of UAA and unit share (CAPRI''s place holder), the base year''s money'),
  ('landscape_options_2030', 'costsaving0_eur_ha', 'U_EuPerHa', 'builder', 'costsaving0: the ini run''s v_Miti.m per ha of UAA (0 in every unit)'),
  ('landscape_options_2030', 'max_increase', 'U_ratio', 'capri', 'MaxIncrease'),
  ('landscape_options_2030', 'relsubs0', 'U_ratio', 'capri', 'relSubs0, relative to costParLin'),
  ('landscape_options_2030', 'relsubs1', 'U_ratio', 'capri', 'relSubs1, relative to costParLin'),
  ('landscape_options_2030', 'subs0', 'U_EuPerHa', 'builder', 'Subs0 per ha of UAA'),
  ('landscape_options_2030', 'subs1', 'U_EuPerHa', 'builder', 'Subs1 per ha of UAA'),
  ('landscape_options_2030', 'pmp_sqr', 'U_EuPerHa', 'builder', 'pmpParSqr per unit share squared, per ha of UAA'),
  ('landscape_options_2030', 'pmp_lin', 'U_EuPerHa', 'builder', 'pmpParLin per unit share, per ha of UAA'),
  ('landscape_options_2030', 'case', NULL, 'open', 'the calibration case of landscape.gms l. 386-465 (a category, no unit)'),
  ('landscape_options_2030', 'no3lea', 'U_ratio', 'capri', 'othImpact no3lea: the reduction of LEACHN_''s second factor per unit share'),
  ('landscape_options_2030', 'no3run', 'U_ratio', 'capri', 'othImpact no3run: the reduction of the runoff factors (RUNSURFN_, APPLN_, RUNTOTNETF_) per unit share'),
  ('landscape_options_2030', 'co2ero', 'U_ratio', 'capri', 'othImpact CO2ERO: the reduction of the erosion per unit share'),
  ('landscape_options_2030', 'co2seq_t_ha', 'U_TonCO2PerHa', 'capri', 'othImpact CO2SEQ: the soil carbon gained per ha of UAA, unit share and year (negative)'),
  ('landscape_options_2030', 'noc_ini_share', 'U_ratio', 'capri', 'noc''s IniShare: 1 - the features'' initial shares before the 13% cap (landscape.gms l. 187)'),
  ('landscape_options_2030', 'woody_pct', 'U_percent', 'capri', 'p_featCharShares(ru, woody) as the initial shares take it'),
  ('landscape_options_2030', 'grassy_pct', 'U_percent', 'capri', 'p_featCharShares(ru, grassy) as the initial shares take it'),
  ('landscape_options_2030', 'wet_pct', 'U_percent', 'capri', 'p_featCharShares(ru, wet)');

-- file: capri_data/2017/abatement/mitigation/landscape_options_2017.csv
CREATE TABLE landscape_options_2017 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    buff INTEGER NOT NULL CHECK (buff IN (0, 1)),
    technology VARCHAR NOT NULL CHECK (technology IN ('flowStrip', 'hedge', 'fieldMarg', 'smallWet', 'othWood', 'othGras')),
    ini_share DOUBLE NOT NULL CHECK (ini_share BETWEEN 0 AND 1),
    max_share DOUBLE NOT NULL CHECK (max_share >= ini_share AND max_share <= 1),
    cost_lin_eur_ha DOUBLE NOT NULL CHECK (cost_lin_eur_ha > 0),
    costsaving0_eur_ha DOUBLE NOT NULL,
    max_increase DOUBLE NOT NULL CHECK (max_increase > 0 AND max_increase <= 1),
    relsubs0 DOUBLE NOT NULL,
    relsubs1 DOUBLE NOT NULL,
    subs0 DOUBLE NOT NULL,
    subs1 DOUBLE NOT NULL,
    pmp_sqr DOUBLE NOT NULL CHECK (pmp_sqr >= 0),
    pmp_lin DOUBLE NOT NULL,
    "case" INTEGER NOT NULL CHECK ("case" IN (0, 1, 2, 3, 4)),
    no3lea DOUBLE NOT NULL CHECK (no3lea >= 0),
    no3run DOUBLE NOT NULL CHECK (no3run >= 0),
    co2ero DOUBLE NOT NULL CHECK (co2ero >= 0),
    co2seq_t_ha DOUBLE NOT NULL CHECK (co2seq_t_ha <= 0),
    noc_ini_share DOUBLE NOT NULL CHECK (noc_ini_share > 0 AND noc_ini_share <= 1),
    woody_pct DOUBLE NOT NULL CHECK (woody_pct >= 0),
    grassy_pct DOUBLE NOT NULL CHECK (grassy_pct >= 0),
    wet_pct DOUBLE NOT NULL CHECK (wet_pct >= 0),
    PRIMARY KEY (region, buff, technology)
);
COMMENT ON TABLE landscape_options_2017 IS 'CAPRI''s landscape features for biodiversity v_Miti(cropMiti, mitiTechBiod, BioDiv) per regional unit (envind/landscape.gms; premCapMitTech off, ghgTechCali off), for both cases of %ghgTechBuff% (buff): the initial shares from the LUCAS shares of woody, grassy and wet features (CAPRI''s table, the NUTS 2 data; net of the buffer strips'' initial area with them on), capped at 13% for the features with a runoff or leaching effect, MaxShare 6% or the initial share, the effects per unit share (leaching, runoff, erosion, soil carbon; scaled by the strips'' effects with them on), CAPRI''s place-holder cost, the calibrated cost curve, costsaving0 from CAPRI''s ini run (0); tools/build/build_landscape_options.py, checked by tools/check/check_landscape.py The base year''s (2017): CAPREG''s 2017 levels and grassland N, the buffer strips'', tillage options'' and biochar''s 2017 tables, costsaving0 0 as at 2030 (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('landscape_options_2017', 'buff', NULL, 'open', 'CAPRI''s %ghgTechBuff% of the row (0 or 1; a switch, no unit)'),
  ('landscape_options_2017', 'ini_share', 'U_ratio', 'capri', 'IniShare: the feature''s share of the UAA'),
  ('landscape_options_2017', 'max_share', 'U_ratio', 'capri', 'MaxShare: max(0.06, IniShare) (landscape.gms l. 180-183)'),
  ('landscape_options_2017', 'cost_lin_eur_ha', 'U_EuPerHa', 'capri', 'costParLin per ha of UAA and unit share (CAPRI''s place holder), the base year''s money'),
  ('landscape_options_2017', 'costsaving0_eur_ha', 'U_EuPerHa', 'builder', 'costsaving0: the ini run''s v_Miti.m per ha of UAA (0 in every unit)'),
  ('landscape_options_2017', 'max_increase', 'U_ratio', 'capri', 'MaxIncrease'),
  ('landscape_options_2017', 'relsubs0', 'U_ratio', 'capri', 'relSubs0, relative to costParLin'),
  ('landscape_options_2017', 'relsubs1', 'U_ratio', 'capri', 'relSubs1, relative to costParLin'),
  ('landscape_options_2017', 'subs0', 'U_EuPerHa', 'builder', 'Subs0 per ha of UAA'),
  ('landscape_options_2017', 'subs1', 'U_EuPerHa', 'builder', 'Subs1 per ha of UAA'),
  ('landscape_options_2017', 'pmp_sqr', 'U_EuPerHa', 'builder', 'pmpParSqr per unit share squared, per ha of UAA'),
  ('landscape_options_2017', 'pmp_lin', 'U_EuPerHa', 'builder', 'pmpParLin per unit share, per ha of UAA'),
  ('landscape_options_2017', 'case', NULL, 'open', 'the calibration case of landscape.gms l. 386-465 (a category, no unit)'),
  ('landscape_options_2017', 'no3lea', 'U_ratio', 'capri', 'othImpact no3lea: the reduction of LEACHN_''s second factor per unit share'),
  ('landscape_options_2017', 'no3run', 'U_ratio', 'capri', 'othImpact no3run: the reduction of the runoff factors (RUNSURFN_, APPLN_, RUNTOTNETF_) per unit share'),
  ('landscape_options_2017', 'co2ero', 'U_ratio', 'capri', 'othImpact CO2ERO: the reduction of the erosion per unit share'),
  ('landscape_options_2017', 'co2seq_t_ha', 'U_TonCO2PerHa', 'capri', 'othImpact CO2SEQ: the soil carbon gained per ha of UAA, unit share and year (negative)'),
  ('landscape_options_2017', 'noc_ini_share', 'U_ratio', 'capri', 'noc''s IniShare: 1 - the features'' initial shares before the 13% cap (landscape.gms l. 187)'),
  ('landscape_options_2017', 'woody_pct', 'U_percent', 'capri', 'p_featCharShares(ru, woody) as the initial shares take it'),
  ('landscape_options_2017', 'grassy_pct', 'U_percent', 'capri', 'p_featCharShares(ru, grassy) as the initial shares take it'),
  ('landscape_options_2017', 'wet_pct', 'U_percent', 'capri', 'p_featCharShares(ru, wet)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/abatement/mitigation/landscape_buffer_maxshare_2030.csv
CREATE TABLE landscape_buffer_maxshare_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    biochar INTEGER NOT NULL CHECK (biochar IN (0, 1)),
    technology VARCHAR NOT NULL CHECK (technology IN ('Bufferbel1', 'Buffer1to5', 'Buffer5to10', 'Buffer10to30')),
    target VARCHAR NOT NULL CHECK (target IN ('NO3MAN', 'NO3SYN')),
    ini_share DOUBLE NOT NULL CHECK (ini_share BETWEEN 0 AND 1),
    max_share DOUBLE NOT NULL CHECK (max_share >= ini_share AND max_share <= 1),
    max_share_landscape DOUBLE NOT NULL CHECK (max_share_landscape >= ini_share AND max_share_landscape <= max_share),
    leach_red_max DOUBLE NOT NULL,
    run_red_max DOUBLE NOT NULL CHECK (run_red_max >= 0),
    PRIMARY KEY (region, biochar, technology, target)
);
COMMENT ON TABLE landscape_buffer_maxshare_2030 IS 'The buffer strips'' MaxShare with the landscape features on as well (envind/landscape.gms l. 263-301): the options'' cumulative reduction of leaching (p_leachRedMax; with biochar''s effect where %ghgTechBioChar% is 1, column biochar) and of runoff (p_runRedMax) at their maximum shares, and the wider classes'' MaxShare cut where the larger passes 1; tools/build/build_landscape_options.py, checked by tools/check/check_landscape.py The 2030 run''s (capri_data/2017/abatement/mitigation/landscape_buffer_maxshare.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('landscape_buffer_maxshare_2030', 'biochar', NULL, 'open', 'CAPRI''s %ghgTechBioChar% of the row (0 or 1; a switch, no unit)'),
  ('landscape_buffer_maxshare_2030', 'ini_share', 'U_ratio', 'capri', 'the class''s IniShare (buffer_strip_options.csv)'),
  ('landscape_buffer_maxshare_2030', 'max_share', 'U_ratio', 'capri', 'the class''s MaxShare of bufferStrips.gms'),
  ('landscape_buffer_maxshare_2030', 'max_share_landscape', 'U_ratio', 'capri', 'the class''s MaxShare after landscape.gms l. 281-301'),
  ('landscape_buffer_maxshare_2030', 'leach_red_max', 'U_ratio', 'capri', 'p_leachRedMax: the cumulative reduction of leaching at the options'' maximum shares'),
  ('landscape_buffer_maxshare_2030', 'run_red_max', 'U_ratio', 'capri', 'p_runRedMax: the cumulative reduction of runoff at the options'' maximum shares');

-- file: capri_data/2017/abatement/mitigation/landscape_buffer_maxshare_2017.csv
CREATE TABLE landscape_buffer_maxshare_2017 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    biochar INTEGER NOT NULL CHECK (biochar IN (0, 1)),
    technology VARCHAR NOT NULL CHECK (technology IN ('Bufferbel1', 'Buffer1to5', 'Buffer5to10', 'Buffer10to30')),
    target VARCHAR NOT NULL CHECK (target IN ('NO3MAN', 'NO3SYN')),
    ini_share DOUBLE NOT NULL CHECK (ini_share BETWEEN 0 AND 1),
    max_share DOUBLE NOT NULL CHECK (max_share >= ini_share AND max_share <= 1),
    max_share_landscape DOUBLE NOT NULL CHECK (max_share_landscape >= ini_share AND max_share_landscape <= max_share),
    leach_red_max DOUBLE NOT NULL,
    run_red_max DOUBLE NOT NULL CHECK (run_red_max >= 0),
    PRIMARY KEY (region, biochar, technology, target)
);
COMMENT ON TABLE landscape_buffer_maxshare_2017 IS 'The buffer strips'' MaxShare with the landscape features on as well (envind/landscape.gms l. 263-301): the options'' cumulative reduction of leaching (p_leachRedMax; with biochar''s effect where %ghgTechBioChar% is 1, column biochar) and of runoff (p_runRedMax) at their maximum shares, and the wider classes'' MaxShare cut where the larger passes 1; tools/build/build_landscape_options.py, checked by tools/check/check_landscape.py The base year''s (2017): the 2017 tables of the options (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('landscape_buffer_maxshare_2017', 'biochar', NULL, 'open', 'CAPRI''s %ghgTechBioChar% of the row (0 or 1; a switch, no unit)'),
  ('landscape_buffer_maxshare_2017', 'ini_share', 'U_ratio', 'capri', 'the class''s IniShare (buffer_strip_options.csv)'),
  ('landscape_buffer_maxshare_2017', 'max_share', 'U_ratio', 'capri', 'the class''s MaxShare of bufferStrips.gms'),
  ('landscape_buffer_maxshare_2017', 'max_share_landscape', 'U_ratio', 'capri', 'the class''s MaxShare after landscape.gms l. 281-301'),
  ('landscape_buffer_maxshare_2017', 'leach_red_max', 'U_ratio', 'capri', 'p_leachRedMax: the cumulative reduction of leaching at the options'' maximum shares'),
  ('landscape_buffer_maxshare_2017', 'run_red_max', 'U_ratio', 'capri', 'p_runRedMax: the cumulative reduction of runoff at the options'' maximum shares');

-- file: capri_data/2017/abatement/mitigation/urea_subst_option.csv
CREATE TABLE urea_subst_option (
    ms VARCHAR PRIMARY KEY REFERENCES capri_rall (code),
    frac_urea DOUBLE NOT NULL CHECK (frac_urea > 0 AND frac_urea <= 1),
    max_share DOUBLE NOT NULL CHECK (max_share > 0 AND max_share <= 1),
    nh3_othimpact DOUBLE NOT NULL,
    cost_lin_eur_t DOUBLE NOT NULL,
    relsubs0 DOUBLE NOT NULL,
    relsubs1 DOUBLE NOT NULL,
    subs0 DOUBLE NOT NULL,
    subs1 DOUBLE NOT NULL,
    pmp_sqr DOUBLE NOT NULL CHECK (pmp_sqr > 0),
    pmp_lin DOUBLE NOT NULL,
    "case" INTEGER NOT NULL CHECK ("case" IN (3, 4))
);
COMMENT ON TABLE urea_subst_option IS 'CAPRI''s urea substitution v_Miti(cropMiti, UreaSubst, NH3SYN) per member state: MaxShare the urea share of mineral N, the NH3 factor difference, the cost per t of N switched and the calibrated cost curve (envind/ammo_tech.gms l. 2353-2375, 2840-2977, 3041-3047, 3100-3107; tools/build/build_urea_subst_option.py)';
INSERT INTO value_units VALUES
  ('urea_subst_option', 'frac_urea', 'U_ratio', 'capri', 'p_fracUseFert(ms, Ureum)'),
  ('urea_subst_option', 'max_share', 'U_ratio', 'capri', 'MaxShare, share of the mineral N bought'),
  ('urea_subst_option', 'nh3_othimpact', 'U_ratio', 'capri', 'othImpact NH3SYN: the NH3 emission factor of urea less the others'''),
  ('urea_subst_option', 'cost_lin_eur_t', 'U_EuPerTon', 'builder', 'costParLin per t of N switched in the base year''s money: CAPRI''s base-year figure (ammo_tech.gms l. 2372-2375), the real cost of every simulation year (register FIX-17; CAPRI''s form as coded with supply.urea_cost_as_coded)'),
  ('urea_subst_option', 'relsubs0', 'U_ratio', 'capri', 'relSubs0, relative to costParLin'),
  ('urea_subst_option', 'relsubs1', 'U_ratio', 'capri', 'relSubs1, relative to costParLin'),
  ('urea_subst_option', 'subs0', 'U_EuPerTon', 'builder', 'Subs0 per t of N bought'),
  ('urea_subst_option', 'subs1', 'U_EuPerTon', 'builder', 'Subs1 per t of N bought'),
  ('urea_subst_option', 'pmp_sqr', 'U_EuPerTon', 'builder', 'pmpParSqr per unit of the share squared, per t of N bought'),
  ('urea_subst_option', 'pmp_lin', 'U_EuPerTon', 'builder', 'pmpParLin per unit of the share, per t of N bought'),
  ('urea_subst_option', 'case', NULL, 'open', 'the calibration case of ammo_tech.gms (a category, no unit)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/abatement/mitigation/legsh_option_2030.csv
CREATE TABLE legsh_option_2030 (
    region VARCHAR PRIMARY KEY REFERENCES regional_units (region),
    ms VARCHAR NOT NULL REFERENCES capri_rall (code),
    fleg_share DOUBLE NOT NULL CHECK (fleg_share BETWEEN 0 AND 1),
    nfix_rate_gras DOUBLE NOT NULL CHECK (nfix_rate_gras > 0 AND nfix_rate_gras < 0.15),
    biofix_ofar DOUBLE NOT NULL CHECK (biofix_ofar > 0 AND biofix_ofar < 1),
    othimpact_biofix DOUBLE NOT NULL CHECK (othimpact_biofix > 0),
    data_nitf_ofar DOUBLE NOT NULL CHECK (data_nitf_ofar > 0),
    mult_fact_nitf DOUBLE NOT NULL CHECK (mult_fact_nitf > 0),
    add_fact_nitf DOUBLE NOT NULL,
    need_share DOUBLE NOT NULL CHECK (need_share > 0 AND need_share < 1),
    cost_lin_eur_ha DOUBLE NOT NULL CHECK (cost_lin_eur_ha > 0),
    pmp_lin DOUBLE NOT NULL,
    pmp_sqr DOUBLE NOT NULL CHECK (pmp_sqr > 0),
    subs0 DOUBLE NOT NULL,
    subs1 DOUBLE NOT NULL,
    max_share DOUBLE NOT NULL CHECK (max_share > 0 AND max_share <= 1),
    fert_cost_gains DOUBLE NOT NULL CHECK (fert_cost_gains > 0)
);
COMMENT ON TABLE legsh_option_2030 IS 'CAPRI''s increased legume share in temporary grassland v_Miti(OFAR, LegSh, BioFix) per model region: othImpact BioFix, the share of other arable fodder''s N need it removes, its cost per ha of OFAR and CAPRI''s p_fertCostGains (envind/leg_share.gms l. 33-73, miti_data_jul15; tools/build/build_legsh_option.py) The 2030 run''s (capri_data/2017/abatement/mitigation/legsh_option.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('legsh_option_2030', 'fleg_share', 'U_ratio', 'capri', 'DATA(r, FLEG, LEVL, BAS): the fodder legumes'' share of other arable fodder'),
  ('legsh_option_2030', 'nfix_rate_gras', 'U_ratio', 'capri', 'p_nfixRate_gras of the member state (fertpar.gms; the GRAE rate where none)'),
  ('legsh_option_2030', 'biofix_ofar', 'U_ratio', 'capri', 'p_nitrFact(r, OFAR, BioFix)'),
  ('legsh_option_2030', 'othimpact_biofix', 'U_ratio', 'capri', 'othImpact BioFix of the member state: the relative change of OFAR''s fixation at share 1'),
  ('legsh_option_2030', 'data_nitf_ofar', 'U_kgperha', 'capri', 'DATA(r, OFAR, NITF, Y), fertned.gms'),
  ('legsh_option_2030', 'mult_fact_nitf', 'U_ratio', 'capri', 'v_cropNutNeedMultFact(r, NITF, T)'),
  ('legsh_option_2030', 'add_fact_nitf', 'U_kgperha', 'capri', 'v_cropNutNeedAddFact(r, NITF)'),
  ('legsh_option_2030', 'need_share', 'U_ratio', 'builder', 'the share of OFAR''s N need in NUTNED_ removed at share 1'),
  ('legsh_option_2030', 'cost_lin_eur_ha', 'U_EuPerHa', 'builder', 'costParLin per ha of OFAR x (1 - FLEG), the base year''s money'),
  ('legsh_option_2030', 'pmp_lin', 'U_EuPerHa', 'builder', 'pmpParLin per ha of OFAR x (1 - FLEG), without p_fertCostGains'),
  ('legsh_option_2030', 'pmp_sqr', 'U_EuPerHa', 'builder', 'pmpParSqr per unit of the share squared, per ha of OFAR x (1 - FLEG)'),
  ('legsh_option_2030', 'subs0', 'U_EuPerHa', 'builder', 'Subs0 per ha of OFAR x (1 - FLEG)'),
  ('legsh_option_2030', 'subs1', 'U_EuPerHa', 'builder', 'Subs1 per ha of OFAR x (1 - FLEG)'),
  ('legsh_option_2030', 'max_share', 'U_ratio', 'capri', 'MaxShare, share of OFAR'),
  ('legsh_option_2030', 'fert_cost_gains', 'U_EuPerHa', 'capri', 'p_fertCostGains (envind/leg_share.gms l. 53-73): the N need removed at share 1 at the member state''s unit value of NITF, per ha of OFAR, the model''s money; CAPRI adds it to pmpParLin');

-- the three animal option tables share their effect columns: relative changes per unit of the option's parameter

-- file: capri_data/2017/abatement/mitigation/legsh_option_2017.csv
CREATE TABLE legsh_option_2017 (
    region VARCHAR PRIMARY KEY REFERENCES regional_units (region),
    ms VARCHAR NOT NULL REFERENCES capri_rall (code),
    fleg_share DOUBLE NOT NULL CHECK (fleg_share BETWEEN 0 AND 1),
    nfix_rate_gras DOUBLE NOT NULL CHECK (nfix_rate_gras > 0 AND nfix_rate_gras < 0.15),
    biofix_ofar DOUBLE NOT NULL CHECK (biofix_ofar > 0 AND biofix_ofar < 1),
    othimpact_biofix DOUBLE NOT NULL CHECK (othimpact_biofix > 0),
    data_nitf_ofar DOUBLE NOT NULL CHECK (data_nitf_ofar > 0),
    mult_fact_nitf DOUBLE NOT NULL CHECK (mult_fact_nitf > 0),
    add_fact_nitf DOUBLE NOT NULL,
    need_share DOUBLE NOT NULL CHECK (need_share > 0 AND need_share < 1),
    cost_lin_eur_ha DOUBLE NOT NULL CHECK (cost_lin_eur_ha > 0),
    pmp_lin DOUBLE NOT NULL,
    pmp_sqr DOUBLE NOT NULL CHECK (pmp_sqr > 0),
    subs0 DOUBLE NOT NULL,
    subs1 DOUBLE NOT NULL,
    max_share DOUBLE NOT NULL CHECK (max_share > 0 AND max_share <= 1),
    fert_cost_gains DOUBLE NOT NULL CHECK (fert_cost_gains > 0)
);
COMMENT ON TABLE legsh_option_2017 IS 'CAPRI''s increased legume share in temporary grassland v_Miti(OFAR, LegSh, BioFix) per model region: othImpact BioFix, the share of other arable fodder''s N need it removes, its cost per ha of OFAR and CAPRI''s p_fertCostGains (envind/leg_share.gms l. 33-73, miti_data_jul15; tools/build/build_legsh_option.py) The base year''s (2017): CAPREG''''s 2017 crop N data, the base year''''s need factors, inflation 1 (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('legsh_option_2017', 'fleg_share', 'U_ratio', 'capri', 'DATA(r, FLEG, LEVL, BAS): the fodder legumes'' share of other arable fodder'),
  ('legsh_option_2017', 'nfix_rate_gras', 'U_ratio', 'capri', 'p_nfixRate_gras of the member state (fertpar.gms; the GRAE rate where none)'),
  ('legsh_option_2017', 'biofix_ofar', 'U_ratio', 'capri', 'p_nitrFact(r, OFAR, BioFix)'),
  ('legsh_option_2017', 'othimpact_biofix', 'U_ratio', 'capri', 'othImpact BioFix of the member state: the relative change of OFAR''s fixation at share 1'),
  ('legsh_option_2017', 'data_nitf_ofar', 'U_kgperha', 'capri', 'DATA(r, OFAR, NITF, Y), fertned.gms'),
  ('legsh_option_2017', 'mult_fact_nitf', 'U_ratio', 'capri', 'v_cropNutNeedMultFact(r, NITF, T)'),
  ('legsh_option_2017', 'add_fact_nitf', 'U_kgperha', 'capri', 'v_cropNutNeedAddFact(r, NITF)'),
  ('legsh_option_2017', 'need_share', 'U_ratio', 'builder', 'the share of OFAR''s N need in NUTNED_ removed at share 1'),
  ('legsh_option_2017', 'cost_lin_eur_ha', 'U_EuPerHa', 'builder', 'costParLin per ha of OFAR x (1 - FLEG), the base year''s money'),
  ('legsh_option_2017', 'pmp_lin', 'U_EuPerHa', 'builder', 'pmpParLin per ha of OFAR x (1 - FLEG), without p_fertCostGains'),
  ('legsh_option_2017', 'pmp_sqr', 'U_EuPerHa', 'builder', 'pmpParSqr per unit of the share squared, per ha of OFAR x (1 - FLEG)'),
  ('legsh_option_2017', 'subs0', 'U_EuPerHa', 'builder', 'Subs0 per ha of OFAR x (1 - FLEG)'),
  ('legsh_option_2017', 'subs1', 'U_EuPerHa', 'builder', 'Subs1 per ha of OFAR x (1 - FLEG)'),
  ('legsh_option_2017', 'max_share', 'U_ratio', 'capri', 'MaxShare, share of OFAR'),
  ('legsh_option_2017', 'fert_cost_gains', 'U_EuPerHa', 'capri', 'p_fertCostGains (envind/leg_share.gms l. 53-73): the N need removed at share 1 at the member state''s unit value of NITF, per ha of OFAR, the model''s money; CAPRI adds it to pmpParLin');

-- the three animal option tables share their effect columns: relative changes per unit of the option's parameter
-- file: capri_data/baselines/capri_greendeal_ref/1730/abatement/mitigation/genetics_effects_2030.csv
CREATE TABLE genetics_effects_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    option VARCHAR NOT NULL CHECK (option IN ('genet_yld', 'genet_eff')),
    tech_param VARCHAR NOT NULL CHECK (tech_param IN ('ghgTechMYld', 'ghgTechFEff')),
    elig_share DOUBLE NOT NULL CHECK (elig_share > 0 AND elig_share <= 1),
    d_milk_rel DOUBLE NOT NULL, d_ener_rel DOUBLE NOT NULL, d_crpr_rel DOUBLE NOT NULL, d_drmn_rel DOUBLE NOT NULL,
    d_drmx_rel DOUBLE NOT NULL, d_mann_rel DOUBLE NOT NULL,
    cost_floor DOUBLE NOT NULL CHECK (cost_floor >= 0),
    cost_per_unit DOUBLE NOT NULL CHECK (cost_per_unit >= 0),
    relsubs0 DOUBLE NOT NULL CHECK (relsubs0 >= 0),
    relsubs1 DOUBLE NOT NULL CHECK (relsubs1 > relsubs0),
    max_share DOUBLE NOT NULL CHECK (max_share > 0 AND max_share <= 1),
    dsav DOUBLE,
    PRIMARY KEY (region, animal, option)
);
COMMENT ON TABLE genetics_effects_2030 IS 'CAPRI''s breeding options (envind/breeding.gms) on the model''s animals (tools/build/build_genetics_effects.py) The 2030 run''s (capri_data/2017/abatement/mitigation/genetics_effects.csv until 5 December 2026, KNOWN_ISSUES K253).';

-- file: capri_data/2017/abatement/mitigation/genetics_effects_2017.csv
CREATE TABLE genetics_effects_2017 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    option VARCHAR NOT NULL CHECK (option IN ('genet_yld', 'genet_eff')),
    tech_param VARCHAR NOT NULL CHECK (tech_param IN ('ghgTechMYld', 'ghgTechFEff')),
    elig_share DOUBLE NOT NULL CHECK (elig_share > 0 AND elig_share <= 1),
    d_milk_rel DOUBLE NOT NULL, d_ener_rel DOUBLE NOT NULL, d_crpr_rel DOUBLE NOT NULL, d_drmn_rel DOUBLE NOT NULL,
    d_drmx_rel DOUBLE NOT NULL, d_mann_rel DOUBLE NOT NULL,
    cost_floor DOUBLE NOT NULL CHECK (cost_floor >= 0),
    cost_per_unit DOUBLE NOT NULL CHECK (cost_per_unit >= 0),
    relsubs0 DOUBLE NOT NULL CHECK (relsubs0 >= 0),
    relsubs1 DOUBLE NOT NULL CHECK (relsubs1 > relsubs0),
    max_share DOUBLE NOT NULL CHECK (max_share > 0 AND max_share <= 1),
    dsav DOUBLE,
    PRIMARY KEY (region, animal, option)
);
COMMENT ON TABLE genetics_effects_2017 IS 'CAPRI''s breeding options (envind/breeding.gms) on the model''s animals (tools/build/build_genetics_effects.py) The base year''s (2017): the 2030 calibration''s terms per head without CAPRI''''s ini-run costsaving0 (DEP-30''''s rule at the base point; KNOWN_ISSUES K253).';

-- file: capri_data/baselines/capri_greendeal_ref/1730/abatement/mitigation/lownfeed_effects_2030.csv
CREATE TABLE lownfeed_effects_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    option VARCHAR NOT NULL CHECK (option = 'lowNFeed'),
    tech_param VARCHAR NOT NULL CHECK (tech_param = 'ghgTechLowNFeed'),
    elig_share DOUBLE NOT NULL CHECK (elig_share > 0 AND elig_share <= 1),
    d_milk_rel DOUBLE NOT NULL, d_ener_rel DOUBLE NOT NULL, d_crpr_rel DOUBLE NOT NULL CHECK (d_crpr_rel <= 0),
    d_drmn_rel DOUBLE NOT NULL, d_drmx_rel DOUBLE NOT NULL, d_mann_rel DOUBLE NOT NULL CHECK (d_mann_rel <= 0),
    cost_floor DOUBLE NOT NULL CHECK (cost_floor >= 0),
    cost_per_unit DOUBLE NOT NULL CHECK (cost_per_unit >= 0),
    relsubs0 DOUBLE NOT NULL CHECK (relsubs0 >= 0),
    relsubs1 DOUBLE NOT NULL CHECK (relsubs1 > relsubs0),
    gamma_floor DOUBLE NOT NULL CHECK (gamma_floor > 0),
    dsav DOUBLE NOT NULL,
    PRIMARY KEY (region, animal, option)
);
COMMENT ON TABLE lownfeed_effects_2030 IS 'CAPRI''s low-protein feeding option LowNFeed (envind/low_n_feed.gms) on the model''s animals (tools/build/build_lownfeed_effects.py) The 2030 run''s (capri_data/2017/abatement/mitigation/lownfeed_effects.csv until 5 December 2026, KNOWN_ISSUES K253).';

-- file: capri_data/2017/abatement/mitigation/lownfeed_effects_2017.csv
CREATE TABLE lownfeed_effects_2017 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    option VARCHAR NOT NULL CHECK (option = 'lowNFeed'),
    tech_param VARCHAR NOT NULL CHECK (tech_param = 'ghgTechLowNFeed'),
    elig_share DOUBLE NOT NULL CHECK (elig_share > 0 AND elig_share <= 1),
    d_milk_rel DOUBLE NOT NULL, d_ener_rel DOUBLE NOT NULL, d_crpr_rel DOUBLE NOT NULL CHECK (d_crpr_rel <= 0),
    d_drmn_rel DOUBLE NOT NULL, d_drmx_rel DOUBLE NOT NULL, d_mann_rel DOUBLE NOT NULL CHECK (d_mann_rel <= 0),
    cost_floor DOUBLE NOT NULL CHECK (cost_floor >= 0),
    cost_per_unit DOUBLE NOT NULL CHECK (cost_per_unit >= 0),
    relsubs0 DOUBLE NOT NULL CHECK (relsubs0 >= 0),
    relsubs1 DOUBLE NOT NULL CHECK (relsubs1 > relsubs0),
    gamma_floor DOUBLE NOT NULL CHECK (gamma_floor > 0),
    dsav DOUBLE NOT NULL,
    PRIMARY KEY (region, animal, option)
);
COMMENT ON TABLE lownfeed_effects_2017 IS 'CAPRI''s low-protein feeding option LowNFeed (envind/low_n_feed.gms) on the model''s animals (tools/build/build_lownfeed_effects.py) The base year''s (2017): the 2030 calibration''s terms per head without CAPRI''''s ini-run costsaving0 (DEP-30''''s rule at the base point; KNOWN_ISSUES K253).';

-- file: capri_data/baselines/capri_greendeal_ref/1730/abatement/mitigation/lownfeed_effects_members_2030.csv
CREATE TABLE lownfeed_effects_members_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    member VARCHAR NOT NULL CHECK (member IN ('DCOL', 'DCOH', 'SCOW', 'BULL', 'BULH', 'HEIL', 'HEIH', 'HEIR', 'CAMF',
                                              'CAFF', 'CAMR', 'CAFR', 'PIGF', 'SOWS', 'POUF', 'HENS', 'SHGM', 'SHGF')),
    option VARCHAR NOT NULL CHECK (option = 'lowNFeed'),
    tech_param VARCHAR NOT NULL CHECK (tech_param = 'ghgTechLowNFeed'),
    elig_share DOUBLE NOT NULL CHECK (elig_share > 0 AND elig_share <= 1),
    d_milk_rel DOUBLE NOT NULL, d_ener_rel DOUBLE NOT NULL, d_crpr_rel DOUBLE NOT NULL CHECK (d_crpr_rel <= 0),
    d_drmn_rel DOUBLE NOT NULL, d_drmx_rel DOUBLE NOT NULL, d_mann_rel DOUBLE NOT NULL CHECK (d_mann_rel <= 0),
    cost_floor DOUBLE NOT NULL CHECK (cost_floor >= 0),
    cost_per_unit DOUBLE NOT NULL CHECK (cost_per_unit >= 0),
    relsubs0 DOUBLE NOT NULL CHECK (relsubs0 >= 0),
    relsubs1 DOUBLE NOT NULL CHECK (relsubs1 > relsubs0),
    gamma_floor DOUBLE NOT NULL CHECK (gamma_floor > 0),
    levl_capri DOUBLE NOT NULL CHECK (levl_capri > 0),
    herd_per_levl DOUBLE NOT NULL CHECK (herd_per_levl > 0),
    dsav DOUBLE NOT NULL,
    costsaving0 DOUBLE NOT NULL,            -- CAPRI's ini-run marginal value of the share per model head (DEP-30)
    PRIMARY KEY (region, animal, member, option)
);
COMMENT ON TABLE lownfeed_effects_members_2030 IS 'CAPRI''s low-protein feeding per CAPRI activity of the model animal (v_Miti per MAACT, register DEP-53''s second stage): each activity''s own cut, MaxShare, protein and manure N changes and cost factor; the table lownfeed_effects.csv is their LEVL-weighted aggregate (tools/build/build_lownfeed_effects.py) The 2030 run''s (capri_data/2017/abatement/mitigation/lownfeed_effects_members.csv until 5 December 2026, KNOWN_ISSUES K253).';

-- file: capri_data/2017/abatement/mitigation/lownfeed_effects_members_2017.csv
CREATE TABLE lownfeed_effects_members_2017 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    member VARCHAR NOT NULL CHECK (member IN ('DCOL', 'DCOH', 'SCOW', 'BULL', 'BULH', 'HEIL', 'HEIH', 'HEIR', 'CAMF',
                                              'CAFF', 'CAMR', 'CAFR', 'PIGF', 'SOWS', 'POUF', 'HENS', 'SHGM', 'SHGF')),
    option VARCHAR NOT NULL CHECK (option = 'lowNFeed'),
    tech_param VARCHAR NOT NULL CHECK (tech_param = 'ghgTechLowNFeed'),
    elig_share DOUBLE NOT NULL CHECK (elig_share > 0 AND elig_share <= 1),
    d_milk_rel DOUBLE NOT NULL, d_ener_rel DOUBLE NOT NULL, d_crpr_rel DOUBLE NOT NULL CHECK (d_crpr_rel <= 0),
    d_drmn_rel DOUBLE NOT NULL, d_drmx_rel DOUBLE NOT NULL, d_mann_rel DOUBLE NOT NULL CHECK (d_mann_rel <= 0),
    cost_floor DOUBLE NOT NULL CHECK (cost_floor >= 0),
    cost_per_unit DOUBLE NOT NULL CHECK (cost_per_unit >= 0),
    relsubs0 DOUBLE NOT NULL CHECK (relsubs0 >= 0),
    relsubs1 DOUBLE NOT NULL CHECK (relsubs1 > relsubs0),
    gamma_floor DOUBLE NOT NULL CHECK (gamma_floor > 0),
    levl_capri DOUBLE NOT NULL CHECK (levl_capri > 0),
    herd_per_levl DOUBLE NOT NULL CHECK (herd_per_levl > 0),
    dsav DOUBLE NOT NULL,
    costsaving0 DOUBLE,   -- empty: no ini calibration run at the base year (K253)
    PRIMARY KEY (region, animal, member, option)
);
COMMENT ON TABLE lownfeed_effects_members_2017 IS 'CAPRI''s low-protein feeding per CAPRI activity of the model animal (v_Miti per MAACT, register DEP-53''s second stage): each activity''s own cut, MaxShare, protein and manure N changes and cost factor; the table lownfeed_effects.csv is their LEVL-weighted aggregate (tools/build/build_lownfeed_effects.py) The base year''s (2017): the 2030 calibration''s terms per head without CAPRI''''s ini-run costsaving0 (DEP-30''''s rule at the base point; KNOWN_ISSUES K253).';

-- file: capri_data/baselines/capri_greendeal_ref/1730/abatement/mitigation/genetics_effects_members_2030.csv
CREATE TABLE genetics_effects_members_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    member VARCHAR NOT NULL CHECK (member IN ('SCOW', 'BULL', 'BULH', 'HEIL', 'HEIH', 'CAMF', 'CAFF', 'CAMR', 'CAFR',
                                              'SHGF')),
    option VARCHAR NOT NULL CHECK (option = 'genet_eff'),
    tech_param VARCHAR NOT NULL CHECK (tech_param = 'ghgTechFEff'),
    elig_share DOUBLE NOT NULL CHECK (elig_share > 0 AND elig_share <= 1),
    d_milk_rel DOUBLE NOT NULL, d_ener_rel DOUBLE NOT NULL CHECK (d_ener_rel <= 0),
    d_crpr_rel DOUBLE NOT NULL CHECK (d_crpr_rel <= 0), d_drmn_rel DOUBLE NOT NULL, d_drmx_rel DOUBLE NOT NULL,
    d_mann_rel DOUBLE NOT NULL CHECK (d_mann_rel <= 0),
    cost_floor DOUBLE NOT NULL CHECK (cost_floor >= 0),
    cost_per_unit DOUBLE NOT NULL CHECK (cost_per_unit >= 0),
    relsubs0 DOUBLE NOT NULL CHECK (relsubs0 >= 0),
    relsubs1 DOUBLE NOT NULL CHECK (relsubs1 > relsubs0),
    gamma_floor DOUBLE NOT NULL CHECK (gamma_floor > 0),
    max_share DOUBLE NOT NULL CHECK (max_share > 0 AND max_share <= 1),
    levl_capri DOUBLE NOT NULL CHECK (levl_capri > 0),
    herd_per_levl DOUBLE NOT NULL CHECK (herd_per_levl > 0),
    dsav DOUBLE,
    costsaving0 DOUBLE,            -- CAPRI's ini-run marginal value of the share per model head (DEP-30)
    PRIMARY KEY (region, animal, member, option)
);
COMMENT ON TABLE genetics_effects_members_2030 IS 'CAPRI''s breeding for feed efficiency genet_eff per CAPRI activity of the model animal (v_Miti per MAACT, register DEP-53''s second stage): each activity''s own MaxShare, manure N change (its simulation-year MANN and CRPR_EXPT), cost floor per model head (EUR 2 per place) and cost-saving drop; not the aggregate behind genetics_effects.csv (tools/build/build_genetics_effects.py) The 2030 run''s (capri_data/2017/abatement/mitigation/genetics_effects_members.csv until 5 December 2026, KNOWN_ISSUES K253).';

-- file: capri_data/2017/abatement/mitigation/genetics_effects_members_2017.csv
CREATE TABLE genetics_effects_members_2017 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    member VARCHAR NOT NULL CHECK (member IN ('SCOW', 'BULL', 'BULH', 'HEIL', 'HEIH', 'CAMF', 'CAFF', 'CAMR', 'CAFR',
                                              'SHGF')),
    option VARCHAR NOT NULL CHECK (option = 'genet_eff'),
    tech_param VARCHAR NOT NULL CHECK (tech_param = 'ghgTechFEff'),
    elig_share DOUBLE NOT NULL CHECK (elig_share > 0 AND elig_share <= 1),
    d_milk_rel DOUBLE NOT NULL, d_ener_rel DOUBLE NOT NULL CHECK (d_ener_rel <= 0),
    d_crpr_rel DOUBLE NOT NULL CHECK (d_crpr_rel <= 0), d_drmn_rel DOUBLE NOT NULL, d_drmx_rel DOUBLE NOT NULL,
    d_mann_rel DOUBLE NOT NULL CHECK (d_mann_rel <= 0),
    cost_floor DOUBLE NOT NULL CHECK (cost_floor >= 0),
    cost_per_unit DOUBLE NOT NULL CHECK (cost_per_unit >= 0),
    relsubs0 DOUBLE NOT NULL CHECK (relsubs0 >= 0),
    relsubs1 DOUBLE NOT NULL CHECK (relsubs1 > relsubs0),
    gamma_floor DOUBLE NOT NULL CHECK (gamma_floor > 0),
    max_share DOUBLE NOT NULL CHECK (max_share > 0 AND max_share <= 1),
    levl_capri DOUBLE NOT NULL CHECK (levl_capri > 0),
    herd_per_levl DOUBLE NOT NULL CHECK (herd_per_levl > 0),
    dsav DOUBLE,
    costsaving0 DOUBLE,            -- CAPRI's ini-run marginal value of the share per model head (DEP-30)
    PRIMARY KEY (region, animal, member, option)
);
COMMENT ON TABLE genetics_effects_members_2017 IS 'CAPRI''s breeding for feed efficiency genet_eff per CAPRI activity of the model animal (v_Miti per MAACT, register DEP-53''s second stage): each activity''s own MaxShare, manure N change (its simulation-year MANN and CRPR_EXPT), cost floor per model head (EUR 2 per place) and cost-saving drop; not the aggregate behind genetics_effects.csv (tools/build/build_genetics_effects.py) The base year''s (2017): the 2030 calibration''s terms per head without CAPRI''''s ini-run costsaving0 (DEP-30''''s rule at the base point; KNOWN_ISSUES K253).';

-- file: capri_data/baselines/capri_greendeal_ref/1730/abatement/mitigation/supplement_effects_2030.csv
CREATE TABLE supplement_effects_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    option VARCHAR NOT NULL CHECK (option IN ('LINE_Tot', 'Nitr_Tot', '3NOP_Tot')),
    tech_param VARCHAR NOT NULL CHECK (tech_param = 'ghgTechLineNitr'),
    param_switch INTEGER NOT NULL CHECK (param_switch IN (0, 1)),
    elig_share DOUBLE NOT NULL CHECK (elig_share > 0 AND elig_share <= 1),
    d_milk_rel DOUBLE NOT NULL, d_ener_rel DOUBLE NOT NULL, d_crpr_rel DOUBLE NOT NULL, d_drmn_rel DOUBLE NOT NULL,
    d_drmx_rel DOUBLE NOT NULL, d_mann_rel DOUBLE NOT NULL,
    cost_floor DOUBLE NOT NULL CHECK (cost_floor >= 0),
    cost_per_unit DOUBLE NOT NULL CHECK (cost_per_unit > 0),
    relsubs0 DOUBLE NOT NULL CHECK (relsubs0 >= 0),
    relsubs1 DOUBLE NOT NULL CHECK (relsubs1 > relsubs0),
    gamma_floor DOUBLE NOT NULL CHECK (gamma_floor > 0),
    ch4ent_rel DOUBLE NOT NULL CHECK (ch4ent_rel > -1 AND ch4ent_rel <= 0),
    shr_of_dm DOUBLE NOT NULL CHECK (shr_of_dm > 0 AND shr_of_dm < 1),
    dm_intake DOUBLE NOT NULL CHECK (dm_intake > 0),
    dsav DOUBLE NOT NULL,
    PRIMARY KEY (region, animal, option)
);
COMMENT ON TABLE supplement_effects_2030 IS 'CAPRI''s feed supplements linseed, nitrate and 3-NOP (envind/line_nitr.gms) on the model''s animals, on CAPRI''s 2030 requirements per activity (sim_ini_21730 p_animReq; tools/build/build_supplement_effects.py) The 2030 run''s (capri_data/2017/abatement/mitigation/supplement_effects.csv until 5 December 2026, KNOWN_ISSUES K253).';

-- file: capri_data/2017/abatement/mitigation/supplement_effects_2017.csv
CREATE TABLE supplement_effects_2017 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    option VARCHAR NOT NULL CHECK (option IN ('LINE_Tot', 'Nitr_Tot', '3NOP_Tot')),
    tech_param VARCHAR NOT NULL CHECK (tech_param = 'ghgTechLineNitr'),
    param_switch INTEGER NOT NULL CHECK (param_switch IN (0, 1)),
    elig_share DOUBLE NOT NULL CHECK (elig_share > 0 AND elig_share <= 1),
    d_milk_rel DOUBLE NOT NULL, d_ener_rel DOUBLE NOT NULL, d_crpr_rel DOUBLE NOT NULL, d_drmn_rel DOUBLE NOT NULL,
    d_drmx_rel DOUBLE NOT NULL, d_mann_rel DOUBLE NOT NULL,
    cost_floor DOUBLE NOT NULL CHECK (cost_floor >= 0),
    cost_per_unit DOUBLE NOT NULL CHECK (cost_per_unit > 0),
    relsubs0 DOUBLE NOT NULL CHECK (relsubs0 >= 0),
    relsubs1 DOUBLE NOT NULL CHECK (relsubs1 > relsubs0),
    gamma_floor DOUBLE NOT NULL CHECK (gamma_floor > 0),
    ch4ent_rel DOUBLE NOT NULL CHECK (ch4ent_rel > -1 AND ch4ent_rel <= 0),
    shr_of_dm DOUBLE NOT NULL CHECK (shr_of_dm > 0 AND shr_of_dm < 1),
    dm_intake DOUBLE NOT NULL CHECK (dm_intake > 0),
    dsav DOUBLE NOT NULL,
    PRIMARY KEY (region, animal, option)
);
COMMENT ON TABLE supplement_effects_2017 IS 'CAPRI''s feed supplements linseed, nitrate and 3-NOP (envind/line_nitr.gms) on the model''s animals, on CAPRI''s 2030 requirements per activity (sim_ini_21730 p_animReq; tools/build/build_supplement_effects.py) The base year''s (2017): the 2030 calibration''s terms per head without CAPRI''''s ini-run costsaving0 (DEP-30''''s rule at the base point; KNOWN_ISSUES K253).';

-- file: capri_data/baselines/capri_greendeal_ref/1730/abatement/mitigation/supplement_effects_members_2030.csv
CREATE TABLE supplement_effects_members_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    member VARCHAR NOT NULL CHECK (member IN ('DCOL', 'DCOH', 'SCOW', 'BULL', 'BULH', 'HEIL', 'HEIH', 'HEIR', 'CAMF',
                                              'CAFF', 'CAMR', 'CAFR')),
    option VARCHAR NOT NULL CHECK (option IN ('LINE_Tot', 'Nitr_Tot', '3NOP_Tot')),
    tech_param VARCHAR NOT NULL CHECK (tech_param = 'ghgTechLineNitr'),
    param_switch INTEGER NOT NULL CHECK (param_switch IN (0, 1)),
    elig_share DOUBLE NOT NULL CHECK (elig_share > 0 AND elig_share <= 1),
    d_milk_rel DOUBLE NOT NULL, d_ener_rel DOUBLE NOT NULL, d_crpr_rel DOUBLE NOT NULL, d_drmn_rel DOUBLE NOT NULL,
    d_drmx_rel DOUBLE NOT NULL, d_mann_rel DOUBLE NOT NULL,
    cost_floor DOUBLE NOT NULL CHECK (cost_floor >= 0),
    cost_per_unit DOUBLE NOT NULL CHECK (cost_per_unit > 0),
    relsubs0 DOUBLE NOT NULL CHECK (relsubs0 >= 0),
    relsubs1 DOUBLE NOT NULL CHECK (relsubs1 > relsubs0),
    gamma_floor DOUBLE NOT NULL CHECK (gamma_floor > 0),
    ch4ent_rel DOUBLE NOT NULL CHECK (ch4ent_rel > -1 AND ch4ent_rel <= 0),
    shr_of_dm DOUBLE NOT NULL CHECK (shr_of_dm > 0 AND shr_of_dm < 1),
    dm_intake DOUBLE NOT NULL CHECK (dm_intake > 0),
    levl_capri DOUBLE NOT NULL CHECK (levl_capri > 0),
    herd_per_levl DOUBLE NOT NULL CHECK (herd_per_levl > 0),
    dsav DOUBLE NOT NULL,
    costsaving0 DOUBLE NOT NULL,            -- CAPRI's ini-run marginal value of the share per model head (DEP-30)
    PRIMARY KEY (region, animal, member, option)
);
COMMENT ON TABLE supplement_effects_members_2030 IS 'CAPRI''s feed supplements per CAPRI activity of the model animal (v_Miti per MAACT, register DEP-53): each activity''s own MaxShare, effects, cost and intake; the table supplement_effects.csv is their LEVL x MaxShare weighted aggregate (tools/build/build_supplement_effects.py) The 2030 run''s (capri_data/2017/abatement/mitigation/supplement_effects_members.csv until 5 December 2026, KNOWN_ISSUES K253).';

INSERT INTO value_units SELECT t, c, 'U_ratio', 'builder', 'relative change per unit of the option''s parameter'
FROM (VALUES ('genetics_effects_2030'), ('genetics_effects_members_2030'), ('lownfeed_effects_2030'), ('lownfeed_effects_members_2030'),
             ('supplement_effects_2030'), ('supplement_effects_members_2030')) a(t),
     (VALUES ('d_milk_rel'), ('d_ener_rel'), ('d_crpr_rel'), ('d_drmn_rel'), ('d_drmx_rel'), ('d_mann_rel'),
             ('elig_share'), ('relsubs0'), ('relsubs1')) b(c);
INSERT INTO value_units SELECT t, c, 'U_EuPerHd', 'builder', 'EUR per head adopting (cost = max(floor, per unit x parameter)); dsav: CAPRI''s cost-saving drop between its two calibration runs'
FROM (VALUES ('genetics_effects_2030'), ('genetics_effects_members_2030'), ('lownfeed_effects_2030'), ('lownfeed_effects_members_2030'),
             ('supplement_effects_2030'), ('supplement_effects_members_2030')) a(t),
     (VALUES ('cost_floor'), ('cost_per_unit'), ('dsav')) b(c);
INSERT INTO value_units SELECT t, 'costsaving0', 'U_EuPerHd', 'builder', 'CAPRI''s ini-run marginal value of the share (v_Miti.m of costsavings_ini_21730) per model head of the activity, in 2017 money (tools/lib/_capri_costsavings.py costsaving0_members)'
FROM (VALUES ('genetics_effects_members_2030'), ('lownfeed_effects_members_2030'), ('supplement_effects_members_2030')) a(t);
INSERT INTO value_units VALUES
  ('genetics_effects_2030', 'max_share', 'U_ratio', 'capri', 'MaxShare of breeding.gms (0.002, its cap)'),
  ('genetics_effects_members_2030', 'max_share', 'U_ratio', 'capri', 'MaxShare of breeding.gms for the activity (0.002, its cap, lowered to the max calibration run''s level + 2e-6 where smaller)'),
  ('genetics_effects_members_2030', 'gamma_floor', 'U_ratio', 'capri', 'floor of the curvature relative to costParLin (breeding.gms l. 452)'),
  ('genetics_effects_members_2030', 'levl_capri', 'U_1000hd', 'capri', 'CAPRI''s 2030 LEVL of the activity (the 2030 reference''s, capri_mann_days_2030.csv), as the cost-saving drop''s'),
  ('genetics_effects_members_2030', 'herd_per_levl', 'U_ratio', 'builder', 'the activity''s model heads per CAPRI level unit in a 2030 run: its stall share x the 2030 herd / CAPRI''s 2030 LEVL (tools/lib/_member_heads.py; CAPREG''s 2017 HERD / LEVL until 2 December 2026, K244)'),
  ('lownfeed_effects_2030', 'gamma_floor', 'U_ratio', 'builder', 'floor of the curvature relative to costParLin'),
  ('supplement_effects_2030', 'gamma_floor', 'U_ratio', 'builder', 'floor of the curvature relative to costParLin'),
  ('supplement_effects_2030', 'ch4ent_rel', 'U_ratio', 'builder', 'relative change of enteric CH4 of the adopting animals'),
  ('supplement_effects_2030', 'shr_of_dm', 'U_ratio', 'capri', 'ShrOfDM, the supplement''s share of dry matter'),
  ('supplement_effects_2030', 'dm_intake', 'U_kgperhd', 'builder', 'dry-matter intake per head and year: 365 x CAPRI''s 2030 p_animReq(DRMA) of the animal''s activities, weighted by their places (LEVL x DAYS / 365)'),
  ('supplement_effects_2030', 'param_switch', NULL, 'open', 'a switch (1 on)'),
  ('supplement_effects_members_2030', 'gamma_floor', 'U_ratio', 'builder', 'floor of the curvature relative to costParLin'),
  ('supplement_effects_members_2030', 'ch4ent_rel', 'U_ratio', 'builder', 'relative change of enteric CH4 of the adopting heads of the activity'),
  ('supplement_effects_members_2030', 'shr_of_dm', 'U_ratio', 'capri', 'ShrOfDM, the supplement''s share of dry matter'),
  ('supplement_effects_members_2030', 'dm_intake', 'U_kgperhd', 'capri', 'dry-matter intake per head and year: 365 x CAPRI''s 2030 p_animReq(DRMA) of the activity'),
  ('supplement_effects_members_2030', 'levl_capri', 'U_1000hd', 'capri', 'CAPRI''s 2017 LEVL of the activity (res_17 at Y), the weight of the aggregate'),
  ('supplement_effects_members_2030', 'herd_per_levl', 'U_ratio', 'builder', 'the activity''s model heads per CAPRI level unit in a 2030 run: its stall share x the 2030 herd / CAPRI''s 2030 LEVL (tools/lib/_member_heads.py; CAPREG''s 2017 HERD / LEVL until 2 December 2026, K244)'),
  ('supplement_effects_members_2030', 'param_switch', NULL, 'open', 'a switch (1 on)'),
  ('lownfeed_effects_members_2030', 'gamma_floor', 'U_ratio', 'builder', 'floor of the curvature relative to costParLin'),
  ('lownfeed_effects_members_2030', 'levl_capri', 'U_1000hd', 'capri', 'CAPRI''s 2030 LEVL of the activity (sim_ini_21730 at Y), the weight of the aggregate'),
  ('lownfeed_effects_members_2030', 'herd_per_levl', 'U_ratio', 'builder', 'the activity''s model heads per CAPRI level unit in a 2030 run: its stall share x the 2030 herd / CAPRI''s 2030 LEVL (tools/lib/_member_heads.py; CAPREG''s 2017 HERD / LEVL until 2 December 2026, K244)');
INSERT INTO value_units SELECT t, c, 'U_ratio', 'builder', 'relative change per unit of the option''s parameter'
FROM (VALUES ('genetics_effects_2017'), ('genetics_effects_members_2017'), ('lownfeed_effects_2017'), ('lownfeed_effects_members_2017'),
             ('supplement_effects_2017'), ('supplement_effects_members_2017')) a(t),
     (VALUES ('d_milk_rel'), ('d_ener_rel'), ('d_crpr_rel'), ('d_drmn_rel'), ('d_drmx_rel'), ('d_mann_rel'),
             ('elig_share'), ('relsubs0'), ('relsubs1')) b(c);
INSERT INTO value_units SELECT t, c, 'U_EuPerHd', 'builder', 'EUR per head adopting (cost = max(floor, per unit x parameter)); dsav: CAPRI''s cost-saving drop between its two calibration runs'
FROM (VALUES ('genetics_effects_2017'), ('genetics_effects_members_2017'), ('lownfeed_effects_2017'), ('lownfeed_effects_members_2017'),
             ('supplement_effects_2017'), ('supplement_effects_members_2017')) a(t),
     (VALUES ('cost_floor'), ('cost_per_unit'), ('dsav')) b(c);
INSERT INTO value_units SELECT t, 'costsaving0', 'U_EuPerHd', 'builder', 'CAPRI''s ini-run marginal value of the share (v_Miti.m of costsavings_ini_21730) per model head of the activity, in 2017 money (tools/lib/_capri_costsavings.py costsaving0_members)'
FROM (VALUES ('genetics_effects_members_2017'), ('lownfeed_effects_members_2017'), ('supplement_effects_members_2017')) a(t);
INSERT INTO value_units VALUES
  ('genetics_effects_2017', 'max_share', 'U_ratio', 'capri', 'MaxShare of breeding.gms (0.002, its cap)'),
  ('genetics_effects_members_2017', 'max_share', 'U_ratio', 'capri', 'MaxShare of breeding.gms for the activity (0.002, its cap, lowered to the max calibration run''s level + 2e-6 where smaller)'),
  ('genetics_effects_members_2017', 'gamma_floor', 'U_ratio', 'capri', 'floor of the curvature relative to costParLin (breeding.gms l. 452)'),
  ('genetics_effects_members_2017', 'levl_capri', 'U_1000hd', 'capri', 'CAPRI''s 2030 LEVL of the activity (the 2030 reference''s, capri_mann_days_2030.csv), as the cost-saving drop''s'),
  ('genetics_effects_members_2017', 'herd_per_levl', 'U_ratio', 'builder', 'the activity''s model heads per CAPRI level unit in a 2030 run: its stall share x the 2030 herd / CAPRI''s 2030 LEVL (tools/lib/_member_heads.py; CAPREG''s 2017 HERD / LEVL until 2 December 2026, K244)'),
  ('lownfeed_effects_2017', 'gamma_floor', 'U_ratio', 'builder', 'floor of the curvature relative to costParLin'),
  ('supplement_effects_2017', 'gamma_floor', 'U_ratio', 'builder', 'floor of the curvature relative to costParLin'),
  ('supplement_effects_2017', 'ch4ent_rel', 'U_ratio', 'builder', 'relative change of enteric CH4 of the adopting animals'),
  ('supplement_effects_2017', 'shr_of_dm', 'U_ratio', 'capri', 'ShrOfDM, the supplement''s share of dry matter'),
  ('supplement_effects_2017', 'dm_intake', 'U_kgperhd', 'builder', 'dry-matter intake per head and year: 365 x CAPRI''s 2030 p_animReq(DRMA) of the animal''s activities, weighted by their places (LEVL x DAYS / 365)'),
  ('supplement_effects_2017', 'param_switch', NULL, 'open', 'a switch (1 on)'),
  ('supplement_effects_members_2017', 'gamma_floor', 'U_ratio', 'builder', 'floor of the curvature relative to costParLin'),
  ('supplement_effects_members_2017', 'ch4ent_rel', 'U_ratio', 'builder', 'relative change of enteric CH4 of the adopting heads of the activity'),
  ('supplement_effects_members_2017', 'shr_of_dm', 'U_ratio', 'capri', 'ShrOfDM, the supplement''s share of dry matter'),
  ('supplement_effects_members_2017', 'dm_intake', 'U_kgperhd', 'capri', 'dry-matter intake per head and year: 365 x CAPRI''s 2030 p_animReq(DRMA) of the activity'),
  ('supplement_effects_members_2017', 'levl_capri', 'U_1000hd', 'capri', 'CAPRI''s 2017 LEVL of the activity (res_17 at Y), the weight of the aggregate'),
  ('supplement_effects_members_2017', 'herd_per_levl', 'U_ratio', 'builder', 'the activity''s model heads per CAPRI level unit in a 2030 run: its stall share x the 2030 herd / CAPRI''s 2030 LEVL (tools/lib/_member_heads.py; CAPREG''s 2017 HERD / LEVL until 2 December 2026, K244)'),
  ('supplement_effects_members_2017', 'param_switch', NULL, 'open', 'a switch (1 on)'),
  ('lownfeed_effects_members_2017', 'gamma_floor', 'U_ratio', 'builder', 'floor of the curvature relative to costParLin'),
  ('lownfeed_effects_members_2017', 'levl_capri', 'U_1000hd', 'capri', 'CAPRI''s 2030 LEVL of the activity (sim_ini_21730 at Y), the weight of the aggregate'),
  ('lownfeed_effects_members_2017', 'herd_per_levl', 'U_ratio', 'builder', 'the activity''s model heads per CAPRI level unit in a 2030 run: its stall share x the 2030 herd / CAPRI''s 2030 LEVL (tools/lib/_member_heads.py; CAPREG''s 2017 HERD / LEVL until 2 December 2026, K244)');

-- file: capri_data/2017/abatement/mitigation/supplement_effects_members_2017.csv
CREATE TABLE supplement_effects_members_2017 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    member VARCHAR NOT NULL CHECK (member IN ('DCOL', 'DCOH', 'SCOW', 'BULL', 'BULH', 'HEIL', 'HEIH', 'HEIR', 'CAMF',
                                              'CAFF', 'CAMR', 'CAFR')),
    option VARCHAR NOT NULL CHECK (option IN ('LINE_Tot', 'Nitr_Tot', '3NOP_Tot')),
    tech_param VARCHAR NOT NULL CHECK (tech_param = 'ghgTechLineNitr'),
    param_switch INTEGER NOT NULL CHECK (param_switch IN (0, 1)),
    elig_share DOUBLE NOT NULL CHECK (elig_share > 0 AND elig_share <= 1),
    d_milk_rel DOUBLE NOT NULL, d_ener_rel DOUBLE NOT NULL, d_crpr_rel DOUBLE NOT NULL, d_drmn_rel DOUBLE NOT NULL,
    d_drmx_rel DOUBLE NOT NULL, d_mann_rel DOUBLE NOT NULL,
    cost_floor DOUBLE NOT NULL CHECK (cost_floor >= 0),
    cost_per_unit DOUBLE NOT NULL CHECK (cost_per_unit > 0),
    relsubs0 DOUBLE NOT NULL CHECK (relsubs0 >= 0),
    relsubs1 DOUBLE NOT NULL CHECK (relsubs1 > relsubs0),
    gamma_floor DOUBLE NOT NULL CHECK (gamma_floor > 0),
    ch4ent_rel DOUBLE NOT NULL CHECK (ch4ent_rel > -1 AND ch4ent_rel <= 0),
    shr_of_dm DOUBLE NOT NULL CHECK (shr_of_dm > 0 AND shr_of_dm < 1),
    dm_intake DOUBLE NOT NULL CHECK (dm_intake > 0),
    levl_capri DOUBLE NOT NULL CHECK (levl_capri > 0),
    herd_per_levl DOUBLE NOT NULL CHECK (herd_per_levl > 0),
    dsav DOUBLE NOT NULL,
    costsaving0 DOUBLE,   -- empty: no ini calibration run at the base year (K253)
    PRIMARY KEY (region, animal, member, option)
);
COMMENT ON TABLE supplement_effects_members_2017 IS 'CAPRI''s feed supplements per CAPRI activity of the model animal (v_Miti per MAACT, register DEP-53): each activity''s own MaxShare, effects, cost and intake; the table supplement_effects.csv is their LEVL x MaxShare weighted aggregate (tools/build/build_supplement_effects.py) The base year''s (2017): the 2030 calibration''s terms per head without CAPRI''''s ini-run costsaving0 (DEP-30''''s rule at the base point; KNOWN_ISSUES K253).';


-- file: capri_data/baselines/capri_greendeal_ref/1730/abatement/mitigation/supplement_fat_2030.csv
CREATE TABLE supplement_fat_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    feed VARCHAR NOT NULL,
    ee DOUBLE NOT NULL CHECK (ee >= 0 AND ee < 100),
    dm_content DOUBLE NOT NULL CHECK (dm_content >= 0 AND dm_content <= 1),
    tot_fat DOUBLE NOT NULL CHECK (tot_fat >= 0 AND tot_fat < 1),
    PRIMARY KEY (region, animal, feed)
);
COMMENT ON TABLE supplement_fat_2030 IS 'The fat of the feed bulks per model region and cattle animal with linseed, the data of CAPRI''s ration fat limit SupplementPerc_ (supply_model.gms l. 608-633): ether extract (envind/digestibility.gms), dry-matter content and p_emisFeed TotFAT (envind/line_nitr.gms l. 175-176; tools/build/build_supplement_fat.py) The 2030 run''s (capri_data/2017/abatement/mitigation/supplement_fat.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('supplement_fat_2030', 'ee', 'U_percent', 'capri', 'p_digestPar(RU, CATACT, FEED, EE): the feed bulk''s ether extract, % of dry matter'),
  ('supplement_fat_2030', 'dm_content', 'U_ratio', 'capri', 'p_DryMatterContent(RU, FEED): dry matter per kg as fed'),
  ('supplement_fat_2030', 'tot_fat', 'U_ratio', 'builder', 'p_emisFeed(RU, CATACT, T, FEED, TotFAT): kg of fat per kg as fed');

-- rule: the active technologies' options the model builds are in CAPRI's file
SELECT option FROM (SELECT DISTINCT upper(option) AS option FROM fert_options_jul15) f
WHERE option NOT IN (SELECT upper(technology) FROM active_technologies)
  AND option NOT IN ('VARRTECH_X', 'VRT_H', 'VRT_KTBL', 'VRT_L', 'VRT_M');

-- file: capri_data/2017/abatement/mitigation/supplement_fat_2017.csv
CREATE TABLE supplement_fat_2017 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    feed VARCHAR NOT NULL,
    ee DOUBLE NOT NULL CHECK (ee >= 0 AND ee < 100),
    dm_content DOUBLE NOT NULL CHECK (dm_content >= 0 AND dm_content <= 1),
    tot_fat DOUBLE NOT NULL CHECK (tot_fat >= 0 AND tot_fat < 1),
    PRIMARY KEY (region, animal, feed)
);
COMMENT ON TABLE supplement_fat_2017 IS 'The fat of the feed bulks per model region and cattle animal with linseed, the data of CAPRI''s ration fat limit SupplementPerc_ (supply_model.gms l. 608-633): ether extract (envind/digestibility.gms), dry-matter content and p_emisFeed TotFAT (envind/line_nitr.gms l. 175-176; tools/build/build_supplement_fat.py) The base year''s (2017): CAPRI''''s data at BAS (FEDM, INTF, DRMA, FLEG; KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('supplement_fat_2017', 'ee', 'U_percent', 'capri', 'p_digestPar(RU, CATACT, FEED, EE): the feed bulk''s ether extract, % of dry matter'),
  ('supplement_fat_2017', 'dm_content', 'U_ratio', 'capri', 'p_DryMatterContent(RU, FEED): dry matter per kg as fed'),
  ('supplement_fat_2017', 'tot_fat', 'U_ratio', 'builder', 'p_emisFeed(RU, CATACT, T, FEED, TotFAT): kg of fat per kg as fed');

-- rule: the active technologies' options the model builds are in CAPRI's file
SELECT option FROM (SELECT DISTINCT upper(option) AS option FROM fert_options_jul15) f
WHERE option NOT IN (SELECT upper(technology) FROM active_technologies)
  AND option NOT IN ('VARRTECH_X', 'VRT_H', 'VRT_KTBL', 'VRT_L', 'VRT_M');
