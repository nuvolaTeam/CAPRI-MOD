-- The market's supply functions outside the supply models (CAPRI's ProdNQ_) and the region maps they are summed over.
-- Long files: the unit of each numeric column is in value_units with the column's name as the item.

-- file: capri_data/codes/model_trade_regions.csv
CREATE TABLE model_trade_regions (
    code VARCHAR PRIMARY KEY,
    capri_rm VARCHAR REFERENCES capri_rall (code),     -- empty: ROW, the CAPRI regions mapped to no other
    mapping_source VARCHAR NOT NULL                    -- the source of the row
);
COMMENT ON TABLE model_trade_regions IS 'the bilateral market''s trade regions in their order and the CAPRI region each stands for (market region or trade block of CAPRI''s market data); no builder: a declared code list, read by capri_mod/data/definitions.py (ALL_TRADE_REGIONS, TRADE_REGION_OF_CAPRI) and tools/build/recalibrate_trade_2017.py (REGION_MAP)';

-- file: capri_data/codes/model_market_regions.csv
CREATE TABLE model_market_regions (
    rm VARCHAR PRIMARY KEY REFERENCES capri_rm (code),
    model_region VARCHAR NOT NULL REFERENCES model_trade_regions (code),
    source VARCHAR NOT NULL                            -- why the market region is in that model region
);
COMMENT ON TABLE model_market_regions IS 'the market''s grouping step: each of CAPRI''s 45 market regions (RM) and the model''s market region it belongs to (26 their own, A_EU_WEST and A_EU_EAST the model''s EU27, 17 its ROW); no builder: declared, read by tools/lib/_market_regions.py for every builder of the market''s data (MARKET_REGIONS_INVENTORY.md stage 1; stages 2-3 change only this table)';

-- rule: every one of CAPRI's market regions has its model region
SELECT code FROM capri_rm WHERE code NOT IN (SELECT rm FROM model_market_regions);

-- file: capri_data/codes/rms_to_rm.csv
CREATE TABLE rms_to_rm (
    rms VARCHAR PRIMARY KEY REFERENCES capri_rall (code),
    rm VARCHAR NOT NULL REFERENCES capri_rall (code)
);
COMMENT ON TABLE rms_to_rm IS 'CAPRI''s behavioural regions (RMS) and the market region (RM) of each (gams/aggregation/defaultA.agg, rms_to_rm; tools/build/build_gl_demand.py)';

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/eu_market_supply_nq_2030.csv
CREATE TABLE eu_market_supply_nq_2030 (
    ms VARCHAR NOT NULL REFERENCES capri_rall (code),
    x VARCHAR NOT NULL REFERENCES model_commodities (code),   -- the product, the model's code
    y VARCHAR,                                                -- the price's product, the model's code; empty: held
    capri_x VARCHAR NOT NULL REFERENCES capri_xx1 (code),
    capri_y VARCHAR NOT NULL REFERENCES capri_xx1 (code),
    h DOUBLE NOT NULL,
    ppri_y DOUBLE NOT NULL CHECK (ppri_y >= 0),
    inpe DOUBLE NOT NULL CHECK (inpe > 0),
    h_ratio DOUBLE NOT NULL,
    PRIMARY KEY (ms, capri_x, capri_y),
    CHECK ((ppri_y > 0) OR (h_ratio = 0 AND y IS NULL))
);
COMMENT ON TABLE eu_market_supply_nq_2030 IS 'CAPRI''s market supply functions of the EU member states, every product (ProdNQ_): p_hessNQSupp at CAL completed as arm/market1.gms (elas_2_1730defaulta.csv), Data_CAL PPRI, INPE 2030 (tools/build/build_eu_market_supply_nq.py) The 2030 run''s (capri_data/2017/market/eu_market_supply_nq.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('eu_market_supply_nq_2030', 'h', 'U_1000tPerEuPerTonOverINPE', 'capri', 'CAPRI''s p_hessNQSupp (ProdNQ_, arm/market_model.gms l. 1529-1572: quantity in 1000 t, prices over INPE)'),
  ('eu_market_supply_nq_2030', 'ppri_y', 'U_EuPerTon', 'capri', 'CAPRI''s PPRI (CAPRIunits: U_EuPerTon)'),
  ('eu_market_supply_nq_2030', 'inpe', 'U_1unit', 'builder', 'the price index of the non-agricultural good, 1.019^13 in 2030'),
  ('eu_market_supply_nq_2030', 'h_ratio', 'U_1000tPerPriceRatio', 'builder', 'h x ppri_y / inpe');

-- file: capri_data/2017/market/eu_market_supply_nq_2017.csv
CREATE TABLE eu_market_supply_nq_2017 (
    ms VARCHAR NOT NULL REFERENCES capri_rall (code),
    x VARCHAR NOT NULL REFERENCES model_commodities (code),   -- the product, the model's code
    y VARCHAR,                                                -- the price's product, the model's code; empty: held
    capri_x VARCHAR NOT NULL REFERENCES capri_xx1 (code),
    capri_y VARCHAR NOT NULL REFERENCES capri_xx1 (code),
    h DOUBLE NOT NULL,
    ppri_y DOUBLE NOT NULL CHECK (ppri_y >= 0),
    inpe DOUBLE NOT NULL CHECK (inpe > 0),
    h_ratio DOUBLE NOT NULL,
    PRIMARY KEY (ms, capri_x, capri_y),
    CHECK ((ppri_y > 0) OR (h_ratio = 0 AND y IS NULL))
);
COMMENT ON TABLE eu_market_supply_nq_2017 IS 'CAPRI''s market supply functions of the EU member states, every product (ProdNQ_): p_hessNQSupp at CAL completed as arm/market1.gms (elas_2_1730defaulta.csv), Data_CAL PPRI at BAS (data_market_1730defaulta.csv), INPE 2017 of CAPRI''s ex-post market solution (market_base_1717.txt; tools/build/build_eu_market_supply_nq.py --year 2017). The base year''s: the Hessian of CAPRI''s 2030 calibration (the project lead''s choice (b)) with the producer prices at Data_CAL BAS (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('eu_market_supply_nq_2017', 'h', 'U_1000tPerEuPerTonOverINPE', 'capri', 'CAPRI''s p_hessNQSupp (ProdNQ_, arm/market_model.gms l. 1529-1572: quantity in 1000 t, prices over INPE)'),
  ('eu_market_supply_nq_2017', 'ppri_y', 'U_EuPerTon', 'capri', 'CAPRI''s PPRI (CAPRIunits: U_EuPerTon)'),
  ('eu_market_supply_nq_2017', 'inpe', 'U_1unit', 'builder', 'the price index of the non-agricultural good, 1 in the base year 2017 (p_infl**0)'),
  ('eu_market_supply_nq_2017', 'h_ratio', 'U_1000tPerPriceRatio', 'builder', 'h x ppri_y / inpe');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/eu_market_supply_base_2030.csv
