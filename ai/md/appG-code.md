# Code: G. Growth and Institutions

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/appG-growth-and-institutions.html

## Learning goals

### A map of the appendix

## Why institutions?

## Setup

```python
# kind: model
%pip install -q "git+https://github.com/quarcs-lab/pymacro102@da913d0ebaf4a6d0906b6f71d6a6af66a7dc2011"

import numpy as np                              # numbers and logs
import pandas as pd                             # data tables
import statsmodels.formula.api as smf           # regressions written as formulas
import pymacro102 as pm                         # the model and the figures of this book

# The data file of this appendix
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/appG/"
```

## Model overview

### Institutions in the growth model

### Why a simple regression can mislead

### An instrument

### The model in code

```python
# kind: model
islands = pm.learn.institutions("""
phi = 0.5             # effect of institutions on ln A
psi = 0.5             # effect of institutions on ln s
confound = 0.5        # effect of the omitted factor on institutions
noise = 1             # measurement error of the index
strength = 0.6        # effect of the old fevers on institutions

beta  = 3/2 phi + 1/2 psi                                    # equation (2)
Var_R = strength^2 + confound^2 + 0.64                       # variance of the true institutions
OLS   = (beta Var_R + 0.5 confound) / (Var_R + noise^2)      # equations (3) and (4)
pi    = 0 - strength                                         # equation (5), the first stage
rho   = beta pi                                              # equation (6), the reduced form
IV    = rho / pi                                             # equation (7)
""")
islands.check()
```

```python
# kind: model
islands.steps()
```

```python
# kind: model
beta = islands["beta"]
print(f"one more point multiplies income by {np.exp(beta):.2f}")
print(f"two islands 2 points apart: one is {np.exp(2 * beta):.1f} times as rich")
```

## Simulation: when OLS fails and IV works

### Fig. 1: OLS and IV estimates in 1,000 simulated archipelagos

```python
# kind: model
pm.institutions().plot("samples")
```

```python
# kind: model
# Your turn: try it here
```

## The data of Acemoglu, Johnson and Robinson

```python
# kind: model
ajr = pd.read_csv(DATA_URL + "ajr2001.csv")
base = ajr[ajr["base"] == 1]                    # the 64 former colonies
print(len(ajr), "countries;", len(base), "former colonies in the base sample")
ajr.head()
```

```python
# kind: model
columns = ["count", "mean", "std", "min", "max"]
ajr[["logpgp95", "avexpr", "logem4"]].describe().T[columns].round(2)
```

```python
# kind: model
base[["logpgp95", "avexpr", "logem4", "extmort4"]].describe().T[columns].round(2)
```

### Fig. 2: Institutions and income across countries

```python
# kind: model
pm.facts.institutions_and_income(country="Bolivia").plot()
```

```python
# kind: model
for name, d in [("All countries", ajr), ("Base sample", base)]:
    fit = smf.ols("logpgp95 ~ avexpr", data=d).fit()
    print(f"{name}: {fit.nobs:.0f} countries, one more point goes with {fit.params['avexpr']:.2f} more log income")
```

```python
# kind: model
# Your turn: try it here
```

## The naive OLS benchmark

```python
# kind: model
ols = {
    "All countries": smf.ols("logpgp95 ~ avexpr", data=ajr).fit(cov_type="HC1"),
    "Base sample": smf.ols("logpgp95 ~ avexpr", data=base).fit(cov_type="HC1"),
    "+ latitude": smf.ols("logpgp95 ~ avexpr + lat_abst", data=ajr).fit(cov_type="HC1"),
    "+ latitude and continents": smf.ols("logpgp95 ~ avexpr + lat_abst + africa + asia + other",
                                         data=ajr).fit(cov_type="HC1"),
}
pm.estimates(ols)
```

## The instrument: settler mortality

### Fig. 3: The first stage: settler mortality and institutions

```python
# kind: model
pm.facts.settler_mortality_and_institutions(country="Bolivia").plot()
```

```python
# kind: model
groups = {
    "All 64": base,
    "Without the neo-Europes": base[~base["code"].isin(["USA", "CAN", "AUS", "NZL"])],
    "Without Africa": base[base["continent"] != "Africa"],
    "Without the Americas": base[base["continent"] != "Americas"],
    "Without Asia": base[base["continent"] != "Asia"],
}
for name, d in groups.items():
    first = smf.ols("avexpr ~ logem4", data=d).fit(cov_type="HC1")
    print(f"{name} ({len(d)} countries): slope {first.params['logem4']:.2f}, "
          f"F = {first.tvalues['logem4'] ** 2:.1f}, R-squared = {first.rsquared:.2f}")
```

```python
# kind: model
# Your turn: try it here
```

### Fig. 4: The reduced form: settler mortality and income

```python
# kind: model
pm.facts.settler_mortality_and_income(country="Bolivia").plot()
```

```python
# kind: model
for name, d in groups.items():
    rho = smf.ols("logpgp95 ~ logem4", data=d).fit().params["logem4"]
    pi = smf.ols("avexpr ~ logem4", data=d).fit().params["logem4"]
    print(f"{name}: {rho:.2f} divided by {pi:.2f} gives {rho / pi:.2f}")
```

```python
# kind: model
# Your turn: try it here
```

## The 2SLS estimate

### Two stages by hand

