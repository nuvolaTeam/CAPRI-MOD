# Feed rations: data, calibration and use

Status: revised 20 October 2026 against the code. The build history (an EU ration chosen outside the supply models,
its wiring and convergence diagnoses, response tests of that stage) was removed: since K42 the ration is chosen only
inside the regional supply models. Rations are always on (the `use_ration` switch was removed on 26 October 2026: CAPRI always has the feeding block).

## How CAPRI does it

Outside the EU, feed demand is a market function with feed-price elasticities (`p_ElasFeed`); in capri-mod
`feed_demand_nonEU.csv` (`tools/build/build_feed_demand_nonEU.py`, CAPRI's 2030 calibration, K43).

In the EU there is no feed-demand elasticity: the ration is chosen inside each regional supply model
(`supply/supply_model.gms`). For every region and animal activity the feed input coefficients `v_feedInpCoeff(feed)`
are variables, with the feeds' cost and CAPRI's feed PMP term (QUADRF_) in the objective, and FEDUSE_ (feed use =
per-head feed x herd) linking them to the fodder balances and the feed markets. In star 3.0's simulation (feed version
`_pw`) the only requirement constraints are REQSE_, energy and crude protein, as equalities;
REQSN_, MAXSHR_ and MINSHR_ (dry matter and feed shares) are left out of the model
(supply_model_e_list_linear.gms:48-51). Feed demand for the EU market is the sum over regions and animals of heads x
chosen coefficients, so it responds to relative feed prices while the requirements tie the total to herd sizes.

CAPRI's requirements change with mitigation options (low-N feeding on protein, breeding for feed efficiency, milk-yield
genetics, nitrate replacing protein, linseed supplying energy and protein); in capri-mod these are columns of the
regional model that act on the requirement rows (`docs/MITIGATION_IN_SUPPLY.md`).

## Data (CAPRI 2017 regional results, `res_17*`)

Built by `tools/build/build_feed_ration.py` (`capri_data/2017/feed/feed_ration_2017.csv`): per region and CAPRI animal
activity, the base ration per head per year (kg of fresh feed by feed group: grass `FGRA`, fodder maize `FMAI`, other
fodder `FOFA`, roots `FROO`, straw `FSTR`, cereals `FCER`, protein-rich `FPRO`, energy-rich `FENE`, milk feeds `FMIL`,
other `FOTH`, ...), the requirements per head per day (energy `ENNE`, crude protein `CRPR`, dry matter `DRMN`/`DRMX`)
and `DAYS`; per member state (and region where present) the nutrient contents per kg of fresh feed (`ENNE`, `CRPR`,
dry matter `DRMA`) and unit values (`UVAG`). The model's aggregated activities (dairy = low + high yield, pigs, ...)
take summed requirements (REGISTERED aggregation).

Identity check of the data (made when the data were built, over 4,518 region x animal cases): ration x contents /
days = requirement to a median of 0.00% for energy and protein; fattening bulls and heifers carry a surplus of about
2%.

Base intake can lie above CAPRI's dry-matter maximum. CAPRI does not impose raw bounds: at calibration it trims the
requirements to the data (`p_trimFeed` turns `p_animReq` into `v_animReq` in REQSN_/REQSE_), so the observed base
ration is feasible by construction. capri-mod does the same: each requirement is set to include the base ration
(in the NLP form the requirement equals the base ration's supply). The dry-matter maximum also bounds each single feed
at 10 x (`set_supply_bounds.gms`).

## Feed PMP (`pmp_terms/define_const_pmp_param.gms`, Part I)

Each feed coefficient carries a cost x (CNST + 1/2 SLOP x):

- SLOP: CAPRI's own calibrated slope where `pmppar_17XX.gdx` has one (`p_pmpFeedInpCoeff`, aggregated to the model's
  animals), else CAPRI's formula, SLOP = (1 / |eps_feed|) x max(price, 10% of the cereal price) / x_ref, with x_ref
  the base feeding (CAPRI: at least 10% of the sector's dry-matter share; identical for feeds with at least 10% of dry
  matter; REGISTERED). CAPRI adds these terms to the profit it maximises: that reading explains marginal feed costs by
  nutrient prices to a median 4.6% residual, the opposite reading 54.5% (check made when the slopes were received).
- Assumed own-price feed elasticities (`supply/pmp_elas.gms`): cereals and fodder -10, protein-rich -5, other -1,
  energy-rich, milk feeds and straw -0.5 (the in-code comment says 0.1; the values are what count).
- CNST from the first-order conditions at base, so the observed base ration is optimal at base prices.
- Feeds with no assumed elasticity in CAPRI (FRMI, FPRI, FENI) have no PMP term; capri-mod holds them at their base
  quantity per head.

## Use in the model

`capri_mod/feed/ration.py` builds one `Ration` per region and animal (feeds, base ration, contents, trimmed
requirements, share limits, PMP terms). These are the data of the feeding block inside the regional models, and the
ration is chosen only there (as CAPRI):

- NLP form (default): REQSE_ equalities for energy and protein, FEDUSE_ bilinear, QUADRF_ per head, feed bounds; no
  dry-matter or share rows, as CAPRI's `_pw` simulation. The CNST are recalibrated so that the base ration is optimal
  under REQSE_ alone (`capri_regional_nlp.calibrate_feed_terms`), and the regional calibration makes the whole base a
  first-order point.
