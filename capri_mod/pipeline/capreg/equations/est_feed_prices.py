r"""CAPREG's estimation of the bulk feed prices at the base year (feed/est_feed_prices.gms; CAPRI star 3.0, the first
step of feed/fedtrm.gms in CAPREG's base-year task, capreg.gms l. 2065).

CAPRI's purpose (est_feed_prices.gms l. 7-9): "Estimate feed prices for bulk such as to exhaust feed costs from economic
accounts while ensuring plausible prices given energy and protein content". Two steps (l. 27-36):

1. m_estProtEnergyPriceInFeed: the prices of energy (ENNE) and crude protein (CRPR) in feed, fitted to the known prices
   of four ingredients (SOYC, AFIS, AMAN, BARL; German ex-post prices);
2. m_hpdFeedPriceToEAA: the member state's bulk feed prices closest to the energy and protein value of each bulk, such
   that the bulks' net feed use valued at them equals the purchased feed of the economic accounts (EAAP, else EAAB);
   the fodder's prices (FODDI) are fixed at CAPREG's earlier estimate (feed/fodprcY.gms, the time series task).

The results are the bulks' unit values UVAG and UVAP of the member state, copied to its regional units, and the animal
activities' output value TOOU, input value without feed TOIN and gross value added before feed MGVA.

The state is EstFeedPricesState, for one member state and its regional units: CAPREG runs one member state at a time
(%MSLONG%), so CAPRI's sums over MS are over this one. CAPREG's base-year task runs without %runoveryears%, so the time
dimension is "Y" (l. 41).

CAPRI solves both models with CONOPT. Both are convex: the first a least-squares fit with lower bounds (solved here by
bounded-variable least squares), the second a weighted least-squares distance under one linear equation and lower bounds
(solved here from its optimality conditions, which give each price as a function of the equation's multiplier). Both
give the optimum CONOPT converges to, within its tolerance.

One function per CAPRI statement block. Departures from CAPRI: none in the functions. Not ported: the solver options
(SOLPRINT, OPTFILE, ITERLIM, RESLIM, HOLDFIXED, SOLVELINK) and the killing of the symbols at the end (l. 290-294).
"""
from __future__ import annotations

import csv
import math
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
from scipy.optimize import lsq_linear

PARAMS = Path(__file__).resolve().parents[4] / "capri_data" / "2017" / "feed" / "est_feed_prices_params.csv"

#: GAMS's EPS in a comparison of a marginal: the smallest value that counts as not zero
EPS = 1e-300
#: the bisection's steps on the multiplier of EAAFeed_ (each halves the bracket: 200 reach the precision of a float)
BISECTION_STEPS = 200
#: the residual of EAAFeed_ that still counts as feasible, relative to the accounts' value: CONOPT's default feasibility
#: tolerance (RTNWMA, 1e-7). p_checkEAA can set the accounts' value to exactly the feeds' value at their lower bounds,
#: which floating point then misses by about 1e-13
FEASIBILITY_TOLERANCE = 1e-7


@dataclass
class EstFeedPricesState:
    """CAPRI's symbols of the bulk feed price estimation for one member state MS (a CAPRI code: DK000000, TUR).

    DATA {(region, column, row): value} at "Y"; RS the member state's regional units (the member state, its NUTS 1 and
    NUTS 2 regions: CAPREG's RS, capreg.gms l. 255-259, with RS(NUTS1) of feed/prep_req.gms l. 101); MAP_RR the pairs
    (member state, regional unit) of CAPRI's region map within them. The sets: FEED, FODDI, FEED_TRD, MAACT, FOUT and
    the pairs FEED_TO_O (feed, product), PACT_TO_O (activity, output), PACT_TO_I (activity, input).
    p_ingredientPrices {ingredient: DM per 100 kg} and p_nutCont {(ingredient, requirement): content} are CAPRI's
    literal data (read_params).

    The results: v_nutrientPrices {requirement: price}, p_EAAValueFeed, p_totFeedQuant, p_supportFeedPrice {feed:
    price}, p_relEstimatedEAA, v_feedPrice_LO and v_feedPrice_L {feed: price}, v_feedPrice_fixed (the feeds fixed),
    p_foddValue, p_checkEAA, p_nRepeatedSolves and solve_log (one line per solve)."""
    MS: str
    RS: frozenset
    MAP_RR: frozenset
    DATA: dict
    FEED: tuple
    FODDI: frozenset
    FEED_TRD: frozenset
    MAACT: tuple
    FOUT: frozenset
    FEED_TO_O: frozenset
    PACT_TO_O: frozenset
    PACT_TO_I: frozenset
    p_ingredientPrices: dict
    p_nutCont: dict
    v_nutrientPrices: dict = field(default_factory=dict)
    p_EAAValueFeed: float = 0.0
    p_totFeedQuant: float = 0.0
    p_supportFeedPrice: dict = field(default_factory=dict)
    p_relEstimatedEAA: float = 0.0
    v_feedPrice_LO: dict = field(default_factory=dict)
    v_feedPrice_L: dict = field(default_factory=dict)
    v_feedPrice_fixed: set = field(default_factory=set)
    p_foddValue: float = 0.0
    p_checkEAA: float = 0.0
    p_nRepeatedSolves: int = 0
    solve_log: list = field(default_factory=list)

    def value(self, region: str, column: str, row: str) -> float:
        """DATA(region, column, row, "Y"), 0 where CAPRI holds none."""
        return self.DATA.get((region, column, row), 0.0)


