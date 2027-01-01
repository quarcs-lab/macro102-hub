# Code: E. Growth and Convergence Across Countries

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/appE-growth-and-convergence-across-countries.html

## Learning goals

## Setup

```python
# kind: model
%pip install -q "git+https://github.com/quarcs-lab/pymacro102@da913d0ebaf4a6d0906b6f71d6a6af66a7dc2011"

import numpy as np              # logarithms
import pandas as pd             # data tables
import statsmodels.api as sm    # regressions with standard errors
from scipy import optimize      # nonlinear least squares
from scipy import stats         # statistical tests
import pymacro102 as pm         # the models, the data and the figures of this book
```

## E.1 Why convergence?

## E.2 From the Solow model to a convergence regression

### Assumptions

### Solving the model

### What the model predicts

### The model in code

```python
# kind: model
speed = pm.learn.convergence("""
alpha = 1/3                        # capital share
n = 0.01, g = 0.02, d = 0.05       # growth of population and technology, depreciation
beta = (1 - alpha) (n + g + d)     # equation (2): the speed of convergence
half_life = ln(2) / beta           # equation (4): years until half of the gap is closed
""")
speed.check()
```

```python
# kind: model
speed.steps()
```

```python
# kind: model
pm.convergence(start=0.75).table()
```

### Seeing the speed of convergence

```python
# kind: model
pm.convergence().plot()
```

```python
# kind: model
# Your turn: try it here
```

## E.3 The data: 84 countries, 1960–2019

```python
# kind: model
data = pm.data("catching up")
print(data.shape, "|", data["country"].nunique(), "countries |", data["year"].min(), "to", data["year"].max())
data.head()
```

```python
# kind: model
income = data["gdp_per_person"]
print(income.describe().round(0))
print("skewness of GDP per person:        ", round(income.skew(), 2))
print("skewness of log GDP per person:    ", round(np.log(income).skew(), 2))
```

```python
# kind: model
wide = data.pivot(index="country", columns="year", values="gdp_per_person")
print(wide.shape)
wide[[1960, 2000, 2019]].round(0).sort_values(1960).iloc[[0, 1, 2, -3, -2, -1]]
```

## E.4 β-convergence: do poor countries grow faster?

```python
# kind: model
start, end = 1960, 2019
T = end - start
log_y0 = np.log(wide[start]).rename("log_y0")          # log GDP per person in the first year
growth = np.log(wide[end] / wide[start]) / T           # average annual growth
fit = sm.OLS(growth, sm.add_constant(log_y0)).fit(cov_type="HC1", use_t=True)
print(fit.summary().tables[1])
print(f"R-squared = {fit.rsquared:.4f}, N = {int(fit.nobs)}")
```

```python
# kind: model
slope = fit.params["log_y0"]
print(f"slope = {slope:+.5f}, speed beta = {-np.log(1 + slope * T) / T:+.5f}")
```

```python
# kind: model
pm.convergence().plot("countries", country="Bolivia")
```

```python
# kind: model
# Your turn: try it here
```

## E.5 A structural break at 2000

```python
# kind: model
for start, end in [(1960, 2000), (2000, 2019)]:
    growth = np.log(wide[end] / wide[start]) / (end - start)
    fit = sm.OLS(growth, sm.add_constant(np.log(wide[start]))).fit(cov_type="HC1", use_t=True)
    print(f"{start}-{end}: slope = {fit.params[start]:+.5f} (SE {fit.bse[start]:.5f}, p = {fit.pvalues[start]:.3f})")
```

```python
# kind: model
year = 2000                                            # the breakpoint
before = pd.DataFrame({"log_income": np.log(wide[1960]),
                       "average_growth": 100 * np.log(wide[year] / wide[1960]) / (year - 1960)})
pm.relationship("log_income", "average_growth", data=before.reset_index()).plot()
```

```python
# kind: model
after = pd.DataFrame({"log_income": np.log(wide[year]),
                      "average_growth": 100 * np.log(wide[2019] / wide[year]) / (2019 - year)})
pm.relationship("log_income", "average_growth", data=after.reset_index()).plot()
```

```python
# kind: model
# Your turn: try it here
```

## E.6 From the slope to the speed: the OLS route

```python
# kind: model
speeds = pm.facts.speed_of_convergence()
speeds.table()
```

```python
# kind: model
speeds.plot()
```

```python
# kind: model
# Your turn: try it here
```

## E.7 Estimating the speed directly: nonlinear least squares

