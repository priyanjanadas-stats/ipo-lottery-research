#!/usr/bin/env python3
"""Reproduce selected PROVISIONAL IPO Lottery descriptive and year-FE tests.

INPUT: ipo_research_panel_PROVISIONAL.csv included alongside this script.

This script reproduces selected analysis from a DERIVED panel, not raw-source
collection, IPO universe certification, independent corporate actions,
final-day subscription verification or actual basis-of-allotment probabilities.
Outputs must NEVER be represented as final investment findings.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
from statsmodels.stats.multitest import multipletests

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "ipo_research_panel_PROVISIONAL.csv"
OUTPUT = ROOT / "analysis_outputs"
OUTPUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA, low_memory=False)
assert len(df) == 369 and df["issue_id"].is_unique
PREDICTORS = ["qib_multiple_PROVISIONAL", "retail_multiple_PROVISIONAL"]
OUTCOMES = [
    ("listing_day", "listing_gain_pct_exchange_close_reference_issue_price", None),
    ("excess_3m", "excess_3m_pp", 3),
    ("excess_6m", "excess_6m_pp", 6),
    ("excess_12m", "excess_12m_pp", 12),
]

def fit_model(sample, response, predictor, label):
    sample = sample.dropna(subset=[response, predictor, "listing_year"]).copy()
    sample = sample.loc[np.isfinite(sample[predictor]) & (sample[predictor] >= 0)]
    # Pre-specified exclusion: incompatible QIB reporting for Ather Energy.
    sample = sample.loc[sample["research_symbol"] != "ATHERENERG"]
    xcol = "log1p_" + predictor
    X = pd.DataFrame({xcol: np.log1p(sample[predictor].astype(float))}, index=sample.index)
    years = pd.get_dummies(sample["listing_year"].astype(int).astype(str),
                           prefix="year", drop_first=True, dtype=float)
    X = sm.add_constant(pd.concat([X, years], axis=1), has_constant="add").astype(float)
    y = sample[response].astype(float)
    model = sm.OLS(y, X).fit(cov_type="HC3")
    lower, upper = model.conf_int().loc[xcol]
    rho, rho_p = stats.spearmanr(sample[predictor], y)
    return {
        "outcome": label, "predictor": predictor, "n": len(sample),
        "coefficient_pp_per_unit_log1p": model.params[xcol],
        "ci95_low": lower, "ci95_high": upper,
        "p_value_HC3": model.pvalues[xcol], "r_squared": model.rsquared,
        "spearman_rho": rho, "spearman_p_value": rho_p,
        "year_fe": True,
        "quality_label": "EXPLORATORY_ONLY_NOT_ALL_SUBSCRIPTIONS_PRIMARY_VERIFIED",
    }

results = []
descriptives = []
for label, col, horizon in OUTCOMES:
    subset = df if horizon is None else df.loc[df[f"eligible_excess_{horizon}m"].eq(True)]
    vals = pd.to_numeric(subset[col], errors="coerce").dropna()
    descriptives.append({
        "outcome": label, "n": len(vals), "mean_pp": vals.mean(),
        "median_pp": vals.median(), "fraction_above_zero": (vals > 0).mean(),
    })
    for predictor in PREDICTORS:
        results.append(fit_model(subset, col, predictor, label))
models = pd.DataFrame(results)
models["bh_fdr_p_across_8_tests"] = multipletests(models["p_value_HC3"], method="fdr_bh")[1]
models.to_csv(OUTPUT / "recomputed_regressions_PROVISIONAL.csv", index=False)
pd.DataFrame(descriptives).to_csv(OUTPUT / "recomputed_descriptives_PROVISIONAL.csv", index=False)

# Fail explicitly if the simplified reproducibility extract drifts from the
# versioned regression checkpoint beyond numerical precision.
ref = pd.read_csv(ROOT / "reference_regressions_PROVISIONAL.csv")
keys = ["outcome", "predictor"]
m = models.merge(ref, on=keys, validate="1:1", suffixes=("", "_reference"))
assert len(m) == 8
for col in ["n", "coefficient_pp_per_unit_log1p", "p_value_HC3", "ci95_low", "ci95_high"]:
    assert np.allclose(m[col], m[col + "_reference"], rtol=1e-6, atol=1e-7), (
        "Output differs from checkpoint", col)
print("Reproduced 8 checkpoint regression specifications successfully.")
print(models[["outcome", "predictor", "n", "coefficient_pp_per_unit_log1p", "p_value_HC3"]].to_string(index=False))
print("Results saved to", OUTPUT)
