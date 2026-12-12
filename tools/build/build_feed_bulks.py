"""CAPRI's feed bulks in the market for the member states (arm/market_model.gms feedBlkPrice_, feedShareEqu_).

In CAPRI the supply models demand feed BULKS (FCER cereals, FPRO protein-rich feed, ...; v_feedBlk); the market
splits each bulk of a member state into market products with a CES on the products' Arm1 prices:

  feedBlkPrice_  P_B   = (sum_i dp_i p_i^(1-rho_B))^(1/(1-rho_B))            (bulk price index; to the supply models)
  feedShareEqu_  q_i   = v_feedBlk_B x dp_i x (P_B / p_i)^rho_B               (feed use of product i)

with rho_B = p_rhoFeed (arm/market1.gms, member states: FCER 6, FPRO 6 "more substitutable, especially FPRO
(containing DDGS)") and dp_i calibrated so the reference is reproduced; calibrated at the reference this is
  q_i / q_i0 = (B / B0) x ((P_B / P_B0) / (p_i / p_i0))^rho_B,
  P_B / P_B0 = (sum_i s_i (p_i / p_i0)^(1 - rho_B))^(1 / (1 - rho_B)),  s_i = p_i0 q_i0 / sum_j p_j0 q_j0.
Bulk products (CAPRI FEED_TO_XX = FEED_TO_O within the market products, plus WHEA in FCER): FCER WHEA, RYEM, BARL,
OATS, MAIZ, OCER, RICE; FPRO PULS, RAPO, SUNO, SOYO, OLIO, OTHO, RAPC, SUNC, SOYC, OLIC, OTHC, DDGS, FPRI, SFIS,
FFIS, OAQU.

Source: CAPRI 2030 Green Deal reference market results (markmarket_greendeal_1730et_base_1717 dataOut): FEED per
member state and product, ARM1P of the member state's market region (A_EU_WEST or A_EU_EAST, CAPRI's RMS_TO_RM;
EU27yr19's until 3 November 2026); kept as
capri_data/sources/raw/capri/results/markmarket_greendeal_1730et_base_1717/feed_bulks_dataout_2030.parquet.

Model commodity of each product: WHEA -> SWHE, MAIZ, RYEM, OATS, OCER as themselves, RICE -> PARI, OLIO -> OLIV,
BARL, PULS, RAPO, SUNO, SOYO, RAPC, SUNC, SOYC, DDGS, OTHO and the fish products SFIS, FFIS, OAQU by name (markets
since 18 October 2026); OLIC, OTHC have no model market: their prices stay at the 2030 reference (REGISTERED).

Outputs (capri_data/2017/market/)
  feed_bulks_eu.csv         ms, bulk, product, commodity, feed_kt, arm1p, rho
  feed_bulks_noneu.csv         the same for Norway (its own ARM1P; KNOWN_ISSUES K56), plus use_kt (Norway's use of the
                            product, HCOM + FEDM + INDM + BIOF + LOSM + PRCM): the price indices of its supply models'
                            feed bulks and its feed demand in its own market region NO000000
  feed_bulks_eu_share.csv   commodity, feed_kt, use_kt, share  (EU27 2030 reference: FEDM / (HCOM + FEDM + INDM
                            + BIOF + LOSM + PRCM) of the product group, the part of EU use that is feed;
                            the dairy products' feed is the dairy block's FMIL, not listed)
  capri_data/baselines/capri_greendeal_ref/1730/feed/feed_cereal_mix_2030.csv  cereal, fedm_kt  (EU27 FCER feed per cereal with a model producer
                            price; replaces a hand-entered table that had rye and oats inside OCER)

    python tools/build/build_feed_bulks.py [--year 2030 | 2017] [--dump FILE]

The year (--year, KNOWN_ISSUES K253): 2030 (the default) as above, the three market files written to the baseline's
year folder under the year's name (capri_data/baselines/capri_greendeal_ref/1730/market/feed_bulks_eu_2030.csv,
feed_bulks_noneu_2030.csv, feed_bulks_eu_share_2030.csv; capri_data/2017/market/ without the year until 5 December
2026); 2017, the base year, from CAPRI's ex-post market solution (market_base_1717: FEED, ARM1P and the use items at
2017, the 2017 calibration run's dataOut at Data_CAL "BAS"; kept as
capri_data/sources/raw/capri/results/market_base_1717/feed_bulks_dataout_2017.parquet), to capri_data/2017/market/
*_2017.csv. The use items (the EU's feed share of use, Norway's and the other countries' use_kt): at 2030 CAPRI's EU27
balance of the 2030 reference (capri_eu27_market_balance_2030_ref.json) and the dump's items of the countries outside
the EU; at 2017 CAPRI's base data, sim_ini_21730's DATA at "BAS" (kept as
capri_data/sources/raw/capri/results/sim_ini_21730/feed_use_bas.parquet; the member states' sum for the EU: the ex-post
solution's EU27yr19 rows carry no balance items, and its member states' rows lack INDM; at 2030 the member states'
sum equals the json's EU27yr19 to the last digit, checked 5 December 2026). feed_cereal_mix_2030.csv only for 2030 (the projection's input; a base-year run has no projection).
"""
from __future__ import annotations

