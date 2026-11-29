-- CAPRI's Green Deal targets per member state, the organic yield gaps and the yields' price elasticities.
-- Long files: the unit of each numeric column is in value_units (99_rules.sql).

-- file: capri_data/scenarios/greendeal_group/landscape_targets_ms.csv
CREATE TABLE landscape_targets_ms (
    member_state VARCHAR PRIMARY KEY,                   -- NUTS-0 code, as CAPRI's files key them
    landscape_pp DOUBLE CHECK (landscape_pp >= 0 AND landscape_pp <= 100)   -- empty: CAPRI sets no target
);
COMMENT ON TABLE landscape_targets_ms IS 'CAPRI''s p_landscapeTargets: share of UAA in non-productive landscape elements to reach (gams/pol_input/greendeal/landscape_targets.gdx; tools/build/build_greendeal_targets.py)';
INSERT INTO value_units VALUES ('landscape_targets_ms', 'landscape_pp', 'U_percent', 'capri', 'p_landscapeTargets, percent of UAA');

-- file: capri_data/scenarios/greendeal_group/organic_targets_ms.csv
CREATE TABLE organic_targets_ms (
    member_state VARCHAR PRIMARY KEY,
    arable_pp DOUBLE CHECK (arable_pp >= 0 AND arable_pp <= 100),
    grassland_pp DOUBLE CHECK (grassland_pp >= 0 AND grassland_pp <= 100),
    permanent_pp DOUBLE CHECK (permanent_pp >= 0 AND permanent_pp <= 100),
    uaa_pp DOUBLE CHECK (uaa_pp >= 0 AND uaa_pp <= 100)
);
COMMENT ON TABLE organic_targets_ms IS 'CAPRI''s organic targets per member state: p_organicTargetMS (ARA, J0000, PECR) and p_organicTargetUAA (gams/pol_input/greendeal/organic_targets*.gdx; tools/build/build_greendeal_targets.py)';
INSERT INTO value_units VALUES
  ('organic_targets_ms', 'arable_pp', 'U_percent', 'capri', 'p_organicTargetMS(MS, ARA)'),
  ('organic_targets_ms', 'grassland_pp', 'U_percent', 'capri', 'p_organicTargetMS(MS, J0000)'),
  ('organic_targets_ms', 'permanent_pp', 'U_percent', 'capri', 'p_organicTargetMS(MS, PECR)'),
  ('organic_targets_ms', 'uaa_pp', 'U_percent', 'capri', 'p_organicTargetUAA(MS)');

-- file: capri_data/scenarios/greendeal_group/greendeal_geo_to_ms.csv
CREATE TABLE greendeal_geo_to_ms (
    geo VARCHAR PRIMARY KEY,                                 -- the Eurostat code of the target files
    landscape_ms VARCHAR REFERENCES capri_rall (code),       -- empty: geo_to_ms_landscape does not map the code
    organic_ms VARCHAR REFERENCES capri_rall (code)          -- empty: geo_to_ms does not map the code
);
COMMENT ON TABLE greendeal_geo_to_ms IS 'CAPRI''s maps from the Green Deal target files'' Eurostat codes to its member states: geo_to_ms_landscape (pol_input/greendeal/load_landscape_targets.gms) and geo_to_ms (load_organic_targets.gms). A region takes the sum of the targets of the codes mapped to its member state; LU and PT are mapped by neither (tools/build/build_greendeal_targets.py)';

-- file: capri_data/scenarios/greendeal_group/organic_ngrp_class.csv
CREATE TABLE organic_ngrp_class (
    ngrp VARCHAR NOT NULL PRIMARY KEY,
    target VARCHAR NOT NULL CHECK (target IN ('arable_pp', 'grassland_pp', 'permanent_pp', 'uaa_pp'))
);
COMMENT ON TABLE organic_ngrp_class IS 'The class of CAPRI''s organic targets (a column of organic_targets_ms) each fertiliser crop group takes in the mineral-N caps of the organic area target: CAPRI''s crops_to_ngrp (pol_input/greendeal/load_organic_targets.gms, NMINREST off) and VEGE at the UAA target (l. 186); tools/build/build_greendeal_targets.py';

