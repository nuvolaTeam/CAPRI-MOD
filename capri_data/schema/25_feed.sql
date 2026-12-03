-- Inputs under capri_data/2017/feed. Generated structure (types, NOT NULL, keys) from the files on 29 October 2026; units open where no
-- builder or CAPRI file states them (value_units).

-- file: capri_data/baselines/capri_greendeal_ref/1730/feed/feed_cereal_mix_2030.csv
CREATE TABLE feed_feed_cereal_mix_2030 (
    cereal VARCHAR NOT NULL,
    fedm_kt DOUBLE NOT NULL,
    PRIMARY KEY (cereal)
);
COMMENT ON TABLE feed_feed_cereal_mix_2030 IS 'CAPRI''s feed bulks in the market for the member states (arm/market_model.gms feedBlkPrice_, feedShareEqu_). (tools/build/build_feed_bulks.py)';
INSERT INTO value_units VALUES
  ('feed_feed_cereal_mix_2030', 'fedm_kt', NULL, 'open', 'feed_cereal_mix_2030.fedm_kt: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/feed/fodder_value_2030.csv
CREATE TABLE feed_fodder_value_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    fodder VARCHAR NOT NULL CHECK (fodder IN ('FGRA', 'FMAI', 'FOFA', 'FROO')),
    value_eur_t DOUBLE NOT NULL CHECK (value_eur_t > 0),
    uvag_capri_2030 DOUBLE NOT NULL CHECK (uvag_capri_2030 > 0),
    PRIMARY KEY (region, fodder)
);
COMMENT ON TABLE feed_fodder_value_2030 IS 'CAPRI''s 2030 unit value of the fed non-tradable fodders (UVAG, the dual of SUPBAL_ per t fed) as the fodder balance''s base dual, in 2017 money (KNOWN_ISSUES K161; tools/build/build_fodder_value_2030.py)';
INSERT INTO value_units VALUES
  ('feed_fodder_value_2030', 'value_eur_t', NULL, 'open', 'EUR of 2017 per t fed (CAPRI''s UVAG over its 2030 deflator; the builder; no unit code in the catalogue)'),
  ('feed_fodder_value_2030', 'uvag_capri_2030', NULL, 'open', 'CAPRI''s UVAG, EUR of 2030 per t fed (the builder; no unit code in the catalogue)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/feed/straw_balance_2030.csv
CREATE TABLE feed_straw_balance_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    crop VARCHAR NOT NULL CHECK (crop IN ('SWHE', 'DWHE', 'RYEM', 'BARL', 'OATS', 'OCER')),
    stra_t_ha DOUBLE NOT NULL CHECK (stra_t_ha > 0),
    onfarm_share DOUBLE NOT NULL CHECK (onfarm_share >= 0 AND onfarm_share < 1),
    grof_stra DOUBLE NOT NULL CHECK (grof_stra >= 0),
    losf_stra DOUBLE NOT NULL CHECK (losf_stra >= 0),
    PRIMARY KEY (region, crop)
);
COMMENT ON TABLE feed_straw_balance_2030 IS 'CAPRI''s straw balance at 2030 (KNOWN_ISSUES K211; tools/build/build_straw_balance_2030.py): the crops'' straw per ha DATA(region, crop, STRA, Y) and the region''s p_onFarmShare(STRA) = 0.9 LOSF / GROF (supply/pmp.gms l. 41-49) of sim_ini_21730; the balance''s usable straw per ha stra_t_ha x (1 - onfarm_share) (capri_mod/projection/prices.py)';
INSERT INTO value_units VALUES
  ('feed_straw_balance_2030', 'stra_t_ha', NULL, 'open', 't of straw per ha (CAPRI''s DATA kg per ha / 1000)'),
  ('feed_straw_balance_2030', 'onfarm_share', NULL, 'open', 'a share (0-1) of the straw produced'),
  ('feed_straw_balance_2030', 'grof_stra', NULL, 'open', '1000 t of straw, the region''s GROF at Y'),
  ('feed_straw_balance_2030', 'losf_stra', NULL, 'open', '1000 t of straw, the region''s LOSF at Y');

