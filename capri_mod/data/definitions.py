"""
CAPRI commodity and region definitions.

Commodities match the ~47 products in CAPRI's market module.
Regions are EU NUTS-2 codes used in the supply module.

Sources:
  - CAPRI commodity list: capri-model.org documentation
  - NUTS-2 codes: Eurostat (2021 classification)
"""

# ---------------------------------------------------------------------------
# COMMODITIES
# ---------------------------------------------------------------------------

# Arable / crop activities (supply module)
CROPS = [
    "SWHE",  # Soft wheat
    "DWHE",  # Durum wheat
    "RYEM",  # Rye and maslin
    "BARL",  # Barley
    "OATS",  # Oats
    "MAIZ",  # Grain maize
    "OCER",  # Other cereals
    "PARI",  # Paddy rice
    "OCRO",  # Other marketable crops
    "OIND",  # Other industrial crops
    "NURS",  # Nursery plants
    "FLOW",  # Flowers
    "NECR",  # New energy crops (CAPRI NECR: fixed, a level at the simulation year only, its output OCRO)
    "POTA",  # Potatoes
    "SUGB",  # Sugar beet
    "SUNF",  # Sunflower seed
    "RAPE",  # Rape and turnip rape
    "SOYA",  # Soya beans
    "OOIL",  # Other oilseeds
    "PULS",  # Pulses
    "TOMA",  # Tomatoes
    "OVEG",  # Other vegetables
    "APPL",  # Apples and pears
    "OFRU",  # Other fruits
    "CITR",  # Citrus
    "TAGR",  # Table grapes
    "TWIN",  # Wine
    "OLIV",  # Olives for oil (CAPRI OLIV; market product: olive oil OLIO, model code OLIV)
    "TABO",  # Table olives (CAPRI TABO, a market product of its own)
    "TOBA",  # Tobacco
    "TEXT",  # Textile crops (CAPRI TEXT: cotton in EL, ES, BG, flax and hemp elsewhere; a market product of its own)
    "GRAE",  # Grass and grazings, extensive (CAPRI GRAE; with GRAI the model's GRAS until 7 November 2026)
    "GRAI",  # Grass and grazings, intensive (CAPRI GRAI)
    "MAIF",  # Maize for forage / silage
    "OFAR",  # Fodder other on arable land (CAPRI OFAR; with ROOF the model's OFOD until 7 November 2026)
    "ROOF",  # Fodder root crops (CAPRI ROOF)
    "VSET",  # Set-aside voluntary (CAPRI VSET; with FALL the model's SETA until 7 November 2026)
    "FALL",  # Fallow land (CAPRI FALL)
]

# Animal activities
ANIMALS = [
    "DCOW",  # Dairy cows
    "SCOW",  # Suckler cows (CAPRI SCOW; the model's BCOW until 27 November 2026)
    "BULF",  # Male adult fattening (CAPRI's aggregate BULF = BULL + BULH; the model's BULL until 27 November 2026)
    "HFRS",  # Heifers
    "CALV",  # Calves (young animals)
    "SHGM",  # Sheep and goats for milk (CAPRI SHGM)
    "SHGF",  # Sheep and goats for fattening (CAPRI SHGF)
    "SOWS",  # Pigs (breeding sows)
    "PIGF",  # Fattening pigs
    "HENS",  # Laying hens
    "POUF",  # Broilers
    "OANI",  # Other animals / poultry
]

