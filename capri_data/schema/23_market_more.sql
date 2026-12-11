-- The market's remaining inputs (capri_data/2017/market). Generated structure (types, NOT NULL, keys) from the files on
-- 29 October 2026; units open where no builder or CAPRI file states them (value_units).

-- file: capri_data/2017/market/bilateral_flows_2017.csv
CREATE TABLE mkt_bilateral_flows_2017 (
    commodity VARCHAR NOT NULL,
    importer VARCHAR NOT NULL,
    exporter VARCHAR NOT NULL,
    q_kt DOUBLE NOT NULL,
    a DOUBLE NOT NULL,
    b DOUBLE NOT NULL,
    a0 DOUBLE NOT NULL,
    ta_pct DOUBLE NOT NULL,
    tc DOUBLE NOT NULL,
    PRIMARY KEY (commodity, importer, exporter)
);
COMMENT ON TABLE mkt_bilateral_flows_2017 IS 'CAPRI''s bilateral trade data for the model''s trade regions (Sprint 8m: CAPRI''s full market). (tools/build/build_bilateral_market.py)';
INSERT INTO value_units VALUES
  ('mkt_bilateral_flows_2017', 'q_kt', NULL, 'open', 'bilateral_flows_2017.q_kt: unit to be established'),
  ('mkt_bilateral_flows_2017', 'a', NULL, 'open', 'bilateral_flows_2017.a: unit to be established'),
  ('mkt_bilateral_flows_2017', 'b', NULL, 'open', 'bilateral_flows_2017.b: unit to be established'),
  ('mkt_bilateral_flows_2017', 'a0', NULL, 'open', 'bilateral_flows_2017.a0: unit to be established'),
  ('mkt_bilateral_flows_2017', 'ta_pct', NULL, 'open', 'bilateral_flows_2017.ta_pct: unit to be established'),
  ('mkt_bilateral_flows_2017', 'tc', NULL, 'open', 'bilateral_flows_2017.tc: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/bilateral_flows_2030.csv
CREATE TABLE mkt_bilateral_flows_2030 (
    commodity VARCHAR NOT NULL,
    importer VARCHAR NOT NULL,
    exporter VARCHAR NOT NULL,
    q_kt DOUBLE NOT NULL,
    a DOUBLE NOT NULL,
    b DOUBLE NOT NULL,
    a0 DOUBLE NOT NULL,
    ta_pct DOUBLE NOT NULL,
    tc DOUBLE NOT NULL,
    PRIMARY KEY (commodity, importer, exporter)
);
COMMENT ON TABLE mkt_bilateral_flows_2030 IS 'CAPRI''s bilateral trade data for the model''s trade regions (Sprint 8m: CAPRI''s full market). (tools/build/build_bilateral_market.py)';
INSERT INTO value_units VALUES
  ('mkt_bilateral_flows_2030', 'q_kt', NULL, 'open', 'bilateral_flows_2030.q_kt: unit to be established'),
  ('mkt_bilateral_flows_2030', 'a', NULL, 'open', 'bilateral_flows_2030.a: unit to be established'),
  ('mkt_bilateral_flows_2030', 'b', NULL, 'open', 'bilateral_flows_2030.b: unit to be established'),
  ('mkt_bilateral_flows_2030', 'a0', NULL, 'open', 'bilateral_flows_2030.a0: unit to be established'),
  ('mkt_bilateral_flows_2030', 'ta_pct', NULL, 'open', 'bilateral_flows_2030.ta_pct: unit to be established'),
  ('mkt_bilateral_flows_2030', 'tc', NULL, 'open', 'bilateral_flows_2030.tc: unit to be established');

-- file: capri_data/2017/market/bilateral_regions_2017.csv
CREATE TABLE mkt_bilateral_regions_2017 (
    commodity VARCHAR NOT NULL,
    region VARCHAR NOT NULL,
    pmrk DOUBLE NOT NULL,
    prod_kt DOUBLE NOT NULL,
    PRIMARY KEY (commodity, region)
);
COMMENT ON TABLE mkt_bilateral_regions_2017 IS 'CAPRI''s bilateral trade data for the model''s trade regions (Sprint 8m: CAPRI''s full market). (tools/build/build_bilateral_market.py)';
INSERT INTO value_units VALUES
  ('mkt_bilateral_regions_2017', 'pmrk', NULL, 'open', 'bilateral_regions_2017.pmrk: unit to be established'),
  ('mkt_bilateral_regions_2017', 'prod_kt', NULL, 'open', 'bilateral_regions_2017.prod_kt: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/bilateral_regions_2030.csv
CREATE TABLE mkt_bilateral_regions_2030 (
    commodity VARCHAR NOT NULL,
    region VARCHAR NOT NULL,
    pmrk DOUBLE NOT NULL,
    prod_kt DOUBLE NOT NULL,
    PRIMARY KEY (commodity, region)
);
COMMENT ON TABLE mkt_bilateral_regions_2030 IS 'CAPRI''s bilateral trade data for the model''s trade regions (Sprint 8m: CAPRI''s full market). (tools/build/build_bilateral_market.py)';
INSERT INTO value_units VALUES
  ('mkt_bilateral_regions_2030', 'pmrk', NULL, 'open', 'bilateral_regions_2030.pmrk: unit to be established'),
  ('mkt_bilateral_regions_2030', 'prod_kt', NULL, 'open', 'bilateral_regions_2030.prod_kt: unit to be established');

-- file: capri_data/2017/market/bilateral_trq_2017.csv
CREATE TABLE mkt_bilateral_trq_2017 (
    importer VARCHAR NOT NULL,
    exporter VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    quota_kt DOUBLE NOT NULL,
    ta_mfn DOUBLE NOT NULL,
    ta_pref DOUBLE NOT NULL,
    ts_mfn DOUBLE NOT NULL,
    ts_pref DOUBLE NOT NULL,
    importer_regions VARCHAR NOT NULL,
    exporter_regions VARCHAR NOT NULL,
    regime VARCHAR NOT NULL CHECK (regime IN ('bilateral', 'with_global', 'entry_price')),
    PRIMARY KEY (importer, exporter, commodity)
);
COMMENT ON TABLE mkt_bilateral_trq_2017 IS 'CAPRI''s bilateral tariff-rate quotas of every importer (p_trqBilat TrqNT with TaMFN, TaPref, TsMFN, TsPref) per pair of policy blocks (RMTP) and model commodity, with the blocks'' market regions and the regime of the pair (bilateral sigmoid; with the importer''s global quota: the smaller rate; entry price system), 2017 (tools/build/build_bilateral_market.py build_trq; docs/dev/MARKET_TRQ_PORT.md).';
INSERT INTO value_units VALUES
  ('mkt_bilateral_trq_2017', 'quota_kt', 'U_1000t', 'builder', 'CAPRI p_trqBilat TrqNT'),
  ('mkt_bilateral_trq_2017', 'ta_mfn', 'U_percent', 'builder', 'CAPRI p_trqBilat TaMFN'),
  ('mkt_bilateral_trq_2017', 'ta_pref', 'U_percent', 'builder', 'CAPRI p_trqBilat TaPref'),
  ('mkt_bilateral_trq_2017', 'ts_mfn', 'U_EuPerTon', 'builder', 'CAPRI p_trqBilat TsMFN'),
  ('mkt_bilateral_trq_2017', 'ts_pref', 'U_EuPerTon', 'builder', 'CAPRI p_trqBilat TsPref');

-- file: capri_data/2017/market/bilateral_trq_global_2017.csv
CREATE TABLE mkt_bilateral_trq_global_2017 (
    importer VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    quota_kt DOUBLE NOT NULL,
    ta_mfn DOUBLE NOT NULL,
    ta_pref DOUBLE NOT NULL,
    ts_mfn DOUBLE NOT NULL,
    ts_pref DOUBLE NOT NULL,
    importer_regions VARCHAR NOT NULL,
    free_regions VARCHAR,
    PRIMARY KEY (importer, commodity)
);
COMMENT ON TABLE mkt_bilateral_trq_global_2017 IS 'CAPRI''s global (erga omnes) tariff-rate quotas (p_trqGlobl, the importer''s rows with exporter World) per policy block and model commodity, with the market regions of the exporter blocks under free trade (p_doubleZero, from sim_ini_21730: the 2030 agreements), 2017 (tools/build/build_bilateral_market.py build_trq_global; docs/dev/MARKET_TRQ_PORT.md).';
INSERT INTO value_units VALUES
  ('mkt_bilateral_trq_global_2017', 'quota_kt', 'U_1000t', 'builder', 'CAPRI p_trqGlobl TrqNT'),
  ('mkt_bilateral_trq_global_2017', 'ta_mfn', 'U_percent', 'builder', 'CAPRI p_trqGlobl TaMFN'),
  ('mkt_bilateral_trq_global_2017', 'ta_pref', 'U_percent', 'builder', 'CAPRI p_trqGlobl TaPref'),
  ('mkt_bilateral_trq_global_2017', 'ts_mfn', 'U_EuPerTon', 'builder', 'CAPRI p_trqGlobl TsMFN'),
  ('mkt_bilateral_trq_global_2017', 'ts_pref', 'U_EuPerTon', 'builder', 'CAPRI p_trqGlobl TsPref');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/bilateral_trq_2030.csv
CREATE TABLE mkt_bilateral_trq_2030 (
    importer VARCHAR NOT NULL,
    exporter VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    quota_kt DOUBLE NOT NULL,
    ta_mfn DOUBLE NOT NULL,
    ta_pref DOUBLE NOT NULL,
    ts_mfn DOUBLE NOT NULL,
    ts_pref DOUBLE NOT NULL,
    importer_regions VARCHAR NOT NULL,
    exporter_regions VARCHAR NOT NULL,
    regime VARCHAR NOT NULL CHECK (regime IN ('bilateral', 'with_global', 'entry_price')),
    PRIMARY KEY (importer, exporter, commodity)
);
COMMENT ON TABLE mkt_bilateral_trq_2030 IS 'CAPRI''s bilateral tariff-rate quotas of every importer (p_trqBilat TrqNT with TaMFN, TaPref, TsMFN, TsPref) per pair of policy blocks (RMTP) and model commodity, with the blocks'' market regions and the regime of the pair (bilateral sigmoid; with the importer''s global quota: the smaller rate; entry price system), 2030 (tools/build/build_bilateral_market.py build_trq; docs/dev/MARKET_TRQ_PORT.md).';
INSERT INTO value_units VALUES
  ('mkt_bilateral_trq_2030', 'quota_kt', 'U_1000t', 'builder', 'CAPRI p_trqBilat TrqNT'),
  ('mkt_bilateral_trq_2030', 'ta_mfn', 'U_percent', 'builder', 'CAPRI p_trqBilat TaMFN'),
  ('mkt_bilateral_trq_2030', 'ta_pref', 'U_percent', 'builder', 'CAPRI p_trqBilat TaPref'),
  ('mkt_bilateral_trq_2030', 'ts_mfn', 'U_EuPerTon', 'builder', 'CAPRI p_trqBilat TsMFN'),
  ('mkt_bilateral_trq_2030', 'ts_pref', 'U_EuPerTon', 'builder', 'CAPRI p_trqBilat TsPref');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/bilateral_trq_global_2030.csv
CREATE TABLE mkt_bilateral_trq_global_2030 (
    importer VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    quota_kt DOUBLE NOT NULL,
    ta_mfn DOUBLE NOT NULL,
    ta_pref DOUBLE NOT NULL,
    ts_mfn DOUBLE NOT NULL,
    ts_pref DOUBLE NOT NULL,
    importer_regions VARCHAR NOT NULL,
    free_regions VARCHAR,
    PRIMARY KEY (importer, commodity)
);
COMMENT ON TABLE mkt_bilateral_trq_global_2030 IS 'CAPRI''s global (erga omnes) tariff-rate quotas (p_trqGlobl, the importer''s rows with exporter World) per policy block and model commodity, with the market regions of the exporter blocks under free trade (p_doubleZero, from sim_ini_21730: the 2030 agreements), 2030 (tools/build/build_bilateral_market.py build_trq_global; docs/dev/MARKET_TRQ_PORT.md).';
INSERT INTO value_units VALUES
  ('mkt_bilateral_trq_global_2030', 'quota_kt', 'U_1000t', 'builder', 'CAPRI p_trqGlobl TrqNT'),
  ('mkt_bilateral_trq_global_2030', 'ta_mfn', 'U_percent', 'builder', 'CAPRI p_trqGlobl TaMFN'),
  ('mkt_bilateral_trq_global_2030', 'ta_pref', 'U_percent', 'builder', 'CAPRI p_trqGlobl TaPref'),
  ('mkt_bilateral_trq_global_2030', 'ts_mfn', 'U_EuPerTon', 'builder', 'CAPRI p_trqGlobl TsMFN'),
  ('mkt_bilateral_trq_global_2030', 'ts_pref', 'U_EuPerTon', 'builder', 'CAPRI p_trqGlobl TsPref');

-- file: capri_data/2017/market/biofuel_feedstock_2017.csv
CREATE TABLE mkt_biofuel_feedstock_2017 (
    ms VARCHAR NOT NULL,
    region VARCHAR NOT NULL,
    biofuel VARCHAR NOT NULL,
    feedstock VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    biof_kt DOUBLE NOT NULL,
    prcb DOUBLE NOT NULL,
    prcby DOUBLE NOT NULL,
    byproduct VARCHAR,
    feed_price DOUBLE NOT NULL,
    byproduct_price DOUBLE NOT NULL,
    rho DOUBLE NOT NULL,
    numeraire BIGINT NOT NULL
);
COMMENT ON TABLE mkt_biofuel_feedstock_2017 IS 'Market year 2017: CAPRI''s biofuel markets: feedstock demand, biofuel supply and biofuel demand, per CAPRI market region. (tools/build/build_biofuel_market.py)';
INSERT INTO value_units VALUES
  ('mkt_biofuel_feedstock_2017', 'biof_kt', NULL, 'open', 'biofuel_feedstock_2017.biof_kt: unit to be established'),
  ('mkt_biofuel_feedstock_2017', 'prcb', NULL, 'open', 'biofuel_feedstock_2017.prcb: unit to be established'),
  ('mkt_biofuel_feedstock_2017', 'prcby', NULL, 'open', 'biofuel_feedstock_2017.prcby: unit to be established'),
  ('mkt_biofuel_feedstock_2017', 'feed_price', NULL, 'open', 'biofuel_feedstock_2017.feed_price: unit to be established'),
  ('mkt_biofuel_feedstock_2017', 'byproduct_price', NULL, 'open', 'biofuel_feedstock_2017.byproduct_price: unit to be established'),
  ('mkt_biofuel_feedstock_2017', 'rho', NULL, 'open', 'biofuel_feedstock_2017.rho: unit to be established'),
  ('mkt_biofuel_feedstock_2017', 'numeraire', NULL, 'open', 'biofuel_feedstock_2017.numeraire: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/biofuel_feedstock_2030.csv
CREATE TABLE mkt_biofuel_feedstock_2030 (
    ms VARCHAR NOT NULL,
    region VARCHAR NOT NULL,
    biofuel VARCHAR NOT NULL,
    feedstock VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    biof_kt DOUBLE NOT NULL,
    prcb DOUBLE NOT NULL,
    prcby DOUBLE NOT NULL,
    byproduct VARCHAR,
    feed_price DOUBLE NOT NULL,
    byproduct_price DOUBLE NOT NULL,
    rho DOUBLE NOT NULL,
    numeraire BIGINT NOT NULL
);
COMMENT ON TABLE mkt_biofuel_feedstock_2030 IS 'Market year 2030: CAPRI''s biofuel markets: feedstock demand, biofuel supply and biofuel demand, per CAPRI market region. (tools/build/build_biofuel_market.py)';
INSERT INTO value_units VALUES
  ('mkt_biofuel_feedstock_2030', 'biof_kt', NULL, 'open', 'biofuel_feedstock_2030.biof_kt: unit to be established'),
  ('mkt_biofuel_feedstock_2030', 'prcb', NULL, 'open', 'biofuel_feedstock_2030.prcb: unit to be established'),
  ('mkt_biofuel_feedstock_2030', 'prcby', NULL, 'open', 'biofuel_feedstock_2030.prcby: unit to be established'),
  ('mkt_biofuel_feedstock_2030', 'feed_price', NULL, 'open', 'biofuel_feedstock_2030.feed_price: unit to be established'),
  ('mkt_biofuel_feedstock_2030', 'byproduct_price', NULL, 'open', 'biofuel_feedstock_2030.byproduct_price: unit to be established'),
  ('mkt_biofuel_feedstock_2030', 'rho', NULL, 'open', 'biofuel_feedstock_2030.rho: unit to be established'),
  ('mkt_biofuel_feedstock_2030', 'numeraire', NULL, 'open', 'biofuel_feedstock_2030.numeraire: unit to be established');

-- file: capri_data/2017/market/biofuel_market_2017.csv
CREATE TABLE mkt_biofuel_market_2017 (
    ms VARCHAR NOT NULL,
    region VARCHAR NOT NULL,
    biofuel VARCHAR NOT NULL,
    rmssup BIGINT NOT NULL,
    prod_kt DOUBLE NOT NULL,
    x0_kt DOUBLE NOT NULL,
    fixed_kt DOUBLE NOT NULL,
    ppri DOUBLE NOT NULL,
    pmrk DOUBLE NOT NULL,
    bfc DOUBLE NOT NULL,
    pr0 DOUBLE NOT NULL,
    sup_scale DOUBLE NOT NULL,
    sup_alfa DOUBLE NOT NULL,
    sup_beta DOUBLE NOT NULL,
    sup_slope DOUBLE NOT NULL,
    sup_turn DOUBLE NOT NULL,
    biof_kt DOUBLE NOT NULL,
    cpri DOUBLE NOT NULL,
    arm1p DOUBLE NOT NULL,
    fossil_cpri DOUBLE NOT NULL,
    hcon_kt DOUBLE NOT NULL,
    oil_eq DOUBLE NOT NULL,
    oil_eq_fossil DOUBLE NOT NULL,
    quts DOUBLE NOT NULL,
    cal_share DOUBLE NOT NULL,
    dem_max DOUBLE NOT NULL,
    dem_slope DOUBLE NOT NULL,
    dem_turn DOUBLE NOT NULL,
    proc_kt DOUBLE NOT NULL,
    proc_hess DOUBLE NOT NULL,
    inpe DOUBLE NOT NULL,
    PRIMARY KEY (ms, region, biofuel)
);
COMMENT ON TABLE mkt_biofuel_market_2017 IS 'Market year 2017: CAPRI''s biofuel markets: feedstock demand, biofuel supply and biofuel demand, per CAPRI market region. (tools/build/build_biofuel_market.py)';
INSERT INTO value_units VALUES
  ('mkt_biofuel_market_2017', 'rmssup', NULL, 'open', 'biofuel_market_2017.rmssup: unit to be established'),
  ('mkt_biofuel_market_2017', 'prod_kt', NULL, 'open', 'biofuel_market_2017.prod_kt: unit to be established'),
  ('mkt_biofuel_market_2017', 'x0_kt', NULL, 'open', 'biofuel_market_2017.x0_kt: unit to be established'),
  ('mkt_biofuel_market_2017', 'fixed_kt', NULL, 'open', 'biofuel_market_2017.fixed_kt: unit to be established'),
  ('mkt_biofuel_market_2017', 'ppri', NULL, 'open', 'biofuel_market_2017.ppri: unit to be established'),
  ('mkt_biofuel_market_2017', 'pmrk', NULL, 'open', 'biofuel_market_2017.pmrk: unit to be established'),
  ('mkt_biofuel_market_2017', 'bfc', NULL, 'open', 'biofuel_market_2017.bfc: unit to be established'),
  ('mkt_biofuel_market_2017', 'pr0', NULL, 'open', 'biofuel_market_2017.pr0: unit to be established'),
  ('mkt_biofuel_market_2017', 'sup_scale', NULL, 'open', 'biofuel_market_2017.sup_scale: unit to be established'),
  ('mkt_biofuel_market_2017', 'sup_alfa', NULL, 'open', 'biofuel_market_2017.sup_alfa: unit to be established'),
  ('mkt_biofuel_market_2017', 'sup_beta', NULL, 'open', 'biofuel_market_2017.sup_beta: unit to be established'),
  ('mkt_biofuel_market_2017', 'sup_slope', NULL, 'open', 'biofuel_market_2017.sup_slope: unit to be established'),
  ('mkt_biofuel_market_2017', 'sup_turn', NULL, 'open', 'biofuel_market_2017.sup_turn: unit to be established'),
  ('mkt_biofuel_market_2017', 'biof_kt', NULL, 'open', 'biofuel_market_2017.biof_kt: unit to be established'),
  ('mkt_biofuel_market_2017', 'cpri', NULL, 'open', 'biofuel_market_2017.cpri: unit to be established'),
  ('mkt_biofuel_market_2017', 'arm1p', NULL, 'open', 'biofuel_market_2017.arm1p: unit to be established'),
  ('mkt_biofuel_market_2017', 'fossil_cpri', NULL, 'open', 'biofuel_market_2017.fossil_cpri: unit to be established'),
  ('mkt_biofuel_market_2017', 'hcon_kt', NULL, 'open', 'biofuel_market_2017.hcon_kt: unit to be established'),
  ('mkt_biofuel_market_2017', 'oil_eq', NULL, 'open', 'biofuel_market_2017.oil_eq: unit to be established'),
  ('mkt_biofuel_market_2017', 'oil_eq_fossil', NULL, 'open', 'biofuel_market_2017.oil_eq_fossil: unit to be established'),
  ('mkt_biofuel_market_2017', 'quts', NULL, 'open', 'biofuel_market_2017.quts: unit to be established'),
  ('mkt_biofuel_market_2017', 'cal_share', NULL, 'open', 'biofuel_market_2017.cal_share: unit to be established'),
  ('mkt_biofuel_market_2017', 'dem_max', NULL, 'open', 'biofuel_market_2017.dem_max: unit to be established'),
  ('mkt_biofuel_market_2017', 'dem_slope', NULL, 'open', 'biofuel_market_2017.dem_slope: unit to be established'),
  ('mkt_biofuel_market_2017', 'dem_turn', NULL, 'open', 'biofuel_market_2017.dem_turn: unit to be established'),
  ('mkt_biofuel_market_2017', 'proc_kt', NULL, 'open', 'biofuel_market_2017.proc_kt: unit to be established'),
  ('mkt_biofuel_market_2017', 'proc_hess', NULL, 'open', 'biofuel_market_2017.proc_hess: unit to be established'),
  ('mkt_biofuel_market_2017', 'inpe', NULL, 'open', 'biofuel_market_2017.inpe: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/biofuel_market_2030.csv
CREATE TABLE mkt_biofuel_market_2030 (
    ms VARCHAR NOT NULL,
    region VARCHAR NOT NULL,
    biofuel VARCHAR NOT NULL,
    rmssup BIGINT NOT NULL,
    prod_kt DOUBLE NOT NULL,
    x0_kt DOUBLE NOT NULL,
    fixed_kt DOUBLE NOT NULL,
    ppri DOUBLE NOT NULL,
    pmrk DOUBLE NOT NULL,
    bfc DOUBLE NOT NULL,
    pr0 DOUBLE NOT NULL,
    sup_scale DOUBLE NOT NULL,
    sup_alfa DOUBLE NOT NULL,
    sup_beta DOUBLE NOT NULL,
    sup_slope DOUBLE NOT NULL,
    sup_turn DOUBLE NOT NULL,
    biof_kt DOUBLE NOT NULL,
    cpri DOUBLE NOT NULL,
    arm1p DOUBLE NOT NULL,
    fossil_cpri DOUBLE NOT NULL,
    hcon_kt DOUBLE NOT NULL,
    oil_eq DOUBLE NOT NULL,
    oil_eq_fossil DOUBLE NOT NULL,
    quts DOUBLE NOT NULL,
    cal_share DOUBLE NOT NULL,
    dem_max DOUBLE NOT NULL,
    dem_slope DOUBLE NOT NULL,
    dem_turn DOUBLE NOT NULL,
    proc_kt DOUBLE NOT NULL,
    proc_hess DOUBLE NOT NULL,
    inpe DOUBLE NOT NULL,
    PRIMARY KEY (ms, region, biofuel)
);
COMMENT ON TABLE mkt_biofuel_market_2030 IS 'Market year 2030: CAPRI''s biofuel markets: feedstock demand, biofuel supply and biofuel demand, per CAPRI market region. (tools/build/build_biofuel_market.py)';
INSERT INTO value_units VALUES
  ('mkt_biofuel_market_2030', 'rmssup', NULL, 'open', 'biofuel_market_2030.rmssup: unit to be established'),
  ('mkt_biofuel_market_2030', 'prod_kt', NULL, 'open', 'biofuel_market_2030.prod_kt: unit to be established'),
  ('mkt_biofuel_market_2030', 'x0_kt', NULL, 'open', 'biofuel_market_2030.x0_kt: unit to be established'),
  ('mkt_biofuel_market_2030', 'fixed_kt', NULL, 'open', 'biofuel_market_2030.fixed_kt: unit to be established'),
  ('mkt_biofuel_market_2030', 'ppri', NULL, 'open', 'biofuel_market_2030.ppri: unit to be established'),
  ('mkt_biofuel_market_2030', 'pmrk', NULL, 'open', 'biofuel_market_2030.pmrk: unit to be established'),
  ('mkt_biofuel_market_2030', 'bfc', NULL, 'open', 'biofuel_market_2030.bfc: unit to be established'),
  ('mkt_biofuel_market_2030', 'pr0', NULL, 'open', 'biofuel_market_2030.pr0: unit to be established'),
  ('mkt_biofuel_market_2030', 'sup_scale', NULL, 'open', 'biofuel_market_2030.sup_scale: unit to be established'),
  ('mkt_biofuel_market_2030', 'sup_alfa', NULL, 'open', 'biofuel_market_2030.sup_alfa: unit to be established'),
  ('mkt_biofuel_market_2030', 'sup_beta', NULL, 'open', 'biofuel_market_2030.sup_beta: unit to be established'),
  ('mkt_biofuel_market_2030', 'sup_slope', NULL, 'open', 'biofuel_market_2030.sup_slope: unit to be established'),
  ('mkt_biofuel_market_2030', 'sup_turn', NULL, 'open', 'biofuel_market_2030.sup_turn: unit to be established'),
  ('mkt_biofuel_market_2030', 'biof_kt', NULL, 'open', 'biofuel_market_2030.biof_kt: unit to be established'),
  ('mkt_biofuel_market_2030', 'cpri', NULL, 'open', 'biofuel_market_2030.cpri: unit to be established'),
  ('mkt_biofuel_market_2030', 'arm1p', NULL, 'open', 'biofuel_market_2030.arm1p: unit to be established'),
  ('mkt_biofuel_market_2030', 'fossil_cpri', NULL, 'open', 'biofuel_market_2030.fossil_cpri: unit to be established'),
  ('mkt_biofuel_market_2030', 'hcon_kt', NULL, 'open', 'biofuel_market_2030.hcon_kt: unit to be established'),
  ('mkt_biofuel_market_2030', 'oil_eq', NULL, 'open', 'biofuel_market_2030.oil_eq: unit to be established'),
  ('mkt_biofuel_market_2030', 'oil_eq_fossil', NULL, 'open', 'biofuel_market_2030.oil_eq_fossil: unit to be established'),
  ('mkt_biofuel_market_2030', 'quts', NULL, 'open', 'biofuel_market_2030.quts: unit to be established'),
  ('mkt_biofuel_market_2030', 'cal_share', NULL, 'open', 'biofuel_market_2030.cal_share: unit to be established'),
  ('mkt_biofuel_market_2030', 'dem_max', NULL, 'open', 'biofuel_market_2030.dem_max: unit to be established'),
  ('mkt_biofuel_market_2030', 'dem_slope', NULL, 'open', 'biofuel_market_2030.dem_slope: unit to be established'),
  ('mkt_biofuel_market_2030', 'dem_turn', NULL, 'open', 'biofuel_market_2030.dem_turn: unit to be established'),
  ('mkt_biofuel_market_2030', 'proc_kt', NULL, 'open', 'biofuel_market_2030.proc_kt: unit to be established'),
  ('mkt_biofuel_market_2030', 'proc_hess', NULL, 'open', 'biofuel_market_2030.proc_hess: unit to be established'),
  ('mkt_biofuel_market_2030', 'inpe', NULL, 'open', 'biofuel_market_2030.inpe: unit to be established');

-- file: capri_data/2017/market/biofuel_use_share_2017.csv
CREATE TABLE mkt_biofuel_use_share_2017 (
    commodity VARCHAR NOT NULL,
    biof_kt DOUBLE NOT NULL,
    use_kt DOUBLE NOT NULL,
    share DOUBLE NOT NULL,
    PRIMARY KEY (commodity)
);
COMMENT ON TABLE mkt_biofuel_use_share_2017 IS 'Market year 2017: CAPRI''s biofuel markets: feedstock demand, biofuel supply and biofuel demand, per CAPRI market region. (tools/build/build_biofuel_market.py)';
INSERT INTO value_units VALUES
  ('mkt_biofuel_use_share_2017', 'biof_kt', NULL, 'open', 'biofuel_use_share_2017.biof_kt: unit to be established'),
  ('mkt_biofuel_use_share_2017', 'use_kt', NULL, 'open', 'biofuel_use_share_2017.use_kt: unit to be established'),
  ('mkt_biofuel_use_share_2017', 'share', NULL, 'open', 'biofuel_use_share_2017.share: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/biofuel_use_share_2030.csv
CREATE TABLE mkt_biofuel_use_share_2030 (
    commodity VARCHAR NOT NULL,
    biof_kt DOUBLE NOT NULL,
    use_kt DOUBLE NOT NULL,
    share DOUBLE NOT NULL,
    PRIMARY KEY (commodity)
);
COMMENT ON TABLE mkt_biofuel_use_share_2030 IS 'Market year 2030: CAPRI''s biofuel markets: feedstock demand, biofuel supply and biofuel demand, per CAPRI market region. (tools/build/build_biofuel_market.py)';
INSERT INTO value_units VALUES
  ('mkt_biofuel_use_share_2030', 'biof_kt', NULL, 'open', 'biofuel_use_share_2030.biof_kt: unit to be established'),
  ('mkt_biofuel_use_share_2030', 'use_kt', NULL, 'open', 'biofuel_use_share_2030.use_kt: unit to be established'),
  ('mkt_biofuel_use_share_2030', 'share', NULL, 'open', 'biofuel_use_share_2030.share: unit to be established');

-- file: capri_data/2017/market/crushing_parameters_2017.csv
CREATE TABLE mkt_crushing_parameters_2017 (
    region VARCHAR NOT NULL,
    seed VARCHAR NOT NULL,
    crush_kt DOUBLE NOT NULL,
    oil_yield DOUBLE NOT NULL,
    cake_yield DOUBLE NOT NULL,
    elasticity DOUBLE NOT NULL,
    elasticity_source VARCHAR NOT NULL,
    crush_share_of_use DOUBLE,
    capri_regions VARCHAR NOT NULL,
    PRIMARY KEY (region, seed, elasticity_source, capri_regions)
);
COMMENT ON TABLE mkt_crushing_parameters_2017 IS 'CAPRI''s oilseed crushing per model trade region at the 2017 market year: crush = PROC of the seed, oil and cake yields = CAPRI''s PRCY, from CAPRI''s market data of 2017 (tools/build/build_crushing_parameters.py)';
INSERT INTO value_units VALUES
  ('mkt_crushing_parameters_2017', 'crush_kt', NULL, 'open', 'crushing_parameters_2017.crush_kt: unit to be established'),
  ('mkt_crushing_parameters_2017', 'oil_yield', NULL, 'open', 'crushing_parameters_2017.oil_yield: unit to be established'),
  ('mkt_crushing_parameters_2017', 'cake_yield', NULL, 'open', 'crushing_parameters_2017.cake_yield: unit to be established'),
  ('mkt_crushing_parameters_2017', 'elasticity', NULL, 'open', 'crushing_parameters_2017.elasticity: unit to be established'),
  ('mkt_crushing_parameters_2017', 'crush_share_of_use', NULL, 'open', 'crushing_parameters_2017.crush_share_of_use: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/crushing_parameters_2030.csv
CREATE TABLE mkt_crushing_parameters_2030 (
    region VARCHAR NOT NULL,
    seed VARCHAR NOT NULL,
    crush_kt DOUBLE NOT NULL,
    oil_yield DOUBLE NOT NULL,
    cake_yield DOUBLE NOT NULL,
    elasticity DOUBLE NOT NULL,
    elasticity_source VARCHAR NOT NULL,
    crush_share_of_use DOUBLE,
    capri_regions VARCHAR NOT NULL,
    PRIMARY KEY (region, seed, elasticity_source, capri_regions)
);
COMMENT ON TABLE mkt_crushing_parameters_2030 IS 'CAPRI''s oilseed crushing per model trade region at the 2030 market year: crush = PROC of the seed, oil and cake yields = CAPRI''s PRCY, from CAPRI''s market data of 2030 (tools/build/build_crushing_parameters.py)';
INSERT INTO value_units VALUES
  ('mkt_crushing_parameters_2030', 'crush_kt', NULL, 'open', 'crushing_parameters_2030.crush_kt: unit to be established'),
  ('mkt_crushing_parameters_2030', 'oil_yield', NULL, 'open', 'crushing_parameters_2030.oil_yield: unit to be established'),
  ('mkt_crushing_parameters_2030', 'cake_yield', NULL, 'open', 'crushing_parameters_2030.cake_yield: unit to be established'),
  ('mkt_crushing_parameters_2030', 'elasticity', NULL, 'open', 'crushing_parameters_2030.elasticity: unit to be established'),
  ('mkt_crushing_parameters_2030', 'crush_share_of_use', NULL, 'open', 'crushing_parameters_2030.crush_share_of_use: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/dairy_eu_balance_2030.csv
CREATE TABLE mkt_dairy_eu_balance_2030 (
    product VARCHAR NOT NULL,
    prod_kt DOUBLE NOT NULL,
    hcom_kt DOUBLE NOT NULL,
    fedm_kt DOUBLE NOT NULL,
    indm_kt DOUBLE NOT NULL,
    losm_kt DOUBLE NOT NULL,
    proc_kt DOUBLE NOT NULL,
    net_imports_kt DOUBLE NOT NULL,
    capri_extra_eu_net_imports_kt DOUBLE NOT NULL,
    eta_hcom DOUBLE NOT NULL,
    PRIMARY KEY (product)
);
COMMENT ON TABLE mkt_dairy_eu_balance_2030 IS 'CAPRI''s dairy processing, per member state: fat and protein balance and the dairies'' normalised (tools/build/build_dairy_processing.py) The 2030 run''s (capri_data/2017/market/dairy_eu_balance.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_dairy_eu_balance_2030', 'prod_kt', NULL, 'open', 'dairy_eu_balance_2030.prod_kt: unit to be established'),
  ('mkt_dairy_eu_balance_2030', 'hcom_kt', NULL, 'open', 'dairy_eu_balance_2030.hcom_kt: unit to be established'),
  ('mkt_dairy_eu_balance_2030', 'fedm_kt', NULL, 'open', 'dairy_eu_balance_2030.fedm_kt: unit to be established'),
  ('mkt_dairy_eu_balance_2030', 'indm_kt', NULL, 'open', 'dairy_eu_balance_2030.indm_kt: unit to be established'),
  ('mkt_dairy_eu_balance_2030', 'losm_kt', NULL, 'open', 'dairy_eu_balance_2030.losm_kt: unit to be established'),
  ('mkt_dairy_eu_balance_2030', 'proc_kt', NULL, 'open', 'dairy_eu_balance_2030.proc_kt: unit to be established'),
  ('mkt_dairy_eu_balance_2030', 'net_imports_kt', NULL, 'open', 'dairy_eu_balance_2030.net_imports_kt: unit to be established'),
  ('mkt_dairy_eu_balance_2030', 'capri_extra_eu_net_imports_kt', NULL, 'open', 'dairy_eu_balance_2030.capri_extra_eu_net_imports_kt: unit to be established'),
  ('mkt_dairy_eu_balance_2030', 'eta_hcom', NULL, 'open', 'dairy_eu_balance_2030.eta_hcom: unit to be established');

-- file: capri_data/2017/market/dairy_eu_balance_2017.csv
CREATE TABLE mkt_dairy_eu_balance_2017 (
    product VARCHAR NOT NULL,
    prod_kt DOUBLE NOT NULL,
    hcom_kt DOUBLE NOT NULL,
    fedm_kt DOUBLE NOT NULL,
    indm_kt DOUBLE NOT NULL,
    losm_kt DOUBLE NOT NULL,
    proc_kt DOUBLE NOT NULL,
    net_imports_kt DOUBLE NOT NULL,
    capri_extra_eu_net_imports_kt DOUBLE NOT NULL,
    eta_hcom DOUBLE NOT NULL,
    PRIMARY KEY (product)
);
COMMENT ON TABLE mkt_dairy_eu_balance_2017 IS 'CAPRI''s dairy processing, per member state: fat and protein balance and the dairies'' normalised (tools/build/build_dairy_processing.py) The base year''s: CAPRI''s ex-post market solution (market_base_1717, Data_CAL BAS) with the terms of CAPRI''s 2030 calibration (the project lead''s choice (b); KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_dairy_eu_balance_2017', 'prod_kt', NULL, 'open', 'dairy_eu_balance_2017.prod_kt: unit to be established'),
  ('mkt_dairy_eu_balance_2017', 'hcom_kt', NULL, 'open', 'dairy_eu_balance_2017.hcom_kt: unit to be established'),
  ('mkt_dairy_eu_balance_2017', 'fedm_kt', NULL, 'open', 'dairy_eu_balance_2017.fedm_kt: unit to be established'),
  ('mkt_dairy_eu_balance_2017', 'indm_kt', NULL, 'open', 'dairy_eu_balance_2017.indm_kt: unit to be established'),
  ('mkt_dairy_eu_balance_2017', 'losm_kt', NULL, 'open', 'dairy_eu_balance_2017.losm_kt: unit to be established'),
  ('mkt_dairy_eu_balance_2017', 'proc_kt', NULL, 'open', 'dairy_eu_balance_2017.proc_kt: unit to be established'),
  ('mkt_dairy_eu_balance_2017', 'net_imports_kt', NULL, 'open', 'dairy_eu_balance_2017.net_imports_kt: unit to be established'),
  ('mkt_dairy_eu_balance_2017', 'capri_extra_eu_net_imports_kt', NULL, 'open', 'dairy_eu_balance_2017.capri_extra_eu_net_imports_kt: unit to be established'),
  ('mkt_dairy_eu_balance_2017', 'eta_hcom', NULL, 'open', 'dairy_eu_balance_2017.eta_hcom: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/dairy_eu_demand_elas_2030.csv
CREATE TABLE mkt_dairy_eu_demand_elas_2030 (
    row VARCHAR NOT NULL,
    col VARCHAR NOT NULL,
    elas DOUBLE NOT NULL,
    PRIMARY KEY (row, col)
);
COMMENT ON TABLE mkt_dairy_eu_demand_elas_2030 IS 'CAPRI''s dairy processing, per member state: fat and protein balance and the dairies'' normalised (tools/build/build_dairy_processing.py) The 2030 run''s (capri_data/2017/market/dairy_eu_demand_elas.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_dairy_eu_demand_elas_2030', 'elas', NULL, 'open', 'dairy_eu_demand_elas_2030.elas: unit to be established');

-- file: capri_data/2017/market/dairy_eu_demand_elas_2017.csv
CREATE TABLE mkt_dairy_eu_demand_elas_2017 (
    row VARCHAR NOT NULL,
    col VARCHAR NOT NULL,
    elas DOUBLE NOT NULL,
    PRIMARY KEY (row, col)
);
COMMENT ON TABLE mkt_dairy_eu_demand_elas_2017 IS 'CAPRI''s dairy processing, per member state: fat and protein balance and the dairies'' normalised (tools/build/build_dairy_processing.py) The base year''s: CAPRI''s ex-post market solution (market_base_1717, Data_CAL BAS) with the terms of CAPRI''s 2030 calibration (the project lead''s choice (b); KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_dairy_eu_demand_elas_2017', 'elas', NULL, 'open', 'dairy_eu_demand_elas_2017.elas: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/dairy_hessian_2030.csv
CREATE TABLE mkt_dairy_hessian_2030 (
    ms VARCHAR NOT NULL,
    row VARCHAR NOT NULL,
    col VARCHAR NOT NULL,
    h DOUBLE NOT NULL,
    PRIMARY KEY (ms, row, col)
);
COMMENT ON TABLE mkt_dairy_hessian_2030 IS 'CAPRI''s dairy processing, per member state: fat and protein balance and the dairies'' normalised (tools/build/build_dairy_processing.py) The 2030 run''s (capri_data/2017/market/dairy_hessian.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_dairy_hessian_2030', 'h', NULL, 'open', 'dairy_hessian_2030.h: unit to be established');

-- file: capri_data/2017/market/dairy_hessian_2017.csv
CREATE TABLE mkt_dairy_hessian_2017 (
    ms VARCHAR NOT NULL,
    row VARCHAR NOT NULL,
    col VARCHAR NOT NULL,
    h DOUBLE NOT NULL,
    PRIMARY KEY (ms, row, col)
);
COMMENT ON TABLE mkt_dairy_hessian_2017 IS 'CAPRI''s dairy processing, per member state: fat and protein balance and the dairies'' normalised (tools/build/build_dairy_processing.py) The base year''s: CAPRI''s ex-post market solution (market_base_1717, Data_CAL BAS) with the terms of CAPRI''s 2030 calibration (the project lead''s choice (b); KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_dairy_hessian_2017', 'h', NULL, 'open', 'dairy_hessian_2017.h: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/dairy_processing_2030.csv
CREATE TABLE mkt_dairy_processing_2030 (
    ms VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    price DOUBLE NOT NULL,
    q_kt DOUBLE,
    proc_kt DOUBLE,
    fats_pct DOUBLE,
    prot_pct DOUBLE,
    csei DOUBLE,
    PRIMARY KEY (ms, "item")
);
COMMENT ON TABLE mkt_dairy_processing_2030 IS 'CAPRI''s dairy processing, per member state: fat and protein balance and the dairies'' normalised (tools/build/build_dairy_processing.py) The 2030 run''s (capri_data/2017/market/dairy_processing.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_dairy_processing_2030', 'price', NULL, 'open', 'dairy_processing_2030.price: unit to be established'),
  ('mkt_dairy_processing_2030', 'q_kt', NULL, 'open', 'dairy_processing_2030.q_kt: unit to be established'),
  ('mkt_dairy_processing_2030', 'proc_kt', NULL, 'open', 'dairy_processing_2030.proc_kt: unit to be established'),
  ('mkt_dairy_processing_2030', 'fats_pct', NULL, 'open', 'dairy_processing_2030.fats_pct: unit to be established'),
  ('mkt_dairy_processing_2030', 'prot_pct', NULL, 'open', 'dairy_processing_2030.prot_pct: unit to be established'),
  ('mkt_dairy_processing_2030', 'csei', NULL, 'open', 'dairy_processing_2030.csei: unit to be established');

-- file: capri_data/2017/market/dairy_processing_2017.csv
CREATE TABLE mkt_dairy_processing_2017 (
    ms VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    price DOUBLE NOT NULL,
    q_kt DOUBLE,
    proc_kt DOUBLE,
    fats_pct DOUBLE,
    prot_pct DOUBLE,
    csei DOUBLE,
    PRIMARY KEY (ms, "item")
);
COMMENT ON TABLE mkt_dairy_processing_2017 IS 'CAPRI''s dairy processing, per member state: fat and protein balance and the dairies'' normalised (tools/build/build_dairy_processing.py) The base year''s: CAPRI''s ex-post market solution (market_base_1717, Data_CAL BAS) with the terms of CAPRI''s 2030 calibration (the project lead''s choice (b); KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_dairy_processing_2017', 'price', NULL, 'open', 'dairy_processing_2017.price: unit to be established'),
  ('mkt_dairy_processing_2017', 'q_kt', NULL, 'open', 'dairy_processing_2017.q_kt: unit to be established'),
  ('mkt_dairy_processing_2017', 'proc_kt', NULL, 'open', 'dairy_processing_2017.proc_kt: unit to be established'),
  ('mkt_dairy_processing_2017', 'fats_pct', NULL, 'open', 'dairy_processing_2017.fats_pct: unit to be established'),
  ('mkt_dairy_processing_2017', 'prot_pct', NULL, 'open', 'dairy_processing_2017.prot_pct: unit to be established'),
  ('mkt_dairy_processing_2017', 'csei', NULL, 'open', 'dairy_processing_2017.csei: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/dairy_world_demand_elas_2030.csv
CREATE TABLE mkt_dairy_world_demand_elas_2030 (
    rms VARCHAR NOT NULL,
    row VARCHAR NOT NULL,
    col VARCHAR NOT NULL,
    elas DOUBLE NOT NULL,
    PRIMARY KEY (rms, row, col)
);
COMMENT ON TABLE mkt_dairy_world_demand_elas_2030 IS 'CAPRI''s dairy block for the non-EU market regions. (tools/build/build_dairy_world_blocks.py) The 2030 run''s (capri_data/2017/market/dairy_world_demand_elas.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_dairy_world_demand_elas_2030', 'elas', NULL, 'open', 'dairy_world_demand_elas_2030.elas: unit to be established');

-- file: capri_data/2017/market/dairy_world_demand_elas_2017.csv
CREATE TABLE mkt_dairy_world_demand_elas_2017 (
    rms VARCHAR NOT NULL,
    row VARCHAR NOT NULL,
    col VARCHAR NOT NULL,
    elas DOUBLE NOT NULL,
    PRIMARY KEY (rms, row, col)
);
COMMENT ON TABLE mkt_dairy_world_demand_elas_2017 IS 'CAPRI''s dairy block for the non-EU market regions. (tools/build/build_dairy_world_blocks.py) The base year''s: CAPRI''s ex-post market solution (market_base_1717, Data_CAL BAS) with the terms of CAPRI''s 2030 calibration (the project lead''s choice (b); KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_dairy_world_demand_elas_2017', 'elas', NULL, 'open', 'dairy_world_demand_elas_2017.elas: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/dairy_world_hessian_2030.csv
CREATE TABLE mkt_dairy_world_hessian_2030 (
    rms VARCHAR NOT NULL,
    row VARCHAR NOT NULL,
    col VARCHAR NOT NULL,
    h DOUBLE NOT NULL,
    PRIMARY KEY (rms, row, col)
);
COMMENT ON TABLE mkt_dairy_world_hessian_2030 IS 'CAPRI''s dairy block for the non-EU market regions. (tools/build/build_dairy_world_blocks.py) The 2030 run''s (capri_data/2017/market/dairy_world_hessian.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_dairy_world_hessian_2030', 'h', NULL, 'open', 'dairy_world_hessian_2030.h: unit to be established');

-- file: capri_data/2017/market/dairy_world_hessian_2017.csv
CREATE TABLE mkt_dairy_world_hessian_2017 (
    rms VARCHAR NOT NULL,
    row VARCHAR NOT NULL,
    col VARCHAR NOT NULL,
    h DOUBLE NOT NULL,
    PRIMARY KEY (rms, row, col)
);
COMMENT ON TABLE mkt_dairy_world_hessian_2017 IS 'CAPRI''s dairy block for the non-EU market regions. (tools/build/build_dairy_world_blocks.py) The base year''s: CAPRI''s ex-post market solution (market_base_1717, Data_CAL BAS) with the terms of CAPRI''s 2030 calibration (the project lead''s choice (b); KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_dairy_world_hessian_2017', 'h', NULL, 'open', 'dairy_world_hessian_2017.h: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/dairy_world_processing_2030.csv
CREATE TABLE mkt_dairy_world_processing_2030 (
    trade_region VARCHAR NOT NULL,
    rms VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    price DOUBLE NOT NULL,
    q_kt DOUBLE,
    proc_kt DOUBLE,
    fats_pct DOUBLE,
    prot_pct DOUBLE,
    hcon_kt DOUBLE,
    feed_kt DOUBLE,
    net_imports_kt DOUBLE,
    PRIMARY KEY (trade_region, rms, "item")
);
COMMENT ON TABLE mkt_dairy_world_processing_2030 IS 'CAPRI''s dairy block for the non-EU market regions. (tools/build/build_dairy_world_blocks.py) The 2030 run''s (capri_data/2017/market/dairy_world_processing.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_dairy_world_processing_2030', 'price', NULL, 'open', 'dairy_world_processing_2030.price: unit to be established'),
  ('mkt_dairy_world_processing_2030', 'q_kt', NULL, 'open', 'dairy_world_processing_2030.q_kt: unit to be established'),
  ('mkt_dairy_world_processing_2030', 'proc_kt', NULL, 'open', 'dairy_world_processing_2030.proc_kt: unit to be established'),
  ('mkt_dairy_world_processing_2030', 'fats_pct', NULL, 'open', 'dairy_world_processing_2030.fats_pct: unit to be established'),
  ('mkt_dairy_world_processing_2030', 'prot_pct', NULL, 'open', 'dairy_world_processing_2030.prot_pct: unit to be established'),
  ('mkt_dairy_world_processing_2030', 'hcon_kt', NULL, 'open', 'dairy_world_processing_2030.hcon_kt: unit to be established'),
  ('mkt_dairy_world_processing_2030', 'feed_kt', NULL, 'open', 'dairy_world_processing_2030.feed_kt: unit to be established'),
  ('mkt_dairy_world_processing_2030', 'net_imports_kt', NULL, 'open', 'dairy_world_processing_2030.net_imports_kt: unit to be established');

