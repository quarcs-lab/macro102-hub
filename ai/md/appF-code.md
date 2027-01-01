# Code: F. Augmented Solow Growth Model

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/appF-augmented-solow-growth-model.html

## Learning goals

## A map of the appendix

## F.1 Why augment the Solow model?

## F.2 Setup

```python
# kind: model
%pip install -q "git+https://github.com/quarcs-lab/pymacro102@da913d0ebaf4a6d0906b6f71d6a6af66a7dc2011"

import numpy as np                              # numbers and logs
import pandas as pd                             # data tables
import statsmodels.formula.api as smf           # regressions written as formulas
import pymacro102 as pm                         # the models and the figures of this book

# The data files of this appendix
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/appF/"
```

## F.3 The data of Mankiw, Romer and Weil

```python
# kind: model
mrw = pd.read_csv(DATA_URL + "mrw1992.csv")
print(len(mrw), "countries")
mrw.head()
```

```python
# kind: model
mrw[["non_oil", "intermediate", "oecd"]].sum()
```

### The variables of the model

```python
# kind: model
mrw["ln_y85"] = np.log(mrw["gdp_85"])
mrw["ln_y60"] = np.log(mrw["gdp_60"])
mrw["growth"] = mrw["ln_y85"] - mrw["ln_y60"]   # log growth of income per worker, 1960-1985
mrw["ln_s"] = np.log(mrw["inv_gdp"] / 100)
mrw["ln_ngd"] = np.log(mrw["pop_growth"] / 100 + 0.05)          # 0.05 = technology growth + depreciation
mrw["ln_school"] = np.log(mrw["school"] / 100)
mrw["ln_s_ngd"] = mrw["ln_s"] - mrw["ln_ngd"]
mrw["ln_school_ngd"] = mrw["ln_school"] - mrw["ln_ngd"]

samples = {"Non-oil": mrw[mrw["non_oil"] == 1],
           "Intermediate": mrw[mrw["intermediate"] == 1],
           "OECD": mrw[mrw["oecd"] == 1]}
samples["Non-oil"][["inv_gdp", "pop_growth", "school", "gdp_85"]].describe().round(1)
```

### Fig. 1: Investment and income across countries

```python
# kind: model
pm.facts.investment_and_income(country="Bolivia").plot()
```

```python
# kind: model
for name, d in samples.items():
    fit = smf.ols("ln_y85 ~ ln_s", data=d).fit()
    print(f"{name}: elasticity of income to the investment rate {fit.params['ln_s']:.2f}")
```

```python
# kind: model
# Your turn: try it here

```

## F.4 The textbook Solow model: from the steady state to a regression

```python
# kind: model
y_star = pm.augmented_solow(beta=0)["y*"]
y = pm.augmented_solow(beta=0, k0=0.5, h0=1).simulate(years=400).data.y
print(f"textbook steady state, equation (2): y* = {y_star:.4f}; simulation after 400 years: {y[400]:.4f}")
y_up = pm.augmented_solow(beta=0, s_K=0.20 * 1.01)["y*"]
print(f"elasticity of y* to s_K: {np.log(y_up / y_star) / np.log(1.01):.3f} (alpha/(1-alpha) = 0.5)")
```

## F.5 Testing the textbook model

### Unrestricted regressions

```python
# kind: model
solow = {name: smf.ols("ln_y85 ~ ln_s + ln_ngd", data=d).fit() for name, d in samples.items()}
pm.estimates(solow)
```

### Testing the restriction

```python
# kind: model
for name, model in solow.items():
    test = model.f_test("ln_s + ln_ngd = 0")
    print(f"{name}: F = {test.fvalue:.2f}, p-value = {test.pvalue:.2f}")
```

### Restricted regressions and the implied capital share

```python
# kind: model
solow_r = {name: smf.ols("ln_y85 ~ ln_s_ngd", data=d).fit() for name, d in samples.items()}
for name, model in solow_r.items():
    c = model.params["ln_s_ngd"]
    print(f"{name}: c = {c:.2f}, implied alpha = {c / (1 + c):.2f}")
pm.estimates(solow_r)
```

```python
# kind: model
# Your turn: try it here

```

## F.6 The augmented Solow model: adding human capital