import sys
import argparse, json, re
from pathlib import Path

import pandas as pd

import functools as _ft
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from _grep import grep  # noqa: E402  (grep -E in Python: any system)
from paths import SOURCES  # noqa: E402  (CAPRI's material outside the repository)
from raw_set import ExportListing  # noqa: E402  (CAPRI's exports as listings of the raw set's files)
from _calibration import MARKET_DUMP  # noqa: E402  (a year's CAPRI market solution)
from _sources_io import read_source, source_records, write_source  # noqa: E402  (capri_data/sources: Parquet)
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
#: the kept extract of each year's dump
SRC_OF = {y: DATA_DIR / "sources" / "raw" / "capri" / "results" / d / f"feed_bulks_dataout_{y}.parquet"
          for y, d in MARKET_DUMP.items()}
SRC = SRC_OF[2030]
GAMS = SOURCES / "gams"
BULKS = {"FCER": ("WHEA", "RYEM", "BARL", "OATS", "MAIZ", "OCER", "RICE"),
         "FPRO": ("PULS", "RAPO", "SUNO", "SOYO", "OLIO", "OTHO", "RAPC", "SUNC", "SOYC", "OLIC", "OTHC", "DDGS",
                  "FPRI", "SFIS", "FFIS", "OAQU"),
         # the completion of CAPRI's feed bulks: CAPRI's other tradable bulks (global/fromimpact/sets.gms FEED_TO_O, MLK_DISAGG)
         "FENE": ("MOLA", "STAR", "FENI"),
         "FOTH": ("POTA", "RAPE", "SUNF", "SOYA", "OLIV", "OOIL", "TEXT", "TOMA", "OVEG", "APPL", "OFRU", "CITR",
                  "TAGR", "TABO", "TWIN", "SUGA", "EGGS", "PORK", "BEEF"),
         "FMIL": ("SMIP", "WMIO", "CASE", "WHEP", "BUTT", "CREM", "COCM", "CHES", "FRMI")}
#: CAPRI's balance items of domestic use (the EU's feed share of use below; Norway's in feed_bulks_noneu.csv)
USE_ITEMS = ("HCOM", "FEDM", "INDM", "BIOF", "LOSM", "PRCM")
COMMODITY = {"WHEA": "SWHE", "MAIZ": "MAIZ", "RYEM": "RYEM", "OATS": "OATS", "OCER": "OCER", "RICE": "PARI",
             "OLIO": "OLIV", "BARL": "BARL", "PULS": "PULS", "RAPO": "RAPO", "SUNO": "SUNO", "SOYO": "SOYO",
             "RAPC": "RAPC", "SUNC": "SUNC", "SOYC": "SOYC", "DDGS": "DDGS",
             # the completion of CAPRI's feed bulks: residual feeds traded (FENI, FPRI), other feed products with a model market
             "FENI": "FENI", "FPRI": "FPRI", "POTA": "POTA", "RAPE": "RAPE", "SUNF": "SUNF", "SOYA": "SOYA",
             "OOIL": "OOIL", "TOMA": "TOMA", "OVEG": "OVEG", "APPL": "APPL", "OFRU": "OFRU", "CITR": "CITR",
             "TWIN": "TWIN", "SUGA": "SUGA", "EGGS": "EGGS", "PORK": "PORK", "BEEF": "BEEF",
             # markets since October 2026: table grapes, table olives
             "TAGR": "TAGR", "TABO": "TABO", "TEXT": "TEXT",
             # markets since 18 October 2026: other vegetable oils, fish
             "OTHO": "OTHO", "SFIS": "SFIS", "FFIS": "FFIS", "OAQU": "OAQU",
             "SMIP": "SMIP", "WMIO": "WMIO", "CASE": "CASE", "WHEP": "WHEP", "BUTT": "BUTT", "CREM": "CREM",
             "COCM": "COCM", "CHES": "CHES", "FRMI": "FRMI"}
