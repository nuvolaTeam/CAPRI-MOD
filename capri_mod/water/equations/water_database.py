r"""CAPRI's water database: the irrigated area per region and crop (water_database.gms, star 3.0, sections #4, #5, #6
and #7, l. 243-760): the irrigated and irrigable shares of the UAA (Eurostat, FAOSTAT), the FSS crop-specific
irrigated shares, the trend estimates of the irrigated areas over the ex-post years, the crop water requirements'
rules (rice and the crops with a water-limited yield ratio at or below 0.1 fully irrigated), the highest posterior
density estimate of each NUTS2 region's irrigated area per crop (m_hpdIrrArea: the crops' irrigated areas add up to
the region's, the regions' to the member state's), the FAOSTAT regions (Turkey, the Western Balkans) and the base
year (BAS) as the average of the three years around it. Used by tools/build/build_irrigation_2017.py for the water
indicator's irrigated shares (capri_mod/water).

CAPRI's GAMS statement of each block is in the docstring of the function that ports it; this docstring keeps the
overview, notation and departures.

Notation (per region r, column c of CAPRI's p_irriData, year y; the tables are pandas DataFrames indexed (r, c) with
one column per year, 2001-2018 and "BAS"):
    LEVL   the crop's area (1000 ha; UAAR the UAA), CAPREG's time series (DATA1) and its base year (DATA2 at "Y")
    LEVi   the irrigated area (1000 ha; IRR2 the region's irrigated area, IRRI's LEVL the irrigable area)
    IRSH   the irrigated share
    Yratio, CPET   CROPWAT's rainfed to irrigated yield ratio and potential evapotranspiration (mm)

Departures from CAPRI:
- m_hpdIrrArea is a convex quadratic problem solved by Clarabel (CAPRI: CONOPT), year by year (its rows hold per
  year). Its objective has no term on a crop without an observed irrigated area outside CAPRI's waggHig and waggLow
  (ROOF, OFAR, PULS, TEXT), so their levels within the region's irrigated area are not unique (in a region without
  any irrigation data, Ireland, they are free up to the crop's area); CONOPT, a reduced-gradient method, keeps such a
  variable at its start where it can, an interior-point method moves it towards the middle of its bounds. The port
  solves CAPRI's problem (in shares of the crops' areas and the UAA, for the interior-point method's accuracy), holds
  every variable with a term at its optimum (unique: the objective is strictly convex in them) and then, among CAPRI's
  optima, takes the one closest to CAPRI's starts on the crops without a term, min sum (v - start)^2 / max(0.001,
  LEVL) given what the held regions' and member states' areas leave them (a second, lexicographic stage, in closed
  form; until 3 December 2026 a 1e-6 weight on that term in the one solve, below the solver's tolerance). CAPRI's own
  split depends on CONOPT's path and is not reproducible without CAPRI's result.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

#: water/sets_water.gms MAP_AA with %WaterDB% on: the crops with a rainfed and an irrigated variant (WAggAct)
WAGG_ACT = ("SWHE", "DWHE", "BARL", "MAIZ", "RAPE", "SUNF", "SOYA", "MAIF", "ROOF", "OFAR", "PARI", "OLIV", "PULS",
            "POTA", "SUGB", "TEXT", "TOMA", "OVEG", "APPL", "OFRU", "CITR", "TAGR", "TABO", "TWIN")
#: water_database.gms l. 521-522: the crops with a higher and a lower probability of being irrigated
WAGG_HIG = ("MAIZ", "MAIF", "PARI", "POTA", "TOMA", "OVEG", "CITR", "TAGR")
WAGG_LOW = ("SWHE", "DWHE", "BARL", "RAPE", "SUNF", "SOYA", "SUGB", "APPL", "OFRU", "OLIV", "TABO", "TWIN")
#: l. 338-339: the ex-post years (2001, the first with irrigation data, to 2018, CAPREG's last)
EXPOST = tuple(range(2001, 2019))


def p_irriData_irriShare(irsh, uaar_levl):
    r"""p_irriData of the irrigable (IRRI) and irrigated (IRR2) area from their shares of the UAA (l. 254-265). irsh:
    DataFrame indexed (r, c) for c in IRRI, IRR2, one column per year; uaar_levl: Series of the UAA per year (index
    years) per region, as a DataFrame indexed r. Returns (IRRI LEVL, IRR2 LEVi), DataFrames indexed r.

    CAPRI's GAMS (water_database.gms l. 254-265):

          p_irriData(nuts0_and_2,"IRRI","IRSH",wyears) = p_irriShare(nuts0_and_2,"IRRI","IRSH",wyears) ;
          p_irriData(nuts0_and_2,"IRR2","IRSH",wyears) = p_irriShare(nuts0_and_2,"IRR2","IRSH",wyears) ;

        *     ... areas: irrigable and irrigated area in th.ha
        *BEWARE: no not overwrite (best data available)
          p_irriData(nuts0_and_2,"IRRI","LEVL",wyears) = p_irriData(nuts0_and_2,"IRRI","IRSH",wyears)
            * p_irriData(nuts0_and_2,"UAAR","LEVL",wyears);

          p_irriData(nuts0_and_2,"IRR2","LEVi",wyears) = p_irriData(nuts0_and_2,"IRR2","IRSH",wyears)
            * p_irriData(nuts0_and_2,"UAAR","LEVL",wyears);

          p_irriData(nuts0_and_2,"UAAR","LEVi",wyears) = p_irriData(nuts0_and_2,"IRR2","LEVi",wyears) ;
    """
    years = [y for y in irsh.columns if y in uaar_levl.columns]
    irri = irsh.xs("IRRI", level=1).reindex(uaar_levl.index)[years].fillna(0.0) * uaar_levl[years]
    irr2 = irsh.xs("IRR2", level=1).reindex(uaar_levl.index)[years].fillna(0.0) * uaar_levl[years]
    return irri, irr2


def p_irriData_fss(fss_irsh, mapvar, levl, regions):
    r"""The FSS crop-specific irrigated shares of the NUTS2 regions (l. 288-302) and their irrigated areas (l.
    321-322). fss_irsh: DataFrame indexed (r, FSS variable) with one column per year (p_wdata_fss IRSH); mapvar: list of
    (FSS variable, crop) pairs (mapvar_FSS); levl: DataFrame indexed (r, crop), one column per year. Returns (IRSH,
    LEVi, IRSH_obs) for the regions and WAggAct, DataFrames indexed (r, crop); IRSH_obs 1 where the share is observed.

    CAPRI's GAMS (water_database.gms l. 288-302):

          p_irriData(srnuts2,WAggAct,"IRSH",wyears) = min(1.,p_wdata_fss(SRNUTS2,WAggAct,"IRSH",wyears)) ;

        *     ... assume that PARI is always irrigated

          p_irriData(srnuts2,"PARI","IRSH",wyears) $(p_irriData(srnuts2,"PARI","LEVL",wyears) gt 1.e-4) = 1 ;

        *     ... known values for crop groups => assume same share over crops

          p_irriData(srnuts2,WAggAct,"IRSH",wyears) $(p_irriData(srnuts2,WAggAct,"IRSH",wyears) lt 1.e-4)
            = sum(mapvar_FSS(var_FSS,WAggAct), p_wdata_fss(SRNUTS2,var_FSS,"IRSH",wyears)) ;

        *     ... identify known values for IRSH (write to p_wdata)

          p_wdata(srnuts2,WAggAct,"IRSH_obs",wyears) $(p_irriData(srnuts2,WAggAct,"IRSH",wyears) gt 1.e-4)
            = 1 ;

    and (l. 321-322):

          p_irriData(srnuts2,WAggAct,"LEVi",wyears)
            = p_irriData(srnuts2,WAggAct,"IRSH",wyears) * p_irriData(srnuts2,WAggAct,"LEVL",wyears) ;
    """
    years = list(levl.columns)
    idx = pd.MultiIndex.from_product([regions, WAGG_ACT])
    f = fss_irsh.reindex(columns=years)
    irsh = f.reindex(idx).fillna(0.0).clip(upper=1.0)
    lev = levl.reindex(idx).fillna(0.0)
    pari = irsh.index.get_level_values(1) == "PARI"
    irsh.loc[pari] = irsh.loc[pari].mask(lev.loc[pari] > 1e-4, 1.0)
    # the groups' shares where the crop's own is missing: sum over the FSS variables mapped to the crop
    grp = pd.DataFrame(0.0, index=idx, columns=years)
    for var, crop in mapvar:
        if crop not in WAGG_ACT:
            continue
        src = f.xs(var, level=1, drop_level=True) if var in f.index.get_level_values(1) else None
        if src is None:
            continue
        rows = [(r, crop) for r in regions if r in src.index]
        if rows:
            grp.loc[rows] = grp.loc[rows].values + src.reindex([r for r, _ in rows]).fillna(0.0).values
    irsh = irsh.mask(irsh < 1e-4, grp)
    obs = (irsh > 1e-4).astype(float)
    levi = irsh * lev
    return irsh, levi, obs


def trend_fill(y):
    r"""The trend estimate of one series of irrigated or irrigable areas over the ex-post years (l. 348-429), its
    missing years filled: an OLS trend on the year's position (and its square where more than 65% of the years are
    observed), its adjusted R2 weighting the trend against the observations' average weighted by 1 / (distance +
    0.5)^2, at least 0.001. y: array of the ex-post years' values (0 where missing). Returns the filled array.

    CAPRI's GAMS (water_database.gms l. 348-429):

        loop(ircols,

          p_nObs(srnuts2)  = 0;
          p_sumY(srnuts2)  = 0;
          p_sumX(srnuts2)  = 0;
          p_sumZ(srnuts2)  = 0;
          p_sumXX(srnuts2)  = 0;
          p_sumYY(srnuts2)  = 0;
          p_sumXY(srnuts2)  = 0;
          p_sumZZ(srnuts2)  = 0;
          p_sumYZ(srnuts2)  = 0;
          p_sumXZ(srnuts2)  = 0;
          p_X1(srnuts2)     = 0;
          p_X2(srnuts2)     = 0;
          p_Z1(srnuts2)     = 0;
          p_Z2(srnuts2)     = 0;
          p_slope(srnuts2)  = 0;
          p_slopeZ(srnuts2) = 0;
          p_R2(srnuts2)     = 0;
          p_const(srnuts2)  = 0;

            loop(expost,
              p_nObs(srnuts2)   = p_nObs(srnuts2)   + 1. $(ABS(p_irriData(srnuts2,ircols,"LEVi",expost) ) gt eps);
              p_sumX(srnuts2)   = p_sumX(srnuts2)   + expost.pos $ (ABS(p_irriData(srnuts2,ircols,"LEVi",expost) ) gt eps);
              p_sumZ(srnuts2)   = p_sumZ(srnuts2)   + p_Z(expost) $ (ABS(p_irriData(srnuts2,ircols,"LEVi",expost) ) gt eps);
              p_sumY(srnuts2)   = p_sumY(srnuts2)   + p_irriData(srnuts2,ircols,"LEVi",expost) $ (ABS(p_irriData(srnuts2,ircols,"LEVi",expost) ) gt eps);
              p_sumXX(srnuts2)  = p_sumXX(srnuts2)  + expost.pos*expost.pos $ (ABS(p_irriData(srnuts2,ircols,"LEVi",expost) ) gt eps);
              p_sumYY(srnuts2)  = p_sumYY(srnuts2)  + p_irriData(srnuts2,ircols,"LEVi",expost)*p_irriData(srnuts2,ircols,"LEVi",expost)  $ (ABS(p_irriData(srnuts2,ircols,"LEVi",expost) ) gt eps);
              p_sumXY(srnuts2)  = p_sumXY(srnuts2)  + p_irriData(srnuts2,ircols,"LEVi",expost)*expost.pos  $ (ABS(p_irriData(srnuts2,ircols,"LEVi",expost) ) gt eps);
              p_sumZZ(srnuts2)  = p_sumZZ(srnuts2)  + p_Z(expost)*p_Z(expost) $ (ABS(p_irriData(srnuts2,ircols,"LEVi",expost) ) gt eps);
              p_sumYZ(srnuts2)  = p_sumYZ(srnuts2)  + p_irriData(srnuts2,ircols,"LEVi",expost)*p_Z(expost) $ (ABS(p_irriData(srnuts2,ircols,"LEVi",expost) ) gt eps);
              p_sumXZ(srnuts2)  = p_sumXZ(srnuts2)  + expost.pos*p_Z(expost)  $ (ABS(p_irriData(srnuts2,ircols,"LEVi",expost) ) gt eps);
            );

        *      --- components for slopes
        *          simple linear regression is always permitted whenever there are any observations
               p_X1(srnuts2) = (p_sumXY(srnuts2)  - p_sumX(srnuts2)*p_sumY(srnuts2)/p_nObs(srnuts2)) $ p_nObs(srnuts2);
               p_X2(srnuts2) = (p_sumXX(srnuts2)  - p_sumX(srnuts2)*p_sumX(srnuts2)/p_nObs(srnuts2)) $ p_nObs(srnuts2);

        *          more cumbersome formulas in case of an additional quadratic trend
        *          (see Mansfield, Basic statistics, 1986, p 509 (where Z=X2 and X=X1) or Pyndyck/Rubinfeld, Econometric models and economic forecasts, 2. ed, 1981, p 97)
               p_X1(srnuts2) $ (p_nObs(srnuts2) gt (p_minObsZ))
                           = (p_sumZZ(srnuts2)  - p_sumZ(srnuts2)*p_sumZ(srnuts2)/p_nObs(srnuts2))*(p_sumXY(srnuts2)  - p_sumX(srnuts2)*p_sumY(srnuts2)/p_nObs(srnuts2))
                           - (p_sumXZ(srnuts2)  - p_sumX(srnuts2)*p_sumZ(srnuts2)/p_nObs(srnuts2))*(p_sumYZ(srnuts2)  - p_sumY(srnuts2)*p_sumZ(srnuts2)/p_nObs(srnuts2));
               p_X2(srnuts2) $ (p_nObs(srnuts2) gt (p_minObsZ))
                           = (p_sumZZ(srnuts2)  - p_sumZ(srnuts2)*p_sumZ(srnuts2)/p_nObs(srnuts2))*(p_sumXX(srnuts2)  - p_sumX(srnuts2)*p_sumX(srnuts2)/p_nObs(srnuts2))
                           - SQR(p_sumXZ(srnuts2)  - p_sumX(srnuts2)*p_sumZ(srnuts2)/p_nObs(srnuts2));
               p_Z1(srnuts2) $ (p_nObs(srnuts2) gt (p_minObsZ))
                           = (p_sumXX(srnuts2)  - p_sumX(srnuts2)*p_sumX(srnuts2)/p_nObs(srnuts2))*(p_sumYZ(srnuts2)  - p_sumY(srnuts2)*p_sumZ(srnuts2)/p_nObs(srnuts2))
                           - (p_sumXZ(srnuts2)  - p_sumX(srnuts2)*p_sumZ(srnuts2)/p_nObs(srnuts2))*(p_sumXY(srnuts2)  - p_sumX(srnuts2)*p_sumY(srnuts2)/p_nObs(srnuts2));
               p_Z2(srnuts2) $ (p_nObs(srnuts2) gt (p_minObsZ))
                           = p_X2(srnuts2);

        *      --- slopes
               p_slope(srnuts2) = (p_X1(srnuts2)/p_X2(srnuts2)) $ (p_X2(srnuts2) AND p_nObs(srnuts2));
               p_slopeZ(srnuts2) = (p_Z1(srnuts2)/p_Z2(srnuts2)) $ (p_Z2(srnuts2) AND p_nObs(srnuts2));
        *
        *      --- R squared
               p_R2(srnuts2) $ p_nObs(srnuts2)
                             = [ ( p_slope(srnuts2) *(p_sumXY(srnuts2)  - p_sumX(srnuts2)*p_sumY(srnuts2)/p_nObs(srnuts2))
                                 + p_slopeZ(srnuts2)*(p_sumYZ(srnuts2)  - p_sumY(srnuts2)*p_sumZ(srnuts2)/p_nObs(srnuts2)))
                               / (p_sumYY(srnuts2)  - p_sumY(srnuts2)*p_sumY(srnuts2)/p_nObs(srnuts2))]
                             $ [ (p_sumYY(srnuts2)  - p_sumY(srnuts2)*p_sumY(srnuts2)/p_nObs(srnuts2)) gt eps];
        *
        *      --- adjusted R squared
               p_R2(srnuts2) = MAX(0,(1 - (1-SQR(p_R2(srnuts2))) * (p_nObs(srnuts2)-1)/(p_nObs(srnuts2)-1-1 $ p_slope(srnuts2) -1 $ p_slopeZ(srnuts2) )))
                      $  ( (p_nObs(srnuts2)-1-1 $ p_slope(srnuts2) -1 $ p_slopeZ(srnuts2) ) > 0);
        *
        *      --- constant
               p_const(srnuts2) = [(p_sumY(srnuts2) - p_sumX(srnuts2)*p_slope(srnuts2) - p_sumZ(srnuts2)*p_slopeZ(srnuts2))/p_nObs(srnuts2)] $ p_nObs(srnuts2);
        *
        *      --- trend estimate for levels
        *          as R2 weighted average between trend line and average of next given data
               p_irriData(srnuts2,ircols,"LEVi",expost) $ ((NOT p_irriData(srnuts2,ircols,"LEVi",expost)) and p_nObs(srnuts2))
                 = MAX(0.001, (p_const(srnuts2) + p_slope(srnuts2)*expost.pos +  p_slopeZ(srnuts2)*p_Z(expost)) * p_R2(srnuts2)
        *
                             + SUM(expost1 $ (ABS(p_irriData(srnuts2,ircols,"LEVi",expost1) ) gt eps),
                                    p_irriData(srnuts2,ircols,"LEVi",expost1)  /SQR( ABS(expost.pos-expost1.pos)+0.5))
                              /SUM(expost1 $ (ABS(p_irriData(srnuts2,ircols,"LEVi",expost1) ) gt eps),
                                  1/SQR( ABS(expost.pos-expost1.pos)+0.5))                        * (1. - p_R2(srnuts2)));
        *end of loop
            );
    """
    y = np.asarray(y, float)
    n_years = len(y)
    X = np.arange(1, n_years + 1, dtype=float)
    Z = X ** 2
    obs = np.abs(y) > 0.0
    n = float(obs.sum())
    if n == 0:
        return y.copy()
    sX, sZ, sY = X[obs].sum(), Z[obs].sum(), y[obs].sum()
    sXX, sYY, sXY = (X[obs] ** 2).sum(), (y[obs] ** 2).sum(), (y[obs] * X[obs]).sum()
    sZZ, sYZ, sXZ = (Z[obs] ** 2).sum(), (y[obs] * Z[obs]).sum(), (X[obs] * Z[obs]).sum()
    X1 = sXY - sX * sY / n
    X2 = sXX - sX * sX / n
    Z1 = Z2 = 0.0
    if n > 0.65 * n_years:
        X1 = (sZZ - sZ * sZ / n) * (sXY - sX * sY / n) - (sXZ - sX * sZ / n) * (sYZ - sY * sZ / n)
        X2 = (sZZ - sZ * sZ / n) * (sXX - sX * sX / n) - (sXZ - sX * sZ / n) ** 2
        Z1 = (sXX - sX * sX / n) * (sYZ - sY * sZ / n) - (sXZ - sX * sZ / n) * (sXY - sX * sY / n)
        Z2 = X2
    slope = X1 / X2 if X2 else 0.0
    slopeZ = Z1 / Z2 if Z2 else 0.0
    den = sYY - sY * sY / n
    R2 = ((slope * (sXY - sX * sY / n) + slopeZ * (sYZ - sY * sZ / n)) / den) if den > 0.0 else 0.0
    dof = n - 1 - (1 if slope else 0) - (1 if slopeZ else 0)
    R2 = max(0.0, 1 - (1 - R2 ** 2) * (n - 1) / dof) if dof > 0 else 0.0
    const = (sY - sX * slope - sZ * slopeZ) / n
    out = y.copy()
    for k in np.flatnonzero(~obs):
        w = 1.0 / (np.abs(X[k] - X[obs]) + 0.5) ** 2
        avg = float((y[obs] * w).sum() / w.sum())
        out[k] = max(0.001, (const + slope * X[k] + slopeZ * Z[k]) * R2 + avg * (1.0 - R2))
    return out


def p_irriData_levi_after_trend(levi, levl):
    r"""After the trend estimates: rice's irrigated area its area, and areas below 1e-4 put to 0 (l. 433-438). levi,
    levl: DataFrames indexed (r, crop), one column per ex-post year. Returns LEVi.

    CAPRI's GAMS (water_database.gms l. 433-438):

          p_irriData(SRNUTS2,"PARI","LEVi",expost) $(p_irriData(SRNUTS2,"PARI","LEVL",expost) gt 1.e-4 )
          = p_irriData(SRNUTS2,"PARI","LEVL",expost) ;

        *    ... avoid negative levels
          p_irriData(SRNUTS2,WAggAct,"LEVi",expost) $(p_irriData(SRNUTS2,WAggAct,"LEVi",expost) lt 1.e-4 )
          = 0 ;
    """
    out = levi.copy()
    pari = out.index.get_level_values(1) == "PARI"
    lev = levl.reindex(out.index).fillna(0.0)
    out.loc[pari] = out.loc[pari].mask(lev.loc[pari] > 1e-4, lev.loc[pari])
    return out.mask(out < 1e-4, 0.0)


def p_cropwatReq_tur(cw, map_tur_12):
    r"""Turkey's units (NUTS1) take the simple average of CROPWAT's values of their NUTS2 regions that have one (l.
    466-468). cw: DataFrame indexed (region, crop), one column per parameter (CPET, CNIR, YRATIO); map_tur_12 {unit:
    [NUTS2 regions]}. Returns cw with the units' rows set where any of their regions has a value (GAMS: a zero is no
    value).

    CAPRI's GAMS (water_database.gms l. 466-468):

          p_cropwatReq(r_tur,cAct,irrpar) $(sum(map_tur_12(r_tur,R_TUR_NUTS2_ESTAT) $ p_cropwatReq(R_TUR_NUTS2_ESTAT,cAct,irrpar), 1) )
            = sum(map_tur_12(r_tur,R_TUR_NUTS2_ESTAT), p_cropwatReq(R_TUR_NUTS2_ESTAT,cAct,irrpar))
              /sum(map_tur_12(r_tur,R_TUR_NUTS2_ESTAT) $ p_cropwatReq(R_TUR_NUTS2_ESTAT,cAct,irrpar), 1) ;
    """
    out = cw.copy()
    vals = cw.where(cw != 0.0)
    new = {}
    for u, regs in map_tur_12.items():
        sub = vals[vals.index.get_level_values(0).isin(regs)]
        if not len(sub):
            continue
        avg = sub.groupby(level=1).mean()              # over the regions with a value (NaN and 0 skipped)
        for c, row in avg.iterrows():
            for item, v in row.items():
                if pd.notna(v):
                    new[((u, c), item)] = float(v)
    for (k, item), v in new.items():
        out.loc[k, item] = v
    return out.sort_index()


def p_irriData_yratio(yratio, levi, levl, irsh):
    r"""CROPWAT's rainfed to irrigated yield ratio: rice, and any crop whose ratio is at or below 0.1, fully irrigated
    (l. 492-504). yratio: DataFrame indexed (r, crop), one column per year (CROPWAT's YRATIO, constant over the
    years); levi, levl, irsh likewise. Returns (Yratio, IRSH, LEVi).

    CAPRI's GAMS (water_database.gms l. 492-504):

          p_irriData(SRNUTS2,"PARI","Yratio",expostbas) $(p_irriData(SRNUTS2,"PARI","LEVi",expostbas)) = 0.1 ;

        *     ... case of MAIZ in Southern EU => Yratio=0.1 as for PARI

          p_irriData(SRNUTS2,WAggAct,"Yratio",expostbas) $((p_irriData(SRNUTS2,WAggAct,"Yratio",expostbas) le 0.1)
            $ (p_irriData(SRNUTS2,WAggAct,"Yratio",expostbas) gt eps) )
            = 0.1 ;

          p_irriData(SRNUTS2,WAggAct,"IRSH",expostbas) $(p_irriData(SRNUTS2,WAggAct,"Yratio",expostbas) eq 0.1)
            = 1 ;

          p_irriData(SRNUTS2,WAggAct,"LEVi",expostbas) $(p_irriData(SRNUTS2,WAggAct,"Yratio",expostbas) eq 0.1)
            = p_irriData(SRNUTS2,WAggAct,"LEVL",expostbas) ;
    """
    yr = yratio.reindex(levl.index).copy()
    li = levi.reindex(levl.index).fillna(0.0)
    pari = yr.index.get_level_values(1) == "PARI"
    yr.loc[pari] = yr.loc[pari].mask(li.loc[pari] != 0.0, 0.1)
    yr = yr.mask((yr <= 0.1) & (yr > 0.0), 0.1)
    full = yr == 0.1
    ir = irsh.reindex(levl.index).fillna(0.0).mask(full, 1.0)
    li = li.mask(full, levl)
    return yr, ir, li


def m_hpdIrrArea(units, nuts0_of, levl, levi, irr2_levi, irr2_nuts0, uaar, uaar_nuts0, obs, yratio, cwrt):
    r"""m_hpdIrrArea for one ex-post year (l. 524-630): the irrigated area of each NUTS2 region's crops (WAggAct) and of
    the regions and member states (IRR2) that is closest to the observed areas, weighted (member states' IRR2 200,
    regions' IRR2 100, the crops' observed areas 50; without an observation the crop's share of the region's
    unallocated irrigated area, 10 for the crops with a higher probability of being irrigated, 0.1 for the others),
    such that the crops' irrigated areas add up to the region's and the regions' to the member state's; CAPRI's bounds
    (l. 599-623) and starts (l. 592-597). Arguments for the year: units (the NUTS2 regions), nuts0_of {region: member
    state}, levl and levi Series indexed (r, crop), irr2_levi Series indexed r (the regions' IRR2 LEVi), irr2_nuts0
    Series indexed by member state, uaar and uaar_nuts0 the UAA, obs Series (r, crop) of IRSH_obs, yratio and cwrt
    Series (r, crop). Returns (crops' irrigated area Series (r, crop), regions' IRR2 Series, member states' IRR2
    Series, the solver's status of CAPRI's problem; the second stage, the module docstring's departure, is in closed
    form).

    CAPRI's GAMS (water_database.gms l. 532-630):

        variables
          v_whpd   "Highest posterior density"
        ;
        positive variables
          v_wactLevi(rall,cols,*)    'estimated irrigated activity level'
        ;

        equations
          whpd_         'definition of HPD'
          irArea_       'consistency equation: sum over levi=irr2'
          irAreaMS_     'consistency equation: sum over NUTS2=MS'
        ;
        *  --- minimize squared deviations

          whpd_ ..  v_whpd  =E=

          200 * sum((nuts0,expost) $(p_irriData(nuts0,"IRR2","LEVi",expost) ge 1.e-3),
              (sqr(v_wactLevi(nuts0,"IRR2",expost)-p_irriData(nuts0,"IRR2","LEVi",expost)) )
              / max(0.001,p_irriData(nuts0,"IRR2","LEVi",expost)) )


          + 100 * sum((SRNUTS2,expost) $(p_irriData(srnuts2,"IRR2","LEVi",expost) ge 1.e-3),
              (sqr(v_wactLevi(SRNUTS2,"IRR2",expost)-p_irriData(SRNUTS2,"IRR2","LEVi",expost)) )
              / max(0.001,p_irriData(SRNUTS2,"IRR2","LEVi",expost)) )


          + 50 * sum((SRNUTS2,WAggAct,expost) $(p_irriData(SRNUTS2,WAggAct,"LEVL",expost)
               $(p_irriData(srnuts2,WAggAct,"LEVi",expost) ge 1.e-3) ),
              (sqr(v_wactLevi(SRNUTS2,WAggAct,expost)-p_irriData(SRNUTS2,WAggAct,"LEVi",expost)) )
              / max(0.001,p_irriData(SRNUTS2,WAggAct,"LEVL",expost)) )


          + 10 * sum((SRNUTS2,waggHig,expost) $(p_irriData(SRNUTS2,waggHig,"LEVL",expost)
               $(p_irriData(srnuts2,waggHig,"LEVi",expost) lt 1.e-3) ),
              (sqr(v_wactLevi(SRNUTS2,waggHig,expost)-p_wData(SRNUTS2,waggHig,"LEVspp",expost)) )
              / max(0.001,p_irriData(SRNUTS2,waggHig,"LEVL",expost)) )


          + 0.1 * sum((SRNUTS2,waggLow,expost) $(p_irriData(SRNUTS2,waggLow,"LEVL",expost)
               $(p_irriData(srnuts2,waggLow,"LEVi",expost) lt 1.e-3) ),
              (sqr(v_wactLevi(SRNUTS2,waggLow,expost)-p_wData(SRNUTS2,waggLow,"LEVspp",expost)) )
              / max(0.001,p_irriData(SRNUTS2,waggLow,"LEVL",expost)) )
             ;

        *  --- irrigation area at NUTS2 level

          irArea_(srnuts2,expost)..
            sum(WAggAct $(p_irriData(srnuts2,WAggAct,"LEVL",expost)),
                v_wactLevi(srnuts2,WAggAct,expost))
            =E=
                v_wactLevi(SRNUTS2,"IRR2",expost);

        *  --- irrigation area at MS level

          irAreaMS_(nuts0,expost)..
            sum(map_rr(nuts0,srnuts2),v_wactLevi(SRNUTS2,"IRR2",expost))
            =E=
                v_wactLevi(nuts0,"IRR2",expost);


        * initial values
        v_wactLevi.L(nuts0_and_2,"IRR2",expost)  = p_irriData(nuts0_and_2,"IRR2","LEVi",expost);
        v_wactLevi.L(srnuts2,WAggAct,expost) $ (p_irriData(SRNUTS2,WAggAct,"LEVi",expost) ge 1.e-3)
          = p_irriData(srnuts2,WAggAct,"LEVi",expost) ;
        v_wactLevi.L(srnuts2,WAggAct,expost) $ (p_irriData(SRNUTS2,WAggAct,"LEVi",expost) lt 1.e-3)
          = p_wData(SRNUTS2,WAggAct,"LEVspp",expost) ;

        * irrigated area
        v_wactLevi.UP(nuts0_and_2,"IRR2",expost)  = p_irriData(nuts0_and_2,"UAAR","LEVL",expost);

        * assume at least tiny irrigated areas in all regions (if at least 5000 ha cultivated)
        *        (levi>1 ha if at least 1000 ha cultivated)
        v_wactLevi.LO(srnuts2,WAggAct,expost) $((p_irriData(srnuts2,WAggAct,"LEVL",expost) gt 1.)
          $(p_irriData(SRNUTS2,"IRR2","LEVi",expost) gt 0.01) )
            = 0.001  ;

        * irrigated area always lower than total crop area
        v_wactLevi.UP(srnuts2,WAggAct,expost) = p_irriData(SRNUTS2,WAggAct,"LEVL",expost) ;

        * prevent infinitesimal values (no irrigation if total area < 100 ha)
        v_wactLevi.UP(srnuts2,WAggAct,expost) $((p_irriData(srnuts2,WAggAct,"LEVL",expost) le 0.1)
          $(p_wData(srnuts2,WAggAct,"IRSH_obs",expost) lt 1) ) = 0.0 ;

        * keep LEVi for crops fully irrigated
        v_wactLevi.FX(srnuts2,WAggAct,expost) $(p_irriData(SRNUTS2,WAggAct,"Yratio",expost) eq 0.1)
          = p_irriData(SRNUTS2,WAggAct,"LEVL",expost);

        *** FIX needed because incomplete biophysical data => delete when more data available
        *** prevent calculating yldI if CWRT not existing => no LEVi in this case

        v_wactLevi.FX(srnuts2,WAggAct,expost) $(p_irriData(SRNUTS2,WAggAct,"CWRT",expost) le eps)
          = 0 ;


        model m_hpdIrrArea /all/;

          m_hpdIrrArea.HOLDFIXED  = 1;

        solve m_hpdIrrArea using NLP minimizing v_whpd;

    and (l. 524-529):

        * support: average irri share not already allocated (write to p_wData)
          p_wData(SRNUTS2,WAggAct,"LEVspp",expost) $(p_irriData(SRNUTS2,"UAAR","LEVL",expost)
            $ (p_irriData(SRNUTS2,WAggAct,"LEVi",expost) lt 1.e-3) )
            = p_irriData(SRNUTS2,WAggAct,"LEVL",expost)
              * max(0.001, (p_irriData(SRNUTS2,"IRR2","LEVi",expost)-sum(WAggAct1,p_irriData(SRNUTS2,WAggAct1,"LEVi",expost)) )
              / p_irriData(SRNUTS2,"UAAR","LEVL",expost) ) ;
    """
    import clarabel
    from scipy import sparse
    lev = levl.reindex(pd.MultiIndex.from_product([units, WAGG_ACT])).fillna(0.0)
    li = levi.reindex(lev.index).fillna(0.0)
    alloc = li.groupby(level=0).sum()
    # LEVspp (l. 525-529): the crop's share of the region's irrigated area not yet allocated
    spp = pd.Series(0.0, index=lev.index)
    for (r, c), L in lev.items():
        U = float(uaar.get(r, 0.0) or 0.0)
        if U and li[(r, c)] < 1e-3:
            spp[(r, c)] = L * max(0.001, (float(irr2_levi.get(r, 0.0)) - float(alloc.get(r, 0.0))) / U)
    # the variables: the crops with an area (they enter irArea_), the regions' and the member states' IRR2
    crops = [(r, c) for (r, c), L in lev.items() if L != 0.0]
    regs = list(units)
    ms = sorted({nuts0_of[r] for r in units})
    # a member state that is also a NUTS2 region (Denmark) is one variable (CAPRI: the same label)
    var = {}
    for k in crops:
        var[("c",) + k] = len(var)
    for r in regs:
        var[("r", r)] = len(var)
    for m in ms:
        if ("r", m) not in var:
            var[("m", m)] = len(var)
    vid = lambda m: var[("r", m)] if ("r", m) in var else var[("m", m)]     # noqa: E731
    n = len(var)
    lo, up = np.zeros(n), np.full(n, np.inf)
    x0 = np.zeros(n)
    P, q = np.zeros(n), np.zeros(n)                    # the objective's diagonal 0.5 x' P x + q' x (constant dropped)

    def term(j, w, target, den):
        P[j] += 2.0 * w / den
        q[j] += -2.0 * w * target / den

    for m in ms:
        d = float(irr2_nuts0.get(m, 0.0) or 0.0)
        if d >= 1e-3:
            term(vid(m), 200.0, d, max(0.001, d))
    for r in regs:
        d = float(irr2_levi.get(r, 0.0) or 0.0)
        if d >= 1e-3:
            term(var[("r", r)], 100.0, d, max(0.001, d))
    no_term = {}                                        # the crops without a term: j -> max(0.001, LEVL)
    tgt, den_t = {}, {}                                 # the crops with one: its target and max(0.001, LEVL) / weight
    for (r, c) in crops:
        j = var[("c", r, c)]
        L, d = float(lev[(r, c)]), float(li[(r, c)])
        w, t = (50.0, d) if d >= 1e-3 else (10.0, float(spp[(r, c)])) if c in WAGG_HIG else \
            (0.1, float(spp[(r, c)])) if c in WAGG_LOW else (0.0, 0.0)
        if w:
            term(j, w, t, max(0.001, L))
            tgt[j], den_t[j] = t, max(0.001, L) / w
        else:
            no_term[j] = max(0.001, L)
    # starts (l. 592-597)
    for r in regs:
        x0[var[("r", r)]] = float(irr2_levi.get(r, 0.0) or 0.0)
    for m in ms:
        x0[vid(m)] = float(irr2_nuts0.get(m, 0.0) or 0.0) if ("m", m) in var else x0[vid(m)]
    for (r, c) in crops:
        x0[var[("c", r, c)]] = float(li[(r, c)]) if li[(r, c)] >= 1e-3 else float(spp[(r, c)])
    # bounds (l. 599-623), in CAPRI's order
    for r in regs:
        up[var[("r", r)]] = float(uaar.get(r, 0.0) or 0.0)
    for m in ms:
        if ("m", m) in var:
            up[var[("m", m)]] = float(uaar_nuts0.get(m, 0.0) or 0.0)
    fixed = {}
    for (r, c) in crops:
        j = var[("c", r, c)]
        L = float(lev[(r, c)])
        if L > 1.0 and float(irr2_levi.get(r, 0.0) or 0.0) > 0.01:
            lo[j] = 0.001
        up[j] = L
        if L <= 0.1 and float(obs.get((r, c), 0.0) or 0.0) < 1:
            up[j] = 0.0
        if float(yratio.get((r, c), 0.0) or 0.0) == 0.1:
            fixed[j] = L
        if float(cwrt.get((r, c), 0.0) or 0.0) <= 0.0:
            fixed[j] = 0.0
    for j, v in fixed.items():
        lo[j] = up[j] = v
    # rows: irArea_ (each region) and irAreaMS_ (each member state)
    rows, cols, vals, rhs = [], [], [], []
    k = 0
    by_reg = {}
    for (r, c) in crops:
        by_reg.setdefault(r, []).append(var[("c", r, c)])
    for r in regs:
        for j in by_reg.get(r, []):
            rows.append(k); cols.append(j); vals.append(1.0)
        rows.append(k); cols.append(var[("r", r)]); vals.append(-1.0); rhs.append(0.0); k += 1
    for m in ms:
        members = [r for r in regs if nuts0_of[r] == m]
        if members == [m]:
            continue                                   # the member state is its one region: the row is an identity
        for r in members:
            rows.append(k); cols.append(var[("r", r)]); vals.append(1.0)
        rows.append(k); cols.append(vid(m)); vals.append(-1.0); rhs.append(0.0); k += 1
    Aeq = sparse.csc_matrix((vals, (rows, cols)), shape=(k, n))
    # HOLDFIXED: the fixed variables as constants (their columns move to the right-hand side)
    free = np.array([j not in fixed for j in range(n)])
    xf = np.array([fixed.get(j, 0.0) for j in range(n)])
    beq = np.asarray(rhs, float) - Aeq @ xf
    Af = Aeq[:, free]
    nf = int(free.sum())
    lof, upf = lo[free], up[free]

    # the variables scaled to shares (x = D s: a crop's area, a region's or member state's UAA) and the rows to a
    # largest coefficient of 1; the terms' curvatures 2 w / LEVL span seven orders of magnitude in 1000 ha, and the
    # interior-point method's stop left the low-weight crops' levels loose (Ireland's barley at 4.8% where CAPRI's
    # start and optimum is 0.1%)
    D = np.ones(n)
    for (r, c) in crops:
        D[var[("c", r, c)]] = max(1e-3, float(lev[(r, c)]))
    for r in regs:
        D[var[("r", r)]] = max(1.0, float(uaar.get(r, 0.0) or 0.0))
    for m in ms:
        if ("m", m) in var:
            D[var[("m", m)]] = max(1.0, float(uaar_nuts0.get(m, 0.0) or 0.0))
    Ds = D[free]
    As = (Af @ sparse.diags(Ds)).tocsr()
    rs = 1.0 / np.maximum(np.abs(As).max(axis=1).toarray().ravel(), 1e-12)
    As = (sparse.diags(rs) @ As).tocsc()
    bs = rs * beq

    def solve(Pd, qv, lb, ub):
        """min 0.5 x' diag(Pd) x + qv' x, Af x = beq, lb <= x <= ub, solved in the scaled variables (Clarabel:
        A s + z = b, z in the zero cone (rows) and the nonnegative cone (bounds)); returns (x, status)."""
        lbs, ubs = lb / Ds, ub / Ds
        fin = np.isfinite(ubs)
        G = sparse.vstack([-sparse.identity(nf, format="csc"), sparse.identity(nf, format="csc")[fin]]).tocsc()
        A_cl = sparse.vstack([As, G]).tocsc()
        b_cl = np.concatenate([bs, -lbs, ubs[fin]])
        cones = [clarabel.ZeroConeT(As.shape[0]), clarabel.NonnegativeConeT(G.shape[0])]
        st = clarabel.DefaultSettings()
        st.verbose = False
        st.tol_gap_abs = st.tol_gap_rel = st.tol_feas = 1e-10
        sol = clarabel.DefaultSolver(sparse.diags(Pd * Ds * Ds).tocsc(), qv * Ds, A_cl, b_cl, cones, st).solve()
        return np.array(sol.x) * Ds, str(sol.status)

    # stage 1: CAPRI's problem
    x1, st1 = solve(P[free], q[free], lof, upf)
    # stage 2 (module docstring): the regions' and member states' areas with a term held at their optimum (unique, and
    # accurate: their terms' weights are large); given them, the crops in closed form: those with a term at their
    # optimum, those without one closest to CAPRI's starts
    x = xf.copy()
    x[free] = x1
    held = P > 0.0
    by_r = {r: [var[("c", r, c)] for (r2, c) in crops if r2 == r] for r in regs}

    def fill(js, total):
        """the crops js (not fixed) given their sum: one multiplier for the group (the row's dual); the crops with a
        term at clip(target - multiplier x den), those without one at a bound unless the multiplier is 0, then
        closest to their starts."""
        jt = np.array([j for j in js if j in tgt and j not in fixed], int)
        jn = np.array([j for j in js if j in no_term and j not in fixed], int)
        t = np.array([tgt[j] for j in jt])
        dt = np.array([den_t[j] for j in jt])
        dn = np.array([no_term[j] for j in jn])
        rest = float(total) - float(np.clip(t, lo[jt], up[jt]).sum())
        if len(jn) == 0:
            if len(jt):
                x[jt] = _water_fill(t, dt, lo[jt], up[jt], total)
        elif lo[jn].sum() <= rest <= up[jn].sum():
            x[jt] = np.clip(t, lo[jt], up[jt])
            x[jn] = _water_fill(x0[jn], dn, lo[jn], up[jn], rest)
        else:
            x[jn] = lo[jn] if rest < lo[jn].sum() else up[jn]
            if len(jt):
                x[jt] = _water_fill(t, dt, lo[jt], up[jt], float(total) - float(x[jn].sum()))

    for m in ms:
        members = [r for r in regs if nuts0_of[r] == m]
        loose = []
        for r in members:
            if held[var[("r", r)]] or (vid(m) == var[("r", r)] and held[vid(m)]):
                fill(by_r[r], x[var[("r", r)]] - sum(x[j] for j in by_r[r] if j in fixed))
            else:
                loose.append(r)
        if not loose:
            continue
        if held[vid(m)]:
            js = [j for r in loose for j in by_r[r]]
            fill(js, x[vid(m)] - sum(x[var[("r", r)]] for r in members if r not in loose)
                 - sum(x[j] for j in js if j in fixed))
        else:
            for r in loose:                             # nothing ties the region's area: the row's dual is 0
                jt = [j for j in by_r[r] if j in tgt and j not in fixed]
                jn = [j for j in by_r[r] if j in no_term and j not in fixed]
                x[jt] = np.clip([tgt[j] for j in jt], lo[jt], up[jt])
                x[jn] = np.clip(x0[jn], lo[jn], up[jn])
    for r in regs:
        x[var[("r", r)]] = sum(x[j] for j in by_r[r])
    for m in ms:
        if ("m", m) in var:
            x[var[("m", m)]] = sum(x[var[("r", r)]] for r in regs if nuts0_of[r] == m)
    crop_v = pd.Series({(r, c): x[var[("c", r, c)]] for (r, c) in crops})
    reg_v = pd.Series({r: x[var[("r", r)]] for r in regs})
    ms_v = pd.Series({m: x[vid(m)] for m in ms})
    return crop_v, reg_v, ms_v, st1


def _water_fill(start, den, lo, up, total):
    """min sum (v - start)^2 / den subject to sum v = total, lo <= v <= up (den > 0): v = clip(start + mu den, lo, up)
    with mu such that the sum is the total (bisection on the monotone sum; the total clipped to [sum lo, sum up])."""
    start, den, lo, up = (np.asarray(a, float) for a in (start, den, lo, up))
    total = min(max(float(total), float(lo.sum())), float(up.sum()))
    a, b = float(((lo - start) / den).min()), float(((up - start) / den).max())
    for _ in range(200):
        mu = 0.5 * (a + b)
        if np.clip(start + mu * den, lo, up).sum() < total:
            a = mu
        else:
            b = mu
    return np.clip(start + 0.5 * (a + b) * den, lo, up)


def p_irriData_after_hpd(crop_v, levl):
    r"""The estimate's irrigated areas: below 1e-4 put to 0, at most the crop's area, and the shares (l. 632-646). crop_v
    and levl: Series indexed (r, crop). Returns (LEVi, IRSH) Series.

    CAPRI's GAMS (water_database.gms l. 632-646):

        *    ... discard infinitesimal levels
          v_wactLevi.L(srnuts2,WAggAct,years) $(v_wactLevi.L(srnuts2,WAggAct,years) lt 1.e-4)
          = 0 ;

        * --- adjust irrigated areas and recalculate rainfed areas and IRSH
        *    ... irrigated area (cannot be > total area)
          p_irriData(srnuts2,WAggAct,"LEVi",expost)
            = min(v_wactLevi.L(srnuts2,WAggAct,expost), p_irriData(SRNUTS2,WAggAct,"LEVL",expost)) ;

        *    ... rainfed area for all crops
          p_irriData(srnuts2,cAct,"LEVr",expost) = p_irriData(srnuts2,cAct,"LEVL",expost)
            - p_irriData(srnuts2,cAct,"LEVi",expost) ;

          p_irriData(srnuts2,cAct,"IRSH",expost) $ (p_irriData(srnuts2,cAct,"LEVL",expost))
            = p_irriData(srnuts2,cAct,"LEVi",expost) / p_irriData(srnuts2,cAct,"LEVL",expost) ;
    """
    v = crop_v.where(crop_v >= 1e-4, 0.0)
    L = levl.reindex(v.index).fillna(0.0)
    levi = np.minimum(v, L)
    irsh = (levi / L).where(L != 0.0, 0.0)
    return levi, irsh


def p_irriData_fao(irr2_irsh_ms, levl, irsh_before, regions, ms_of):
    r"""The regions without EUROSTAT data (Turkey's units, Albania, Bosnia and Herzegovina, Serbia, Montenegro): the
    irrigated share of the UAA from FAOSTAT (Turkey's national for its units; at least 1%, CAPRI's comment: "for WBA irsh
    is around 1%"),
    every irrigable crop with an area above 1e-4 at that share (at least 0.001), rice fully irrigated, the others
    keeping the estimate's share (l. 655-675). irr2_irsh_ms: the IRR2 share of each region or of its member state
    (TUR); levl, irsh_before: Series indexed (r, crop). Returns (LEVi, IRSH) Series indexed (r, crop) and the regions'
    IRR2 share. (CAPRI's l. 663-664 takes IRR2's LEVL, which nothing sets: its IRR2 LEVi there is 0 and is
    recomputed from the crops at l. 680, as here.)

    CAPRI's GAMS (water_database.gms l. 655-675):

        set rfaodat(rall) /set.R_TUR_NUTS2,AL000000,BA000000,CS000000,MO000000/  ;

        * --- for TUR data only available at the national level => assume same irsh
          p_irridata(R_TUR,"IRR2","IRSH",expost) = p_irridata("TUR","IRR2","IRSH",expost) ;

        *     according to FAO for WBA irsh is around 1%
          p_irridata(rfaodat,"IRR2","IRSH",expost) = max(0.01, p_irridata(rfaodat,"IRR2","IRSH",expost)) ;

          p_irridata(rfaodat,"IRR2","LEVi",expost)
            = p_irridata(rfaodat,"IRR2","LEVL",expost)*p_irridata(rfaodat,"IRR2","IRSH",expost) ;

        *     ... crop irrigated area: assume same IRSH over crops
          p_irriData(rfaodat,WAggAct,"IRSH",expost) $(p_irriData(rfaodat,WAggAct,"LEVL",expost) gt 1.e-4)
            = max(0.001,p_irriData(rfaodat,"IRR2","IRSH",expost) );

        *     ... assume that PARI is always irrigated
          p_irriData(rfaodat,"PARI","IRSH",expost) $(p_irriData(rfaodat,"PARI","LEVL",expost) gt 1.e-4) = 1 ;

        *     ...  calculate crop specific irrigated area (average IRSH)
          p_irriData(rfaodat,WAggAct,"LEVi",expost)
            = p_irriData(rfaodat,WAggAct,"IRSH",expost) * p_irriData(rfaodat,WAggAct,"LEVL",expost) ;
    """
    sh, levi, irsh = {}, {}, {}
    for r in regions:
        s = irr2_irsh_ms.get(ms_of[r], 0.0) if ms_of[r] == "TUR" else irr2_irsh_ms.get(r, 0.0)
        s = max(0.01, float(s or 0.0))
        sh[r] = s
        for c in WAGG_ACT:
            L = float(levl.get((r, c), 0.0) or 0.0)
            ir = float(irsh_before.get((r, c), 0.0) or 0.0)
            if L > 1e-4:
                ir = 1.0 if c == "PARI" else max(0.001, s)
            irsh[(r, c)] = ir
            levi[(r, c)] = ir * L
    return pd.Series(levi), pd.Series(irsh), pd.Series(sh)


def p_irriData_fao_uaa_total(irr2_irsh_ms, levl, uaar, irsh_before, regions, ms_of):
    r"""A fix of CAPRI's FAOSTAT rule (register FIX-20; setting water.fao_irrigated_area "uaa_total", not the default):
    CAPRI's p_irriData_fao puts the irrigated share of the UAA on each irrigable crop, so the regions' irrigated area is
    that share times the irrigable crops' area, not times the UAA (Turkey 2.80 Mha at the base year against FAOSTAT's
    5.31). Here the crops other than rice take one share such that rice (fully irrigated, as CAPRI) and they add up to
    the share x the UAA, at least CAPRI's share and at most 1 (the region's irrigated area is then FAOSTAT's where its
    irrigable crops are large enough). Arguments as p_irriData_fao, with uaar {region: the UAA} at the year. Returns
    (LEVi, IRSH) Series indexed (r, crop) and the regions' UAA share.

    CAPRI's GAMS: p_irriData_fao's docstring (water_database.gms l. 655-675), which this departs from in the crops'
    share."""
    sh, levi, irsh = {}, {}, {}
    for r in regions:
        s = irr2_irsh_ms.get(ms_of[r], 0.0) if ms_of[r] == "TUR" else irr2_irsh_ms.get(r, 0.0)
        s = max(0.01, float(s or 0.0))
        sh[r] = s
        area = {c: float(levl.get((r, c), 0.0) or 0.0) for c in WAGG_ACT}
        rice = area["PARI"] if area["PARI"] > 1e-4 else 0.0
        others = sum(L for c, L in area.items() if c != "PARI" and L > 1e-4)
        target = s * float(uaar.get(r, 0.0) or 0.0)
        s_c = min(1.0, max(max(0.001, s), (target - rice) / others)) if others > 0 else max(0.001, s)
        for c in WAGG_ACT:
            L = area[c]
            ir = float(irsh_before.get((r, c), 0.0) or 0.0)
            if L > 1e-4:
                ir = 1.0 if c == "PARI" else s_c
            irsh[(r, c)] = ir
            levi[(r, c)] = ir * L
    return pd.Series(levi), pd.Series(irsh), pd.Series(sh)


def p_irriData_bas(levi_years, levi_bas, levl_bas, years):
    r"""The base year's irrigated area: where the base year and the years before and after it have an irrigated area,
    their average over those years, else the base year's as before (the crop water rules', l. 503-504); at most the
    crop's base area; the share where the base area is above 1e-4 (l. 734-742, 764-765). levi_years: DataFrame indexed
    (r, crop) with one column per year; levi_bas, levl_bas: Series (r, crop); years: the three years. Returns (LEVi
    BAS, IRSH BAS) Series.

    CAPRI's GAMS (water_database.gms l. 734-742):

          p_irriData(SRNUTS2,cAct,"LEVi","BAS")
            $ sum(ayears $(p_irriData(SRNUTS2,cAct,"LEVi",ayears)), 1)
              = sum(ayears,p_irriData(SRNUTS2,cAct,"LEVi",ayears))
              /sum(ayears $(p_irriData(SRNUTS2,cAct,"LEVi",ayears)), 1);

        *     ... ensure LEVi < LEVL

          p_irriData(SRNUTS2,cAct,"LEVi","BAS") = min(p_irriData(SRNUTS2,cAct,"LEVi","BAS"),
            p_irriData(SRNUTS2,cAct,"LEVL","BAS"));

    and (l. 764-765):

          p_irriData(SRNUTS2,cAct,"IRSH","BAS") $(p_irriData(SRNUTS2,cAct,"LEVL","BAS") gt 1.e-4)
            = p_irriData(SRNUTS2,cAct,"LEVi","BAS")/p_irriData(SRNUTS2,cAct,"LEVL","BAS") ;
    """
    idx = levi_years.index.union(levi_bas.index).union(levl_bas.index)
    sub = levi_years.reindex(index=idx, columns=list(years)).fillna(0.0)
    cnt = (sub != 0.0).sum(axis=1)
    levi = levi_bas.reindex(idx).fillna(0.0).where(cnt == 0, sub.sum(axis=1) / cnt.where(cnt > 0, 1))
    L = levl_bas.reindex(idx).fillna(0.0)
    levi = np.minimum(levi, L)
    irsh = (levi / L).where(L > 1e-4)
    return levi, irsh
