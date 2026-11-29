"""CAPRI's soil erosion by water (capri_mod/environmental/equations/soil_erosion.py; reports/soil_erosion.gms): the RUSLE
soil loss per crop, the region's mean and total, and the carbon it carries, by hand on a small region; the factors'
files as tools/build/build_soil_erosion_factors.py writes them. The port reproduces CAPRI's 2030 reference and Green Deal
results to 1e-15 (tools/check/check_soil_erosion.py, with CAPRI's result files)."""
import pytest

from capri_mod.environmental.equations import soil_erosion as E


def test_a_regions_soil_loss_by_hand():
    """Wheat (arable: tillage and residues, catch crops), fallow (the summer cover) and intensive grassland (C = Cc, 4%
    carbon): SLOS = Cc x Cm x Ccov x KLSRP x 1000; the region's mean over the crops with a loss, its total on every crop's
    area (vineyards without factors at the mean), the carbon at 2% and 4%."""
    lv = {"SWHE": 100.0, "FALL": 10.0, "GRAI": 50.0, "TWIN": 5.0}
    kl = {"SWHE": 2.0, "FALL": 3.0, "GRAI": 1.5}
    cc = {"SWHE": 0.2, "FALL": 0.5, "GRAI": 0.09, "TWIN": 0.3}
    cm = {"ctillage": 0.9, "ccover": 0.8, "cresidues": 0.95, "csummercover": 0.2}
    r = E.soil_erosion(lv, 20.0, kl, cc, cm)
    cov = 1.0 * (1 - 20.0 / 100.0) + 0.8 * 20.0 / 100.0                 # catch crops on 20% of the arable crops
    sw = 0.2 * (0.9 * 0.95) * cov * 2.0 * 1000.0
    fa = 0.5 * max(0.2, 0.9 * 0.8 * 0.95 * 0.2) * 1.0 * 3.0 * 1000.0
    gr = 0.09 * 1.0 * 1.0 * 1.5 * 1000.0
    assert r["SLOS"] == pytest.approx({"SWHE": sw, "FALL": fa, "GRAI": gr}, rel=1e-15)
    mean = (sw * 100 + fa * 10 + gr * 50) / 160.0
    assert r["UAAR_SLOS"] == pytest.approx(mean, rel=1e-15)
    assert r["GROF_SLOS"] == pytest.approx(mean * 165.0 * 0.001, rel=1e-15)
    assert r["EROSOI_SLOS"] == pytest.approx((sw * 100 + fa * 10 + gr * 50) * 0.001, rel=1e-15)
    assert r["EROSOI_CARB"] == pytest.approx((sw * 100 + fa * 10) / 1000.0 * 0.02 + gr * 50 / 1000.0 * 0.04, rel=1e-14)
    # with the tillage options (CAPRI's %carbStep% 2, %ghgTechTill% 1): wheat's management factor 1 - sum eff x share
    r2 = E.soil_erosion(lv, 20.0, kl, cc, cm, {"CONSTILL": (0.65, 0.4), "NOTILL": (0.75, 0.1)})
    assert r2["SLOS"]["SWHE"] == pytest.approx(0.2 * (1 - 0.65 * 0.4 - 0.75 * 0.1) * cov * 2.0 * 1000.0, rel=1e-15)
    assert r2["SLOS"]["FALL"] == r["SLOS"]["FALL"]


def test_the_factor_files():
    """CAPRI's factors as def_cbalance.gms gives them: Germany's wheat cover factor 0.2, extensive grassland's 0.05 and
    fodder maize's 0.38 after CAPRI's corrections, the idled grassland histosols' R K LS P the smaller of the two
    grasslands', no idled crop histosols' (CAPRI's smin over arbAct is 0); the summer cover 0.2 but in the dry regions."""
    from capri_mod.data.inputs import current
    inp = current()
    cc = inp.csv("soil_erosion_cc_factors.csv", "environment").set_index(["country", "crop"]).cc
    assert cc[("DE000000", "SWHE")] == 0.2 and cc[("DE000000", "GRAE")] == 0.05 and cc[("DE000000", "MAIF")] == 0.38
    k = inp.csv("soil_erosion_klsrp.csv", "environment").set_index(["region", "crop"])
    g = k.loc["DE110000"]
    assert g.at["IHISGR", "klsrp"] == min(g.at["GRAI", "klsrp"], g.at["GRAE", "klsrp"])
    assert "IHISCR" not in set(k.index.get_level_values(1))
    cm = inp.csv("soil_erosion_cm_factors.csv", "environment").set_index("region")
    assert cm.at["DE110000", "csummercover"] == 0.2 and cm.at["ES410000", "csummercover"] == 0.6
