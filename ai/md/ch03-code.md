# Code: 3. An Overview of Long-Run Economic Growth

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch03-an-overview-of-long-run-economic-growth.html

## Learning goals

## Model overview

### Growth rates and the constant growth rule

### Logarithms, the ratio scale and the Rule of 70

### The average annual growth rate

### Growth rates of products, ratios and powers

## Model in code

### Setup

```python
# kind: model
%pip install -q "git+https://github.com/quarcs-lab/pymacro102@da913d0ebaf4a6d0906b6f71d6a6af66a7dc2011"

import numpy as np              # numbers, and the logarithm np.log
import pandas as pd             # data tables
import pymacro102 as pm         # the models, the data and the figures of this book
```

### Type the model

```python
# kind: model
islandia = pm.learn.growth("""
g  = 0.02                       # growth rate
y0 = 6                          # income per person in year 0

Δy       = g y                  # equation (1): the increase in one year
t_double = ln(2) / ln(1 + g)    # equation (4): the doubling time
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
pm.growth().table()
```

### Checking the key results

```python
# kind: model
population = pm.growth(y0=6, g=0.02).simulate(years=100).data["y"]
print("Year   compound growth, eq. (2)   simple growth")
for t in (1, 35, 70, 100):                                 # t is the year
    print(f"{t:4d}   {population[t]:14.2f} billion   {6 * (1 + 0.02 * t):5.2f} billion")
```

```python
# kind: model
np.log(population).diff().loc[1:5].round(4)
```

```python
# kind: model
pm.growth().table("t_double", "t_70", g=[0.01, 0.02, 0.03, 0.07])
```

```python
# kind: model
t_double = pm.growth(g=0.02)["t_double"]
print(f"At 2%, after {t_double:.2f} years: {6 * 1.02 ** t_double:.3f} billion")        # equation (2)
```

```python
# kind: model
first, last, years = 6, population[100], 100
print(f"Equation (6) gives back:                {(last / first) ** (1 / years) - 1:.4f}")
print(f"Log version, exp(slope) - 1:            {np.exp((np.log(last) - np.log(first)) / years) - 1:.4f}")
print(f"Up 10% then down 10%, two years:        {(1.10 * 0.90) ** (1 / 2) - 1:.4f}   (not 0)")
higher = (1.01 * last / first) ** (1 / years) - 1          # the last value is 1 percent larger
print(f"Final value 1% higher: the growth rate rises by {100 * (higher - 0.02):.4f} percentage points")
```

```python
# kind: model
gy, gL = 0.019, 0.014                  # growth of GDP per person and of the population
y1, L1 = 1 + gy, 1 + gL                # both start at 1, and these are the values one year later
print(f"Product  y x L:    rule (7) {gy + gL:.5f}   exact {y1 * L1 - 1:.5f}")
print(f"Ratio    y / L:    rule (8) {gy - gL:.5f}   exact {y1 / L1 - 1:.5f}")
print(f"Power    y^(1/3):  rule (9) {gy / 3:.5f}   exact {y1 ** (1 / 3) - 1:.5f}")
print(f"Power    L^(-2):   rule (9) {-2 * gL:.5f}   exact {L1 ** -2 - 1:.5f}")
print(f"In logs the product rule is exact: {np.log(y1 * L1):.5f} = {np.log(y1) + np.log(L1):.5f}")
```

## Growth over the very long run

### Fig. 1: Economic growth over the very long run

```python
# kind: model
six = ["United States", "Japan", "United Kingdom", "Argentina", "China", "Ghana"]
pm.facts.income_per_person(six, start=1).plot()
```

```python
# kind: model
pm.facts.income_per_person(six, form="relative", year=2022).table()
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 2: Per capita GDP in the United States

```python
# kind: model
pm.facts.income_per_person("United States").plot()
```

```python
# kind: model
us = pm.facts.income_per_person("United States").data["United States"]      # one value for each year
print(f"1870: ${us[1870]:,.0f}   2022: ${us[2022]:,.0f}   ratio: {us[2022] / us[1870]:.1f}")
print(f"1970: ${us[1970]:,.0f}   2000: ${us[2000]:,.0f}   ratio: {us[2000] / us[1970]:.1f}")
```

```python
# kind: model
# Your turn: try it here

```

## The mathematics of growth

### Fig. 3: Population over time

```python
# kind: model
L = 6.0
for year in range(100):                    # one hundred times
    L = L * (1 + 0.02)                     # equation (1), applied once per year
print(f"Year by year:  L_100 = {L:.2f} billion")
print(f"Formula (2):   L_100 = {6 * 1.02 ** 100:.2f} billion")
```

```python
# kind: model
pm.growth(y0=6, g=0.02).plot()
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 4: Population over time, revisited

```python
# kind: model
pm.growth(y0=6, g=0.02).table("y", years=105, every=35)
```