-- file: capri_data/scenarios/greendeal_group/fert_partial_slack.csv
CREATE TABLE fert_partial_slack (
    capri_region VARCHAR NOT NULL,
    ngrp VARCHAR,
    UNIQUE (capri_region, ngrp)
);
COMMENT ON TABLE fert_partial_slack IS 'CAPRI''s Green Deal group: the NUTS 2 regions (curNuts2) whose fertiliser priors'' partial derivative has a slack (v_fertDistPartialSlack: flows with a prior mode below 5e-3 t within +-mode) and the listed (region, group) pairs (extraSlackRegion_to_ngrp: every flow of the group within +-(mode + 0.1 t)); priMode and v_fertDist in t; ngrp empty: the region''s tiny-prior rule only (supply/set_fert_priors.gms l. 664-785, %scenarioGroup%==greendeal); tools/build/build_fert_partial_slack.py';

-- file: capri_data/scenarios/greendeal_group/greendeal_targets_by_year.csv
CREATE TABLE greendeal_targets_by_year (
    year BIGINT PRIMARY KEY,                                                    -- the simulation year (curYear)
    lndscpTarg BIGINT NOT NULL CHECK (lndscpTarg IN (0, 7, 8, 9, 10)),
    orgTarg BIGINT NOT NULL CHECK (orgTarg IN (0, 15, 18, 22, 25)),
    pestRedu BIGINT NOT NULL CHECK (pestRedu IN (0, 5, 13, 15, 20, 26, 30, 32, 35, 40, 50)),
    mineRedu VARCHAR NOT NULL CHECK (mineRedu IN ('00', '20', '10crp', '13crp', '17crp', '20crp')),
    surpRedu BIGINT NOT NULL CHECK (surpRedu IN (0, 20, 30, 35, 40, 50)),
    dietShift VARCHAR NOT NULL,                                                 -- a GUI option string ('00' none)
    othPol VARCHAR NOT NULL                                                     -- a GUI option string ('00' none)
);
COMMENT ON TABLE greendeal_targets_by_year IS 'CAPRI''s Green Deal targets by simulation year of its production series: section f2f of the batch of CAPRI''s Green Deal production runs (GUI/batchfiles/greendeal_scen2.txt, P. Witzke), the GUI settings by their GAMS names (GUI/capri_gui_definition.xml; the settings of pol_input/greendeal/greendeal_scenarios.gms l. 192), the values as the batch writes them (tools/build/build_greendeal_batch_targets.py; register DEP-20)';
INSERT INTO value_units VALUES
  ('greendeal_targets_by_year', 'year', NULL, 'open', 'greendeal_targets_by_year.year: a calendar year'),
  ('greendeal_targets_by_year', 'lndscpTarg', NULL, 'open', '%lndscpTarg%: tenths of the member state''s landscape target p_setAsideTarget (pol_input/greendeal/landscape.gms l. 56: %lndscpTarg%/10*p_setAsideTarget(ru)); 10 the full target'),
  ('greendeal_targets_by_year', 'orgTarg', 'U_percent', 'capri', '%orgTarg%: the EU''s organic share target, percent (the GUI''s Target for organic share in EU; load_organic_targets.gms l. 175, 183 scale the member states'' targets by (orgTarg - 12)/(25 - 12))'),
  ('greendeal_targets_by_year', 'pestRedu', 'U_percent', 'capri', '%pestRedu%: the pesticides reduction'),
  ('greendeal_targets_by_year', 'surpRedu', 'U_percent', 'capri', '%surpRedu%: the per ha nitrogen surplus reduction');

-- file: capri_data/scenarios/set_aside_10/set_aside_rates.csv
CREATE TABLE set_aside_rates (
    region VARCHAR NOT NULL,
    activity VARCHAR NOT NULL,
    setr_pct DOUBLE NOT NULL CHECK (setr_pct > 0 AND setr_pct < 100),
    PRIMARY KEY (region, activity)
);
COMMENT ON TABLE set_aside_rates IS 'CAPRI''s obligatory set-aside scenario (scen/set_aside/set_aside_10.gms): the set-aside rate in percent (DATA(ru, act, "SETR")) of each EU regional unit''s Grandes Cultures (sets.gms GRCU less RSET and VSET, set to eps there; CAPRI''s codes mapped to the model''s), the obligation CAPRI''s SETA_ (supply/land.py); tools/build/build_set_aside_scenario.py';
INSERT INTO value_units VALUES
  ('set_aside_rates', 'setr_pct', 'U_percent', 'capri', 'DATA(RU, act, "SETR") (scen/set_aside/set_aside_10.gms)');