def read_params(path: Path = PARAMS) -> tuple[dict, dict]:
    """CAPRI's literal data of est_feed_prices.gms (capri_data/2017/feed/est_feed_prices_params.csv,
    tools/build/build_est_feed_prices_params.py): (p_ingredientPrices {ingredient: DM per 100 kg}, p_nutCont
    {(ingredient, requirement): content} for the selected ingredients and REQP)."""
    ingredient_prices, nutrient_contents = {}, {}
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if row["symbol"] == "p_ingredientPrices":
                ingredient_prices[row["key1"]] = float(row["value"])
            elif row["symbol"] == "p_nutCont":
                nutrient_contents[(row["key1"], row["key2"])] = float(row["value"])
    return ingredient_prices, nutrient_contents


def REQP(st: EstFeedPricesState) -> tuple:
    """CAPRI's REQP(REQSC), "Requirements entering the estimation of feed prices" (l. 64): ENNE and CRPR, the
    requirements of p_nutCont in the parameter file, in its order."""
    return tuple(dict.fromkeys(requirement for _, requirement in st.p_nutCont))


def p_ingredientPrices_to_EUR_per_t(st: EstFeedPricesState) -> dict:
    r"""The known ingredient prices from DM per 100 kg to EUR per tonne.

    CAPRI's GAMS (feed/est_feed_prices.gms l. 80-82):

        *   --- convert from DM to EURO and per 100 kg to per 1000 kg
        *
            p_ingredientPrices(selectedIngredients) = p_ingredientPrices(selectedIngredients) / 1.82 * 10.;

    Departures from CAPRI: none (1.82 is CAPRI's rate, DM per EUR). Returns {ingredient: EUR per tonne}."""
    return {ingredient: price / 1.82 * 10.0 for ingredient, price in st.p_ingredientPrices.items()}


def m_estProtEnergyPriceInFeed(st: EstFeedPricesState) -> None:
    r"""The prices of energy and crude protein in feed that best explain the four ingredients' known prices.

    CAPRI's GAMS (feed/est_feed_prices.gms l. 84-103):

            POSITIVE VARIABLE v_nutrientPrices(REQP) "Estimated price for energy and protein in feedingstuff";
        *
            v_nutrientPrices.LO(REQP) = 10.;
        *
            OBJEP_ .. v_obje
        *
                =E= SUM(selectedIngredients,
        *
        *              --- squared difference between given prices of ingredients
        *                  and the estimated value based on energy and protein content
        *
                         SQR( p_ingredientPrices(selectedIngredients)
                              -SUM(REQP, v_nutrientPrices(REQP)*p_nutCont(selectedIngredients,REQP))) );
        *
            MODEL  m_estProtEnergyPriceInFeed "Model to estimate protein and energy prices"  / OBJEP_ /;
            ...
            SOLVE m_estProtEnergyPriceInFeed MINIMIZING v_obje USING NLP;

    In our notation: min over v >= 10 of sum_i (price_i - sum_q v_q content_iq)^2, a least-squares fit with lower
    bounds, solved by bounded-variable least squares (its optimum is unique where the contents' matrix has full
    column rank, as here).

    Departures from CAPRI: the solver (CONOPT in CAPRI); the optimum is the same."""
    requirements = REQP(st)
    prices_eur_per_t = p_ingredientPrices_to_EUR_per_t(st)
    ingredients = tuple(prices_eur_per_t)
    contents = np.array([[st.p_nutCont.get((ingredient, requirement), 0.0) for requirement in requirements]
                         for ingredient in ingredients])
    known_prices = np.array([prices_eur_per_t[ingredient] for ingredient in ingredients])
    fit = lsq_linear(contents, known_prices, bounds=(10.0, np.inf), method="bvls", tol=1e-14)
    st.v_nutrientPrices = dict(zip(requirements, (float(price) for price in fit.x)))