-- file: capri_data/2017/market/dairy_world_processing_2017.csv
CREATE TABLE mkt_dairy_world_processing_2017 (
    trade_region VARCHAR NOT NULL,
    rms VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    price DOUBLE NOT NULL,
    q_kt DOUBLE,
    proc_kt DOUBLE,
    fats_pct DOUBLE,
    prot_pct DOUBLE,
    hcon_kt DOUBLE,
    feed_kt DOUBLE,
    net_imports_kt DOUBLE,
    PRIMARY KEY (trade_region, rms, "item")
);
COMMENT ON TABLE mkt_dairy_world_processing_2017 IS 'CAPRI''s dairy block for the non-EU market regions. (tools/build/build_dairy_world_blocks.py) The base year''s: CAPRI''s ex-post market solution (market_base_1717, Data_CAL BAS) with the terms of CAPRI''s 2030 calibration (the project lead''s choice (b); KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_dairy_world_processing_2017', 'price', NULL, 'open', 'dairy_world_processing_2017.price: unit to be established'),
  ('mkt_dairy_world_processing_2017', 'q_kt', NULL, 'open', 'dairy_world_processing_2017.q_kt: unit to be established'),
  ('mkt_dairy_world_processing_2017', 'proc_kt', NULL, 'open', 'dairy_world_processing_2017.proc_kt: unit to be established'),
  ('mkt_dairy_world_processing_2017', 'fats_pct', NULL, 'open', 'dairy_world_processing_2017.fats_pct: unit to be established'),
  ('mkt_dairy_world_processing_2017', 'prot_pct', NULL, 'open', 'dairy_world_processing_2017.prot_pct: unit to be established'),
  ('mkt_dairy_world_processing_2017', 'hcon_kt', NULL, 'open', 'dairy_world_processing_2017.hcon_kt: unit to be established'),
  ('mkt_dairy_world_processing_2017', 'feed_kt', NULL, 'open', 'dairy_world_processing_2017.feed_kt: unit to be established'),
  ('mkt_dairy_world_processing_2017', 'net_imports_kt', NULL, 'open', 'dairy_world_processing_2017.net_imports_kt: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/eu_ms_balance_2030.csv
CREATE TABLE mkt_eu_ms_balance_2030 (
    ms VARCHAR NOT NULL,
    block VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    commodity VARCHAR,
    prod_kt DOUBLE NOT NULL,
    hcon_kt DOUBLE NOT NULL,
    feed_kt DOUBLE NOT NULL,
    proc_kt DOUBLE NOT NULL,
    biof_kt DOUBLE NOT NULL
);
COMMENT ON TABLE mkt_eu_ms_balance_2030 IS 'CAPRI''s 2030 market balance per EU member state (Data_CAL of data_market_1730defaulta), for the market with the EU (tools/build/build_eu_ms_balance.py)';
INSERT INTO value_units VALUES
  ('mkt_eu_ms_balance_2030', 'prod_kt', NULL, 'open', 'eu_ms_balance_2030.prod_kt: unit to be established'),
  ('mkt_eu_ms_balance_2030', 'hcon_kt', NULL, 'open', 'eu_ms_balance_2030.hcon_kt: unit to be established'),
  ('mkt_eu_ms_balance_2030', 'feed_kt', NULL, 'open', 'eu_ms_balance_2030.feed_kt: unit to be established'),
  ('mkt_eu_ms_balance_2030', 'proc_kt', NULL, 'open', 'eu_ms_balance_2030.proc_kt: unit to be established'),
  ('mkt_eu_ms_balance_2030', 'biof_kt', NULL, 'open', 'eu_ms_balance_2030.biof_kt: unit to be established');

-- file: capri_data/2017/market/eu_ms_balance_2017.csv
CREATE TABLE mkt_eu_ms_balance_2017 (
    ms VARCHAR NOT NULL,
    block VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    commodity VARCHAR,
    prod_kt DOUBLE NOT NULL,
    hcon_kt DOUBLE NOT NULL,
    feed_kt DOUBLE NOT NULL,
    proc_kt DOUBLE NOT NULL,
    biof_kt DOUBLE NOT NULL
);
COMMENT ON TABLE mkt_eu_ms_balance_2017 IS 'CAPRI''s base-year market balance per EU member state (DATA_CAL at BAS of data_market_1730defaulta: CAPRI''s ex-post calibration point, arm/load_cal.gms l. 170-245), for the market with the EU in a base-year run (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_eu_ms_balance.py --year 2017)';
INSERT INTO value_units VALUES
  ('mkt_eu_ms_balance_2017', 'prod_kt', NULL, 'open', 'eu_ms_balance_2017.prod_kt: unit to be established'),
  ('mkt_eu_ms_balance_2017', 'hcon_kt', NULL, 'open', 'eu_ms_balance_2017.hcon_kt: unit to be established'),
  ('mkt_eu_ms_balance_2017', 'feed_kt', NULL, 'open', 'eu_ms_balance_2017.feed_kt: unit to be established'),
  ('mkt_eu_ms_balance_2017', 'proc_kt', NULL, 'open', 'eu_ms_balance_2017.proc_kt: unit to be established'),
  ('mkt_eu_ms_balance_2017', 'biof_kt', NULL, 'open', 'eu_ms_balance_2017.biof_kt: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/feed_byproducts_2030.csv
CREATE TABLE mkt_feed_byproducts_2030 (
    product VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    use VARCHAR NOT NULL,
    base_kt DOUBLE NOT NULL,
    weight DOUBLE NOT NULL,
    prod0_kt DOUBLE NOT NULL,
    PRIMARY KEY (product, commodity, use)
);
COMMENT ON TABLE mkt_feed_byproducts_2030 IS 'CAPRI''s residual feed products FENI and FPRI as markets (arm/market_model.gms MaprFeed_; Sprint 9h). (tools/build/build_feed_byproducts.py) The 2030 run''s (capri_data/2017/market/feed_byproducts.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_feed_byproducts_2030', 'base_kt', NULL, 'open', 'feed_byproducts_2030.base_kt: unit to be established'),
  ('mkt_feed_byproducts_2030', 'weight', NULL, 'open', 'feed_byproducts_2030.weight: unit to be established'),
  ('mkt_feed_byproducts_2030', 'prod0_kt', NULL, 'open', 'feed_byproducts_2030.prod0_kt: unit to be established');

-- file: capri_data/2017/market/feed_byproducts_2017.csv
CREATE TABLE mkt_feed_byproducts_2017 (
    product VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    use VARCHAR NOT NULL,
    base_kt DOUBLE NOT NULL,
    weight DOUBLE NOT NULL,
    prod0_kt DOUBLE NOT NULL,
    PRIMARY KEY (product, commodity, use)
);
COMMENT ON TABLE mkt_feed_byproducts_2017 IS 'CAPRI''s residual feed products FENI and FPRI as markets (arm/market_model.gms MaprFeed_; Sprint 9h). (tools/build/build_feed_byproducts.py) The base year''s: the EU''s production of CAPRI''s 2017 bilateral market over the parents'' use in CAPRI''s base data (sim_ini_21730 DATA at BAS; KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_feed_byproducts_2017', 'base_kt', NULL, 'open', 'feed_byproducts_2017.base_kt: unit to be established'),
  ('mkt_feed_byproducts_2017', 'weight', NULL, 'open', 'feed_byproducts_2017.weight: unit to be established'),
  ('mkt_feed_byproducts_2017', 'prod0_kt', NULL, 'open', 'feed_byproducts_2017.prod0_kt: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/gl_demand_b_2030_recipe.csv
CREATE TABLE mkt_gl_demand_b_2030_recipe (
    rms VARCHAR NOT NULL,
    i VARCHAR NOT NULL,
    j VARCHAR NOT NULL,
    b DOUBLE NOT NULL,
    PRIMARY KEY (rms, i, j)
);
COMMENT ON TABLE mkt_gl_demand_b_2030_recipe IS 'capri-mod''s own calibration of CAPRI''s food demand system (Generalised Leontief) per behavioural region at the 2030 calibration point (block M1, tools/build/build_trim_demand.py; market.gl_terms = ''recipe''): the b terms p_pbGL (upper triangle, CAPRI''s order of XX1)';
INSERT INTO value_units VALUES
  ('mkt_gl_demand_b_2030_recipe', 'b', NULL, 'open', 'gl_demand_b_2030_recipe.b: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/gl_demand_goods_2030_recipe.csv
CREATE TABLE mkt_gl_demand_goods_2030_recipe (
    rms VARCHAR NOT NULL,
    model_region VARCHAR NOT NULL,
    good VARCHAR NOT NULL,
    model_commodity VARCHAR,
    d DOUBLE NOT NULL,
    cpri DOUBLE NOT NULL,
    hcon DOUBLE NOT NULL,
    use DOUBLE NOT NULL,
    arm1p DOUBLE NOT NULL
);
COMMENT ON TABLE mkt_gl_demand_goods_2030_recipe IS 'capri-mod''s own calibration of CAPRI''s food demand system (Generalised Leontief) per behavioural region at the 2030 calibration point (block M1; market.gl_terms = ''recipe''): the commitments p_pdGL of capri-mod''s calibration, with CAPRI''s calibration point (CPRI, HCON, the uses, ARM1P of data_market_1730defaulta at CAL)';
INSERT INTO value_units VALUES
  ('mkt_gl_demand_goods_2030_recipe', 'd', NULL, 'open', 'gl_demand_goods_2030_recipe.d: unit to be established'),
  ('mkt_gl_demand_goods_2030_recipe', 'cpri', NULL, 'open', 'gl_demand_goods_2030_recipe.cpri: unit to be established'),
  ('mkt_gl_demand_goods_2030_recipe', 'hcon', NULL, 'open', 'gl_demand_goods_2030_recipe.hcon: unit to be established'),
  ('mkt_gl_demand_goods_2030_recipe', 'use', NULL, 'open', 'gl_demand_goods_2030_recipe.use: unit to be established'),
  ('mkt_gl_demand_goods_2030_recipe', 'arm1p', NULL, 'open', 'gl_demand_goods_2030_recipe.arm1p: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/gl_demand_regions_2030_recipe.csv
CREATE TABLE mkt_gl_demand_regions_2030_recipe (
    rms VARCHAR NOT NULL,
    model_region VARCHAR NOT NULL,
    Y DOUBLE NOT NULL,
    inha DOUBLE NOT NULL,
    max_rel_err DOUBLE NOT NULL,
    PRIMARY KEY (rms, model_region)
);
COMMENT ON TABLE mkt_gl_demand_regions_2030_recipe IS 'capri-mod''s own calibration of CAPRI''s food demand system (Generalised Leontief) per behavioural region at the 2030 calibration point (block M1; market.gl_terms = ''recipe''): income per head, inhabitants and the reproduction of CAPRI''s human consumption with capri-mod''s terms';
INSERT INTO value_units VALUES
  ('mkt_gl_demand_regions_2030_recipe', 'Y', NULL, 'open', 'gl_demand_regions_2030_recipe.Y: unit to be established'),
  ('mkt_gl_demand_regions_2030_recipe', 'inha', NULL, 'open', 'gl_demand_regions_2030_recipe.inha: unit to be established'),
  ('mkt_gl_demand_regions_2030_recipe', 'max_rel_err', NULL, 'open', 'gl_demand_regions_2030_recipe.max_rel_err: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/gl_demand_b_2030.csv
CREATE TABLE mkt_gl_demand_b_2030 (
    rms VARCHAR NOT NULL,
    i VARCHAR NOT NULL,
    j VARCHAR NOT NULL,
    b DOUBLE NOT NULL,
    PRIMARY KEY (rms, i, j)
);
COMMENT ON TABLE mkt_gl_demand_b_2030 IS 'CAPRI''s food demand system (Generalised Leontief) per behavioural region, for the market model: the b terms p_pbGL (upper triangle) of CAPRI''s 2030 calibration (elas_2_1730defaulta and data_market_1730defaulta at CAL; in capri_data/2017/market without the year until 4 December 2026) (tools/build/build_gl_demand.py --year 2030; KNOWN_ISSUES K253)';
INSERT INTO value_units VALUES
  ('mkt_gl_demand_b_2030', 'b', NULL, 'open', 'gl_demand_b_2030.b: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/gl_demand_goods_2030.csv
CREATE TABLE mkt_gl_demand_goods_2030 (
    rms VARCHAR NOT NULL,
    model_region VARCHAR NOT NULL,
    good VARCHAR NOT NULL,
    model_commodity VARCHAR,
    d DOUBLE NOT NULL,
    cpri DOUBLE NOT NULL,
    hcon DOUBLE NOT NULL,
    use DOUBLE NOT NULL,
    arm1p DOUBLE NOT NULL
);
COMMENT ON TABLE mkt_gl_demand_goods_2030 IS 'CAPRI''s food demand system (Generalised Leontief) per behavioural region, for the market model: the commitments p_pdGL and the calibration point (CPRI, HCON, the uses, ARM1P) of CAPRI''s 2030 calibration (elas_2_1730defaulta and data_market_1730defaulta at CAL; in capri_data/2017/market without the year until 4 December 2026) (tools/build/build_gl_demand.py --year 2030; KNOWN_ISSUES K253)';
INSERT INTO value_units VALUES
  ('mkt_gl_demand_goods_2030', 'd', NULL, 'open', 'gl_demand_goods_2030.d: unit to be established'),
  ('mkt_gl_demand_goods_2030', 'cpri', NULL, 'open', 'gl_demand_goods_2030.cpri: unit to be established'),
  ('mkt_gl_demand_goods_2030', 'hcon', NULL, 'open', 'gl_demand_goods_2030.hcon: unit to be established'),
  ('mkt_gl_demand_goods_2030', 'use', NULL, 'open', 'gl_demand_goods_2030.use: unit to be established'),
  ('mkt_gl_demand_goods_2030', 'arm1p', NULL, 'open', 'gl_demand_goods_2030.arm1p: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/gl_demand_regions_2030.csv
CREATE TABLE mkt_gl_demand_regions_2030 (
    rms VARCHAR NOT NULL,
    model_region VARCHAR NOT NULL,
    Y DOUBLE NOT NULL,
    inha DOUBLE NOT NULL,
    max_rel_err DOUBLE NOT NULL,
    PRIMARY KEY (rms, model_region)
);
COMMENT ON TABLE mkt_gl_demand_regions_2030 IS 'CAPRI''s food demand system (Generalised Leontief) per behavioural region, for the market model: income per head, inhabitants and the reproduction of CAPRI''s human consumption with the file''s commitments at the point of CAPRI''s 2030 calibration (elas_2_1730defaulta and data_market_1730defaulta at CAL; in capri_data/2017/market without the year until 4 December 2026) (tools/build/build_gl_demand.py --year 2030; KNOWN_ISSUES K253)';
INSERT INTO value_units VALUES
  ('mkt_gl_demand_regions_2030', 'Y', NULL, 'open', 'gl_demand_regions_2030.Y: unit to be established'),
  ('mkt_gl_demand_regions_2030', 'inha', NULL, 'open', 'gl_demand_regions_2030.inha: unit to be established'),
  ('mkt_gl_demand_regions_2030', 'max_rel_err', NULL, 'open', 'gl_demand_regions_2030.max_rel_err: unit to be established');

-- file: capri_data/2017/market/gl_demand_b_2017.csv
CREATE TABLE mkt_gl_demand_b_2017 (
    rms VARCHAR NOT NULL,
    i VARCHAR NOT NULL,
    j VARCHAR NOT NULL,
    b DOUBLE NOT NULL,
    PRIMARY KEY (rms, i, j)
);
COMMENT ON TABLE mkt_gl_demand_b_2017 IS 'CAPRI''s food demand system (Generalised Leontief) per behavioural region, for the market model: the b terms p_pbGL (upper triangle) of the base year''s terms from CAPRI''s 2030 calibration elas_2_1730defaulta (tools/lib/_calibration.py: the project lead''s choice (b) of 4 December 2026, in place of the 1717 copy of the installation''s last calibration, 2050''s) at CAL, on CAPRI''s ex-post point, Data_CAL at BAS (arm/load_cal.gms); the commitments do not reproduce the point''s human consumption (max_rel_err up to 71) and are re-fitted at the run''s start, as CAPRI''s ex-post simulation does (arm/recalibrate_commitments.gms) (tools/build/build_gl_demand.py --year 2017; KNOWN_ISSUES K253)';
INSERT INTO value_units VALUES
  ('mkt_gl_demand_b_2017', 'b', NULL, 'open', 'gl_demand_b_2017.b: unit to be established');

-- file: capri_data/2017/market/gl_demand_goods_2017.csv
CREATE TABLE mkt_gl_demand_goods_2017 (
    rms VARCHAR NOT NULL,
    model_region VARCHAR NOT NULL,
    good VARCHAR NOT NULL,
    model_commodity VARCHAR,
    d DOUBLE NOT NULL,
    cpri DOUBLE NOT NULL,
    hcon DOUBLE NOT NULL,
    use DOUBLE NOT NULL,
    arm1p DOUBLE NOT NULL
);
COMMENT ON TABLE mkt_gl_demand_goods_2017 IS 'CAPRI''s food demand system (Generalised Leontief) per behavioural region, for the market model: the commitments p_pdGL and the calibration point (CPRI, HCON, the uses, ARM1P) of the base year''s terms from CAPRI''s 2030 calibration elas_2_1730defaulta (tools/lib/_calibration.py: the project lead''s choice (b) of 4 December 2026, in place of the 1717 copy of the installation''s last calibration, 2050''s) at CAL, on CAPRI''s ex-post point, Data_CAL at BAS (arm/load_cal.gms); the commitments do not reproduce the point''s human consumption (max_rel_err up to 71) and are re-fitted at the run''s start, as CAPRI''s ex-post simulation does (arm/recalibrate_commitments.gms) (tools/build/build_gl_demand.py --year 2017; KNOWN_ISSUES K253)';
INSERT INTO value_units VALUES
  ('mkt_gl_demand_goods_2017', 'd', NULL, 'open', 'gl_demand_goods_2017.d: unit to be established'),
  ('mkt_gl_demand_goods_2017', 'cpri', NULL, 'open', 'gl_demand_goods_2017.cpri: unit to be established'),
  ('mkt_gl_demand_goods_2017', 'hcon', NULL, 'open', 'gl_demand_goods_2017.hcon: unit to be established'),
  ('mkt_gl_demand_goods_2017', 'use', NULL, 'open', 'gl_demand_goods_2017.use: unit to be established'),
  ('mkt_gl_demand_goods_2017', 'arm1p', NULL, 'open', 'gl_demand_goods_2017.arm1p: unit to be established');

-- file: capri_data/2017/market/gl_demand_regions_2017.csv
CREATE TABLE mkt_gl_demand_regions_2017 (
    rms VARCHAR NOT NULL,
    model_region VARCHAR NOT NULL,
    Y DOUBLE NOT NULL,
    inha DOUBLE NOT NULL,
    max_rel_err DOUBLE NOT NULL,
    PRIMARY KEY (rms, model_region)
);
COMMENT ON TABLE mkt_gl_demand_regions_2017 IS 'CAPRI''s food demand system (Generalised Leontief) per behavioural region, for the market model: income per head, inhabitants and the reproduction of CAPRI''s human consumption with the file''s commitments at the point of the base year''s terms from CAPRI''s 2030 calibration elas_2_1730defaulta (tools/lib/_calibration.py: the project lead''s choice (b) of 4 December 2026, in place of the 1717 copy of the installation''s last calibration, 2050''s) at CAL, on CAPRI''s ex-post point, Data_CAL at BAS (arm/load_cal.gms); the commitments do not reproduce the point''s human consumption (max_rel_err up to 71) and are re-fitted at the run''s start, as CAPRI''s ex-post simulation does (arm/recalibrate_commitments.gms) (tools/build/build_gl_demand.py --year 2017; KNOWN_ISSUES K253)';
INSERT INTO value_units VALUES
  ('mkt_gl_demand_regions_2017', 'Y', NULL, 'open', 'gl_demand_regions_2017.Y: unit to be established'),
  ('mkt_gl_demand_regions_2017', 'inha', NULL, 'open', 'gl_demand_regions_2017.inha: unit to be established'),
  ('mkt_gl_demand_regions_2017', 'max_rel_err', NULL, 'open', 'gl_demand_regions_2017.max_rel_err: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/processing_nq_base_2030.csv
CREATE TABLE mkt_processing_nq_base_2030 (
    rms VARCHAR NOT NULL,
    model_region VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    proc_kt DOUBLE NOT NULL,
    use_kt DOUBLE NOT NULL,
    inpe DOUBLE NOT NULL,
    PRIMARY KEY (rms, model_region, commodity)
);
COMMENT ON TABLE mkt_processing_nq_base_2030 IS 'CAPRI''s processing demand functions (arm/market_model.gms ProcNQ_) per behavioural region, for the market. (tools/build/build_processing_nq.py) The 2030 run''s (capri_data/2017/market/processing_nq_base.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_processing_nq_base_2030', 'proc_kt', NULL, 'open', 'processing_nq_base_2030.proc_kt: unit to be established'),
  ('mkt_processing_nq_base_2030', 'use_kt', NULL, 'open', 'processing_nq_base_2030.use_kt: unit to be established'),
  ('mkt_processing_nq_base_2030', 'inpe', NULL, 'open', 'processing_nq_base_2030.inpe: unit to be established');

-- file: capri_data/2017/market/processing_nq_base_2017.csv
CREATE TABLE mkt_processing_nq_base_2017 (
    rms VARCHAR NOT NULL,
    model_region VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    proc_kt DOUBLE NOT NULL,
    use_kt DOUBLE NOT NULL,
    inpe DOUBLE NOT NULL,
    PRIMARY KEY (rms, model_region, commodity)
);
COMMENT ON TABLE mkt_processing_nq_base_2017 IS 'CAPRI''s processing demand functions (arm/market_model.gms ProcNQ_) per behavioural region, for the market. (tools/build/build_processing_nq.py) The base year''s: CAPRI''s processing and use at the ex-post point, Data_CAL BAS, P_INPE at the base year (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_processing_nq_base_2017', 'proc_kt', NULL, 'open', 'processing_nq_base_2017.proc_kt: unit to be established'),
  ('mkt_processing_nq_base_2017', 'use_kt', NULL, 'open', 'processing_nq_base_2017.use_kt: unit to be established'),
  ('mkt_processing_nq_base_2017', 'inpe', NULL, 'open', 'processing_nq_base_2017.inpe: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/processing_nq_hessian_2030.csv
CREATE TABLE mkt_processing_nq_hessian_2030 (
    rms VARCHAR NOT NULL,
    model_region VARCHAR NOT NULL,
    x VARCHAR NOT NULL,
    y VARCHAR NOT NULL,
    h DOUBLE NOT NULL,
    arm1p_x DOUBLE NOT NULL,
    arm1p_y DOUBLE NOT NULL,
    PRIMARY KEY (rms, model_region, x, y)
);
COMMENT ON TABLE mkt_processing_nq_hessian_2030 IS 'CAPRI''s processing demand functions (arm/market_model.gms ProcNQ_) per behavioural region, for the market. (tools/build/build_processing_nq.py) The 2030 run''s (capri_data/2017/market/processing_nq_hessian.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_processing_nq_hessian_2030', 'h', NULL, 'open', 'processing_nq_hessian_2030.h: unit to be established'),
  ('mkt_processing_nq_hessian_2030', 'arm1p_x', NULL, 'open', 'processing_nq_hessian_2030.arm1p_x: unit to be established'),
  ('mkt_processing_nq_hessian_2030', 'arm1p_y', NULL, 'open', 'processing_nq_hessian_2030.arm1p_y: unit to be established');

-- file: capri_data/2017/market/processing_nq_hessian_2017.csv
CREATE TABLE mkt_processing_nq_hessian_2017 (
    rms VARCHAR NOT NULL,
    model_region VARCHAR NOT NULL,
    x VARCHAR NOT NULL,
    y VARCHAR NOT NULL,
    h DOUBLE NOT NULL,
    arm1p_x DOUBLE NOT NULL,
    arm1p_y DOUBLE NOT NULL,
    PRIMARY KEY (rms, model_region, x, y)
);
COMMENT ON TABLE mkt_processing_nq_hessian_2017 IS 'CAPRI''s processing demand functions (arm/market_model.gms ProcNQ_) per behavioural region, for the market. (tools/build/build_processing_nq.py) The base year''s: the Hessian of CAPRI''s 2030 calibration (the project lead''s choice (b)) with the Armington prices at the ex-post point, Data_CAL BAS (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_processing_nq_hessian_2017', 'h', NULL, 'open', 'processing_nq_hessian_2017.h: unit to be established'),
  ('mkt_processing_nq_hessian_2017', 'arm1p_x', NULL, 'open', 'processing_nq_hessian_2017.arm1p_x: unit to be established'),
  ('mkt_processing_nq_hessian_2017', 'arm1p_y', NULL, 'open', 'processing_nq_hessian_2017.arm1p_y: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/processing_seeds_2030.csv
CREATE TABLE mkt_processing_seeds_2030 (
    rms VARCHAR NOT NULL,
    model_region VARCHAR NOT NULL,
    seed VARCHAR NOT NULL,
    oil VARCHAR NOT NULL,
    cake VARCHAR NOT NULL,
    proc_kt DOUBLE NOT NULL,
    arm1p_seed DOUBLE NOT NULL,
    prcy_oil DOUBLE NOT NULL,
    prcy_cake DOUBLE NOT NULL,
    ppri_oil DOUBLE NOT NULL,
    ppri_cake DOUBLE NOT NULL,
    prod_oil_kt DOUBLE NOT NULL,
    prod_cake_kt DOUBLE NOT NULL,
    rho_proc DOUBLE NOT NULL,
    PRIMARY KEY (rms, model_region, seed, oil, cake)
);
COMMENT ON TABLE mkt_processing_seeds_2030 IS 'CAPRI''s oilseed crushing per behavioural region, for the market''s processing block (arm/market_model.gms ProcMargO_, (tools/build/build_processing_seeds.py) The 2030 run''s (capri_data/2017/market/processing_seeds.csv until 4 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_processing_seeds_2030', 'proc_kt', NULL, 'open', 'processing_seeds_2030.proc_kt: unit to be established'),
  ('mkt_processing_seeds_2030', 'arm1p_seed', NULL, 'open', 'processing_seeds_2030.arm1p_seed: unit to be established'),
  ('mkt_processing_seeds_2030', 'prcy_oil', NULL, 'open', 'processing_seeds_2030.prcy_oil: unit to be established'),
  ('mkt_processing_seeds_2030', 'prcy_cake', NULL, 'open', 'processing_seeds_2030.prcy_cake: unit to be established'),
  ('mkt_processing_seeds_2030', 'ppri_oil', NULL, 'open', 'processing_seeds_2030.ppri_oil: unit to be established'),
  ('mkt_processing_seeds_2030', 'ppri_cake', NULL, 'open', 'processing_seeds_2030.ppri_cake: unit to be established'),
  ('mkt_processing_seeds_2030', 'prod_oil_kt', NULL, 'open', 'processing_seeds_2030.prod_oil_kt: unit to be established'),
  ('mkt_processing_seeds_2030', 'prod_cake_kt', NULL, 'open', 'processing_seeds_2030.prod_cake_kt: unit to be established'),
  ('mkt_processing_seeds_2030', 'rho_proc', NULL, 'open', 'processing_seeds_2030.rho_proc: unit to be established');

-- file: capri_data/2017/market/processing_seeds_2017.csv
CREATE TABLE mkt_processing_seeds_2017 (
    rms VARCHAR NOT NULL,
    model_region VARCHAR NOT NULL,
    seed VARCHAR NOT NULL,
    oil VARCHAR NOT NULL,
    cake VARCHAR NOT NULL,
    proc_kt DOUBLE NOT NULL,
    arm1p_seed DOUBLE NOT NULL,
    prcy_oil DOUBLE NOT NULL,
    prcy_cake DOUBLE NOT NULL,
    ppri_oil DOUBLE NOT NULL,
    ppri_cake DOUBLE NOT NULL,
    prod_oil_kt DOUBLE NOT NULL,
    prod_cake_kt DOUBLE NOT NULL,
    rho_proc DOUBLE NOT NULL,
    PRIMARY KEY (rms, model_region, seed, oil, cake)
);
COMMENT ON TABLE mkt_processing_seeds_2017 IS 'CAPRI''s oilseed crushing per behavioural region, for the market''s processing block (arm/market_model.gms ProcMargO_, (tools/build/build_processing_seeds.py) The base year''s (CAPRI''s ex-post point, Data_CAL BAS; tools/build/build_processing_seeds.py --year 2017; KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_processing_seeds_2017', 'proc_kt', NULL, 'open', 'processing_seeds_2017.proc_kt: unit to be established'),
  ('mkt_processing_seeds_2017', 'arm1p_seed', NULL, 'open', 'processing_seeds_2017.arm1p_seed: unit to be established'),
  ('mkt_processing_seeds_2017', 'prcy_oil', NULL, 'open', 'processing_seeds_2017.prcy_oil: unit to be established'),
  ('mkt_processing_seeds_2017', 'prcy_cake', NULL, 'open', 'processing_seeds_2017.prcy_cake: unit to be established'),
  ('mkt_processing_seeds_2017', 'ppri_oil', NULL, 'open', 'processing_seeds_2017.ppri_oil: unit to be established'),
  ('mkt_processing_seeds_2017', 'ppri_cake', NULL, 'open', 'processing_seeds_2017.ppri_cake: unit to be established'),
  ('mkt_processing_seeds_2017', 'prod_oil_kt', NULL, 'open', 'processing_seeds_2017.prod_oil_kt: unit to be established'),
  ('mkt_processing_seeds_2017', 'prod_cake_kt', NULL, 'open', 'processing_seeds_2017.prod_cake_kt: unit to be established'),
  ('mkt_processing_seeds_2017', 'rho_proc', NULL, 'open', 'processing_seeds_2017.rho_proc: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/sugar_processing_2030.csv
CREATE TABLE mkt_sugar_processing_2030 (
    ms VARCHAR NOT NULL,
    beet_grof_kt DOUBLE NOT NULL,
    beet_prcm_kt DOUBLE NOT NULL,
    sugar_mapr_kt DOUBLE NOT NULL,
    prcy DOUBLE NOT NULL,
    sugar_per_beet DOUBLE NOT NULL,
    PRIMARY KEY (ms)
);
COMMENT ON TABLE mkt_sugar_processing_2030 IS 'CAPRI''s sugar processing per member state: white sugar from sugar beet (arm/data_cal.gms, set_prices.gms). (tools/build/build_sugar_processing.py) The 2030 run''s (capri_data/2017/market/sugar_processing.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_sugar_processing_2030', 'beet_grof_kt', NULL, 'open', 'sugar_processing_2030.beet_grof_kt: unit to be established'),
  ('mkt_sugar_processing_2030', 'beet_prcm_kt', NULL, 'open', 'sugar_processing_2030.beet_prcm_kt: unit to be established'),
  ('mkt_sugar_processing_2030', 'sugar_mapr_kt', NULL, 'open', 'sugar_processing_2030.sugar_mapr_kt: unit to be established'),
  ('mkt_sugar_processing_2030', 'prcy', NULL, 'open', 'sugar_processing_2030.prcy: unit to be established'),
  ('mkt_sugar_processing_2030', 'sugar_per_beet', NULL, 'open', 'sugar_processing_2030.sugar_per_beet: unit to be established');

-- file: capri_data/2017/market/sugar_processing_2017.csv
CREATE TABLE mkt_sugar_processing_2017 (
    ms VARCHAR NOT NULL,
    beet_grof_kt DOUBLE NOT NULL,
    beet_prcm_kt DOUBLE NOT NULL,
    sugar_mapr_kt DOUBLE NOT NULL,
    prcy DOUBLE NOT NULL,
    sugar_per_beet DOUBLE NOT NULL,
    PRIMARY KEY (ms)
);
COMMENT ON TABLE mkt_sugar_processing_2017 IS 'CAPRI''s sugar processing per member state: white sugar from sugar beet (arm/data_cal.gms, set_prices.gms). (tools/build/build_sugar_processing.py) The base year''s: CAPRI''s base-year data, sim_ini_21730''s DATA at BAS (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_sugar_processing_2017', 'beet_grof_kt', NULL, 'open', 'sugar_processing_2017.beet_grof_kt: unit to be established'),
  ('mkt_sugar_processing_2017', 'beet_prcm_kt', NULL, 'open', 'sugar_processing_2017.beet_prcm_kt: unit to be established'),
  ('mkt_sugar_processing_2017', 'sugar_mapr_kt', NULL, 'open', 'sugar_processing_2017.sugar_mapr_kt: unit to be established'),
  ('mkt_sugar_processing_2017', 'prcy', NULL, 'open', 'sugar_processing_2017.prcy: unit to be established'),
  ('mkt_sugar_processing_2017', 'sugar_per_beet', NULL, 'open', 'sugar_processing_2017.sugar_per_beet: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/use_components_2030.csv
CREATE TABLE mkt_use_components_2030 (
    rms VARCHAR NOT NULL,
    model_region VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    hcon_kt DOUBLE NOT NULL,
    feed_kt DOUBLE NOT NULL,
    proc_kt DOUBLE NOT NULL,
    biof_kt DOUBLE NOT NULL,
    arm1_kt DOUBLE,
    PRIMARY KEY (rms, model_region, commodity)
);
COMMENT ON TABLE mkt_use_components_2030 IS 'CAPRI''s Armington use split into its four components per behavioural region (arm/market_model.gms ArmBal1_): (tools/build/build_use_components.py) The 2030 run''s (capri_data/2017/market/use_components.csv until 4 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_use_components_2030', 'hcon_kt', NULL, 'open', 'use_components_2030.hcon_kt: unit to be established'),
  ('mkt_use_components_2030', 'feed_kt', NULL, 'open', 'use_components_2030.feed_kt: unit to be established'),
  ('mkt_use_components_2030', 'proc_kt', NULL, 'open', 'use_components_2030.proc_kt: unit to be established'),
  ('mkt_use_components_2030', 'biof_kt', NULL, 'open', 'use_components_2030.biof_kt: unit to be established'),
  ('mkt_use_components_2030', 'arm1_kt', NULL, 'open', 'use_components_2030.arm1_kt: unit to be established');

-- file: capri_data/2017/market/use_components_2017.csv
CREATE TABLE mkt_use_components_2017 (
    rms VARCHAR NOT NULL,
    model_region VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    hcon_kt DOUBLE NOT NULL,
    feed_kt DOUBLE NOT NULL,
    proc_kt DOUBLE NOT NULL,
    biof_kt DOUBLE NOT NULL,
    arm1_kt DOUBLE,
    PRIMARY KEY (rms, model_region, commodity)
);
COMMENT ON TABLE mkt_use_components_2017 IS 'CAPRI''s Armington use split into its four components per behavioural region (arm/market_model.gms ArmBal1_): (tools/build/build_use_components.py) The base year''s (CAPRI''s ex-post point, Data_CAL BAS; tools/build/build_use_components.py --year 2017; KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_use_components_2017', 'hcon_kt', NULL, 'open', 'use_components_2017.hcon_kt: unit to be established'),
  ('mkt_use_components_2017', 'feed_kt', NULL, 'open', 'use_components_2017.feed_kt: unit to be established'),
  ('mkt_use_components_2017', 'proc_kt', NULL, 'open', 'use_components_2017.proc_kt: unit to be established'),
  ('mkt_use_components_2017', 'biof_kt', NULL, 'open', 'use_components_2017.biof_kt: unit to be established'),
  ('mkt_use_components_2017', 'arm1_kt', NULL, 'open', 'use_components_2017.arm1_kt: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/welfare_base_2030.csv
CREATE TABLE mkt_welfare_base_2030 (
    rms VARCHAR NOT NULL,
    model_region VARCHAR NOT NULL,
    component VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (rms, model_region, component)
);
COMMENT ON TABLE mkt_welfare_base_2030 IS 'CAPRI''s welfare report levels at the calibration point (reports/welfare.gms): the base terms CAPRI adds to each (tools/build/build_welfare_base.py)';
INSERT INTO value_units VALUES
  ('mkt_welfare_base_2030', 'value', NULL, 'open', 'welfare_base_2030.value: unit to be established');

-- file: capri_data/2017/market/welfare_base_2017.csv
CREATE TABLE mkt_welfare_base_2017 (
    rms VARCHAR NOT NULL,
    model_region VARCHAR NOT NULL,
    component VARCHAR NOT NULL,
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (rms, model_region, component)
);
COMMENT ON TABLE mkt_welfare_base_2017 IS 'CAPRI''s welfare report levels at the base year''s calibration point (DATA_CAL at BAS, the NQ Hessians of the base year''s terms from CAPRI''s 2030 calibration elas_2_1730defaulta (tools/lib/_calibration.py: the project lead''s choice (b) of 4 December 2026, in place of the 1717 copy of the installation''s last calibration, 2050''s), market_base_1717''s PROCMARG at 2017) (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_welfare_base.py --year 2017)';
INSERT INTO value_units VALUES
  ('mkt_welfare_base_2017', 'value', NULL, 'open', 'welfare_base_2017.value: unit to be established');

-- file: capri_data/2017/market/dairy_world_baseline.csv
CREATE TABLE mkt_dairy_world_baseline (
    region VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL CHECK ("item" IN ('production', 'consumption', 'imports', 'exports')),
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, commodity, "item")
);
COMMENT ON TABLE mkt_dairy_world_baseline IS 'CAPRI''s base-period balances of the dairy products per model trade region (FAO_agg p_dataMarket, fao_agg_17_datamarket, year BAS: MAPR production, DOMM consumption, IMPT, EXPT), EU27 for reference; tools/build/build_dairy_world_markets.py; dairy_world_baseline.json until 31 October 2026 (capri_mod/data/nested_tables.py)';
INSERT INTO value_units VALUES
  ('mkt_dairy_world_baseline', 'value', 'U_1000t', 'builder', 'dairy_world_baseline.value: CAPRI''s tonnes / 1000 (the builder)');

-- file: capri_data/2017/market/world_market_baseline.csv
CREATE TABLE mkt_world_market_baseline (
    region VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL CHECK ("item" IN ('production', 'consumption', 'imports', 'exports')),
    "value" DOUBLE NOT NULL,
    PRIMARY KEY (region, commodity, "item")
);
COMMENT ON TABLE mkt_world_market_baseline IS 'CAPRI''s base-period balances of the market products per model trade region (FAO_agg p_dataMarket, fao_agg_17_datamarket, year BAS: MAPR production, DOMM consumption, IMPT, EXPT; EU27 the sum of the member states); tools/build/build_world_market_baseline.py; world_market_baseline.json until 31 October 2026 (capri_mod/data/nested_tables.py)';
INSERT INTO value_units VALUES
  ('mkt_world_market_baseline', 'value', 'U_1000t', 'builder', 'world_market_baseline.value: CAPRI''s tonnes / 1000 (the builder)');

-- file: capri_data/2017/market/world_market_baseline_products.csv
CREATE TABLE mkt_world_market_baseline_products (
    product VARCHAR NOT NULL,
    capri_product VARCHAR NOT NULL REFERENCES capri_xx (code),
    PRIMARY KEY (product, capri_product)
);
COMMENT ON TABLE mkt_world_market_baseline_products IS 'the model products of world_market_baseline.csv and the CAPRI products whose FAO_agg balances each sums (tools/build/build_world_market_baseline.py MODEL; the "_products" of world_market_baseline.json until 31 October 2026)';

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/feed_demand_nonEU_2030.csv
CREATE TABLE mkt_feed_demand_noneu_2030 (
    region VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    feed_share DOUBLE NOT NULL CHECK (feed_share > 0 AND feed_share <= 1),
    PRIMARY KEY (region, commodity)
);
COMMENT ON TABLE mkt_feed_demand_noneu_2030 IS 'non-EU feed demand per model trade region and product at CAPRI''s 2030 calibration point: feed share = sum FEED / sum (HCON + FEED + PROC + BIOF) over the trade region''s CAPRI regions (data_market_1730defaulta CAL); tools/build/build_feed_demand_nonEU.py; feed_demand_nonEU.json until 31 October 2026 (capri_mod/data/nested_tables.py) The 2030 run''s (capri_data/2017/market/feed_demand_nonEU.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_feed_demand_noneu_2030', 'feed_share', NULL, 'open', 'feed_demand_nonEU_2030.feed_share: a share (the builder)');

