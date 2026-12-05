-- The non-EU feed demand functions and feed energy balance (audit M3), the EU's cake feed weights and EU supply
-- elasticities. Long files: the unit of each numeric column is in value_units (99_rules.sql).

-- file: capri_data/2017/market/feed_cal_content.csv
CREATE TABLE feed_cal_content (
    product VARCHAR PRIMARY KEY REFERENCES capri_xx (code),
    kcal_per_kg DOUBLE NOT NULL CHECK (kcal_per_kg > 0)
);
COMMENT ON TABLE feed_cal_content IS 'CAPRI''s calorie content per market product, p_calContent = p_nutrientCont(x, Energ_cal) of dat/arm/nutrient_cont_usda.gdx (arm/market_model.gms l. 300-313; tools/build/build_feed_energy.py)';
INSERT INTO value_units VALUES ('feed_cal_content', 'kcal_per_kg', 'U_kcalPerKg', 'capri', 'USDA Energ_cal per kg, CAPRI''s p_calContent');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/noneu_feed_energy_2030.csv
CREATE TABLE noneu_feed_energy_2030 (
    rms VARCHAR PRIMARY KEY REFERENCES rms_to_rm (rms),
    rm VARCHAR NOT NULL REFERENCES capri_rall (code),
    fede_kcal DOUBLE NOT NULL CHECK (fede_kcal > 0),
    fede_price DOUBLE NOT NULL CHECK (fede_price > 0),
    ave_feed_cost DOUBLE NOT NULL CHECK (ave_feed_cost > 0),
    feed_cost_share DOUBLE NOT NULL CHECK (feed_cost_share >= 0.7),
    solves INTEGER NOT NULL CHECK (solves BETWEEN 1 AND 100)
);
COMMENT ON TABLE noneu_feed_energy_2030 IS 'the feed energy balance of CAPRI''s non-EU behavioural regions without supply models at the 2030 calibration: FEDE quantity and price (arm/market1.gms l. 402-408), average feed cost and the feed-cost share of the fit (arm/feed_conv.gms; tools/build/build_feed_energy.py) The 2030 run''s (capri_data/2017/market/noneu_feed_energy.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('noneu_feed_energy_2030', 'fede_kcal', 'U_MioKcal', 'capri', 'sum of CAPRI''s FEED (1000 t) x p_calContent (kcal/kg)'),
  ('noneu_feed_energy_2030', 'fede_price', 'U_EuPer1000Kcal', 'capri', 'sum FEED x ARM1P (EUR/t) over fede_kcal'),
  ('noneu_feed_energy_2030', 'ave_feed_cost', 'U_EuPer1000Kcal', 'capri', 'p_aveFeedCost: sum FEED x (ARM1P - FSEi) over fede_kcal'),
  ('noneu_feed_energy_2030', 'feed_cost_share', 'U_ratio', 'capri', 'p_feedCostShare, 0.7 raised by 0.1 per infeasible solve'),
  ('noneu_feed_energy_2030', 'solves', 'U_1unit', 'builder', 'the number of solves of the fit (a count)');