def p_EAAValueFeed_and_p_totFeedQuant(st: EstFeedPricesState) -> None:
    r"""The purchased feed's value in the economic accounts and the total feed quantity.

    CAPRI's GAMS (feed/est_feed_prices.gms l. 118-124):

        *    --- given value from EAA for purchased feed
        *
             p_EAAValueFeed(MS %addtimedim%) = DATA(MS,"EAAP","FEED",%timedim%) $ DATA(MS,"EAAP","FEED",%timedim%)
                         +DATA(MS,"EAAB","FEED",%timedim%) $ (NOT DATA(MS,"EAAP","FEED",%timedim%));
        *
        *    --- total ammout of feed consumed in fresh product weight
        *
             p_totFeedQuant  (MS %addtimedim%) = SUM(FEED, DATA(MS,"NETF",FEED,%timedim%));

    Departures from CAPRI: none (p_totFeedQuant is not read further on, in CAPRI as here)."""
    at_producer_prices = st.value(st.MS, "EAAP", "FEED")
    st.p_EAAValueFeed = at_producer_prices if at_producer_prices else st.value(st.MS, "EAAB", "FEED")
    st.p_totFeedQuant = sum(st.value(st.MS, "NETF", feed) for feed in st.FEED)


def p_supportFeedPrice(st: EstFeedPricesState) -> None:
    r"""The expected prices of the bulks: their energy and protein valued at the estimated prices; the fodder's its
    earlier estimate.

    CAPRI's GAMS (feed/est_feed_prices.gms l. 126-134):

        *    --- energy, protein and dry matter content based on
        *        point estimated feed prices
        *
             p_supportFeedPrice(MS,FEED %addtimedim%)  = SUM(REQP, DATA(MS,REQP,FEED, %timedim%) * v_nutrientPrices.L(REQP));
        *
        *    --- prices for fodder is estimated before in fixed in the
        *        following
        *
             p_supportFeedPrice(MS,FODDI %addtimedim%) = DATA(MS,"UVAG",FODDI,%timedim%);

    Departures from CAPRI: none."""
    st.p_supportFeedPrice = {feed: sum(st.value(st.MS, requirement, feed) * price
                                       for requirement, price in st.v_nutrientPrices.items())
                             for feed in st.FEED}
    for feed in st.FEED:
        if feed in st.FODDI:
            st.p_supportFeedPrice[feed] = st.value(st.MS, "UVAG", feed)


def p_relEstimatedEAA(st: EstFeedPricesState) -> None:
    r"""The expected prices of the traded bulks scaled so that all feed valued at the expected prices matches the
    economic accounts.

    CAPRI's GAMS (feed/est_feed_prices.gms l. 137-155):

             PARAMETER p_relEstimatedEAA    "Estimated costs of purchased feed against EAA";
        *
        *    --- costs for all feed according to prices define above
        *
             p_relEstimatedEAA(MS %addtimedim%) = SUM(FEED, DATA(MS,"NETF",FEED,%timedim%) * p_supportFeedPrice(MS,FEED %addtimedim%) * 0.001);
        *
        *    --- scaling factor between estimated value and value from EAA
        *
             p_relEstimatedEAA(MS %addtimedim%) $ p_EAAValueFeed(MS %addtimedim%) = p_relEstimatedEAA(MS %addtimedim%)/p_EAAValueFeed(MS %addtimedim%);
        *
        *   ---- scale expected prices to match EAA
        *
             p_supportFeedPrice(MS,Feed_Trd %addtimedim%) $ p_relEstimatedEAA(MS %addtimedim%)
                  = p_supportFeedPrice(MS,Feed_Trd %addtimedim%) / p_relEstimatedEAA(MS %addtimedim%);

    Departures from CAPRI: none."""
    feed_value_at_expected_prices = sum(st.value(st.MS, "NETF", feed) * st.p_supportFeedPrice[feed] * 0.001
                                        for feed in st.FEED)
    st.p_relEstimatedEAA = feed_value_at_expected_prices
    if st.p_EAAValueFeed:
        st.p_relEstimatedEAA = feed_value_at_expected_prices / st.p_EAAValueFeed
    if st.p_relEstimatedEAA:
        for feed in st.FEED:
            if feed in st.FEED_TRD:
                st.p_supportFeedPrice[feed] /= st.p_relEstimatedEAA


