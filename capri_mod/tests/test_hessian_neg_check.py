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
    # NL's 20-unit Green Deal Hessian of 29 November 2026: WHEP's row a fixed share of MILK's, its own entry negative
    h = _h([("MILK", "MILK", 1018.87104), ("MILK", "WHEP", -0.02837), ("WHEP", "MILK", 10.21311),
            ("WHEP", "WHEP", -0.000284), ("FEEDBLK:FCER", "FEEDBLK:FCER", -3.0), ("SWHE", "SWHE", 40.0)])
    p_hessNQSupp_NEG_abort({"NL": h}, set(DairyMixin.DAIRY_TRADED.values()))


def test_a_negative_own_price_effect_of_a_farm_product_stops_the_run():
    h = _h([("MILK", "MILK", 1018.9), ("SWHE", "SWHE", -1e-9), ("YANI:cows", "YANI:cows", 2.0)])
    with pytest.raises(RuntimeError, match="NL SWHE"):
        p_hessNQSupp_NEG_abort({"NL": h}, set(DairyMixin.DAIRY_TRADED.values()))


def test_p_netPutElas_capri_formulas():
    """CAPRI's point elasticities of one price experiment (pricescen/reporting.gms l. 82-113): (scen / base - 1) x 100 /
    %priceShockPercent%; young animals over the mean of supply and use ((net + 2 use) / 2); 0 where the base or the
    experiment has none, and at |.| <= 0.001."""
    from capri_mod.coupling.hessian import p_netPutElas
    base = pd.DataFrame({"SWHE": [100.0, 50.0], "RAPE": [10.0, 0.0], "YANI:cows": [-4.0, 2.0]}, index=["AT", "DE"])
    scen = pd.DataFrame({"SWHE": [102.0, 50.00004], "RAPE": [9.9, 1.0], "YANI:cows": [-3.0, 2.1]}, index=["AT", "DE"])
    use = pd.DataFrame({"YANI:cows": [10.0, 0.0]}, index=["AT", "DE"])
    el = p_netPutElas(scen, base, 0.01, use)
    assert el.at["AT", "SWHE"] == pytest.approx(2.0)
    assert el.at["DE", "SWHE"] == 0.0                     # 8e-5 below CAPRI's 0.001
    assert el.at["AT", "RAPE"] == pytest.approx(-1.0)
    assert el.at["DE", "RAPE"] == 0.0                     # no base net put
    # net -4, use 10: supply 6, the mean of supply and use (-4 + 20) / 2 = 8; +1 over 8 per 1%
    assert el.at["AT", "YANI:cows"] == pytest.approx(1.0 / 8.0 / 0.01)
    assert el.at["DE", "YANI:cows"] == pytest.approx(0.1 / 1.0 / 0.01)


def test_p_hessNqSupp_yieldElas_capri_term():
    """CAPRI's yield term on the Hessian's diagonal (calibrate_supply.gms l. 446-455): p_yieldElas x production per
    unit of the price ratio; durum in wheat's row with half the wheat price's change (arm/set_prices.gms l. 57-61); at a
    state whose price is 1.25 x the reference, the term per unit of the ratio is divided by 1.25."""
    from capri_mod.coupling.hessian import p_hessNqSupp_yieldElas
    own = {"SWHE": pd.Series({"AT": 1000.0}), "DWHE": pd.Series({"AT": 100.0}), "RAPE": pd.Series({"AT": 200.0}),
           "PULS": pd.Series({"AT": 50.0})}
    ye = {"SWHE": 0.3, "DWHE": 0.3, "RAPE": 0.2}
    follows = {"SWHE": ("SWHE", 1.0), "DWHE": ("SWHE", 0.5), "RAPE": ("RAPE", 1.0), "PULS": ("PULS", 1.0)}
    t = p_hessNqSupp_yieldElas(own, ye, follows, {"SWHE": 1.0, "RAPE": 1.25})
    assert t[("AT", "SWHE")] == pytest.approx(0.3 * 1000.0 + 0.3 * 0.5 * 100.0)
    assert t[("AT", "RAPE")] == pytest.approx(0.2 * 200.0 / 1.25)
    assert ("AT", "PULS") not in t                        # no yield elasticity: no term
