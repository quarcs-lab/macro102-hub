# 5. The Solow Growth Model

Source: [5. The Solow Growth Model](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html) · [Quarto source](https://github.com/quarcs-lab/macro102-site/blob/main/src/ch05-the-solow-growth-model.qmd). Faithful Markdown adaptation for reading and tutor knowledge uploads. Saved results are reproduced from the accompanying notebook; code is not executed by this document. Source book: Carlos Mendez, [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).

**Contents**

- [Learning goals](#learning-goals)
- [Model overview](#model-overview)
  - [The basic Solow model](#the-basic-solow-model)
  - [Adding population growth](#adding-population-growth)
- [Model in code](#model-in-code)
  - [Setup](#setup)
  - [Type the model](#type-the-model)
  - [The model in one line](#the-model-in-one-line)
  - [Checking the key results](#checking-the-key-results)
- [The Solow diagram and the steady state](#the-solow-diagram-and-the-steady-state)
  - [Fig. 1: The Solow diagram](#fig-1-the-solow-diagram)
  - [Fig. 2: The Solow diagram with output](#fig-2-the-solow-diagram-with-output)
- [Does the model fit the data?](#does-the-model-fit-the-data)
  - [Fig. 3: Explaining capital across countries](#fig-3-explaining-capital-across-countries)
- [Experiments: more investment, faster depreciation](#experiments-more-investment-faster-depreciation)
  - [Fig. 4: An increase in the investment rate](#fig-4-an-increase-in-the-investment-rate)
  - [Fig. 5: Output after an increase in the investment rate](#fig-5-output-after-an-increase-in-the-investment-rate)
  - [Fig. 6: A rise in the depreciation rate](#fig-6-a-rise-in-the-depreciation-rate)
  - [Fig. 7: Output after an increase in the depreciation rate](#fig-7-output-after-an-increase-in-the-depreciation-rate)
- [Transition dynamics in the data](#transition-dynamics-in-the-data)
  - [Fig. 8: Growth rates in the OECD](#fig-8-growth-rates-in-the-oecd)
  - [Fig. 9: Growth rates around the world](#fig-9-growth-rates-around-the-world)
  - [Fig. 10: Investment in South Korea and the Philippines](#fig-10-investment-in-south-korea-and-the-philippines)
- [Population growth](#population-growth)
  - [Fig. 11: The Solow diagram with population growth](#fig-11-the-solow-diagram-with-population-growth)
- [A disaster: the earthquake](#a-disaster-the-earthquake)
  - [Fig. 12: The Solow diagram after an earthquake](#fig-12-the-solow-diagram-after-an-earthquake)
  - [Fig. 13: Output per person after an earthquake](#fig-13-output-per-person-after-an-earthquake)
- [Concluding remarks](#concluding-remarks)
- [Practice problems](#practice-problems)
  - [Conceptual problems](#conceptual-problems)
  - [Data-based problems](#data-based-problems)
  - [Modeling problems](#modeling-problems)


![Mind map of Chapter 5: The Solow Growth Model](https://quarcs-lab.github.io/macro102-hub/ai/img/ch05/ch05-mind-map.webp)

Chapter mind map: Mind map of Chapter 5: The Solow Growth Model. The original overview image is reproduced locally.

[Open AI Notebook](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch05-the-solow-growth-model.ipynb) [Open Lecture Slides](https://quarcs-lab.github.io/macro102-site/slides/ch05/) [Open Video Overview](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-5) [Open AI Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-5) [Open Data Apps](https://quarcs-lab.github.io/macro102-site/apps/ch05-data-apps.html) [Open Model Apps](https://quarcs-lab.github.io/macro102-site/apps/ch05-model-apps.html) [Open Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch05.html) [Open AI Gemini Notebook](https://quarcs-lab.github.io/macro102-hub/tutors.html) [Open Japanese Podcast](https://quarcs-lab.github.io/macro102-site/podcasts/ja/study/chapter-05.html) [Open PWT Snapshots](https://quarcs-lab.github.io/macro102-site/apps/pwt-snapshots.html) [Open GMD Snapshots](https://quarcs-lab.github.io/macro102-site/apps/gmd-snapshots.html)

## Learning goals

The Solow model explains where an economy's capital stock comes from. By the end of this
chapter you will be able to:

- draw the **Solow diagram** and explain why an economy moves toward a **steady state**;
- derive the model's two key equations from its five assumptions, and solve them step by step for the
  steady-state levels of capital, output and consumption per person;
- read the **comparative statics** of the steady state as elasticities, and explain why productivity matters more than investment;
- derive how fast an economy grows on its way to the steady state, and how population growth changes the model;
- run **experiments**: a higher investment rate, a higher depreciation rate, faster population
  growth, or an earthquake that destroys capital;
- use the **principle of transition dynamics** to read cross-country data on growth and investment;
- type the model as equations in Python, run an experiment with one line of code, and draw real data with
  **pymacro102**, the Python library of this book.

## Model overview

Picture **Islandia**, a small imaginary island country. Its people make one all-purpose good. Each year they can eat it, or they can turn it into tools (boats, nets, workshops) that help them make more of the good next year. Tools do not last forever: every year some of them break or rot. Will Islandia keep getting richer just by building more tools? This section answers that question with the Solow model, and we follow Islandia through every step.

**The big idea**

**The question.** Where does an economy's capital come from, and can piling up capital make a country rich forever?

**The answer in one sentence.** Capital per person grows while new investment is larger than the capital that wears out, and it stops growing when the two are equal. That resting point is the **steady state**.

**What goes in and what comes out.** We choose the investment rate, the depreciation rate and productivity. The model gives back capital and output per person: in the steady state, and on the way there.

**Road map.**

1. [The basic Solow model](#the-basic-solow-model): the [assumptions](#assumptions), [solving the model](#solving-the-model) step by step, and [what the model predicts](#what-the-model-predicts).
2. [Adding population growth](#adding-population-growth): what changes when Islandia's population grows.
3. [Model in code](#model-in-code): the same equations in Python, checked with numbers. Every later section uses them in one line.

**Notation.** A bar over a letter marks a **parameter**: a number we choose from outside the model. Letters without a bar are **endogenous variables**: the model determines them. In the code we simply write `A`, `s`, `d` and `n`.

| Symbol | Meaning | Type |
|---|---|---|
| $Y_t, K_t, L_t$ | output, capital and workers in year $t$ | endogenous |
| $C_t, I_t$ | consumption and investment in year $t$ | endogenous |
| $y_t, k_t$ | output and capital **per person**, $Y_t/L_t$ and $K_t/L_t$ | endogenous |
| $\bar{A}$ | productivity | parameter |
| $\bar{s}$ | investment rate: the share of output that is invested | parameter |
| $\bar{d}$ | depreciation rate: the share of capital that wears out each year | parameter |
| $\bar{n}$ | population growth rate (second block only) | parameter |
| $\bar{K}_0, \bar{L}$ | starting capital and the size of the labor force | parameters |
| $k^*, y^*$ | a star marks the **steady state** | endogenous |
| $\Delta x_{t+1}$, $g_x$ | the change $x_{t+1}-x_t$, and the growth rate $\Delta x_{t+1}/x_t$ | notation |

### The basic Solow model

#### Assumptions

Islandia makes a single good, and time runs in years, $t = 0, 1, 2, \dots$ The model rests on five rules. Each holds in every year.

**1. Production.** Workers $L_t$ use tools, the capital $K_t$, to make output $Y_t$. They do it with the Cobb-Douglas production function of Chapter 4:

$$Y_t = \bar{A}K_t^{1/3}L_t^{2/3}.$$

The exponents add up to one. So if Islandia doubled both its tools and its workers, it would make exactly twice as much (**constant returns to scale**). The exponent $1/3$ on capital matches the share of GDP that is paid to capital.

**2. Using output.** Every unit of the good is either eaten or invested. Islandia has no government and does not trade with other countries:

$$C_t + I_t = Y_t.$$

This is a **resource constraint**. Move $C_t$ to the right-hand side and it reads $I_t = Y_t - C_t$: investment equals saving, the income that is not consumed.

**3. Capital accumulation.** Next year's tools are this year's tools, plus the new ones, minus those that break. A constant fraction $\bar{d}$ of the capital stock wears out each year:

$$K_{t+1} = K_t + I_t - \bar{d}K_t \quad\Longleftrightarrow\quad \Delta K_{t+1} = I_t - \bar{d}K_t,$$

where $\Delta K_{t+1} \equiv K_{t+1} - K_t$. Keep two words apart here. Capital is a **stock**: it is there at a point in time and carries over from year to year. Investment and depreciation are **flows**: they happen during a year and change the stock. Islandia starts with a given stock of tools, $\bar{K}_0$.

**4. Labor.** The number of workers never changes: $L_t = \bar{L}$. (We relax this in the second block.)

**5. Investment.** Islanders always invest the same share $\bar{s}$ of output, a number between 0 and 1, and eat the rest:

$$I_t = \bar{s}Y_t, \qquad\text{so that}\qquad C_t = (1-\bar{s})Y_t.$$

The equation for consumption is not a sixth rule. It follows from rules 2 and 5 together.

So there are five equations for five endogenous variables, $Y_t, K_t, L_t, C_t$ and $I_t$:

| Equation | Name | Parameters it uses |
|---|---|---|
| $Y_t = \bar{A}K_t^{1/3}L_t^{2/3}$ | production function | $\bar{A}$ |
| $C_t + I_t = Y_t$ | resource constraint | none |
| $\Delta K_{t+1} = I_t - \bar{d}K_t$ | capital accumulation | $\bar{d}$, and $\bar{K}_0$ to start |
| $L_t = \bar{L}$ | labor force | $\bar{L}$ |
| $I_t = \bar{s}Y_t$ | allocation of output | $\bar{s}$ |

Markets for labor and capital do not appear in the table, but they work in the background. As in Chapter 4, the wage equals the marginal product of labor, and the rental price of capital equals the marginal product of capital. The rental price returns below, when we compute the real interest rate.

Every year is a race between new tools and broken tools. The rest of the model follows from that race.

**Check your understanding**

**1.** Islandia invests 40 percent of its output. What share does it consume, and which two rules give you the answer?

**Answer**

It consumes 60 percent. Rule 5 says $I_t = 0.4\,Y_t$, and rule 2 says that what is not invested is consumed, so $C_t = (1-0.4)Y_t = 0.6\,Y_t$.

**2.** Which of these are stocks and which are flows: tools, new boats built this year, nets that rot this year?

**Answer**

The tools are a stock, $K_t$. The new boats are a flow (investment, $I_t$), and so are the rotten nets (depreciation, $\bar{d}K_t$). The two flows change the stock from one year to the next.

#### Solving the model

**Step 1: from totals to per-person terms.** Islanders care about their own living standards, not about the size of the whole island economy. So we work with output per person, $y_t \equiv Y_t/L_t$, and capital per person, $k_t \equiv K_t/L_t$. Divide the production function by $L_t$ and use the rules for exponents ([Appendix C.3](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.3-exponents-and-exponential-growth)):

$$y_t = \frac{\bar{A}K_t^{1/3}L_t^{2/3}}{L_t} = \bar{A}K_t^{1/3}L_t^{2/3-1} = \bar{A}K_t^{1/3}L_t^{-1/3} = \bar{A}\left(\frac{K_t}{L_t}\right)^{1/3} = \bar{A}k_t^{1/3}.$$

**In words**

What one islander produces depends only on how many tools that islander has. And tools show **diminishing returns**: the exponent $1/3$ is below one, so each extra tool adds less output than the one before. The first boat changes a fisher's life; the tenth adds little.

**Step 2: one equation for capital.** Put the investment rule $I_t = \bar{s}Y_t$ into the capital accumulation equation:

$$\underbrace{\Delta K_{t+1}}_{\text{change in capital}} = \underbrace{\bar{s}Y_t - \bar{d}K_t}_{\text{net investment}}.$$

**Net investment** is investment minus depreciation. Because the labor force is fixed, the change in capital per person is the change in total capital divided by $\bar{L}$: $\Delta k_{t+1} = (K_{t+1} - K_t)/\bar{L} = \Delta K_{t+1}/\bar{L}$. So we can divide every term by $\bar{L}$ and get the same equation in per-person terms. Five equations have now become two:

**Key result: the Solow model in two equations**

$$y_t = \bar{A}k_t^{1/3} \tag{1}$$

$$\Delta k_{t+1} = \bar{s}y_t - \bar{d}k_t {}\tag{2}$$

Equation (1) says how much each islander makes with the tools at hand. Equation (2) says how the tools per person change: investment adds $\bar{s}y_t$, depreciation removes $\bar{d}k_t$.

Putting (1) into (2) leaves a single equation that carries capital per person from one year to the next:

$$\Delta k_{t+1} = \bar{s}\bar{A}k_t^{1/3} - \bar{d}k_t.$$

This equation has no simple formula for $k_t$ in a given year. We can still learn a lot from it in three ways: draw its two terms on a chart (the **Solow diagram** of Fig. 1), find the level of capital at which it stops changing (next step), and simulate it year by year on a computer (Fig. 5).

**Step 3: the steady state.** The **steady state** $k^*$ is the level of capital at which net investment is zero, $\Delta k_{t+1} = 0$. New tools exactly replace the broken ones:

$$\bar{s}y^* = \bar{d}k^* \quad\Longrightarrow\quad \bar{s}\bar{A}(k^*)^{1/3} = \bar{d}k^*.$$

To solve for $k^*$, divide both sides by $\bar{d}$ and by $(k^*)^{1/3}$:

$$\frac{\bar{s}\bar{A}}{\bar{d}} = \frac{k^*}{(k^*)^{1/3}} = (k^*)^{2/3}.$$

Now raise both sides to the power $3/2$, because $\left((k^*)^{2/3}\right)^{3/2} = k^*$. This gives $k^* = (\bar{s}\bar{A}/\bar{d})^{3/2}$.

For output per person, put $k^*$ into the production function (1). The exponents multiply, $(3/2)\times(1/3) = 1/2$, and $\bar{A}\cdot\bar{A}^{1/2} = \bar{A}^{3/2}$:

$$y^* = \bar{A}(k^*)^{1/3} = \bar{A}\left(\frac{\bar{s}\bar{A}}{\bar{d}}\right)^{1/2} = \bar{A}\cdot\bar{A}^{1/2}\left(\frac{\bar{s}}{\bar{d}}\right)^{1/2} = \left(\frac{\bar{s}}{\bar{d}}\right)^{1/2}\bar{A}^{3/2}.$$

**Key result: the steady state**

$$k^* = \left(\frac{\bar{s}\bar{A}}{\bar{d}}\right)^{3/2} \tag{3}$$

$$y^* = \left(\frac{\bar{s}}{\bar{d}}\right)^{1/2}\bar{A}^{3/2} \tag{4}$$

Consumption per person is what is not invested, $c^* = (1-\bar{s})y^*$.

**Islandia in numbers.** With the values used throughout this notebook, $\bar{s} = 0.4$, $\bar{d} = 0.1$ and $\bar{A} = 1$, we get $\bar{s}\bar{A}/\bar{d} = 4$. So $k^* = 4^{3/2} = 8$, $y^* = 4^{1/2} = 2$ and $c^* = 0.6 \times 2 = 1.2$.

**In words: why Islandia settles down**

Suppose Islandia has few tools. Each new tool adds a lot of output, so investment is large, and the stock of tools grows. But as tools pile up, diminishing returns kick in. Each extra tool adds less output, and so less investment, than the one before. Each extra tool still adds the same amount $\bar{d}$ to depreciation, though. Sooner or later the broken tools catch up with the new ones, and accumulation stops at $k^*$.

The steady state also gives us four more results. Each one takes a single line of algebra, and each is used later in the notebook.

**Step 4: the capital-output ratio.** Divide both sides of the steady-state condition $\bar{s}y^* = \bar{d}k^*$ by $\bar{d}y^*$. Since $k/y = (K/L)/(Y/L) = K/Y$,

$$\frac{K^*}{Y^*} = \frac{k^*}{y^*} = \frac{\bar{s}}{\bar{d}}. \tag{5}$$

Productivity drops out of this ratio completely. Islandia, with $\bar{s} = 0.4$ and $\bar{d} = 0.1$, holds tools worth 4 years of output. Fig. 3 puts this prediction to the test with data.

**Step 5: how fast the economy grows on the way.** Divide equation (2) by $k_t$ to get the growth rate of capital per person, then use the production function:

$$g_{k,t} \equiv \frac{\Delta k_{t+1}}{k_t} = \bar{s}\frac{y_t}{k_t} - \bar{d} = \bar{s}\bar{A}k_t^{-2/3} - \bar{d}.$$

The steady-state condition of step 3 says $\bar{s}\bar{A} = \bar{d}(k^*)^{2/3}$. Substituting it gives a formula that depends only on the distance to the steady state:

$$g_{k,t} = \bar{d}\left[\left(\frac{k^*}{k_t}\right)^{2/3} - 1\right]. \tag{6}$$

Output per person grows about a third as fast as capital per person, $g_{y,t} \approx \tfrac{1}{3}g_{k,t}$, by the growth rule for powers ([Appendix C.5](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.5-growth-rates-and-the-growth-rules)).

**In words: the principle of transition dynamics**

The farther Islandia is below its steady state, in percentage terms, the faster it grows. Above the steady state, it shrinks. With $\bar{d} = 0.1$, an Islandia with half its steady-state tools adds $0.1\times(2^{2/3}-1) \approx 5.9\%$ to its capital per person in a year. At 95 percent of the steady state, the rate falls to about $0.35\%$. Equation (6) is the algebra behind this **principle of transition dynamics**.

**Step 6: comparing two countries.** Write equation (4) for Islandia and for a second country with the same depreciation rate, and divide one by the other. The $\bar{d}$ terms cancel:

$$\frac{y^*_1}{y^*_2} = \left(\frac{\bar{A}_1}{\bar{A}_2}\right)^{3/2}\times\left(\frac{\bar{s}_1}{\bar{s}_2}\right)^{1/2}. \tag{7}$$

The gap in long-run incomes splits into a productivity part and an investment part. We use this formula for rich and poor countries in Fig. 3, and for Korea and the United States in Fig. 10.

**Step 7: the real interest rate.** The **real interest rate** is what one unit of output earns when it is saved for a year. In Islandia, a saved unit becomes a tool, and a tool earns its rental price, the marginal product of capital. With $y = \bar{A}k^{1/3}$, that marginal product is $\frac{1}{3}\bar{A}k^{-2/3} = \frac{1}{3}\,y/k$ (Chapter 4). In the steady state, equation (5) gives $y^*/k^* = \bar{d}/\bar{s}$, so

$$r^* = \frac{1}{3}\cdot\frac{\bar{d}}{\bar{s}}.$$

For Islandia, $r^* = 0.1/(3\times0.4) \approx 8.3\%$. A country that invests more ends up with more tools per unit of output, and so earns less on its last tool.

Diminishing returns make investment fall behind depreciation, so capital per person settles at a steady state.

**Check your understanding**

**1.** Islandia doubles its investment rate from 0.4 to 0.8, with $\bar{d} = 0.1$ and $\bar{A} = 1$. What are the new $k^*$ and $y^*$? By what percentage does output per person rise?

**Answer**

Now $\bar{s}\bar{A}/\bar{d} = 8$. Equation (3) gives $k^* = 8^{3/2} \approx 22.6$, and equation (4) gives $y^* = 8^{1/2} \approx 2.83$. Output per person rises from 2 to 2.83, by about 41 percent. Doubling the investment rate is far from doubling income.

**2.** Islandia starts with very few tools, $\bar{K}_0$ small. Does that change its steady state?

**Answer**

No. $\bar{K}_0$ does not appear in equations (3) and (4). The starting point decides only the path: a poorer start means a longer climb, at a faster pace (equation 6), to the same $k^*$.

#### What the model predicts

**Comparative statics.** What happens to the steady state when a parameter changes? Take logs of equations (3) and (4) ([Appendix C.4](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.4-logarithms)):

$$\ln k^* = \tfrac{3}{2}\ln\bar{s} + \tfrac{3}{2}\ln\bar{A} - \tfrac{3}{2}\ln\bar{d}, \qquad
\ln y^* = \tfrac{1}{2}\ln\bar{s} + \tfrac{3}{2}\ln\bar{A} - \tfrac{1}{2}\ln\bar{d}.$$

Each coefficient is an **elasticity**: the percentage change in $k^*$ or $y^*$ when that parameter rises by 1 percent.

| A 1% rise in ... | changes $k^*$ by | changes $y^*$ by | Which curve of the Solow diagram moves |
|---|---|---|---|
| investment rate $\bar{s}$ | $+1.5\%$ | $+0.5\%$ | the investment curve rotates up |
| productivity $\bar{A}$ | $+1.5\%$ | $+1.5\%$ | the investment curve (and the output curve) rotate up |
| depreciation rate $\bar{d}$ | $-1.5\%$ | $-0.5\%$ | the depreciation line rotates up |
| labor force $\bar{L}$ | $0$ | $0$ | none: per-person values do not depend on scale |

Because the formulas are powers, these numbers hold for any parameter values. For large changes, use the ratios directly. Doubling $\bar{s}$ multiplies $y^*$ by $2^{1/2} \approx 1.41$, while doubling $\bar{A}$ multiplies it by $2^{3/2} \approx 2.83$. A larger labor force raises total capital $K^* = \bar{L}k^*$ and total output $Y^* = \bar{L}y^*$ one for one, but leaves the per-person values unchanged.

**Why productivity matters more than investment.** In the production model of Chapter 4, capital per person was fixed at $\bar{k}$, and output per person was $y^* = \bar{A}\bar{k}^{1/3}$: the exponent on $\bar{A}$ was 1. In the Solow model it is $3/2$. To see where the extra $1/2$ comes from, write $y^* = \bar{A}\times(k^*)^{1/3}$:

- **Direct effect.** Better know-how lets Islanders make more with the same tools (the exponent 1 on $\bar{A}$).
- **Capital effect.** More output means more investment, so more tools, so more output again. This adds another $1/2$, since $(k^*)^{1/3} = (\bar{s}\bar{A}/\bar{d})^{1/2}$.

The investment rate works only through the second channel, and diminishing returns keep its exponent at $1/2$. So differences in investment explain only a small part of the income gaps between countries. Differences in productivity explain most of them.

**No long-run growth.** In the steady state, $k$, $y$ and $c = (1-\bar{s})y$ are all constant. Building tools raises Islandia's output per person for a while, during the transition, but diminishing returns bring it to a halt. Capital accumulation alone cannot explain the steady growth in living standards that we see in the data. Chapter 6 adds new ideas to explain it.

**Transition dynamics.** From any starting capital $\bar{k}_0 > 0$, the economy moves toward $k^*$. It grows when $k_t < k^*$ and shrinks when $k_t > k^*$, faster the farther away it is (equation 6). Three kinds of events show this at work in the notebook:

- A **permanent change** in $\bar{s}$, $\bar{A}$ or $\bar{d}$ moves the steady state, and the economy grows or shrinks on its way to the new one (Figs. 4–7).
- A **one-time loss of capital**, such as an earthquake or a war, leaves the steady state where it was. The economy simply grows back, fastest right after the shock (Figs. 12–13).
- **Across countries**, those far below their steady states should grow faster than those close to theirs (Figs. 8–9).

Saving more makes a country richer, but only for a while and only by a little. Productivity does far more.

**Check your understanding**

**1.** Two countries have the same investment and depreciation rates, but the first is twice as productive. How many times richer is it in the steady state?

**Answer**

By equation (7), $y^*_1/y^*_2 = 2^{3/2} \approx 2.83$. It is almost three times richer: twice from the direct effect, and about 1.41 times more from the extra capital that productivity pays for.

**2.** A storm destroys half of Islandia's tools. Does its steady state change? How fast does its capital per person grow in the year after the storm?

**Answer**

The steady state does not change: $\bar{s}$, $\bar{A}$ and $\bar{d}$ are the same. Islandia is now at half its steady-state capital, so by equation (6) its capital per person grows by about $0.1\times(2^{2/3}-1) \approx 5.9\%$ in that year, much faster than before the storm.

### Adding population growth

#### Assumptions

Keep every rule above except the fourth. Islandia's population, and with it the number of workers, now grows at a constant rate $\bar{n}$:

$$\frac{\Delta L_{t+1}}{L_t} = \bar{n}.$$

#### Solving the model

The production function per person, equation (1), stays the same, because dividing by $L_t$ works the same way in every year. What changes is the accumulation equation. Capital per person $k_t = K_t/L_t$ now changes for two reasons: the tools change, and so does the number of people who share them.

The growth rate of a ratio is the growth rate of the numerator minus that of the denominator, $g_k = g_K - g_L$ ([Appendix C.5](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.5-growth-rates-and-the-growth-rules); the rule is exact in continuous time and a close approximation for yearly data). Step by step:

$$\frac{\Delta k_{t+1}}{k_t} = \frac{\Delta K_{t+1}}{K_t} - \frac{\Delta L_{t+1}}{L_t} = \frac{\bar{s}Y_t - \bar{d}K_t}{K_t} - \bar{n} = \bar{s}\frac{Y_t}{K_t} - \bar{d} - \bar{n} = \bar{s}\frac{y_t}{k_t} - (\bar{n}+\bar{d}).$$

The last step uses $Y/K = y/k$. Multiplying both sides by $k_t$ gives equation (8) in the box below. Setting $\Delta k_{t+1} = 0$ in it gives $\bar{s}\bar{A}(k^*)^{1/3} = (\bar{n}+\bar{d})k^*$, and the steady state follows exactly as in step 3, with $\bar{n}+\bar{d}$ in place of $\bar{d}$.

**Key result: the Solow model with population growth**

$$\Delta k_{t+1} = \bar{s}y_t - (\bar{n}+\bar{d})k_t {}\tag{8}$$

$$k^* = \left(\frac{\bar{s}\bar{A}}{\bar{n}+\bar{d}}\right)^{3/2}
\qquad\text{and}\qquad
y^* = \bar{A}^{3/2}\left(\frac{\bar{s}}{\bar{n}+\bar{d}}\right)^{1/2} \tag{9}$$

**Islandia in numbers.** With $\bar{s} = 0.4$, $\bar{n} = 0.02$ and $\bar{d} = 0.08$ (the starting values of Fig. 11), $\bar{n}+\bar{d} = 0.10$, so $k^* = 8$ and $y^* = 2$, as before.

**In words**

Compared with equation (2), the depreciation rate $\bar{d}$ is replaced by $\bar{n}+\bar{d}$. Islandia's investment now has two jobs: replace the tools that break, and equip each newcomer with as many tools as everyone else. Only what is left after both jobs raises capital per person.

#### What the model predicts

- **Still no long-run growth per person.** The economy again converges to constant $k^*$ and $y^*$.
- **Faster population growth lowers income per person.** In logs, $\ln y^* = \frac{3}{2}\ln\bar{A} + \frac{1}{2}\ln\bar{s} - \frac{1}{2}\ln(\bar{n}+\bar{d})$. A 1% rise in $\bar{n}+\bar{d}$ lowers $y^*$ by 0.5%. Raising $\bar{n}$ from 0.02 to 0.03 raises $\bar{n}+\bar{d}$ from 0.10 to 0.11 and lowers $y^*$ by the factor $(0.10/0.11)^{1/2} \approx 0.95$, about 5 percent.
- **Total GDP grows.** $Y_t = y_tL_t$, so $g_Y = g_y + g_L$ by the growth rule for a product. In the steady state $g_y = 0$, so total output, total capital and population all grow at the rate $\bar{n}$.
- **Size does not matter per person.** With constant returns to scale, an economy with 100 times more people and 100 times more tools has the same output per person. That is why population growth makes Islandia bigger, but not richer per person. Chapter 6 shows how ideas change this.

Every newcomer needs tools too, so faster population growth works just like faster depreciation.

**Check your understanding**

**1.** Start from $\bar{s} = 0.4$, $\bar{d} = 0.1$, $\bar{A} = 1$ and $\bar{n} = 0$. Population growth rises to $\bar{n} = 0.05$. What happens to $y^*$? And at what rate does Islandia's total GDP grow in the new steady state?

**Answer**

Now $\bar{n}+\bar{d} = 0.15$, so by equation (9) $y^* = (0.4/0.15)^{1/2} \approx 1.63$, down from 2: about 18 percent lower. In the new steady state output per person is constant, so total GDP grows at the rate of population, 5 percent a year.

**Recap**

- **Two equations hold the whole model:** production per person, $y_t = \bar{A}k_t^{1/3}$, and capital accumulation, $\Delta k_{t+1} = \bar{s}y_t - \bar{d}k_t$ (the Solow diagram of [Fig. 1](#fig-1-the-solow-diagram)).
- **The steady state** is where investment just covers depreciation: $k^* = (\bar{s}\bar{A}/\bar{d})^{3/2}$ and $y^* = (\bar{s}/\bar{d})^{1/2}\bar{A}^{3/2}$.
- **Productivity matters more than investment:** the elasticity of $y^*$ is $3/2$ for $\bar{A}$, but only $1/2$ for $\bar{s}$ (the data test in [Fig. 3](#fig-3-explaining-capital-across-countries)).
- **No long-run growth:** capital accumulation raises income only during the transition ([Fig. 5](#fig-5-output-after-an-increase-in-the-investment-rate)).
- **Transition dynamics:** an economy with a large gap to its steady state grows fast, and slows down as the gap closes ([Fig. 8](#fig-8-growth-rates-in-the-oecd), [Fig. 13](#fig-13-output-per-person-after-an-earthquake)).
- **Population growth** acts like extra depreciation, $\bar{n}+\bar{d}$, and lowers $y^*$ ([Fig. 11](#fig-11-the-solow-diagram-with-population-growth)).

## Model in code

The Solow model is ready to use in [pymacro102](https://quarcs-lab.github.io/pymacro102/), the Python library of this book. You do not
have to write its functions, and you do not have to read them. This chapter only calls them, and it says in a
sentence or two what each one does.

The first time that a function appears, its name is a link to its own page in the documentation. There you find
all its options, with examples and live graphs. Read the page when you want to do more than the chapter does, and then come back.

### Setup

Run this cell once, before anything else. It installs the library and loads it with the short name `pm`.

```python
%pip install -q "git+https://github.com/quarcs-lab/pymacro102@da913d0ebaf4a6d0906b6f71d6a6af66a7dc2011"

import numpy as np              # numbers
import pandas as pd             # data tables
import pymacro102 as pm         # the models, the data and the figures of this book
```

### Type the model

Python can read the Solow model almost as we write it on paper. The function [`pm.learn.solow`](https://quarcs-lab.github.io/pymacro102/reference/learn-solow.html)
takes the model as text: first the numbers of Islandia, and then equations (1) and (2). A space means "times", `^` means
"to the power of", and `Δ` means "change". The command [`check`](https://quarcs-lab.github.io/pymacro102/reference/command-check.html) then compares your
equations with the model of the book.

```python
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

**Saved notebook output**

```text
✓ y = 1.39. Your equation is right, also with other numbers.
✓ Δk = 0.287. Your equation is right, also with other numbers.
```

The command [`steps`](https://quarcs-lab.github.io/pymacro102/reference/command-steps.html) puts the numbers into your equations, one line for each. At $k_0 = 2.7$,
investment is larger than depreciation, so capital per person grows.

```python
islandia.steps()
```

**Saved notebook output**

```text
y = A k^(1/3) = 1 × 2.7^(1/3) = 1.39              # equation (1): output per person
Δk = s y − d k = 0.4 × 1.39 − 0.1 × 2.7 = 0.287   # equation (2): the change in capital per person
```

**Your turn.** Change the exponent of equation (1) to `1/2`, and run both cells again. What does `check` tell you?

### The model in one line

You do not need to type the equations every time. The function [`pm.solow`](https://quarcs-lab.github.io/pymacro102/reference/solow.html) opens the same model in one
line, with the values of Islandia. Without a `k0`, the economy starts in its steady state. The command
[`table`](https://quarcs-lab.github.io/pymacro102/reference/command-table.html) shows all its numbers: the parameters, year 0, and the steady state of equations (3) to (5).

```python
pm.solow().table()
```

**Saved notebook output**

Table: Islandia

| Symbol | Meaning | Value |
| --- | --- | --- |
| s | investment rate | 0.4 |
| d | depreciation rate | 0.1 |
| A | productivity | 1 |
| k | capital per person | 8 |
| y | output per person | 2 |
| c | consumption per person | 1.2 |
| Δk | net investment, the change in capital per person | 0 |
| g\_k | growth rate of capital per person | 0 |
| k\* | capital per person in the steady state | 8 |
| y\* | output per person in the steady state | 2 |
| c\* | consumption per person in the steady state | 1.2 |
| KY\* | capital-output ratio in the steady state | 4 |
| r\* | real interest rate in the steady state: marginal product of capital, before depreciation | 0.0833 |

To change a parameter, write it in the parentheses, such as `pm.solow(s=0.6)`. To take a single number, write its
letter in square brackets, such as `pm.solow()["k*"]`.

### Checking the key results

The formulas came from algebra. Now we check them with numbers, one Key result at a time, using the values of Islandia,
$\bar{s}=0.4$, $\bar{d}=0.1$ and $\bar{A}=1$.

**Check 1: Islandia really converges to $k^*$.** We start Islandia with very few tools. The command
[`simulate`](https://quarcs-lab.github.io/pymacro102/reference/command-simulate.html) applies equation (2) one year at a time. After 300 years, capital should be at the
$k^* = 8$ of the formula.

```python
pm.solow(k0=0.1).simulate(years=300).table(every=50)
```

**Saved notebook output**

Table: Islandia, 300 years

| Year | k (capital per person) | y (output per person) | c (consumption per person) | Δk (net investment, the change in capital per person) | g\_k (growth rate of capital per person) |
| --- | --- | --- | --- | --- | --- |
| 0 | 0.10 | 0.46 | 0.28 | 0.176 | 1.76 |
| 50 | 7.62 | 1.97 | 1.18 | 0.025 | 0.00 |
| 100 | 7.99 | 2.00 | 1.20 | 0.001 | 0.00 |
| 150 | 8.00 | 2.00 | 1.20 | 0.000 | 0.00 |
| 200 | 8.00 | 2.00 | 1.20 | 0.000 | 0.00 |
| 250 | 8.00 | 2.00 | 1.20 | 0.000 | 0.00 |
| 300 | 8.00 | 2.00 | 1.20 | 0.000 | 0.00 |

The table shows one year of 50. With every=1, it shows all of them.

**Check 2: the elasticities.** We raise each parameter by 1 percent and see by what percentage $y^*$ changes.
The comparative-statics table predicts $+0.5\%$ for $\bar{s}$, $+1.5\%$ for $\bar{A}$ and $-0.5\%$ for $\bar{d}$.

```python
before = pm.solow()["y*"]
print(f"s up 1%: y* changes by {100 * (pm.solow(s=0.404)['y*'] / before - 1):+.3f}%")
print(f"A up 1%: y* changes by {100 * (pm.solow(A=1.01)['y*'] / before - 1):+.3f}%")
print(f"d up 1%: y* changes by {100 * (pm.solow(d=0.101)['y*'] / before - 1):+.3f}%")
```

**Saved notebook output**

```text
s up 1%: y* changes by +0.499%
A up 1%: y* changes by +1.504%
d up 1%: y* changes by -0.496%
```

The answers are close to 0.5, 1.5 and −0.5 but not exact. An elasticity describes very small changes, and
1 percent is small but not zero.

**Check 3: the speed of transition.** Equation (6) says that the growth rate of capital depends only on how far
$k_t$ is from $k^*$. We compare it with `g_k`, the growth rate that the model computes from equation (2). The 50 percent row is
Islandia right after the storm in *What the model predicts*.

```python
for share in (0.50, 0.95, 1.50):                            # capital, as a share of k* = 8
    formula = 0.1 * ((1 / share) ** (2 / 3) - 1)            # equation (6)
    print(f"k at {share:.0%} of k*: equation (2) {pm.solow(k0=8 * share)['g_k']:+.2%}, equation (6) {formula:+.2%}")
```

**Saved notebook output**

```text
k at 50% of k*: equation (2) +5.87%, equation (6) +5.87%
k at 95% of k*: equation (2) +0.35%, equation (6) +0.35%
k at 150% of k*: equation (2) -2.37%, equation (6) -2.37%
```

**Check 4: population growth.** With $\bar{n} = 0.02$ and $\bar{d} = 0.08$, equation (9) gives the same steady
state as $\bar{n} = 0$ and $\bar{d} = 0.1$, because only $\bar{n}+\bar{d}$ matters. Faster population growth,
3 percent, should lower $y^*$ by about 5 percent.

```python
print(f"y* with n = 2%: {pm.solow(n=0.02, d=0.08)['y*']:.3f}")
print(f"y* with n = 3%: {pm.solow(n=0.03, d=0.08)['y*']:.3f}")
```

**Saved notebook output**

```text
y* with n = 2%: 2.000
y* with n = 3%: 1.907
```

## The Solow diagram and the steady state

We start with the diagram that solves the model: investment and depreciation against capital per person. Where the two curves cross, the economy is in its steady state.

### Fig. 1: The Solow diagram

**Goal.** See why the economy moves toward the steady state $k^*$ from any starting point $k_0$.

The Solow diagram plots the two parts of equation (2) against capital per person $k$:

- **investment** $\bar{s}y = \bar{s}\bar{A}k^{1/3}$, which is a curve because of diminishing returns;
- **depreciation** $\bar{d}k$, which is a straight line.

When investment is above depreciation, net investment is positive, so capital grows. When it is
below, capital shrinks. Where the two cross, capital stops changing: that point is the steady state $k^*$.
In the figure, the thick bar at the starting point $k_0$ is net investment, the gap between the two curves.

The command [`plot`](https://quarcs-lab.github.io/pymacro102/reference/command-plot.html) draws the diagram. Beside it stands the path of output per person, year by year.
Move the sliders and watch where the curves cross. Then press **Play** to follow the economy.

```python
pm.solow(k0=2.7).plot()
```

![The Solow diagram: capital starts at 2.7, investment is above depreciation, and capital grows to the steady state of 8; on the right, the path of output.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch05/ch05-fig01-the-solow-diagram.webp)

Static view: The Solow diagram of Islandia. Year 0: investment adds 0.557 to capital per person, and depreciation takes away 0.27. Net investment is 0.287, so capital per person grows. Press Play to follow the transition. Then raise s: does output per person grow forever? Left panel: Investment and depreciation (vertical axis) against Capital per person, k (horizontal axis). Right panel: Output per person, y (vertical axis) against Year (horizontal axis). The blue curve is investment. The black line is depreciation. The blue curve and the black line cross at the steady state, k\*. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html#fig.-1-the-solow-diagram) has live sliders for s (investment rate), d (depreciation rate), A (productivity), and k0 (capital per person in year 0) and a Play button that moves the years.

**Source.** Adapted from Fig. 5.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- At $k_0 = 2.7$ investment is above depreciation, so capital rises toward $k^* = 8$.
- Drag $k_0$ above 8: net investment becomes negative, so capital falls back toward $k^*$.
- Raising $\bar{s}$ or $\bar{A}$ lifts the investment curve and moves $k^*$ to the right. Raising $\bar{d}$ makes the
  depreciation line steeper and moves $k^*$ to the left.

**Your turn.** Find a combination of $\bar{s}$ and $\bar{d}$ that gives exactly the same $k^*$ as the
default ($k^*=8$). Then check your answer in the empty cell below with `pm.solow(s=..., d=...)["k*"]`.

**Hint**

Equation (3) shows that $k^*$ depends on $\bar{s}$ and $\bar{d}$ only through the ratio $\bar{s}/\bar{d}$ (with $\bar{A}=1$).

### Fig. 2: The Solow diagram with output

**Goal.** Add the production function to the diagram and read off output, investment and
consumption in the steady state.

Every unit of output is either consumed or invested. So consumption per person is the gap
between the output curve and the investment curve: $c = y - \bar{s}y = (1-\bar{s})\,y$.

The same command draws this figure when you give it the name `"output"`.

```python
pm.solow().plot("output")
```

![The Solow diagram with output: in the steady state output is 2, and the vertical bar is the consumption of 1.2.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch05/ch05-fig02-the-solow-diagram-with-output.webp)

Static view: The Solow diagram with output, Islandia. In the steady state, output per person is 2. Investment uses 0.8 of it, and people consume 1.2. Raise s step by step. Output rises, but does consumption also rise? Horizontal axis: Capital per person, k. Vertical axis: Output and its uses, per person. The three curves are output, investment, and depreciation. The thick bar is consumption in the steady state, c\*. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html#fig.-2-the-solow-diagram-with-output) has live sliders for s (investment rate), d (depreciation rate), and A (productivity).

**Source.** Adapted from Fig. 5.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- The thick bar $c^*$ is steady-state consumption. A higher $\bar{s}$ raises $y^*$, but it also means a larger share of output is invested rather than consumed.
- Productivity $\bar{A}$ moves *both* the output curve and the investment curve. That is why it has such a large effect on $y^*$: the exponent on $\bar{A}$ in equation (4) is $3/2$.

**Your turn.** Move the investment rate up step by step from 0.1, and read consumption in the sentence above the
graph. Which investment rate gives the *highest* steady-state consumption?

**Hint**

Consumption is $(1-\bar{s})\,y^*$. When $\bar{s}$ is small, $y^*$ is small. When $\bar{s}$ is large, little output is
left to consume. The best value lies in between, and with an exponent of $1/3$ on capital you can
find it on the slider.

## Does the model fit the data?

The steady state makes a simple prediction about capital and investment across countries. Here we check it with the Penn World Table.

**Explore the long record.** Open the [GMD Snapshots](https://quarcs-lab.github.io/macro102-site/apps/gmd-snapshots.html#c=JPN,KOR,USA,IND&y=1950-2031&s=spending:1&p=spending) to compare investment rates in Japan, South Korea, the United States and India since 1950, or any other country.

### Fig. 3: Explaining capital across countries

**Goal.** Test a prediction of the Solow model with real data.

In the steady state $\bar{s}y^* = \bar{d}k^*$, so the **capital-output ratio** is simply (equation 5)

$$\frac{K^*}{Y^*} = \frac{k^*}{y^*} = \frac{\bar{s}}{\bar{d}}$$

If depreciation rates are similar across countries, countries that invest a larger share of their
output should have more capital relative to output. Let us check this with the Penn World Table.

The graph named `"capital output"` shows 110 countries: the average investment rate since 1990 and the capital-output
ratio in 2023. The line is the prediction of the model, equation (5), and its slider is the depreciation rate. The list
under the graph marks any country, and we start with Bolivia.

```python
pm.solow().plot("capital output", country="Bolivia")
```

![The investment rate and the capital-output ratio in 110 countries, with the line of the model and Bolivia in blue.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch05/ch05-fig03-capital-and-investment-in-110-countries.webp)

Static view: Capital and investment in 110 countries. Since 1990, Bolivia invested 14.1 percent of its GDP, and in 2023 its capital was worth 1.6 years of GDP. With d = 0.07, the model predicts 2. 24 of the 110 countries lie above the line. Move d until the line runs through the middle of the points. Is this d equal to 0.05, the depreciation rate with which this capital was calculated? Horizontal axis: Average investment rate since 1990 (percent of GDP). Vertical axis: Capital-output ratio in 2023. The line is the prediction of the model, s/d. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html#fig.-3-explaining-capital-across-countries) has a live slider for d (depreciation rate, plus the growth rate of GDP) and a list to find a country.

**Sources.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/), Groningen Growth and Development Centre ([DOI 10.34894/FABVLR](https://doi.org/10.34894/FABVLR)), variables `csh_i` (investment share) and `rgdpo` (real GDP); cite as Feenstra, Inklaar and Timmer (2015), ["The Next Generation of the Penn World Table"](https://doi.org/10.1257/aer.20130954), *American Economic Review* 105(10). Capital is our own perpetual-inventory estimate from PWT investment, with 5 percent depreciation. The straight line is the Solow model's prediction, $K/Y = s/d$.
Prepared file: [`data/ch05/fig5-3.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch05/fig5-3.csv) (see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch05/README.md)).
Chart: inspired by Fig. 5.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- The points slope upward, as the model predicts: countries that invest more have more capital relative to output.
- Choose countries in the list. Singapore, China and South Korea invest the most and sit at the far right, and the United States lies in the middle.
- A depreciation rate of about 7–9 percent makes the model line run through the middle of the cloud of points.

**Your turn.** Use the slider to find the depreciation rate whose line fits the data best by eye.
Then hover over three countries that lie far from the line and write down their names.

**Hint**

A steeper line means a smaller $\bar{d}$, because the slope of $K/Y = s/d$ is $1/d$. Countries far
above the line have more capital than their investment rate alone would suggest.

#### Key numbers: how much of the rich–poor gap is due to investment?

With equal depreciation rates, equation (7) splits the income ratio between rich and poor
countries into a productivity part and an investment part:

$$\frac{y^*_{rich}}{y^*_{poor}} = \left(\frac{\bar{A}_{rich}}{\bar{A}_{poor}}\right)^{3/2} \times \left(\frac{\bar{s}_{rich}}{\bar{s}_{poor}}\right)^{1/2}$$

In the textbook, the five richest countries are 75 times richer than the five poorest, and
investment rates differ by a factor of about 4. Investment therefore explains a factor of $\sqrt{4}=2$,
which leaves $75/2 = 37.5$ for productivity. Let us redo the calculation with the latest data. The function
[`pm.data`](https://quarcs-lab.github.io/pymacro102/reference/data.html) opens the tables behind the figures. The table `"growth"` has GDP per person and the
investment rate of every country and year.

```python
panel = pm.data("growth")
latest = panel[panel.year == 2023].sort_values("gdp_per_person")      # from the poorest to the richest
latest.head()
```

**Saved notebook output**

Table: GDP per person and the investment rate in 185 countries, by year, 1950 to 2023 (Chapter 5)

| Country | Year | GDP per person (US dollars of 2021) | Investment rate (percent of GDP) |
| --- | --- | --- | --- |
| Venezuela | 2023 | 159 | 5.66 |
| South Sudan | 2023 | 727 | 10.04 |
| Yemen | 2023 | 855 | 35.83 |
| Burundi | 2023 | 991 | 8.84 |
| Democratic Republic of the Congo | 2023 | 1,072 | 47.57 |

Data: Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015), CC BY 4.0

Look at the first row. GDP per person in Venezuela appears to be about 160 dollars a year, which
is not plausible. During the hyperinflation of Venezuela the price data behind this number broke down.
**Always look at your data before using it.** We drop Venezuela and continue.

```python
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

**Saved notebook output**

```text
Five richest: Luxembourg, Norway, Singapore, Qatar, Ireland
Five poorest: South Sudan, Yemen, Burundi, Democratic Republic of the Congo, Central African Republic
Income ratio, rich / poor:          115
Investment-rate ratio, rich / poor: 2.7
Factor explained by investment:     1.6
Factor left for productivity:       70
```

The lesson is the same as in the textbook. Differences in investment rates explain only a small
part of the income gap, and productivity explains most of it.

**Look at the investment data too.** Investment is a share of output, so a rate far above 100 percent
is a warning sign. The next cell lists the largest investment rates in the table.

```python
panel.nlargest(8, "investment_rate")[["country", "year", "investment_rate"]]
```

**Saved notebook output**

Table: GDP per person and the investment rate in 185 countries, by year, 1950 to 2023 (Chapter 5)

| Country | Year | Investment rate (percent of GDP) |
| --- | --- | --- |
| Bermuda | 2000 | 9,672 |
| Turks and Caicos Islands | 2003 | 873 |
| Bermuda | 2001 | 373 |
| Bermuda | 1998 | 257 |
| Bermuda | 2004 | 193 |
| Turks and Caicos Islands | 2006 | 159 |
| Turks and Caicos Islands | 2007 | 141 |
| Bermuda | 2003 | 134 |

Data: Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015), CC BY 4.0

The investment rate of Bermuda in 2000 appears to be almost 10,000 percent of GDP, and Turks and Caicos
reaches almost 900 percent in 2003. These are tiny island economies, where one large construction
project, or an error in the investment price data, can swamp measured output. None of them is among
the five richest or the five poorest countries, so the calculation above does not change. Before you
average investment over *all* countries, though, drop such rows, for example with
`panel[panel.investment_rate <= 100]`.

## Experiments: more investment, faster depreciation

Now we change one parameter at a time and watch the economy move to a new steady state, first in the diagram and then year by year.

### Fig. 4: An increase in the investment rate

**Goal.** Run the first experiment. The economy sits in its steady state, and then the investment
rate rises permanently from $\bar{s}$ to $\bar{s}'$.

The investment curve $\bar{s}y$ rotates upward, and the depreciation line does not move. At the old $k^*$,
investment now exceeds depreciation, so capital accumulates until the new steady state $k^{**}$.

The command [`change`](https://quarcs-lab.github.io/pymacro102/reference/command-change.html) runs the experiment. Islandia starts in its old steady state, and from
year 0 on it invests 60 percent of its output. Dashed lines show the economy without the change. Press **Step by step**
under the graph to follow the experiment one step at a time.

```python
pm.solow().change(s=0.6).plot()
```

![The investment rate rises from 0.4 to 0.6: the investment curve shifts up, and the steady state of capital moves from 8 to 14.7.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch05/ch05-fig04-increase-in-the-investment-rate.webp)

Static view: The Solow diagram of Islandia. Year 0: investment adds 1.2 to capital per person, and depreciation takes away 0.8. Net investment is 0.4, so capital per person grows. With s = 0.6 instead of 0.4, capital per person in the steady state rises from 8 to 14.7, and output per person rises from 2 to 2.45. Left panel: Investment and depreciation (vertical axis) against Capital per person, k (horizontal axis). Right panel: Output per person, y (vertical axis) against Year (horizontal axis). The blue curve is investment. The black line is depreciation. The blue curve and the black line cross at the steady state, k\*. Solid lines show the economy after the change, and dashed lines show it without the change. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html#fig.-4-an-increase-in-the-investment-rate) has live sliders for s (investment rate), d (depreciation rate), A (productivity), and k0 (capital per person in year 0) and a Play button that moves the years.

**Source.** Adapted from Fig. 5.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- With $\bar{s}$ going from 0.4 to 0.6, steady-state capital rises by a factor of $(0.6/0.4)^{3/2} \approx 1.84$.
- Move $\bar{s}$ below 0.4 and the experiment runs in reverse: capital falls to a lower steady state.

**Your turn.** By what factor does $k^*$ rise when $\bar{s}$ doubles from 0.3 to 0.6? Draw it with
`pm.solow(s=0.3).change(s=0.6).plot()`, and confirm it with equation (3).

**Hint**

From equation (3), $k^{**}/k^* = (\bar{s}'/\bar{s})^{3/2}$, whatever the values of $\bar{A}$ and $\bar{d}$.

### Fig. 5: Output after an increase in the investment rate

**Goal.** Follow output per person **year by year** after the investment rate rises in year 0.

The Solow model cannot be solved with a formula for every year, but a computer can simply apply
equation (2) one year at a time. This is called a **simulation**. The graph named `"transition"` draws its result for
output per person.

Under the graph you can switch to a **ratio scale** (a logarithmic axis). On it, equal distances mean equal *percentage*
changes, so the slope of the line is the growth rate.

```python
pm.solow().change(s=0.6).plot("transition")
```

![Output per person after the increase in the investment rate: it grows from 2 toward a new steady state of 2.45.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch05/ch05-fig05-output-after-increase-in-the-investment-rate.webp)

Static view: Output per person in Islandia. In the first year, output per person grows by 1.6 percent. With s = 0.6 instead of 0.4, output per person in year 0 stays at 2, and after 60 years it is 2.44 instead of 2. Horizontal axis: Year. Vertical axis: Output per person, y. Solid lines show the economy after the change, and dashed lines show it without the change. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html#fig.-5-output-after-an-increase-in-the-investment-rate) has live sliders for s (investment rate), d (depreciation rate), A (productivity), and k0 (capital per person in year 0) and a switch to a ratio scale.

**Source.** Adapted from Fig. 5.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- Output grows fastest right after the change, by 1.6 percent in the first year, and then more and more slowly. On the ratio scale, the line bends and becomes flat at $y^{**}$.
- The higher investment rate raises the *level* of output for good, but it does not raise the *growth rate* for good. In the long run, growth goes back to zero.

**Your turn.** Set the new investment rate *below* 0.4 (a policy that discourages investment). Describe
what happens to output and to its growth rate after year 0.

**Hint**

Now the investment curve shifts *down*. Look at the growth in the first year in the sentence above the graph, and at
how quickly the line flattens on the ratio scale.

### Fig. 6: A rise in the depreciation rate

**Goal.** Run the second experiment. The depreciation rate rises permanently from $\bar{d}$ to $\bar{d}'$.
Severe weather that wears out buildings and machines faster could cause this.

This time the investment curve stays put and the depreciation line rotates upward. At the old $k^*$,
depreciation exceeds investment, so capital falls until it reaches a lower steady state $k^{**}$.

Only one letter of the code changes.

```python
pm.solow().change(d=0.15).plot()
```

![The depreciation rate rises from 0.1 to 0.15: the depreciation line becomes steeper, and the steady state of capital falls from 8 to 4.35.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch05/ch05-fig06-rise-in-the-depreciation-rate.webp)

Static view: The Solow diagram of Islandia. Year 0: investment adds 0.8 to capital per person, and depreciation takes away 1.2. Net investment is −0.4, so capital per person falls. With d = 0.15 instead of 0.1, capital per person in the steady state falls from 8 to 4.35, and output per person falls from 2 to 1.63. Left panel: Investment and depreciation (vertical axis) against Capital per person, k (horizontal axis). Right panel: Output per person, y (vertical axis) against Year (horizontal axis). The blue curve is investment. The black line is depreciation. The blue curve and the black line cross at the steady state, k\*. Solid lines show the economy after the change, and dashed lines show it without the change. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html#fig.-6-a-rise-in-the-depreciation-rate) has live sliders for s (investment rate), d (depreciation rate), A (productivity), and k0 (capital per person in year 0) and a Play button that moves the years.

**Source.** Adapted from Fig. 5.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- With $\bar{d}$ going from 0.10 to 0.15, steady-state capital falls to about 54 percent of its old level, because $(0.10/0.15)^{3/2} \approx 0.54$.
- Only the line that contains the changed parameter moves. This is the first step in every Solow experiment.

**Your turn.** Which depreciation rate $\bar{d}'$ would cut steady-state capital exactly in half? Find it with
the slider first, then solve equation (3) in the cell below.

**Hint**

You need $(\bar{d}/\bar{d}')^{3/2} = 1/2$, so $\bar{d}' = \bar{d} \times 2^{2/3}$.

### Fig. 7: Output after an increase in the depreciation rate

**Goal.** Follow output per person year by year after the depreciation rate rises in year 0.

```python
pm.solow().change(d=0.15).plot("transition")
```

![Output per person after the rise in the depreciation rate: it falls from 2 toward 1.63.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch05/ch05-fig07-output-after-rise-in-the-depreciation-rate.webp)

Static view: Output per person in Islandia. In the first year, output per person falls by 1.7 percent. With d = 0.15 instead of 0.1, output per person in year 0 stays at 2, and after 60 years it is 1.63 instead of 2. Horizontal axis: Year. Vertical axis: Output per person, y. Solid lines show the economy after the change, and dashed lines show it without the change. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html#fig.-7-output-after-an-increase-in-the-depreciation-rate) has live sliders for s (investment rate), d (depreciation rate), A (productivity), and k0 (capital per person in year 0) and a switch to a ratio scale.

**Source.** Adapted from Fig. 5.7 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- Output falls fastest right after the change, and then the decline slows until output settles at $y^{**}$.
- This is the **principle of transition dynamics**. The farther an economy is from its steady state, in percentage terms, the faster it moves. Above the steady state it shrinks, and below it grows.

**Your turn.** Switch between the ratio and the linear scale. On which scale is it easier to see that
the fall is fastest right after year 0? Explain why in one sentence.

**Hint**

On a ratio scale, the slope of the line is the growth rate. Compare the slope just after year 0 with the
slope around year 40.

## Transition dynamics in the data

The model says that an economy grows faster the farther it is below its steady state. These figures look for that pattern in real growth rates and investment rates.

**Explore any country.** Open the [PWT Snapshots](https://quarcs-lab.github.io/macro102-site/apps/pwt-snapshots.html#c=KOR,PHL&p=shares) to compare investment in South Korea and the Philippines, or any other country.

### Fig. 8: Growth rates in the OECD

**Goal.** Use the principle of transition dynamics to read real growth data.

If rich countries share similar steady states, those that were poorer at the start should be
further below their steady state, and so they should grow faster. We check this for the 24 OECD
countries that the textbook uses, measuring growth from 1960 up to 2023.

The function [`pm.facts.growth_and_income`](https://quarcs-lab.github.io/pymacro102/facts/growth_and_income.html) draws one point for each country of a list: GDP per
person in the first year, and its growth since then. It also fits the best straight line through the points. The table
`"oecd"` says which members are in the figure of the textbook, and `form="log"` puts income on a ratio scale.

```python
members = pm.data("oecd")
textbook = list(members[members.in_figure].country)             # the textbook's 24 countries
pm.facts.growth_and_income(textbook, start=1960, income="first year", measure="output", form="log").plot()
```

![Income in 1960 and growth until 2023 in 24 countries of the OECD: the countries that were poorer in 1960 grew faster.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch05/ch05-fig08-growth-rates-in-the-oecd.webp)

Static view: Growth from 1960 to 2023 and income per person in 1960 in 24 countries. Where income per person in 1960 is twice as large, growth of income per person is on average 0.67 points lower (95 percent interval: −0.98 to −0.35). R² = 0.5. Australia: income per person in 1960 was \$17,977, growth of income per person was 2.04 percent, and the line says 2.18 percent. Did poor countries grow faster than rich ones? Horizontal axis: Income per person in 1960 (US dollars of 2021). Vertical axis: Growth of income per person (percent a year). The line is the best straight line through the points, with a band for its uncertainty. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html#fig.-8-growth-rates-in-the-oecd) has a list to find a country.

**Sources.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/), Groningen Growth and Development Centre ([DOI 10.34894/FABVLR](https://doi.org/10.34894/FABVLR)), variables `rgdpo` (real GDP) and `pop` (population); GDP per person is `rgdpo` / `pop`, in 2021 dollars; cite as Feenstra, Inklaar and Timmer (2015), ["The Next Generation of the Penn World Table"](https://doi.org/10.1257/aer.20130954), *American Economic Review* 105(10). OECD membership and accession years: [OECD, Members and partners](https://www.oecd.org/en/about/members-partners.html).
Prepared files: [`data/ch05/pwt_panel.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch05/pwt_panel.csv), [`data/ch05/oecd_members.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch05/oecd_members.csv) (see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch05/README.md)).
Chart: inspired by Fig. 5.8 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- In 1960, Japan, Portugal, Spain and Ireland were relatively poor, and they grew fastest. Countries that were rich in 1960, such as the United States, Canada, New Zealand and Switzerland, grew slowly.
- The regression line slopes down: the OECD countries **converged** toward similar income levels. A country with half the income of another one grew about 0.7 points a year faster.
- The textbook's 24 countries joined by the 1970s. Fourteen more have joined since, from Mexico in 1994 to Costa Rica in
  2021. Write `"OECD"` in place of `textbook` to see all members of today that have data since 1960. South Korea, the poorest of all in 1960,
  grew fastest (6.0 percent a year). But Mexico, Colombia, Chile and Costa Rica were about as poor as Portugal, Greece
  and Türkiye in 1960, and they grew only 1.5 to 2.4 percent a year, against about 3 percent for those three. The textbook's 24 are
  countries that joined early, when they were already rich or catching up fast. **Who is in the sample can
  shape the answer.** Here the slope barely changes, but the cloud around the line is wider.

**Your turn.** Compute the growth rate of Ireland from 1960 to 2023 yourself, from the two values of
GDP per person in the `panel` table. Check that your number matches the graph.

**Hint**

Use `panel[(panel.country == "Ireland") & (panel.year == 1960)]` to find the 1960 row, and do the same
for 2023. Then apply $(\text{end}/\text{start})^{1/63} - 1$.

### Fig. 9: Growth rates around the world

**Goal.** Ask whether poor countries *in general* grow faster than rich ones.

The graph named `"convergence"` shows every country with data, and the textbook's 24 in orange. Each group has its own
line. Press **Play** to move the first year from 1960 to later years, and choose a country in the list to mark it.

```python
pm.solow().plot("convergence", country="Bolivia")
```

![Income in 1960 and growth until 2023 in 110 countries: the line of all countries is almost flat, and the one of the 24 OECD members falls.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch05/ch05-fig09-growth-rates-around-the-world.webp)

Static view: Do poor countries catch up? 110 countries. From 1960 to 2023, GDP per person of Bolivia grew by 2.6 percent a year. Look at the orange points first, and then at all of them. In which group did the poorer countries grow faster? Then press Play for later starting years. Horizontal axis: GDP per person in the first year (US dollars of 2021, ratio scale). Vertical axis: Growth until 2023 (percent a year). The orange points are the 24 early OECD members, and each group has its own line. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html#fig.-9-growth-rates-around-the-world) has a Play button that moves the years and a list to find a country.

**Sources.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/), Groningen Growth and Development Centre ([DOI 10.34894/FABVLR](https://doi.org/10.34894/FABVLR)), variables `rgdpo` (real GDP) and `pop` (population); GDP per person is `rgdpo` / `pop`, in 2021 dollars; cite as Feenstra, Inklaar and Timmer (2015), ["The Next Generation of the Penn World Table"](https://doi.org/10.1257/aer.20130954), *American Economic Review* 105(10).
Prepared file: [`data/ch05/pwt_panel.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch05/pwt_panel.csv) (see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch05/README.md)).
Chart: inspired by Fig. 5.9 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- For the world as a whole, starting in 1960, the line is nearly flat: poor countries did *not* grow faster on average.
  Press Play: for later starting years the line tilts down more, but it stays flatter than the line of the 24 countries.
- According to the Solow model, this suggests that most poor countries are close to a **low steady state**. They have low investment rates and low productivity, rather than having been pushed below a high steady state.
- A few countries, such as South Korea, China and Botswana, grew very fast. Their steady states probably moved up.

**Your turn.** Hover over the three fastest-growing countries for the 1960 start.
What do they have in common, according to Fig. 10 below?

**Hint**

Look for the highest points of the graph, then draw their investment rates with the code of Fig. 10.

### Fig. 10: Investment in South Korea and the Philippines

**Goal.** See how a rising investment rate can lift a country's steady state.

In 1960, South Korea was even poorer than the Philippines. Since then Korea's GDP per person has
grown much faster. The Solow model points to investment: if Korea's investment rate rose sharply,
its steady state moved up, and transition dynamics produced fast growth.

The function [`pm.facts.investment_rate`](https://quarcs-lab.github.io/pymacro102/facts/investment_rate.html) draws the investment rate of the countries that you write in
the list.

```python
pm.facts.investment_rate(["South Korea", "Philippines", "United States"]).plot()
```

![The investment rates of South Korea, the Philippines, and the United States from 1950 to 2023: South Korea rises far above the other two.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch05/ch05-fig10-investment-in-south-korea-and-the-philippines.webp)

Static view: Investment rate. 3 countries, 1950 to 2023. South Korea: from 16.4 percent to 33.5 percent, 1953 to 2023. The Philippines: from 16.5 percent to 22.1 percent. The United States: from 23 percent to 23.1 percent. The shares count goods at international prices. Where did the investment rate rise for many years, and where did it stay? Horizontal axis: Year. Vertical axis: Investment rate (percent of GDP). Lines: South Korea, Philippines, and United States. On the [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html#fig.-10-investment-in-south-korea-and-the-philippines) this graph is live: it shows the numbers when you point at a line.

**Sources.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/), Groningen Growth and Development Centre ([DOI 10.34894/FABVLR](https://doi.org/10.34894/FABVLR)), variable `csh_i` (investment as a share of GDP); cite as Feenstra, Inklaar and Timmer (2015), ["The Next Generation of the Penn World Table"](https://doi.org/10.1257/aer.20130954), *American Economic Review* 105(10).
Prepared file: [`data/ch05/pwt_panel.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch05/pwt_panel.csv) (see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch05/README.md)).
Chart: inspired by Fig. 5.10 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- The investment rate of South Korea rose from about 13 percent in the 1950s to more than 40 percent in the 1990s. Investment in the United States and the Philippines stayed much flatter.
- Write `["Singapore", "Botswana"]` in the list to see two other fast growers of Fig. 9. Singapore already invested about 40
  percent of GDP around 1960 and peaked at 68 percent in 1982.
  In Botswana, the rate jumped from below 10 percent in 1965 to about 60 percent in the early 1970s, when its first
  diamond mines were built. In small economies one large project can move the rate by 10 points or more in a year.
- A permanently higher investment rate means a higher steady state, and South Korea grew fast during its transition toward it.

#### Key numbers: Korea relative to the United States

With equal depreciation rates, equation (7) gives the ratio of steady-state incomes:

$$\frac{y^*_{Korea}}{y^*_{US}} = \left(\frac{\bar{A}_{Korea}}{\bar{A}_{US}}\right)^{3/2} \times \left(\frac{\bar{s}_{Korea}}{\bar{s}_{US}}\right)^{1/2}$$

We take the investment rates from the data, and then ask what productivity ratio would explain
the actual income ratio in 2023.

```python
s_kor, s_usa = investment["South Korea"], investment["United States"]      # averages since 1990
income = latest["South Korea"] / latest["United States"]                   # GDP per person in 2023
by_investment = (s_kor / s_usa) ** 0.5                                     # the investment part of equation (7)
by_productivity = (income / by_investment) ** (2 / 3)                      # equation (7), solved for productivity
print(f"Investment rates since 1990: South Korea {s_kor:.1f}%, United States {s_usa:.1f}%")
print(f"Investment part of eq. (7):  {by_investment:.2f}")
print(f"Actual income ratio, 2023:   {income:.2f}")
print(f"Implied productivity ratio:  {by_productivity:.2f}")
```

**Saved notebook output**

```text
Investment rates since 1990: South Korea 37.1%, United States 23.8%
Investment part of eq. (7):  1.25
Actual income ratio, 2023:   0.77
Implied productivity ratio:  0.73
```

**Your turn.** Compare China and India in Fig. 10. Which one had the higher
investment rate after 2000? Then repeat the calculation above for China.

**Hint**

Write `["China", "India"]` in the list of Fig. 10, and replace `"South Korea"` with `"China"` in the calculation.

## Population growth

Adding population growth gives a second reason why capital per person can fall, and it lowers the steady state.

### Fig. 11: The Solow diagram with population growth

**Goal.** Add population growth at rate $\bar{n}$ and see what changes.

Every year new workers arrive, and they must be equipped with capital too. Part of investment
is therefore used up just to keep capital *per person* constant. The capital accumulation equation becomes
equation (8):

$$\Delta k_{t+1} = \bar{s}y_t - (\bar{n}+\bar{d})\,k_t$$

so population growth works like extra depreciation. The steady state is
$y^* = \bar{A}^{3/2}\left(\frac{\bar{s}}{\bar{n}+\bar{d}}\right)^{1/2}$ (equation 9). In the figure, the dotted gray
line $\bar{d}k$ shows the case without population growth. We keep $\bar{n}+\bar{d}=0.10$ at the start, so the
baseline is the same as in Fig. 1.

```python
pm.solow(n=0.02, d=0.08).plot()
```

![The Solow diagram with population growth of 2 percent: the straight line is now (n + d)k, and the steady state is again 8.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch05/ch05-fig11-solow-diagram-with-population-growth.webp)

Static view: The Solow diagram of Islandia. Year 0: investment adds 0.8 to capital per person, and depreciation and population growth take away 0.8. Capital per person does not change: this is the steady state. This economy does not move. Raise s, and then press Play: does output per person grow forever? Left panel: Investment and (n̄ + d̄)k (vertical axis) against Capital per person, k (horizontal axis). Right panel: Output per person, y (vertical axis) against Year (horizontal axis). The blue curve is investment. The black line is depreciation and population growth together, and the dotted gray line is depreciation alone. The blue curve and the black line cross at the steady state, k\*. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html#fig.-11-the-solow-diagram-with-population-growth) has live sliders for s (investment rate), d (depreciation rate), A (productivity), n (population growth rate), and k0 (capital per person in year 0) and a Play button that moves the years.

**Source.** Adapted from Fig. 5.11 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- Faster population growth rotates the $(\bar{n}+\bar{d})k$ line upward and **lowers** $k^*$ and $y^*$.
- Output *per person* still settles at a constant $y^*$. Total GDP $Y = yL$, however, keeps growing at the rate $\bar{n}$.

**Your turn.** Set $\bar{n} = 0$. Which earlier figure do you get back? Then find the population growth rate
that lowers $y^*$ by 10 percent compared with $\bar{n}=0.02$.

**Hint**

With $\bar{n}=0$ the line is just $\bar{d}k$. For the second part, $y^*$ is proportional to $(\bar{n}+\bar{d})^{-1/2}$, so
you need $(0.1/(\bar{n}+0.08))^{1/2} = 0.9$.

## A disaster: the earthquake

Finally, a shock that destroys capital but leaves every parameter unchanged. The model predicts a fast recovery back to the old steady state.

### Fig. 12: The Solow diagram after an earthquake

**Goal.** See what happens when a disaster destroys part of the capital stock but leaves the
population and the parameters unchanged.

An earthquake does **not** shift any curve, because $\bar{s}$, $\bar{d}$ and $\bar{A}$ are all the same. The economy
just jumps to the left along the $k$-axis. Below the steady state, investment exceeds depreciation,
so capital grows back toward the *same* $k^*$.

The earthquake changes one number: capital per person falls from $k^*$ to $k_0$. Here it destroys half of the capital, so
$k_0$ is 4 in place of 8.

```python
pm.solow().change(k0=4).plot()
```

![An earthquake destroys half of the capital: capital falls to 4, the curves do not move, and capital grows back to 8.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch05/ch05-fig12-solow-diagram-after-an-earthquake.webp)

Static view: The Solow diagram of Islandia. Year 0: investment adds 0.635 to capital per person, and depreciation takes away 0.4. Net investment is 0.235, so capital per person grows. With k0 = 4 instead of 8, capital per person in the steady state stays at 8, and output per person stays at 2. Left panel: Investment and depreciation (vertical axis) against Capital per person, k (horizontal axis). Right panel: Output per person, y (vertical axis) against Year (horizontal axis). The blue curve is investment. The black line is depreciation. The blue curve and the black line cross at the steady state, k\*. Solid lines show the economy after the change, and dashed lines show it without the change. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html#fig.-12-the-solow-diagram-after-an-earthquake) has live sliders for s (investment rate), d (depreciation rate), A (productivity), and k0 (capital per person in year 0) and a Play button that moves the years.

**Source.** Adapted from Fig. 5.12 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- Losing half of the capital stock lowers output by only about 21 percent, because $(1/2)^{1/3} \approx 0.79$. Diminishing returns work in reverse: the units of capital that are lost were the least productive ones.
- The steady state does not change, so the economy eventually returns to exactly where it started.

**Your turn.** What share of capital must be destroyed for output to fall by half? Find it with the
slider for $k_0$, then check it with a formula.

**Hint**

Output after the earthquake is $(1-\text{share})^{1/3}\,y^*$. Set it equal to $0.5\,y^*$ and solve for the share.

### Fig. 13: Output per person after an earthquake

**Goal.** Follow the recovery year by year, after the earthquake of Fig. 12.

```python
pm.solow().change(k0=4).plot("transition")
```

![Output per person after the earthquake: it falls from 2 to 1.59 and then returns to the same steady state.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch05/ch05-fig13-output-after-an-earthquake.webp)

Static view: Output per person in Islandia. In the first year, output per person grows by 1.9 percent. With k0 = 4 instead of 8, output per person in year 0 falls from 2 to 1.59, and after 60 years it is 1.99 instead of 2. Horizontal axis: Year. Vertical axis: Output per person, y. Solid lines show the economy after the change, and dashed lines show it without the change. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html#fig.-13-output-per-person-after-an-earthquake) has live sliders for s (investment rate), d (depreciation rate), A (productivity), and k0 (capital per person in year 0) and a switch to a ratio scale.

**Source.** Adapted from Fig. 5.13 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- Output drops at once in year 0, by about 21 percent, and then grows back. Growth is fastest right after the shock, when the economy is furthest below its steady state.
- Studies of cities rebuilt after wars, such as Hiroshima, Nagasaki and the bombed provinces of Vietnam, find this kind of recovery within one generation.

**Your turn.** Does a larger disaster take *proportionally* longer to recover from? In which year is output
back within 1 percent of $y^* = 2$? Compare shares of 0.3, 0.5 and 0.9, which are $k_0 = 5.6$, 4 and 0.8.
The numbers are in `pm.solow().change(k0=4).simulate(years=90).data`.

**Hint**

The farther below the steady state, the faster the growth. A bigger shock starts the recovery with higher growth rates.

## Concluding remarks

- The Solow model makes capital **endogenous**. Its two key equations, the production function (1) and capital accumulation (2), say that capital grows when investment $\bar{s}y$ exceeds depreciation $\bar{d}k$. It stops growing at the **steady state**, equations (3) and (4): $k^* = (\bar{s}\bar{A}/\bar{d})^{3/2}$ and $y^* = (\bar{s}/\bar{d})^{1/2}\bar{A}^{3/2}$.
- The elasticities of $y^*$ are $3/2$ for productivity and only $1/2$ for the investment rate, so productivity differences explain most income gaps between countries (equation 7).
- Because of **diminishing returns** to capital, capital accumulation cannot be the engine of long-run growth: output per person settles at a constant $y^*$.
- Changes in $\bar{s}$, $\bar{d}$ or $\bar{n}$ change the *level* of the steady state. The economy then grows or shrinks for a while, and fastest when it is farthest from the steady state (the **principle of transition dynamics**, equation 6). Population growth works like extra depreciation, equations (8) and (9).
- The data agree with the model on capital-output ratios (equation 5) and on catch-up within the OECD. But for the world as a whole, productivity differences, not investment, explain most of the gap between rich and poor countries.
- The next chapter looks for the engine of long-run growth: new **ideas**.

## Practice problems

These problems put the Solow model to work in three ways, at three levels (Basic, Intermediate and Challenge): **conceptual problems** apply its equations to real growth stories, **data-based problems** send you back to this chapter's Penn World Table files, and **modeling problems** answer policy questions with the chapter's interactive diagrams. Try each problem on your own first, and only then open its Hint and its Solution. The sliders of the modeling problems work on this page and in Colab (open the notebook with the badge at the top).

### Conceptual problems

**Problem 1 (Basic): Can investment alone keep growth going?** In the 1950s and 1960s the Soviet Union grew fast, largely by investing massively in factories and machines. [Krugman (1994)](https://www.foreignaffairs.com/articles/asia/1994-11-01/myth-asias-miracle) argued that growth driven by more inputs, rather than by higher productivity, runs into diminishing returns and must slow down. [Easterly and Fischer (1995)](https://doi.org/10.1093/wber/9.3.341) found that Soviet growth slowed from 1950 to 1987 because the returns to capital fell, while productivity growth stayed roughly constant. Use equation (4), and hold $\bar{A}$ and $\bar{d}$ fixed.

(a) A planner raises the investment rate in steps of 10 points: from 0.2 to 0.3, then to 0.4, then to 0.5. By what percentage does steady-state output per person $y^*$ rise at each step?

(b) Start from $\bar{s} = 0.4$. What is the largest rise in $y^*$ that any investment rate could deliver, and how much would people consume at that rate?

(c) In two or three sentences, use the model to explain why growth that relies on investment alone slows down.

**Hint**

With $\bar{A}$ and $\bar{d}$ fixed, equation (4) makes $y^*$ proportional to $\bar{s}^{1/2}$. So the ratio of two steady states is the square root of the ratio of the two investment rates. For (b), ask how large $\bar{s}$ can possibly be.

**Your answer:**

**Solution**

**(a)** Write equation (4) for the old and the new investment rate and divide. $\bar{A}$ and $\bar{d}$ cancel:

$$\frac{y^*_{new}}{y^*_{old}} = \left(\frac{\bar{s}_{new}}{\bar{s}_{old}}\right)^{1/2}.$$

- From 0.2 to 0.3: $1.5^{1/2} \approx 1.225$, so $y^*$ rises by 22.5 percent.
- From 0.3 to 0.4: $(4/3)^{1/2} \approx 1.155$, a rise of 15.5 percent.
- From 0.4 to 0.5: $1.25^{1/2} \approx 1.118$, a rise of 11.8 percent.

Each step moves another 10 percent of output from consumption to investment, but it buys a smaller and smaller gain.

**(b)** The investment rate cannot be larger than 1. At $\bar{s} = 1$, output per person would be $(1/0.4)^{1/2} = 2.5^{1/2} \approx 1.581$ times its level at $\bar{s} = 0.4$: at most 58 percent more. But consumption, $c^* = (1-\bar{s})y^*$, would be zero. All of output would go into replacing the capital that wears out.

**(c)** Because of diminishing returns, each new machine adds less output than the one before (the exponent $1/3$ on capital), but it adds the same $\bar{d}$ to depreciation. So a higher investment rate raises the steady state by less and less, and once the economy reaches its new steady state, growth stops. Investment alone gives a burst of growth during the transition, not growth that lasts. To keep growing, an economy must keep raising its productivity $\bar{A}$, which is the point of Krugman's argument and of the Soviet record. Chapter 6 shows where lasting productivity growth comes from.

**Problem 2 (Intermediate): Ethiopia's investment boom.** The World Bank credits Ethiopia's state-led development model with improving infrastructure and living standards ([World Bank](https://www.worldbank.org/en/country/ethiopia/overview)). In our Penn World Table data, Ethiopia's investment rate averaged 4.9 percent of GDP in 1990–1999 and 24.9 percent in 2010–2019. GDP per person rose from 666 dollars in 1999 to 2,439 dollars in 2019 (in 2021 dollars).

(a) Hold $\bar{A}$ and $\bar{d}$ fixed. By what factor would the rise in the investment rate alone raise Ethiopia's steady-state output per person?

(b) Suppose that Ethiopia was close to its steady state both in 1999 and in 2019. By what factor must productivity $\bar{A}$ have risen to explain the actual rise in GDP per person?

(c) Take logs of equation (4). What share of the rise in $\ln y$ does investment account for, and what share does productivity?

(d) Is the assumption of (b) plausible? If Ethiopia was still below its new steady state in 2019, is the true rise in $\bar{A}$ larger or smaller than your answer to (b)?

**Hint**

For (a), equation (4) makes $y^*$ proportional to $\bar{s}^{1/2}$. For (b), write equation (4) for both years and divide:
$y^*_{2019}/y^*_{1999} = (\bar{A}_{2019}/\bar{A}_{1999})^{3/2}\times(\bar{s}_{2019}/\bar{s}_{1999})^{1/2}$. Then solve for the productivity ratio. For (c), the log of a product is the sum of the logs.

**Your answer:**

**Solution**

**(a)** With $\bar{A}$ and $\bar{d}$ fixed, $y^*$ changes with the square root of the investment rate: $(24.9/4.9)^{1/2} = 5.08^{1/2} \approx 2.25$. A fivefold rise in the investment rate would, on its own, a bit more than double steady-state output per person.

**(b)** The actual rise is $2{,}439/666 \approx 3.66$. If both years are steady states, equation (4) gives

$$3.66 = \left(\frac{\bar{A}_{2019}}{\bar{A}_{1999}}\right)^{3/2}\times 2.25
\quad\Longrightarrow\quad
\frac{\bar{A}_{2019}}{\bar{A}_{1999}} = \left(\frac{3.66}{2.25}\right)^{2/3} \approx 1.38.$$

Productivity would have risen by about 38 percent in 20 years, or 1.6 percent a year.

**(c)** In logs, equation (4) for the two years gives

$$\ln\frac{y_{2019}}{y_{1999}} = \frac{3}{2}\ln\frac{\bar{A}_{2019}}{\bar{A}_{1999}} + \frac{1}{2}\ln\frac{\bar{s}_{2019}}{\bar{s}_{1999}}.$$

The investment term is $\ln 2.25 \approx 0.81$ and the total is $\ln 3.66 \approx 1.30$, so investment accounts for $\ln 2.25/\ln 3.66 \approx 0.63$ of the rise, and productivity for the remaining 0.37. This is unusual. Across countries, investment explains only a small part of income gaps (Key numbers under Fig. 3). Ethiopia is an exception because its investment rate rose fivefold.

**(d)** Probably not. Equation (6) says that capital moves only gradually toward a new steady state, so after only a decade or so of high investment Ethiopia was most likely still catching up in 2019, with $y_{2019}$ below its new steady state. The steady-state rise would then be larger than 3.66, and the rise in $\bar{A}$ needed to explain it larger than 38 percent. Our 38 percent is a lower bound. The same World Bank page adds that the model did not raise productivity enough to transform the economy, and in our data Ethiopia's investment rate fell back to 12.7 percent by 2023.

The numbers, as a check:

```python
inv_factor = (24.9 / 4.9) ** 0.5                    # (a) equation (4) with A and d fixed
income_factor = 2439 / 666                           # (b) the actual rise in y
A_factor = (income_factor / inv_factor) ** (2 / 3)
print(f"(a) investment factor: {inv_factor:.2f}")
print(f"(b) income factor: {income_factor:.2f}, implied productivity factor: {A_factor:.2f}")
print(f"(c) investment share of the rise in ln y: {np.log(inv_factor) / np.log(income_factor):.2f}")
```

It prints 2.25, then 3.66 and 1.38, then 0.63.

**Problem 3 (Challenge): Why doesn't capital flow to poor countries?** With diminishing returns, capital should earn much more where it is scarce, so savers in rich countries should be eager to invest in poor ones. [Lucas (1990)](https://ideas.repec.org/a/aea/aecrev/v80y1990i2p92-96.html) pointed out that a simple production model predicts a return to capital in India many times the return in the United States, and yet capital does not flow that way. In our data, GDP per person in the United States was 8.1 times that of India in 2023, and the average investment rates since 1990 were 23.8 percent (United States) and 25.0 percent (India).

(a) With $y = \bar{A}k^{1/3}$, the marginal product of capital is $MPK = \frac{1}{3}\bar{A}k^{-2/3}$. Show that $MPK = \frac{1}{3}\bar{A}^{3}y^{-2}$. If India and the United States had the same $\bar{A}$, how many times larger would India's MPK be in 2023?

(b) Lucas used a capital exponent of 0.4 and a U.S.–India income ratio of 15. Redo (a) for $y = \bar{A}k^{\alpha}$, and find his answer.

(c) Now let each country have its own $\bar{A}$, and suppose that both are in their steady states, with the same $\bar{d}$. Use equation (5) to find the ratio of their MPKs. What solves the puzzle?

**Hint**

Solve the production function for capital, $k = (y/\bar{A})^3$, and substitute it into the MPK. For (c), equation (5) gives $y^*/k^*$, and $MPK = \frac{1}{3}\,y/k$ (step 7 of the Model overview).

**Your answer:**

**Solution**

**(a)** From $y = \bar{A}k^{1/3}$ we get $k^{1/3} = y/\bar{A}$, so $k = (y/\bar{A})^3$ and

$$k^{-2/3} = \left(\frac{y}{\bar{A}}\right)^{-2} = \bar{A}^{2}y^{-2}
\quad\Longrightarrow\quad
MPK = \frac{1}{3}\bar{A}\cdot\bar{A}^{2}y^{-2} = \frac{1}{3}\bar{A}^{3}y^{-2}.$$

With the same $\bar{A}$, only $y$ differs, so $MPK_{India}/MPK_{US} = (y_{US}/y_{India})^{2} = 8.1^2 \approx 66$. A machine in India would earn about 66 times as much as the same machine in the United States.

**(b)** Now $MPK = \alpha\bar{A}k^{\alpha-1}$ and $k = (y/\bar{A})^{1/\alpha}$, so $k^{\alpha-1} = (y/\bar{A})^{(\alpha-1)/\alpha}$ and

$$MPK = \alpha\bar{A}^{1/\alpha}y^{(\alpha-1)/\alpha}
\quad\Longrightarrow\quad
\frac{MPK_{India}}{MPK_{US}} = \left(\frac{y_{US}}{y_{India}}\right)^{(1-\alpha)/\alpha}.$$

With $\alpha = 0.4$ the exponent is $0.6/0.4 = 1.5$, and $15^{1.5} \approx 58.1$: Lucas's famous factor of 58.

**(c)** In the steady state $k^*/y^* = \bar{s}/\bar{d}$ (equation 5), so

$$MPK^* = \frac{1}{3}\,\frac{y^*}{k^*} = \frac{1}{3}\,\frac{\bar{d}}{\bar{s}}.$$

Productivity has dropped out. With the same $\bar{d}$, $MPK_{India}/MPK_{US} = \bar{s}_{US}/\bar{s}_{India} = 23.8/25.0 \approx 0.95$: India's return would be about 5 percent *lower*, not 66 times higher. The puzzle came from assuming the same $\bar{A}$. India is poorer mainly because its productivity is lower (equation 7), and lower productivity also lowers what each machine earns. By the formula of (a), the two MPKs are equal when $\bar{A}_{India}/\bar{A}_{US} = (1/8.1)^{2/3} \approx 0.25$. When [Caselli and Feyrer (2007)](https://ideas.repec.org/a/oup/qjecon/v122y2007i2p535-568..html) measured MPKs across countries, they found them "remarkably similar". The policy lesson: more capital alone does not earn high returns in a poor country unless its productivity rises too.

### Data-based problems

**Problem 4 (Basic): Do rich countries invest more?** Equation (4) says that countries that invest more should be richer. Check this with the [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (the table `pm.data("growth")`) and the [World Bank income groups](https://datahelpdesk.worldbank.org/knowledgebase/articles/906519-world-bank-country-and-lending-groups) in the table `pm.data("groups")`. Compute each country's average investment rate since 1990, after dropping the implausible rows above 100 percent (see the warning under Fig. 3), and then the median of these averages in each income group. Do the medians rise with income?

**Hint**

Keep the rows with `(pwt.year >= 1990) & (pwt.investment_rate <= 100)`, average `investment_rate` by `country` with `groupby`, and attach the averages to the `groups` table with `.map` on its `country` column. Then use `groupby("income level")` and `.median()`.

**Your answer:**

**Solution**

We average the investment rate of each country, attach it to the income groups, and take the median in each group. The last three lines compare the result with the income gap.

```python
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

The medians are 14.0 percent for low-income countries, 20.1 percent for upper-middle-income, 21.0 percent for lower-middle-income and 26.3 percent for high-income countries. So broadly yes: high-income countries invest almost twice as large a share of output as low-income ones. But the two middle groups are out of order, so investment is not the only thing that differs between them.

The gap is also far too small to explain incomes. By equation (7), investment alone would make the high-income group $(26.3/14.0)^{1/2} \approx 1.37$ times richer, but its median GDP per person in 2023 is 22 times that of the low-income group. That is the lesson of the Key numbers under Fig. 3 again: productivity explains most of the gap. Keep in mind, too, that the link can run both ways: richer countries also find it easier to save. We use medians because a few tiny economies, such as Bermuda, have extreme investment rates that would pull a mean.

**Problem 5 (Intermediate): What depreciation rate do the capital data imply?** Equation (5) says that in the steady state $K/Y = \bar{s}/\bar{d}$. Turned around, a country's investment rate and its capital-output ratio imply a depreciation rate, $\bar{d} = \bar{s}/(K/Y)$. Use the data of Fig. 3 (the table `pm.data("capital output")`, from the [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/)).

(a) Compute the implied depreciation rate of every country. What is the median? Which five countries have the lowest values, and which five the highest?

(b) The capital stocks in this file were built with a depreciation rate of 5 percent (see the Sources note under Fig. 3), yet most implied rates are higher. Add each country's average annual growth of GDP per person from 1990 to 2023, and find the correlation between this growth rate and the implied rate.

(c) Explain (b). Start from the capital accumulation equation, $\Delta K_{t+1} = \bar{s}Y_t - \bar{d}K_t$, and suppose that $K$ and $Y$ both grow at the rate $g$, so that $K/Y$ stays constant. What is $\bar{s}/(K/Y)$ then?

**Hint**

(a) The investment rate in the file is in percent, so divide it by 100 before you divide by `capital_output`. (b) The data of a figure such as Fig. 8 are in its `.data`, here `pm.facts.growth_and_income(start=1990, measure="output").data`, with one row for each country. If `a` and `b` are two columns, `a.corr(b)` is their correlation. (c) Divide the accumulation equation by $K_t$. When $K/Y$ is constant, $K$ grows at the same rate as $Y$.

**Your answer:**

**Solution**

**(a) and (b)** The code computes the implied rate, sorts the countries by it, and then adds the growth rate of each country.

```python
ky = pm.data("capital output").set_index("country")
ky["d_implied"] = ky.investment_rate / 100 / ky.capital_output       # equation (5) solved for d
ky["growth"] = pm.facts.growth_and_income(start=1990, measure="output").data.growth
ky = ky.sort_values("d_implied")
print(f"Median implied depreciation rate: {ky.d_implied.median():.3f}")
print(ky[["d_implied", "growth"]].head(5).round(3))
print(ky[["d_implied", "growth"]].tail(5).round(3))
print(f"Correlation of growth and the implied rate: {ky.growth.corr(ky.d_implied):.2f}")
```

The median implied rate is 0.081, well above 0.05. The lowest values belong to Barbados, Lesotho, Zimbabwe, the Central African Republic and South Africa, and the highest to Ghana, Ethiopia, Tanzania, Egypt and Syria. The correlation with growth is 0.57: the faster a country grew, the higher its implied rate. Four of the five at the bottom, all but South Africa, even saw GDP per person fall.

**(c)** Divide the accumulation equation by $K_t$:

$$\frac{\Delta K_{t+1}}{K_t} = \bar{s}\,\frac{Y_t}{K_t} - \bar{d}.$$

If $K/Y$ stays constant, capital grows at the same rate $g$ as output, so $g = \bar{s}/(K/Y) - \bar{d}$, or

$$\frac{\bar{s}}{K/Y} = \bar{d} + g.$$

Equation (9) is the special case in which output grows at the rate of population growth, $g = \bar{n}$. So the "implied depreciation rate" is really depreciation plus the growth rate of total GDP. In a growing economy, investment must also equip the new workers and keep up with rising output, just as population growth acted like extra depreciation in Fig. 11. With $\bar{d} = 0.05$, a median of 0.081 would mean that total GDP grows by about $0.081 - 0.05 = 0.031$, or 3 percent a year. Fast-growing countries need more investment just to keep $K/Y$ constant, so their implied rates are higher. The correlation is not perfect, because many countries are not at a steady state and because our growth rate leaves out population growth.

**Problem 6 (Challenge): Catch-up among countries that invest alike.** Fig. 9 showed that, across the whole world, poor countries did not grow much faster than rich ones. The Solow model predicts catch-up only among countries that share a steady state, which economists call **conditional convergence**. Test it with the table `pm.data("growth")` for 1990–2023, dropping Venezuela as in the Key numbers under Fig. 3.

(a) For all countries with data, fit a straight line of the average annual growth of GDP per person from 1990 to 2023 on the natural log of GDP per person in 1990. What is the slope?

(b) Split the countries in two halves at the median of their average investment rate since 1990 (computed after dropping the rows above 100 percent). Fit the same line within each half. In which half is catch-up stronger?

(c) Explain the result with equation (4) and the principle of transition dynamics. Why is a split by the investment rate only a rough way to group countries with similar steady states?

**Hint**

`np.log(...)` takes natural logs, and `np.polyfit(x, y, 1)` returns the slope and the intercept of the best-fitting straight line. A negative slope means that the countries that started poorer grew faster. For (c), list the parameters that determine $y^*$ in equation (4), and ask which of them the split makes similar.

**Your answer:**

**Solution**

**(a) and (b)** The code builds one row per country with its growth rate, its log GDP per person in 1990 and its investment rate, then fits the three lines.

```python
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

For all 181 countries the slope is −0.58. A country half as rich as another in 1990 (a log difference of $\ln 2 \approx 0.69$) grew on average only $0.69 \times 0.58 \approx 0.40$ points a year faster. Among the 91 countries that invest at least the median rate, the slope is −1.11: half as rich meant about 0.77 points faster growth. Among the 90 that invest less, it is only −0.33, or about 0.23 points. Catch-up is much stronger among the high investors.

**(c)** By the principle of transition dynamics (equation 6), a country grows fast when it is far below *its own* steady state. Equation (4) says that the steady state depends on $\bar{s}$, $\bar{A}$ and $\bar{d}$ (and on $\bar{n}$, equation 9). Across the whole world, many poor countries are poor because their steady state is low, so being poor does not mean being far below one's steady state, and they do not grow faster (Fig. 9). Within a group of countries with similar investment rates, steady states are more alike, so a poor country is more often a country that is far below its steady state, and it grows faster.

The split is only rough. It makes $\bar{s}$ similar, but productivity $\bar{A}$, which enters $y^*$ with the larger exponent $3/2$, still differs a lot within each half, and so do $\bar{n}$ and $\bar{d}$. The low-investment half shows little catch-up, as we would expect if its members are poor mainly because their own steady states are low. The result does not hinge on one country: Bosnia and Herzegovina's 1990 value (1,263 dollars, next to 15,127 for Croatia) looks implausibly low, but without it the slope of the high-investment half is still −1.04.

### Modeling problems

**Problem 7 (Basic): Storms that wear out capital faster.** A hypothetical coastal economy sits in the chapter's baseline steady state ($\bar{s} = 0.4$, $\bar{d} = 0.10$, $\bar{A} = 1$, so $k^* = 8$ and $y^* = 2$). More frequent storms and floods raise the depreciation rate for good to $\bar{d} = 0.12$, the experiment of Fig. 6. The sliders below redraw the Solow diagram of Fig. 1 with the economy starting at its old steady state, $k_0 = 8$.

(a) Set $\bar{d} = 0.12$. What is the new steady state $k^*$, and does capital start to rise or to fall?

(b) The government considers a subsidy that raises the investment rate to $\bar{s} = 0.48$, which keeps $k^*$ at 8. Compare steady-state consumption per person, $c^* = (1-\bar{s})y^*$, with the subsidy and without it. Which option leaves people more to consume?

**Hint**

Read the net investment at $k_0$ above the graph, and $k^*$ in the graph. For (b), `pm.solow(s=..., d=...)["c*"]` gives steady-state consumption.

```python
pm.solow(k0=8).plot()
```

![The Solow diagram of an economy that starts in its steady state: investment equals depreciation, and output stays at 2.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch05/ch05-problem07-solow-diagram-in-the-steady-state.webp)

Static view: The Solow diagram of Islandia. Year 0: investment adds 0.8 to capital per person, and depreciation takes away 0.8. Net investment is zero: this is the steady state. This economy does not move. Raise s, and then press Play: does output per person grow forever? Left panel: Investment and depreciation (vertical axis) against Capital per person, k (horizontal axis). Right panel: Output per person, y (vertical axis) against Year (horizontal axis). The blue curve is investment. The black line is depreciation. The blue curve and the black line cross at the steady state, k\*. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html#modeling-problems) has live sliders for s (investment rate), d (depreciation rate), A (productivity), and k0 (capital per person in year 0) and a Play button that moves the years.

**Source.** The model of Fig. 1 above, adapted from Fig. 5.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**Your answer:**

**Solution**

**(a)** With $\bar{d} = 0.12$ the graph shows $k^* = 6.09$ and a net investment of −0.16 at $k_0 = 8$. Depreciation, $0.12 \times 8 = 0.96$, is now larger than investment, $0.4 \times 2 = 0.8$, so capital starts to fall. It falls toward $k^* = (0.4/0.12)^{3/2} \approx 6.09$, about 24 percent less capital, and output per person falls toward $y^* = (0.4/0.12)^{1/2} \approx 1.83$, 8.7 percent below 2.

**(b)** Without the subsidy, $c^* = 0.6 \times 1.826 \approx 1.095$. With it, $y^* = (0.48/0.12)^{1/2} = 2$ as before, but $c^* = 0.52 \times 2 = 1.04$.

```python
without, subsidy = pm.solow(s=0.4, d=0.12), pm.solow(s=0.48, d=0.12)
print(f"k* without the subsidy: {without['k*']:.2f}")
print(f"c* without the subsidy: {without['c*']:.3f}   with the subsidy: {subsidy['c*']:.3f}")
```

It prints 6.09, then 1.095 and 1.040. Doing nothing leaves people *more* to consume in the long run, even though output per person is lower. The subsidy keeps output at 2, but people must hand 48 instead of 40 percent of it to investment, and all the extra investment does is replace the capital that the storms destroy. This economy already invests more than the rate that maximizes consumption (see Problem 10), so investing even more makes things worse. Both options leave consumption below its old level of 1.2: the storms make people poorer either way.

**Problem 8 (Intermediate): A tax break for investment.** In 2017 the U.S. Tax Cuts and Jobs Act raised "bonus depreciation" from 50 to 100 percent, so that firms could deduct the full cost of qualifying equipment from their taxable income in the year they put it to use ([IRS](https://www.irs.gov/newsroom/new-rules-and-limitations-for-depreciation-and-expensing-under-the-tax-cuts-and-jobs-act)). Tax breaks like this aim to raise the investment rate. A hypothetical economy sits in the chapter's baseline steady state ($\bar{s} = 0.4$, $\bar{d} = 0.1$, $\bar{A} = 1$, $y^* = 2$), and its government wants a tax break that raises long-run output per person by 10 percent, to 2.2. The sliders below re-run Fig. 5, where the investment rate changes in year 0.

(a) Between which two slider values of $\bar{s}'$ does the target lie? Then find the exact value with equation (4).

(b) Set $\bar{s}' = 0.48$. How fast does output per person grow in the first year?

(c) With `simulate`, find the first year in which output per person, after the exact change of (a), has covered at least half of the distance from $y^* = 2$ to $y^{**} = 2.2$.

(d) What investment rate would a 20 percent target need? Compare the two rises in the investment rate.

**Hint**

In equation (4), $y^*$ is proportional to $\bar{s}^{1/2}$, so raising $y^*$ by the factor 1.1 needs $\bar{s}$ to rise by the factor $1.1^2$. For (c), `pm.solow().change(s=...).simulate(years=60).data` is a table with one row for each year. Keep the rows in which `y` is at least 2.1, and take the first one.

```python
pm.solow().change(s=0.44).plot("transition")
```

![Output per person after a tax break raises the investment rate from 0.4 to 0.44: a small rise from 2 to 2.1.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch05/ch05-problem08-output-after-a-tax-break-for-investment.webp)

Static view: Output per person in Islandia. In the first year, output per person grows by 0.3 percent. With s = 0.44 instead of 0.4, output per person in year 0 stays at 2, and after 60 years it is 2.1 instead of 2. Horizontal axis: Year. Vertical axis: Output per person, y. Solid lines show the economy after the change, and dashed lines show it without the change. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html#modeling-problems) has live sliders for s (investment rate), d (depreciation rate), A (productivity), and k0 (capital per person in year 0) and a switch to a ratio scale.

**Source.** The model of Fig. 5 above, adapted from Fig. 5.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**Your answer:**

**Solution**

**(a)** The steady state is $y^{**} = 2.19$ at $\bar{s}' = 0.48$ and $2.21$ at $0.49$, so the target lies between the two. Exactly, equation (4) gives $y^{**}/y^* = (\bar{s}'/0.4)^{1/2} = 1.1$, so $\bar{s}' = 0.4 \times 1.1^2 = 0.484$. The tax break must raise investment by 8.4 points of GDP.

**(b)** The sentence above the graph says 0.7 percent. In year 0 capital rises from 8 to $8 + 0.48 \times 2 - 0.1 \times 8 = 8.16$, so output in year 1 is $8.16^{1/3} \approx 2.013$, a rise of 0.66 percent. After that, growth slows down year by year as the economy approaches $y^{**}$.

**(c) and (d)**

```python
s_target = 0.4 * 1.1 ** 2                              # (a) from equation (4)
path = pm.solow().change(s=s_target).simulate(years=60).data
halfway = path[path.y >= 2.1].index[0]                 # (c) the first year with half of the gain
print(f"(a) s' = {s_target:.3f} gives y** = {pm.solow(s=s_target)['y*']:.3f}")
print(f"(c) half of the gain is reached {halfway} years after the change")
print(f"(d) s' for a 20% gain: {0.4 * 1.2 ** 2:.3f}")
```

Half of the gain arrives only ten years after the change: the transition is slow. A 20 percent target needs $\bar{s}' = 0.4 \times 1.2^2 = 0.576$, a rise of 17.6 points, more than twice the 8.4 points of the 10 percent target. Because $y^*$ rises only with the square root of $\bar{s}$, each extra percent of income costs more investment than the one before. Note also what the policy does to consumption: at $\bar{s}' = 0.484$, $c^{**} = 0.516 \times 2.2 \approx 1.135$, below today's 1.2 (see Problems 7 and 10). Higher output is not the same as higher living standards.

**Problem 9 (Intermediate): A demographic dividend for sub-Saharan Africa?** In 2024 the population of sub-Saharan Africa grew by 2.4 percent, against 1.0 percent for the world as a whole ([World Bank](https://data.worldbank.org/indicator/SP.POP.GROW?locations=ZG-1W)). The sliders below re-run the model of Fig. 11 for a hypothetical economy with $\bar{d} = 0.05$ and $\bar{A} = 1$ (illustrative values, not estimates for any real country), starting from $\bar{s} = 0.3$ and $\bar{n} = 0.024$.

(a) In a steady state, investment per person, $\bar{s}y^*$, only keeps capital per person constant: part of it equips the newcomers, $\bar{n}k^*$, and the rest replaces worn-out capital, $\bar{d}k^*$. In the graph, the newcomers' part is the gap between the solid line and the dotted gray line at $k^*$. What share of investment goes to the newcomers at $\bar{n} = 0.024$? Read $k^*$ in the graph, then show that the share equals $\bar{n}/(\bar{n}+\bar{d})$. What is the share in the steady state with the world's $\bar{n} = 0.010$?

(b) Put $\bar{n}$ back at 0.024. Which investment rate gives the same $y^*$ as the steady state with $\bar{n} = 0.010$?

(c) In the steady state with $\bar{n} = 0.010$, how fast does total GDP grow? Explain why the economy is richer per person even though its total GDP grows more slowly.

(d) The UN Population Fund calls the growth that can follow a rise in the working-age share of the population a "demographic dividend" ([UNFPA](https://www.unfpa.org/demographic-dividend)). Does our model capture that channel?

**Hint**

For (a), the steady state is where the investment curve meets the line $(\bar{n}+\bar{d})k$, so you can replace $\bar{s}y^*$ by $(\bar{n}+\bar{d})k^*$. For $y^*$, use `pm.solow(s=..., d=..., n=...)["y*"]`. In equation (9), $y^*$ depends on $\bar{s}$ and $\bar{n}+\bar{d}$ only through the ratio $\bar{s}/(\bar{n}+\bar{d})$. For (d), ask whom the model counts as a worker.

```python
pm.solow(s=0.3, n=0.024, d=0.05).plot()
```

![The Solow diagram with the numbers of Sub-Saharan Africa in the problem (the title of the graph still says Islandia): the steady state of capital is 8.16.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch05/ch05-problem09-solow-diagram-sub-saharan-africa.webp)

Static view: The Solow diagram of Islandia. Year 0: investment adds 0.604 to capital per person, and depreciation and population growth take away 0.604. Capital per person does not change: this is the steady state. This economy does not move. Raise s, and then press Play: does output per person grow forever? Left panel: Investment and (n̄ + d̄)k (vertical axis) against Capital per person, k (horizontal axis). Right panel: Output per person, y (vertical axis) against Year (horizontal axis). The blue curve is investment. The black line is depreciation and population growth together, and the dotted gray line is depreciation alone. The blue curve and the black line cross at the steady state, k\*. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html#modeling-problems) has live sliders for s (investment rate), d (depreciation rate), A (productivity), n (population growth rate), and k0 (capital per person in year 0) and a Play button that moves the years.

**Source.** The model of Fig. 11 above, adapted from Fig. 5.11 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**Your answer:**

**Solution**

**(a)** At $\bar{n} = 0.024$ the steady state is $k^* = 8.16$ and $y^* = 2.01$. Investment per person is $0.3 \times 2.013 \approx 0.604$, and equipping the newcomers takes $0.024 \times 8.163 \approx 0.196$ of it, a share of 32.4 percent. The other $0.05 \times 8.163 \approx 0.408$ replaces worn-out capital. In general, the steady state is where the investment curve meets the line, $\bar{s}y^* = (\bar{n}+\bar{d})k^*$, so

$$\frac{\bar{n}k^*}{\bar{s}y^*} = \frac{\bar{n}k^*}{(\bar{n}+\bar{d})k^*} = \frac{\bar{n}}{\bar{n}+\bar{d}} = \frac{0.024}{0.074} \approx 0.324.$$

The share depends neither on $\bar{s}$ nor on $\bar{A}$. With $\bar{n} = 0.010$ it falls to $0.010/0.060 \approx 0.167$: about a sixth of investment instead of a third. With fewer newcomers to equip, more of each year's investment raises capital per person, and $k^*$ rises from 8.16 to 11.18.

**(b)** Equation (9) depends only on $\bar{s}/(\bar{n}+\bar{d})$. With $\bar{n} = 0.010$ the steady state has $y^* = 2.24$, against 2.01 at $\bar{n} = 0.024$. At $\bar{n} = 0.024$, the same $y^*$ needs $\bar{s} = 0.3 \times 0.074/0.060 = 0.37$. Slower population growth is worth as much as 7 more points of investment. Unlike more investment, it does not take anything away from consumption: $c^* = 0.7 \times 2.236 \approx 1.565$ with slower population growth, against $0.63 \times 2.236 \approx 1.409$ with $\bar{s} = 0.37$, about the same as the 1.409 we started from.

```python
for n_growth in (0.024, 0.010):
    economy = pm.solow(s=0.3, d=0.05, n=n_growth)
    k_ss, y_ss = economy["k*"], economy["y*"]
    newcomers = n_growth * k_ss / (0.3 * y_ss)           # (a) the share of investment that equips newcomers
    print(f"(a) n = {n_growth:.3f}: k* = {k_ss:.2f}, y* = {y_ss:.3f}, newcomers' share {100 * newcomers:.1f}%")
s_same = 0.3 * (0.024 + 0.05) / (0.010 + 0.05)
print(f"(b) s = {s_same:.2f} with n = 0.024 gives y* = {pm.solow(s=s_same, d=0.05, n=0.024)['y*']:.3f}")
```

**(c)** In the steady state, total GDP grows at the rate $\bar{n}$: 1.0 percent a year instead of 2.4 percent. The economy adds fewer people each year, so its total output grows more slowly. But living standards depend on output *per person*, and that is higher: $y^* = 2.24$ instead of 2.01, or $(0.074/0.060)^{1/2} \approx 1.111$ times as much, 11.1 percent more.

**(d)** No. In the model the number of workers is the population: $L_t$ grows at $\bar{n}$, and age plays no role. The model captures only the capital channel, fewer newcomers to equip with machines. A falling birth rate also raises, for a while, the share of people of working age, and with more workers per person, output per person rises further. That is the dividend the UNFPA describes, so our 11.1 percent understates the possible gain.

**Problem 10 (Challenge): Should China invest less?** China invests an unusually large share of its output. Its total capital formation was 41.6 percent of GDP in 2023, and the IMF has urged the government to "rebalance demand toward consumption" ([IMF](https://www.imf.org/en/News/Articles/2024/07/31/pr24295-china-imf-exec-board-concludes-2024-art-iv-consult)). Would a lower investment rate be good for China's consumers? Use the Solow diagram with output (Fig. 2), with the chapter's $\bar{d} = 0.1$ and $\bar{A} = 1$.

(a) In the Your turn of Fig. 2 you looked on the slider for the investment rate that maximizes steady-state consumption per person, $c^* = (1-\bar{s})y^*$; economists call it the **golden-rule** investment rate. Now derive it with equation (4). Then show that, for $y = \bar{A}k^{\alpha}$, it equals the capital exponent $\alpha$.

(b) Set $\bar{s} = 0.42$ on the slider, then $\bar{s} = 0.33$, and compare $c^*$ in the graph. By how much would a cut from 0.42 to the golden-rule rate raise $c^*$?

(c) Use `simulate` to follow consumption per person year by year when the investment rate falls from 0.42 to $1/3$ in year 0. Is there any year in which people consume less than before the cut?

(d) What does the model say about the IMF's advice? Name one reason why the model's answer may not carry over to China.

**Hint**

Maximize $\ln c^* = \ln(1-\bar{s}) + \frac{1}{2}\ln\bar{s}$ plus terms without $\bar{s}$: set its derivative with respect to $\bar{s}$ to zero. For a general $\alpha$, the steady state is $y^* = \bar{A}^{1/(1-\alpha)}(\bar{s}/\bar{d})^{\alpha/(1-\alpha)}$. For (c), the table of `simulate` has consumption per person in its column `c`.

```python
pm.solow(s=0.42).plot("output")
```

![Output, investment, and consumption with the investment rate of China, 0.42 (the title of the graph still says Islandia): consumption is 1.19.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch05/ch05-problem10-output-and-consumption-in-china.webp)

Static view: The Solow diagram with output, Islandia. In the steady state, output per person is 2.05. Investment uses 0.861 of it, and people consume 1.19. Raise s step by step. Output rises, but does consumption also rise? Horizontal axis: Capital per person, k. Vertical axis: Output and its uses, per person. The three curves are output, investment, and depreciation. The thick bar is consumption in the steady state, c\*. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html#modeling-problems) has live sliders for s (investment rate), d (depreciation rate), and A (productivity).

**Source.** The model of Fig. 2 above, adapted from Fig. 5.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**Your answer:**

**Solution**

**(a)** By equation (4), $c^* = (1-\bar{s})(\bar{s}/\bar{d})^{1/2}\bar{A}^{3/2}$. In logs,

$$\ln c^* = \ln(1-\bar{s}) + \tfrac{1}{2}\ln\bar{s} - \tfrac{1}{2}\ln\bar{d} + \tfrac{3}{2}\ln\bar{A}.$$

Setting the derivative with respect to $\bar{s}$ to zero:

$$-\frac{1}{1-\bar{s}} + \frac{1}{2\bar{s}} = 0 \quad\Longrightarrow\quad 2\bar{s} = 1-\bar{s} \quad\Longrightarrow\quad \bar{s} = \frac{1}{3}.$$

For a general $\alpha$, $\ln c^* = \ln(1-\bar{s}) + \frac{\alpha}{1-\alpha}\ln\bar{s}$ plus terms without $\bar{s}$, so

$$-\frac{1}{1-\bar{s}} + \frac{\alpha}{(1-\alpha)\bar{s}} = 0 \quad\Longrightarrow\quad (1-\alpha)\bar{s} = \alpha(1-\bar{s}) \quad\Longrightarrow\quad \bar{s} = \alpha.$$

Neither $\bar{d}$ nor $\bar{A}$ matters. A higher $\bar{s}$ raises output but lowers the share of it that people consume, and at $\bar{s} = \alpha$ the two effects just balance. At that point the return on capital equals depreciation: with the formula of step 7, $\frac{1}{3}\,\bar{d}/\bar{s} = \bar{d}$ when $\bar{s} = 1/3$.

**(b)** The graph shows $c^* = 1.19$ at $\bar{s} = 0.42$ and $1.22$ at $0.33$. More exactly, $c^* = 0.58 \times 2.049 \approx 1.189$ at 0.42 and $\frac{2}{3}\times 1.826 \approx 1.217$ at $1/3$: a gain of 2.4 percent. The gain is small because $c^*$ is flat near its peak.

**(c)**

```python
c = pm.solow(s=0.42).change(s=1 / 3).simulate(years=85).data.c
print(f"Before the cut: c = {pm.solow(s=0.42)['c*']:.3f}")
print(f"Year 0: c = {c[0]:.3f}   year 20: c = {c[20]:.3f}   year 85: c = {c[85]:.3f}")
print(f"Lowest c from year 0 on: {c.min():.3f}")
```

Consumption jumps from 1.189 to 1.366 in year 0, 14.9 percent more, because people now consume two thirds of an output that has not changed yet, instead of 58 percent. Then it slowly declines, to 1.256 after 20 years and 1.218 after 85 years, as capital falls toward the new steady state, where $c^* = 1.217$. It never drops below its old level: no year is worse. An economy that invests more than the golden-rule rate can consume more in every year by investing less. Economists call such an economy *dynamically inefficient*.

**(d)** Inside the model, the IMF's advice is right: for an economy that invests 42 percent of output with a capital exponent of $1/3$, investing less raises consumption now and later. Two reasons for caution. First, by (a), the golden-rule rate equals the capital exponent; if capital's share of income in China were well above one third, the golden-rule rate would be higher too and the case for a cut would be weaker. Second, the Solow model is a long-run model in which whatever is not invested is consumed. It says nothing about the short-run risk that a sudden fall in investment lowers demand and output, the question that Chapters 9 to 13 take up.