def v_feedPrice_start(st: EstFeedPricesState) -> None:
    r"""The feed prices start at the expected prices.

    CAPRI's GAMS (feed/est_feed_prices.gms l. 189-191):

        * --- starting values and bounds
        *
          v_feedPrice.L (MS,FEED %addtimedim%) = p_supportFeedPrice(MS,FEED %addtimedim%);

    v_feedPrice is a free variable (l. 159): its lower bound is minus infinity until set below.

    Departures from CAPRI: none."""
    st.v_feedPrice_L = dict(st.p_supportFeedPrice)
    st.v_feedPrice_LO = {feed: -math.inf for feed in st.FEED}


def v_feedPrice_LO_from_products(st: EstFeedPricesState) -> None:
    r"""The lower bound of a bulk's price: 75% of the feed-use-weighted price of its products (the producer price, else
    the farm price, else half the consumer price).

    CAPRI's GAMS (feed/est_feed_prices.gms l. 193-201):

        * --- lower bound: 75% of the selling value of the feed stuff for farm products,
        *                      or 75%*50% of the product price for final products
        *
          v_feedPrice.LO(MS,FEED %addtimedim%) $ SUM(FEED_TO_O(FEED,ROWS),DATA(MS,"FEDM",ROWS,%timedim%))
            = 0.75 * SUM(FEED_TO_O(FEED,ROWS),
               DATA(MS,"FEDM",ROWS,%timedim%)*(DATA(MS,"UVAG",ROWS,%timedim%)
                                         +DATA(MS,"PRIC",ROWS,%timedim%)      $ ( NOT DATA(MS,"UVAG",ROWS,%timedim%))
                                         +0.50*DATA(MS,"UVAD",ROWS,%timedim%) $ ( NOT (DATA(MS,"UVAG",ROWS,%timedim%)+DATA(MS,"PRIC",ROWS,%timedim%)))))/
                    SUM(FEED_TO_O(FEED,ROWS), DATA(MS,"FEDM",ROWS,%timedim%));

    Departures from CAPRI: none."""
    for feed in st.FEED:
        products = [product for bulk, product in st.FEED_TO_O if bulk == feed]
        feed_use = sum(st.value(st.MS, "FEDM", product) for product in products)
        if not feed_use:
            continue
        weighted_price = 0.0
        for product in products:
            producer_price = st.value(st.MS, "UVAG", product)
            farm_price = st.value(st.MS, "PRIC", product)
            consumer_price = st.value(st.MS, "UVAD", product)
            product_price = (producer_price
                             + (farm_price if not producer_price else 0.0)
                             + (0.50 * consumer_price if not (producer_price + farm_price) else 0.0))
            weighted_price += st.value(st.MS, "FEDM", product) * product_price
        st.v_feedPrice_LO[feed] = 0.75 * weighted_price / feed_use


