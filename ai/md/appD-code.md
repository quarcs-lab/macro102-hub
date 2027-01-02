# Code: D. Growth and Development Accounting

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/appD-growth-and-development-accounting.html

## Learning goals

## A map of the appendix

## D.1 Two questions, two methods

## D.2 Setup

```python
# kind: model
%pip install -q "git+https://github.com/quarcs-lab/pymacro102@da913d0ebaf4a6d0906b6f71d6a6af66a7dc2011"

import numpy as np              # logarithms
import pandas as pd             # data tables
import pymacro102 as pm         # the models, the data and the figures of this book
```

### Choose your countries

```python
# kind: model
countries = ["United States", "Mexico", "China", "India", "South Korea", "Nigeria"]   # your economies: change them!
```

## D.3 The Penn World Table

### Download the official file

```python
# kind: model
PWT_URL = "https://dataverse.nl/api/access/datafile/554030"   # pwt110.dta, doi:10.34894/FABVLR
try:
    official = pd.read_stata(PWT_URL)
    print("Official PWT 11.0:", official.shape[0], "rows and", official.shape[1], "columns")
    print("Years:", official["year"].min(), "to", official["year"].max())
except Exception as error:
    official = None
    print("The download did not work (", error, "). The rest of the notebook does not need it.")
```

```python
# kind: model
pwt = pm.data("accounting")
print(len(pwt), "rows,", pwt.country.nunique(), "economies,", pwt.year.min(), "to", pwt.year.max())
pwt.head()
```

```python
# kind: model
# Check: the table of the library and the official file agree (up to the rounding)
if official is not None:
    both = pwt.merge(official, left_on=["code", "year"], right_on=["countrycode", "year"])
    print(f"Largest relative difference in real GDP: {(both.gdp / both.rgdpna - 1).abs().max():.1e}")
```

```python
# kind: model
print(", ".join(pwt.country.unique()))
```

### Fig. 1: Which data exist, and when?

```python
# kind: model
pm.facts.data_coverage().plot()
```

```python
# kind: model
hours = pwt.dropna(subset=["hours"]).groupby("country").year.min()
print(hours.reindex(countries))
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 2: A first look at your countries

```python
# kind: model
pm.facts.output_per_worker(countries, form="log").plot()
```

## D.4 Growth accounting: the theory

```python
# kind: model
residual = pm.learn.growth_accounting("""
alpha = 0.33                               # the capital share
g_Y = 5, g_K = 3, g_L = 3                  # growth of output, capital and labour (percent)
g_A = g_Y - alpha g_K - (1 - alpha) g_L    # equation (3): growth of TFP
""")
residual.check()
```

```python
# kind: model
residual.steps()
```

## D.5 Growth accounting for one economy, step by step

```python
# kind: model
us = pwt[pwt.country == "United States"].set_index("year")[["gdp", "capital", "workers"]]
us.tail(3)
```

```python
# kind: model
growth = 100 * pd.DataFrame(us).pct_change()
growth.tail(3).round(2)
```

```python
# kind: model
alpha = 0.33
parts = pd.DataFrame({"gdp": growth.gdp, "capital": alpha * growth.capital, "labour": (1 - alpha) * growth.workers})
parts["tfp"] = parts.gdp - parts.capital - parts.labour
parts = parts.loc[1990:2023]
parts.tail(4).round(2)
```

```python
# kind: model
print("Largest gap between the sum and GDP growth:", (parts.capital + parts.labour + parts.tfp - parts.gdp).abs().max())
parts.mean().round(2)
```

### A function for any economy and any labour measure

```python
# kind: model
growth_parts = pm.facts.sources_of_growth(countries)
growth_parts.table()
```

### Fig. 3: The growth accounting of one economy

```python
# kind: model
pm.facts.sources_of_growth("United States").plot()
```

## D.6 Growth accounting for your countries

### Fig. 4: Contributions to GDP growth, economy by economy

```python
# kind: model
growth_parts.plot("years")
```

```python
# kind: model
pm.facts.sources_of_growth(countries, alpha=0.4, measure="hours").table()
```

```python
# kind: model
pm.facts.sources_of_growth(["Vietnam", "Indonesia"]).table()
```

```python
# kind: model
# Your turn: try it here

