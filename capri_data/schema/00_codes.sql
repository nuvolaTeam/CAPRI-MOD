-- The code lists: CAPRI's own sets and the model's codes mapped to them (tools/build/build_code_lists.py).
-- Declarations of the data batch (docs/dev/DATA_SCHEMA_DUCKDB.md): tools/check/validate_data.py creates each table,
-- loads the CSV named by the "-- file:" line above it and enforces the types, keys, ranges and references declared here.
-- Files load in name order (00_ first), so later declarations can reference these tables.

-- file: capri_data/codes/capri/PACT.csv
CREATE TABLE capri_pact (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_pact IS 'CAPRI PACT, all production activities (sets.gms; CAPMOD restart file sim_ini_21730)';

-- file: capri_data/codes/capri/MPACT.csv
CREATE TABLE capri_mpact (code VARCHAR PRIMARY KEY REFERENCES capri_pact (code), text VARCHAR);
COMMENT ON TABLE capri_mpact IS 'CAPRI MPACT(PACT), production activities in the supply model';

-- file: capri_data/codes/capri/MCACT.csv
CREATE TABLE capri_mcact (code VARCHAR PRIMARY KEY REFERENCES capri_pact (code), text VARCHAR);
COMMENT ON TABLE capri_mcact IS 'CAPRI MCACT(PACT), crop activities in the supply model';

-- file: capri_data/codes/capri/MAACT.csv
CREATE TABLE capri_maact (code VARCHAR PRIMARY KEY REFERENCES capri_pact (code), text VARCHAR);
COMMENT ON TABLE capri_maact IS 'CAPRI MAACT(PACT), animal activities in the supply model';

-- file: capri_data/codes/capri/pesTSAgg.csv
CREATE TABLE capri_pestsagg (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_pestsagg IS 'CAPRI pesTSAgg, the five pesticide aggregates (sets.gms l. 1761-1767, 4605-4607; pestoAgg l. 4646-4655: under PESTDISAGGStage 5_aggregates pestoAgg = pesModDis = pesTSAgg), the items of the pesticide module (register DEP-51)';

-- file: capri_data/codes/capri/XX.csv
CREATE TABLE capri_xx (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_xx IS 'CAPRI XX, the market model''s products (arm/arm_sets.gms)';

-- file: capri_data/codes/capri/XX1.csv
CREATE TABLE capri_xx1 (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_xx1 IS 'CAPRI''s XX1: the market model''s products with the non-agricultural good, income, the land inputs and feed energy (arm/arm_sets.gms)';

-- file: capri_data/codes/capri/FEED_TO_O.csv
CREATE TABLE capri_feed_to_o (feed VARCHAR NOT NULL, row VARCHAR NOT NULL, PRIMARY KEY (feed, row));
COMMENT ON TABLE capri_feed_to_o IS 'CAPRI''s FEED_TO_O: the feed bulks and their products (sets.gms)';

-- file: capri_data/codes/capri/RALL.csv
CREATE TABLE capri_rall (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_rall IS 'CAPRI RALL, all regional units of the CAPRI system (sets.gms)';

-- file: capri_data/codes/model_activities.csv
CREATE TABLE model_activities (
    code VARCHAR PRIMARY KEY,
    kind VARCHAR NOT NULL CHECK (kind IN ('crop', 'animal')),
    capri_codes VARCHAR NOT NULL,          -- ';'-joined CAPRI PACT codes summed into the model's activity (rule below)
    capmod_codes VARCHAR NOT NULL,         -- the same with CAPRI's supply-model activities carrying PMP terms (GRAS: GRAE;GRAI)
    mapping_source VARCHAR NOT NULL
);
COMMENT ON TABLE model_activities IS 'the model''s activities (capri_mod/data/definitions.py CROPS, ANIMALS) and their CAPRI activities: a declared code list, a source per row (tools/lib/_model_codes.py reads it for the builders)';

-- file: capri_data/codes/capri/landTypesMrk.csv
CREATE TABLE capri_landtypesmrk (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_landtypesmrk IS 'CAPRI landTypesMrk: the land types of the land market (sets.gms)';

-- file: capri_data/codes/capri/FODCRP.csv
CREATE TABLE capri_fodcrp (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_fodcrp IS 'CAPRI FODCRP: the fodder crops (sets.gms)';

-- file: capri_data/codes/capri/landTypes_to_pact.csv
CREATE TABLE capri_landtypes_to_pact (land_type VARCHAR NOT NULL, pact VARCHAR NOT NULL, PRIMARY KEY (land_type, pact));
COMMENT ON TABLE capri_landtypes_to_pact IS 'CAPRI landTypes_to_pact: the land type of each production activity (sets.gms)';

-- file: capri_data/codes/capri/cropDivGrps_mCact.csv
CREATE TABLE capri_cropdivgrps_mcact ("group" VARCHAR NOT NULL, mcact VARCHAR NOT NULL, PRIMARY KEY ("group", mcact));
COMMENT ON TABLE capri_cropdivgrps_mcact IS 'CAPRI cropDivGrps_mCact: the crop-diversification group of each annual crop (sets.gms)';

-- file: capri_data/codes/capri/PSG_TO_A.csv
CREATE TABLE capri_psg_to_a (psgroup VARCHAR NOT NULL, pact VARCHAR NOT NULL, PRIMARY KEY (psgroup, pact));
COMMENT ON TABLE capri_psg_to_a IS 'CAPRI psg_to_a: the activities of each premium group (policy/policy_sets.gms; a scheme''s rate per group reaches them, policy.gms)';

-- file: capri_data/codes/capri/DACT_TO_PACT.csv
CREATE TABLE capri_dact_to_pact (dact VARCHAR NOT NULL, pact VARCHAR NOT NULL, PRIMARY KEY (dact, pact));
COMMENT ON TABLE capri_dact_to_pact IS 'CAPRI DACT_TO_PACT: the data base activities and their high / low variants (sets.gms: DCOW = DCOL + DCOH, BULF, HEIF, GRAS, the set-aside codes)';

-- file: capri_data/codes/capri/MAP_RR.csv
CREATE TABLE capri_map_rr (region VARCHAR NOT NULL, member VARCHAR NOT NULL, PRIMARY KEY (region, member));
COMMENT ON TABLE capri_map_rr IS 'CAPRI MAP_RR: the members of each region (aggregates, member states, NUTS 1 and NUTS 2; policy.gms re-aggregates the declared premiums along it)';

-- file: capri_data/codes/capri/R_RAGG.csv
CREATE TABLE capri_r_ragg (region VARCHAR NOT NULL, "aggregate" VARCHAR NOT NULL, PRIMARY KEY (region, "aggregate"));
COMMENT ON TABLE capri_r_ragg IS 'CAPRI R_RAGG: the regions each region belongs to, itself included (policy.gms breaks the premium declarations down along it)';

-- file: capri_data/codes/capri/NUTS0.csv
CREATE TABLE capri_nuts0 (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_nuts0 IS 'CAPRI NUTS0: the countries (extend_rd_baseline.gms runs the RD money by them)';

-- file: capri_data/codes/capri/SRNUTS2.csv
CREATE TABLE capri_srnuts2 (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_srnuts2 IS 'CAPRI SRNUTS2: the NUTS 2 regions of the supply side (rd_logic.gms)';

-- file: capri_data/codes/capri/SRNUTS2_EXT.csv
CREATE TABLE capri_srnuts2_ext (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_srnuts2_ext IS 'CAPRI SRNUTS2_EXT: the NUTS 2 regions with RD money, the urban ones without agriculture included (extend_rd_baseline.gms)';

-- file: capri_data/codes/capri/PSDPAY_RD.csv
CREATE TABLE capri_psdpay_rd (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_psdpay_rd IS 'CAPRI PSDPAY_RD: the rural development payment schemes (rd_logic.gms)';

-- file: capri_data/codes/capri/PSDPAY_AE.csv
CREATE TABLE capri_psdpay_ae (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_psdpay_ae IS 'CAPRI PSDPAY_AE: the agri-environment payment schemes (rd_logic.gms)';

-- file: capri_data/codes/capri/PSDPAY_vcs.csv
CREATE TABLE capri_psdpay_vcs (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_psdpay_vcs IS 'CAPRI PSDPAY_vcs: the voluntary coupled support''s schemes (taken out of the BPS ceiling, CAP_2014_2020.gms)';

-- file: capri_data/codes/capri/PSDPAY_cscs.csv
CREATE TABLE capri_psdpay_cscs (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_psdpay_cscs IS 'CAPRI PSDPAY_cscs: the crop-specific cotton payment''s schemes (taken out of the BPS ceiling, CAP_2014_2020.gms)';

-- file: capri_data/codes/capri/REGAGGP.csv
CREATE TABLE capri_regaggp (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_regaggp IS 'CAPRI REGAGGP: the EU aggregates with premium declarations (policy.gms)';

-- file: capri_data/codes/capri/REGEU1015.csv
CREATE TABLE capri_regeu1015 (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_regeu1015 IS 'CAPRI REGEU1015: the EU-10 and EU-15 aggregates (policy.gms takes a member state''s premium declarations from them first)';

-- file: capri_data/codes/capri/MSAGG.csv
CREATE TABLE capri_msagg (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_msagg IS 'CAPRI MSAGG: the member states (policy.gms)';

-- file: capri_data/codes/capri/NUTS1A.csv
CREATE TABLE capri_nuts1a (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_nuts1a IS 'CAPRI NUTS1A: the NUTS 1 regions, a member state or unit without one standing for it (policy.gms)';

-- file: capri_data/codes/capri/SRNUTS1.csv
CREATE TABLE capri_srnuts1 (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_srnuts1 IS 'CAPRI SRNUTS1: the NUTS 1 regions a member state''s declared premiums are re-aggregated from (policy.gms)';


-- file: capri_data/codes/model_activity_classes.csv
CREATE TABLE model_activity_classes (
    code VARCHAR PRIMARY KEY REFERENCES model_activities (code),
    land_type VARCHAR,                     -- ARAC, GRAS or FRUN for a crop, empty for an animal
    cropdiv_group VARCHAR,                 -- the crop-diversification group of an annual crop
    fodder INTEGER NOT NULL CHECK (fodder IN (0, 1)),
    fixed INTEGER NOT NULL CHECK (fixed IN (0, 1)),
    organic_target VARCHAR CHECK (organic_target IN ('arable_pp', 'permanent_pp', 'uaa_pp')),   -- empty: not an organic crop
    organic_yield_gap INTEGER NOT NULL CHECK (organic_yield_gap IN (0, 1)),
    pesticide INTEGER NOT NULL CHECK (pesticide IN (0, 1)),
    price_source VARCHAR,                  -- the market whose price an animal earns (a model_commodities code)
    share_term_arable INTEGER NOT NULL CHECK (share_term_arable IN (0, 1)),
    young_outputs VARCHAR,                 -- the young animals in the activity's outputs (CAPRI OYANI), ';'-separated
    technologies INTEGER NOT NULL CHECK (technologies IN (1, 2)),   -- CAPRI's LEVL technologies (T; T1 and T2 at 0.5 each)
    source VARCHAR NOT NULL
);
COMMENT ON TABLE model_activity_classes IS 'the model''s activity classes (refactor stage 3, N6): land type, crop-diversification group, fodder and fixed flags, the organic target group and yield gap, the pesticide yield loss, the price source, the PMP share term''s arable set, the young-animal outputs and the number of CAPRI technologies; a declared table, checked against CAPRI''s sets by build_code_lists (a row that differs names its departure)';

-- file: capri_data/codes/model_cattle_splits.csv
CREATE TABLE model_cattle_splits (
    split VARCHAR PRIMARY KEY,             -- the model's animal and split (BULF, HFRS:rep, CALV:male, ...)
    gains VARCHAR NOT NULL REFERENCES capri_maact (code),
    gives VARCHAR NOT NULL REFERENCES capri_maact (code),
    source VARCHAR NOT NULL
);
COMMENT ON TABLE model_cattle_splits IS 'CAPRI''s cattle activities inside the model''s animals (refactor stage 3, N6): per split the CAPRI activity that gains the stalls and the one that gives them up; a declared table, checked against CAPRI''s MAACT and SplitActs by build_code_lists';

-- file: capri_data/codes/model_default_products.csv
CREATE TABLE model_default_products (
    feed VARCHAR PRIMARY KEY,              -- a CAPRI product without a composition in def_digestibility.gms's table
    "default" VARCHAR NOT NULL,            -- the CAPRI product whose composition it takes (DEF_PRD's form)
    source VARCHAR NOT NULL
);
COMMENT ON TABLE model_default_products IS 'the model''s additions to CAPRI''s default products DEF_PRD (envind/def_digestibility.gms l. 43-55) for the dairy products CAPRI split out of whole milk powder under %MLK_DISAGG% YES (WMIO, WHEP, CASE), which have no composition in its table and no default, so their gross energy is 0 and the milk feeds'' FMIL gross energy falls to 0.001-4.31 Mcal per kg DM by member state (KNOWN_ISSUES K247); read with environment.milk_products_ge "similar_products" (tools/build/build_enteric_feed_factors_2030.py); a declared table';

-- file: capri_data/codes/model_codes_renamed.csv
CREATE TABLE model_codes_renamed (
    old VARCHAR PRIMARY KEY,               -- the model's code until the rename
    new VARCHAR NOT NULL,                  -- the current code: of model_activities, or of model_commodities (a market product)
    renamed VARCHAR NOT NULL,              -- the date of the rename (ISO)
    unambiguous INTEGER NOT NULL CHECK (unambiguous IN (0, 1)),   -- 1: no current code shares the old one
    capri_beside VARCHAR,                  -- CAPRI's codes beside which the old code is CAPRI's own (;-separated)
    source VARCHAR NOT NULL
);
COMMENT ON TABLE model_codes_renamed IS 'the model''s codes renamed (the cattle aggregates under CAPRI''s codes, 27 November 2026, register DEP-9; grain maize, wine, sows, laying hens and poultry fattening and the market''s sugar, butter, skimmed milk powder, whey powder and poultry meat under CAPRI''s codes, 4 December 2026), so the check tools and the results browser read a run written before a rename with the current codes (capri_mod/data/renamed_codes.py); a declared table';

-- file: capri_data/codes/model_price_follows.csv
CREATE TABLE model_price_follows (
    activity VARCHAR PRIMARY KEY REFERENCES model_activities (code),
    commodity VARCHAR NOT NULL,            -- the market commodity whose price the activity's follows
    eu_market INTEGER NOT NULL CHECK (eu_market IN (0, 1)),   -- 1: in the EU's markets' price step too
    share DOUBLE NOT NULL CHECK (share > 0 AND share <= 1),    -- the share of the commodity's relative price change taken (CAPRI's 0.5 for durum wheat, arm/set_prices.gms l. 57-61; K168)
    source VARCHAR NOT NULL
);
COMMENT ON TABLE model_price_follows IS 'the activities whose price follows a market commodity''s (refactor stage 4: beet follows sugar, durum wheat half of the wheat market''s relative change, Norway''s raw milk the MILK market); a declared table';

-- file: capri_data/codes/model_land_types.csv
CREATE TABLE model_land_types (
    code VARCHAR PRIMARY KEY REFERENCES capri_landtypesmrk (code),
    in_land_market INTEGER NOT NULL CHECK (in_land_market IN (0, 1)),
    source VARCHAR NOT NULL
);
COMMENT ON TABLE model_land_types IS 'the land types of the model''s land market, in its column order (refactor stage 3, N6)';

-- file: capri_data/codes/model_commodities.csv
CREATE TABLE model_commodities (
    code VARCHAR PRIMARY KEY,
    capri_code VARCHAR NOT NULL UNIQUE REFERENCES capri_xx (code),
    mapping_source VARCHAR NOT NULL
);
COMMENT ON TABLE model_commodities IS 'the model''s market commodities (capri_mod/data/definitions.py MARKET_COMMODITIES) and CAPRI''s products';

-- file: capri_data/codes/regional_units.csv
CREATE TABLE regional_units (
    region VARCHAR PRIMARY KEY REFERENCES capri_rall (code),
    capri_ms VARCHAR NOT NULL REFERENCES capri_rall (code),
    country VARCHAR NOT NULL CHECK (length(country) = 2)
);
COMMENT ON TABLE regional_units IS 'CAPRI''s regional units of its supply models (EU27, Norway, UK, Turkey, Western Balkans; a run selects the countries outside the EU, run.supply_countries_outside_eu): unit, its member state, country';

-- file: capri_data/codes/units.csv
CREATE TABLE units (
    code VARCHAR PRIMARY KEY,
    description VARCHAR NOT NULL,
    capri VARCHAR NOT NULL CHECK (capri IN ('yes', 'no'))   -- no: the model's own unit (model_units.csv)
);
COMMENT ON TABLE units IS 'the unit catalogue: CAPRI''s set capri_u (gams/CAPRIunits.gms) and the model''s own units (tools/build/build_unit_catalogue.py)';

-- The unit of each value, per table and item (a wide table's value column holds a different unit per column: t/ha for
-- a crop, t per head for milk). Filled by the declaration of each table (INSERT below its CREATE TABLE).
--   status  capri    the unit is stated by CAPRI (CAPRIunits.gms, CAPRIunits.gdx or CAPRI's documentation)
--           builder  stated by the table's builder from CAPRI's item it transforms; not found stated by CAPRI
--           open     not established (unit empty): the value is used as it is, its unit is to be checked
CREATE TABLE value_units (
    tbl VARCHAR NOT NULL,
    item VARCHAR NOT NULL,
    unit VARCHAR,
    status VARCHAR NOT NULL CHECK (status IN ('capri', 'builder', 'open')),
    basis VARCHAR NOT NULL,
    PRIMARY KEY (tbl, item),
    CHECK ((unit IS NULL) = (status = 'open'))
);

-- rule: every CAPRI code of a model activity is a CAPRI production activity
SELECT a.code, c.capri_code
FROM (SELECT code, unnest(string_split(capri_codes, ';')) AS capri_code FROM model_activities) c
JOIN model_activities a USING (code)
WHERE c.capri_code NOT IN (SELECT code FROM capri_pact);

-- rule: no CAPRI activity is summed into two model activities
SELECT capri_code, list(code) AS model_codes
FROM (SELECT code, unnest(string_split(capri_codes, ';')) AS capri_code FROM model_activities)
GROUP BY capri_code HAVING count(*) > 1;

-- rule: every CAPRI supply-model code of a model activity is a CAPRI production activity
SELECT code, capri_code
FROM (SELECT code, unnest(string_split(capmod_codes, ';')) AS capri_code FROM model_activities)
WHERE capri_code NOT IN (SELECT code FROM capri_pact);

-- rule: no CAPRI supply-model activity is summed into two model activities
SELECT capri_code, list(code) AS model_codes
FROM (SELECT code, unnest(string_split(capmod_codes, ';')) AS capri_code FROM model_activities)
GROUP BY capri_code HAVING count(*) > 1;

-- file: capri_data/codes/capri/RM.csv
CREATE TABLE capri_rm (code VARCHAR PRIMARY KEY REFERENCES capri_rall (code), text VARCHAR);
COMMENT ON TABLE capri_rm IS 'CAPRI RM: the market regions of the global market model, in CAPRI''s set order (sets.gms; the market''s move onto CAPRI''s regions, MARKET_REGIONS_INVENTORY.md stage 1)';

-- file: capri_data/codes/capri/RMTP.csv
CREATE TABLE capri_rmtp (code VARCHAR PRIMARY KEY REFERENCES capri_rall (code), text VARCHAR);
COMMENT ON TABLE capri_rmtp IS 'CAPRI RMTP: the trade-policy blocks of the market model (tariffs and TRQs), in CAPRI''s set order (sets.gms)';

-- file: capri_data/codes/capri/RM_TO_RMTP.csv
CREATE TABLE capri_rm_to_rmtp (
    rm VARCHAR PRIMARY KEY REFERENCES capri_rm (code),
    rmtp VARCHAR NOT NULL REFERENCES capri_rmtp (code)
);
COMMENT ON TABLE capri_rm_to_rmtp IS 'CAPRI RM_TO_RMTP: the trade-policy block of each market region (sets.gms)';

-- file: capri_data/codes/capri/RMEU_to_RM.csv
CREATE TABLE capri_rmeu_to_rm (rmeu VARCHAR PRIMARY KEY, rm VARCHAR NOT NULL REFERENCES capri_rm (code));
COMMENT ON TABLE capri_rmeu_to_rm IS 'CAPRI RMEU_to_RM: the EU''s market blocks and their market regions (sets.gms)';

-- file: capri_data/codes/capri/PERM_NGRP.csv
CREATE TABLE capri_perm_ngrp (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_perm_ngrp IS 'CAPRI PERM_NGRP: the permanent crop groups of the fertiliser distribution (supply/define_ngrp_sets.gms)';

-- file: capri_data/codes/capri/CFACTOR_ARAB.csv
CREATE TABLE capri_cfactor_arab (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_cfactor_arab IS 'CAPRI CFACTOR_ARAB(COLS): "Arable crops for C factor Calculation" (capdis/spat_soillos_sets.gms l. 32), the crops envind/tillage.gms takes as the tillage crops (TILLSET, l. 324-327), as sim_ini_21730 instantiated the set';

-- file: capri_data/codes/capri/CACT_TO_NGRP.csv
CREATE TABLE capri_cact_to_ngrp (cact VARCHAR PRIMARY KEY, ngrp VARCHAR NOT NULL);
COMMENT ON TABLE capri_cact_to_ngrp IS 'CAPRI CACT_TO_NGRP: the nutrient group of each crop activity (supply/define_ngrp_sets.gms)';

-- file: capri_data/codes/capri/FEED_TRD.csv
CREATE TABLE capri_feed_trd (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_feed_trd IS 'CAPRI FEED_TRD: the traded feed bulks, in CAPRI''s set order (global/fromimpact/sets.gms)';

-- file: capri_data/codes/capri/FEED.csv
CREATE TABLE capri_feed (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_feed IS 'CAPRI FEED: the feeds (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/FODDI.csv
CREATE TABLE capri_foddi (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_foddi IS 'CAPRI FODDI: the fodder feeds, straw included (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/FODDIS.csv
CREATE TABLE capri_foddis (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_foddis IS 'CAPRI FODDIS: the fodder feeds without straw (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/FeedAggr.csv
CREATE TABLE capri_feedaggr (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_feedaggr IS 'CAPRI FeedAggr: the feed aggregates FeedRough, FeedCons, FeedOth, FeedTotal (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/MNRUMI.csv
CREATE TABLE capri_mnrumi (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_mnrumi IS 'CAPRI MNRUMI: the non-ruminants of the feed calibration (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/REQC.csv
CREATE TABLE capri_reqc (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_reqc IS 'CAPRI REQC: the requirements of the feed calibration''s deliveries ratio (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/REQSC.csv
CREATE TABLE capri_reqsc (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_reqsc IS 'CAPRI REQSC: the requirements with a nutrient content per feed (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/REQMSE.csv
CREATE TABLE capri_reqmse (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_reqmse IS 'CAPRI REQMSE: the equality requirements, energy and protein (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/REQMSN.csv
CREATE TABLE capri_reqmsn (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_reqmsn IS 'CAPRI REQMSN: the inequality requirements (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/REQSR.csv
CREATE TABLE capri_reqsr (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_reqsr IS 'CAPRI REQSR: the requirements of the requirement functions, the feeds'' rows included (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/REQSR_M.csv
CREATE TABLE capri_reqsr_m (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_reqsr_m IS 'CAPRI REQSR_M: the requirements aggregated by supply/aggreg.gms (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/REQ_FEED.csv
CREATE TABLE capri_req_feed (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_req_feed IS 'CAPRI REQ_FEED: the feeds'' rows of p_animReq (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/S_TACT.csv
CREATE TABLE capri_s_tact (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_s_tact IS 'CAPRI S_TACT: the single, standard technology T (capmod.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/A.csv
CREATE TABLE capri_a (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_a IS 'CAPRI A: the technologies: the mean T and the high- and low-yield variants T1, T2 (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/ACATTLE.csv
CREATE TABLE capri_acattle (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_acattle IS 'CAPRI ACATTLE: the adult cattle activities (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/BULF.csv
CREATE TABLE capri_bulf (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_bulf IS 'CAPRI BULF: the fattened bulls (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/CALF.csv
CREATE TABLE capri_calf (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_calf IS 'CAPRI CALF: the calves fattened (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/CALR.csv
CREATE TABLE capri_calr (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_calr IS 'CAPRI CALR: the calves raised (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/DCOW.csv
CREATE TABLE capri_dcow (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_dcow IS 'CAPRI DCOW: the dairy cows (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/HEIF.csv
CREATE TABLE capri_heif (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_heif IS 'CAPRI HEIF: the fattened heifers (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/NRUMI.csv
CREATE TABLE capri_nrumi (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_nrumi IS 'CAPRI NRUMI: the non-ruminants of the requirement functions (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/SUBENE.csv
CREATE TABLE capri_subene (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_subene IS 'CAPRI SUBENE: the energy requirement''s components (feed/feed_decl.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/REQSE.csv
CREATE TABLE capri_reqse (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_reqse IS 'CAPRI REQSE: the energy requirements (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/fibreRichFeed.csv
CREATE TABLE capri_fibrerichfeed (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_fibrerichfeed IS 'CAPRI fibreRichFeed: the fibre-rich feeds (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/FOUT.csv
CREATE TABLE capri_fout (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_fout IS 'CAPRI FOUT: the manure outputs (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/IO.csv
CREATE TABLE capri_io (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_io IS 'CAPRI IO: the inputs and outputs (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/FODDO.csv
CREATE TABLE capri_foddo (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_foddo IS 'CAPRI FODDO: the fodder outputs (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/CACT.csv
CREATE TABLE capri_cact (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_cact IS 'CAPRI CACT: the crop activities, the data base''s included (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/AACT.csv
CREATE TABLE capri_aact (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_aact IS 'CAPRI AACT: the animal activities, the data base''s included (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/RSEU.csv
CREATE TABLE capri_rseu (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_rseu IS 'CAPRI RSEU: the European regions of the regional hierarchy (sets.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/R_LEVL.csv
CREATE TABLE capri_r_levl (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_r_levl IS 'CAPRI R_LEVL: the regional levels of the baseline feed calibration (feed/fedtrm_cal_pw.gms), in the set''s order';

-- file: capri_data/codes/capri/RS.csv
CREATE TABLE capri_rs (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_rs IS 'CAPRI RS: the regional units with data of the run (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/RU.csv
CREATE TABLE capri_ru (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_ru IS 'CAPRI RU: the regional units with a supply model (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/MS.csv
CREATE TABLE capri_ms (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_ms IS 'CAPRI MS: the member states and the other national units (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/MSALL.csv
CREATE TABLE capri_msall (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_msall IS 'CAPRI MSALL: the member states and national units (MS) and the EU aggregates (EU013000 to EU27yr19), whose trends define FROM_CAPTRD (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/DACT.csv
CREATE TABLE capri_dact (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_dact IS 'CAPRI DACT: the data base activities that have variants (DCOW, BULF, HEIF, GRAS and the set-aside codes) (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/SplitActs.csv
CREATE TABLE capri_splitacts (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_splitacts IS 'CAPRI SplitActs: the variant activities of DACT (DCOL, DCOH, BULL, BULH, HEIL, HEIH, GRAE, GRAI) (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/FODDIO.csv
CREATE TABLE capri_foddio (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_foddio IS 'CAPRI FODDIO: the fodder crops, straw, the milk for feeding and their feeds (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/RESIMP.csv
CREATE TABLE capri_resimp (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_resimp IS 'CAPRI RESIMP: FPRI and FENI, whose feed use is deleted without the traded feeds'' base-year use (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/FIX_YAI.csv
CREATE TABLE capri_fix_yai (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_fix_yai IS 'CAPRI FIX_YAI: the activities with a fixed young-animal input (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/FIX_YAO.csv
CREATE TABLE capri_fix_yao (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_fix_yao IS 'CAPRI FIX_YAO: the activities with a fixed young-animal output (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/IYANI.csv
CREATE TABLE capri_iyani (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_iyani IS 'CAPRI IYANI: the young animals as inputs (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/OYANI.csv
CREATE TABLE capri_oyani (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_oyani IS 'CAPRI OYANI: the young animals as outputs (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/OIYANI.csv
CREATE TABLE capri_oiyani (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_oiyani IS 'CAPRI OIYANI: the young animals as outputs and inputs (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/IOP.csv
CREATE TABLE capri_iop (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_iop IS 'CAPRI IOP: the inputs and outputs of the production activities (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/O.csv
CREATE TABLE capri_o (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_o IS 'CAPRI O: the outputs (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/ColsRead.csv
CREATE TABLE capri_colsread (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_colsread IS 'CAPRI ColsRead: the columns of DATA read in capmod (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/RowsRead.csv
CREATE TABLE capri_rowsread (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_rowsread IS 'CAPRI RowsRead: the rows of DATA read in capmod (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/losfItem.csv
CREATE TABLE capri_losfitem (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_losfitem IS 'CAPRI losfItem: the items whose losses are put at the member state''s share of gross production (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/OSECO.csv
CREATE TABLE capri_oseco (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_oseco IS 'CAPRI OSECO: the outputs and secondary products whose feed contents are deleted (but CRPR and DRMA) (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/RSET.csv
CREATE TABLE capri_rset (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_rset IS 'CAPRI RSET: the set-aside activities whose levels are taken from the trends (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/GASAGG.csv
CREATE TABLE capri_gasagg (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_gasagg IS 'CAPRI GASAGG: the aggregate greenhouse gases (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/GAS_EMIS.csv
CREATE TABLE capri_gas_emis (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_gas_emis IS 'CAPRI GAS_EMIS: the emission rows taken from the trends (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/GHGSDEL_ROWS.csv
CREATE TABLE capri_ghgsdel_rows (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_ghgsdel_rows IS 'CAPRI GHGSDEL_ROWS: the greenhouse gas rows taken from the trends (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/MAPP.csv
CREATE TABLE capri_mapp (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_mapp IS 'CAPRI MAPP: the unit values deleted below the member states (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/SCEN.csv
CREATE TABLE capri_scen (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_scen IS 'CAPRI SCEN: the positions Y and BAS (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/ILAB.csv
CREATE TABLE capri_ilab (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_ilab IS 'CAPRI ILAB: the labour inputs (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/setfPact.csv
CREATE TABLE capri_setfpact (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_setfpact IS 'CAPRI setfPact: the set-aside and fallow activities (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/arbAct.csv
CREATE TABLE capri_arbact (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_arbact IS 'CAPRI arbAct: the arable activities (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/FNUT.csv
CREATE TABLE capri_fnut (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_fnut IS 'CAPRI FNUT: the mineral fertilisers'' nutrients NITF, PHOF, POTF (sets.gms, capmod/load_base_data_and_trends.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/PACT_TO_I.csv
CREATE TABLE capri_pact_to_i (pact VARCHAR NOT NULL, i VARCHAR NOT NULL, PRIMARY KEY (pact, i));
COMMENT ON TABLE capri_pact_to_i IS 'CAPRI PACT_TO_I: the inputs of each production activity (sets.gms)';

-- file: capri_data/codes/capri/RMS.csv
CREATE TABLE capri_rms (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_rms IS 'CAPRI RMS: the member states and other countries with a market balance in DATA (sets.gms, capmod/load_base_data_and_trends.gms l. 711-795, biofuel/resids.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/SECO_BIOF.csv
CREATE TABLE capri_seco_biof (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_seco_biof IS 'CAPRI SECO_BIOF: the biofuels BIOE and BIOD (Seco_BioF) (sets.gms, capmod/load_base_data_and_trends.gms l. 711-795, biofuel/resids.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/XXBiof.csv
CREATE TABLE capri_xxbiof (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_xxbiof IS 'CAPRI XXBiof: the biofuels BIOE and BIOD of the second generation''s sources (XXBIOF) (sets.gms, capmod/load_base_data_and_trends.gms l. 711-795, biofuel/resids.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/CAK.csv
CREATE TABLE capri_cak (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_cak IS 'CAPRI CAK: the oilseed cakes made from SED (sets.gms, capmod/load_base_data_and_trends.gms l. 711-795, biofuel/resids.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/SED.csv
CREATE TABLE capri_sed (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_sed IS 'CAPRI SED: the oilseeds crushed into the cakes CAK (sets.gms, capmod/load_base_data_and_trends.gms l. 711-795, biofuel/resids.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/MLK.csv
CREATE TABLE capri_mlk (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_mlk IS 'CAPRI MLK: the raw milk and the dairy products (sets.gms, capmod/load_base_data_and_trends.gms l. 711-795, biofuel/resids.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/FATSPROT.csv
CREATE TABLE capri_fatsprot (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_fatsprot IS 'CAPRI FATSPROT: the milk''s fat and protein, FATS and PROT (sets.gms, capmod/load_base_data_and_trends.gms l. 711-795, biofuel/resids.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/OAGGR.csv
CREATE TABLE capri_oaggr (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_oaggr IS 'CAPRI OAGGR: the aggregate output columns deleted from the member states at Y (sets.gms, capmod/create_sim_ini_gdx.gms l. 311-369), in CAPRI''s set order';

-- file: capri_data/codes/capri/MRKBAL.csv
CREATE TABLE capri_mrkbal (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_mrkbal IS 'CAPRI MRKBAL: the market balance positions deleted from the member states at Y (but FEDM) (sets.gms, capmod/create_sim_ini_gdx.gms l. 311-369), in CAPRI''s set order';

-- file: capri_data/codes/capri/NONEND.csv
CREATE TABLE capri_nonend (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_nonend IS 'CAPRI NONEND: the products without a market, whose balance positions are kept (sets.gms, capmod/create_sim_ini_gdx.gms l. 311-369), in CAPRI''s set order';

-- file: capri_data/codes/capri/FERT_DIST.csv
CREATE TABLE capri_fert_dist (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_fert_dist IS 'CAPRI FERT_DIST: the fertiliser distribution rows (N, P, K from residues, crops, manure and minerals) (sets.gms, capmod/create_sim_ini_gdx.gms l. 311-369), in CAPRI''s set order';

-- file: capri_data/codes/capri/FNUT_COLS.csv
CREATE TABLE capri_fnut_cols (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_fnut_cols IS 'CAPRI FNUT_COLS: the mineral fertilisers'' columns NITF, PHOF, POTF (sets.gms, capmod/create_sim_ini_gdx.gms l. 311-369), in CAPRI''s set order';

-- file: capri_data/codes/capri/I.csv
CREATE TABLE capri_i (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_i IS 'CAPRI I: the inputs (sets.gms, capmod/create_sim_ini_gdx.gms l. 311-369), in CAPRI''s set order';

-- file: capri_data/codes/capri/GRSACT.csv
CREATE TABLE capri_grsact (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_grsact IS 'CAPRI GRSACT: the grassland activities of the requirement functions'' stocking rate (sets.gms, feed/req_or_man_fnc.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/RUMI.csv
CREATE TABLE capri_rumi (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_rumi IS 'CAPRI RUMI: the ruminants (sets.gms, feed/req_or_man_fnc.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/TACT.csv
CREATE TABLE capri_tact (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_tact IS 'CAPRI TACT: the activities with several technologies (sets.gms; capreg/aggreg_data.gms through supply/aggreg.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/T_TACT.csv
CREATE TABLE capri_t_tact (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_t_tact IS 'CAPRI T_TACT: the technologies of the activities with several technologies, T1 and T2 (sets.gms; supply/aggreg.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/IOT.csv
CREATE TABLE capri_iot (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_iot IS 'CAPRI IOT: the input and output rows with technology factors (sets.gms; supply/aggreg.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/FRMBAL.csv
CREATE TABLE capri_frmbal (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_frmbal IS 'CAPRI FRMBAL: the farm balance''s positions GROF, SEDF, LOSF, INTF, NETF (sets.gms; capreg/aggreg_data.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/MRUMI.csv
CREATE TABLE capri_mrumi (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_mrumi IS 'CAPRI MRUMI: the ruminant activities of the model (sets.gms l. 3100-3101; fert/calc_nexport.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/NGRP.csv
CREATE TABLE capri_ngrp (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_ngrp IS 'CAPRI NGRP: the crop groups of the fertiliser distribution (supply/define_ngrp_sets.gms; fert/fert_mod.gms, fert/ferttrm_cor_tj.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/noPermCact.csv
CREATE TABLE capri_nopermcact (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_nopermcact IS 'CAPRI noPermCact: the crops whose residues go to the arable pool (sets.gms; supply/supply_model.gms fertDistCres_), in CAPRI''s set order';

-- file: capri_data/codes/capri/potPho.csv
CREATE TABLE capri_potpho (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_potpho IS 'CAPRI potPho: phosphate and potash, PHOF and POTF (fert/fert_mod.gms potphoShDev_), in CAPRI''s set order';

-- file: capri_data/codes/capri/landTypesNoSlak.csv
CREATE TABLE capri_landtypesnoslak (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_landtypesnoslak IS 'CAPRI landTypesNoSlak: the agricultural land types without a slack, ARAC, FRUN, GRAS (sets.gms; fert/ferttrm_cor_tj.gms start values), in CAPRI''s set order';

-- file: capri_data/codes/capri/FNUT_TO_R.csv
CREATE TABLE capri_fnut_to_r (fnut VARCHAR NOT NULL, row VARCHAR PRIMARY KEY);
COMMENT ON TABLE capri_fnut_to_r IS 'CAPRI FNUT_TO_R(FNUT,ROWS): the report rows of each nutrient in the fertiliser rates per crop (sets.gms l. 5467-5470; fert/calc_dist_per_crop.gms)';

-- file: capri_data/codes/capri/DIST_TO_P.csv
CREATE TABLE capri_dist_to_p (fert_dist VARCHAR PRIMARY KEY, distpos VARCHAR NOT NULL);
COMMENT ON TABLE capri_dist_to_p IS 'CAPRI DIST_TO_P(FERT_DIST,*): the fertiliser distribution''s position behind each rate row (sets.gms l. 5490-5494; fert/calc_dist_per_crop.gms)';

-- file: capri_data/codes/capri/DISTPOS.csv
CREATE TABLE capri_distpos (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_distpos IS 'CAPRI DISTPOS: the positions of the fertiliser distribution''s flows, excretions, mineral fertiliser, crop residues, retention (sets.gms; fert/fert_mod.gms v_fertDist), in CAPRI''s set order';

-- file: capri_data/codes/capri/VEGPERM.csv
CREATE TABLE capri_vegperm (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_vegperm IS 'CAPRI VEGPERM: vegetables and permanent crops (sets.gms; fert/fertpar.gms p_minShareMinFert), in CAPRI''s set order';

-- file: capri_data/codes/capri/FOUT_T_N.csv
CREATE TABLE capri_fout_t_n (fout VARCHAR, fnut VARCHAR, PRIMARY KEY (fout, fnut));
COMMENT ON TABLE capri_fout_t_n IS 'CAPRI FOUT_T_N: the manure output of each nutrient, MANN NITF, MANP PHOF, MANK POTF (sets.gms; supply/supply_model.gms ManureNPK_)';

-- file: capri_data/codes/capri/CLIMALL.csv
CREATE TABLE capri_climall (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_climall IS 'CAPRI CLIMALL: the climate zones and temperature cells of the manure methane (envind/def_gascoeff.gms l. 115), in CAPRI''s set order';

-- file: capri_data/codes/capri/CLIM.csv
CREATE TABLE capri_clim (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_clim IS 'CAPRI CLIM: the climate zones cool, temperate, warm (envind/def_gascoeff.gms l. 116), in CAPRI''s set order';

-- file: capri_data/codes/capri/CLIMCELS.csv
CREATE TABLE capri_climcels (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_climcels IS 'CAPRI CLIMCELS: the temperature cells 10-28 (envind/def_gascoeff.gms l. 117), in CAPRI''s set order';

-- file: capri_data/codes/capri/CLIMCOOL.csv
CREATE TABLE capri_climcool (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_climcool IS 'CAPRI CLIMCOOL: the cool temperature cells 10-14 (envind/def_gascoeff.gms l. 118), in CAPRI''s set order';

-- file: capri_data/codes/capri/CLIMTEMP.csv
CREATE TABLE capri_climtemp (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_climtemp IS 'CAPRI CLIMTEMP: the temperate cells 15-25 (envind/def_gascoeff.gms l. 119), in CAPRI''s set order';

-- file: capri_data/codes/capri/CLIMWARM.csv
CREATE TABLE capri_climwarm (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_climwarm IS 'CAPRI CLIMWARM: the warm cells 26-28 (envind/def_gascoeff.gms l. 120), in CAPRI''s set order';

-- file: capri_data/codes/capri/EUGR.csv
CREATE TABLE capri_eugr (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_eugr IS 'CAPRI EUGR: the EU groups of the tier 1 manure factors, west and east (envind/def_gascoeff.gms l. 122), in CAPRI''s set order';

-- file: capri_data/codes/capri/ManSys.csv
CREATE TABLE capri_mansys (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_mansys IS 'CAPRI ManSys: the manure management systems (envind/def_gascoeff.gms l. 203), in CAPRI''s set order';

-- file: capri_data/codes/capri/CATACT.csv
CREATE TABLE capri_catact (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_catact IS 'CAPRI CATACT: the cattle activities of the supply model and the GHG accounts (sets.gms l. 3103), in CAPRI''s set order';

-- file: capri_data/codes/capri/MACT.csv
CREATE TABLE capri_mact (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_mact IS 'CAPRI MACT: the high and low yield animal activities (sets.gms l. 2308), in CAPRI''s set order';

-- file: capri_data/codes/capri/MDACT.csv
CREATE TABLE capri_mdact (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_mdact IS 'CAPRI MDACT: the animal activities of the data with MITERRA shares (sets.gms, envind/ammo.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/ManuType.csv
CREATE TABLE capri_manutype (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_manutype IS 'CAPRI ManuType: MITERRA''s manure types liquid and solid (envind/sets_ammo.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/POULTRY.csv
CREATE TABLE capri_poultry (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_poultry IS 'CAPRI POULTRY: the poultry activities (sets.gms, envind/ammo.gms l. 613), in CAPRI''s set order';

-- file: capri_data/codes/capri/ani_Liq.csv
CREATE TABLE capri_ani_liq (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_ani_liq IS 'CAPRI ani_Liq: MITERRA''s animal types with liquid manure (envind/Miterra/sets_miterra.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/atGrazingExtra.csv
CREATE TABLE capri_atgrazingextra (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_atgrazingextra IS 'CAPRI atGrazingExtra: MITERRA''s animal types that graze (envind/Miterra/sets_miterra.gms l. 475-485), in CAPRI''s set order';

-- file: capri_data/codes/capri/EUGR_TO_MS.csv
CREATE TABLE capri_eugr_to_ms (eugr VARCHAR NOT NULL, region VARCHAR NOT NULL, PRIMARY KEY (eugr, region));
COMMENT ON TABLE capri_eugr_to_ms IS 'CAPRI EUGR_TO_MS: each EU group of the tier 1 manure factors and its member states and their regions (envind/def_gascoeff.gms l. 124-188)';

-- file: capri_data/codes/capri/pact_to_atModel.csv
CREATE TABLE capri_pact_to_atmodel (pact VARCHAR NOT NULL, atmodel VARCHAR NOT NULL, PRIMARY KEY (pact, atmodel));
COMMENT ON TABLE capri_pact_to_atmodel IS 'CAPRI pact_to_atModel: each animal activity and its MITERRA animal types (envind/ammo.gms l. 197-198)';

-- file: capri_data/codes/capri/atModel_to_PACT.csv
CREATE TABLE capri_atmodel_to_pact (atmodel VARCHAR NOT NULL, pact VARCHAR NOT NULL, PRIMARY KEY (atmodel, pact));
COMMENT ON TABLE capri_atmodel_to_pact IS 'CAPRI atModel_to_PACT: each MITERRA animal type and its animal activities (envind/Miterra/sets_miterra.gms)';

-- file: capri_data/codes/capri/manuType_to_atModel.csv
CREATE TABLE capri_manutype_to_atmodel (manutype VARCHAR NOT NULL, atmodel VARCHAR NOT NULL, PRIMARY KEY (manutype, atmodel));
COMMENT ON TABLE capri_manutype_to_atmodel IS 'CAPRI manuType_to_atModel: each MITERRA manure type and its animal types (envind/ammo.gms l. 202-203)';

-- file: capri_data/codes/capri/ms_to_country.csv
CREATE TABLE capri_ms_to_country (ms VARCHAR NOT NULL, country VARCHAR NOT NULL, PRIMARY KEY (ms, country));
COMMENT ON TABLE capri_ms_to_country IS 'CAPRI ms_to_country: each member state and its MITERRA country (envind/sets_ammo.gms)';

-- file: capri_data/codes/capri/reg.csv
CREATE TABLE capri_reg (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_reg IS 'CAPRI reg: MITERRA''s regions, NUTS 2 codes and the country codes it adds (envind/Miterra/sets_miterra.gms l. 86-350), in CAPRI''s set order';

-- file: capri_data/codes/capri/allmat.csv
CREATE TABLE capri_allmat (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_allmat IS 'CAPRI allmat: the forms of N and CH4 of the loss factors (envind/sets_ammo.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/emmat.csv
CREATE TABLE capri_emmat (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_emmat IS 'CAPRI emmat: the forms emitted from manure (envind/Miterra/sets_miterra.gms l. 433-439), in CAPRI''s set order';

-- file: capri_data/codes/capri/emmat_N.csv
CREATE TABLE capri_emmat_n (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_emmat_n IS 'CAPRI emmat_N: the gaseous N forms NH3, NOX and N2O (envind/sets_ammo.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/emmatNall.csv
CREATE TABLE capri_emmatnall (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_emmatnall IS 'CAPRI emmatNall: the gaseous N forms with N2 (envind/Miterra/sets_miterra.gms l. 441-446), in CAPRI''s set order';

-- file: capri_data/codes/capri/emmatNH3NOx.csv
CREATE TABLE capri_emmatnh3nox (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_emmatnh3nox IS 'CAPRI emmatNH3NOx: NH3 and NOX (envind/Miterra/sets_miterra.gms l. 451-454), in CAPRI''s set order';

-- file: capri_data/codes/capri/emmatN2O.csv
CREATE TABLE capri_emmatn2o (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_emmatn2o IS 'CAPRI emmatN2O: N2O (envind/Miterra/sets_miterra.gms l. 456-458), in CAPRI''s set order';

-- file: capri_data/codes/capri/emmatN2.csv
CREATE TABLE capri_emmatn2 (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_emmatn2 IS 'CAPRI emmatN2: N2 (envind/Miterra/sets_miterra.gms l. 447-449), in CAPRI''s set order';

-- file: capri_data/codes/capri/EMTYPE.csv
CREATE TABLE capri_emtype (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_emtype IS 'CAPRI EMTYPE: the origins of the N losses: grazing, housing, storage, application, runoff and their totals (envind/sets_ammo.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/EMIMAN.csv
CREATE TABLE capri_emiman (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_emiman IS 'CAPRI EMIMAN: the manure stages summed in the gaseous total: housing, grazing, storage, application (envind/ammo.gms l. 1273), in CAPRI''s set order';

-- file: capri_data/codes/capri/NemiFact.csv
CREATE TABLE capri_nemifact (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_nemifact IS 'CAPRI NemiFact: the factors of p_Nemidat and p_nitrBalance (envind/sets_ammo.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/LFset.csv
CREATE TABLE capri_lfset (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_lfset IS 'CAPRI LFset: MITERRA''s leaching and runoff items (envind/Miterra/sets_miterra.gms l. 549-555), in CAPRI''s set order';

-- file: capri_data/codes/capri/ft.csv
CREATE TABLE capri_ft (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_ft IS 'CAPRI ft: MITERRA''s mineral N fertiliser types, urea and other (envind/Miterra/sets_miterra.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/ScenAppl.csv
CREATE TABLE capri_scenappl (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_scenappl IS 'CAPRI ScenAppl: the low emission application measures LNA_high and LNA_low (envind/Miterra/sets_miterra.gms l. 544-547), in CAPRI''s set order';

-- file: capri_data/codes/capri/ht.csv
CREATE TABLE capri_ht (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_ht IS 'CAPRI ht: MITERRA''s housing types (envind/Miterra/sets_miterra.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/stt.csv
CREATE TABLE capri_stt (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_stt IS 'CAPRI stt: MITERRA''s storage cover types (envind/Miterra/sets_miterra.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/ta.csv
CREATE TABLE capri_ta (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_ta IS 'CAPRI ta: MITERRA''s manure application techniques (envind/Miterra/sets_miterra.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/ManType.csv
CREATE TABLE capri_mantype (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_mantype IS 'CAPRI ManType: MITERRA''s manure types, liquid and solid (envind/Miterra/sets_miterra.gms), in CAPRI''s set order';

-- file: capri_data/codes/capri/rs_to_reg.csv
CREATE TABLE capri_rs_to_reg (rs VARCHAR NOT NULL, reg VARCHAR NOT NULL, PRIMARY KEY (rs, reg));
COMMENT ON TABLE capri_rs_to_reg IS 'CAPRI rs_to_reg: each CAPRI NUTS 2 unit and its MITERRA region(s) (envind/Miterra/sets_miterra.gms l. 387-395, envind/ammo.gms l. 1269)';

-- file: capri_data/codes/capri/RU_MS.csv
CREATE TABLE capri_ru_ms (ru VARCHAR NOT NULL, ms VARCHAR NOT NULL, PRIMARY KEY (ru, ms));
COMMENT ON TABLE capri_ru_ms IS 'CAPRI RU_MS: each regional unit and its member state (sets.gms)';

-- file: capri_data/codes/capri/atModelMantype.csv
CREATE TABLE capri_atmodelmantype (atmodel VARCHAR NOT NULL, mantype VARCHAR NOT NULL, PRIMARY KEY (atmodel, mantype));
COMMENT ON TABLE capri_atmodelmantype IS 'CAPRI atModelMantype: each MITERRA animal type and its manure type (envind/Miterra/sets_miterra.gms l. 594-606)';

-- file: capri_data/codes/capri/STOCK_TO_FUEL.csv
CREATE TABLE capri_stock_to_fuel (xx VARCHAR NOT NULL, seco_biof VARCHAR NOT NULL, PRIMARY KEY (xx, seco_biof));
COMMENT ON TABLE capri_stock_to_fuel IS 'CAPRI STOCK_TO_FUEL: each biofuel feedstock and its biofuel (sets.gms, capmod/load_base_data_and_trends.gms l. 711-795, biofuel/resids.gms)';

-- file: capri_data/codes/capri/STOCK_TO_BY.csv
CREATE TABLE capri_stock_to_by (xx VARCHAR NOT NULL, byprod VARCHAR NOT NULL, PRIMARY KEY (xx, byprod));
COMMENT ON TABLE capri_stock_to_by IS 'CAPRI STOCK_TO_BY: each biofuel feedstock and its by-product (DDGS, cakes) (sets.gms, capmod/load_base_data_and_trends.gms l. 711-795, biofuel/resids.gms)';

-- file: capri_data/codes/capri/SED_TO_CAK.csv
CREATE TABLE capri_sed_to_cak (sed VARCHAR NOT NULL, cak VARCHAR NOT NULL, PRIMARY KEY (sed, cak));
COMMENT ON TABLE capri_sed_to_cak IS 'CAPRI SED_TO_CAK: each oilseed and its cake (sets.gms, capmod/load_base_data_and_trends.gms l. 711-795, biofuel/resids.gms)';

-- file: capri_data/codes/capri/PACT_TO_Y.csv
CREATE TABLE capri_pact_to_y (pact VARCHAR NOT NULL, o VARCHAR NOT NULL, PRIMARY KEY (pact, o));
COMMENT ON TABLE capri_pact_to_y IS 'CAPRI PACT_TO_Y: each production activity and its main output (sets.gms, capmod/load_base_data_and_trends.gms l. 711-795, biofuel/resids.gms)';

-- file: capri_data/codes/capri/PACT_TO_XX.csv
CREATE TABLE capri_pact_to_xx (pact VARCHAR NOT NULL, xx VARCHAR NOT NULL, PRIMARY KEY (pact, xx));
COMMENT ON TABLE capri_pact_to_xx IS 'CAPRI PACT_TO_XX: each production activity and its market product for the welfare report, INPE where none (reports/rep_sets.gms l. 105-122), as CAPRI''s run built it';

-- file: capri_data/codes/capri/END.csv
CREATE TABLE capri_end (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_end IS 'CAPRI END: the final products, whose seed and losses on farm the simulation report sets in proportion to production (reports/sol_simy.gms l. 1889-1898), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/IOE.csv
CREATE TABLE capri_ioe (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_ioe IS 'CAPRI IOE: the inputs and outputs of the economic accounts (sets.gms), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/MARR.csv
CREATE TABLE capri_marr (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_marr IS 'CAPRI MARR: the market model''s products with a farm-gate price (arm/arm_sets.gms; the basic-price unit values, reports/sol_market.gms l. 1325-1337), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/O_TO_YANI.csv
CREATE TABLE capri_o_to_yani (oyani VARCHAR NOT NULL, iyani VARCHAR NOT NULL, PRIMARY KEY (oyani, iyani));
COMMENT ON TABLE capri_o_to_yani IS 'CAPRI O_TO_YANI: each young animal produced (OYANI) and bought (IYANI) (sets.gms; reports/sol_simy.gms l. 793-795), as CAPRI''s run built it';

-- file: capri_data/codes/capri/OAGG.csv
CREATE TABLE capri_oagg (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_oagg IS 'CAPRI OAGG: the product aggregates of the reports (reports/aggreg_sets.gms l. 150ff), as CAPRI''s run built them, in CAPRI''s set order';

-- file: capri_data/codes/capri/EAAGA.csv
CREATE TABLE capri_eaaga (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_eaaga IS 'CAPRI EAAGA: the aggregates of the economic accounts (reports/aggreg_sets.gms l. 207), as CAPRI''s run built them, in CAPRI''s set order';

-- file: capri_data/codes/capri/REGAGG.csv
CREATE TABLE capri_regagg (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_regagg IS 'CAPRI REGAGG: the regional aggregates of the simulation report (reports/sol_simy.gms l. 2317-2403), as CAPRI''s run built them, in CAPRI''s set order';

-- file: capri_data/codes/capri/R_T_OAGG.csv
CREATE TABLE capri_r_t_oagg (oagg VARCHAR NOT NULL, "rows" VARCHAR NOT NULL, PRIMARY KEY (oagg, "rows"));
COMMENT ON TABLE capri_r_t_oagg IS 'CAPRI R_T_OAGG: each aggregate and its rows (reports/aggreg_sets.gms l. 211-273), as CAPRI''s run built it';

-- file: capri_data/codes/capri/RMS_TO_RM.csv
CREATE TABLE capri_rms_to_rm (rms VARCHAR NOT NULL, rm VARCHAR NOT NULL, PRIMARY KEY (rms, rm));
COMMENT ON TABLE capri_rms_to_rm IS 'CAPRI RMS_TO_RM: each market model country and its market region (arm/arm_sets.gms; reports/welfare.gms l. 864-868), as CAPRI''s run built it';

-- file: capri_data/codes/capri/RW_TO_RM.csv
CREATE TABLE capri_rw_to_rm (rw VARCHAR NOT NULL, rm VARCHAR NOT NULL, PRIMARY KEY (rw, rm));
COMMENT ON TABLE capri_rw_to_rm IS 'CAPRI RW_TO_RM: each world region and its market regions (arm/arm_sets.gms; reports/welfare.gms l. 899-909), as CAPRI''s run built it';

-- file: capri_data/codes/capri/CAP_TO_TRD.csv
CREATE TABLE capri_cap_to_trd ("rows" VARCHAR NOT NULL, xx VARCHAR NOT NULL, PRIMARY KEY ("rows", xx));
COMMENT ON TABLE capri_cap_to_trd IS 'CAPRI CAP_TO_TRD: the data base''s outputs and the market model''s products (arm/arm_sets.gms l. 683ff), as CAPRI''s run built it';

-- file: capri_data/codes/capri/Feed_FeedAggr.csv
CREATE TABLE capri_feed_feedaggr (feed VARCHAR NOT NULL, feedaggr VARCHAR NOT NULL, PRIMARY KEY (feed, feedaggr));
COMMENT ON TABLE capri_feed_feedaggr IS 'CAPRI Feed_FeedAggr: the feeds of each feed aggregate (sets.gms)';

-- file: capri_data/codes/capri/MAACT_TO_REQM.csv
CREATE TABLE capri_maact_to_reqm (maact VARCHAR NOT NULL, reqm VARCHAR NOT NULL, PRIMARY KEY (maact, reqm));
COMMENT ON TABLE capri_maact_to_reqm IS 'CAPRI MAACT_TO_REQM: the requirements of each animal activity (sets.gms)';

-- file: capri_data/codes/capri/PACT_TO_IO.csv
CREATE TABLE capri_pact_to_io (pact VARCHAR NOT NULL, io VARCHAR NOT NULL, PRIMARY KEY (pact, io));
COMMENT ON TABLE capri_pact_to_io IS 'CAPRI PACT_TO_IO: the inputs and outputs of each production activity (sets.gms)';

-- file: capri_data/codes/capri/PACT_TO_O.csv
CREATE TABLE capri_pact_to_o (pact VARCHAR NOT NULL, o VARCHAR NOT NULL, PRIMARY KEY (pact, o));
COMMENT ON TABLE capri_pact_to_o IS 'CAPRI PACT_TO_O: the outputs of each production activity (sets.gms)';

-- file: capri_data/codes/capri/MS_RU.csv
CREATE TABLE capri_ms_ru (
    ms VARCHAR NOT NULL REFERENCES capri_rall (code),
    ru VARCHAR NOT NULL REFERENCES capri_rall (code),
    PRIMARY KEY (ms, ru)
);
COMMENT ON TABLE capri_ms_ru IS 'CAPRI''s member states and their regional units (MAP_RR restricted to MS x RU)';

-- rule: an animal's price source is a market commodity of the model
SELECT code, price_source FROM model_activity_classes
WHERE price_source IS NOT NULL AND price_source NOT IN (SELECT code FROM model_commodities);

-- file: capri_data/codes/capri/COLS.csv
CREATE TABLE capri_cols (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_cols IS 'CAPRI COLS, the column items of its data and results arrays DATA and DATAOUT (sets.gms)';

-- file: capri_data/codes/capri/ROWS.csv
CREATE TABLE capri_rows (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_rows IS 'CAPRI ROWS, the row items of its data and results arrays DATA and DATAOUT (sets.gms)';

-- file: capri_data/codes/capri/luClass.csv
CREATE TABLE capri_luclass (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_luclass IS 'CAPRI luClass: the IPCC land use classes of the LULUCF accounts (envind/lulucf_carbon_decl.gms; FORE, ARTIF, CROP, WETLND, GRSLND, RESLND), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/luJRC.csv
CREATE TABLE capri_lujrc (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_lujrc IS 'CAPRI luJRC: JRC''s land use classes of the FAO and JRC carbon data (envind/lulucf_carbon_decl.gms), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/climzone.csv
CREATE TABLE capri_climzone (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_climzone IS 'CAPRI climzone: the IPCC climate zones of the LULUCF carbon data (envind/lulucf_carbon_decl.gms), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/LUCpos.csv
CREATE TABLE capri_lucpos (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_lucpos IS 'CAPRI LUCpos: the land transitions between the six classes, remaining classes included (sets.gms), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/LUC.csv
CREATE TABLE capri_luc (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_luc IS 'CAPRI LUC: the land transitions between two different classes (sets.gms), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/noLUC.csv
CREATE TABLE capri_noluc (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_noluc IS 'CAPRI noLUC: the classes remaining themselves (sets.gms), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/mainluc.csv
CREATE TABLE capri_mainluc (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_mainluc IS 'CAPRI mainluc: the transitions among forest, cropland and grassland (sets.gms; the soil carbon of the supply model''s GWPCO2SOI_), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/luClassMain.csv
CREATE TABLE capri_luclassmain (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_luclassmain IS 'CAPRI luClassMain: forest, cropland and grassland, the classes with soil carbon data (envind/lulucf_carbon_decl.gms), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/luClassAgr.csv
CREATE TABLE capri_luclassagr (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_luclassagr IS 'CAPRI luClassAgr: cropland and grassland, the classes whose biomass and soil carbon the supply model computes (supply/set_miti_bounds.gms l. 761-766), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/ghgburn.csv
CREATE TABLE capri_ghgburn (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_ghgburn IS 'CAPRI ghgburn: the burning gases of the transitions CO2BUR, CH4BUR, N2OBUR (envind/lulucf_carbon_decl.gms), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/crfCarbonBurn.csv
CREATE TABLE capri_crfcarbonburn (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_crfcarbonburn IS 'CAPRI crfCarbonBurn: the UNFCCC CRF burning coefficients per ha burnt (envind/crf_data_declaration.gms), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/soil_item.csv
CREATE TABLE capri_soil_item (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_soil_item IS 'CAPRI soil_item: the soil carbon items area, climSh, SOC (envind/lulucf_carbon_decl.gms), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/ghgBioHisBur.csv
CREATE TABLE capri_ghgbiohisbur (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_ghgbiohisbur IS 'CAPRI ghgBioHisBur: the items of p_BioHisBur and v_BioHisBur: the biomass CO2, the forest correction factors'' rows, the burning and the histosols'' gases (supply/def_supply_model_par.gms), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/map_ghgburn_crfCarbonBurn.csv
CREATE TABLE capri_map_ghgburn_crfcarbonburn (ghgburn VARCHAR NOT NULL, crfcarbonburn VARCHAR NOT NULL, PRIMARY KEY (ghgburn, crfcarbonburn));
COMMENT ON TABLE capri_map_ghgburn_crfcarbonburn IS 'CAPRI map_ghgburn_crfCarbonBurn: each burning gas and its CRF coefficient (envind/calc_lulucf_carbon.gms l. 571-574), as CAPRI''s run built it';

-- file: capri_data/codes/capri/luc_to_luClass.csv
CREATE TABLE capri_luc_to_luclass (lucpos VARCHAR NOT NULL, luclass VARCHAR NOT NULL, PRIMARY KEY (lucpos, luclass));
COMMENT ON TABLE capri_luc_to_luclass IS 'CAPRI luc_to_luClass: each transition and its final class (sets.gms; the supply model''s e_luClassFinal), as CAPRI''s run built it';

-- file: capri_data/codes/capri/luc_from_luClass.csv
CREATE TABLE capri_luc_from_luclass (lucpos VARCHAR NOT NULL, luclass VARCHAR NOT NULL, PRIMARY KEY (lucpos, luclass));
COMMENT ON TABLE capri_luc_from_luclass IS 'CAPRI luc_from_luClass: each transition and its initial class, and its initial class''s INI label (sets.gms; the supply model''s e_luClassInitial), as CAPRI''s run built it';

-- file: capri_data/codes/capri/CPFA1.csv
CREATE TABLE capri_cpfa1 (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_cpfa1 IS 'CAPRI CPFA1: the products'' composition items from the digestibility table (reports/def_cbalance.gms l. 98), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/CPFA2.csv
CREATE TABLE capri_cpfa2 (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_cpfa2 IS 'CAPRI CPFA2: the products'' composition items of def_cbalance.gms''s table (l. 101), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/CPFAdigset.csv
CREATE TABLE capri_cpfadigset (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_cpfadigset IS 'CAPRI CPFAdigset: the digestibility table''s items taken (l. 100), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/AmmAcids.csv
CREATE TABLE capri_ammacids (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_ammacids IS 'CAPRI AmmAcids: the amino acids of crude protein (def_cbalance.gms), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/FatAcids.csv
CREATE TABLE capri_fatacids (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_fatacids IS 'CAPRI FatAcids: the fatty acids of fat (def_cbalance.gms l. 60-66), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/MEATPR.csv
CREATE TABLE capri_meatpr (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_meatpr IS 'CAPRI MEATPR: the meat products (def_cbalance.gms l. 105-109), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/OANIPR.csv
CREATE TABLE capri_oanipr (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_oanipr IS 'CAPRI OANIPR: the other animal products (l. 111-115), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/IOYANI.csv
CREATE TABLE capri_ioyani (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_ioyani IS 'CAPRI IOYANI: the young animals as inputs and outputs (sets.gms), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/cbil.csv
CREATE TABLE capri_cbil (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_cbil IS 'CAPRI cbil: the carbon balance positions (def_cbalance.gms), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/MitiTechTill.csv
CREATE TABLE capri_mititechtill (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_mititechtill IS 'CAPRI MitiTechTill: the tillage options, conservation and no tillage (envind/tillage.gms), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/OILS.csv
CREATE TABLE capri_oils (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_oils IS 'CAPRI OILS: the oilseed activities (sets.gms; envind/cropresidues.gms l. 73), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/permanentCrops.csv
CREATE TABLE capri_permanentcrops (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_permanentcrops IS 'CAPRI permanentCrops: the permanent crops left out of the crop residues (sets.gms; envind/cropresidues.gms l. 91), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/Map_prd.csv
CREATE TABLE capri_map_prd (default_row VARCHAR NOT NULL, row VARCHAR NOT NULL, PRIMARY KEY (default_row, row));
COMMENT ON TABLE capri_map_prd IS 'CAPRI Map_prd: the products standing in for others without composition data (reports/def_cbalance.gms l. 71-96; calc_cbalance.gms l. 43-52), as CAPRI''s run built it';

-- file: capri_data/codes/capri/XXGRP.csv
CREATE TABLE capri_xxgrp (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_xxgrp IS 'CAPRI XXGRP: the market model''s pre-solve groups (arm/arm_sets.gms l. 515-530; arm/simu_prestep.gms), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/XXGRP_XX.csv
CREATE TABLE capri_xxgrp_xx (grp VARCHAR NOT NULL, xx VARCHAR NOT NULL, PRIMARY KEY (grp, xx));
COMMENT ON TABLE capri_xxgrp_xx IS 'CAPRI XXGRP_XX: the products of each pre-solve group, every single product its own, a seed with its oil and cake (arm/arm_sets.gms l. 533-563, 679-680), as CAPRI''s run built it';

-- file: capri_data/codes/capri/OIL.csv
CREATE TABLE capri_oil (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_oil IS 'CAPRI OIL: the oils derived from oilseeds (arm/arm_sets.gms l. 488, OIL_DEF), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/xxOmYani.csv
CREATE TABLE capri_xxomyani (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_xxomyani IS 'CAPRI xxOmYani: the young animals as market products (arm/arm_sets.gms l. 238-246), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/IYAniToProd.csv
CREATE TABLE capri_iyanitoprod (ioyani VARCHAR NOT NULL, row VARCHAR NOT NULL, PRIMARY KEY (ioyani, row));
COMMENT ON TABLE capri_iyanitoprod IS 'CAPRI IYAniToProd: each young animal and its meat (def_cbalance.gms l. 117-131; calc_cbalance.gms l. 75), as CAPRI''s run built it';

-- file: capri_data/codes/capri/cropC_to_landAgg.csv
CREATE TABLE capri_cropc_to_landagg (cols VARCHAR NOT NULL, landuseagg VARCHAR NOT NULL, PRIMARY KEY (cols, landuseagg));
COMMENT ON TABLE capri_cropc_to_landagg IS 'CAPRI cropC_to_landAgg: each crop and its land aggregate ARAC, FRUN, GRAS, TCRP, TGRS (sets.gms; envind/calc_lulucf_carbon.gms l. 65-68), as CAPRI''s run built it';

-- file: capri_data/codes/capri/map_luClass_luJrc.csv
CREATE TABLE capri_map_luclass_lujrc (luclass VARCHAR NOT NULL, lujrc VARCHAR NOT NULL, level VARCHAR NOT NULL, PRIMARY KEY (luclass, lujrc, level));
COMMENT ON TABLE capri_map_luclass_lujrc IS 'CAPRI map_luClass_luJrc: each IPCC class and its JRC classes, as JRC''s aggregate (aggregJRC) or its parts (disaggJRC) (envind/lulucf_carbon_decl.gms), as CAPRI''s run built it';

-- file: capri_data/codes/capri/LUC_fromLU_toLU1.csv
CREATE TABLE capri_luc_fromlu_tolu1 (lucpos VARCHAR NOT NULL, luclass VARCHAR NOT NULL, luclass1 VARCHAR NOT NULL, PRIMARY KEY (lucpos, luclass, luclass1));
COMMENT ON TABLE capri_luc_fromlu_tolu1 IS 'CAPRI LUC_fromLU_toLU1: each transition and its initial and final class (sets.gms), as CAPRI''s run built it';
-- file: capri_data/codes/capri/noLUCagr.csv
CREATE TABLE capri_noluc_agr (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_noluc_agr IS 'CAPRI noLUCagr: cropland and grassland remaining themselves, the transitions without biomass and soil carbon effects in the supply model''s LULUCF rows (their carbon is CO2SEQ''s; supply_model.gms l. 2729), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/crfLst.csv
CREATE TABLE capri_crflst (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_crflst IS 'CAPRI crfLst: the UNFCCC CRF years averaged for the simulation year (envind/prep_lulucf_carbon.gms l. 199-205), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/GASrep_TO_GHGS.csv
CREATE TABLE capri_gasrep_to_ghgs (gasrep VARCHAR NOT NULL, ghgs VARCHAR NOT NULL, PRIMARY KEY (gasrep, ghgs));
COMMENT ON TABLE capri_gasrep_to_ghgs IS 'CAPRI GASrep_TO_GHGS: each reported gas aggregate and its gases (sets.gms; GLUC''s in GWPLUC_, supply_model.gms l. 4000-4009), as CAPRI''s run built it';

-- file: capri_data/codes/capri/carbAgg_TO_GHGS.csv
CREATE TABLE capri_carbagg_to_ghgs (carbagg VARCHAR NOT NULL, ghgs VARCHAR NOT NULL, PRIMARY KEY (carbagg, ghgs));
COMMENT ON TABLE capri_carbagg_to_ghgs IS 'CAPRI carbAgg_TO_GHGS: the LULUCF report''s carbon aggregates GLUC and GCO2 and their gases (envind/calc_lulucf_carbon.gms l. 770-772), as CAPRI''s run built it';

-- file: capri_data/codes/capri/ghgsLulucf.csv
CREATE TABLE capri_ghgslulucf (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_ghgslulucf IS 'CAPRI ghgsLulucf: the LULUCF items the report writes to DATA (envind/calc_lulucf_carbon.gms l. 788-792), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/capri/ghgsLulucfext.csv
CREATE TABLE capri_ghgslulucfext (code VARCHAR PRIMARY KEY, text VARCHAR);
COMMENT ON TABLE capri_ghgslulucfext IS 'CAPRI ghgsLulucfext: ghgsLulucf and GCO2, the items of the LULUCF report''s GROF totals (envind/calc_lulucf_carbon.gms l. 776-777), as CAPRI''s run built it, in CAPRI''s set order';

-- file: capri_data/codes/results_items.csv
CREATE TABLE results_items (
    block VARCHAR NOT NULL,
    item VARCHAR NOT NULL,
    item_dim VARCHAR NOT NULL CHECK (item_dim IN ('cols', 'rows')),
    capri_cols VARCHAR,
    capri_rows VARCHAR,
    applies_to VARCHAR,
    unit VARCHAR,
    capri_source VARCHAR,
    PRIMARY KEY (block, item)
);
COMMENT ON TABLE results_items IS 'The items of the long results table (capri_mod/io_results.py) and their CAPRI codes in DATAOUT''s cols and rows ("*": the model''s own coordinate translated, "act": the activity''s code in rows, "=": the row is CAPRI''s code itself; applies_to: the activities or products the mapping holds for, empty for all; empty codes: no CAPRI item or not determined)';

-- rule: a results item's CAPRI codes are both given or both empty, are in CAPRI's COLS and ROWS ("*", "act", "=" apart), and cite
-- where CAPRI sets them
SELECT block, item, capri_cols, capri_rows FROM results_items
WHERE (capri_cols = '') <> (capri_rows = '')
   OR (capri_cols <> '' AND (capri_source IS NULL OR capri_source = ''))
   OR (capri_cols NOT IN ('', '*', '=') AND capri_cols NOT IN (SELECT code FROM capri_cols))
   OR (capri_rows NOT IN ('', '*', 'act', '=') AND capri_rows NOT IN (SELECT code FROM capri_rows));