def v_feedPrice_LO_from_cereals(st: EstFeedPricesState) -> None:
    r"""The lower bound of a bulk's price at least its expected price in the ratio of the cereals' lower bound to their
    expected price.

    CAPRI's GAMS (feed/est_feed_prices.gms l. 203-209):

        * --- use ratio for cereals (typically good data for producer prices, and important
        *                            part of total feed consumption) as further safeguard
        *     will also generate a lower bound if no price data for components were available
        *
          v_feedPrice.LO(MS,FEED %addtimedim%)
             = MAX(v_feedPrice.LO(MS,FEED %addtimedim%), p_supportFeedPrice(MS,FEED %addtimedim%) * v_feedPrice.LO(MS,"FCER" %addtimedim%)
                                            /p_supportFeedPrice(MS,"FCER" %addtimedim%));

    GAMS's arithmetic with minus infinity: a positive factor keeps it, a zero factor gives 0.

    Departures from CAPRI: none."""
    cereals_lower_bound = st.v_feedPrice_LO["FCER"]
    cereals_expected_price = st.p_supportFeedPrice["FCER"]
    if not cereals_expected_price:
        raise ValueError(f"{st.MS}: p_supportFeedPrice(FCER) is 0, CAPRI's statement divides by it")
    for feed in st.FEED:
        expected_price = st.p_supportFeedPrice[feed]
        if math.isinf(cereals_lower_bound):
            bound_from_cereals = 0.0 if expected_price == 0.0 else math.copysign(math.inf, cereals_lower_bound
                                                                                 * expected_price
                                                                                 / cereals_expected_price)
        else:
            bound_from_cereals = expected_price * cereals_lower_bound / cereals_expected_price
        st.v_feedPrice_LO[feed] = max(st.v_feedPrice_LO[feed], bound_from_cereals)


def p_supportFeedPrice_above_LO(st: EstFeedPricesState) -> None:
    r"""An expected price below the lower bound is raised to 1.2 times the bound; the fodder's prices are fixed at
    their earlier estimate.

    CAPRI's GAMS (feed/est_feed_prices.gms l. 211-218):

        * --- expected prices if below threshold defined above
        *
          p_supportFeedPrice(MS,FEED %addtimedim%) $ ( (p_supportFeedPrice(MS,FEED %addtimedim%) LT v_feedPrice.LO(MS,FEED %addtimedim%)) )
                     = v_feedPrice.LO(MS,FEED %addtimedim%)*1.2;
        *
        * --- for non-tradable feeding stuff use internal price derived in "fodprcY.gms"
        *
          v_feedPrice.FX(MS,FODDI %addtimedim%)  = DATA(MS,"UVAG",FODDI,%timedim%);

    .FX sets the level and both bounds.

    Departures from CAPRI: none."""
    for feed in st.FEED:
        if st.p_supportFeedPrice[feed] < st.v_feedPrice_LO[feed]:
            st.p_supportFeedPrice[feed] = st.v_feedPrice_LO[feed] * 1.2
    for feed in st.FEED:
        if feed in st.FODDI:
            fodder_price = st.value(st.MS, "UVAG", feed)
            st.v_feedPrice_L[feed] = fodder_price
            st.v_feedPrice_LO[feed] = fodder_price
            st.v_feedPrice_fixed.add(feed)


def p_checkEAA(st: EstFeedPricesState) -> None:
    r"""Where the accounts' feed value cannot cover the fodder's value and the bulks' feed use at their lower bounds,
    the accounts' value is raised to cover them.

    CAPRI's GAMS (feed/est_feed_prices.gms l. 220-237):

        * --- determine the fixed value of the non-tradeable fodder
        *
          PARAMETER p_foddValue(RALL %addtimedim_ast%) "Aggregated value of all non-tradeable feed";
        *
          p_foddValue(MS %addtimedim%) = SUM(FODDI, v_feedPrice.L(MS,FODDI %addtimedim%) * DATA(MS,"NETF",FODDI,%timedim%)) * 0.001;
        *
        * --- check if the EAAP value for all feedingstuff minus the value of fodder
        *     is less then the thresholds defined above (EAA value is nonsense ..)
        *
          PARAMETER p_checkEAA(RALL %addtimedim_ast%) "Difference between feed value in EAA and estimated value";

          p_CheckEAA(MS %addtimedim%) = p_EAAValueFeed(MS %addtimedim%) - p_foddValue(MS %addtimedim%)
                           - SUM(FEED $ ((NOT FODDI(FEED)) and DATA(MS,"FEDM",FEED,%timedim%)),
                                  v_feedPrice.LO(MS,FEED %addtimedim%)*DATA(MS,"FEDM",FEED,%timedim%)*0.001);
        *
        * --- if the  value is too low, correct EEA
        *
          p_EAAValueFeed(MS %addtimedim%) $ (p_checkEAA(MS %addtimedim%) LT 0) = p_EAAValueFeed(MS %addtimedim%) - p_checkEAA(MS %addtimedim%);

    Departures from CAPRI: none (a lower bound of minus infinity in the sum gives plus infinity, as in GAMS)."""
    st.p_foddValue = sum(st.v_feedPrice_L[feed] * st.value(st.MS, "NETF", feed) for feed in st.FEED
                         if feed in st.FODDI) * 0.001
    bulks_at_lower_bounds = sum(st.v_feedPrice_LO[feed] * st.value(st.MS, "FEDM", feed) * 0.001 for feed in st.FEED
                                if feed not in st.FODDI and st.value(st.MS, "FEDM", feed))
    st.p_checkEAA = st.p_EAAValueFeed - st.p_foddValue - bulks_at_lower_bounds
    if st.p_checkEAA < 0:
        st.p_EAAValueFeed = st.p_EAAValueFeed - st.p_checkEAA