-- file: capri_data/baselines/capri_greendeal_ref/1730/feed/fodder_onfarm_share_2030.csv
CREATE TABLE feed_fodder_onfarm_share_2030 (
    ms VARCHAR NOT NULL,
    product VARCHAR NOT NULL CHECK (product IN ('GRAS', 'MAIF', 'OFAR', 'ROOF')),
    onfarm_share DOUBLE NOT NULL CHECK (onfarm_share >= 0 AND onfarm_share < 1),
    PRIMARY KEY (ms, product)
);
COMMENT ON TABLE feed_fodder_onfarm_share_2030 IS 'CAPRI''s on-farm share of the fodder crops'' outputs per member state, p_onFarmShare (supply/pmp.gms l. 41-49): (SEDF + SEDM + LOSF) / GROF of sim_ini_21730''s DATA at "Y" (CAPRI''s "CUR" at 2030); it values a fodder crop''s output at UVAG(FODDO) = PSHW x (1 - p_onFarmShare) (reports/sol_simy.gms l. 753; capri_mod/income/income_module.py crop_fodder_output; KNOWN_ISSUES K213). (tools/build/build_fodder_onfarm_share.py)';
INSERT INTO value_units VALUES
  ('feed_fodder_onfarm_share_2030', 'onfarm_share', 'U_ratio', 'builder', 'share of the production (SEDF + SEDM + LOSF over GROF, both in 1000 t; the builder)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/feed/milk_for_feeding_2030.csv
CREATE TABLE feed_milk_for_feeding_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    product VARCHAR NOT NULL CHECK (product IN ('COMF', 'SGMF')),
    feed VARCHAR NOT NULL CHECK (feed IN ('FCOM', 'FSGM')),
    animal VARCHAR NOT NULL CHECK (animal IN ('DCOW', 'SCOW', 'SHGM')),
    output_t_head DOUBLE NOT NULL CHECK (output_t_head > 0),
    value_eur_t DOUBLE NOT NULL CHECK (value_eur_t > 0),
    uvag_capri_2030 DOUBLE NOT NULL CHECK (uvag_capri_2030 > 0),
    PRIMARY KEY (region, product, animal)
);
COMMENT ON TABLE feed_milk_for_feeding_2030 IS 'CAPRI''s milk for feeding at its 2030 calibration point (COMF, SGMF: non-tradable outputs fed as FCOM, FSGM; SUPBAL_ with losses): the producing animals'' output per head and the milk''s value (UVAG, the balance''s dual) in 2017 money (KNOWN_ISSUES K189; tools/build/build_milk_for_feeding_2030.py)';
INSERT INTO value_units VALUES
  ('feed_milk_for_feeding_2030', 'output_t_head', NULL, 'open', 't of milk for feeding per head (CAPRI''s dataOut output per head over 1000; the builder; no unit code in the catalogue)'),
  ('feed_milk_for_feeding_2030', 'value_eur_t', NULL, 'open', 'EUR of 2017 per t (CAPRI''s UVAG over its 2030 deflator; the builder; no unit code in the catalogue)'),
  ('feed_milk_for_feeding_2030', 'uvag_capri_2030', NULL, 'open', 'CAPRI''s UVAG, EUR of 2030 per t (the builder; no unit code in the catalogue)');

-- file: capri_data/2017/feed/livestock_feed_coef.csv
-- layout: wide, unnamed
CREATE TABLE feed_livestock_feed_coef (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal_bulk VARCHAR NOT NULL,             -- <model animal>_<cereals | protein | energy>
    value DOUBLE CHECK (value >= 0),
    PRIMARY KEY (region, animal_bulk)
);
COMMENT ON TABLE feed_livestock_feed_coef IS 'CAPRI''s purchased feed per model head by bulk: FCER (cereals), FPRO (protein), FENE (energy), LEVL x item over the model''s heads / 1000 (tools/build/build_livestock_output_coef.py)';
INSERT INTO value_units SELECT 'feed_livestock_feed_coef', c, NULL, 'open', 'CAPRI''s feed item per head / 1000 (t per head if the item is kg)' FROM (VALUES ('BCOW_cereals'), ('BROI_cereals'), ('BULL_cereals'), ('CALV_cereals'), ('DCOW_cereals'), ('HFRS_cereals'), ('LAYS_cereals'), ('PIGF_cereals'), ('PIGS_cereals'), ('SHGF_cereals'), ('SHGM_cereals'), ('BCOW_protein'), ('BROI_protein'), ('BULL_protein'), ('CALV_protein'), ('DCOW_protein'), ('HFRS_protein'), ('LAYS_protein'), ('PIGF_protein'), ('PIGS_protein'), ('SHGF_protein'), ('SHGM_protein'), ('BCOW_energy'), ('BROI_energy'), ('BULL_energy'), ('CALV_energy'), ('DCOW_energy'), ('HFRS_energy'), ('LAYS_energy'), ('PIGF_energy'), ('PIGS_energy'), ('SHGF_energy'), ('SHGM_energy')) x(c);

-- rule: the animal of each feed column is a model animal and its bulk one of the three
SELECT DISTINCT animal_bulk FROM feed_livestock_feed_coef
WHERE split_part(animal_bulk, '_', 1) NOT IN (SELECT code FROM model_activities WHERE kind = 'animal')
   OR split_part(animal_bulk, '_', 2) NOT IN ('cereals', 'protein', 'energy');

