"""Extract CAPRI's per-activity marginal decomposition and 2030 unit values from a scenario result.

Source: a CAPRI result file res_2_1730<scenario>.gdx (dataOut), dumped to text with gdxdump
(lines 'REGION'.'ACT'.'ITEM'.'2030' value, or the five-index form 'REGION'.'CUR'.'ACT'.'ITEM'.'2030').
CAPRI computes the decomposition in reports/margcr.gms: for every activity the marginal revenue and
cost terms (shadow values) that sum to zero at an interior optimum (D_PROV = their sum):
  D_O      outputs at their shadow prices (SUPBAL_.M)       D_FEED  feed at feed-balance shadow values
  D_YANI   young animals bought/sold (INPANI_.M)            D_NUTNED value of nutrient need (crops, <0)
                                                                     or of manure nutrients (animals, >0)
  D_OBJC   fixed accounting costs (p_linObjeCont)           D_PREM  premiums
  D_PMPL   PMP terms -(p_pmpCnst + quadratic at levels)     D_PMPF  feed PMP terms
  D_AREA   land shadow price                                D_CRPR/D_ENNE requirement duals (not in D_PROV)
Written: capri_data/validation/greendeal_2030/capri_marginal_terms_<tag>_2030.csv (region, activity, item, value)
         capri_data/validation/greendeal_2030/capri_unit_values_<tag>_2030.csv (member state, product, UVAG 2030)
The pipeline runs it with the tag ref on CAPRI's 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta.zip,
tools/lib/paths.BASELINE_REF; until 9 November 2026 with the tag ini on its calibration run
res_2_1730greendeal_refpol_endotech_all_inidefaulta). Until 30 October 2026 it
also ran on the endotech max run (tag max, its terms kept to a few items); nothing read those two files and they were
removed with that invocation, the project lead's decision (KNOWN_ISSUES K103).

    python tools/build/extract_capri_marginal_terms.py <dump.csv> <tag>
"""
from __future__ import annotations
import csv, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))
from _grep import lines  # noqa: E402  (a listing's lines, plain or zipped)

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
ITEMS = {"LEVL", "MREV", "TOOU", "TOIN", "MANN", "PRME"}
UV_PRODUCTS = {"PORK", "BEEF", "COMI", "POUM", "EGGS", "SGMT", "SGMI", "SWHE", "DWHE", "BARL", "RYEM", "OATS",
               "MAIZ", "OCER", "RAPE", "SUNF", "SOYA", "PULS", "SUGB", "POTA", "TOMA", "OVEG", "APPL", "OFRU",
               "CITR", "TAGR", "TWIN", "OLIV", "NITF", "PHOF", "POTF", "YPIG", "IPIG", "YCAM", "YCAF", "YBUL",
               "YHEI", "YCOW", "SGMF", "SOYC", "RAPC", "SUNC", "GRAS", "MAIF", "OFAR", "ROOF", "TEXT", "TOBA", "PARI",
               "OCRO", "OIND", "NURS", "FLOW", "OOIL", "TABO",
               # inputs (CAPRI moves them with its general price index)
               "EFUL", "ELEC", "EGAS", "ELUB", "SEED", "PLAP", "REPM", "REPB", "INPO", "IPHA",
               # the purchased feed bulks, priced in the supply model at the member state's UVAG (sets.gms OM_OBJE
               # l. 5135-5136; supply_model.gms LINEAR_ l. 4641-4643; KNOWN_ISSUES DEP-14)
               "FCER", "FPRO", "FENE", "FMIL", "FOTH"}
def record_pattern(year: int):
    """region . [qualifier .] activity . item . year ; only the per-unit rows (empty qualifier), not CUR (a
    near-duplicate), 'total', 'perUAA', 'perAWU' variants."""
    return re.compile(r"^'([^']*)'\.(?:'([^']*)'\.)?'([^']*)'\.'([^']*)'\.'" + str(year) + r"'\s+(\S+?),?\s*$")


def main(src: str, tag: str, year: int = 2030) -> None:
    out = DATA_DIR / "validation" / f"greendeal_{year}"
    out.mkdir(parents=True, exist_ok=True)
    RX = record_pattern(year)
    terms, uv = [], []
    for line in lines(src):
        m = RX.match(line)
        if not m:
            continue
        reg, q, a, it, v = m.groups()
        if q not in (None, ""):
            continue
        try:
            val = float(v)
        except ValueError:
            continue
        if it.startswith("D_") or it in ITEMS:
            terms.append((reg, a, it, val))
        elif a == "UVAG" and (reg.endswith("000000") or reg == "TUR") and it in UV_PRODUCTS:   # TUR: Turkey's national row
            uv.append((reg, it, val))
    # plain CSV (xz-compressed until 14 November 2026: the project's inputs are CSV, the project lead)
    with open(out / f"capri_marginal_terms_{tag}_{year}.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["region", "activity", "item", "value"]); w.writerows(terms)
    with open(out / f"capri_unit_values_{tag}_{year}.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["region", "product", "uvag"]); w.writerows(uv)
    print(f"{len(terms)} marginal-term rows, {len(uv)} unit values -> {out}")


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("src", help="CAPRI's reference dataOut listing (zip or text) of the year")
    ap.add_argument("tag", help="the name's tag (ref)")
    ap.add_argument("--year", type=int, default=2030, choices=(2030, 2040, 2050))
    a = ap.parse_args()
    main(a.src, a.tag, a.year)