-- file: capri_data/2017/market/feed_demand_nonEU_2017.csv
CREATE TABLE mkt_feed_demand_noneu_2017 (
    region VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    feed_share DOUBLE NOT NULL CHECK (feed_share > 0 AND feed_share <= 1),
    PRIMARY KEY (region, commodity)
);
COMMENT ON TABLE mkt_feed_demand_noneu_2017 IS 'non-EU feed demand per model trade region and product at the base year''s point (Data_CAL BAS): feed share = sum FEED / sum (HCON + FEED + PROC + BIOF) over the trade region''s CAPRI regions (data_market_1730defaulta CAL); tools/build/build_feed_demand_nonEU.py; feed_demand_nonEU.json until 31 October 2026 (capri_mod/data/nested_tables.py) The base year''s: the feed shares at Data_CAL BAS (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_feed_demand_noneu_2017', 'feed_share', NULL, 'open', 'feed_demand_nonEU_2017.feed_share: a share (the builder)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/feed_demand_nonEU_2030_elasticities.csv
CREATE TABLE mkt_feed_demand_noneu_elasticities_2030 (
    region VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    price_of VARCHAR NOT NULL,
    elasticity DOUBLE NOT NULL,
    PRIMARY KEY (region, commodity, price_of)
);
COMMENT ON TABLE mkt_feed_demand_noneu_elasticities_2030 IS 'CAPRI''s feed demand elasticities p_ElasFeed(RMS, feed, price-of, ''CAL'') (elas_2_1730defaulta), feed-weighted over the CAPRI regions of a trade region (tools/build/build_feed_demand_nonEU.py) The 2030 run''s (capri_data/2017/market/feed_demand_nonEU_elasticities.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_feed_demand_noneu_elasticities_2030', 'elasticity', NULL, 'open', 'feed_demand_nonEU_2030_elasticities.elasticity: an elasticity (the builder)');