```python
# kind: model
islandia = pm.learn.augmented_solow("""
s_K = 0.20                    # investment rate in physical capital
s_H = 0.10                    # investment rate in human capital
n = 0.01, g = 0.02, d = 0.03  # growth of population and technology, and depreciation
alpha = 1/3, beta = 1/3       # shares of physical and human capital in income
k0 = 0.5, h0 = 0.5            # the two capitals in year 0

y  = k^alpha h^beta           # equation (4), per effective worker
Δk = s_K y - (n + g + d) k    # equation (5), physical capital
Δh = s_H y - (n + g + d) h    # equation (5), human capital
""")
islandia.check()
```

```python
# kind: model
islandia.steps()
```

```python
# kind: model
rest = pm.augmented_solow()                         # an economy in its steady state, equation (6)
end = islandia.simulate(years=600).data.iloc[-1]    # your economy after 600 years
print(f"augmented steady state, equation (6): k* = {rest['k*']:.3f}, h* = {rest['h*']:.3f}, y* = {rest['y*']:.3f}")
print(f"simulation after 600 years:           k  = {end.k:.3f}, h  = {end.h:.3f}, y  = {end.y:.3f}")
print(f"h*/k* = {rest['h*'] / rest['k*']:.3f} (s_H/s_K = {0.10 / 0.20:.3f})")
y_up = pm.augmented_solow(s_K=0.20 * 1.01)["y*"]
print(f"elasticity of y* to s_K: {np.log(y_up / rest['y*']) / np.log(1.01):.3f} (alpha/(1-alpha-beta) = 1)")
```

## F.7 Simulation: the steady state with human capital

### Fig. 2: How much does investment matter?

```python
# kind: model
pm.augmented_solow().plot("investment rate")
```

```python
# kind: model
# Your turn: try it here

```

## F.8 Testing the augmented model

### Unrestricted regressions

```python
# kind: model
augmented = {name: smf.ols("ln_y85 ~ ln_s + ln_school + ln_ngd", data=d).fit() for name, d in samples.items()}
pm.estimates({"Textbook": solow, "Augmented": augmented})
```

### Testing the restriction and the implied shares

```python
# kind: model
augmented_r = {name: smf.ols("ln_y85 ~ ln_s_ngd + ln_school_ngd", data=d).fit() for name, d in samples.items()}
for name, model in augmented_r.items():
    test = augmented[name].f_test("ln_s + ln_school + ln_ngd = 0")
    c_K, c_H = model.params["ln_s_ngd"], model.params["ln_school_ngd"]
    alpha, beta = c_K / (1 + c_K + c_H), c_H / (1 + c_K + c_H)
    print(f"{name}: test p-value = {test.pvalue:.2f}; implied alpha = {alpha:.2f}, beta = {beta:.2f}")
pm.estimates(augmented_r)
```

### Fig. 3: How much do the two models explain?

```python
# kind: model
pm.facts.predicted_and_actual_income(model="Solow").plot()
```

```python
# kind: model
pm.facts.predicted_and_actual_income(model="augmented Solow").plot()
```

```python
# kind: model
# Your turn: try it here

```

## F.9 Simulation: the transition after a rise in investment

### Fig. 4: Moving to a new steady state

```python
# kind: model
pm.augmented_solow().change(s_K=0.25).plot()
```

```python
# kind: model
pm.augmented_solow(beta=0).change(s_K=0.25).plot()
```

```python
# kind: model
for beta in [0, 1/3]:
    before = pm.augmented_solow(beta=beta)
    gain = 100 * np.log(before.change(s_K=0.25)["y*"] / before["y*"])
    print(f"beta = {beta:.2f}: s_K up by 0.05 raises income by {gain:.0f} log points in the long run")
```

```python
# kind: model
# Your turn: try it here

```

## F.10 Convergence: the theory and its speed

```python
# kind: model
for beta in [0, 1/3]:
    rest = pm.augmented_solow(beta=beta)
    print(f"beta = {beta:.2f}: λ = {rest['λ']:.3f}; half-life by equation (9): {rest['half_life']:.1f} years")
    for fraction in [0.8, 0.25]:
        scale = fraction ** (1 / (1/3 + beta))      # scaling both capitals by this scales y by fraction
        start = pm.augmented_solow(beta=beta, k0=scale * rest["k*"], h0=scale * rest["h*"])
        gap = np.log(rest["y*"] / start.simulate(years=300).data.y)
        print(f"   starting at {fraction:.0%} of the steady state: {np.argmax(gap <= gap[0] / 2)} years")
```

### Fig. 5: The speed of convergence with and without human capital

