"""CAPRI's 2030 PMP terms of its cattle activities and their 2030 levels, per model region, for the model's cattle
members in CAPRI's form (DEP-9's gap G1; plans/dep9/D93_CATTLE_MEMBERS_PLAN.md section 18 in the knowledge base).

CAPRI's PMP quadratic over its cattle activities is diagonal (supply/supply_model.gms QUADRA_, l. 5284-5354: the
diagonal effects p_pmpQuadTechn(r, act, A, A1) with one technology T per animal activity; CAPRI's 2030 p_pmpQuadPact
holds crop groups only). The model holds those activities as members x_m = s_m X + sum_k E_mk z_k of five model
animals (supply/livestock.py); its regional problem takes CAPRI's quadratic 0.5 sum_m q'_m x_m^2 in those coordinates,
T' diag(q') T with T = [s | E] (equations/supply_model/objective.py QUADRA_cattle_members), q'_m the term per model
head: q'_m = q_m (L_m / x_m0)^2, L_m CAPRI's 2030 level, x_m0 = s_m X0 the member's 2030 base herd in model heads.

Written per model region (CAPRI's 250 units, each its own) and CAPRI activity of the four model animals with members:

  DCOW: DCOL, DCOH     BULF: BULL, BULH     HFRS: HEIL, HEIH, HEIR     CALV: CAMF, CAMR, CAFF, CAFR

  q      CAPRI's p_pmpQuadTechn(r, act, "T", "T") of its 2030 calibration (pmppar_21730<CC>defaulta), over
         tools/lib/_money.deflator(2030) (the model's 2017 money, KNOWN_ISSUES K108); CAPRI's unit, 1000 EUR per
         (1000 head of CAPRI's level) squared
  level  CAPRI's LEVL of the activity at 2030 in its 2030 Green Deal reference (res_2_1730greendeal_refdefaulta,
         dataOut(r, "", act, "LEVL", "2030")), the model's 2030 base; 1000 head (animals produced per year for the
         fattening activities, as CAPRI counts them)

An activity without a term or a level is not written; the regional problem keeps the model's earlier form for an
animal any of whose members lacks one (livestock.py).

Inputs, from the raw set nuvolaTeam/capri-mod-raw (a local copy of its capri/ folder with --raw, else downloaded):
  results/baseline/pmppar_21730<CC>defaulta/p_pmpQuadTechn.parquet (each country of the set)
  results/capmod/res_2_1730greendeal_refdefaulta/dataOut.parquet
Output: capri_data/baselines/capri_greendeal_ref/1730/supply/pmp_capri_2030_cattle_members.csv
(region, animal, member, q, level); with --techn the terms of that file (the recipe's: pmp_recipe_2030_cattle_members.csv
with --out, 9 December 2026), the levels CAPRI's 2030 reference's as above

    python tools/build/build_cattle_member_pmp_2030.py [--raw RAW_DIR] [--techn TECHN.parquet --out OUT.csv]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT / "tools" / "lib"))
OUT = (DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "supply"
       / "pmp_capri_2030_cattle_members.csv")
RAW_REPO = "nuvolaTeam/capri-mod-raw"
RAW_REF = "results/capmod/res_2_1730greendeal_refdefaulta/dataOut.parquet"
RAW_PMP = re.compile(r"^capri/(results/baseline/pmppar_21730([A-Z]{2})defaulta/p_pmpQuadTechn\.parquet)$")
#: the model animals with CAPRI's cattle activities as members (capri_data/codes/model_cattle_splits.csv; the dairy
#: split of tools/build/build_dairy_intensity.py)
MEMBERS = {"DCOW": ("DCOL", "DCOH"), "BULF": ("BULL", "BULH"), "HFRS": ("HEIL", "HEIH", "HEIR"),
           "CALV": ("CAMF", "CAMR", "CAFF", "CAFR")}
ACTS = {m for ms in MEMBERS.values() for m in ms}


def raw_file(raw, rel):
    """A file of the raw set's capri/ folder: the local copy's, else downloaded."""
    if raw is not None:
        return Path(raw) / rel
    from huggingface_hub import hf_hub_download
    return Path(hf_hub_download(RAW_REPO, f"capri/{rel}", repo_type="dataset"))


def pmp_files() -> list:
    """The raw set's p_pmpQuadTechn of CAPRI's 2030 calibration, one per country (the manifest's list)."""
    files = json.load(open(ROOT / "tools" / "pipeline" / "capri_raw_manifest.json"))["files"]
    return sorted(m.group(1) for m in (RAW_PMP.match(k) for k in files) if m)


def terms(raw) -> dict:
    """{(CAPRI region, activity): p_pmpQuadTechn(r, act, "T", "T")} of CAPRI's 2030 calibration, CAPRI's money."""
    out = {}
    for rel in pmp_files():
        t = pd.read_parquet(raw_file(raw, rel), columns=["d1", "d2", "d3", "d4", "value"])
        t = t[t.d2.isin(ACTS) & (t.d3 == "T") & (t.d4 == "T")]
        for r, a, v in zip(t.d1, t.d2, t.value):
            out[(str(r), str(a))] = float(v)
    return out


def levels(raw) -> dict:
    """{(CAPRI region, activity): LEVL at 2030} of CAPRI's 2030 Green Deal reference."""
    t = pd.read_parquet(raw_file(raw, RAW_REF))
    cols = list(t.columns)
    d = [c for c in cols if c.startswith("d")]
    t = t[(t[d[1]] == "") & t[d[2]].isin(ACTS) & (t[d[3]] == "LEVL") & (t[d[4]] == "2030")]
    return {(str(r), str(a)): float(v) for r, a, v in zip(t[d[0]], t[d[2]], t["value"])}


def terms_from(techn: Path) -> dict:
    """{(CAPRI region, activity): the "T", "T" term} of a CAPRI-format technology terms file (region, activity, tech1,
    tech2, value: tools/build/build_pmp_recipe.py's recipe_2030_quad_techn.parquet), its money (CAPRI's of 2030)."""
    from _sources_io import read_source
    t = read_source(techn)
    t = t[t.activity.isin(ACTS) & (t.tech1 == "T") & (t.tech2 == "T")]
    return {(str(r), str(a)): float(v) for r, a, v in zip(t.region, t.activity, t.value)}


def build(raw=None, techn: Path | None = None) -> pd.DataFrame:
    import _money
    from _model_regions import model_regions
    money = _money.deflator(2030)
    q, lev = (terms_from(techn) if techn is not None else terms(raw)), levels(raw)
    rows = []
    for r in model_regions():
        for animal, members in MEMBERS.items():
            for m in members:
                qq, L = q.get((r, m)), lev.get((r, m))
                if qq is None or L is None or not (qq > 0 and L > 0):
                    continue
                rows.append({"region": r, "animal": animal, "member": m, "q": qq / money, "level": L})
    return pd.DataFrame(rows, columns=["region", "animal", "member", "q", "level"])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path, default=None, help="a local copy of the raw set's capri/ folder")
    ap.add_argument("--out", type=Path, default=OUT)
    ap.add_argument("--techn", type=Path, default=None,
                    help="the terms of a CAPRI-format technology file in place of CAPRI's pmppar (the recipe's "
                         "recipe_2030_quad_techn.parquet: pmp_recipe_2030_cattle_members.csv, the PMP switch)")
    a = ap.parse_args()
    out = build(a.raw, a.techn)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(a.out, index=False)
    print(f"{a.out}: {len(out)} rows, {out.region.nunique()} regions")


if __name__ == "__main__":
    main()