-- file: capri_data/2017/market/feed_demand_nonEU_2017_elasticities.csv
CREATE TABLE mkt_feed_demand_noneu_elasticities_2017 (
    region VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    price_of VARCHAR NOT NULL,
    elasticity DOUBLE NOT NULL,
    PRIMARY KEY (region, commodity, price_of)
);
COMMENT ON TABLE mkt_feed_demand_noneu_elasticities_2017 IS 'CAPRI''s feed demand elasticities p_ElasFeed(RMS, feed, price-of, ''CAL'') (elas_2_1730defaulta), feed-weighted over the CAPRI regions of a trade region (tools/build/build_feed_demand_nonEU.py) The base year''s: CAPRI''s 2030 calibration''s p_ElasFeed (the project lead''s choice (b)), the feed-weighted means with the base year''s feed (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('mkt_feed_demand_noneu_elasticities_2017', 'elasticity', NULL, 'open', 'feed_demand_nonEU_2017_elasticities.elasticity: an elasticity (the builder)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/feed_demand_nonEU_2030_capri_regions.csv
CREATE TABLE mkt_feed_demand_noneu_capri_regions_2030 (
    region VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    capri_region VARCHAR NOT NULL,
    PRIMARY KEY (region, commodity, capri_region)
);
COMMENT ON TABLE mkt_feed_demand_noneu_capri_regions_2030 IS 'the CAPRI regions whose feed functions make a trade region''s feed demand of a product (tools/build/build_feed_demand_nonEU.py) The 2030 run''s (capri_data/2017/market/feed_demand_nonEU_capri_regions.csv until 5 December 2026, KNOWN_ISSUES K253).';