# Market module commodities (traded goods)
MARKET_COMMODITIES = [
    # cereals as CAPRI's market (arm/arm_sets.gms CERE_DEF): SWHE = wheat (soft + durum), BARL, MAIZ = maize,
    # RYEM = rye and meslin, OATS, OCER = other cereals, PARI = milled rice
    "SWHE", "BARL", "MAIZ", "RYEM", "OATS", "OCER", "PARI",
    "RAPE", "SUNF", "SOYA",                    # Oilseeds (other oilseeds, OOIL: no CAPRI market - nonXX_CROPS;
                                                 # a fixed activity, FACT; the pooled world market it had here
                                                 # rested on an invented world total, removed with the rest of the synthetic data)
    # white sugar; sugar beet is processed in the member states (CAPRI: PRCY, beet price follows the sugar
    # price), it has no world market (tools/build/build_sugar_processing.py)
    "SUGA",
    "POTA",                                      # Potatoes
    "PULS",                                      # Pulses
    "TOMA", "OVEG",                              # Vegetables
    "APPL", "OFRU", "CITR", "TAGR",             # Fruits (TAGR table grapes: a CAPRI market, arm_sets CROPS_DEF)
    "TOBA",                                      # Tobacco (a CAPRI market, arm_sets CROPS_DEF)
    "TABO",                                      # Table olives (a CAPRI market, arm_sets CROPS_DEF)
    "TEXT",                                      # Textile crops (a CAPRI market, arm_sets CROPS_DEF)
    "TWIN", "OLIV",                              # Wine, olive oil (OLIV = CAPRI's olive oil OLIO)
    "MILK", "BUTT", "SMIP", "CHES", "WHEP",    # Dairy products
    # CAPRI's other dairy products, traded as in CAPRI (the switch-on of CAPRI's dairy block): fresh milk products, cream, concentrated
    # milk, whole milk powder, casein (CAPRI codes)
    "FRMI", "CREM", "COCM", "WMIO", "CASE",
    "BEEF", "PORK", "POUM", "SGMT", "EGGS",    # Livestock products
    # (FATS and OFOD_M, "fats" and "other food", were markets with no supply, no use and invented world
    # totals; CAPRI has no such products - its FATS and PROT are the dairy block's milk fat and protein)
    # oilseed-crushing products (docs/OILSEED_CRUSHING.md): oils and cakes
    "RAPO", "SUNO", "SOYO", "RAPC", "SUNC", "SOYC",
    # palm oil and other vegetable oils (CAPRI PLMO, OTHO, arm/arm_sets.gms CROPS_DEF; October 2026): no supply-model
    # activity; supplied by CAPRI's market supply functions (EU: other vegetable oils only)
    "PLMO", "OTHO",
    # fish and the tropical crop products (CAPRI FFIS freshwater fish, SFIS saltwater fish, OAQU other aquatic
    # products, COFF coffee, TEAS tea, COCO cocoa; arm/arm_sets.gms; October 2026): no supply-model activity; supplied
    # by CAPRI's market supply functions (EU: the fish products), demanded as food (GL) and fish as feed (FPRO bulk)
    "FFIS", "SFIS", "OAQU", "COFF", "TEAS", "COCO",
    # biofuels (CAPRI XXBIOF): bio-ethanol and bio-diesel, made from the feedstocks in the market; traded and
    # priced with endogenous biofuel markets (BIOF_M, docs/BIOFUEL_MARKET.md), fixed at the reference without
    "BIOE", "BIOD",
    # distillers' dried grains, the ethanol plants' by-product (CAPRI prodQuantBiofBy_), a traded protein feed
    "DDGS",
    # CAPRI's residual feeds (RESIMP), traded; EU output from milling (FPRI) and sugar processing (FENI) - MaprFeed_
    # (the completion of CAPRI's feed bulks)
    "FENI", "FPRI",
]

#: market products without a world price: raw milk is not traded (CAPRI), each region's dairy block prices it, so no
#: world raw milk price is reported (K165, the project lead's decision of 17 November 2026); its price is per region
NO_WORLD_PRICE = frozenset({"MILK"})

# (PROCESSING_OUTPUTS removed 23 October 2026: read by no model code; the market's processing is MarketModule's
# CRUSH_CHAINS, dairy block and sugar processing, in CAPRI's codes)

# Feed commodities
FEED_ITEMS = [
    "SWHE", "BARL", "MAIZ", "OCER",        # Grain feeds
    "RAPC", "SOYC", "SUNC",                 # Oilseed cakes (CAPRI's codes)
    "GRAE", "GRAI", "MAIF", "OFAR", "ROOF", # Roughages
    "MILK",                                  # Milk for calves
]