#: the dairy products' feed use is the dairy block's (MarketModule, FMIL); not in the generic feed share table
DAIRY = {"SMIP", "WMIO", "CASE", "WHEP", "BUTT", "CREM", "COCM", "CHES", "FRMI"}
#: the product groups of the model commodities in CAPRI's EU balance (for the feed share of use)
GROUPS = {"SWHE": ("SWHE", "DWHE"), "MAIZ": ("MAIZ",), "OCER": ("OCER",), "RYEM": ("RYEM",), "OATS": ("OATS",), "PARI": ("RICE",),
          "OLIV": ("OLIO",), "BARL": ("BARL",), "PULS": ("PULS",), "RAPO": ("RAPO",), "SUNO": ("SUNO",),
          "SOYO": ("SOYO",), "RAPC": ("RAPC",), "SUNC": ("SUNC",), "SOYC": ("SOYC",), "DDGS": ("DDGS",),
          "FENI": ("FENI",), "FPRI": ("FPRI",), "POTA": ("POTA",), "RAPE": ("RAPE",), "SUNF": ("SUNF",),
          "SOYA": ("SOYA",), "OOIL": ("OOIL",), "TOMA": ("TOMA",), "OVEG": ("OVEG",), "APPL": ("APPL",),
          "OFRU": ("OFRU",), "CITR": ("CITR",), "TWIN": ("TWIN",), "SUGA": ("SUGA",), "EGGS": ("EGGS",),
          "PORK": ("PORK",), "BEEF": ("BEEF",), "TAGR": ("TAGR",), "TABO": ("TABO",), "TEXT": ("TEXT",),
          "OTHO": ("OTHO",), "SFIS": ("SFIS",), "FFIS": ("FFIS",), "OAQU": ("OAQU",)}
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
from _model_regions import EU_MS as _EU_FROM_DATA  # noqa: E402  (capri_data/codes/eu_market_blocks.csv)
EU_MS = set(_EU_FROM_DATA)                                  # CAPRI's EU member states, from the data
from _model_regions import UNITS as _UNITS, national_code as _nat_code  # noqa: E402
#: the supply-model countries outside the EU (CAPRI's RMSSUP outside it), Norway first as before
NONEU = sorted({_nat_code(u) for u in _UNITS} - EU_MS, key=lambda c: (c != "NO000000", c))
from _market_regions import market_region  # noqa: E402  (CAPRI's RMS_TO_RM: member state -> A_EU_WEST / A_EU_EAST)


#: the FCER cereals weighted in the supply models' feed cereal price level (written to feed_cereal_mix_2030.csv)
FEED_CEREAL_MIX = ("SWHE", "BARL", "MAIZ", "RYEM", "OATS", "OCER")


#: the items of CAPRI's EU27 balance the 2030 file holds (capri_eu27_market_balance_2030_ref.json)
EU27_BALANCE_ITEMS = ("GROF", "HCOM", "FEDM", "INDM", "BIOF", "LOSM", "IMPT", "EXPT", "UVAP")


def eu27_balance_of_listing(dump, year: int) -> dict:
    """{product: {item: kt}} of the reference's EU27yr19 rows at a simulation year, the items the 2030 file holds."""
    pat = re.compile(r"^'EU27yr19'\.''\.'(" + "|".join(EU27_BALANCE_ITEMS) + r")'\.'([A-Za-z0-9]+)'\.'" + str(year)
                     + r"'\s+([-\d.Ee+]+)")
    bal: dict = {}
    for line in grep(r"^'EU27yr19'\.''\.'(" + "|".join(EU27_BALANCE_ITEMS) + ")'", str(dump)).splitlines():
        m = pat.match(line)
        if m:
            bal.setdefault(m.group(2), {})[m.group(1)] = float(m.group(3))
    return bal


