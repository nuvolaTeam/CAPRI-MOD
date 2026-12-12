"""CAPRI's PSHW (ManureNPK_.M) as the regional NLP's manure value and the manure trade columns' reduced costs at CAPRI's
2030 calibration point (capri_mod/supply/regional_nlp/response.py manure_values; tools/build/build_manure_pool_market.py
open_export, open_import; KNOWN_ISSUES K250, K251)."""
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]
MPM = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "manure_pool_market_2030.csv"


@pytest.fixture(scope="module")
def model():
    from capri_mod.model import CAPRIModel
    return CAPRIModel(data_dir=str(DATA_DIR), verbose=False)


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_the_manure_value_is_capris_manurenpk_m_and_the_export_opens_at_capris_reduced_cost(model):
    """At the 2030 calibration point (the baseline's first round, CAPRI's prices) each region's manure N value is CAPRI's
    calibration dual p_dualValueManureCal (CAPRI's ManureNPK_.M) to 0.2%: DE210000, whose manure enters NUTNED_ through
    the endogenous availability factor, and PL410000, an exporter. The value is the export column's first-order value
    but its own cost (CAPRI's identity, ManureNPK_.M = P - cs0 - cs1 e + rc, which CAPRI's dumps hold to 0.1 EUR per
    t), so the export's reduced cost is its own cost plus the value: DE210000, which does not export at calibration,
    opens its exports at CAPRI's reduced cost MAX(10, P - v) - (P - v) (600.5 EUR per t of 2030, 470 in the model's
    money), PL410000's exports are at their calibrated margin (0). Until 3 December 2026 the value was the EXCR pool
    row's dual alone (577 against CAPRI's 463 in DE210000) and the opening cost counted the dual twice (933)."""
    from capri_mod.data.inputs import trajectories_dir
    from capri_mod.projection import BaselineTrajectory, ProjectionModule
    traj = BaselineTrajectory.from_file(str(DATA_DIR / "scenarios" / "capri_ref_2030"))
    pmod = ProjectionModule(model, traj, capri_prices_dir=str(trajectories_dir(DATA_DIR, 2030)))
    regs = ["DE210000", "PL410000"]
    pmod.run(years=[2030], regions=regs, max_outer_iter=1)
    pm = getattr(pmod, "_last_projected_model", None) or model
    t = pd.read_csv(MPM, float_precision="round_trip").set_index(["region", "fout"])
    for r in regs:
        mo = pm.supply_module._models[r]
        cap = t.loc[(r, "MANN")]
        v = float(mo.res.manure_value["N"])
        assert v == pytest.approx(float(cap.dual_cal), rel=2e-3), (r, v, float(cap.dual_cal))
        je = int(mo.ev.pool_cols[0])
        rce = float(mo.res.nlp_rc[je])
        if float(cap.base_export_kt) > 0:
            assert abs(rce) < 1e-6, (r, rce)
        else:
            money = float(cap.dual_cal_eur_t) / (1000.0 * float(cap.dual_cal))
            gap = 0.5 - float(cap.dual_cal_eur_t)                       # CAPRI's P - v at calibration, EUR per t
            assert rce == pytest.approx(float(cap.open_export) + v, rel=1e-6, abs=1e-9)
            assert rce * 1000.0 * money == pytest.approx(max(10.0, gap) - gap, rel=2e-3), (r, rce)


def test_with_capris_trade_constants_the_pool_test_is_capris_stop_rule():
    """With CAPRI's trade cost constants (outer_loop.manure_pool_trade_consts "capri") the pool market's test is CAPRI's
    stop rule alone, the changes of its plan and of the regions' trade (capmod.gms l. 1369): CAPRI does not test the
    EU's sum of the supply models' net trade (its TOP losf, a report: 2.0-3.1 Mt N over the 9 steps of the project
    lead's Farm-to-Fork attempt in CAPRI); the model's own constants ("solution") keep the EU's conservation in the
    test. KNOWN_ISSUES K250."""
    from capri_mod.coupling.manure import pool_test
    assert pool_test(0.01, 0.30, "capri", "capri") == 0.01
    assert pool_test(0.01, 0.30, "capri", "solution") == 0.30
    assert pool_test(0.40, 0.30, "capri", "solution") == 0.40
    assert pool_test(0.01, 0.30, "schedules", "capri") == 0.30
    assert np.isfinite(pool_test(0.0, 0.0, "capri", "capri"))
