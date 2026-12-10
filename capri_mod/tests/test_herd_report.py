"""The results' herd in stall places (capri_mod/supply/herd.py): CAPRI's HERD = LEVL x DAYS / 365 (capreg.gms l. 1925),
from CAPRI's days of the year (supply/animal_days_<year>.csv, tools/build/build_animal_days.py)."""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest

from capri_mod.supply.herd import DATA_HERD, animal_days, herd_report, model_animal_members

ROOT = Path(__file__).resolve().parents[2]
CAPREG_Y = ROOT / "capri_data" / "sources" / "raw" / "capri" / "results" / "capreg" / "capreg_y_2017.parquet"


def test_DATA_HERD_sums_level_times_days_and_stops_without_days():
    assert DATA_HERD({"BULL": 10.0, "BULH": 4.0}, {"BULL": 73.0, "BULH": 365.0}, ("BULL", "BULH")) == pytest.approx(6.0)
    assert DATA_HERD({"BULL": 0.0}, {}, ("BULL",)) == 0.0                     # no level: no days needed
    assert DATA_HERD({"BULL": 1.0}, {}, ("BULL",)) is None                    # a level without days


def test_herd_report_from_members_one_activity_animals_and_equal_days():
    members = {"DCOW": ("DCOL", "DCOH"), "BULF": ("BULL", "BULH"), "SOWS": ("SOWS",)}
    days = {"DCOL": 365.0, "DCOH": 365.0, "BULL": 182.5, "BULH": 365.0, "SOWS": 365.0}
    acts = pd.Series({"DCOW": 7.0, "BULF": 6.0, "SOWS": 2.0, "SWHE": 9.0})
    herd, mh = herd_report("XX000000", acts, {("BULF", "BULL"): 4.0, ("BULF", "BULH"): 2.0}, days, members)
    assert herd == pytest.approx({"DCOW": 7.0, "BULF": 4.0, "SOWS": 2.0})
    assert mh == pytest.approx({"BULL": 2.0, "BULH": 2.0})
    # without the members' levels: DCOW's days are equal, BULF's differ (the split is not known: not reported)
    herd, mh = herd_report("XX000000", acts, None, days, members)
    assert herd == pytest.approx({"DCOW": 7.0, "SOWS": 2.0}) and mh == {}


@pytest.mark.skipif(not CAPREG_Y.exists(), reason="CAPREG's 2017 extract (capri_data/sources) not present")
def test_herd_report_gives_capregs_2017_herds():
    """At CAPREG's 2017 levels per activity, the report with the base year's days input is CAPREG's own HERD, every
    regional unit's animal activity and model animal (CAPRI's herd aggregates are the sums: aggreg_res_data.gms
    l. 135-136)."""
    y = pd.read_parquet(CAPREG_Y)
    days = animal_days(2017)
    members = model_animal_members()
    levl = y[y["item"] == "LEVL"].set_index(["region", "activity"])["value"]
    capreg = y[y["item"] == "HERD"].set_index(["region", "activity"])["value"]
    n_member, n_animal = 0, 0
    for reg, D in days.items():
        lv = {a: float(levl.get((reg, a), 0.0)) for ms in members.values() for a in ms}
        acts = pd.Series({an: sum(lv[a] for a in ms) for an, ms in members.items()})
        ml = {(an, a): lv[a] for an, ms in members.items() if len(ms) > 1 for a in ms if lv[a]}
        herd, mh = herd_report(reg, acts, ml, D, members)
        for a, h in mh.items():
            assert h == pytest.approx(float(capreg[(reg, a)]), rel=1e-8, abs=1e-9), (reg, a)
            n_member += 1
        for an, ms in members.items():
            want = sum(float(capreg.get((reg, a), 0.0)) for a in ms)
            if acts[an]:
                assert herd[an] == pytest.approx(want, rel=1e-8, abs=1e-9), (reg, an)
                n_animal += 1
    assert n_member > 2000 and n_animal > 2000
