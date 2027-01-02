# Code: 6. Growth and Ideas

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html

## Learning goals

## Model overview

### The economics of ideas

### The Romer model

### Combining Solow and Romer

### Growth accounting

## Model in code

### Setup

```python
# kind: model
%pip install -q "git+https://github.com/quarcs-lab/pymacro102@da913d0ebaf4a6d0906b6f71d6a6af66a7dc2011"

import numpy as np              # numbers
import pandas as pd             # data tables
import pymacro102 as pm         # the models, the data and the figures of this book
```

### Type the two models

```python
# kind: model
islandia = pm.learn.romer("""
gamma = 0.6             # how much ideas matter
z  = 1                  # research productivity
l  = 0.1                # research share
n  = 0.05               # population growth rate
N0 = 1                  # population in year 0
A0 = 2                  # stock of ideas in year 0

y  = A^gamma (1 - l)    # equation (2): output per person
ΔA = z l N              # new ideas: each researcher finds z of them
ΔN = n N                # new people
""")
islandia.check()
```

```python
# kind: model
islandia.steps()
```

```python
# kind: model
combined = pm.learn.solow_romer("""
gamma = 2/3             # how much ideas matter
z  = 1                  # research productivity
l  = 0.1                # research share
n  = 0.03               # population growth rate
s  = 0.05               # investment rate
d  = 0.02               # depreciation rate
N0 = 1                  # population in year 0
A0 = 10/3               # stock of ideas in year 0
K0 = 1.46               # capital in year 0

Y  = A^gamma K^(1/3) ((1 - l) N)^(2/3)    # output
ΔK = s Y - d K          # the change in capital
ΔA = z l N              # new ideas
ΔN = n N                # new people
""")
combined.check()
```

### The models in one line

```python
# kind: model
pm.romer().table()
```

### Checking the key results

```python
# kind: model
for K, L, A in [(1, 1, 1), (2, 2, 1), (2, 2, 2), (3, 3, 3)]:
    print(f"K = {K}, L = {L}, A = {A}:   Y = {A * K ** (1 / 3) * L ** (2 / 3):.2f}")
print(f"Possible idea paragraphs: 10 to the power {100 * np.log10(20000):.1f}")
```

```python
# kind: model
for X in (3600, 7200):                                       # spending, in millions of dollars
    firm = pm.fixed_cost(F=2500, b=0.1, X=X, p=10)           # a price equal to the marginal cost
    print(f"X = {X}: {firm['Y']:.0f} million doses, {1000 * firm['AP']:.1f} million per billion dollars, "
          f"profit at p = c: {firm['profit']:.0f} million")
print(f"Break-even price at X = 7200: {10 + 2500 / firm['Y']:.2f} dollars a dose")
```

```python
# kind: model
y = pm.romer(gamma=0.7, n=0.05).simulate(years=75).data.y
print(f"Simulated growth of y: {100 * (y[1] / y[0] - 1):.2f}% in the first year, {100 * (y[75] / y[74] - 1):.2f}% in the last year")
print(f"Exact factor (1 + n)^gamma: {100 * (1.05 ** 0.7 - 1):.2f}%,  equation (5), gamma * n: {100 * 0.7 * 0.05:.2f}%")
```

```python
# kind: model
before, after = pm.romer(), pm.romer().change(z=8)
print(f"Rise in z, first-year growth: {after['g_y']:.2%} (simulated), {1.4 ** 0.6 - 1:.2%} (equation 6)")
print(f"Rise in z, new BGP / old:     {after['y*'] / before['y*']:.3f} (model), {8 ** 0.6:.3f} (equation 4)")
before, after = pm.romer(l=0.03), pm.romer(l=0.03).change(l=0.35)
formula = (0.65 * 0.35 ** 0.6) / (0.97 * 0.03 ** 0.6)                            # equation (4)
print(f"Rise in l, impact in year 0:  {after['y'] / before['y']:.3f} (model), {0.65 / 0.97:.3f} (equation 2)")
print(f"Rise in l, new BGP / old:     {after['y*'] / before['y*']:.3f} (model), {formula:.3f} (equation 4)")
```

```python
# kind: model
print(f"1% higher z: BGP level changes by {100 * (pm.romer(z=1.01)['y*'] / pm.romer()['y*'] - 1):+.3f}%")
shares = np.linspace(0.01, 0.99, 981)
level = (1 - shares) * shares ** 0.6
print(f"Best research share: {shares[level.argmax()]:.3f}   (formula: {0.6 / 1.6:.3f})")
```