-- file: capri_data/2017/market/feed_demand_nonEU_2017_capri_regions.csv
CREATE TABLE mkt_feed_demand_noneu_capri_regions_2017 (
    region VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    capri_region VARCHAR NOT NULL,
    PRIMARY KEY (region, commodity, capri_region)
);
COMMENT ON TABLE mkt_feed_demand_noneu_capri_regions_2017 IS 'the CAPRI regions whose feed functions make a trade region''s feed demand of a product (tools/build/build_feed_demand_nonEU.py) The base year''s: the CAPRI regions with feed at Data_CAL BAS (KNOWN_ISSUES K253).';

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/border_measures_2030.csv
CREATE TABLE mkt_border_measures_2030 (
    importer VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    kind VARCHAR NOT NULL CHECK (kind IN ('entry_price', 'flex_levy')),
    price DOUBLE NOT NULL,
    tars DOUBLE NOT NULL,
    importer_regions VARCHAR NOT NULL,
    free_regions VARCHAR,
    PRIMARY KEY (importer, commodity)
);
COMMENT ON TABLE mkt_border_measures_2030 IS 'CAPRI''s entry prices (DATA TriggerP) and flexible levies (DATA MinBordP) per importer policy block and model commodity, with the bound specific rate DATA TARS and the free-trade exporters (p_doubleZero), from sim_ini_21730 CUR (tools/build/build_bilateral_market.py build_border_measures; docs/dev/MARKET_TRQ_PORT.md, stage 6).';
INSERT INTO value_units VALUES
  ('mkt_border_measures_2030', 'price', 'U_EuPerTon', 'builder', 'CAPRI DATA TriggerP or MinBordP'),
  ('mkt_border_measures_2030', 'tars', 'U_EuPerTon', 'builder', 'CAPRI DATA TARS');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/border_pairs_2030.csv