- Conic form (removed 26 October 2026): requirements as inequalities, plus the dry-matter and share rows below, with
  total feed as the variable.

Feed prices: tradable bulks (FCER, FPRO, FENE, FOTH, FMIL) at the member state's bulk price (CAPRI's unit value of the
bulk: its 2030 baseline's, moved in a scenario by arm/set_prices.gms; `docs/FEED_MARKETS.md`); home-grown fodder is not priced but valued through its balance
(`docs/FODDER_BALANCE.md`).

The older path without feeding inside (an EU ration chosen outside the supply models at current feed prices, with the
share rules) was removed with the conic form on 26 October 2026.

### The cattle members' own rations (`supply.cattle_member_terms`, on by default since 28 November 2026; the same setting gives them their premiums' changes, capri_mod/policy/premium_response.py)

CAPRI feeds each of its cattle activities (v_feedingStuff, REQSE_, QUADRF_ per MAACT): DCOL and DCOH in the model's
dairy cows, BULL and BULH in its bulls, HEIL, HEIH and HEIR in its heifers, CAMF, CAMR, CAFF and CAFR in its calves.
The model holds them as its animal X plus the split columns z, the members' herds x_m = s_m X + sum_k E_mk z_k
(`supply/livestock.py`). With the setting each member is a feeding unit of the regional NLP on its herd x_m: its own
feed variables, REQSE_ rows, feed bounds and QUADRF_ terms, the fodder balances over the members' feed, the model
animal's feed the members' sum.

- The member's ration and requirements: the model animal's times the member's profile per stall-year
  (`chain_ration_members_2030.csv`, the ported feed chain's start, which reproduces CAPRI's 2030 simulation start per
  activity, `tools/check/check_feed_chain_2030.py`), normalised to the model's base member shares s_m, so that the
  members' rations on their herds sum to the animal's at the base (the shares and the chain's stall shares agree
  within 4e-7). The model's animals are in stalls, CAPRI's items per animal produced: per stall-year an activity of
  fattening length D turns over 365 / D animals (`tools/build/build_ration_trajectory_2030.py` member_rows).
- The feed PMP slopes: CAPRI's SLOP per activity (`feed_slope_members_2030.csv`, its 2030 calibration) on the stall
  basis (x DAYS / 365) and scaled so that the members' terms at the base sum to the animal's (`feed/ration.py`
  member_slopes).
- The calibration: the split columns are calibrated as CAPRI's member activities (their residual their linear term),
  so the fodders' multipliers at the base are their base values.
- The members' herds are variables h_m >= 0 (CAPRI's v_actLevl per activity) tied to the columns by an equality row:
  as a linear form of the columns a herd could fall below 0 within the solver's tolerance, and its feed's PMP terms
  then became unbounded; a feed the member's base ration does not hold is held at 0 (its formula slope is
  prohibitive). The options' requirement changes (breeding, low-nitrogen feed) change each member's requirement per
  head by the animal's relative change, d z / (R X), as CAPRI's shares of every activity's heads.
- Departures from CAPRI: the feed-share rules are the model animal's (CAPRI's p_maxFeedShare per activity); the
  options' adoption is one share for all the animal's members (CAPRI's v_Miti per activity); the linseed's fat limit (SupplementPerc_) is the animal's, on the
  members' feed at their base shares of the herd. Where a member of the profile has no split row in a region (or the
  reverse), the animal keeps its own ration.
- The accounts: the members' herds and feed are in the results (SupplyResult member_levels, member_feed_t); the
  enteric CH4 follows the feed (the members' sum); the manure CH4 takes each member's own per stall-year
  (EnvironmentalModule._member_ch4man_delta, the profile's ghg_CH4MAN); the manure N, P and K already follow the
  splits (dmann_rel). The income accounts (MGVA, PRME) count the splits' members at the model animal's margin and
  premium per head (the composition effect of the shifts z: small, the members' shares barely move).

## Feed-share rules (`feed/req_or_man_fnc.gms`)

On a dry-matter basis, relative to the current total intake (`share_rules` in `ration.py`); used in the conic form,
in the outside ration and in the rations' calibration, not in the NLP form:

- fixed rules: ruminants protein <= 0.3, energy-rich <= 0.1; dairy cows, fattening bulls, calves cereals >= 0.2,
  protein >= 0.1; heifers cereals and protein >= 0.05; suckler cows cereals >= 0.05; non-ruminants cereals >= 0.6,
  protein <= 0.2 (sows 0.3), energy-rich 0.05-0.15, no fodder; other feeds >= 0.005 (0.001 sheep, suckler cows);
- data-driven rules: fibre-rich minimums from the region's fodder-energy shares (CAPRI's factors; calves and sheep and
  goats take the mean factor of their two CAPRI activities, REGISTERED), straw 0.01-0.05 for ruminants where straw is
  produced, sheep's non-fodder feeds <= 0.2, calves' milk feeds and COMF, and the member state's maximum share of other
  feeds;
- bounds the base violates are widened to the base share (relative tolerance 1e-6); the dry-matter bounds likewise.

Requirements per year are CAPRI's per-day requirements x CAPRI's `DAYS` (`tools/build/build_feed_ration.py`).

REGISTERED: nutrient shadow prices at base fitted by non-negative least squares to feed prices (standing in for the
duals of CAPRI's calibration step).
