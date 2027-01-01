<!-- F. Augmented Solow Growth Model — from "Intermediate Macroeconomics: An Interactive Python Approach" by Carlos Mendez, https://quarcs-lab.github.io/macro102-site/ (CC BY-NC 4.0). Web page: https://quarcs-lab.github.io/macro102-site/notebooks/appF-augmented-solow-growth-model.html -->

# F. Augmented Solow Growth Model

## Learning goals

Can a model as simple as Solow's explain why some countries are rich and others poor? In a famous paper,
Mankiw, Romer and Weil (1992), "MRW" from now on, answered: almost, once the model counts **human capital**,
the skills that workers build up through schooling, as well as machines. This appendix rebuilds their
argument step by step, runs their regressions on their own data, and then asks whether the answer still holds
with today's data. By the end of it you will be able to:

- **derive** the steady-state income equation of the textbook Solow model and turn it into a regression of
  income on the investment rate and population growth;
- **derive** the steady state of the **augmented** Solow model, with physical and human capital, in its two
  forms: with the investment rate in human capital, and with its level;
- estimate both models with **OLS** in **statsmodels**, test the restrictions that the theory puts on the
  coefficients, and recover the capital shares that the estimates imply;
- explain **conditional convergence**, derive the speed of convergence of the augmented model, and estimate it
  from growth regressions;
- use interactive simulations to see why human capital makes saving matter more and slows convergence;
- rebuild MRW's variables from the Penn World Table 11.0 and the World Bank, and check whether their results
  survive with new data, new countries and a new period.

## A map of the appendix

| Section | What you do | Builds on |
|---|---|---|
| F.1 | The question: can saving and population growth explain income? | Chapters 4 and 5 |
| F.2 | Set up the library of the book | Appendix A |
| F.3 | Meet MRW's data | Chapter 3 |
| F.4 | Derive the textbook Solow model's income equation | Chapter 5, Appendix C.5 |
| F.5 | Test the textbook model | — |
| F.6 | Add human capital: derive the augmented model | Chapter 5 |
| F.7 | Simulation: the steady state with human capital | — |
| F.8 | Test the augmented model | — |
| F.9 | Simulation: the transition after a rise in investment | Chapter 5 |
| F.10 | Convergence: the theory and its speed | Appendix E |
| F.11 | Convergence in MRW's data | Appendix E |
| F.12 | Simulation: catch-up between two countries | — |
| F.13 | Do MRW's results hold today? | Appendix D |
| F.14 | Go further | — |

The regressions of Sections F.5, F.8 and F.11 replicate Tables I to VI of MRW. Section F.13 repeats them with
the [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) and the World Bank's World Development
Indicators.

## F.1 Why augment the Solow model?

The Solow model of [Chapter 5](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html)
says that a country's income in the long run depends on a few numbers: how much it invests, how fast its
population grows, how fast capital wears out, and its technology. Countries differ a lot in the first two. So a
natural test of the model is to ask: **do countries that invest more and whose populations grow more slowly
have higher incomes, and by as much as the model says?**

MRW ran this test on 98 countries in 1985. They found three things, which this appendix reproduces:

1. **The signs are right, the sizes are not.** Countries that invest more are richer, and countries with fast
   population growth are poorer. But the effects in the data are about three to four times as large as the
   textbook model predicts with a capital share of one third.
2. **Human capital fixes the sizes.** When workers' skills are counted as a second kind of capital, the model
   predicts larger effects, and it explains about 80 percent of the differences in income across countries.
3. **Convergence is conditional.** Poor countries do not grow faster than rich ones in general. But they do once
   we hold constant the things that set each country's steady state, and at about the speed the augmented model
   predicts: some 2 percent of the gap closes each year.

