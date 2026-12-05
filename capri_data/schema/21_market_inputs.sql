-- The market's base inputs: world prices, the non-EU supply elasticities, the feed bulks, the Armington substitution
-- elasticities, the processing yields. Long files: the unit of each numeric column is in value_units (99_rules.sql).

-- file: capri_data/2017/market/world_prices.csv
CREATE TABLE world_prices (
    commodity VARCHAR PRIMARY KEY,                     -- a market commodity, or DWHE / SUGB (rule below)
    price DOUBLE NOT NULL CHECK (price > 0)
);
COMMENT ON TABLE world_prices IS 'world market prices 2017: CAPRI''s FAO_agg p_dataMarket World PMRK BAS of the commodity''s CAPRI product; OLIV from OLIO by the EU''s oil extraction; FPRI CAPRI''s export-weighted 2017 market prices; DWHE, SUGB kept for the outer loop''s price index (tools/build/build_world_prices.py, the source per group of rows: 02_provenance_notes.sql)';
INSERT INTO value_units VALUES
  ('world_prices', 'price', 'U_EuPerTon', 'capri', 'CAPRI''s PMRK (EUR/t); OLIV per t of olives (builder)');

-- rule: the world beef price is more than five times the wheat price (a units check, from the former MANIFEST.json validator)
SELECT b.price AS beef, w.price AS wheat
FROM world_prices b, world_prices w
WHERE b.commodity = 'BEEF' AND w.commodity = 'SWHE' AND NOT b.price > 5 * w.price;

-- file: capri_data/2017/market/supply_elas_region_2017.csv
CREATE TABLE supply_elas_region_2017 (
    region VARCHAR NOT NULL REFERENCES model_trade_regions (code),
    commodity VARCHAR NOT NULL REFERENCES model_commodities (code),
    elasticity DOUBLE NOT NULL CHECK (elasticity > 0),
    capri_regions VARCHAR NOT NULL,                    -- the trade region's CAPRI regions, space-separated
    prod_kt DOUBLE NOT NULL CHECK (prod_kt >= 0),
    PRIMARY KEY (region, commodity)
);
COMMENT ON TABLE supply_elas_region_2017 IS 'CAPRI''s own-price market supply elasticities p_elasSupp of the non-EU market regions per model trade region for a base-year run (of the base year''s terms from CAPRI''s 2030 calibration elas_2_1730defaulta (tools/lib/_calibration.py: the project lead''s choice (b) of 4 December 2026, in place of the 1717 copy of the installation''s last calibration, 2050''s); KNOWN_ISSUES K255), weighted with CAPRI''s 2017 market solution''s production over its CAPRI regions (tools/build/build_supply_elas_nonEU.py); the non-EU supply is CAPRI''s ProdNQ_ (noneu_market_supply_nq.csv): this file serves the anticipation of Norway''s supply-model products';
INSERT INTO value_units VALUES
  ('supply_elas_region_2017', 'elasticity', 'U_Elasticity', 'capri', 'CAPRI''s p_elasSupp (own-price), weighted by production'),
  ('supply_elas_region_2017', 'prod_kt', 'U_1000t', 'capri', 'the weights: CAPRI''s production of the trade region''s CAPRI regions');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/supply_elas_region_2030.csv
CREATE TABLE supply_elas_region_2030 (
    region VARCHAR NOT NULL REFERENCES model_trade_regions (code),
    commodity VARCHAR NOT NULL REFERENCES model_commodities (code),
    elasticity DOUBLE NOT NULL CHECK (elasticity > 0),
    capri_regions VARCHAR NOT NULL,                    -- the trade region's CAPRI regions, space-separated
    prod_kt DOUBLE NOT NULL CHECK (prod_kt >= 0),
    PRIMARY KEY (region, commodity)
);
COMMENT ON TABLE supply_elas_region_2030 IS 'CAPRI''s own-price market supply elasticities p_elasSupp of the non-EU market regions per model trade region for a 2030 run (elas_2_1730defaulta, KNOWN_ISSUES K255), weighted with CAPRI''s 2030 reference''s production over its CAPRI regions (tools/build/build_supply_elas_nonEU.py --year 2030); the non-EU supply is CAPRI''s ProdNQ_: this file serves the anticipation of Norway''s supply-model products';
INSERT INTO value_units VALUES
  ('supply_elas_region_2030', 'elasticity', 'U_Elasticity', 'capri', 'CAPRI''s p_elasSupp (own-price), weighted by production'),
  ('supply_elas_region_2030', 'prod_kt', 'U_1000t', 'capri', 'the weights: CAPRI''s production of the trade region''s CAPRI regions');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/feed_bulks_eu_2030.csv