```python
# kind: model
pm.solow_romer(K0=0.01).simulate(years=300).table("y", "y*", "KY", "g_y", every=50)
```

```python
# kind: model
before, after = pm.solow_romer(), pm.solow_romer().change(s=0.6)
print(f"K/Y before the change: {before['KY']:.4f}   (equation 8: {0.05 / (0.0609 + 0.02):.4f})")
print(f"Growth of K: {after['ΔK'] / after['K']:.1%} (simulated), {0.0809 * 12 - 0.02:.1%} (formula)")
print(f"Growth of y: {after['g_y']:.1%}")
print(f"Long-run level effect: {after['y*'] / before['y*']:.2f}   (equation 9: {(0.6 / 0.05) ** 0.5:.2f})")
```

```python
# kind: model
output_per_hour, capital_per_hour, composition = 2.0, 2.4, 0.2                   # percent a year
tfp = output_per_hour - capital_per_hour / 3 - composition                       # the residual
print(f"TFP growth: {tfp:.1f} points, {tfp / output_per_hour:.0%} of growth")
print(f"Sum of the three contributions: {capital_per_hour / 3 + composition + tfp:.1f}% = output per hour")

g_y = 1.5 * 1.0                                 # equation (7) with gamma = 1 and TFP growth of 1 percent
print(f"BGP: output per hour {g_y:.1f}%, credited to capital {g_y / 3:.1f}, residual {g_y - g_y / 3:.1f} = TFP growth")
```

## Why ideas are different

### Fig. 1: A fixed cost leads to increasing returns

```python
# kind: model
pm.fixed_cost(F=2.5, b=100, X=7.2).plot()
```

```python
# kind: model
doses = pm.fixed_cost(F=2.5, b=100, X=5)["Y"]           # 2.5 billion on research, and 2.5 billion on production
revenue = doses * 10 / 1000                             # billions of dollars, at a price of $10 a dose
print(f"Spending 5 billion gives {doses:.0f} million doses")
print(f"Revenue at marginal cost: {revenue:.1f} billion; profit: {revenue - 5:.1f} billion")
```

```python
# kind: model
# Your turn: try it here

```

## The Romer model: growth from ideas

### Fig. 2: The balanced growth path in the Romer model

```python
# kind: model
pm.romer(gamma=0.7).plot()
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 3: A rise in research productivity

```python
# kind: model
pm.romer().change(z=8).plot()
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 4: A rise in the research share

```python
# kind: model
pm.romer(l=0.03).change(l=0.35).plot()
```

```python
# kind: model
levels = pm.romer(l=0.03).table("y*", l=[0.03, 0.10, 0.20, 0.30, 0.35, 0.40, 0.50, 0.65, 0.80]).data
(levels / levels.loc[0.03]).round(2)
```

```python
# kind: model
# Your turn: try it here

```

## Ideas and growth in the data

### Fig. 5: The real price of industrial commodities

```python
# kind: model
pm.facts.commodity_prices().plot()
```

```python
# kind: model
index = pm.facts.commodity_prices().data["the world market"]
print(f"Peak during World War I, 1916: {index[1916]:.1f}")
print(f"Lowest value, {index.idxmin()}: {index.min():.1f}")
print(f"Fall from 1900 to 2000: factor {index[1900] / index[2000]:.1f} (textbook: almost 5)")
print(f"Rise from 2000 to 2011: factor {index[2011] / index[2000]:.2f}")
print(f"Latest year, 2025: {index[2025]:.1f}")
```

```python
# kind: model
six = ["aluminum", "coal", "copper", "lead", "iron ore", "zinc"]
prices = pm.facts.commodity_prices(six).data
means = pd.DataFrame({"index": index, "geometric mean": np.exp(np.log(prices).mean(axis=1)), "arithmetic mean": prices.mean(axis=1)})
means.loc[[1900, 1950, 2000, 2022, 2025]].round(1)
```

```python
# kind: model
pm.facts.commodity_prices(["industrial commodities", *six], form="log").plot()
```

```python
# kind: model
prices.loc[[2022, 2025]].T.round(1)
```

```python
# kind: model
pm.facts.commodity_prices(["rubber", "aluminum", "copper", "tin", "petroleum", "gold"], form="log").plot()
```

