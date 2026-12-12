-- The supply models' remaining 2017 inputs (capri_data/2017/supply). Generated structure (types, NOT NULL, keys) from
-- the files on 29 October 2026; units open where no builder or CAPRI file states them (value_units).

-- file: capri_data/2017/supply/cattle_intensity.csv
CREATE TABLE sup_cattle_intensity (
    region VARCHAR NOT NULL,
    animal VARCHAR NOT NULL,
    capri_region VARCHAR NOT NULL,
    share_low DOUBLE NOT NULL,
    share_high DOUBLE NOT NULL,
    days_low DOUBLE NOT NULL,
    days_high DOUBLE NOT NULL,
    dmann_rel DOUBLE NOT NULL,
    dbeef_rel DOUBLE NOT NULL,
    dyoung_rel DOUBLE NOT NULL,
    denne_rel DOUBLE NOT NULL,
    dcrpr_rel DOUBLE NOT NULL,
    ddrmn_rel DOUBLE NOT NULL,
    ddrmx_rel DOUBLE NOT NULL,
    q_z DOUBLE NOT NULL,
    q_source VARCHAR NOT NULL,
    heads DOUBLE NOT NULL,
    q_b DOUBLE NOT NULL,
    split VARCHAR NOT NULL,
    member_low VARCHAR NOT NULL,
    member_high VARCHAR NOT NULL,
    dprod_young_m_rel DOUBLE NOT NULL,
    dprod_young_f_rel DOUBLE NOT NULL,
    dprod_cows_rel DOUBLE NOT NULL,
    duse_calves_m_rel DOUBLE NOT NULL,
    duse_calves_f_rel DOUBLE NOT NULL,
    duse_young_m_rel DOUBLE NOT NULL,
    duse_young_f_rel DOUBLE NOT NULL,
    q_z_capri2030 DOUBLE NOT NULL,
    q_source_capri2030 VARCHAR NOT NULL,
    q_b_capri2030 DOUBLE NOT NULL,
    q_z_recipe2030 DOUBLE NOT NULL,
    q_source_recipe2030 VARCHAR NOT NULL,
    q_b_recipe2030 DOUBLE NOT NULL,
    dmanp_rel DOUBLE NOT NULL,
    dmank_rel DOUBLE NOT NULL,
    dinpo_rel DOUBLE NOT NULL,
    share_low_2030 DOUBLE,
    share_high_2030 DOUBLE,
    days_low_2030 DOUBLE,
    days_high_2030 DOUBLE,
    dmann_rel_2030 DOUBLE,
    dmanp_rel_2030 DOUBLE,
    dmank_rel_2030 DOUBLE,
    dbeef_rel_2030 DOUBLE,
    dyoung_rel_2030 DOUBLE,
    denne_rel_2030 DOUBLE,
    dcrpr_rel_2030 DOUBLE,
    ddrmn_rel_2030 DOUBLE,
    ddrmx_rel_2030 DOUBLE,
    dinpo_rel_2030 DOUBLE,
    dprod_young_m_rel_2030 DOUBLE,
    dprod_young_f_rel_2030 DOUBLE,
    dprod_cows_rel_2030 DOUBLE,
    duse_calves_m_rel_2030 DOUBLE,
    duse_calves_f_rel_2030 DOUBLE,
    duse_young_m_rel_2030 DOUBLE,
    duse_young_f_rel_2030 DOUBLE,
    dtoou_rel DOUBLE NOT NULL,
    dtoou_rel_2030 DOUBLE,
    dyani_rel DOUBLE NOT NULL,
    dyani_rel_2030 DOUBLE,
    dresti_rel DOUBLE NOT NULL,
    dresti_rel_2030 DOUBLE,
    dprme_rel DOUBLE NOT NULL,
    dprme_rel_2030 DOUBLE,
    PRIMARY KEY (region, animal, capri_region, q_source, split, member_low, member_high, q_source_capri2030, q_source_recipe2030)
);
COMMENT ON TABLE sup_cattle_intensity IS 'CAPRI''s two-intensity cattle fattening activities, per model region: bulls BULL/BULH and fattening (tools/build/build_cattle_intensity.py)';
INSERT INTO value_units VALUES
  ('sup_cattle_intensity', 'share_low', NULL, 'open', 'cattle_intensity.share_low: unit to be established'),
  ('sup_cattle_intensity', 'share_high', NULL, 'open', 'cattle_intensity.share_high: unit to be established'),
  ('sup_cattle_intensity', 'days_low', NULL, 'open', 'cattle_intensity.days_low: unit to be established'),
  ('sup_cattle_intensity', 'days_high', NULL, 'open', 'cattle_intensity.days_high: unit to be established'),
  ('sup_cattle_intensity', 'dmann_rel', NULL, 'open', 'cattle_intensity.dmann_rel: unit to be established'),
  ('sup_cattle_intensity', 'dbeef_rel', NULL, 'open', 'cattle_intensity.dbeef_rel: unit to be established'),
  ('sup_cattle_intensity', 'dyoung_rel', NULL, 'open', 'cattle_intensity.dyoung_rel: unit to be established'),
  ('sup_cattle_intensity', 'denne_rel', NULL, 'open', 'cattle_intensity.denne_rel: unit to be established'),
  ('sup_cattle_intensity', 'dcrpr_rel', NULL, 'open', 'cattle_intensity.dcrpr_rel: unit to be established'),
  ('sup_cattle_intensity', 'ddrmn_rel', NULL, 'open', 'cattle_intensity.ddrmn_rel: unit to be established'),
  ('sup_cattle_intensity', 'ddrmx_rel', NULL, 'open', 'cattle_intensity.ddrmx_rel: unit to be established'),
  ('sup_cattle_intensity', 'q_z', NULL, 'open', 'cattle_intensity.q_z: unit to be established'),
  ('sup_cattle_intensity', 'heads', NULL, 'open', 'cattle_intensity.heads: unit to be established'),
  ('sup_cattle_intensity', 'q_b', NULL, 'open', 'cattle_intensity.q_b: unit to be established'),
  ('sup_cattle_intensity', 'dprod_young_m_rel', NULL, 'open', 'cattle_intensity.dprod_young_m_rel: unit to be established'),
  ('sup_cattle_intensity', 'dprod_young_f_rel', NULL, 'open', 'cattle_intensity.dprod_young_f_rel: unit to be established'),
  ('sup_cattle_intensity', 'dprod_cows_rel', NULL, 'open', 'cattle_intensity.dprod_cows_rel: unit to be established'),
  ('sup_cattle_intensity', 'duse_calves_m_rel', NULL, 'open', 'cattle_intensity.duse_calves_m_rel: unit to be established'),
  ('sup_cattle_intensity', 'duse_calves_f_rel', NULL, 'open', 'cattle_intensity.duse_calves_f_rel: unit to be established'),
  ('sup_cattle_intensity', 'duse_young_m_rel', NULL, 'open', 'cattle_intensity.duse_young_m_rel: unit to be established'),
  ('sup_cattle_intensity', 'duse_young_f_rel', NULL, 'open', 'cattle_intensity.duse_young_f_rel: unit to be established'),
  ('sup_cattle_intensity', 'q_z_capri2030', NULL, 'open', 'cattle_intensity.q_z_capri2030: unit to be established'),
  ('sup_cattle_intensity', 'q_b_capri2030', NULL, 'open', 'cattle_intensity.q_b_capri2030: unit to be established'),
  ('sup_cattle_intensity', 'q_z_recipe2030', NULL, 'open', 'cattle_intensity.q_z_recipe2030: unit to be established'),
  ('sup_cattle_intensity', 'q_b_recipe2030', NULL, 'open', 'cattle_intensity.q_b_recipe2030: unit to be established'),
  ('sup_cattle_intensity', 'dmanp_rel', NULL, 'open', 'cattle_intensity.dmanp_rel: manure P2O5 / K2O per head, low - high over the animal''s average (CAPRI MANP / MANK)'),
  ('sup_cattle_intensity', 'dmank_rel', NULL, 'open', 'cattle_intensity.dmank_rel: manure P2O5 / K2O per head, low - high over the animal''s average (CAPRI MANP / MANK)'),
  ('sup_cattle_intensity', 'share_low_2030', NULL, 'open', 'cattle_intensity.share_low_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'share_high_2030', NULL, 'open', 'cattle_intensity.share_high_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'days_low_2030', NULL, 'open', 'cattle_intensity.days_low_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'days_high_2030', NULL, 'open', 'cattle_intensity.days_high_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'dmann_rel_2030', NULL, 'open', 'cattle_intensity.dmann_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'dmanp_rel_2030', NULL, 'open', 'cattle_intensity.dmanp_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'dmank_rel_2030', NULL, 'open', 'cattle_intensity.dmank_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'dbeef_rel_2030', NULL, 'open', 'cattle_intensity.dbeef_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'dyoung_rel_2030', NULL, 'open', 'cattle_intensity.dyoung_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'denne_rel_2030', NULL, 'open', 'cattle_intensity.denne_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'dcrpr_rel_2030', NULL, 'open', 'cattle_intensity.dcrpr_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'ddrmn_rel_2030', NULL, 'open', 'cattle_intensity.ddrmn_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'ddrmx_rel_2030', NULL, 'open', 'cattle_intensity.ddrmx_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'dprod_young_m_rel_2030', NULL, 'open', 'cattle_intensity.dprod_young_m_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'dprod_young_f_rel_2030', NULL, 'open', 'cattle_intensity.dprod_young_f_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'dprod_cows_rel_2030', NULL, 'open', 'cattle_intensity.dprod_cows_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'duse_calves_m_rel_2030', NULL, 'open', 'cattle_intensity.duse_calves_m_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'duse_calves_f_rel_2030', NULL, 'open', 'cattle_intensity.duse_calves_f_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'duse_young_m_rel_2030', NULL, 'open', 'cattle_intensity.duse_young_m_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'duse_young_f_rel_2030', NULL, 'open', 'cattle_intensity.duse_young_f_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'dinpo_rel', NULL, 'open', 'cattle_intensity.dinpo_rel: other inputs (INPO) per head (per stall), low - high over the animal''s average (CAPRI INPO; the Green Deal''s input change on the split, K189)'),
  ('sup_cattle_intensity', 'dinpo_rel_2030', NULL, 'open', 'cattle_intensity.dinpo_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'dtoou_rel', NULL, 'open', 'cattle_intensity.dtoou_rel: the output value (CAPRI TOOU) per stall, low - high over the animal''s average (DEP-9''s E3, the members'' margin difference)'),
  ('sup_cattle_intensity', 'dtoou_rel_2030', NULL, 'open', 'cattle_intensity.dtoou_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'dyani_rel', NULL, 'open', 'cattle_intensity.dyani_rel: the young animals bought (CAPRI YANI) per stall, low - high over the animal''s average (DEP-9''s E3, the members'' margin difference)'),
  ('sup_cattle_intensity', 'dyani_rel_2030', NULL, 'open', 'cattle_intensity.dyani_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'dresti_rel', NULL, 'open', 'cattle_intensity.dresti_rel: the inputs but fertiliser, young animals and feed (CAPRI RESTI, rep_sets.gms CROWS) per stall, low - high over the animal''s average (DEP-9''s E3, the members'' margin difference)'),
  ('sup_cattle_intensity', 'dresti_rel_2030', NULL, 'open', 'cattle_intensity.dresti_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_cattle_intensity', 'dprme_rel', NULL, 'open', 'cattle_intensity.dprme_rel: the premiums (CAPRI PRME) per stall, low - high over the animal''s average (DEP-9''s E3, the members'' margin difference)'),
  ('sup_cattle_intensity', 'dprme_rel_2030', NULL, 'open', 'cattle_intensity.dprme_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)');

-- file: capri_data/2017/supply/cover_crops.csv
CREATE TABLE sup_cover_crops (
    region VARCHAR NOT NULL,
    capri_region VARCHAR NOT NULL,
    catc_share_2030 DOUBLE NOT NULL,
    catc_share_2017 DOUBLE NOT NULL,   -- the base year's: 0 (CAPRI's eps, policy/define_greening_limits.gms l. 88; K252)
    catc_cost_eur_ha_2030 DOUBLE NOT NULL,
    catc_cost_eur_ha_2017 DOUBLE NOT NULL,   -- the base year's (K253): TF_I 1, CAPREG's 2017 unit values
    cost_source VARCHAR NOT NULL CHECK (cost_source IN ('rule')),   -- CAPRI's rule for every region (K130)
    biofix_t_n_ha DOUBLE,
    PRIMARY KEY (region, capri_region)
);
COMMENT ON TABLE sup_cover_crops IS 'CAPRI''s winter cover (catch) crops, CATC, per model region: 2030 level, cost, N fixation, winter cover shares. (tools/build/build_cover_crops.py)';
INSERT INTO value_units VALUES
  ('sup_cover_crops', 'catc_share_2030', NULL, 'open', 'cover_crops.catc_share_2030: unit to be established'),
  ('sup_cover_crops', 'catc_share_2017', NULL, 'open', 'cover_crops.catc_share_2017: unit to be established'),
  ('sup_cover_crops', 'catc_cost_eur_ha_2030', 'U_EuPerHa', 'builder', 'EUR per ha in the model''s 2017 money: CAPRI''s CATC input coefficients (policy/define_greening_limits.gms l. 77-84, x TF_I) x the member state''s 2030 unit values / 1000 (capmod/define_objc.gms), over CAPRI''s inflation to 2030 (catc_cost_eur_ha until 5 December 2026)'),
  ('sup_cover_crops', 'catc_cost_eur_ha_2017', 'U_EuPerHa', 'builder', 'EUR per ha, the base year''s (KNOWN_ISSUES K253): CAPRI''s CATC input coefficients without input-saving progress (TF_I 1 at %BAS% = %SIM%) x the member state''s 2017 unit values (CAPREG''s UVAG at Y) / 1000'),
  ('sup_cover_crops', 'biofix_t_n_ha', NULL, 'open', 'cover_crops.biofix_t_n_ha: unit to be established');

-- file: capri_data/2017/supply/crop_cost_shares.csv
CREATE TABLE sup_crop_cost_shares (
    crop VARCHAR NOT NULL,
    fert_cost_share DOUBLE NOT NULL,
    PRIMARY KEY (crop)
);
COMMENT ON TABLE sup_crop_cost_shares IS 'EU-wide share of fertiliser in a crop''s input cost, from CAPRI''s 2017 results (K31). (tools/build/build_crop_cost_shares.py)';
INSERT INTO value_units VALUES
  ('sup_crop_cost_shares', 'fert_cost_share', NULL, 'open', 'crop_cost_shares.fert_cost_share: unit to be established');

-- file: capri_data/2017/supply/crop_premium.csv
CREATE TABLE sup_crop_premium (
    region VARCHAR NOT NULL,
    SWHE DOUBLE NOT NULL,
    DWHE DOUBLE NOT NULL,
    RYEM DOUBLE NOT NULL,
    BARL DOUBLE NOT NULL,
    OATS DOUBLE NOT NULL,
    MAIZ DOUBLE NOT NULL,
    OCER DOUBLE NOT NULL,
    PARI DOUBLE NOT NULL,
    OCRO DOUBLE NOT NULL,
    OIND DOUBLE NOT NULL,
    NURS DOUBLE NOT NULL,
    FLOW DOUBLE NOT NULL,
    POTA DOUBLE NOT NULL,
    SUGB DOUBLE NOT NULL,
    SUNF DOUBLE NOT NULL,
    RAPE DOUBLE NOT NULL,
    SOYA DOUBLE NOT NULL,
    OOIL DOUBLE NOT NULL,
    PULS DOUBLE NOT NULL,
    TOMA DOUBLE NOT NULL,
    OVEG DOUBLE NOT NULL,
    APPL DOUBLE NOT NULL,
    OFRU DOUBLE NOT NULL,
    CITR DOUBLE NOT NULL,
    TAGR DOUBLE NOT NULL,
    TWIN DOUBLE NOT NULL,
    OLIV DOUBLE NOT NULL,
    TABO DOUBLE NOT NULL,
    TOBA DOUBLE NOT NULL,
    TEXT DOUBLE NOT NULL,
    GRAE DOUBLE NOT NULL,
    GRAI DOUBLE NOT NULL,
    MAIF DOUBLE NOT NULL,
    OFAR DOUBLE NOT NULL,
    ROOF DOUBLE NOT NULL,
    VSET DOUBLE NOT NULL,
    FALL DOUBLE NOT NULL,
    PRIMARY KEY (region)
);
COMMENT ON TABLE sup_crop_premium IS 'Crop yields, producer prices, input costs and CAP premiums for every model region from CAPRI''s 2017 results (tools/build/build_crop_economics_2017.py)';
INSERT INTO value_units VALUES
  ('sup_crop_premium', 'SWHE', NULL, 'open', 'crop_premium.SWHE: unit to be established'),
  ('sup_crop_premium', 'DWHE', NULL, 'open', 'crop_premium.DWHE: unit to be established'),
  ('sup_crop_premium', 'RYEM', NULL, 'open', 'crop_premium.RYEM: unit to be established'),
  ('sup_crop_premium', 'BARL', NULL, 'open', 'crop_premium.BARL: unit to be established'),
  ('sup_crop_premium', 'OATS', NULL, 'open', 'crop_premium.OATS: unit to be established'),
  ('sup_crop_premium', 'MAIZ', NULL, 'open', 'crop_premium.MAIZ: unit to be established'),
  ('sup_crop_premium', 'OCER', NULL, 'open', 'crop_premium.OCER: unit to be established'),
  ('sup_crop_premium', 'PARI', NULL, 'open', 'crop_premium.PARI: unit to be established'),
  ('sup_crop_premium', 'PULS', NULL, 'open', 'crop_premium.PULS: unit to be established'),
  ('sup_crop_premium', 'OCRO', NULL, 'open', 'crop_premium.OCRO: unit to be established'),
  ('sup_crop_premium', 'OIND', NULL, 'open', 'crop_premium.OIND: unit to be established'),
  ('sup_crop_premium', 'NURS', NULL, 'open', 'crop_premium.NURS: unit to be established'),
  ('sup_crop_premium', 'FLOW', NULL, 'open', 'crop_premium.FLOW: unit to be established'),
  ('sup_crop_premium', 'SUGB', NULL, 'open', 'crop_premium.SUGB: unit to be established'),
  ('sup_crop_premium', 'POTA', NULL, 'open', 'crop_premium.POTA: unit to be established'),
  ('sup_crop_premium', 'TOMA', NULL, 'open', 'crop_premium.TOMA: unit to be established'),
  ('sup_crop_premium', 'OVEG', NULL, 'open', 'crop_premium.OVEG: unit to be established'),
  ('sup_crop_premium', 'APPL', NULL, 'open', 'crop_premium.APPL: unit to be established'),
  ('sup_crop_premium', 'OFRU', NULL, 'open', 'crop_premium.OFRU: unit to be established'),
  ('sup_crop_premium', 'CITR', NULL, 'open', 'crop_premium.CITR: unit to be established'),
  ('sup_crop_premium', 'TAGR', NULL, 'open', 'crop_premium.TAGR: unit to be established'),
  ('sup_crop_premium', 'TWIN', NULL, 'open', 'crop_premium.TWIN: unit to be established'),
  ('sup_crop_premium', 'OLIV', NULL, 'open', 'crop_premium.OLIV: unit to be established'),
  ('sup_crop_premium', 'TABO', NULL, 'open', 'crop_premium.TABO: unit to be established'),
  ('sup_crop_premium', 'GRAE', NULL, 'open', 'crop_premium.GRAE: unit to be established'),
  ('sup_crop_premium', 'GRAI', NULL, 'open', 'crop_premium.GRAI: unit to be established'),
  ('sup_crop_premium', 'TOBA', NULL, 'open', 'crop_premium.TOBA: unit to be established'),
  ('sup_crop_premium', 'MAIF', NULL, 'open', 'crop_premium.MAIF: unit to be established'),
  ('sup_crop_premium', 'RAPE', NULL, 'open', 'crop_premium.RAPE: unit to be established'),
  ('sup_crop_premium', 'SUNF', NULL, 'open', 'crop_premium.SUNF: unit to be established'),
  ('sup_crop_premium', 'SOYA', NULL, 'open', 'crop_premium.SOYA: unit to be established'),
  ('sup_crop_premium', 'OOIL', NULL, 'open', 'crop_premium.OOIL: unit to be established'),
  ('sup_crop_premium', 'TEXT', NULL, 'open', 'crop_premium.TEXT: unit to be established'),
  ('sup_crop_premium', 'OFAR', NULL, 'open', 'crop_premium.OFAR: unit to be established'),
  ('sup_crop_premium', 'ROOF', NULL, 'open', 'crop_premium.ROOF: unit to be established'),
  ('sup_crop_premium', 'VSET', NULL, 'open', 'crop_premium.VSET: unit to be established'),
  ('sup_crop_premium', 'FALL', NULL, 'open', 'crop_premium.FALL: unit to be established');

-- file: capri_data/2017/supply/dairy_intensity.csv
CREATE TABLE sup_dairy_intensity (
    region VARCHAR NOT NULL,
    capri_region VARCHAR NOT NULL,
    share_low DOUBLE NOT NULL,
    dcomi_rel DOUBLE NOT NULL,
    dmann_rel DOUBLE NOT NULL,
    denne_rel DOUBLE NOT NULL,
    dcrpr_rel DOUBLE NOT NULL,
    ddrmn_rel DOUBLE NOT NULL,
    ddrmx_rel DOUBLE NOT NULL,
    heads_low DOUBLE NOT NULL,
    heads_high DOUBLE NOT NULL,
    q_low DOUBLE NOT NULL,
    q_high DOUBLE NOT NULL,
    q_source VARCHAR NOT NULL,
    q_low_capri2030 DOUBLE NOT NULL,
    q_high_capri2030 DOUBLE NOT NULL,
    q_source_capri2030 VARCHAR NOT NULL,
    q_low_recipe2030 DOUBLE NOT NULL,
    q_high_recipe2030 DOUBLE NOT NULL,
    q_source_recipe2030 VARCHAR NOT NULL,
    dmanp_rel DOUBLE NOT NULL,
    dmank_rel DOUBLE NOT NULL,
    dinpo_rel DOUBLE NOT NULL,
    share_low_2030 DOUBLE NOT NULL,
    dcomi_rel_2030 DOUBLE NOT NULL,
    dmann_rel_2030 DOUBLE NOT NULL,
    dmanp_rel_2030 DOUBLE NOT NULL,
    dmank_rel_2030 DOUBLE NOT NULL,
    denne_rel_2030 DOUBLE NOT NULL,
    dcrpr_rel_2030 DOUBLE NOT NULL,
    ddrmn_rel_2030 DOUBLE NOT NULL,
    ddrmx_rel_2030 DOUBLE NOT NULL,
    dinpo_rel_2030 DOUBLE NOT NULL,
    dbeef_rel DOUBLE NOT NULL,
    dbeef_rel_2030 DOUBLE NOT NULL,
    dprod_calves_m_rel DOUBLE NOT NULL,
    dprod_calves_m_rel_2030 DOUBLE NOT NULL,
    dprod_calves_f_rel DOUBLE NOT NULL,
    dprod_calves_f_rel_2030 DOUBLE NOT NULL,
    dprod_calves_rel DOUBLE NOT NULL,
    dprod_calves_rel_2030 DOUBLE NOT NULL,
    duse_cows_rel DOUBLE NOT NULL,
    duse_cows_rel_2030 DOUBLE NOT NULL,
    dtoou_rel DOUBLE NOT NULL,
    dtoou_rel_2030 DOUBLE NOT NULL,
    dyani_rel DOUBLE NOT NULL,
    dyani_rel_2030 DOUBLE NOT NULL,
    dresti_rel DOUBLE NOT NULL,
    dresti_rel_2030 DOUBLE NOT NULL,
    dprme_rel DOUBLE NOT NULL,
    dprme_rel_2030 DOUBLE NOT NULL,
    dcomf_rel DOUBLE NOT NULL,
    dcomf_rel_2030 DOUBLE NOT NULL,
    PRIMARY KEY (region, capri_region, q_source, q_source_capri2030, q_source_recipe2030)
);
COMMENT ON TABLE sup_dairy_intensity IS 'CAPRI''s two dairy-cow activities, low-yield DCOL and high-yield DCOH, per model region. (tools/build/build_dairy_intensity.py)';
INSERT INTO value_units VALUES
  ('sup_dairy_intensity', 'share_low', NULL, 'open', 'dairy_intensity.share_low: unit to be established'),
  ('sup_dairy_intensity', 'dcomi_rel', NULL, 'open', 'dairy_intensity.dcomi_rel: unit to be established'),
  ('sup_dairy_intensity', 'dmann_rel', NULL, 'open', 'dairy_intensity.dmann_rel: unit to be established'),
  ('sup_dairy_intensity', 'denne_rel', NULL, 'open', 'dairy_intensity.denne_rel: unit to be established'),
  ('sup_dairy_intensity', 'dcrpr_rel', NULL, 'open', 'dairy_intensity.dcrpr_rel: unit to be established'),
  ('sup_dairy_intensity', 'ddrmn_rel', NULL, 'open', 'dairy_intensity.ddrmn_rel: unit to be established'),
  ('sup_dairy_intensity', 'ddrmx_rel', NULL, 'open', 'dairy_intensity.ddrmx_rel: unit to be established'),
  ('sup_dairy_intensity', 'heads_low', NULL, 'open', 'dairy_intensity.heads_low: unit to be established'),
  ('sup_dairy_intensity', 'heads_high', NULL, 'open', 'dairy_intensity.heads_high: unit to be established'),
  ('sup_dairy_intensity', 'q_low', NULL, 'open', 'dairy_intensity.q_low: unit to be established'),
  ('sup_dairy_intensity', 'q_high', NULL, 'open', 'dairy_intensity.q_high: unit to be established'),
  ('sup_dairy_intensity', 'q_low_capri2030', NULL, 'open', 'dairy_intensity.q_low_capri2030: unit to be established'),
  ('sup_dairy_intensity', 'q_high_capri2030', NULL, 'open', 'dairy_intensity.q_high_capri2030: unit to be established'),
  ('sup_dairy_intensity', 'q_low_recipe2030', NULL, 'open', 'dairy_intensity.q_low_recipe2030: unit to be established'),
  ('sup_dairy_intensity', 'q_high_recipe2030', NULL, 'open', 'dairy_intensity.q_high_recipe2030: unit to be established'),
  ('sup_dairy_intensity', 'dmanp_rel', NULL, 'open', 'dairy_intensity.dmanp_rel: manure P2O5 / K2O per head, low - high over the animal''s average (CAPRI MANP / MANK)'),
  ('sup_dairy_intensity', 'dmank_rel', NULL, 'open', 'dairy_intensity.dmank_rel: manure P2O5 / K2O per head, low - high over the animal''s average (CAPRI MANP / MANK)'),
  ('sup_dairy_intensity', 'share_low_2030', NULL, 'open', 'dairy_intensity.share_low_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_dairy_intensity', 'dcomi_rel_2030', NULL, 'open', 'dairy_intensity.dcomi_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_dairy_intensity', 'dmann_rel_2030', NULL, 'open', 'dairy_intensity.dmann_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_dairy_intensity', 'dmanp_rel_2030', NULL, 'open', 'dairy_intensity.dmanp_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_dairy_intensity', 'dmank_rel_2030', NULL, 'open', 'dairy_intensity.dmank_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_dairy_intensity', 'denne_rel_2030', NULL, 'open', 'dairy_intensity.denne_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_dairy_intensity', 'dcrpr_rel_2030', NULL, 'open', 'dairy_intensity.dcrpr_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_dairy_intensity', 'ddrmn_rel_2030', NULL, 'open', 'dairy_intensity.ddrmn_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_dairy_intensity', 'ddrmx_rel_2030', NULL, 'open', 'dairy_intensity.ddrmx_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_dairy_intensity', 'dinpo_rel', NULL, 'open', 'dairy_intensity.dinpo_rel: other inputs (INPO) per head, low - high over the animal''s average (CAPRI INPO; the Green Deal''s input change on the split, K189)'),
  ('sup_dairy_intensity', 'dinpo_rel_2030', NULL, 'open', 'dairy_intensity.dinpo_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_dairy_intensity', 'dbeef_rel', NULL, 'open', 'dairy_intensity.dbeef_rel: cull-cow beef (BEEF) per head, low - high over the animal''s average (DEP-9''s gap G5)'),
  ('sup_dairy_intensity', 'dbeef_rel_2030', NULL, 'open', 'dairy_intensity.dbeef_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_dairy_intensity', 'dprod_calves_m_rel', NULL, 'open', 'dairy_intensity.dprod_calves_m_rel: male calves produced (YCAM) per head, low - high over the animal''s average (DEP-9''s gap G5b)'),
  ('sup_dairy_intensity', 'dprod_calves_m_rel_2030', NULL, 'open', 'dairy_intensity.dprod_calves_m_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_dairy_intensity', 'dprod_calves_f_rel', NULL, 'open', 'dairy_intensity.dprod_calves_f_rel: female calves produced (YCAF) per head, low - high over the animal''s average (DEP-9''s gap G5b)'),
  ('sup_dairy_intensity', 'dprod_calves_f_rel_2030', NULL, 'open', 'dairy_intensity.dprod_calves_f_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_dairy_intensity', 'dprod_calves_rel', NULL, 'open', 'dairy_intensity.dprod_calves_rel: calves produced (YCAM + YCAF, the pooled good) per head, low - high over the animal''s average (DEP-9''s gap G5b)'),
  ('sup_dairy_intensity', 'dprod_calves_rel_2030', NULL, 'open', 'dairy_intensity.dprod_calves_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_dairy_intensity', 'duse_cows_rel', NULL, 'open', 'dairy_intensity.duse_cows_rel: replacement cows used (ICOW) per head, low - high over the animal''s average (DEP-9''s gap G5b)'),
  ('sup_dairy_intensity', 'duse_cows_rel_2030', NULL, 'open', 'dairy_intensity.duse_cows_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_dairy_intensity', 'dtoou_rel', NULL, 'open', 'dairy_intensity.dtoou_rel: the output value (CAPRI TOOU) per head, low - high over the animal''s average (DEP-9''s E3, the members'' margin difference)'),
  ('sup_dairy_intensity', 'dtoou_rel_2030', NULL, 'open', 'dairy_intensity.dtoou_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_dairy_intensity', 'dyani_rel', NULL, 'open', 'dairy_intensity.dyani_rel: the young animals bought (CAPRI YANI) per head, low - high over the animal''s average (DEP-9''s E3, the members'' margin difference)'),
  ('sup_dairy_intensity', 'dyani_rel_2030', NULL, 'open', 'dairy_intensity.dyani_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_dairy_intensity', 'dresti_rel', NULL, 'open', 'dairy_intensity.dresti_rel: the inputs but fertiliser, young animals and feed (CAPRI RESTI, rep_sets.gms CROWS) per head, low - high over the animal''s average (DEP-9''s E3, the members'' margin difference)'),
  ('sup_dairy_intensity', 'dresti_rel_2030', NULL, 'open', 'dairy_intensity.dresti_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_dairy_intensity', 'dprme_rel', NULL, 'open', 'dairy_intensity.dprme_rel: the premiums (CAPRI PRME) per head, low - high over the animal''s average (DEP-9''s E3, the members'' margin difference)'),
  ('sup_dairy_intensity', 'dprme_rel_2030', NULL, 'open', 'dairy_intensity.dprme_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_dairy_intensity', 'dcomf_rel', NULL, 'open', 'dairy_intensity.dcomf_rel: the milk for feeding (CAPRI COMF) per head, low - high over the animal''s average (the sets plan''s S5)'),
  ('sup_dairy_intensity', 'dcomf_rel_2030', NULL, 'open', 'dairy_intensity.dcomf_rel_2030: the column at CAPRI''s 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta)');

-- file: capri_data/2017/supply/grass_dm_content.csv
CREATE TABLE sup_grass_dm_content (
    region VARCHAR NOT NULL,
    drma DOUBLE NOT NULL,
    PRIMARY KEY (region)
);
COMMENT ON TABLE sup_grass_dm_content IS 'Crop yields, producer prices, input costs and CAP premiums for every model region from CAPRI''s 2017 results (tools/build/build_crop_economics_2017.py)';
INSERT INTO value_units VALUES
  ('sup_grass_dm_content', 'drma', NULL, 'open', 'grass_dm_content.drma: unit to be established');

-- file: capri_data/2017/supply/labour_coef.csv
CREATE TABLE sup_labour_coef (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    labt DOUBLE NOT NULL,
    labf DOUBLE NOT NULL,
    labp DOUBLE NOT NULL,
    capri_region VARCHAR NOT NULL,
    labt_2030 DOUBLE,
    labf_2030 DOUBLE,
    labp_2030 DOUBLE,
    capri_region_2030 VARCHAR NOT NULL,
    PRIMARY KEY (region, activity, capri_region, capri_region_2030)
);
COMMENT ON TABLE sup_labour_coef IS 'CAPRI''s labour accounts and its two set-aside activities, per model region (22 October 2026, the project lead''s (tools/build/build_labour_setaside.py)';
INSERT INTO value_units VALUES
  ('sup_labour_coef', 'labt', NULL, 'open', 'labour_coef.labt: unit to be established'),
  ('sup_labour_coef', 'labf', NULL, 'open', 'labour_coef.labf: unit to be established'),
  ('sup_labour_coef', 'labp', NULL, 'open', 'labour_coef.labp: unit to be established'),
  ('sup_labour_coef', 'labt_2030', NULL, 'open', 'labour_coef.labt_2030: unit to be established'),
  ('sup_labour_coef', 'labf_2030', NULL, 'open', 'labour_coef.labf_2030: unit to be established'),
  ('sup_labour_coef', 'labp_2030', NULL, 'open', 'labour_coef.labp_2030: unit to be established');

-- file: capri_data/2017/supply/land_market_2017.csv
CREATE TABLE sup_land_market_2017 (
    region VARCHAR NOT NULL,
    row VARCHAR NOT NULL,
    col VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, row, col)
);
COMMENT ON TABLE sup_land_market_2017 IS 'Build CAPRI''s land-market data per model region (docs/LAND_USE_FLEXIBILITY.md). (tools/build/build_land_market.py)';
INSERT INTO value_units VALUES
  ('sup_land_market_2017', 'value', NULL, 'open', 'land_market_2017.value: unit to be established');

-- file: capri_data/2017/supply/land_market_2017_regions.csv
CREATE TABLE sup_land_market_2017_regions (
    region VARCHAR NOT NULL,
    quad_source VARCHAR NOT NULL,
    share_of_source DOUBLE,
    min_eigenvalue DOUBLE NOT NULL,
    PRIMARY KEY (region, quad_source)
);
COMMENT ON TABLE sup_land_market_2017_regions IS 'Build CAPRI''s land-market data per model region (docs/LAND_USE_FLEXIBILITY.md). (tools/build/build_land_market.py)';
INSERT INTO value_units VALUES
  ('sup_land_market_2017_regions', 'share_of_source', NULL, 'open', 'land_market_2017_regions.share_of_source: unit to be established'),
  ('sup_land_market_2017_regions', 'min_eigenvalue', NULL, 'open', 'land_market_2017_regions.min_eigenvalue: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/land_market_2030.csv
CREATE TABLE sup_land_market_2030 (
    region VARCHAR NOT NULL,
    row VARCHAR NOT NULL,
    col VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, row, col)
);
COMMENT ON TABLE sup_land_market_2030 IS 'Build CAPRI''s land-market data per model region (docs/LAND_USE_FLEXIBILITY.md). (tools/build/build_land_market.py)';
INSERT INTO value_units VALUES
  ('sup_land_market_2030', 'value', NULL, 'open', 'land_market_2030.value: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/land_market_2030_regions.csv
CREATE TABLE sup_land_market_2030_regions (
    region VARCHAR NOT NULL,
    quad_source VARCHAR NOT NULL,
    share_of_source DOUBLE,
    min_eigenvalue DOUBLE NOT NULL,
    PRIMARY KEY (region, quad_source)
);
COMMENT ON TABLE sup_land_market_2030_regions IS 'Build CAPRI''s land-market data per model region (docs/LAND_USE_FLEXIBILITY.md). (tools/build/build_land_market.py)';
INSERT INTO value_units VALUES
  ('sup_land_market_2030_regions', 'share_of_source', NULL, 'open', 'land_market_2030_regions.share_of_source: unit to be established'),
  ('sup_land_market_2030_regions', 'min_eigenvalue', NULL, 'open', 'land_market_2030_regions.min_eigenvalue: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/land_market_2030_recipe.csv
CREATE TABLE sup_land_market_2030_recipe (
    region VARCHAR NOT NULL,
    row VARCHAR NOT NULL,
    col VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, row, col)
);
COMMENT ON TABLE sup_land_market_2030_recipe IS 'capri-mod''s own land-type terms at 2030 (the port of CAPRI''s land supply estimation solved to its optimum) in the land market''s layout; supply.land_terms recipe. (tools/build/build_land_market.py --terms recipe)';
INSERT INTO value_units VALUES
  ('sup_land_market_2030_recipe', 'value', NULL, 'open', 'land_market_2030_recipe.value: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/land_market_2030_recipe_regions.csv
CREATE TABLE sup_land_market_2030_recipe_regions (
    region VARCHAR NOT NULL,
    quad_source VARCHAR NOT NULL,
    share_of_source DOUBLE,
    min_eigenvalue DOUBLE NOT NULL,
    PRIMARY KEY (region, quad_source)
);
COMMENT ON TABLE sup_land_market_2030_recipe_regions IS 'The source per region of capri-mod''s own 2030 land-type terms; supply.land_terms recipe. (tools/build/build_land_market.py --terms recipe)';
INSERT INTO value_units VALUES
  ('sup_land_market_2030_recipe_regions', 'share_of_source', NULL, 'open', 'land_market_2030_recipe_regions.share_of_source: unit to be established'),
  ('sup_land_market_2030_recipe_regions', 'min_eigenvalue', NULL, 'open', 'land_market_2030_recipe_regions.min_eigenvalue: unit to be established');

-- file: capri_data/2017/supply/nutrients_regional.csv
-- OCER, PULS: empty where CAPRI's data have no record, as this file's other columns (the units of the UK,
-- Turkey and the Western Balkans, 4 November 2026)
CREATE TABLE sup_nutrients_regional (
    region VARCHAR NOT NULL,
    SWHE DOUBLE,
    DWHE DOUBLE,
    RYEM DOUBLE,
    BARL DOUBLE NOT NULL,
    OATS DOUBLE,
    MAIZ DOUBLE,
    OCER DOUBLE,
    PARI DOUBLE,
    OCRO DOUBLE,
    OIND DOUBLE,
    NURS DOUBLE,
    FLOW DOUBLE,
    POTA DOUBLE,
    SUGB DOUBLE,
    SUNF DOUBLE,
    RAPE DOUBLE,
    SOYA DOUBLE,
    OOIL DOUBLE,
    PULS DOUBLE,
    TOMA DOUBLE NOT NULL,
    OVEG DOUBLE NOT NULL,
    APPL DOUBLE NOT NULL,
    OFRU DOUBLE NOT NULL,
    CITR DOUBLE,
    TAGR DOUBLE,
    TWIN DOUBLE,
    OLIV DOUBLE,
    TABO DOUBLE,
    TOBA DOUBLE,
    TEXT DOUBLE,
    GRAE DOUBLE,
    GRAI DOUBLE,
    MAIF DOUBLE,
    OFAR DOUBLE NOT NULL,
    ROOF DOUBLE,
    VSET DOUBLE,
    FALL DOUBLE,
    PRIMARY KEY (region)
);
COMMENT ON TABLE sup_nutrients_regional IS 'Rebuild every region''s base data from CAPRI. (tools/build/build_capri_base.py)';
INSERT INTO value_units VALUES
  ('sup_nutrients_regional', 'SWHE', NULL, 'open', 'nutrients_regional.SWHE: unit to be established'),
  ('sup_nutrients_regional', 'DWHE', NULL, 'open', 'nutrients_regional.DWHE: unit to be established'),
  ('sup_nutrients_regional', 'RYEM', NULL, 'open', 'nutrients_regional.RYEM: unit to be established'),
  ('sup_nutrients_regional', 'BARL', NULL, 'open', 'nutrients_regional.BARL: unit to be established'),
  ('sup_nutrients_regional', 'OATS', NULL, 'open', 'nutrients_regional.OATS: unit to be established'),
  ('sup_nutrients_regional', 'MAIZ', NULL, 'open', 'nutrients_regional.MAIZ: unit to be established'),
  ('sup_nutrients_regional', 'OCER', NULL, 'open', 'nutrients_regional.OCER: unit to be established'),
  ('sup_nutrients_regional', 'PARI', NULL, 'open', 'nutrients_regional.PARI: unit to be established'),
  ('sup_nutrients_regional', 'PULS', NULL, 'open', 'nutrients_regional.PULS: unit to be established'),
  ('sup_nutrients_regional', 'OCRO', NULL, 'open', 'nutrients_regional.OCRO: unit to be established'),
  ('sup_nutrients_regional', 'OIND', NULL, 'open', 'nutrients_regional.OIND: unit to be established'),
  ('sup_nutrients_regional', 'NURS', NULL, 'open', 'nutrients_regional.NURS: unit to be established'),
  ('sup_nutrients_regional', 'FLOW', NULL, 'open', 'nutrients_regional.FLOW: unit to be established'),
  ('sup_nutrients_regional', 'SUGB', NULL, 'open', 'nutrients_regional.SUGB: unit to be established'),
  ('sup_nutrients_regional', 'POTA', NULL, 'open', 'nutrients_regional.POTA: unit to be established'),
  ('sup_nutrients_regional', 'TOMA', NULL, 'open', 'nutrients_regional.TOMA: unit to be established'),
  ('sup_nutrients_regional', 'OVEG', NULL, 'open', 'nutrients_regional.OVEG: unit to be established'),
  ('sup_nutrients_regional', 'APPL', NULL, 'open', 'nutrients_regional.APPL: unit to be established'),
  ('sup_nutrients_regional', 'OFRU', NULL, 'open', 'nutrients_regional.OFRU: unit to be established'),
  ('sup_nutrients_regional', 'CITR', NULL, 'open', 'nutrients_regional.CITR: unit to be established'),
  ('sup_nutrients_regional', 'TAGR', NULL, 'open', 'nutrients_regional.TAGR: unit to be established'),
  ('sup_nutrients_regional', 'TWIN', NULL, 'open', 'nutrients_regional.TWIN: unit to be established'),
  ('sup_nutrients_regional', 'OLIV', NULL, 'open', 'nutrients_regional.OLIV: unit to be established'),
  ('sup_nutrients_regional', 'TABO', NULL, 'open', 'nutrients_regional.TABO: unit to be established'),
  ('sup_nutrients_regional', 'GRAE', NULL, 'open', 'nutrients_regional.GRAE: unit to be established'),
  ('sup_nutrients_regional', 'GRAI', NULL, 'open', 'nutrients_regional.GRAI: unit to be established'),
  ('sup_nutrients_regional', 'TOBA', NULL, 'open', 'nutrients_regional.TOBA: unit to be established'),
  ('sup_nutrients_regional', 'MAIF', NULL, 'open', 'nutrients_regional.MAIF: unit to be established'),
  ('sup_nutrients_regional', 'RAPE', NULL, 'open', 'nutrients_regional.RAPE: unit to be established'),
  ('sup_nutrients_regional', 'SUNF', NULL, 'open', 'nutrients_regional.SUNF: unit to be established'),
  ('sup_nutrients_regional', 'SOYA', NULL, 'open', 'nutrients_regional.SOYA: unit to be established'),
  ('sup_nutrients_regional', 'OOIL', NULL, 'open', 'nutrients_regional.OOIL: unit to be established'),
  ('sup_nutrients_regional', 'TEXT', NULL, 'open', 'nutrients_regional.TEXT: unit to be established'),
  ('sup_nutrients_regional', 'OFAR', NULL, 'open', 'nutrients_regional.OFAR: unit to be established'),
  ('sup_nutrients_regional', 'ROOF', NULL, 'open', 'nutrients_regional.ROOF: unit to be established'),
  ('sup_nutrients_regional', 'VSET', NULL, 'open', 'nutrients_regional.VSET: unit to be established'),
  ('sup_nutrients_regional', 'FALL', NULL, 'open', 'nutrients_regional.FALL: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/techn_mix_2030.csv
CREATE TABLE sup_techn_mix_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    activity VARCHAR NOT NULL REFERENCES model_activities (code),
    yield_diff DOUBLE NOT NULL,
    need_diff DOUBLE NOT NULL,
    rest_cost_diff_eur_ha DOUBLE NOT NULL,
    inpo_diff DOUBLE NOT NULL,
    plap_diff DOUBLE NOT NULL,
    prem_diff_share DOUBLE NOT NULL,
    mann_diff DOUBLE NOT NULL,
    manp_diff DOUBLE NOT NULL,
    mank_diff DOUBLE NOT NULL,
    capri_region VARCHAR NOT NULL,
    PRIMARY KEY (region, activity)
);
COMMENT ON TABLE sup_techn_mix_2030 IS 'The T1 - T2 differences per ha of the items CAPRI''s technology factors move (intens/techf.gms, fert/fertned.gms, policy/rd_logic.gms, NUTNED_), per model region and crop with both technologies: the coefficients of the mix columns (S1, docs/dev/CROP_TECHNOLOGY_MIX_COLUMNS.md; tools/build/build_techn_mix_2030.py)';
INSERT INTO value_units VALUES
  ('sup_techn_mix_2030', 'yield_diff', 'U_ratio', 'capri', 'p_technFact Yield T1 - T2: outputs and nutrient removal per unit z over the crop''s per ha'),
  ('sup_techn_mix_2030', 'need_diff', 'U_ratio', 'builder', '(g_T1 - g_T2) / gbar, g = SQRT(1 + y)(1 + y) (NUTNED_): nutrient need per unit z over the crop''s need per ha'),
  ('sup_techn_mix_2030', 'rest_cost_diff_eur_ha', 'U_EuPerHa', 'builder', 'sum over SEED, REPM, REPB, ELEC, EGAS, EFUL, ELUB of the factor T1 - T2 x CAPREG''s 2017 cost per ha (coefficient x UVAG / 1000)'),
  ('sup_techn_mix_2030', 'inpo_diff', 'U_ratio', 'capri', 'p_technFact INPO T1 - T2'),
  ('sup_techn_mix_2030', 'plap_diff', 'U_ratio', 'capri', 'p_technFact PLAP T1 - T2'),
  ('sup_techn_mix_2030', 'prem_diff_share', 'U_ratio', 'builder', 'sum over the technology-differentiated schemes of PRME(scheme) / PRME(DPTOTAL) x p_technFact T1 - T2, CAPRI''s 2030 reference'),
  ('sup_techn_mix_2030', 'mann_diff', 'U_ratio', 'capri', 'p_technFact MANN T1 - T2: the crop residues'' N per unit z over the crop''s per ha (fertDistCres_, NUTNED_''s own residues; K181)'),
  ('sup_techn_mix_2030', 'manp_diff', 'U_ratio', 'capri', 'p_technFact MANP T1 - T2: the crop residues'' P2O5 per unit z over the crop''s per ha (K181)'),
  ('sup_techn_mix_2030', 'mank_diff', 'U_ratio', 'capri', 'p_technFact MANK T1 - T2: the crop residues'' K2O per unit z over the crop''s per ha (K181)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/price_transmission_2030.csv
CREATE TABLE sup_price_transmission_2030 (
    ms VARCHAR NOT NULL REFERENCES capri_rall (code),
    activity VARCHAR NOT NULL REFERENCES model_activities (code),
    commodity VARCHAR NOT NULL REFERENCES model_commodities (code),
    capri_item VARCHAR NOT NULL,
    capri_market VARCHAR NOT NULL,
    uvag_2030 DOUBLE NOT NULL CHECK (uvag_2030 > 0),
    ppri_2030 DOUBLE NOT NULL CHECK (ppri_2030 > 0),
    factor DOUBLE NOT NULL CHECK (factor > 0),
    rule VARCHAR NOT NULL,
    PRIMARY KEY (ms, activity, commodity)
);
COMMENT ON TABLE sup_price_transmission_2030 IS 'CAPRI''s transmission of the market''s producer price to the unit value its supply models are paid (arm/set_prices.gms: UVAG moves by the ABSOLUTE change of PPRI), per member state, as the factor on the market price''s relative change (PPRI0 / UVAG0; paddy rice x MAPR / GROF). Only factors other than 1; durum and sugar beet keep CAPRI''s relative rules (model_price_follows.csv). KNOWN_ISSUES K169 (tools/build/build_price_transmission_2030.py)';
INSERT INTO value_units VALUES
  ('sup_price_transmission_2030', 'uvag_2030', 'U_EuPerTon', 'capri', 'UVAG of the CAPRI output, member state, 2030, CAPRI''s Green Deal baseline (res_2_1730greendeal_refdefaulta)'),
  ('sup_price_transmission_2030', 'ppri_2030', 'U_EuPerTon', 'capri', 'PPRI of the CAPRI market product, member state, 2030, same run'),
  ('sup_price_transmission_2030', 'factor', 'U_ratio', 'builder', 'PPRI / UVAG (paddy rice: PPRI(RICE) x MAPR(RICE) / GROF(PARI) / UVAG(PARI)): the relative change of the unit value per relative change of the market price'),
  ('model_price_follows', 'share', 'U_ratio', 'capri', 'the share of the followed commodity''s relative price change: durum 0.5 (arm/set_prices.gms l. 57-61), beet 1 (l. 91-95), Norway''s raw milk 1');

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/input_coefs_2030.csv
CREATE TABLE sup_input_coefs_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    activity VARCHAR NOT NULL REFERENCES model_activities (code),
    plap_eur_ha DOUBLE CHECK (plap_eur_ha >= 0),
    inpo_eur_ha DOUBLE CHECK (inpo_eur_ha >= 0),
    eful_eur_ha DOUBLE CHECK (eful_eur_ha >= 0),
    eful_inpo_eur_ha DOUBLE CHECK (eful_inpo_eur_ha >= 0),
    yd_rest_eur_ha DOUBLE CHECK (yd_rest_eur_ha >= 0),
    yd_plap_eur_ha DOUBLE CHECK (yd_plap_eur_ha >= 0),
    yd_inpo_eur_ha DOUBLE CHECK (yd_inpo_eur_ha >= 0),
    yield_growth DOUBLE CHECK (yield_growth > 0),
    inpo_yield_factor DOUBLE CHECK (inpo_yield_factor > 0),
    levl_capri DOUBLE NOT NULL CHECK (levl_capri > 0),
    iy_uvag_eur_ha DOUBLE CHECK (iy_uvag_eur_ha >= 0),
    PRIMARY KEY (region, activity)
);
COMMENT ON TABLE sup_input_coefs_2030 IS 'CAPRI''s simulation-year input coefficients of 2030 that its Green Deal input changes and its yield updates act on, per regional unit and model activity: capmod/define_inputs.gms''s DATA(BAS) x (1 - f + f G) before TF_I (DATA_IY_Y), the crops'' at the member state''s UVAP(2030) (capmod/define_objc.gms l. 40-44), the animals'' INPO as its yield factor on the model''s cost per head. Crops'' columns empty for animals and the animals'' for crops (register DEP-21; tools/build/build_input_coefs_2030.py)';
INSERT INTO value_units VALUES
  ('sup_input_coefs_2030', 'plap_eur_ha', 'U_EuPerHa', 'capri', 'sim_ini_21730 DATA(R, crop, ''PLAP'', ''BAS'') x (1 - f + f G) x UVAP(MS, ''PLAP'', 2030) / 1000, f p_inputDemandFactor (inputs/yieldIY.gms), G p_yieldGrowth (define_inputs.gms l. 80-82, 96-97, 101-102), UVAP(2030) = UVAP(BAS) x p_infl^(2030 - 2017) (inflation_and_trend_interpolation.gms l. 69, 73); EUR per ha in CAPRI''s 2030 money, CAPRI''s 2030 level-weighted where a model crop sums CAPRI activities; 0 without a base coefficient (grassland)'),
  ('sup_input_coefs_2030', 'inpo_eur_ha', 'U_EuPerHa', 'capri', 'the same for INPO'),
  ('sup_input_coefs_2030', 'eful_eur_ha', 'U_EuPerHa', 'capri', '(EFUL + SERI) at BAS x (1 - f_INPO + f_INPO G) at their own UVAP(2030) / 1000: the organic top-up''s base valued at the fuel''s and services'' price (FIX-6''s fix, the default)'),
  ('sup_input_coefs_2030', 'eful_inpo_eur_ha', 'U_EuPerHa', 'capri', 'the same quantity at UVAP(MS, ''INPO'', 2030): the top-up as pol_input/greendeal/organic_io.gms l. 111-115 codes it (added to INPO''s base coefficient)'),
  ('sup_input_coefs_2030', 'yd_rest_eur_ha', 'U_EuPerHa', 'capri', 'sum over the directly yield-dependent inputs other than PLAP and INPO of f x DATA(BAS) x G x UVAP(2030) / 1000: the coefficients'' derivative in the yield ratio at CAPRI''s 2030 reference, before TF_I; 0 for an activity whose G before the bounds is outside 0.5-1.5'),
  ('sup_input_coefs_2030', 'yd_plap_eur_ha', 'U_EuPerHa', 'capri', 'the same for PLAP'),
  ('sup_input_coefs_2030', 'yd_inpo_eur_ha', 'U_EuPerHa', 'capri', 'the same for INPO'),
  ('sup_input_coefs_2030', 'yield_growth', 'U_ratio', 'capri', 'G of the model crop, weighted by CAPRI''s 2030 level x base yield'),
  ('sup_input_coefs_2030', 'inpo_yield_factor', 'U_ratio', 'capri', 'sum LEVL(2030) DATA(BAS, INPO) (1 - f + f G) / sum LEVL(2030) DATA(BAS, INPO) over the model animal''s CAPRI activities, G its main output''s yield growth'),
  ('sup_input_coefs_2030', 'levl_capri', 'U_1000ha', 'capri', 'sim_ini_21730 DATA(R, act, ''LEVL'', ''Y''): CAPRI''s 2030 level, the weights (1000 ha or 1000 head)'),
  ('sup_input_coefs_2030', 'iy_uvag_eur_ha', 'U_EuPerHa', 'capri', 'sum over the crop''s directly yield-dependent inputs (IY within PACT_TO_I) of DATA(BAS) x (1 - f + f G) x UVAG(MS, I, 2030) / 1000, UVAG(2030) = UVAG(BAS) x p_infl^(2030 - 2017) (inflation_and_trend_interpolation.gms l. 71): their part of CAPRI''s TOIN at the simulation year (reports/calc_inc_indic.gms l. 34-39) before TF_I, EUR per ha in CAPRI''s 2030 money; empty for animals');

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/plant_protection_capri_step_2030.csv
CREATE TABLE sup_plant_protection_capri_step_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    activity VARCHAR NOT NULL REFERENCES model_activities (code),
    plap_uvap_eur_ha DOUBLE NOT NULL CHECK (plap_uvap_eur_ha >= 0),
    plantp_cost_eur_ha DOUBLE NOT NULL CHECK (plantp_cost_eur_ha >= 0),
    levl_capri DOUBLE NOT NULL CHECK (levl_capri > 0),
    plantp_cost_t1_t2_eur_ha DOUBLE NOT NULL CHECK (plantp_cost_t1_t2_eur_ha >= 0),
    PRIMARY KEY (region, activity)
);
COMMENT ON TABLE sup_plant_protection_capri_step_2030 IS 'CAPRI''s two valuations of each crop''s plant protection at its 2030 reference, per regional unit and model crop: the Green Deal step''s (pesticide disaggregation off: p_linObjeCont, DATA(PLAP) x the member state''s UVAP(PLAP)) and the reference''s and PMP calibration''s (the pesticide module''s aggregates, Plantp_cost), and the aggregates'' T1 - T2 cost at that calibration (KNOWN_ISSUES K260). For the comparison switches supply.greendeal_plap_crop_level_capri_step and supply.greendeal_plap_mix_capri_step (DEP-51). (tools/build/build_plant_protection_capri_step_2030.py)';
INSERT INTO value_units VALUES
  ('sup_plant_protection_capri_step_2030', 'plap_uvap_eur_ha', 'U_EuPerHa', 'capri', 'dataOut(R, '''', crop, ''PLAP'', ''2030'') x UVAP(PLAP) of the member state at 2030 / 1000 (p_linObjeCont, capmod/define_objc.gms l. 40-44: sim_ini_21730 DATA(MS, ''UVAP'', ''PLAP'', ''BAS'') x p_infl^(2030 - 2017), inflation_and_trend_interpolation.gms l. 23, 69-73), EUR per ha in CAPRI''s 2030 money, CAPRI''s Green Deal baseline (res_2_1730greendeal_refdefaulta); level-weighted where a model crop sums CAPRI activities'),
  ('sup_plant_protection_capri_step_2030', 'plantp_cost_eur_ha', 'U_EuPerHa', 'capri', 'dataOut(R, '''', crop, ''Plantp_cost'', ''2030''), EUR per ha in CAPRI''s 2030 money, same run'),
  ('sup_plant_protection_capri_step_2030', 'levl_capri', 'U_1000ha', 'capri', 'dataOut(R, '''', crop, ''LEVL'', ''2030''), the weights, same run'),
  ('sup_plant_protection_capri_step_2030', 'plantp_cost_t1_t2_eur_ha', 'U_EuPerHa', 'capri', 'sum over the pesticide aggregates of DATA(UVAG, pestoAgg, Y) x (ApplPerHa T1 - ApplPerHa T2) of CAPRI''s 2030 calibration (p_pestPar of pmppar_21730<MS>, supply/cal_pesti.gms l. 32-34: DATA x (1 + p_technFact(pesModDis, A)), +-0.25 by intens/techf.gms l. 92-93 with the module on; read from pesticide_par_2030.csv, its port within 1e-9): the T1 - T2 cost the calibration''s technology terms absorbed, 0.5 x Plantp_cost; EUR per ha in CAPRI''s 2030 money; level-weighted where a model crop sums CAPRI activities; 0 for a crop without the aggregates (KNOWN_ISSUES K260)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/plant_protection_cost_2030.csv
CREATE TABLE sup_plant_protection_cost_2030 (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    plap_eur_ha DOUBLE,
    inpo_eur_ha DOUBLE,
    fert_eur_ha DOUBLE,
    eful_eur_ha DOUBLE,
    eful_inpo_eur_ha DOUBLE,
    yd_rest_eur_ha DOUBLE,
    yd_plap_eur_ha DOUBLE,
    yd_inpo_eur_ha DOUBLE,
    yield_growth DOUBLE,
    inpo_toin_share DOUBLE,
    capri_region VARCHAR NOT NULL,
    PRIMARY KEY (region, activity, capri_region)
);
COMMENT ON TABLE sup_plant_protection_cost_2030 IS 'CAPRI''s input costs that the Green Deal organic and pesticide targets shock, per model region and activity (2017). (tools/build/build_plant_protection_cost.py) The 2030 run''s (capri_data/2017/supply/plant_protection_cost.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('sup_plant_protection_cost_2030', 'plap_eur_ha', NULL, 'open', 'plant_protection_cost_2030.plap_eur_ha: unit to be established'),
  ('sup_plant_protection_cost_2030', 'inpo_eur_ha', NULL, 'open', 'plant_protection_cost_2030.inpo_eur_ha: unit to be established'),
  ('sup_plant_protection_cost_2030', 'fert_eur_ha', NULL, 'open', 'plant_protection_cost_2030.fert_eur_ha: unit to be established'),
  ('sup_plant_protection_cost_2030', 'eful_eur_ha', NULL, 'open', 'plant_protection_cost_2030.eful_eur_ha: unit to be established'),
  ('sup_plant_protection_cost_2030', 'eful_inpo_eur_ha', NULL, 'open', 'plant_protection_cost_2030.eful_inpo_eur_ha: unit to be established'),
  ('sup_plant_protection_cost_2030', 'yd_rest_eur_ha', NULL, 'open', 'plant_protection_cost_2030.yd_rest_eur_ha: unit to be established'),
  ('sup_plant_protection_cost_2030', 'yd_plap_eur_ha', NULL, 'open', 'plant_protection_cost_2030.yd_plap_eur_ha: unit to be established'),
  ('sup_plant_protection_cost_2030', 'yd_inpo_eur_ha', NULL, 'open', 'plant_protection_cost_2030.yd_inpo_eur_ha: unit to be established'),
  ('sup_plant_protection_cost_2030', 'yield_growth', NULL, 'open', 'plant_protection_cost_2030.yield_growth: unit to be established'),
  ('sup_plant_protection_cost_2030', 'inpo_toin_share', NULL, 'open', 'plant_protection_cost_2030.inpo_toin_share: unit to be established');

-- file: capri_data/2017/supply/plant_protection_cost_2017.csv
CREATE TABLE sup_plant_protection_cost_2017 (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    plap_eur_ha DOUBLE,
    inpo_eur_ha DOUBLE,
    fert_eur_ha DOUBLE,
    eful_eur_ha DOUBLE,
    eful_inpo_eur_ha DOUBLE,
    yd_rest_eur_ha DOUBLE,
    yd_plap_eur_ha DOUBLE,
    yd_inpo_eur_ha DOUBLE,
    yield_growth DOUBLE,
    inpo_toin_share DOUBLE,
    capri_region VARCHAR NOT NULL,
    PRIMARY KEY (region, activity, capri_region)
);
COMMENT ON TABLE sup_plant_protection_cost_2017 IS 'CAPRI''s input costs that the Green Deal organic and pesticide targets shock, per model region and activity (2017). (tools/build/build_plant_protection_cost.py) The base year''s (tools/build/build_plant_protection_cost.py --year 2017, KNOWN_ISSUES K253): the same costs, CAPRI''s yield growth G = 1 at the base year (capmod/define_inputs.gms l. 56-60), so the yd columns without the growth factor and yield_growth 1.';
INSERT INTO value_units VALUES
  ('sup_plant_protection_cost_2017', 'plap_eur_ha', NULL, 'open', 'plant_protection_cost_2017.plap_eur_ha: unit to be established'),
  ('sup_plant_protection_cost_2017', 'inpo_eur_ha', NULL, 'open', 'plant_protection_cost_2017.inpo_eur_ha: unit to be established'),
  ('sup_plant_protection_cost_2017', 'fert_eur_ha', NULL, 'open', 'plant_protection_cost_2017.fert_eur_ha: unit to be established'),
  ('sup_plant_protection_cost_2017', 'eful_eur_ha', NULL, 'open', 'plant_protection_cost_2017.eful_eur_ha: unit to be established'),
  ('sup_plant_protection_cost_2017', 'eful_inpo_eur_ha', NULL, 'open', 'plant_protection_cost_2017.eful_inpo_eur_ha: unit to be established'),
  ('sup_plant_protection_cost_2017', 'yd_rest_eur_ha', NULL, 'open', 'plant_protection_cost_2017.yd_rest_eur_ha: unit to be established'),
  ('sup_plant_protection_cost_2017', 'yd_plap_eur_ha', NULL, 'open', 'plant_protection_cost_2017.yd_plap_eur_ha: unit to be established'),
  ('sup_plant_protection_cost_2017', 'yd_inpo_eur_ha', NULL, 'open', 'plant_protection_cost_2017.yd_inpo_eur_ha: unit to be established'),
  ('sup_plant_protection_cost_2017', 'yield_growth', NULL, 'open', 'plant_protection_cost_2017.yield_growth: unit to be established'),
  ('sup_plant_protection_cost_2017', 'inpo_toin_share', NULL, 'open', 'plant_protection_cost_2017.inpo_toin_share: unit to be established');

-- file: capri_data/2017/supply/set_aside_split.csv
CREATE TABLE sup_set_aside_split (
    region VARCHAR NOT NULL,
    prem_vset DOUBLE NOT NULL,
    prem_fall DOUBLE NOT NULL,
    prem_vset_2030 DOUBLE NOT NULL,
    prem_fall_2030 DOUBLE NOT NULL,
    PRIMARY KEY (region)
);
COMMENT ON TABLE sup_set_aside_split IS 'CAPRI''s premiums PRME (EUR/ha) of its two set-aside activities VSET and FALL per model region, 2017 and 2030 (the 2030 values in the model''s 2017 money), for the set-aside report (tools/build/build_labour_setaside.py; until 7 November 2026, also the split of the model''s SETA and its labour)';
INSERT INTO value_units VALUES
  ('sup_set_aside_split', 'prem_vset', 'U_EuPerHa', 'capri', 'CAPRI''s PRME of VSET'),
  ('sup_set_aside_split', 'prem_fall', 'U_EuPerHa', 'capri', 'CAPRI''s PRME of FALL'),
  ('sup_set_aside_split', 'prem_vset_2030', 'U_EuPerHa', 'capri', 'CAPRI''s 2030 PRME of VSET over CAPRI''s inflation to 2030'),
  ('sup_set_aside_split', 'prem_fall_2030', 'U_EuPerHa', 'capri', 'CAPRI''s 2030 PRME of FALL over CAPRI''s inflation to 2030');

-- file: capri_data/2017/supply/winter_cover_share.csv
CREATE TABLE sup_winter_cover_share (
    region VARCHAR NOT NULL,
    crop VARCHAR NOT NULL,
    share DOUBLE NOT NULL,
    share0 DOUBLE NOT NULL,
    PRIMARY KEY (region, crop)
);
COMMENT ON TABLE sup_winter_cover_share IS 'CAPRI''s winter cover (catch) crops, CATC, per model region: 2030 level, cost, N fixation, winter cover shares. (tools/build/build_cover_crops.py)';
INSERT INTO value_units VALUES
  ('sup_winter_cover_share', 'share', NULL, 'open', 'winter_cover_share.share: unit to be established'),
  ('sup_winter_cover_share', 'share0', NULL, 'open', 'winter_cover_share.share0: unit to be established');

-- file: capri_data/2017/supply/livestock_cost_coef.csv
-- layout: wide, unnamed
CREATE TABLE sup_livestock_cost_coef (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    value DOUBLE,
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE sup_livestock_cost_coef IS 'CAPRI''s variable cost per model head (tools/build/build_livestock_output_coef.py)';
INSERT INTO value_units SELECT 'sup_livestock_cost_coef', c, NULL, 'open', 'livestock_cost_coef: variable cost per model head' FROM (VALUES ('SCOW'), ('POUF'), ('BULF'), ('CALV'), ('DCOW'), ('HFRS'), ('HENS'), ('PIGF'), ('SOWS'), ('SHGF'), ('SHGM')) x(c);

-- file: capri_data/2017/supply/livestock_output_by_product_coef.csv
-- layout: wide, unnamed
CREATE TABLE sup_livestock_output_by_product_coef (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    activity_product VARCHAR NOT NULL,
    value DOUBLE,
    PRIMARY KEY (region, activity_product)
);
COMMENT ON TABLE sup_livestock_output_by_product_coef IS 'CAPRI''s output per model head by CAPRI product (columns ACT.PRODUCT) (tools/build/build_livestock_products.py)';
INSERT INTO value_units SELECT 'sup_livestock_output_by_product_coef', c, NULL, 'open', 'livestock_output_by_product_coef: output per model head by CAPRI product (columns ACT.PRODUCT)' FROM (VALUES ('SCOW.BEEF'), ('POUF.POUM'), ('BULF.BEEF'), ('CALV.BEEF'), ('DCOW.BEEF'), ('DCOW.COMI'), ('HFRS.BEEF'), ('HENS.EGGS'), ('HENS.POUM'), ('PIGF.PORK'), ('SOWS.PORK'), ('SHGF.SGMT'), ('SHGM.SGMI'), ('SHGM.SGMT')) x(c);

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/livestock_output_value_coef_2030.csv
-- layout: wide, unnamed
CREATE TABLE sup_livestock_output_value_coef_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    value DOUBLE,
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE sup_livestock_output_value_coef_2030 IS 'CAPRI''s 2030 output value TOOU per unit of activity level of the model''s animals, the level-weighted mean of their CAPRI activities'' DATA(r, act, "TOOU", 2030) of the 2030 reference (reports/calc_inc_indic.gms l. 30-31: the outputs at UVAG), in CAPRI''s 2030 money; the projection''s TOOU at the 2030 market year over the deflator (projection_module.DATA_TOOU_Y; KNOWN_ISSUES K273) (tools/build/build_livestock_output_value_2030.py)';
INSERT INTO value_units SELECT 'sup_livestock_output_value_coef_2030', c, 'U_EuPerHd', 'capri', 'CAPRI''s TOOU per unit of level, EUR (2030 money)' FROM (VALUES ('BULF'), ('CALV'), ('DCOW'), ('HENS'), ('HFRS'), ('PIGF'), ('POUF'), ('SCOW'), ('SHGF'), ('SHGM'), ('SOWS')) x(c);

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/livestock_output_by_product_coef_2030.csv
-- layout: wide, unnamed
CREATE TABLE sup_livestock_output_by_product_coef_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    activity_product VARCHAR NOT NULL,
    value DOUBLE,
    PRIMARY KEY (region, activity_product)
);
COMMENT ON TABLE sup_livestock_output_by_product_coef_2030 IS 'CAPRI''s 2030 final-product output per model head (columns ACT.PRODUCT): CAPRI''s 2030 production, LEVL x DATA at 2030 of the 2030 reference over the animal''s CAPRI activities, over the model''s 2030 base heads; the 2030 market year''s outputs per head (register DEP-13 step 2; tools/build/build_livestock_output_2030.py)';
INSERT INTO value_units SELECT 'sup_livestock_output_by_product_coef_2030', c, 'U_TonPerHd', 'builder', 'CAPRI''s 2030 production over the model''s 2030 heads (kt per 1000 head, t per head)' FROM (VALUES ('SCOW.BEEF'), ('POUF.POUM'), ('BULF.BEEF'), ('CALV.BEEF'), ('DCOW.BEEF'), ('DCOW.COMI'), ('HFRS.BEEF'), ('HENS.EGGS'), ('HENS.POUM'), ('PIGF.PORK'), ('SOWS.PORK'), ('SHGF.SGMT'), ('SHGM.SGMI'), ('SHGM.SGMT')) x(c);

-- file: capri_data/2017/supply/livestock_output_coef.csv
-- layout: wide, unnamed
CREATE TABLE sup_livestock_output_coef (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    value DOUBLE,
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE sup_livestock_output_coef IS 'CAPRI''s main output per model head (tools/build/build_livestock_output_coef.py)';
INSERT INTO value_units SELECT 'sup_livestock_output_coef', c, NULL, 'open', 'livestock_output_coef: main output per model head' FROM (VALUES ('SCOW'), ('POUF'), ('BULF'), ('CALV'), ('DCOW'), ('HFRS'), ('HENS'), ('PIGF'), ('SOWS'), ('SHGF'), ('SHGM')) x(c);

-- file: capri_data/2017/supply/livestock_output_value_coef.csv
-- layout: wide, unnamed
CREATE TABLE sup_livestock_output_value_coef (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    value DOUBLE,
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE sup_livestock_output_value_coef IS 'CAPRI''s output value per model head (tools/build/build_livestock_output_coef.py)';
INSERT INTO value_units SELECT 'sup_livestock_output_value_coef', c, NULL, 'open', 'livestock_output_value_coef: output value per model head' FROM (VALUES ('SCOW'), ('POUF'), ('BULF'), ('CALV'), ('DCOW'), ('HFRS'), ('HENS'), ('PIGF'), ('SOWS'), ('SHGF'), ('SHGM')) x(c);

-- file: capri_data/2017/supply/livestock_premium_coef.csv
-- layout: wide, unnamed
CREATE TABLE sup_livestock_premium_coef (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    value DOUBLE,
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE sup_livestock_premium_coef IS 'CAPRI''s premiums per model head (tools/build/build_livestock_premium_coef.py)';
INSERT INTO value_units SELECT 'sup_livestock_premium_coef', c, NULL, 'open', 'livestock_premium_coef: premiums per model head' FROM (VALUES ('SCOW'), ('POUF'), ('BULF'), ('CALV'), ('DCOW'), ('HFRS'), ('HENS'), ('PIGF'), ('SOWS'), ('SHGF'), ('SHGM')) x(c);

-- file: capri_data/2017/supply/livestock_product_value_by_market_coef.csv
-- layout: wide, unnamed
CREATE TABLE sup_livestock_product_value_by_market_coef (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    activity_product VARCHAR NOT NULL,
    value DOUBLE,
    PRIMARY KEY (region, activity_product)
);
COMMENT ON TABLE sup_livestock_product_value_by_market_coef IS 'CAPRI''s value of each final product per model head by market commodity (columns ACT.MARKET) (tools/build/build_livestock_products.py)';
INSERT INTO value_units SELECT 'sup_livestock_product_value_by_market_coef', c, 'U_EuPerHd', 'builder', 'livestock_product_value_by_market_coef: value of each final product per model head by market commodity (columns ACT.MARKET)' FROM (VALUES ('SCOW.BEEF'), ('POUF.POUM'), ('BULF.BEEF'), ('CALV.BEEF'), ('DCOW.BEEF'), ('DCOW.MILK'), ('HFRS.BEEF'), ('HENS.EGGS'), ('HENS.POUM'), ('PIGF.PORK'), ('SOWS.PORK'), ('SHGF.SGMT'), ('SHGM.MILK'), ('SHGM.SGMT')) x(c);

-- file: capri_data/2017/supply/livestock_product_value_coef.csv
-- layout: wide, unnamed
CREATE TABLE sup_livestock_product_value_coef (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    value DOUBLE,
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE sup_livestock_product_value_coef IS 'CAPRI''s final product value per model head (tools/build/build_livestock_output_coef.py)';
INSERT INTO value_units SELECT 'sup_livestock_product_value_coef', c, NULL, 'open', 'livestock_product_value_coef: final product value per model head' FROM (VALUES ('SCOW'), ('POUF'), ('BULF'), ('CALV'), ('DCOW'), ('HFRS'), ('HENS'), ('PIGF'), ('SOWS'), ('SHGF'), ('SHGM')) x(c);

-- file: capri_data/2017/supply/livestock_revenue_coef.csv
-- layout: wide, unnamed
CREATE TABLE sup_livestock_revenue_coef (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    value DOUBLE,
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE sup_livestock_revenue_coef IS 'CAPRI''s market revenue per model head (tools/build/build_livestock_output_coef.py)';
INSERT INTO value_units SELECT 'sup_livestock_revenue_coef', c, NULL, 'open', 'livestock_revenue_coef: market revenue per model head' FROM (VALUES ('SCOW'), ('POUF'), ('BULF'), ('CALV'), ('DCOW'), ('HFRS'), ('HENS'), ('PIGF'), ('SOWS'), ('SHGF'), ('SHGM')) x(c);

-- file: capri_data/2017/supply/livestock_units.csv
-- layout: wide, unnamed
CREATE TABLE sup_livestock_units (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    value DOUBLE,
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE sup_livestock_units IS 'CAPRI''s livestock units per model head (tools/build/build_livestock_units.py)';
INSERT INTO value_units SELECT 'sup_livestock_units', c, NULL, 'open', 'livestock_units: livestock units per model head' FROM (VALUES ('SCOW'), ('POUF'), ('BULF'), ('CALV'), ('DCOW'), ('HFRS'), ('HENS'), ('PIGF'), ('SOWS'), ('SHGF'), ('SHGM')) x(c);

-- file: capri_data/2017/supply/cap_premium_activity.csv
CREATE TABLE sup_cap_premium_activity (
    region VARCHAR NOT NULL,
    SWHE DOUBLE,
    DWHE DOUBLE,
    RYEM DOUBLE,
    BARL DOUBLE,
    OATS DOUBLE,
    MAIZ DOUBLE,
    OCER DOUBLE,
    PARI DOUBLE,
    OCRO DOUBLE,
    OIND DOUBLE,
    NURS DOUBLE,
    FLOW DOUBLE,
    POTA DOUBLE,
    SUGB DOUBLE,
    SUNF DOUBLE,
    RAPE DOUBLE,
    SOYA DOUBLE,
    OOIL DOUBLE,
    PULS DOUBLE,
    TOMA DOUBLE,
    OVEG DOUBLE,
    APPL DOUBLE,
    OFRU DOUBLE,
    CITR DOUBLE,
    TAGR DOUBLE,
    TWIN DOUBLE,
    OLIV DOUBLE,
    TABO DOUBLE,
    TOBA DOUBLE,
    TEXT DOUBLE,
    GRAE DOUBLE,
    GRAI DOUBLE,
    MAIF DOUBLE,
    OFAR DOUBLE,
    ROOF DOUBLE,
    VSET DOUBLE,
    FALL DOUBLE,
    AGGT DOUBLE,
    ANNC DOUBLE,
    ARAC DOUBLE,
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
    DCOH DOUBLE,
    DCOL DOUBLE,
    DCOW DOUBLE,
    EAAG DOUBLE,
    FODD DOUBLE,
    FRUN DOUBLE,
    GRAS DOUBLE,
    HEIF DOUBLE,
    HEIH DOUBLE,
    HEIL DOUBLE,
    HEIR DOUBLE,
    HENS DOUBLE,
    LABT DOUBLE,
    MODU DOUBLE,
    OANI DOUBLE,
    OAR1 DOUBLE,
    OILS DOUBLE,
    PERM DOUBLE,
    PIGF DOUBLE,
    PKPL DOUBLE,
    POUF DOUBLE,
    RUMI DOUBLE,
    SCOW DOUBLE,
    SETF DOUBLE,
    SHGF DOUBLE,
    SHGM DOUBLE,
    SOWS DOUBLE,
    PRIMARY KEY (region)
);
COMMENT ON TABLE sup_cap_premium_activity IS 'CAPRI''s CAP premium PRME per regional unit and activity (per ha or per head): the crop columns from crop_premium.csv (every region, model codes), the others from CAPREG''s DATA2 extract sources/capreg/capreg_cap_premium.parquet (tools/build/build_model_premium_prices.py; the model read the extract and joined them at run time until 31 October 2026)';
INSERT INTO value_units VALUES
  ('sup_cap_premium_activity', 'SWHE', NULL, 'open', 'cap_premium_activity.SWHE: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'DWHE', NULL, 'open', 'cap_premium_activity.DWHE: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'RYEM', NULL, 'open', 'cap_premium_activity.RYEM: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'BARL', NULL, 'open', 'cap_premium_activity.BARL: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'OATS', NULL, 'open', 'cap_premium_activity.OATS: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'MAIZ', NULL, 'open', 'cap_premium_activity.MAIZ: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'OCER', NULL, 'open', 'cap_premium_activity.OCER: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'PARI', NULL, 'open', 'cap_premium_activity.PARI: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'OCRO', NULL, 'open', 'cap_premium_activity.OCRO: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'OIND', NULL, 'open', 'cap_premium_activity.OIND: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'NURS', NULL, 'open', 'cap_premium_activity.NURS: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'FLOW', NULL, 'open', 'cap_premium_activity.FLOW: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'POTA', NULL, 'open', 'cap_premium_activity.POTA: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'SUGB', NULL, 'open', 'cap_premium_activity.SUGB: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'SUNF', NULL, 'open', 'cap_premium_activity.SUNF: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'RAPE', NULL, 'open', 'cap_premium_activity.RAPE: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'SOYA', NULL, 'open', 'cap_premium_activity.SOYA: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'OOIL', NULL, 'open', 'cap_premium_activity.OOIL: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'PULS', NULL, 'open', 'cap_premium_activity.PULS: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'TOMA', NULL, 'open', 'cap_premium_activity.TOMA: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'OVEG', NULL, 'open', 'cap_premium_activity.OVEG: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'APPL', NULL, 'open', 'cap_premium_activity.APPL: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'OFRU', NULL, 'open', 'cap_premium_activity.OFRU: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'CITR', NULL, 'open', 'cap_premium_activity.CITR: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'TAGR', NULL, 'open', 'cap_premium_activity.TAGR: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'TWIN', NULL, 'open', 'cap_premium_activity.TWIN: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'OLIV', NULL, 'open', 'cap_premium_activity.OLIV: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'TABO', NULL, 'open', 'cap_premium_activity.TABO: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'TOBA', NULL, 'open', 'cap_premium_activity.TOBA: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'TEXT', NULL, 'open', 'cap_premium_activity.TEXT: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'GRAE', NULL, 'open', 'cap_premium_activity.GRAE: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'GRAI', NULL, 'open', 'cap_premium_activity.GRAI: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'GRAS', NULL, 'open', 'cap_premium_activity.GRAS: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'MAIF', NULL, 'open', 'cap_premium_activity.MAIF: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'FALL', NULL, 'open', 'cap_premium_activity.FALL: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'AGGT', NULL, 'open', 'cap_premium_activity.AGGT: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'ANNC', NULL, 'open', 'cap_premium_activity.ANNC: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'ARAC', NULL, 'open', 'cap_premium_activity.ARAC: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'BEFM', NULL, 'open', 'cap_premium_activity.BEFM: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'BULF', NULL, 'open', 'cap_premium_activity.BULF: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'BULH', NULL, 'open', 'cap_premium_activity.BULH: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'BULL', NULL, 'open', 'cap_premium_activity.BULL: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'CACR', NULL, 'open', 'cap_premium_activity.CACR: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'CAFF', NULL, 'open', 'cap_premium_activity.CAFF: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'CAFR', NULL, 'open', 'cap_premium_activity.CAFR: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'CAMF', NULL, 'open', 'cap_premium_activity.CAMF: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'CAMR', NULL, 'open', 'cap_premium_activity.CAMR: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'CATA', NULL, 'open', 'cap_premium_activity.CATA: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'CERE', NULL, 'open', 'cap_premium_activity.CERE: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'DCOH', NULL, 'open', 'cap_premium_activity.DCOH: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'DCOL', NULL, 'open', 'cap_premium_activity.DCOL: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'DCOW', NULL, 'open', 'cap_premium_activity.DCOW: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'EAAG', NULL, 'open', 'cap_premium_activity.EAAG: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'FODD', NULL, 'open', 'cap_premium_activity.FODD: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'FRUN', NULL, 'open', 'cap_premium_activity.FRUN: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'HEIF', NULL, 'open', 'cap_premium_activity.HEIF: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'HEIH', NULL, 'open', 'cap_premium_activity.HEIH: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'HEIL', NULL, 'open', 'cap_premium_activity.HEIL: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'HEIR', NULL, 'open', 'cap_premium_activity.HEIR: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'HENS', NULL, 'open', 'cap_premium_activity.HENS: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'LABT', NULL, 'open', 'cap_premium_activity.LABT: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'MODU', NULL, 'open', 'cap_premium_activity.MODU: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'OANI', NULL, 'open', 'cap_premium_activity.OANI: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'OAR1', NULL, 'open', 'cap_premium_activity.OAR1: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'OFAR', NULL, 'open', 'cap_premium_activity.OFAR: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'OILS', NULL, 'open', 'cap_premium_activity.OILS: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'PERM', NULL, 'open', 'cap_premium_activity.PERM: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'PIGF', NULL, 'open', 'cap_premium_activity.PIGF: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'PKPL', NULL, 'open', 'cap_premium_activity.PKPL: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'POUF', NULL, 'open', 'cap_premium_activity.POUF: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'ROOF', NULL, 'open', 'cap_premium_activity.ROOF: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'RUMI', NULL, 'open', 'cap_premium_activity.RUMI: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'SCOW', NULL, 'open', 'cap_premium_activity.SCOW: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'SETF', NULL, 'open', 'cap_premium_activity.SETF: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'SHGF', NULL, 'open', 'cap_premium_activity.SHGF: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'SHGM', NULL, 'open', 'cap_premium_activity.SHGM: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'SOWS', NULL, 'open', 'cap_premium_activity.SOWS: unit to be established (per ha for crops, per head for animals)'),
  ('sup_cap_premium_activity', 'VSET', NULL, 'open', 'cap_premium_activity.VSET: unit to be established (per ha for crops, per head for animals)');

-- file: capri_data/2017/supply/producer_prices_regional.csv
CREATE TABLE sup_producer_prices_regional (
    model_region VARCHAR NOT NULL,
    AGGT DOUBLE,
    APPL DOUBLE,
    ARAB DOUBLE,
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
    FLOW DOUBLE,
    FODD DOUBLE,
    GRAE DOUBLE,
    GRAI DOUBLE,
    GRAS DOUBLE,
    HEIF DOUBLE,
    HEIH DOUBLE,
    HEIL DOUBLE,
    HEIR DOUBLE,
    HENS DOUBLE,
    MAIF DOUBLE,
    MAIZ DOUBLE,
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
    UAAR DOUBLE,
    PRIMARY KEY (model_region)
);
COMMENT ON TABLE sup_producer_prices_regional IS 'CAPRI''s regional producer prices MPRI (EUR/t) per regional unit and activity (sources/capreg/capreg_producer_prices.parquet), CAPRI''s TWIN column for TWIN where it is empty (and OFAR for OFOD until 7 November 2026), and a missing regional price filled with the country''s national price (sources/capreg/capreg_national_prices.parquet; tools/build/build_model_premium_prices.py; done by the model''s loader at run time until 31 October 2026)';
INSERT INTO value_units VALUES
  ('sup_producer_prices_regional', 'AGGT', NULL, 'open', 'producer_prices_regional.AGGT: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'APPL', NULL, 'open', 'producer_prices_regional.APPL: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'ARAB', NULL, 'open', 'producer_prices_regional.ARAB: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'BARL', NULL, 'open', 'producer_prices_regional.BARL: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'BEFM', NULL, 'open', 'producer_prices_regional.BEFM: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'BULF', NULL, 'open', 'producer_prices_regional.BULF: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'BULH', NULL, 'open', 'producer_prices_regional.BULH: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'BULL', NULL, 'open', 'producer_prices_regional.BULL: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'CACR', NULL, 'open', 'producer_prices_regional.CACR: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'CAFF', NULL, 'open', 'producer_prices_regional.CAFF: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'CAFR', NULL, 'open', 'producer_prices_regional.CAFR: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'CAMF', NULL, 'open', 'producer_prices_regional.CAMF: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'CAMR', NULL, 'open', 'producer_prices_regional.CAMR: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'CATA', NULL, 'open', 'producer_prices_regional.CATA: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'CERE', NULL, 'open', 'producer_prices_regional.CERE: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'CITR', NULL, 'open', 'producer_prices_regional.CITR: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'MAIZ', NULL, 'open', 'producer_prices_regional.MAIZ: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'DCOH', NULL, 'open', 'producer_prices_regional.DCOH: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'DCOL', NULL, 'open', 'producer_prices_regional.DCOL: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'DCOW', NULL, 'open', 'producer_prices_regional.DCOW: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'DWHE', NULL, 'open', 'producer_prices_regional.DWHE: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'FLOW', NULL, 'open', 'producer_prices_regional.FLOW: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'FODD', NULL, 'open', 'producer_prices_regional.FODD: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'GRAE', NULL, 'open', 'producer_prices_regional.GRAE: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'GRAI', NULL, 'open', 'producer_prices_regional.GRAI: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'GRAS', NULL, 'open', 'producer_prices_regional.GRAS: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'HEIF', NULL, 'open', 'producer_prices_regional.HEIF: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'HEIH', NULL, 'open', 'producer_prices_regional.HEIH: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'HEIL', NULL, 'open', 'producer_prices_regional.HEIL: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'HEIR', NULL, 'open', 'producer_prices_regional.HEIR: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'HENS', NULL, 'open', 'producer_prices_regional.HENS: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'MAIF', NULL, 'open', 'producer_prices_regional.MAIF: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'NURS', NULL, 'open', 'producer_prices_regional.NURS: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'OANI', NULL, 'open', 'producer_prices_regional.OANI: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'OAR1', NULL, 'open', 'producer_prices_regional.OAR1: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'OATS', NULL, 'open', 'producer_prices_regional.OATS: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'OCER', NULL, 'open', 'producer_prices_regional.OCER: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'OCRO', NULL, 'open', 'producer_prices_regional.OCRO: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'OFAR', NULL, 'open', 'producer_prices_regional.OFAR: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'OFRU', NULL, 'open', 'producer_prices_regional.OFRU: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'OILS', NULL, 'open', 'producer_prices_regional.OILS: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'OIND', NULL, 'open', 'producer_prices_regional.OIND: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'OLIV', NULL, 'open', 'producer_prices_regional.OLIV: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'OOIL', NULL, 'open', 'producer_prices_regional.OOIL: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'OVEG', NULL, 'open', 'producer_prices_regional.OVEG: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'PARI', NULL, 'open', 'producer_prices_regional.PARI: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'PERM', NULL, 'open', 'producer_prices_regional.PERM: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'PIGF', NULL, 'open', 'producer_prices_regional.PIGF: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'PKPL', NULL, 'open', 'producer_prices_regional.PKPL: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'POTA', NULL, 'open', 'producer_prices_regional.POTA: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'POUF', NULL, 'open', 'producer_prices_regional.POUF: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'PULS', NULL, 'open', 'producer_prices_regional.PULS: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'RAPE', NULL, 'open', 'producer_prices_regional.RAPE: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'ROOF', NULL, 'open', 'producer_prices_regional.ROOF: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'RUMI', NULL, 'open', 'producer_prices_regional.RUMI: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'RYEM', NULL, 'open', 'producer_prices_regional.RYEM: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'SCOW', NULL, 'open', 'producer_prices_regional.SCOW: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'SHGF', NULL, 'open', 'producer_prices_regional.SHGF: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'SHGM', NULL, 'open', 'producer_prices_regional.SHGM: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'SOWS', NULL, 'open', 'producer_prices_regional.SOWS: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'SOYA', NULL, 'open', 'producer_prices_regional.SOYA: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'SUGB', NULL, 'open', 'producer_prices_regional.SUGB: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'SUNF', NULL, 'open', 'producer_prices_regional.SUNF: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'SWHE', NULL, 'open', 'producer_prices_regional.SWHE: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'TABO', NULL, 'open', 'producer_prices_regional.TABO: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'TAGR', NULL, 'open', 'producer_prices_regional.TAGR: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'TEXT', NULL, 'open', 'producer_prices_regional.TEXT: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'TOBA', NULL, 'open', 'producer_prices_regional.TOBA: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'TOMA', NULL, 'open', 'producer_prices_regional.TOMA: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'TWIN', NULL, 'open', 'producer_prices_regional.TWIN: EUR/t as CAPRI''s MPRI, to be confirmed per column'),
  ('sup_producer_prices_regional', 'UAAR', NULL, 'open', 'producer_prices_regional.UAAR: EUR/t as CAPRI''s MPRI, to be confirmed per column');

-- file: capri_data/2017/supply/ms_farm_balance_2017.csv
CREATE TABLE sup_ms_farm_balance_2017 (
    ms VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    grof DOUBLE NOT NULL,
    sedf DOUBLE NOT NULL,
    losf DOUBLE NOT NULL,
    PRIMARY KEY (ms, product)
);
COMMENT ON TABLE sup_ms_farm_balance_2017 IS 'CAPRI''s member states'' farm balance of its outputs (O) at "CUR" (the base year): gross production, seed and losses on farm, sim_ini_21730''s DATA(MS, GROF | SEDF | LOSF, O, "BAS"); a final product''s seed and losses at the solution are in proportion to its production at "CUR" (reports/sol_simy.gms l. 1889-1898), a member state''s accounts at producer prices (income I2c, capri_mod/income/eaa_ms.py). (tools/build/build_ms_farm_balance.py)';
INSERT INTO value_units VALUES
  ('sup_ms_farm_balance_2017', 'grof', 'U_1000t', 'capri', 'CAPRI DATA(MS, "GROF", O, "BAS"): 1000 t (1000 head for the young animals, EUR million for the value items)'),
  ('sup_ms_farm_balance_2017', 'sedf', 'U_1000t', 'capri', 'CAPRI DATA(MS, "SEDF", O, "BAS"): as grof; 0 where CAPRI''s data have none'),
  ('sup_ms_farm_balance_2017', 'losf', 'U_1000t', 'capri', 'CAPRI DATA(MS, "LOSF", O, "BAS"): as grof; 0 where CAPRI''s data have none');

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/ms_farm_balance_2030.csv
CREATE TABLE sup_ms_farm_balance_2030 (
    ms VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    grof DOUBLE NOT NULL,
    sedf DOUBLE NOT NULL,
    losf DOUBLE NOT NULL,
    PRIMARY KEY (ms, product)
);
COMMENT ON TABLE sup_ms_farm_balance_2030 IS 'CAPRI''s member states'' farm balance of its outputs (O) at "CUR" (2030): gross production, seed and losses on farm, sim_ini_21730''s DATA(MS, GROF | SEDF | LOSF, O, "Y"); a final product''s seed and losses at the solution are in proportion to its production at "CUR" (reports/sol_simy.gms l. 1889-1898), a member state''s accounts at producer prices (income I2c, capri_mod/income/eaa_ms.py). (tools/build/build_ms_farm_balance.py)';
INSERT INTO value_units VALUES
  ('sup_ms_farm_balance_2030', 'grof', 'U_1000t', 'capri', 'CAPRI DATA(MS, "GROF", O, "Y"): 1000 t (1000 head for the young animals, EUR million for the value items)'),
  ('sup_ms_farm_balance_2030', 'sedf', 'U_1000t', 'capri', 'CAPRI DATA(MS, "SEDF", O, "Y"): as grof; 0 where CAPRI''s data have none'),
  ('sup_ms_farm_balance_2030', 'losf', 'U_1000t', 'capri', 'CAPRI DATA(MS, "LOSF", O, "Y"): as grof; 0 where CAPRI''s data have none');

-- file: capri_data/2017/supply/ms_unit_values_2017.csv
CREATE TABLE sup_ms_unit_values_2017 (
    ms VARCHAR NOT NULL,
    item VARCHAR NOT NULL,
    uvag DOUBLE,
    uvap DOUBLE,
    uvab DOUBLE,
    PRIMARY KEY (ms, item)
);
COMMENT ON TABLE sup_ms_unit_values_2017 IS 'CAPRI''s member states'' unit values of its items (IO) in the base year in the gross account, at producer and at basic prices, sim_ini_21730''s DATA(MS, UVAG | UVAP | UVAB, IO, "BAS"), empty where CAPRI''s data have none; the manure''s value in an animal''s other outputs (income I2c, capri_mod/income/eaa.py _other_output_parts). (tools/build/build_ms_farm_balance.py)';
INSERT INTO value_units VALUES
  ('sup_ms_unit_values_2017', 'uvag', 'U_EuPerTon', 'capri', 'CAPRI DATA(MS, "UVAG", IO, "BAS"): EUR per t (per head for the young animals) in the base year''s money'),
  ('sup_ms_unit_values_2017', 'uvap', 'U_EuPerTon', 'capri', 'CAPRI DATA(MS, "UVAP", IO, "BAS"): as uvag'),
  ('sup_ms_unit_values_2017', 'uvab', 'U_EuPerTon', 'capri', 'CAPRI DATA(MS, "UVAB", IO, "BAS"): as uvag');

-- file: capri_data/2017/supply/young_animals_2017.csv
CREATE TABLE sup_young_animals_2017 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    category VARCHAR NOT NULL CHECK (category IN ('calves', 'young', 'cows', 'piglets', 'lambs')),
    base_net_export DOUBLE NOT NULL,
    value_eur_head DOUBLE NOT NULL,
    PRIMARY KEY (region, category)
);
COMMENT ON TABLE sup_young_animals_2017 IS 'CAPRI''s young-animal balances per model region (supply_model.gms INPANI_), calves and young cattle pooled across the sexes (the model''s default): base net export and CAPRI''s national unit value (UVAG); the coefficients in young_animals_2017_coef.csv (tools/build/build_young_animals.py; young_animals_2017.json until 31 October 2026; capri_mod/data/nested_tables.py)';
INSERT INTO value_units VALUES
  ('sup_young_animals_2017', 'base_net_export', NULL, 'open', 'young_animals_2017.base_net_export: 1000 head (the builder; no unit code in the catalogue)'),
  ('sup_young_animals_2017', 'value_eur_head', NULL, 'open', 'young_animals_2017.value_eur_head: EUR per head (the builder; no unit code in the catalogue)');

-- file: capri_data/2017/supply/young_animals_2017_coef.csv
CREATE TABLE sup_young_animals_2017_coef (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    category VARCHAR NOT NULL CHECK (category IN ('calves', 'young', 'cows', 'piglets', 'lambs')),
    side VARCHAR NOT NULL CHECK (side IN ('produce', 'use')),
    activity VARCHAR NOT NULL REFERENCES model_activities (code),
    coefficient DOUBLE NOT NULL,
    PRIMARY KEY (region, category, side, activity)
);
COMMENT ON TABLE sup_young_animals_2017_coef IS 'young animals produced or used per model head of an activity (CAPRI''s YCAM..YPIG outputs, ICAM..IPIG inputs per 1000 head, LEVL weights, per model head) in the pooled balances of young_animals_2017.csv (tools/build/build_young_animals.py)';
INSERT INTO value_units VALUES
  ('sup_young_animals_2017_coef', 'coefficient', 'U_HdPerHd', 'builder', 'young_animals_2017_coef.coefficient: head per head (the builder)');

-- file: capri_data/2017/supply/young_animals_by_sex_2017.csv
CREATE TABLE sup_young_animals_by_sex_2017 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    category VARCHAR NOT NULL CHECK (category IN ('calves_m', 'calves_f', 'young_m', 'young_f', 'cows', 'piglets', 'lambs')),
    base_net_export DOUBLE NOT NULL,
    value_eur_head DOUBLE NOT NULL,
    PRIMARY KEY (region, category)
);
COMMENT ON TABLE sup_young_animals_by_sex_2017 IS 'CAPRI''s young-animal balances per model region and sex (INPANI_), read instead of young_animals_2017.csv only with the cattle member splits on (KNOWN_ISSUES K65); the coefficients in young_animals_by_sex_2017_coef.csv (tools/build/build_young_animals.py; young_animals_by_sex_2017.json until 31 October 2026)';
INSERT INTO value_units VALUES
  ('sup_young_animals_by_sex_2017', 'base_net_export', NULL, 'open', 'young_animals_by_sex_2017.base_net_export: 1000 head (the builder; no unit code in the catalogue)'),
  ('sup_young_animals_by_sex_2017', 'value_eur_head', NULL, 'open', 'young_animals_by_sex_2017.value_eur_head: EUR per head (the builder; no unit code in the catalogue)');

-- file: capri_data/2017/supply/young_animals_by_sex_2017_coef.csv
CREATE TABLE sup_young_animals_by_sex_2017_coef (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    category VARCHAR NOT NULL CHECK (category IN ('calves_m', 'calves_f', 'young_m', 'young_f', 'cows', 'piglets', 'lambs')),
    side VARCHAR NOT NULL CHECK (side IN ('produce', 'use')),
    activity VARCHAR NOT NULL REFERENCES model_activities (code),
    coefficient DOUBLE NOT NULL,
    PRIMARY KEY (region, category, side, activity)
);
COMMENT ON TABLE sup_young_animals_by_sex_2017_coef IS 'young animals produced or used per model head of an activity in the per-sex balances of young_animals_by_sex_2017.csv (tools/build/build_young_animals.py)';
INSERT INTO value_units VALUES
  ('sup_young_animals_by_sex_2017_coef', 'coefficient', 'U_HdPerHd', 'builder', 'young_animals_by_sex_2017_coef.coefficient: head per head (the builder)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/young_animals_2030.csv
CREATE TABLE sup_young_animals_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    category VARCHAR NOT NULL CHECK (category IN ('calves', 'young', 'cows', 'piglets', 'lambs')),
    base_net_export DOUBLE NOT NULL,
    value_eur_head DOUBLE NOT NULL,
    PRIMARY KEY (region, category)
);
COMMENT ON TABLE sup_young_animals_2030 IS 'CAPRI''s young-animal balances per model region at its 2030 calibration point, calves and young cattle pooled across the sexes (the cattle member splits off): the base net export at the model''s 2030 base heads (CAPRI''s 2030 flows) and the 2017 unit value (the projection layer applies the 2030 / 2017 ratio); the coefficients in young_animals_2030_coef.csv. Read at the 2030 market year (supply_module.young_animal_table; CAPRI''s INPANI_ takes DATA(.., "Y"), KNOWN_ISSUES K178; tools/build/build_young_animals_2030.py)';
INSERT INTO value_units VALUES
  ('sup_young_animals_2030', 'base_net_export', NULL, 'open', 'young_animals_2030.base_net_export: 1000 head (the builder; no unit code in the catalogue)'),
  ('sup_young_animals_2030', 'value_eur_head', NULL, 'open', 'young_animals_2030.value_eur_head: EUR per head, 2017 (the builder; no unit code in the catalogue)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/young_animals_2030_coef.csv
CREATE TABLE sup_young_animals_2030_coef (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    category VARCHAR NOT NULL CHECK (category IN ('calves', 'young', 'cows', 'piglets', 'lambs')),
    side VARCHAR NOT NULL CHECK (side IN ('produce', 'use')),
    activity VARCHAR NOT NULL REFERENCES model_activities (code),
    coefficient DOUBLE NOT NULL,
    PRIMARY KEY (region, category, side, activity)
);
COMMENT ON TABLE sup_young_animals_2030_coef IS 'young animals produced or used per model head of an activity at CAPRI''s 2030 calibration point (sim_ini_21730''s DATA at "Y", LEVL x coefficient / 1000 over the model''s 2030 base heads), the balances of young_animals_2030.csv (tools/build/build_young_animals_2030.py, KNOWN_ISSUES K178)';
INSERT INTO value_units VALUES
  ('sup_young_animals_2030_coef', 'coefficient', 'U_HdPerHd', 'builder', 'young_animals_2030_coef.coefficient: head per head (the builder)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/young_animals_by_sex_2030.csv
CREATE TABLE sup_young_animals_by_sex_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    category VARCHAR NOT NULL CHECK (category IN ('calves_m', 'calves_f', 'young_m', 'young_f', 'cows', 'piglets', 'lambs')),
    base_net_export DOUBLE NOT NULL,
    value_eur_head DOUBLE NOT NULL,
    PRIMARY KEY (region, category)
);
COMMENT ON TABLE sup_young_animals_by_sex_2030 IS 'CAPRI''s young-animal balances per model region at its 2030 calibration point, per sex (the default, the cattle member splits on): the base net export at the model''s 2030 base heads (CAPRI''s 2030 flows) and the 2017 unit value (the projection layer applies the 2030 / 2017 ratio); the coefficients in young_animals_by_sex_2030_coef.csv. Read at the 2030 market year (supply_module.young_animal_table; CAPRI''s INPANI_ takes DATA(.., "Y"), KNOWN_ISSUES K178; tools/build/build_young_animals_2030.py)';
INSERT INTO value_units VALUES
  ('sup_young_animals_by_sex_2030', 'base_net_export', NULL, 'open', 'young_animals_by_sex_2030.base_net_export: 1000 head (the builder; no unit code in the catalogue)'),
  ('sup_young_animals_by_sex_2030', 'value_eur_head', NULL, 'open', 'young_animals_by_sex_2030.value_eur_head: EUR per head, 2017 (the builder; no unit code in the catalogue)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/young_animals_by_sex_2030_coef.csv
CREATE TABLE sup_young_animals_by_sex_2030_coef (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    category VARCHAR NOT NULL CHECK (category IN ('calves_m', 'calves_f', 'young_m', 'young_f', 'cows', 'piglets', 'lambs')),
    side VARCHAR NOT NULL CHECK (side IN ('produce', 'use')),
    activity VARCHAR NOT NULL REFERENCES model_activities (code),
    coefficient DOUBLE NOT NULL,
    PRIMARY KEY (region, category, side, activity)
);
COMMENT ON TABLE sup_young_animals_by_sex_2030_coef IS 'young animals produced or used per model head of an activity at CAPRI''s 2030 calibration point (sim_ini_21730''s DATA at "Y", LEVL x coefficient / 1000 over the model''s 2030 base heads), the balances of young_animals_by_sex_2030.csv (tools/build/build_young_animals_2030.py, KNOWN_ISSUES K178)';
INSERT INTO value_units VALUES
  ('sup_young_animals_by_sex_2030_coef', 'coefficient', 'U_HdPerHd', 'builder', 'young_animals_by_sex_2030_coef.coefficient: head per head (the builder)');

-- file: capri_data/2017/supply/biofuel_resids_params.csv
CREATE TABLE sup_biofuel_resids_params (
    symbol VARCHAR NOT NULL CHECK (symbol IN ('p_residYield', 'p_newEnergyCropYield', 'p_secgConv')),
    item VARCHAR NOT NULL,   -- the activity (p_residYield), the member state or REST (p_newEnergyCropYield), the biofuel (p_secgConv)
    value DOUBLE NOT NULL CHECK (value > 0),
    PRIMARY KEY (symbol, item)
);
COMMENT ON TABLE sup_biofuel_resids_params IS 'CAPRI''s literal parameters of biofuel/resids.gms, star 3.0: p_residYield (l. 24-35, the crop residues'' yield relative to the main yield, dry weight), p_newEnergyCropYield (l. 49-57, the new energy crops'' biomass yield per member state, REST for the others), p_secgConv (l. 64-67, biomass to second-generation biofuel); tools/build/build_resids_params.py; read by capri_mod/projection/equations/load_base_data_and_trends.py (ResidsParams)';
INSERT INTO value_units VALUES ('sup_biofuel_resids_params', 'value', NULL, 'open', 'three parameters in one column: p_residYield a ratio (CAPRI: relative to main yield, dry weight); p_newEnergyCropYield and p_secgConv without a unit stated in CAPRI''s file');

-- file: capri_data/2017/supply/livestock_input_cost.csv
CREATE TABLE sup_livestock_input_cost (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    item VARCHAR NOT NULL,
    eur_head DOUBLE NOT NULL CHECK (eur_head >= 0),
    PRIMARY KEY (region, animal, item)
);
COMMENT ON TABLE sup_livestock_input_cost IS 'The animals'' input costs per model head in CAPRI''s objective form (register DEP-13 step 3), CAPREG''s 2017 data: per input of IobjCont (sets.gms l. 5059-5067) DATA(r, act, I, "Y") x the member state''s UVAP / 1000 (-p_linObjeCont, capmod/define_objc.gms l. 39-44); YOUNG the young animals bought and FEED the feeds at the region''s UVAG (TOIN''s other parts, reports/calc_inc_indic.gms l. 34-37); LEVL x value over CAPRI''s activities of the model animal over the model''s heads';
INSERT INTO value_units VALUES
  ('sup_livestock_input_cost', 'eur_head', 'U_EuPerHd', 'capri', 'CAPREG 2017 DATA2 at "Y" x UVAP (inputs) or UVAG (YOUNG, FEED) / 1000, LEVL-weighted, over the model''s 2017 heads');

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/crop_inputs_2030.csv
CREATE TABLE sup_crop_inputs_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    activity VARCHAR NOT NULL REFERENCES model_activities (code),
    item VARCHAR NOT NULL,
    eur_ha DOUBLE NOT NULL CHECK (eur_ha >= 0),
    PRIMARY KEY (region, activity, item)
);
COMMENT ON TABLE sup_crop_inputs_2030 IS 'The crops'' directly yield-dependent inputs at CAPRI''s 2030 simulation year, item by item (income I2): sim_ini_21730 DATA(BAS, I) x (1 - f + f G) (capmod/define_inputs.gms l. 108-112, before TF_I) x UVAG(MS, I, 2030) = UVAG(BAS) x p_infl^(2030 - BAS) / 1000 over the crop''s inputs (PACT_TO_I), CAPRI''s 2030 money (the model deflates), CAPRI''s 2030 level-weighted where a model crop sums CAPRI activities; the items sum to input_coefs_2030.csv''s iy_uvag_eur_ha (tools/build/build_input_coefs_2030.py)';
INSERT INTO value_units VALUES
  ('sup_crop_inputs_2030', 'eur_ha', 'U_EuPerHa', 'capri', 'sim_ini_21730 DATA at BAS, the crop''s yield growth G, p_inputDemandFactor f (inputs/yieldIY.gms), UVAG(MS, I, BAS) x p_infl^13 / 1000, LEVL(2030)-weighted');

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/livestock_input_cost_2030.csv
CREATE TABLE sup_livestock_input_cost_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    item VARCHAR NOT NULL,
    eur_head DOUBLE NOT NULL CHECK (eur_head >= 0),
    PRIMARY KEY (region, animal, item)
);
COMMENT ON TABLE sup_livestock_input_cost_2030 IS 'The animals'' inputs of IobjCont per model head at CAPRI''s 2030 simulation start (sim_ini_21730): DATA(BAS) x (1 - f + f G) (capmod/define_inputs.gms l. 107-112, before TF_I) x the member state''s UVAP(2030) = UVAP(BAS) x p_infl^(2030 - BAS), CAPRI''s 2030 money (the model deflates), over the model''s 2030 base heads (register DEP-13 step 3)';
INSERT INTO value_units VALUES
  ('sup_livestock_input_cost_2030', 'eur_head', 'U_EuPerHd', 'capri', 'sim_ini_21730 DATA at BAS, the main output''s yield growth, p_inputDemandFactor, UVAP(BAS) x p_infl^13 / 1000, LEVL(2030)-weighted, over the model''s 2030 heads');

-- The pesticide module (register DEP-51; tools/build/build_pesticides_2017.py, build_pesticide_calibration_2030.py)

-- file: capri_data/2017/supply/pesticides_2017.csv
CREATE TABLE sup_pesticides_2017 (
    region VARCHAR NOT NULL REFERENCES capri_rall (code),
    activity VARCHAR NOT NULL REFERENCES capri_pact (code),
    item VARCHAR NOT NULL REFERENCES capri_pestsagg (code),
    g_ha DOUBLE NOT NULL CHECK (g_ha > 0),
    PRIMARY KEY (region, activity, item)
);
COMMENT ON TABLE sup_pesticides_2017 IS 'CAPREG''s 2017 applications of the five pesticide aggregates per region (CAPREG''s regions, member states and NUTS 1 included) and crop: DATA(region, crop, PESTOF..PESTOO, "Y") of capreg/res_17<CC>.gdx, the nonzero cells; the simulation year takes them as they are (CAPTRD projects no pesticide item)';
INSERT INTO value_units VALUES
  ('sup_pesticides_2017', 'g_ha', 'U_gPerHa', 'capri', 'CAPREG DATA(region, crop, pestoAgg, "Y"), g per ha (supply/cal_pesti.gms l. 28-31 converts g/ha to kg/ha)');

-- file: capri_data/2017/supply/pesticide_prices_2017.csv
CREATE TABLE sup_pesticide_prices_2017 (
    region VARCHAR NOT NULL REFERENCES capri_rall (code),
    item VARCHAR NOT NULL REFERENCES capri_pestsagg (code),
    uvag DOUBLE NOT NULL CHECK (uvag > 0),
    uvab DOUBLE CHECK (uvab > 0),
    PRIMARY KEY (region, item)
);
COMMENT ON TABLE sup_pesticide_prices_2017 IS 'CAPREG''s 2017 unit values of the five pesticide aggregates: DATA(region, "UVAG" | "UVAB", PESTOF..PESTOO, "Y") of capreg/res_17<CC>.gdx; uvab empty where CAPREG has none';
INSERT INTO value_units VALUES
  ('sup_pesticide_prices_2017', 'uvag', 'U_EuPerKg', 'capri', 'CAPREG DATA(region, "UVAG", pestoAgg, "Y"), EUR per kg in the base year''s money (supply/cal_pesti.gms l. 239: "Euro/kg for pesticides")'),
  ('sup_pesticide_prices_2017', 'uvab', 'U_EuPerKg', 'capri', 'CAPREG DATA(region, "UVAB", pestoAgg, "Y"), EUR per kg in the base year''s money');

-- file: capri_data/2017/supply/pesticide_max_damage_2017.csv
CREATE TABLE sup_pesticide_max_damage_2017 (
    region VARCHAR NOT NULL REFERENCES capri_rall (code),
    activity VARCHAR NOT NULL REFERENCES capri_pact (code),
    item VARCHAR NOT NULL REFERENCES capri_pestsagg (code),
    technology VARCHAR NOT NULL CHECK (technology IN ('T', 'T1', 'T2')),
    max_damage DOUBLE NOT NULL CHECK (max_damage > 0 AND max_damage < 1),
    PRIMARY KEY (region, activity, item, technology)
);
COMMENT ON TABLE sup_pesticide_max_damage_2017 IS 'CAPREG''s maximum yield damage without the pesticide aggregate, p_pestPar(region, crop, aggregate, technology, "maxDamage") of capreg/pmppar_17<CC>.gdx (loaded by capmod/create_sim_ini_gdx.gms l. 400-410; CAPREG builds it from JKI''s priors, inputs/pest_cor.gms, not ported), the nonzero cells';
INSERT INTO value_units VALUES
  ('sup_pesticide_max_damage_2017', 'max_damage', 'U_ratio', 'capri', 'p_pestPar(..., "maxDamage"): the share of the yield lost without the aggregate');

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/pesticide_margins_2030.csv
CREATE TABLE sup_pesticide_margins_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    activity VARCHAR NOT NULL REFERENCES capri_pact (code),
    technology VARCHAR NOT NULL CHECK (technology IN ('T', 'T1', 'T2')),
    no_damage_yld DOUBLE NOT NULL CHECK (no_damage_yld >= 0),
    marg_cost_nitf DOUBLE NOT NULL,
    marg_cost_phof DOUBLE NOT NULL,
    marg_cost_potf DOUBLE NOT NULL,
    marg_cost_ferc DOUBLE NOT NULL,
    negative_margin INTEGER NOT NULL CHECK (negative_margin IN (0, 1)),
    PRIMARY KEY (region, activity, technology)
);
COMMENT ON TABLE sup_pesticide_margins_2030 IS 'CAPRI''s pesticide calibration at 2030 (supply/cal_pesti.gms, ported in capri_mod/supply/equations/cal_pesti.py), per regional unit, crop and technology: the yield''s value without damage, p_pestPar(..., "yild", A, "NoDamageYld"), and the marginal fertiliser cost of the avoided yield loss per nutrient and in total, p_pestPar(..., NITF | PHOF | POTF | FERC, A, "margCostYld"); negative_margin 1 where CAPRI''s p_negMargWoPesti is set (the price-damage ratio is not defined there)';
INSERT INTO value_units VALUES
  ('sup_pesticide_margins_2030', 'no_damage_yld', 'U_EuPerHa', 'capri', 'p_pestPar(..., "yild", A, "NoDamageYld"), EUR per ha in CAPRI''s 2030 money (cal_pesti.gms l. 163: [kg/ha x Euro/t] x .001)'),
  ('sup_pesticide_margins_2030', 'marg_cost_nitf', 'U_EuPerHa', 'capri', 'p_pestPar(..., "NITF", A, "margCostYld"), EUR per ha (cal_pesti.gms l. 216-222)'),
  ('sup_pesticide_margins_2030', 'marg_cost_phof', 'U_EuPerHa', 'capri', 'p_pestPar(..., "PHOF", A, "margCostYld"), EUR per ha'),
  ('sup_pesticide_margins_2030', 'marg_cost_potf', 'U_EuPerHa', 'capri', 'p_pestPar(..., "POTF", A, "margCostYld"), EUR per ha'),
  ('sup_pesticide_margins_2030', 'marg_cost_ferc', 'U_EuPerHa', 'capri', 'p_pestPar(..., "FERC", A, "margCostYld"), the nutrients'' sum, EUR per ha'),
  ('sup_pesticide_margins_2030', 'negative_margin', 'U_1unit', 'builder', 'a flag: 1 where p_negMargWoPesti is set');

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/pesticide_par_2030.csv
CREATE TABLE sup_pesticide_par_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    activity VARCHAR NOT NULL REFERENCES capri_pact (code),
    item VARCHAR NOT NULL CHECK (item IN ('PESTOF', 'PESTOH', 'PESTOI', 'PESTOG', 'PESTOO', 'YILD')),
    technology VARCHAR NOT NULL CHECK (technology IN ('T', 'T1', 'T2')),
    appl_per_ha DOUBLE CHECK (appl_per_ha > 0),
    max_damage DOUBLE CHECK (max_damage > 0 AND max_damage < 1),
    uvag DOUBLE CHECK (uvag > 0),
    price_damage_ratio DOUBLE CHECK (price_damage_ratio >= 0),
    slop_fudg DOUBLE CHECK (slop_fudg >= 0),
    endogenous_start DOUBLE CHECK (endogenous_start IN (0, 1)),
    slop_lin DOUBLE CHECK (slop_lin >= 0),
    slop_expo DOUBLE CHECK (slop_expo >= 0),
    expon DOUBLE CHECK (expon = 0 OR (expon > 1 AND expon <= 10)),
    endogenous DOUBLE CHECK (endogenous IN (0, 1)),
    power_infes DOUBLE CHECK (power_infes IN (0, 1)),
    cur_damage DOUBLE,
    no_damage_fac DOUBLE CHECK (no_damage_fac > 0),
    appl_cal DOUBLE CHECK (appl_cal >= 0),
    appl_choke DOUBLE CHECK (appl_choke >= 0),
    yld_pest_fac_cal DOUBLE CHECK (yld_pest_fac_cal > 0),
    PRIMARY KEY (region, activity, item, technology),
    CHECK ((item = 'YILD') = (appl_per_ha IS NULL)),
    CHECK ((item = 'YILD') = (no_damage_fac IS NOT NULL))
);
COMMENT ON TABLE sup_pesticide_par_2030 IS 'CAPRI''s pesticide calibration at 2030, p_pestPar(region, crop, item, technology, ...) (supply/cal_pesti.gms, 5_aggregates stage, ported in capri_mod/supply/equations/cal_pesti.py and pesti_test.py), per regional unit, crop, aggregate and technology: the application per ha, maxDamage, the unit value, the price-damage ratio, the damage function''s terms (slopFudg, SlopLin, SlopExpo, Expon), whether the cell is endogenous, CAPRI''s powerInfes and curDamage, and CAPRI''s test of the calibration (m_pestiTest: the application at the calibration and the choke point); on the item YILD the yield factor without damage NoDamageFac and the yield factor at the calibration (the other columns empty there)';
INSERT INTO value_units VALUES
  ('sup_pesticide_par_2030', 'appl_per_ha', 'U_kgperha', 'capri', 'p_pestPar(..., "ApplPerHa"): DATA(..., "Y") x .001 x (1 + p_technFact), kg per ha (cal_pesti.gms l. 28-31)'),
  ('sup_pesticide_par_2030', 'max_damage', 'U_ratio', 'capri', 'p_pestPar(..., "maxDamage"), the share of the yield lost without the aggregate'),
  ('sup_pesticide_par_2030', 'uvag', 'U_EuPerKg', 'capri', 'DATA(region, "UVAG", pestoAgg, "Y"): the member state''s base value x CAPRI''s inflation to 2030 (inflation_and_trend_interpolation.gms l. 71-72), EUR per kg (cal_pesti.gms l. 239)'),
  ('sup_pesticide_par_2030', 'price_damage_ratio', 'U_haPerKg', 'capri', 'p_pestPar(..., "priceDamagRatio"): UVAG over the avoided maximum damage in EUR per ha (cal_pesti.gms l. 239-250; [ha/kg], l. 262-263)'),
  ('sup_pesticide_par_2030', 'slop_fudg', 'U_haPerKg', 'capri', 'p_pestPar(..., "slopFudg"), the linear damage function''s slope in its smooth max (cal_pesti.gms l. 262-272)'),
  ('sup_pesticide_par_2030', 'endogenous_start', 'U_1unit', 'builder', 'a flag: 1 where the cell starts as endogenous in the calibration (cal_pesti.gms l. 262-272: 0 where slopFudg is below the price-damage ratio)'),
  ('sup_pesticide_par_2030', 'slop_lin', 'U_haPerKg', 'capri', 'p_pestPar(..., "SlopLin"), the damage function''s linear slope (cal_pesti.gms l. 401, 405-410, 502-503)'),
  ('sup_pesticide_par_2030', 'slop_expo', NULL, 'open', 'p_pestPar(..., "SlopExpo"), the power term''s coefficient (cal_pesti.gms l. 402, 405-410): (ha per kg) to the power Expon, no catalogue unit'),
  ('sup_pesticide_par_2030', 'expon', 'U_ratio', 'capri', 'p_pestPar(..., "Expon"), the power term''s exponent, in (1.1, 10] or 0 for the linear form (cal_pesti.gms l. 315-317, 490)'),
  ('sup_pesticide_par_2030', 'endogenous', 'U_1unit', 'builder', 'a flag: 1 where the application is a variable of the supply model'),
  ('sup_pesticide_par_2030', 'power_infes', 'U_1unit', 'capri', 'p_pestPar(..., "powerInfes"), a flag (cal_pesti.gms l. 360)'),
  ('sup_pesticide_par_2030', 'cur_damage', 'U_ratio', 'capri', 'p_pestPar(..., "curDamage"): maxDamage x the damage function at the application (cal_pesti.gms l. 505-508)'),
  ('sup_pesticide_par_2030', 'no_damage_fac', 'U_ratio', 'capri', 'p_pestPar(..., "yild", A, "NoDamageFac") = 1 + the crop''s total curDamage (cal_pesti.gms l. 512)'),
  ('sup_pesticide_par_2030', 'appl_cal', 'U_kgperha', 'builder', 'CAPRI''s test of the calibration (m_pestiTest): the application the farmer chooses at the calibration point (ApplPerHaCal), kg per ha'),
  ('sup_pesticide_par_2030', 'appl_choke', 'U_kgperha', 'builder', 'CAPRI''s test of the calibration: the application at the price that would end the use at the prior elasticity (ApplPerHa2), kg per ha'),
  ('sup_pesticide_par_2030', 'yld_pest_fac_cal', 'U_ratio', 'builder', 'the yield factor at appl_cal (CAPRI flags it where it is off 1 by more than 1e-4)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/necr_2030.csv
CREATE TABLE sup_necr_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    levl_kha DOUBLE NOT NULL CHECK (levl_kha > 0),
    yield DOUBLE NOT NULL CHECK (yield > 0),
    PRIMARY KEY (region)
);
COMMENT ON TABLE sup_necr_2030 IS 'CAPRI''s new energy crops (NECR, a fixed crop activity of MFCACT, sets.gms l. 131-143) at its 2030 simulation start per regional unit: the level and the output OCRO per ha, sim_ini_21730''s DATA(RU, "NECR", "LEVL" | "OCRO", "Y"), the trend projection''s (no base-year level in CAPREG); the units with a level (tools/build/build_necr_2030.py; capri_mod/projection/projection_module.py DATA_NECR_Y)';
INSERT INTO value_units VALUES
  ('sup_necr_2030', 'levl_kha', 'U_1000ha', 'capri', 'DATA(RU, "NECR", "LEVL", "Y")'),
  ('sup_necr_2030', 'yield', 'U_ValueUnitPerHa', 'builder', 'DATA(RU, "NECR", "OCRO", "Y") / 1000, the unit of the model''s yields of the value-measured crops (yields.csv OCRO)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/onfarm_share_2030.csv
CREATE TABLE sup_onfarm_share_2030 (
    ms VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    onfarm_share DOUBLE NOT NULL CHECK (onfarm_share >= 0),
    PRIMARY KEY (ms, product)
);
COMMENT ON TABLE sup_onfarm_share_2030 IS 'CAPRI''s on-farm share of each output per member state, p_onFarmShare (supply/pmp.gms l. 41-49, supply/def_start_value_and_data.gms l. 27-35): (SEDF + SEDM + LOSF) / GROF of sim_ini_21730''s DATA at "TRD", else at "Y" (CAPRI''s "CUR" at 2030: capmod/inflation_and_trend_interpolation.gms l. 153-154), for CAPRI''s outputs with a production but straw (its region''s rule: straw_balance). Above 1 where seed and losses exceed the production (CAPRI''s NEG_OUTPUT, whose crops its simulation fixes, supply/prep_sim.gms l. 338-349). The supply sells the rest (SUPBAL_ x (1 - p_onFarmShare), LINEAR_ at UVAG; capri_mod/supply/regional_supply/net_revenues.py, KNOWN_ISSUES K265); a fodder crop''s output is valued at UVAG(FODDO) = PSHW x (1 - p_onFarmShare) (reports/sol_simy.gms l. 753; capri_mod/income/income_module.py crop_fodder_output; K213). (tools/build/build_onfarm_share.py)';
INSERT INTO value_units VALUES
  ('sup_onfarm_share_2030', 'onfarm_share', 'U_ratio', 'builder', 'share of the production (SEDF + SEDM + LOSF over GROF, both in 1000 t; the builder)');

-- file: capri_data/2017/supply/onfarm_share_2017.csv
CREATE TABLE sup_onfarm_share_2017 (
    ms VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    onfarm_share DOUBLE NOT NULL CHECK (onfarm_share >= 0),
    PRIMARY KEY (ms, product)
);
COMMENT ON TABLE sup_onfarm_share_2017 IS 'CAPRI''s on-farm share of each output per member state, p_onFarmShare (supply/pmp.gms l. 41-49, supply/def_start_value_and_data.gms l. 27-35): (SEDF + SEDM + LOSF) / GROF of sim_ini_21730''s DATA at "BAS" (the base year''s PMP calibration, supply/pmp.gms l. 33), for CAPRI''s outputs with a production but straw (its region''s rule: straw_balance). Above 1 where seed and losses exceed the production (CAPRI''s NEG_OUTPUT, whose crops its simulation fixes, supply/prep_sim.gms l. 338-349). The supply sells the rest (SUPBAL_ x (1 - p_onFarmShare), LINEAR_ at UVAG; capri_mod/supply/regional_supply/net_revenues.py, KNOWN_ISSUES K265); a fodder crop''s output is valued at UVAG(FODDO) = PSHW x (1 - p_onFarmShare) (reports/sol_simy.gms l. 753; capri_mod/income/income_module.py crop_fodder_output; K213). (tools/build/build_onfarm_share.py)';
INSERT INTO value_units VALUES
  ('sup_onfarm_share_2017', 'onfarm_share', 'U_ratio', 'builder', 'share of the production (SEDF + SEDM + LOSF over GROF, both in 1000 t; the builder)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/supply/animal_days_2030.csv
CREATE TABLE sup_animal_days_2030 (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    days DOUBLE NOT NULL CHECK (days > 0),
    PRIMARY KEY (region, activity)
);
COMMENT ON TABLE sup_animal_days_2030 IS 'CAPRI''s days of its animal activities (MAACT) per regional unit at the 2030 simulation start, DATA(region, MAACT, "DAYS", Y) of sim_ini_21730 (capri_data/sources/raw/capri/results/simini/sim_ini_21730/animal_days.parquet; the days of CAPRI''s 2030 reference solution, which CAPMOD holds fixed in a simulation, reports/sol_simy.gms l. 162-163), for the results'' herd in stall places HERD = LEVL x DAYS / 365 (capreg.gms l. 1925; capri_mod/supply/herd.py, a report) (tools/build/build_animal_days.py --year 2030)';
INSERT INTO value_units VALUES
  ('sup_animal_days_2030', 'days', NULL, 'open', 'days per year an animal of the activity stands (CAPRI''s DAYS)');

-- file: capri_data/2017/supply/animal_days_2017.csv
CREATE TABLE sup_animal_days_2017 (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    days DOUBLE NOT NULL CHECK (days > 0),
    PRIMARY KEY (region, activity)
);
COMMENT ON TABLE sup_animal_days_2017 IS 'CAPRI''s days of its animal activities (MAACT) per regional unit at the base year, DATA(region, MAACT, "DAYS", BAS) of sim_ini_21730 (capri_data/sources/raw/capri/results/simini/sim_ini_21730/animal_days.parquet; CAPREG''s 2017 days), for the results'' herd in stall places HERD = LEVL x DAYS / 365 (capreg.gms l. 1925; capri_mod/supply/herd.py, a report) (tools/build/build_animal_days.py --year 2017)';
INSERT INTO value_units VALUES
  ('sup_animal_days_2017', 'days', NULL, 'open', 'days per year an animal of the activity stands (CAPRI''s DAYS)');
