"""CAPRI's 2030 purchased feed bulk prices as its supply models hold them, per member state (KNOWN_ISSUES K268, register
DEP-14), in 2017 money as the model's other 2030 prices (tools/build/build_price_trajectory_2030.py).

CAPRI's supply models price a purchased bulk (FCER, FPRO, FENE, FMIL, FOTH: sets.gms OM_OBJE l. 5135-5136) at
DATA(MS, "UVAG", bulk, "Y") (LINEAR_, supply/supply_model.gms l. 4640-4643). The simulation year starts it from the
trend's expected unit value (capmod/inflation_and_trend_interpolation.gms l. 54 and 65: DATA(MS, "UVAG", IOE, "Y") =
p_itemsInIters(MS, "UVAG", IOE, "TRD"), kept as UVAGE), and a scenario moves it from the trend point by its ingredients'
Laspeyres index (arm/set_prices.gms l. 376-412; capri_mod/market/equations/set_prices.py DATA_UVAG_FEED_TRD_Y). In
CAPRI's 2030 Green Deal reference the expected unit value UvagE equals the supply balance's dual PSHW (SUPBAL_.M,
reports/margcr.gms l. 29; every bulk and member state within 1.5e-6): the value its supply models held. Its reported
UVAG is the same in the EU member states but not for FENE in Norway (UvagE 146.71 against UVAG 191.48 EUR per t),
Turkey (173.06, 204.31) and the United Kingdom (144.39, 364.73): there the model took the reported UVAG
(capri_price_ratios_2030.csv), K268.

The rations hold the bulks' 2017 prices (CAPREG's member state UVAG, feed_ration_2017.csv, the uvag_2017 of
capri_price_ratios_2030.csv); the factor to 2030 (projection/prices.py ration_bulk_price_index):
  ratio_uvage = UvagE 2030 / UVAG 2017 / deflator
the deflator the member state's of capri_price_ratios_2030.csv (CAPRI's input price index 2030 / 2017).

Source: the raw set nuvolaTeam/capri-mod-raw, capri/results/capmod/res_2_1730greendeal_refdefaulta/dataOut.parquet
(CAPRI's 2030 Green Deal reference, the model's 2030 base: tools/lib/paths.BASELINE_REF); with --download its national
rows (region <MS>000000 and TUR) of UVAG, UvagE and PSHW of the five bulks at 2030 are kept in
capri_data/sources/raw/capri/results/res_2_1730greendeal_refdefaulta/feed_bulk_prices.parquet, so the builder reruns
without it.

Output: capri_data/baselines/capri_greendeal_ref/1730/trajectories/capri_feed_bulk_prices_2030.csv
(ms, product, uvag_2017, uvag_2030, uvage_2030, deflator, ratio_uvage; ms the two letters of capri_price_ratios_2030.csv,
TU Turkey's)

    python tools/build/build_feed_bulk_prices_2030.py [--download]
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
        / "feed_bulk_prices.parquet")
TRAJ = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "trajectories"
OUT = TRAJ / "capri_feed_bulk_prices_2030.csv"
#: CAPRI's purchased feed bulks (the model's FEED_BULKS, capri_mod/projection/prices.py)
BULKS = ("FCER", "FPRO", "FENE", "FMIL", "FOTH")
ITEMS = ("UVAG", "UvagE", "PSHW")


def _extract() -> pd.DataFrame:
    """The reference's national rows of the bulks' prices at 2030 (region, item, product, value)."""
    import pyarrow.dataset as ds
    from huggingface_hub import hf_hub_download
    with tempfile.TemporaryDirectory() as td:
        p = Path(hf_hub_download(REPO, RAW, repo_type="dataset", local_dir=td))
        t = ds.dataset(p).to_table(filter=ds.field("d3").isin(list(ITEMS)) & ds.field("d4").isin(list(BULKS))
                                   & (ds.field("d2") == "") & (ds.field("d5") == "2030")).to_pandas()
    t = t[t.d1.str.endswith("000000") | (t.d1 == "TUR")]
    if t["special"].fillna("").ne("").any():
        raise SystemExit("dataOut: special values among the bulks' prices")
    t = pd.DataFrame({"region": t.d1.values, "item": t.d3.values, "product": t.d4.values,
                      "value": t.value.astype(float).values})
    return t.sort_values(["region", "product", "item"], ignore_index=True)


def ratio_uvage(uvage_2030: float, uvag_2017: float, deflator: float) -> float:
    """The rations' factor of a bulk to 2030: CAPRI's expected unit value at 2030 (its supply models' price) over the
    rations' 2017 price, in 2017 money (module docstring)."""
    return uvage_2030 / uvag_2017 / deflator


def build(t: pd.DataFrame) -> pd.DataFrame:
    pr = read_csv(TRAJ / "capri_price_ratios_2030.csv", keep_default_na=False)
    pr = pr[pr["product"].isin(BULKS)]
    v = {(r_, i_, p_): float(x_) for r_, i_, p_, x_ in zip(t.region, t["item"], t["product"], t.value)}
    rows = []
    for r in pr.itertuples():
        reg = "TUR" if r.ms == "TU" else f"{r.ms}000000"
        ue, u30 = v.get((reg, "UvagE", r.product)), v.get((reg, "UVAG", r.product))
        if not ue or not u30:
            raise SystemExit(f"{reg} {r.product}: no UvagE or UVAG at 2030 in CAPRI's reference")
        if abs(u30 / float(r.uvag_2030) - 1.0) > 1e-6:          # the same reference as capri_price_ratios
            raise SystemExit(f"{reg} {r.product}: UVAG {u30} against capri_price_ratios {r.uvag_2030}")
        ps = v.get((reg, "PSHW", r.product))
        if ps is not None and abs(ps / ue - 1.0) > 1e-5:
            raise SystemExit(f"{reg} {r.product}: UvagE {ue} is not the supply balance's dual PSHW {ps}")
        rows.append(dict(ms=r.ms, product=r.product, uvag_2017=float(r.uvag_2017), uvag_2030=u30, uvage_2030=ue,
                         deflator=float(r.deflator), ratio_uvage=ratio_uvage(ue, float(r.uvag_2017), float(r.deflator))))
    return pd.DataFrame(rows, columns=["ms", "product", "uvag_2017", "uvag_2030", "uvage_2030", "deflator",
                                       "ratio_uvage"])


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
    d = o[(o.uvage_2030 / o.uvag_2030 - 1).abs() > 1e-6]
    print(f"{OUT.relative_to(ROOT)}: {len(o)} rows ({o.ms.nunique()} member states); UvagE differs from the reported "
          f"UVAG in {len(d)}: {[(m, p, round(a_ / b_, 4)) for m, p, a_, b_ in zip(d.ms, d['product'], d.uvage_2030, d.uvag_2030)]}")


if __name__ == "__main__":
    main()