def eu_balance(year: int, v: dict, dump=None) -> dict:
    """{product: {item: kt}}: CAPRI's EU27 balance of the year's market solution. 2030: the reference run's EU27yr19
    (capri_eu27_market_balance_2030_ref.json); 2040 and 2050: the same rows of the year's reference
    (eu27_balance_of_listing); the base year: the member states' sum of the extract's use items (the ex-post
    solution's EU27yr19 rows carry none; at 2030 the sum equals EU27yr19 to the last digit)."""
    if year == 2030:
        return json.load(open(DATA_DIR / "validation" / "capri_eu27_market_balance_2030_ref.json"))["products"]
    if year != 2017:
        return eu27_balance_of_listing(dump, year)
    bal: dict = {}
    for (r, it, p), q in v.items():
        if r in EU_MS and it in USE_ITEMS:
            bal.setdefault(p, {})[it] = bal.get(p, {}).get(it, 0.0) + q
    return bal


def rho_feed():
    """p_rhoFeed of the member states (RMSSUP) as arm/market1.gms sets it, last assignment winning."""
    rho = {b: 4.0 for b in BULKS}
    f = GAMS / "arm" / "market1.gms"
    for line in open(f, errors="ignore"):
        if line.lstrip().startswith("*"):
            continue
        m = re.match(r'\s*p_rhoFeed\(RMSSUP,(?:"([A-Z]+)"|FEED)\)\s*=\s*([0-9.]+)', line)
        if m:
            if m.group(1) is None:
                rho = {k: float(m.group(2)) for k in rho}
            elif m.group(1) in rho:
                rho[m.group(1)] = float(m.group(2))
    return rho


def rho_feed_caps(region: str) -> dict:
    """Region-specific caps on p_rhoFeed in arm/market1.gms (l. 96-100: "lower substitution for Norway and Western
    Balkans"): p_rhoFeed("NO000000",FEED) = min(p_rhoFeed("NO000000",FEED), 2.0), the same for TUR, and
    p_rhoFeed(RMSSUP,FEED) $ MAP_RR("WBA",RMSSUP) for the Western Balkans' countries (RMS_TO_RM) -> {bulk or None: cap}."""
    caps = {}
    for line in open(GAMS / "arm" / "market1.gms", errors="ignore"):
        if line.lstrip().startswith("*"):
            continue
        m = re.match(r'\s*p_rhoFeed\("([A-Z0-9_]+)",(?:"([A-Z]+)"|FEED)\)\s*=\s*min\(.*,\s*([0-9.]+)\)\s*;', line)
        if m and m.group(1) == region:
            caps[m.group(2)] = float(m.group(3))
        m = re.match(r'\s*p_rhoFeed\(RMSSUP,FEED\)\s*\$\s*MAP_RR\("([A-Z0-9_]+)",RMSSUP\)\s*=\s*min\(.*,\s*([0-9.]+)\)\s*;',
                     line)
        if m and market_region(region) == m.group(1):
            caps[None] = float(m.group(2))
    return caps


#: the parents of CAPRI's residual feeds (RESIMP_T_O) outside the bulks' products: their EU use at the base year is
#: kept with the use extract for build_feed_byproducts.py --year 2017
BYPRODUCT_PARENTS = ("PARI",)
#: the base year's use items: CAPRI's base data, sim_ini_21730's DATA at "BAS" (the ex-post market solution's dataOut
#: lacks INDM for most member states, e.g. Germany's 3,147 kt of barley, so its use items understate the use)
USE_SRC = DATA_DIR / "sources" / "raw" / "capri" / "results" / "sim_ini_21730" / "feed_use_bas.parquet"


def base_use_rows(regions: set, prods: list) -> list:
    """(region, item, product, value) of USE_ITEMS at "BAS" in sim_ini_21730's DATA for the regions and products."""
    import csv
    import gzip
    from raw_set import ReferenceDir
    out = []
    with gzip.open(ReferenceDir() / "DATA.csv.gz", "rt",
                   newline="") as fh:
        for r in csv.DictReader(fh):
            if r["d3"] == "BAS" and r["d1"] in USE_ITEMS and r["d0"] in regions and r["d2"] in prods:
                out.append((r["d0"], r["d1"], r["d2"], r["value"]))
    return out