-- file: capri_data/2017/market/noneu_feed_energy_2017.csv
CREATE TABLE noneu_feed_energy_2017 (
    rms VARCHAR PRIMARY KEY REFERENCES rms_to_rm (rms),
    rm VARCHAR NOT NULL REFERENCES capri_rall (code),
    fede_kcal DOUBLE NOT NULL CHECK (fede_kcal > 0),
    fede_price DOUBLE NOT NULL CHECK (fede_price > 0),
    ave_feed_cost DOUBLE NOT NULL CHECK (ave_feed_cost > 0),
    feed_cost_share DOUBLE NOT NULL CHECK (feed_cost_share >= 0.7),
    solves INTEGER NOT NULL CHECK (solves BETWEEN 1 AND 100)
);
COMMENT ON TABLE noneu_feed_energy_2017 IS 'the feed energy balance of CAPRI''s non-EU behavioural regions without supply models at the base year''s point (Data_CAL BAS): FEDE quantity and price (arm/market1.gms l. 402-408), average feed cost and the feed-cost share of the fit (arm/feed_conv.gms; tools/build/build_feed_energy.py) The base year''s: fitted at Data_CAL BAS as CAPRI''s market data calibration fits it there (arm/calibrate_market_data.gms l. 1112), within 5.8e-7 of CAPRI''s pv_feedConv BAS (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('noneu_feed_energy_2017', 'fede_kcal', 'U_MioKcal', 'capri', 'sum of CAPRI''s FEED (1000 t) x p_calContent (kcal/kg)'),
  ('noneu_feed_energy_2017', 'fede_price', 'U_EuPer1000Kcal', 'capri', 'sum FEED x ARM1P (EUR/t) over fede_kcal'),
  ('noneu_feed_energy_2017', 'ave_feed_cost', 'U_EuPer1000Kcal', 'capri', 'p_aveFeedCost: sum FEED x (ARM1P - FSEi) over fede_kcal'),
  ('noneu_feed_energy_2017', 'feed_cost_share', 'U_ratio', 'capri', 'p_feedCostShare, 0.7 raised by 0.1 per infeasible solve'),
  ('noneu_feed_energy_2017', 'solves', 'U_1unit', 'builder', 'the number of solves of the fit (a count)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/noneu_feed_conv_2030.csv
CREATE TABLE noneu_feed_conv_2030 (
    rms VARCHAR NOT NULL REFERENCES noneu_feed_energy_2030 (rms),
    product VARCHAR NOT NULL CHECK (product IN ('BEEF', 'PORK', 'SGMT', 'POUM', 'EGGS', 'MILK')),
    prod_kt DOUBLE NOT NULL CHECK (prod_kt > 0),
    conv DOUBLE NOT NULL CHECK (conv > 0),
    feed_conv DOUBLE NOT NULL CHECK (feed_conv > 0),
    expected DOUBLE NOT NULL CHECK (expected > 0),
    upper DOUBLE NOT NULL,
    binding INTEGER NOT NULL CHECK (binding IN (0, 1)),
    PRIMARY KEY (rms, product),
    CHECK (conv <= upper * (1 + 1e-12) AND conv >= 0.001 * expected * (1 - 1e-12) AND conv <= 20 * expected * (1 + 1e-12))
);
COMMENT ON TABLE noneu_feed_conv_2030 IS 'CAPRI''s feed conversion factors pv_feedConv per region and animal product (XX_ANIM_FEED), fitted as arm/feed_conv.gms m_fitFeedConv at the 2030 calibration data (tools/build/build_feed_energy.py) The 2030 run''s (capri_data/2017/market/noneu_feed_conv.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('noneu_feed_conv_2030', 'prod_kt', 'U_1000t', 'capri', 'CAPRI''s PROD at CAL'),
  ('noneu_feed_conv_2030', 'conv', 'U_ratio', 'capri', 'the fitted pv_feedConv: feed energy per energy of the product (maize-equivalent rate x calorie ratio)'),
  ('noneu_feed_conv_2030', 'feed_conv', 'U_kcalPerKg', 'capri', 'conv x p_calContent of the product: kcal fed per kg of product, the value FeedBal_ uses'),
  ('noneu_feed_conv_2030', 'expected', 'U_ratio', 'capri', 'p_expMeanFeedConv'),
  ('noneu_feed_conv_2030', 'upper', 'U_ratio', 'builder', 'the smaller of 20 x expected and FeedCost_''s bound'),
  ('noneu_feed_conv_2030', 'binding', 'U_1unit', 'builder', '1 where FeedCost_ binds (a flag)');

-- file: capri_data/2017/market/noneu_feed_conv_2017.csv
CREATE TABLE noneu_feed_conv_2017 (
    rms VARCHAR NOT NULL REFERENCES noneu_feed_energy_2017 (rms),
    product VARCHAR NOT NULL CHECK (product IN ('BEEF', 'PORK', 'SGMT', 'POUM', 'EGGS', 'MILK')),
    prod_kt DOUBLE NOT NULL CHECK (prod_kt > 0),
    conv DOUBLE NOT NULL CHECK (conv > 0),
    feed_conv DOUBLE NOT NULL CHECK (feed_conv > 0),
    expected DOUBLE NOT NULL CHECK (expected > 0),
    upper DOUBLE NOT NULL,
    binding INTEGER NOT NULL CHECK (binding IN (0, 1)),
    PRIMARY KEY (rms, product),
    CHECK (conv <= upper * (1 + 1e-12) AND conv >= 0.001 * expected * (1 - 1e-12) AND conv <= 20 * expected * (1 + 1e-12))
);
COMMENT ON TABLE noneu_feed_conv_2017 IS 'CAPRI''s feed conversion factors pv_feedConv per region and animal product (XX_ANIM_FEED), fitted as arm/feed_conv.gms m_fitFeedConv at the base year''s data (tools/build/build_feed_energy.py --year 2017) The base year''s: fitted at Data_CAL BAS as CAPRI''s market data calibration fits it there (arm/calibrate_market_data.gms l. 1112), within 5.8e-7 of CAPRI''s pv_feedConv BAS (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('noneu_feed_conv_2017', 'prod_kt', 'U_1000t', 'capri', 'CAPRI''s PROD at BAS'),
  ('noneu_feed_conv_2017', 'conv', 'U_ratio', 'capri', 'the fitted pv_feedConv: feed energy per energy of the product (maize-equivalent rate x calorie ratio)'),
  ('noneu_feed_conv_2017', 'feed_conv', 'U_kcalPerKg', 'capri', 'conv x p_calContent of the product: kcal fed per kg of product, the value FeedBal_ uses'),
  ('noneu_feed_conv_2017', 'expected', 'U_ratio', 'capri', 'p_expMeanFeedConv'),
  ('noneu_feed_conv_2017', 'upper', 'U_ratio', 'builder', 'the smaller of 20 x expected and FeedCost_''s bound'),
  ('noneu_feed_conv_2017', 'binding', 'U_1unit', 'builder', '1 where FeedCost_ binds (a flag)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/noneu_feed_base_2030.csv
CREATE TABLE noneu_feed_base_2030 (
    trade_region VARCHAR NOT NULL REFERENCES model_trade_regions (code),
    rms VARCHAR NOT NULL REFERENCES noneu_feed_energy_2030 (rms),
    capri_x VARCHAR NOT NULL REFERENCES capri_xx (code),
    x VARCHAR,                                            -- the model commodity; empty: none
    feed_kt DOUBLE NOT NULL CHECK (feed_kt > 0),
    kcal_per_kg DOUBLE NOT NULL CHECK (kcal_per_kg >= 0),   -- 0: no calorie content (p_noCal: FPRI, DDGS)
    PRIMARY KEY (rms, capri_x)
);
COMMENT ON TABLE noneu_feed_base_2030 IS 'the same regions'' feed per CAPRI product at CAL (Data_CAL FEED of data_market_1730defaulta) with its calories (tools/build/build_noneu_feed_nq.py) The 2030 run''s (capri_data/2017/market/noneu_feed_base.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('noneu_feed_base_2030', 'feed_kt', 'U_1000t', 'capri', 'CAPRI''s FEED at CAL'),
  ('noneu_feed_base_2030', 'kcal_per_kg', 'U_kcalPerKg', 'capri', 'p_calContent');

-- file: capri_data/2017/market/noneu_feed_base_2017.csv
CREATE TABLE noneu_feed_base_2017 (
    trade_region VARCHAR NOT NULL REFERENCES model_trade_regions (code),
    rms VARCHAR NOT NULL REFERENCES noneu_feed_energy_2017 (rms),
    capri_x VARCHAR NOT NULL REFERENCES capri_xx (code),
    x VARCHAR,                                            -- the model commodity; empty: none
    feed_kt DOUBLE NOT NULL CHECK (feed_kt > 0),
    kcal_per_kg DOUBLE NOT NULL CHECK (kcal_per_kg >= 0),   -- 0: no calorie content (p_noCal: FPRI, DDGS)
    PRIMARY KEY (rms, capri_x)
);
COMMENT ON TABLE noneu_feed_base_2017 IS 'the same regions'' feed per CAPRI product at BAS (Data_CAL FEED of data_market_1730defaulta) with its calories (tools/build/build_noneu_feed_nq.py) The base year''s: CAPRI''s feed at Data_CAL BAS (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('noneu_feed_base_2017', 'feed_kt', 'U_1000t', 'capri', 'CAPRI''s FEED at BAS'),
  ('noneu_feed_base_2017', 'kcal_per_kg', 'U_kcalPerKg', 'capri', 'p_calContent');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/noneu_feed_totals_2030.csv
CREATE TABLE noneu_feed_totals_2030 (
    trade_region VARCHAR NOT NULL REFERENCES model_trade_regions (code),
    x VARCHAR NOT NULL REFERENCES model_commodities (code),
    feed_kt DOUBLE NOT NULL CHECK (feed_kt > 0),
    PRIMARY KEY (trade_region, x)
);
COMMENT ON TABLE noneu_feed_totals_2030 IS 'CAPRI''s feed at CAL of every non-EU behavioural region of a trade region per model commodity, the regions with supply models included (tools/build/build_noneu_feed_nq.py) The 2030 run''s (capri_data/2017/market/noneu_feed_totals.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES ('noneu_feed_totals_2030', 'feed_kt', 'U_1000t', 'capri', 'sum of CAPRI''s FEED at CAL');

-- file: capri_data/2017/market/noneu_feed_totals_2017.csv
CREATE TABLE noneu_feed_totals_2017 (
    trade_region VARCHAR NOT NULL REFERENCES model_trade_regions (code),
    x VARCHAR NOT NULL REFERENCES model_commodities (code),
    feed_kt DOUBLE NOT NULL CHECK (feed_kt > 0),
    PRIMARY KEY (trade_region, x)
);
COMMENT ON TABLE noneu_feed_totals_2017 IS 'CAPRI''s feed at BAS of every non-EU behavioural region of a trade region per model commodity, the regions with supply models included (tools/build/build_noneu_feed_nq.py) The base year''s: CAPRI''s feed at Data_CAL BAS (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES ('noneu_feed_totals_2017', 'feed_kt', 'U_1000t', 'capri', 'sum of CAPRI''s FEED at BAS');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/noneu_feed_nq_2030.csv
CREATE TABLE noneu_feed_nq_2030 (
    trade_region VARCHAR NOT NULL REFERENCES model_trade_regions (code),
    rms VARCHAR NOT NULL REFERENCES noneu_feed_energy_2030 (rms),
    x VARCHAR,                                            -- the model commodity fed; empty: none
    y VARCHAR NOT NULL,                                   -- a model commodity's price or FEDE
    capri_x VARCHAR NOT NULL REFERENCES capri_xx (code),
    capri_y VARCHAR NOT NULL,
    h DOUBLE NOT NULL,
    p0_y DOUBLE NOT NULL CHECK (p0_y > 0),
    inpe DOUBLE NOT NULL CHECK (inpe > 0),
    h_ratio DOUBLE NOT NULL,
    PRIMARY KEY (rms, capri_x, capri_y),
    CHECK ((y = 'FEDE') = (capri_y = 'FEDE'))
);
COMMENT ON TABLE noneu_feed_nq_2030 IS 'CAPRI''s feed functions FeedNQ_ (p_hessNQFeed at CAL completed as arm/market1.gms l. 553-575) of the non-EU regions of FeedBal_, in the ratio form h x p0_y / INPE (tools/build/build_noneu_feed_nq.py, audit M3) The 2030 run''s (capri_data/2017/market/noneu_feed_nq.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('noneu_feed_nq_2030', 'h', NULL, 'open', 'CAPRI''s p_hessNQFeed: 1000 t per EUR/t over INPE for the product prices, per EUR per 1000 kcal over INPE for FEDE; two units in one column'),
  ('noneu_feed_nq_2030', 'p0_y', NULL, 'open', 'ARM1P of the market region (U_EuPerTon) or the FEDE price (U_EuPer1000Kcal); two units in one column'),
  ('noneu_feed_nq_2030', 'inpe', 'U_1unit', 'builder', '1.019^13, the market''s price index of the non-agricultural good in 2030'),
  ('noneu_feed_nq_2030', 'h_ratio', 'U_1000tPerPriceRatio', 'builder', 'h x p0_y / inpe');

-- file: capri_data/2017/market/noneu_feed_nq_2017.csv
CREATE TABLE noneu_feed_nq_2017 (
    trade_region VARCHAR NOT NULL REFERENCES model_trade_regions (code),
    rms VARCHAR NOT NULL REFERENCES noneu_feed_energy_2017 (rms),
    x VARCHAR,                                            -- the model commodity fed; empty: none
    y VARCHAR NOT NULL,                                   -- a model commodity's price or FEDE
    capri_x VARCHAR NOT NULL REFERENCES capri_xx (code),
    capri_y VARCHAR NOT NULL,
    h DOUBLE NOT NULL,
    p0_y DOUBLE NOT NULL CHECK (p0_y > 0),
    inpe DOUBLE NOT NULL CHECK (inpe > 0),
    h_ratio DOUBLE NOT NULL,
    PRIMARY KEY (rms, capri_x, capri_y),
    CHECK ((y = 'FEDE') = (capri_y = 'FEDE'))
);
COMMENT ON TABLE noneu_feed_nq_2017 IS 'CAPRI''s feed functions FeedNQ_ (p_hessNQFeed at CAL completed as arm/market1.gms l. 553-575) of the non-EU regions of FeedBal_, in the ratio form h x p0_y / INPE (tools/build/build_noneu_feed_nq.py, audit M3) The base year''s: the Hessian of CAPRI''s 2030 calibration (the project lead''s choice (b)) with the feed, Arm1 and FEDE prices at Data_CAL BAS and INPE 1 (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('noneu_feed_nq_2017', 'h', NULL, 'open', 'CAPRI''s p_hessNQFeed: 1000 t per EUR/t over INPE for the product prices, per EUR per 1000 kcal over INPE for FEDE; two units in one column'),
  ('noneu_feed_nq_2017', 'p0_y', NULL, 'open', 'ARM1P of the market region (U_EuPerTon) or the FEDE price (U_EuPer1000Kcal); two units in one column'),
  ('noneu_feed_nq_2017', 'inpe', 'U_1unit', 'builder', '1 (p_infl ** 0), the market''s price index of the non-agricultural good in the base year 2017'),
  ('noneu_feed_nq_2017', 'h_ratio', 'U_1000tPerPriceRatio', 'builder', 'h x p0_y / inpe');

-- file: capri_data/2017/market/eu_cake_feed_bas.csv
CREATE TABLE eu_cake_feed_bas (
    product VARCHAR PRIMARY KEY CHECK (product IN ('RAPC', 'SUNC', 'SOYC')),
    feed_kt DOUBLE NOT NULL CHECK (feed_kt > 0)
);
COMMENT ON TABLE eu_cake_feed_bas IS 'the EU''s base-period feed use of the oilseed cakes, CAPRI''s FAO_agg p_dataMarket FEDM BAS summed over the member states: the weights of the supply models'' cake index (tools/build/build_eu_cake_feed.py)';
INSERT INTO value_units VALUES ('eu_cake_feed_bas', 'feed_kt', 'U_1000t', 'capri', 'FAO_agg FEDM (t) / 1000');

-- file: capri_data/2017/market/supply_elas_eu_2017.csv
CREATE TABLE supply_elas_eu_2017 (
    commodity VARCHAR PRIMARY KEY REFERENCES model_commodities (code),
    capri_code VARCHAR NOT NULL REFERENCES capri_xx (code),
    elasticity DOUBLE NOT NULL CHECK (elasticity > 0),
    member_states INTEGER NOT NULL CHECK (member_states BETWEEN 1 AND 26)
);
COMMENT ON TABLE supply_elas_eu_2017 IS 'the EU rows'' own-price supply elasticity for a base-year run: median of CAPRI''s p_elasSupp (CAL) of the base year''s terms from CAPRI''s 2030 calibration elas_2_1730defaulta (tools/lib/_calibration.py: the project lead''s choice (b) of 4 December 2026, in place of the 1717 copy of the installation''s last calibration, 2050''s) (KNOWN_ISSUES K255) over the model''s EU member states per market commodity (tools/build/build_capri_supply_elas_market.py)';
INSERT INTO value_units VALUES
  ('supply_elas_eu_2017', 'elasticity', 'U_Elasticity', 'capri', 'CAPRI''s p_elasSupp, own-price, median'),
  ('supply_elas_eu_2017', 'member_states', 'U_1unit', 'builder', 'how many member states have it (a count)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/supply_elas_eu_2030.csv
CREATE TABLE supply_elas_eu_2030 (
    commodity VARCHAR PRIMARY KEY REFERENCES model_commodities (code),
    capri_code VARCHAR NOT NULL REFERENCES capri_xx (code),
    elasticity DOUBLE NOT NULL CHECK (elasticity > 0),
    member_states INTEGER NOT NULL CHECK (member_states BETWEEN 1 AND 26)
);
COMMENT ON TABLE supply_elas_eu_2030 IS 'the EU rows'' own-price supply elasticity for a 2030 run: median of CAPRI''s p_elasSupp (CAL) of elas_2_1730defaulta (raw set; KNOWN_ISSUES K255) over the model''s EU member states per market commodity (tools/build/build_capri_supply_elas_market.py --year 2030)';
INSERT INTO value_units VALUES
  ('supply_elas_eu_2030', 'elasticity', 'U_Elasticity', 'capri', 'CAPRI''s p_elasSupp, own-price, median'),
  ('supply_elas_eu_2030', 'member_states', 'U_1unit', 'builder', 'how many member states have it (a count)');

-- rule: FedeBal_ holds at the calibration point (energy of the feed = output x feed conversion) in every region (2030)
SELECT e.rms, e.fede_kcal, b.fed, c.need FROM noneu_feed_energy_2030 e
JOIN (SELECT rms, sum(feed_kt * kcal_per_kg) AS fed FROM noneu_feed_base_2030 GROUP BY rms) b ON b.rms = e.rms
JOIN (SELECT rms, sum(prod_kt * feed_conv) AS need FROM noneu_feed_conv_2030 GROUP BY rms) c ON c.rms = e.rms
WHERE abs(b.fed - e.fede_kcal) > 1e-9 * e.fede_kcal OR abs(c.need - e.fede_kcal) > 1e-9 * e.fede_kcal;

-- rule: FedeBal_ holds at the calibration point (energy of the feed = output x feed conversion) in every region (2017)
SELECT e.rms, e.fede_kcal, b.fed, c.need FROM noneu_feed_energy_2017 e
JOIN (SELECT rms, sum(feed_kt * kcal_per_kg) AS fed FROM noneu_feed_base_2017 GROUP BY rms) b ON b.rms = e.rms
JOIN (SELECT rms, sum(prod_kt * feed_conv) AS need FROM noneu_feed_conv_2017 GROUP BY rms) c ON c.rms = e.rms
WHERE abs(b.fed - e.fede_kcal) > 1e-9 * e.fede_kcal OR abs(c.need - e.fede_kcal) > 1e-9 * e.fede_kcal;

-- rule: a feed conversion factor's energy per kg is the factor times the product's calories
SELECT c.rms, c.product FROM noneu_feed_conv_2030 c JOIN feed_cal_content k ON k.product = c.product
WHERE abs(c.feed_conv - c.conv * k.kcal_per_kg) > 1e-9 * c.feed_conv
UNION ALL
SELECT c.rms, c.product FROM noneu_feed_conv_2017 c JOIN feed_cal_content k ON k.product = c.product
WHERE abs(c.feed_conv - c.conv * k.kcal_per_kg) > 1e-9 * c.feed_conv;

-- rule: the feed functions' terms are those of products the region feeds, and their trade region is the region's
SELECT DISTINCT n.rms, n.capri_x FROM noneu_feed_nq_2030 n
LEFT JOIN noneu_feed_base_2030 b ON b.rms = n.rms AND b.capri_x = n.capri_x
WHERE b.rms IS NULL OR b.trade_region <> n.trade_region
UNION ALL
SELECT DISTINCT n.rms, n.capri_x FROM noneu_feed_nq_2017 n
LEFT JOIN noneu_feed_base_2017 b ON b.rms = n.rms AND b.capri_x = n.capri_x
WHERE b.rms IS NULL OR b.trade_region <> n.trade_region;

-- rule: the market supply functions' FEDE column belongs to the regions of FeedBal_
SELECT DISTINCT rms FROM noneu_market_supply_nq_2030 WHERE y = 'FEDE' AND rms NOT IN (SELECT rms FROM noneu_feed_energy_2030)
UNION ALL
SELECT DISTINCT rms FROM noneu_market_supply_nq_2017 WHERE y = 'FEDE' AND rms NOT IN (SELECT rms FROM noneu_feed_energy_2017);
