"""CAPRI's Green Deal targets per member state, from its policy input GDX files (KNOWN_ISSUES K101).

    landscape_targets_ms.csv  member_state, landscape_pp
        p_landscapeTargets(MS) of gams/pol_input/greendeal/landscape_targets.gdx: the share of UAA in non-productive
        landscape elements to reach, percentage points (load_landscape_targets.gms)
    organic_targets_ms.csv    member_state, arable_pp, grassland_pp, permanent_pp, uaa_pp
        p_organicTargetMS(MS, ARA / J0000 / PECR) of organic_targets.gdx (arable land, grassland, permanent crops) and
        p_organicTargetUAA(MS) of organic_targets_uaa.gdx, percentage points (load_organic_targets.gms)
    organic_ngrp_class.csv    ngrp, target
        the class of CAPRI's organic targets each fertiliser crop group (NGRP) takes in the mineral-N caps of the
        organic area target (organic_minfert_redu.gms 'region_and_crop'): crops_to_ngrp of load_organic_targets.gms
        (ARA -> arable_pp, J0000 -> grassland_pp with NMINREST off: GRAS, PECR -> permanent_pp) and VEGE at the UAA
        target (uaa_pp; l. 186: "the org_cropar domain does not have vegetables")
    greendeal_geo_to_ms.csv   geo, landscape_ms, organic_ms
        CAPRI's maps from the GDX files' Eurostat codes to its member states: geo_to_ms_landscape
        (load_landscape_targets.gms) and geo_to_ms (load_organic_targets.gms). A region takes the sum of the targets
        of the codes mapped to its member state (p_setAsideTarget(ms), p_organicAreaTarget(ms) = sum(geo_to_ms(geo,
        ms), ...), then to NUTS 2 by map_rr): BE -> BL000000 for the whole of Belgium and Luxembourg; LU and PT are
        mapped by neither set, so Luxembourg takes Belgium's targets and Portugal has none

Rows: the member states (NUTS-0 codes, as CAPRI's files key them) of any of the three symbols, sorted; a member state
a symbol does not carry has an empty cell (CAPRI sets no target there: landscape CY, ES, FI; organic by land type PT).
Until 29 October 2026 both files had no builder (written from a dump at 15 significant digits); the values are now the
GDX's doubles.

    python tools/build/build_greendeal_targets.py [--gams DIR] [--raw DIR]   # --raw: a local copy of the raw set's capri/
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from paths import SOURCES  # noqa: E402  (CAPRI's material outside the repository)

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path[:0] = [str(ROOT / "tools" / _d) for _d in ("lib", "build", "run", "check")]

GAMS = SOURCES / "gams"
OUT = DATA_DIR / "scenarios" / "greendeal_group"   # the Green Deal group's data
#: CAPRI's land types of p_organicTargetMS and the file's columns
ORGANIC_COLS = {"ARA": "arable_pp", "J0000": "grassland_pp", "PECR": "permanent_pp"}


def _geo_to_ms(source, name: str) -> dict:
    """{geo: CAPRI member state} of the GAMS set name(geo..., rall) in source (a .gms path or its text): the
    'GEO . MS000000' lines between the set's slashes, comment lines skipped."""
    txt = source if isinstance(source, str) else Path(source).read_text(errors="ignore")
    blk = re.search(rf"set\s+{name}\s*\([^)]*\)[^/]*/(.*?)/;", txt, re.S | re.I)
    if blk is None:
        raise SystemExit(f"set {name} not found")
    lines = [l for l in blk.group(1).splitlines() if l.strip() and not l.lstrip().startswith("*")]
    out = {}
    for l in lines:
        m = re.fullmatch(r"\s*(\w+)\s*\.\s*(\w+)\s*", l)
        if m is None:
            raise SystemExit(f"set {name}: a line not of the form 'GEO . MS': {l!r}")
        if m.group(1) in out:
            raise SystemExit(f"set {name}: {m.group(1)} mapped twice")
        out[m.group(1)] = m.group(2)
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--gams", type=Path, default=GAMS)
    ap.add_argument("--raw", type=Path, help="a local copy of the raw set's capri/ folder (default: downloaded)")
    a = ap.parse_args()
    gd = a.gams / "pol_input" / "greendeal"
    # the three GDX files of pol_input/greendeal on the raw set (tools/lib/raw_set.records, as _gdx.read_symbol reads
    # them; until 9 December 2026 read from the GAMS tree with GAMS's GDX library)
    from raw_set import records
    src = "gams/pol_input/greendeal"
    land = {ms: v for ms, v in records(f"{src}/landscape_targets", "p_landscapeTargets", raw=a.raw)}
    org = records(f"{src}/organic_targets", "p_organicTargetMS", raw=a.raw)
    uaa = {ms: v for ms, v in records(f"{src}/organic_targets_uaa", "p_organicTargetUAA", raw=a.raw)}
    unknown = sorted({lt for _, lt, _ in org} - set(ORGANIC_COLS))
    if unknown:
        raise SystemExit(f"p_organicTargetMS has land types {unknown} the file has no column for")
    ms = sorted(set(land) | {m for m, _, _ in org} | set(uaa))

    lt = pd.DataFrame({"landscape_pp": pd.Series(land, dtype=float)}).reindex(ms)
    lt.index.name = "member_state"
    lt.to_csv(OUT / "landscape_targets_ms.csv")

    ot = pd.DataFrame(index=pd.Index(ms, name="member_state"), columns=[*ORGANIC_COLS.values(), "uaa_pp"], dtype=float)
    for m, t, v in org:
        ot.at[m, ORGANIC_COLS[t]] = v
    for m, v in uaa.items():
        ot.at[m, "uaa_pp"] = v
    ot.to_csv(OUT / "organic_targets_ms.csv")
    # the crop groups' classes: CAPRI's crops_to_ngrp set (NMINREST off: J0000 . GRAS)
    txt = (gd / "load_organic_targets.gms").read_text(errors="ignore")
    blk = re.search(r"set crops_to_ngrp\(EUROSTAT_crops, NGRP\)[^/]*/(.*?)/;", txt, re.S | re.I).group(1)
    blk = "\n".join(l for l in blk.splitlines() if not l.lstrip().startswith("*")
                    and not re.match(r"\s*\$if\s+%NMINREST%\s*==\s*on", l, re.I))
    blk = re.sub(r"\$if\s+not\s+%NMINREST%\s*==\s*on", "", blk, flags=re.I)
    rows = []
    for cls, body in re.findall(r"(ARA|J0000|PECR)\s*\.\s*(\([^)]*\)|\w+)", blk):
        for g in re.findall(r"\w+", body):
            rows.append((g.upper(), ORGANIC_COLS[cls]))
    rows.append(("VEGE", "uaa_pp"))
    ng = pd.DataFrame(rows, columns=["ngrp", "target"]).drop_duplicates()
    if ng.ngrp.duplicated().any():
        raise SystemExit(f"a crop group in two classes: {sorted(ng.ngrp[ng.ngrp.duplicated()])}")
    ng.sort_values("ngrp").to_csv(OUT / "organic_ngrp_class.csv", index=False)
    print(f"organic_ngrp_class.csv: {len(ng)} crop groups")

    # CAPRI's maps from the files' Eurostat codes to its member states: only these geo codes reach a region
    land_map = _geo_to_ms(gd / "load_landscape_targets.gms", "geo_to_ms_landscape")
    org_map = _geo_to_ms(txt, "geo_to_ms")
    geo = pd.DataFrame({"landscape_ms": pd.Series(land_map, dtype=object), "organic_ms": pd.Series(org_map, dtype=object)})
    geo.index.name = "geo"
    geo.sort_index().to_csv(OUT / "greendeal_geo_to_ms.csv")
    unmapped = sorted(set(ms) - set(land_map) - set(org_map))
    print(f"greendeal_geo_to_ms.csv: {len(geo)} geo codes; the targets' codes no map reaches: {unmapped}")
    print(f"landscape_targets_ms.csv: {lt.landscape_pp.notna().sum()} of {len(ms)} member states; "
          f"organic_targets_ms.csv: {ot.notna().all(axis=1).sum()} complete rows")


if __name__ == "__main__":
    main()
