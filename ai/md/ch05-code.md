# Code: 5. The Solow Growth Model

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html

## Learning goals

## Model overview

### The basic Solow model

### Adding population growth

## Model in code

### Setup

```python
# kind: model
%pip install -q "git+https://github.com/quarcs-lab/pymacro102@da913d0ebaf4a6d0906b6f71d6a6af66a7dc2011"

import numpy as np              # numbers
import pandas as pd             # data tables
import pymacro102 as pm         # the models, the data and the figures of this book
```

### Type the model

```python
# kind: model
islandia = pm.learn.solow("""
s  = 0.4              # investment rate
d  = 0.1              # depreciation rate
A  = 1                # productivity
k0 = 2.7              # capital per person in year 0

y  = A k^(1/3)        # equation (1): output per person
Δk = s y - d k        # equation (2): the change in capital per person
""")
islandia.check()
```

```python
# kind: model
islandia.steps()
```

### The model in one line

```python
# kind: model
pm.solow().table()
```

### Checking the key results

```python
# kind: model
pm.solow(k0=0.1).simulate(years=300).table(every=50)
```

```python
# kind: model
before = pm.solow()["y*"]
print(f"s up 1%: y* changes by {100 * (pm.solow(s=0.404)['y*'] / before - 1):+.3f}%")
print(f"A up 1%: y* changes by {100 * (pm.solow(A=1.01)['y*'] / before - 1):+.3f}%")
print(f"d up 1%: y* changes by {100 * (pm.solow(d=0.101)['y*'] / before - 1):+.3f}%")
```

```python
# kind: model
for share in (0.50, 0.95, 1.50):                            # capital, as a share of k* = 8
    formula = 0.1 * ((1 / share) ** (2 / 3) - 1)            # equation (6)
    print(f"k at {share:.0%} of k*: equation (2) {pm.solow(k0=8 * share)['g_k']:+.2%}, equation (6) {formula:+.2%}")
```

```python
# kind: model
print(f"y* with n = 2%: {pm.solow(n=0.02, d=0.08)['y*']:.3f}")
print(f"y* with n = 3%: {pm.solow(n=0.03, d=0.08)['y*']:.3f}")
```

## The Solow diagram and the steady state

### Fig. 1: The Solow diagram

```python
# kind: model
pm.solow(k0=2.7).plot()
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 2: The Solow diagram with output

```python
# kind: model
pm.solow().plot("output")
```

```python
# kind: model
# Your turn: try it here

```

## Does the model fit the data?

### Fig. 3: Explaining capital across countries

```python
# kind: model
pm.solow().plot("capital output", country="Bolivia")
```

```python
# kind: model
# Your turn: try it here

```

```python
# kind: model
panel = pm.data("growth")
latest = panel[panel.year == 2023].sort_values("gdp_per_person")      # from the poorest to the richest
latest.head()
```

```python
# kind: model
latest = latest[latest.country != "Venezuela"].set_index("country").gdp_per_person
investment = panel[panel.year >= 1990].groupby("country").investment_rate.mean()
poorest, richest = latest.head(5), latest.tail(5)

income_ratio = richest.mean() / poorest.mean()
s_ratio = investment[richest.index].mean() / investment[poorest.index].mean()
print("Five richest:", ", ".join(richest.index))
print("Five poorest:", ", ".join(poorest.index))
print(f"Income ratio, rich / poor:          {income_ratio:.0f}")
print(f"Investment-rate ratio, rich / poor: {s_ratio:.1f}")
print(f"Factor explained by investment:     {s_ratio ** 0.5:.1f}")
print(f"Factor left for productivity:       {income_ratio / s_ratio ** 0.5:.0f}")
```

```python
# kind: model
panel.nlargest(8, "investment_rate")[["country", "year", "investment_rate"]]
```

## Experiments: more investment, faster depreciation

### Fig. 4: An increase in the investment rate

```python
# kind: model
pm.solow().change(s=0.6).plot()
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 5: Output after an increase in the investment rate

```python
# kind: model
pm.solow().change(s=0.6).plot("transition")
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 6: A rise in the depreciation rate

```python
# kind: model
pm.solow().change(d=0.15).plot()
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 7: Output after an increase in the depreciation rate

```python
# kind: model
pm.solow().change(d=0.15).plot("transition")
```

```python
# kind: model
# Your turn: try it here

```

## Transition dynamics in the data

### Fig. 8: Growth rates in the OECD

```python
# kind: model
members = pm.data("oecd")
textbook = list(members[members.in_figure].country)             # the textbook's 24 countries
pm.facts.growth_and_income(textbook, start=1960, income="first year", measure="output", form="log").plot()
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 9: Growth rates around the world

```python
# kind: model
pm.solow().plot("convergence", country="Bolivia")
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 10: Investment in South Korea and the Philippines

```python
# kind: model
pm.facts.investment_rate(["South Korea", "Philippines", "United States"]).plot()
```

```python
# kind: model
s_kor, s_usa = investment["South Korea"], investment["United States"]      # averages since 1990
income = latest["South Korea"] / latest["United States"]                   # GDP per person in 2023
by_investment = (s_kor / s_usa) ** 0.5                                     # the investment part of equation (7)
by_productivity = (income / by_investment) ** (2 / 3)                      # equation (7), solved for productivity
print(f"Investment rates since 1990: South Korea {s_kor:.1f}%, United States {s_usa:.1f}%")
print(f"Investment part of eq. (7):  {by_investment:.2f}")
print(f"Actual income ratio, 2023:   {income:.2f}")
print(f"Implied productivity ratio:  {by_productivity:.2f}")
```

```python
# kind: model
# Your turn: try it here

```

## Population growth

### Fig. 11: The Solow diagram with population growth