```python
# kind: model
pm.growth(y0=6, g=0.02).plot()
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 5: U.S. per capita GDP on a ratio scale

```python
# kind: model
pm.facts.income_per_person("United States", form="log").plot()
```

```python
# kind: model
print(f"Textbook numbers, 1870 to 2022: {(76000 / 4200) ** (1 / 152) - 1:.2%}")
periods = [(1870, 2025), (1870, 1929), (1950, 2005)]
pm.facts.income_per_person("United States", form="growth", year=periods).table()
```

```python
# kind: model
# Your turn: try it here

```

## Growth across countries

### Fig. 6: Per capita GDP since 1870

```python
# kind: model
seven = ["United States", "United Kingdom", "Japan", "Argentina", "South Africa", "China", "India"]
pm.facts.income_per_person(seven, form="log").plot()
```

```python
# kind: model
for country, period in [("Japan", (1950, 1990)), ("China", (1978, 2022)), ("India", (1990, 2019))]:
    growth = pm.facts.income_per_person(country, form="growth", year=period).data.iloc[0, 0]
    print(f"{country}, {period[0]} to {period[1]}: {growth:.1f}% a year")
```

```python
# kind: model
pm.facts.income_per_person(seven, form="relative", year=2019).table()
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 7: Levels and growth rates of per capita GDP

```python
# kind: model
panel = pm.data("growth")
panel[panel.year == 2023].nsmallest(5, "gdp_per_person")[["country", "gdp_per_person"]]
```

```python
# kind: model
pm.facts.growth_and_income(form="log", country="Bolivia").plot()
```

```python
# kind: model
growth = pm.facts.growth_and_income(form="log").data["growth"]         # percent a year, 1960 to 2023
g = growth["Singapore"] / 100
print(f"Singapore grew {g:.1%} a year: it doubles every {pm.growth(g=g)['t_double']:.0f} years")
print(f"Over 63 years its income rose by a factor of {(1 + g) ** 63:.0f}")           # equation (2)
print(f"Madagascar: {growth['Madagascar']:.1f}% a year; Nicaragua: {growth['Nicaragua']:.1f}% a year")
```

```python
# kind: model
# Your turn: try it here

```

## Counting people, not countries

### Fig. 8: The world's population by per capita GDP

```python
# kind: model
pm.facts.population_by_income(year=[1960, 2019]).plot()
```

```python
# kind: model
people = pm.facts.population_by_income(year=[1960, 2019]).data          # income and people (millions) in each country
line = 0.05 * people["income 2019"]["United States"]
share = {}
for year in (1960, 2019):
    below = people[people[f"income {year}"] < line]                     # the countries below the line
    share[year] = below[f"people {year}"].sum() / people[f"people {year}"].sum()
    print(f"Share below the line in {year}: {share[year]:.1%}")
world = people["people 2019"].sum() / 1000                              # billions
print(f"People below the line in 2019:                {share[2019] * world:.2f} billion")
print(f"... if the 1960 distribution had not changed: {share[1960] * world:.2f} billion")
```

```python
# kind: model
# Your turn: try it here

```

## Rules for growth rates

### Fig. 9: U.S. population, GDP and per capita GDP

```python
# kind: model
pm.facts.output_and_population("United States").plot()
```

```python
# kind: model
pm.facts.output_and_population("United States", form="growth", year=(1870, 2025)).table()
```

```python
# kind: model
gx, gy = 0.10, 0.03
x, y = 1 + gx, 1 + gy                  # both start at 1, and these are the values one year later
rows = [
    ["z = x × y", gx + gy, x * y - 1],
    ["z = x / y", gx - gy, x / y - 1],
    ["z = y / x", gy - gx, y / x - 1],
    ["z = x²", 2 * gx, x ** 2 - 1],
    ["z = y^(1/2)", 0.5 * gy, y ** 0.5 - 1],
    ["z = x^(1/2) y^(-1/4)", 0.5 * gx - 0.25 * gy, x ** 0.5 * y ** -0.25 - 1],
]
pd.DataFrame(rows, columns=["Case", "Rule", "Exact one-year growth"]).round(4)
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
r0 = 0.1328                                    # India relative to the U.S. in 2022 (Maddison)
for g_india in [1.078 / 1.0105 - 1, 0.0483]:
    years = np.log(0.5 / r0) / (np.log(1 + g_india) - np.log(1 + 0.0111))
    print(f"India growing {100 * g_india:.2f}% a year: half the U.S. level after {years:.1f} years, around {2022 + years:.0f}")
```

### Data-based problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
maddison = pm.facts.income_per_person("all").data
for year in [1870, 2022]:
    one_year = maddison.loc[year].dropna()
    print(f"{year}: {len(one_year)} countries; {one_year.idxmax()} {one_year.max():,.0f} / "
          f"{one_year.idxmin()} {one_year.min():,.0f} = {one_year.max() / one_year.min():.1f}")
