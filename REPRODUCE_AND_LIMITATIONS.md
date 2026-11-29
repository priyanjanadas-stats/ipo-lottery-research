# The IPO Lottery — reproducible exploratory analysis

This compact public-repository pack supports the **IPO Lottery** dashboard. It is
**not** the full raw-source evidence archive or a certified census of Indian IPOs.

## What is in the pack?

- `analysis.py` — Recalculates eight year-controlled exploratory OLS specifications,
  HC3 robust standard errors, 95% CIs, Spearman correlations, and Benjamini–Hochberg
  multiple-testing adjustments; checks against the versioned reference results.
- `ipo_research_panel_PROVISIONAL.csv` — Derived 369-candidate IPO panel with listing
  gains, provisional subscription multiples, 3/6/12-month market-adjusted outcomes,
  and source-quality flags. The underlying prices and subscription evidence were
  reconciled from mixed sources; do not infer complete independent verification.
- `reference_regressions_PROVISIONAL.csv` — Versioned expected results for comparison.
- `requirements.txt` — Python dependencies.

## Reproduce

From the directory containing these files:

```bash
python -m pip install -r requirements.txt
python analysis.py
```

Outputs appear in `analysis_outputs/` after the script runs. The script tests its
regression outputs against the reference table, failing on an unexpected mismatch.
It does **not** rebuild the derived panel from original exchange archives.

## Definitions

- Listing gain: `100 × (original first-day exchange closing price / original issue price − 1)`;
  issue prices and full sample still require additional primary-source certification.
- Post-listing returns start at the first-day close, not the IPO offer price.
- Excess performance: adjusted IPO price return in percentage points minus concurrent
  NIFTY 500 TRI return, measured at the same dates.
- Year fixed effects control for listing-year conditions, not other unmeasured confounders.
- Retail subscription multiples are **not** observed retail allotment probabilities.
- Invalid, immature, missing and source-conflicted outcomes must not be silently set to zero.
- The Ather Energy row is excluded from the primary model specifications due to a
  material conflict in source-reported QIB subscription definitions.

## Limitations and source rights

This is a **provisional research release**, not a publication-ready dataset.
Primary-source final-day subscription figures, some offer prices, issuer-level
corporate-action histories, and basis-of-allotment records have not all been certified.
The 369 issues are a *working candidate register*, not an independently certified census.
Tests are associative, not causal; insignificance does not establish no effect.

This repository pack intentionally excludes redistributed raw NSE/BSE exchange archives
and Yahoo Finance daily histories. Anyone needing to reconstruct the panel from scratch
must obtain legally permissible original evidence from the relevant primary sources.
