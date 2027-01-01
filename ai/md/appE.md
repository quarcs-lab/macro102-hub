<!-- E. Growth and Convergence Across Countries — from "Intermediate Macroeconomics: An Interactive Python Approach" by Carlos Mendez, https://quarcs-lab.github.io/macro102-site/ (CC BY-NC 4.0). Web page: https://quarcs-lab.github.io/macro102-site/notebooks/appE-growth-and-convergence-across-countries.html -->

# E. Growth and Convergence Across Countries

## Learning goals

Do poor countries grow faster than rich ones and catch up? The Solow model says they should, at least when they
share the same steady state. This appendix tests that prediction on 84 countries from 1960 to 2019. By the end of
it you will be able to:

- **derive** the speed of convergence $\beta=(1-\alpha)(\bar{n}+\bar{g}+\bar{d})$ and the half-life $\ln 2/\beta$
  from the Solow model, and turn the model into a regression of growth on initial income;
- tell **β-convergence** (poor countries grow faster) from **σ-convergence** (incomes become more equal), and
  explain why the first does not guarantee the second;
- estimate β-convergence by **OLS** with robust standard errors, convert the slope into a speed and a half-life,
  and estimate the speed directly by **nonlinear least squares** (NLS);
- check whether the answer depends on the period, with a **structural break**, **rolling windows** and a
  **heatmap** of every start and end year;
- measure **σ-convergence** with the variance of log income and its confidence interval;
- do all of this with **pymacro102**, the Python library of this book, and with short regressions in
  **statsmodels** and **SciPy**.

## Setup