CREATE TABLE eu_market_supply_base_2030 (
    ms VARCHAR NOT NULL REFERENCES capri_rall (code),
    x VARCHAR NOT NULL REFERENCES model_commodities (code),
    capri_x VARCHAR NOT NULL REFERENCES capri_xx1 (code),
    prod_cal DOUBLE NOT NULL CHECK (prod_cal <> 0),   -- CAPRI writes -1e-08 for a product it keeps at practically none
    PRIMARY KEY (ms, capri_x)
);
COMMENT ON TABLE eu_market_supply_base_2030 IS 'the EU member states'' production at CAPRI''s calibration point, the quantity of their ProdNQ_ (Data_CAL PROD at CAL, data_market_1730defaulta.csv; tools/build/build_eu_market_supply_nq.py) The 2030 run''s (capri_data/2017/market/eu_market_supply_base.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('eu_market_supply_base_2030', 'prod_cal', 'U_1000t', 'capri', 'CAPRI''s PROD (1000 t)');

-- file: capri_data/2017/market/eu_market_supply_base_2017.csv
CREATE TABLE eu_market_supply_base_2017 (
    ms VARCHAR NOT NULL REFERENCES capri_rall (code),
    x VARCHAR NOT NULL REFERENCES model_commodities (code),
    capri_x VARCHAR NOT NULL REFERENCES capri_xx1 (code),
    prod_cal DOUBLE NOT NULL CHECK (prod_cal <> 0),   -- CAPRI writes -1e-08 for a product it keeps at practically none
    PRIMARY KEY (ms, capri_x)
);
COMMENT ON TABLE eu_market_supply_base_2017 IS 'the EU member states'' production at CAPRI''s ex-post point of the base year, the quantity of their ProdNQ_ (Data_CAL PROD at BAS, data_market_1730defaulta.csv; tools/build/build_eu_market_supply_nq.py --year 2017; KNOWN_ISSUES K253). The column keeps the name prod_cal of the 2030 file.';
INSERT INTO value_units VALUES
  ('eu_market_supply_base_2017', 'prod_cal', 'U_1000t', 'capri', 'CAPRI''s PROD (1000 t)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/noneu_market_supply_nq_2030.csv
CREATE TABLE noneu_market_supply_nq_2030 (
    trade_region VARCHAR NOT NULL REFERENCES model_trade_regions (code),
    rms VARCHAR NOT NULL REFERENCES rms_to_rm (rms),
    x VARCHAR NOT NULL,                                   -- the model's commodity, or MILK (raw milk)
    y VARCHAR,                                            -- empty: a column without a model price, held
    capri_x VARCHAR NOT NULL REFERENCES capri_xx1 (code),
    capri_y VARCHAR NOT NULL REFERENCES capri_xx1 (code),
    h DOUBLE NOT NULL,
    ppri_y DOUBLE NOT NULL CHECK (ppri_y >= 0),           -- 0: no CAPRI price (FEDE)
    support_y DOUBLE NOT NULL CHECK (support_y = 0 OR (support_y > 0 AND support_y < ppri_y)),  -- PPri_'s support per tonne (K146)
    inpe DOUBLE NOT NULL CHECK (inpe > 0),
    h_ratio DOUBLE NOT NULL,
    PRIMARY KEY (rms, capri_x, capri_y),
    CHECK ((ppri_y > 0) OR (h_ratio = 0 AND y IS NULL))
);
COMMENT ON TABLE noneu_market_supply_nq_2030 IS 'CAPRI''s market supply functions of the non-EU market regions (ProdNQ_): p_hessNQSupp at CAL completed as arm/market1.gms, the land demand rows (x TCRP, FODFAL, FRUN) with their sign turned as arm/market1.gms l. 593, Data_CAL PPRI, INPE 2030 (tools/build/build_noneu_market_supply_nq.py; K54-3; the land market, MARKET_TRQ_PORT.md stage 7) The 2030 run''s (capri_data/2017/market/noneu_market_supply_nq.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('noneu_market_supply_nq_2030', 'h', 'U_1000tPerEuPerTonOverINPE', 'capri', 'CAPRI''s p_hessNQSupp (ProdNQ_, arm/market_model.gms l. 1529-1572: quantity in 1000 t, prices over INPE)'),
  ('noneu_market_supply_nq_2030', 'ppri_y', 'U_EuPerTon', 'capri', 'CAPRI''s PPRI (CAPRIunits: U_EuPerTon)'),
  ('noneu_market_supply_nq_2030', 'support_y', 'U_EuPerTon', 'capri', 'CAPRI''s support per tonne in the producer price (PPri_, arm/market_model.gms l. 3046-3060: PSEi + PSEd + AREP x (1 - DECP), Data_CAL); 0 for the rents, raw milk and FEDE (K146)'),
  ('noneu_market_supply_nq_2030', 'inpe', 'U_1unit', 'builder', 'the price index of the non-agricultural good, 1.019^13 in 2030'),
  ('noneu_market_supply_nq_2030', 'h_ratio', 'U_1000tPerPriceRatio', 'builder', 'h x (ppri_y - support_y) / inpe');

-- rule: the market supply functions' model codes are market commodities (raw milk included), mapped from CAPRI's, or
-- CAPRI's market land types TCRP, FODFAL, FRUN under their own codes (the land market, noneu_land_market_<year>.csv); a
-- column may also be FEDE, the region's feed energy price (CAPRI's FeedBal_, audit M3; its regions: 22_market_feed_energy.sql)
SELECT DISTINCT 'noneu x' AS what, x AS code FROM noneu_market_supply_nq_2030
WHERE x NOT IN (SELECT code FROM model_commodities) AND x NOT IN ('TCRP', 'FODFAL', 'FRUN')
UNION ALL
SELECT DISTINCT 'noneu y', y FROM noneu_market_supply_nq_2030
WHERE y IS NOT NULL AND y NOT IN (SELECT code FROM model_commodities) AND y NOT IN ('FEDE', 'TCRP', 'FODFAL', 'FRUN')
UNION ALL
SELECT DISTINCT 'noneu x/capri_x', x || '/' || capri_x FROM noneu_market_supply_nq_2030 n
WHERE NOT EXISTS (SELECT 1 FROM model_commodities m WHERE m.code = n.x AND m.capri_code = n.capri_x)
  AND NOT (n.x IN ('TCRP', 'FODFAL', 'FRUN') AND n.x = n.capri_x);

