"""The market model's calibration (CAPRI star 3.0, CAPMOD's baseline mode: arm/market1.gms with %BASELINE% on, l. 422
arm/trim_par.gms), ported from the GAMS code.

CAPRI calibrates the market model's behavioural parameters at the calibration point ("CAL", the baseline year) and
stores them in results/arm/elas_2_<BAS><SIM> (p_elasDem, p_pdGL, p_pbGL, ...); the model reads them in every run.
Ported so far: block M1, the Generalised Leontief demand system of human consumption (arm/trimdem_decl.gms,
arm/trimdem_ini.gms, arm/trim_elas.gms l. 540-843, the model m_trimDem of arm/trim_elas_decl.gms and the loop of
arm/trim_elas_collect_solution.gms).

The CAPRI files are under equations/, one module per file and named after it (arm/trimdem_ini.gms ->
equations/trimdem_ini.py); demand.py runs them per region. The model never imports this package (capri_mod/pipeline).

Checks against CAPRI's own calibration (elas_2_1730defaulta on the raw set): tools/check/check_trim_demand.py. Plan
and status: the knowledge base's plans/BASE_YEAR_CALIBRATIONS_PORT_2026-12-09.md (M0, M1).
"""