-- file: capri_data/2017/feed/fedtrm_params.csv
CREATE TABLE feed_fedtrm_params (
    symbol VARCHAR NOT NULL CHECK (symbol IN ('p_FeedAggrPrior')),
    key1 VARCHAR NOT NULL REFERENCES capri_maact (code),   -- the animal activity
    key2 VARCHAR NOT NULL REFERENCES capri_feedaggr (code), -- the feed aggregate
    key3 VARCHAR NOT NULL CHECK (key3 IN ('shInAact', 'maxCorrUp', 'maxCorrDown')),
    value DOUBLE NOT NULL CHECK (value >= 0),
    PRIMARY KEY (symbol, key1, key2, key3)
);
COMMENT ON TABLE feed_fedtrm_params IS 'CAPRI''s literal table of the baseline feed calibration''s priors, star 3.0: feed/fedtrm_prior_pw.gms''s p_FeedAggrPrior (l. 39-59: the expected shares of FeedCons and FeedOth in an animal''s dry matter intake, shInAact, and the bounds of the corrections in the priors'' rounds, maxCorrUp and maxCorrDown); tools/build/build_fedtrm_params.py; read by capri_mod/feed/equations/fedtrm_prior_pw.py';
INSERT INTO value_units VALUES ('feed_fedtrm_params', 'value', 'U_ratio', 'capri', 'shares of the dry matter intake and correction factors, CAPRI''s table as written (feed/fedtrm_prior_pw.gms l. 39-59)');

-- file: capri_data/2017/feed/req_or_man_params.csv
CREATE TABLE feed_req_or_man_params (
    symbol VARCHAR NOT NULL CHECK (symbol IN ('p_NutContManureKgM3', 'p_addExcrPerkgMilk', 'p_carcassShare', 'p_startWgt', 'p_reqfcnlim', 'p_LUUnits', 'p_pigsReqHighWgt', 'p_pigsReqLowWgt', 'p_NutContFeedRef', 'p_convFactEnergyUnitsToEnne', 'p_coeffEnergyForGrowth')),
    key1 VARCHAR NOT NULL,                   -- CAPRI's first key (manure type ANTYP, manure row, CAPRI activity, energy unit REQSE)
    key2 VARCHAR,                            -- CAPRI's second key (manure row MANN/MANP/MANK; DAYS/DAILY of p_reqfcnlim; the pig tables' item; p_NutContFeedRef's technology A)
    key3 VARCHAR,                            -- p_reqfcnlim's bound (up, lo); p_NutContFeedRef's requirement
    key4 VARCHAR,                            -- p_NutContFeedRef's feed aggregate (FeedRough, FeedCons, FeedOth, FeedTotal)
    key5 VARCHAR,                            -- p_NutContFeedRef's MIN, MEAN or MAX
    value DOUBLE NOT NULL                    -- one row per symbol and key (the keys after the symbol's last empty)
);
COMMENT ON TABLE feed_req_or_man_params IS 'CAPRI''s literal parameters of its requirement and manure output functions, star 3.0: feed/feed_decl.gms''s p_NutContManureKgM3 (kg N, P2O5, K2O per m3 of cattle, swine and poultry manure), p_addExcrPerkgMilk (kg per kg of milk), p_carcassShare (carcass over live weight), p_startWgt (kg live weight at the start of fattening or raising), p_reqfcnlim (the requirement functions'' limits on days and daily gains, g per day), p_NutContFeedRef (the rations'' typical nutrient densities per kg dry matter by activity, technology, requirement and feed aggregate: MIN, MEAN, MAX), p_convFactEnergyUnitsToEnne (an energy unit over net energy for lactation), p_coeffEnergyForGrowth (IPCC''s coefficient of the energy for growth, by animal), CAPRI''s p_LUUnits (livestock units per head, dat/policy/livestock_units.gms), and the fattened pigs'' requirements by weight class p_pigsReqHighWgt and p_pigsReqLowWgt (key1 the class, key2 the item: XDUF days, XALW kg live weight, CRPR kg crude protein, ...; dat/feed/porkreq.gms); read by capri_mod/feed/equations/req_or_man_fnc.py and req_or_man_fnc_req.py (feed/req_or_man_fnc.gms with %1 = man and req; tools/build/build_req_or_man_params.py)';
INSERT INTO value_units VALUES ('feed_req_or_man_params', 'value', NULL, 'open', 'the unit of its symbol (the comment)');

-- file: capri_data/2017/feed/feed_ration_2017.csv
CREATE TABLE feed_feed_ration_2017 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    block VARCHAR NOT NULL CHECK (block IN ('ration', 'req', 'content', 'price', 'capri_slope', 'capri_slope_2030')),
    feed VARCHAR,
    nutrient VARCHAR,
    "value" DOUBLE NOT NULL,
    UNIQUE (region, animal, block, feed, nutrient),
    CHECK ((block = 'req') = (feed IS NULL)),
    CHECK ((block IN ('req', 'content')) = (nutrient IS NOT NULL))
);
COMMENT ON TABLE feed_feed_ration_2017 IS 'the EU feed rations per model region and animal from CAPRI''s 2017 regional results (res_17*, dataOut; per head = CAPRI total / the model''s herd): ration (kg per head and year, by feed), req (per head and year, by nutrient: ENNE energy units, CRPR kg, DMIN/DMAX kg dry matter), content (per kg fresh feed, by feed and nutrient), price (EUR/kg, by feed), capri_slope and capri_slope_2030 (CAPRI''s feed-PMP slopes of pmppar_17* and of the 2030 calibration pmppar_21730, by feed); tools/build/build_feed_ration.py; feed_ration_2017.json until 31 October 2026 (capri_mod/data/nested_tables.py)';
INSERT INTO value_units VALUES
  ('feed_feed_ration_2017', 'value', NULL, 'open', 'feed_ration_2017.value: the unit of its block (the comment)');

