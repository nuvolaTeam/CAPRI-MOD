"""CAPRI's NO3 rows of the supply model in the accounts (KNOWN_ISSUES K189 item 20): NO3RUN_ on the whole runoff
(RunTot = RunHous + RunSurf, supply_model.gms l. 3600-3609), the crops' part of CAPRI's report the surface runoff
(envind/gases.gms l. 696-707), the housing runoff the animals' (l. 751-752)."""
from pathlib import Path

import pytest
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]


def test_no3run_takes_the_whole_runoff_and_the_crops_the_surface_runoff():
    from capri_mod.supply.equations.supply_model.air_water import NO3RUN_
    from capri_mod.environmental.equations.gases import EMISCALC_N2OLEA_run
    terms = [(100.0, 0.02, 0.3, 0.0, 0.01), (50.0, 0.04, 0.25, 0.0, 0.005)]     # (N, RunSurf, GasRunTot, agg, RunHous)
    row = NO3RUN_(1000.0, 0.03, [(n, rs + rh) for n, rs, _g, _a, rh in terms])
    crops = EMISCALC_N2OLEA_run(1000.0, 0.03, [(n, rs, g) for n, rs, g, *_ in terms])
    assert row["min_run"] == crops["min_run"] == pytest.approx(30.0)
    assert crops["man_run"] == pytest.approx(100 * 0.02 + 50 * 0.04)
    assert row["man_run"] - crops["man_run"] == pytest.approx(100 * 0.01 + 50 * 0.005)   # the housing runoff


@pytest.fixture(scope="module")
def env():
    from capri_mod.data.loaders import load_all_data
    from capri_mod.environmental.environmental_module import EnvironmentalModule
    return EnvironmentalModule(load_all_data(DATA_DIR))


def test_the_accounts_no3_rows(env):
    """The leaching account's NO3RUN_ = the crops' runoff + the animals' housing runoff (sum_a N_a RunHous_a, the
    cascade's), NO3LEA_ the leaching components; AMMOAGG_ reads the five-element tuples."""
    from capri_mod.supply.equations.supply_model import n_flow as _nf
    reg = "DE210000"
    acts = {"DCOW": 50.0, "PIGF": 300.0, "SWHE": 100.0, "MAIF": 50.0}
    nb = env.compute_nitrogen_balance(acts, env.data["yields"].loc[reg], reg)
    lea = env.leaching(reg, acts, nb, None)
    assert lea is not None
    comp = lea["components"]
    an = env._leach_animals(reg, acts, env._option_shares(None), env._winter_cover_now(reg, None)[0], initial=True)
    assert an and all(len(t) == 5 for t in an)
    housing = sum(n * rh for n, _rs, _g, _a, rh in an)
    assert housing > 0
    assert lea["no3_run"] == pytest.approx(comp["min_run"] + comp["man_run"] + housing, rel=1e-12)
    assert lea["no3_lea"] == pytest.approx(sum(v for k, v in comp.items() if k.endswith("_lea")), rel=1e-12)
    assert _nf.AMMOAGG_(an) == pytest.approx(_nf.AMMOAGG_([t[:4] for t in an]), rel=1e-15)