```python
# kind: model
pm.solow(n=0.02, d=0.08).plot()
```

```python
# kind: model
# Your turn: try it here

```

## A disaster: the earthquake

### Fig. 12: The Solow diagram after an earthquake

```python
# kind: model
pm.solow().change(k0=4).plot()
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 13: Output per person after an earthquake

```python
# kind: model
pm.solow().change(k0=4).plot("transition")
```

```python
# kind: model
# Your turn: try it here

```

## Concluding remarks

## Practice problems

### Conceptual problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
inv_factor = (24.9 / 4.9) ** 0.5                    # (a) equation (4) with A and d fixed
income_factor = 2439 / 666                           # (b) the actual rise in y
A_factor = (income_factor / inv_factor) ** (2 / 3)
print(f"(a) investment factor: {inv_factor:.2f}")
print(f"(b) income factor: {income_factor:.2f}, implied productivity factor: {A_factor:.2f}")
print(f"(c) investment share of the rise in ln y: {np.log(inv_factor) / np.log(income_factor):.2f}")
```

### Data-based problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
pwt, groups = pm.data("growth"), pm.data("groups")
rows = pwt[(pwt.year >= 1990) & (pwt.investment_rate <= 100)]        # drop implausible rates (Fig. 3)
groups["s"] = groups.country.map(rows.groupby("country").investment_rate.mean())
groups["y"] = groups.country.map(pwt[pwt.year == 2023].set_index("country").gdp_per_person)
medians = groups.groupby("income level")[["s", "y"]].median()
print(medians.round(1))

ratio = medians.loc["high"] / medians.loc["low"]
print(f"Ratio of median GDP per person, high / low income, 2023: {ratio.y:.0f}")
print(f"Ratio that investment alone explains (equation 7): {ratio.s ** 0.5:.2f}")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
ky = pm.data("capital output").set_index("country")
ky["d_implied"] = ky.investment_rate / 100 / ky.capital_output       # equation (5) solved for d
ky["growth"] = pm.facts.growth_and_income(start=1990, measure="output").data.growth
ky = ky.sort_values("d_implied")
print(f"Median implied depreciation rate: {ky.d_implied.median():.3f}")
print(ky[["d_implied", "growth"]].head(5).round(3))
print(ky[["d_implied", "growth"]].tail(5).round(3))
print(f"Correlation of growth and the implied rate: {ky.growth.corr(ky.d_implied):.2f}")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
pwt = pm.data("growth")
pwt = pwt[pwt.country != "Venezuela"]                                # implausible 2023 value (Fig. 3)
y = pwt.pivot(index="country", columns="year", values="gdp_per_person")
cc = pd.DataFrame({"growth": 100 * ((y[2023] / y[1990]) ** (1 / 33) - 1), "log_y1990": np.log(y[1990])})
cc["s"] = pwt[(pwt.year >= 1990) & (pwt.investment_rate <= 100)].groupby("country").investment_rate.mean()
cc = cc.dropna()
high = cc[cc.s >= cc.s.median()]
low = cc[cc.s < cc.s.median()]
print(f"All countries ({len(cc)}):     slope {np.polyfit(cc.log_y1990, cc.growth, 1)[0]:.2f}")
print(f"High investment ({len(high)}): slope {np.polyfit(high.log_y1990, high.growth, 1)[0]:.2f}")
print(f"Low investment ({len(low)}):  slope {np.polyfit(low.log_y1990, low.growth, 1)[0]:.2f}")
```

### Modeling problems

```python
# kind: model
pm.solow(k0=8).plot()
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
without, subsidy = pm.solow(s=0.4, d=0.12), pm.solow(s=0.48, d=0.12)
print(f"k* without the subsidy: {without['k*']:.2f}")
print(f"c* without the subsidy: {without['c*']:.3f}   with the subsidy: {subsidy['c*']:.3f}")
```

```python
# kind: model
pm.solow().change(s=0.44).plot("transition")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
s_target = 0.4 * 1.1 ** 2                              # (a) from equation (4)
path = pm.solow().change(s=s_target).simulate(years=60).data
halfway = path[path.y >= 2.1].index[0]                 # (c) the first year with half of the gain
print(f"(a) s' = {s_target:.3f} gives y** = {pm.solow(s=s_target)['y*']:.3f}")
print(f"(c) half of the gain is reached {halfway} years after the change")
print(f"(d) s' for a 20% gain: {0.4 * 1.2 ** 2:.3f}")
```

```python
# kind: model
pm.solow(s=0.3, n=0.024, d=0.05, name="a hypothetical economy").plot()
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for n_growth in (0.024, 0.010):
    economy = pm.solow(s=0.3, d=0.05, n=n_growth)
    k_ss, y_ss = economy["k*"], economy["y*"]
    newcomers = n_growth * k_ss / (0.3 * y_ss)           # (a) the share of investment that equips newcomers
    print(f"(a) n = {n_growth:.3f}: k* = {k_ss:.2f}, y* = {y_ss:.3f}, newcomers' share {100 * newcomers:.1f}%")
s_same = 0.3 * (0.024 + 0.05) / (0.010 + 0.05)
print(f"(b) s = {s_same:.2f} with n = 0.024 gives y* = {pm.solow(s=s_same, d=0.05, n=0.024)['y*']:.3f}")
```

```python
# kind: model
pm.solow(s=0.42, name="an economy like China").plot("output")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
c = pm.solow(s=0.42).change(s=1 / 3).simulate(years=85).data.c
print(f"Before the cut: c = {pm.solow(s=0.42)['c*']:.3f}")
print(f"Year 0: c = {c[0]:.3f}   year 20: c = {c[20]:.3f}   year 85: c = {c[85]:.3f}")
print(f"Lowest c from year 0 on: {c.min():.3f}")
```