def read_values(year: int) -> dict:
    """{(region, item, product): value} of the year's kept extracts (the base year's: the dump's FEED and ARM1P, the
    base data's use items)."""
    v = {(r.region, r.item, r.product): float(r.value) for r in read_source(SRC_OF[year]).itertuples()}
    if year == 2017:
        v.update({(r.region, r.item, r.product): float(r.value) for r in read_source(USE_SRC).itertuples()})
    return v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, default=2030, choices=sorted(MARKET_DUMP))
    ap.add_argument("--dump", type=Path, default=None, help="CAPRI's market solution of the year (default: the year's)")
    a = ap.parse_args()
    year = a.year
    dump = a.dump or ExportListing(f"{MARKET_DUMP[year]}.txt")
    src_file = SRC_OF[year]
    sys.path.insert(0, str(ROOT))
    from capri_mod.data.inputs import year_dir
    DEST = year_dir(DATA_DIR, year) / "market"
    prods = sorted({p for v in BULKS.values() for p in v} | set(BULKS) | {x for g in GROUPS.values() for x in g}
                   | (set(BYPRODUCT_PARENTS) if year == 2017 else set()))
    if dump.exists():
        txt = grep(r"^'[^']+'\.''\.'(FEED|ARM1P|" + "|".join(USE_ITEMS) + r")'\.'("
                              + "|".join(prods) + r")'\.'" + str(year) + "'", str(dump))
        pat = re.compile(r"^'([^']+)'\.''\.'(FEED|ARM1P|" + "|".join(USE_ITEMS) + r")'\.'([A-Z]+)'\.'" + str(year)
                         + r"'\s+([-\d.Ee+]+)")
        rows = [m.groups() for m in map(pat.match, txt.splitlines()) if m]
        # the balance items of the supply-model countries outside the EU (their use per product, for the feed share of
        # their use) are kept for them only (Norway only until 4 November 2026); at the base year the member states'
        # too (the EU's use, which the ex-post solution's EU27yr19 rows do not carry)
        rows = [r for r in rows if (r[0] in EU_MS or r[0] in ("A_EU_WEST", "A_EU_EAST") or r[0] in NONEU)
                and (r[1] in ("FEED", "ARM1P") or (r[0] in NONEU and year != 2017))]
        write_source(pd.DataFrame(rows, columns=["region", "item", "product", "value"]), src_file, index=False)
        print(f"extracted {len(rows)} rows -> {src_file.relative_to(ROOT)}")
        if year == 2017:
            use = base_use_rows(EU_MS | set(NONEU), prods)
            write_source(pd.DataFrame(use, columns=["region", "item", "product", "value"]), USE_SRC, index=False)
            print(f"extracted {len(use)} rows -> {USE_SRC.relative_to(ROOT)}")
    v = read_values(year)
    rho = rho_feed()
    out, worst = [], []
    for ms in sorted(EU_MS):
        for b, items in BULKS.items():
            tot = 0.0
            for p in items:
                q = v.get((ms, "FEED", p), 0.0)
                pr = v.get((market_region(ms), "ARM1P", p), 0.0)   # the member state's block (RMS_TO_RM)
                if q > 1e-6 and pr > 0:
                    out.append(dict(ms=ms, bulk=b, product=p, commodity=COMMODITY.get(p, ""), feed_kt=q, arm1p=pr,
                                    rho=rho[b]))
                    tot += q
            bt = v.get((ms, "FEED", b), 0.0)
            if bt > 10:
                worst.append((abs(tot / bt - 1), ms, b, tot, bt))
    df = pd.DataFrame(out)
    df.to_csv(DEST / f"feed_bulks_eu_{year}.csv", index=False)
    # Norway (CAPRI RMSSUP = NUTS0, so feedBlkPrice_ and feedShareEqu_ hold for it too): its bulks at its own Arm1
    # prices, for its supply models' bulk price indices and its feed demand in its own market region NO000000 (KNOWN_ISSUES
    # K56; Norway is not in the EU's feed demand); use_kt = its use of the product (HCOM + FEDM + INDM + BIOF + LOSM +
    # PRCM, as the EU's feed share of use below), for the feed share of Norway's use
    # every supply-model country outside the EU, in CAPRI's RMSSUP order of the units' table (Norway first, as before;
    # the others since 4 November 2026, read by a run that selects them, run.supply_countries_outside_eu)
    no = []
    for c in NONEU:
        cap = rho_feed_caps(c)                        # 2.0 for Norway, Turkey and the Western Balkans (market1.gms l. 98-100)
        rho_c = {b: min(r_, cap.get(b, cap.get(None, r_))) for b, r_ in rho.items()}
        for b, items in BULKS.items():
            for p in items:
                q = v.get((c, "FEED", p), 0.0)
                pr = v.get((c, "ARM1P", p), 0.0)
                if q > 1e-6 and pr > 0:
                    use = sum(v.get((c, k, x), 0.0) for k in USE_ITEMS
                              for x in GROUPS.get(COMMODITY.get(p, ""), (p,)))
                    no.append(dict(ms=c, bulk=b, product=p, commodity=COMMODITY.get(p, ""), feed_kt=q, arm1p=pr,
                                   rho=rho_c[b], use_kt=use))
    pd.DataFrame(no).to_csv(DEST / f"feed_bulks_noneu_{year}.csv", index=False)
    print(f"feed_bulks_noneu_{year}.csv: {len(no)} rows ({len({r['ms'] for r in no})} countries outside the EU)")
    bal = eu_balance(year, v, dump)
    sh = []
    for c, grp in GROUPS.items():
        # the residual feeds are used as feed only (CAPRI DOMM = FEED)
        # total use includes processing (PRCM: crushing of the oilseeds fed whole, cereal processing), as the
        # model's EU use does (the completion of CAPRI's feed bulks; before only HCOM + FEDM + INDM + BIOF + LOSM)
        use = sum(float(bal.get(x, {}).get(k, 0.0)) for x in grp
                  for k in ("HCOM", "FEDM", "INDM", "BIOF", "LOSM", "PRCM"))
        if c in ("FENI", "FPRI"):
            use = sum(float(bal.get(x, {}).get("FEDM", 0.0)) for x in grp)
        fed = float(df.loc[df.commodity == c, "feed_kt"].sum())
        if use > 0 and fed > 0:
            sh.append(dict(commodity=c, feed_kt=fed, use_kt=use, share=min(1.0, fed / use)))
    pd.DataFrame(sh).to_csv(DEST / f"feed_bulks_eu_share_{year}.csv", index=False)
    if year == 2017:                                   # the cereal mix is the projection's input only (a simulation year's)
        worst.sort(reverse=True)
        print(f"feed_bulks_eu_{year}.csv: {len(df)} rows, {df.ms.nunique()} member states; rho {rho}")
        print("products against CAPRI's bulk total, worst: " + "; ".join(f"{ms} {b} {t:.0f}/{bt:.0f}"
                                                                         for _, ms, b, t, bt in worst[:4]))
        return
    # EU27 2030 feed use of the FCER cereals with a model producer price: the weights of the feed cereal price
    # level in the supply models (supply_module FEED_CEREAL_MIX, projection/prices.py). RICE (milled) is left out:
    # the model has no producer price for it (0.2% of FCER).
    mix = (df[(df.bulk == "FCER") & df.commodity.isin(FEED_CEREAL_MIX)].groupby("commodity")["feed_kt"].sum()
           .reindex(FEED_CEREAL_MIX))
    mix.rename("fedm_kt").rename_axis("cereal").to_csv(year_dir(DATA_DIR, year) / "feed" / f"feed_cereal_mix_{year}.csv")
    print(f"feed_cereal_mix_{year}.csv:", mix.to_dict())
    worst.sort(reverse=True)
    print(f"feed_bulks_eu.csv: {len(df)} rows, {df.ms.nunique()} member states; rho {rho}")
    print("products against CAPRI's bulk total, worst: " + "; ".join(f"{ms} {b} {t:.0f}/{bt:.0f}" for _, ms, b, t, bt in worst[:4]))
    print(df.groupby(["bulk", "product"])["feed_kt"].sum().round(0).to_string())
    print(pd.DataFrame(sh).to_string(index=False))


if __name__ == "__main__":
    main()
