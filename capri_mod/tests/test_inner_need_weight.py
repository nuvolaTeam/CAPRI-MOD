"""The standalone inner fertiliser model's group need follows its crops' own need (KNOWN_ISSUES K241): CAPRI's NUTNED_
sums each crop's level x its own need over the group (supply/supply_model.gms l. 1094-1108), so a group's need per ha
moves with its composition; at the priors' composition it is the group's distributed need at the priors."""
from pathlib import Path

import pytest

DATA_DIR = Path(__file__).resolve().parents[2] / "capri_data"


@pytest.fixture(scope="module")
def inner():
    from capri_mod.fert.inner_fert_dist import InnerFertDist
    return InnerFertDist(str(DATA_DIR))


def test_the_group_need_follows_its_crops(inner):
    reg = "AT330000"
    sh = inner.crop_shares(reg)
    oafc = [c for c, d in sh.items() if "OAFC" in d and c not in ("FALL", "VSET")]
    assert oafc and sh["FALL"] == {"OAFC": 1.0}
    base = {"SWHE": 20.0, "FALL": 2.0, oafc[0]: 5.0}
    need = {"SWHE": 150.0, "FALL": 0.0, oafc[0]: 100.0}            # kg N per ha; fallow none (K185)
    e = {"MINE": 0.9, "EXCR": 0.6, "CRES": 0.75}
    w_base = inner.base_need_weight(reg, inner.group_areas(reg, base), e)
    # at the priors' composition: the base weights
    w0 = inner.crop_need_weight(reg, base, base, need, e, None, w_base)
    assert w0 == pytest.approx(w_base, rel=1e-12)
    # more fallow in OAFC: the group's need unchanged (the fallow adds none), where the prior per ha would add it
    moved = dict(base, FALL=4.0)
    w_old = inner.base_need_weight(reg, inner.group_areas(reg, moved), e)
    w1 = inner.crop_need_weight(reg, moved, base, need, e, None, w_old)
    assert w1["OAFC"] == pytest.approx(w_base["OAFC"], rel=1e-12) and w_old["OAFC"] > w_base["OAFC"]
    # a crop's need factor scales its own part
    w2 = inner.crop_need_weight(reg, base, base, need, e, {"SWHE": 1.1}, w_base)
    assert w2["WHEA"] == pytest.approx(1.1 * w_base["WHEA"], rel=1e-12)
    assert w2["OAFC"] == pytest.approx(w_base["OAFC"], rel=1e-12)


def test_allocate_takes_the_crops_need_only_with_the_mode_areas(inner):
    reg = "AT330000"
    crops = {"SWHE": 20.0, "FALL": 2.0}
    need = {"SWHE": 150.0, "FALL": 0.0}
    a = inner.allocate(reg, crops, 2000.0, 500.0, 100.0, 0.75)
    b = inner.allocate(reg, crops, 2000.0, 500.0, 100.0, 0.75, crop_need=need)        # no mode areas: unchanged
    assert a is not None and b is not None and a["per_ha"] == b["per_ha"]
    c = inner.allocate(reg, crops, 2000.0, 500.0, 100.0, 0.75, crop_need=need, mode_crop_areas=crops)
    assert c["per_ha"] == pytest.approx(a["per_ha"], rel=1e-9)                       # at the mode composition