-- file: capri_data/2017/policy/organic_yield_gap.csv
CREATE TABLE organic_yield_gap (
    peseta_region VARCHAR PRIMARY KEY CHECK (peseta_region IN ('CEN', 'CES', 'NE', 'SE', 'UK_IR')),
    cereals DOUBLE CHECK (cereals BETWEEN -100 AND 0),
    fruits DOUBLE CHECK (fruits BETWEEN -100 AND 0),
    grass DOUBLE CHECK (grass BETWEEN -100 AND 0),
    maize DOUBLE CHECK (maize BETWEEN -100 AND 0),
    milk DOUBLE CHECK (milk BETWEEN -100 AND 0),
    nonfruit_perm DOUBLE CHECK (nonfruit_perm BETWEEN -100 AND 0),
    oilseeds DOUBLE CHECK (oilseeds BETWEEN -100 AND 0),
    vegetables DOUBLE CHECK (vegetables BETWEEN -100 AND 0),
    wheat DOUBLE CHECK (wheat BETWEEN -100 AND 0)
);
COMMENT ON TABLE organic_yield_gap IS 'organic-to-conventional yield gaps per PESETA macro-region and product group, FADN estimates by the JRC (SUPREMA), CAPRI''s dat/pesticides/yield_effects_ppp.xlsx sheet yld_gap (tools/build/build_organic_yield_gap.py)';
INSERT INTO value_units SELECT 'organic_yield_gap', c, 'U_percent', 'capri', 'percent difference of organic to conventional yield'
FROM (VALUES ('cereals'), ('fruits'), ('grass'), ('maize'), ('milk'), ('nonfruit_perm'), ('oilseeds'), ('vegetables'),
             ('wheat')) t(c);

-- file: capri_data/2017/policy/organic_yield_gap_regions.csv
CREATE TABLE organic_yield_gap_regions (
    ms VARCHAR PRIMARY KEY REFERENCES capri_rall (code),
    peseta_region VARCHAR NOT NULL REFERENCES organic_yield_gap (peseta_region)
);
COMMENT ON TABLE organic_yield_gap_regions IS 'CAPRI''s member states and their PESETA macro-region of the organic yield gaps: set ms2peseta of inputs/load_organic_yieldgap.gms (tools/build/build_organic_yield_gap.py)';

-- file: capri_data/2017/policy/organic_yield_gap_groups.csv
CREATE TABLE organic_yield_gap_groups (
    activity VARCHAR PRIMARY KEY REFERENCES model_activities (code),
    "group" VARCHAR NOT NULL CHECK ("group" IN ('cereals', 'fruits', 'grass', 'maize', 'milk', 'nonfruit_perm', 'oilseeds', 'vegetables', 'wheat'))
);
COMMENT ON TABLE organic_yield_gap_groups IS 'the model''s crops and their product group of the organic yield gaps: set pact2yieldGap of inputs/load_organic_yieldgap.gms through the CAPRI supply-model codes of codes/model_activities.csv; the animals left out as CAPRI leaves them out of organicCrops (tools/build/build_organic_yield_gap.py)';

-- file: capri_data/2017/supply/yield_price_elasticity.csv
CREATE TABLE yield_price_elasticity (
    crop VARCHAR PRIMARY KEY REFERENCES model_activities (code),
    elasticity DOUBLE NOT NULL CHECK (elasticity > 0),
    source VARCHAR NOT NULL
);
COMMENT ON TABLE yield_price_elasticity IS 'CAPRI''s p_yieldElas (supply/yield_elas.gms: cereals 0.3, oilseeds 0.2, potatoes 0.2) on the model''s crops (tools/build/build_yield_price_elasticity.py)';
INSERT INTO value_units VALUES ('yield_price_elasticity', 'elasticity', 'U_Elasticity', 'capri', 'p_yieldElas, yield on own price');

-- rule: the geo codes CAPRI maps are codes of the target files
SELECT 'geo_to_ms' AS tbl, geo AS member_state FROM greendeal_geo_to_ms
WHERE geo NOT IN (SELECT member_state FROM landscape_targets_ms UNION SELECT member_state FROM organic_targets_ms);

-- rule: the targets' member states are the EU's (NUTS-0 prefixes of CAPRI's member states)
SELECT 'landscape' AS tbl, member_state FROM landscape_targets_ms
WHERE member_state NOT IN (SELECT country FROM regional_units)
UNION ALL
SELECT 'organic', member_state FROM organic_targets_ms WHERE member_state NOT IN (SELECT country FROM regional_units);