# All activities in supply module
ALL_ACTIVITIES = CROPS + ANIMALS

# ---------------------------------------------------------------------------
# REGIONS: CAPRI's regional units of the EU27 and Norway, under CAPRI's 8-character codes (DE110000, FR240000, BL400000,
# DK000000), as CAPRI solves them (RU(SRNUTS2) $ MAP_RR, capmod/define_regional_sets.gms l. 230). Data:
# capri_data/codes/regional_units.csv (tools/build/build_regional_units.py). Until 27 October 2026 the model had 248
# NUTS-2016 regions listed here, mapped to CAPRI's units through crosswalks and split where they did not match
# (docs/dev/REGIONAL_UNITS_INVENTORY.md).
# ---------------------------------------------------------------------------
def _load_units():
    import csv
    from pathlib import Path
    p = Path(__file__).resolve().parents[2] / "capri_data" / "codes" / "regional_units.csv"
    with open(p, newline="") as f:
        return [(r["region"], r["capri_ms"], r["country"]) for r in csv.DictReader(f)]


_UNITS = _load_units()

#: country (NUTS-0: BE, LU, IE, EL, ...) -> its regional units
NUTS2_REGIONS = {}
for _r, _m, _c in _UNITS:
    NUTS2_REGIONS.setdefault(_c, []).append(_r)

class IdentityMap(dict):
    """model region -> CAPRI region: the region itself, the model's regions being CAPRI's units (for code written for
    a lookup table: .get(region) returns the region)."""

    def get(self, key, default=None):
        return key

    def __getitem__(self, key):
        return key

    def __contains__(self, key):
        return True


# Flat list of all regions
ALL_REGIONS = [r for r, _, _ in _UNITS]

# Country membership (NUTS-0; the key of aggregate_supply(by_country=True), mapped to CAPRI's member state by MS_CODE)
REGION_TO_COUNTRY = {r: c for r, _, c in _UNITS}


def country_of(region: str) -> str:
    """The NUTS-0 country of a model region (BE, LU, IE, EL ...), the key of the per-country tables (organic and
    landscape targets, mineral fertiliser prices, PESETA regions). A region's first two characters are CAPRI's member
    state (BL for Belgium and Luxembourg, IR for Ireland), not the country: BL400000 is Luxembourg."""
    return REGION_TO_COUNTRY.get(str(region), str(region)[:2])

# ---------------------------------------------------------------------------
# TRADE REGIONS (market module — 77 countries aggregated to ~40 trade blocks)
# ---------------------------------------------------------------------------

def _shared_rows(name: str) -> list:
    import csv
    from pathlib import Path
    with open(Path(__file__).resolve().parents[2] / "capri_data" / "codes" / name, newline="") as f:
        return list(csv.DictReader(f))


#: CAPRI's EU trade blocks (capri_data/codes/eu_market_blocks.csv, from gams/aggregation/defaultA.agg): member state
#: (CAPRI code) -> block, and the blocks in the file's order (EU_WEST, EU_EAST)
EU_MS_BLOCK = {r["ms"]: r["block"] for r in _shared_rows("eu_market_blocks.csv")}
EU_BLOCKS = tuple(dict.fromkeys(EU_MS_BLOCK.values()))


def _load_trade_regions() -> tuple:
    """The market's trade regions in their order and CAPRI's region code of each (capri_data/codes/
    model_trade_regions.csv, a declared code list with a source per row: CAPRI's market regions, the EU's two as EU27;
    ROW, CAPRI's 17 other regions together, was split into them on 3 November 2026, in the market's move onto CAPRI's regions). The
    United Kingdom (UK000000) and the Western Balkans (WBA) are trade regions of their own as in CAPRI since batch 7, Norway
    (NO000000) since K56; Egypt, Algeria, Saudi Arabia and Iran, trade regions here without any data until 29 October 2026,
    fold into ROW (KNOWN_ISSUES K45)."""
    import csv
    from pathlib import Path
    p = Path(__file__).resolve().parents[2] / "capri_data" / "codes" / "model_trade_regions.csv"
    with open(p, newline="") as f:
        rows = list(csv.DictReader(f))
    of_capri = {}
    for r in rows:
        if r["capri_rm"] and of_capri.setdefault(r["capri_rm"], r["code"]) != r["code"]:
            raise ValueError(f"model_trade_regions.csv: {r['capri_rm']} in two trade regions")
    return [r["code"] for r in rows], of_capri