CREATE TABLE feed_bulks_eu_2030 (
    ms VARCHAR NOT NULL REFERENCES capri_rall (code),
    bulk VARCHAR NOT NULL CHECK (bulk IN ('FCER', 'FPRO', 'FENE', 'FOTH', 'FMIL')),
    product VARCHAR NOT NULL REFERENCES capri_xx (code),
    commodity VARCHAR NOT NULL REFERENCES model_commodities (code),
    feed_kt DOUBLE NOT NULL CHECK (feed_kt >= 0),
    arm1p DOUBLE NOT NULL CHECK (arm1p >= 0),
    rho DOUBLE NOT NULL CHECK (rho >= 0),
    PRIMARY KEY (ms, product)
);
COMMENT ON TABLE feed_bulks_eu_2030 IS 'CAPRI''s feed bulks per member state: 2030 feed use (FEED) of each product of the bulk (FEED_TO_O), the EU27yr19 Arm1 prices of markmarket_greendeal_1730et_base_1717, p_rhoFeed of arm/market1.gms l. 78-95 (tools/build/build_feed_bulks.py; docs/FEED_MARKETS.md) The 2030 run''s (capri_data/2017/market/feed_bulks_eu.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('feed_bulks_eu_2030', 'feed_kt', 'U_1000t', 'capri', 'CAPRI''s FEED (1000 t)'),
  ('feed_bulks_eu_2030', 'arm1p', 'U_EuPerTon', 'capri', 'CAPRI''s ARM1P (EUR/t)'),
  ('feed_bulks_eu_2030', 'rho', 'U_Elasticity', 'capri', 'CAPRI''s p_rhoFeed, the substitution elasticity of the products in the bulk');

-- file: capri_data/2017/market/feed_bulks_eu_2017.csv
CREATE TABLE feed_bulks_eu_2017 (
    ms VARCHAR NOT NULL REFERENCES capri_rall (code),
    bulk VARCHAR NOT NULL CHECK (bulk IN ('FCER', 'FPRO', 'FENE', 'FOTH', 'FMIL')),
    product VARCHAR NOT NULL REFERENCES capri_xx (code),
    commodity VARCHAR NOT NULL REFERENCES model_commodities (code),
    feed_kt DOUBLE NOT NULL CHECK (feed_kt >= 0),
    arm1p DOUBLE NOT NULL CHECK (arm1p >= 0),
    rho DOUBLE NOT NULL CHECK (rho >= 0),
    PRIMARY KEY (ms, product)
);
COMMENT ON TABLE feed_bulks_eu_2017 IS 'CAPRI''s feed bulks per member state: the base year''s feed use (FEED) of each product of the bulk (FEED_TO_O), the EU blocks'' Arm1 prices of market_base_1717, p_rhoFeed of arm/market1.gms l. 78-95 (tools/build/build_feed_bulks.py; docs/FEED_MARKETS.md) The base year''s: CAPRI''s ex-post market solution at 2017 (market_base_1717 FEED and ARM1P; KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('feed_bulks_eu_2017', 'feed_kt', 'U_1000t', 'capri', 'CAPRI''s FEED (1000 t)'),
  ('feed_bulks_eu_2017', 'arm1p', 'U_EuPerTon', 'capri', 'CAPRI''s ARM1P (EUR/t)'),
  ('feed_bulks_eu_2017', 'rho', 'U_Elasticity', 'capri', 'CAPRI''s p_rhoFeed, the substitution elasticity of the products in the bulk');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/feed_bulks_noneu_2030.csv