```python
# kind: model
predicted = lambda x, a, beta: a - (1 - np.exp(-beta * T)) / T * x      # equation (6), with the T of the period

rows = {}
for period, ols in speeds.data.iterrows():
    start, end = int(ols.first_year), int(ols.last_year)
    T = end - start
    x, growth = np.log(wide[start]), np.log(wide[end] / wide[start]) / T
    (a, beta), _ = optimize.curve_fit(predicted, x, growth, p0=[0.0, 0.0])
    J = np.column_stack([np.ones(len(x)), -x * np.exp(-beta * T)])      # derivatives with respect to a and beta
    errors = sm.OLS(growth - predicted(x, a, beta), J).fit(cov_type="HC1", use_t=True)
    low, high = beta + errors.conf_int().loc["x1"]
    rows[period] = {"speed": 100 * beta, "standard error": 100 * errors.bse["x1"], "low": 100 * low, "high": 100 * high}
nls = pd.DataFrame(rows).T
nls.round(3)
```

```python
# kind: model
ols = speeds.data
pd.DataFrame({"OLS route": ols.speed, "NLS": nls.speed, "difference": nls.speed - ols.speed})
```

```python
# kind: model
routes = {"OLS route": {i: (r.speed, r.lower_end, r.upper_end) for i, r in ols.iterrows()},
          "NLS": {i: (r.speed, r.low, r.high) for i, r in nls.iterrows()}}
pm.estimates(routes, "β (percent a year)").plot()
```

```python
# kind: model
# Your turn: try it here
```

## E.8 Rolling windows: when did convergence start?

```python
# kind: model
speeds.table("first years", every=5)
```

```python
# kind: model
speeds.plot("first years")
```

```python
# kind: model
# Your turn: try it here
```

## E.9 σ-convergence: are incomes becoming more equal?

```python
# kind: model
two_years = pm.facts.income_dispersion(year=[1960, 2019])
two_years.data[["variance", "lower_end", "upper_end", "standard_deviation"]].round(3)
```

```python
# kind: model
two_years.plot()
```

```python
# kind: model
for first_year in [2000, 2006]:
    x, z = np.log(wide[first_year]), np.log(wide[2019])
    test = stats.pearsonr(x + z, z - x)
    print(f"{first_year} to 2019: variance from {x.var():.2f} to {z.var():.2f}, p-value {test.pvalue:.3f}")
```

```python
# kind: model
# Your turn: try it here
```

## E.10 Why β-convergence is not enough

```python
# kind: model
start, end = 2000, 2019
T = end - start
log_y0, log_yT = np.log(wide[start]), np.log(wide[end])
growth = (log_yT - log_y0) / T
slope, constant = np.polyfit(log_y0, growth, 1)                       # the line of least squares
residuals = growth - constant - slope * log_y0
catch_up, shocks = (1 + slope * T) ** 2 * log_y0.var(), T ** 2 * residuals.var()
print(f"variance in {start}:                 {log_y0.var():.4f}")
print(f"catch-up term (1 + lam T)^2 * var_0: {catch_up:.4f}")
print(f"shock term T^2 * var(residuals):     {shocks:.4f}")
print(f"sum = predicted variance in {end}:   {catch_up + shocks:.4f}")
print(f"actual variance in {end}:            {log_yT.var():.4f}")
```

```python
# kind: model
each = [pm.facts.speed_of_convergence(start=start, end=min(start + 10, 2019)).data for start in range(1960, 2020, 10)]
decades = pd.concat(each)
decades["variance at start"] = decades.first_year.map(pm.facts.income_dispersion().data.variance)
decades[["slope", "speed", "lower_end", "upper_end", "variance at start"]].round(4)
```

```python
# kind: model
pm.estimates({i: (r.speed, r.lower_end, r.upper_end) for i, r in decades.iterrows()}, "β (percent a year)").plot()
```

```python
# kind: model
# Your turn: try it here
```

## E.11 σ over time

```python
# kind: model
pm.facts.income_dispersion().plot()
```

```python
# kind: model
# Your turn: try it here
```

## E.12 Convergence heatmaps: every start and end year

```python
# kind: model
speeds.plot("all periods")
```

```python
# kind: model
found = {}
for start in range(1960, 2010):
    for end in range(start + 10, 2020):
        slope = np.polyfit(np.log(wide[start]), np.log(wide[end] / wide[start]) / (end - start), 1)[0]
        found[start, end] = -100 * np.log(1 + slope * (end - start)) / (end - start)
found = pd.Series(found)
print("fastest convergence:", *found.idxmax(), round(found.max(), 2))
print("fastest divergence: ", *found.idxmin(), round(found.min(), 2))
```

```python
# kind: model
# Your turn: try it here
```

## E.13 Discussion and summary

### Common errors and how to fix them

### Where to learn more

## Concluding remarks
