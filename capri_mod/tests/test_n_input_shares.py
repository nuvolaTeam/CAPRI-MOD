"""CAPRI's input shares of the N to the soil (nminInputSh_, nmanInputSh_; KNOWN_ISSUES K189): the denominator holds the
catch crops' N fixed, p_ghgMiti(CATC, WinterCov, othImpact, BioFix) x v_actLevl(CATC, T) (supply_model.gms
l. 1815-1817, 1847-1849)."""
import pytest

from capri_mod.supply.equations.supply_model import n_surplus as NS


def test_the_input_shares_hold_the_catch_crops_n():
    # mineral N kept 600 t, manure applied 300, residues and deposition 200 at an N2O share 0.01, catch crops 50 t
    den = NS.nminInputSh_den(600.0, 300.0, 200.0, 0.01, 50.0)
    assert den == pytest.approx(600.0 + 300.0 + 200.0 * 0.99 + 50.0)
    assert NS.nminInputSh_den(600.0, 300.0, 200.0, 0.01) == pytest.approx(600.0 + 300.0 + 198.0)   # no catch crops
    assert NS.nminInputSh_(600.0, den) == pytest.approx(600.0 / 1148.0)
    assert NS.nmanInputSh_(300.0, den) == pytest.approx(300.0 / 1148.0)