def _solve_hpd_feed_price(st: EstFeedPricesState) -> tuple[bool, dict, dict]:
    r"""One solve of m_hpdFeedPriceToEAA for the member state, from its optimality conditions.

    The model (feed/est_feed_prices.gms l. 162-176):

            EAAFeed_(MS %addtimedim%) ..  p_EAAValueFeed(MS %addtimedim%) =E= SUM( FEED, v_feedPrice(MS,FEED %addtimedim%) * DATA(MS,"NETF",FEED,%timedim%) * 0.001);
        ...
            hdpFeedPrice_.. v_hdp =E=
                              SUM( (MS,FEED %addtimedim%) $ p_supportFeedPrice(MS,FEED %addtimedim%),
                                SQR((v_feedPrice(MS,FEED %addtimedim%) - p_supportFeedPrice(MS,FEED %addtimedim%))/(p_supportFeedPrice(MS,FEED %addtimedim%)+10)));

    In our notation, with s_f the expected price, n_f = NETF_f / 1000, w_f = (s_f + 10)^2 and E the accounts' value:
    min sum_f (v_f - s_f)^2 / w_f subject to sum_f n_f v_f = E, v_f >= LO_f, the fodder fixed. The conditions give
    v_f(mu) = max(LO_f, s_f + mu n_f w_f / 2) for the multiplier mu of EAAFeed_; sum_f n_f v_f(mu) rises with mu, so
    mu is found by bisection. Where no mu meets the equation (the feeds at their lower bounds already exceed E), the
    model is infeasible: CONOPT's least infeasible point has every feed with feed use at its lower bound. That point
    counts as feasible where it misses the equation by no more than CONOPT's tolerance (FEASIBILITY_TOLERANCE).

    A feed in the equation but outside the objective (expected price 0, NETF not 0) would leave the optimum undefined:
    it stops the solve, naming the feed.

    Returns (feasible, levels {feed: price}, at_bound_with_marginal {feed: True where the feed ends at its lower bound
    with a marginal other than 0})."""
    free_feeds = [feed for feed in st.FEED if feed not in st.v_feedPrice_fixed]
    feed_use = {feed: st.value(st.MS, "NETF", feed) * 0.001 for feed in st.FEED}
    undefined = [feed for feed in free_feeds if not st.p_supportFeedPrice[feed] and feed_use[feed]]
    if undefined:
        raise ValueError(f"{st.MS}: feeds in EAAFeed_ without an expected price, the optimum is not unique: {undefined}")
    fixed_value = sum(st.v_feedPrice_L[feed] * feed_use[feed] for feed in st.v_feedPrice_fixed)
    target = st.p_EAAValueFeed - fixed_value

    def price_at(feed: str, multiplier: float) -> float:
        expected_price = st.p_supportFeedPrice[feed]
        if not expected_price:
            return max(st.v_feedPrice_LO[feed], st.v_feedPrice_L[feed])
        unconstrained = expected_price + multiplier * feed_use[feed] * (expected_price + 10.0) ** 2 / 2.0
        return max(st.v_feedPrice_LO[feed], unconstrained)

    def feed_value(multiplier: float) -> float:
        return sum(feed_use[feed] * price_at(feed, multiplier) for feed in free_feeds)

    value_at_lower_bounds = sum(feed_use[feed] * st.v_feedPrice_LO[feed] for feed in free_feeds if feed_use[feed])
    tolerance = FEASIBILITY_TOLERANCE * max(1.0, abs(st.p_EAAValueFeed))
    if value_at_lower_bounds >= target - tolerance:
        # the feeds with feed use at their lower bounds: the only feasible point (p_checkEAA makes the accounts' value
        # exactly that in the member states it corrects), or the least infeasible one
        levels = {feed: (st.v_feedPrice_LO[feed] if feed_use[feed] else price_at(feed, 0.0)) for feed in free_feeds}
        feasible = value_at_lower_bounds <= target + tolerance
        return feasible, levels, {feed: bool(feed_use[feed]) for feed in free_feeds}
    lower, upper = -1.0, 1.0
    while feed_value(lower) > target:
        lower *= 2.0
    while feed_value(upper) < target:
        upper *= 2.0
    for _ in range(BISECTION_STEPS):
        middle = (lower + upper) / 2.0
        if feed_value(middle) < target:
            lower = middle
        else:
            upper = middle
    multiplier = (lower + upper) / 2.0
    levels = {feed: price_at(feed, multiplier) for feed in free_feeds}
    at_bound_with_marginal = {}
    for feed in free_feeds:
        expected_price = st.p_supportFeedPrice[feed]
        unconstrained = (expected_price + multiplier * feed_use[feed] * (expected_price + 10.0) ** 2 / 2.0
                         if expected_price else st.v_feedPrice_L[feed])
        at_bound_with_marginal[feed] = (levels[feed] == st.v_feedPrice_LO[feed]
                                        and abs(unconstrained - st.v_feedPrice_LO[feed]) > EPS)
    return True, levels, at_bound_with_marginal