```python
# kind: model
pm.augmented_solow().plot("speed")
```

```python
# kind: model
# Your turn: try it here

```

## F.11 Convergence in MRW's data

### Three growth regressions

```python
# kind: model
unconditional = {name: smf.ols("growth ~ ln_y60", data=d).fit() for name, d in samples.items()}
conditional = {name: smf.ols("growth ~ ln_y60 + ln_s + ln_ngd", data=d).fit() for name, d in samples.items()}
conditional_h = {name: smf.ols("growth ~ ln_y60 + ln_s + ln_ngd + ln_school", data=d).fit()
                 for name, d in samples.items()}
pm.estimates(unconditional)
```

```python
# kind: model
pm.estimates(conditional_h)
```

### From slopes to speeds

```python
# kind: model
rows = []
for label, models in [("No controls", unconditional), ("Saving, population", conditional),
                      ("Saving, population, schooling", conditional_h)]:
    for name, model in models.items():
        b = model.params["ln_y60"]
        speed = -np.log(1 + b) / 25                 # equation (12)
        rows.append({"Controls": label, "Sample": name, "slope b": round(b, 3),
                     "speed λ (% a year)": round(100 * speed, 2), "half-life (years)": round(np.log(2) / speed)})
pd.DataFrame(rows)
```

### The restricted regression

```python
# kind: model
restricted = {name: smf.ols("growth ~ ln_y60 + ln_s_ngd + ln_school_ngd", data=d).fit()
              for name, d in samples.items()}
for name, model in restricted.items():
    test = conditional_h[name].f_test("ln_s + ln_school + ln_ngd = 0")
    b = model.params["ln_y60"]
    c_K, c_H = model.params["ln_s_ngd"] / -b, model.params["ln_school_ngd"] / -b
    alpha, beta = c_K / (1 + c_K + c_H), c_H / (1 + c_K + c_H)
    print(f"{name}: test p-value {test.pvalue:.2f}; λ = {-100 * np.log(1 + b) / 25:.2f}% a year; "
          f"alpha = {alpha:.2f}, beta = {beta:.2f}")
pm.estimates(restricted)
```

### Fig. 6: Unconditional and conditional convergence

```python
# kind: model
d = samples["Intermediate"]
graphs = {"A": pd.DataFrame({"country": d["country"], "log income in 1960": d["ln_y60"], "log growth": d["growth"]})}
for graph, controls in [("B", "ln_s + ln_ngd"), ("C", "ln_s + ln_ngd + ln_school")]:
    income = smf.ols("ln_y60 ~ " + controls, data=d).fit()
    growth = smf.ols("growth ~ " + controls, data=d).fit()
    graphs[graph] = pd.DataFrame({"country": d["country"],
                                  "log income in 1960": income.resid + d["ln_y60"].mean(),
                                  "log growth": growth.resid + d["growth"].mean()})
```

```python
# kind: model
pm.relationship("log income in 1960", "log growth", data=graphs["A"]).plot()
```

```python
# kind: model
pm.relationship("log income in 1960", "log growth", data=graphs["B"]).plot()
```

```python
# kind: model
pm.relationship("log income in 1960", "log growth", data=graphs["C"]).plot()
```

```python
# kind: model
# Your turn: try it here

```

## F.12 Simulation: catch-up between two countries

### Fig. 7: Conditional and unconditional convergence in the model

```python
# kind: model
share = 1.0                                     # investment rates of the poor country, as a share of the rich
rich = pm.augmented_solow(name="Rich country")
start = 0.1 ** (3/2)                            # both capitals at this share give a tenth of the output
poor = pm.augmented_solow(s_K=0.20 * share, s_H=0.10 * share, k0=start * rich["k*"], h0=start * rich["h*"],
                          name="Poor country")
poor.compare(rich).plot()
```

```python
# kind: model
# Your turn: try it here

```

## F.13 Do MRW's results hold today?

### The data

