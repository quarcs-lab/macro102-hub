# 4. A Model of Production

Source: [4. A Model of Production](https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html) · [Quarto source](https://github.com/quarcs-lab/macro102-site/blob/main/src/ch04-a-model-of-production.qmd). Faithful Markdown adaptation for reading and tutor knowledge uploads. Saved results are reproduced from the accompanying notebook; code is not executed by this document. Source book: Carlos Mendez, [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).

**Contents**

- [Learning goals](#learning-goals)
- [Model overview](#model-overview)
  - [The production model](#the-production-model)
  - [Development accounting: capital and TFP across countries](#development-accounting-capital-and-tfp-across-countries)
- [Model in code](#model-in-code)
  - [Setup](#setup)
  - [Type the model](#type-the-model)
  - [The model in one line](#the-model-in-one-line)
  - [Checking the key results](#checking-the-key-results)
- [The production function and its equilibrium](#the-production-function-and-its-equilibrium)
  - [Fig. 1: The diminishing marginal product of capital](#fig-1-the-diminishing-marginal-product-of-capital)
  - [Fig. 2: Supply and demand for capital and labor](#fig-2-supply-and-demand-for-capital-and-labor)
- [Capital income and the stock market](#capital-income-and-the-stock-market)
  - [Fig. 3: The S&P 500 stock price index](#fig-3-the-sp-500-stock-price-index)
- [Comparing the model with the data](#comparing-the-model-with-the-data)
  - [Fig. 4: Predicted per capita GDP in the production model](#fig-4-predicted-per-capita-gdp-in-the-production-model)
  - [Fig. 5: The model's prediction for per capita GDP](#fig-5-the-models-prediction-for-per-capita-gdp)
- [Total factor productivity](#total-factor-productivity)
  - [Fig. 6: The U.S. and Chinese production functions](#fig-6-the-us-and-chinese-production-functions)
  - [Fig. 7: Measuring TFP so the model fits exactly](#fig-7-measuring-tfp-so-the-model-fits-exactly)
- [Reform and growth: China and Russia](#reform-and-growth-china-and-russia)
  - [Fig. 8: Per capita GDP in China and Russia](#fig-8-per-capita-gdp-in-china-and-russia)
- [Concluding remarks](#concluding-remarks)
- [Practice problems](#practice-problems)
  - [Conceptual problems](#conceptual-problems)
  - [Data-based problems](#data-based-problems)
  - [Modeling problems](#modeling-problems)


![Mind map of Chapter 4: A Model of Production](https://quarcs-lab.github.io/macro102-hub/ai/img/ch04/ch04-mind-map.webp)

Chapter mind map: Mind map of Chapter 4: A Model of Production. The original overview image is reproduced locally.

[Open AI Notebook](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch04-a-model-of-production.ipynb) [Open Lecture Slides](https://quarcs-lab.github.io/macro102-site/slides/ch04/) [Open Video Overview](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-4) [Open AI Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-4) [Open Data Apps](https://quarcs-lab.github.io/macro102-site/apps/ch04-data-apps.html) [Open Model Apps](https://quarcs-lab.github.io/macro102-site/apps/ch04-model-apps.html) [Open Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch04.html) [Open AI Gemini Notebook](https://quarcs-lab.github.io/macro102-hub/tutors.html) [Open Japanese Podcast](https://quarcs-lab.github.io/macro102-site/podcasts/ja/study/chapter-04.html) [Open PWT Snapshots](https://quarcs-lab.github.io/macro102-site/apps/pwt-snapshots.html) [Open GMD Snapshots](https://quarcs-lab.github.io/macro102-site/apps/gmd-snapshots.html)

## Learning goals

Why are some countries so much richer than others? This chapter builds a first model to answer
that question. By the end of it you will be able to:

- write down the **Cobb-Douglas production function** and derive, with the rules for exponents, its
  constant returns to scale and its **diminishing marginal products**;
- derive the marginal products and the firm's hiring rules from profit maximization, and solve the
  model's five equations step by step for the equilibrium wage, rental price of capital, output and
  output per person;
- show that labor gets two-thirds of output and capital one-third, so that firms make zero profit;
- read the **comparative statics** of the equilibrium as elasticities: what more capital, more workers or
  higher productivity do to output, the wage and the rental price;
- derive the **development-accounting** split of an income gap into a capital part and a TFP part, and
  compare the model's predictions with data on 111 countries;
- measure **total factor productivity (TFP)** as the part of income the model cannot explain with capital;
- type the model as equations in Python, solve it and draw it in one line of code with **pymacro102**, the Python
  library of this book, and compare countries in a data table with pandas.

## Model overview

Come back to **Islandia**, the small imaginary island country of this book. Its people make one all-purpose good, counted in tons per year, with two inputs: workers and machines (its capital: boats, nets, workshops). Think of all of Islandia's firms as one company, **Harbor Boatworks**, that rents every machine and hires every worker on the island. How much can Islandia make with what it has, and how is the output split between the workers and the owners of the machines? And if Islandia is poorer than another country, is that because it has fewer machines, or because it uses them less well? The production model answers both questions.

**The big idea**

**The question.** Why does a worker in a rich country produce many times more than a worker in a poor one?

**The answer in one sentence.** More machines per worker raise output, but with diminishing returns, so most of the gap between rich and poor countries comes from how well they combine their inputs: **total factor productivity (TFP)**.

**What goes in and what comes out.** We choose productivity and the numbers of machines and workers. The model gives back output, the wage, the rental price of a machine, the income shares and output per person. Turned around, it measures TFP from data.

**Road map.**

1. [The production model](#the-production-model): the [assumptions](#assumptions), [solving the model](#solving-the-model) from the firm's choice to the market prices, and [what the model predicts](#what-the-model-predicts).
2. [Development accounting: capital and TFP across countries](#development-accounting-capital-and-tfp-across-countries): the [assumptions](#assumptions-1), [the steps](#solving-the-model-1) that measure TFP and split an income gap, and [what they show](#what-the-model-predicts-1).
3. [Model in code](#model-in-code): the same equations in Python, checked with numbers. Every later section uses them in one line.

**Notation.** A bar over a letter marks a **parameter**: a number we take as given from outside the model. Letters without a bar are **endogenous variables**: the model determines them. In the code we write `A`, `K` and `L`.

| Symbol | Meaning | Type |
|---|---|---|
| $Y, K, L$ | output (tons per year), machines and workers | endogenous |
| $r, w$ | rental price of a machine and wage, both in tons of the good | endogenous |
| $MPK, MPL$ | marginal products of capital and of labor | endogenous |
| $\Pi$ | profit of the representative firm | endogenous |
| $y, k$ | output and capital **per person**, $Y/L$ and $K/L$ | endogenous |
| $\bar{A}$ | productivity; across countries we call it TFP | parameter |
| $\bar{K}, \bar{L}$ | the machines and the workers Islandia has | parameters |
| $\bar{k}$ | capital per person, $\bar{K}/\bar{L}$ | parameter |
| $\alpha$ | exponent on capital in the code ($1/3$ in the text) | parameter |
| $w^*, Y^*, \dots$ | an asterisk marks an **equilibrium** value | notation |
| $\lambda$ | a factor that scales the inputs | notation |

### The production model

#### Assumptions

Five rules describe Islandia's economy in any given year.

**1. One good.** Islandia does not trade with other countries and makes a single good, counted in tons per year. We quote every price in tons of this good, so the good's own price is 1. A good that serves as the yardstick for all other prices is called the **numéraire**.

**2. Fixed amounts of the inputs.** Islandia has $\bar{L}$ workers and $\bar{K}$ machines. Both are parameters: this chapter takes them as given and does not ask where they came from. (The Solow model of [Chapter 5](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html) explains how the machines pile up.)

**3. Technology.** With $K$ machines and $L$ workers, Harbor Boatworks can make

$$Y = F(K, L) = \bar{A}K^{1/3}L^{2/3}, \tag{1}$$

the **Cobb-Douglas production function**. The inputs $K$ and $L$ have no bars here, on purpose: the function gives the output of *any* mix of inputs, not only of the mix Islandia owns. The positive number $\bar{A}$ is **productivity**. With the same machines and the same workers, a higher $\bar{A}$ means more tons.

**4. Price-taking firms that maximize profit.** Islandia has many identical firms. Each is too small to move the wage $w$ or the rental price of capital $r$, so it takes both prices as given. Each picks $K$ and $L$ to earn the largest profit it can. With constant returns to scale (shown next), the number of firms does not matter. So we treat them as one **representative firm**, Harbor Boatworks, that rents all the machines and hires all the workers.

**5. Markets clear.** The wage and the rental price move until Harbor Boatworks wants exactly the machines and the workers that Islandia has.

Equation (1) has two properties that drive the whole chapter. Both come from the rules for exponents, $(ab)^c = a^cb^c$ and $a^ca^d = a^{c+d}$ ([Appendix C.3](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.3-exponents-and-exponential-growth)).

*Constant returns to scale.* Scale both inputs by the same factor $\lambda > 0$:

$$F(\lambda K, \lambda L) = \bar{A}(\lambda K)^{1/3}(\lambda L)^{2/3} = \lambda^{1/3}\lambda^{2/3}\,\bar{A}K^{1/3}L^{2/3} = \lambda^{1/3+2/3}F(K,L) = \lambda F(K,L).$$

The exponents add up to one, so output rises in exact proportion to the inputs. A sum above one would give **increasing returns to scale**, and a sum below one **decreasing returns to scale**. Constant returns is a natural benchmark because a firm can always copy itself: if Harbor Boatworks opens a twin of its yard, with the same crew and machines, the twin makes as many tons as the first.

*Diminishing returns to one input.* Now scale the machines alone:

$$F(\lambda K, L) = \bar{A}(\lambda K)^{1/3}L^{2/3} = \lambda^{1/3}F(K,L).$$

Twice the machines with the same crew give only $2^{1/3} \approx 1.26$ times the output. Each new machine has fewer hands to run it, so it adds less than the one before. Take $\bar{A} = 1$ and the 64 workers of Fig. 1. One machine gives $1^{1/3}\times 64^{2/3} = 16$ tons, and eight machines give $8^{1/3}\times 64^{2/3} = 2\times 16 = 32$ tons. That is eight times the machines, but only twice the output.

Doubling machines and workers together doubles output, but adding machines alone runs into diminishing returns.

**Check your understanding**

**1.** Harbor Boatworks has 64 workers, and $\bar{A} = 1$. How many tons do 27 machines make? Compare the result with the 32 tons of 8 machines.

**Answer**

By equation (1), $Y = 27^{1/3}\times 64^{2/3} = 3\times 16 = 48$ tons. The machines more than triple, from 8 to 27, but output grows only by the factor $48/32 = 1.5$. That is diminishing returns to one input.

**2.** Islandia's workforce and its stock of machines both double. What happens to output, and to output per worker?

**Answer**

Output doubles, by constant returns to scale: $F(2K, 2L) = 2F(K, L)$. Output per worker, $Y/L$, stays the same, because twice the tons are shared by twice the workers.

#### Solving the model

**Step 1: the firm's problem.** Harbor Boatworks' profit is what it sells minus what it pays for machines and workers. The good's price is 1, so its sales are simply $Y$:

$$\max_{K,L}\ \Pi = F(K,L) - rK - wL.$$

**Step 2: the marginal products.** The **marginal product of capital**, $MPK$, is the extra output from one more machine, with the crew unchanged. The **marginal product of labor**, $MPL$, is the extra output from one more worker, with the machines unchanged. For small changes, these are the partial derivatives of $F$ ([Appendix C.7](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.7-derivatives-and-marginal-thinking)). Hold $L$ constant and apply the power rule, $\frac{d}{dK}K^{a} = aK^{a-1}$:

$$MPK = \frac{\partial F}{\partial K} = \frac{1}{3}\bar{A}K^{1/3-1}L^{2/3} = \frac{1}{3}\bar{A}K^{-2/3}L^{2/3}.$$

Two rewritings make this easier to read. First, $K^{-2/3}L^{2/3} = (L/K)^{2/3}$. Second, $K^{-2/3} = K^{1/3}/K$, so $\bar{A}K^{-2/3}L^{2/3} = \bar{A}K^{1/3}L^{2/3}/K = Y/K$. Together they give

$$MPK = \frac{1}{3}\bar{A}\left(\frac{L}{K}\right)^{2/3} = \frac{1}{3}\cdot\frac{Y}{K}.$$

Now hold $K$ constant instead and use $L^{2/3-1} = L^{-1/3}$:

$$MPL = \frac{\partial F}{\partial L} = \frac{2}{3}\bar{A}K^{1/3}L^{-1/3} = \frac{2}{3}\bar{A}\left(\frac{K}{L}\right)^{1/3} = \frac{2}{3}\cdot\frac{Y}{L}.$$

**Key result: the marginal products**

$$MPK = \frac{1}{3}\bar{A}\left(\frac{L}{K}\right)^{2/3} = \frac{1}{3}\cdot\frac{Y}{K} \tag{2}$$

$$MPL = \frac{2}{3}\bar{A}\left(\frac{K}{L}\right)^{1/3} = \frac{2}{3}\cdot\frac{Y}{L} \tag{3}$$

With a Cobb-Douglas function, each marginal product is the input's exponent times its **average product**: tons per machine, $Y/K$, or tons per worker, $Y/L$.

**In words**

The middle form of equation (2) shows diminishing returns at work. If Harbor Boatworks adds machines but keeps its crew, $L/K$ falls, and so does the MPK. If it hires more workers instead, the MPK rises: every machine now has more hands to run it. Equation (3) tells the same story with the two inputs swapped.

**Step 3: the hiring rules.** At the best choice of inputs, the derivative of profit with respect to each input is zero ([Appendix C.8](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.8-optimization)):

$$\frac{\partial \Pi}{\partial K} = MPK - r = 0, \qquad \frac{\partial \Pi}{\partial L} = MPL - w = 0.$$

The same rule follows without calculus. If one more machine adds more tons than its rent, $MPK > r$, renting it raises profit, so Harbor Boatworks rents more and the MPK falls. If $MPK < r$, handing a machine back raises profit. Only at $MPK = r$ is nothing left to gain. In the same way, the firm hires workers until $MPL = w$. The MPK falls as $K$ rises, so the rule $r = \frac{1}{3}\bar{A}(L/K)^{2/3}$ is a downward-sloping **demand curve for capital**, with capital $K$ on the x-axis and its rental price $r$ on the y-axis. Likewise, the MPL curve is the **demand curve for labor**.

**Step 4: five equations in five unknowns.** The model has to find three quantities, $Y$, $K$ and $L$, and two prices, $r$ and $w$:

| Equation | Role |
|---|---|
| $Y = \bar{A}K^{1/3}L^{2/3}$ | production function |
| $r = \frac{1}{3}\cdot\frac{Y}{K}$ | hiring rule for capital: demand for capital |
| $w = \frac{2}{3}\cdot\frac{Y}{L}$ | hiring rule for labor: demand for labor |
| $K = \bar{K}$ | the capital market clears |
| $L = \bar{L}$ | the labor market clears |

The parameters are $\bar{A}$, $\bar{K}$ and $\bar{L}$. Both input markets clear at the same time, so the solution is a **general equilibrium**, not the partial equilibrium of one market on its own.

**Step 5: solve.** The two market-clearing conditions give the quantities at once: $K^* = \bar{K}$ and $L^* = \bar{L}$. The supply curves are vertical lines at $\bar{K}$ and $\bar{L}$, so every machine and every islander is at work. Putting them into the production function gives output, $Y^* = \bar{A}\bar{K}^{1/3}\bar{L}^{2/3}$. Putting $Y^*$ into the hiring rules gives the prices. For the rental price, divide by $\bar{K}$ and subtract exponents, $\bar{K}^{1/3}/\bar{K} = \bar{K}^{-2/3}$:

$$r^* = \frac{1}{3}\cdot\frac{\bar{A}\bar{K}^{1/3}\bar{L}^{2/3}}{\bar{K}} = \frac{1}{3}\bar{A}\bar{K}^{-2/3}\bar{L}^{2/3} = \frac{1}{3}\bar{A}\left(\frac{\bar{L}}{\bar{K}}\right)^{2/3}.$$

For the wage, divide by $\bar{L}$ and use $\bar{L}^{2/3}/\bar{L} = \bar{L}^{-1/3}$:

$$w^* = \frac{2}{3}\cdot\frac{\bar{A}\bar{K}^{1/3}\bar{L}^{2/3}}{\bar{L}} = \frac{2}{3}\bar{A}\bar{K}^{1/3}\bar{L}^{-1/3} = \frac{2}{3}\bar{A}\left(\frac{\bar{K}}{\bar{L}}\right)^{1/3}.$$

We now collect the results, with each unknown on the left and only parameters on the right.

**Key result: the equilibrium of the production model**

$$\begin{aligned}
K^* &= \bar{K}, \qquad L^* = \bar{L}, \qquad Y^* = \bar{A}\bar{K}^{1/3}\bar{L}^{2/3},\\
r^* &= \frac{1}{3}\bar{A}\left(\frac{\bar{L}}{\bar{K}}\right)^{2/3}, \qquad w^* = \frac{2}{3}\bar{A}\left(\frac{\bar{K}}{\bar{L}}\right)^{1/3}.
\end{aligned} \tag{4}$$

**Islandia in numbers.** With the values of Fig. 2, $\bar{K} = \bar{L} = \bar{A} = 1$, Islandia makes $Y^* = 1$ ton, a machine rents for $r^* = 1/3$ of a ton and a worker earns $w^* = 2/3$ of a ton.

**In words: what Islandia makes and what it pays**

No machine and no islander sits idle, so Islandia makes all it can. Each input is paid what its last unit adds: machines rent cheaply when they are plentiful, and workers earn more when each has many machines.

**Step 6: who gets what.** Multiply the wage by employment and divide by output. The hiring rule says $w^* = \frac{2}{3}Y^*/L^*$, so $L^*$ and $Y^*$ cancel:

$$\frac{w^*L^*}{Y^*} = \frac{2}{3}\cdot\frac{Y^*}{L^*}\cdot\frac{L^*}{Y^*} = \frac{2}{3}, \qquad\text{and in the same way}\qquad \frac{r^*K^*}{Y^*} = \frac{1}{3}\cdot\frac{Y^*}{K^*}\cdot\frac{K^*}{Y^*} = \frac{1}{3}. \tag{5}$$

These are the **factor shares** of income. They equal the exponents of the production function, whatever the values of $\bar{A}$, $\bar{K}$ and $\bar{L}$. This is why we put the exponent $1/3$ on capital: in U.S. data, capital earns roughly a third of GDP and labor roughly two-thirds, and the split has moved little over time ([Chapter 2](https://quarcs-lab.github.io/macro102-site/notebooks/ch02-measuring-the-macroeconomy.html)). The two shares add up to one, $2/3 + 1/3 = 1$. Multiply through by $Y^*$:

$$w^*L^* + r^*K^* = Y^*. \tag{6}$$

Wages and rents together use up every ton Islandia makes, so economic profit is zero, $\Pi^* = Y^* - r^*K^* - w^*L^* = 0$, as perfect competition leads us to expect. Equation (6) also says that total income equals total production, an identity of national income accounting; since all output is consumed, it equals spending too. What accountants call profit is the payment to capital, $r^*K^* = Y^*/3$, and the stock market puts a price on claims to this flow of capital income (Fig. 3).

**Step 7: per person.** Living standards depend on output per person, $y \equiv Y/L$. Let $k \equiv K/L$ be capital per person. (Every islander works in this model, so "per person" and "per worker" mean the same thing.) Divide $Y^*$ by $\bar{L}$ and use $\bar{L}^{2/3}/\bar{L} = \bar{L}^{-1/3}$:

$$y^* = \frac{Y^*}{L^*} = \frac{\bar{A}\bar{K}^{1/3}\bar{L}^{2/3}}{\bar{L}} = \bar{A}\bar{K}^{1/3}\bar{L}^{-1/3} = \bar{A}\left(\frac{\bar{K}}{\bar{L}}\right)^{1/3}.$$

Write $\bar{k} = \bar{K}/\bar{L}$ for the machines per worker, and the result takes its shortest form.

**Key result: output per person**

$$y^* = \bar{A}\bar{k}^{1/3} \tag{7}$$

The prices can be written per person too: $w^* = \frac{2}{3}y^*$, so the wage moves in step with income per person, and $r^* = \frac{1}{3}y^*/\bar{k} = \frac{1}{3}\bar{A}\bar{k}^{-2/3}$.

**Islandia in numbers.** With the 8 machines and 64 workers of Fig. 1 and $\bar{A} = 1$, $\bar{k} = 1/8$. So $y^* = (1/8)^{1/3} = 1/2$ ton per worker, and the wage is $w^* = \frac{2}{3}\cdot\frac{1}{2} = 1/3$ of a ton.

**In words**

An islander's income rests on two things: how productive Islandia is, and how many machines each worker has. Productivity raises income one for one. More machines per worker raise it too, but the cube root means that each extra machine per worker adds less than the one before.

**A general exponent.** The code lets the exponent on capital be any $\alpha$ between 0 and 1, so that $Y = \bar{A}K^{\alpha}L^{1-\alpha}$. The same steps give $MPK = \alpha Y/K$, $MPL = (1-\alpha)Y/L$, factor shares $\alpha$ and $1-\alpha$, and $y^* = \bar{A}\bar{k}^{\alpha}$. Setting $\alpha = 1/3$ brings back equations (2) to (7).

Each input earns its marginal product, and these payments use up exactly all of Islandia's output: one-third to machines, two-thirds to workers.

**Check your understanding**

**1.** Harbor Boatworks runs 8 machines with 64 workers, and $\bar{A} = 1$, so it makes 32 tons. What are the rental price and the wage? How many tons go to the workers, and how many to the owners of the machines?

**Answer**

By equation (2), $r^* = \frac{1}{3}\cdot\frac{32}{8} = 4/3$ of a ton per machine. By equation (3), $w^* = \frac{2}{3}\cdot\frac{32}{64} = 1/3$ of a ton per worker. Workers get $64\times\frac{1}{3} \approx 21.3$ tons and machine owners get $8\times\frac{4}{3} \approx 10.7$ tons: two-thirds and one-third of output (equation 5), adding up to all 32 tons (equation 6).

**2.** Suppose Harbor Boatworks paid a wage below the marginal product of labor. What would it want to do, and why can that not last?

**Answer**

Each extra worker would add more tons than the wage costs, so profit would rise with every hire, and the firm would want more workers than Islandia has. All islanders already work ($L = \bar{L}$), so firms compete for them and bid the wage up until $w = MPL$, the hiring rule of step 3.

#### What the model predicts

**Comparative statics.** What happens to the equilibrium when a parameter changes? Take logs of the solution (4) and of equation (7) ([Appendix C.4](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.4-logarithms)). The log of a product is the sum of the logs, and the log of a power is the exponent times the log:

$$\ln Y^* = \ln\bar{A} + \tfrac{1}{3}\ln\bar{K} + \tfrac{2}{3}\ln\bar{L}, \qquad \ln y^* = \ln\bar{A} + \tfrac{1}{3}\ln\bar{K} - \tfrac{1}{3}\ln\bar{L},$$

$$\ln w^* = \ln\tfrac{2}{3} + \ln\bar{A} + \tfrac{1}{3}\ln\bar{K} - \tfrac{1}{3}\ln\bar{L}, \qquad \ln r^* = \ln\tfrac{1}{3} + \ln\bar{A} - \tfrac{2}{3}\ln\bar{K} + \tfrac{2}{3}\ln\bar{L}.$$

Each coefficient is an **elasticity**: the percent change in the variable when the parameter rises by 1 percent.

| A 1% rise in ... | $Y^*$ | $y^*$ | $w^*$ | $r^*$ | What moves in Fig. 2 |
|---|---|---|---|---|---|
| productivity $\bar{A}$ | $+1\%$ | $+1\%$ | $+1\%$ | $+1\%$ | both demand curves (MPK and MPL) shift up |
| capital $\bar{K}$ | $+\tfrac{1}{3}\%$ | $+\tfrac{1}{3}\%$ | $+\tfrac{1}{3}\%$ | $-\tfrac{2}{3}\%$ | the capital supply line shifts right; labor demand shifts up |
| labor $\bar{L}$ | $+\tfrac{2}{3}\%$ | $-\tfrac{1}{3}\%$ | $-\tfrac{1}{3}\%$ | $+\tfrac{2}{3}\%$ | the labor supply line shifts right; capital demand shifts up |
| both $\bar{K}$ and $\bar{L}$ | $+1\%$ | $0$ | $0$ | $0$ | both supply lines shift right |

The factor shares of equation (5) stay at $1/3$ and $2/3$ in every row. For $y^* = Y^*/\bar{L}$, the elasticity with respect to $\bar{L}$ is $2/3 - 1 = -1/3$, because the same output is now shared by more people.

What the table tells us about Islandia:

- **Each input is worth more when the other one is plentiful.** More machines lower their own rental price, a move down the capital demand curve, because of diminishing returns. But they raise the wage, since every worker now has more machines to use. More workers do the opposite.
- **Prices depend only on the ratio $\bar{K}/\bar{L}$.** Scaling up the whole economy raises total output but changes nothing per person. A country is not richer per person just because it is bigger.
- **Productivity is the one parameter that raises every outcome**, each with an elasticity of 1.
- **Capital per person has diminishing returns.** By equation (7), doubling $\bar{k}$ multiplies $y^*$ by $2^{1/3} \approx 1.26$. Large gaps in capital per person therefore turn into much smaller gaps in income. The second block takes this prediction to the data.

With the values of Fig. 2, doubling $\bar{K}$ from 1 to 2 lowers the rental price from $1/3 \approx 0.333$ to $\frac{1}{3}(1/2)^{2/3} \approx 0.210$ and raises the wage from $2/3 \approx 0.667$ to $\frac{2}{3}\cdot 2^{1/3} \approx 0.840$.

More machines lower their own rent but raise wages, and productivity is the only parameter that lifts every outcome.

**Check your understanding**

**1.** Islandia's workforce grows by 10 percent, with the same machines and the same productivity. By roughly what percentage do the wage and the rental price change? Then compute the exact changes.

**Answer**

The elasticities with respect to $\bar{L}$ are $-1/3$ for $w^*$ and $+2/3$ for $r^*$, so the wage falls by roughly 3.3 percent and the rental price rises by roughly 6.7 percent. Exactly, by equation (4), the wage is multiplied by $1.1^{-1/3} \approx 0.969$, a fall of about 3.1 percent, and the rental price by $1.1^{2/3} \approx 1.066$, a rise of about 6.6 percent. Each machine now has more hands, and each worker fewer machines.

**2.** Better know-how raises Islandia's $\bar{A}$ by 10 percent. Does the workers' share of income rise?

**Answer**

No. The wage rises by 10 percent (elasticity 1), but so does output, so the labor share stays at $w^*L^*/Y^* = 2/3$ (equation 5). Only the exponent of the production function can change the shares.

### Development accounting: capital and TFP across countries

#### Assumptions

We now use equation (7) to compare whole countries. In the data, the benchmark is the United States. In our story, we compare Islandia with **Mainland**, which plays the role of the rich benchmark. This exercise is called **development accounting**, and it adds three assumptions:

- every country produces with the same Cobb-Douglas function, with the exponent $1/3$ on capital that matches capital's share of income in the data;
- $y$ is measured as real GDP per person, and $\bar{k}$ as the stock of physical capital (buildings, machinery, equipment, computers) per person;
- both are measured relative to the benchmark (the United States in the data, Mainland in the story), so the benchmark's values are 1.

As a first pass, we also assume that productivity is the same everywhere, $\bar{A} = 1$.

#### Solving the model

**Step 1: compare two countries.** Write equation (7) for a country $i$ (Islandia, say) and for the benchmark, labeled $US$ as in the data, and divide. A ratio of two powers with the same exponent is the power of the ratio, $a^c/b^c = (a/b)^c$:

$$\frac{y^*_i}{y^*_{US}} = \frac{\bar{A}_i}{\bar{A}_{US}}\left(\frac{\bar{k}_i}{\bar{k}_{US}}\right)^{1/3}.$$

**Step 2: equal productivity.** If $\bar{A}_i = \bar{A}_{US}$, and $y$ and $\bar{k}$ are both measured relative to the benchmark, the prediction is simply

$$y^* = \bar{k}^{1/3}.$$

In logs, $\ln y^* = \frac{1}{3}\ln\bar{k}$: a gap in capital per person becomes an income gap only one-third as large in logs. Suppose Islandia has one-eighth of Mainland's capital per person. The model then predicts that Islandia has $(1/8)^{1/3} = 1/2$ of Mainland's income. With $1/27$ of the capital, the prediction would be $1/3$ of the income.

**In words: diminishing returns squeeze the gaps**

Each extra machine per worker adds less than the one before, so a country with far fewer machines is only somewhat poorer. If capital were the only difference, poor countries would be much richer than they are (Figs. 4 and 5).

**Step 3: measure TFP.** We have data on $y$ and $\bar{k}$ for every country, but no direct way to measure $\bar{A}$. So we assume the model is right, and solve equation (7) for the one term we cannot see. Dividing both sides of $y^* = \bar{A}\bar{k}^{1/3}$ by $\bar{k}^{1/3}$:

**Key result: total factor productivity**

$$\bar{A} = \frac{y^*}{\bar{k}^{1/3}} \tag{8}$$

This $\bar{A}$ is **total factor productivity (TFP)**: the output a country gets from given amounts of capital and labor.

**Islandia in numbers.** Suppose Islandia has one-eighth of Mainland's capital per person and also one-eighth of its income. Its predicted income with Mainland's TFP is $1/2$, so its implied TFP is $(1/8)/(1/2) = 1/4$.

TFP is chosen so that the model fits exactly. That makes it a **residual**: it collects everything other than physical capital that raises income, and so it measures how much the model leaves unexplained.

**Step 4: split an income gap.** Write equation (7) for a rich country and a poor one, and divide them. The result splits the income gap into two factors.

**Key result: splitting an income gap**

$$\frac{y^*_{rich}}{y^*_{poor}} = \frac{\bar{A}_{rich}}{\bar{A}_{poor}}\times\left(\frac{\bar{k}_{rich}}{\bar{k}_{poor}}\right)^{1/3} \tag{9}$$

The first factor is the TFP part of the gap, and the second is the capital part.

**Islandia in numbers.** Mainland is 8 times richer than Islandia: $8 = 4\times 2$, a factor of 4 from TFP and a factor of 2 from capital.

Taking logs turns the product into a sum, so the two parts of the log gap add up exactly:

$$\underbrace{\ln\frac{y^*_{rich}}{y^*_{poor}}}_{\text{income gap}} = \underbrace{\ln\frac{\bar{A}_{rich}}{\bar{A}_{poor}}}_{\text{TFP part}} + \underbrace{\tfrac{1}{3}\ln\frac{\bar{k}_{rich}}{\bar{k}_{poor}}}_{\text{capital part}}.$$

For Islandia and Mainland, capital explains $\ln 2/\ln 8 = 1/3$ of the log gap, and TFP explains $\ln 4/\ln 8 = 2/3$.

**Step 5: the return to capital across countries.** Per person, equation (2) reads $MPK = \frac{1}{3}y/\bar{k} = \frac{1}{3}\bar{A}\bar{k}^{-2/3}$. Dividing for two countries,

$$\frac{MPK_{poor}}{MPK_{rich}} = \frac{\bar{A}_{poor}}{\bar{A}_{rich}}\left(\frac{\bar{k}_{rich}}{\bar{k}_{poor}}\right)^{2/3}.$$

With equal TFP, Islandia, with one-eighth of the capital, would have a marginal product $8^{2/3} = 4$ times Mainland's, and Mainland's investors would rush to move machines to the island. With a TFP of $1/4$, the two effects cancel exactly, $\frac{1}{4}\times 4 = 1$, and a machine earns the same return in both places. Low TFP thus answers a question Robert Lucas asked in 1990: why does so little capital flow from rich to poor countries?

A capital gap shrinks to its cube root in income, so TFP has to carry most of the income gap.

**Check your understanding**

**1.** Suppose instead that Islandia has $1/27$ of Mainland's capital per person and $1/9$ of its income. What income does the model predict with equal TFP? What is Islandia's implied TFP, and what share of the log income gap does capital explain?

**Answer**

With equal TFP, $y^* = (1/27)^{1/3} = 1/3$. By equation (8), TFP is $(1/9)/(1/3) = 1/3$. By equation (9), the gap of 9 splits into $3\times 3$: a factor of 3 from TFP and 3 from capital. In logs, capital explains $\ln 3/\ln 9 = 1/2$ of the gap.

#### What the model predicts

| Result | Elasticity | In words |
|---|---|---|
| income, $y^* = \bar{A}\bar{k}^{1/3}$ | $1/3$ for $\bar{k}$, $1$ for $\bar{A}$ | capital gaps are compressed; TFP gaps pass through in full |
| implied TFP, $\bar{A} = y^*/\bar{k}^{1/3}$ | $1$ for $y^*$, $-1/3$ for $\bar{k}$ | a country poorer than its capital predicts has low TFP |
| return to capital, $MPK = \frac{1}{3}\bar{A}\bar{k}^{-2/3}$ | $-2/3$ for $\bar{k}$, $1$ for $\bar{A}$ | capital-poor countries earn high returns only if their TFP is not too low |

- **With equal productivity, the model fails in a telling way.** It ranks countries correctly, but its income gaps are far too small: nearly every country is poorer than its capital predicts.
- **A bigger exponent is no fix.** With $y^* = \bar{k}^{\alpha}$ and $\alpha = 1$, income gaps would be as large as capital gaps. Then most poor countries fall below the 45-degree line, while most rich ones stay slightly above it. It also clashes with a capital share of about one-third (try it with the slider of Fig. 5).
- **TFP explains most of the gap.** When rich and poor countries are compared, TFP typically accounts for about two-thirds or more of the log income gap, and capital for the rest (Figs. 6 and 7 and the key numbers after them).
- **What is TFP?** The model takes $\bar{A}$ as a parameter and does not explain it. The usual suspects are:
  - human capital (skills and schooling);
  - technology;
  - institutions (secure property rights, courts that enforce contracts, and the rule of law);
  - misallocation: capital and labor placed in the wrong firms.

  We can size the role of human capital with $w^* = \frac{2}{3}y^*$: if extra schooling raises wages by some percentage, it raises income per person by the same percentage. In the data this explains part of the measured TFP gap, but far from all of it.

Most of the income gap between rich and poor countries comes from TFP, which this model measures but does not explain.

**Check your understanding**

**1.** Suppose Islandia's statistics overstate its stock of machines. Is its measured TFP too high or too low?

**Answer**

Too low. Equation (8) divides income by $\bar{k}^{1/3}$, so a capital number that is too large gives an $\bar{A}$ that is too small. TFP is a residual, so every error in measuring capital ends up in it.

**2.** In the example of the previous check ($1/27$ of Mainland's capital, TFP of $1/3$), would Mainland's investors want to move machines to Islandia?

**Answer**

Yes. By the formula of step 5, $MPK_{Islandia}/MPK_{Mainland} = \frac{1}{3}\times 27^{2/3} = \frac{1}{3}\times 9 = 3$. Low TFP cuts the return on Islandia, but not by enough: a machine there still earns three times as much.

**Recap**

- **Production with diminishing returns:** $Y = \bar{A}K^{1/3}L^{2/3}$ has constant returns to scale, but each extra machine adds less output than the one before ([Fig. 1](#fig-1-the-diminishing-marginal-product-of-capital)).
- **Prices equal marginal products:** the MPK and MPL curves are the demand curves, and the fixed supplies of machines and workers set $r^*$ and $w^*$ ([Fig. 2](#fig-2-supply-and-demand-for-capital-and-labor)).
- **One-third to capital, two-thirds to labor:** the payments use up all of output, profit is zero, and the stock market prices the income of capital ([Fig. 3](#fig-3-the-sp-500-stock-price-index)).
- **Capital alone predicts too little inequality:** with equal TFP, $y^* = \bar{k}^{1/3}$, and nearly every country is poorer than its capital predicts ([Fig. 5](#fig-5-the-models-prediction-for-per-capita-gdp)).
- **TFP is the residual that closes the gap:** $\bar{A} = y^*/\bar{k}^{1/3}$, and it explains most of the income difference between rich and poor countries ([Fig. 7](#fig-7-measuring-tfp-so-the-model-fits-exactly)).

## Model in code

The production model is ready to use in [pymacro102](https://quarcs-lab.github.io/pymacro102/), the Python library of this book. You do not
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

Python can read the production model almost as we write it on paper. The function [`pm.learn.production`](https://quarcs-lab.github.io/pymacro102/reference/learn-production.html)
takes the model as text: first the numbers of Harbor Boatworks, 8 machines and 64 workers, and then equations (1) to (3). In equilibrium, the
marginal products are the prices, so equation (2) gives $r^*$ and equation (3) gives $w^*$. A space means "times", and `^` means
"to the power of". The command [`check`](https://quarcs-lab.github.io/pymacro102/reference/command-check.html) then compares your equations with the model of the book.

```python
boatworks = pm.learn.production("""
A = 1                      # productivity
K = 8                      # machines
L = 64                     # workers

Y* = A K^(1/3) L^(2/3)     # equation (1): output
r* = 1/3 × Y* / K          # equation (2): the rental price of a machine
w* = 2/3 × Y* / L          # equation (3): the wage
""")
boatworks.check()
```

**Saved notebook output**

```text
✓ Y* = 32. Your equation is right, also with other numbers.
✓ r* = 1.33. Your equation is right, also with other numbers.
✓ w* = 0.333. Your equation is right, also with other numbers.
```

The command [`steps`](https://quarcs-lab.github.io/pymacro102/reference/command-steps.html) puts the numbers into your equations, one line for each.

```python
boatworks.steps()
```

**Saved notebook output**

```text
Y* = A K^(1/3) L^(2/3) = 1 × 8^(1/3) × 64^(2/3) = 32   # equation (1): output
r* = 1/3 × Y* / K = 1/3 × 32 / 8 = 1.33                # equation (2): the rental price of a machine
w* = 2/3 × Y* / L = 2/3 × 32 / 64 = 0.333              # equation (3): the wage
```

**Your turn.** Change the exponent of $K$ in equation (1) to `1/2`, and run both cells again. What does `check` tell you?

### The model in one line

You do not need to type the equations every time. The function [`pm.production`](https://quarcs-lab.github.io/pymacro102/reference/production.html) opens the same model in one
line. Without any number, it has the values of Fig. 2, $\bar{K} = \bar{L} = \bar{A} = 1$. The command
[`table`](https://quarcs-lab.github.io/pymacro102/reference/command-table.html) shows all its numbers: the parameters, the equilibrium of equation (4), and output per person, equation (7).

```python
pm.production(K=8, L=64).table()
```

**Saved notebook output**

Table: Islandia

| Symbol | Meaning | Value |
| --- | --- | --- |
| A | total factor productivity | 1 |
| K | capital | 8 |
| L | labor | 64 |
| α | exponent of capital | 0.333 |
| Y\* | GDP | 32 |
| r\* | rental price of capital | 1.33 |
| w\* | wage | 0.333 |
| k | capital per person | 0.125 |
| y\* | GDP per person | 0.5 |

To change a parameter, write it in the parentheses, such as `pm.production(A=1.5)`. The exponent $\alpha$ has the name `alpha`. To take a
single number, write its letter in square brackets, such as `pm.production(A=1.5)["w*"]`.

### Checking the key results

The formulas came from algebra. Now we check them with numbers, one Key result at a time.

**Check 1: the production function.** With $\bar{A} = 1$ and 64 workers, Harbor Boatworks should make 32 tons
with 8 machines. Doubling both inputs should double output, and doubling capital alone should multiply it by
only $2^{1/3}$.

```python
for K, L in [(8, 64), (16, 128), (16, 64)]:
    print(f"{K} machines and {L} workers: Y = {pm.production(K=K, L=L)['Y*']:.2f} tons")
ratio = pm.production(K=16, L=64)["Y*"] / pm.production(K=8, L=64)["Y*"]
print(f"Twice the machines alone: {ratio:.3f} times the output, and 2^(1/3) = {2 ** (1 / 3):.3f}")
```

**Saved notebook output**

```text
8 machines and 64 workers: Y = 32.00 tons
16 machines and 128 workers: Y = 64.00 tons
16 machines and 64 workers: Y = 40.32 tons
Twice the machines alone: 1.260 times the output, and 2^(1/3) = 1.260
```

**Check 2: the marginal products.** Equations (2) and (3) came from derivatives. A derivative is the extra output
from a very small extra amount of an input, divided by that amount, so we can compute it a second way with a tiny
step.

```python
K, L, small = 8, 64, 0.0001
firm = pm.production(K=K, L=L)
mpk = (pm.production(K=K + small, L=L)["Y*"] - firm["Y*"]) / small       # a little more capital
mpl = (pm.production(K=K, L=L + small)["Y*"] - firm["Y*"]) / small       # a little more labor
print(f"MPK: equation (2) gives {firm['r*']:.4f}, and the small step {mpk:.4f}")
print(f"MPL: equation (3) gives {firm['w*']:.4f}, and the small step {mpl:.4f}")
```

**Saved notebook output**

```text
MPK: equation (2) gives 1.3333, and the small step 1.3333
MPL: equation (3) gives 0.3333, and the small step 0.3333
```

**Check 3: the equilibrium, the factor shares and zero profit.** For three different economies, we compute the
prices as marginal products and compare them with the closed forms of equation (4). Whatever the economy, capital
should get one-third of output, labor two-thirds (equation 5), and nothing should be left as profit
(equation 6).

```python
for K, L, A in [(1, 1, 1), (2, 1, 1), (8, 64, 1.5)]:
    economy = pm.production(A=A, K=K, L=L)
    Y, r, w = economy["Y*"], economy["r*"], economy["w*"]
    r_formula, w_formula = 1 / 3 * A * (L / K) ** (2 / 3), 2 / 3 * A * (K / L) ** (1 / 3)      # equation (4)
    print(f"K = {K}, L = {L}, A = {A}:  r* = {r:.3f} (formula {r_formula:.3f}),  w* = {w:.3f} (formula {w_formula:.3f})")
    print(f"  capital share {r * K / Y:.3f},  labor share {w * L / Y:.3f},  profit {abs(Y - r * K - w * L):.3f}")
```

**Saved notebook output**

```text
K = 1, L = 1, A = 1:  r* = 0.333 (formula 0.333),  w* = 0.667 (formula 0.667)
  capital share 0.333,  labor share 0.667,  profit 0.000
K = 2, L = 1, A = 1:  r* = 0.210 (formula 0.210),  w* = 0.840 (formula 0.840)
  capital share 0.333,  labor share 0.667,  profit 0.000
K = 8, L = 64, A = 1.5:  r* = 2.000 (formula 2.000),  w* = 0.500 (formula 0.500)
  capital share 0.333,  labor share 0.667,  profit 0.000
```

**Check 4: income per person.** Equation (7) says that output per worker depends only on capital per worker, and
the wage is two-thirds of it. We check both for the economy with 8 machines and 64 workers, so $\bar{k} = 1/8$.

```python
economy = pm.production(K=8, L=64)
print(f"y*:  Y*/L = {economy['Y*'] / 64:.4f},  and equation (7) gives {(8 / 64) ** (1 / 3):.4f}")
print(f"w*:  MPL = {economy['w*']:.4f},  and (2/3) y* = {2 / 3 * economy['y*']:.4f}")
```

**Saved notebook output**

```text
y*:  Y*/L = 0.5000,  and equation (7) gives 0.5000
w*:  MPL = 0.3333,  and (2/3) y* = 0.3333
```

**Check 5: the comparative statics.** Starting from $\bar{K} = \bar{L} = \bar{A} = 1$, we raise one parameter at a
time by 1 percent. The table of elasticities predicts $+1\%$ for everything when $\bar{A}$ rises; $+1/3\%$,
$+1/3\%$, $+1/3\%$ and $-2/3\%$ for $Y^*$, $y^*$, $w^*$ and $r^*$ when $\bar{K}$ rises; and $+2/3\%$, $-1/3\%$,
$-1/3\%$ and $+2/3\%$ when $\bar{L}$ rises.

```python
before = pm.production()
for name, after in [("A", pm.production(A=1.01)), ("K", pm.production(K=1.01)), ("L", pm.production(L=1.01))]:
    changes = [f"{i} {100 * (after[i] / before[i] - 1):+.3f}%" for i in ("Y*", "y*", "w*", "r*")]
    print(f"1% higher {name}:  " + ",  ".join(changes))
```

**Saved notebook output**

```text
1% higher A:  Y* +1.000%,  y* +1.000%,  w* +1.000%,  r* +1.000%
1% higher K:  Y* +0.332%,  y* +0.332%,  w* +0.332%,  r* -0.661%
1% higher L:  Y* +0.666%,  y* -0.331%,  w* -0.331%,  r* +0.666%
```

The answers are close to the elasticities but not exactly equal, because an elasticity describes very small
changes and 1 percent is small but not zero.

**Check 6: development accounting with Islandia.** As in the example, Islandia has one-eighth of the benchmark's
capital per person and one-eighth of its income. In the
story, the benchmark is Mainland. Equation (8) should give a TFP of $1/4$, equation (9) should split the income gap of 8 into
$4 \times 2$, and a machine should earn the same marginal product in the two countries.

```python
k, y = 1 / 8, 1 / 8                            # Islandia, relative to Mainland
A = y / k ** (1 / 3)                           # equation (8)
print(f"Income with the TFP of Mainland: {k ** (1 / 3):.3f};  implied TFP: {A:.3f}")
```

**Saved notebook output**

```text
Income with the TFP of Mainland: 0.500;  implied TFP: 0.250
```

The command [`compare`](https://quarcs-lab.github.io/pymacro102/reference/command-compare.html) puts two economies side by side. Its last line is the split of equation (9).

```python
mainland = pm.production(name="Mainland")
islandia = pm.production(A=1 / 4, K=1 / 8)
mainland.compare(islandia).table()
```

**Saved notebook output**

Table: Mainland and Islandia

| Symbol | Meaning | Mainland | Islandia |
| --- | --- | --- | --- |
| A | total factor productivity | 1.00 | 0.25 |
| K | capital | 1.00 | 0.13 |
| L | labor | 1 | 1 |
| α | exponent of capital | 0.333 | 0.333 |
| Y\* | GDP | 1.00 | 0.13 |
| r\* | rental price of capital | 0.333 | 0.333 |
| w\* | wage | 0.667 | 0.083 |
| k | capital per person | 1.00 | 0.13 |
| y\* | GDP per person | 1.00 | 0.13 |

GDP per person of Mainland is 8 times that of Islandia: 4 from productivity × 2 from capital per person.

The rental price $r^*$ is the same in the two countries. With equal TFP, a machine in Islandia would earn four times as much. Capital explains one-third
of the gap in logs.

```python
print(f"MPK of Islandia / MPK of Mainland, with equal TFP: {pm.production(K=1 / 8)['r*'] / mainland['r*']:.2f}")
print(f"MPK of Islandia / MPK of Mainland, with its TFP:   {islandia['r*'] / mainland['r*']:.2f}")
print(f"Share of the log gap due to capital: {np.log(2) / np.log(8):.3f}")
```

**Saved notebook output**

```text
MPK of Islandia / MPK of Mainland, with equal TFP: 4.00
MPK of Islandia / MPK of Mainland, with its TFP:   1.00
Share of the log gap due to capital: 0.333
```

## The production function and its equilibrium

We start with the shape of the production function and then solve for the prices that clear the markets for capital and labor.

### Fig. 1: The diminishing marginal product of capital

**Goal.** See why each extra machine adds less output than the one before.

Hold the number of workers fixed at $L$ and draw output against capital. The curve rises, but it
gets flatter: going from 1 to 2 machines adds much more output than going from 7 to 8 machines. The
slope of the curve is the marginal product of capital, and it falls as $K$ rises.

The textbook does not say how many workers there are, so we pick our own round number: $L = 64$
workers. With $\bar{A}=1$, one machine then makes $64^{2/3} = 16$ tons and eight machines make
$16 \cdot 8^{1/3} = 32$ tons.

First we compute the output of 1 to 10 machines, and the gain from the second and from the eighth machine.

```python
output = pm.production(L=64).table("Y*", K=range(1, 11)).data["Y*"]       # output[1] is the output of one machine
print(f"From 1 to 2 machines: {output[2] - output[1]:.2f} tons more")
print(f"From 7 to 8 machines: {output[8] - output[7]:.2f} tons more")
```

**Saved notebook output**

```text
From 1 to 2 machines: 4.16 tons more
From 7 to 8 machines: 1.39 tons more
```

The command [`plot`](https://quarcs-lab.github.io/pymacro102/reference/command-plot.html) draws output against capital. Move the slider for $K$ one machine at a time, and read
output in the sentence above the graph.

```python
pm.production(K=7, L=64).plot("output")
```

![Output of Islandia as a function of capital, with 64 workers: the curve becomes flatter, and 7 machines give an output of 30.61.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch04/ch04-fig01-diminishing-marginal-product-of-capital.webp)

Static view: The production function of Islandia. Move K, and then A. Which one moves the economy along the curve, and which one shifts the curve? Horizontal axis: Capital, K. Vertical axis: GDP, Y\*. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html#fig.-1-the-diminishing-marginal-product-of-capital) has live sliders for A (total factor productivity), K (capital), L (labor), and alpha (exponent of capital).

**Source.** Adapted from Fig. 4.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- The curve gets flatter as $K$ rises: each extra machine adds less output. With 64
  workers, the first extra machine adds 4.16 tons and the eighth adds only 1.39 tons.
- More workers lift the whole curve. Each machine is more useful when there are more people to run it.
- Write `alpha=0.95` in the parentheses: the curve is almost a straight line, and the marginal product hardly falls. With
  `alpha=0.25` the curve bends even more sharply.

**Your turn.** With 64 workers, by how much does output rise when capital goes from 9 to 10?
Compute it in the cell below with the numbers in `output`. Is it more or less than 1.39 tons?

**Hint**

Type `output[10] - output[9]`.

### Fig. 2: Supply and demand for capital and labor

**Goal.** Solve the production model and find the equilibrium prices of capital and labor.

Firms rent capital until its marginal product equals the rental price $r$, and hire workers until
their marginal product equals the wage $w$. So the MPK and MPL curves are the **demand curves** for
capital and labor. The supplies are fixed at $\bar{K}$ and $\bar{L}$, so the supply curves are vertical lines.
Where supply meets demand, the markets clear (equation 4):

$$r^* = \frac{1}{3}\,\bar{A}\left(\frac{\bar{L}}{\bar{K}}\right)^{2/3} \qquad\qquad
w^* = \frac{2}{3}\,\bar{A}\left(\frac{\bar{K}}{\bar{L}}\right)^{1/3}$$

The graph has one name for each market. The first one is the market for capital.

```python
pm.production().plot("capital market")
```

![The market for capital: the falling demand meets the fixed supply of 1 at a rental price of 0.333.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch04/ch04-fig02-market-for-capital.webp)

Static view: The market for capital in Islandia. Move L. The supply of capital stays. What happens to the rental price? Horizontal axis: Capital, K. Vertical axis: Rental price, r\*. The demand curve slopes down, and the supply curve is a vertical line. They cross at the equilibrium. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html#fig.-2-supply-and-demand-for-capital-and-labor) has live sliders for A (total factor productivity), K (capital), L (labor), and alpha (exponent of capital).

The second one is the market for labor.

```python
pm.production().plot("labor market")
```

![The market for labor: the falling demand meets the fixed supply of 1 at a wage of 0.667.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch04/ch04-fig02-b-market-for-labor.webp)

Static view: The market for labor in Islandia. Move K. The supply of labor stays. What happens to the wage? Horizontal axis: Labor, L. Vertical axis: Wage, w\*. The demand curve slopes down, and the supply curve is a vertical line. They cross at the equilibrium. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html#fig.-2-supply-and-demand-for-capital-and-labor) has live sliders for A (total factor productivity), K (capital), L (labor), and alpha (exponent of capital).

**Source.** Adapted from Fig. 4.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- With $\bar{K} = \bar{L} = \bar{A} = 1$, the rental price is $r^* = 1/3$ and the wage is $w^* = 2/3$.
- More capital lowers its rental price, because the marginal product of capital falls. It also
  raises the wage: each worker now has more machines to work with, so the labor demand curve shifts up. The command
  [`change`](https://quarcs-lab.github.io/pymacro102/reference/command-change.html) runs this experiment: try `pm.production().change(K=2).plot("labor market")`.
- Whatever you do to $\bar{K}$, $\bar{L}$ or $\bar{A}$, capital always gets the same share of output and labor gets
  the rest (equation 5). Only the exponent $\alpha$ changes the split. You can see it in `pm.production().plot("shares")`.

**Your turn.** Use the sliders to find what happens to the wage $w^*$ when the number of workers $\bar{L}$
doubles from 1 to 2, holding $\bar{K}$ fixed. Then check your answer with `pm.production`.

**Hint**

$w^* = \frac{2}{3}\bar{A}(\bar{K}/\bar{L})^{1/3}$, so doubling $\bar{L}$ multiplies the wage by $(1/2)^{1/3}$. In code:
`pm.production(L=2)["w*"] / pm.production()["w*"]`.

#### Key numbers: the factor shares add up to output

Payments to capital, $r^*K^*$, and to labor, $w^*L^*$, use up all of output (equations 5 and 6).
So firms make zero economic profit, and income equals production.

```python
islandia = pm.production()                                            # K = L = A = 1
Y = islandia["Y*"]
capital_income = islandia["r*"] * islandia["K"]
labor_income = islandia["w*"] * islandia["L"]
print(f"Output Y*:                   {Y:.3f}")
print(f"Capital income r*K*:         {capital_income:.3f}   ({capital_income / Y:.0%} of output)")
print(f"Labor income w*L*:           {labor_income:.3f}   ({labor_income / Y:.0%} of output)")
print(f"Economic profit Y - rK - wL: {abs(Y - capital_income - labor_income):.3f}")
```

**Saved notebook output**

```text
Output Y*:                   1.000
Capital income r*K*:         0.333   (33% of output)
Labor income w*L*:           0.667   (67% of output)
Economic profit Y - rK - wL: 0.000
```

## Capital income and the stock market

Owners of capital receive part of what the economy produces. The stock market puts a price on that income, so a long series of U.S. share prices lets us see it in the data.

### Fig. 3: The S&P 500 stock price index

**Goal.** Read a long financial time series and connect it to the capital income of the model.

In the model, capital earns $r^*K^*$, one-third of output. A company's stock market value is the value
of its current and future capital income, so a stock price index measures the value of (part of) the
economy's capital stock. The S&P 500 covers 500 large U.S. companies. Dividing it by the consumer price
index gives a **real** index, in dollars of the same purchasing power.

The function [`pm.facts.share_prices`](https://quarcs-lab.github.io/pymacro102/facts/share_prices.html) draws the real index in every month since 1920. With `form="log"`, it is on a
ratio scale.

```python
pm.facts.share_prices(form="log").plot()
```

![Real share prices in the United States from 1920 to 2026 on a ratio scale, with the recessions in gray.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch04/ch04-fig03-real-share-prices-in-the-united-states.webp)

Static view: Real share prices in the United States. The United States: from 154.2 in January 1920 to 7,669.4 in September 2026. The largest number is 7,756.4 in August 2026 and the smallest number is 118.2 in June 1932. Gray areas are recessions. The index is the S&P 500, about 500 large companies of the United States, after inflation. Before 1957 it had fewer companies. Dividends are not in it. When did share prices fall by a large part, and how long did they need to come back? Horizontal axis: Year. Vertical axis: Real share prices (index, ratio scale). On the [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html#fig.-3-the-sp-500-stock-price-index) this graph is live: it shows the numbers when you point at a line.

The index is in September 2026 dollars, so it is about 10 percent higher than in the textbook, which
uses 2023 dollars.

**Sources.** Data: Robert Shiller, [U.S. stock market data](http://www.econ.yale.edu/~shiller/data.htm) (S&P composite index), read from the [datahub.io copy](https://github.com/datasets/s-and-p-500) up to August 2023 and extended with [S&P Dow Jones Indices, S&P 500 (`SP500`), via FRED](https://fred.stlouisfed.org/series/SP500); deflated by the [U.S. Bureau of Labor Statistics, Consumer Price Index for All Urban Consumers (`CPIAUCNS`), via FRED](https://fred.stlouisfed.org/series/CPIAUCNS).
Prepared file: [`data/ch04/fig4-3.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch04/fig4-3.csv) (see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch04/README.md)).
Chart: inspired by Fig. 4.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- On the ratio scale, equal vertical distances mean equal percentage changes. The big swings stand out: the 1929 peak and the 1932 crash, the long fall from the late
  1960s to 1982, the 2000 peak and the 2009 trough.
- Leave out `form="log"` to see the linear scale. The early decades flatten into a line near zero, and only the recent swings
  look large. For a series that grows a lot, the ratio scale is the honest picture.
- Over the whole period, the real index has grown by a factor of about 50.

#### Share prices in other countries

The S&P 500 exists only for the United States, but almost every stock market publishes an index of
share prices. The OECD collects one for each of its members and a few large emerging economies, as an
index equal to 100 in 2015. Each one is deflated by the consumer price index of its country, so these are **real** share
prices, in every month, for 40 countries.

Most series start in the 1950s or later; several start only in the 1990s, when their stock markets
opened or were rebuilt. With a list of countries, the same function uses these indices.

```python
pm.facts.share_prices(["Japan", "United States"], form="log").plot()
```

![Real share prices in Japan and the United States since 1957 on a ratio scale: Japan needed more than 30 years to come back to its peak around 1990.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch04/ch04-fig03-b-real-share-prices-japan-and-united-states.webp)

Static view: Real share prices. Japan and the United States, January 1957 to August 2026. Japan: from 19.4 in January 1959 to 222.8 in July 2026. The United States: from 21.8 in January 1957 to 163.2 in August 2026. The numbers are an index, with average of 2015 = 100. Each country has its own index, after inflation, so the lines compare growth and not levels. Dividends are not in it. For the United States, this is the index of the New York Stock Exchange. Many large technology companies are at another exchange, and this index grew less than the S&P 500. When did share prices fall by a large part, and how long did they need to come back? Horizontal axis: Year. Vertical axis: Average of 2015 = 100, ratio scale. Lines: Japan and United States. On the [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html#share-prices-in-other-countries) this graph is live: it shows the numbers when you point at a line.

**Sources.** Data: [OECD, Main Economic Indicators, total share prices for all shares, via FRED](https://fred.stlouisfed.org/series/SPASTT01USM661N) (series `SPASTT01{CC}M661N`, where `{CC}` is the country code; the link opens the U.S. series), deflated by the [Bank for International Settlements, long series on consumer prices](https://data.bis.org/topics/CPI); the S&P 500 in the notes below: as in Fig. 3.
Prepared file: [`data/ch04/share_prices.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch04/share_prices.csv) (see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch04/README.md)).
Chart: inspired by Fig. 4.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice (other countries).**

- Japan: its real share prices rose about 11-fold from 1959 to the peak of its bubble in December 1989,
  then lost about three-quarters of their value by 2011. Even in 2026 they are less than 10 percent above the 1989 peak.
- The line of the United States is the OECD index for all U.S. shares, which follows the New York
  Stock Exchange. It moves with the S&P 500 of Fig. 3 month by month (a correlation of 0.97), but since 2015 it has grown
  about 4 percent a year in real terms, against almost 9 percent for the S&P 500, whose largest companies are
  the technology giants listed on Nasdaq. **Two indices of "the U.S. stock market" can tell different stories:
  check what a series measures before you compare.**

**Your turn.** The textbook asks two questions. By how much did the real index change between 1965 and
1995? And by how much over your own lifetime? Write the first and the last year as `start=` and `end=`, and read the two values in the sentence above the graph.
Then compare the United States with Germany and the United Kingdom for the same period: which of the three markets did best?

**Hint**

Draw `pm.facts.share_prices(start=1965, end=1995)`, and divide the last value by the first one.
Then use the year you were born and 2026. For the comparison, write the three countries in a list and add
`form="index"`, which gives every country the value 100 in the first month.

## Comparing the model with the data

If countries differed only in capital per person, how rich would each one be? These figures put the model's predictions next to the actual incomes.

### Fig. 4: Predicted per capita GDP in the production model

**Goal.** Use the model to predict how rich each country should be, given its capital per person.

Dividing the production function, equation (1), by $L$ gives output per person in terms of capital per person, $k = K/L$ (equation 7):

$$y^* = \bar{A}\,\bar{k}^{1/3}$$

For now, assume every country has the same productivity, $\bar{A} = 1$. Then the model predicts that income
depends only on capital per person: $y^* = \bar{k}^{1/3}$. To compare countries, we divide both
variables by their U.S. values, so the United States equals 1.

The function [`pm.data`](https://quarcs-lab.github.io/pymacro102/reference/data.html) opens the tables behind the figures. The table `"production"` has one row per country and year from the
Penn World Table 11.0, with income and capital per person relative to the United States. Capital per person is built from the past investment
of each country. Here are the eight countries of the textbook figure in 2023, with the prediction of equation (7).

```python
eight = ["United States", "Switzerland", "Japan", "Italy", "United Kingdom", "China", "Brazil", "Burundi"]
data = pm.data("production")
chosen = data[data.year == 2023].set_index("country").loc[eight]     # one row for each country
pd.DataFrame({
    "capital per person k": chosen.capital,
    "predicted y* = k^(1/3)": chosen.capital ** (1 / 3),             # equation (7), with A = 1
    "actual y": chosen.income,
}).round(3)
```

**Saved notebook output**

| country | capital per person k | predicted y\* = k^(1/3) | actual y |
| --- | --- | --- | --- |
| United States | 1.000 | 1.000 | 1.000 |
| Switzerland | 1.596 | 1.169 | 1.234 |
| Japan | 0.949 | 0.983 | 0.607 |
| Italy | 0.842 | 0.944 | 0.693 |
| United Kingdom | 0.732 | 0.901 | 0.695 |
| China | 0.353 | 0.707 | 0.298 |
| Brazil | 0.203 | 0.588 | 0.257 |
| Burundi | 0.005 | 0.165 | 0.014 |

The function [`pm.facts.predicted_and_actual_income`](https://quarcs-lab.github.io/pymacro102/facts/predicted_and_actual_income.html) draws the prediction of the model against the actual income, both in
percent of the United States. On the dashed line, the prediction is exact. The list under the graph marks one of the countries.

```python
pm.facts.predicted_and_actual_income(eight, country="China").plot()
```

![Income in the model and in the data for eight countries: most points are above the dashed line, so the model predicts too much income for them.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch04/ch04-fig04-predicted-and-actual-income-in-8-countries.webp)

Static view: Predicted and actual income per person in 8 countries. China: actual income per person was 29.84 percent of the United States, predicted income per person was 70.67 percent of the United States. So income was 42 percent of the prediction. Points above the dashed line are countries that are poorer than the model predicts. Horizontal axis: Actual income per person (percent of the U.S.). Vertical axis: Predicted income per person (percent of the U.S.). On the dashed line, the prediction is exact. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html#fig.-4-predicted-per-capita-gdp-in-the-production-model) has a list to find a country.

**Sources.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/), Groningen Growth and Development Centre ([DOI 10.34894/FABVLR](https://doi.org/10.34894/FABVLR)), variables `rgdpo` (real GDP), `pop` (population) and `csh_i` (investment share); cite as Feenstra, Inklaar and Timmer (2015), ["The Next Generation of the Penn World Table"](https://doi.org/10.1257/aer.20130954), *American Economic Review* 105(10). Capital per person is our own perpetual-inventory estimate from PWT investment, and TFP is computed from it. The prediction of the model is $y^* = k^{1/3}$.
Prepared file: [`data/ch04/pwt_production.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch04/pwt_production.csv) (see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch04/README.md)).
Chart: inspired by Fig. 4.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- Capital per person differs enormously: Burundi has less than 1 percent of the U.S. level, and
  Switzerland about 60 percent more. The predicted incomes differ much less, because the production function is so
  bent. This is **diminishing returns to capital** at work.
- Switzerland's capital per person is more than double the United Kingdom's, yet the model predicts
  it to be only about 30 percent richer.
- Write 1980 in place of 2023 in the table: China moves up along its production function as it accumulates capital, from about 3 percent of
  U.S. capital per person in 1980 to 35 percent in 2023.
- Add `"South Korea"` and `"India"` to the list `eight`. In 2023 Korea has about as much capital per person as the United States, a little
  more than Japan. India has about 9 percent, so the model predicts India's income at about 45 percent of the U.S. level.

#### Table 4.3: the model's prediction for per capita GDP

The textbook lists the numbers behind the figure for 11 countries in 2019. We rebuild the table from our
data and put the textbook's values next to it. Our data come from a newer release of the Penn World
Table, so the numbers differ a little, but the pattern is the same.

```python
eleven = ["United States", "Switzerland", "Japan", "Italy", "Spain", "United Kingdom",
          "Brazil", "China", "South Africa", "India", "Burundi"]
in_2019 = data[data.year == 2019].set_index("country").loc[eleven]
table_4_3 = pd.DataFrame({
    "capital per person k": in_2019.capital,
    "predicted y* = k^(1/3)": in_2019.capital ** (1 / 3),     # equation (7), with A = 1
    "observed y": in_2019.income,
    "textbook: k": [1.000, 1.488, 0.914, 0.792, 0.716, 0.714, 0.195, 0.275, 0.165, 0.082, 0.005],
    "textbook: observed y": [1.000, 1.203, 0.634, 0.651, 0.645, 0.707, 0.233, 0.226, 0.200, 0.107, 0.013],
})
table_4_3.round(3)
```

**Saved notebook output**

| country | capital per person k | predicted y\* = k^(1/3) | observed y | textbook: k | textbook: observed y |
| --- | --- | --- | --- | --- | --- |
| United States | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| Switzerland | 1.557 | 1.159 | 1.252 | 1.488 | 1.203 |
| Japan | 0.985 | 0.995 | 0.645 | 0.914 | 0.634 |
| Italy | 0.825 | 0.938 | 0.693 | 0.792 | 0.651 |
| Spain | 0.728 | 0.899 | 0.666 | 0.716 | 0.645 |
| United Kingdom | 0.734 | 0.902 | 0.738 | 0.714 | 0.707 |
| Brazil | 0.203 | 0.588 | 0.253 | 0.195 | 0.233 |
| China | 0.287 | 0.659 | 0.265 | 0.275 | 0.226 |
| South Africa | 0.168 | 0.552 | 0.210 | 0.165 | 0.200 |
| India | 0.084 | 0.437 | 0.111 | 0.082 | 0.107 |
| Burundi | 0.005 | 0.169 | 0.015 | 0.005 | 0.013 |

Compare the second and third columns: for almost every country the model predicts a higher income
than the country actually has. Italy, for example, has about 82 percent of U.S. capital per person, so
the model predicts 94 percent of U.S. income, but Italy's actual income is only 69 percent.

**Your turn.** Add a column to `table_4_3` with the ratio of predicted to observed income. Which country
does the model miss by the largest factor?

**Hint**

`table_4_3["ratio"] = table_4_3["predicted y* = k^(1/3)"] / table_4_3["observed y"]`, then sort the
table with `.sort_values("ratio")`.

### Fig. 5: The model's prediction for per capita GDP

**Goal.** Compare the model's predictions with the data for 111 countries.

We plot actual income on the horizontal axis and the model's prediction on the vertical axis. If the
model were right, every country would lie on the **45-degree line**, where prediction equals data.

First, a quick look at the data. We keep the 111 countries that have data since 1960, the textbook's
sample, and sort them from poorest to richest.

```python
now = data[data.year == 2023].set_index("country")
now.sort_values("income").head()
```

**Saved notebook output**

Table: GDP per person, capital per person, and total factor productivity in 111 countries, relative to the United States, by year, 1980 to 2023 (Chapter 4)

| Country | Year | Income (GDP per person, United States = 1) | Capital (capital per person, United States = 1) | Productivity (total factor productivity, United States = 1) |
| --- | --- | --- | --- | --- |
| Venezuela | 2023 | 0.0022 | 0.154 | 0.0041 |
| Burundi | 2023 | 0.0136 | 0.005 | 0.0822 |
| Democratic Republic of the Congo | 2023 | 0.0147 | 0.009 | 0.0701 |
| Central African Republic | 2023 | 0.0151 | 0.012 | 0.0663 |
| Mozambique | 2023 | 0.0212 | 0.022 | 0.0754 |

Data: Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015), CC BY 4.0. Capital is an estimate of the book, by perpetual inventory with 5 percent depreciation

Look at the first row. Venezuela's GDP per person appears to be about 0.2 percent of the U.S. level, or
roughly 160 dollars a year, which is not plausible. During Venezuela's hyperinflation the price data
behind this number broke down. **Always look at your data before using it.** We drop Venezuela and continue
with 110 countries.

```python
now = now.drop("Venezuela")
len(now)                            # the number of countries that are left
```

**Saved notebook output**

```text
110
```

Both axes use a **ratio scale**, with the United States at 1. The graph also lets you change the
exponent $\alpha$ on capital, to test the textbook's argument about it. The sentence above the graph reports two numbers for each exponent: how many
countries lie above the 45-degree line, and how many times richer the model predicts the typical country to be. The list marks any
country, and we start with Burundi.

```python
pm.production().plot("predicted income", country="Burundi")
```

![Predicted and actual income in 110 countries: with capital alone, the model predicts too much income for 104 of them, Burundi most of all.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch04/ch04-fig05-predicted-income-in-110-countries.webp)

Static view: Can capital alone explain incomes? 110 countries. In 2023, GDP per person of Burundi was 1.4 percent of the American one. With the same productivity in every country, the model predicts 16.5 percent. 104 of the 110 countries lie above the dotted line. For the typical country, the prediction is 2.8 times the actual number. Where do the poor countries lie, and where do the rich ones? Then move alpha to 1. Horizontal axis: GDP per person in the data (U.S. = 1, ratio scale). Vertical axis: GDP per person in the model (U.S. = 1, ratio scale). On the dotted line, the prediction is equal to the data. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html#fig.-5-the-models-prediction-for-per-capita-gdp) has a live slider for alpha (exponent of capital) and a list to find a country.

**Sources.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/), Groningen Growth and Development Centre ([DOI 10.34894/FABVLR](https://doi.org/10.34894/FABVLR)), variables `rgdpo` (real GDP), `pop` (population) and `csh_i` (investment share); cite as Feenstra, Inklaar and Timmer (2015), ["The Next Generation of the Penn World Table"](https://doi.org/10.1257/aer.20130954), *American Economic Review* 105(10). Capital per person is our own perpetual-inventory estimate from PWT investment, and TFP is computed from it.
Prepared file: [`data/ch04/pwt_production.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch04/pwt_production.csv) (see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch04/README.md)).
Chart: inspired by Fig. 4.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- With $\alpha = 1/3$, almost every country lies far **above** the 45-degree line: the model predicts that
  poor countries should be much richer than they are. Burundi is predicted to have about 1/6 of U.S.
  income, but it actually has about 1/74. The number for the typical country is the median of predicted
  over actual income: the typical country is predicted to be 2.8 times richer than it is.
- The gap shrinks as income rises, and the richest countries lie close to the line.
- Move the exponent to $\alpha = 1$, so that $y = k$. The poor countries now overshoot and fall *below* the
  line: Burundi is predicted at about 1/221 of U.S. income, but it has about 1/74. Most rich countries stay
  above it. Capital's share of income is close to 1/3 in the data, so raising the
  exponent is not a good way to rescue the model.

**Your turn.** Hover over the points to find two countries that lie unusually far above the cloud for their
income level. Then find two that lie close to the 45-degree line with $\alpha = 1/3$.

**Hint**

Points high above their neighbors have a lot of capital for their income. Points near the line are countries
where capital alone almost explains income. Start at the top right of the chart.

## Total factor productivity

The model fits much better once productivity can differ across countries. Here we measure that productivity, called TFP, as the part of income that capital does not explain.

**Explore any country.** Open the [PWT Snapshots](https://quarcs-lab.github.io/macro102-site/apps/pwt-snapshots.html#c=CHN,IND,BRA&p=tfp) to compare TFP in China, India and Brazil relative to the United States, or any other country.

### Fig. 6: The U.S. and Chinese production functions

**Goal.** Bring productivity back into the model and measure it.

Countries are poorer than their capital predicts, so they must use their capital and labor less
efficiently: they have a lower $\bar{A}$. We cannot observe $\bar{A}$ directly, but we observe everything else in
equation (7), $y^* = \bar{A}\bar{k}^{1/3}$. So we choose the $\bar{A}$ that makes the equation hold exactly (equation 8):

$$\bar{A} = \frac{y^*}{\bar{k}^{1/3}}$$

This is **total factor productivity (TFP)**. It is already in our data as the column `productivity`. A lower TFP shifts
the whole production function down.

The graph named `"capital and income"` draws two production functions: one with U.S. productivity, and one with the productivity of the country that you
choose. The sentence above the graph has the numbers of the country: its capital, its income, the income it would have with U.S. TFP, and its implied TFP.

```python
pm.production().plot("capital and income", country="China")
```

![The production functions with American and with Chinese productivity: the arrow is the income that China loses through its lower productivity.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch04/ch04-fig06-production-functions-united-states-and-china.webp)

Static view: Capital and productivity of China. In 2023, China had 35.3 percent of American capital per person. With American productivity, its GDP per person would be 70.7 percent of the American one. It was 29.8 percent, so its total factor productivity was 0.422. Press Play to see all years since 1980. Horizontal axis: Capital per person, k (United States = 1). Vertical axis: GDP per person, y (United States = 1). The black line is the production function with American productivity, and the blue line is the one of the country. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html#fig.-6-the-u.s.-and-chinese-production-functions) has a Play button that moves the years and a list to find a country.

**Sources.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/), Groningen Growth and Development Centre ([DOI 10.34894/FABVLR](https://doi.org/10.34894/FABVLR)), variables `rgdpo` (real GDP), `pop` (population) and `csh_i` (investment share); cite as Feenstra, Inklaar and Timmer (2015), ["The Next Generation of the Penn World Table"](https://doi.org/10.1257/aer.20130954), *American Economic Review* 105(10). Capital per person is our own perpetual-inventory estimate from PWT investment, and TFP is computed from it.
Prepared file: [`data/ch04/pwt_production.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch04/pwt_production.csv) (see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch04/README.md)).
Chart: adapted from Fig. 4.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- In 2023, China had 35 percent of U.S. capital per person. With U.S. productivity, it would have about
  71 percent of U.S. income. Its actual income is 30 percent, so its implied TFP is 0.42.
- The textbook, using 2019 data from an older release of the Penn World Table, finds a TFP of 0.35 for
  China. The newer release revises China's income up, and China has also kept growing since 2019.
- Choose Japan in the list: it has almost as much capital per person as the United States, but much lower TFP.

**Your turn.** Compare India with China. For each of the two, divide actual income by the income it would have with
U.S. TFP. Which one has the smaller ratio? What does that tell you about its TFP?

**Hint**

The sentence above the graph gives both incomes, and their ratio is the implied TFP, equation (8). A smaller ratio means a lower $\bar{A}$.
Do not compare the vertical distances in percentage points: the one of China is larger only because China has more capital. Check with `pm.production(country="India")["A"]`, which takes the numbers of India from the data.

### Fig. 7: Measuring TFP so the model fits exactly

**Goal.** See how TFP varies across all 110 countries, and over time.

We plot implied TFP against income, both on ratio scales. Press the play button to move through the
years. Capital per person in the earliest years depends heavily on a starting guess, so we begin in 1980.

On the dotted line, productivity alone would explain the income gap.

```python
pm.production().plot("productivity", country="Bolivia")
```

![Total factor productivity and GDP per person in 110 countries: richer countries have higher productivity, and Bolivia is in blue.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch04/ch04-fig07-productivity-and-income-in-110-countries.webp)

Static view: Productivity and income in 110 countries. In 2023, GDP per person of Bolivia was 0.132 times the American one. This is the product of two factors: 0.41 from capital per person, and 0.323 from productivity. Press Play to see all years since 1980. Horizontal axis: GDP per person (United States = 1, ratio scale). Vertical axis: Total factor productivity (United States = 1, ratio scale). On the dotted line, productivity alone explains the gap. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html#fig.-7-measuring-tfp-so-the-model-fits-exactly) has a Play button that moves the years and a list to find a country.

**Sources.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/), Groningen Growth and Development Centre ([DOI 10.34894/FABVLR](https://doi.org/10.34894/FABVLR)), variables `rgdpo` (real GDP), `pop` (population) and `csh_i` (investment share); cite as Feenstra, Inklaar and Timmer (2015), ["The Next Generation of the Penn World Table"](https://doi.org/10.1257/aer.20130954), *American Economic Review* 105(10). Capital per person is our own perpetual-inventory estimate from PWT investment, and TFP is computed from it.
Prepared file: [`data/ch04/pwt_production.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch04/pwt_production.csv) (see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch04/README.md)).
Chart: inspired by Fig. 4.7 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- The points form a tight upward cloud: rich countries have high TFP, and poor countries have low TFP.
- The differences are large. In the poorest countries TFP is less than 1/10 of the U.S. level.
- Hover over the top right: Ireland, Norway, Singapore and Switzerland all have higher TFP than the
  United States. A few countries, such as Egypt and Syria, have high TFP for their income level.

#### Table 4.4: implied TFP for the textbook's countries

Per capita GDP equals $\bar{k}^{1/3}$ times implied TFP. The textbook's values for 2019 are in the last column.

```python
table_4_4 = pd.DataFrame({
    "observed y": in_2019.income,
    "k^(1/3)": in_2019.capital ** (1 / 3),
    "implied TFP": in_2019.productivity,
    "textbook: implied TFP": [1.000, 1.054, 0.654, 0.703, 0.721, 0.792, 0.402, 0.347, 0.365, 0.247, 0.074],
})
table_4_4.round(3)
```

**Saved notebook output**

| country | observed y | k^(1/3) | implied TFP | textbook: implied TFP |
| --- | --- | --- | --- | --- |
| United States | 1.000 | 1.000 | 1.000 | 1.000 |
| Switzerland | 1.252 | 1.159 | 1.080 | 1.054 |
| Japan | 0.645 | 0.995 | 0.648 | 0.654 |
| Italy | 0.693 | 0.938 | 0.739 | 0.703 |
| Spain | 0.666 | 0.899 | 0.741 | 0.721 |
| United Kingdom | 0.738 | 0.902 | 0.818 | 0.792 |
| Brazil | 0.253 | 0.588 | 0.430 | 0.402 |
| China | 0.265 | 0.659 | 0.402 | 0.347 |
| South Africa | 0.210 | 0.552 | 0.379 | 0.365 |
| India | 0.111 | 0.437 | 0.255 | 0.247 |
| Burundi | 0.015 | 0.169 | 0.088 | 0.074 |

#### Key numbers: capital or TFP?

Equation (7) splits the income gap between two countries into a TFP part and a capital part (equation 9):

$$\frac{y^*_{rich}}{y^*_{poor}} = \frac{\bar{A}_{rich}}{\bar{A}_{poor}} \times \left(\frac{\bar{k}_{rich}}{\bar{k}_{poor}}\right)^{1/3}$$

The textbook compares the five richest and the five poorest countries in 2019: incomes differ by a factor
of 75, capital explains a factor of about 5 and TFP a factor of about 15. We redo the calculation for 2023.

```python
ranked = now.sort_values("income")
poorest, richest = ranked.head(5), ranked.tail(5)
income_ratio = richest.income.mean() / poorest.income.mean()
capital_factor = (richest.capital.mean() / poorest.capital.mean()) ** (1 / 3)      # equation (9)
print("Five richest:", ", ".join(richest.index))
print("Five poorest:", ", ".join(poorest.index))
print(f"Income ratio, rich / poor:   {income_ratio:.0f}")
print(f"Factor explained by capital: {capital_factor:.1f}")
print(f"Factor explained by TFP:     {income_ratio / capital_factor:.1f}")
```

**Saved notebook output**

```text
Five richest: Switzerland, Luxembourg, Norway, Singapore, Ireland
Five poorest: Burundi, Democratic Republic of the Congo, Central African Republic, Mozambique, Madagascar
Income ratio, rich / poor:   82
Factor explained by capital: 5.2
Factor explained by TFP:     15.9
```

Our income ratio for 2023 is a little larger than the textbook's 75 for 2019. The split is very close: capital explains a factor of about 5, and TFP about three times as
much. In logarithms, capital explains a bit more than one-third of the gap
($\log 5.2 / \log 82 \approx 0.37$).

We can do the same for Burundi and the United States. With capital differences only, Burundi's income
would be $\bar{k}^{1/3}$ of the U.S. level. With TFP differences only, it would be its TFP.

```python
burundi = now.loc["Burundi"]
capital_only, tfp_only = burundi.capital ** (1 / 3), burundi.productivity
print(f"Actual income relative to the U.S.: 1/{1 / burundi.income:.0f}")
print(f"With capital differences only:      1/{1 / capital_only:.1f}")
print(f"With TFP differences only:          1/{1 / tfp_only:.1f}")
print(f"Share of the (log) gap due to capital: {np.log(capital_only) / np.log(burundi.income):.0%}")
```

**Saved notebook output**

```text
Actual income relative to the U.S.: 1/74
With capital differences only:      1/6.0
With TFP differences only:          1/12.2
Share of the (log) gap due to capital: 42%
```

**Your turn.** Repeat the rich–poor calculation with the *ten* richest and *ten* poorest countries. Does
the split between capital and TFP change much?

**Hint**

Replace `.head(5)` and `.tail(5)` with `.head(10)` and `.tail(10)` in a copy of the cell above.

#### A figure we cannot draw: Korea at night (textbook Fig. 4.8)

Why is TFP so different across countries? The textbook points to human capital, technology,
**institutions** and **misallocation**. Its most striking example is a satellite photograph of the Korean
peninsula at night. South Korea is full of light, while North Korea is almost completely dark except for
its capital, Pyongyang. Reliable income data for North Korea do not exist, so this figure cannot be
rebuilt from data. You can see a similar photograph, taken from the International Space Station, at NASA's
[*The Koreas at Night*](https://science.nasa.gov/earth/earth-observatory/the-koreas-at-night-83182/).

## Reform and growth: China and Russia

Two large economies changed their institutions after 1990 in very different ways. We compare how their incomes moved since then.

**Explore the long record.** Open the [GMD Snapshots](https://quarcs-lab.github.io/macro102-site/apps/gmd-snapshots.html#c=CHN,RUS&y=1950-2031&p=gdppc) to compare real GDP per capita in China and Russia since 1950, or any other country.

### Fig. 8: Per capita GDP in China and Russia

**Goal.** Compare two very different paths of economic reform after 1990.

Russia reformed quickly, a "big bang" that swept away the old institutions at once. China reformed
gradually. The figure shows what happened to income per person.

The function [`pm.facts.income_per_person`](https://quarcs-lab.github.io/pymacro102/facts/income_per_person.html) draws GDP per person of the countries in the list. With
`measure="Penn World Table"`, it uses the data of this chapter.

```python
pm.facts.income_per_person(["China", "Russia"], start=1990, measure="Penn World Table").plot()
```

![Income per person in China and Russia from 1990 to 2023: China grows every year, and Russia falls until about 1999 and then recovers.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch04/ch04-fig08-income-in-china-and-russia.webp)

Static view: Income per person. China and Russia, 1990 to 2023. China: from \$1,923 to \$21,748. Russia: from \$18,735 to \$39,227. Income is measured as GDP per person. Levels have international prices, which compare countries. Growth and indexes take real GDP at national prices, which follow one country over the years, so they can differ from the rise of these levels. Which countries came closer to each other, and when? With form="log", a steeper line is faster growth. Horizontal axis: Year. Vertical axis: Income per person (US dollars of 2021). Lines: China and Russia. On the [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html#fig.-8-per-capita-gdp-in-china-and-russia) this graph is live: it shows the numbers when you point at a line.

**Sources.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/), Groningen Growth and Development Centre ([DOI 10.34894/FABVLR](https://doi.org/10.34894/FABVLR)), variables `rgdpo` (real GDP), `pop` (population) and `csh_i` (investment share); cite as Feenstra, Inklaar and Timmer (2015), ["The Next Generation of the Penn World Table"](https://doi.org/10.1257/aer.20130954), *American Economic Review* 105(10). GDP per person is `rgdpo` / `pop`, in 2021 dollars.
Prepared file: [`data/ch04/pwt_production.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch04/pwt_production.csv) (see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch04/README.md)).
Chart: inspired by Fig. 4.9 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- Russia's income fell for most of the 1990s and only passed its 1990 level again in 2006.
- China's income rose steadily, by more than 7 percent a year.
- Add `form="log"` in the parentheses for the ratio scale. There, the line of China is close to straight: it grew at a similar rate for three decades.

#### Key numbers: Russia and China

```python
income = pm.facts.income_per_person(["China", "Russia"], start=1990, measure="Penn World Table").data
china, russia = income["China"], income["Russia"]                  # one value for each year
recovered = russia[(russia.index > 1990) & (russia > russia[1990])].index[0]
print(f"Russia, 1990: {russia[1990]:,.0f} dollars; lowest point {russia.min():,.0f} in {russia.idxmin()}")
print(f"Fall of Russia from 1990 to 1999: {1 - russia[1999] / russia[1990]:.0%}")
print(f"First year above the 1990 level: {recovered}")
print(f"China, 1990 and 2019: {china[1990]:,.0f} and {china[2019]:,.0f} dollars")
print(f"Average growth of China, 1990 to 2019: {(china[2019] / china[1990]) ** (1 / 29) - 1:.1%} a year")
```

**Saved notebook output**

```text
Russia, 1990: 18,735 dollars; lowest point 9,617 in 1999
Fall of Russia from 1990 to 1999: 49%
First year above the 1990 level: 2006
China, 1990 and 2019: 1,923 and 17,973 dollars
Average growth of China, 1990 to 2019: 8.0% a year
```

The textbook says Russia's income fell by 40 percent, but its own data show a fall of about 48 percent
from 1990 to 1999, and ours about 49 percent. For China the textbook reports growth of about 6 percent a year. The
newer Penn World Table revises China's income in 1990 down and in 2019 up, which raises the growth rate
to about 8 percent.

**Your turn.** Add Poland and Ukraine to the chart. Both left communism around 1990. Which of the two
looks more like Russia, and which more like China?

**Hint**

Add `"Poland"` and `"Ukraine"` to the list of countries. Then add `form="log"` to compare growth rates on the ratio scale.

## Concluding remarks

- The **Cobb-Douglas production function**, equation (1), $Y = \bar{A}K^{1/3}L^{2/3}$, has constant returns to
  scale but a **diminishing marginal product** of each input on its own, equations (2) and (3).
- Firms hire each input until its marginal product equals its price. In equilibrium, equation (4), all
  capital and labor are employed, $r^* = \frac{1}{3}\bar{A}(\bar{L}/\bar{K})^{2/3}$ and $w^* = \frac{2}{3}\bar{A}(\bar{K}/\bar{L})^{1/3}$.
  Capital earns one-third of output and labor two-thirds, whatever the amounts of capital and labor
  (equation 5), and payments exhaust output, so profit is zero (equation 6).
- Per person, the model says $y^* = \bar{A}\bar{k}^{1/3}$, equation (7). With equal productivity, it predicts much
  smaller income gaps than we see, because of diminishing returns to capital.
- Measured as the residual that makes the model fit, equation (8), **TFP** differs enormously across
  countries. The split of income gaps in equation (9) shows that it explains most of the gap between rich
  and poor, roughly two-thirds to three-quarters of it.
- The production model takes capital as given. The next chapter, on the **Solow model**, explains where
  capital per person comes from.

## Practice problems

These problems put the chapter to work in three ways: conceptual problems apply the production model to real cases, data-based problems send you back to the Penn World Table data, and modeling problems use the interactive model to answer policy questions. Each problem is marked Basic, Intermediate or Challenge; try it on your own first, and only then open the Hint and the Solution. The sliders of the modeling problems work on this page and in Colab (open the notebook with the badge at the top).

### Conceptual problems

**Problem 1 (Basic): The U.S. economy through the lens of the model.** In 2024, U.S. GDP was 29,381 billion dollars ([U.S. Bureau of Economic Analysis, Gross Domestic Product (`GDPA`), via FRED](https://fred.stlouisfed.org/series/GDPA)), and on average 161.3 million people had a job (the mean of the twelve monthly values of the [U.S. Bureau of Labor Statistics, Employment Level (`CE16OV`), via FRED](https://fred.stlouisfed.org/series/CE16OV)). Treat GDP as the model's output $Y$ and employment as its labor $L$.

(a) According to the factor shares of equation (5), how much of this income went to labor, and how much to capital?

(b) What average wage per worker does the hiring rule for labor, equation (3), imply? Give two reasons why it is higher than the pay that a typical worker sees on a paycheck.

**Hint**

Labor gets two-thirds of output and capital one-third. Equation (3) says $w = \frac{2}{3}\cdot\frac{Y}{L}$: first compute output per worker, then take two-thirds of it. Think about what the model counts as "labor income", and about the difference between an average and a typical value.

**Your answer:**

**Solution**

(a) By equation (5), labor receives $w^*L^*/Y^* = 2/3$ of output and capital $r^*K^*/Y^* = 1/3$:

$$w^*L^* = \tfrac{2}{3}\times 29{,}381 \approx 19{,}587 \text{ billion dollars}, \qquad r^*K^* = \tfrac{1}{3}\times 29{,}381 \approx 9{,}794 \text{ billion dollars}.$$

That is about \$19.6 trillion for workers and \$9.8 trillion for the owners of capital. The two add up to GDP, as equation (6) says.

(b) Output per worker is $Y/L = 29{,}381\text{ billion} / 161.348\text{ million} \approx 182{,}097$ dollars a year. The hiring rule gives

$$w^* = \frac{2}{3}\cdot\frac{Y}{L} \approx \frac{2}{3}\times 182{,}097 \approx 121{,}398 \text{ dollars a year}.$$

A typical paycheck is smaller for two reasons. First, the model's wage is *all* labor income per worker: it includes what employers pay for health insurance, pensions and payroll taxes, which never appear in take-home pay. Second, it is an *average*, and a few very high earners pull an average up; the typical (median) worker earns less than the average worker. The model has one kind of worker, so it cannot tell these apart.

```python
Y_us, L_us = 29380.991e9, 161.348e6        # 2024 GDP in dollars and employment in people
print(f"(a) labor income {2 / 3 * Y_us / 1e9:,.0f} billion, capital income {Y_us / 3 / 1e9:,.0f} billion")
print(f"(b) output per worker {Y_us / L_us:,.0f} dollars; model wage w* = {2 / 3 * Y_us / L_us:,.0f} dollars")
```

**Problem 2 (Intermediate): Misallocation lowers measured TFP.** A hypothetical country has two ice-cream firms with the same technology, $Y_i = K_i^{1/3}L_i^{2/3}$ with $\bar{A} = 1$, and one worker each. The country owns 8 machines. The old firm belongs to a well-connected family and gets cheap loans, so it runs 7 machines; a new start-up gets only 1.

(a) Compute each firm's output and total output.

(b) Compute each firm's marginal product of capital with equation (2). Which firm would add more output with one extra machine?

(c) Move the machines one at a time from the old firm to the start-up. Which split of the 8 machines gives the most output, and by what percent does total output rise compared with (a)?

(d) An economist sees only the totals: 8 machines, 2 workers and the output of (a). She measures TFP with equation (8), applied to the whole economy. What TFP does she find? Why would a competitive capital market, in which every firm pays the same rental price, avoid this loss? [Hsieh and Klenow (2009)](https://doi.org/10.1162/qjec.2009.124.4.1403) estimate that if capital and labor were spread across plants as evenly as in the United States, judged by their marginal products, manufacturing TFP would rise by 30 to 50 percent in China and by 40 to 60 percent in India.

**Hint**

With one worker, a firm's output is just $K_i^{1/3}$, and its MPK is $\frac{1}{3}K_i^{-2/3}$. For (d), the whole economy's TFP is total output divided by $K^{1/3}L^{2/3}$ with $K = 8$ and $L = 2$. For the last question, recall the hiring rule for capital in each firm.

**Your answer:**

**Solution**

(a) The old firm makes $7^{1/3} \approx 1.913$ tons and the start-up $1^{1/3} = 1$ ton, so total output is about $2.913$ tons.

(b) By equation (2) with $L_i = 1$, $MPK_i = \frac{1}{3}K_i^{-2/3}$. For the old firm, $\frac{1}{3}\times 7^{-2/3} \approx 0.091$; for the start-up, $\frac{1}{3}\times 1^{-2/3} \approx 0.333$. One more machine adds almost four times as much output at the start-up.

(c) Output for each split:

| Machines, old firm and start-up | Total output | MPK, old firm | MPK, start-up |
|---|---|---|---|
| 7 and 1 | 2.913 | 0.091 | 0.333 |
| 6 and 2 | 3.077 | 0.101 | 0.210 |
| 5 and 3 | 3.152 | 0.114 | 0.160 |
| 4 and 4 | 3.175 | 0.132 | 0.132 |

Output is largest with 4 machines in each firm, where the two marginal products are equal. It rises from 2.913 to 3.175 tons, by about 9.0 percent, with the same machines and workers.

(d) For the whole economy, $K^{1/3}L^{2/3} = 8^{1/3}\times 2^{2/3} = 2\times 2^{2/3} \approx 3.175$. The measured TFP is

$$\bar{A} = \frac{2.913}{3.175} \approx 0.918,$$

about 8.2 percent below the true productivity of each firm, $\bar{A} = 1$. Nothing is wrong with the technology: the loss comes from where the machines are. In a competitive market, each firm rents machines until $MPK_i = r$. With one rental price for everybody, the marginal products are equal, and with the same technology and the same labor that means the same number of machines in each firm: the efficient split. Cheap loans for the connected firm lower its cost of capital below $r$, so it keeps renting machines whose marginal product is low. Measured TFP, a residual, records the loss as lower productivity. Hsieh and Klenow's estimates suggest that in China and India this kind of loss is large.

```python
for K_old, K_new in [(7, 1), (6, 2), (5, 3), (4, 4)]:
    old, new = pm.production(K=K_old), pm.production(K=K_new)               # one worker in each firm
    print(f"{K_old} and {K_new} machines: output {old['Y*'] + new['Y*']:.3f};  MPK {old['r*']:.3f} and {new['r*']:.3f}")
Y_total = pm.production(K=7)["Y*"] + pm.production(K=1)["Y*"]
print(f"Measured TFP with 7 and 1 machines: {Y_total / pm.production(K=8, L=2)['Y*']:.3f}")
```

**Problem 3 (Challenge): Why does Ireland top the TFP ranking?** In our data for 2023, Ireland has the highest implied TFP of the 110 countries of Fig. 7, 1.50 times the U.S. level, with income per person 1.82 times and capital per person 1.77 times the U.S. level. Much of Ireland's GDP, however, is income of multinational firms that have moved their headquarters, their patents and other intellectual property, or their fleets of leased aircraft to Ireland. Ireland's Central Statistics Office therefore publishes a second measure, modified gross national income (GNI\*), which starts from GDP and takes out the profits that these firms send abroad, the income of relocated headquarters, and the depreciation of their intellectual property and leased aircraft: in 2023 it was 55.5 percent of GDP ([CSO, Annual National Accounts 2024](https://www.cso.ie/en/releasesandpublications/ep/p-ana/annualnationalaccounts2024/gniandde-globalisedresults/)).

(a) Use equation (8) to explain why the measured TFP rises one for one with any overstatement of output. Besides efficiency, what else can end up in this residual?

(b) Suppose GNI\* measures Ireland's income better than GDP, so that income per person is 55.5 percent of the measured value, while capital per person stays at 1.77. Treat U.S. GDP as a good measure of U.S. income. What are Ireland's income per person and TFP relative to the United States now?

(c) The same firms' patents and aircraft are also counted in Ireland's capital stock. Suppose, hypothetically, that Ireland's true capital per person is only half the measured value. Recompute TFP with the income of (b). Which mistake moves measured TFP more, an error in output or an error in capital, and why?

**Hint**

Equation (8) is $\bar{A} = y/\bar{k}^{1/3}$, so the elasticity of measured TFP is $1$ with respect to $y$ and $-1/3$ with respect to $\bar{k}$. In (b), multiply $y$ by 0.555 and keep $\bar{k}$; in (c), also multiply $\bar{k}$ by 0.5.

**Your answer:**

**Solution**

(a) TFP is not observed: it is whatever makes equation (7) hold, $\bar{A} = y/\bar{k}^{1/3}$. If measured output is 10 percent too high, measured TFP is 10 percent too high as well, since $y$ enters with an exponent of 1. So the residual collects everything that raises measured income per person for given capital: true efficiency, but also natural resources (oil, gas, minerals), human capital, and plain measurement problems such as profits that firms book in a country for tax reasons.

(b) Income per person becomes $1.818\times 0.555 \approx 1.009$ times the U.S. level, about the same as the United States. Because $\bar{k}$ does not change, TFP falls in the same proportion:

$$\bar{A} = 1.502\times 0.555 \approx 0.834.$$

With this TFP, Ireland would rank 13th of the 110 countries instead of first, between Austria and Sweden.

(c) Halving capital per person multiplies $\bar{k}^{1/3}$ by $0.5^{1/3} \approx 0.794$, so TFP is divided by 0.794, that is, multiplied by $0.5^{-1/3} \approx 1.260$:

$$\bar{A} = \frac{1.009}{(0.5\times 1.773)^{1/3}} \approx 1.051.$$

The output error matters much more. Cutting output by 44.5 percent cut TFP by 44.5 percent, while halving capital raised TFP by only 26 percent, because capital enters with an exponent of only $1/3$. Development accounting is therefore most sensitive to how we measure GDP. Ireland is the extreme case of a general lesson: before reading a country's TFP as "efficiency", check what its GDP measures.

### Data-based problems

**Problem 4 (Basic): Is capital more unequal than income?** Load this chapter's [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) data, `pm.data("production")`, and keep the 110 countries of Fig. 5 in 2023 (without Venezuela). Compute the ratio of the 90th to the 10th percentile of capital per person, `capital`, and of income per person, `income`. Which of the two is more unequal across countries? What income ratio would equation (7) predict from the capital ratio if every country had the same TFP?

**Hint**

`cross.capital.quantile(0.9)` gives the value below which 90 percent of the countries lie. Keep the rows of 2023 and drop Venezuela, as we did for the table `now` in Fig. 5. With $\bar{A}$ equal everywhere, $y = \bar{k}^{1/3}$, so the predicted income ratio is the capital ratio to the power $1/3$.

**Solution**

We filter the year and the sample, then divide the two percentiles of each column.

```python
panel = pm.data("production")
cross = panel[(panel.year == 2023) & (panel.country != "Venezuela")]      # implausible GDP, as in Fig. 5
for column in ["capital", "income"]:
    ratio = cross[column].quantile(0.9) / cross[column].quantile(0.1)
    print(f"{column}: 90th / 10th percentile = {ratio:.1f}")
k_ratio = cross.capital.quantile(0.9) / cross.capital.quantile(0.1)
print(f"Predicted income ratio with equal TFP: {k_ratio ** (1 / 3):.2f}")
```

The country at the 90th percentile has 53.5 times the capital per person of the country at the 10th percentile, but only 24.2 times its income. Capital is about twice as unequal as income. With equal TFP, though, the model predicts an income ratio of only $53.5^{1/3} \approx 3.77$, because of the strong diminishing returns to capital. The actual income ratio is more than six times larger than that, so most of the income differences must come from TFP.

**Problem 5 (Intermediate): Catching up: capital or TFP?** Between 1980 and 2023, China's income per person rose from about 3 percent to 30 percent of the U.S. level. Equation (9) splits a change over time just as it splits a gap between two countries: the change in the log of relative income equals the change in the log of relative TFP plus one-third of the change in the log of relative capital per person. For China, South Korea, Indonesia and Mexico, compute these three changes from 1980 to 2023, and the share of the income change that comes from capital. Which country's catch-up relied most on capital? What happened in Mexico?

**Hint**

For one country, `one = panel[panel.country == "China"].set_index("year")` lets you write `one.income[2023]`. The income change is `np.log(one.income[2023] / one.income[1980])`; the capital part divides the log change of `capital` by 3, and the TFP part is the log change of `productivity`. A loop over the four names prints one line per country.

**Solution**

For each country we take logs of the 2023/1980 ratios. The capital and TFP parts add up to the income change.

```python
panel = pm.data("production")
print("country         income  capital     TFP   capital share")
for name in ["China", "South Korea", "Indonesia", "Mexico"]:
    one = panel[panel.country == name].set_index("year")
    income = np.log(one.income[2023] / one.income[1980])                # change in log relative income
    capital = np.log(one.capital[2023] / one.capital[1980]) / 3         # one-third of the capital change
    tfp = np.log(one.productivity[2023] / one.productivity[1980])       # change in log relative TFP
    print(f"{name:14s} {income:7.2f} {capital:8.2f} {tfp:7.2f} {capital / income:15.2f}")
```

| Country | Income change (log) | Capital part | TFP part | Capital share |
|---|---|---|---|---|
| China | 2.35 | 0.85 | 1.50 | 0.36 |
| South Korea | 1.49 | 0.68 | 0.81 | 0.46 |
| Indonesia | 0.94 | 0.69 | 0.25 | 0.73 |
| Mexico | −0.54 | −0.02 | −0.52 | 0.04 |

China's relative income rose by a factor of about $e^{2.35} \approx 10.5$. Capital explains about a third of this rise in logs and TFP about two-thirds, close to the split of the gap between rich and poor countries in the Key numbers after Fig. 7. Indonesia relied most on capital: almost three-quarters of its catch-up came from accumulating machines and buildings, and its TFP rose only a little relative to the United States. Mexico fell *behind*: its income per person dropped from 47 to 27 percent of the U.S. level, and almost all of the fall, 96 percent of it in logs, came from relative TFP, while its relative capital barely changed.

**Problem 6 (Challenge): Where does capital earn the most?** [Lucas (1990)](https://ideas.repec.org/a/aea/aecrev/v80y1990i2p92-96.html) asked why so little capital flows from rich to poor countries. If India and the United States differed only in capital, he showed, the marginal product of capital in India would have to be about 58 times the U.S. one ([Alfaro, Kalemli-Ozcan and Volosovych 2005](https://www.nber.org/papers/w11901)). Check this puzzle with our data for 2023, using the 110 countries of Fig. 5 without the United States.

(a) Equation (2) per person reads $MPK = \frac{1}{3}y/\bar{k}$. Show that a country's MPK relative to the United States is $y_{rel}/k_{rel}$, and that with equal TFP it would be $k_{rel}^{-2/3}$.

(b) Compute both for each country. Merge in the income groups of the table `pm.data("groups")` (from the [World Bank country and lending groups](https://datahelpdesk.worldbank.org/knowledgebase/articles/906519-world-bank-country-and-lending-groups)) and report the median of each measure by income group.

(c) Where is the return to capital highest? How does the measured gap compare with the gap the model predicts under equal TFP, and what does this suggest about Lucas's puzzle?

**Hint**

(a) Divide the MPK of country $i$ by the U.S. MPK: the $\frac{1}{3}$ cancels. Then replace $y_{rel}$ with $k_{rel}^{1/3}$. (b) `cross.merge(groups[["country", "income level"]], on="country")` adds the income group to each row, and `.groupby("income level")[[...]].median()` gives a table of medians.

**Your answer:**

**Solution**

(a) For country $i$ and the United States,

$$\frac{MPK_i}{MPK_{US}} = \frac{\frac{1}{3}\,y_i/\bar{k}_i}{\frac{1}{3}\,y_{US}/\bar{k}_{US}} = \frac{y_i/y_{US}}{\bar{k}_i/\bar{k}_{US}} = \frac{y_{rel}}{k_{rel}}.$$

With equal TFP, equation (7) gives $y_{rel} = k_{rel}^{1/3}$, so $MPK_{rel} = k_{rel}^{1/3}/k_{rel} = k_{rel}^{-2/3}$. A country with 1/8 of U.S. capital per person would then earn $8^{2/3} = 4$ times the U.S. return.

(b) We build both columns, merge the income groups and take medians.

```python
panel, groups = pm.data("production"), pm.data("groups")
cross = panel[(panel.year == 2023) & ~panel.country.isin(["Venezuela", "United States"])]
cross = cross.merge(groups[["country", "income level"]], on="country")
cross["mpk_equal_tfp"] = cross.capital ** (-2 / 3)            # MPK relative to the U.S. with U.S. TFP
cross["mpk_measured"] = cross.income / cross.capital          # with each country's own TFP
order = ["low", "lower middle", "upper middle", "high"]
by_group = cross.groupby("income level")
print(by_group[["mpk_equal_tfp", "mpk_measured"]].median().loc[order].round(2))
print(by_group.size().loc[order])
```

| Income group (countries) | MPK relative to the U.S., equal TFP | MPK relative to the U.S., measured |
|---|---|---|
| Low income (16) | 16.20 | 2.03 |
| Lower middle income (28) | 7.77 | 1.34 |
| Upper middle income (28) | 3.10 | 1.23 |
| High income (37) | 1.12 | 0.89 |

(c) The return to capital is highest in the low-income countries, and it falls with income in both columns, so the model points the right way: capital should flow toward poor countries. But the size is very different. With equal TFP, the typical low-income country would earn 16 times the U.S. return; with its own, much lower TFP, it earns only about twice the U.S. return. Low TFP makes each machine less productive, and that removes most of the reason to move capital, which goes a long way toward solving Lucas's puzzle. The remaining gap may reflect risk and weak institutions: Alfaro, Kalemli-Ozcan and Volosovych find that in 1970–2000 low institutional quality, for example poorly protected property rights, was the leading explanation of why so little capital flows to poor countries. Keep in mind that our capital stocks are estimates built from past investment, so the numbers for single countries are rough.

### Modeling problems

**Problem 7 (Basic): An investment tax credit.** A hypothetical ice-cream firm with 64 workers already rents 7 machines, and a machine rents for 1.5 tons of ice cream a year. The firm follows the hiring rule: it rents another machine only if the machine adds at least as much output as its rent. The graph below draws the firm's production function of Fig. 1, and the sentence above it gives the output with 7 and with 8 machines.

(a) Does the firm rent the 8th machine?

(b) The government introduces an investment tax credit that cuts the firm's cost of renting a machine to 1.3 tons a year. Does the firm now rent the 8th machine?

(c) Write 48, 56 and 72 workers in place of 64, and run the cell again. What is the smallest of these four workforces at which the 8th machine pays for itself, without the credit and with it?

**Hint**

Compare the gain from the 8th machine, which is the difference between the two outputs in the sentence, with the cost of a machine. More workers make each machine more productive, so the gain grows with the workforce.

```python
pm.production(K=7, L=64).change(K=8).plot("output")
```

![One more machine, 8 and not 7, raises output from 30.61 to 32: a movement along the same curve.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch04/ch04-problem07-one-more-machine.webp)

Static view: The production function of Islandia. With K = 8 instead of 7, GDP rises from 30.61 to 32. The point moves along the curve. Horizontal axis: Capital, K. Vertical axis: GDP, Y\*. The open point shows the economy before the change, and the full point shows it after the change. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html#modeling-problems) has live sliders for A (total factor productivity), K (capital), L (labor), and alpha (exponent of capital).

**Source.** The model of Fig. 1 above, adapted from Fig. 4.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**Solution**

(a) With 64 workers, the 8th machine adds 1.39 tons, less than its rent of 1.5 tons. The firm does not rent it: it would lose about 0.11 tons a year.

(b) With the credit, the machine costs 1.3 tons, less than the 1.39 tons it adds. Now the firm rents it. By lowering the cost of capital, the credit moves the firm down its demand curve for capital, to more machines.

(c) The gain from the 8th machine rises with the workforce:

| Workers | 48 | 56 | 64 | 72 |
|---|---|---|---|---|
| Gain from the 8th machine (tons) | 1.15 | 1.27 | 1.39 | 1.51 |

Without the credit, the smallest of these workforces for which the machine pays is 72 workers, where it adds 1.51 tons. With the credit, 64 workers are enough, while at 56 workers the gain of 1.27 tons is still below 1.3. The policy lowers the bar for investment, and firms with fewer workers start to invest too. One caution: in the economy as a whole, the supply of machines is fixed in this model, so a credit given to every firm would mostly push up the rental price that machine owners receive. The number of machines grows only as people invest over time, the subject of the Solow model in Chapter 5.

```python
for L_firm in [48, 56, 64, 72]:
    gain = pm.production(K=8, L=L_firm)["Y*"] - pm.production(K=7, L=L_firm)["Y*"]        # extra output from the 8th machine
    print(f"{L_firm} workers: the 8th machine adds {gain:.2f} tons")
```

**Problem 8 (Intermediate): Investment program or productivity reform?** A finance minister must choose between two plans for an economy that starts at the baseline of Fig. 2, $\bar{K} = \bar{L} = \bar{A} = 1$. Plan (i) is an investment program that raises the capital stock by 30 percent. Plan (ii) is a reform package (less red tape and more competition, say) that raises productivity $\bar{A}$ by 10 percent. The number of workers does not change.

(a) Which plan raises the wage more? The graphs below show plan (i). Write `A=1.1` in place of `K=1.3` for plan (ii), and read $w^*$ in the sentence above the graph of the labor market.

(b) What happens to the rental price $r^*$ under each plan? And to the total income of capital owners, $r^*\bar{K}$?

(c) How large would the investment program have to be to raise the wage as much as the reform? Bracket the answer with the slider for $K$, then compute it with equation (4).

**Hint**

Plan (i) is $\bar{K} = 1.3$ with $\bar{A} = 1$; plan (ii) is $\bar{K} = 1$ with $\bar{A} = 1.1$. By equation (4), the wage has an elasticity of $1/3$ with respect to $\bar{K}$ and of $1$ with respect to $\bar{A}$. For (c), solve $\bar{K}^{1/3} = 1.1$.

```python
pm.production().change(K=1.3).plot("labor market")
```

![With 30 percent more capital, the demand for labor shifts to the right, and the wage rises from 0.667 to 0.728.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch04/ch04-problem08-market-for-labor-with-more-capital.webp)

Static view: The market for labor in Islandia. With K = 1.3 instead of 1, the wage rises from 0.667 to 0.728. More capital alone raises the marginal product of labor. Horizontal axis: Labor, L. Vertical axis: Wage, w\*. The demand curve slopes down, and the supply curve is a vertical line. They cross at the equilibrium. Solid lines show the economy after the change, and dashed lines show it without the change. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html#modeling-problems) has live sliders for A (total factor productivity), K (capital), L (labor), and alpha (exponent of capital).

```python
pm.production().change(K=1.3).plot("capital market")
```

![With 30 percent more capital, the supply of capital shifts to the right, and the rental price falls from 0.333 to 0.28.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch04/ch04-problem08-b-market-for-capital-with-more-capital.webp)

Static view: The market for capital in Islandia. With K = 1.3 instead of 1, the rental price of capital falls from 0.333 to 0.28. More capital alone lowers its marginal product. Horizontal axis: Capital, K. Vertical axis: Rental price, r\*. The demand curve slopes down, and the supply curve is a vertical line. They cross at the equilibrium. Solid lines show the economy after the change, and dashed lines show it without the change. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html#modeling-problems) has live sliders for A (total factor productivity), K (capital), L (labor), and alpha (exponent of capital).

**Source.** The model of Fig. 2 above, adapted from Fig. 4.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**Solution**

(a) At the baseline, $w^* = 0.667$ and $r^* = 0.333$. Plan (i) raises the wage to $w^* = \frac{2}{3}\times 1.3^{1/3} \approx 0.728$, by 9.1 percent. Plan (ii) raises it to $w^* = \frac{2}{3}\times 1.1 \approx 0.733$, by 10 percent. The reform raises the wage slightly more, although it changes its parameter by only a third as much.

(b) Under plan (i), the rental price *falls*, to $r^* = \frac{1}{3}\times 1.3^{-2/3} \approx 0.280$, by 16.0 percent: more machines means a lower marginal product of each one. Under plan (ii), the rental price *rises* by 10 percent, to 0.367. Total capital income still rises under both plans, because it is always one-third of output (equation 5): $r^*\bar{K} \approx 0.280\times 1.3 \approx 0.364$ under plan (i), a rise of 9.1 percent, and $0.367$ under plan (ii), a rise of 10 percent. Workers and capital owners both gain from either plan, but the reform raises everything, while the investment program lowers the return on each machine.

(c) The wage is proportional to $\bar{A}\bar{K}^{1/3}$. To match a 10 percent rise in $\bar{A}$ with capital alone, $\bar{K}^{1/3} = 1.1$, so $\bar{K} = 1.1^3 \approx 1.331$: the capital stock would have to rise by 33.1 percent. On the slider, $\bar{K} = 1.3$ gives a slightly lower wage than the reform, and $\bar{K} = 1.4$ a higher one. Because of diminishing returns, a 1 percent rise in TFP is worth a 3 percent rise in the capital stock. The policy lesson is not that investment is useless, but that reforms which raise productivity can be worth a great deal of capital, and they usually cost far less than building it.

```python
for K_plan, A_plan in [(1.0, 1.0), (1.3, 1.0), (1.0, 1.1), (1.331, 1.0)]:
    plan = pm.production(A=A_plan, K=K_plan)
    print(f"K = {K_plan}, A = {A_plan}:  w* = {plan['w*']:.3f},  r* = {plan['r*']:.3f},  r*K = {plan['r*'] * K_plan:.3f}")
```

**Problem 9 (Challenge): How can India double its relative income?** In our data for 2023, India's income per person is 12.3 percent of the U.S. level, its capital per person 9.4 percent and its TFP 0.27. Suppose the government sets the goal of doubling income per person relative to the United States, to about 24.6 percent. The cell below multiplies the capital per person and the TFP of India by two factors, and draws the result on its production function, relative to the United States.

(a) With today's TFP, by what factor must capital per person rise to reach the goal?

(b) With today's capital, by what factor must TFP rise?

(c) Hsieh and Klenow (2009), quoted in Problem 2, estimate that cutting misallocation to the U.S. level could raise TFP in Indian manufacturing by 40 to 60 percent. Suppose a reform raised India's TFP by 40 percent in the whole economy. By what factor would capital per person still have to rise to reach the goal?

(d) Capital follows productivity. In an open economy, investors add machines until the MPK is back at the return they can earn elsewhere. With the per-person MPK, $\frac{1}{3}\bar{A}\bar{k}^{-2/3}$, find by what factor capital per person rises after the 40 percent TFP gain if the MPK returns to its old value. How far does India then get toward its goal?

(e) Write another country in the code, such as `"Bangladesh"`, `"Pakistan"` or `"Nigeria"`. Do your answers to (a) and (b) change? What would you tell a government that can fund either a large investment program or a productivity reform?

**Hint**

Equation (7) says $y = \bar{A}\bar{k}^{1/3}$, so the factor by which $y$ rises is the TFP factor times the cube root of the capital factor. In each part, write that product and set it equal to 2. In (d), write the MPK before and after the reform, and set the two equal.

```python
india = pm.production(country="India")          # its capital per person and TFP in 2023, relative to the United States
capital_factor, tfp_factor = 2, 1              # change these two numbers
india.change(K=capital_factor * india["K"], A=tfp_factor * india["A"]).plot("per person")
```

![India with twice the capital per person: GDP per person rises from 0.123 to 0.155 of the American level.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch04/ch04-problem09-income-of-india-with-twice-the-capital.webp)

Static view: GDP per person in India (with other numbers). With K = 0.188 instead of 0.0939, GDP per person rises from 0.123 to 0.155. Horizontal axis: Capital per person, k. Vertical axis: GDP per person, y\*. The open point shows the economy before the change, and the full point shows it after the change. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html#modeling-problems) has live sliders for A (total factor productivity), K (capital), L (labor), and alpha (exponent of capital).

**Source.** The model of Fig. 6 above, with each country's 2023 numbers from the Penn World Table 11.0, adapted from Fig. 4.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**Your answer:**

**Solution**

(a) With $\bar{A}$ fixed, $y$ doubles only if $\bar{k}^{1/3}$ doubles, so $\bar{k}$ must rise by a factor of $2^3 = 8$: from 9.4 to about 75 percent of U.S. capital per person. Write 8 as the capital factor, and the sentence above the graph shows that GDP per person rises from 0.123 to 0.246 of the U.S. level, 2.00 times today's income.

(b) With $\bar{k}$ fixed, $\bar{A}$ must double, from 0.27 to 0.54. With 2 as the TFP factor, the sentence again shows 0.246, 2.00 times today's income.

(c) The reform supplies a factor of 1.4, so capital must supply the rest: $\bar{k}^{1/3}$ must rise by $2/1.4 \approx 1.43$, and $\bar{k}$ by

$$\left(\frac{2}{1.4}\right)^3 \approx 2.92.$$

In the code, a TFP factor of 1.4 with a capital factor of 2.5 falls just short of the goal, and a capital factor of 3 just reaches it. A productivity reform cuts the capital India needs from 8 times to about 3 times today's level.

(d) If the MPK returns to its old value, $\bar{A}\bar{k}^{-2/3}$ is unchanged. With $\bar{A}' = 1.4\bar{A}$,

$$1.4\,\bar{A}\,(\bar{k}')^{-2/3} = \bar{A}\,\bar{k}^{-2/3} \quad\Longrightarrow\quad \frac{\bar{k}'}{\bar{k}} = 1.4^{3/2} \approx 1.657.$$

Income then rises by $1.4\times 1.657^{1/3} = 1.4\times 1.4^{1/2} = 1.4^{3/2} \approx 1.657$, that is, by 65.7 percent rather than 40 percent. India would reach about 20.3 percent of U.S. income, most of the way to its goal of 24.6 percent. The same exponent $3/2$ on $\bar{A}$ appears in the steady state of the Solow model ([Chapter 5](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html)), where capital also responds to productivity.

(e) The factors do not change from country to country: 8 for capital alone and 2 for TFP alone, whatever the starting point, because the elasticities of equation (7), $1/3$ for capital and $1$ for TFP, are the same everywhere. For a government the lesson is that capital alone is a very expensive road to higher income, because each extra machine adds less than the one before. A reform that raises TFP pays off twice: directly, and by raising the return to capital, which attracts investment. The hard part is that the model does not say how to raise TFP; that is the question of institutions, technology and misallocation discussed above.

```python
india = pm.production(country="India")
now, target = india["y*"], 2 * india["y*"]                       # equation (7) with today's values, and the goal
print(f"(a) capital factor with today's TFP:     {(target / now) ** 3:.2f}")
print(f"(b) TFP factor with today's capital:     {target / now:.2f}")
print(f"(c) capital factor after a 40% TFP gain: {(target / (1.4 * now)) ** 3:.2f}")
print(f"(d) capital and income factor: {1.4 ** 1.5:.3f}; India reaches {1.4 ** 1.5 * now:.1%} of U.S. income")
for capital_factor in (2.5, 3):
    reform = pm.production(A=1.4 * india["A"], K=capital_factor * india["K"])
    print(f"TFP x 1.4 and capital x {capital_factor}: income rises {reform['y*'] / now:.2f} times")
```
