"""CAPRI's abort on negative own-price effects in the market supply Hessian (supply/calibrate_supply.gms l. 482-497;
capri_mod/coupling/hessian.py p_hessNQSupp_NEG_abort), on the cached Hessians' shapes."""
import pandas as pd
import pytest

from capri_mod.coupling.hessian import p_hessNQSupp_NEG_abort
from capri_mod.market.dairy import DairyMixin


def _h(entries):
    t = pd.DataFrame(entries, columns=["x", "y", "dq"])
    return t.pivot(index="x", columns="y", values="dq").fillna(0.0)


def test_dairy_rows_derived_from_milk_and_feed_rows_are_not_checked():
    # NL's 20-unit Green Deal Hessian of 29 November 2026: WHEY's row a fixed share of MILK's, its own entry negative
    h = _h([("MILK", "MILK", 1018.87104), ("MILK", "WHEY", -0.02837), ("WHEY", "MILK", 10.21311),
            ("WHEY", "WHEY", -0.000284), ("FEEDBLK:FCER", "FEEDBLK:FCER", -3.0), ("SWHE", "SWHE", 40.0)])
    p_hessNQSupp_NEG_abort({"NL": h}, set(DairyMixin.DAIRY_TRADED.values()))


def test_a_negative_own_price_effect_of_a_farm_product_stops_the_run():
    h = _h([("MILK", "MILK", 1018.9), ("SWHE", "SWHE", -1e-9), ("YANI:cows", "YANI:cows", 2.0)])
    with pytest.raises(RuntimeError, match="NL SWHE"):
        p_hessNQSupp_NEG_abort({"NL": h}, set(DairyMixin.DAIRY_TRADED.values()))
