-- Inputs under capri_data/trajectories. Generated structure (types, NOT NULL, keys) from the files on 29 October 2026; units open where no
-- builder or CAPRI file states them (value_units).

-- file: capri_data/baselines/capri_greendeal_ref/1730/trajectories/capri_cap_premium_2030.csv
-- AGGT, BEFM, CACR, CATA, EAAG, HEIR, RUMI, SCOW: empty where CAPRI's data have no record, as this file's other columns (the units of the UK,
-- Turkey and the Western Balkans, 4 November 2026)
CREATE TABLE traj_capri_cap_premium_2030 (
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
    NECR DOUBLE,                           -- the new energy crops (no base-year column; KNOWN_ISSUES K216)
    PRIMARY KEY (region)
);
COMMENT ON TABLE traj_capri_cap_premium_2030 IS 'CAPRI''s 2030 prices and premiums for the model''s 2030 baseline, in 2017 money. (tools/build/build_price_trajectory_2030.py)';
INSERT INTO value_units VALUES
  ('traj_capri_cap_premium_2030', 'SWHE', NULL, 'open', 'capri_cap_premium_2030.SWHE: unit to be established'),
  ('traj_capri_cap_premium_2030', 'DWHE', NULL, 'open', 'capri_cap_premium_2030.DWHE: unit to be established'),
  ('traj_capri_cap_premium_2030', 'RYEM', NULL, 'open', 'capri_cap_premium_2030.RYEM: unit to be established'),
  ('traj_capri_cap_premium_2030', 'BARL', NULL, 'open', 'capri_cap_premium_2030.BARL: unit to be established'),
  ('traj_capri_cap_premium_2030', 'OATS', NULL, 'open', 'capri_cap_premium_2030.OATS: unit to be established'),
  ('traj_capri_cap_premium_2030', 'MAIZ', NULL, 'open', 'capri_cap_premium_2030.MAIZ: unit to be established'),
  ('traj_capri_cap_premium_2030', 'OCER', NULL, 'open', 'capri_cap_premium_2030.OCER: unit to be established'),
  ('traj_capri_cap_premium_2030', 'PARI', NULL, 'open', 'capri_cap_premium_2030.PARI: unit to be established'),
  ('traj_capri_cap_premium_2030', 'PULS', NULL, 'open', 'capri_cap_premium_2030.PULS: unit to be established'),
  ('traj_capri_cap_premium_2030', 'OCRO', NULL, 'open', 'capri_cap_premium_2030.OCRO: unit to be established'),
  ('traj_capri_cap_premium_2030', 'OIND', NULL, 'open', 'capri_cap_premium_2030.OIND: unit to be established'),
  ('traj_capri_cap_premium_2030', 'NURS', NULL, 'open', 'capri_cap_premium_2030.NURS: unit to be established'),
  ('traj_capri_cap_premium_2030', 'FLOW', NULL, 'open', 'capri_cap_premium_2030.FLOW: unit to be established'),
  ('traj_capri_cap_premium_2030', 'SUGB', NULL, 'open', 'capri_cap_premium_2030.SUGB: unit to be established'),
  ('traj_capri_cap_premium_2030', 'POTA', NULL, 'open', 'capri_cap_premium_2030.POTA: unit to be established'),
  ('traj_capri_cap_premium_2030', 'TOMA', NULL, 'open', 'capri_cap_premium_2030.TOMA: unit to be established'),
  ('traj_capri_cap_premium_2030', 'OVEG', NULL, 'open', 'capri_cap_premium_2030.OVEG: unit to be established'),
  ('traj_capri_cap_premium_2030', 'APPL', NULL, 'open', 'capri_cap_premium_2030.APPL: unit to be established'),
  ('traj_capri_cap_premium_2030', 'OFRU', NULL, 'open', 'capri_cap_premium_2030.OFRU: unit to be established'),
  ('traj_capri_cap_premium_2030', 'CITR', NULL, 'open', 'capri_cap_premium_2030.CITR: unit to be established'),
  ('traj_capri_cap_premium_2030', 'TAGR', NULL, 'open', 'capri_cap_premium_2030.TAGR: unit to be established'),
  ('traj_capri_cap_premium_2030', 'TWIN', NULL, 'open', 'capri_cap_premium_2030.TWIN: unit to be established'),
  ('traj_capri_cap_premium_2030', 'OLIV', NULL, 'open', 'capri_cap_premium_2030.OLIV: unit to be established'),
  ('traj_capri_cap_premium_2030', 'TABO', NULL, 'open', 'capri_cap_premium_2030.TABO: unit to be established'),
  ('traj_capri_cap_premium_2030', 'GRAE', NULL, 'open', 'capri_cap_premium_2030.GRAE: unit to be established'),
  ('traj_capri_cap_premium_2030', 'GRAI', NULL, 'open', 'capri_cap_premium_2030.GRAI: unit to be established'),
  ('traj_capri_cap_premium_2030', 'GRAS', NULL, 'open', 'capri_cap_premium_2030.GRAS: unit to be established'),
  ('traj_capri_cap_premium_2030', 'TOBA', NULL, 'open', 'capri_cap_premium_2030.TOBA: unit to be established'),
  ('traj_capri_cap_premium_2030', 'MAIF', NULL, 'open', 'capri_cap_premium_2030.MAIF: unit to be established'),
  ('traj_capri_cap_premium_2030', 'RAPE', NULL, 'open', 'capri_cap_premium_2030.RAPE: unit to be established'),
  ('traj_capri_cap_premium_2030', 'SUNF', NULL, 'open', 'capri_cap_premium_2030.SUNF: unit to be established'),
  ('traj_capri_cap_premium_2030', 'SOYA', NULL, 'open', 'capri_cap_premium_2030.SOYA: unit to be established'),
  ('traj_capri_cap_premium_2030', 'OOIL', NULL, 'open', 'capri_cap_premium_2030.OOIL: unit to be established'),
  ('traj_capri_cap_premium_2030', 'TEXT', NULL, 'open', 'capri_cap_premium_2030.TEXT: unit to be established'),
  ('traj_capri_cap_premium_2030', 'FALL', NULL, 'open', 'capri_cap_premium_2030.FALL: unit to be established'),
  ('traj_capri_cap_premium_2030', 'AGGT', NULL, 'open', 'capri_cap_premium_2030.AGGT: unit to be established'),
  ('traj_capri_cap_premium_2030', 'ANNC', NULL, 'open', 'capri_cap_premium_2030.ANNC: unit to be established'),
  ('traj_capri_cap_premium_2030', 'ARAC', NULL, 'open', 'capri_cap_premium_2030.ARAC: unit to be established'),
  ('traj_capri_cap_premium_2030', 'BEFM', NULL, 'open', 'capri_cap_premium_2030.BEFM: unit to be established'),
  ('traj_capri_cap_premium_2030', 'BULF', NULL, 'open', 'capri_cap_premium_2030.BULF: unit to be established'),
  ('traj_capri_cap_premium_2030', 'BULH', NULL, 'open', 'capri_cap_premium_2030.BULH: unit to be established'),
  ('traj_capri_cap_premium_2030', 'BULL', NULL, 'open', 'capri_cap_premium_2030.BULL: unit to be established'),
  ('traj_capri_cap_premium_2030', 'CACR', NULL, 'open', 'capri_cap_premium_2030.CACR: unit to be established'),
  ('traj_capri_cap_premium_2030', 'CAFF', NULL, 'open', 'capri_cap_premium_2030.CAFF: unit to be established'),
  ('traj_capri_cap_premium_2030', 'CAFR', NULL, 'open', 'capri_cap_premium_2030.CAFR: unit to be established'),
  ('traj_capri_cap_premium_2030', 'CAMF', NULL, 'open', 'capri_cap_premium_2030.CAMF: unit to be established'),
  ('traj_capri_cap_premium_2030', 'CAMR', NULL, 'open', 'capri_cap_premium_2030.CAMR: unit to be established'),
  ('traj_capri_cap_premium_2030', 'CATA', NULL, 'open', 'capri_cap_premium_2030.CATA: unit to be established'),
  ('traj_capri_cap_premium_2030', 'CERE', NULL, 'open', 'capri_cap_premium_2030.CERE: unit to be established'),
  ('traj_capri_cap_premium_2030', 'DCOH', NULL, 'open', 'capri_cap_premium_2030.DCOH: unit to be established'),
  ('traj_capri_cap_premium_2030', 'DCOL', NULL, 'open', 'capri_cap_premium_2030.DCOL: unit to be established'),
  ('traj_capri_cap_premium_2030', 'DCOW', NULL, 'open', 'capri_cap_premium_2030.DCOW: unit to be established'),
  ('traj_capri_cap_premium_2030', 'EAAG', NULL, 'open', 'capri_cap_premium_2030.EAAG: unit to be established'),
  ('traj_capri_cap_premium_2030', 'FODD', NULL, 'open', 'capri_cap_premium_2030.FODD: unit to be established'),
  ('traj_capri_cap_premium_2030', 'FRUN', NULL, 'open', 'capri_cap_premium_2030.FRUN: unit to be established'),
  ('traj_capri_cap_premium_2030', 'HEIF', NULL, 'open', 'capri_cap_premium_2030.HEIF: unit to be established'),
  ('traj_capri_cap_premium_2030', 'HEIH', NULL, 'open', 'capri_cap_premium_2030.HEIH: unit to be established'),
  ('traj_capri_cap_premium_2030', 'HEIL', NULL, 'open', 'capri_cap_premium_2030.HEIL: unit to be established'),
  ('traj_capri_cap_premium_2030', 'HEIR', NULL, 'open', 'capri_cap_premium_2030.HEIR: unit to be established'),
  ('traj_capri_cap_premium_2030', 'HENS', NULL, 'open', 'capri_cap_premium_2030.HENS: unit to be established'),
  ('traj_capri_cap_premium_2030', 'LABT', NULL, 'open', 'capri_cap_premium_2030.LABT: unit to be established'),
  ('traj_capri_cap_premium_2030', 'MODU', NULL, 'open', 'capri_cap_premium_2030.MODU: unit to be established'),
  ('traj_capri_cap_premium_2030', 'OANI', NULL, 'open', 'capri_cap_premium_2030.OANI: unit to be established'),
  ('traj_capri_cap_premium_2030', 'OAR1', NULL, 'open', 'capri_cap_premium_2030.OAR1: unit to be established'),
  ('traj_capri_cap_premium_2030', 'OFAR', NULL, 'open', 'capri_cap_premium_2030.OFAR: unit to be established'),
  ('traj_capri_cap_premium_2030', 'OILS', NULL, 'open', 'capri_cap_premium_2030.OILS: unit to be established'),
  ('traj_capri_cap_premium_2030', 'PERM', NULL, 'open', 'capri_cap_premium_2030.PERM: unit to be established'),
  ('traj_capri_cap_premium_2030', 'PIGF', NULL, 'open', 'capri_cap_premium_2030.PIGF: unit to be established'),
  ('traj_capri_cap_premium_2030', 'PKPL', NULL, 'open', 'capri_cap_premium_2030.PKPL: unit to be established'),
  ('traj_capri_cap_premium_2030', 'POUF', NULL, 'open', 'capri_cap_premium_2030.POUF: unit to be established'),
  ('traj_capri_cap_premium_2030', 'ROOF', NULL, 'open', 'capri_cap_premium_2030.ROOF: unit to be established'),
  ('traj_capri_cap_premium_2030', 'RUMI', NULL, 'open', 'capri_cap_premium_2030.RUMI: unit to be established'),
  ('traj_capri_cap_premium_2030', 'SCOW', NULL, 'open', 'capri_cap_premium_2030.SCOW: unit to be established'),
  ('traj_capri_cap_premium_2030', 'SETF', NULL, 'open', 'capri_cap_premium_2030.SETF: unit to be established'),
  ('traj_capri_cap_premium_2030', 'SHGF', NULL, 'open', 'capri_cap_premium_2030.SHGF: unit to be established'),
  ('traj_capri_cap_premium_2030', 'SHGM', NULL, 'open', 'capri_cap_premium_2030.SHGM: unit to be established'),
  ('traj_capri_cap_premium_2030', 'SOWS', NULL, 'open', 'capri_cap_premium_2030.SOWS: unit to be established'),
  ('traj_capri_cap_premium_2030', 'NECR', 'U_EuPerHa', 'builder', 'CAPRI''s 2030 PRME of NECR per ha (the ported premium module, as the other crops), 2017 money'),
  ('traj_capri_cap_premium_2030', 'VSET', NULL, 'open', 'capri_cap_premium_2030.VSET: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/trajectories/capri_price_ratios_2030.csv
CREATE TABLE traj_capri_price_ratios_2030 (
    ms VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    uvag_2017 DOUBLE NOT NULL,
    uvag_2030 DOUBLE NOT NULL,
    deflator DOUBLE NOT NULL,
    real_ratio DOUBLE NOT NULL,
    PRIMARY KEY (ms, product)
);
COMMENT ON TABLE traj_capri_price_ratios_2030 IS 'CAPRI''s 2030 prices and premiums for the model''s 2030 baseline, in 2017 money. (tools/build/build_price_trajectory_2030.py)';
INSERT INTO value_units VALUES
  ('traj_capri_price_ratios_2030', 'uvag_2017', NULL, 'open', 'capri_price_ratios_2030.uvag_2017: unit to be established'),
  ('traj_capri_price_ratios_2030', 'uvag_2030', NULL, 'open', 'capri_price_ratios_2030.uvag_2030: unit to be established'),
  ('traj_capri_price_ratios_2030', 'deflator', NULL, 'open', 'capri_price_ratios_2030.deflator: unit to be established'),
  ('traj_capri_price_ratios_2030', 'real_ratio', NULL, 'open', 'capri_price_ratios_2030.real_ratio: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/trajectories/capri_feed_bulk_prices_2030.csv
CREATE TABLE traj_capri_feed_bulk_prices_2030 (
    ms VARCHAR NOT NULL,
    product VARCHAR NOT NULL CHECK (product IN ('FCER', 'FPRO', 'FENE', 'FMIL', 'FOTH')),
    uvag_2017 DOUBLE NOT NULL CHECK (uvag_2017 > 0),
    uvag_2030 DOUBLE NOT NULL CHECK (uvag_2030 > 0),
    uvage_2030 DOUBLE NOT NULL CHECK (uvage_2030 > 0),
    deflator DOUBLE NOT NULL CHECK (deflator > 0),
    ratio_uvage DOUBLE NOT NULL CHECK (ratio_uvage > 0),
    PRIMARY KEY (ms, product)
);
COMMENT ON TABLE traj_capri_feed_bulk_prices_2030 IS 'CAPRI''s 2030 purchased feed bulk prices as its supply models hold them, per member state (KNOWN_ISSUES K268, register DEP-14; tools/build/build_feed_bulk_prices_2030.py): the rations'' 2017 price (capri_price_ratios_2030.csv uvag_2017, CAPREG''s UVAG), CAPRI''s reported 2030 UVAG and its 2030 expected unit value UvagE (DATA(MS, "UVAG", IOE, "Y") at the simulation year''s start, capmod/inflation_and_trend_interpolation.gms l. 54, 65; equal to the supply balance''s dual PSHW in its 2030 Green Deal reference, res_2_1730greendeal_refdefaulta dataOut, national rows); ratio_uvage = UvagE 2030 / UVAG 2017 / deflator, the rations'' factor to 2030 (capri_mod/projection/prices.py ration_bulk_price_index). UvagE differs from the reported UVAG for FENE in NO, TU, UK. ms: the two letters of capri_price_ratios_2030.csv (TU Turkey''s).';
INSERT INTO value_units VALUES
  ('traj_capri_feed_bulk_prices_2030', 'uvag_2017', 'U_EuPerTon', 'capri', 'CAPREG''s UVAG of the bulk, 2017: EUR per t'),
  ('traj_capri_feed_bulk_prices_2030', 'uvag_2030', 'U_EuPerTon', 'capri', 'DATA(MS, "UVAG", bulk, 2030): EUR per t, 2030 money'),
  ('traj_capri_feed_bulk_prices_2030', 'uvage_2030', 'U_EuPerTon', 'capri', 'DATA(MS, "UvagE", bulk, 2030): EUR per t, 2030 money'),
  ('traj_capri_feed_bulk_prices_2030', 'deflator', 'U_ratio', 'builder', 'capri_price_ratios_2030.csv''s deflator: CAPRI''s input price index 2030 / 2017'),
  ('traj_capri_feed_bulk_prices_2030', 'ratio_uvage', 'U_ratio', 'builder', 'UvagE 2030 / UVAG 2017 / deflator');

-- file: capri_data/baselines/capri_greendeal_ref/1730/trajectories/capri_young_animal_prices_2030.csv
CREATE TABLE traj_capri_young_animal_prices_2030 (
    ms VARCHAR NOT NULL,
    product VARCHAR NOT NULL,
    uvag_bas DOUBLE NOT NULL CHECK (uvag_bas > 0),
    uvag_2030 DOUBLE NOT NULL CHECK (uvag_2030 > 0),
    ppri_2030 DOUBLE NOT NULL CHECK (ppri_2030 > 0),
    deflator DOUBLE NOT NULL CHECK (deflator > 0),
    ratio_uvag DOUBLE NOT NULL CHECK (ratio_uvag > 0),
    ratio_ppri DOUBLE NOT NULL CHECK (ratio_ppri > 0),
    PRIMARY KEY (ms, product)
);
COMMENT ON TABLE traj_capri_young_animal_prices_2030 IS 'CAPRI''s 2030 young-animal prices per member state (KNOWN_ISSUES K267; tools/build/build_young_animal_prices_2030.py), from its 2030 Green Deal reference (res_2_1730greendeal_refdefaulta dataOut, national rows): the base year''s unit value UVAG at "BAS" (the model''s young-animal value per head), the reported 2030 UVAG (the accounts'' unit value) and the 2030 producer price PPRI (the market''s producer price, equal to the supply balance''s dual PSHW: the value CAPRI''s supply models hold, LINEAR_ at DATA(MS, "UVAG", OMYANI, "Y") moved by PPri, arm/set_prices.gms l. 49-51). ratio_ppri = PPRI 2030 / UVAG BAS / deflator, the supply models'' factor to 2030; ratio_uvag = UVAG 2030 / UVAG BAS / deflator, the income accounts'' (equal to capri_price_ratios_2030.csv''s real_ratio); deflator the member state''s of capri_price_ratios_2030.csv (capri_mod/projection/prices.py apply_capri_prices). ms: the two letters of capri_price_ratios_2030.csv (TU Turkey''s).';
INSERT INTO value_units VALUES
  ('traj_capri_young_animal_prices_2030', 'uvag_bas', 'U_EuPerHd', 'capri', 'DATA(MS, "UVAG", young animal, "BAS"): EUR per head, the base year''s money'),
  ('traj_capri_young_animal_prices_2030', 'uvag_2030', 'U_EuPerHd', 'capri', 'DATA(MS, "UVAG", young animal, 2030): EUR per head, 2030 money'),
  ('traj_capri_young_animal_prices_2030', 'ppri_2030', 'U_EuPerHd', 'capri', 'DATA(MS, "PPRI", young animal, 2030): EUR per head, 2030 money'),
  ('traj_capri_young_animal_prices_2030', 'deflator', 'U_ratio', 'builder', 'capri_price_ratios_2030.csv''s deflator: CAPRI''s input price index 2030 / 2017'),
  ('traj_capri_young_animal_prices_2030', 'ratio_uvag', 'U_ratio', 'builder', 'UVAG 2030 / UVAG BAS / deflator'),
  ('traj_capri_young_animal_prices_2030', 'ratio_ppri', 'U_ratio', 'builder', 'PPRI 2030 / UVAG BAS / deflator');

-- file: capri_data/baselines/capri_greendeal_ref/1730/trajectories/capri_ref_fodder_2030.csv
CREATE TABLE traj_capri_ref_fodder_2030 (
    region VARCHAR NOT NULL,
    crop VARCHAR NOT NULL,
    factor DOUBLE NOT NULL,
    "level" VARCHAR NOT NULL,
    PRIMARY KEY (region, crop, "level")
);
COMMENT ON TABLE traj_capri_ref_fodder_2030 IS 'CAPRI''s 2030 rations and requirements as factors on the model''s 2017 rations (Sprint 9q). (tools/build/build_ration_trajectory_2030.py)';
INSERT INTO value_units VALUES
  ('traj_capri_ref_fodder_2030', 'factor', NULL, 'open', 'capri_ref_fodder_2030.factor: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/trajectories/capri_ref_ration_2030.csv
CREATE TABLE traj_capri_ref_ration_2030 (
    region VARCHAR NOT NULL,
    animal VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    factor DOUBLE NOT NULL,
    "level" VARCHAR NOT NULL,
    PRIMARY KEY (region, animal, "item", "level")
);
COMMENT ON TABLE traj_capri_ref_ration_2030 IS 'CAPRI''s 2030 rations and requirements as factors on the model''s 2017 rations (Sprint 9q). (tools/build/build_ration_trajectory_2030.py)';
INSERT INTO value_units VALUES
  ('traj_capri_ref_ration_2030', 'factor', NULL, 'open', 'capri_ref_ration_2030.factor: unit to be established');

-- file: capri_data/baselines/capri_greendeal_ref/1730/trajectories/chain_fodder_2030.csv
CREATE TABLE traj_chain_fodder_2030 (
    region VARCHAR NOT NULL,
    crop VARCHAR NOT NULL,
    factor DOUBLE NOT NULL,
    "level" VARCHAR NOT NULL,
    PRIMARY KEY (region, crop, "level")
);
COMMENT ON TABLE traj_chain_fodder_2030 IS 'The fodder fed per ha of the fodder crops, 2030 over 2017, the 2030 side from the ported feed chain''s start (the start''s feed use of the fodder bulks, adjust.gms l. 72-73; capri_mod/feed/chain.py on CAPREG''s base year and CAPRI''s trends), the 2017 side CAPREG''s (tools/build/build_ration_trajectory_2030.py --source chain)';
INSERT INTO value_units VALUES
  ('traj_chain_fodder_2030', 'factor', 'U_ratio', 'builder', 'chain_fodder_2030.factor: (FEDM / LEVL) 2030 over 2017');

-- file: capri_data/baselines/capri_greendeal_ref/1730/trajectories/chain_ration_2030.csv
CREATE TABLE traj_chain_ration_2030 (
    region VARCHAR NOT NULL,
    animal VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    factor DOUBLE NOT NULL,
    "level" VARCHAR NOT NULL,
    PRIMARY KEY (region, animal, "item", "level")
);
COMMENT ON TABLE traj_chain_ration_2030 IS 'The 2030 rations, requirements and methane per head as factors on the model''s 2017 ones, the 2030 side from the ported feed chain''s start (capri_mod/feed/chain.py on CAPREG''s base year and CAPRI''s trends; the methane per head of capri_mod/environmental/methane_per_head.py), the 2017 side CAPREG''s (tools/build/build_ration_trajectory_2030.py --source chain)';
INSERT INTO value_units VALUES
  ('traj_chain_ration_2030', 'factor', 'U_ratio', 'builder', 'chain_ration_2030.factor: the item per head (or per head and day x DAYS) 2030 over 2017');

-- file: capri_data/baselines/capri_greendeal_ref/1730/trajectories/chain_ration_members_2030.csv
CREATE TABLE traj_chain_ration_members_2030 (
    region VARCHAR NOT NULL,
    animal VARCHAR NOT NULL,
    member VARCHAR NOT NULL,
    "item" VARCHAR NOT NULL,
    rel DOUBLE NOT NULL CHECK (rel >= 0),
    "level" VARCHAR NOT NULL,
    PRIMARY KEY (region, animal, member, "item")
);
COMMENT ON TABLE traj_chain_ration_members_2030 IS 'The profile of CAPRI''s activities within a model animal at 2030 (the cattle: DCOW, BULF, HFRS, CALV), from the ported feed chain''s start: per member its feeds, requirements (req_ENNE, req_CRPR, req_DMIN, req_DMAX) and methane per stall-year over the model animal''s (rel; the model''s animals are in stalls, CAPRI''s items per animal produced, an animal of fattening length D occupying D / 365 stall-years), its share of the animal''s stalls (STALL_share; sum of STALL_share x rel = 1 per item), of its level (LEVL_share) and its stall-years per animal produced (STALL_years = DAYS / 365), per group of regions as the factors of chain_ration_2030 (tools/build/build_ration_trajectory_2030.py --source chain member_rows); the members'' rations at the model''s base member shares, capri_mod/feed/ration.py member_rations';
INSERT INTO value_units VALUES
  ('traj_chain_ration_members_2030', 'rel', 'U_ratio', 'builder', 'chain_ration_members_2030.rel: the member''s item per stall-year over the model animal''s (LEVL_share, STALL_share: its shares of the level and of the stalls; STALL_years: its stall-years per animal produced)');

-- file: capri_data/baselines/capri_greendeal_ref/1730/trajectories/feed_slope_members_2030.csv
CREATE TABLE traj_feed_slope_members_2030 (
    region VARCHAR NOT NULL,
    member VARCHAR NOT NULL,
    feed VARCHAR NOT NULL,
    slop DOUBLE NOT NULL,
    PRIMARY KEY (region, member, feed)
);
COMMENT ON TABLE traj_feed_slope_members_2030 IS 'CAPRI''s feed-PMP slopes of its cattle activities in its 2030 baseline calibration (pmppar_21730 p_pmpFeedInpCoeff(R, MAACT, "T", FEED, "SLOP"), tools/build/build_pmp_2030.py''s extract), as the cost slope -SLOP over CAPRI''s inflation to 2030 (the model''s 2017 money), for the CAPRI region tools/build/build_feed_ration.py takes for the model region (tools/build/build_feed_slope_members_2030.py); per animal produced: the model turns them to its stall basis (x STALL_years) and to the model animal''s scale, capri_mod/feed/ration.py member_rations, member_slopes';
INSERT INTO value_units VALUES
  ('traj_feed_slope_members_2030', 'slop', 'U_EuPerKg2PerHd', 'builder', 'feed_slope_members_2030.slop: EUR (2017) per head produced per (kg of feed per head)^2');

-- file: capri_data/baselines/capri_greendeal_ref/1730/trajectories/capri_livestock_premium_ratio_2030.csv
-- layout: wide, unnamed
CREATE TABLE traj_capri_livestock_premium_ratio_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    value DOUBLE CHECK (value >= 0),
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE traj_capri_livestock_premium_ratio_2030 IS 'CAPRI''s 2030 / 2017 premium ratio per model animal, real, 2017 activity levels as weights (tools/build/build_price_trajectory_2030.py)';
INSERT INTO value_units SELECT 'traj_capri_livestock_premium_ratio_2030', c, 'U_ratio', 'builder', 'premium 2030 over 2017, real' FROM (VALUES ('SCOW'), ('POUF'), ('BULF'), ('CALV'), ('DCOW'), ('HFRS'), ('HENS'), ('PIGF'), ('SOWS'), ('SHGF'), ('SHGM')) x(c);

-- file: capri_data/baselines/capri_greendeal_ref/1730/trajectories/capri_livestock_premium_2030.csv
-- layout: wide, unnamed
CREATE TABLE traj_capri_livestock_premium_2030 (
    region VARCHAR NOT NULL REFERENCES regional_units (region),
    animal VARCHAR NOT NULL REFERENCES model_activities (code),
    value DOUBLE CHECK (value >= 0),
    PRIMARY KEY (region, animal)
);
COMMENT ON TABLE traj_capri_livestock_premium_2030 IS 'CAPRI''s 2030 premium per model head in 2017 money (sum of the members'' LEVL 2017 x PRME 2030 over the model''s 2017 heads; tools/build/build_price_trajectory_2030.py), taken where CAPRI''s 2017 data pay the animal none (KNOWN_ISSUES K210)';
INSERT INTO value_units SELECT 'traj_capri_livestock_premium_2030', c, 'U_EuPerHd', 'builder', 'CAPRI''s PRME 2030 per model head, 2017 money' FROM (VALUES ('SCOW'), ('POUF'), ('BULF'), ('CALV'), ('DCOW'), ('HFRS'), ('HENS'), ('PIGF'), ('SOWS'), ('SHGF'), ('SHGM')) x(c);