-- file: capri_data/2017/market/noneu_market_supply_nq_2017.csv
CREATE TABLE noneu_market_supply_nq_2017 (
    trade_region VARCHAR NOT NULL REFERENCES model_trade_regions (code),
    rms VARCHAR NOT NULL REFERENCES rms_to_rm (rms),
    x VARCHAR NOT NULL,                                   -- the model's commodity, or MILK (raw milk)
    y VARCHAR,                                            -- empty: a column without a model price, held
    capri_x VARCHAR NOT NULL REFERENCES capri_xx1 (code),
    capri_y VARCHAR NOT NULL REFERENCES capri_xx1 (code),
    h DOUBLE NOT NULL,
    ppri_y DOUBLE NOT NULL CHECK (ppri_y >= 0),           -- 0: no CAPRI price (FEDE)
    support_y DOUBLE NOT NULL CHECK (support_y = 0 OR (support_y > 0 AND support_y < ppri_y)),  -- PPri_'s support per tonne (K146)
    inpe DOUBLE NOT NULL CHECK (inpe > 0),
    h_ratio DOUBLE NOT NULL,
    PRIMARY KEY (rms, capri_x, capri_y),
    CHECK ((ppri_y > 0) OR (h_ratio = 0 AND y IS NULL))
);
COMMENT ON TABLE noneu_market_supply_nq_2017 IS 'CAPRI''s market supply functions of the non-EU market regions (ProdNQ_): p_hessNQSupp at CAL completed as arm/market1.gms, the land demand rows (x TCRP, FODFAL, FRUN) with their sign turned as arm/market1.gms l. 593, Data_CAL PPRI (tools/build/build_noneu_market_supply_nq.py --year 2017; K54-3; the land market, MARKET_TRQ_PORT.md stage 7). The base year''s: the Hessian of CAPRI''s 2030 calibration (the project lead''s choice (b)) with the producer prices, support and FEDE at Data_CAL BAS and INPE 1 of market_base_1717 (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('noneu_market_supply_nq_2017', 'h', 'U_1000tPerEuPerTonOverINPE', 'capri', 'CAPRI''s p_hessNQSupp (ProdNQ_, arm/market_model.gms l. 1529-1572: quantity in 1000 t, prices over INPE)'),
  ('noneu_market_supply_nq_2017', 'ppri_y', 'U_EuPerTon', 'capri', 'CAPRI''s PPRI (CAPRIunits: U_EuPerTon)'),
  ('noneu_market_supply_nq_2017', 'support_y', 'U_EuPerTon', 'capri', 'CAPRI''s support per tonne in the producer price (PPri_, arm/market_model.gms l. 3046-3060: PSEi + PSEd + AREP x (1 - DECP), Data_CAL); 0 for the rents, raw milk and FEDE (K146)'),
  ('noneu_market_supply_nq_2017', 'inpe', 'U_1unit', 'builder', 'the price index of the non-agricultural good, 1 in the base year 2017 (market_base_1717)'),
  ('noneu_market_supply_nq_2017', 'h_ratio', 'U_1000tPerPriceRatio', 'builder', 'h x (ppri_y - support_y) / inpe');

-- rule: the market supply functions' model codes are market commodities (raw milk included), mapped from CAPRI's, or
-- CAPRI's market land types TCRP, FODFAL, FRUN under their own codes (the land market, noneu_land_market_<year>.csv); a
-- column may also be FEDE, the region's feed energy price (CAPRI's FeedBal_, audit M3; its regions: 22_market_feed_energy.sql)
SELECT DISTINCT 'noneu x' AS what, x AS code FROM noneu_market_supply_nq_2017
WHERE x NOT IN (SELECT code FROM model_commodities) AND x NOT IN ('TCRP', 'FODFAL', 'FRUN')
UNION ALL
SELECT DISTINCT 'noneu y', y FROM noneu_market_supply_nq_2017
WHERE y IS NOT NULL AND y NOT IN (SELECT code FROM model_commodities) AND y NOT IN ('FEDE', 'TCRP', 'FODFAL', 'FRUN')
UNION ALL
SELECT DISTINCT 'noneu x/capri_x', x || '/' || capri_x FROM noneu_market_supply_nq_2017 n
WHERE NOT EXISTS (SELECT 1 FROM model_commodities m WHERE m.code = n.x AND m.capri_code = n.capri_x)
  AND NOT (n.x IN ('TCRP', 'FODFAL', 'FRUN') AND n.x = n.capri_x);

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/noneu_market_prod_2030.csv
CREATE TABLE noneu_market_prod_2030 (
    trade_region VARCHAR NOT NULL REFERENCES model_trade_regions (code),
    rms VARCHAR NOT NULL REFERENCES rms_to_rm (rms),
    capri_x VARCHAR NOT NULL REFERENCES capri_xx1 (code),
    x VARCHAR NOT NULL,                                   -- the model's commodity, or MILK (raw milk)
    prod_kt DOUBLE NOT NULL,
    rmssup INTEGER NOT NULL CHECK (rmssup IN (0, 1)),   -- 1: a CAPRI region with supply models (RMSSUP)
    PRIMARY KEY (rms, capri_x)
);
COMMENT ON TABLE noneu_market_prod_2030 IS 'The production of each product with a row in noneu_market_supply_nq_2030 at CAPRI''s 2030 calibration point (Data_CAL PROD at CAL), for CAPRI''s fixings of the small production cells (arm/set_start_val.gms l. 140-141; capri_mod/market/equations/set_start_val.py V_prodQuant_fixed); the land types left out (tools/build/build_noneu_market_supply_nq.py) The 2030 run''s (capri_data/2017/market/noneu_market_prod.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('noneu_market_prod_2030', 'prod_kt', 'U_1000t', 'capri', 'CAPRI''s PROD at CAL (1000 t)'),
  ('noneu_market_prod_2030', 'rmssup', 'U_1unit', 'builder', 'a flag: 1 for CAPRI''s regions with supply models (RMSSUP; their supply-model products re-bounded every loop, arm/simu_calibration_to_supply.gms l. 395-410)');