CREATE TABLE mkt_border_pairs_2030 (
    importer VARCHAR NOT NULL,
    exporter VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    entry_fac DOUBLE NOT NULL,
    pref_trig DOUBLE NOT NULL,
    exporter_regions VARCHAR NOT NULL,
    PRIMARY KEY (importer, exporter, commodity)
);
COMMENT ON TABLE mkt_border_pairs_2030 IS 'CAPRI''s entry price pairs: p_entryPriceFac and the preferential trigger price PrefTrigPrice per pair of policy blocks and model commodity (sim_ini_21730 CUR; the market listing) (tools/build/build_bilateral_market.py build_border_measures).';
INSERT INTO value_units VALUES
  ('mkt_border_pairs_2030', 'entry_fac', 'U_ratio', 'builder', 'CAPRI p_entryPriceFac, a calibration factor of the entry price driver (dimensionless)'),
  ('mkt_border_pairs_2030', 'pref_trig', 'U_EuPerTon', 'builder', 'CAPRI p_trqBilat PrefTrigPrice');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/border_levy_pairs_2030.csv
CREATE TABLE mkt_border_levy_pairs_2030 (
    importer VARCHAR NOT NULL,
    exporter VARCHAR NOT NULL,
    commodity VARCHAR NOT NULL,
    tars DOUBLE NOT NULL,
    exporter_regions VARCHAR NOT NULL,
    PRIMARY KEY (importer, exporter, commodity)
);
COMMENT ON TABLE mkt_border_levy_pairs_2030 IS 'The pairs of policy blocks whose own specific tariff (CAPRI''s v_tarSpec, fixed outside the quotas) cuts the flexible levy at another value than the measure''s bound rate DATA TARS: the EU''s preferences of 0 (sugar from AFR_LDC, ASOCE_LDC, BGD, ETH, NGA), from data_market_1730defaulta (tools/build/build_bilateral_market.py build_border_levy_pairs; KNOWN_ISSUES K282).';
INSERT INTO value_units VALUES
  ('mkt_border_levy_pairs_2030', 'tars', 'U_EuPerTon', 'builder', 'CAPRI v_tarSpec of the pair (its bounds equal)');

