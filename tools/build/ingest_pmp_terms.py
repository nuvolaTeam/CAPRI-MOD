"""
Ingest CAPRI's PMP quadratic terms from the pmppar_17*.gdx dumps.

Two symbols:

  p_pmpQuadTechn(region, activity, T1, T1)   own-activity diagonal
  p_pmpQuadPact(region, group, group)        cross-group off-diagonal

Together these are CAPRI's Q matrix. The Python calibrator currently derives the
diagonal from elasticities and invents the off-diagonals as a uniform
rho = 0.05 / (n - 1), with a comment conceding the value is chosen for numerical
stability rather than economics. The real cross-group terms are structured and
signed -- CERE/CER2 is -0.65 in Germany, CERE/OILS -0.22 -- so the substitution
patterns they encode are not reproducible by any uniform constant.

The group mapping is EPRD_TO_GRP from gams/sets.gms:2918, already ported into
capri_pmp.py. Note that the variant in gams/capdis/sets.gms uses a different
group set and must not be used.

Read from the raw set (tools/lib/raw_set.py): results/capreg/pmppar_17<CC>, the symbols p_pmpQuadTechn (the records
whose two last indices are T1 or T, the activity's own term) and p_pmpQuadPact, for every country file the raw set
holds (tools/pipeline/capri_raw_manifest.json), in the countries' order; a (region, activity) or (region, group,
group) met twice keeps the last. Until 9 December 2026 read from gdxdump listings of the same GDX files
(capri_export/quadTechn_<CC>.txt, quadPact_<CC>.txt), which round to the dump's 15 significant digits; the raw set's
values are the GDX's doubles.

Usage
-----
    python tools/build/ingest_pmp_terms.py [--raw DIR]      # DIR: a local copy of the raw set's capri/ folder
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "tools" / "pipeline" / "capri_raw_manifest.json"
PMPPAR = re.compile(r"capri/(results/capreg/pmppar_17[A-Z]{2})")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path, help="a local copy of the raw set's capri/ folder (default: downloaded)")
    ap.add_argument("--data-dir", type=Path, default=Path("capri_data"))
    args = ap.parse_args()
    # the model's regions are CAPRI's regional units (codes/regional_units.csv): each CAPRI code is its own region
    # (until 27 October 2026 mapped through shared/nuts_crosswalk.json, which left 21 regions unmatched)
    import sys as _sys
    _sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'lib'))
    from _model_regions import UNITS
    from raw_set import symbol
    rev = {u: u for u in UNITS}
    sources = sorted(m[1] for k in json.loads(MANIFEST.read_text())["sources"] if (m := PMPPAR.fullmatch(k)))
    techn, pact = [], []
    for src in sources:
        q = symbol(src, "p_pmpQuadTechn", args.raw)
        q = q[q.d3.isin(["T1", "T"]) & q.d4.isin(["T1", "T"])]
        techn += list(zip(q.d1, q.d2, q.value.astype(float)))
        q = symbol(src, "p_pmpQuadPact", args.raw)
        pact += list(zip(q.d1, q.d2, q.d3, q.value.astype(float)))
    dt = pd.DataFrame(techn, columns=["region", "activity", "value"])
    dp = pd.DataFrame(pact, columns=["region", "group1", "group2", "value"])
    dt["model_region"] = dt.region.map(rev)
    dp["model_region"] = dp.region.map(rev)
    dt = dt.dropna(subset=["model_region"]).drop_duplicates(
        ["model_region", "activity"], keep="last")
    dp = dp.dropna(subset=["model_region"]).drop_duplicates(
        ["model_region", "group1", "group2"], keep="last")

    # CAPRI names grain maize MAIZ, as the model does since 4 December 2026 (its CORN before)

    out = args.data_dir / "sources" / "intermediate" / "capreg"
    out.mkdir(parents=True, exist_ok=True)
    from _sources_io import write_source
    write_source(dt[["model_region", "activity", "value"]], out / "pmp_quad_techn.parquet", index=False)
    write_source(dp[["model_region", "group1", "group2", "value"]], out / "pmp_quad_pact.parquet", index=False)

    print(f"quadTechn: {len(dt):,} records, {dt.model_region.nunique()} model regions, "
          f"{dt.activity.nunique()} activities")
    print(f"quadPact : {len(dp):,} records, {dp.model_region.nunique()} model regions, "
          f"{dp.group1.nunique()} groups")
    off = dp[dp.group1 != dp.group2]
    print(f"\noff-diagonal cross-group terms: {len(off):,}")
    print(f"  negative (substitutes) : {100*(off.value < 0).mean():.0f}%")
    print(f"  median magnitude       : {off.value.abs().median():.4f}")
    print("\nmedian by group pair:")
    print(off.groupby(["group1", "group2"]).value.median().round(3)
          .sort_values().head(12).to_string())


if __name__ == "__main__":
    main()