-- rule: every production cell is a row of the supply functions
SELECT 'noneu prod without a supply row' AS what, p.rms || '/' || p.capri_x AS code FROM noneu_market_prod_2030 p
WHERE NOT EXISTS (SELECT 1 FROM noneu_market_supply_nq_2030 n WHERE n.rms = p.rms AND n.capri_x = p.capri_x);

-- file: capri_data/2017/market/noneu_market_prod_2017.csv
CREATE TABLE noneu_market_prod_2017 (
    trade_region VARCHAR NOT NULL REFERENCES model_trade_regions (code),
    rms VARCHAR NOT NULL REFERENCES rms_to_rm (rms),
    capri_x VARCHAR NOT NULL REFERENCES capri_xx1 (code),
    x VARCHAR NOT NULL,                                   -- the model's commodity, or MILK (raw milk)
    prod_kt DOUBLE NOT NULL,
    rmssup INTEGER NOT NULL CHECK (rmssup IN (0, 1)),   -- 1: a CAPRI region with supply models (RMSSUP)
    PRIMARY KEY (rms, capri_x)
);
COMMENT ON TABLE noneu_market_prod_2017 IS 'The production of each product with a row in noneu_market_supply_nq_2017 at CAPRI''s ex-post point of the base year (Data_CAL PROD at BAS), for CAPRI''s fixings of the small production cells (arm/set_start_val.gms l. 140-141; capri_mod/market/equations/set_start_val.py V_prodQuant_fixed); the land types left out (tools/build/build_noneu_market_supply_nq.py) The base year''s: CAPRI''s production at Data_CAL BAS (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('noneu_market_prod_2017', 'prod_kt', 'U_1000t', 'capri', 'CAPRI''s PROD at BAS (1000 t)'),
  ('noneu_market_prod_2017', 'rmssup', 'U_1unit', 'builder', 'a flag: 1 for CAPRI''s regions with supply models (RMSSUP; their supply-model products re-bounded every loop, arm/simu_calibration_to_supply.gms l. 395-410)');

-- rule: every production cell is a row of the supply functions
SELECT 'noneu prod without a supply row' AS what, p.rms || '/' || p.capri_x AS code FROM noneu_market_prod_2017 p
WHERE NOT EXISTS (SELECT 1 FROM noneu_market_supply_nq_2017 n WHERE n.rms = p.rms AND n.capri_x = p.capri_x);

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/noneu_land_market_2030.csv
CREATE TABLE noneu_land_market_2030 (
    trade_region VARCHAR NOT NULL REFERENCES model_trade_regions (code),
    rms VARCHAR NOT NULL REFERENCES rms_to_rm (rms),
    lu VARCHAR NOT NULL CHECK (lu IN ('FORE', 'ARTIF', 'OLND', 'TCRP', 'FODFAL', 'FRUN')),
    land_kha DOUBLE NOT NULL CHECK (land_kha >= 0),
    rent DOUBLE NOT NULL,
    alu DOUBLE NOT NULL,
    endogenous INTEGER NOT NULL CHECK (endogenous IN (0, 1)),   -- 1: the rent clears the land market
    avail_kha DOUBLE NOT NULL CHECK (avail_kha > 0),
    PRIMARY KEY (rms, lu)
);
COMMENT ON TABLE noneu_land_market_2030 IS 'CAPRI''s market land block per non-EU market region without supply models (LandSupplyMNL_, LndSupplyEqualsDemand_, rentFromProdpriceLand_, arm/market_model.gms l. 1696-1790): land, rent, MNL constant p_aLU CUR and ARTO - INLW per land type, from sim_ini_21730 (tools/build/build_noneu_market_supply_nq.py build_land_market; MARKET_TRQ_PORT.md stage 7) The 2030 run''s (capri_data/2017/market/noneu_land_market.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('noneu_land_market_2030', 'land_kha', 'U_1000ha', 'capri', 'CAPRI v_land (1000 ha)'),
  ('noneu_land_market_2030', 'rent', 'U_EuPerHa', 'capri', 'CAPRI v_rentPerHa'),
  ('noneu_land_market_2030', 'alu', 'U_ratio', 'capri', 'CAPRI p_aLU CUR, the constant of the MNL exponent (dimensionless)'),
  ('noneu_land_market_2030', 'endogenous', 'U_1unit', 'builder', 'a flag: 1 where the rent is free (v_rentPerHa bounds), 0 fixed'),
  ('noneu_land_market_2030', 'avail_kha', 'U_1000ha', 'capri', 'CAPRI DATA ARTO - INLW LEVL CUR (1000 ha)');

