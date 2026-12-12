"""CAPRI's 2030 young-animal prices per member state, for the supply models and for the income accounts (KNOWN_ISSUES
K267), in 2017 money as the model's other 2030 prices (tools/build/build_price_trajectory_2030.py).

CAPRI's supply models value a young animal at its producer price: LINEAR_ values the net put at DATA(MS, "UVAG", OMYANI,
"Y") (supply/supply_model.gms l. 4640-4643), which the simulation year starts from the trend's expected unit value
(capmod/inflation_and_trend_interpolation.gms l. 54 and 65, UVAGE) and which moves with the market's producer price,
additively (arm/set_prices.gms l. 49-51):

    DATA(RMSSUP,"UVAG",xxOmYani,"Y") $ DATA(RMSSUP,"Ppri",xxOmYani,%1)
      = DATA(RMSSUP,"UVAG",xxOmYani,%1) + v_prodPrice.L(RMSSUP,xxOmYani)-DATA(RMSSUP,"PPri",xxOmYani,%1);

with the producer price a relative margin on the market price (arm/market_model.gms PPri_, l. 3046-3058). A market
price change of x % moves the supply models' young animal by x % of PPRI. In CAPRI's 2030 Green Deal reference PPRI
equals the supply balance's dual (PSHW = SUPBAL_.M, reports/margcr.gms l. 29) and the expected unit value (UvagE) of
every young animal and member state (the lambs within 0.33%). Its reported UVAG is another item, the accounts' unit
value (EAAG / GROF): Austria's young cows PPRI 1418.04 EUR per head, UVAG 1206.31.

The model's young animals carry their base year's unit value per head (value_eur_head, CAPRI's UVAG at "BAS": the
young-animal tables, tools/build/build_young_animals.py) and a factor to the year (capri_mod/projection/prices.py
apply_capri_prices):
  ratio_ppri = PPRI 2030 / UVAG BAS / deflator   the supply models' (their young animals' price changes, K267)
  ratio_uvag = UVAG 2030 / UVAG BAS / deflator   the income accounts' (TOOU, TOIN: CAPRI's accounts at UVAG)
the deflator the member state's of capri_price_ratios_2030.csv (CAPRI's input price index 2030 / 2017). ratio_uvag
equals capri_price_ratios_2030.csv's real_ratio of the young animals it holds (checked here); the lambs (YLAM) were not
in that file, so the model's lambs stayed at their base year's value (K267).

Source: the raw set nuvolaTeam/capri-mod-raw, capri/results/capmod/res_2_1730greendeal_refdefaulta/dataOut.parquet
(CAPRI's 2030 Green Deal reference, the model's 2030 base: tools/lib/paths.BASELINE_REF); with --download its national
rows (region <MS>000000 and TUR) of UVAG, PPRI, PSHW and UvagE of CAPRI's young animals (codes/capri/xxOmYani.csv) at
"BAS" and 2030 are kept in capri_data/sources/raw/capri/results/res_2_1730greendeal_refdefaulta/young_animal_prices.parquet,
so the builder reruns without it.

Output: capri_data/baselines/capri_greendeal_ref/1730/trajectories/capri_young_animal_prices_2030.csv
(ms, product, uvag_bas, uvag_2030, ppri_2030, deflator, ratio_uvag, ratio_ppri; ms the two letters of
capri_price_ratios_2030.csv, TU Turkey's)

    python tools/build/build_young_animal_prices_2030.py [--download]
"""
from __future__ import annotations

import argparse
import sys
import tempfile
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT / "tools" / "lib"))
sys.path.insert(0, str(ROOT))
from capri_mod.csvio import read_csv  # noqa: E402
from _sources_io import read_source, write_source  # noqa: E402  (capri_data/sources: Parquet)

REPO = "nuvolaTeam/capri-mod-raw"
RAW = "capri/results/capmod/res_2_1730greendeal_refdefaulta/dataOut.parquet"
KEEP = (DATA_DIR / "sources" / "raw" / "capri" / "results" / "res_2_1730greendeal_refdefaulta"
        / "young_animal_prices.parquet")
TRAJ = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "trajectories"
OUT = TRAJ / "capri_young_animal_prices_2030.csv"
ITEMS = ("UVAG", "PPRI", "PSHW", "UvagE")


def _young_animals() -> list:
    """CAPRI's young animals (xxOmYani)."""
    return list(read_csv(DATA_DIR / "codes" / "capri" / "xxOmYani.csv", keep_default_na=False)["code"])