The appendix fits between two others. [Appendix D](https://quarcs-lab.github.io/macro102-site/notebooks/appD-growth-and-development-accounting.html)
splits income gaps into capital, schooling and productivity without a theory of where capital comes from;
here the Solow model supplies that theory. [Appendix E](https://quarcs-lab.github.io/macro102-site/notebooks/appE-growth-and-convergence-across-countries.html)
studies convergence in depth; Section F.10 adds human capital to its speed of convergence.

## F.2 Setup

The models and the figures of this appendix are ready to use in [pymacro102](https://quarcs-lab.github.io/pymacro102/), the Python library of this
book. This appendix only calls its functions, and it says in a sentence or two what each one does. The first time that a
function appears, its name is a link to its own page in the documentation.

One library is new compared with the chapters: **statsmodels**, which runs regressions and reports standard errors
and tests, as a statistics package does. The regressions are the lesson of this appendix, so you see every one of them
as a line of code. Run this cell once, before anything else.

```python
%pip install -q "git+https://github.com/quarcs-lab/pymacro102@da913d0ebaf4a6d0906b6f71d6a6af66a7dc2011"

import numpy as np                              # numbers and logs
import pandas as pd                             # data tables
import statsmodels.formula.api as smf           # regressions written as formulas
import pymacro102 as pm                         # the models and the figures of this book

# The data files of this appendix
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/appF/"
```

## F.3 The data of Mankiw, Romer and Weil

MRW built their data from an early version of the Penn World Table and from UNESCO's school enrollment data.
The book keeps a copy with readable column names, and one row per country:

| Column | What it measures | Unit |
|---|---|---|
| `gdp_60`, `gdp_85` | real GDP per working-age person (ages 15 to 64), 1960 and 1985 | 1985 international dollars |
| `inv_gdp` | real investment as a share of real GDP, average 1960–1985: $s_K$ | percent |
| `pop_growth` | growth of the working-age population, average 1960–1985: $n$ | percent a year |
| `school` | share of the working-age population in secondary school, average 1960–1985: SCHOOL | percent |
| `gdp_growth` | growth of real GDP, average 1960–1985 | percent a year |
| `non_oil`, `intermediate`, `oecd` | 1 if the country is in MRW's sample | 0 or 1 |

```python
mrw = pd.read_csv(DATA_URL + "mrw1992.csv")
print(len(mrw), "countries")
mrw.head()
```

MRW study three samples. The **non-oil** sample (98 countries) leaves out the countries where oil production
is the main industry: most of their GDP is the extraction of a resource that is already there, which a model of
capital accumulation cannot explain. The **intermediate** sample (75) also leaves out countries with fewer than
one million people in 1960 and countries whose data the Penn World Table rated as poor. The **OECD** sample (22)
keeps the rich members of the OECD with more than one million people, whose data are the most reliable.

```python
mrw[["non_oil", "intermediate", "oecd"]].sum()
```

### The variables of the model

The model is about logs of these variables (Section F.4 shows why). Investment and schooling are in percent, so
we divide by 100 first. MRW assume that technology grows at $\bar{g}=0.02$ and capital depreciates at
$\bar{d}=0.03$ a year in every country, so $\bar{g}+\bar{d}=0.05$ is added to population growth. The last two lines of
logs compare the two investment rates with $\bar{n}+\bar{g}+\bar{d}$. Sections F.5 and F.8 use them.

```python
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

> **Python note.** `samples` is a dictionary: it gives each of the three tables a name. `samples["OECD"]` is the table
> of the 22 OECD countries, and `for name, d in samples.items()` goes through the three samples, one after the other.

**What to notice.** Even within the non-oil sample the differences are enormous. Investment rates run from
about 4 to 37 percent of GDP, and income per worker in 1985 from about 400 dollars to almost 20,000. The
question of this appendix is how much of the second spread the first can explain.

### Fig. 1: Investment and income across countries

**Goal.** See the main correlation of the appendix: countries that invest a larger share of GDP are richer.

Both axes are on a ratio scale, so the slope of the fitted line is an **elasticity**: the percent difference in
income that goes with a 1 percent difference in the investment rate. Section F.4 shows that the Solow model
predicts this slope.

The function [`pm.facts.investment_and_income`](https://quarcs-lab.github.io/pymacro102/facts/investment_and_income.html) has the data of MRW for the non-oil
sample, and the command [`plot`](https://quarcs-lab.github.io/pymacro102/reference/command-plot.html) draws one point for each country, with the fitted line. The
list under the graph marks any country, and we start with Bolivia.

```python
pm.facts.investment_and_income(country="Bolivia").plot()
```

The line of the graph is a regression. The next cell runs it with statsmodels for the three samples.

```python
for name, d in samples.items():
    fit = smf.ols("ln_y85 ~ ln_s", data=d).fit()
    print(f"{name}: elasticity of income to the investment rate {fit.params['ln_s']:.2f}")
```

**Sources.** Data: Mankiw, Romer and Weil (1992), Appendix, from the Penn World Table 4.0 (Summers and Heston
1988). Prepared file: [`data/appF/mrw1992.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appF/mrw1992.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appF/README.md)).
Chart: inspired by Fig. 5.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

> **Python note.** `smf.ols("ln_y85 ~ ln_s", data=d)` writes a regression as a **formula**: the variable on
> the left of `~` is explained by the variables on the right, and a constant is added automatically. `.fit()`
> estimates it by ordinary least squares, and `fit.params` holds the coefficients. Rows with a missing value in any
> of the variables are dropped.

**What to notice.**

- In every sample the elasticity is positive: richer countries invest more.
- In the non-oil sample the slope is about 1.6: a country that invests twice as much is, on average, about
  three times as rich ($2^{1.6}\approx3$).
- Within the OECD the relation is much weaker. Rich countries invest similar shares, and their income
  differences are small.

**Your turn.** The fitted line ignores population growth. Plot income against `pop_growth` for the non-oil
sample. Which way does the cloud slope? The function [`pm.relationship`](https://quarcs-lab.github.io/pymacro102/reference/relationship.html) draws any two
columns of a table against each other, with the line of least squares.

**Hint.**

Use `pm.relationship("pop_growth", "gdp_85", log="y", data=samples["Non-oil"]).plot()`.
Countries whose working-age population grows fast tend to be poorer: the Solow model says why in Section F.4.

## F.4 The textbook Solow model: from the steady state to a regression

This section derives the equation that MRW estimate first. It is the Solow model of Chapter 5, with population
growth and technological progress. Bars mark parameters, and a hat marks a quantity per **effective worker**,
as in Appendix E.

#### Assumptions

1. Output is produced with a Cobb–Douglas function of capital and **effective labour**, $AL$:
   $Y=K^{\alpha}(AL)^{1-\alpha}$, with capital share $0<\alpha<1$.
2. The labour force grows at rate $\bar{n}$ and technology at rate $\bar{g}$: $L(t)=L(0)e^{\bar{n}t}$ and
   $A(t)=A(0)e^{\bar{g}t}$.
3. A constant share $\bar{s}_K$ of output is invested in physical capital, which depreciates at rate $\bar{d}$:
   $\dot{K}=\bar{s}_K Y-\bar{d}K$. A dot over a variable is its change per unit of time.

MRW write $\delta$ for depreciation and $s$ for the investment rate. We keep the notation of the book.

#### Solving the model

**Step 1: per effective worker.** Define $\hat{k}=K/(AL)$ and $\hat{y}=Y/(AL)$. Divide the production function
by $AL$:

$$
\hat{y}=\frac{K^{\alpha}(AL)^{1-\alpha}}{AL}=K^{\alpha}(AL)^{-\alpha}=\left(\frac{K}{AL}\right)^{\alpha}=\hat{k}^{\alpha}.
$$

**Step 2: the law of motion.** The growth rate of a ratio is the growth rate of the numerator minus the growth
rate of the denominator ([Appendix C.5](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.5-growth-rates-and-the-growth-rules)),
so $\dot{\hat{k}}/\hat{k}=\dot{K}/K-\bar{n}-\bar{g}$. With $\dot{K}/K=\bar{s}_K Y/K-\bar{d}$ and
$Y/K=\hat{y}/\hat{k}$, multiplying through by $\hat{k}$ gives

$$
\dot{\hat{k}}=\bar{s}_K\,\hat{k}^{\alpha}-(\bar{n}+\bar{g}+\bar{d})\,\hat{k}. \tag{1}
$$

Investment adds capital per effective worker. Depreciation, new workers and better technology all spread it more
thinly.

**Step 3: the steady state.** At the steady state $\dot{\hat{k}}=0$, so
$\bar{s}_K\hat{k}^{\alpha}=(\bar{n}+\bar{g}+\bar{d})\hat{k}$. Divide by $\hat{k}^{\alpha}$ and raise both sides
to the power $1/(1-\alpha)$:

$$
\hat{k}^*=\left(\frac{\bar{s}_K}{\bar{n}+\bar{g}+\bar{d}}\right)^{\frac{1}{1-\alpha}},\qquad
\hat{y}^*=(\hat{k}^*)^{\alpha}=\left(\frac{\bar{s}_K}{\bar{n}+\bar{g}+\bar{d}}\right)^{\frac{\alpha}{1-\alpha}}. \tag{2}
$$

**Step 4: back to income per worker.** The data measure output per worker, $Y/L=A\hat{y}$. Take logs, use
$\ln A(t)=\ln A(0)+\bar{g}t$, and the log of a power is the exponent times the log:

$$
\ln\frac{Y(t)}{L(t)}=\ln A(0)+\bar{g}t+\frac{\alpha}{1-\alpha}\ln\bar{s}_K-\frac{\alpha}{1-\alpha}\ln(\bar{n}+\bar{g}+\bar{d}). \tag{3}
$$

#### What the model predicts

Equation (3) holds in each country's steady state. Countries differ in $\bar{s}_K$ and $\bar{n}$, which we
observe, and in $A(0)$, which we do not: it reflects technology but also institutions, geography and climate.
MRW write $\ln A(0)=a+\varepsilon$, a common constant plus a country-specific term. In one year, equation (3)
becomes a **regression**:

$$
\ln\frac{Y}{L}=a+c\,\ln\bar{s}_K-c\,\ln(\bar{n}+\bar{g}+\bar{d})+\varepsilon,\qquad c=\frac{\alpha}{1-\alpha}.
$$

The model makes three predictions about it:

| Prediction | Why |
|---|---|
| The coefficient on $\ln\bar{s}_K$ is positive | more investment, more capital per worker |
| The coefficient on $\ln(\bar{n}+\bar{g}+\bar{d})$ is negative, **equal in size** | only the ratio $\bar{s}_K/(\bar{n}+\bar{g}+\bar{d})$ matters in equation (2) |
| Both are about **0.5** in size | with $\alpha=1/3$, the capital share in national accounts, $c=(1/3)/(2/3)=0.5$ |

**Intuition.** An elasticity of 0.5 means that a country that invests twice as much should be about
$2^{0.5}\approx1.41$ times as rich, all else equal. Diminishing returns keep the effect small: more capital
raises output, but by less and less.

The regression is valid only under a strong assumption: the investment rate and population growth must be
**unrelated to $\varepsilon$**. MRW defend it as the standard assumption of the Solow model, in which saving and
population growth are given from outside. Section F.14 returns to it.

#### The model in code

The function [`pm.augmented_solow`](https://quarcs-lab.github.io/pymacro102/reference/augmented_solow.html) opens the augmented model of Section F.6, which has a
second capital share $\beta$. With `beta=0` it is exactly the textbook model. The baseline of every simulation in this
appendix is $\bar{s}_K=0.20$, $\bar{s}_H=0.10$, $\bar{n}=0.01$, $\bar{g}=0.02$, $\bar{d}=0.03$ and
$\alpha=\beta=1/3$, and these are also the values that the function uses when you write nothing in the parentheses. To
take a single number, write its letter in square brackets, such as `["y*"]` for equation (2).

The command [`simulate`](https://quarcs-lab.github.io/pymacro102/reference/command-simulate.html) moves the economy forward one year at a time, with equation (1)
and, in the augmented model, its twin for human capital. It starts from any capital stocks, so we can check that the
economy really ends up at the steady state. Its `.data` is a table with one row for each year.

**Check the algebra with numbers.** Start the textbook economy far below its steady state, run it for 400
years, and compare where it ends with equation (2). Then raise $\bar{s}_K$ by 1 percent and check the
elasticity of $\hat{y}^*$, which equation (3) says is $\alpha/(1-\alpha)=0.5$.

```python
y_star = pm.augmented_solow(beta=0)["y*"]
y = pm.augmented_solow(beta=0, k0=0.5, h0=1).simulate(years=400).data.y
print(f"textbook steady state, equation (2): y* = {y_star:.4f}; simulation after 400 years: {y[400]:.4f}")
y_up = pm.augmented_solow(beta=0, s_K=0.20 * 1.01)["y*"]
print(f"elasticity of y* to s_K: {np.log(y_up / y_star) / np.log(1.01):.3f} (alpha/(1-alpha) = 0.5)")
```

## F.5 Testing the textbook model

**Goal.** Estimate equation (3) on MRW's three samples, test the equal-and-opposite restriction, and find the
capital share $\alpha$ that the estimates imply.

### Unrestricted regressions

We let the data choose the two coefficients freely, in each sample. The function
[`pm.estimates`](https://quarcs-lab.github.io/pymacro102/reference/estimates.html) then puts the fitted regressions
side by side, as in a published table: one column for each regression, with the standard error in parentheses after
each coefficient.

```python
solow = {name: smf.ols("ln_y85 ~ ln_s + ln_ngd", data=d).fit() for name, d in samples.items()}
pm.estimates(solow)
```

> **Python note.** The first line is a loop inside curly brackets. It collects three fitted regressions in a dictionary, so
> `solow["OECD"]` is the regression of the OECD sample. A fitted regression keeps its results as attributes: `.params`
> holds the coefficients, `.bse` their standard errors, and `.rsquared_adj` the adjusted $R^2$.

**What to notice.**

- **The signs are right** in all three samples: investment raises income, and population growth lowers it.
- In the non-oil and intermediate samples, saving and population growth alone explain about 59 percent of the
  variation in log income (the adjusted $R^2$). That is a lot for two variables.
- In the OECD sample the model explains almost nothing, and nothing is significant. Rich countries differ
  little in their saving and population growth.
- These are the numbers of MRW's Table I. MRW print −1.97 for the non-oil coefficient on $\ln(n+g+d)$; the
  data, rounded to one decimal in their appendix, give −1.99 here.

### Testing the restriction

The model says the two coefficients are equal in size and opposite in sign: their sum is zero. An **F-test**
asks whether the data reject that. A small p-value (below 0.05, say) would mean they do.

```python
for name, model in solow.items():
    test = model.f_test("ln_s + ln_ngd = 0")
    print(f"{name}: F = {test.fvalue:.2f}, p-value = {test.pvalue:.2f}")
```

The data do not reject the restriction in any sample. So we impose it: only the ratio
$\bar{s}_K/(\bar{n}+\bar{g}+\bar{d})$ enters, and its log is $\ln\bar{s}_K-\ln(\bar{n}+\bar{g}+\bar{d})$.

### Restricted regressions and the implied capital share

With the restriction, the coefficient $c$ equals $\alpha/(1-\alpha)$. Turning it around gives
$\alpha=c/(1+c)$.

```python
solow_r = {name: smf.ols("ln_y85 ~ ln_s_ngd", data=d).fit() for name, d in samples.items()}
for name, model in solow_r.items():
    c = model.params["ln_s_ngd"]
    print(f"{name}: c = {c:.2f}, implied alpha = {c / (1 + c):.2f}")
pm.estimates(solow_r)
```

**What to notice.** The implied capital share is about 0.6 in the non-oil and intermediate samples, nearly
**twice** the one third that capital earns in national accounts (Chapter 4). This is MRW's puzzle. The
textbook model gets the direction of the effects right, but the estimated effects are about three times the
size it predicts (1.4 instead of 0.5). Saving and population growth matter far more than a capital share of one
third allows.

**Your turn.** What elasticity of income to the investment rate would $\alpha=0.6$ imply? And what would it take
for a country investing 10 percent of GDP to be as rich as one investing 30 percent?

**Hint.**

The elasticity is $\alpha/(1-\alpha)=0.6/0.4=1.5$, so tripling the investment rate multiplies income by
$3^{1.5}\approx5.2$. With $\alpha=1/3$ it would be only $3^{0.5}\approx1.7$.

## F.6 The augmented Solow model: adding human capital

Workers are not all alike. A worker with a secondary education produces more than one without it, and schooling,
like a machine, is built up by giving up consumption today. MRW therefore add a second kind of capital to the
model: **human capital** $H$, the stock of skills of the labour force.

#### Assumptions

1. Output is produced with physical capital, human capital and effective labour:
$$
Y=K^{\alpha}H^{\beta}(AL)^{1-\alpha-\beta},\qquad \alpha>0,\ \beta>0,\ \alpha+\beta<1. \tag{4}
$$
   The condition $\alpha+\beta<1$ means **diminishing returns to all capital together**: doubling both $K$ and
   $H$, with the same effective labour, less than doubles output.
2. A share $\bar{s}_K$ of output is invested in physical capital and a share $\bar{s}_H$ in human capital.
3. Both kinds of capital depreciate at the same rate $\bar{d}$; $L$ and $A$ grow at $\bar{n}$ and $\bar{g}$, as
   before.

With $\beta=0$ this is the textbook model.

#### Solving the model

**Step 1: per effective worker.** Divide equation (4) by $AL$. The exponents of the denominator add up:
$AL=(AL)^{\alpha}(AL)^{\beta}(AL)^{1-\alpha-\beta}$, so

$$
\hat{y}=\frac{K^{\alpha}H^{\beta}(AL)^{1-\alpha-\beta}}{(AL)^{\alpha}(AL)^{\beta}(AL)^{1-\alpha-\beta}}
=\left(\frac{K}{AL}\right)^{\alpha}\left(\frac{H}{AL}\right)^{\beta}=\hat{k}^{\alpha}\hat{h}^{\beta}.
$$

**Step 2: two laws of motion.** The same steps that gave equation (1) give one equation for each kind of capital:

$$
\dot{\hat{k}}=\bar{s}_K\,\hat{y}-(\bar{n}+\bar{g}+\bar{d})\,\hat{k},\qquad
\dot{\hat{h}}=\bar{s}_H\,\hat{y}-(\bar{n}+\bar{g}+\bar{d})\,\hat{h}. \tag{5}
$$

**Step 3: the ratio of the two capitals.** At the steady state both changes are zero:
$\bar{s}_K\hat{y}=(\bar{n}+\bar{g}+\bar{d})\hat{k}$ and $\bar{s}_H\hat{y}=(\bar{n}+\bar{g}+\bar{d})\hat{h}$.
Divide the second by the first: $\hat{h}/\hat{k}=\bar{s}_H/\bar{s}_K$. Each capital is in proportion to the
share of output invested in it.

**Step 4: solve for $\hat{k}^*$.** Put $\hat{h}=(\bar{s}_H/\bar{s}_K)\hat{k}$ into the first condition,
$\bar{s}_K\hat{k}^{\alpha}\hat{h}^{\beta}=(\bar{n}+\bar{g}+\bar{d})\hat{k}$:

$$
\bar{s}_K\,\hat{k}^{\alpha}\left(\frac{\bar{s}_H}{\bar{s}_K}\right)^{\beta}\hat{k}^{\beta}=(\bar{n}+\bar{g}+\bar{d})\,\hat{k}
\quad\Longrightarrow\quad
\hat{k}^{1-\alpha-\beta}=\frac{\bar{s}_K^{1-\beta}\,\bar{s}_H^{\beta}}{\bar{n}+\bar{g}+\bar{d}}.
$$

Raising to the power $1/(1-\alpha-\beta)$, and doing the same for $\hat{h}$, gives the steady state:

$$
\hat{k}^*=\left(\frac{\bar{s}_K^{1-\beta}\,\bar{s}_H^{\beta}}{\bar{n}+\bar{g}+\bar{d}}\right)^{\frac{1}{1-\alpha-\beta}},\qquad
\hat{h}^*=\left(\frac{\bar{s}_K^{\alpha}\,\bar{s}_H^{1-\alpha}}{\bar{n}+\bar{g}+\bar{d}}\right)^{\frac{1}{1-\alpha-\beta}}. \tag{6}
$$

**Step 5: steady-state income.** Put both into $\hat{y}^*=(\hat{k}^*)^{\alpha}(\hat{h}^*)^{\beta}$ and collect the
exponent of each term. For $\bar{s}_K$ it is $[\alpha(1-\beta)+\beta\alpha]/(1-\alpha-\beta)=\alpha/(1-\alpha-\beta)$;
for $\bar{s}_H$ it is $[\alpha\beta+\beta(1-\alpha)]/(1-\alpha-\beta)=\beta/(1-\alpha-\beta)$; for
$\bar{n}+\bar{g}+\bar{d}$ it is $-(\alpha+\beta)/(1-\alpha-\beta)$. Back in income per worker, in logs:

$$
\ln\frac{Y}{L}=\ln A(0)+\bar{g}t+\frac{\alpha}{1-\alpha-\beta}\ln\bar{s}_K+\frac{\beta}{1-\alpha-\beta}\ln\bar{s}_H
-\frac{\alpha+\beta}{1-\alpha-\beta}\ln(\bar{n}+\bar{g}+\bar{d}). \tag{7}
$$

**Step 6: the form with the level of human capital.** We may observe the **stock** of human capital rather than
the investment in it. Solve the condition for $\hat{k}$ alone, for a given $\hat{h}$:
$\hat{k}^*=\left(\bar{s}_K\hat{h}^{\beta}/(\bar{n}+\bar{g}+\bar{d})\right)^{1/(1-\alpha)}$. Then
$\hat{y}=\hat{k}^{\alpha}\hat{h}^{\beta}$ has the exponent $\alpha\beta/(1-\alpha)+\beta=\beta/(1-\alpha)$ on
$\hat{h}$, and

$$
\ln\frac{Y}{L}=\ln A(0)+\bar{g}t+\frac{\alpha}{1-\alpha}\ln\bar{s}_K-\frac{\alpha}{1-\alpha}\ln(\bar{n}+\bar{g}+\bar{d})
+\frac{\beta}{1-\alpha}\ln\hat{h}^*. \tag{8}
$$

#### What the model predicts

Compare equations (3) and (7) with $\alpha=\beta=1/3$:

| Elasticity of steady-state income to | Textbook, equation (3) | Augmented, equation (7) |
|---|---|---|
| the investment rate $\bar{s}_K$ | $\alpha/(1-\alpha)=0.5$ | $\alpha/(1-\alpha-\beta)=1$ |
| the investment rate in skills $\bar{s}_H$ | — | $\beta/(1-\alpha-\beta)=1$ |
| $\bar{n}+\bar{g}+\bar{d}$ | $-0.5$ | $-(\alpha+\beta)/(1-\alpha-\beta)=-2$ |

1. **Saving matters more.** With the same $\alpha$, the effect of $\bar{s}_K$ doubles. A country that invests
   more in machines is richer, so it also invests more in schooling (a fixed *share* of a larger income), which
   makes it richer still.
2. **Population growth matters much more.** Fast population growth now dilutes both kinds of capital.
3. **The three coefficients of equation (7) add up to zero.** This is the restriction we test in Section F.8.
4. **Omitting human capital biases the textbook regression.** If $\bar{s}_H$ is correlated with $\bar{s}_K$ and
   $\bar{n}$, the textbook regression credits their coefficients with part of the effect of schooling. This is one
   reason why its implied $\alpha$ is too large.

#### The model in code

Python can read the augmented model almost as we write it on paper. The function
[`pm.learn.augmented_solow`](https://quarcs-lab.github.io/pymacro102/reference/learn-augmented_solow.html) takes the model as text: first the numbers of the
baseline, and then equation (4) per effective worker and the two equations (5). A space means "times", `^` means "to the
power of", and `Δ` means "change". The command [`check`](https://quarcs-lab.github.io/pymacro102/reference/command-check.html) then compares your equations with
the model of the book.

```python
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

The command [`steps`](https://quarcs-lab.github.io/pymacro102/reference/command-steps.html) puts the numbers into your equations, one line for each. Both capitals
start far below their steady states, so both grow.

```python
islandia.steps()
```

We check equation (6) by simulation, the ratio
$\hat{h}^*/\hat{k}^*=\bar{s}_H/\bar{s}_K$ of Step 3, and the elasticity of 1 in the table.

```python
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

**Goal.** See why adding human capital makes the investment rate matter more for income.

The graph compares two economies with the same capital share $\alpha$ and the same baseline investment rate of 20
percent. One has no human capital (the textbook model) and one has human capital with share $\beta$. For each, the
graph named `"investment rate"` shows steady-state output per effective worker at other investment rates. The two
curves go through the same point at 20 percent, so you can compare how fast they rise. The sentence above the graph
gives the elasticities of the table in Section F.6.

```python
pm.augmented_solow().plot("investment rate")
```

**Source.** Model: the textbook and augmented Solow models, equations (2) and (6) of this appendix, with
$\bar{s}_H=0.10$, $\bar{n}=0.01$, $\bar{g}=0.02$ and $\bar{d}=0.03$. Adapted from the Solow model of Chapter 5
in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- With $\alpha=\beta=1/3$ the elasticity of the augmented model is twice as large: doubling the investment rate from 20
  to 40 percent doubles steady-state income, against 41 percent more in the textbook model. Move the slider of $s_K$ to
  0.4 to see both numbers.
- At $\beta=0$ the two curves coincide. Each step up in $\beta$ raises the elasticity of the augmented model, because
  $1-\alpha-\beta$, the strength of diminishing returns, gets smaller.
- The values of $\bar{s}_H$, $\bar{n}$, $\bar{g}$ and $\bar{d}$ move the *level* of income but not the elasticities.
  Move their sliders: the curves go up or down, and the first sentence above the graph stays the same.

**Your turn.** MRW's textbook regression implied an elasticity of about 1.4. With $\alpha=1/3$, which human
capital share $\beta$ gives that elasticity in the augmented model?

**Hint.**

Solve $\alpha/(1-\alpha-\beta)=1.4$ with $\alpha=1/3$: $1-\alpha-\beta=0.333/1.4\approx0.24$, so
$\beta\approx0.43$, just above the range of the slider. Close values, such as $\beta=0.39$, give an elasticity of
about 1.2: move the slider and read the sentence above the graph.

## F.8 Testing the augmented model

**Goal.** Estimate equation (7) on MRW's three samples, test its restriction, and recover $\alpha$ and $\beta$.

We measure the investment rate in human capital $\bar{s}_H$ with MRW's SCHOOL: the share of the working-age
population that is in secondary school. It is a rough measure: it leaves out primary and university education,
learning on the job, and the time and money spent on health. But it is available for almost every country.

### Unrestricted regressions

```python
augmented = {name: smf.ols("ln_y85 ~ ln_s + ln_school + ln_ngd", data=d).fit() for name, d in samples.items()}
pm.estimates({"Textbook": solow, "Augmented": augmented})
```

**What to notice.** These are the numbers of MRW's Table II.

- Schooling enters with a large, positive coefficient in all three samples.
- Adding it **halves** the coefficient on physical investment, from about 1.4 to about 0.7 in the non-oil sample:
  part of what looked like the effect of investment was the effect of schooling, which goes with it.
- The adjusted $R^2$ jumps from 0.59 to 0.78 in the non-oil and intermediate samples. Saving, schooling and
  population growth explain almost **four fifths** of the variation in income across countries.

### Testing the restriction and the implied shares

Equation (7) says that the three coefficients add up to zero. If the data agree, we impose it by writing the two
investment rates relative to $\bar{n}+\bar{g}+\bar{d}$. The two coefficients are then $c_K=\alpha/(1-\alpha-\beta)$
and $c_H=\beta/(1-\alpha-\beta)$. Solving these two equations for the two shares gives
$\alpha=c_K/(1+c_K+c_H)$ and $\beta=c_H/(1+c_K+c_H)$.

```python
augmented_r = {name: smf.ols("ln_y85 ~ ln_s_ngd + ln_school_ngd", data=d).fit() for name, d in samples.items()}
for name, model in augmented_r.items():
    test = augmented[name].f_test("ln_s + ln_school + ln_ngd = 0")
    c_K, c_H = model.params["ln_s_ngd"], model.params["ln_school_ngd"]
    alpha, beta = c_K / (1 + c_K + c_H), c_H / (1 + c_K + c_H)
    print(f"{name}: test p-value = {test.pvalue:.2f}; implied alpha = {alpha:.2f}, beta = {beta:.2f}")
pm.estimates(augmented_r)
```

**What to notice.**

- The restriction is not rejected in any sample.
- In the non-oil and intermediate samples, the implied **α is about 0.3**, close to capital's share in national
  accounts, and **β is about 0.3** as well. This is MRW's main result: once human capital is counted, the model
  fits the data with sensible shares. Raw labour, the work of a person without schooling, earns the remaining
  40 percent or so of income.
- The OECD estimates are less precise: 22 similar countries cannot pin down two shares.

### Fig. 3: How much do the two models explain?

**Goal.** See the gain in fit: compare each country's actual income with the income the model predicts from its
saving, population growth and, in the augmented model, schooling.

The function
[`pm.facts.predicted_and_actual_income`](https://quarcs-lab.github.io/pymacro102/facts/predicted_and_actual_income.html)
runs both regressions on the non-oil sample and turns their predictions into dollars. The horizontal axis shows the
actual income of a country, and the vertical axis the income that the model predicts. On the dashed line the
prediction is exact, and a country above the line is poorer than the model predicts. First the textbook model.

```python
pm.facts.predicted_and_actual_income(model="Solow").plot()
```

Now the augmented model, with schooling.

```python
pm.facts.predicted_and_actual_income(model="augmented Solow").plot()
```

**Sources.** Data: Mankiw, Romer and Weil (1992), Appendix. Prepared file:
[`data/appF/mrw1992.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appF/mrw1992.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appF/README.md)).
Regressions: MRW's Tables I and II, unrestricted. Chart: inspired by Fig. 5.3 in Jones (2024),
[*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- In the graph of the textbook model the points spread widely around the dashed line; in the graph of the augmented
  model they stay closer to it. The gain is largest among the poorest countries, where schooling is lowest.
- Some countries, such as Hong Kong and Zambia, stay far from the line in both graphs. The model leaves out their $A(0)$: technology,
  institutions and history.

**Your turn.** Which country of the non-oil sample is the poorest, compared with the prediction of the augmented model?
Is it poorer or richer than its saving, schooling and population growth would suggest?

**Hint.**

Each figure keeps its numbers in `.data`. The column `percent_of_prediction` compares actual with predicted income:
`pm.facts.predicted_and_actual_income(model="augmented Solow").data.nsmallest(5, "percent_of_prediction")`. A value
below 100 means that the country is poorer than predicted.

## F.9 Simulation: the transition after a rise in investment

### Fig. 4: Moving to a new steady state

**Goal.** Watch an economy move to its new steady state after it starts to invest more, in physical or in human
capital, and compare the textbook and augmented models.

The economy starts on its balanced growth path with the baseline rates. In year 0 one investment rate rises for
good. The graph shows output per effective worker, and a dashed line shows its path without the change. Technology
grows at the same rate with and without the change, so the gap between the two lines is also the gap in income per
worker.

The command [`change`](https://quarcs-lab.github.io/pymacro102/reference/command-change.html) runs the experiment. Here the investment rate in physical capital
rises from 0.20 to 0.25 in the augmented model.

```python
pm.augmented_solow().change(s_K=0.25).plot()
```

The next graph shows the same rise in the textbook model, where $\beta=0$.

```python
pm.augmented_solow(beta=0).change(s_K=0.25).plot()
```

The two economies have different levels of output, so we compare their long-run gains in **log points**: 100 times the
difference in logs, which is close to the percent difference for small gaps.

```python
for beta in [0, 1/3]:
    before = pm.augmented_solow(beta=beta)
    gain = 100 * np.log(before.change(s_K=0.25)["y*"] / before["y*"])
    print(f"beta = {beta:.2f}: s_K up by 0.05 raises income by {gain:.0f} log points in the long run")
```

**Source.** Model: the textbook and augmented Solow models, equations (2), (5) and (6) of this appendix, from the
baseline $\bar{s}_K=0.20$, $\bar{s}_H=0.10$, $\bar{n}=0.01$, $\bar{g}=0.02$, $\bar{d}=0.03$, $\alpha=1/3$.
Adapted from Fig. 5.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- A rise in $\bar{s}_K$ from 0.20 to 0.25 raises long-run income by about 11 log points in the textbook model and
  about 22 in the augmented model: twice as much, as the elasticities of Section F.6 say.
- The augmented economy also takes much **longer** to get there. Human capital keeps rising as income rises,
  which keeps pushing income up after the textbook economy has settled.
- Write `s_H=0.15` in place of `s_K=0.25` to raise the investment rate in **human** capital. The line of the
  textbook model stays flat, because the textbook model has no place for schooling.

**Your turn.** With $\beta=1/3$, which raises long-run income more: a rise of 0.05 in $\bar{s}_K$ (from 0.20) or
the same rise in $\bar{s}_H$ (from 0.10)? Why?

**Hint.**

Both elasticities are 1 with $\alpha=\beta=1/3$, but the same rise of 0.05 is a 25 percent increase in $\bar{s}_K$
and a 50 percent increase in $\bar{s}_H$. Check with `pm.augmented_solow().change(s_H=0.15).plot()`: the long-run gain
is about 41 log points, against 22.

## F.10 Convergence: the theory and its speed

So far we have compared countries in their steady states. But a country that starts below its steady state grows
faster than $\bar{g}$ while it catches up: the **principle of transition dynamics** of Chapter 5. This section
derives how fast the gap closes in the augmented model and turns the result into a regression.

Appendix E derives the speed of convergence of the textbook model and writes it as β. In this appendix β is the
human capital share, as in MRW, so we write the speed as **λ**.

#### Solving the model

**Step 1: logs.** Write $x=\ln\hat{k}$ and $z=\ln\hat{h}$. Dividing each equation (5) by its capital, the growth
rates are

$$
\dot{x}=\bar{s}_K\,e^{(\alpha-1)x+\beta z}-D,\qquad \dot{z}=\bar{s}_H\,e^{\alpha x+(\beta-1)z}-D,
\qquad D\equiv\bar{n}+\bar{g}+\bar{d}.
$$

**Step 2: straight lines near the steady state.** As in Appendix E, replace each right-hand side by its tangent at
the steady state $(x^*,z^*)$. At the steady state each exponential term equals $D$, so the derivatives are simple:

$$
\begin{pmatrix}\dot{x}\\ \dot{z}\end{pmatrix}\approx D
\begin{pmatrix}\alpha-1 & \beta\\ \alpha & \beta-1\end{pmatrix}
\begin{pmatrix}x-x^*\\ z-z^*\end{pmatrix}.
$$

**Step 3: the two speeds.** A two-variable system like this one moves along two directions, each at its own speed,
given by the **eigenvalues** of the matrix. Their sum is the trace, $D(\alpha+\beta-2)$, and their product is the
determinant, $D^2[(1-\alpha)(1-\beta)-\alpha\beta]=D^2(1-\alpha-\beta)$. The two numbers with that sum and product
are $-D$ and $-D(1-\alpha-\beta)$. The first, fast one, closes any gap in the *ratio* of the two capitals. The
second, slow one, governs income once the ratio is right, and it sets the **speed of convergence**:

$$
\lambda=(\bar{n}+\bar{g}+\bar{d})(1-\alpha-\beta). \tag{9}
$$

With $\beta=0$ this is the textbook speed of Appendix E.

**Step 4: the path of income.** Log income per effective worker closes a share λ of its gap each year:

$$
\ln\hat{y}(t)-\ln\hat{y}^*=e^{-\lambda t}\left[\ln\hat{y}(0)-\ln\hat{y}^*\right], \tag{10}
$$

and half of the gap is gone after $\ln 2/\lambda$ years, the **half-life**.

#### What the model predicts

**How fast?** With $\bar{n}+\bar{g}+\bar{d}=0.06$ and $\alpha=1/3$, the textbook model gives
$\lambda=0.06\times2/3=0.04$: half of the gap closes in about 17 years. With $\alpha=\beta=1/3$, the augmented model
gives $\lambda=0.06\times1/3=0.02$ and a half-life of about 35 years. Human capital **halves** the speed, because
diminishing returns to all capital together set in more slowly.

**A regression.** Subtract $\ln\hat{y}(0)$ from both sides of equation (10) at $t=T$, replace $\ln\hat{y}^*$ by the
right-hand side of equation (7), and move from effective workers to workers (the terms in $A(0)$ and $\bar{g}$ go
into the constant $a$):

$$
\ln\frac{y(T)}{y(0)}=a+\left(1-e^{-\lambda T}\right)\left[\frac{\alpha\ln\bar{s}_K+\beta\ln\bar{s}_H-(\alpha+\beta)\ln(\bar{n}+\bar{g}+\bar{d})}{1-\alpha-\beta}-\ln y(0)\right]+\varepsilon. \tag{11}
$$

Growth over $T$ years depends on the **determinants of the steady state** and on **initial income**. The
coefficient on $\ln y(0)$ is $b=-(1-e^{-\lambda T})$, which is negative. Turning it around gives the speed:

$$
\lambda=-\frac{\ln(1+b)}{T}. \tag{12}
$$

**Two kinds of convergence.**

- **Unconditional (absolute) convergence:** poor countries grow faster than rich ones, without any controls. The
  model predicts it only if all countries share the same steady state.
- **Conditional convergence:** poor countries grow faster than rich ones **with the same steady state**, that is,
  holding constant $\bar{s}_K$, $\bar{s}_H$ and $\bar{n}$. This is what the model predicts in general, and what
  equation (11) tests.

#### The model in code

The eigenvalue argument is an approximation **near the steady state**. We check it: start an economy below its
steady-state income, with the two capitals in the steady-state ratio, simulate equation (5), and compare the year
in which half of the log gap has closed with $\ln 2/\lambda$. We try two starts: 80 percent of the steady state,
and a quarter of it.

```python
for beta in [0, 1/3]:
    rest = pm.augmented_solow(beta=beta)
    print(f"beta = {beta:.2f}: λ = {rest['λ']:.3f}; half-life by equation (9): {rest['half_life']:.1f} years")
    for fraction in [0.8, 0.25]:
        scale = fraction ** (1 / (1/3 + beta))      # scaling both capitals by this scales y by fraction
        start = pm.augmented_solow(beta=beta, k0=scale * rest["k*"], h0=scale * rest["h*"])
        gap = np.log(rest["y*"] / start.simulate(years=300).data.y)
        print(f"   starting at {fraction:.0%} of the steady state: {np.argmax(gap <= gap[0] / 2)} years")
```

> **Python note.** `np.argmax(gap <= gap[0] / 2)` finds the first year in which the condition is true: the
> comparison gives an array of `False` and `True`, and `argmax` returns the position of the first `True`.

From 80 percent of the steady state, the simulated half-lives are close to the formula. From a quarter of it, they
are much shorter, above all in the textbook model: far below the steady state the returns to capital are very
high, and the economy grows faster than the straight line says. The speed λ describes the last part of the
journey, not the first.

### Fig. 5: The speed of convergence with and without human capital

**Goal.** See how the human capital share slows down convergence.

The graph named `"speed"` follows two economies that start at 80 percent of their steady states, one with and one
without human capital. It shows output as a share of its steady state.

```python
pm.augmented_solow().plot("speed")
```

**Source.** Model: the textbook and augmented Solow models, equations (9) and (10) of this appendix, with
$\bar{g}+\bar{d}=0.05$; each economy starts at 80 percent of its steady-state income per effective worker (log
gap 0.22), and the points mark the half-lives of equation (9). Adapted from the transition dynamics of
Chapter 5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- With α and β at 1/3, the textbook economy closes half of its gap in about 17 years, the augmented one in about 35.
  The graph draws the straight-line approximation of equation (10). The simulations above, 15 and 34 years, show
  that it is close for an economy that starts at 80 percent of its steady state.
- Raising β slows convergence further, and at β = 0 the two lines coincide.
- Faster population growth **speeds up** convergence: it raises $\bar{n}+\bar{g}+\bar{d}$, the force that pulls
  capital per effective worker back to its steady state.

**Your turn.** Many studies, including MRW's below, find a speed of about 2 percent a year. Which combinations of
α and β give that speed with $\bar{n}=0.01$?

**Hint.**

Equation (9) with $\bar{n}+\bar{g}+\bar{d}=0.06$ gives $0.06(1-\alpha-\beta)=0.02$, so $\alpha+\beta=2/3$. Any pair
that adds up to two thirds works, for example α = 0.33 and β = 0.33, or α = 0.4 and β = 0.27.

## F.11 Convergence in MRW's data

**Goal.** Estimate equation (11) on MRW's samples in three steps: without controls (unconditional convergence),
with saving and population growth (conditional convergence in the textbook model), and with schooling too
(conditional convergence in the augmented model). Then turn each slope into a speed with equation (12), over
$T=25$ years.

### Three growth regressions

```python
unconditional = {name: smf.ols("growth ~ ln_y60", data=d).fit() for name, d in samples.items()}
conditional = {name: smf.ols("growth ~ ln_y60 + ln_s + ln_ngd", data=d).fit() for name, d in samples.items()}
conditional_h = {name: smf.ols("growth ~ ln_y60 + ln_s + ln_ngd + ln_school", data=d).fit()
                 for name, d in samples.items()}
pm.estimates(unconditional)
```

The next table has the regressions with all controls.

```python
pm.estimates(conditional_h)
```

**What to notice.** These are MRW's Tables III and V.

- **No controls:** in the non-oil and intermediate samples the slope on initial income is about zero, or even
  positive. Poor countries did not grow faster than rich ones from 1960 to 1985: there is **no unconditional
  convergence** in the world as a whole. Only among the OECD countries is the slope clearly negative.
- **With controls:** the slope turns clearly negative in every sample, and the fit improves a lot. Among countries
  with the same saving, schooling and population growth, the poorer ones **did** grow faster: **conditional
  convergence**.

### From slopes to speeds

Equation (12) turns each slope $b$ into a speed λ and a half-life. We collect them in one table, for the three
regressions above.

```python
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

**What to notice.**

- Without controls, the slope is positive or near zero outside the OECD, so the "speed" is negative or close to
  zero: no catching up at all, and half-lives that are negative or meaningless.
- With all three controls the speed is about **1.4 to 2 percent a year**, and the half-life 34 to 51 years. That
  is close to the 2 percent of the augmented model with $\alpha=\beta=1/3$, and **far** from the 4 percent of the
  textbook model (Fig. 5).

### The restricted regression

Equation (11) also says that the coefficients on $\ln\bar{s}_K$, $\ln\bar{s}_H$ and $\ln(\bar{n}+\bar{g}+\bar{d})$
add up to zero. We test this, then impose it. In the restricted regression the coefficients on the two investment
terms are $(1-e^{-\lambda T})\alpha/(1-\alpha-\beta)$ and $(1-e^{-\lambda T})\beta/(1-\alpha-\beta)$; dividing
them by $-b=1-e^{-\lambda T}$ gives the $c_K$ and $c_H$ of Section F.8, and with them α and β.

```python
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

**What to notice.** These are the numbers of MRW's Table VI. The restriction is not rejected. The speeds are
about 1.4, 1.9 and 2.1 percent a year. The implied α of about 0.4 to 0.5 is higher than in the levels regressions
of Section F.8: the growth regressions are noisier, and MRW read the two sets of results as broadly in line with
$\alpha$ and $\beta$ near one third.

### Fig. 6: Unconditional and conditional convergence

**Goal.** See conditional convergence in three graphs. Graph A plots growth against initial income, with no controls.
Graphs B and C plot the same relation after removing the part of both variables that the controls explain.

How do we "remove" the controls? Regress growth on the controls and keep the residual, the part they do not
explain; do the same for initial income; then plot one residual against the other. The slope of that cloud is
exactly the coefficient on initial income in the multiple regression: this is the **Frisch–Waugh theorem**. We add
back each variable's mean, so the axes keep their units.

The next cell does this for the intermediate sample. The controls of graph B are saving and population growth, and
graph C adds schooling.

```python
d = samples["Intermediate"]
graphs = {"A": pd.DataFrame({"country": d["country"], "log income in 1960": d["ln_y60"], "log growth": d["growth"]})}
for graph, controls in [("B", "ln_s + ln_ngd"), ("C", "ln_s + ln_ngd + ln_school")]:
    income = smf.ols("ln_y60 ~ " + controls, data=d).fit()
    growth = smf.ols("growth ~ " + controls, data=d).fit()
    graphs[graph] = pd.DataFrame({"country": d["country"],
                                  "log income in 1960": income.resid + d["ln_y60"].mean(),
                                  "log growth": growth.resid + d["growth"].mean()})
```

The function `pm.relationship` draws one column against the other. In graph A nothing is held constant.

```python
pm.relationship("log income in 1960", "log growth", data=graphs["A"]).plot()
```

Graph B holds saving and population growth constant.

```python
pm.relationship("log income in 1960", "log growth", data=graphs["B"]).plot()
```

Graph C holds schooling constant too.

```python
pm.relationship("log income in 1960", "log growth", data=graphs["C"]).plot()
```

The sentence above graph C says that 0.1 more log income goes with 0.037 less growth, so the slope is −0.37. That is the
coefficient on initial income in the multiple regression, −0.366 in the table above, as the theorem says.

> **Python note.** `"ln_y60 ~ " + controls` joins two pieces of text into one formula. `.resid` holds the residuals of a
> regression, one for each country.

**Sources.** Data: Mankiw, Romer and Weil (1992), Appendix. Prepared file:
[`data/appF/mrw1992.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appF/mrw1992.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appF/README.md)).
Chart: inspired by Figure I of Mankiw, Romer and Weil (1992) and by Fig. 5.9 in Jones (2024),
[*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- Graph A has no downward slope: the poorest countries of 1960 did not grow faster than the richest.
- Graphs B and C slope down clearly. Among countries with the same saving and population growth (B), and also the
  same schooling (C), the poorer ones grew faster.
- Write `"OECD"` in place of `"Intermediate"` in the first cell, and run the cells again. In the OECD sample all three
  graphs slope down: these countries have similar steady states, so unconditional
  and conditional convergence look alike.

**Your turn.** The controls compress the horizontal spread in graphs B and C. Why? What does that tell you about
how much of the income differences of 1960 the controls already account for?

**Hint.**

The horizontal axis of graph C is the part of log income in 1960 that saving, population growth and schooling do
**not** explain. A narrower spread means they explain much of it: countries that were poor in 1960 were mostly
poor because their steady states were low. Compare `graphs["A"].std(numeric_only=True)`
with `graphs["C"].std(numeric_only=True)`.

## F.12 Simulation: catch-up between two countries

### Fig. 7: Conditional and unconditional convergence in the model

**Goal.** See why the model predicts conditional, not unconditional, convergence, with two countries that share
the same technology.

A rich country invests the baseline rates, $\bar{s}_K=0.20$ and $\bar{s}_H=0.10$, and sits on its balanced growth
path. A poor country starts at a tenth of the income of the rich country and invests a share of the rates of the rich
country, in both kinds of capital. Both have $\alpha=\beta=1/3$, so the steady state of the poor country is that share
**squared** times the one of the rich country (the elasticities of Section F.6 add up to 2).

The graph follows output per effective worker for 150 years. Technology grows at 2 percent a year in both countries.
So a flat line means that income per worker grows at 2 percent a year, a rising line that it grows faster, and a
falling line that it grows more slowly. The command
[`compare`](https://quarcs-lab.github.io/pymacro102/reference/command-compare.html) puts the two countries in one
graph.

```python
share = 1.0                                     # investment rates of the poor country, as a share of the rich
rich = pm.augmented_solow(name="Rich country")
start = 0.1 ** (3/2)                            # both capitals at this share give a tenth of the output
poor = pm.augmented_solow(s_K=0.20 * share, s_H=0.10 * share, k0=start * rich["k*"], h0=start * rich["h*"],
                          name="Poor country")
poor.compare(rich).plot()
```

**Source.** Model: the augmented Solow model, equations (5) and (6) of this appendix, with $\alpha=\beta=1/3$,
$\bar{n}=0.01$, $\bar{g}=0.02$ and $\bar{d}=0.03$ in both countries. Adapted from the transition dynamics of
Chapter 5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- With the **same** investment rates (`share = 1.0`), the poor country grows much faster than the rich one and
  closes the gap: unconditional and conditional convergence are the same thing.
- With half the rich country's rates (write `share = 0.5` and run the cell again), its steady state is a quarter of
  the rich country's. It still grows faster at first, while it catches up with **its own** steady state, then
  settles a fixed distance below.
- With rates below about a third of the rich country's, its steady state lies below where it starts, and it grows
  **slower** than the rich country: a poor country that falls further behind, as many did in graph A of Fig. 6.
  This is exactly what conditional convergence allows.

**Your turn.** The poor country starts at 0.1 of the rich country's income. What share of the rich
country's investment rates makes it grow at exactly 2 percent a year, neither catching up nor falling behind?

**Hint.**

It grows at the rich country's rate when it starts on its own balanced growth path: when its steady state, the
share squared times the rich one, equals its starting income. Solve $\text{share}^2=0.1$:
$\text{share}=\sqrt{0.1}\approx0.32$. Check with `share = 0.32`: the line of the poor country is almost flat.

## F.13 Do MRW's results hold today?

MRW's data end in 1985 and come from an early version of the Penn World Table. Thirty years of new data, better
price surveys and many more countries are now available. This section rebuilds MRW's variables from the
**Penn World Table 11.0** and the World Bank's **World Development Indicators** (WDI), and runs the regressions
again for two windows: **1960–1985**, MRW's own years, and **1990–2023**.

### The data

The book's data script ([`build_data.py`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appF/build_data.py))
computes, for every economy and window:

| Column | How it is built | MRW's version |
|---|---|---|
| `gdppc_start`, `gdppc_end` | real GDP (`rgdpe`) / population (`pop`), first and last year | GDP per working-age person |
| `s_k` | 100 × average of `csh_i`, investment as a share of GDP at current PPPs | real investment share |
| `n` | average growth of population | growth of working-age population |
| `school` | WDI secondary enrollment × population aged 15–19 / population aged 15–64, averaged | the same recipe, from UNESCO |
| `hc_end` | PWT's human capital index, from years of schooling and their returns, last year | — |

It also flags each economy's MRW samples and a **full sample**: every economy with data, except 27 oil producers
and the economies with fewer than one million people at the start of the window.

```python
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

Before any regression, look at the extremes of each variable. Two stand out.

```python
pwt.sort_values("growth")[["country", "window", "gdppc_start", "gdppc_end", "growth"]].head(3)
```

Venezuela's GDP per person falls from about 10,000 dollars in 1990 to under 100 dollars in 2023. That is not a
real fall of 99 percent: PWT's price comparisons broke down during Venezuela's hyperinflation. Venezuela is in
MRW's non-oil sample, so we drop it from the 1990–2023 window, as Chapter 5 and Appendix D do.

```python
pwt = pwt[~((pwt["iso3"] == "VEN") & (pwt["window"] == "1990-2023"))]
pwt.sort_values("s_k", ascending=False)[["country", "window", "s_k", "small", "oil"]].head(4)
```

PWT's investment share is measured at current PPP prices, and in a few economies it is implausible: Bermuda's
average is above 300 percent of GDP. The tiny economies are outside the full sample, and Nigeria, an oil
producer, is outside it too. Nigeria stays in MRW's non-oil sample, as MRW had it.

Finally, the WDI's secondary enrollment rate starts in 1970 and is missing before 1986 for most OECD members.

```python
pwt[pwt["school"].notna()].groupby("window")[["full", "mrw_non_oil", "mrw_intermediate", "mrw_oecd"]].sum()
```

With only 2 OECD economies, the 1960–1985 OECD regressions with `school` cannot be run. That is one reason to use
a second measure of human capital, PWT's `hc` index, in the form of equation (8).

### Fig. 8: MRW's data and today's data, for the same countries

**Goal.** Check how much the data themselves have changed: compare MRW's investment rates and 1985 incomes with
the PWT 11.0 numbers for the same countries.

The function of Fig. 1 makes this comparison too. Each point is a country, with the number of MRW on the horizontal axis
and the number of today on the vertical axis. First the investment rates.

```python
pm.facts.investment_and_income(measure="investment, then and today").plot()
```

Now the incomes of 1985.

```python
pm.facts.investment_and_income(measure="income, then and today").plot()
```

**Sources.** Data: Mankiw, Romer and Weil (1992), Appendix;
[Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and Timmer 2015).
Prepared files: [`data/appF/mrw1992.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appF/mrw1992.csv)
and [`data/appF/pwt_mrw.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appF/pwt_mrw.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appF/README.md)).
Chart: inspired by the discussion of the Penn World Table in Chapter 3 of Jones (2024),
[*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- Incomes line up closely (the $R^2$ of the line is 0.87): the ranking of countries in 1985 has hardly changed, even
  though PWT 11.0 measures in 2021 dollars and per person, not per working-age person.
- Investment rates agree much less (an $R^2$ of 0.3). PWT 11.0 measures investment at current PPP prices, where MRW
  used constant prices, and the price of machines relative to other goods is much higher in poor countries. So by
  today's measure many poor countries invested a larger share than MRW thought.

### The regressions again

The next cell runs, for each window, each sample and each measure of human capital, the restricted regressions
of this appendix on the same set of countries: the textbook levels regression, the augmented levels regression
(equation (7) with `school`, or equation (8) with the `hc` index) and the augmented convergence regression
(equation (11)). It collects the implied α, β and λ and the fit. A sample with fewer than 15 economies is
skipped.

```python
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

> **Python note.** `continue` jumps to the next round of the loop. So the sample without enough economies, the OECD with
> `school` in 1960–1985, has no row in the table.

### Fig. 9: MRW's estimates, then and now

**Goal.** Compare the implied parameters across windows, samples and measures of human capital, with MRW's own
estimates as a benchmark.

The function `pm.estimates` also draws numbers that we computed ourselves. The next cell gives it one implied
parameter of each window and sample, in three groups. The first is the benchmark: our replication of MRW for their
non-oil sample (Sections F.8 and F.11). The other two are the data of today, with each measure of human capital.

```python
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

Write `"beta"`, `"speed (%)"` or `"R², augmented"` in the first line and run the cell again to compare the other three.

**Sources.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and
Timmer 2015); World Bank, World Development Indicators,
[School enrollment, secondary (`SE.SEC.ENRR`)](https://data.worldbank.org/indicator/SE.SEC.ENRR) and
[Population ages 15–64 (`SP.POP.1564.TO`)](https://data.worldbank.org/indicator/SP.POP.1564.TO). Prepared file:
[`data/appF/pwt_mrw.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appF/pwt_mrw.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appF/README.md)).
Benchmarks: Mankiw, Romer and Weil (1992), Tables II and VI, non-oil sample. Chart: inspired by the
discussion of the Solow model in Chapter 5 of Jones (2024),
[*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- **The textbook puzzle is still there, and larger.** In 1990–2023 the textbook regression implies α of about
  0.7 in every sample outside the OECD (the column `alpha, textbook` of the table), even higher than MRW's 0.6.
  Saving and population growth still matter far more than a capital share of one third allows.
- **With MRW's schooling measure, β is remarkably stable.** In 1990–2023 the implied β is 0.25 to 0.27 in the
  non-oil, intermediate and full samples, next to MRW's 0.28 (0.27 in our replication). The implied α, about 0.47, is higher than MRW's
  0.31. In 1960–1985, with enrollment only for 43 to 60 economies, β is again 0.27 to 0.30 and α is lower.
- **With the `hc` index, β is far too large.** The coefficient on ln(h) is about 2.5 in the full samples, so
  the implied β is 1.2 to 1.9, above $1-\alpha$: impossible in the model. The log of the index varies little
  across countries (a standard deviation of about 0.3, against 1.2 for log income), so the regression needs a
  large coefficient to match income gaps with it. This is the measurement problem that Section F.14 discusses.
- **The fit holds up.** With either measure, the augmented model explains 72 to 84 percent of the variation in
  log income outside the OECD in 1990–2023, close to MRW's 78 percent.
- **So does the speed of convergence.** Outside the OECD, every window, sample and measure gives λ between
  1.2 and 2.2 percent a year, around MRW's 1.4 percent and the model's 2 percent.
- **Within the OECD, nothing fits in 1990–2023:** the adjusted $R^2$ is negative with schooling and only 0.2 with the `hc` index. Rich countries
  have become too similar in saving, schooling and population growth for these variables to explain their
  remaining differences.

**Your turn.** Run the 1990–2023 regressions on the full sample with the **textbook** model only. Is the implied
α still far above one third?

**Hint.**

The column `alpha, textbook` of `estimates` already has it. To run it yourself:
`d = pwt[(pwt["window"] == "1990-2023") & (pwt["full"] == 1)]`, then
`smf.ols("ln_y ~ ln_s_ngd", data=d).fit().params`, and $c/(1+c)$ for the coefficient $c$ on `ln_s_ngd`.

## F.14 Go further

- **Is saving really unrelated to $A(0)$?** The regressions assume that $\bar{s}_K$ and $\bar{n}$ are unrelated
  to the country's technology and institutions. But a country with good institutions may both invest more *and*
  use its capital better, which would bias the coefficients up. Panel-data studies, such as Islam (1995), let
  each country have its own $A(0)$ and find faster convergence and a smaller role for capital.
- **Better measures of human capital.** SCHOOL measures the *flow* into secondary school, and the `hc` index the
  years of schooling, not what students learn. Hanushek and Woessmann (2012) use test scores and find that
  cognitive skills matter far more for growth than years in school.
- **How much is left for technology?** Klenow and Rodríguez-Clare (1997) argue that MRW's SCHOOL varies much more
  across countries than years of schooling do, which overstates the role of human capital. With better measures,
  differences in productivity explain about half of income differences, as the development accounting of
  Appendix D finds.
- **Is growth exogenous?** Bernanke and Gürkaynak (2001) re-run MRW on later data and find that the levels
  results hold up, but that long-run growth rates are correlated with saving, which the Solow model, with its
  exogenous $\bar{g}$, cannot explain. Chapter 6 turns to the models of ideas that can.

### Common errors and how to fix them

| Error or symptom | What it usually means | What to do |
|---|---|---|
| `PatsyError: Error evaluating factor` | a name in the formula is not a column of the data | print `data.columns` and copy the exact name |
| a regression has fewer countries than its sample | rows with a missing value in any variable of the formula are dropped | count them with `d[["ln_y85", "ln_school"]].isna().sum()` |
| `ModuleNotFoundError: No module named 'pymacro102'` | the setup cell was not run in this session | run the cell of Section F.2 again |
| a speed of `nan` from equation (12) | the slope $b$ is below −1, so $\ln(1+b)$ is undefined | check the regression; such a slope means more than full convergence |
| an implied β above 1 | the coefficient on human capital is too large for the model's restriction $\alpha+\beta<1$ | read it as a sign that the measure of human capital, not the model, is off |

## Concluding remarks

- The textbook Solow model, equation (3), predicts the **signs** of the effects of saving and population growth
  on income, and they explain about 59 percent of income differences across countries in 1985. But the size of
  the effects implies a capital share of about 0.6, twice capital's share of income.
- The **augmented** model, equation (7), adds human capital. With $\alpha=\beta=1/3$ it doubles the elasticity
  of income to saving (Fig. 2), and in MRW's data it fits with α and β of about 0.3 each and explains almost 80
  percent of income differences.
- The model predicts **conditional**, not unconditional, convergence, at the speed of equation (9): about
  2 percent a year with human capital, half the textbook speed (Figs. 5 and 7). MRW's growth regressions,
  turned into speeds with equation (12), find 1.4 to 2.1 percent a year.
- With PWT 11.0 and the WDI, for 1990–2023 and many more countries, the main results survive: a large textbook
  α, a β near 0.27 with MRW's schooling measure, a fit of about three quarters and a speed of 1.3 to 2 percent.
  How we measure human capital matters, and PWT's `hc` index gives implausibly large shares.
- The model takes the investment rates, schooling and population growth as given, and leaves the technology
  term $A(0)$ unexplained. [Chapter 6](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html)
  turns to the ideas behind technology, and
  [Appendix D](https://quarcs-lab.github.io/macro102-site/notebooks/appD-growth-and-development-accounting.html)
  measures how much of income differences it accounts for.

### References

- Bernanke, B. S., and Gürkaynak, R. S. (2001). Is Growth Exogenous? Taking Mankiw, Romer, and Weil Seriously.
  *NBER Macroeconomics Annual* 16, 11–57.
- Feenstra, R. C., Inklaar, R., and Timmer, M. P. (2015). The Next Generation of the Penn World Table. *American
  Economic Review* 105(10), 3150–3182. Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/),
  [doi:10.34894/FABVLR](https://doi.org/10.34894/FABVLR).
- Hanushek, E. A., and Woessmann, L. (2012). Do Better Schools Lead to More Growth? Cognitive Skills, Economic
  Outcomes, and Causation. *Journal of Economic Growth* 17(4), 267–321.
- Islam, N. (1995). Growth Empirics: A Panel Data Approach. *Quarterly Journal of Economics* 110(4), 1127–1170.
- Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton.
- Klenow, P. J., and Rodríguez-Clare, A. (1997). The Neoclassical Revival in Growth Economics: Has It Gone Too
  Far? *NBER Macroeconomics Annual* 12, 73–103.
- Mankiw, N. G., Romer, D., and Weil, D. N. (1992). A Contribution to the Empirics of Economic Growth.
  *Quarterly Journal of Economics* 107(2), 407–437. [doi:10.2307/2118477](https://doi.org/10.2307/2118477).
- Solow, R. M. (1956). A Contribution to the Theory of Economic Growth. *Quarterly Journal of Economics* 70(1),
  65–94.
- Summers, R., and Heston, A. (1988). A New Set of International Comparisons of Real Product and Price Levels
  Estimates for 130 Countries, 1950–1985. *Review of Income and Wealth* 34(1), 1–25.
- World Bank. World Development Indicators,
  [School enrollment, secondary (% gross)](https://data.worldbank.org/indicator/SE.SEC.ENRR) and
  [Population ages 15–64](https://data.worldbank.org/indicator/SP.POP.1564.TO).