```python
# kind: model
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/ch06/"     # the data files of this chapter
commodities = pd.read_csv(DATA_URL + "commodity_prices.csv")
table = commodities.pivot(index="year", columns="commodity", values="real_price_1900_100")  # one column for each commodity
print((100 * (table.loc[1990] / table.loc[1980] - 1))[["Chromium", "Copper", "Nickel", "Tin"]].round(1))

latest = table.ffill().loc[2025]                        # the last price of each commodity
print("Cheaper than in 1900:", (latest < 100).sum(), "of", len(latest))
print(latest[latest > 100].sort_values().round(1))
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 6: A slowdown in U.S. economic growth?

```python
# kind: model
slowdown = pm.facts.income_per_person("United States", start=1960, form="growth", average=10)
slowdown.plot()
```

```python
# kind: model
ten = slowdown.data["United States"]
print(f"Mean 1960-2006: {ten.loc[1960:2006].mean():.2f}%   (range {ten.loc[1960:2006].min():.2f} to {ten.loc[1960:2006].max():.2f})")
print(f"Mean 2009-2018: {ten.loc[2009:2018].mean():.2f}%   (lowest: {ten.min():.2f} in {ten.idxmin()})")
print(f"1983: {ten[1983]:.2f}%   1985: {ten[1985]:.2f}%   (the quick rebound after 1982)")
print("2019-2025:", ten.loc[2019:2025].round(2).tolist())
```

```python
# kind: model
accounts = pd.read_csv(DATA_URL + "growth_accounting.csv").set_index("year")
accounts.columns = ["Output per hour, Y/L", "Contribution of K/L", "Labor composition", "Contribution of TFP, A"]
periods = [(1948, 2021), (1948, 1973), (1973, 1995), (1995, 2003), (2003, 2021), (2003, 2025)]
table62 = pd.DataFrame({f"{a}–{b}": 100 * np.log(accounts.loc[b] / accounts.loc[a]) / (b - a) for a, b in periods})
table62.round(1)
```

```python
# kind: model
pm.facts.income_per_person(["United States", "China", "India"], measure="Penn World Table",
                           start=1960, form="growth", average=10).plot()
```

```python
# kind: model
names = ["United States", "Japan", "Germany", "Italy", "China", "India"]
growth = pm.facts.income_per_person(names, measure="Penn World Table", start=1960, form="growth", average=10).data
pd.DataFrame({"mean 1960-2006": growth.loc[1960:2006].mean(), "mean 2009-2023": growth.loc[2009:2023].mean(),
              "1970": growth.loc[1970], "2000": growth.loc[2000]}).round(1)
```

```python
# kind: model
# Your turn: try it here

```

## Fixed costs in practice: software

### Fig. 7: The word processor production function

```python
# kind: model
software = pm.fixed_cost(F=100, b=1, X=200, p=20)
software.plot()
```

```python
# kind: model
software.plot("break even")
```

```python
# kind: model
print(f"Profit at a price of $1, with 1 million copies: {pm.fixed_cost(F=100, b=1, X=101, p=1)['profit']:.0f} million dollars")
for p in (20, 100):
    print(f"Break-even sales at p = ${p}: {pm.fixed_cost(F=100, b=1, X=200, p=p)['Y_even']:.2f} million copies")
```

```python
# kind: model
# Your turn: try it here

```

## Combining Solow and Romer

### Fig. 8: Output after a rise in the investment rate

```python
# kind: model
pm.solow_romer().change(s=0.6).plot()
```

```python
# kind: model
# Your turn: try it here