def m_hpdFeedPriceToEAA(st: EstFeedPricesState) -> None:
    r"""The bulk feed prices consistent with the economic accounts, re-solved with lower bounds cut by 20% where the
    model is infeasible, at most ten times.

    CAPRI's GAMS (feed/est_feed_prices.gms l. 239-264):

        * --- solve the problem
        *
          scalar p_nRepeatedSolves "Number of trials to fix infeasibilities";

          IF ( SUM((MS %addtimedim%) , p_EAAValueFeed(MS %addtimedim%)) NE 0,
        *
             m_hpdFeedPriceToEAA.numinfes = 1;
             p_nRepeatedSolves             = 0;

             While( (m_hpdFeedPriceToEAA.numinfes ne 0) and (p_nRepeatedSolves < 10),

                SOLVE m_hpdFeedPriceToEAA MINIMIZING v_hdp USING NLP;
        *
        *       --- in case of infeasibilities, decrease lower bounds on feed price
        *
                v_feedPrice.LO(MS,FEED %addtimedim%) $ ( (v_feedPrice.L(MS,FEED%addtimedim%) EQ v_feedPrice.LO(MS,FEED%addtimedim%))
                                            and (abs(v_feedPrice.M(MS,FEED%addtimedim%)) GT EPS))
                   = v_feedPrice.LO(MS,FEED%addtimedim%) * 0.8;
                p_nRepeatedSolves = p_nRepeatedSolves + 1;
             );
             if ( EXECERROR > 0, abort "internal error in %system.fn%, line %system.incline%");
          );

    The bounds are cut after every solve, the feasible one included (they are not read after it). Where the accounts'
    value is 0, the prices stay at their start (v_feedPrice_start).

    Departures from CAPRI: the solver (CONOPT in CAPRI; _solve_hpd_feed_price)."""
    st.p_nRepeatedSolves = 0
    if st.p_EAAValueFeed == 0:
        st.solve_log.append(f"{st.MS}: p_EAAValueFeed is 0, m_hpdFeedPriceToEAA not solved")
        return
    infeasible = True
    while infeasible and st.p_nRepeatedSolves < 10:
        feasible, levels, at_bound_with_marginal = _solve_hpd_feed_price(st)
        st.v_feedPrice_L.update(levels)
        for feed, cut in at_bound_with_marginal.items():
            if cut:
                st.v_feedPrice_LO[feed] = st.v_feedPrice_LO[feed] * 0.8
        st.p_nRepeatedSolves += 1
        infeasible = not feasible
        st.solve_log.append(f"{st.MS}: solve {st.p_nRepeatedSolves} {'feasible' if feasible else 'infeasible'}")


