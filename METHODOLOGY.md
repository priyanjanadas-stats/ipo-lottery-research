# IPO Lottery — Research Methodology (exploratory)

**Project:** Indian mainboard IPOs, 2020–2025. **Status:** exploratory, not an independently verified empirical census. A 369-issue candidate register has been assembled, and the supplied NSE/BSE bhavcopy contents were checked against listing-day closes. Subscription inputs, long-run corporate actions, full universe certification and actual allotment rates remain unresolved.

This document describes the research design and remaining limitations. It does not claim that the results are investment recommendations or forecasts.

---


**DO NOT call the 369-candidate table a verified population.** The purpose of this checkpoint is to preserve work and prevent false precision.

## Study population and sampling
- Target: IPOs newly issued and initially listed on the Indian NSE/BSE **main boards** between **2020-01-01 and 2025-12-31**. Exclude SME-platform offerings, FPOs, REITs/InvITs, direct listings, re-listings and new NSE listings of shares previously listed on BSE.
- Preferred identity key: issue ID plus issuer ISIN (company name and exchange ticker are mutable). One issuer IPO only once, even if it lists on both venues or renames. Final initial listing date is the first traded date on either exchange.
- Original NSE API feed used here was *not* a full IPO census. One 2021 CAMS row and one 2025 Protean row reflected later NSE listings, not original IPO dates. Four mainboard issues absent from the uploaded working sample were added as **candidates**. The final population may differ further.
- To determine whether NSE reported yearly counts are comparable, match **listing year** vs **subscription-closing year**, exchange scope and SME classification. Published counts differ across aggregators and are not by themselves conclusive proof of missing issues.
- Freeze the final inclusion/exclusion ledger with security ISIN, NSE/BSE board, first listing date, final issue price, issue type and source URL before statistical inference.

## Source priorities
1. Exchange-issued daily bhavcopies and NSE/BSE initial IPO listing notices for dates, first-day closes, board groups and final issue price; primary offer documents or merchant-banker records where appropriate.
2. Official final category-wise bids and basis-of-allotment/registrar documents for QIB, NII, retail and number of valid retail applications/available lots.
3. Official NSE Indices daily **NIFTY 500 TRI** for market benchmark.
4. Secondary published tables (Chittorgarh, Flash Finance and the third-party verified-reproduction repository) as **discovery and cross-check**, not automatic substitutes for records 1–3.

## Subscription definitions
- Preferred `retail_subscription_x = valid retail shares bid at or above offer price / retail shares offered to category` under a consistent final-day category definition.
- `QIB subscription_x` must specify whether the ratio is *non-anchor QIB book* or the QIB allocation including anchors; don't join incomparable QIB denominators across issues. Anchor carve-outs, shareholder/employee reservation and book-building regulation 6(1) vs 6(2) may change category fractions.
- Preserve raw numerator and denominator; never apply `1 / multiple` as an observed applicant allotment probability.
- Current `qib_x_source_mixed` and `retail_x_source_mixed` are **not** harmonized definitions. Ather Energy has conflicting QIB reports (~0.705× vs 1.70×); excluded from the primary exploratory fit, retained in audit and source-specific sensitivity comparisons.

## Prices, dividends and corporate actions
- Listing gain for an *allottee*: `100 * (actual unadjusted first-day exchange close / verified offer issue price - 1)`; choose NSE first-day close if NSE actually traded on IPO day, otherwise BSE. **Never divide today's Yahoo split-adjusted historical close by an original IPO issue price.**
- Listing-day buyer's 3/6/12m return: `100 * (properly adjusted horizon value / adjusted original first-day close - 1)`. The current illustrative version uses Yahoo Finance `Adj Close` for both dates; ratios may incorporate dividends and split adjustments, but data are secondary and corporate-action chains aren't independently verified here.
- Event horizon definition: calendar-date anniversary with first session on/after the target, maximum +7 calendar days, otherwise mark missing. Data cutoff **2026-11-21**. Different tenors have different eligible samples; never fill immature returns with zeros.
- Benchmark-adjusted return: IPO total return minus NIFTY 500 TRI return from the *same listing and horizon dates*, preferably with total-return consistency. Seven user-provided NSE Indices-labeled TRI source files are now imported for exact-date contemporaneous matched returns; the index file integrity has been checked, but the stock series remain provisional and the index files have not been independently authenticated.
- Outliers: report mean *and* median, 5th/95th quantiles; check 1st/99th winsor robustness. Extreme jumps need corporate action/suspension checks rather than automatic deletion.

## Statistical methods
- Primary potential tests: Spearman rank correlations, year-fixed-effects regressions, heteroskedasticity-robust HC3 95% CIs, multiple-testing control for 3 horizons × 2 predictors, and a joint QIB+retail specification.
- Convert skewed subscription levels by `ln(1 + x)`, keep raw multiples for plots and rank tests.
- Identify effect sizes, confidence intervals and sample N; p > .05 is *failure to reject*, not evidence of no predictive relationship.
- Add issue size, industry and pre-IPO market conditions to models only when a reliable sourced and appropriately timed dataset exists; otherwise label them *omitted confounders*.
- If findings are intended to be predictive, require genuine **out-of-time** train/test periods (e.g., 2020–2023 train, 2024–2025 test) and evaluate performance with a predefined loss function; in-sample correlations alone are not forecasting evidence.
- Avoid survivorship bias: original delisted or renamed IPOs must remain in the census, with appropriate source-verified terminal pricing and trading-halt treatment.

## Equity issue/retail allocation mechanics
- Actual probability of a minimum-lot allotment is applicant-based; a share-demand multiple is not sufficient because applicants may request multiple lots. For heavily oversubscribed retail book-built shares, an illustrative 1-lot lottery ratio may use minimum lots available divided by valid applications, capped at one; check each issue's allotment document.
- Expected gain per application is `P(allotted) × [profit conditional on allotment] − fees/other costs`; if blocked funds have material opportunity cost, estimate separately. A listing-day **subscriber** and a listing-day **buyer** have different reference prices and risks.
- Fixed assumed probability scenarios are useful illustrations, **not historical empirical allotment observations**.

## Reproducibility safeguards
- Input files are never overwritten. The scripts assert company and date uniqueness, positive price levels, and excluded baseline validity before estimating results.
- The ZIP includes a SHA-256 manifest; regenerate all exploratory and benchmark CSVs using the command sequence in the README, including the two test scripts.
- The source register contains original values and alternative quotes; unresolved contradictions do not silently default to preferred sources.
- Published researcher claims must always specify source tiers and confidence, observation cutoff, sampling definition and remaining limitations.
