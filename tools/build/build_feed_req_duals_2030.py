r"""CAPRI's 2030 values of the animals' energy and protein requirements (KNOWN_ISSUES K243): the requirement duals of its
2030 reference (the Green Deal group's baseline, the model's 2030 base), per unit of the nutrient, the check of the
feed rations' calibration (capri_mod/feed/ration.py, supply.feed_ration_duals "capri": CAPRI's rule, supply/prep_cal.gms
l. 195-243, the duals that price the two free feeds at cost; capri_mod/tests/test_feed_ration_duals.py). Not a model
input.

CAPRI reports per activity the requirement's value per head (reports/margcr.gms l. 36-48):

    D_ENNE = p_animReq(r, a, A, "ENNE") x p_animProdDays(r, a, A) x REQSE_.M(r, a, A, "ENNE") / v_actLevl(r, a, A)

(D_CRPR the same for crude protein; D_ENNE and D_CRPR take REQSE_ alone: REQM_TO_D, global/fromimpact/sets.gms l.
4486-4488, maps ENNE and CRPR, REQMSE, to them and REQSN_'s rows to the other D_ items). Per unit of the nutrient, the value is the row's dual per head:

    lam_q = D_q / (p_animReq(q) x p_animProdDays)          (EUR per energy unit, EUR per kg crude protein)

per CAPRI activity (a cattle member, CAPRI's own activity: DCOL, DCOH, BULL, BULH, HEIL, HEIH, HEIR, CAMF, CAMR, CAFF,
CAFR) and per model animal, its CAPRI activities' value over their requirement, LEVL-weighted:

    lam_q(animal) = sum_a LEVL_a D_q,a / sum_a LEVL_a p_animReq_a(q) p_animProdDays_a

(the model animals of tools/build/build_feed_ration.CAPRI_TO_MODEL; the members of chain_ration_members_2030.csv).
In the model's 2017 money: over CAPRI's inflation to 2030 (tools/lib/_money, as the feed slopes of
build_feed_ration.py). D_ENNE and D_CRPR are the reference run's: they are the duals of CAPRI's REQSE_ rows at the
model's 2030 base (CAPRI's rations of the same run are the model's 2030 rations, capri_ref_ration_2030.csv). REQSE_ is
an equality, so a dual may be negative (Norway's energy, the United Kingdom's protein: the reference run's FCER and FPRO
unit values there are not sim_ini_21730's, and the duals price them at cost).

Inputs, from the raw set nuvolaTeam/capri-mod-raw (huggingface_hub, its own token file, never printed; --raw a local
copy of its capri/ folder):
- results/capmod/res_2_1730greendeal_refdefaulta/dataOut.parquet: D_ENNE, D_CRPR and LEVL per activity at 2030;
- results/simini/sim_ini_21730/p_animReq.parquet, p_animProdDays.parquet: the requirements per day ("T") and the days.

Output: capri_data/validation/greendeal_2030/capri_ref_req_duals_2030.csv
    region, animal, member, lam_enne, lam_crpr, d_enne, d_crpr, req_enne, req_crpr, levl
(member "" for the model animal; lam in the model's 2017 money per unit; d in CAPRI's 2030 money per head; req per
head and year; levl CAPRI's 2030 level, the animal's the sum of its activities').

    python tools/build/build_feed_req_duals_2030.py [--raw RAW_DIR]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path[:0] = [str(ROOT), str(ROOT / "tools" / "lib"), str(ROOT / "tools" / "build")]
from capri_mod.csvio import read_csv  # noqa: E402  (exact float reads)
import _money  # noqa: E402
from _model_regions import region_to_capri  # noqa: E402
from build_feed_ration import CAPRI_TO_MODEL  # noqa: E402

TRAJ = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "trajectories"
OUT = DATA_DIR / "validation" / "greendeal_2030" / "capri_ref_req_duals_2030.csv"
RAW_REPO = "nuvolaTeam/capri-mod-raw"
RAW_REF = "results/capmod/res_2_1730greendeal_refdefaulta/dataOut.parquet"
RAW_REQ = "results/simini/sim_ini_21730/p_animReq.parquet"
RAW_DAYS = "results/simini/sim_ini_21730/p_animProdDays.parquet"
NUTS = ("ENNE", "CRPR")


def raw_file(raw, rel: str) -> Path:
    if raw is not None:
        return Path(raw) / rel
    from huggingface_hub import hf_hub_download
    return Path(hf_hub_download(RAW_REPO, f"capri/{rel}", repo_type="dataset"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path)
    a = ap.parse_args()
    members = read_csv(TRAJ / "chain_ration_members_2030.csv", keep_default_na=False)
    acts_of = {an: sorted(set(g.member)) for an, g in members.groupby("animal")}
    for c, an in CAPRI_TO_MODEL.items():
        if an not in acts_of:
            acts_of.setdefault(an, []).append(c)
    acts_of = {an: sorted(set(v)) for an, v in acts_of.items()}
    all_acts = sorted({x for v in acts_of.values() for x in v})
    to_c = region_to_capri()
    capri_regs = sorted(set(to_c.values()))
    g = pd.read_parquet(raw_file(a.raw, RAW_REF), columns=["d1", "d2", "d3", "d4", "d5", "value"])
    g = g[g.d1.isin(capri_regs) & (g.d2 == "") & g.d3.isin(all_acts) & g.d4.isin(["D_ENNE", "D_CRPR", "LEVL"])
          & (g.d5 == "2030")]
    D = {(r, x, i): float(v) for r, x, i, v in zip(g.d1, g.d3, g.d4, g.value)}
    q = pd.read_parquet(raw_file(a.raw, RAW_REQ))
    q = q[q.d1.isin(capri_regs) & q.d2.isin(all_acts) & (q.d3 == "T") & q.d4.isin(NUTS)]
    req = {(r, x, n): float(v) for r, x, n, v in zip(q.d1, q.d2, q.d4, q.value)}
    dd = pd.read_parquet(raw_file(a.raw, RAW_DAYS))
    dd = dd[dd.d1.isin(capri_regs) & dd.d2.isin(all_acts) & (dd.d3 == "T")]
    days = {(r, x): float(v) for r, x, v in zip(dd.d1, dd.d2, dd.value)}
    money = _money.deflator(2030)
    rows = []
    for reg, c in sorted(to_c.items()):
        for an, acts in sorted(acts_of.items()):
            num = {n: 0.0 for n in NUTS}
            den = {n: 0.0 for n in NUTS}
            lev_an = 0.0
            for x in acts:
                lv = D.get((c, x, "LEVL"), 0.0)
                d_ = {n: D.get((c, x, "D_" + n)) for n in NUTS}
                r_ = {n: req.get((c, x, n), 0.0) * days.get((c, x), 0.0) for n in NUTS}
                if not lv > 0 or any(d_[n] is None for n in NUTS) or not all(r_[n] > 0 for n in NUTS):
                    continue
                lev_an += lv
                for n in NUTS:
                    num[n] += lv * d_[n]
                    den[n] += lv * r_[n]
                if len(acts) > 1:
                    rows.append((reg, an, x, repr(d_["ENNE"] / r_["ENNE"] / money), repr(d_["CRPR"] / r_["CRPR"] / money),
                                 repr(d_["ENNE"]), repr(d_["CRPR"]), repr(r_["ENNE"]), repr(r_["CRPR"]), repr(lv)))
            if lev_an > 0:
                rows.append((reg, an, "", repr(num["ENNE"] / den["ENNE"] / money), repr(num["CRPR"] / den["CRPR"] / money),
                             repr(num["ENNE"] / lev_an), repr(num["CRPR"] / lev_an), repr(den["ENNE"] / lev_an),
                             repr(den["CRPR"] / lev_an), repr(lev_an)))
    out = pd.DataFrame(rows, columns=["region", "animal", "member", "lam_enne", "lam_crpr", "d_enne", "d_crpr",
                                      "req_enne", "req_crpr", "levl"]).sort_values(["region", "animal", "member"])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(OUT, index=False, lineterminator="\n")
    print(f"{OUT.relative_to(ROOT)}: {out.region.nunique()} regions, {int((out.member == '').sum())} animals, "
          f"{int((out.member != '').sum())} members; negative duals: energy {int((out.lam_enne.astype(float) < 0).sum())}, "
          f"protein {int((out.lam_crpr.astype(float) < 0).sum())}")


if __name__ == "__main__":
    main()