CREATE TABLE feed_bulks_noneu_2030 (
    ms VARCHAR NOT NULL REFERENCES capri_rall (code),
    bulk VARCHAR NOT NULL CHECK (bulk IN ('FCER', 'FPRO', 'FENE', 'FOTH', 'FMIL')),
    product VARCHAR NOT NULL REFERENCES capri_xx (code),
    commodity VARCHAR NOT NULL REFERENCES model_commodities (code),
    feed_kt DOUBLE NOT NULL CHECK (feed_kt >= 0),
    arm1p DOUBLE NOT NULL CHECK (arm1p >= 0),
    rho DOUBLE NOT NULL CHECK (rho >= 0),
    use_kt DOUBLE NOT NULL CHECK (use_kt >= 0),
    PRIMARY KEY (ms, product)
);
COMMENT ON TABLE feed_bulks_noneu_2030 IS 'Norway''s feed bulks (KNOWN_ISSUES K56): CAPRI''s 2030 FEED and ARM1P of NO000000 and its use HCOM + FEDM + INDM + BIOF + LOSM + PRCM per product (tools/build/build_feed_bulks.py) The 2030 run''s (capri_data/2017/market/feed_bulks_noneu.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('feed_bulks_noneu_2030', 'feed_kt', 'U_1000t', 'capri', 'CAPRI''s FEED (1000 t)'),
  ('feed_bulks_noneu_2030', 'arm1p', 'U_EuPerTon', 'capri', 'CAPRI''s ARM1P (EUR/t)'),
  ('feed_bulks_noneu_2030', 'rho', 'U_Elasticity', 'capri', 'CAPRI''s p_rhoFeed'),
  ('feed_bulks_noneu_2030', 'use_kt', 'U_1000t', 'capri', 'CAPRI''s HCOM + FEDM + INDM + BIOF + LOSM + PRCM (1000 t)');