```

## Concluding remarks

## Practice problems

### Conceptual problems

### Data-based problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
pwt = pd.read_csv(DATA_URL + "gdp_pc_countries.csv")
wide = pwt.pivot(index="country", columns="year", values="gdp_pc")
both = wide[[1960, 2023]].dropna()                    # countries with data in both years
growth = 100 * np.log(both[2023] / both[1960]) / 63   # percent a year
print(len(growth), "countries")
print(growth.sort_values(ascending=False).head(5).round(2))
print(growth.sort_values().head(5).round(2))
print("Poorer in 2023 than in 1960:", (growth < 0).sum())
print(both.sort_values(2023).head(3).round(1))
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
jacks = pd.read_csv(DATA_URL + "commodity_prices.csv")
table = jacks.pivot(index="year", columns="commodity", values="real_price_1900_100")
groups = jacks.drop_duplicates("commodity").set_index("commodity").group
rate = 100 * np.log(table.loc[2020] / table.loc[1900]) / 120
print("Cheaper in 2020 than in 1900:", (rate < 0).sum(), "of", len(rate))
summary = pd.DataFrame({"rate": rate, "group": groups})
print(summary.groupby("group").rate.mean().sort_values().round(2))
print(rate[rate > 0].sort_values().round(2))
first5 = table.loc[1900:1904].mean()                  # average price in 1900-1904
last5 = table.loc[2016:2020].mean()                   # average price in 2016-2020
rate5 = 100 * np.log(last5 / first5) / 116
print("Cheaper with five-year averages:", (rate5 < 0).sum(), "of", len(rate5))
summary5 = pd.DataFrame({"rate": rate5, "group": groups})
print(summary5.groupby("group").rate.mean().sort_values().round(2))
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
pwt = pd.read_csv(DATA_URL + "gdp_pc_countries.csv")
pwt = pwt[pwt.country != "Venezuela"]                 # implausible levels (Problem 4)
wide = pwt.pivot(index="country", columns="year", values="gdp_pc")
sample = wide[[1960, 1990, 2000, 2023]].dropna()      # the countries with data in 1960
early = 100 * np.log(sample[1990] / sample[1960]) / 30
late = 100 * np.log(sample[2023] / sample[2000]) / 23
print(len(sample), "countries")
print(f"1960-1990: correlation {np.corrcoef(np.log(sample[1960]), early)[0, 1]:.2f}")
print(f"2000-2023: correlation {np.corrcoef(np.log(sample[2000]), late)[0, 1]:.2f}")
names = pwt[pwt.region == "Europe & Central Asia"].country.unique()
europe = sample[sample.index.isin(names)]
europe_growth = 100 * np.log(europe[1990] / europe[1960]) / 30
print(len(europe), "countries in Europe & Central Asia")
print(f"1960-1990: correlation {np.corrcoef(np.log(europe[1960]), europe_growth)[0, 1]:.2f}")
```

### Modeling problems

```python
# kind: model
pm.solow_romer(s=0.10).change(s=0.20).plot()
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
old, new = pm.solow_romer(s=0.10), pm.solow_romer(s=0.10).change(s=0.40)
path = new.simulate(years=50).data
print(f"Growth in the first year: {path.g_y[0]:.1%}, after 50 years: {path.g_y[50]:.1%}")
print(f"New BGP / old BGP: {new['y*'] / old['y*']:.2f}   (equation 9: {(0.40 / 0.10) ** 0.5:.2f})")
print(f"y after 50 years / new BGP: {path.y[50] / path['y*'][50]:.3f}")
```

```python
# kind: model
pm.romer(l=0.03).change(l=0.40).plot()
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
old = pm.romer(l=0.03)
y_old = old.simulate(years=20).data.y                     # the old BGP
for l_new in (0.15, 0.65):
    new = old.change(l=l_new)
    y = new.simulate(years=20).data.y
    print(f"l' = {l_new}: impact {new['y'] / old['y'] - 1:+.1%}, long run x{new['y*'] / old['y*']:.2f}, "
          f"back above the old BGP in year {y[y >= y_old].index[0]}")
```

```python
# kind: model
pm.solow_romer(s=0.40, name="an economy like China").change(s=0.35).plot()
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
old = pm.solow_romer(s=0.40)
y_old = old.simulate(years=350).data.y
y = old.change(s=0.30).simulate(years=350).data.y
ratio = (1 - 0.30) * y / ((1 - 0.40) * y_old)          # new consumption / old consumption
print(f"Consumption ratio in year 0: {ratio[0]:.3f}, year 50: {ratio[50]:.3f}, year 350: {ratio[350]:.3f}")
print(f"Lowest ratio: {ratio.min():.3f}")
```

```python
# kind: model
pm.romer().change(z=4).plot()
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for z_new in (2, 8):
    path = pm.romer().change(z=z_new).simulate(years=60).data
    close = path[path.y >= 0.9 * path["y*"]]                 # within 10% of the new BGP
    print(f"z' = {z_new}: within 10% of the new BGP from year {close.index[0]}")
print(f"Half-life of the gap in ideas: {np.log(2) / np.log(1.05):.1f} years")
```