```python
# kind: model
stage1 = smf.ols("avexpr ~ logem4", data=base).fit(cov_type="HC1")
by_hand = base.assign(avexpr_hat=stage1.fittedvalues)   # the part of institutions that the instrument predicts
stage2 = smf.ols("logpgp95 ~ avexpr_hat", data=by_hand).fit(cov_type="HC1")
print(f"first stage:  avexpr = {stage1.params['Intercept']:.3f} + ({stage1.params['logem4']:.3f}) x logem4")
print(f"second stage: logpgp95 = {stage2.params['Intercept']:.3f} + {stage2.params['avexpr_hat']:.3f} x avexpr_hat"
      f"   (standard error {stage2.bse['avexpr_hat']:.3f})")
```

```python
# kind: model
b = stage2.params["avexpr_hat"]
by_hand["income_iv"] = by_hand["logpgp95"] - b * (by_hand["avexpr"] - by_hand["avexpr_hat"])
iv = smf.ols("income_iv ~ avexpr_hat", data=by_hand).fit(cov_type="HC1")
low, high = iv.conf_int().loc["avexpr_hat"]
print(f"IV estimate {iv.params['avexpr_hat']:.3f}   (standard error {iv.bse['avexpr_hat']:.3f})")
print(f"95% confidence interval: {low:.2f} to {high:.2f}")
```

### With pyfixest and linearmodels

```python
# kind: model
# Install the two libraries of this section (Colab does not have them)
%pip install -q --disable-pip-version-check pyfixest linearmodels

import pyfixest as pf                           # regressions as formulas, including IV
from linearmodels.iv import IV2SLS              # IV regressions with tests of the instrument
```

```python
# kind: model
iv_pf = pf.feols("logpgp95 ~ 1 | avexpr ~ logem4", data=base, vcov="HC1")
iv_pf.tidy().round(3)
```

```python
# kind: model
iv_lm = IV2SLS(base["logpgp95"], base[[]].assign(const=1.0), base[["avexpr"]], base[["logem4"]]).fit(cov_type="robust")
ci = iv_lm.conf_int().loc["avexpr"]
print(
    f"pyfixest:     beta = {iv_pf.coef()['avexpr']:.4f}   "
    f"(standard error {iv_pf.se()['avexpr']:.4f})"
)
print(
    f"linearmodels: beta = {iv_lm.params['avexpr']:.4f}   "
    f"(standard error {iv_lm.std_errors['avexpr']:.4f})"
)
print(f"95% confidence interval (linearmodels): {ci['lower']:.2f} to {ci['upper']:.2f}")
print(f"OLS on the same 64 countries: {ols['Base sample'].params['avexpr']:.3f}")
```

### Is the instrument strong enough?

```python
# kind: model
first = iv_lm.first_stage.diagnostics.loc["avexpr"]
print(f"first-stage F (robust, linearmodels):          {first['f.stat']:.2f}")
print(f"first-stage R-squared:                          {first['rsquared']:.2f}")
iv_pf.IV_Diag()  # pyfixest computes its IV tests and stores them in the model
print(f"effective F (Olea and Pflueger 2013, pyfixest): {iv_pf._eff_F:.2f}")
```

### Is IV needed? The Wu–Hausman test

```python
# kind: model
wh = iv_lm.wu_hausman()
print(f"Wu-Hausman test: statistic {wh.stat:.2f}, p-value {wh.pval:.6f}")
```

```python
# kind: model
# Your turn: try it here
```

## OLS against IV: what the gap means

### Fig. 5: OLS and IV estimates with and without controls

```python
# kind: model
controls = {
    "No controls": "",
    "Latitude": " + lat_abst",
    "Continents": " + africa + asia + other",
    "Latitude and continents": " + lat_abst + africa + asia + other",
}
estimates = {"OLS": {}, "IV": {}}
for name, extra in controls.items():
    estimates["OLS"][name] = smf.ols("logpgp95 ~ avexpr" + extra, data=base).fit(cov_type="HC1")
    stage1 = smf.ols("avexpr ~ logem4" + extra, data=base).fit(cov_type="HC1")
    d = base.assign(avexpr=stage1.fittedvalues)
    b = smf.ols("logpgp95 ~ avexpr" + extra, data=d).fit().params["avexpr"]
    d["income_iv"] = d["logpgp95"] - b * (base["avexpr"] - d["avexpr"])
    estimates["IV"][name] = smf.ols("income_iv ~ avexpr" + extra, data=d).fit(cov_type="HC1")
    print(f"{name}: first-stage F = {stage1.tvalues['logem4'] ** 2:.1f}")
```

```python
# kind: model
pm.estimates(estimates, "avexpr").plot()
```

```python
# kind: model
pm.estimates(estimates, "avexpr").table()
```

```python
# kind: model
# Your turn: try it here
```

### What the coefficient means

```python
# kind: model
institutions = base.set_index("country")["avexpr"]
nga, chl = institutions["Nigeria"], institutions["Chile"]
print(f"institutions: Nigeria {nga:.2f}, Chile {chl:.2f}, a gap of {chl - nga:.2f} points")
for name, effect in [("IV: ", iv.params["avexpr_hat"]), ("OLS:", ols["Base sample"].params["avexpr"])]:
    gap = effect * (chl - nga)
    print(f"{name} log income gap {gap:.2f}, a factor of {np.exp(gap):.1f}")
```

## Discussion and limits

## Go further

### Common errors and how to fix them

## Concluding remarks

### References