-- file: capri_data/2017/market/policy_blocks.csv
CREATE TABLE mkt_policy_blocks (
    region VARCHAR NOT NULL,
    block VARCHAR NOT NULL,
    PRIMARY KEY (region)
);
COMMENT ON TABLE mkt_policy_blocks IS 'Each model market region''s CAPRI policy block (codes/capri/RM_TO_RMTP.csv; the EU''s two market regions in block EU) (tools/build/build_bilateral_market.py build_border_measures).';

-- file: capri_data/2017/market/raw_milk_prices_2017.csv
CREATE TABLE mkt_raw_milk_prices_2017 (
    region VARCHAR NOT NULL,
    pmrk DOUBLE NOT NULL,
    PRIMARY KEY (region)
);
COMMENT ON TABLE mkt_raw_milk_prices_2017 IS 'CAPRI''s raw milk market price (DATA PMRK MILK) per market region, 2017: with the bilateral regions'' PMRK the market''s reference price levels (tools/build/build_bilateral_market.py build_raw_milk_prices).';
INSERT INTO value_units VALUES
  ('mkt_raw_milk_prices_2017', 'pmrk', 'U_EuPerTon', 'builder', 'CAPRI DATA PMRK MILK');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/raw_milk_prices_2030.csv
CREATE TABLE mkt_raw_milk_prices_2030 (
    region VARCHAR NOT NULL,
    pmrk DOUBLE NOT NULL,
    PRIMARY KEY (region)
);
COMMENT ON TABLE mkt_raw_milk_prices_2030 IS 'CAPRI''s raw milk market price (DATA PMRK MILK) per market region, 2030: with the bilateral regions'' PMRK the market''s reference price levels (tools/build/build_bilateral_market.py build_raw_milk_prices).';
INSERT INTO value_units VALUES
  ('mkt_raw_milk_prices_2030', 'pmrk', 'U_EuPerTon', 'builder', 'CAPRI DATA PMRK MILK');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/rmssup_prod_trd_2030.csv
