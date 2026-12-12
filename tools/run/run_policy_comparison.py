#!/usr/bin/env python3
"""Compare a policy scenario against the baseline, EU-wide.

Why this exists as a tool
-------------------------
The Farm-to-Fork numbers reported in this project were for a long time computed
on the FIRST 30 REGIONS in index order - overwhelmingly German and Austrian.
CAPRI's published figures are EU-wide, and permanent crops are marginal in that
sample: Europe's olives, vines and citrus are in Spain, Italy, Greece and
Portugal, none of which were included. A convenience subset became the basis of
a published comparison, exactly as `max_outer_iter=1` once did.

So the comparison lives here, it runs every region by default, and it runs to
convergence. If a subset is ever wanted, it has to be asked for explicitly.

Usage
-----
    python tools/run/run_policy_comparison.py                          # Farm-to-Fork (its scenario folder)
    python tools/run/run_policy_comparison.py --scenario NAME          # another scenario folder
    python tools/run/run_policy_comparison.py --regions 30             # explicit subset, flagged

The scenario is a folder of capri_data/scenarios; until 3 November 2026 the script built its own
Farm-to-Fork from four instruments (pesticides -50%, organic 25%, set-aside 10% of UAA, the nutrient target), which was
not JRC121368's scenario (the project lead's decision: removed, the script uses the folder).
"""

from __future__ import annotations

import os as _os
# one BLAS / OpenMP thread per process unless the environment sets more (capri_mod/__init__.py THREAD_LIMITS),
# before pandas imports NumPy
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    _os.environ.setdefault(_v, "1")
import argparse
import sys
import time
from pathlib import Path

import pandas as pd

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

CEREALS = ("SWHE", "DWHE", "BARL", "OATS", "RYEM", "MAIZ", "OCER", "PARI")
OILSEEDS = ("RAPE", "SUNF", "SOYA", "OOIL")
PERMANENT = ("APPL", "OFRU", "CITR", "OLIV", "TABO", "TAGR", "TWIN", "TOMA", "OVEG")
#: published CAPRI results for the full Farm-to-Fork package (JRC121368)
CAPRI_F2F = {"cereals": -15.0, "oilseeds": -15.0, "permanent": -12.0}


def _totals(result) -> pd.Series:
    out: dict = {}
    for _, res in result.get("supply", {}).items():
        for act, val in res.activities.items():
            out[act] = out.get(act, 0.0) + float(val)
    return pd.Series(out)


def _group(series: pd.Series, group) -> float:
    return sum(float(series.get(c, 0.0)) for c in group if c in series.index)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--regions", type=int, default=None,
                    help="limit to the first N regions (NOT recommended; the "
                         "first regions in index order are all German/Austrian "
                         "and contain almost no permanent crops)")
    ap.add_argument("--scenario", default="farm_to_fork_jrc121368", help="a scenario folder (capri_data/scenarios)")
    ap.add_argument("--out", default=None, help="write results to this file too")
    args = ap.parse_args()

    from capri_mod.model import CAPRIModel
    from capri_mod.scenarios import definition as SD

    model = CAPRIModel(data_dir=str(DATA_DIR), verbose=False)
    regions = list(model.data["areas"].index)
    if args.regions:
        regions = regions[:args.regions]
        print(f"WARNING: restricted to {len(regions)} regions — not comparable "
              "with CAPRI's EU-wide published figures")
    else:
        print(f"running all {len(regions)} regions")

    started = time.time()
    base = _totals(model.run(scenario="BASELINE", regions=regions))
    scenario = SD.to_policy_scenario(SD.load(args.scenario))
    shocked = _totals(model.run(custom_scenario=scenario, regions=regions))

    lines = []
    for name, group in (("cereals", CEREALS), ("oilseeds", OILSEEDS),
                        ("permanent", PERMANENT)):
        b, s = _group(base, group), _group(shocked, group)
        if b <= 0:
            continue
        change = (s / b - 1.0) * 100.0
        if args.scenario == "farm_to_fork_jrc121368":   # JRC121368's published figures are Farm-to-Fork's
            capri = CAPRI_F2F[name]
            lines.append(f"{name:10s} {change:+7.2f}%   CAPRI {capri:+.0f}%   "
                         f"ratio {change / capri:4.2f}   base {b:9,.0f} kha")
        else:
            lines.append(f"{name:10s} {change:+7.2f}%   base {b:9,.0f} kha")
    lines.append(f"({len(regions)} regions, {time.time() - started:.0f}s)")

    text = "\n".join(lines)
    print(text)
    if args.out:
        Path(args.out).write_text(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