def DATA_feed_prices(st: EstFeedPricesState) -> None:
    r"""The estimated prices are the bulks' unit values of the member state and of its regional units.

    CAPRI's GAMS (feed/est_feed_prices.gms l. 270-281):

        * --- store estimated prices
        *
          DATA(MS,"UVAG",FEED,%timedim%) $ (NOT FODDI(FEED)) = v_feedPrice.L(MS,FEED%addtimedim%);
          DATA(MS,"UVAP",FEED,%timedim%) $ (NOT FODDI(FEED)) = v_feedPrice.L(MS,FEED%addtimedim%);

        *
        * --- set prices from MS to regional level
        *
          DATA(RS,"UVAP",FEED,%timedim%) $ (NOT FODDI(FEED)) = SUM( Map_RR(MS,RS), DATA(MS,"UVAP",FEED,%timedim%));
        *
          DATA(RS,"UVAG",FEED,%timedim%) $ (NOT FODDI(FEED)) = SUM( Map_RR(MS,RS), DATA(MS,"UVAG",FEED,%timedim%));

    Departures from CAPRI: none."""
    traded_feeds = [feed for feed in st.FEED if feed not in st.FODDI]
    for feed in traded_feeds:
        price = st.v_feedPrice_L.get(feed, 0.0)
        st.DATA[(st.MS, "UVAG", feed)] = price
        st.DATA[(st.MS, "UVAP", feed)] = price
    for region in st.RS:
        for column in ("UVAP", "UVAG"):
            for feed in traded_feeds:
                st.DATA[(region, column, feed)] = (st.DATA[(st.MS, column, feed)]
                                                  if (st.MS, region) in st.MAP_RR else 0.0)


def DATA_animal_income(st: EstFeedPricesState) -> None:
    r"""The animal activities' output value, input value without feed and gross value added before feed, at the member
    state's unit values.

    CAPRI's GAMS (feed/est_feed_prices.gms l. 283-298):

        *   --- calculate income indicators for animals based on new prices
        *
          DATA(RS,MAACT,"TOOU",%timedim%)
            = SUM (PACT_TO_O(MAACT,O) $ (NOT FOUT(O)), DATA(RS,MAACT,O,%timedim%)
                   * DATA("%MSLONG%","UVAG",O,%timedim%) * 0.001) $ DATA(RS,MAACT,"LEVL",%timedim%);
        *
          DATA(RS,MAACT,"TOIN",%timedim%)
            = SUM(PACT_TO_I(MAACT,I) $ (NOT FEED(I)),
                   DATA(RS,MAACT,I,%timedim%)*DATA("%MSLONG%","UVAG",I,%timedim%)) * 0.001;
        *
        * --- income in animal activities net of feed cost
        *
          DATA(RS,MAACT,"MGVA",%timedim%)
           =  DATA(RS,MAACT,"TOOU",%timedim%) + DATA(RS,MAACT,"PRME",%timedim%) - DATA(RS,MAACT,"TOIN",%timedim%);

    Departures from CAPRI: none."""
    feeds = set(st.FEED)
    for region in st.RS:
        for activity in st.MAACT:
            outputs = [output for act, output in st.PACT_TO_O if act == activity and output not in st.FOUT]
            inputs = [item for act, item in st.PACT_TO_I if act == activity and item not in feeds]
            output_value = 0.0
            if st.value(region, activity, "LEVL"):
                output_value = sum(st.value(region, activity, output) * st.value(st.MS, "UVAG", output) * 0.001
                                   for output in outputs)
            input_value = sum(st.value(region, activity, item) * st.value(st.MS, "UVAG", item) for item in inputs) * 0.001
            st.DATA[(region, activity, "TOOU")] = output_value
            st.DATA[(region, activity, "TOIN")] = input_value
            st.DATA[(region, activity, "MGVA")] = output_value + st.value(region, activity, "PRME") - input_value


def est_feed_prices(st: EstFeedPricesState) -> EstFeedPricesState:
    """CAPREG's feed/est_feed_prices.gms in its order on the state (module docstring). Returns the state."""
    m_estProtEnergyPriceInFeed(st)
    p_EAAValueFeed_and_p_totFeedQuant(st)
    p_supportFeedPrice(st)
    p_relEstimatedEAA(st)
    v_feedPrice_start(st)
    v_feedPrice_LO_from_products(st)
    v_feedPrice_LO_from_cereals(st)
    p_supportFeedPrice_above_LO(st)
    p_checkEAA(st)
    m_hpdFeedPriceToEAA(st)
    DATA_feed_prices(st)
    DATA_animal_income(st)
    return st
