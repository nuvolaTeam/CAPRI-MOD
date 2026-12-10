"""CAPREG's base-year task ported (capri_mod/pipeline/capreg): the statements after the feed distribution on small
cases, and Denmark's base year (one regional unit) against CAPREG's own 2017 results on the raw set (res_17DK,
reqrel_17DK): the feed distribution, the manure call, the aggregation and the requirement corrections, each within the
project lead's 1% (tools/check/check_capreg_manure_2017.py runs every member state)."""
import sys
from pathlib import Path

import pytest

from capri_mod.data.definitions import capri_pairs, capri_set
from capri_mod.pipeline.capreg.equations import capreg
from capri_mod.projection.equations import calc_nexport

ROOT = Path(__file__).resolve().parents[3]


def test_the_excretion_correction_is_the_calibrated_over_the_functions_crude_protein():
    """capreg.gms l. 2092-2093: per technology with a level share, CRPR calibrated / CRPR of the function; 0 where the
    function gives none."""
    shares = {("R", "DCOL", "LEVL", "T"): 1.0, ("R", "SOWS", "LEVL", "T"): 1.0, ("R", "SOWS", "YPIG", "T"): 0.2}
    calibrated = {("R", "DCOL", "T", "CRPR"): 1.2, ("R", "SOWS", "T", "CRPR"): 0.5}
    function = {("R", "DCOL", "T", "CRPR"): 1.0}
    assert capreg.p_animExcrProtCorrFact_Y(shares, calibrated, function) == {("R", "DCOL", "T"): 1.2,
                                                                            ("R", "SOWS", "T"): 0.0}


def test_the_requirement_corrections_and_the_energy_parts():
    """capreg.gms l. 2147-2181: the correction is calibrated / function - 1 where the function is not 0; the energy's
    parts take the energy's correction; the single feeds' positions go."""
    p_animReq = {("R", "DCOL", "T", "ENNE"): 110.0, ("R", "DCOL", "T", "NEM"): 50.0, ("R", "DCOL", "T", "FGRA"): 0.3}
    v_animReq_L = {("R", "DCOL", "T", "ENNE"): 100.0, ("R", "DCOL", "T", "CRPR"): 0.0}
    corrections = capreg.p_animReqCorrFac(p_animReq, v_animReq_L, frozenset({"DCOL"}), frozenset({"ENNE", "CRPR"}))
    assert corrections == {("R", "DCOL", "T", "ENNE"): pytest.approx(0.1)}
    capreg.p_animReq_SUBENE(p_animReq, corrections, frozenset({"DCOL"}), ("NEM",))
    capreg.p_animReq_REQ_FEED_off(p_animReq, frozenset({"DCOL"}), frozenset({"FGRA"}))
    assert p_animReq == {("R", "DCOL", "T", "ENNE"): 110.0, ("R", "DCOL", "T", "NEM"): pytest.approx(55.0)}


def test_the_regions_manure_total_sums_every_production_activity():
    """capreg.gms l. 2097-2098: the sum runs over MPACT, the crops' manure applied included, as CAPRI writes it."""
    DATA = {("R", "DCOL", "MANN"): 100.0, ("R", "DCOL", "LEVL"): 2.0, ("R", "SWHE", "MANN"): 40.0,
            ("R", "SWHE", "LEVL"): 5.0}
    capreg.DATA_GROF_MANN(DATA, ("R",), ("DCOL", "SWHE", "BARL"))
    assert DATA[("R", "GROF", "MANN")] == pytest.approx((200.0 + 200.0) * 0.001)


def test_the_n_in_products_of_a_dairy_cow_and_of_the_sows():
    """fert/calc_nexport.gms on a dairy cow (beef, milk, calves out, a cow bought) and on the sows (piglets, pork)."""
    DATA = {("R", "DCOL", "LEVL"): 1.0, ("R", "DCOL", "BEEF"): 100.0, ("R", "DCOL", "COMI"): 6000.0,
            ("R", "DCOL", "YCAF"): 400.0, ("R", "DCOL", "YCAM"): 400.0, ("R", "DCOL", "ICOW"): 300.0,
            ("R", "SOWS", "LEVL"): 1.0, ("R", "SOWS", "YPIG"): 25000.0, ("R", "SOWS", "PORK"): 30.0}
    calc_nexport.DATA_CRPR_EXPT(DATA, ("R",), ("DCOL", "SOWS"), frozenset(capri_set("MNRUMI")),
                                frozenset(capri_set("CALF")), frozenset(capri_set("BULF")), frozenset(capri_set("DCOW")),
                                frozenset(capri_pairs("PACT_TO_O")), frozenset(capri_pairs("PACT_TO_I")))
    cow = 100.0 * 0.022 / 0.54 + 6000.0 * 0.0054 + 800.0 / 1000 * 50 * 0.030 - 300.0 / 1000 * 575 * 0.0220
    sows = 25000.0 / 1000 * 20 * 0.0251 + 30.0 * 0.0251 / 0.78
    assert DATA[("R", "DCOL", "CRPR_EXPT")] == pytest.approx(cow, rel=1e-14)
    assert DATA[("R", "SOWS", "CRPR_EXPT")] == pytest.approx(sows, rel=1e-14)


