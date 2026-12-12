"""CAPRI's residues burned, used for fuel and fed (N2OREGIO) in the residues' N2O (GWPN2OCRO_; KNOWN_ISSUES K189)."""
from pathlib import Path

import pytest

from capri_mod.csvio import read_csv
from capri_mod.supply.equations.supply_model import n2o as N
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]
TABLE = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "crop_residue_use_2030.csv"


def test_the_table_is_capris_n2oregio():
    """envind/gascoeff.gms l. 321-343: CRBU 0.10 in Greece, Spain, Italy, Portugal, 0.0074 in Austria, 0 in the other
    EU-15 member states and Norway, 0.1 in every other member state; CRFU and CRFE 0; every member state of the units."""
    t = read_csv(TABLE, keep_default_na=False).set_index("ms")
    for ms in ("EL000000", "ES000000", "IT000000", "PT000000", "PL000000", "RO000000", "HR000000", "TUR"):
        assert t.at[ms, "crbu"] == pytest.approx(0.1)
    assert t.at["AT000000", "crbu"] == pytest.approx(0.0074)
    for ms in ("BL000000", "DK000000", "DE000000", "FR000000", "IR000000", "NL000000", "SE000000", "FI000000",
               "UK000000", "NO000000"):
        assert t.at[ms, "crbu"] == 0.0
    assert (t.crfu == 0.0).all() and (t.crfe == 0.0).all()
    units = read_csv(DATA_DIR / "codes" / "regional_units.csv", keep_default_na=False)
    assert set(units.capri_ms) <= set(t.index)


def test_the_residues_n2o_takes_the_share_returned_to_the_soil():
    """GWPN2OCRO_ x (1 - CRBU - CRFU - CRFE): at CAPRI's 2030 reference the accounts' residue N2O of ES130000 was
    0.2304 kt N2O without it against CAPRI's reported 0.207 (x 0.9: 0.2074); of IR020000 equal (factor 1)."""
    assert N.N2OREGIO_factor(0.1, 0.0, 0.0) == pytest.approx(0.9)
    f = N.N2OREGIO_factor(0.1, 0.0, 0.0)
    assert N.GWPN2OCRO_(10.0, 0.01, 298.0, f) == pytest.approx(0.9 * N.GWPN2OCRO_(10.0, 0.01, 298.0))
    assert N.GWPN2OCRO_(10.0, 0.01, 298.0) == pytest.approx(10.0 * 0.01 * 44 / 28 * 298.0, rel=1e-3)