Most of this appendix is ready to use in [pymacro102](https://quarcs-lab.github.io/pymacro102/), the Python library of this book. You do not have to
write its functions. The first time that a function appears, its name is a link to its own page in the documentation.

Two other libraries are new compared with the
chapters. **statsmodels** runs regressions and reports standard errors, p-values and confidence intervals, as a
statistics package does. **SciPy** holds numerical tools: here, a solver for nonlinear least squares and a statistical test.
Both come with Colab, so the cell installs only the library of the book. Run it once, before anything else.

```python
%pip install -q "git+https://github.com/quarcs-lab/pymacro102@da913d0ebaf4a6d0906b6f71d6a6af66a7dc2011"

import numpy as np              # logarithms
import pandas as pd             # data tables
import statsmodels.api as sm    # regressions with standard errors
from scipy import optimize      # nonlinear least squares
from scipy import stats         # statistical tests
import pymacro102 as pm         # the models, the data and the figures of this book
```

## E.1 Why convergence?

In the Solow model of [Chapter 5](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html#transition-dynamics-in-the-data),
an economy that starts below its steady state grows fast, and its growth slows down as it gets closer. This is
the **principle of transition dynamics**: the further below its steady state an economy is, the faster it grows.
Two economies with the same saving rate, population growth, depreciation and technology have the same steady
state, so the poorer one should grow faster and catch up. Chapter 5 found this pattern among OECD countries,
but not in a large sample of countries around the world.

This appendix turns that picture into numbers. It asks four questions:

1. **Do poor countries grow faster?** Regress growth on initial income: a negative slope is
   **β-convergence**.
2. **How fast do they catch up?** Convert the slope into a **speed of convergence** β, the share of the gap to
   the steady state that closes each year, and into a **half-life**, the number of years it takes to close half
   of the gap.
3. **Does the answer depend on the period?** Split the sample in 2000, roll the start year forward, and look at
   every pair of start and end years.
4. **Are incomes becoming more equal?** Track the cross-country variance of log income: a falling variance is
   **σ-convergence**.

| Concept | Meaning | Section |
|---|---|---|
| β-convergence | Poorer countries grow faster: negative slope of growth on log initial income | E.4, E.5 |
| Speed of convergence β | Share of the remaining log gap closed each year | E.2, E.6, E.7 |
| Half-life | Years needed to close half of the gap, $\ln 2/\beta$ | E.2, E.6 |
| NLS | Estimating β directly from the nonlinear equation | E.7 |
| Rolling window | Re-estimating with a start year that moves forward | E.8 |
| σ-convergence | The cross-country variance of log income falls over time | E.9, E.11 |

## E.2 From the Solow model to a convergence regression

This section derives, step by step, the equation that the rest of the appendix estimates. We use the Solow model
with population growth and technological progress, in continuous time. Bars mark parameters, as in the
chapters.

### Assumptions

- Production is Cobb–Douglas with labor-augmenting technology: $Y=K^{\alpha}(AL)^{1-\alpha}$, with capital share
  $0<\alpha<1$. Chapters 4 and 5 use $\alpha=1/3$.
- Workers grow at rate $\bar{n}$ and technology at rate $\bar{g}$: $\dot{L}/L=\bar{n}$ and $\dot{A}/A=\bar{g}$.
  A dot over a variable is its change per unit of time ([Appendix C.11](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.11-continuous-time-and-differential-equations)).
- A constant share $\bar{s}$ of output is invested and capital depreciates at rate $\bar{d}$:
  $\dot{K}=\bar{s}Y-\bar{d}K$.

Because output per worker grows forever when technology grows, we measure everything per **effective worker**,
$AL$: $\hat{k}\equiv K/(AL)$ and $\hat{y}\equiv Y/(AL)$. Dividing the production function by $AL$ gives
$\hat{y}=\hat{k}^{\alpha}$.

### Solving the model

**Step 1: the law of motion.** The growth rate of a ratio is the growth rate of the numerator minus that of the
denominator ([Appendix C.5](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.5-growth-rates-and-the-growth-rules)):

$$\frac{\dot{\hat{k}}}{\hat{k}}=\frac{\dot{K}}{K}-\bar{n}-\bar{g}.$$

The growth rate of capital is $\dot{K}/K=\bar{s}Y/K-\bar{d}$, and $Y/K=\hat{y}/\hat{k}=\hat{k}^{\alpha-1}$. So

$$\frac{\dot{\hat{k}}}{\hat{k}}=\bar{s}\,\hat{k}^{\alpha-1}-(\bar{n}+\bar{g}+\bar{d}). \tag{1}$$

Investment per effective worker pushes $\hat{k}$ up. Depreciation, new workers and better technology all spread
the capital stock more thinly and push it down. When the two forces are equal, $\hat{k}$ stops changing. That is
the steady state:

$$\hat{k}^*=\left(\frac{\bar{s}}{\bar{n}+\bar{g}+\bar{d}}\right)^{1/(1-\alpha)},\qquad \hat{y}^*=(\hat{k}^*)^{\alpha}.$$

**Step 2: logs.** Write $x\equiv\ln\hat{k}$. The growth rate of $\hat{k}$ is the time derivative of its log,
$\dot{x}=\dot{\hat{k}}/\hat{k}$, and $\hat{k}^{\alpha-1}=e^{-(1-\alpha)x}$. Equation (1) becomes

$$\dot{x}=f(x)\equiv\bar{s}\,e^{-(1-\alpha)x}-(\bar{n}+\bar{g}+\bar{d}).$$

**Step 3: a straight-line approximation near the steady state.** Close to $x^*=\ln\hat{k}^*$, replace $f$ by its
tangent: $f(x)\approx f(x^*)+f'(x^*)(x-x^*)$. At the steady state $f(x^*)=0$, which also tells us that
$\bar{s}\,e^{-(1-\alpha)x^*}=\bar{n}+\bar{g}+\bar{d}$. The derivative is

$$f'(x^*)=-(1-\alpha)\,\bar{s}\,e^{-(1-\alpha)x^*}=-(1-\alpha)(\bar{n}+\bar{g}+\bar{d}).$$

So $\dot{x}\approx-\beta\,(x-x^*)$, with the **speed of convergence**

$$\beta\equiv(1-\alpha)(\bar{n}+\bar{g}+\bar{d}). \tag{2}$$

**A note on notation.** We follow Barro and Sala-i-Martin: β is the speed and, below, λ is the regression slope.
[Appendix F](https://quarcs-lab.github.io/macro102-site/notebooks/appF-augmented-solow-growth-model.html), which
follows Mankiw, Romer and Weil (1992), writes the speed as λ, because there β is the share of human capital.

**Step 4: from capital to output.** Since $\ln\hat{y}=\alpha x$, the log gap of output is $\alpha$ times the log
gap of capital, and it shrinks at the same speed:
$\frac{d}{dt}\left(\ln\hat{y}-\ln\hat{y}^*\right)=-\beta\left(\ln\hat{y}-\ln\hat{y}^*\right)$.

**Step 5: solve the differential equation.** A variable whose change is $-\beta$ times its level decays
exponentially ([Appendix C.11](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.11-continuous-time-and-differential-equations)):

$$\ln\hat{y}(t)-\ln\hat{y}^*=e^{-\beta t}\left[\ln\hat{y}(0)-\ln\hat{y}^*\right]. \tag{3}$$

Each year, a share β of the remaining log gap closes. Half of the gap is gone when $e^{-\beta t}=1/2$, so the
**half-life** is

$$t_{1/2}=\frac{\ln 2}{\beta}. \tag{4}$$

This is the continuous-time cousin of the half-life of a difference equation in
[Appendix C.10](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.10-difference-equations-how-macro-variables-move-over-time).

**Step 6: back to output per worker.** The data measure output per person, $y=Y/L=A\hat{y}$, so
$\ln y(t)=\ln A(0)+\bar{g}t+\ln\hat{y}(t)$. Growth over $T$ years is

$$\ln y(T)-\ln y(0)=\bar{g}T+\ln\hat{y}(T)-\ln\hat{y}(0)=\bar{g}T+\left(1-e^{-\beta T}\right)\left[\ln\hat{y}^*-\ln\hat{y}(0)\right],$$

where the second step uses equation (3) at $t=T$. Now replace $\ln\hat{y}(0)$ by $\ln y(0)-\ln A(0)$ and divide by
$T$:

$$\frac{1}{T}\ln\frac{y(T)}{y(0)}=a-\frac{1-e^{-\beta T}}{T}\,\ln y(0),\qquad
a\equiv\bar{g}+\frac{1-e^{-\beta T}}{T}\left[\ln\hat{y}^*+\ln A(0)\right]. \tag{5}$$

This is the **Barro–Sala-i-Martin equation**. Average annual growth falls with log initial income, and the
slope depends only on the speed β and the length of the period $T$.

### What the model predicts

**A regression.** For a cross-section of countries $i$, equation (5) becomes a linear regression of growth on log
initial income,

$$g_i\equiv\frac{1}{T}\ln\frac{y_{i,T}}{y_{i,0}}=a+\lambda\,\ln y_{i,0}+\varepsilon_i,\qquad
\lambda=-\frac{1-e^{-\beta T}}{T}. \tag{6}$$

A positive speed β gives a negative slope λ. Solving the second equation for β turns an estimated slope into a
speed:

$$\beta=-\frac{\ln(1+\lambda T)}{T},\qquad\text{which needs } 1+\lambda T>0. \tag{7}$$

For short periods, $\lambda\approx-\beta$. Over long periods λ is smaller in absolute value than β, because
most of the gap has already closed. With β = 0.02 and $T=59$, λ = −0.0117.

**Absolute or conditional?** The intercept $a$ holds the steady state $\hat{y}^*$, the technology level $A(0)$
and its growth rate $\bar{g}$. A single regression line fits all countries only if these are the same
everywhere. Then the model predicts **absolute (unconditional) convergence**, and this is what we test. If
countries have different steady states, each converges to its own. That is **conditional convergence**, which
needs controls for the steady state in the regression.

**How fast?** With $\alpha=1/3$, $\bar{n}=0.01$, $\bar{g}=0.02$ and $\bar{d}=0.05$, equation (2) gives
β = (2/3)(0.08) ≈ 0.053: the gap closes by about 5.3 percent a year, with a half-life of about 13 years. Studies
of conditional convergence usually find a speed near 2 percent a year, a half-life of about 35 years. The
model matches this only with a much larger capital share, near $\alpha=0.75$. One reading is that "capital"
should include human capital, which raises the share of output paid to accumulated factors.

### The model in code

Python can read equations (2) and (4) almost as we write them on paper. The function
[`pm.learn.convergence`](https://quarcs-lab.github.io/pymacro102/reference/learn-convergence.html) takes them as text, with the numbers of the
paragraph above. A space means "times". The command [`check`](https://quarcs-lab.github.io/pymacro102/reference/command-check.html) compares your
equations with the ones of the book, and [`steps`](https://quarcs-lab.github.io/pymacro102/reference/command-steps.html) puts the numbers into them.

```python
speed = pm.learn.convergence("""
alpha = 1/3                        # capital share
n = 0.01, g = 0.02, d = 0.05       # growth of population and technology, depreciation
beta = (1 - alpha) (n + g + d)     # equation (2): the speed of convergence
half_life = ln(2) / beta           # equation (4): years until half of the gap is closed
""")
speed.check()
```

```python
speed.steps()
```

**Check the algebra with numbers.** Start an economy at three-quarters of its steady-state output per effective
worker. The approximation predicts a half-life of $\ln 2/\beta$. The function
[`pm.convergence`](https://quarcs-lab.github.io/pymacro102/reference/convergence.html) also solves equation (1) exactly, without the
straight line of step 3, and tells us when the gap really halves. The command
[`table`](https://quarcs-lab.github.io/pymacro102/reference/command-table.html) shows both half-lives.

```python
pm.convergence(start=0.75).table()
```

The two half-lives are close but not equal: the exact economy closes half of its gap in about 10.5 years, not
13. The straight line is exact only near the steady state. Further below it, capital is scarce and very
productive, so the exact economy grows faster than the approximation says. Try `pm.convergence(start=0.25).table()`: an
economy at a quarter of its steady state halves its gap in about 4 years. The saving rate $\bar{s}$ moves the steady state but not the
speed, which is why equation (2) has no $\bar{s}$.

### Seeing the speed of convergence

**Goal.** See how the capital share and the three "dilution" rates set the speed at which the gap closes.

The command [`plot`](https://quarcs-lab.github.io/pymacro102/reference/command-plot.html) draws output per effective worker, compared with its steady
state. The solid line is the exact path, and the dotted line is the approximation of equation (3). Move the sliders, and read
the speed and the half-life in the sentence above the graph.

```python
pm.convergence().plot()
```

**Source.** Model: the Solow model with population growth and technology, equations (1) to (4) of this
appendix; the economy starts at three-quarters of its steady-state output per effective worker (log gap 0.29).

**What to notice.**

- With the textbook capital share of about 1/3, the approximation says half of the gap closes in about
  13 years, and the exact economy is even faster. Convergence in the Solow model is fast.
- A larger capital share slows convergence: diminishing returns set in more slowly, so the pull back to the
  steady state is weaker. At α = 0.9 the half-life is over 80 years.
- The exact path lies above the dotted approximation: away from the steady state, convergence is faster than
  the linear formula says. The distance between the two shrinks as α rises, because the law of motion becomes closer
  to a straight line.

**Your turn.** Keep $\bar{n}=0.01$, $\bar{g}=0.02$ and $\bar{d}=0.05$. Which capital share gives a speed of
2 percent a year, the speed found in many studies? What is the half-life then?

**Hint.**

Solve $(1-\alpha)(0.08)=0.02$ for α, or read it in the graph `pm.convergence().plot("speed")`, which has a dotted line
at 2 percent a year. Check with `pm.convergence(alpha=0.75)["β"]` and `pm.convergence(alpha=0.75)["half_life"]`.

## E.3 The data: 84 countries, 1960–2019

We use the Penn World Table 10.0 (PWT), the standard source for comparing real income across countries. Output
is real GDP at purchasing-power parities (`rgdpe`), and income per person is `gdppc = rgdpe / pop`. The prepared
file applies four sample rules:

- **No oil producers.** Their income depends on oil prices and reserves, not on the capital accumulation that
  the Solow model describes.
- **No very small countries.** Country-years with fewer than 1 million people are dropped.
- **1960 to 2019.** Reliable data for many countries start around 1960; 2019 is the last year before the
  pandemic in PWT 10.0.
- **A balanced panel.** Only countries with data in 1960 are kept. Every country is then observed in every
  year, so the sample does not change from one period to the next. The cost: 40 countries are dropped because
  their data start later, most of them in Eastern Europe and the former Soviet Union, and in Africa.

The function [`pm.data`](https://quarcs-lab.github.io/pymacro102/reference/data.html) opens the tables behind the figures. The prepared file is the
table `"catching up"`.

```python
data = pm.data("catching up")
print(data.shape, "|", data["country"].nunique(), "countries |", data["year"].min(), "to", data["year"].max())
data.head()
```

The columns are the name of the country, its code, the year, and real GDP per person in 2017 dollars (`gdp_per_person`).

**Look at your data.** The distribution of income is very skewed: the mean is far above the median, because a
few rich countries pull it up. This is one reason to work with the **log** of income.

```python
income = data["gdp_per_person"]
print(income.describe().round(0))
print("skewness of GDP per person:        ", round(income.skew(), 2))
print("skewness of log GDP per person:    ", round(np.log(income).skew(), 2))
```

**A wide table.** For cross-country comparisons it is easier to have one row per country and one column per
year.

> **Python note.** `pivot` reshapes a long table (one row per country-year) into a wide one. `wide[1960]` is then
> the column of all countries in 1960, and `wide.loc["Japan"]` the row of Japan in all years.

```python
wide = data.pivot(index="country", columns="year", values="gdp_per_person")
print(wide.shape)
wide[[1960, 2000, 2019]].round(0).sort_values(1960).iloc[[0, 1, 2, -3, -2, -1]]
```

## E.4 β-convergence: do poor countries grow faster?

We now estimate equation (6) for 1960–2019. Each country gives one point: log GDP per person in 1960 on the
horizontal axis and its average annual growth from 1960 to 2019 on the vertical axis.

The regression needs two columns: the log of income in the first year, and average annual growth. We use
**robust standard errors** (HC1), which stay valid when the spread of the errors differs across countries.

> **Python note.** `sm.add_constant(x)` adds a column of ones, so the regression has an intercept $a$.
> `sm.OLS(y, X).fit(cov_type="HC1", use_t=True)` runs ordinary least squares with robust standard errors and
> $t$-based p-values. The result holds `.params` (the estimates), `.bse` (standard errors), `.pvalues` and
> `.conf_int()`.

```python
start, end = 1960, 2019
T = end - start
log_y0 = np.log(wide[start]).rename("log_y0")          # log GDP per person in the first year
growth = np.log(wide[end] / wide[start]) / T           # average annual growth
fit = sm.OLS(growth, sm.add_constant(log_y0)).fit(cov_type="HC1", use_t=True)
print(fit.summary().tables[1])
print(f"R-squared = {fit.rsquared:.4f}, N = {int(fit.nobs)}")
```

The slope is λ = 0.00057 (the table rounds it to 0.0006), positive but tiny, with a p-value of 0.66. Over the whole period, poor countries did
**not** grow faster than rich ones: initial income explains almost none of the differences in growth
(R² = 0.001).

Equation (7) converts the slope into the speed β. It needs $1+\lambda T>0$, and the half-life of equation (4) exists only
for a positive speed. Here the speed is negative, so there is no half-life.

```python
slope = fit.params["log_y0"]
print(f"slope = {slope:+.5f}, speed beta = {-np.log(1 + slope * T) / T:+.5f}")
```

The graph named `"countries"` draws this regression for the 84 countries, with the same robust standard errors. The last
year is always 2019. Press **Play** to move the first year from 1960 to 2009. The list under the graph marks any country.

```python
pm.convergence().plot("countries", country="Bolivia")
```

**Sources.** Data: [Penn World Table 10.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and
Timmer 2015), real GDP per person (`rgdpe`/`pop`) in 2017 dollars, 84-country balanced panel.
Prepared file: [`data/appE/pwt100_convergence.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appE/pwt100_convergence.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appE/README.md)).

Hover over a point to see the country.

**What to notice.**

- From 1960, the cloud of points has no slope. South Korea, Singapore and Taiwan were poor and grew by about
  5 to 6 percent a year, but many other poor countries grew slowly or not at all.
- Press Play and stop at 2000: the line now slopes down, and the slope is significant. Since 2000, poorer
  countries have grown faster on average.
- The points are scattered widely around the line in every period. Initial income alone explains little of why
  some countries grow faster than others.

**Your turn.** Use the regression cell above to estimate the slope for 1970–2019 and for 1980–2019. Is either significant at
5 percent? Then change the sample: keep only the countries whose 1960 income was above the median (a "club" of
richer countries) and rerun the 1960–2019 regression.

**Hint.**

Copy the cell, and change its first line to `start, end = 1970, 2019`. `fit.params` and `fit.pvalues` give the slope and its
p-value. For the club, go back to 1960, build `rich = log_y0 > log_y0.median()`, and run `sm.OLS(...)` on `growth[rich]` and
`sm.add_constant(log_y0[rich])`.

## E.5 A structural break at 2000

A single regression over 60 years can hide two different stories. We split the sample at a **breakpoint**,
2000 by default, and estimate equation (6) separately before and after it.

```python
for start, end in [(1960, 2000), (2000, 2019)]:
    growth = np.log(wide[end] / wide[start]) / (end - start)
    fit = sm.OLS(growth, sm.add_constant(np.log(wide[start]))).fit(cov_type="HC1", use_t=True)
    print(f"{start}-{end}: slope = {fit.params[start]:+.5f} (SE {fit.bse[start]:.5f}, p = {fit.pvalues[start]:.3f})")
```

Before 2000 the slope is **positive** and significant: rich countries grew faster, and incomes drifted apart.
After 2000 it is **negative** and significant: poor countries grew faster. The full-period slope of about zero
averages these two eras.

To see both eras, we give our own numbers to the function [`pm.relationship`](https://quarcs-lab.github.io/pymacro102/reference/relationship.html).
It takes any two columns of a table, and it draws the points and the line of least squares. Growth is in percent a year here,
so the slopes are 100 times larger than the ones above. The intervals use HC3, a slightly more careful version of the robust
errors. Read the step in the sentence above each graph: for the first one it is 0.1 of log income, and for the second one it is 1.
First the years before the breakpoint:

```python
year = 2000                                            # the breakpoint
before = pd.DataFrame({"log_income": np.log(wide[1960]),
                       "average_growth": 100 * np.log(wide[year] / wide[1960]) / (year - 1960)})
pm.relationship("log_income", "average_growth", data=before.reset_index()).plot()
```

And then the years after it:

```python
after = pd.DataFrame({"log_income": np.log(wide[year]),
                      "average_growth": 100 * np.log(wide[2019] / wide[year]) / (2019 - year)})
pm.relationship("log_income", "average_growth", data=after.reset_index()).plot()
```

**Sources.** Data: [Penn World Table 10.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and
Timmer 2015), real GDP per person (`rgdpe`/`pop`).
Prepared file: [`data/appE/pwt100_convergence.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appE/pwt100_convergence.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appE/README.md)).

**What to notice.**

- With a breakpoint at 2000, the first line slopes up (divergence) and the second line slopes down
  (convergence).
- Change `year`, and run both cells again: the years after the breakpoint show significant convergence only for breakpoints between 2000
  and 2008, and even there the intervals of 2002 and 2003 just include zero. With earlier breakpoints the slope is negative from 1990 on, but not significant. The turn to
  catch-up growth is recent.
- Hover over the points of the second graph: Ethiopia, Romania, India and Bangladesh were among the fastest growers after
  2000, at about 6 to 8 percent a year.

**Your turn.** Choosing a breakpoint after looking at the data is risky: we may find a "break" that is only
noise. Try breakpoints of 1990 and 2008. Is the post-break slope significant in each case? What does this tell
you about how sure we can be that 2000 is "the" turning point?

**Hint.**

Copy the loop above, and write `[(1990, 2019), (2000, 2019), (2008, 2019)]` in its first line. Compare the slopes and the
p-values.

## E.6 From the slope to the speed: the OLS route

The slope λ depends on the length of the period, so slopes from periods of different lengths cannot be compared
directly. The speed β can: it is a rate per year. We convert each slope with equation (7) and add the half-life
from equation (4), for six periods.

The function [`pm.facts.speed_of_convergence`](https://quarcs-lab.github.io/pymacro102/facts/speed_of_convergence.html) runs the same regression for each
period and converts its slope. The speed and the ends of its 95 percent confidence interval are in percent a year.

```python
speeds = pm.facts.speed_of_convergence()
speeds.table()
```

The **upper** end of the confidence interval for λ gives the **lower** end for β, and the
other way round. A larger slope means slower convergence, so the bounds swap places.

```python
speeds.plot()
```

**Sources.** Data: [Penn World Table 10.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and
Timmer 2015), real GDP per person (`rgdpe`/`pop`).
Prepared file: [`data/appE/pwt100_convergence.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appE/pwt100_convergence.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appE/README.md)).
The 2 percent benchmark is the speed of conditional convergence in Barro and Sala-i-Martin (1992).

**What to notice.**

- Only 2000–2019 shows significant convergence, at 0.36 percent a year: a half-life of about 190 years. At this
  pace it would take almost two centuries to close half of today's income gaps.
- 1960–2000 shows divergence: a negative speed of −0.40 percent a year.
- The Solow model with α = 1/3 predicts more than 5 percent a year. Absolute convergence in the data is more than
  ten times slower. Countries do not share one steady state.

**Your turn.** Compute the speed and the half-life for 2005–2019. Is it faster or slower than for 2000–2019?

**Hint.**

`pm.facts.speed_of_convergence(start=2005).table()`. The first row is the period 2005 to 2019.

## E.7 Estimating the speed directly: nonlinear least squares

Equation (6) is linear in λ but **nonlinear in β**: β sits inside an exponential. OLS can only estimate λ, which
is why we converted. **Nonlinear least squares** (NLS) estimates β directly. It searches for the values of $a$ and
β that make the sum of squared errors as small as possible:

$$\min_{a,\beta}\ \sum_i\left[g_i-a+\frac{1-e^{-\beta T}}{T}\ln y_{i,0}\right]^2.$$

There is no formula for the answer, so the computer finds it step by step, starting from a first guess. SciPy's
`optimize.curve_fit` does this.

**Robust standard errors for NLS.** Near the solution, NLS behaves like OLS on the *derivatives* of the model with
respect to its parameters. We collect them in a matrix $J$ (one row per country, one column per parameter) and
apply the same robust "sandwich" formula that statsmodels uses for HC1: $(J'J)^{-1}\,J'\,\text{diag}(e_i^2)\,J\,(J'J)^{-1}$
times $N/(N-2)$, where $e_i$ are the residuals.

This is a regression too, so statsmodels can do it: regress the residuals on $J$, with HC1 errors. The coefficients are zero,
because the search has ended, and the standard errors are the robust ones of NLS.

> **Python note.** `lambda` writes a short function in one line: here, the growth that equation (6) predicts.
> `optimize.curve_fit(f, x, y, p0=...)` returns the best parameters and a covariance matrix, starting from the guess `p0`.

The loop visits the six periods of E.6. The attribute `.data` holds the numbers of `speeds` as a table of pandas. Estimates, standard errors and intervals are in percent a year.

```python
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

**Do the two routes agree?** Equation (7) is an exact one-to-one transformation of λ. So NLS must find the same
β as the OLS route, up to the tolerance of the numerical search.

```python
ols = speeds.data
pd.DataFrame({"OLS route": ols.speed, "NLS": nls.speed, "difference": nls.speed - ols.speed})
```

The point estimates agree to at least six decimal places, as they must. The standard errors and the intervals differ a
little: NLS measures the uncertainty of β directly, while the OLS route measures it for λ.

The function [`pm.estimates`](https://quarcs-lab.github.io/pymacro102/reference/estimates.html) draws estimates with their intervals beside each other. For each
estimate, we give it three numbers: the speed, and the lower and the upper end of its interval. Here we compare the two routes for
each period.

```python
routes = {"OLS route": {i: (r.speed, r.lower_end, r.upper_end) for i, r in ols.iterrows()},
          "NLS": {i: (r.speed, r.low, r.high) for i, r in nls.iterrows()}}
pm.estimates(routes, "β (percent a year)").plot()
```

**Sources.** Data: [Penn World Table 10.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and
Timmer 2015), real GDP per person (`rgdpe`/`pop`).
Prepared file: [`data/appE/pwt100_convergence.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appE/pwt100_convergence.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appE/README.md)).

**What to notice.**

- Only the 2000–2019 interval lies entirely above zero. Even its upper end, about 0.7 percent a year, is far below
  the 2 percent benchmark.
- 1960–2000 lies entirely below zero: significant divergence.
- The two routes give the same points, and their intervals are almost equal.

**Your turn.** NLS starts its search from a guess, `p0=[0.0, 0.0]`. Copy the cell with the loop, and
start from `p0=[0.1, 0.05]` instead. Do you get the same β?

**Hint.**

For a well-behaved problem such as this one, the search ends at the same minimum from any reasonable start.
Compare the results to five decimals.

## E.8 Rolling windows: when did convergence start?

The breakpoint of E.5 was chosen by us. A **rolling window** lets the data speak: keep the end year at 2019, move
the start year forward one year at a time from 1960 to 2010, and re-estimate each time. The shortest window is
9 years. For each window we keep the slope λ, and the speed β with its 95% confidence interval. The table shows every fifth
first year.

```python
speeds.table("first years", every=5)
```

```python
speeds.plot("first years")
```

**Sources.** Data: [Penn World Table 10.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and
Timmer 2015), real GDP per person (`rgdpe`/`pop`).
Prepared file: [`data/appE/pwt100_convergence.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appE/pwt100_convergence.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appE/README.md)).

**What to notice.**

- In the table, the slope λ is the mirror image of the speed β: when one is above zero, the other is below.
- For start years before 2000, the band contains zero: no significant convergence. The whole band lies above zero
  for the speed only for start years from 2000 to 2008. The year 2003 is an exception, because its band just
  includes zero.
- The speed peaks for windows that start in 2008, at about 0.5 percent a year (half-life about 130 years), and
  falls for later starts, whose windows are short and noisy.
- NLS would draw the same line, because the two routes give the same speed (E.7). Only its band would differ slightly.

**Your turn.** Set the end year to 2008, before the global financial crisis. Does convergence still
show up for start years around 2000?

**Hint.**

Draw `pm.facts.speed_of_convergence(end=2008).plot("first years")`. Then look at the intervals of the first years from 1995 to
1999 in `.table("first years")`.

## E.9 σ-convergence: are incomes becoming more equal?

β-convergence asks whether poor countries grow faster. **σ-convergence** asks a different question: is the
**spread** of incomes across countries shrinking? We measure the spread with the sample variance of log GDP per
person across the $N$ countries in year $t$:

$$\sigma_t^2=\frac{1}{N-1}\sum_{i=1}^{N}\left(\ln y_{i,t}-\overline{\ln y_t}\right)^2. \tag{8}$$

Logs make the measure independent of units and of the overall level of income: if every country became twice as
rich, the variance would not change.

**How precise is it?** If log incomes are roughly normal, $(N-1)\sigma_t^2$ divided by the true variance follows a
$\chi^2$ distribution with $N-1$ degrees of freedom. This gives a 95% confidence interval:

$$\left[\frac{(N-1)\,\sigma_t^2}{\chi^2_{0.975,\,N-1}},\ \frac{(N-1)\,\sigma_t^2}{\chi^2_{0.025,\,N-1}}\right]. \tag{9}$$

The function [`pm.facts.income_dispersion`](https://quarcs-lab.github.io/pymacro102/facts/income_dispersion.html) computes equations (8) and (9) for every year, or for a list of years.

```python
two_years = pm.facts.income_dispersion(year=[1960, 2019])
two_years.data[["variance", "lower_end", "upper_end", "standard_deviation"]].round(3)
```

The variance rose from 0.92 in 1960 to 1.76 in 2019, an increase of 91 percent. The standard deviation rose from
0.96 to 1.33 log points. The two confidence intervals do not overlap: incomes in 2019 were clearly more unequal
across these countries than in 1960.

```python
two_years.plot()
```

**Sources.** Data: [Penn World Table 10.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and
Timmer 2015), real GDP per person (`rgdpe`/`pop`).
Prepared file: [`data/appE/pwt100_convergence.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appE/pwt100_convergence.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appE/README.md)).

**What to notice.**

- Compared with 1960, the variance is higher in every later year: there was σ-divergence over the whole period.
- Comparing 2006 with 2019 (write `year=[2006, 2019]` in the function) shows a small fall in the variance, from 1.93
  to 1.76. The two confidence intervals overlap widely, but this does not settle the question. The next test does better.

**Is the recent fall real?** Both years hold the same 84 countries, so their incomes are not two independent samples.
Two overlapping intervals are then a weak test. A **paired test** compares each country with itself. Pitman and Morgan
found a simple way to do it. Take the sum and the difference of the two log incomes of each country. The covariance of
the sum and the difference is equal to the difference of the two variances:

$$\operatorname{Cov}\left(x_i+z_i,\ z_i-x_i\right)=\operatorname{Var}(z_i)-\operatorname{Var}(x_i),$$

where $x_i$ is the log income of country $i$ in the first year, and $z_i$ is its log income in the last year. So the
variances are equal when the sum and the difference have no correlation, and we can test this correlation.

```python
for first_year in [2000, 2006]:
    x, z = np.log(wide[first_year]), np.log(wide[2019])
    test = stats.pearsonr(x + z, z - x)
    print(f"{first_year} to 2019: variance from {x.var():.2f} to {z.var():.2f}, p-value {test.pvalue:.3f}")
```

From 2006 to 2019, the p-value is 0.035, so the fall looks statistically clear at the 5 percent level. But we must read
this number with care. We chose 2006 after we looked at the data, because it is the year with the highest variance. A fall
from the highest point looks clearer than it is, even when nothing changes. From 2000, a year that we did not choose for
its variance, the p-value is 0.210, and the fall is not clear. The evidence for a recent narrowing is therefore weak.

**Your turn.** The variance is one measure of spread. Compute another one: the ratio of GDP per person of the
90th to the 10th percentile country in 1960 and in 2019. Does it tell the same story?

**Hint.**

`wide[1960].quantile(0.9) / wide[1960].quantile(0.1)`, and the same for 2019. To draw it for every year, write
`pm.facts.income_dispersion(measure="ratio").plot()`.

## E.10 Why β-convergence is not enough

Since 2000, poor countries have grown faster, so why has the variance fallen so little? Because
**β-convergence is necessary for σ-convergence, but not sufficient.** Write equation (6) as a statement about
levels: $\ln y_{i,T}=\ln y_{i,0}+T g_i=Ta+(1+\lambda T)\ln y_{i,0}+T\varepsilon_i$. OLS residuals are
uncorrelated with the regressor, so the variance across countries splits into two parts:

$$\sigma_T^2=(1+\lambda T)^2\,\sigma_0^2+T^2\,\text{Var}(\varepsilon). \tag{10}$$

The first term shrinks the spread when λ < 0: catch-up pulls countries together. The second term spreads them
apart: new country-specific shocks (wars, crises, booms, good or bad policies) keep pushing countries away from
the line. The variance falls only if catch-up is strong enough to beat the new shocks.

**Check equation (10) with the data, for 2000–2019.**

```python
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

Catch-up alone would have lowered the variance from 1.89 to about 1.65. New shocks added about 0.11, so the
variance ended at 1.76. The identity holds exactly. The graph `pm.convergence().plot("dispersion")` makes the same split for
every first year from 1960 to 2009.

**Decade by decade.** The table shows the speed of convergence for each decade, with its interval, next to the variance at the
start of the decade. The last decade is nine years long, because the data end in 2019.

```python
each = [pm.facts.speed_of_convergence(start=start, end=min(start + 10, 2019)).data for start in range(1960, 2020, 10)]
decades = pd.concat(each)
decades["variance at start"] = decades.first_year.map(pm.facts.income_dispersion().data.variance)
decades[["slope", "speed", "lower_end", "upper_end", "variance at start"]].round(4)
```

The graph draws the speed of each decade with its interval.

```python
pm.estimates({i: (r.speed, r.lower_end, r.upper_end) for i, r in decades.iterrows()}, "β (percent a year)").plot()
```

**Sources.** Data: [Penn World Table 10.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and
Timmer 2015), real GDP per person (`rgdpe`/`pop`).
Prepared file: [`data/appE/pwt100_convergence.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appE/pwt100_convergence.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appE/README.md)).

**What to notice.**

- Every decade from 1960 to 2000 had a positive, significant slope, so the speed and its whole interval are below zero:
  divergence, and a rising variance.
- The slopes of the 2000s and 2010s are negative, so the speeds are positive, and the variance stopped rising. The intervals of
  these two decades include zero, which shows that a single decade of data is a weak test.

**Your turn.** The Solow model predicts *conditional* convergence. Add a control for the steady state: the
average population growth rate of each country, $\bar{n}_i$, which lowers $\hat{y}^*$ in the model. Following
Mankiw, Romer and Weil (1992), regress growth from 1960 to 2019 on $\ln y_{i,1960}$ and $\ln(\bar{n}_i+0.05)$. Is
the slope on initial income now negative?

**Hint.**

The table `pm.data("countries")` has the population. Build `people = pm.data("countries").pivot(index="country",
columns="year", values="population").loc[wide.index]` and `n = np.log(people[2019] / people[1960]) / 59`. Put `np.log(wide[1960])`
and `np.log(n + 0.05)` into one table with `pd.DataFrame({"log_y0": ..., "log_ngd": ...})`, and pass it to `sm.add_constant`.

## E.11 σ over time

The two-year comparison hides the path in between. This chart plots the variance in every year with its 95%
confidence band.

```python
pm.facts.income_dispersion().plot()
```

**Sources.** Data: [Penn World Table 10.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and
Timmer 2015), real GDP per person (`rgdpe`/`pop`).
Prepared file: [`data/appE/pwt100_convergence.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appE/pwt100_convergence.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appE/README.md)).

**What to notice.**

- The variance roughly doubled between 1960 and the mid-2000s, rising in most years.
- It peaked at 1.93 in 2006 and was about 8 percent lower by 2019. This matches the β-convergence found since
  2000.
- Even after the decline, the 2019 variance is far above its 1960 level. At a speed of 0.4 percent a year, it
  would take generations to undo the divergence of 1960–2000.

**Your turn.** Plot the standard deviation instead of the variance. In which year was it highest?

**Hint.**

`pm.facts.income_dispersion(measure="standard deviation").plot()`. The sentence above the graph names the year.

## E.12 Convergence heatmaps: every start and end year

Rolling windows fix the end year. A **heatmap** goes all the way: it estimates the speed for **every** pair of
start and end years between 1960 and 2019, $60\times59/2=1{,}770$ regressions. Each square is one period, colored
blue for convergence and red for divergence.

```python
speeds.plot("all periods")
```

**Sources.** Data: [Penn World Table 10.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and
Timmer 2015), real GDP per person (`rgdpe`/`pop`).
Prepared file: [`data/appE/pwt100_convergence.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appE/pwt100_convergence.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appE/README.md)).

Colors are capped at ±1 percent a year, so that the many small values stay visible; hover over a square for its
exact value.

**What to notice.**

- Most of the triangle is red: only about one period in six (16 percent) shows convergence. Periods that start before the
  1990s are divergent almost everywhere.
- The blue region is the top-right corner: periods that start around or after 2000. This is the convergence era
  of E.5 and E.8, seen from every angle.
- Squares near the diagonal are periods of one or a few years. Their colors jump around, because short-run shocks
  dominate short periods.
- NLS would give the same picture, and a heatmap of λ would be its mirror image.

**Your turn.** Which period of at least 10 years shows the fastest convergence, and which the fastest divergence?

**Hint.**

Visit every period with two loops. The outer loop runs over the first years, and the inner loop over the last years after it.

```python
found = {}
for start in range(1960, 2010):
    for end in range(start + 10, 2020):
        slope = np.polyfit(np.log(wide[start]), np.log(wide[end] / wide[start]) / (end - start), 1)[0]
        found[start, end] = -100 * np.log(1 + slope * (end - start)) / (end - start)
found = pd.Series(found)
print("fastest convergence:", *found.idxmax(), round(found.max(), 2))
print("fastest divergence: ", *found.idxmin(), round(found.min(), 2))
```

## E.13 Discussion and summary

**What we found.**

- **No absolute convergence over 1960–2019.** The slope of growth on initial income is about zero. Poor
  countries as a group did not catch up.
- **Two eras.** From 1960 to 2000 incomes diverged: richer countries grew faster. From 2000 on, poorer countries
  grew faster, a shift that rolling windows and heatmaps confirm from every angle.
- **Slow convergence.** Even in the recent era, the speed is about 0.4 percent a year, a half-life of almost two
  centuries. That is far below the 2 percent of conditional-convergence studies, and the more than 5 percent of
  the Solow model with α = 1/3.
- **OLS and NLS agree.** The two routes to β give the same estimate, because equation (7) is an exact
  transformation.
- **σ-divergence, then a pause.** The variance of log income nearly doubled up to 2006 and has fallen only about
  8 percent since. β-convergence is necessary for σ-convergence, but new shocks can offset it, as equation (10)
  shows.

**What this means for the Solow model.** The model does not predict that all countries converge. It predicts
that each country converges to **its own** steady state, set by its investment rate, population growth and
technology ([Chapter 5](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html)
and [Chapter 6](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html)). Absolute
convergence is a test of the extra assumption that steady states are the same everywhere. The data reject that
assumption for 1960–2000.

**Limitations and next steps.**

- **Conditional convergence.** Adding controls for the steady state (investment, schooling, population growth,
  institutions) usually turns the slope negative; the Your-turn task in E.10 is a first step.
- **Sample selection.** The balanced panel drops 40 countries whose data start after 1960, many of them poor.
  Results for an unbalanced or larger sample can differ.
- **Convergence clubs.** Groups of countries may converge to different steady states: rich countries to one,
  poor countries to another. Club-convergence methods look for these groups in the data.
- **Galton's fallacy.** A negative slope can arise from regression toward the mean, even when the distribution
  is not narrowing. This is why σ-convergence must be checked separately (Quah 1993).

### Common errors and how to fix them

| Problem | Why it happens | Fix |
|---|---|---|
| The slope is positive, but you expected convergence | A positive λ means **divergence** in equation (6) | Convergence means λ < 0 and β > 0 |
| Equation (7) gives `nan` | $1+\lambda T\le 0$: the slope is too negative for its period length | Check the period length; this happens only with extreme slopes |
| The half-life is empty | There is no half-life under divergence (β ≤ 0) | Report the speed and say "divergence" |
| The β confidence interval is upside down | The bounds of λ map to the opposite bounds of β | Take the lower end of β from the upper end of λ |
| Different p-values from another program | Robust standard errors come in several versions (HC0 to HC3) | Use `cov_type="HC1"` and `use_t=True`, the common default |
| `curve_fit` warns or fails | A poor starting guess or a flat sum of squares | Start from `p0=[0.0, 0.0]` or from the OLS-route β |
| Growth computed in percent and in decimals mixed | λ and β depend on the units of growth | Keep growth in decimals (0.02 = 2 percent) |
| `KeyError: 2020` | The data end in 2019 | Use years from 1960 to 2019 |

### Where to learn more

- **The Stata original:** Carlos Mendez, [Beta and Sigma Convergence Across Countries: A Stata
  Tutorial](https://carlos-mendez.org/tutorials/stata_convergence/), which this appendix follows with Python
  code.
- **The classic paper on convergence speeds:** Barro, R. J., and X. Sala-i-Martin (1992),
  "[Convergence](https://doi.org/10.1086/261816)," *Journal of Political Economy* 100(2), 223–251. Their book
  *Economic Growth* (MIT Press, 2nd ed. 2004) derives the speed of convergence in detail.
- **Conditional convergence and the augmented Solow model:** Mankiw, N. G., D. Romer and D. N. Weil (1992),
  "[A Contribution to the Empirics of Economic Growth](https://doi.org/10.2307/2118477)," *Quarterly Journal of
  Economics* 107(2), 407–437.
- **Why β is not enough:** Quah, D. (1993), "[Galton's Fallacy and Tests of the Convergence
  Hypothesis](https://doi.org/10.2307/3440905)," *Scandinavian Journal of Economics* 95(4), 427–443.
- **The data:** Feenstra, R. C., R. Inklaar and M. P. Timmer (2015), "[The Next Generation of the Penn World
  Table](https://doi.org/10.1257/aer.20130954)," *American Economic Review* 105(10), 3150–3182.
- **The tools:** the [statsmodels regression guide](https://www.statsmodels.org/stable/regression.html) and
  SciPy's [`curve_fit`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.curve_fit.html).

## Concluding remarks

- The Solow model predicts that an economy closes a share $\beta=(1-\alpha)(\bar{n}+\bar{g}+\bar{d})$ of its log
  gap to the steady state each year, equation (2), with a half-life of $\ln 2/\beta$, equation (4). With
  α = 1/3 this is fast: a half-life of about 13 years.
- The Barro–Sala-i-Martin equation (5) turns the prediction into a regression of growth on log initial income,
  and equation (7) converts the slope into a speed. NLS estimates the speed directly and gives the same answer.
- In 84 countries, there was no absolute convergence over 1960–2019: divergence until 2000, and slow convergence,
  about 0.4 percent a year, since then.
- The variance of log income, equation (8), nearly doubled until 2006 and has barely fallen since.
  Equation (10) explains why β-convergence does not guarantee σ-convergence.
- Countries do not share one steady state. Growth policy is about raising a country's own steady state (its
  investment, education, technology and institutions), which is the subject of Chapters 4 to 6.
