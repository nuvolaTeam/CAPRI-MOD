"""The model's codes renamed (capri_data/codes/model_codes_renamed.csv; the cattle aggregates under CAPRI's codes,
27 November 2026, register DEP-9): a run written before the rename is read with the current codes, CAPRI's own BULL
beside BULH kept, a run written after it unchanged."""
import pandas as pd

from capri_mod.data.renamed_codes import current_codes, current_codes_long


def test_an_old_run_takes_the_current_codes():
    old = {"act": ({"BCOW": 1.0, "BULL": 2.0, "SWHE": 3.0},),
           "cattle_split": {"BULL": {"low": 0.3}},
           "members": {"BULL": 4.0, "BULH": 5.0},                       # CAPRI's activities: kept
           "coef": pd.DataFrame({"BCOW.BEEF": [1.0], "BULL.BEEF": [2.0]}, index=["DE110000"]),
           "rows": [("BULL", "AmmAppHE")]}
    new = current_codes(old)
    assert new["act"][0] == {"SCOW": 1.0, "BULF": 2.0, "SWHE": 3.0}
    assert new["cattle_split"] == {"BULF": {"low": 0.3}}
    assert new["members"] == {"BULL": 4.0, "BULH": 5.0}
    assert list(new["coef"].columns) == ["SCOW.BEEF", "BULF.BEEF"]
    assert new["rows"] == [("BULF", "AmmAppHE")]


def test_a_run_after_the_rename_is_unchanged():
    run = {"act": ({"SCOW": 1.0, "BULF": 2.0},), "members": {"BULL": 4.0, "BULH": 5.0}}
    assert current_codes(run) is run


def test_the_stored_rows_by_block():
    rows = pd.DataFrame({"block": ["act", "act", "ammonia", "ammonia"], "region": ["DE110000"] * 4,
                         "dim5": [""] * 4, "cols": ["BCOW", "BULL", "BULL", "BULH"], "rows": ["LEVL"] * 4,
                         "value": [1.0, 2.0, 3.0, 4.0]})
    out = current_codes_long(rows)
    assert list(out["cols"]) == ["SCOW", "BULF", "BULL", "BULH"]
    assert current_codes_long(out) is out
