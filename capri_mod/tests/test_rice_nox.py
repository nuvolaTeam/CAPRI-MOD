"""CAPRI's rice CH4 (GWPCH4RIC_) and NOx rows (NOXMAN_, NOXAPP_, NOXGRA_, NOXTOT_) in the accounts (KNOWN_ISSUES K189;
supply/equations/supply_model/methane.py, air_water.py; environmental/ghg.py, nox.py), against CAPRI's 2030 results
(dataOut of the reference and of the Green Deal step, a check only; skipped without the raw dataset). The per-head
NOx shares of the loss cascade are checked by test_capri.py::test_n_cascade_reproduces_capri."""
import pytest

RUNS = ("res_2_1730greendeal_refdefaulta", "res_2_1730greendeal_lnds8_org18_pest20_mine13crp_surp30_diet00_oth00defaultA")


def _dataout(run, items, cols=None):
    import pyarrow.dataset as ds
    try:
        from huggingface_hub import hf_hub_download
        f = hf_hub_download("nuvolaTeam/capri-mod-raw", f"capri/results/capmod/{run}/dataOut.parquet",
                            repo_type="dataset")
    except Exception as e:                                      # no access to the raw dataset
        pytest.skip(f"the raw dataset is not available: {e}")
    flt = ds.field("d4").isin(items) & (ds.field("d2") == "") & (ds.field("d5") == "2030")
    if cols is not None:
        flt = flt & ds.field("d3").isin(cols)
    return ds.dataset(f).to_table(filter=flt).to_pandas()


def test_option_factor_as_capris_macro():
    """MC_GHG_Miti_Factor (supply/ghg_miti_macros.gms l. 27-35): the options' shares weighted by their emission over
    NOC's; 1 at NOC's share 1 and without a NOC entry."""
    from capri_mod.supply.equations.supply_model.methane import MC_GHG_Miti_Factor
    q = {"NOC": 240.5, "COMB2_RICE": 148.799563}
    assert MC_GHG_Miti_Factor({"NOC": 1.0}, q, q["NOC"]) == 1.0
    assert MC_GHG_Miti_Factor({"NOC": 0.5, "COMB2_RICE": 0.5}, q, q["NOC"]) == pytest.approx(
        (0.5 * 240.5 + 0.5 * 148.799563) / 240.5, rel=1e-15)
    assert MC_GHG_Miti_Factor({"NOC": 1.0}, q, None) == 1.0


def test_rice_ch4_is_capris_in_every_unit():
    """GWPCH4RIC_ at CAPRI's IPCC default (EF_CH4_RICE 200 kg CH4 per ha, envind/gases.gms l. 453) and the option factor
    1 gives CAPRI's GROF CH4RIC from its PARI level in every regional unit with rice, in the 2030 reference and the
    Green Deal step (neither adopts the rice option)."""
    from capri_mod.params import param
    from capri_mod.supply.equations.supply_model.methane import GWPCH4RIC_
    assert param("EF_CH4_RICE") == 200.0
    for run in RUNS:
        t = _dataout(run, ["LEVL", "CH4RIC"], ["PARI", "GROF"])
        lev = {r: v for r, c, i, v in zip(t.d1, t.d3, t.d4, t.value) if c == "PARI" and i == "LEVL" and v > 0}
        ch4 = {r: v for r, c, i, v in zip(t.d1, t.d3, t.d4, t.value) if c == "GROF" and i == "CH4RIC"}
        units = [r for r in lev if len(r) == 8 and not r.endswith("000000") and r in ch4]
        assert len(units) >= 50, run
        for r in units:
            assert GWPCH4RIC_(lev[r], param("EF_CH4_RICE"), 1.0) == pytest.approx(ch4[r], rel=1e-12), (run, r)


def test_nox_rows_sum_the_herds_as_capri():
    """NOXMAN_, NOXAPP_ and NOXGRA_ per animal (share x MANN x level x 1000 / 1e6, kt N) summed over the animals give
    CAPRI's GROF items from its per-head values (CAPRI's Green Deal step; DK000000, DE110000, FR520000), and NOXTOT_ is
    their sum with the mineral N's."""
    from capri_mod.supply.equations.supply_model.air_water import NOXMAN_, NOXTOT_, NOXTOT_min
    t = _dataout(RUNS[1], ["LEVL", "MANN", "NOXMAN", "NOXAPP", "NOXGRA"])
    for reg in ("DK000000", "DE110000", "FR520000"):
        x = t[t.d1 == reg].pivot_table(index="d3", columns="d4", values="value")
        acts = x[x.LEVL.notna() & x.MANN.notna() & (x.MANN > 0)]
        for k in ("NOXMAN", "NOXAPP", "NOXGRA"):
            a = acts[acts[k].notna()]
            s = sum(NOXMAN_(float(v) / float(mn), float(mn), float(lv)) for v, mn, lv in zip(a[k], a.MANN, a.LEVL))
            assert s == pytest.approx(float(x.loc["GROF", k]), rel=1e-9), (reg, k)
    assert NOXTOT_(1.5, NOXTOT_min(0.01, 20.0)) == pytest.approx(1.7, rel=1e-15)