CREATE TABLE mkt_rmssup_prod_trd_2030 (
    rms VARCHAR NOT NULL,
    capri_x VARCHAR NOT NULL,
    x VARCHAR,
    prod_trd DOUBLE NOT NULL,
    PRIMARY KEY (rms, capri_x)
);
COMMENT ON TABLE mkt_rmssup_prod_trd_2030 IS 'CAPRI''s production at the trend of its supply regions, DATA(RMSSUP, "Prod", XX, "TRD"), of its 2030 Green Deal step''s market data (p_dataCopy of chk_market_data_greendeal_greendeal_scenarios, the raw set): the input of its per-loop rules for small supply cells (arm/simu_calibration_to_supply.gms l. 356-357, 374-379, 403-410; KNOWN_ISSUES K230); x the model''s market product, empty where the model''s market has none (tools/build/build_rmssup_prod_trd_2030.py)';
INSERT INTO value_units VALUES
  ('mkt_rmssup_prod_trd_2030', 'prod_trd', 'U_1000t', 'capri', 'CAPRI''s DATA(RMSSUP, "Prod", XX, "TRD"), 1000 t; EPS records as 0');


-- file: capri_data/2017/market/rmssup_prod_trd_2017.csv
CREATE TABLE mkt_rmssup_prod_trd_2017 (
    rms VARCHAR NOT NULL,
    capri_x VARCHAR NOT NULL,
    x VARCHAR,
    prod_trd DOUBLE NOT NULL,
    PRIMARY KEY (rms, capri_x)
);
COMMENT ON TABLE mkt_rmssup_prod_trd_2017 IS 'CAPRI''s production of its supply regions at the trend in a base-year run, DATA(RMSSUP, PROD, XX, BAS) of sim_ini_21730 (CAPRI''s ex-post: TRD = BAS, capmod/load_base_data_and_trends.gms l. 653-654) (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_rmssup_prod_trd_2030.py --year 2017)';
INSERT INTO value_units VALUES
  ('mkt_rmssup_prod_trd_2017', 'prod_trd', 'U_1000t', 'capri', 'CAPRI''s DATA(RMSSUP, "PROD", XX, "BAS"), the trend of its ex-post mode, 1000 t; EPS records as 0');