in_1870 = maddison.loc[1870].dropna().index
same = maddison.loc[2022, in_1870]
print(f"2022, the same {len(same)} countries: {same.max() / same.min():.1f}")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
yearly = us.pct_change().dropna()                     # the growth rate of each year, from 1871
print((100 * yearly.sort_values().head(5)).round(1))
for first, last in [(1870, 2025), (1870, 1949), (1950, 2025)]:
    rates = yearly.loc[first + 1:last]
    plain = 100 * rates.mean()
    eq6 = 100 * ((us[last] / us[first]) ** (1 / (last - first)) - 1)
    print(f"{first}-{last}: plain average {plain:.2f}%, equation (6) {eq6:.2f}%, "
          f"standard deviation {100 * rates.std():.1f}%")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
four = ["Argentina", "Australia", "Canada", "United States"]
print(pm.facts.income_per_person(four, form="relative", year=[1913, 2022]).table())
print(pm.facts.income_per_person(four, form="growth", year=(1913, 2022)).table())
income = pm.facts.income_per_person(four).data
g_aus = (income["Australia"][2022] / income["Australia"][1913]) ** (1 / 109) - 1       # equation (6)
what_if = income["Argentina"][1913] * (1 + g_aus) ** 109                               # equation (2)
print(f"Argentina at Australia's rate: {what_if:,.0f} dollars, {what_if / income['Argentina'][2022]:.1f} times its actual level")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for start_year in [1960, 2000]:
    first = pm.facts.growth_and_income(start=start_year, income="first year").data
    last = pm.facts.growth_and_income(start=start_year, income="last year").data
    us_growth = first.growth["United States"]
    print(f"{start_year}-2023, {len(first)} countries: correlation with the start level "
          f"{first.growth.corr(np.log(first.income)):.2f}, with the 2023 level {last.growth.corr(np.log(last.income)):.2f}; "
          f"{(first.growth > us_growth).sum()} grew faster than the U.S. ({us_growth:.2f}%)")
```

### Modeling problems

```python
# kind: model
pm.growth(y0=6, g=0.016).plot()
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
paths = [("7 to 8 billion", 7, 8, 12), ("8 to 9 billion", 8, 9, 15), ("8 to 10.3 billion", 8, 10.3, 63)]
for name, low, high, years in paths:
    n = (high / low) ** (1 / years) - 1                     # equation (6)
    world = pm.growth(y0=low, g=n)
    print(f"{name}: n = {100 * n:.2f}% a year, doubling time {world['t_double']:.1f} years "
          f"(Rule of 70: {world['t_70']:.1f})")
print(f"8 billion at the 7-to-8 rate for 63 years: {8 * (8 / 7) ** (63 / 12):.1f} billion")
```

```python
# kind: model
pm.facts.output_and_population("Niger", form="growth", year=(1990, 2022)).plot()
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for country_name in ["Niger", "Bangladesh"]:
    print(country_name, pm.facts.output_and_population(country_name, form="growth", year=(1990, 2022)).data.round(2))
gY, gL_niger, gL_bangladesh, gy_niger, gy_bangladesh = 0.0410, 0.0364, 0.0141, 0.0045, 0.0509
gy_rule = gY - gL_bangladesh                            # (b): ratio rule, GDP growth unchanged
gy_eq10 = gy_niger + (gL_niger - gL_bangladesh) / 3     # (c): equation (10), g_A and g_K unchanged
for name, rate in [("Niger", gy_niger), ("Bangladesh", gy_bangladesh), ("(b) ratio rule", gy_rule), ("(c) equation (10)", gy_eq10)]:
    print(f"{name}: GDP per person grows {100 * rate:.2f}% a year and doubles in {pm.growth(g=rate)['t_double']:.0f} years")
```

```python
# kind: model
pm.facts.population_by_income(year=[1990, 2010, 2019, 2023]).plot()
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
years = [1990, 2010, 2015, 2019, 2023]
people = pm.facts.population_by_income(year=years).data
line = 0.05 * people["income 2019"]["United States"]
poor_share = {}
for year in years:
    below = people[people[f"income {year}"] < line]
    poor_share[year] = below[f"people {year}"].sum() / people[f"people {year}"].sum()
    print(f"{year}: {poor_share[year]:.1%} of people below the line")
for first, last in [(1990, 2019), (2010, 2023)]:
    g_share = (poor_share[last] / poor_share[first]) ** (1 / (last - first)) - 1        # equation (6)
    to_3 = np.log(0.03 / poor_share[last]) / np.log(1 + g_share)
    print(f"{first}-{last}: {100 * g_share:.2f}% a year, halves in {np.log(0.5) / np.log(1 + g_share):.1f} years, "
          f"3% in {last + to_3:.0f}, {poor_share[last] * (1 + g_share) ** (2030 - last):.1%} in 2030")
print(below.sort_values("people 2023").tail(5)[["people 2023", "income 2023"]])
```