def _extract() -> pd.DataFrame:
    """The reference's national rows of the young animals' prices (region, item, product, year, value)."""
    import pyarrow.dataset as ds
    from huggingface_hub import hf_hub_download
    with tempfile.TemporaryDirectory() as td:
        p = Path(hf_hub_download(REPO, RAW, repo_type="dataset", local_dir=td))
        t = ds.dataset(p).to_table(filter=ds.field("d3").isin(list(ITEMS)) & ds.field("d4").isin(_young_animals())
                                   & (ds.field("d2") == "") & ds.field("d5").isin(["BAS", "2030"])).to_pandas()
    t = t[t.d1.str.endswith("000000") | (t.d1 == "TUR")]
    if t["special"].fillna("").ne("").any():
        raise SystemExit("dataOut: special values among the young animals' prices")
    t = pd.DataFrame({"region": t.d1.values, "item": t.d3.values, "product": t.d4.values, "year": t.d5.values,
                      "value": t.value.astype(float).values})
    return t.sort_values(["region", "product", "item", "year"], ignore_index=True)


def ratio_ppri(ppri_2030: float, uvag_bas: float, deflator: float) -> float:
    """The supply models' young-animal factor to 2030: CAPRI's producer price at 2030 over the base year's unit value,
    in 2017 money (module docstring; arm/set_prices.gms l. 49-51, the market's change on PPRI)."""
    return ppri_2030 / uvag_bas / deflator


def build(t: pd.DataFrame) -> pd.DataFrame:
    pr = read_csv(TRAJ / "capri_price_ratios_2030.csv", keep_default_na=False)
    defl = pr.groupby("ms")["deflator"].first().to_dict()
    old = {(m, p): float(r) for m, p, r in zip(pr.ms, pr["product"], pr.real_ratio)}
    v = {(r_, i_, p_, y_): float(x_) for r_, i_, p_, y_, x_ in zip(t.region, t["item"], t["product"], t.year, t.value)}
    rows = []
    for reg, prod in sorted({(r_, p_) for r_, _i, p_, _y in v}):
        ms = "TU" if reg == "TUR" else reg[:2]
        ub, u30, pp = v.get((reg, "UVAG", prod, "BAS")), v.get((reg, "UVAG", prod, "2030")), v.get((reg, "PPRI", prod, "2030"))
        if not ub or not u30 or not pp or ms not in defl:
            continue                                   # no producer price (CAPRI's YCHI) or no base value
        d = float(defl[ms])
        rows.append(dict(ms=ms, product=prod, uvag_bas=ub, uvag_2030=u30, ppri_2030=pp, deflator=d,
                         ratio_uvag=u30 / ub / d, ratio_ppri=ratio_ppri(pp, ub, d)))
    o = pd.DataFrame(rows, columns=["ms", "product", "uvag_bas", "uvag_2030", "ppri_2030", "deflator", "ratio_uvag",
                                    "ratio_ppri"])
    # the accounts' ratio is capri_price_ratios_2030.csv's for the young animals it holds (the same reference)
    for r_ in o.itertuples():
        if (r_.ms, r_.product) in old and abs(r_.ratio_uvag / old[(r_.ms, r_.product)] - 1.0) > 1e-9:
            raise SystemExit(f"{r_.ms} {r_.product}: UVAG ratio {r_.ratio_uvag} against capri_price_ratios "
                             f"{old[(r_.ms, r_.product)]}")
    # PPRI is the supply balance's dual and the expected unit value in the reference (module docstring): reported
    for k, lab in (("PSHW", "the supply balance's dual"), ("UvagE", "the expected unit value")):
        dev = [abs(v[(f"{m}000000" if m != "TU" else "TUR", k, p, "2030")] / pp - 1.0)
               for m, p, pp in zip(o.ms, o["product"], o.ppri_2030)
               if (f"{m}000000" if m != "TU" else "TUR", k, p, "2030") in v]
        print(f"PPRI against {k} ({lab}): {len(dev)} rows, largest relative difference {max(dev):.2e}")
    return o


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--download", action="store_true", help="read the raw set (else the kept extract)")
    a = ap.parse_args()
    if a.download:
        KEEP.parent.mkdir(parents=True, exist_ok=True)
        write_source(_extract(), KEEP, index=False)
        print(f"kept {KEEP.relative_to(ROOT)}")
    o = build(read_source(KEEP, keep_default_na=False))
    o.to_csv(OUT, index=False)
    print(f"{OUT.relative_to(ROOT)}: {len(o)} rows ({o.ms.nunique()} member states x {sorted(set(o['product']))}); "
          f"ratio_ppri / ratio_uvag, median by product "
          f"{(o.ratio_ppri / o.ratio_uvag).groupby(o['product']).median().round(3).to_dict()}")


if __name__ == "__main__":
    main()
