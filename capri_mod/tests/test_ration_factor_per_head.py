"""The 2030 ration factors per model head (KNOWN_ISSUES K244; tools/build/build_ration_trajectory_2030.py
per_head_factor): the model's 2030 total of an item (its 2017 ration per head x the factor x its 2030 herd) is CAPRI's
2030 total, whatever a model head counts; where the herd grows as CAPRI's level the factor is the per-animal-produced
one it was."""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]


def _builder():
    sys.path[:0] = [str(ROOT / "tools" / "lib"), str(ROOT / "tools" / "build")]
    spec = importlib.util.spec_from_file_location("brt", ROOT / "tools" / "build" / "build_ration_trajectory_2030.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_the_models_2030_total_is_capris():
    brt = _builder()
    # CAPRI: 100 animals produced in 2017 eating 500 kg each, 90 in 2030 eating 520 kg (totals 50,000 and 46,800 kg)
    v17, t30, l17, l30 = 500.0, 520.0, 100.0, 90.0
    herd17 = 40.0                      # the model's stall places in 2017 (fattening: 0.4 places per animal produced)
    hg = 0.80                          # the model's herd growth (the stall places fall more: faster fattening)
    f = brt.per_head_factor(t30, v17, l30, l17, hg)
    per_head17 = v17 * l17 / herd17    # the model's 2017 ration per head: CAPRI's total over its herd
    assert per_head17 * f * herd17 * hg == pytest.approx(t30 * l30, rel=1e-14)
    # the herd growing as the level: the per-animal-produced factor
    assert brt.per_head_factor(t30, v17, l30, l17, l30 / l17) == pytest.approx(t30 / v17, rel=1e-14)
    # no herd growth known: the same
    assert brt.per_head_factor(t30, v17, l30, l17, None) == pytest.approx(t30 / v17, rel=1e-14)


def test_the_factors_are_used_only_with_the_trajectory_they_were_built_on():
    """The 2030 ration factors per head rest on one trajectory's herd growth (capri_ref_2030): the projection applies
    them with that trajectory only (another capri_ref trajectory stops with a message; a trend projection, captrd,
    keeps its own rations), and the builders take the same name."""
    from capri_mod.projection.projection_module import RATION_FACTOR_TRAJECTORY
    from capri_mod.data.inputs import sim_name
    assert sim_name(RATION_FACTOR_TRAJECTORY, 2030) == "capri_ref_2030" and sim_name(RATION_FACTOR_TRAJECTORY) == "capri_ref_2030"
    assert (DATA_DIR / "scenarios" / sim_name(RATION_FACTOR_TRAJECTORY)).is_dir()
    for f in ("tools/build/build_ration_trajectory_2030.py", "tools/lib/_member_heads.py"):
        assert "RATION_FACTOR_TRAJECTORY" in (ROOT / f).read_text(), f