```

## D.7 Averages over periods and decades

### Fig. 5: Average contributions over a period

```python
# kind: model
growth_parts.plot()
```

### The growth accounting by decade

```python
# kind: model
pm.facts.sources_of_growth("South Korea", by="decade").table()
```

```python
# kind: model
china = pm.facts.sources_of_growth("China", by="decade").data
print(china.round(2))
print("Largest TFP contribution:", china.productivity.idxmax(), round(china.productivity.max(), 2))
```

```python
# kind: model
# Your turn: try it here

```

## D.8 Development accounting: the theory

```python
# kind: model
gap = pm.learn.development_accounting("""
alpha = 0.33                                         # the capital share
y = 0.25, KY = 0.8, h = 0.7                          # output per worker, capital-output ratio, human capital
TFP = y / (KY^(alpha / (1 - alpha)) h)               # equation (6): the TFP term
share_TFP = (1 / TFP) / (1 / TFP + 1 / (y / TFP))    # equation (8): the share of the gap due to TFP
""")
gap.check()
```

```python
# kind: model
gap.steps()
```

## D.9 Development accounting for your countries

```python
# kind: model
gaps = pm.facts.sources_of_income_gaps(countries)
gaps.table()
```

```python
# kind: model
g = gaps.data
print("Largest error in equation (7):", (g.capital * g.schooling * g.productivity - g.output).abs().max())
print("Largest error in the shares:", (g.filter(like="share of").sum(axis=1, min_count=3) - 1).abs().max())
```

### Fig. 6: The three terms, relative to the United States

```python
# kind: model
gaps.plot()
```

### Fig. 7: How much of the gap is due to TFP?

```python
# kind: model
gaps.plot("shares")
```

```python
# kind: model
for measure in ["workers", "hours"]:
    korea = pm.facts.sources_of_income_gaps("South Korea", measure=measure).data.loc["South Korea"]
    print(measure, round(korea["output"], 3), round(korea["share of productivity"], 3))
```

```python
# kind: model
# Your turn: try it here

```

## D.10 How much do inputs explain?

### Fig. 8: The median shares over time

```python
# kind: model
gaps.table("medians", every=10)
```

```python
# kind: model
gaps.plot("over time")
```

### The success of factor-only models

```python
# kind: model
world = pm.facts.sources_of_income_gaps("all").data
logs = np.log(world[["output", "capital", "schooling", "productivity"]])
print(len(world), "economies")
print(f"success of the inputs: {(logs.capital + logs.schooling).var() / logs.output.var():.3f}")
print("each term on its own:")
(logs.var() / logs.output.var()).round(3)
```

```python
# kind: model
one_year = pwt[(pwt.year == 2023) & pwt.country.isin(world.index)]
k = one_year.capital_now / one_year.workers                       # capital per worker, current PPPs
y_kh = k ** 0.33 * one_year.human_capital ** 0.67
y = one_year.output / one_year.workers
print(f"Success with capital per worker (Chapter 4 form): {np.log(y_kh).var() / np.log(y).var():.3f}")
```

```python
# kind: model
for year in [1990, 2010, 2023]:
    logs = np.log(pm.facts.sources_of_income_gaps("all", year=year).data)
    print(year, round((logs.capital + logs.schooling).var() / logs.output.var(), 3))
```

```python
# kind: model
# Your turn: try it here

```

## D.11 Robustness: hours, labour shares and natural resources

```python
# kind: model
table = pm.data("countries")
shares_2023 = table[table.year == 2023][["country", "labor_share"]].dropna().sort_values("labor_share")
print("Median labour share, in percent:", round(shares_2023.labor_share.median(), 1))
shares_2023.head()
```

### The four variants side by side

```python
# kind: model
rows = {}
for measure in ["workers", "hours", "labor shares", "without natural resources"]:
    variant = pm.facts.sources_of_income_gaps("all", measure=measure).data
    logs = np.log(variant[["output", "capital", "schooling"]])
    rows[measure] = {"economies": len(variant), "success of inputs": (logs.capital + logs.schooling).var() / logs.output.var(),
                     "median TFP share": variant["share of productivity"].median()}
pd.DataFrame.from_dict(rows, orient="index").round(3)
```

### Fig. 9: The median TFP share under each variant

```python
# kind: model
gaps.plot("measures")
```

```python
# kind: model
for measure in ["workers", "without natural resources"]:
    nigeria = pm.facts.sources_of_income_gaps("Nigeria", measure=measure).data.loc["Nigeria"]
    print(measure, round(nigeria["output"], 3), round(nigeria["share of productivity"], 3))
```

```python
# kind: model
# Your turn: try it here

```

## D.12 Go further

### Common errors and how to fix them

## Concluding remarks

### References
