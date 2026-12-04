"""Which of CAPRI's baseline calibrations the market's behavioural terms of a year are taken from.

CAPRI's baseline calibration for a simulation year writes its market terms (the elasticity file elas_2_%BAS%%SIM%: the
GL demand's b terms and commitments, the NQ Hessians of supply, processing, feed and dairy, p_elasSupp) and writes the
same symbols again as elas_2_%BAS%%BAS% (arm/trim_elas.gms l. 2184-2185; the market data file likewise,
arm/define_land_params.gms l. 1424, 1442). The "1717" files of an installation are therefore the copies of its last
baseline calibration; CAPRI's ex-post simulation of the base year (%SIM% = %BAS%) reads them and recalibrates the
constant terms and the GL commitments at its point, DATA_CAL "BAS" (arm/load_cal.gms l. 170-245, arm/prep_market.gms
l. 635, 749). On the project lead's installation the copies are the 2050 calibration's (KNOWN_ISSUES K255; KB
plans/year2040/k253/K253_PLAN_2026-12-04.md section 8).

The project lead's choice (b), 4 December 2026 22:22: the base year's market terms come from CAPRI's 2030 calibration,
the model's baseline year, as CAPRI's ex-post gives them on an installation whose last calibration was 2030; not from
the "1717" copy, whose year depends on the installation's history (the 2050 terms gave the base year's GL food demand
own-price elasticities of median -1.03 at the 2017 point, the 2030 terms -0.65, KB section 10). The point stays the
year's own (DATA_CAL "BAS" for the base year).
"""

#: the simulation year whose baseline calibration's terms (elas_2_17<YY>) a year's inputs take
ELAS_CALIBRATION = {2017: 2030, 2030: 2030}


def elas_file(year: int) -> str:
    """The name of CAPRI's elasticity file whose terms the inputs of `year` take (elas_2_1730defaulta for 2017 and
    2030)."""
    return f"elas_2_17{str(ELAS_CALIBRATION[int(year)])[-2:]}defaulta"