#: the trade regions in their order; CAPRI's region code (market region or trade block of its market data) -> trade
#: region
ALL_TRADE_REGIONS, TRADE_REGION_OF_CAPRI = _load_trade_regions()


def _supply_model_regions_outside_eu() -> dict:
    """The countries outside the EU with supply models (CAPRI's RMSSUP outside the EU): the CAPRI member states of the
    regional units (capri_data/codes/regional_units.csv) that are not in an EU trade block. Returns CAPRI member
    state -> (country code of its units, its trade region: its CAPRI market region, capri_data/codes/rms_to_rm.csv,
    in TRADE_REGION_OF_CAPRI). Like the EU's, their market supply is their supply models' output (KNOWN_ISSUES K56)."""
    rm_of = {r["rms"]: r["rm"] for r in _shared_rows("rms_to_rm.csv")}
    out = {}
    for _r, m, c in _UNITS:
        if m in EU_MS_BLOCK or m in out:
            continue
        rm = rm_of.get(m)
        tr = TRADE_REGION_OF_CAPRI.get(rm) if rm is not None else None
        if tr is None:
            raise ValueError(f"supply-model country {m}: no trade region for its market region {rm} "
                             "(capri_data/codes/rms_to_rm.csv, codes/model_trade_regions.csv)")
        out[m] = (c, tr)
    return out


#: CAPRI member state -> (country, trade region) of every country outside the EU with regional units (Norway: NO, NO000000)
SUP_NONEU_ALL = _supply_model_regions_outside_eu()


def sup_noneu(countries=None) -> dict:
    """The supply-model countries outside the EU in the run: SUP_NONEU_ALL's entries for the countries of the setting
    run.supply_countries_outside_eu (CAPRI's per-country switches), or of `countries` if given, in the setting's
    order. Read when a run builds its modules, so a settings file or override decides it. A country without regional
    units is an error."""
    if countries is None:
        from capri_mod import settings as _settings
        countries = _settings.current().get("run.supply_countries_outside_eu")
    miss = [m for m in countries if m not in SUP_NONEU_ALL]
    if miss:
        raise ValueError(f"run.supply_countries_outside_eu: {miss} have no regional units outside the EU "
                         f"(capri_data/codes/regional_units.csv has {sorted(SUP_NONEU_ALL)})")
    return {m: SUP_NONEU_ALL[m] for m in dict.fromkeys(countries)}


def in_run(region: str, countries=None) -> bool:
    """Whether a regional unit's supply model is in the run: an EU unit, or a unit of a country of sup_noneu()."""
    return is_eu(region) or capri_ms(region) in sup_noneu(countries)


# ---------------------------------------------------------------------------
# LAND USE TYPES
# ---------------------------------------------------------------------------

def _load_activity_classes():
    """The model's activity classes (capri_data/codes/model_activity_classes.csv, declared): per
    activity its land type, crop-diversification group, fodder and fixed flags, a source per row; checked against
    CAPRI's sets by tools/build/build_code_lists.py (a row that differs names its departure). And the land types of the
    land market (model_land_types.csv, CAPRI's landTypesMrk). The list LAND_TYPES that stood here (ARABLE, PERMANENT,
    ...) was read by no code and is gone."""
    import csv
    from pathlib import Path
    d = Path(__file__).resolve().parents[2] / "capri_data" / "codes"
    with open(d / "model_activity_classes.csv", newline="") as f:
        classes = {r["code"]: r for r in csv.DictReader(f)}
    with open(d / "model_land_types.csv", newline="") as f:
        land = [r["code"] for r in csv.DictReader(f) if r["in_land_market"] == "1"]
    return classes, land