-- file: capri_data/2017/market/noneu_land_market_2017.csv
CREATE TABLE noneu_land_market_2017 (
    trade_region VARCHAR NOT NULL REFERENCES model_trade_regions (code),
    rms VARCHAR NOT NULL REFERENCES rms_to_rm (rms),
    lu VARCHAR NOT NULL CHECK (lu IN ('FORE', 'ARTIF', 'OLND', 'TCRP', 'FODFAL', 'FRUN')),
    land_kha DOUBLE NOT NULL CHECK (land_kha >= 0),
    rent DOUBLE NOT NULL,
    alu DOUBLE NOT NULL,
    endogenous INTEGER NOT NULL CHECK (endogenous IN (0, 1)),   -- 1: the rent clears the land market
    avail_kha DOUBLE NOT NULL CHECK (avail_kha > 0),
    PRIMARY KEY (rms, lu)
);
COMMENT ON TABLE noneu_land_market_2017 IS 'CAPRI''s market land block per non-EU market region without supply models (LandSupplyMNL_, LndSupplyEqualsDemand_, rentFromProdpriceLand_, arm/market_model.gms l. 1696-1790): land, rent, MNL constant and ARTO - INLW per land type (tools/build/build_noneu_market_supply_nq.py --year 2017 build_land_market; MARKET_TRQ_PORT.md stage 7). The base year''s: CAPRI''s ex-post market solution at 2017 (market_base_1717 LEVL, D_AREA), the 2030 calibration''s p_bLu and the constants re-fitted there as arm/trim_elas.gms l. 432 (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('noneu_land_market_2017', 'land_kha', 'U_1000ha', 'capri', 'CAPRI''s LEVL at 2017 of market_base_1717 (1000 ha)'),
  ('noneu_land_market_2017', 'rent', 'U_EuPerHa', 'capri', 'CAPRI''s D_AREA at 2017 of market_base_1717 (the rent per ha)'),
  ('noneu_land_market_2017', 'alu', 'U_ratio', 'builder', 'the constant of the MNL exponent re-fitted at the base year''s point as arm/trim_elas.gms l. 432 (dimensionless)'),
  ('noneu_land_market_2017', 'endogenous', 'U_1unit', 'builder', 'a flag: 1 where the rent is free (v_rentPerHa bounds), 0 fixed'),
  ('noneu_land_market_2017', 'avail_kha', 'U_1000ha', 'capri', 'CAPRI''s ARTO - INLW LEVL at 2017 of market_base_1717 (1000 ha)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/noneu_land_mnl_2030.csv
CREATE TABLE noneu_land_mnl_2030 (
    rms VARCHAR NOT NULL REFERENCES rms_to_rm (rms),
    lu VARCHAR NOT NULL,
    lu1 VARCHAR NOT NULL,
    b DOUBLE NOT NULL,
    PRIMARY KEY (rms, lu, lu1)
);
COMMENT ON TABLE noneu_land_mnl_2030 IS 'CAPRI''s MNL land supply coefficients p_bLu CUR per non-EU market region (the exponent of land type lu in the rent of lu1), from sim_ini_21730 (tools/build/build_noneu_market_supply_nq.py build_land_market) The 2030 run''s (capri_data/2017/market/noneu_land_mnl.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('noneu_land_mnl_2030', 'b', 'U_ratio', 'capri', 'CAPRI p_bLu CUR, per EUR/ha of rent (the exponent is dimensionless)');

-- file: capri_data/2017/market/noneu_land_mnl_2017.csv
CREATE TABLE noneu_land_mnl_2017 (
    rms VARCHAR NOT NULL REFERENCES rms_to_rm (rms),
    lu VARCHAR NOT NULL,
    lu1 VARCHAR NOT NULL,
    b DOUBLE NOT NULL,
    PRIMARY KEY (rms, lu, lu1)
);
COMMENT ON TABLE noneu_land_mnl_2017 IS 'CAPRI''s MNL land supply coefficients p_bLu CUR per non-EU market region (the exponent of land type lu in the rent of lu1), from sim_ini_21730 (tools/build/build_noneu_market_supply_nq.py build_land_market) The base year''s: the 2030 calibration''s p_bLu (the project lead''s choice (b); KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('noneu_land_mnl_2017', 'b', 'U_ratio', 'capri', 'CAPRI p_bLu CUR, per EUR/ha of rent (the exponent is dimensionless)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/noneu_land_elas_2030.csv
CREATE TABLE noneu_land_elas_2030 (
    rms VARCHAR NOT NULL REFERENCES rms_to_rm (rms),
    lu VARCHAR NOT NULL CHECK (lu IN ('FORE', 'ARTIF', 'OLND', 'TCRP', 'FODFAL', 'FRUN')),
    lu1 VARCHAR NOT NULL CHECK (lu1 IN ('FORE', 'ARTIF', 'OLND', 'TCRP', 'FODFAL', 'FRUN')),
    elas DOUBLE NOT NULL,
    inpe DOUBLE NOT NULL CHECK (inpe > 0),
    PRIMARY KEY (rms, lu, lu1)
);
COMMENT ON TABLE noneu_land_elas_2030 IS 'CAPRI''s land-use elasticities p_elasLU at the calibration point (the land of lu to the rent of lu1) and the input price index DATA PPri Inpe CAL per non-EU market region, from sim_ini_21730 on the raw set: the land owners'' welfare (reports/welfare.gms l. 345-400; tools/build/build_noneu_land_welfare.py; register DEP-43) The 2030 run''s (capri_data/2017/market/noneu_land_elas.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('noneu_land_elas_2030', 'elas', 'U_Elasticity', 'capri', 'CAPRI p_elasLU(RMS, luEla, luEla1, "CAL")'),
  ('noneu_land_elas_2030', 'inpe', 'U_ratio', 'capri', 'CAPRI DATA(RMS, "PPri", "Inpe", "CAL"), the input price index (welfare.gms divides the rents by it)');

-- file: capri_data/2017/market/noneu_land_elas_2017.csv
CREATE TABLE noneu_land_elas_2017 (
    rms VARCHAR NOT NULL REFERENCES rms_to_rm (rms),
    lu VARCHAR NOT NULL CHECK (lu IN ('FORE', 'ARTIF', 'OLND', 'TCRP', 'FODFAL', 'FRUN')),
    lu1 VARCHAR NOT NULL CHECK (lu1 IN ('FORE', 'ARTIF', 'OLND', 'TCRP', 'FODFAL', 'FRUN')),
    elas DOUBLE NOT NULL,
    inpe DOUBLE NOT NULL CHECK (inpe > 0),
    PRIMARY KEY (rms, lu, lu1)
);
COMMENT ON TABLE noneu_land_elas_2017 IS 'CAPRI''s land-use elasticities p_elasLU at the calibration point (the land of lu to the rent of lu1) and the input price index DATA PPri Inpe CAL per non-EU market region, from sim_ini_21730 on the raw set: the land owners'' welfare (reports/welfare.gms l. 345-400; tools/build/build_noneu_land_welfare.py; register DEP-43) The base year''s: CAPRI''s 2030 calibration''s p_elasLU (the project lead''s choice (b)) with PPri Inpe at BAS (1) (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('noneu_land_elas_2017', 'elas', 'U_Elasticity', 'capri', 'CAPRI p_elasLU(RMS, luEla, luEla1, "CAL")'),
  ('noneu_land_elas_2017', 'inpe', 'U_ratio', 'capri', 'CAPRI DATA(RMS, "PPri", "Inpe", "BAS"), the input price index (welfare.gms divides the rents by it)');

-- file: capri_data/2017/market/noneu_supply_order.csv
CREATE TABLE noneu_supply_order (
    capri_x VARCHAR NOT NULL PRIMARY KEY,
    position INTEGER NOT NULL UNIQUE CHECK (position > 0)
);
COMMENT ON TABLE noneu_supply_order IS 'CAPRI''s label order of its market supply netputs (GAMS''s universe order: the record order of p_hessNQSupp in elas_2_1730defaulta on the raw set), the order of reports/welfare.gms''s LOOP over XX1 that attributes the farms'' profit of the market regions to the netputs (tools/build/build_noneu_land_welfare.py; register DEP-43)';
INSERT INTO value_units VALUES
  ('noneu_supply_order', 'position', 'U_1unit', 'capri', 'the label''s position in CAPRI''s universe order (1 the first)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/luc_market_priors_2030.csv
CREATE TABLE luc_market_priors_2030 (
    rms VARCHAR NOT NULL REFERENCES rms_to_rm (rms),
    lucpos VARCHAR NOT NULL,
    from_class VARCHAR NOT NULL CHECK (from_class IN ('FORE', 'ARTIF', 'CROP', 'WETLND', 'GRSLND', 'RESLND')),
    to_class VARCHAR NOT NULL CHECK (to_class IN ('FORE', 'ARTIF', 'CROP', 'WETLND', 'GRSLND', 'RESLND')),
    annual_factor DOUBLE NOT NULL CHECK (annual_factor >= 1),
    alpha DOUBLE NOT NULL CHECK (alpha > 1),
    beta DOUBLE NOT NULL CHECK (beta > 0),
    lower DOUBLE NOT NULL CHECK (lower >= 0),
    upper DOUBLE NOT NULL,
    level_cal DOUBLE NOT NULL CHECK (level_cal >= 0),
    PRIMARY KEY (rms, lucpos)
);
COMMENT ON TABLE luc_market_priors_2030 IS 'CAPRI''s land-use-change estimation of the market outside the EU (luc_market): per non-EU market region with the land block and transition (lucpos, from one UNFCCC land class to another), the annual factor (2030 minus the initial land-use year 2025 off the diagonal, 1 on it; arm/prep_market.gms l. 178), the gamma prior (p_lucPriorMrk alpha, beta, lower, upper) and CAPRI''s transition at its 2030 calibration point (DATA LEVL CAL), from sim_ini_21730 (tools/build/build_luc_market.py) The 2030 run''s (capri_data/2017/market/luc_market_priors.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('luc_market_priors_2030', 'annual_factor', 'U_1unit', 'capri', 'CAPRI p_lucAnnualFac as arm/prep_market.gms l. 178 sets it: calyea observed minus initialLandUse (years), 1 on the diagonal'),
  ('luc_market_priors_2030', 'alpha', 'U_ratio', 'capri', 'CAPRI p_lucPriorMrk alpha of the gamma density (dimensionless)'),
  ('luc_market_priors_2030', 'beta', 'U_ratio', 'capri', 'CAPRI p_lucPriorMrk beta of the gamma density, per 1000 ha'),
  ('luc_market_priors_2030', 'lower', 'U_1000ha', 'capri', 'CAPRI p_lucPriorMrk lower (the bound of v_lucpos)'),
  ('luc_market_priors_2030', 'upper', 'U_1000ha', 'capri', 'CAPRI p_lucPriorMrk upper (inf)'),
  ('luc_market_priors_2030', 'level_cal', 'U_1000ha', 'capri', 'CAPRI DATA LEVL CAL of the transition: annual off the diagonal, total on it');

-- file: capri_data/2017/market/luc_market_priors_2017.csv
CREATE TABLE luc_market_priors_2017 (
    rms VARCHAR NOT NULL REFERENCES rms_to_rm (rms),
    lucpos VARCHAR NOT NULL,
    from_class VARCHAR NOT NULL CHECK (from_class IN ('FORE', 'ARTIF', 'CROP', 'WETLND', 'GRSLND', 'RESLND')),
    to_class VARCHAR NOT NULL CHECK (to_class IN ('FORE', 'ARTIF', 'CROP', 'WETLND', 'GRSLND', 'RESLND')),
    annual_factor DOUBLE NOT NULL CHECK (annual_factor >= 1),
    alpha DOUBLE NOT NULL CHECK (alpha > 1),
    beta DOUBLE NOT NULL CHECK (beta > 0),
    lower DOUBLE NOT NULL CHECK (lower >= 0),
    upper DOUBLE NOT NULL,
    level_cal DOUBLE NOT NULL CHECK (level_cal >= 0),
    PRIMARY KEY (rms, lucpos)
);
COMMENT ON TABLE luc_market_priors_2017 IS 'CAPRI''s land-use-change estimation of the market outside the EU (luc_market): per non-EU market region with the land block and transition (lucpos, from one UNFCCC land class to another), the annual factor (2030 minus the initial land-use year 2025 off the diagonal, 1 on it; arm/prep_market.gms l. 178), the gamma prior (p_lucPriorMrk alpha, beta, lower, upper) and CAPRI''s transition at its 2030 calibration point (DATA LEVL CAL), from sim_ini_21730 (tools/build/build_luc_market.py) The base year''''s (2017): CAPREG''''s one-year step at CAPRI''''s base data (DATA BAS), the 2030 calibration''''s priors (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('luc_market_priors_2017', 'annual_factor', 'U_1unit', 'capri', 'CAPRI p_lucAnnualFac as arm/prep_market.gms l. 178 sets it: calyea observed minus initialLandUse (years), 1 on the diagonal'),
  ('luc_market_priors_2017', 'alpha', 'U_ratio', 'capri', 'CAPRI p_lucPriorMrk alpha of the gamma density (dimensionless)'),
  ('luc_market_priors_2017', 'beta', 'U_ratio', 'capri', 'CAPRI p_lucPriorMrk beta of the gamma density, per 1000 ha'),
  ('luc_market_priors_2017', 'lower', 'U_1000ha', 'capri', 'CAPRI p_lucPriorMrk lower (the bound of v_lucpos)'),
  ('luc_market_priors_2017', 'upper', 'U_1000ha', 'capri', 'CAPRI p_lucPriorMrk upper (inf)'),
  ('luc_market_priors_2017', 'level_cal', 'U_1000ha', 'capri', 'CAPRI DATA LEVL CAL of the transition: annual off the diagonal, total on it');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/luc_market_classes_2030.csv
CREATE TABLE luc_market_classes_2030 (
    rms VARCHAR NOT NULL REFERENCES rms_to_rm (rms),
    luclass VARCHAR NOT NULL CHECK (luclass IN ('FORE', 'ARTIF', 'CROP', 'WETLND', 'GRSLND', 'RESLND')),
    initial_kha DOUBLE NOT NULL CHECK (initial_kha >= 0),
    inlw_kha DOUBLE NOT NULL CHECK (inlw_kha >= 0),
    PRIMARY KEY (rms, luclass)
);
COMMENT ON TABLE luc_market_classes_2030 IS 'CAPRI''s initial land per UNFCCC land class of the market''s land-use-change estimation (p_lucPriorMrk initialLandUse, the 2025 baseline file''s land) and the region''s inland waters (DATA INLW LEVL CUR), from sim_ini_21730 (tools/build/build_luc_market.py) The 2030 run''s (capri_data/2017/market/luc_market_classes.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('luc_market_classes_2030', 'initial_kha', 'U_1000ha', 'capri', 'CAPRI p_lucPriorMrk initialLandUse'),
  ('luc_market_classes_2030', 'inlw_kha', 'U_1000ha', 'capri', 'CAPRI DATA INLW LEVL CUR (repeated on each class row)');

-- file: capri_data/2017/market/luc_market_classes_2017.csv
CREATE TABLE luc_market_classes_2017 (
    rms VARCHAR NOT NULL REFERENCES rms_to_rm (rms),
    luclass VARCHAR NOT NULL CHECK (luclass IN ('FORE', 'ARTIF', 'CROP', 'WETLND', 'GRSLND', 'RESLND')),
    initial_kha DOUBLE NOT NULL CHECK (initial_kha >= 0),
    inlw_kha DOUBLE NOT NULL CHECK (inlw_kha >= 0),
    PRIMARY KEY (rms, luclass)
);
COMMENT ON TABLE luc_market_classes_2017 IS 'CAPRI''s initial land per UNFCCC land class of the market''s land-use-change estimation (p_lucPriorMrk initialLandUse, the 2025 baseline file''s land) and the region''s inland waters (DATA INLW LEVL CUR), from sim_ini_21730 (tools/build/build_luc_market.py) The base year''''s (2017): CAPREG''''s one-year step at CAPRI''''s base data (DATA BAS), the 2030 calibration''''s priors (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('luc_market_classes_2017', 'initial_kha', 'U_1000ha', 'capri', 'CAPRI p_lucPriorMrk initialLandUse'),
  ('luc_market_classes_2017', 'inlw_kha', 'U_1000ha', 'capri', 'CAPRI DATA INLW LEVL CUR (repeated on each class row)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/market/luc_market_shares_2030.csv
CREATE TABLE luc_market_shares_2030 (
    rms VARCHAR NOT NULL REFERENCES rms_to_rm (rms),
    target VARCHAR NOT NULL,
    source VARCHAR NOT NULL,
    share DOUBLE NOT NULL CHECK (share >= 0 AND share <= 1),
    PRIMARY KEY (rms, target, source)
);
COMMENT ON TABLE luc_market_shares_2030 IS 'CAPRI''s shares linking the market''s land types to the UNFCCC land classes (p_shFstInSecMrk, LinkLuWithShares_, arm/define_land_params.gms l. 763-805; GRAS and TGRS as shares of FODFAL), from sim_ini_21730 (tools/build/build_luc_market.py) The 2030 run''s (capri_data/2017/market/luc_market_shares.csv until 5 December 2026, KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('luc_market_shares_2030', 'share', 'U_ratio', 'capri', 'CAPRI p_shFstInSecMrk (the share of source in target)');

-- file: capri_data/2017/market/luc_market_shares_2017.csv
CREATE TABLE luc_market_shares_2017 (
    rms VARCHAR NOT NULL REFERENCES rms_to_rm (rms),
    target VARCHAR NOT NULL,
    source VARCHAR NOT NULL,
    share DOUBLE NOT NULL CHECK (share >= 0 AND share <= 1),
    PRIMARY KEY (rms, target, source)
);
COMMENT ON TABLE luc_market_shares_2017 IS 'CAPRI''s shares linking the market''s land types to the UNFCCC land classes (p_shFstInSecMrk, LinkLuWithShares_, arm/define_land_params.gms l. 763-805; GRAS and TGRS as shares of FODFAL), from sim_ini_21730 (tools/build/build_luc_market.py) The base year''''s (2017): CAPREG''''s one-year step at CAPRI''''s base data (DATA BAS), the 2030 calibration''''s priors (KNOWN_ISSUES K253).';
INSERT INTO value_units VALUES
  ('luc_market_shares_2017', 'share', 'U_ratio', 'capri', 'CAPRI p_shFstInSecMrk (the share of source in target)');

-- file: capri_data/2017/market/luc_market_land_bas.csv
CREATE TABLE luc_market_land_bas (
    rms VARCHAR NOT NULL REFERENCES rms_to_rm (rms),
    cols VARCHAR NOT NULL CHECK (cols IN ('FORE', 'ARTIF', 'CROP', 'WETLND', 'GRSLND', 'RESLND', 'GRAS', 'ARAC', 'FRUN')),
    bas_kha DOUBLE NOT NULL CHECK (bas_kha > 0),
    PRIMARY KEY (rms, cols)
);
COMMENT ON TABLE luc_market_land_bas IS 'CAPRI''s base-period land of the market regions without supply models, DATA(rms, cols, LEVL, BAS) of the UNFCCC classes and GRAS, GRSLND, ARAC, FRUN (the levels the market''s call of envind/calc_lulucf_carbon.gms reads, capmod.gms l. 588), from sim_ini_21730 (tools/build/build_luc_market.py); nonzero levels only';
INSERT INTO value_units VALUES
  ('luc_market_land_bas', 'bas_kha', 'U_1000ha', 'capri', 'CAPRI DATA LEVL BAS');

-- rule: every region of the land-use-change estimation has CAPRI's market land block
SELECT DISTINCT p.rms FROM luc_market_priors_2030 p
WHERE NOT EXISTS (SELECT 1 FROM noneu_land_market_2030 l WHERE l.rms = p.rms)
UNION ALL
SELECT DISTINCT p.rms FROM luc_market_priors_2017 p
WHERE NOT EXISTS (SELECT 1 FROM noneu_land_market_2017 l WHERE l.rms = p.rms);

-- rule: the initial land of the six classes is a region's total land (one balance of the estimation is implied)
SELECT c.rms, c.ini, l.avail + c.inlw AS arto
FROM (SELECT rms, sum(initial_kha) AS ini, max(inlw_kha) AS inlw FROM luc_market_classes_2030 GROUP BY rms) c
JOIN (SELECT rms, max(avail_kha) AS avail FROM noneu_land_market_2030 GROUP BY rms) l USING (rms)
WHERE abs(c.ini - l.avail - c.inlw) > 1e-6 * l.avail
UNION ALL
SELECT c.rms, c.ini, l.avail + c.inlw AS arto
FROM (SELECT rms, sum(initial_kha) AS ini, max(inlw_kha) AS inlw FROM luc_market_classes_2017 GROUP BY rms) c
JOIN (SELECT rms, max(avail_kha) AS avail FROM noneu_land_market_2017 GROUP BY rms) l USING (rms)
WHERE abs(c.ini - l.avail - c.inlw) > 1e-6 * l.avail;

-- rule: each land market region's land types are in its MNL coefficients
SELECT DISTINCT m.rms, m.lu FROM noneu_land_mnl_2030 m
WHERE NOT EXISTS (SELECT 1 FROM noneu_land_market_2030 l WHERE l.rms = m.rms AND l.lu = m.lu)
   OR NOT EXISTS (SELECT 1 FROM noneu_land_market_2030 l WHERE l.rms = m.rms AND l.lu = m.lu1)
UNION ALL
SELECT DISTINCT m.rms, m.lu FROM noneu_land_mnl_2017 m
WHERE NOT EXISTS (SELECT 1 FROM noneu_land_market_2017 l WHERE l.rms = m.rms AND l.lu = m.lu)
   OR NOT EXISTS (SELECT 1 FROM noneu_land_market_2017 l WHERE l.rms = m.rms AND l.lu = m.lu1);

-- rule: each behavioural region's trade region is its market region's
SELECT n.rms, n.trade_region, r.rm FROM (SELECT DISTINCT rms, trade_region FROM noneu_market_supply_nq_2030
                                         UNION SELECT DISTINCT rms, trade_region FROM noneu_market_supply_nq_2017) n
JOIN rms_to_rm r USING (rms)
LEFT JOIN model_trade_regions t ON t.capri_rm = r.rm
WHERE coalesce(t.code, 'ROW') <> n.trade_region;

-- rule: CAPRI's Hessian is symmetric in prices once completed (h_xy = h_yx: arm/market1.gms l. 574), before the land
-- rows' sign is turned (l. 593): a term between a product and a land type is minus its transpose
SELECT a.rms, a.capri_x, a.capri_y, a.h, b.h FROM noneu_market_supply_nq_2030 a
JOIN noneu_market_supply_nq_2030 b ON a.rms = b.rms AND a.capri_x = b.capri_y AND a.capri_y = b.capri_x
WHERE CASE WHEN (a.capri_x IN ('TCRP', 'FODFAL', 'FRUN')) <> (a.capri_y IN ('TCRP', 'FODFAL', 'FRUN'))
           THEN a.h <> -b.h ELSE a.h <> b.h END
UNION ALL
SELECT a.rms, a.capri_x, a.capri_y, a.h, b.h FROM noneu_market_supply_nq_2017 a
JOIN noneu_market_supply_nq_2017 b ON a.rms = b.rms AND a.capri_x = b.capri_y AND a.capri_y = b.capri_x
WHERE CASE WHEN (a.capri_x IN ('TCRP', 'FODFAL', 'FRUN')) <> (a.capri_y IN ('TCRP', 'FODFAL', 'FRUN'))
           THEN a.h <> -b.h ELSE a.h <> b.h END
UNION ALL
SELECT a.ms, a.x, a.y, a.h, b.h FROM eu_market_supply_nq_2030 a
JOIN eu_market_supply_nq_2030 b ON a.ms = b.ms AND a.x = b.y AND a.y = b.x
WHERE a.h <> b.h
UNION ALL
SELECT a.ms, a.x, a.y, a.h, b.h FROM eu_market_supply_nq_2017 a
JOIN eu_market_supply_nq_2017 b ON a.ms = b.ms AND a.x = b.y AND a.y = b.x
WHERE a.h <> b.h;

-- rule: every column of the long tables declared here has its unit, every unit is in the catalogue
SELECT t.tbl, t.item FROM (VALUES ('eu_market_supply_nq_2030', 'h'), ('eu_market_supply_nq_2030', 'ppri_y'),
    ('eu_market_supply_nq_2030', 'inpe'), ('eu_market_supply_nq_2030', 'h_ratio'), ('eu_market_supply_nq_2017', 'h'),
    ('eu_market_supply_nq_2017', 'ppri_y'), ('eu_market_supply_nq_2017', 'inpe'), ('eu_market_supply_nq_2017', 'h_ratio'),
    ('noneu_market_supply_nq_2030', 'h'), ('noneu_market_supply_nq_2030', 'ppri_y'),
    ('noneu_market_supply_nq_2030', 'support_y'), ('noneu_market_supply_nq_2030', 'inpe'),
    ('noneu_market_supply_nq_2030', 'h_ratio'), ('noneu_market_supply_nq_2017', 'h'), ('noneu_market_supply_nq_2017', 'ppri_y'),
    ('noneu_market_supply_nq_2017', 'support_y'), ('noneu_market_supply_nq_2017', 'inpe'),
    ('noneu_market_supply_nq_2017', 'h_ratio'))
    t(tbl, item)
WHERE NOT EXISTS (SELECT 1 FROM value_units v WHERE v.tbl = t.tbl AND v.item = t.item AND v.unit IN (SELECT code FROM units));