-- file: capri_data/2017/feed/fodder_balance_2017.csv
CREATE TABLE feed_fodder_balance_2017 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    fodder VARCHAR NOT NULL CHECK (fodder IN ('FGRA', 'FMAI', 'FOFA', 'FROO')),
    crop VARCHAR NOT NULL REFERENCES model_activities (code),
    u_t_per_ha DOUBLE NOT NULL,
    value_eur_t DOUBLE NOT NULL,
    PRIMARY KEY (region, fodder, crop)
);
COMMENT ON TABLE feed_fodder_balance_2017 IS 'the regional balances of the non-tradable fodder (CAPRI supply_model.gms SUPBAL_): the crops producing it (one row each: grass FGRA from GRAE and GRAI since 7 November 2026), the usable fresh fodder per ha (base fodder use / base area) and its base value (CAPRI''s UVAG); built from feed_ration_2017.csv, base_areas.csv and animal_numbers.csv (tools/build/build_fodder_balance.py; fodder_balance_2017.json until 31 October 2026; capri_mod/data/nested_tables.py)';
INSERT INTO value_units VALUES
  ('feed_fodder_balance_2017', 'u_t_per_ha', 'U_TonPerHa', 'builder', 'fodder_balance_2017.u_t_per_ha: t fresh fodder per ha (the builder)'),
  ('feed_fodder_balance_2017', 'value_eur_t', NULL, 'open', 'fodder_balance_2017.value_eur_t: EUR per t (the builder; no unit code in the catalogue)');

-- file: capri_data/2017/feed/fodder_onfarm_share_2017.csv
CREATE TABLE feed_fodder_onfarm_share_2017 (
    ms VARCHAR NOT NULL,
    product VARCHAR NOT NULL CHECK (product IN ('GRAS', 'MAIF', 'OFAR', 'ROOF')),
    onfarm_share DOUBLE NOT NULL CHECK (onfarm_share >= 0 AND onfarm_share < 1),
    PRIMARY KEY (ms, product)
);
COMMENT ON TABLE feed_fodder_onfarm_share_2017 IS 'CAPRI''s on-farm share of the fodder crops'' outputs per member state, p_onFarmShare (supply/pmp.gms l. 41-49): (SEDF + SEDM + LOSF) / GROF of sim_ini_21730''s DATA at "BAS" (the base year); it values a fodder crop''s output at UVAG(FODDO) = PSHW x (1 - p_onFarmShare) (reports/sol_simy.gms l. 753; capri_mod/income/income_module.py crop_fodder_output; KNOWN_ISSUES K213). (tools/build/build_fodder_onfarm_share.py)';
INSERT INTO value_units VALUES
  ('feed_fodder_onfarm_share_2017', 'onfarm_share', 'U_ratio', 'builder', 'share of the production (SEDF + SEDM + LOSF over GROF, both in 1000 t; the builder)');

-- file: capri_data/2017/feed/fodder_balance_2017_use.csv
CREATE TABLE feed_fodder_balance_2017_use (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    fodder VARCHAR NOT NULL CHECK (fodder IN ('FGRA', 'FMAI', 'FOFA', 'FROO')),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    use_t_head DOUBLE NOT NULL,
    PRIMARY KEY (region, fodder, animal)
);
COMMENT ON TABLE feed_fodder_balance_2017_use IS 'the fodder each animal eats per head in a fodder balance (fodder_balance_2017.csv), from the base ration (tools/build/build_fodder_balance.py)';
INSERT INTO value_units VALUES
  ('feed_fodder_balance_2017_use', 'use_t_head', 'U_TonPerHd', 'builder', 'fodder_balance_2017_use.use_t_head: t per head (the builder)');