ACTIVITY_CLASSES, LAND_MARKET_TYPES = _load_activity_classes()


def _load_crosswalks():
    """The model's codes and CAPRI's (capri_data/codes/model_activities.csv capri_codes, model_commodities.csv
    capri_code; declared, checked against CAPRI's sets by tools/build/build_code_lists.py): CAPRI's activity code ->
    the model's where they differ (none since 4 December 2026, when the model took CAPRI's MAIZ, TWIN, SOWS, HENS,
    POUF: capri_data/codes/model_codes_renamed.csv), and each market commodity's CAPRI code."""
    import csv
    from pathlib import Path
    d = Path(__file__).resolve().parents[2] / "capri_data" / "codes"
    with open(d / "model_activities.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    acts = {c: r["code"] for r in rows for c in r["capri_codes"].split(";") if c != r["code"]}
    # each model activity's CAPRI activities, those of CAPRI's data then those of its supply model (CAPMOD), once each
    members = {r["code"]: tuple(dict.fromkeys(r["capri_codes"].split(";") + r["capmod_codes"].split(";")))
               for r in rows}
    capmod = {r["code"]: tuple(r["capmod_codes"].split(";")) for r in rows}
    with open(d / "model_commodities.csv", newline="") as f:
        comms = {r["code"]: r["capri_code"] for r in csv.DictReader(f)}
    return acts, comms, members, capmod


#: CAPRI activity code -> the model's, where they differ; model market commodity -> CAPRI's code; each model
#: activity's CAPRI activities (data and supply model: GRAS = GRAS, GRAE, GRAI; SETA = SETA, FALL, VSET) and those of
#: CAPRI's supply model alone (GRAS = GRAE, GRAI; DCOW = DCOL, DCOH)
CAPRI_TO_MODEL_ACTIVITY, COMMODITY_CAPRI_CODE, CAPRI_MEMBERS, CAPMOD_MEMBERS = _load_crosswalks()


def _load_pact_to_y():
    """CAPRI's PACT_TO_Y (capri_data/codes/capri/PACT_TO_Y.csv, written by tools/build/build_code_lists.py from
    sets.gms): {activity: its main output}."""
    import csv
    from pathlib import Path
    with open(Path(__file__).resolve().parents[2] / "capri_data" / "codes" / "capri" / "PACT_TO_Y.csv", newline="") as f:
        return {r["pact"]: r["o"] for r in csv.DictReader(f)}


#: CAPRI's activity -> its main output (PACT_TO_Y, sets.gms l. 5411 for NECR.OCRO)
PACT_TO_Y = _load_pact_to_y()



def _load_cattle_splits():
    """CAPRI's cattle activities inside the model's animals (capri_data/codes/model_cattle_splits.csv, declared):
    split -> (the CAPRI activity that gains the stalls z, the one that gives them up), in the table's order."""
    import csv
    from pathlib import Path
    with open(Path(__file__).resolve().parents[2] / "capri_data" / "codes" / "model_cattle_splits.csv", newline="") as f:
        return {r["split"]: (r["gains"], r["gives"]) for r in csv.DictReader(f)}


CATTLE_SPLITS = _load_cattle_splits()


def _load_price_follows():
    """The activities whose price follows a market commodity (capri_data/codes/model_price_follows.csv, declared;
    the refactor of the coupling's state): (activity, commodity) in the table's order, those of the EU's markets first-class
    (eu_market 1: beet follows sugar, durum wheat the wheat market) and all of them (Norway's step adds raw milk)."""
    import csv
    from pathlib import Path
    with open(Path(__file__).resolve().parents[2] / "capri_data" / "codes" / "model_price_follows.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    return (tuple((r["activity"], r["commodity"]) for r in rows if r["eu_market"] == "1"),
            tuple((r["activity"], r["commodity"]) for r in rows),
            {r["activity"]: float(r["share"]) for r in rows})


#: (activity, commodity): the price that follows a market's, in the EU's markets and in all (with Norway's raw milk);
#: PRICE_FOLLOWS_SHARE: the share of the commodity's relative price change the activity's price takes (CAPRI's 0.5
#: for durum wheat, arm/set_prices.gms l. 57-61, K168; 1 for beet and raw milk)
PRICE_FOLLOWS_EU, PRICE_FOLLOWS_ALL, PRICE_FOLLOWS_SHARE = _load_price_follows()


def _load_capri_set(name):
    """One of CAPRI's sets as written by tools/build/build_code_lists.py (capri_data/codes/capri/<name>.csv), its
    codes in the file's order."""
    import csv
    from pathlib import Path
    with open(Path(__file__).resolve().parents[2] / "capri_data" / "codes" / "capri" / f"{name}.csv", newline="") as f:
        return tuple(r["code"] for r in csv.DictReader(f))


def capri_set(name):
    """One of CAPRI's one-dimensional sets (capri_data/codes/capri/<name>.csv, tools/build/build_code_lists.py), its
    codes in CAPRI's order."""
    return _load_capri_set(name)


def capri_pairs(name):
    """One of CAPRI's two-dimensional sets (capri_data/codes/capri/<name>.csv), its pairs in the file's order."""
    import csv
    from pathlib import Path
    with open(Path(__file__).resolve().parents[2] / "capri_data" / "codes" / "capri" / f"{name}.csv", newline="") as f:
        return tuple(tuple(r) for r in list(csv.reader(f))[1:])


#: CAPRI's traded feed bulks (FEED_TRD), in CAPRI's order
CAPRI_FEED_TRD = _load_capri_set("FEED_TRD")
#: CAPRI's permanent crop groups for the fertiliser distribution (supply/define_ngrp_sets.gms PERM_NGRP: GRAS, PERM)
CAPRI_PERM_NGRP = frozenset(_load_capri_set("PERM_NGRP"))
#: CAPRI's tillage crops (CFACTOR_ARAB, capri_data/codes/capri/CFACTOR_ARAB.csv; envind/tillage.gms l. 324: DATA(ru, crop,
#: TILLSET, Y) = 1) and the model's crops among them (a CAPRI supply-model activity of the crop in the set)
CAPRI_CFACTOR_ARAB = frozenset(_load_capri_set("CFACTOR_ARAB"))
TILLAGE_CROPS = tuple(a for a in CROPS if any(c in CAPRI_CFACTOR_ARAB for c in CAPMOD_MEMBERS.get(a, ())))


def _load_cact_to_ngrp():
    """CAPRI's crop activity -> nutrient group (CACT_TO_NGRP, capri_data/codes/capri/CACT_TO_NGRP.csv)."""
    import csv
    from pathlib import Path
    with open(Path(__file__).resolve().parents[2] / "capri_data" / "codes" / "capri" / "CACT_TO_NGRP.csv", newline="") as f:
        return {r["cact"]: r["ngrp"] for r in csv.DictReader(f)}


CAPRI_CACT_TO_NGRP = _load_cact_to_ngrp()
#: crops on permanent-crop land (FRUN), arable (ARAC) and grassland (GRAS), in the order of CROPS
CROPS_ON_LAND = {lt: tuple(a for a in CROPS if ACTIVITY_CLASSES[a]["land_type"] == lt) for lt in ("ARAC", "GRAS", "FRUN")}

# ---------------------------------------------------------------------------
# NUTRIENT / ENVIRONMENTAL SETS
# ---------------------------------------------------------------------------

NUTRIENTS = ["N", "P2O5", "K2O"]   # Macro nutrients

GHG_TYPES = [
    "CH4_ENT",   # Enteric fermentation CH4
    "CH4_MAN",   # Manure management CH4
    "CH4_RIC",   # Rice CH4 (CAPRI GWPCH4RIC_, since 29 November 2026)
    "N2O_MAN",   # Manure management N2O
    "N2O_SOIL",  # Agricultural soils N2O
    "CO2_LIME",  # Liming CO2
    "CO2_UREA",  # Urea application CO2
]

# ---------------------------------------------------------------------------
# TIME
# ---------------------------------------------------------------------------

# (BASE_YEAR = 2012 and PROJECTION_YEARS removed 23 October 2026: wrong and unused; the base year is 2017, the
# setting run.base_year, and a projection's years come from its trajectory)


# ---------------------------------------------------------------------------
# CAPRI member-state codes (sets.gms NUTS0): Belgium and Luxembourg are one member state in CAPRI (BL000000), Ireland is
# IR000000, Greece EL000000, the United Kingdom UK000000; every other country keeps its NUTS prefix. Data:
# capri_data/codes/capri_member_state_codes.csv. MS_CODE maps a two-letter prefix to CAPRI's (identity where they
# agree, so MS_CODE.get(p, p) works for any prefix); capri_ms(region) gives the 8-character CAPRI member state.
# ---------------------------------------------------------------------------
def _load_ms_codes():
    import csv
    from pathlib import Path
    p = Path(__file__).resolve().parents[2] / "capri_data" / "codes" / "capri_member_state_codes.csv"
    with open(p, newline="") as f:
        return {r["nuts_prefix"]: r["capri_ms"] for r in csv.DictReader(f)}


#: country prefix -> CAPRI member state, as CAPRI codes it (BE -> BL000000; TR -> TUR, Turkey's code in sets.gms)
MS_OF_PREFIX = _load_ms_codes()
#: country prefix -> the two letters of CAPRI's member state (BE -> BL; TR -> TU, as in CAPREG's dump res_17TU)
MS_CODE = {p: m[:2] for p, m in MS_OF_PREFIX.items()}
_MS_SET = frozenset(MS_OF_PREFIX.values())


def _load_market_codes():
    """CAPRI's market regions (RM) and trade-policy blocks (RMTP) that are not member-state codes: codes capri_ms must
    not read by their first two letters (BEL Belarus, BGD Bangladesh and SKOR South Korea would read as BL, BG and SK;
    MARKET_REGIONS_INVENTORY.md section 7, decision 1, before the market takes CAPRI's codes)."""
    import csv
    from pathlib import Path
    d = Path(__file__).resolve().parents[2] / "capri_data" / "codes" / "capri"
    codes = set()
    for name in ("RM.csv", "RMTP.csv"):
        with open(d / name, newline="") as f:
            codes |= {r["code"] for r in csv.DictReader(f)}
    return frozenset(codes - _MS_SET)


#: CAPRI's market and trade-policy codes that are not member states (UK000000, NO000000 and TUR are both)
_MARKET_CODES = _load_market_codes()


def capri_ms(region: str) -> str:
    """CAPRI member state of a model region (CAPRI's code), a CAPRI member state or a country prefix:
    'BL210000' -> 'BL000000', 'IR010000' -> 'IR000000', 'BE' -> 'BL000000', 'TR100000' -> 'TUR', 'TUR' -> 'TUR'.
    A prefix not in the table is CAPRI's own (DE, UK, CS): its member state is the prefix + 000000."""
    r = str(region)
    if r in _MS_SET:
        return r
    if r in _MARKET_CODES:
        raise ValueError(f"capri_ms({r!r}): one of CAPRI's market regions or trade-policy blocks, not a member state or "
                         f"regional unit (its first two letters, {r[:2]!r}, would read as a member state's prefix)")
    p = r[:2]
    return MS_OF_PREFIX.get(p, p + "000000")


def is_eu(region: str) -> bool:
    """Whether a model region, a CAPRI member state or a country prefix belongs to the EU: its CAPRI member state is in
    one of CAPRI's EU trade blocks (EU_MS_BLOCK, capri_data/codes/eu_market_blocks.csv). Norway's supply regions are
    not (they are SUP_NONEU_ALL). A market region's code raises (capri_ms)."""
    return capri_ms(region) in EU_MS_BLOCK
