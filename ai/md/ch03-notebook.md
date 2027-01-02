# 3. An Overview of Long-Run Economic Growth

Source: [3. An Overview of Long-Run Economic Growth](https://quarcs-lab.github.io/macro102-site/notebooks/ch03-an-overview-of-long-run-economic-growth.html) · [Quarto source](https://github.com/quarcs-lab/macro102-site/blob/main/src/ch03-an-overview-of-long-run-economic-growth.qmd). Faithful Markdown adaptation for reading and tutor knowledge uploads. Saved results are reproduced from the accompanying notebook; code is not executed by this document. Source book: Carlos Mendez, [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).

**Contents**

- [Learning goals](#learning-goals)
- [Model overview](#model-overview)
  - [Growth rates and the constant growth rule](#growth-rates-and-the-constant-growth-rule)
  - [Logarithms, the ratio scale and the Rule of 70](#logarithms-the-ratio-scale-and-the-rule-of-70)
  - [The average annual growth rate](#the-average-annual-growth-rate)
  - [Growth rates of products, ratios and powers](#growth-rates-of-products-ratios-and-powers)
- [Model in code](#model-in-code)
  - [Setup](#setup)
  - [Type the model](#type-the-model)
  - [The model in one line](#the-model-in-one-line)
  - [Checking the key results](#checking-the-key-results)
- [Growth over the very long run](#growth-over-the-very-long-run)
  - [Fig. 1: Economic growth over the very long run](#fig-1-economic-growth-over-the-very-long-run)
  - [Fig. 2: Per capita GDP in the United States](#fig-2-per-capita-gdp-in-the-united-states)
- [The mathematics of growth](#the-mathematics-of-growth)
  - [Fig. 3: Population over time](#fig-3-population-over-time)
  - [Fig. 4: Population over time, revisited](#fig-4-population-over-time-revisited)
  - [Fig. 5: U.S. per capita GDP on a ratio scale](#fig-5-us-per-capita-gdp-on-a-ratio-scale)
- [Growth across countries](#growth-across-countries)
  - [Fig. 6: Per capita GDP since 1870](#fig-6-per-capita-gdp-since-1870)
  - [Fig. 7: Levels and growth rates of per capita GDP](#fig-7-levels-and-growth-rates-of-per-capita-gdp)
- [Counting people, not countries](#counting-people-not-countries)
  - [Fig. 8: The world's population by per capita GDP](#fig-8-the-worlds-population-by-per-capita-gdp)
- [Rules for growth rates](#rules-for-growth-rates)
  - [Fig. 9: U.S. population, GDP and per capita GDP](#fig-9-us-population-gdp-and-per-capita-gdp)
- [Concluding remarks](#concluding-remarks)
- [Practice problems](#practice-problems)
  - [Conceptual problems](#conceptual-problems)
  - [Data-based problems](#data-based-problems)
  - [Modeling problems](#modeling-problems)


![Mind map of Chapter 3: An Overview of Long-Run Economic Growth](https://quarcs-lab.github.io/macro102-hub/ai/img/ch03/ch03-mind-map.webp)

Chapter mind map: Mind map of Chapter 3: An Overview of Long-Run Economic Growth. The original overview image is reproduced locally.

[Open AI Notebook](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch03-an-overview-of-long-run-economic-growth.ipynb) [Open Lecture Slides](https://quarcs-lab.github.io/macro102-site/slides/ch03/) [Open Video Overview](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-3) [Open AI Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-3) [Open Data Apps](https://quarcs-lab.github.io/macro102-site/apps/ch03-data-apps.html) [Open Model Apps](https://quarcs-lab.github.io/macro102-site/apps/ch03-model-apps.html) [Open Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch03.html) [Open AI Gemini Notebook](https://quarcs-lab.github.io/macro102-hub/tutors.html) [Open Japanese Podcast](https://quarcs-lab.github.io/macro102-site/podcasts/ja/study/chapter-03.html) [Open PWT Snapshots](https://quarcs-lab.github.io/macro102-site/apps/pwt-snapshots.html) [Open GMD Snapshots](https://quarcs-lab.github.io/macro102-site/apps/gmd-snapshots.html)

## Learning goals

This chapter sets out the facts of economic growth and the tools we use to study them. By the end
of it you will be able to:

- describe how recent sustained growth is, and how unevenly it spread across countries;
- define a growth rate and derive the **constant growth rule** $y_t = y_0(1+\bar{g})^t$ by applying one year's
  growth again and again, and explain why compounding makes the yearly increase grow;
- take logs to show why a **ratio scale** draws constant growth as a straight line, and derive the exact doubling
  time and the **Rule of 70** from it;
- derive the formula for the average annual growth rate between any two years, explain why it is a geometric
  mean, and compute it from data;
- derive the rules for the growth rates of products, ratios and powers from logarithms, apply them to the
  Cobb-Douglas production function, and read their comparative statics;
- type the growth rule as an equation in Python, and draw a model or real data in one line of code with
  **pymacro102**, the Python library of this book;
- go beyond the textbook's countries: pick any of about 170 countries and compare data from two sources.

## Model overview

Picture **Islandia**, a small imaginary island country. For most of its history, islanders lived about as well as their great-grandparents had. Then, at some point, income per person began to rise a little every year, and it has kept rising ever since. In this chapter's baseline, each islander earns 6 units of the island's good a year, and income per person grows by 2 percent a year. Is 2 percent a lot? How long until incomes double? This section builds the small toolkit that answers, using Islandia's record at every step.

**The big idea**

**The question.** How does a modest growth rate, kept up year after year, turn into very large differences in living standards, and how do we measure and combine growth rates?

**The answer in one sentence.** A constant growth rate multiplies a variable by the same factor every year, so growth earns growth on itself (**compounding**): the level doubles about every $70/g$ years, a ratio scale draws it as a straight line, and growth rates add, subtract and scale when variables are multiplied, divided and raised to powers.

**What goes in and what comes out.** We choose a starting value and a growth rate. The tools give back later values, the doubling time, the average growth rate between two years, and the growth of products, ratios and powers.

**Road map.**

1. [Growth rates and the constant growth rule](#growth-rates-and-the-constant-growth-rule): what a growth rate is, and what it does to a level over many years.
2. [Logarithms, the ratio scale and the Rule of 70](#logarithms-the-ratio-scale-and-the-rule-of-70): why constant growth is a straight line in logs, and how long doubling takes.
3. [The average annual growth rate](#the-average-annual-growth-rate): the one steady pace that links two data points.
4. [Growth rates of products, ratios and powers](#growth-rates-of-products-ratios-and-powers): three rules, and what they say about the production function.
5. [Model in code](#model-in-code): the same tools in Python, checked with numbers, before the data sections apply them.

**Notation.** A bar over a letter marks a value we hold **constant** and take as given, such as the growth rate $\bar{g}$ of income or $\bar{n}$ of population. A subscript is the year: $y_t$ is the value in year $t$, and $y_0$ the value in the starting year. A growth rate without a bar, such as $g_x$, may change from year to year. In the code we write `g` for both of them.

| Symbol | Meaning | Type |
|---|---|---|
| $y_t$ | any variable measured once a year, such as income per person, in year $t$ | endogenous |
| $y_0$ | the starting value | parameter |
| $\bar{g}$, $\bar{n}$ | a constant growth rate of income and of population | parameters |
| $g_t$, $g_x$ | a growth rate that may differ from year to year: in year $t$, or of the variable $x$ | endogenous |
| $L_t$ | population in year $t$ | endogenous |
| $t_{\text{double}}$ | the number of years it takes a variable to double | endogenous |
| $Y_t, A_t, K_t$ | output, productivity and capital (last block) | endogenous |
| $\Delta y_{t+1}$, $\ln$ | the change $y_{t+1}-y_t$, and the natural logarithm | notation |

### Growth rates and the constant growth rule

#### Definitions

Let $y_t$ be any variable that we measure once a year, such as GDP per person or the population. Its **growth rate** between year $t$ and year $t+1$ is its percentage change: the change in the variable divided by its value at the start ([Appendix C.2](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.2-percentages-ratios-and-index-numbers)),

$$g_t \equiv \frac{y_{t+1} - y_t}{y_t} = \frac{\Delta y_{t+1}}{y_t}.$$

A growth rate of $0.02$ means 2 percent a year: Islandia's income of 6 rising to 6.12 is such a year. Two features of this definition matter below. First, a growth rate has no units: GDP measured in dollars or in euros, or population counted in people or in billions, gives the same growth rate. Second, it measures change *relative to the starting level*. A country that adds \$1,000 to an income of \$10,000 grows by 10 percent; a country that adds the same \$1,000 to an income of \$50,000 grows by only 2 percent.

#### Deriving the results

**Step 1: one year ahead.** Suppose the growth rate takes the same value $\bar{g}$ every year. Multiply both sides of the definition by $y_t$, which gives $y_{t+1} - y_t = \bar{g}\,y_t$, and then add $y_t$ to both sides:

$$y_{t+1} = y_t + \bar{g}\,y_t = y_t\,(1+\bar{g}).$$

Next year's value is this year's value times the **growth factor** $1+\bar{g}$. The 1 carries over everything that is already there, and the $\bar{g}$ adds the new part, which is proportional to the current level. For a population $L_t$ that grows at the rate $\bar{n}$, the same step reads $L_{t+1} = L_t(1+\bar{n})$: everyone alive this year is still counted next year, and $\bar{n}L_t$ newcomers join them.

**Step 2: one year after another.** Start from $y_0$ and apply the one-year step repeatedly, each time substituting the result of the previous year:

$$y_1 = y_0(1+\bar{g}), \qquad
y_2 = y_1(1+\bar{g}) = y_0(1+\bar{g})(1+\bar{g}) = y_0(1+\bar{g})^2, \qquad
y_3 = y_2(1+\bar{g}) = y_0(1+\bar{g})^2(1+\bar{g}) = y_0(1+\bar{g})^3.$$

Each year contributes one more factor $(1+\bar{g})$, and a product of equal factors is a power ([Appendix C.3](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.3-exponents-and-exponential-growth)). After $t$ years there are $t$ factors, so $y_t = y_0(1+\bar{g})^t$.

The pattern is not a coincidence of the first three years. If the formula holds in some year $t$, then one more year of growth gives $y_{t+1} = y_0(1+\bar{g})^t(1+\bar{g}) = y_0(1+\bar{g})^{t+1}$, so it also holds in year $t+1$, and therefore in every year.

**Key result: the constant growth rule**

$$y_{t+1} = y_t\,(1+\bar{g}) \tag{1}$$

$$y_t = y_0\,(1+\bar{g})^t \tag{2}$$

Equation (1) moves a value one year forward; equation (2), the **constant growth rule**, moves it $t$ years forward at once.

**Islandia in numbers.** Income per person (and, in billions, the population of Fig. 3) starts at $y_0 = 6$ and grows at $\bar{g} = 0.02$. After 35 years it is $6 \times 1.02^{35} \approx 12.0$, after 70 years $6 \times 1.02^{70} \approx 24.0$, and after 100 years $6 \times 1.02^{100} \approx 43.5$.

**Step 3: why the yearly increase keeps getting bigger.** Equation (1) says that the increase in a year is $\Delta y_{t+1} = \bar{g}\,y_t$, a fixed percentage of a base that keeps growing. So the absolute increase is larger every year, and a chart of $y_t$ against $t$ bends upward. Compare this with **simple growth**, which adds the same amount $\bar{g}\,y_0$ every year, so that $y_t = y_0(1+\bar{g}t)$. Multiplying out the growth factor for two years shows where the two part ways:

$$(1+\bar{g})^2 = 1 + 2\bar{g} + \bar{g}^2.$$

The terms $1 + 2\bar{g}$ are simple growth. The extra $\bar{g}^2$ is growth earned in the second year on the growth of the first year. This is **compounding**, and over many years such extra terms pile up. At 2 percent for 35 years, simple growth multiplies the starting value by $1 + 35 \times 0.02 = 1.7$, while compound growth doubles it: $1.02^{35} \approx 2.0$.

**In words: growth on growth**

In its first year of growth, Islandia's income rises by 2 percent of 6. The next year it rises by 2 percent of a larger income. Each gain joins the base for the next one, so the gains themselves grow and the path curves upward.

A steady growth rate multiplies income instead of adding to it, so every year's gain is larger than the last.

#### What the results predict

- **Paths that bend upward.** Under constant growth the level rises by a larger amount every year. That is why the population of Fig. 3 and U.S. GDP per person in Fig. 2 both curve upward on an ordinary scale, even though their growth rates hardly change.
- **Small differences in growth rates become large differences in levels.** Take two economies that start at the same level $y_0$. Writing equation (2) for both and dividing, $y_0$ cancels: $y^A_t/y^B_t = \left[(1+\bar{g}_A)/(1+\bar{g}_B)\right]^t$. Over 100 years, growth of 1 percent a year multiplies income by $1.01^{100} \approx 2.7$, growth of 2 percent by $1.02^{100} \approx 7.2$, and growth of 3 percent by $1.03^{100} \approx 19.2$.

**Comparative statics.** Taking logs of equation (2) ([Appendix C.4](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.4-logarithms)) gives $\ln y_t = \ln y_0 + t\ln(1+\bar{g})$. Each coefficient is an elasticity:

| A change in ... | changes $y_t$ by ... | reason |
|---|---|---|
| the starting value $y_0$, up 1% | $+1\%$, in every year | $\ln y_0$ enters with coefficient 1 |
| the growth factor $1+\bar{g}$, up 1% | about $+t$ percent | $\ln(1+\bar{g})$ enters with coefficient $t$ |
| the growth rate $\bar{g}$, up 0.01 (one percentage point) | $\ln y_t$ rises by about $0.01\,t/(1+\bar{g})$ | the derivative of $\ln(1+\bar{g})$ is $1/(1+\bar{g})$ ([Appendix C.7](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.7-derivatives-and-marginal-thinking)) |
| the horizon $t$, longer | any gap in growth rates matters more | $t$ multiplies $\ln(1+\bar{g})$ |

Raising growth from 2 to 3 percent for 100 years raises $\ln y_t$ by about $100 \times 0.01/1.02 \approx 0.98$, which multiplies the final level by about $e^{0.98} \approx 2.7$ (exactly, $1.03^{100}/1.02^{100} \approx 2.65$). A change in the starting level shifts the whole path by the same percentage forever. A change in the growth rate has an effect that grows every year.

Over a lifetime, one extra point of growth matters far more than any one-time jump in the level of income.

**Check your understanding**

**1.** Islandia's income per person starts at 6. Where is it after 70 years at 2 percent with compounding, and where would it be with simple growth?

**Answer**

With compounding, equation (2) gives $6 \times 1.02^{70} \approx 24.0$: four times the start. Simple growth adds $0.02 \times 6 = 0.12$ every year and reaches only $6 \times (1 + 70 \times 0.02) = 14.4$. The gap is the growth earned on earlier growth.

**2.** Islandia can have a one-time 10 percent rise in its income level, or a permanent rise in its growth rate from 2 to 2.1 percent. Which leaves islanders richer after 100 years?

**Answer**

The 10 percent jump stays 10 percent forever. The faster growth raises income relative to the old path by $(1.021/1.02)^{100} \approx 1.103$, about 10.3 percent, after 100 years, and the gap keeps widening (the growth-rate row of the table above). The extra growth wins.

### Logarithms, the ratio scale and the Rule of 70

#### Definitions

A **ratio scale** is a vertical axis whose equally spaced tick marks carry numbers with a constant ratio, such as 6, 12, 24, 48 (each twice the one before) or 1, 10, 100, 1,000 (each ten times the one before). On such an axis the height of a point is proportional to the *logarithm* of its value, not to the value itself. Moving up by one tick multiplies the value by the same factor, wherever on the axis you start. In the code, `form="log"` draws real data on this kind of axis.

#### Deriving the results

**Step 1: constant growth is a straight line in logs.** Take the natural logarithm of both sides of equation (2). The log of a product is the sum of the logs, and the log of a power is the exponent times the log ([Appendix C.4](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.4-logarithms)):

$$\ln y_t = \ln\left[y_0(1+\bar{g})^t\right] = \ln y_0 + \ln (1+\bar{g})^t = \ln y_0 + t\,\ln(1+\bar{g}).$$

The right-hand side is a straight line in $t$, with intercept $\ln y_0$ and slope $\ln(1+\bar{g})$. For small growth rates $\ln(1+\bar{g}) \approx \bar{g}$ ([Appendix C.6](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.6-approximations)); for instance $\ln 1.02 = 0.0198$. Between any two years $t_1$ and $t_2$ the slope, rise over run in logs, is

$$\frac{\ln y_{t_2} - \ln y_{t_1}}{t_2 - t_1} = \ln(1+\bar{g}) \approx \bar{g}.$$

So on a ratio scale, constant growth draws a straight line, and the slope of that line is (very nearly) the growth rate.

**Step 2: the doubling time.** How many years does it take until $y_t = 2y_0$? Put $y_t = 2y_0$ into equation (2) and divide both sides by $y_0$. The starting level drops out:

$$2y_0 = y_0(1+\bar{g})^t \quad\Longrightarrow\quad 2 = (1+\bar{g})^t.$$

The unknown sits in the exponent, so take logs of both sides, $\ln 2 = t\,\ln(1+\bar{g})$, and divide by $\ln(1+\bar{g})$ to find the exact doubling time.

**Step 3: the Rule of 70.** The exact formula is hard to evaluate in your head. Two approximations make it easy: $\ln 2 \approx 0.693$, and $\ln(1+\bar{g}) \approx \bar{g}$. Write the growth rate in percent as $g = 100\,\bar{g}$, so that $\bar{g} = 0.02$ means $g = 2$. Then the doubling time is about $0.693/\bar{g} = 69.3/g$, which we round to $70/g$.

Why 70 and not 69.3? The log of $1+\bar{g}$ is a little smaller than $\bar{g}$ itself, about $\bar{g} - \bar{g}^2/2$. Dividing by $\bar{g}$ instead of by $\ln(1+\bar{g})$ therefore makes the doubling time come out slightly too short, and rounding 69.3 up to 70 makes up for it at growth rates of a few percent. (It also divides evenly by 1, 2, 5, 7 and 10.) At 2 percent the exact answer is 35.0 years, $69.3/2$ gives 34.7 and $70/2$ gives 35.

**Key result: the ratio scale, the doubling time and the Rule of 70**

$$\ln y_t = \ln y_0 + t\,\ln(1+\bar{g}) \tag{3}$$

$$t_{\text{double}} = \frac{\ln 2}{\ln(1+\bar{g})} \tag{4}$$

$$t_{\text{double}} \approx \frac{0.693}{\bar{g}} = \frac{69.3}{g} \approx \frac{70}{g} \tag{5}$$

Equation (3) is a line with slope close to the growth rate; (4) is the exact doubling time, and (5) the shortcut, with $g$ in percent.

**Islandia in numbers.** At $\bar{g} = 0.02$, the slope of Islandia's log income is $\ln 1.02 \approx 0.0198$. Its income doubles every $\ln 2/\ln 1.02 \approx 35.0$ years, and the Rule of 70 gives $70/2 = 35$.

The same steps give the time to grow by any factor $m$: $t = \ln m/\ln(1+\bar{g})$. And after $k$ doubling times a variable is $2^k$ times its starting value. At 2 percent, 70 years are two doubling times, so the variable grows by a factor of $2^2 = 4$: the 6 billion people of Fig. 3 become 24 billion after 70 years, and Islandia's income of 6 becomes 24.

**In words: why logs straighten the curve**

Logs turn multiplying into adding. Islandia's income is multiplied by 1.02 each year, so its log climbs by the same small step each year: a straight line. On a ratio scale, going from 6 to 12 takes the same height as going from 12 to 24.

#### What the results predict

- **The doubling time depends only on the growth rate.** The starting level cancelled in step 2. A poor country and a rich country that grow at the same rate double their incomes in the same number of years.
- **Faster growth shortens the doubling time in proportion.** By the Rule of 70 the doubling time is inversely proportional to the growth rate, an elasticity of $-1$. Doubling the growth rate halves the doubling time; growth that is 10 percent faster, 2.2 instead of 2.0 percent a year, shortens it by about 9 percent, from 35 to about 32 years.

**How to read a ratio-scale chart.**

| On a ratio scale you see ... | it means ... | because ... |
|---|---|---|
| a straight line | constant growth | equation (3) is linear in $t$ |
| a steeper straight line | faster growth | the slope is $\ln(1+\bar{g}) \approx \bar{g}$ |
| a line that bends upward (flattens) | growth that speeds up (slows down) | the slope changes |
| two parallel lines | equal growth rates and a constant ratio of levels | the vertical gap is $\ln y^A - \ln y^B = \ln(y^A/y^B)$ |
| equal vertical steps | equal *percentage* changes | each tick is the same ratio |

On a ratio scale steady growth is a straight line, and dividing 70 by the growth rate gives the doubling time.

**Check your understanding**

**1.** Suppose Islandia's income per person grew at 3.5 percent a year instead of 2. How long would it take to double, by the Rule of 70 and exactly?

**Answer**

The Rule of 70, equation (5), gives $70/3.5 = 20$ years. The exact formula, equation (4), gives $\ln 2/\ln 1.035 \approx 20.1$ years.

**2.** On a ratio-scale chart, Islandia's income and a neighboring island's income are two parallel straight lines, with Islandia's line higher. What does that tell you?

**Answer**

Parallel straight lines have equal slopes, so both islands grow at the same constant rate (equation 3). The vertical gap, the log of their income ratio, stays fixed: the poorer island never catches up.

### The average annual growth rate

#### Definitions

Real data rarely grow at a constant rate. Suppose we know a variable's value $y_0$ in a starting year and $y_t$ in a year $t$ years later. Its **average annual growth rate** $\bar{g}$ is the constant growth rate that would take it from $y_0$ to $y_t$ in exactly $t$ years.

#### Deriving the results

**Step 1: turn the constant growth rule around.** In equation (2) we knew $y_0$ and $\bar{g}$ and computed $y_t$. Now $y_0$, $y_t$ and $t$ are known and $\bar{g}$ is the unknown. Divide both sides of equation (2) by $y_0$:

$$\frac{y_t}{y_0} = (1+\bar{g})^t.$$

**Step 2: undo the power.** Raise both sides to the power $1/t$. Since $\left((1+\bar{g})^t\right)^{1/t} = (1+\bar{g})^{t/t} = 1+\bar{g}$ ([Appendix C.3](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.3-exponents-and-exponential-growth)), we get $(y_t/y_0)^{1/t} = 1+\bar{g}$.

**Step 3: subtract 1** from both sides. This leaves $\bar{g}$ alone on the left, with only known numbers on the right.

**Key result: computing an average growth rate**

$$\bar{g} = \left(\frac{y_t}{y_0}\right)^{1/t} - 1 \tag{6}$$

The average annual growth rate is the $t$-th root of the total growth factor, minus one. For $t = 1$ it gives $y_1/y_0 - 1 = (y_1 - y_0)/y_0$, the definition of a growth rate we started from.

**Islandia in numbers.** Islandia's income goes from 6 to $6 \times 1.02^{100} \approx 43.5$ in 100 years, and so does the population of Fig. 3, in billions. The total growth factor is $1.02^{100} \approx 7.245$, and equation (6) gives back $\bar{g} = 7.245^{1/100} - 1 = 0.02$.

**Step 4: the same rule in logs.** Take logs of the equation in step 1 and divide by $t$:

$$\ln(1+\bar{g}) = \frac{\ln y_t - \ln y_0}{t}.$$

The right-hand side is the slope, on a ratio scale, of the straight line that joins the first and the last point. The dashed line in Fig. 5 uses the same idea, but fits all the years at once.

**Step 5: an average of growth factors.** If the yearly growth rates $g_1, g_2, \dots, g_t$ differ, applying equation (1) once for each year gives

$$y_t = y_0\,(1+g_1)(1+g_2)\cdots(1+g_t).$$

Compare this with equation (2): $(1+\bar{g})^t$ must equal the product of the yearly growth factors. So $1+\bar{g}$ is their **geometric mean**, not the plain average of the growth rates. Here is why the difference matters. A variable that rises by 10 percent and then falls by 10 percent has a plain average growth rate of zero, yet it ends lower, because $1.10 \times 0.90 = 0.99$. Equation (6) gets this right: $0.99^{1/2} - 1 \approx -0.5$ percent a year.

**In words: one steady pace**

Islandia's record has good years and bad years. The average annual growth rate swaps that bumpy record for one steady pace with the same two end points. A gain followed by an equal percentage loss leaves islanders poorer, since the loss hits a bigger base.

#### What the results predict

- **Only the end points matter.** Equation (6) uses $y_0$, $y_t$ and $t$ and nothing in between. Booms and slumps inside the period count only through the level at which they leave the variable at the end.

**Comparative statics.** From the log version, $\ln(1+\bar{g}) = (\ln y_t - \ln y_0)/t$:

| A change in ... | changes $\ln(1+\bar{g})$, close to $\bar{g}$, by ... |
|---|---|
| the final value $y_t$, up 1% | about $+0.01/t$ |
| the starting value $y_0$, up 1% | about $-0.01/t$ |
| the length $t$, longer, with the same ratio $y_t/y_0$ | less: the same total growth is spread over more years |

**Long-run growth rates are robust.** Over 100 years, a 1 percent error in the final level moves the average growth rate by only about 0.01 percentage points. Over a single year, the same error moves it by a full percentage point. That is one reason why the growth rates of Fig. 5 and Fig. 7 are more reliable than any single year's number.

The average growth rate is a geometric mean: it depends only on the first value, the last value and the years between.

**Check your understanding**

**1.** Islandia's income per person rose from 6 to 24 over 70 years. What was its average annual growth rate?

**Answer**

By equation (6), $\bar{g} = (24/6)^{1/70} - 1 = 4^{1/70} - 1 \approx 0.020$, or 2.0 percent a year. Income doubled twice, once every 35 years.

**2.** In a boom year Islandia's income rises by 20 percent, and the next year it falls by 20 percent. The plain average growth rate is zero. Are islanders as well off as before?

**Answer**

No. The two growth factors multiply to $1.2 \times 0.8 = 0.96$, so income ends 4 percent lower. Equation (6) gives an average of $0.96^{1/2} - 1 \approx -2.0$ percent a year: the geometric mean of step 5, not the plain average.

### Growth rates of products, ratios and powers

#### Definitions

Suppose two variables $x$ and $y$ grow at the rates $g_x$ and $g_y$. We want the growth rate $g_z$ of a variable $z$ built from them. One fact does all the work: the change in the log of a variable is approximately its growth rate. From the definition, $v_{t+1}/v_t = 1+g_v$ for any variable $v$, so

$$\Delta\ln v_{t+1} \equiv \ln v_{t+1} - \ln v_t = \ln\frac{v_{t+1}}{v_t} = \ln(1+g_v) \approx g_v.$$

#### Deriving the results

**The product rule.** Let $z_t = x_t \times y_t$. Taking logs gives $\ln z_t = \ln x_t + \ln y_t$. This holds in every year, so we can write it for year $t+1$ and for year $t$ and subtract the second from the first: $\Delta\ln z = \Delta\ln x + \Delta\ln y$. Replacing each change in logs by the growth rate it approximates ([Appendix C.5](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.5-growth-rates-and-the-growth-rules)) gives $g_z = g_x + g_y$.

**The ratio rule.** Let $z_t = x_t/y_t$. Now $\ln z_t = \ln x_t - \ln y_t$, and the same subtraction gives $\Delta\ln z = \Delta\ln x - \Delta\ln y$, so $g_z = g_x - g_y$.

**The power rule.** Let $z_t = x_t^a$ for any number $a$: positive, negative or a fraction. Now $\ln z_t = a\ln x_t$, so $\Delta\ln z = a\,\Delta\ln x$ and $g_z = a\,g_x$.

For a whole-number power you can also see it from the product rule: $x^2 = x \times x$ grows at $g_x + g_x = 2g_x$. Each rule replaces an operation by a simpler one, which is exactly what logs do: multiplying becomes adding, dividing becomes subtracting, and a power becomes a multiple.

**Key result: the three growth rules**

$$z = x \times y \quad\Longrightarrow\quad g_z = g_x + g_y {}\tag{7}$$

$$z = \frac{x}{y} \quad\Longrightarrow\quad g_z = g_x - g_y {}\tag{8}$$

$$z = x^a \quad\Longrightarrow\quad g_z = a \times g_x {}\tag{9}$$

**Islandia in numbers.** Total income is income per person times the population, $Y = y \times L$. If both grow at 2 percent, the product rule (7) says total income grows at about 4 percent; exactly, $1.02 \times 1.02 - 1 = 4.04$ percent.

**How exact are the rules?** With yearly data the product rule holds exactly for growth *factors*: $1+g_z = (1+g_x)(1+g_y)$, so $g_z = g_x + g_y + g_x g_y$. The leftover term is the product of two small numbers; at 2 and 1 percent it is $0.02 \times 0.01 = 0.0002$. The same is true of the ratio rule, $1+g_z = (1+g_x)/(1+g_y)$, and of the power rule, $1+g_z = (1+g_x)^a$. The rules hold exactly for growth rates measured as changes in logs, or in continuous time.

**Combining the rules.** Joining (7) and (9), a variable $z = x^a y^b$ grows at $g_z = a\,g_x + b\,g_y$. The most important case in this book is the Cobb-Douglas production function of Chapter 4, $Y_t = A_t K_t^{1/3} L_t^{2/3}$. The product rule (7), used twice for the three factors, gives $g_Y = g_A + g_{K^{1/3}} + g_{L^{2/3}}$. The power rule (9) turns the last two terms into multiples, $\tfrac{1}{3}g_K$ and $\tfrac{2}{3}g_L$. Output per person is $y = Y/L$, so the ratio rule (8) then subtracts $g_L$:

$$g_y = g_Y - g_L = g_A + \tfrac{1}{3}g_K + \tfrac{2}{3}g_L - g_L = g_A + \tfrac{1}{3}\left(g_K - g_L\right) = g_A + \tfrac{1}{3}\,g_k,$$

where the last step uses the ratio rule once more for capital per person, $k = K/L$.

**Key result: growth accounting for the production function**

$$g_Y = g_A + \tfrac{1}{3}\,g_K + \tfrac{2}{3}\,g_L {}\tag{10}$$

Per person, it becomes $g_y = g_A + \tfrac{1}{3}\,g_k$.

**In words: what drives income per person**

Islandia's output grows with its productivity plus each input's growth, weighted by its exponent. Per islander, two sources are left: better know-how and more tools per worker. Tools count only one third, which is why Chapters 4 to 6 keep returning to productivity.

#### What the results predict

- **Equal growth rates keep a ratio constant.** If $g_x = g_y$, the ratio rule gives $g_{x/y} = 0$. On a ratio scale, two countries growing at the same rate draw parallel lines, as the United States and the United Kingdom do after 1950 in Fig. 6.
- **GDP, population and GDP per person.** Total GDP is GDP per person times the population, $Y = y \times L$, so $g_Y = g_y + g_L$, or equivalently $g_y = g_Y - g_L$. In the U.S. data of Fig. 9, GDP per person grew about 1.9 percent a year since 1870 and the population about 1.4 percent, so total GDP grew about 3.3 percent. Fast GDP growth with equally fast population growth leaves income per person where it was.

**Comparative statics of equation (10)**, with each growth rate raised by one percentage point while the others stay the same:

| One point faster growth of ... | raises $g_Y$ by | raises $g_y$ by |
|---|---|---|
| productivity $A$ | 1 point | 1 point |
| capital $K$ | 1/3 point | 1/3 point |
| labor $L$ | 2/3 point | $-1/3$ point (the same capital is spread over more workers) |
| capital and labor together | 1 point | 0 (constant returns to scale) |

Logs turn products into sums, so growth rates add, subtract and scale just as the variables multiply, divide and take powers.

**Check your understanding**

**1.** Islandia's total GDP grows at 3 percent a year and its population at 1 percent. How fast does income per person grow, by the rule and exactly?

**Answer**

Income per person is $y = Y/L$, so the ratio rule (8) gives $g_y = 3 - 1 = 2$ percent. Exactly, $1.03/1.01 - 1 \approx 1.98$ percent.

**2.** In Islandia, productivity grows at 1 percent a year and capital per person at 3 percent. How fast does income per person grow? Would an extra point of productivity growth or an extra point of capital-per-person growth raise it more?

**Answer**

By the per-person form of equation (10), $g_y = 1 + \tfrac{1}{3} \times 3 = 2$ percent. An extra point of productivity growth adds a full point; an extra point of capital-per-person growth adds only a third of a point.

**Recap**

- **Constant growth compounds:** $y_t = y_0(1+\bar{g})^t$, so the level rises by more every year and its path bends upward ([Fig. 3](#fig-3-population-over-time)).
- **Small gaps in growth become big gaps in income:** over 100 years, 2 percent growth multiplies income by about 7, and 3 percent by about 19 (the diverging countries of [Fig. 6](#fig-6-per-capita-gdp-since-1870)).
- **On a ratio scale, constant growth is a straight line** whose slope is about the growth rate, and a variable doubles about every $70/g$ years ([Fig. 4](#fig-4-population-over-time-revisited)), as U.S. income shows in Fig. 5.
- **The average annual growth rate** $(y_t/y_0)^{1/t} - 1$ is a geometric mean of the yearly growth factors, and depends only on the end points.
- **Growth rules:** growth rates add for products, subtract for ratios and scale for powers, so $g_y = g_Y - g_L$ and $g_y = g_A + \tfrac{1}{3}g_k$ (the U.S. data of Fig. 9 in [Rules for growth rates](#rules-for-growth-rates)).

## Model in code

The growth tools of this chapter are ready to use in [pymacro102](https://quarcs-lab.github.io/pymacro102/), the Python library of this book. You do not
have to write its functions, and you do not have to read them. This chapter only calls them, and it says in a
sentence or two what each one does.

The first time that a function appears, its name is a link to its own page in the documentation. There you find
all its options, with examples and live graphs. Read the page when you want to do more than the chapter does, and then come back.

### Setup

Run this cell once, before anything else. It installs the library and loads it with the short name `pm`.

```python
%pip install -q "git+https://github.com/quarcs-lab/pymacro102@da913d0ebaf4a6d0906b6f71d6a6af66a7dc2011"

import numpy as np              # numbers, and the logarithm np.log
import pandas as pd             # data tables
import pymacro102 as pm         # the models, the data and the figures of this book
```

### Type the model

Python can read the growth rule almost as we write it on paper. The function [`pm.learn.growth`](https://quarcs-lab.github.io/pymacro102/reference/learn-growth.html)
takes the model as text: first the numbers of Islandia, and then the equations. We write equation (1) as a change, because
$y_{t+1} = y_t(1+\bar{g})$ and $\Delta y = \bar{g}\,y$ say the same. A space means "times", and `Δ` means "change". The command
[`check`](https://quarcs-lab.github.io/pymacro102/reference/command-check.html) then compares your equations with the ones of the book.

```python
islandia = pm.learn.growth("""
g  = 0.02                       # growth rate
y0 = 6                          # income per person in year 0

Δy       = g y                  # equation (1): the increase in one year
t_double = ln(2) / ln(1 + g)    # equation (4): the doubling time
""")
islandia.check()
```

**Saved notebook output**

```text
✓ Δy = 0.12. Your equation is right, also with other numbers.
✓ t_double = 35. Your equation is right, also with other numbers.
```

The command [`steps`](https://quarcs-lab.github.io/pymacro102/reference/command-steps.html) puts the numbers into your equations, one line for each.

```python
islandia.steps()
```

**Saved notebook output**

```text
Δy = g y = 0.02 × 6 = 0.12                                 # equation (1): the increase in one year
t_double = ln(2) / ln(1 + g) = ln(2) / ln(1 + 0.02) = 35   # equation (4): the doubling time
```

**Your turn.** Replace the formula of `t_double` with the Rule of 70, `0.7 / g`, and run both cells again. What does `check` tell you?

### The model in one line

You do not need to type the equations every time. The function [`pm.growth`](https://quarcs-lab.github.io/pymacro102/reference/growth.html) opens the same model in one
line, with the values of Islandia. The command [`table`](https://quarcs-lab.github.io/pymacro102/reference/command-table.html) shows all its numbers. The last two rows are
the exact doubling time, equation (4), and the Rule of 70, equation (5).

```python
pm.growth().table()
```

**Saved notebook output**

Table: Islandia

| Symbol | Meaning | Value |
| --- | --- | --- |
| g | growth rate | 0.02 |
| y | income per person | 6 |
| Δy | increase in one year | 0.12 |
| t\_double | doubling time (years) | 35 |
| t\_70 | doubling time by the Rule of 70 (years) | 35 |

To change a number, write it in the parentheses, such as `pm.growth(g=0.03)`. To take a single number, write its
letter in square brackets, such as `pm.growth(g=0.03)["t_double"]`.

### Checking the key results

The formulas came from algebra. Now we check them with numbers, one Key result at a time.

**Check 1: compounding.** We follow the population of Fig. 3, 6 billion people growing at 2 percent, and
compare compound growth, equation (2), with simple growth, which adds the same 2 percent of the *starting*
value every year. The command [`simulate`](https://quarcs-lab.github.io/pymacro102/reference/command-simulate.html) applies equation (1) one year at a time, and `.data` gives
its numbers.

```python
population = pm.growth(y0=6, g=0.02).simulate(years=100).data["y"]
print("Year   compound growth, eq. (2)   simple growth")
for t in (1, 35, 70, 100):                                 # t is the year
    print(f"{t:4d}   {population[t]:14.2f} billion   {6 * (1 + 0.02 * t):5.2f} billion")
```

**Saved notebook output**

```text
Year   compound growth, eq. (2)   simple growth
   1             6.12 billion    6.12 billion
  35            12.00 billion   10.20 billion
  70            24.00 billion   14.40 billion
 100            43.47 billion   18.00 billion
```

After 35 years compound growth has doubled the population, and after 70 years quadrupled it. Simple growth
gets only to 1.7 and 2.4 times the start.

**Check 2: a straight line in logs.** Equation (3) says that the log of a constantly growing variable rises
by the same amount, $\ln(1+\bar{g})$, every year. The command `diff` subtracts each value from the next one.

```python
np.log(population).diff().loc[1:5].round(4)
```

**Saved notebook output**

```text
year
1    0.0198
2    0.0198
3    0.0198
4    0.0198
5    0.0198
Name: y, dtype: float64
```

The slope of equation (3) is $\ln 1.02 = 0.0198$, and this is the change in every year.

**Check 3: the Rule of 70.** We compare the exact doubling time, equation (4), with the Rule of 70, equation (5), at four
growth rates. Then we confirm that the population really is twice as large after one exact doubling time.

```python
pm.growth().table("t_double", "t_70", g=[0.01, 0.02, 0.03, 0.07])
```

**Saved notebook output**

Table: Islandia, with several values of g

| g (growth rate) | t\_double (doubling time (years)) | t\_70 (doubling time by the Rule of 70 (years)) |
| --- | --- | --- |
| 0.01 | 69.66 | 70.00 |
| 0.02 | 35.00 | 35.00 |
| 0.03 | 23.45 | 23.33 |
| 0.07 | 10.24 | 10.00 |

```python
t_double = pm.growth(g=0.02)["t_double"]
print(f"At 2%, after {t_double:.2f} years: {6 * 1.02 ** t_double:.3f} billion")        # equation (2)
```

**Saved notebook output**

```text
At 2%, after 35.00 years: 12.000 billion
```

The Rule of 70 is within half a year of the exact answer at these growth rates. In relative terms its error
grows once growth rates go well beyond a few percent: at 7 percent it is off by more than 2 percent.

**Check 4: the average annual growth rate.** Equation (6) must undo equation (2), the log version of step 4 must
agree with it, and the geometric mean of step 5 must give the right answer where the plain average does not. Equation (6) needs only
two values and the years between them, so we write it as plain arithmetic. In Python, `**` means "to the power of".

```python
first, last, years = 6, population[100], 100
print(f"Equation (6) gives back:                {(last / first) ** (1 / years) - 1:.4f}")
print(f"Log version, exp(slope) - 1:            {np.exp((np.log(last) - np.log(first)) / years) - 1:.4f}")
print(f"Up 10% then down 10%, two years:        {(1.10 * 0.90) ** (1 / 2) - 1:.4f}   (not 0)")
higher = (1.01 * last / first) ** (1 / years) - 1          # the last value is 1 percent larger
print(f"Final value 1% higher: the growth rate rises by {100 * (higher - 0.02):.4f} percentage points")
```

**Saved notebook output**

```text
Equation (6) gives back:                0.0200
Log version, exp(slope) - 1:            0.0200
Up 10% then down 10%, two years:        -0.0050   (not 0)
Final value 1% higher: the growth rate rises by 0.0101 percentage points
```

**Check 5: the growth rules.** We take the U.S. growth rates of Fig. 9, 1.9 percent for GDP per person and
1.4 percent for the population, and compare each rule with the exact growth over one year.

```python
gy, gL = 0.019, 0.014                  # growth of GDP per person and of the population
y1, L1 = 1 + gy, 1 + gL                # both start at 1, and these are the values one year later
print(f"Product  y x L:    rule (7) {gy + gL:.5f}   exact {y1 * L1 - 1:.5f}")
print(f"Ratio    y / L:    rule (8) {gy - gL:.5f}   exact {y1 / L1 - 1:.5f}")
print(f"Power    y^(1/3):  rule (9) {gy / 3:.5f}   exact {y1 ** (1 / 3) - 1:.5f}")
print(f"Power    L^(-2):   rule (9) {-2 * gL:.5f}   exact {L1 ** -2 - 1:.5f}")
print(f"In logs the product rule is exact: {np.log(y1 * L1):.5f} = {np.log(y1) + np.log(L1):.5f}")
```

**Saved notebook output**

```text
Product  y x L:    rule (7) 0.03300   exact 0.03327
Ratio    y / L:    rule (8) 0.00500   exact 0.00493
Power    y^(1/3):  rule (9) 0.00633   exact 0.00629
Power    L^(-2):   rule (9) -0.02800   exact -0.02742
In logs the product rule is exact: 0.03272 = 0.03272
```

Each rule misses the exact answer by less than a tenth of a percentage point (the cross term, here
$0.019 \times 0.014 \approx 0.0003$ for the product), and in logs the product rule holds exactly. The **Your turn** after Fig. 9 checks equation (10) in the same way.

## Growth over the very long run

Sustained growth is a recent event in human history. We start with two thousand years of income data and then zoom in on the United States.

**Explore the long record.** Open the [GMD Snapshots](https://quarcs-lab.github.io/macro102-site/apps/gmd-snapshots.html#c=GBR,NLD,USA&y=1790-2031&p=gdppc) to follow real GDP per capita in the United Kingdom, the Netherlands and the United States since 1790, or any other country.

### Fig. 1: Economic growth over the very long run

**Goal.** See how recent sustained growth is.

The figure shows GDP per person over the last 2,000 years for six countries, in dollars of 2022. About 650 of these dollars
(500 dollars at 2011 prices) is roughly the level at which people can barely survive.

The function [`pm.facts.income_per_person`](https://quarcs-lab.github.io/pymacro102/facts/income_per_person.html) has GDP per person of 166 countries, from the Maddison Project. You
write the countries in a list, and `start=` is the first year. The command [`plot`](https://quarcs-lab.github.io/pymacro102/reference/command-plot.html) draws them.

```python
six = ["United States", "Japan", "United Kingdom", "Argentina", "China", "Ghana"]
pm.facts.income_per_person(six, start=1).plot()
```

![Income per person in six countries from year 1 to 2022: almost flat for 1,800 years, then a steep rise with large gaps between countries.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch03/ch03-fig01-income-per-person-over-two-thousand-years.webp)

Static view: Income per person. 6 countries, 1 to 2022. The United States: from \$1,097 to \$75,457. Japan: from \$1,226 to \$49,376. The United Kingdom: from \$1,484 to \$49,550. Income is measured as GDP per person. Alone, the United States has other numbers here, from U.S. Bureau of Economic Analysis, through FRED, and before 1929 Maddison Project Database 2023 (Bolt and van Zanden 2024), CC BY 4.0. Numbers before 1800 are rough estimates, for a few years far apart. Which countries came closer to each other, and when? With form="log", a steeper line is faster growth. Horizontal axis: Year. Vertical axis: Income per person (US dollars of 2022). Lines: United States, Japan, United Kingdom, Argentina, China, and Ghana. On the [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch03-an-overview-of-long-run-economic-growth.html#fig.-1-economic-growth-over-the-very-long-run) this graph is live: it shows the numbers when you point at a line.

**Sources.** Data: [Maddison Project Database 2023, GDP per capita (`gdppc`) and population, Groningen Growth and Development Centre](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023)
(Bolt and van Zanden 2024, [doi:10.34894/INZBF2](https://doi.org/10.34894/INZBF2));
for the earliest years of the textbook's six countries, Angus Maddison's own estimates, the
[Maddison Database 2010](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-database-2010).
Prepared files: [`data/ch03/fig3-1.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch03/fig3-1.csv) and [`data/ch03/maddison_longrun.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch03/maddison_longrun.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch03/README.md)).
Chart: inspired by Fig. 3.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

Very few countries have an estimate for the year 1: for most of them the data begin in 1820, 1870 or
1950. A line that starts late means *no data*, not *no income*.

**What to notice.**

- For almost all of history, GDP per person stayed between 1 and 3 times the subsistence level, in every
  country: between about 650 and 2,000 dollars (only the United Kingdom had pulled a little higher by 1500–1700). Then, in the last two or three
  centuries, it shot up: the curve looks like a hockey stick.
- Growth started at different times: first in the United Kingdom and the United States, later in Japan and
  Argentina, and only in the last few decades in China. Ghana's rise is much smaller.
- Write `start=1820` or `start=1900` to stretch out the modern era, and add `form="log"` for the ratio scale, which
  separates the lines.
- Write `["Italy", "Egypt"]` in the parentheses to draw two of the few countries with an estimate for the year 1. Italy, the center of the
  Roman Empire, was then richer than any of the textbook's six countries, and Egypt was about as rich as China. Today
  Italy has about 62 percent of U.S. GDP per person and Egypt about 23 percent.

#### Key numbers: the Great Divergence

With `form="relative"`, the same function compares each country with the United States, in percent. With `year=`, it takes one year.

```python
pm.facts.income_per_person(six, form="relative", year=2022).table()
```

**Saved notebook output**

Table: Income per person, compared with the United States

| Country | 2022 |
| --- | --- |
| United States | 100.00 |
| United Kingdom | 65.67 |
| Japan | 65.43 |
| China | 32.89 |
| Argentina | 31.28 |
| Ghana | 7.25 |

6 countries. In 2022, the United States has the largest number, 100 percent, and Ghana the smallest, 7.3 percent. Income is measured as GDP per person.

United States = 100. Data: Maddison Project Database 2023 (Bolt and van Zanden 2024), CC BY 4.0

In 2022, Japan and the United Kingdom had about 2/3 of U.S. GDP per person, Argentina and China about
1/3, and Ghana about 1/14. Before 1700, incomes across countries probably differed by a factor of 2 or 3
at most. This widening of the gaps is called **the Great Divergence**.

**Your turn.** By what factor did GDP per person in Ghana rise between the year 1 and 2022? Compare it with
the factor for the United Kingdom, which is about 33.

**Hint**

`income = pm.facts.income_per_person(six, start=1).data` gives the numbers as a table with one column for each country.
Divide `income["Ghana"][2022]` by `income["Ghana"][1]`.

### Fig. 2: Per capita GDP in the United States

**Goal.** Look at modern growth in one country, year by year, then compare countries.

With the name of one country, the same function draws this country alone. For the United States alone it uses the official series of the
textbook figure: the national accounts of the Bureau of Economic Analysis (BEA) from 1929 to 2025, joined to Maddison's estimates before
1929. As soon as you add a country, every line, the U.S. one included, comes from the Maddison Project, so that all countries are
measured in the same way, in the same 2022 dollars.

```python
pm.facts.income_per_person("United States").plot()
```

![Income per person in the United States from 1870 to 2025, on a normal scale: it rises from about 4,600 to 82,600 dollars.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch03/ch03-fig02-income-per-person-in-the-united-states.webp)

Static view: Income per person in the United States. The United States: from \$4,634 to \$82,643, 1870 to 2025. Income is measured as GDP per person. This graph has the official numbers of the United States. A graph with several countries has the ones of the Maddison database, which corrects for prices in another way. In 1900, income per person is \$7,756 in the first source and \$10,370 in the second one, so compare levels only inside one graph. When did income fall, and when did it grow fast? With form="log", a straight line is constant growth. Horizontal axis: Year. Vertical axis: Income per person (US dollars of 2022). On the [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch03-an-overview-of-long-run-economic-growth.html#fig.-2-per-capita-gdp-in-the-united-states) this graph is live: it shows the numbers when you point at a line.

**Sources.** Data: U.S. Bureau of Economic Analysis via FRED: [real GDP (`GDPCA`)](https://fred.stlouisfed.org/series/GDPCA), [population (`B230RC0A052NBEA`)](https://fred.stlouisfed.org/series/B230RC0A052NBEA)
and [GDP deflator (`A191RD3A086NBEA`)](https://fred.stlouisfed.org/series/A191RD3A086NBEA), from 1929;
before 1929 and for every other country: [Maddison Project Database 2023, GDP per capita (`gdppc`) and population, Groningen Growth and Development Centre](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023)
(Bolt and van Zanden 2024, [doi:10.34894/INZBF2](https://doi.org/10.34894/INZBF2))
(the textbook uses the Barro-Ursúa data before 1929).
Prepared files: [`data/ch03/fig3-2.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch03/fig3-2.csv) and [`data/ch03/maddison_world.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch03/maddison_world.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch03/README.md)).
Chart: inspired by Fig. 3.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- The curve gets steeper over time: each year, income rises by a larger *amount* than the year before.
- The *percentage* change, however, stays roughly the same, around 2 percent a year. The change in income is
  roughly proportional to its level, $y_{t+1} - y_t \approx \bar{g}\,y_t$. That is exactly what a constant growth rate means.
- Write `["United States", "Japan", "South Korea"]` to compare three countries. Korea's GDP per person was still below 2,000 dollars in 1960, and it passed
  Japan's in 2019. Gaps in the early data are real: many countries have estimates only every ten years or so before 1950.
- **Two sources, two levels.** Add any country, and the U.S. line switches to the Maddison estimate. In
  1870 it is about 6,200 dollars, a third more than the 4,634 dollars of the official series; by 2022 the two
  are about 3 percent apart. Both convert to 2022 dollars, but with different price indices: compare growth
  *within* a source, and levels across countries only within one source.

The official series gives the numbers behind the steep U.S. curve.

```python
us = pm.facts.income_per_person("United States").data["United States"]      # one value for each year
print(f"1870: ${us[1870]:,.0f}   2022: ${us[2022]:,.0f}   ratio: {us[2022] / us[1870]:.1f}")
print(f"1970: ${us[1970]:,.0f}   2000: ${us[2000]:,.0f}   ratio: {us[2000] / us[1970]:.1f}")
```

**Saved notebook output**

```text
1870: $4,634   2022: $77,942   ratio: 16.8
1970: $30,595   2000: $58,913   ratio: 1.9
```

GDP per person rose almost 17-fold between 1870 and 2022. Our 1870 value is about 10 percent higher than
the textbook's \$4,200, because we use the newer Maddison Project estimates for the years before 1929. In
the 30 years from 1970 to 2000, income almost doubled.

**Your turn.** Find the year in which U.S. GDP per person first passed \$40,000, and the year it first
passed \$80,000. How many years did it take to double? Then do the same for China in the Maddison data,
starting from \$4,000: how long did China take to double from \$4,000 to \$8,000?

**Hint**

`us[us > 40000].head(1)` shows the first year above \$40,000. Do the same for \$80,000. For China,
first take its numbers with `china = pm.facts.income_per_person("China").data["China"]`, then use `china[china > 4000].head(1)`.

## The mathematics of growth

Constant growth produces a curve that bends upward, which is hard to read. These figures show why, and how a ratio scale turns that curve into a straight line.

### Fig. 3: Population over time

**Goal.** See what constant growth looks like when we plot it.

Suppose the world population starts at $L_0 = 6$ billion and grows at a constant rate $\bar{n} = 2\%$ a year.
Each year the population is multiplied by $(1+\bar{n})$:

$$L_{t+1} = L_t\,(1+\bar{n})$$

This is equation (1) written for the population. Applying it year after year gives $L_t = L_0(1+\bar{n})^t$ (equation 2). The cell below checks this with a
loop: it multiplies by $1.02$ one hundred times and compares the result with the formula.

```python
L = 6.0
for year in range(100):                    # one hundred times
    L = L * (1 + 0.02)                     # equation (1), applied once per year
print(f"Year by year:  L_100 = {L:.2f} billion")
print(f"Formula (2):   L_100 = {6 * 1.02 ** 100:.2f} billion")
```

**Saved notebook output**

```text
Year by year:  L_100 = 43.47 billion
Formula (2):   L_100 = 43.47 billion
```

The graph of `pm.growth` draws the path of equation (2) for 100 years. Its axis says income per person, but the rule is the same
for every variable that grows at a constant rate. Here we read its numbers as billions of people. The dotted line is growth without
compounding, which adds the same number of people every year.

```python
pm.growth(y0=6, g=0.02).plot()
```

![A number that starts at 6 and grows by 2 percent a year for 100 years, next to the dotted line without compounding.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch03/ch03-fig03-constant-growth-of-the-population.webp)

Static view: Constant growth in Islandia. Income grows by 2 percent a year, so it doubles every 35 years. After 100 years, it is 43.5. Turn on the ratio scale. What shape does constant growth have there? Horizontal axis: Year. Vertical axis: Income per person, y. A dotted line shows growth without compounding. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch03-an-overview-of-long-run-economic-growth.html#fig.-3-population-over-time) has live sliders for g (growth rate) and y0 (income per person in year 0) and a switch to a ratio scale.

**Source.** Adapted from Fig. 3.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- At 2 percent a year, 6 billion people become 43.5 billion after a century, more than seven times as many.
  (This is only an illustration: demographers expect population growth to fall toward zero.)
- The curve bends upward, just like U.S. GDP per person in Fig. 2. A constant growth rate adds a larger
  amount each year, because it applies to a larger base.
- From this picture alone, it is hard to tell whether the growth rate is constant. Fig. 4 fixes that.

**Your turn.** Find the growth rate at which the population reaches about 18 billion, three times its
starting level, after 100 years. Then check your answer with equation (6).

**Hint**

You need $(1+\bar{n})^{100} = 3$. Try the slider for $g$ first; `(18 / 6) ** (1 / 100) - 1` gives the exact answer.

### Fig. 4: Population over time, revisited

**Goal.** Learn to read a **ratio scale**, on which constant growth is a straight line.

At 2 percent a year, the population doubles about every 35 years (Rule of 70: $70/2 = 35$). It goes from 6 to
12, 24 and 48 billion. On the vertical axis of a **ratio scale**, the distance from 6 to 12 is the same as from 12 to 24 and from 24 to 48: each step
doubles the one before. Equal distances then mean equal *percentage* changes, so a constant growth rate draws a
straight line.

The table shows the population at each doubling.

```python
pm.growth(y0=6, g=0.02).table("y", years=105, every=35)
```

**Saved notebook output**

Table: Islandia, 105 years

| Year | y (income per person) |
| --- | --- |
| 0 | 6.00 |
| 35 | 12.00 |
| 70 | 24.00 |
| 105 | 47.99 |

The table shows one year of 35. With every=1, it shows all of them.

This is the graph of Fig. 3 again. Look at it first as it is, and then turn on **Ratio scale** under the graph.

```python
pm.growth(y0=6, g=0.02).plot()
```

![The same growth of 2 percent a year as in Fig. 3, as the page shows it before the reader presses the switch Ratio scale.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch03/ch03-fig04-constant-growth-before-the-ratio-scale.webp)

Static view: Constant growth in Islandia. Income grows by 2 percent a year, so it doubles every 35 years. After 100 years, it is 43.5. Turn on the ratio scale. What shape does constant growth have there? Horizontal axis: Year. Vertical axis: Income per person, y. A dotted line shows growth without compounding. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch03-an-overview-of-long-run-economic-growth.html#fig.-4-population-over-time-revisited) has live sliders for g (growth rate) and y0 (income per person in year 0) and a switch to a ratio scale.

![The same growth on a ratio scale: constant growth is a straight line, and the line without compounding bends down.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch03/ch03-fig04-b-the-same-growth-on-a-ratio-scale.webp)

Second view, with the ratio scale turned on. The same growth on a ratio scale: constant growth is a straight line, and the line without compounding bends down.

**Source.** Adapted from Fig. 3.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- On the standard scale, the doublings of the table are equally spaced in time (one every 35 years), but the jumps between them get
  bigger, and the curve bends upward. On the ratio scale, the same doublings are equal steps up, and the curve is a straight line.
- The dotted line adds the same number of people every year. On the ratio scale it gets flatter and flatter, because the same number is a smaller
  and smaller percentage.
- A faster growth rate makes the line on the ratio scale steeper. On a ratio scale, **the slope is the growth rate**.
- The Rule of 70 is very close to the exact doubling time for growth rates of a few percent. The sentence above the graph gives the exact one.

**Your turn.** The textbook says that at 5 percent a year income doubles every 14 years. Use
`pm.growth` to compute the exact answer, and compare the two for a growth rate of 10 percent too.

**Hint**

`pm.growth(g=0.05)["t_double"]` and `pm.growth(g=0.10)["t_double"]`. The Rule of 70 gives $70/5$ and $70/10$. It becomes less
accurate as the growth rate rises. `pm.growth().plot("doubling time")` draws both for every growth rate.

### Fig. 5: U.S. per capita GDP on a ratio scale

**Goal.** Use the ratio scale to read the growth rate of real data.

Here are the data of Fig. 2 again, now on a ratio scale, with a dashed line that grows at a constant rate of 2 percent a year.
The line's level is chosen to fit the data as closely as possible (by least squares, in logarithms). You can
also write another country; its data then come from the Maddison Project, and the vertical axis adapts.

```python
pm.facts.income_per_person("United States", form="log").plot()
```

![Income per person in the United States since 1870 on a ratio scale, close to the dashed line of 2 percent growth a year.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch03/ch03-fig05-income-in-the-united-states-ratio-scale.webp)

Static view: Income per person in the United States. The United States: from \$4,634 to \$82,643, 1870 to 2025. Income is measured as GDP per person. This graph has the official numbers of the United States. A graph with several countries has the ones of the Maddison database, which corrects for prices in another way. In 1900, income per person is \$7,756 in the first source and \$10,370 in the second one, so compare levels only inside one graph. When did income fall, and when did it grow fast? A straight line is constant growth. Horizontal axis: Year. Vertical axis: US dollars of 2022, ratio scale. Lines: United States and growth of 2 percent a year. On the [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch03-an-overview-of-long-run-economic-growth.html#fig.-5-u.s.-per-capita-gdp-on-a-ratio-scale) this graph is live: it shows the numbers when you point at a line.

**Sources.** Data: U.S. Bureau of Economic Analysis via FRED: [real GDP (`GDPCA`)](https://fred.stlouisfed.org/series/GDPCA), [population (`B230RC0A052NBEA`)](https://fred.stlouisfed.org/series/B230RC0A052NBEA)
and [GDP deflator (`A191RD3A086NBEA`)](https://fred.stlouisfed.org/series/A191RD3A086NBEA), from 1929;
before 1929 and for every other country: [Maddison Project Database 2023, GDP per capita (`gdppc`) and population, Groningen Growth and Development Centre](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023)
(Bolt and van Zanden 2024, [doi:10.34894/INZBF2](https://doi.org/10.34894/INZBF2)).
The dashed constant-growth line is our own least-squares fit.
Prepared files: [`data/ch03/fig3-2.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch03/fig3-2.csv) and [`data/ch03/maddison_world.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch03/maddison_world.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch03/README.md)).
Chart: inspired by Fig. 3.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- The data stay close to a straight line with a slope of about 2 percent a year for more than 150 years.
  This is one of the most remarkable facts in macroeconomics.
- Look closely: before 1929 the data rise a little more slowly than the line, and from 1950 to 2005 a
  little faster. The Great Depression (early 1930s) and World War II (early 1940s) are the big wiggles.
- A growth rate far from 2 percent cannot fit the data at both ends. From the 4,634 dollars of 1870, growth of 1 percent a year leads to only about 21,700 dollars in
  2025, and growth of 3 percent to about 453,000. The data say 82,643 dollars.
- Write another country in the parentheses. Few follow a straight line as closely as the United States. South Korea's line is
  steep from the 1960s on, Argentina's flattens after 1975, and the Democratic Republic of the Congo's
  falls for decades. To see a country beside a line at its own average growth rate, draw
  `pm.growth(country="South Korea", start=1970).plot("data")`, which uses the Penn World Table.

#### Key numbers: calculating growth rates

The textbook applies the rule for computing growth rates, equation (6), to \$4,200 in 1870 and \$76,000 in 2022. We do the same with our
data, and for two shorter periods. With `form="growth"` and periods in round
brackets, `pm.facts.income_per_person` applies equation (6) to the data.

```python
print(f"Textbook numbers, 1870 to 2022: {(76000 / 4200) ** (1 / 152) - 1:.2%}")
periods = [(1870, 2025), (1870, 1929), (1950, 2005)]
pm.facts.income_per_person("United States", form="growth", year=periods).table()
```

**Saved notebook output**

```text
Textbook numbers, 1870 to 2022: 1.92%
```

Table: Growth of income per person in the United States

| Country | 1870 to 2025 | 1870 to 1929 | 1950 to 2005 |
| --- | --- | --- | --- |
| United States | 1.88 | 1.56 | 2.21 |

The United States: 1.9 percent from 1870 to 2025, 1.6 percent from 1870 to 1929, and 2.2 percent from 1950 to 2005. Income is measured as GDP per person.

Percent a year. Data: U.S. Bureau of Economic Analysis, through FRED, and before 1929 Maddison Project Database 2023 (Bolt and van Zanden 2024), CC BY 4.0

**Your turn.** Compute the average growth rate of U.S. GDP per person from the year you were born to 2025.
Is it higher or lower than the long-run average? Then compute South Korea's average growth rate from 1960
to 2022 in the Maddison data.

**Hint**

Use `pm.facts.income_per_person("United States", form="growth", year=(YEAR, 2025)).table()` with your birth year in place of `YEAR`.
For Korea, write `"South Korea"` and `year=(1960, 2022)`. It is close to 5.4 percent a year.

## Growth across countries

Now we compare countries: their growth paths since 1870, and the link between how rich a country was and how fast it grew afterward.

**Explore any country.** Open the [PWT Snapshots](https://quarcs-lab.github.io/macro102-site/apps/pwt-snapshots.html#c=JPN,CHN,IND,BRA,NGA&p=gdp) to compare GDP per capita in Japan, China, India, Brazil and Nigeria since 1950, or any other country.

### Fig. 6: Per capita GDP since 1870

**Goal.** Compare the growth paths of several countries on a ratio scale.

The textbook plots one value per decade, to smooth out short-run ups and downs. Our graph has every
available year, so you can see what the smoothing hides. We add India, which
the textbook discusses but does not draw, and you can write any other country of the Maddison Project in the list.

```python
seven = ["United States", "United Kingdom", "Japan", "Argentina", "South Africa", "China", "India"]
pm.facts.income_per_person(seven, form="log").plot()
```

![Income per person in seven countries since 1870 on a ratio scale: Japan catches up after 1950, and China and India rise fast after about 1980.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch03/ch03-fig06-income-per-person-since-1870.webp)

Static view: Income per person. 7 countries, 1870 to 2022. The United States: from \$6,197 to \$75,459. The United Kingdom: from \$7,520 to \$49,551. Japan: from \$2,038 to \$49,373. Income is measured as GDP per person. Alone, the United States has other numbers here, from U.S. Bureau of Economic Analysis, through FRED, and before 1929 Maddison Project Database 2023 (Bolt and van Zanden 2024), CC BY 4.0. Which countries came closer to each other, and when? A steeper line is faster growth. Horizontal axis: Year. Vertical axis: US dollars of 2022, ratio scale. Lines: United States, United Kingdom, Japan, Argentina, South Africa, China, and India. On the [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch03-an-overview-of-long-run-economic-growth.html#fig.-6-per-capita-gdp-since-1870) this graph is live: it shows the numbers when you point at a line.

**Sources.** Data: [Maddison Project Database 2023, GDP per capita (`gdppc`) and population, Groningen Growth and Development Centre](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023)
(Bolt and van Zanden 2024, [doi:10.34894/INZBF2](https://doi.org/10.34894/INZBF2)), converted to 2022 dollars with the
[U.S. Bureau of Economic Analysis GDP deflator (`A191RD3A086NBEA`)](https://fred.stlouisfed.org/series/A191RD3A086NBEA), via FRED.
Prepared files: [`data/ch03/fig3-6.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch03/fig3-6.csv) and [`data/ch03/maddison_world.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch03/maddison_world.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch03/README.md)).
Chart: inspired by Fig. 3.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- The United Kingdom was the richest country in 1870, but grew more slowly than the United States and fell
  behind it between 1890 and 1900. In the yearly data, the two lines cross several times in these years. Since 1950 the two lines are roughly parallel: they grow at about the same rate.
- Japan grew very fast after World War II and caught up with the United Kingdom. This catch-up is called
  **convergence**.
- Argentina grew well until about 1980 and slowly since. China and India took off only in the last decades.
- Add `by="decade"` in the parentheses to draw one average for each ten years, close to the smooth lines of the textbook.
- Write `["Germany", "South Korea"]` in the parentheses. Germany's two world wars show up as deep dips in the annual data. Korea went
  from 7 percent of U.S. GDP per person in 1950 to 71 percent in 2022, even faster catch-up than Japan's.

#### Key numbers: growth spurts and relative incomes

We measure three growth spurts with equation (6), and then compare all seven countries with the United States in 2019.

```python
for country, period in [("Japan", (1950, 1990)), ("China", (1978, 2022)), ("India", (1990, 2019))]:
    growth = pm.facts.income_per_person(country, form="growth", year=period).data.iloc[0, 0]
    print(f"{country}, {period[0]} to {period[1]}: {growth:.1f}% a year")
```

**Saved notebook output**

```text
Japan, 1950 to 1990: 5.9% a year
China, 1978 to 2022: 5.6% a year
India, 1990 to 2019: 4.4% a year
```

```python
pm.facts.income_per_person(seven, form="relative", year=2019).table()
```

**Saved notebook output**

Table: Income per person, compared with the United States

| Country | 2019 |
| --- | --- |
| United States | 100.00 |
| United Kingdom | 69.26 |
| Japan | 67.88 |
| Argentina | 31.72 |
| China | 29.89 |
| South Africa | 20.79 |
| India | 12.92 |

7 countries. In 2019, the United States has the largest number, 100 percent, and India the smallest, 12.9 percent. Income is measured as GDP per person.

United States = 100. Data: Maddison Project Database 2023 (Bolt and van Zanden 2024), CC BY 4.0

Japan grew by almost 6 percent a year from 1950 to 1990, as the textbook says. In these data China grew by
about 5.6 percent a year after 1978 and India by about 4.4 percent after 1990, a bit less than the textbook
reports: the Maddison Project has revised its estimates for both countries. In 2019, China had about 30
percent of U.S. GDP per person and India about 13 percent. On a ratio scale, a gap that *looks* small can be
large: check the numbers on the vertical axis.

**Your turn.** In which decade did Japan's GDP per person pass that of the United Kingdom? Find it in the
chart, then check it in the numbers.

**Hint**

Take the numbers with `paths = pm.facts.income_per_person(seven).data`. Then
`paths[paths["Japan"] > paths["United Kingdom"]].head(1)` shows the first year in which Japan was ahead.

### Fig. 7: Levels and growth rates of per capita GDP

**Goal.** Look at growth in more than 100 countries at once.

This figure uses the Penn World Table, which has GDP per person for many countries since 1950. First, a quick look at the poorest countries in 2023. The function
[`pm.data`](https://quarcs-lab.github.io/pymacro102/reference/data.html) opens the tables behind the figures, and the table `"growth"` has GDP per person.

```python
panel = pm.data("growth")
panel[panel.year == 2023].nsmallest(5, "gdp_per_person")[["country", "gdp_per_person"]]
```

**Saved notebook output**

Table: GDP per person and the investment rate in 185 countries, by year, 1950 to 2023 (Chapter 5)

| Country | GDP per person (US dollars of 2021) |
| --- | --- |
| Venezuela | 159 |
| South Sudan | 727 |
| Yemen | 855 |
| Burundi | 991 |
| Democratic Republic of the Congo | 1,072 |

Data: Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015), CC BY 4.0

Look at the first row. Venezuela's GDP per person in 2023 appears to be about 0.2 percent of the U.S. level,
which is impossible. During Venezuela's hyperinflation the price data behind this number broke down. **Always look
at your data before using it.** The sample of the textbook has the 111 countries with data since 1960. We drop Venezuela and continue with 110 countries.

The function [`pm.facts.growth_and_income`](https://quarcs-lab.github.io/pymacro102/facts/growth_and_income.html) draws one point for each country: its average annual growth rate
from 1960 to 2023, equation (6), and its GDP per person in 2023. With `form="log"`, income is on a ratio scale. The function also
fits the best straight line through the points, and the list under the graph marks any country.

```python
pm.facts.growth_and_income(form="log", country="Bolivia").plot()
```

![Growth from 1960 to 2023 and income per person in 2023 in 110 countries, with the fitted line and Bolivia in blue.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch03/ch03-fig07-levels-and-growth-rates-of-income.webp)

Static view: Growth from 1960 to 2023 and income per person in 2023 in 110 countries. Where income per person in 2023 is twice as large, growth of income per person is on average 0.52 points higher (95 percent interval: 0.41 to 0.63). R² = 0.43. Bolivia: income per person in 2023 was \$9,597, growth of income per person was 2.75 percent, and the line says 1.99 percent. Which countries became rich by fast growth, and which ones fell behind? Horizontal axis: Income per person in 2023 (US dollars of 2021). Vertical axis: Growth of income per person (percent a year). The line is the best straight line through the points, with a band for its uncertainty. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch03-an-overview-of-long-run-economic-growth.html#fig.-7-levels-and-growth-rates-of-per-capita-gdp) has a list to find a country.

**Sources.** Data: [Penn World Table 11.0, real GDP at chained PPPs (`rgdpe`) and population (`pop`), Groningen Growth and Development Centre](https://www.rug.nl/ggdc/productivity/pwt/)
(Feenstra, Inklaar and Timmer 2015, [doi:10.34894/FABVLR](https://doi.org/10.34894/FABVLR)).
Prepared files: [`data/ch03/pwt_income.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch03/pwt_income.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch03/README.md)).
Chart: inspired by Fig. 3.7 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- From 1960 to 2023, growth rates range from about −1 to +6 percent a year. South Korea, China, Singapore,
  Botswana and Taiwan grew fastest; the Democratic Republic of the Congo, the Central African Republic,
  Madagascar and Niger got poorer.
- Most countries lie between 1 and 3 percent. The cloud tilts upward, but partly by construction: the
  horizontal axis shows income *today*, and fast growth is what made a country rich today.
- Write `start=2000` or `start=2010` in the parentheses: for these starting years the tilt disappears, and many poor countries grew as fast as
  rich ones or faster.

#### Key numbers: the power of compounding

```python
growth = pm.facts.growth_and_income(form="log").data["growth"]         # percent a year, 1960 to 2023
g = growth["Singapore"] / 100
print(f"Singapore grew {g:.1%} a year: it doubles every {pm.growth(g=g)['t_double']:.0f} years")
print(f"Over 63 years its income rose by a factor of {(1 + g) ** 63:.0f}")           # equation (2)
print(f"Madagascar: {growth['Madagascar']:.1f}% a year; Nicaragua: {growth['Nicaragua']:.1f}% a year")
```

**Saved notebook output**

```text
Singapore grew 5.9% a year: it doubles every 12 years
Over 63 years its income rose by a factor of 36
Madagascar: -0.2% a year; Nicaragua: 0.5% a year
```

**Your turn.** Find the countries whose GDP per person *fell* between 1960 and 2023. How many are there?

**Hint**

`growth[growth < 0]` keeps the countries with negative growth. `len(...)` counts them.

## Counting people, not countries

Weighting each country by its population changes the picture. This figure shows how many of the world's people live at each level of income.

### Fig. 8: The world's population by per capita GDP

**Goal.** Count people instead of countries.

In Fig. 7 China and Luxembourg each count as one dot. Here every person counts equally. For a given year,
we sort countries from poorest to richest and add up their populations. The chart shows the percentage of
the world's population that lives in countries with GDP per person at or below each level. Income is
measured in dollars of 2021 for every year, so that the curves can be compared.

The function [`pm.facts.population_by_income`](https://quarcs-lab.github.io/pymacro102/facts/population_by_income.html) draws one curve for each year of the list.
The circles mark Bolivia, and the list under the graph marks any other country.

```python
pm.facts.population_by_income(year=[1960, 2019]).plot()
```

![The share of people who live in countries up to each level of income, in 1960 and in 2019: the curve moves far to the right.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch03/ch03-fig08-people-by-income-of-their-country.webp)

Static view: How many people live in poor and in rich countries, 1960 and 2019. In 1960, half of the people lived in countries with \$1,322 per person or less. In 2019, half of the people lived in countries with \$13,675 per person or less. The share of people in countries below \$5,000: 71 percent in 1960 and 10 percent in 2019. In 1960, Bolivia had \$1,736 per person, and 57 percent of the people lived there or in poorer countries. In 2019, Bolivia had \$9,581 per person, and 43 percent of the people lived there or in poorer countries. Large steps are countries with many people, such as China and India. Horizontal axis: Average income in the country (US dollars, ratio scale). Vertical axis: People up to this income (percent). Lines: 1960 and 2019. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch03-an-overview-of-long-run-economic-growth.html#fig.-8-the-worlds-population-by-per-capita-gdp) has a list to find a country.

**Sources.** Data: [Penn World Table 11.0, real GDP at chained PPPs (`rgdpe`) and population (`pop`), Groningen Growth and Development Centre](https://www.rug.nl/ggdc/productivity/pwt/)
(Feenstra, Inklaar and Timmer 2015, [doi:10.34894/FABVLR](https://doi.org/10.34894/FABVLR)).
Prepared files: [`data/ch03/pwt_income.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch03/pwt_income.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch03/README.md)).
Chart: inspired by Fig. 3.8 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- The whole distribution moves to the right over time: most of the world's people are much richer than in 1960.
- The big vertical jumps are China and India, each with more than a billion people. Hover over them. Their
  fast growth since 1980 moved hundreds of millions of people across the poverty line of the Key numbers below.
- Write `year=[1960, 1990, 2010, 2019]` to see more years. The sentence above the graph has the share of people in countries below 5,000 dollars: it falls slowly until 1990 and then very fast.

#### Key numbers: fewer people in poverty

As a poverty line we take 5 percent of the U.S. level **in 2019**, which is about 3,400 dollars. We add up the people who live in
countries below this line, in 1960 and in 2019.

```python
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

**Saved notebook output**

```text
Share below the line in 1960: 68.7%
Share below the line in 2019: 8.5%
People below the line in 2019:                0.58 billion
... if the 1960 distribution had not changed: 4.70 billion
```

The textbook reports "2 out of 3" in 1960 and "less than 1 out of 12" in 2019. Our 110 countries give
about 69 and 8.5 percent. With the 1960 distribution, about 4.7 billion people would be below the line
today; in fact about 0.6 billion are.

**Your turn.** Repeat the poverty count with a higher line, 10 percent of the 2019 U.S. level. How many
people were below it in 1960 and in 2019?

**Hint**

Copy the cell above and replace `0.05` with `0.10` in its second line.

## Rules for growth rates

Last, three handy rules: the growth rate of a product is a sum, of a ratio a difference, and of a power a multiple. We check them with U.S. data.

### Fig. 9: U.S. population, GDP and per capita GDP

**Goal.** See the rules for growth rates at work.

Three rules make growth rates easy to work with (equations 7 to 9). If $x$ grows at rate $g_x$ and $y$ at rate $g_y$, then

- the product $z = x \times y$ grows at $g_x + g_y$;
- the ratio $z = x / y$ grows at $g_x - g_y$;
- the power $z = x^a$ grows at $a \times g_x$.

Total GDP is GDP per person times population, so its growth rate is the *sum* of the two growth rates. To
see this, the chart gives each series the value 100 in the first year, so all three lines start at the same point.
For the United States we use the official series of the textbook figure. For any other country, total GDP
comes from the GDP per person and the population of the Maddison Project.

The function [`pm.facts.output_and_population`](https://quarcs-lab.github.io/pymacro102/facts/output_and_population.html) draws the three series of one country.

```python
pm.facts.output_and_population("United States").plot()
```

![GDP, population, and GDP per person of the United States, with 1870 as 100: GDP grows much more than each of its two parts.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch03/ch03-fig09-gdp-population-and-gdp-per-person.webp)

Static view: GDP, population, and GDP per person in the United States. The United States, 1870 to 2025. GDP: from 100 in 1870 to 15,198.1 in 2025. GDP per person: from 100 in 1870 to 1,783.4 in 2025. Population: from 100 in 1870 to 852.3 in 2025. How much of the growth of GDP is only more people? Horizontal axis: Year. Vertical axis: 1870 = 100. Lines: GDP, GDP per person, and Population. On the [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch03-an-overview-of-long-run-economic-growth.html#fig.-9-u.s.-population-gdp-and-per-capita-gdp) this graph is live: it shows the numbers when you point at a line.

With `form="growth"` and a period, it gives the three growth rates of equation (6).

```python
pm.facts.output_and_population("United States", form="growth", year=(1870, 2025)).table()
```

**Saved notebook output**

Table: Growth of GDP, population, and GDP per person in the United States

| Index | 1870 to 2025 |
| --- | --- |
| GDP | 3.29 |
| GDP per person | 1.88 |
| Population | 1.39 |

GDP: 3.3 percent from 1870 to 2025. GDP per person: 1.9 percent from 1870 to 2025. Population: 1.4 percent from 1870 to 2025.

Percent a year. Data: U.S. Bureau of Economic Analysis, through FRED, and before 1929 Maddison Project Database 2023 (Bolt and van Zanden 2024), CC BY 4.0

**Sources.** Data: U.S. Bureau of Economic Analysis via FRED: [real GDP (`GDPCA`)](https://fred.stlouisfed.org/series/GDPCA), [population (`B230RC0A052NBEA`)](https://fred.stlouisfed.org/series/B230RC0A052NBEA)
and [GDP deflator (`A191RD3A086NBEA`)](https://fred.stlouisfed.org/series/A191RD3A086NBEA), from 1929;
before 1929 and for every other country: [Maddison Project Database 2023, GDP per capita (`gdppc`) and population, Groningen Growth and Development Centre](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023)
(Bolt and van Zanden 2024, [doi:10.34894/INZBF2](https://doi.org/10.34894/INZBF2))
(the textbook uses Angus Maddison's earlier historical statistics).
Prepared files: [`data/ch03/fig3-9.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch03/fig3-9.csv) and [`data/ch03/maddison_world.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch03/maddison_world.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch03/README.md)).
Chart: inspired by Fig. 3.9 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- From 1870 to 2025, total GDP grew 3.3 percent a year, per capita GDP 1.9 percent and population 1.4
  percent. The first number is (almost exactly) the sum of the other two.
- The sum is not exact because growth over a whole year compounds: $(1+g_Y) = (1+g_y)(1+g_L)$. For small rates
  the extra term $g_y \times g_L$ is tiny.
- Population growth has slowed to less than 1 percent a year since 1980, so growth in GDP per person now
  accounts for a larger part of GDP growth. Write a later starting year, such as `year=(1980, 2025)`, to see it.
- Write `"Niger"` in place of `"United States"`, with `year=(1950, 2022)` in the table: from 1950 to 2022 its GDP grew 2.9 percent a year, but its population grew 2.8 percent, so
  GDP per person barely changed. Fast GDP growth can hide stagnant living standards. Draw Japan with
  `start=2010`: its population has been shrinking since then.

#### Table 3.1: examples of growth-rate calculations

Suppose $x$ grows at 10 percent and $y$ at 3 percent a year. The rules give the growth rate of each
combination. The last column checks the rule by computing the actual one-year growth of $z$ with numbers.

```python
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

**Saved notebook output**

| Index | Case | Rule | Exact one-year growth |
| --- | --- | --- | --- |
| 0 | z = x × y | 0.1300 | 0.1330 |
| 1 | z = x / y | 0.0700 | 0.0680 |
| 2 | z = y / x | -0.0700 | -0.0636 |
| 3 | z = x² | 0.2000 | 0.2100 |
| 4 | z = y^(1/2) | 0.0150 | 0.0149 |
| 5 | z = x^(1/2) y^(-1/4) | 0.0425 | 0.0411 |

The rules are approximations, but very good ones when growth rates are small. (They hold exactly for
growth measured continuously, in logarithms.)

**Your turn.** The textbook's case study uses $Y = A K^{1/3} L^{2/3}$. Suppose $A$ grows at 1 percent, $K$ at 3
percent and $L$ at 1 percent a year. Use the rules to compute the growth rate of $Y$, then check it with
numbers as in the table.

**Hint**

The rules give $g_Y = g_A + \frac{1}{3}g_K + \frac{2}{3}g_L$. For the check, start from $A = K = L = 1$ and compute
$Y$ one year later.

## Concluding remarks

- Sustained growth in living standards is very recent. It began about 200 years ago and spread unevenly, which
  produced the **Great Divergence** in incomes across countries.
- A **growth rate** is a percentage change. Growing at a constant rate, a variable is multiplied by $1+\bar{g}$ each
  year, equation (1), so after $t$ years it equals $y_t = y_0(1+\bar{g})^t$, the constant growth rule, equation (2).
  Compounding makes the yearly increase grow, and small differences in growth rates become large gaps in levels.
- In logs, constant growth is a straight line, equation (3), so on a **ratio scale** the slope is the growth rate. A
  variable doubles in exactly $\ln 2/\ln(1+\bar{g})$ years, equation (4), or in about $70/g$ years, the **Rule of 70**,
  equation (5). U.S. GDP per person has grown at close to 2 percent a year for more than 150 years.
- The average annual growth rate between two years, equation (6), is the one constant rate that links the two end
  points: a geometric mean of the yearly growth factors.
- Growth rates differ a lot across countries, and small differences compound into huge income gaps. Counting people
  rather than countries, poverty has fallen dramatically, mainly because of growth in China and India.
- Growth rates of products are sums, of ratios are differences, and of powers are multiples, equations (7) to (9).
  Applied to the production function, they split output growth into productivity growth plus weighted input
  growth, equation (10).
- The next chapter builds a first model to explain why some countries are so much richer than others.

## Practice problems

These problems put the chapter's tools to work in three ways: **conceptual problems** apply the growth-rate
math to real cases, **data-based problems** send you back to the chapter's data to find patterns and facts, and
**modeling problems** use the chapter's interactive charts to answer policy questions. Each problem is labeled
Basic, Intermediate or Challenge: try it first, then open the Hint, and only then the Solution. The sliders and lists in
the modeling problems work on this page and in Colab (open the notebook with the badge at the top).

### Conceptual problems

**Problem 1 (Basic): China's plan to double its economy.** China's 13th Five-Year Plan (2016–2020) set out to
"ensure that China's 2010 GDP and per capita personal income double by 2020". Its table of targets has GDP
rising from 67.7 trillion yuan in 2015 to more than 92.7 trillion yuan in 2020
([13th Five-Year Plan, official English translation, Chapter 3 and Box 2](https://en.ndrc.gov.cn/policies/202105/P020210527785800103339.pdf)).

(a) What average annual growth rate does doubling GDP in the ten years from 2010 to 2020 require?

(b) What average annual growth rate do the plan's GDP numbers for 2015 and 2020 imply? If the goal was to be
met, what does that say about growth from 2010 to 2015?

(c) The goal also named income *per person*. In this chapter's Maddison data, China's population grew about
0.5 percent a year from 2010 to 2020. How fast must total GDP grow for GDP per person to double in ten years?

**Hint**

Doubling means $y_t/y_0 = 2$ with $t = 10$ in equation (6). In (b), the two five-year periods must together
multiply GDP by 2. In (c), GDP per person is GDP divided by the population, so the ratio rule, equation (8), applies.

**Your answer:**

**Solution**

**(a)** Put $y_{2020}/y_{2010} = 2$ and $t = 10$ into equation (6):

$$\bar{g} = 2^{1/10} - 1 = 1.0718 - 1 = 0.0718.$$

Doubling in ten years takes growth of about **7.2 percent a year**. The Rule of 70, equation (5), agrees: at
7.2 percent a variable doubles in about $70/7.2 \approx 9.7$ years.

**(b)** Equation (6) with $t = 5$:

$$\bar{g} = \left(\frac{92.7}{67.7}\right)^{1/5} - 1 = 1.3693^{1/5} - 1 = 0.0649,$$

about **6.5 percent a year**, the "more than 6.5 percent" of the plan's table. That is slower than the 7.2 percent
of (a), so the first five years had to be faster. Call $g_1$ the growth rate of 2010–2015. The two periods
together must double GDP. Taking the fifth root of both sides of that condition, and then dividing by 1.0649:

$$(1+g_1)^5 \times 1.0649^5 = 2 \quad\Longrightarrow\quad (1+g_1) \times 1.0649 = 2^{1/5}
\quad\Longrightarrow\quad 1+g_1 = \frac{1.1487}{1.0649} = 1.0787.$$

The plan's 6.5 percent was enough only if GDP had grown about **7.9 percent a year** from 2010 to 2015.

**(c)** GDP per person is $y = Y/L$, so the ratio rule, equation (8), gives $g_y = g_Y - g_L$, or $g_Y = g_y + g_L$.
With $g_y = 7.18$ percent from (a) and $g_L = 0.5$ percent:

$$g_Y \approx 7.18 + 0.5 = 7.68 \text{ percent}, \qquad \text{or exactly} \quad (1.0718)(1.005) - 1 = 0.0772.$$

Total GDP must grow about **7.7 percent a year**: over ten years it must rise by a factor of
$2 \times 1.005^{10} = 2.10$, not 2. A goal for income per person is harder to reach than the same goal for GDP
whenever the population grows.

**Problem 2 (Intermediate): Greece's slump, or why a fall needs a bigger rise.** Greece's debt crisis led to
a joint rescue by the European Union and the IMF in May 2010
([IMF press release, 9 May 2010](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr10187)). In this
chapter's data (`pm.facts.income_per_person("Greece")`, from the
[Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023)),
Greek GDP per person peaked in 2008 and then fell every year until 2013:

| Year | 2008 | 2013 | 2022 |
|---|---:|---:|---:|
| GDP per person (2022 dollars) | 37,296 | 28,816 | 32,621 |

(a) By what percentage did GDP per person fall from 2008 to 2013? By what percentage must it rise from its
2013 level to get back to the 2008 level? Show that after a fall by a fraction $x$, the rise needed is $x/(1-x)$.

(b) Use equation (6) to compute the average annual growth rate from 2008 to 2013, and from 2013 to 2022.

(c) If Greece kept growing at its 2013–2022 rate after 2022, in what year would GDP per person be back at its
2008 level? How many years of that growth did the slump of 2008–2013 undo?

**Hint**

(a) Write the 2013 level as $(1-x)$ times the 2008 level, and ask which factor takes it back. (c) The Model
overview shows that a variable growing at the rate $\bar{g}$ takes $t = \ln m/\ln(1+\bar{g})$ years to grow by a
factor $m$.

**Your answer:**

**Solution**

**(a)** The ratio of the two levels is $28{,}816/37{,}296 = 0.7726$, so GDP per person fell by
$1 - 0.7726 = 0.2274$, about **22.7 percent**. To get back, it must be multiplied by $37{,}296/28{,}816 = 1.2943$:
a rise of **29.4 percent**. In general, if $y_{2013} = (1-x)\,y_{2008}$, the factor back is $1/(1-x)$, and the rise is

$$\frac{1}{1-x} - 1 = \frac{1 - (1-x)}{1-x} = \frac{x}{1-x} = \frac{0.2274}{0.7726} = 0.294.$$

The rise is larger than the fall because it starts from a lower base.

**(b)** From 2008 to 2013, $0.7726^{1/5} - 1 = -0.0503$: GDP per person fell about **5.0 percent a year**. From 2013
to 2022, $(32{,}621/28{,}816)^{1/9} - 1 = 1.1320^{1/9} - 1 = 0.0139$, about **1.4 percent a year**.

**(c)** In 2022 Greece was still $1 - 32{,}621/37{,}296 = 12.5$ percent below its 2008 level. The factor still to go
is $m = 37{,}296/32{,}621 = 1.1433$, so

$$t = \frac{\ln 1.1433}{\ln 1.0139} = \frac{0.1339}{0.0138} = 9.7 \text{ years}.$$

At 1.4 percent a year, Greece gets back to its 2008 level around **2032**, 24 years after the peak. The slump undid
$\ln 1.2943/\ln 1.0139 = 18.7$ years of growth at that rate. Over 2008–2022 as a whole, equation (6) gives
$(32{,}621/37{,}296)^{1/14} - 1 = -0.95$ percent a year. A deep slump costs living standards for a long time,
because the recovery has to climb back from a lower base.

**Problem 3 (Challenge): How long until India catches up?** The World Bank estimates that India's real GDP
must grow 7.8 percent a year on average for 22 years to reach the country's goal of high-income status by 2047;
from 2000 to 2024, growth averaged 6.3 percent
([World Bank press release, 28 February 2025](https://www.worldbank.org/en/news/press-release/2025/02/28/india-accelerated-reforms-needed-to-speed-up-growth-and-achieve-high-income-status-by-2047)).

(a) Suppose India's population grows 1.05 percent a year, its rate from 2012 to 2022 in this chapter's Maddison
data. What growth rate of GDP per person does GDP growth of 7.8 percent give? By what factor do GDP and GDP per
person rise in 22 years?

(b) A poorer country P starts with the fraction $r_0 = y^P_0/y^R_0$ of the income per person of a richer country
R. P grows at the constant rate $\bar{g}_P$ and R at $\bar{g}_R$, with $\bar{g}_P > \bar{g}_R$. Derive the number of
years $t$ until P reaches the fraction $r^*$ of R's income. Then show that the income gap halves about every
$70/(g_P - g_R)$ years, with the growth rates in percent.

(c) In the Maddison data, India's GDP per person was 13.28 percent of the U.S. level in 2022, and U.S. GDP per
person grew 1.11 percent a year from 2000 to 2022. If the U.S. kept that pace, how many years would India need to
reach half the U.S. level with the growth rate of (a)? And with its own 2000–2022 rate of 4.83 percent? (Half the
U.S. level is our yardstick, not the World Bank's definition of high income.)

**Hint**

(b) Write equation (2) for both countries and divide the first by the second, so the starting levels become the
ratio $r_0$. Then take logs, as in the derivation of the doubling time, equation (4), and use $\ln(1+g) \approx g$.
(c) Start from $r_0 = 0.1328$ and aim for $r^* = 0.5$.

**Your answer:**

**Solution**

**(a)** The ratio rule, equation (8), gives $g_y \approx 7.8 - 1.05 = 6.75$ percent, or exactly
$1.078/1.0105 - 1 = 0.0668$, about **6.7 percent a year**. In 22 years GDP rises by a factor of $1.078^{22} = 5.22$
and GDP per person by $1.0668^{22} = 4.15$.

**(b)** Equation (2) for each country gives $y^P_t = y^P_0(1+\bar{g}_P)^t$ and $y^R_t = y^R_0(1+\bar{g}_R)^t$.
Dividing the first by the second:

$$\frac{y^P_t}{y^R_t} = r_0\left(\frac{1+\bar{g}_P}{1+\bar{g}_R}\right)^t.$$

Set the left-hand side equal to $r^*$, divide both sides by $r_0$, and take logs:

$$\ln\frac{r^*}{r_0} = t\left[\ln(1+\bar{g}_P) - \ln(1+\bar{g}_R)\right]
\quad\Longrightarrow\quad
t = \frac{\ln(r^*/r_0)}{\ln(1+\bar{g}_P) - \ln(1+\bar{g}_R)} \approx \frac{\ln(r^*/r_0)}{\bar{g}_P - \bar{g}_R}.$$

This is the ratio rule at work: relative income $y^P/y^R$ grows at about $\bar{g}_P - \bar{g}_R$, so it behaves like any
variable growing at that rate. Halving the gap means doubling the ratio, $r^*/r_0 = 2$, so
$t \approx \ln 2/(\bar{g}_P - \bar{g}_R) \approx 0.70/(\bar{g}_P - \bar{g}_R) = 70/(g_P - g_R)$ with the rates in percent.
If $\bar{g}_P \le \bar{g}_R$, the gap never closes.

**(c)** The ratio must rise by the factor $r^*/r_0 = 0.5/0.1328 = 3.77$, and $\ln 3.77 = 1.33$.

```python
r0 = 0.1328                                    # India relative to the U.S. in 2022 (Maddison)
for g_india in [1.078 / 1.0105 - 1, 0.0483]:
    years = np.log(0.5 / r0) / (np.log(1 + g_india) - np.log(1 + 0.0111))
    print(f"India growing {100 * g_india:.2f}% a year: half the U.S. level after {years:.1f} years, around {2022 + years:.0f}")
```

At 6.68 percent a year India reaches half the U.S. level after **24.7 years**, around 2047; at its 2000–2022 pace of
4.83 percent it takes **36.7 years**, until about 2059. The Rule-of-70 view gives the same picture: at a growth gap of
$6.68 - 1.11 = 5.57$ points the gap halves every $70/5.57 = 12.6$ years, and it must halve
$\log_2 3.77 = 1.9$ times. Faster growth by 1.85 points a year brings the date forward by 12 years.

### Data-based problems

**Problem 4 (Basic): The Great Divergence in one number.** The call `pm.facts.income_per_person("all")` has GDP per person
(2022 dollars) of 166 countries from the
[Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023).
Find the richest and the poorest country in 1870 and in 2022, and the ratio of their GDP per person. How many
countries have an estimate in each year, and how does that affect the comparison?

**Hint**

`.data` gives the numbers as a table, with one row for each year and one column for each country. `table.loc[1870].dropna()` keeps
one year and drops the countries without an estimate. `.max()` gives the largest value, `.idxmax()` its country, and `len(...)`
counts the countries. To compare like with like, you can keep in 2022 only the countries that also have a value in 1870.

**Solution**

For each year, keep its row, find the largest and the smallest GDP per person, and divide. Then repeat
2022 with the 1870 countries only.

```python
maddison = pm.facts.income_per_person("all").data
for year in [1870, 2022]:
    one_year = maddison.loc[year].dropna()
    print(f"{year}: {len(one_year)} countries; {one_year.idxmax()} {one_year.max():,.0f} / "
          f"{one_year.idxmin()} {one_year.min():,.0f} = {one_year.max() / one_year.min():.1f}")
in_1870 = maddison.loc[1870].dropna().index
same = maddison.loc[2022, in_1870]
print(f"2022, the same {len(same)} countries: {same.max() / same.min():.1f}")
```

In 1870 the richest country, the United Kingdom (7,520 dollars), was **9.1 times** as rich as the poorest, Nepal
(827 dollars). In 2022 Qatar (192,456 dollars) was **250 times** as rich as the Central African Republic (769 dollars).
But only 67 countries have an estimate for 1870, against 166 in 2022: in Sub-Saharan Africa only Liberia and South
Africa have one, and Qatar is an oil exporter with fewer than 3 million people. Among the same 67 countries, the ratio in 2022 is **108.9** (Norway against
Liberia). Either way, the gap between the richest and the poorest grew more than tenfold: that is the Great
Divergence.

**Problem 5 (Intermediate): Booms, busts and the average growth rate.** The series `us` of Fig. 2 holds U.S. GDP per
person (2022 dollars) from 1870 to 2025: from 1929 it comes from the
[Bureau of Economic Analysis, real GDP (`GDPCA`), via FRED](https://fred.stlouisfed.org/series/GDPCA) and the BEA's
population, and before 1929 from the
[Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023).

(a) Compute the growth rate of every year. Which five years saw the largest falls? Match them with the U.S.
recessions dated by the [NBER](https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions).

(b) For 1870–2025, 1870–1949 and 1950–2025, compare the plain average of the yearly growth rates with the average
annual growth rate of equation (6).

(c) In which period is the gap between the two averages larger? Compare the standard deviations of the yearly growth
rates, and explain.

**Hint**

`.pct_change()` gives the growth rate from each year to the next, and `.sort_values().head(5)` lists the five
smallest. For (c), recall step 5 of the derivation of equation (6): a rise of 10 percent followed by a fall of
10 percent.

**Solution**

Compute the yearly growth rates once, list the smallest, and then, for each period, compare their mean with
equation (6) applied to the first and the last year.

```python
yearly = us.pct_change().dropna()                     # the growth rate of each year, from 1871
print((100 * yearly.sort_values().head(5)).round(1))
for first, last in [(1870, 2025), (1870, 1949), (1950, 2025)]:
    rates = yearly.loc[first + 1:last]
    plain = 100 * rates.mean()
    eq6 = 100 * ((us[last] / us[first]) ** (1 / (last - first)) - 1)
    print(f"{first}-{last}: plain average {plain:.2f}%, equation (6) {eq6:.2f}%, "
          f"standard deviation {100 * rates.std():.1f}%")
```

**(a)** The five largest falls are 1932 (−13.5 percent), 1946 (−12.5), 1914 (−10.0), 1908 (−9.8) and 1930 (−9.5).
1930 and 1932 fall in the NBER's contraction of August 1929 to March 1933: the Great Depression. 1908 and 1914 fall in
the contractions of May 1907 to June 1908 and January 1913 to December 1914 (before 1929 these are estimates). 1946 is
the first year after World War II, when war production was cut back.

**(b)** From 1870 to 2025 the plain average is 1.99 percent and equation (6) gives 1.88 percent. For 1870–1949 the two
are 1.92 and 1.72 percent; for 1950–2025, 1.99 and 1.97 percent.

**(c)** The gap is about 0.2 points before 1950 and only 0.02 points after. The standard deviation of the yearly growth
rates was 6.3 percent before 1950 and 2.2 percent after: the early economy swung far more. A fall hurts more than an
equal rise helps ($1.10 \times 0.90 = 0.99$), so the plain average overstates growth, and more so the bigger the swings.
A handy rule is that the gap is about half the variance: $0.063^2/2 = 0.0020$, or 0.2 points. Use equation (6) for
growth over a period.

**Problem 6 (Intermediate): Argentina's century of relative decline.** Alan Taylor describes Argentina's economic
history as one of the most dramatic cases of divergence in modern times
([Taylor 2014, NBER Working Paper 19924](https://www.nber.org/papers/w19924)). Compare it in the data of the Maddison Project
with two other countries rich in land and settled by immigrants, Australia and Canada.

(a) Compute the GDP per person of Argentina, Australia and Canada relative to the United States in 1913 and in 2022.

(b) Compute the average annual growth rate of the four countries from 1913 to 2022.

(c) How rich would Argentina have been in 2022 if it had grown as fast as Australia since 1913? Compare this with its
actual level.

**Hint**

Use `pm.facts.income_per_person` with a list of the four countries, as in the Key numbers of Fig. 6. `form="relative"` gives (a), and
`form="growth"` gives (b). For (c), put the growth rate of Australia into equation (2).

**Solution**

Compare the four countries with the United States, then apply equation (6) and equation (2).

```python
four = ["Argentina", "Australia", "Canada", "United States"]
print(pm.facts.income_per_person(four, form="relative", year=[1913, 2022]).table())
print(pm.facts.income_per_person(four, form="growth", year=(1913, 2022)).table())
income = pm.facts.income_per_person(four).data
g_aus = (income["Australia"][2022] / income["Australia"][1913]) ** (1 / 109) - 1       # equation (6)
what_if = income["Argentina"][1913] * (1 + g_aus) ** 109                               # equation (2)
print(f"Argentina at Australia's rate: {what_if:,.0f} dollars, {what_if / income['Argentina'][2022]:.1f} times its actual level")
```

**(a)** In 1913 Argentina had 60 percent of U.S. GDP per person, Canada 70 percent and Australia 81 percent. In 2022
Argentina had 31 percent, while Canada had risen to 78 percent and Australia to 89 percent.

**(b)** From 1913 to 2022, GDP per person grew 1.02 percent a year in Argentina, 1.71 percent in Australia,
1.72 percent in Canada and 1.62 percent in the United States.

**(c)** At Australia's 1.71 percent, Argentina's 7,808 dollars of 1913 would have become about 49,400 dollars in 2022,
**2.1 times** its actual 23,600 dollars. A gap of 0.7 points a year looks small, but by the ratio rule it makes
Argentina's income relative to Australia's fall about 0.7 percent a year, which halves it in about $70/0.7 = 100$
years. That is what happened: Argentina had 74 percent of Australia's GDP per person in 1913 and 35 percent in 2022.

**Problem 7 (Challenge): A fairer test of catch-up.** Fig. 7 plots each country's growth against its income in
*2023*, and the chapter warns that its upward tilt is partly built in. Patel, Sandefur and Subramanian (2021) find that
poorer countries have been catching up with richer ones, slowly, since the mid-1990s
([Journal of Development Economics, doi:10.1016/j.jdeveco.2021.102687](https://doi.org/10.1016/j.jdeveco.2021.102687)).
Check this with the data of the [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/), for
the 110 countries of Fig. 7.

(a) Compute each country's average annual growth rate of GDP per person from 1960 to 2023, and from 2000 to 2023.

(b) For each period, compute the correlation of growth with the log of GDP per person relative to the United States
in the *starting* year, and with the log of relative GDP per person in 2023.

(c) What do the four correlations say about convergence? How many countries grew faster than the United States in
each period?

**Hint**

`pm.facts.growth_and_income(start=2000, income="first year").data` is a table with the columns `growth` and `income`, and its income is the
one of 2000. With `income="last year"`, it is the one of 2023. Then `table.growth.corr(np.log(table.income))` gives a correlation. For (c), ask why a
country that grew fast *must* end up rich, whatever its start.

**Solution**

For each starting year, take growth and the income of the first and of the last year, take logs and correlate. We do not need
to divide by the U.S. value: that only subtracts the same number from every log, and a correlation does not change.

```python
for start_year in [1960, 2000]:
    first = pm.facts.growth_and_income(start=start_year, income="first year").data
    last = pm.facts.growth_and_income(start=start_year, income="last year").data
    us_growth = first.growth["United States"]
    print(f"{start_year}-2023, {len(first)} countries: correlation with the start level "
          f"{first.growth.corr(np.log(first.income)):.2f}, with the 2023 level {last.growth.corr(np.log(last.income)):.2f}; "
          f"{(first.growth > us_growth).sum()} grew faster than the U.S. ({us_growth:.2f}%)")
```

**(a)–(b)** For 1960–2023 the correlation of growth with the starting level is −0.05, and with the 2023 level +0.66.
For 2000–2023 it is −0.34 with the starting level and −0.05 with the 2023 level.

**(c)** The +0.66 of Fig. 7's view is mostly built in: a country that grew fast became rich by 2023, whatever its
start. Against the *starting* level, 1960–2023 shows almost no relation: on average, poor countries in 1960 did not
grow faster than rich ones, so there was no catch-up across the world as a whole. Since 2000 the correlation is
negative, −0.34: poorer countries grew faster on average, as Patel, Sandefur and Subramanian find. It is still weak,
so catch-up is slow and many poor countries lag. From 1960, 64 of the 110 countries grew faster than the United States
(2.03 percent a year); from 2000, 85 did (the U.S. grew 1.32 percent a year).

### Modeling problems

**Problem 8 (Basic): Will the world's population double again?** The United Nations reports that the world
population reached 8 billion on 15 November 2022, twelve years after it passed 7 billion. It expects 9 billion in
about 15 years, around 2037, and a peak of about 10.3 billion in the mid-2080s
([United Nations, Global Issues: Population](https://www.un.org/en/global-issues/population)). Food and energy planners
want to know how soon the world will need twice as much as today. The graph below is the one of Fig. 4. It starts at 6 billion, but the doubling time does not depend on the starting level.

(a) What was the average annual growth rate of the world population from 7 to 8 billion? Set the slider close to it:
how many years would a doubling take at that rate?

(b) Do the same for the UN's path from 8 to 9 billion.

(c) What average growth rate takes the world from 8 billion in 2022 to 10.3 billion around 2085? Why can a constant
growth rate never produce a peak? What population in 2085 would a planner predict by extending the growth rate of (a)?

**Hint**

Use equation (6) with the two population levels and the number of years between them. The sentence above the graph then gives
the exact doubling time, equation (4). For (c), equation (1) says how much a population growing at
a constant $\bar{n}$ adds in a year.

```python
pm.growth(y0=6, g=0.016).plot()
```

![The same start of 6 with growth of 1.6 percent a year: after 100 years the number is 29.3, and it doubles every 43.7 years.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch03/ch03-problem08-growth-of-1-6-percent.webp)

Static view: Constant growth in Islandia. Income grows by 1.6 percent a year, so it doubles every 43.7 years. After 100 years, it is 29.3. Turn on the ratio scale. What shape does constant growth have there? Horizontal axis: Year. Vertical axis: Income per person, y. A dotted line shows growth without compounding. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch03-an-overview-of-long-run-economic-growth.html#modeling-problems) has live sliders for g (growth rate) and y0 (income per person in year 0) and a switch to a ratio scale.

**Source.** The model of Fig. 4 above, adapted from Fig. 3.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**Your answer:**

**Solution**

```python
paths = [("7 to 8 billion", 7, 8, 12), ("8 to 9 billion", 8, 9, 15), ("8 to 10.3 billion", 8, 10.3, 63)]
for name, low, high, years in paths:
    n = (high / low) ** (1 / years) - 1                     # equation (6)
    world = pm.growth(y0=low, g=n)
    print(f"{name}: n = {100 * n:.2f}% a year, doubling time {world['t_double']:.1f} years "
          f"(Rule of 70: {world['t_70']:.1f})")
print(f"8 billion at the 7-to-8 rate for 63 years: {8 * (8 / 7) ** (63 / 12):.1f} billion")
```

**(a)** Equation (6) gives $\bar{n} = (8/7)^{1/12} - 1 = 0.0112$, or **1.12 percent a year**. On the slider, 1.0 percent
gives a doubling time of 69.7 years and 1.2 percent gives 58.1 years. The exact doubling time is
$\ln 2/\ln(1+\bar{n}) = 12\ln 2/\ln(8/7) = 62.3$ years (Rule of 70: 62.6).

**(b)** From 8 to 9 billion in 15 years, $\bar{n} = (9/8)^{1/15} - 1 = 0.0079$, or **0.79 percent a year**. The slider at
0.80 percent shows 87.0 years; the exact doubling time is $15\ln 2/\ln(9/8) = 88.3$ years (Rule of 70: 88.8).

**(c)** From 8 to 10.3 billion in 63 years, $\bar{n} = (10.3/8)^{1/63} - 1 = 0.0040$, only **0.40 percent a year**, with a
doubling time of 172.8 years. But a constant growth rate can never produce a peak. By equation (1), a population
growing at a constant $\bar{n} > 0$ adds $\bar{n}L_t$ people every year, a positive amount that grows with $L_t$, so the
population rises forever. A peak needs a growth rate that falls to zero and then turns negative, which is what the UN
expects as birth rates keep falling. A planner who extended the 1.12 percent of 2010–2022 would predict
**16.1 billion** people in 2085, almost 6 billion more than the UN's peak. On the UN's projections, the world
population will not double again from 8 billion, so plans built on a constant growth rate would greatly overstate
future needs.

**Problem 9 (Intermediate): Fewer births, faster growth?** In 2022 a woman in Niger had about 6.1 children on
average, against 2.2 in Bangladesh, where the fertility rate has fallen from 6.8 in 1970
([World Bank, World Development Indicators, Fertility rate, total (`SP.DYN.TFRT.IN`)](https://data.worldbank.org/indicator/SP.DYN.TFRT.IN?locations=BD-NE)).
The cell below draws the growth rates of Fig. 9 for Niger from 1990 to 2022. Write another name, such as `"Ethiopia"`, `"Nigeria"` or
`"Pakistan"`, to see another country.

(a) Read the growth rates of total GDP, GDP per person and population from 1990 to 2022 in Niger and in
Bangladesh. At these rates, how many years does GDP per person take to double in each country?

(b) A policy adviser argues: "If Niger's population grew as slowly as Bangladesh's, while its GDP kept growing at the
same rate, its GDP per person would double within a generation." Use the ratio rule to check the claim.

(c) Population growth is also growth of the labor force. Use equation (10), keeping productivity growth $g_A$ and
capital growth $g_K$ unchanged, to show why the adviser is too optimistic. How fast would Niger's GDP per person then
grow, and how long would it take to double?

**Hint**

(b) Keep $g_Y$ fixed in $g_y = g_Y - g_L$. (c) Per person, equation (10) becomes $g_y = g_A + \tfrac{1}{3}(g_K - g_L)$,
as the Model overview shows. How much does $g_y$ change when $g_L$ falls by one point?

```python
pm.facts.output_and_population("Niger", form="growth", year=(1990, 2022)).plot()
```

![Three bars for Niger from 1990 to 2022: GDP grew by 4.1 percent a year, population by 3.6 percent, and GDP per person by only 0.5 percent.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch03/ch03-problem09-growth-of-gdp-and-population-in-niger.webp)

Static view: Growth of GDP, population, and GDP per person in Niger, 1990 to 2022. GDP: 4.1 percent from 1990 to 2022. Population: 3.6 percent from 1990 to 2022. GDP per person: 0.5 percent from 1990 to 2022. The number of people is the one of the Maddison database. For about 30 countries, such as Peru, Angola, and Oman, it differs by more than 8 percent from other sources. Is a large economy also a rich one? Vertical axis: Growth (percent a year). One bar for each quantity. On the [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch03-an-overview-of-long-run-economic-growth.html#modeling-problems) this graph is live: it shows the numbers when you point at a line.

**Source.** The chart of Fig. 9 above, with data from the [Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023)
(Bolt and van Zanden 2024), inspired by Fig. 3.9 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**Your answer:**

**Solution**

```python
for country_name in ["Niger", "Bangladesh"]:
    print(country_name, pm.facts.output_and_population(country_name, form="growth", year=(1990, 2022)).data.round(2))
gY, gL_niger, gL_bangladesh, gy_niger, gy_bangladesh = 0.0410, 0.0364, 0.0141, 0.0045, 0.0509
gy_rule = gY - gL_bangladesh                            # (b): ratio rule, GDP growth unchanged
gy_eq10 = gy_niger + (gL_niger - gL_bangladesh) / 3     # (c): equation (10), g_A and g_K unchanged
for name, rate in [("Niger", gy_niger), ("Bangladesh", gy_bangladesh), ("(b) ratio rule", gy_rule), ("(c) equation (10)", gy_eq10)]:
    print(f"{name}: GDP per person grows {100 * rate:.2f}% a year and doubles in {pm.growth(g=rate)['t_double']:.0f} years")
```

**(a)** From 1990 to 2022, Niger's GDP grew 4.10 percent a year, but its population grew 3.64 percent, so GDP per
person grew only 0.45 percent: it doubles in about **154 years**. Bangladesh's GDP grew 6.57 percent and its
population 1.41 percent, so GDP per person grew 5.09 percent and doubles in about **14 years**.

**(b)** With $g_Y = 4.10$ and $g_L = 1.41$ percent, the ratio rule gives $g_y = 4.10 - 1.41 = 2.69$ percent, which
doubles GDP per person in about **26 years**. On this arithmetic the adviser is right.

**(c)** But GDP growth would not stay the same. Population growth falls by $\Delta = 3.64 - 1.41 = 2.23$ points, so by
equation (10) labor adds $\tfrac{2}{3} \times 2.23 = 1.49$ points less to GDP growth. Per person,
$g_y = g_A + \tfrac{1}{3}(g_K - g_L)$ rises by only $\Delta/3 = 0.74$ points, to $0.45 + 0.74 = 1.19$ percent a year:
the same capital is spread over fewer people, but fewer workers also produce less. GDP per person then doubles in
about **58 years**, not 26. Slower population growth helps, but only a third as much as the adviser thinks. By the same
equation, Bangladesh's lower population growth explains only a small part of its 4.64-point lead over Niger in growth
per person; the rest must come from faster growth of productivity and of capital per person, the subject of
Chapters 4 to 6.

**Problem 10 (Challenge): Can poverty fall to 3 percent by 2030?** In 2013 the World Bank and the IMF's Development
Committee endorsed the goal of cutting the share of the world's people in extreme poverty to 3 percent by 2030
([IMF, Transcript of the Development Committee press briefing, 20 April 2013](https://www.imf.org/en/News/Articles/2015/09/28/04/54/tr042013a)).
The World Bank now counts people living on less than \$3 a day as extremely poor
([World Bank, Poverty overview](https://www.worldbank.org/en/topic/poverty/overview)). The Key numbers of Fig. 8 use a simpler
measure: the share of people who live in countries whose GDP per person is below 5 percent of the 2019 U.S. level,
about 3,400 dollars a year at 2021 prices.

(a) Compute the share of people below the line in 1990, 2010, 2019 and 2023 with the code of the Key numbers of Fig. 8. Then find these
shares in the graph below.

(b) A falling share has a negative growth rate. Compute its average annual growth rate from 1990 to 2019 with
equation (6). Derive a halving rule like the Rule of 70: about how many years does the share take to halve at that
pace? At the 1990–2019 pace, in what year would the share reach 3 percent?

(c) Repeat (b) for 2010–2023. Which projection do you trust more, and why? Hover over the steps of the chart: what
made the share fall so fast before 2010, and who is left below the line?

**Hint**

(b) Put $y_t = y_0/2$ into equation (2) and follow the steps that led to equation (4). For the 3 percent date, use
$t = \ln m/\ln(1+\bar{g})$ with $m = 0.03$ divided by the latest share. (c) `pm.facts.population_by_income(year=[2015, 2019, 2023]).data` lists the
countries, their incomes and their people; compare the shares of 2015 and 2019 too.

```python
pm.facts.population_by_income(year=[1990, 2010, 2019, 2023]).plot()
```

![The share of people up to each level of average income in 1990, 2010, 2019, and 2023: the large shift is the one after 1990.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch03/ch03-problem10-people-by-income-in-four-years.webp)

Static view: How many people live in poor and in rich countries, 1990, 2010, 2019, and 2023. In 1990, half of the people lived in countries with \$1,935 per person or less. In 2010, half of the people lived in countries with \$11,169 per person or less. In 2019, half of the people lived in countries with \$13,675 per person or less. In 2023, half of the people lived in countries with \$13,923 per person or less. The share of people in countries below \$5,000: 68 percent in 1990, 36 percent in 2010, 10 percent in 2019, and 14 percent in 2023. In 1990, Bolivia had \$2,540 per person, and 55 percent of the people lived there or in poorer countries. In 2010, Bolivia had \$5,940 per person, and 39 percent of the people lived there or in poorer countries. In 2019, Bolivia had \$9,581 per person, and 43 percent of the people lived there or in poorer countries. In 2023, Bolivia had \$9,597 per person, and 43 percent of the people lived there or in poorer countries. Large steps are countries with many people, such as China and India. Horizontal axis: Average income in the country (US dollars, ratio scale). Vertical axis: People up to this income (percent). Lines: 1990, 2010, 2019, and 2023. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch03-an-overview-of-long-run-economic-growth.html#modeling-problems) has a list to find a country.

**Source.** The chart of Fig. 8 above, with data from the [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/)
(Feenstra, Inklaar and Timmer 2015), inspired by Fig. 3.8 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**Your answer:**

**Solution**

```python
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

**(a)** The code gives 59.7 percent in 1990, 11.3 percent in 2010, 8.5 percent in 2019 and 7.8 percent in 2023. In the graph, these are
the heights of the four curves at about 3,400 dollars on the horizontal axis.

**(b)** Equation (6) gives $\bar{g} = (0.0854/0.5973)^{1/29} - 1 = -0.0649$: the share fell **6.49 percent a year**, a
percentage of itself, not percentage points. For the halving time, $(1+\bar{g})^t = 1/2$ gives

$$t_{\text{half}} = \frac{\ln(1/2)}{\ln(1+\bar{g})} = \frac{-\ln 2}{\ln(1+\bar{g})} \approx \frac{0.693}{|\bar{g}|} \approx \frac{70}{|g|},$$

with $g$ in percent, the Rule of 70 for a decline. At 6.49 percent it gives $70/6.49 = 10.8$ years; the exact value is
**10.3 years**. (For a decline the rule overstates the time a little, because $\ln(1+\bar{g})$ is more negative than
$\bar{g}$.) The share then reaches 3 percent $\ln(0.03/0.0854)/\ln(0.9351) = 15.6$ years after 2019, in **2035**; in
2030 it would still be 4.1 percent.

**(c)** From 2010 to 2023 the share fell only **2.78 percent a year**: it halves every 24.5 years, reaches 3 percent
only in **2057**, and would be 6.4 percent in 2030. The second projection is the better guide, and it says that on this
measure the 3 percent goal will be missed. A constant rate of decline fits these data badly, because the share falls in
steps: when a very populous country crosses the line, its whole population leaves the poor group at once. Hovering
shows China crossing the line in the 1990s and India in the 2000s (in these data, in 1996 and 2006), which took the share
from 60 percent in 1990 to 11 percent in 2010. That cannot happen again. The largest countries still below the line in
2023 are Ethiopia (129 million people), the Democratic Republic of the Congo (106 million), Uganda, Mozambique and
Madagascar. Their populations grow fast, which raises their share of the world's people: the share even rose from
8.2 percent in 2015 to 8.5 percent in 2019. Reaching the goal requires growth in these poorest, fast-growing countries.