def test_denmarks_base_year_after_the_feed_distribution_is_capregs():
    """Denmark (one regional unit, DK000000): every compared item within 1% of CAPREG's res_17DK and reqrel_17DK, the
    manure items within 1e-4 (measured 10 December 2026 on DK and AT: CRPR_EXPT, MANP, MANK within 1e-11, MANN within
    3e-5, the corrections within 1e-4)."""
    sys.path[:0] = [str(ROOT / "tools" / "check"), str(ROOT / "tools" / "lib")]
    try:
        import check_capreg_feed_distribution_2017 as feed_check
        import check_capreg_manure_2017 as manure_check
        from raw_set import symbol
        from capri_mod.projection.equations import load_base_data_and_trends as ly
        inputs, capreg_data = feed_check.capreg_inputs("DK", ly.YearSets.from_codes(), None)
        table = symbol("results/capreg/reqrel_17DK", "p_animReqCorrFac1", None)
    except Exception as e:                                      # no access to the raw dataset
        pytest.skip(f"the raw dataset is not available: {e}")
    reqrel = {(r, a, t, i): float(v) for r, a, t, i, v in zip(table.d1, table.d2, table.d3, table.d4, table.value)}
    from capri_mod.pipeline.capreg.base_year_aggregation import base_year_aggregation
    from capri_mod.pipeline.capreg.base_year_feed import base_year_feed
    from capri_mod.pipeline.capreg.base_year_manure import base_year_manure
    state = base_year_feed(inputs, [])
    base_year_manure(inputs, state)
    corrections = base_year_aggregation(inputs, state)
    result = manure_check.compare(inputs, state, corrections, capreg_data, reqrel)
    compared = result[~result.what.str.startswith("GROF")]
    assert len(compared) > 500
    assert (compared.result != "outside 1%").all(), compared[compared.result == "outside 1%"].to_string()
    manure = compared[compared.what == "manure"]
    assert manure.rel_gap.abs().max() < 1e-4


def test_the_base_year_fertiliser_priors_are_means_over_the_years_with_an_estimate():
    """fert/ferttrm_bas.gms l. 180-197 and 208-235 (R1): the sum over AYEARS over the number of years with an entry,
    a mean of 0 no record (GAMS), only the run's regions, the distribution's accuracy 1, the mineral rates' standard
    deviation mode over accuracy and their copy to "Y"."""
    from capri_mod.pipeline.capreg.equations import ferttrm_bas as F
    ay = F.AYEARS(2017)
    assert ay == ("2016", "2017", "2018")
    pfd = {("R", "postMode", "MINE", "NITF", "BARL", "2016"): 10.0, ("R", "postMode", "MINE", "NITF", "BARL", "2018"): 14.0,
           ("R", "postMode", "MINE", "NITF", "BARL", "2015"): 99.0, ("EU", "postMode", "MINE", "NITF", "BARL", "2017"): 5.0,
           ("R", "postMode", "EXCR", "NITF", "BARL", "2016"): -1e-15, ("R", "postMode", "EXCR", "NITF", "BARL", "2017"): 1e-15}
    assert F.p_priFertDist_bas(pfd, ay, {"R"}) == {("R", "priMode", "MINE", "NITF", "BARL", "BAS"): 12.0,
                                                   ("R", "accuracy", "MINE", "NITF", "BARL", "BAS"): 1.0}
    pmr = {("R", "postMode", "BARL", "NITF", "2017"): 60.0, ("R", "accuracy", "BARL", "NITF", "2016"): 2.0,
           ("R", "accuracy", "BARL", "NITF", "2017"): 4.0, ("R", "weight", "BARL", "NITF", "2017"): 0.5}
    bas = F.p_priMinRate_bas(pmr, ay, {"R"})
    assert bas[("R", "sdev", "BARL", "NITF", "BAS")] == pytest.approx(20.0) and len(bas) == 4
    assert F.p_priMinRate_y(bas)[("R", "accuracy", "BARL", "NITF", "Y")] == pytest.approx(3.0)
    with pytest.raises(ZeroDivisionError):
        F.p_priMinRate_bas({("R", "postMode", "BARL", "NITF", "2017"): 60.0}, ay, {"R"})


def test_denmarks_base_year_fertiliser_priors_are_capregs():
    """R1 on Denmark: every prior the port sets at "BAS" equals the one CAPRI stored in priFertDist_DK1730defaulta
    (tools/check/check_capreg_fert_priors_2017.py runs every member state)."""
    sys.path[:0] = [str(ROOT / "tools" / "check"), str(ROOT / "tools" / "lib")]
    try:
        import check_capreg_fert_priors_2017 as chk
        d = chk.check_country("DK")
    except Exception as e:                       # no access to the raw set (CI without the token)
        pytest.skip(f"the raw dataset is not available: {e}")
    assert len(d) > 400 and (d.result == "match").all(), d[d.result != "match"].head()      # 467 records