-- file: capri_data/2017/market/feed_bulks_noneu_2017.csv
CREATE TABLE feed_bulks_noneu_2017 (
    ms VARCHAR NOT NULL REFERENCES capri_rall (code),
    bulk VARCHAR NOT NULL CHECK (bulk IN ('FCER', 'FPRO', 'FENE', 'FOTH', 'FMIL')),
    product VARCHAR NOT NULL REFERENCES capri_xx (code),
    commodity VARCHAR NOT NULL REFERENCES model_commodities (code),
    feed_kt DOUBLE NOT NULL CHECK (feed_kt >= 0),
    arm1p DOUBLE NOT NULL CHECK (arm1p >= 0),
    rho DOUBLE NOT NULL CHECK (rho >= 0),
    use_kt DOUBLE NOT NULL CHECK (use_kt >= 0),
    PRIMARY KEY (ms, product)
);
COMMENT ON TABLE feed_bulks_noneu_2017 IS 'Norway''s feed bulks (KNOWN_ISSUES K56): CAPRI''s 2017 FEED and ARM1P (market_base_1717) and its use HCOM + FEDM + INDM + BIOF + LOSM + PRCM per product (sim_ini_21730 DATA at BAS) (tools/build/build_feed_bulks.py) The base year''s: CAPRI''s ex-post market solution at 2017 (market_base_1717 FEED and ARM1P; KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('feed_bulks_noneu_2017', 'feed_kt', 'U_1000t', 'capri', 'CAPRI''s FEED (1000 t)'),
  ('feed_bulks_noneu_2017', 'arm1p', 'U_EuPerTon', 'capri', 'CAPRI''s ARM1P (EUR/t)'),
  ('feed_bulks_noneu_2017', 'rho', 'U_Elasticity', 'capri', 'CAPRI''s p_rhoFeed'),
  ('feed_bulks_noneu_2017', 'use_kt', 'U_1000t', 'capri', 'CAPRI''s HCOM + FEDM + INDM + BIOF + LOSM + PRCM (1000 t)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/feed_bulks_grof_2030.csv
CREATE TABLE feed_bulks_grof_2030 (
    ms VARCHAR NOT NULL REFERENCES capri_rall (code),
    bulk VARCHAR NOT NULL CHECK (bulk IN ('FCER', 'FPRO', 'FENE', 'FOTH', 'FMIL')),
    grof_kt DOUBLE NOT NULL CHECK (grof_kt > 0),
    PRIMARY KEY (ms, bulk)
);
COMMENT ON TABLE feed_bulks_grof_2030 IS 'CAPRI''s 2030 total feed use of each purchased feed bulk per member state, DATA(MS, "GROF", bulk, "TRD") of sim_ini_21730 (every row of the bulk, the market''s products and the others), the denominator of the covered share in CAPRI''s supply-side bulk price (arm/set_prices.gms l. 412; tools/build/build_feed_bulk_grof.py) The 2030 run''s (capri_data/2017/market/feed_bulks_grof.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('feed_bulks_grof_2030', 'grof_kt', 'U_1000t', 'capri', 'CAPRI''s GROF of the bulk at TRD (1000 t)');

-- file: capri_data/2017/market/feed_bulks_grof_2017.csv
CREATE TABLE feed_bulks_grof_2017 (
    ms VARCHAR NOT NULL REFERENCES capri_rall (code),
    bulk VARCHAR NOT NULL CHECK (bulk IN ('FCER', 'FPRO', 'FENE', 'FOTH', 'FMIL')),
    grof_kt DOUBLE NOT NULL CHECK (grof_kt > 0),
    PRIMARY KEY (ms, bulk)
);
COMMENT ON TABLE feed_bulks_grof_2017 IS 'CAPRI''s base-year total feed use of each purchased feed bulk per member state, DATA(MS, "GROF", bulk, "BAS") of sim_ini_21730 (every row of the bulk, the market''s products and the others), the denominator of the covered share in CAPRI''s supply-side bulk price (arm/set_prices.gms l. 412; tools/build/build_feed_bulk_grof.py) The base year''s: sim_ini_21730''s GROF at BAS (CAPRI''s ex-post trend point is its base data; KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('feed_bulks_grof_2017', 'grof_kt', 'U_1000t', 'capri', 'CAPRI''s GROF of the bulk at BAS (1000 t)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/feed_bulks_eu_share_2030.csv
CREATE TABLE feed_bulks_eu_share_2030 (
    commodity VARCHAR PRIMARY KEY REFERENCES model_commodities (code),
    feed_kt DOUBLE NOT NULL CHECK (feed_kt >= 0),
    use_kt DOUBLE NOT NULL CHECK (use_kt > 0),
    share DOUBLE NOT NULL CHECK (share >= 0 AND share <= 1),
    CHECK (abs(share - least(1, feed_kt / use_kt)) <= 1e-9)     -- capped at 1 (DDGS, FPRI: CAPRI's FEDM above the use summed)
);
COMMENT ON TABLE feed_bulks_eu_share_2030 IS 'the feed share of the EU''s use per model commodity in the bulks, CAPRI''s 2030 reference, processing included in the use (tools/build/build_feed_bulks.py) The 2030 run''s (capri_data/2017/market/feed_bulks_eu_share.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('feed_bulks_eu_share_2030', 'feed_kt', 'U_1000t', 'capri', 'CAPRI''s 2030 EU FEED (1000 t)'),
  ('feed_bulks_eu_share_2030', 'use_kt', 'U_1000t', 'capri', 'CAPRI''s 2030 EU use, processing included (1000 t)'),
  ('feed_bulks_eu_share_2030', 'share', 'U_ratio', 'builder', 'min(1, feed_kt / use_kt)');

-- file: capri_data/2017/market/feed_bulks_eu_share_2017.csv
CREATE TABLE feed_bulks_eu_share_2017 (
    commodity VARCHAR PRIMARY KEY REFERENCES model_commodities (code),
    feed_kt DOUBLE NOT NULL CHECK (feed_kt >= 0),
    use_kt DOUBLE NOT NULL CHECK (use_kt > 0),
    share DOUBLE NOT NULL CHECK (share >= 0 AND share <= 1),
    CHECK (abs(share - least(1, feed_kt / use_kt)) <= 1e-9)     -- capped at 1 (DDGS, FPRI: CAPRI's FEDM above the use summed)
);
COMMENT ON TABLE feed_bulks_eu_share_2017 IS 'the feed share of the EU''s use per model commodity in the bulks at the base year, processing included in the use (tools/build/build_feed_bulks.py) The base year''s: the member states'' feed over their use in CAPRI''s ex-post market solution at 2017 (market_base_1717; KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('feed_bulks_eu_share_2017', 'feed_kt', 'U_1000t', 'capri', 'CAPRI''s 2017 EU FEED (1000 t)'),
  ('feed_bulks_eu_share_2017', 'use_kt', 'U_1000t', 'capri', 'CAPRI''s base-year EU use (sim_ini_21730 DATA at BAS), processing included (1000 t)'),
  ('feed_bulks_eu_share_2017', 'share', 'U_ratio', 'builder', 'min(1, feed_kt / use_kt)');

-- file: capri_data/2017/market/armington_rho.csv
CREATE TABLE armington_rho (
    commodity VARCHAR NOT NULL REFERENCES model_commodities (code),
    capri VARCHAR NOT NULL REFERENCES capri_xx (code),
    region VARCHAR NOT NULL,        -- CAPRI's market region (RM), the EU's blocks as EU_WEST and EU_EAST
    rho1 DOUBLE NOT NULL CHECK (rho1 > 0),
    rho2 DOUBLE NOT NULL CHECK (rho2 > 0),
    PRIMARY KEY (commodity, region)
);
COMMENT ON TABLE armington_rho IS 'CAPRI''s Armington substitution elasticities per market commodity and market region, p_rhoArm1(RM, XX) and p_rhoArm2(RM, XX): rho1 between domestic sales and the import aggregate, rho2 among the import origins, of the importing region (arm/market1.gms, special_ch/market1_ch.gms; tools/build/build_bilateral_market.py write_rho; per region since 25 November 2026)';
INSERT INTO value_units VALUES
  ('armington_rho', 'rho1', 'U_Elasticity', 'capri', 'CAPRI''s first-stage Armington substitution elasticity'),
  ('armington_rho', 'rho2', 'U_Elasticity', 'capri', 'CAPRI''s second-stage Armington substitution elasticity');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/processing_yields_2030.csv
CREATE TABLE processing_yields_2030 (
    ms VARCHAR NOT NULL,                               -- a CAPRI member state, or _EU (the EU total)
    raw VARCHAR NOT NULL REFERENCES capri_pact (code),   -- CAPRI's crop output row, named as its activity (OLIV, PARI)
    product VARCHAR NOT NULL REFERENCES capri_xx (code),
    raw_kt DOUBLE NOT NULL CHECK (raw_kt > 0),
    product_kt DOUBLE NOT NULL CHECK (product_kt >= 0),
    yield DOUBLE NOT NULL CHECK (yield >= 0),
    PRIMARY KEY (ms, raw, product),
    CHECK (abs(yield - product_kt / raw_kt) <= 1e-9)
);
COMMENT ON TABLE processing_yields_2030 IS 'processing yields: olive oil per t of olives per member state, milled rice per t of paddy for the EU (tools/build/build_processing_yields.py) The 2030 run''s (capri_data/2017/market/processing_yields.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('processing_yields_2030', 'raw_kt', 'U_1000t', 'capri', 'CAPRI''s quantity of the raw product processed (1000 t)'),
  ('processing_yields_2030', 'product_kt', 'U_1000t', 'capri', 'CAPRI''s quantity of the processed product (1000 t)'),
  ('processing_yields_2030', 'yield', 'U_ratio', 'builder', 't of product per t of raw product');

-- file: capri_data/2017/market/processing_yields_2017.csv
CREATE TABLE processing_yields_2017 (
    ms VARCHAR NOT NULL,                               -- a CAPRI member state, or _EU (the EU total)
    raw VARCHAR NOT NULL REFERENCES capri_pact (code),   -- CAPRI's crop output row, named as its activity (OLIV, PARI)
    product VARCHAR NOT NULL REFERENCES capri_xx (code),
    raw_kt DOUBLE NOT NULL CHECK (raw_kt > 0),
    product_kt DOUBLE NOT NULL CHECK (product_kt >= 0),
    yield DOUBLE NOT NULL CHECK (yield >= 0),
    PRIMARY KEY (ms, raw, product),
    CHECK (abs(yield - product_kt / raw_kt) <= 1e-9)
);
COMMENT ON TABLE processing_yields_2017 IS 'processing yields: olive oil per t of olives per member state, milled rice per t of paddy for the EU (tools/build/build_processing_yields.py) The base year''s: CAPRI''s base-year data, sim_ini_21730''s DATA at BAS (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('processing_yields_2017', 'raw_kt', 'U_1000t', 'capri', 'CAPRI''s quantity of the raw product processed (1000 t)'),
  ('processing_yields_2017', 'product_kt', 'U_1000t', 'capri', 'CAPRI''s quantity of the processed product (1000 t)'),
  ('processing_yields_2017', 'yield', 'U_ratio', 'builder', 't of product per t of raw product');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/market_prod_grof_2030.csv
CREATE TABLE market_prod_grof_2030 (
    capri_ms VARCHAR NOT NULL REFERENCES capri_rall (code),  -- CAPRI's country with supply models (RMSSUP)
    product VARCHAR NOT NULL REFERENCES capri_xx (code),      -- CAPRI's market product (XX)
    prod_kt DOUBLE NOT NULL CHECK (prod_kt > 0),
    grof_kt DOUBLE NOT NULL CHECK (grof_kt > 0),
    ratio DOUBLE NOT NULL CHECK (ratio > 0),
    PRIMARY KEY (capri_ms, product),
    CHECK (abs(ratio - prod_kt / grof_kt) <= 1e-9 * ratio)
);
COMMENT ON TABLE market_prod_grof_2030 IS 'CAPRI''s marketed over gross production at the 2030 calibration point per country with supply models and market product (grofNEprod; arm/simu_calibration_to_supply.gms l. 219-247; tools/build/build_market_prod_grof_2030.py)';
INSERT INTO value_units VALUES
  ('market_prod_grof_2030', 'prod_kt', 'U_1000t', 'capri', 'DATA(RMSSUP, "Prod", XX, "CAL") of sim_ini_21730 (1000 t)'),
  ('market_prod_grof_2030', 'grof_kt', 'U_1000t', 'capri', 'the sum of DATA(RMSSUP, "GROF", row, "TRD") over the rows CAPRI maps to the product (1000 t)'),
  ('market_prod_grof_2030', 'ratio', 'U_ratio', 'builder', 'prod_kt / grof_kt');

-- file: capri_data/2017/market/market_prod_grof_2017.csv
CREATE TABLE market_prod_grof_2017 (
    capri_ms VARCHAR NOT NULL REFERENCES capri_rall (code),  -- CAPRI's country with supply models (RMSSUP)
    product VARCHAR NOT NULL REFERENCES capri_xx (code),      -- CAPRI's market product (XX)
    prod_kt DOUBLE NOT NULL CHECK (prod_kt > 0),
    grof_kt DOUBLE NOT NULL CHECK (grof_kt > 0),
    ratio DOUBLE NOT NULL CHECK (ratio > 0),
    PRIMARY KEY (capri_ms, product),
    CHECK (abs(ratio - prod_kt / grof_kt) <= 1e-9 * ratio)
);
COMMENT ON TABLE market_prod_grof_2017 IS 'CAPRI''s marketed over gross production at the base year (DATA PROD and GROF at BAS of sim_ini_21730: CAPRI''s ex-post calibration point and trend) (KNOWN_ISSUES K252: the base year''s own, CAPRI''s ex-post mode) (tools/build/build_market_prod_grof_2030.py --year 2017)';
INSERT INTO value_units VALUES
  ('market_prod_grof_2017', 'prod_kt', 'U_1000t', 'capri', 'DATA(RMSSUP, "Prod", XX, "BAS") of sim_ini_21730 (1000 t)'),
  ('market_prod_grof_2017', 'grof_kt', 'U_1000t', 'capri', 'the sum of DATA(RMSSUP, "GROF", row, "BAS") over the rows CAPRI maps to the product (1000 t)'),
  ('market_prod_grof_2017', 'ratio', 'U_ratio', 'builder', 'prod_kt / grof_kt');

-- rule: the world prices' rows are market commodities, or DWHE and SUGB (kept for the outer loop's price index)
SELECT commodity FROM world_prices
WHERE commodity NOT IN (SELECT code FROM model_commodities) AND commodity NOT IN ('DWHE', 'SUGB');

-- rule: every market commodity has a world price
SELECT code FROM model_commodities WHERE code NOT IN (SELECT commodity FROM world_prices);

-- rule: the non-EU supply elasticities' CAPRI regions are in RALL
SELECT DISTINCT code FROM (SELECT unnest(string_split(capri_regions, ' ')) AS code FROM supply_elas_region_2017
  UNION ALL SELECT unnest(string_split(capri_regions, ' ')) FROM supply_elas_region_2030) t
WHERE code NOT IN (SELECT code FROM capri_rall);

-- rule: a CAPRI feed product belongs to one bulk and one model commodity, the same in the EU's and Norway's tables
SELECT product, count(DISTINCT bulk) AS bulks, count(DISTINCT commodity) AS commodities FROM (
    SELECT product, bulk, commodity FROM feed_bulks_eu_2030 UNION ALL SELECT product, bulk, commodity FROM feed_bulks_noneu_2030
    UNION ALL SELECT product, bulk, commodity FROM feed_bulks_eu_2017
    UNION ALL SELECT product, bulk, commodity FROM feed_bulks_noneu_2017) t
GROUP BY product HAVING count(DISTINCT bulk) > 1 OR count(DISTINCT commodity) > 1;

-- rule: a CAPRI feed product's bulk is CAPRI's market one, FEED_TO_XX: FEED_TO_O within the market products plus
-- wheat WHEA (the market's aggregate of SWHE and DWHE) in FCER (arm/arm_sets.gms l. 508-509)
SELECT DISTINCT b.bulk, b.product FROM (SELECT bulk, product FROM feed_bulks_eu_2030 UNION SELECT bulk, product FROM feed_bulks_noneu_2030
    UNION SELECT bulk, product FROM feed_bulks_eu_2017 UNION SELECT bulk, product FROM feed_bulks_noneu_2017) b
WHERE NOT EXISTS (SELECT 1 FROM capri_feed_to_o f WHERE f.feed = b.bulk AND f.row = b.product)
  AND NOT (b.bulk = 'FCER' AND b.product = 'WHEA');

-- rule: one rho per bulk and region (p_rhoFeed is per bulk)
SELECT ms, bulk FROM (SELECT ms, bulk, rho FROM feed_bulks_eu_2030 UNION ALL SELECT ms, bulk, rho FROM feed_bulks_noneu_2030) t
GROUP BY ms, bulk HAVING count(DISTINCT rho) > 1
UNION ALL
SELECT ms, bulk FROM (SELECT ms, bulk, rho FROM feed_bulks_eu_2017 UNION ALL SELECT ms, bulk, rho FROM feed_bulks_noneu_2017) t
GROUP BY ms, bulk HAVING count(DISTINCT rho) > 1;

-- rule: the feed shares' commodities are commodities of the EU's bulks
SELECT commodity FROM feed_bulks_eu_share_2030 WHERE commodity NOT IN (SELECT commodity FROM feed_bulks_eu_2030)
UNION ALL
SELECT commodity FROM feed_bulks_eu_share_2017 WHERE commodity NOT IN (SELECT commodity FROM feed_bulks_eu_2017);

-- rule: the processing yields' member states are in RALL
SELECT ms FROM processing_yields_2030 WHERE ms <> '_EU' AND ms NOT IN (SELECT code FROM capri_rall)
UNION ALL SELECT ms FROM processing_yields_2017 WHERE ms <> '_EU' AND ms NOT IN (SELECT code FROM capri_rall);