```python
# kind: model
pwt = pd.read_csv(DATA_URL + "pwt_mrw.csv")
pwt["full"] = ((pwt["oil"] == 0) & (pwt["small"] == 0)).astype(int)
pwt["ln_y"] = np.log(pwt["gdppc_end"])
pwt["ln_y0"] = np.log(pwt["gdppc_start"])
pwt["growth"] = pwt["ln_y"] - pwt["ln_y0"]
pwt["ln_s"] = np.log(pwt["s_k"] / 100)
pwt["ln_ngd"] = np.log(pwt["n"] / 100 + 0.05)
pwt["ln_school"] = np.log(pwt["school"] / 100)
pwt["ln_hc"] = np.log(pwt["hc_end"])
pwt["ln_s_ngd"] = pwt["ln_s"] - pwt["ln_ngd"]
pwt["ln_school_ngd"] = pwt["ln_school"] - pwt["ln_ngd"]
pwt.groupby("window")[["full", "mrw_non_oil", "mrw_intermediate", "mrw_oecd"]].sum()
```

### Look at your data first

```python
# kind: model
pwt.sort_values("growth")[["country", "window", "gdppc_start", "gdppc_end", "growth"]].head(3)
```

```python
# kind: model
pwt = pwt[~((pwt["iso3"] == "VEN") & (pwt["window"] == "1990-2023"))]
pwt.sort_values("s_k", ascending=False)[["country", "window", "s_k", "small", "oil"]].head(4)
```

```python
# kind: model
pwt[pwt["school"].notna()].groupby("window")[["full", "mrw_non_oil", "mrw_intermediate", "mrw_oecd"]].sum()
```

### Fig. 8: MRW's data and today's data, for the same countries

```python
# kind: model
pm.facts.investment_and_income(measure="investment, then and today").plot()
```

```python
# kind: model
pm.facts.investment_and_income(measure="income, then and today").plot()
```

### The regressions again

```python
# kind: model
rows = []
for window, years in [("1960-1985", 25), ("1990-2023", 33)]:
    for name, column in [("MRW non-oil", "mrw_non_oil"), ("MRW intermediate", "mrw_intermediate"),
                         ("MRW OECD", "mrw_oecd"), ("Full sample", "full")]:
        for human in ["ln_school_ngd", "ln_hc"]:
            d = pwt[(pwt["window"] == window) & (pwt[column] == 1)].dropna(subset=[human])
            if len(d) < 15:
                continue                                    # too few economies: go to the next one
            textbook = smf.ols("ln_y ~ ln_s_ngd", data=d).fit()
            levels = smf.ols("ln_y ~ ln_s_ngd + " + human, data=d).fit()
            growth = smf.ols("growth ~ ln_y0 + ln_s_ngd + " + human, data=d).fit()
            c, c_K, c_H = textbook.params["ln_s_ngd"], levels.params["ln_s_ngd"], levels.params[human]
            if human == "ln_school_ngd":                    # equation (7)
                measure, alpha, beta = "School enrollment, eq. (7)", c_K / (1 + c_K + c_H), c_H / (1 + c_K + c_H)
            else:                                           # equation (8): c_K = alpha/(1-alpha), c_H = beta/(1-alpha)
                measure, alpha, beta = "PWT hc index, eq. (8)", c_K / (1 + c_K), c_H / (1 + c_K)
            rows.append({"window": window, "sample": name, "human capital": measure, "N": len(d),
                         "alpha, textbook": c / (1 + c), "alpha": alpha, "beta": beta,
                         "R², textbook": textbook.rsquared_adj, "R², augmented": levels.rsquared_adj,
                         "speed (%)": -100 * np.log(1 + growth.params["ln_y0"]) / years})
estimates = pd.DataFrame(rows)
estimates.round(2)
```

### Fig. 9: MRW's estimates, then and now

```python
# kind: model
parameter = "alpha"                             # or "beta", "speed (%)", "R², augmented"
c_K, c_H = augmented_r["Non-oil"].params[["ln_s_ngd", "ln_school_ngd"]]
benchmark = {"alpha": c_K / (1 + c_K + c_H), "beta": c_H / (1 + c_K + c_H),
             "speed (%)": -100 * np.log(1 + restricted["Non-oil"].params["ln_y60"]) / 25,
             "R², augmented": augmented_r["Non-oil"].rsquared_adj}
groups = {"MRW's own data": {"1960-1985, MRW non-oil": benchmark[parameter]}}
for measure in ["School enrollment, eq. (7)", "PWT hc index, eq. (8)"]:
    table = estimates[estimates["human capital"] == measure]
    groups[measure] = dict(zip(table["window"] + ", " + table["sample"], table[parameter]))
pm.estimates(groups, parameter).plot()
```

```python
# kind: model
# Your turn: try it here

```

## F.14 Go further

### Common errors and how to fix them

## Concluding remarks

### References
